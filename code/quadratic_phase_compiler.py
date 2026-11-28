#!/usr/bin/env python3
"""Exact capped counting with affine-supported Boolean quadratic phases.

Rows use bit 0 for the constant and bit i+1 for variable i. Polynomial
monomials use ordinary variable masks; mask 0 is the constant. All sums
are exact over Fraction. A resource exit never returns a count.
"""
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import json


DEFAULT_CAPS = dict(max_variables=512, max_equations=4096,
                    max_term_products=20000, max_terms=2048,
                    max_steps=3000000, max_coefficient_bits=16384)


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self, caps=None):
        self.caps = dict(DEFAULT_CAPS)
        if caps:
            if set(caps) - set(self.caps):
                raise ValueError("unknown phase cap")
            self.caps.update(caps)
        if any(type(v) is not int or v < 0 for v in self.caps.values()):
            raise ValueError("caps must be nonnegative integers")
        self.work = dict(steps=0, term_products=0, normalizations=0,
                         affine_forced_eliminations=0,
                         phase_eliminations=0, free_eliminations=0,
                         max_coefficient_bits=0, max_list_terms=0)

    def tick(self, name, amount=1):
        self.work[name] = self.work.get(name, 0) + amount
        self.work["steps"] += amount
        if self.work["steps"] > self.caps["max_steps"]:
            raise ResourceLimit("steps")
        if self.work["term_products"] > self.caps["max_term_products"]:
            raise ResourceLimit("term_products")

    def xor(self, a, b):
        self.tick("row_xors")
        self.tick("row_xor_bit_proxy", max(1, a.bit_length(), b.bit_length()))
        return a ^ b

    def coefficient(self, value):
        bits = max(abs(value.numerator).bit_length(), value.denominator.bit_length())
        self.work["max_coefficient_bits"] = max(self.work["max_coefficient_bits"], bits)
        if bits > self.caps["max_coefficient_bits"]:
            raise ResourceLimit("coefficient_bits")
        return value

    def coefficient_op(self, a, b, multiply=False):
        self.tick("coefficient_multiplications" if multiply else "coefficient_additions")
        ba = max(1, abs(a.numerator).bit_length(), a.denominator.bit_length())
        bb = max(1, abs(b.numerator).bit_length(), b.denominator.bit_length())
        # A declared arithmetic proxy; Fraction normalization/gcd is not
        # being equated with this count of elementary bit operations.
        self.tick("coefficient_operand_bit_proxy", ba * bb)
        return self.coefficient(a * b if multiply else a + b)

    def list_size(self, size):
        if size > self.caps["max_terms"]:
            self.work["rejected_list_size"] = size
            raise ResourceLimit("list_terms")
        self.work["max_list_terms"] = max(self.work["max_list_terms"], size)


@dataclass(frozen=True)
class Term:
    weight: Fraction
    rows: tuple
    poly: tuple

    @property
    def key(self):
        return self.rows, self.poly


def parity_terms(terms, meter):
    answer = set()
    for monomial in terms:
        meter.tick("polynomial_term_visits")
        if monomial in answer:
            answer.remove(monomial)
        else:
            answer.add(monomial)
    return tuple(sorted(answer))


def rref(rows, meter):
    """Canonical decreasing-pivot RREF; None means inconsistent support."""
    basis = {}
    for original in rows:
        meter.tick("affine_rows")
        row = original
        for pivot in sorted(basis, reverse=True):
            meter.tick("affine_pivot_tests")
            if row >> pivot & 1:
                row = meter.xor(row, basis[pivot])
        if row == 1:
            return None
        if not row:
            continue
        pivot = row.bit_length() - 1
        for oldpivot in list(basis):
            meter.tick("affine_backward_tests")
            if basis[oldpivot] >> pivot & 1:
                basis[oldpivot] = meter.xor(basis[oldpivot], row)
        basis[pivot] = row
    return tuple(basis[p] for p in sorted(basis, reverse=True))


def affine_polynomial(row):
    terms = [0] if row & 1 else []
    variables = row >> 1
    while variables:
        bit = variables & -variables
        terms.append(bit)
        variables ^= bit
    return tuple(terms)


def substitute(poly, replacements, meter):
    """Simultaneous affine substitution with Boolean-square reduction."""
    answer = set()
    for monomial in poly:
        meter.tick("substitution_monomials")
        expansion = (0,)
        variables = monomial
        while variables:
            bit = variables & -variables
            variable = bit.bit_length() - 1
            replacement = replacements.get(variable, (bit,))
            products = []
            for left in expansion:
                for right in replacement:
                    meter.tick("substitution_products")
                    products.append(left | right)
            expansion = parity_terms(products, meter)
            variables ^= bit
        for term in expansion:
            meter.tick("substitution_output_terms")
            if term in answer:
                answer.remove(term)
            else:
                answer.add(term)
    return tuple(sorted(answer))


