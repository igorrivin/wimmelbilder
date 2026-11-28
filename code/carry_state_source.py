#!/usr/bin/env python3
"""Sparse public carry-state equations and explicit four-piece witnesses.

Sparse monomials are sorted tuples of variable indices, with () the
constant. The streaming interface never constructs a V-bit monomial mask.
The dense adapter checks its variable/equation limits before allocation.
"""
from quadratic_phase_compiler import digest

DEFAULT_CAPS = dict(max_input_bits=32, max_variables=4096, max_equations=8192,
                    max_source_steps=20000000)
ONE = ((),)
ZERO = ()


class SourceLimit(Exception):
    pass


class SparseMeter:
    def __init__(self, max_steps):
        if type(max_steps) is not int or max_steps < 0:
            raise ValueError("nonnegative finite source-step cap required")
        self.max_steps = max_steps
        self.work = dict(steps=0, emitted_rows=0, output_monomials=0,
                         output_indices=0, output_index_bits=0,
                         max_row_terms=0, max_row_degree=0)

    def tick(self, name, amount=1):
        self.work[name] = self.work.get(name, 0)+amount
        self.work["steps"] += amount
        if self.work["steps"] > self.max_steps:
            raise SourceLimit("source_steps")

    def emit(self, record):
        self.tick("emitted_rows")
        polys = [record["polynomial"]]
        if record["witness"] is not None:
            polys.extend(record["witness"].values())
        for poly in polys:
            self.work["output_monomials"] += len(poly)
            for monomial in poly:
                self.work["output_indices"] += len(monomial)
                self.work["output_index_bits"] += sum(max(1, i.bit_length()) for i in monomial)
        self.work["max_row_terms"] = max(self.work["max_row_terms"], len(record["polynomial"]))
        self.work["max_row_degree"] = max(self.work["max_row_degree"],
            max((len(m) for m in record["polynomial"]), default=0))


def add(*polys, meter):
    result = set()
    for poly in polys:
        for term in poly:
            meter.tick("sparse_xor_visits")
            if term in result:
                result.remove(term)
            else:
                result.add(term)
    return tuple(sorted(result))


def mul(left, right, meter):
    result = set()
    for a in left:
        for b in right:
            meter.tick("sparse_product_pairs")
            term = tuple(sorted(set(a).union(b)))
            if term in result:
                result.remove(term)
            else:
                result.add(term)
    return tuple(sorted(result))


def validate(N, alpha, beta, x_pins):
    if type(N) is not int or N < 3 or N % 2 == 0:
        raise ValueError("odd N >= 3 required")
    if any(type(v) is not int or v < 2 for v in (alpha, beta)):
        raise ValueError("factor lengths >= 2 required")
    if alpha+beta not in (N.bit_length(), N.bit_length()+1):
        raise ValueError("inadmissible public length class")
    if not isinstance(x_pins, dict) or len(x_pins) > 2:
        raise ValueError("at most two first-factor pins required")
    if any(type(i) is not int or not 0 <= i < alpha or type(v) is not int or v not in (0, 1)
           for i, v in x_pins.items()):
        raise ValueError("invalid first-factor pin")


def iter_rows(N, alpha, beta, *, x_pins=None, meter):
    """Emit all alpha*beta row equations, then three leading/odd pins."""
    pins = {} if x_pins is None else x_pins
    validate(N, alpha, beta, pins)
    endpoint = N >> beta
    a = [((i,),) for i in range(alpha)]

    def state(j, i):
        if j == 0:
            return ZERO
        if j == beta:
            return ONE if endpoint >> i & 1 else ZERO
        return ((alpha*j+i,),)

    last_L = None
    for j in range(beta):
        digit = ONE if N >> j & 1 else ZERO
        L = add(digit, state(j, 0), meter=meter)
        last_L = L
        for i in range(alpha):
            A = state(j, i)
            S = digit if i == 0 else state(j+1, i-1)
            if i+1 < alpha:
                tail = add(state(j+1, i), state(j, i+1), meter=meter)
                next_a = a[i+1]
            else:
                tail = state(j+1, alpha-1)
                next_a = ZERO
            t = add(tail, mul(A, add(ONE, S, meter=meter), meter), meter=meter)
            C = add(next_a, mul(a[i], add(ONE, A, S, meter=meter), meter), meter=meter)
            poly = add(t, mul(L, C, meter), meter=meter)
            ell0 = add(tail, A, meter=meter)
            witness = dict(L=L, u0=A, v0=S, ell0=ell0,
                u1=add(A, a[i], meter=meter), v1=add(S, a[i], meter=meter),
                ell1=add(ell0, next_a, meter=meter))
            record = dict(kind="carry", row=j, column=i, polynomial=poly, witness=witness)
            meter.emit(record)
            yield record
    equations = [("odd_a", add(a[0], ONE, meter=meter)),
                 ("leading_a", add(a[-1], ONE, meter=meter)),
                 ("leading_b", add(last_L, ONE, meter=meter))]
    equations += [(f"pin_a_{i}", add(a[i], ONE if value else ZERO, meter=meter))
                  for i, value in sorted(pins.items())]
    for name, poly in equations:
        record = dict(kind=name, polynomial=poly, witness=None)
        meter.emit(record)
        yield record


def dense_polynomial(poly, meter):
    result = []
    for monomial in poly:
        mask = 0
        for i in monomial:
            meter.tick("dense_index_insertions")
            mask |= 1 << i
        meter.tick("dense_mask_bit_proxy", max(1, mask.bit_length()))
        result.append(mask)
    return tuple(sorted(result))


def dense_form(poly, meter):
    row = 0
    for monomial in poly:
        if len(monomial) > 1:
            raise AssertionError("nonaffine witness")
        row ^= 1 if not monomial else 1 << (monomial[0]+1)
        meter.tick("dense_affine_insertions")
    meter.tick("dense_affine_bit_proxy", max(1, row.bit_length()))
    return row


def build(N, alpha, beta, *, x_pins=None, caps=None):
    pins = {} if x_pins is None else x_pins
    validate(N, alpha, beta, pins)
    limits = dict(DEFAULT_CAPS)
    if caps:
        if set(caps)-set(limits):
            raise ValueError("unknown carry-source cap")
        limits.update(caps)
    if any(type(v) is not int or v < 0 for v in limits.values()):
        raise ValueError("nonnegative source caps required")
    meter = SparseMeter(limits["max_source_steps"])
    metadata = dict(N=N, alpha=alpha, beta=beta, variables=alpha*beta,
                    equations=alpha*beta+3+len(pins), caps=limits,
                    pins=[list(p) for p in sorted(pins.items())])
    try:
        for value, key, reason in ((N.bit_length(), "max_input_bits", "input_bits"),
            (alpha*beta, "max_variables", "dense_variables"),
            (metadata["equations"], "max_equations", "equations")):
            if value > limits[key]:
                raise SourceLimit(reason)
        rows = []
        for sparse in iter_rows(N, alpha, beta, x_pins=pins, meter=meter):
            row = dict(sparse)
            row["polynomial"] = dense_polynomial(sparse["polynomial"], meter)
            row["witness"] = None if sparse["witness"] is None else {
                k: dense_form(v, meter) for k,v in sparse["witness"].items()}
            rows.append(row)
        return dict(metadata, status="built", rows=rows, source_digest=digest(rows), work=meter.work)
    except SourceLimit as error:
        return dict(metadata, status="resource_limit", reason=str(error), work=meter.work)
