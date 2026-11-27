#!/usr/bin/env python3
"""Capped Boolean Macaulay linear closure for explicit multiplication circuits.

Polynomials are squarefree F2 polynomials, encoded as tuples of integer
monomial masks; zero is (), and the constant monomial is mask 0.
Every internal gate has its own variable and a deterministic equation.
No factors are supplied to the construction or closure.
"""

import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb, isqrt
from pathlib import Path


DEFAULT_CAPS = dict(
    max_input_bits=16, max_variables=384, max_equations=1536,
    max_degree=4, max_rounds=384, max_columns=50000,
    max_generated_rows=150000, max_matrix_bits=100000000,
    max_term_operations=4000000, max_polynomial_terms=100000,
    max_bitset_xors=2000000, max_xor_bit_work=300000000,
    max_candidate_checks=2,
)


def integer(x, name, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return x


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def basis_digest(basis):
    """Canonical streamed hexadecimal rows, without decimal-size limits."""
    value = sha256()
    for pivot, row in sorted(basis.items()):
        value.update(f"{pivot}:{row:x}\n".encode())
    return value.hexdigest()


def parity_poly(*terms):
    result = set()
    for term in terms:
        if term in result:
            result.remove(term)
        else:
            result.add(term)
    return tuple(sorted(result))


def evaluate(poly, assignment):
    return sum((assignment & term) == term for term in poly) & 1


class ResourceLimit(Exception):
    def __init__(self, reason, plan=None):
        self.reason = reason
        self.plan = plan


class Meter:
    def __init__(self, caps):
        self.caps = caps
        self.work = dict(
            substituted_equations=0, term_operations=0,
            generated_rows=0, generated_columns=0, matrix_pivot_tests=0,
            bitset_xors=0, xor_bit_work=0, affine_row_insertions=0,
            affine_substitutions=0, candidate_checks=0,
            original_verification_terms=0, completed_rounds=0,
            maximum_columns=0, maximum_basis_rows=0,
        )

    def terms(self, count):
        if self.work["term_operations"] + count > self.caps["max_term_operations"]:
            raise ResourceLimit("term_operations")
        self.work["term_operations"] += count

    def xor(self, a, b):
        bits = max(a.bit_length(), b.bit_length())
        if self.work["bitset_xors"] >= self.caps["max_bitset_xors"]:
            raise ResourceLimit("bitset_xors")
        if self.work["xor_bit_work"] + bits > self.caps["max_xor_bit_work"]:
            raise ResourceLimit("xor_bit_work")
        self.work["bitset_xors"] += 1
        self.work["xor_bit_work"] += bits
        return a ^ b

    def polynomial(self, value):
        if len(value) > self.caps["max_polynomial_terms"]:
            raise ResourceLimit("polynomial_terms")
        return tuple(sorted(value))


class CircuitBuilder:
    def __init__(self, caps):
        self.caps = caps
        self.names, self.equations, self.gates, self.pins = [], [], [], []

    def variable(self, name):
        if len(self.names) >= self.caps["max_variables"]:
            raise ResourceLimit("build_variables")
        self.names.append(name)
        return len(self.names) - 1

    def equation(self, poly):
        if len(self.equations) >= self.caps["max_equations"]:
            raise ResourceLimit("build_equations")
        self.equations.append(tuple(poly))

    def pin(self, v, value, reason):
        self.equation(parity_poly(1 << v, *([0] if value else [])))
        self.pins.append(dict(variable=v, value=value, reason=reason))

    def gate(self, kind, a, b=None, name=None):
        out = self.variable(name or f"{kind}_{len(self.gates)}")
        if kind == "and":
            poly = parity_poly(1 << out, (1 << a) | (1 << b))
        elif kind == "xor":
            poly = parity_poly(1 << out, 1 << a, 1 << b)
        elif kind == "not":
            poly = parity_poly(1 << out, 1 << a, 0)
        else:
            raise ValueError("unknown gate")
        self.equation(poly)
        self.gates.append(dict(kind=kind, a=a, b=b, output=out))
        return out

    def comparator_le(self, bits, bound, one, zero):
        """Deterministic MSB comparator; equality and less states are disjoint."""
        eq, less = one, zero
        for j in reversed(range(len(bits))):
            neg = self.gate("not", bits[j])
            if (bound >> j) & 1:
                new_less = self.gate("and", eq, neg)
                less = self.gate("xor", less, new_less)
                eq = self.gate("and", eq, bits[j])
            else:
                eq = self.gate("and", eq, neg)
        return self.gate("xor", less, eq)


def build_multiplier(N, alpha, beta, *, prefix="", x_pins=None,
                     oriented=False, x_interval=None, caps=None):
    """One ordered exact bit-length class, with all product bits pinned.

    x_interval is [lower, upper), encoded in the circuit by comparators.
    Oriented mode additionally requires x <= isqrt(N), also in the circuit.
    """
    limits = dict(DEFAULT_CAPS)
    if caps:
        if any(k not in limits for k in caps):
            raise ValueError("unknown cap")
        limits.update(caps)
    for name, value in limits.items():
        integer(value, name)
    integer(N, "N", 3)
    integer(alpha, "alpha", 2)
    integer(beta, "beta", 2)
    if N % 2 == 0:
        raise ValueError("this circuit interface requires odd N")
    if type(oriented) is not bool:
        raise ValueError("oriented must be Boolean")
    if type(prefix) is not str or any(c not in "01" for c in prefix):
        raise ValueError("prefix must be a binary string")
    if x_pins is None:
        x_pins = {}
    if type(x_pins) is not dict:
        raise ValueError("x_pins must be a bit-index dictionary")
    for bit, value in x_pins.items():
        integer(bit, "pin index")
        if type(value) is not int or value not in (0, 1):
            raise ValueError("pin value must be zero or one")
    n = N.bit_length()
    if len(prefix) > n or any(bit >= n for bit in x_pins):
        raise ValueError("pin outside the n-bit first-factor encoding")
    if alpha + beta not in (n, n + 1):
        raise ValueError("length sum must be n or n+1")
    metadata = dict(N=N, n=n, alpha=alpha, beta=beta, prefix=prefix,
                    x_pins=[[k, x_pins[k]] for k in sorted(x_pins)],
                    oriented=oriented, requested_interval=x_interval, caps=limits)
    if n > limits["max_input_bits"]:
        return dict(metadata, status="resource_limit", reason="input_bits")
    lower, upper = 1 << (alpha-1), 1 << alpha
    if x_interval is not None:
        if not isinstance(x_interval, (list, tuple)) or len(x_interval) != 2:
            raise ValueError("x_interval needs two integer endpoints")
        lo, hi = x_interval
        integer(lo, "interval lower")
        integer(hi, "interval upper")
        lower, upper = max(lower, lo), min(upper, hi)
    if oriented:
        upper = min(upper, isqrt(N)+1)
    metadata["effective_interval"] = [lower, upper]
    if lower >= upper:
        return dict(metadata, status="excluded", reason="empty_interval", count=0)
    requested_pins = list(x_pins.items())
    requested_pins.extend((n-1-i, int(c)) for i, c in enumerate(prefix))
    if any(bit >= alpha and value for bit, value in requested_pins):
        return dict(metadata, status="excluded", reason="leading_zero_pin", count=0)
    b = CircuitBuilder(limits)
    try:
        xs = [b.variable(f"x{i}") for i in range(alpha)]
        ys = [b.variable(f"y{i}") for i in range(beta)]
        b.pin(xs[0], 1, "odd_x")
        b.pin(ys[0], 1, "odd_y")
        b.pin(xs[-1], 1, "length_x")
        b.pin(ys[-1], 1, "length_y")
        for bit, value in requested_pins:
            if bit < alpha:
                b.pin(xs[bit], value, "first_factor_pin")
        columns = [[] for _ in range(alpha+beta+1)]
        for i, x in enumerate(xs):
            for j, y in enumerate(ys):
                columns[i+j].append(b.gate("and", x, y, f"partial_{i}_{j}"))
        outputs = []
        column = 0
        while column < len(columns):
            row = columns[column]
            while len(row) > 1:
                x, y = row.pop(), row.pop()
                if len(row):
                    z = row.pop()
                    xy = b.gate("xor", x, y)
                    out = b.gate("xor", xy, z)
                    c0 = b.gate("and", x, y)
                    c1 = b.gate("and", xy, z)
                    carry = b.gate("xor", c0, c1)
                else:
                    out = b.gate("xor", x, y)
                    carry = b.gate("and", x, y)
                row.append(out)
                if column+1 == len(columns):
                    columns.append([])
                columns[column+1].append(carry)
            if row:
                b.pin(row[0], (N >> column) & 1, "product_bit")
                outputs.append([column, row[0]])
            elif (N >> column) & 1:
                b.equation((0,))
            column += 1
        if lower > 1 << (alpha-1) or upper < 1 << alpha:
            zero, one = b.variable("constant_zero"), b.variable("constant_one")
            b.pin(zero, 0, "constant")
            b.pin(one, 1, "constant")
            if lower > 1 << (alpha-1):
                b.pin(b.comparator_le(xs, lower-1, one, zero), 0, "interval_lower")
            if upper < 1 << alpha:
                b.pin(b.comparator_le(xs, upper-1, one, zero), 1, "interval_upper")
    except ResourceLimit as exc:
        return dict(metadata, status="resource_limit", reason=exc.reason,
                    built_variables=len(b.names), built_equations=len(b.equations))
    return dict(metadata, status="built", names=b.names, equations=b.equations,
                gates=b.gates, pins=b.pins, outputs=outputs, x_variables=xs,
                y_variables=ys, variables=len(b.names), equation_count=len(b.equations),
                circuit_digest=digest([b.names, b.equations]))


def affine_to_polynomial(value):
    result = []
    if value & 1:
        result.append(0)
    value >>= 1
    while value:
        bit = value & -value
        result.append(bit)
        value ^= bit
    return tuple(result)


def substitute_equation(poly, expressions, meter):
    result = set()
    for monomial in poly:
        partial = (0,)
        bits = monomial
        while bits:
            bit = bits & -bits
            index = bit.bit_length()-1
            right = affine_to_polynomial(expressions[index])
            meter.terms(len(partial)*len(right))
            value = set()
            for a in partial:
                for b in right:
                    term = a | b
                    if term in value:
                        value.remove(term)
                    else:
                        if len(value) >= meter.caps["max_polynomial_terms"]:
                            raise ResourceLimit("polynomial_terms")
                        value.add(term)
            partial = meter.polynomial(value)
            bits ^= bit
        meter.terms(len(partial))
        for term in partial:
            if term in result:
                result.remove(term)
            else:
                if len(result) >= meter.caps["max_polynomial_terms"]:
                    raise ResourceLimit("polynomial_terms")
                result.add(term)
    meter.work["substituted_equations"] += 1
    return meter.polynomial(result)


def affine_row(poly):
    row = 0
    for term in poly:
        assert term.bit_count() <= 1
        row ^= (term << 1) if term else 1
    return row


def affine_basis(rows, meter):
    basis = {}
    for row in rows:
        meter.work["affine_row_insertions"] += 1
        while row:
            pivot = row.bit_length()-1
            if pivot == 0:
                return basis, True
            if pivot not in basis:
                basis[pivot] = row
                break
            row = meter.xor(row, basis[pivot])
    return basis, False


def apply_affine_basis(expressions, basis, meter):
    new = []
    for expression in expressions:
        for pivot in sorted(basis, reverse=True):
            if expression >> pivot & 1:
                expression = meter.xor(expression, basis[pivot])
        new.append(expression)
    meter.work["affine_substitutions"] += len(basis)
    return new


def active_variables(expressions):
    union = 0
    for expression in expressions:
        union |= expression >> 1
    return [i for i in range(union.bit_length()) if union >> i & 1]


def monomials(variables, degree):
    for d in range(min(degree, len(variables))+1):
        for subset in combinations(variables, d):
            yield sum(1 << i for i in subset)


def macaulay_affine(polynomials, variables, degree, meter):
    cols = sum(comb(len(variables), d) for d in range(min(degree, len(variables))+1))
    degrees = [max((term.bit_count() for term in g), default=0) for g in polynomials]
    rows = sum(sum(comb(len(variables), d)
                   for d in range(min(degree-gd, len(variables))+1))
               for gd in degrees if gd <= degree)
    plan = dict(free_variables=len(variables), degree=degree,
                columns=cols, generated_row_bound=rows,
                logical_matrix_bit_bound=(min(rows, cols)+2)*cols+
                    cols*(max(variables, default=0)+2))
    if cols > meter.caps["max_columns"]:
        raise ResourceLimit("columns", plan)
    if rows + meter.work["generated_rows"] > meter.caps["max_generated_rows"]:
        raise ResourceLimit("generated_rows_preflight", plan)
    if plan["logical_matrix_bit_bound"] > meter.caps["max_matrix_bits"]:
        raise ResourceLimit("matrix_bits", plan)
    columns = list(monomials(variables, degree))
    index = {term: i for i, term in enumerate(columns)}
    meter.work["generated_columns"] += cols
    meter.work["maximum_columns"] = max(meter.work["maximum_columns"], cols)
    basis = {}
    for g, gd in zip(polynomials, degrees):
        if gd > degree:
            continue
        for multiplier in monomials(variables, degree-gd):
            meter.terms(len(g))
            row = 0
            for term in g:
                row = meter.xor(row, 1 << index[term | multiplier])
            meter.work["generated_rows"] += 1
            while row:
                meter.work["matrix_pivot_tests"] += 1
                pivot = row.bit_length()-1
                if pivot not in basis:
                    basis[pivot] = row
                    break
                row = meter.xor(row, basis[pivot])
    meter.work["maximum_basis_rows"] = max(meter.work["maximum_basis_rows"], len(basis))
    affine = []
    # Higher-degree columns have larger indices. The low-pivot rows are
    # precisely a basis of the row-space intersection with affine polynomials.
    for pivot, row in sorted(basis.items()):
        if columns[pivot].bit_count() > 1:
            continue
        value = []
        while row:
            bit = row & -row
            value.append(columns[bit.bit_length()-1])
            row = meter.xor(row, bit)
        affine.append(affine_row(value))
    plan.update(matrix_rank=len(basis), affine_rows=affine,
                basis_digest=basis_digest(basis))
    return affine, plan


def linear_closure(n_variables, equations, degree=2, *, caps=None):
    """Exact count only on a contradiction or verified affine dimension <=1.

    The input equations have degree at most two. A stall or resource cap
    returns inconclusive, never an UNSAT declaration or an estimated count.
    """
    integer(n_variables, "n_variables")
    integer(degree, "degree", 1)
    limits = dict(DEFAULT_CAPS)
    if caps:
        if any(k not in limits for k in caps):
            raise ValueError("unknown cap")
        limits.update(caps)
    for name, value in limits.items():
        integer(value, name)
    meter = Meter(limits)
    result = dict(variables=n_variables, degree=degree, caps=limits,
                  work=meter.work, rounds=[])
    if n_variables > limits["max_variables"]:
        return dict(result, status="resource_limit", reason="variables")
    if degree > limits["max_degree"]:
        return dict(result, status="resource_limit", reason="degree")
    if not isinstance(equations, (list, tuple)):
        raise ValueError("equations must be an explicit list")
    if len(equations) > limits["max_equations"]:
        return dict(result, status="resource_limit", reason="equations")
    original = []
    for g in equations:
        if not isinstance(g, (list, tuple)):
            raise ValueError("equation must be an explicit monomial list")
        if len(g) > limits["max_polynomial_terms"]:
            return dict(result, status="resource_limit", reason="input_polynomial_terms")
        for term in g:
            integer(term, "monomial")
            if term.bit_length() > n_variables or term.bit_count() > 2:
                raise ValueError("monomial outside variables or quadratic degree")
        if meter.work["term_operations"] + len(g) > limits["max_term_operations"]:
            return dict(result, status="resource_limit", reason="input_term_operations")
        meter.terms(len(g))
        original.append(parity_poly(*g))
    result["equation_count"] = len(original)
    result["equations_digest"] = digest(original)
    expressions = [1 << (i+1) for i in range(n_variables)]

    def complete_candidates(variables):
        candidates, solutions = [], []
        for values in product((0, 1), repeat=len(variables)):
            if meter.work["candidate_checks"] >= limits["max_candidate_checks"]:
                raise ResourceLimit("candidate_checks")
            meter.work["candidate_checks"] += 1
            parameter = 1 | sum(value << (v+1) for v, value in zip(variables, values))
            assignment = sum(((e & parameter).bit_count() & 1) << i
                             for i, e in enumerate(expressions))
            failures = []
            for i, g in enumerate(original):
                meter.work["original_verification_terms"] += len(g)
                if evaluate(g, assignment):
                    failures.append(i)
            candidates.append(dict(free_values=list(values), assignment=assignment,
                                   satisfied=not failures, failed_equations=failures))
            if not failures:
                solutions.append(assignment)
        return dict(result, status="complete", reason="verified_candidates",
                    residual_dimension=len(variables), expressions=expressions,
                    candidates=candidates, solutions=solutions, count=len(solutions))

    try:
        while True:
            variables = active_variables(expressions)
            if len(variables) <= 1:
                return complete_candidates(variables)
            if meter.work["completed_rounds"] >= limits["max_rounds"]:
                raise ResourceLimit("rounds")
            polynomials = sorted({substitute_equation(g, expressions, meter)
                                  for g in original} - {()})
            record = dict(round=len(result["rounds"]), free_variables=variables,
                          residual_dimension=len(variables),
                          substituted_equations=len(polynomials),
                          substituted_digest=digest(polynomials))
            result["rounds"].append(record)
            direct = [affine_row(g) for g in polynomials
                      if all(term.bit_count() <= 1 for term in g)]
            basis, contradiction = affine_basis(direct, meter)
            record.update(phase="direct_affine", affine_rows=direct,
                          affine_rank=len(basis), contradiction=contradiction)
            if contradiction:
                return dict(result, status="complete", reason="derived_contradiction",
                            count=0, solutions=[], expressions=expressions)
            if not basis:
                rows, plan = macaulay_affine(polynomials, variables, degree, meter)
                record.update(phase="macaulay", matrix=plan, affine_rows=rows)
                basis, contradiction = affine_basis(rows, meter)
                record.update(affine_rank=len(basis), contradiction=contradiction)
                if contradiction:
                    return dict(result, status="complete", reason="derived_contradiction",
                                count=0, solutions=[], expressions=expressions)
            meter.work["completed_rounds"] += 1
            if not basis:
                return dict(result, status="inconclusive", reason="degree_stalled",
                            residual_dimension=len(variables), expressions=expressions)
            old_dimension = len(variables)
            expressions = apply_affine_basis(expressions, basis, meter)
            assert len(active_variables(expressions)) == old_dimension-len(basis)
    except ResourceLimit as exc:
        return dict(result, status="resource_limit", reason=exc.reason,
                    resource_plan=exc.plan,
                    residual_dimension=len(active_variables(expressions)),
                    expressions=expressions)


def solve_length_class(N, alpha, beta, degree=2, **options):
    circuit = build_multiplier(N, alpha, beta, **options)
    result = dict(circuit=circuit)
    if circuit["status"] != "built":
        if circuit["status"] == "excluded":
            return dict(result, status="complete", count=0, factor_pairs=[],
                        reason=circuit["reason"])
        return dict(result, status="resource_limit", reason=circuit["reason"])
    closure = linear_closure(circuit["variables"], circuit["equations"],
                             degree, caps=circuit["caps"])
    result.update(closure=closure, status=closure["status"], reason=closure["reason"])
    if closure["status"] == "complete":
        pairs = []
        for assignment in closure["solutions"]:
            x = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit["x_variables"]))
            y = sum(((assignment >> v) & 1) << i for i, v in enumerate(circuit["y_variables"]))
            assert x*y == N
            pairs.append([x, y])
        result.update(count=closure["count"], factor_pairs=pairs)
    return result


