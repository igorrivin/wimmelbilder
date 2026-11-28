#!/usr/bin/env python3
"""Global affine refresh with exact bounded-rank signature compression.

Inputs are normalized unit-weight affine factors with accurate scopes,
on the supplied live coordinates. A forced pivot is restricted globally,
never independently summed in each factor. No factor-of-two occurs.
"""
from quadratic_phase_compiler import rref, normalize, scope
from signature_hull_xor import coalesce


def restrict_row(row, equations, meter):
    """Restrict one affine form by a canonical solved row system."""
    for equation in equations:
        meter.tick("refresh_pivot_tests")
        pivot = 1 << (equation.bit_length()-1)
        if row & pivot:
            row = meter.xor(row, equation)
    return row


def refresh(factors, live, meter, *, tracked_rows=None, events=None):
    """Return zero or an equivalent product on a smaller live coordinate set.

Tracked rows are arbitrary affine observables and are transported by the
same substitution. The caller is responsible for protecting any desired
boundary from private summation. Resource exits supply no completed state.
"""
    live = set(live)
    tracked = None if tracked_rows is None else tuple(tracked_rows)
    events = [] if events is None else events
    while True:
        live_mask = sum(1 << i for i in live)
        meter.tick("refresh_live_mask_indices", len(live))
        singleton, rest = [], []
        for mask, terms in factors:
            meter.tick("refresh_factor_scans")
            if mask & ~live_mask:
                raise ValueError("factor depends on a nonlive coordinate")
            if not terms:
                return dict(zero=True, factors=[], live=live, tracked_rows=tracked)
            for term in terms:
                meter.tick("refresh_input_terms")
                if term.weight != 1 or term.poly:
                    raise ValueError("unit-weight affine factors required")
                meter.coefficient(term.weight)
            (singleton if len(terms) == 1 else rest).append((mask, terms))
        if not singleton:
            return dict(zero=False, factors=factors, live=live, tracked_rows=tracked)
        original_terms = sum(len(t) for _, t in factors)
        rows = []
        constants = 0
        for _, terms in singleton:
            rows.extend(terms[0].rows)
            meter.tick("refresh_affine_rows", len(terms[0].rows))
            constants += not terms[0].rows
        solved = rref(rows, meter)
        if solved is None:
            meter.tick("refresh_contradictions")
            events.append(dict(kind="inconsistent", input_factors=len(factors),
                               singleton_factors=len(singleton)))
            return dict(zero=True, factors=[], live=live, tracked_rows=tracked)
        pivots = {r.bit_length()-2 for r in solved}
        if not pivots <= live:
            raise ValueError("refresh pivot was already removed")
        if not pivots:
            meter.tick("refresh_constant_factors", constants)
            events.append(dict(kind="constants", removed_factors=len(singleton), pivots=[]))
            return dict(zero=False, factors=rest, live=live, tracked_rows=tracked)
        updated = []
        before_products = meter.work["term_products"]
        before_steps = meter.work["steps"]
        for _, terms in rest:
            def restricted():
                for term in terms:
                    meter.tick("refresh_term_substitutions")
                    newrows = [restrict_row(row, solved, meter) for row in term.rows]
                    yield normalize(1, newrows, (), meter)
            output = coalesce(restricted(), meter)
            if not output:
                meter.tick("refresh_zero_factors")
                events.append(dict(kind="zero_after_restriction", rows=list(solved),
                                   pivots=sorted(pivots), input_factors=len(factors)))
                return dict(zero=True, factors=[], live=live, tracked_rows=tracked)
            updated.append((scope(output, meter), output))
        if tracked is not None:
            tracked = tuple(restrict_row(row, solved, meter) for row in tracked)
            meter.tick("refresh_tracked_forms", len(tracked))
        next_live = live-pivots
        next_mask = sum(1 << i for i in next_live)
        assert all(not mask & ~next_mask for mask, _ in updated)
        assert tracked is None or all(not (row >> 1) & ~next_mask for row in tracked)
        assert meter.work["term_products"] == before_products
        meter.tick("refresh_pivots", len(pivots))
        meter.tick("refresh_nontrivial_passes")
        events.append(dict(kind="substitution", rows=list(solved), pivots=sorted(pivots),
            input_factors=len(factors), consumed_singletons=len(singleton),
            input_terms=original_terms, output_factors=len(updated),
            output_terms=sum(len(t) for _, t in updated), live_before=len(live),
            live_after=len(next_live), substitution_steps=meter.work["steps"]-before_steps))
        factors, live = updated, next_live