def normalize(weight, rows, poly, meter):
    meter.tick("normalizations")
    weight = meter.coefficient(Fraction(weight))
    if not weight:
        return None
    rows = rref(rows, meter)
    if rows is None:
        return None
    replacements = {}
    for row in rows:
        pivot = row.bit_length() - 1
        replacements[pivot - 1] = affine_polynomial(row ^ (1 << pivot))
    poly = substitute(parity_terms(poly, meter), replacements, meter)
    if poly and poly[0] == 0:
        weight = -weight
        poly = poly[1:]
    return Term(weight, rows, poly)


def multiply(left, right, meter):
    meter.tick("term_products")
    weight = meter.coefficient_op(left.weight, right.weight, multiply=True)
    return normalize(weight, left.rows + right.rows,
                     left.poly + right.poly, meter)


def eliminate(term, variable, meter):
    """Sum exactly over one variable, keeping all other coordinates fixed."""
    bit = 1 << variable
    rowbit = bit << 1
    forcing = next((row for row in term.rows if row & rowbit), None)
    if forcing is not None:
        meter.tick("affine_forced_eliminations")
        expression = forcing ^ rowbit
        rows = []
        removed = False
        for row in term.rows:
            meter.tick("elimination_affine_rows")
            if row == forcing and not removed:
                removed = True
                continue
            rows.append(meter.xor(row, forcing) if row & rowbit else row)
        poly = substitute(term.poly, {variable: affine_polynomial(expression)}, meter)
        return normalize(term.weight, rows, poly, meter)
    meter.tick("phase_eliminations")
    derivative = 0
    remainder = []
    for monomial in term.poly:
        meter.tick("derivative_terms")
        if monomial & bit:
            rest = monomial ^ bit
            if rest.bit_count() > 1:
                raise ValueError("phase is not quadratic")
            derivative ^= 1 if rest == 0 else rest << 1
        else:
            remainder.append(monomial)
    weight = meter.coefficient_op(term.weight, Fraction(2), multiply=True)
    return normalize(weight, term.rows + (derivative,), remainder, meter)


def merge(terms, meter):
    table = {}
    for term in terms:
        if term is None:
            continue
        meter.tick("term_key_visits")
        meter.tick("term_key_bit_proxy",
                   sum(max(1, x.bit_length()) for x in term.rows + term.poly) + 1)
        key = term.key
        value = meter.coefficient_op(table.get(key, Fraction(0)), term.weight)
        if value:
            if key not in table:
                meter.list_size(len(table) + 1)
            table[key] = value
        else:
            table.pop(key, None)
    return tuple(Term(table[key], *key) for key in sorted(table))


def scope(terms, meter):
    mask = 0
    for term in terms:
        for row in term.rows:
            meter.tick("scope_rows")
            mask |= row >> 1
        for monomial in term.poly:
            meter.tick("scope_monomials")
            mask |= monomial
    return mask


def affine_row(poly):
    if any(m.bit_count() > 1 for m in poly):
        return None
    row = 0
    for monomial in poly:
        row ^= 1 if monomial == 0 else monomial << 1
    return row