def literal_class_pairs(circuit):
    """Small diagnostic only, never used by the production closure."""
    N, n = circuit["N"], circuit["n"]
    if n > 14 or circuit["alpha"] + circuit["beta"] > 14:
        raise ValueError("literal diagnostic cap")
    lo, hi = circuit["effective_interval"]
    pins = dict(circuit["x_pins"])
    out = []
    for x in range(1 << (circuit["alpha"]-1), 1 << circuit["alpha"]):
        if not (lo <= x < hi) or x % 2 == 0:
            continue
        if any(((x >> bit) & 1) != value for bit, value in pins.items()):
            continue
        if not f"{x:0{n}b}".startswith(circuit["prefix"]):
            continue
        for y in range(1 << (circuit["beta"]-1), 1 << circuit["beta"]):
            if y % 2 and x*y == N:
                out.append([x, y])
    return out


def simulate_circuit(circuit, x, y):
    assignment = 0
    for i, v in enumerate(circuit["x_variables"]):
        assignment |= ((x >> i) & 1) << v
    for i, v in enumerate(circuit["y_variables"]):
        assignment |= ((y >> i) & 1) << v
    for pin in circuit["pins"]:
        if pin["reason"] == "constant":
            assignment |= pin["value"] << pin["variable"]
    for gate in circuit["gates"]:
        a = (assignment >> gate["a"]) & 1
        b = 0 if gate["b"] is None else (assignment >> gate["b"]) & 1
        value = a & b if gate["kind"] == "and" else a ^ b if gate["kind"] == "xor" else 1 ^ a
        assignment |= value << gate["output"]
    return assignment


def checks():
    # These finite model families and degrees are declared before the run.
    initial_specs = [(15, 2, 2), (15, 2, 3), (15, 3, 2), (21, 2, 3),
             (35, 3, 3), (65, 3, 4), (77, 3, 4), (143, 4, 4),
             (221, 4, 5), (31, 2, 3), (49, 3, 3)]
    # Declared as one bounded follow-up grid after the initial suite succeeded.
    # All outcomes, including stalls and caps, are retained; no grid search.
    followup_specs = [(323, 5, 5), (899, 5, 5), (2491, 6, 6), (10403, 7, 7)]
    specs = initial_specs + followup_specs
    models, semantic_checks, consequence_checks = [], 0, 0

    def check_retained_solutions(result, literal):
        nonlocal consequence_checks
        if "closure" not in result:
            return
        closure, circuit = result["closure"], result["circuit"]
        for x, y in literal:
            assignment = simulate_circuit(circuit, x, y)
            augmented = 1 | (assignment << 1)
            for row in closure["rounds"]:
                for equation in row.get("affine_rows", []):
                    assert (equation & augmented).bit_count() % 2 == 0
                    consequence_checks += 1
            for i, expression in enumerate(closure.get("expressions", [])):
                assert ((expression & augmented).bit_count() & 1) == ((assignment >> i) & 1)
                consequence_checks += 1

    for N, a, b in specs:
        for degree in (2, 3):
            result = solve_length_class(N, a, b, degree)
            literal = literal_class_pairs(result["circuit"])
            if result["status"] == "complete":
                assert result["count"] == len(literal)
                assert sorted(result["factor_pairs"]) == sorted(literal)
            check_retained_solutions(result, literal)
            circuit = result["circuit"]
            if degree == 2 and circuit["status"] == "built":
                for x in range(1 << a):
                    for y in range(1 << b):
                        assignment = simulate_circuit(circuit, x, y)
                        accepted = all(evaluate(g, assignment) == 0 for g in circuit["equations"])
                        assert accepted == ([x, y] in literal)
                        semantic_checks += 1
            models.append(dict(N=N, alpha=a, beta=b, degree=degree,
                               result=result, literal_pairs=literal))
    variants = [
        dict(N=35, alpha=3, beta=3, x_pins={1: 0}),
        dict(N=35, alpha=3, beta=3, x_pins={1: 1}),
        dict(N=35, alpha=3, beta=3, prefix="00010"),
        dict(N=35, alpha=3, beta=3, prefix="001"),
        dict(N=35, alpha=3, beta=3, oriented=True),
        dict(N=65, alpha=3, beta=4, oriented=True),
        dict(N=65, alpha=4, beta=3, oriented=True),
        dict(N=143, alpha=4, beta=4, x_interval=[12, 14]),
        dict(N=143, alpha=4, beta=4, x_interval=[9, 12]),
    ]
    pin_records = []
    for spec in variants:
        result = solve_length_class(**spec, degree=3)
        literal = literal_class_pairs(result["circuit"])
        if result["status"] == "complete":
            assert result["count"] == len(literal)
            assert sorted(result["factor_pairs"]) == sorted(literal)
        check_retained_solutions(result, literal)
        circuit = result["circuit"]
        if circuit["status"] == "built":
            for x in range(1 << circuit["alpha"]):
                for y in range(1 << circuit["beta"]):
                    assignment = simulate_circuit(circuit, x, y)
                    accepted = all(evaluate(g, assignment) == 0 for g in circuit["equations"])
                    assert accepted == ([x, y] in literal)
                    semantic_checks += 1
        pin_records.append(dict(spec=spec, result=result, literal_pairs=literal))
    toys = [
        ("quadratic_to_linear", 2, [(3, 1), (3, 2)], 2),
        ("macaulay_contradiction", 2, [(3,), (3, 0)], 2),
        ("retained_stall", 2, [(3,)], 2),
        ("verified_single_free", 1, [(1,)], 2),
        ("empty_variable_space", 0, [], 2),
    ]
    toy_records = []
    for name, n, eqs, degree in toys:
        result = linear_closure(n, eqs, degree)
        literal = [a for a in range(1 << n) if all(not evaluate(g, a) for g in eqs)]
        if result["status"] == "complete":
            assert result["count"] == len(literal)
            assert sorted(result["solutions"]) == literal
        toy_records.append(dict(name=name, variables=n, equations=eqs,
                                degree=degree, result=result, literal_solutions=literal))
    cap_records = []
    cap_specs = [
        dict(max_input_bits=0), dict(max_variables=0), dict(max_equations=0),
        dict(max_degree=1), dict(max_rounds=0), dict(max_term_operations=0),
        dict(max_bitset_xors=0), dict(max_xor_bit_work=0),
    ]
    for limits in cap_specs:
        result = solve_length_class(35, 3, 3, 2, caps=limits)
        assert result["status"] == "resource_limit"
        cap_records.append(dict(interface="length_class", caps=limits, result=result))
    for limits in (dict(max_columns=0), dict(max_generated_rows=0),
                   dict(max_matrix_bits=0), dict(max_candidate_checks=0)):
        n, eqs = (1, [(1,)]) if "max_candidate_checks" in limits else (2, [(3,)])
        result = linear_closure(n, eqs, 2, caps=limits)
        assert result["status"] == "resource_limit"
        cap_records.append(dict(interface="linear_closure", variables=n, equations=eqs,
                                caps=limits, result=result))
    malformed = []
    for kwargs in (dict(N=34, alpha=3, beta=3), dict(N=35, alpha=1, beta=5),
                   dict(N=35, alpha=3, beta=3, prefix="02"),
                   dict(N=35, alpha=3, beta=3, x_pins={6: 1})):
        try:
            solve_length_class(**kwargs)
            raise AssertionError("expected validation rejection")
        except ValueError as exc:
            malformed.append(dict(arguments=kwargs, error=str(exc)))
    return dict(
        schema="boolean-linear-closure-v1", all_passed=True,
        source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Bounded exact closure controls; no general degree-completeness claim.",
        declared_models=[list(row) for row in specs], degrees=[2, 3],
        model_selection=dict(initial=[list(row) for row in initial_specs],
                             bounded_followup=[list(row) for row in followup_specs],
                             followup_scope="Declared after initial small checks; all outcomes retained."),
        models=models, pin_and_interval_models=pin_records, algebra_controls=toy_records,
        resource_records=cap_records, malformed_inputs=malformed,
        counts=dict(length_class_runs=len(models), pin_interval_runs=len(pin_records),
                    complete_runs=sum(r["result"]["status"] == "complete" for r in models+pin_records),
                    inconclusive_runs=sum(r["result"]["status"] == "inconclusive" for r in models+pin_records),
                    resource_runs=sum(r["result"]["status"] == "resource_limit" for r in models+pin_records),
                    literal_circuit_assignments=semantic_checks,
                    literal_solution_consequence_checks=consequence_checks,
                    algebra_controls=len(toys), cap_controls=len(cap_records),
                    malformed_controls=len(malformed)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="code/results/boolean-linear-closure-checks.json")
    args = parser.parse_args()
    result = checks()
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], sort_keys=True))


if __name__ == "__main__":
    main()