def preprocess(nvars, equations, meter):
    """Solve affine equations and newly affine substitutions to a fixed point."""
    rows, nonlinear = [], []
    for poly in equations:
        row = affine_row(poly)
        if row is None:
            nonlinear.append(poly)
        else:
            rows.append(row)
    passes = 0
    while True:
        meter.tick("preprocess_passes")
        passes += 1
        rows = rref(rows, meter)
        if rows is None:
            return None
        replacements = {r.bit_length() - 2:
                        affine_polynomial(r ^ (1 << (r.bit_length() - 1))) for r in rows}
        pending, newrows = [], []
        for poly in nonlinear:
            reduced = substitute(poly, replacements, meter)
            row = affine_row(reduced)
            if row is None:
                pending.append(reduced)
            elif row:
                newrows.append(row)
        nonlinear = sorted(set(pending))
        if not newrows:
            pivots = {r.bit_length() - 2 for r in rows}
            free = [i for i in range(nvars) if i not in pivots]
            return dict(rows=rows, polynomials=nonlinear, variables=free,
                        passes=passes)
        rows = rows + tuple(newrows)
        if passes > nvars + 1:
            raise AssertionError("affine preprocessing did not progress")


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def count(nvars, equations, *, order="ascending", caps=None):
    """Count a quadratic Boolean system exactly, or return a charged cap exit."""
    if type(nvars) is not int or nvars < 0:
        raise ValueError("nonnegative variable count required")
    if order not in ("ascending", "descending"):
        raise ValueError("unknown elimination order")
    meter = Meter(caps)
    trace = []
    metadata = dict(variables=nvars, order=order, caps=meter.caps, stage="input")
    try:
        if nvars > meter.caps["max_variables"]:
            raise ResourceLimit("input_variables")
        if len(equations) > meter.caps["max_equations"]:
            raise ResourceLimit("input_equations")
        cleaned = []
        for equation in equations:
            for term in equation:
                meter.tick("input_monomials")
                if type(term) is not int or term < 0 or term.bit_length() > nvars or term.bit_count() > 2:
                    raise ValueError("invalid quadratic monomial")
            cleaned.append(parity_terms(equation, meter))
        metadata["equation_digest"] = digest(cleaned)
        metadata["equations"] = len(cleaned)
        metadata["stage"] = "affine_preprocessing"
        prep = preprocess(nvars, cleaned, meter)
        if prep is None:
            return dict(metadata, status="complete", count=0, value_mod2=0,
                        preprocessing="inconsistent", trace=trace, work=meter.work)
        metadata["preprocessing"] = dict(affine_rank=len(prep["rows"]),
            free_variables=len(prep["variables"]), quadratic_equations=len(prep["polynomials"]),
            passes=prep["passes"], remaining_variables=prep["variables"],
            quadratic_digest=digest(prep["polynomials"]))
        metadata["stage"] = "source_phase_lists"
        factors = []
        for poly in prep["polynomials"]:
            terms = merge([normalize(Fraction(1, 2), (), (), meter),
                           normalize(Fraction(1, 2), (), poly, meter)], meter)
            factors.append((scope(terms, meter), terms))
        variable_order = sorted(prep["variables"], reverse=order == "descending")
        scalar = Fraction(1)
        for variable in variable_order:
            metadata["active_variable"] = variable
            metadata["stage"] = "bucket_selection"
            bit = 1 << variable
            selected, rest = [], []
            for mask, terms in factors:
                meter.tick("factor_scope_tests")
                (selected if mask & bit else rest).append((mask, terms))
            if not selected:
                scalar = meter.coefficient_op(scalar, Fraction(2), multiply=True)
                meter.tick("free_eliminations")
                trace.append(dict(variable=variable, bucket_factors=0,
                                  products=0, retained_terms=0, free=True))
                continue
            selected.sort(key=lambda item: (len(item[1]), item[0]))
            before = meter.work["term_products"]
            combined = selected[0][1]
            joined_peak = len(combined)
            metadata["stage"] = "bucket_join"
            for _, incoming in selected[1:]:
                combined = merge((multiply(a, b, meter) for a in combined for b in incoming), meter)
                joined_peak = max(joined_peak, len(combined))
                if not combined:
                    break
            if not combined:
                trace.append(dict(variable=variable, bucket_factors=len(selected),
                                  products=meter.work["term_products"]-before,
                                  retained_terms=0, zero=True))
                return dict(metadata, status="complete", count=0, value_mod2=0,
                            trace=trace, work=meter.work)
            metadata["stage"] = "private_elimination"
            output = merge((eliminate(t, variable, meter) for t in combined), meter)
            outscope = scope(output, meter)
            assert not outscope & bit
            trace.append(dict(variable=variable, bucket_factors=len(selected),
                bucket_input_terms=sum(len(t) for _, t in selected),
                products=meter.work["term_products"]-before, joined_peak=joined_peak,
                retained_terms=len(output), outgoing_variables=outscope.bit_count(),
                outgoing_scope=outscope))
            if not output:
                return dict(metadata, status="complete", count=0, value_mod2=0,
                            trace=trace, work=meter.work)
            rest.append((outscope, output))
            factors = rest
        metadata.pop("active_variable", None)
        metadata["stage"] = "scalar_readout"
        for mask, terms in factors:
            assert mask == 0
            value = Fraction(0)
            for term in terms:
                assert not term.rows and not term.poly
                value = meter.coefficient_op(value, term.weight)
            scalar = meter.coefficient_op(scalar, value, multiply=True)
        assert scalar.denominator == 1 and scalar >= 0
        return dict(metadata, status="complete", count=int(scalar),
                    value_mod2=int(scalar) % 2, trace=trace, work=meter.work)
    except ResourceLimit as error:
        return dict(metadata, status="resource_limit", reason=str(error),
                    trace=trace, work=meter.work)
