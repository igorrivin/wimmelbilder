#!/usr/bin/env python3
"""Exact low-rank signatures plus complete common-hull XOR fallback.

The declared default threshold is six: each indexed term has at most
64 self/hyperplane incidences. This is a fixed representation budget,
not a threshold chosen from arithmetic outcomes. Inputs must be canonical,
consistent, phase-free, unit-weight affine terms. Completed outputs are
pairwise irreducible under the complete two-support affine XOR test.
"""
from fractions import Fraction

from quadratic_phase_compiler import ResourceLimit, Term
from parallel_coset_compiler import direction, parallel_parent
from common_hull_xor import (
    Meter as CommonHullMeter, linear_rref, intersection, extra_form, merge_pair,
)

MAX_SIGNATURE_RANK = 6


class Meter(CommonHullMeter):
    def __init__(self, caps=None, *, max_signature_rank=MAX_SIGNATURE_RANK):
        if (type(max_signature_rank) is not int
                or not 0 <= max_signature_rank <= MAX_SIGNATURE_RANK):
            raise ValueError("signature threshold must be an integer from zero through six")
        super().__init__(caps)
        self.max_signature_rank = max_signature_rank
        self.signature_limits = dict(
            max_signature_rank=max_signature_rank,
            max_records=(self.caps["max_terms"] + 1) * (1 << max_signature_rank),
            max_payload_bits=self.caps["max_steps"],
        )
        self.work.update(signature_live_records=0, signature_peak_records=0,
                         signature_live_payload_bits=0, signature_peak_payload_bits=0,
                         signature_peak_key_bits=0)

    def reserve_signature(self, payload_bits):
        """Preflight logical index storage before installing an incidence."""
        records = self.work["signature_live_records"] + 1
        bits = self.work["signature_live_payload_bits"] + payload_bits
        if records > self.signature_limits["max_records"]:
            self.work["signature_rejected_records"] = records
            raise ResourceLimit("signature_records")
        if bits > self.signature_limits["max_payload_bits"]:
            self.work["signature_rejected_payload_bits"] = bits
            raise ResourceLimit("signature_payload_bits")
        self.tick("signature_stored_payload_bits", payload_bits)
        # Disposal is charged now, including an exceptional unwind later.
        self.tick("signature_disposal_precharge")
        self.work["signature_live_records"] = records
        self.work["signature_live_payload_bits"] = bits
        self.work["signature_peak_records"] = max(self.work["signature_peak_records"], records)
        self.work["signature_peak_payload_bits"] = max(self.work["signature_peak_payload_bits"], bits)

    def release_signatures(self, records, payload_bits):
        self.work["signature_live_records"] -= records
        self.work["signature_live_payload_bits"] -= payload_bits
        assert self.work["signature_live_records"] >= 0
        assert self.work["signature_live_payload_bits"] >= 0
        self.work["signature_released_records"] = self.work.get("signature_released_records", 0) + records


def _rows_bits(rows):
    """Logical coefficient/delimiter payload, not Python object memory."""
    return 1 + sum(1 + max(1, row.bit_length()) for row in rows)


def _charge_key(rows, meter, name):
    bits = _rows_bits(rows)
    meter.tick(name + "_rows", len(rows))
    meter.tick(name + "_bit_proxy", bits)
    return bits


def _canonical_rows(rows, meter):
    if not isinstance(rows, (tuple, list)):
        raise ValueError("affine rows must be a tuple or list")
    if len(rows) > meter.caps["max_variables"]:
        raise ResourceLimit("signature_input_rows")
    pivot_mask = 0
    previous = None
    for row in rows:
        if type(row) is not int or row < 2:
            raise ValueError("consistent nonzero affine rows required")
        if row.bit_length() > meter.caps["max_variables"] + 1:
            raise ResourceLimit("signature_input_variables")
        pivot = row.bit_length() - 1
        if previous is not None and pivot >= previous:
            raise ValueError("rows must have decreasing distinct pivots")
        meter.tick("signature_validation_bit_proxy", max(1, row.bit_length()))
        pivot_mask |= 1 << pivot
        previous = pivot
    for row in rows:
        meter.tick("signature_reduced_validation_bit_proxy", max(1, row.bit_length()))
        if row & pivot_mask != 1 << (row.bit_length() - 1):
            raise ValueError("rows are not reduced in their pivot columns")
    return tuple(rows)


def iter_signatures(rows, meter):
    """Yield (canonical key H, extra form u), self then lambda=1..2^r-1.

The smallest active pivot is the largest active row index because rows
have decreasing pivots. The adjusted hyperplane rows are already RREF.
"""
    rows = _canonical_rows(rows, meter)
    rank = len(rows)
    if rank > meter.max_signature_rank:
        raise ResourceLimit("signature_rank")
    bits = _charge_key(rows, meter, "signature_generated_key")
    meter.tick("signature_generated_keys")
    meter.work["signature_peak_key_bits"] = max(meter.work["signature_peak_key_bits"], bits)
    yield rows, 0
    for mask in range(1, 1 << rank):
        meter.tick("signature_coefficient_words")
        k = mask.bit_length() - 1
        extra = rows[k]
        adjusted = []
        for i, row in enumerate(rows):
            meter.tick("signature_hyperplane_row_visits")
            if i == k:
                continue
            meter.tick("signature_coefficient_test_bit_proxy", max(1, mask.bit_length()))
            adjusted.append(meter.xor(row, extra) if mask & (1 << i) else row)
        key = tuple(adjusted)
        bits = _charge_key(key, meter, "signature_generated_key")
        meter.tick("signature_generated_keys")
        meter.work["signature_peak_key_bits"] = max(meter.work["signature_peak_key_bits"], bits)
        yield key, extra


def insert_affine_row(common, newrow, meter):
    """Insert one equation into canonical consistent common rows in O(r V).

Return a unit-weight Term or None for inconsistency. Generic linear
intersection still permits vector1; here equation1=0 is contradictory.
"""
    common = _canonical_rows(common, meter)
    if type(newrow) is not int or newrow < 0:
        raise ValueError("nonnegative affine row required")
    if newrow.bit_length() > meter.caps["max_variables"] + 1:
        raise ResourceLimit("signature_input_variables")
    meter.tick("normalizations")
    meter.tick("signature_single_row_insertions")
    weight = meter.coefficient(Fraction(1))
    row = newrow
    for old in common:
        if not row:
            break
        meter.tick("signature_parent_reduction_bit_proxy", max(1, row.bit_length(), old.bit_length()))
        if row & (1 << (old.bit_length() - 1)):
            row = meter.xor(row, old)
    if row == 1:
        meter.tick("signature_parent_contradictions")
        return None
    if not row:
        meter.tick("signature_parent_redundant_rows")
        return Term(weight, common, ())
    pivot = row.bit_length() - 1
    output, inserted = [], False
    for old in common:
        meter.tick("signature_parent_backward_bit_proxy", max(1, row.bit_length(), old.bit_length()))
        if not inserted and old.bit_length() - 1 < pivot:
            output.append(row)
            inserted = True
        output.append(meter.xor(old, row) if old & (1 << pivot) else old)
    if not inserted:
        output.append(row)
    return Term(weight, tuple(output), ())


def _signature_parent(left, right, common, u, v, meter):
    lc, rc = len(left.rows) - len(common), len(right.rows) - len(common)
    assert lc in (0, 1) and rc in (0, 1)
    assert bool(u) == bool(lc) and bool(v) == bool(rc)
    parent = insert_affine_row(common, meter.xor(meter.xor(u, v), 1), meter)
    # Duplicate and parallel supports have already taken their fast paths.
    kind = "nested_half" if not lc or not rc else "intersecting"
    certificate = dict(kind=kind, left_rows=list(left.rows), right_rows=list(right.rows),
        common_rows=list(common), left_extra=u, right_extra=v,
        left_codimension=lc, right_codimension=rc,
        parent_rows=None if parent is None else list(parent.rows),
        acquisition="low_rank_signature")
    meter.tick("hull_certified_" + kind)
    meter.tick("signature_verified_hits")
    return parent, certificate


def _record_certificate(certificate, meter):
    meter.tick("hull_certificate_bit_proxy", 1 +
        sum(max(1, row.bit_length()) for field in
            ("left_rows", "right_rows", "common_rows", "parent_rows")
            for row in (certificate[field] or [])) +
        certificate["left_extra"].bit_length() + certificate["right_extra"].bit_length())
    meter.hull_trace.append(certificate)


def coalesce(terms, meter):
    """Exact deterministic normalization; caps raise without a partial output.

Policy: duplicate, parallel, first signature hit, then Gaussian fallback.
Signature order is self followed by increasing coefficient mask. Fallback
uses increasing rank then insertion order, skipping every low-low pair.
A retained signature key has one owner, since two owners would be eligible.
"""
    if not isinstance(meter, Meter):
        raise TypeError("signature coalescence requires its Meter")
    table, groups, ranks, index = {}, {}, {}, {}
    local_records, local_payload = 0, 0
    meter.tick("signature_coalesce_calls")

    def remove(term):
        nonlocal local_records, local_payload
        if len(term.rows) <= meter.max_signature_rank:
            for key, extra in iter_signatures(term.rows, meter):
                _charge_key(key, meter, "signature_remove_lookup")
                owner, stored_extra, payload = index[key]
                assert owner == term.rows and stored_extra == extra
                meter.tick("signature_index_removals")
                del index[key]
                meter.release_signatures(1, payload)
                local_records -= 1
                local_payload -= payload
        meter.tick("hull_index_removals")
        _charge_key(term.rows, meter, "signature_owner_remove")
        del table[term.rows]
        assert groups.pop(direction(term, meter)) == term.rows
        del ranks[len(term.rows)][term.rows]

    def install(term, direction_key):
        nonlocal local_records, local_payload
        meter.list_size(len(table) + 1)
        _charge_key(term.rows, meter, "signature_owner_insert")
        table[term.rows] = term
        groups[direction_key] = term.rows
        ranks.setdefault(len(term.rows), {})[term.rows] = None
        meter.tick("hull_index_insertions")
        if len(term.rows) <= meter.max_signature_rank:
            owner_bits = _rows_bits(term.rows)
            for key, extra in iter_signatures(term.rows, meter):
                key_bits = _charge_key(key, meter, "signature_install_lookup")
                assert key not in index
                payload = key_bits + owner_bits + 1 + max(1, extra.bit_length())
                meter.reserve_signature(payload)
                local_records += 1
                local_payload += payload
                index[key] = (term.rows, extra, payload)
                meter.tick("signature_index_insertions")

    try:
        for term in terms:
            if term is None:
                continue
            if term.weight != 1 or term.poly:
                raise ValueError("unit-weight phase-free affine terms required")
            _canonical_rows(term.rows, meter)
            meter.coefficient(term.weight)
            meter.tick("hull_input_terms")
            while term is not None:
                key = direction(term, meter)
                _charge_key(term.rows, meter, "signature_duplicate_lookup")
                meter.tick("hull_support_lookups")
                old = table.get(term.rows)
                if old is not None:
                    remove(old)
                    meter.tick("identical_coset_cancellations")
                    term = None
                    break
                meter.tick("hull_parallel_lookups")
                oldrows = groups.get(key)
                if oldrows is not None:
                    other = table[oldrows]
                    remove(other)
                    term = parallel_parent(term, other, meter)
                    continue
                matched = False
                low = len(term.rows) <= meter.max_signature_rank
                if low:
                    for common, extra in iter_signatures(term.rows, meter):
                        _charge_key(common, meter, "signature_partner_lookup")
                        meter.tick("signature_partner_lookups")
                        entry = index.get(common)
                        if entry is None:
                            continue
                        owner, other_extra, _ = entry
                        _charge_key(owner, meter, "signature_owner_lookup")
                        other = table[owner]
                        parent, certificate = _signature_parent(
                            term, other, common, extra, other_extra, meter)
                        assert parent is not None
                        _record_certificate(certificate, meter)
                        remove(other)
                        term, matched = parent, True
                        meter.tick("hull_nonparallel_merges")
                        break
                if matched:
                    continue
                for rank in range(max(0, len(term.rows) - 1), len(term.rows) + 2):
                    meter.tick("hull_rank_bucket_lookups")
                    if low and rank <= meter.max_signature_rank:
                        meter.tick("signature_low_low_buckets_skipped")
                        continue
                    for rows in ranks.get(rank, {}):
                        _charge_key(rows, meter, "signature_fallback_owner_lookup")
                        other = table[rows]
                        meter.tick("signature_fallback_pair_tests")
                        if (len(term.rows) <= meter.max_signature_rank
                                or len(other.rows) <= meter.max_signature_rank):
                            meter.tick("signature_cross_rank_pair_tests")
                        eligible, parent, certificate = merge_pair(term, other, meter)
                        if not eligible:
                            continue
                        assert parent is not None
                        certificate["acquisition"] = "gaussian_fallback"
                        _record_certificate(certificate, meter)
                        remove(other)
                        term, matched = parent, True
                        meter.tick("hull_nonparallel_merges")
                        break
                    if matched:
                        break
                if matched:
                    continue
                install(term, key)
                break
        meter.tick("hull_sort_comparison_proxy", len(table) * max(1, len(table).bit_length()))
        for rows in table:
            _charge_key(rows, meter, "signature_output_key")
        return tuple(table[rows] for rows in sorted(table))
    finally:
        # Every installed incidence prepaid disposal. Preserve peak/work
        # counters on caps while releasing this call's logical live gauges.
        meter.release_signatures(local_records, local_payload)


def self_check():
    """Disclosed primitive controls only; no arithmetic factor experiment."""
    from itertools import combinations
    from quadratic_phase_compiler import normalize

    caps = dict(max_variables=3, max_steps=1000000)
    term = lambda rows: normalize(1, rows, (), CommonHullMeter(caps))
    point = lambda word: term(tuple((1 << (i + 1)) | ((word >> i) & 1)
                                   for i in (2, 1, 0)))
    cases = [
        (), (term(()),), (term((4, 2)), term((4, 2))),
        (term((4, 2)), term((5, 2))),
        (term((4, 2)), term((8, 6))),
        (term((6,)), term((8, 6))),
        (term((8, 6)), term((6,))),
        (term(()), term((2,))), (term((2,)), term(())),
        (term((8,)), term((8, 4)), term((8, 2))),
        tuple(point(word) for word in range(6)),
    ]

    def values(terms):
        return tuple(sum(all((((row >> 1) & word).bit_count() ^ (row & 1)) & 1 == 0
                             for row in t.rows) for t in terms) & 1
                     for word in range(8))

    counts = dict(stream_cases=0, literal_values=0, output_pair_tests=0,
                  signature_families=0, signature_records=0, insertion_controls=0,
                  cap_controls=0)
    supports = sorted({t.rows for case in cases for t in case})
    for rows in supports:
        meter = Meter(caps)
        signatures = list(iter_signatures(rows, meter))
        assert len(signatures) == 1 << len(rows)
        assert len({key for key, _ in signatures}) == len(signatures)
        for key, extra in signatures:
            reference = CommonHullMeter(caps)
            assert linear_rref(key, reference) == key
            assert linear_rref(key + (extra,), reference) == rows
            assert extra_form((extra,), key, reference) == extra
        counts["signature_families"] += 1
        counts["signature_records"] += len(signatures)
        for newrow in range(16):
            fast = insert_affine_row(rows, newrow, Meter(caps))
            reference = normalize(1, rows + (newrow,), (), CommonHullMeter(caps))
            assert fast == reference
            counts["insertion_controls"] += 1
    for threshold in (0, 1, 2, 3, 4, 6):
        for case in cases:
            meter = Meter(caps, max_signature_rank=threshold)
            result = coalesce(iter(case), meter)
            assert values(result) == values(case)
            assert meter.work["signature_live_records"] == 0
            assert meter.work["signature_live_payload_bits"] == 0
            for left, right in combinations(result, 2):
                assert not merge_pair(left, right, CommonHullMeter(caps))[0]
                counts["output_pair_tests"] += 1
            if threshold >= 3:
                assert meter.work.get("signature_fallback_pair_tests", 0) == 0
            counts["stream_cases"] += 1
            counts["literal_values"] += 8
    control = cases[-1]
    complete = Meter(caps)
    coalesce(control, complete)
    for limit in (0, 1, 50, 200, complete.work["steps"] - 1):
        meter = Meter(dict(caps, max_steps=limit))
        try:
            coalesce(control, meter)
        except ResourceLimit:
            assert meter.work["signature_live_records"] == 0
            assert meter.work["signature_live_payload_bits"] == 0
            counts["cap_controls"] += 1
        else:
            raise AssertionError("declared late/early cap did not reject")
    return dict(all_passed=True, counts=counts, max_signature_rank=MAX_SIGNATURE_RANK,
                scope="primitive affine controls; no factor run")


if __name__ == "__main__":
    import argparse
    import json
    from hashlib import sha256
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        result = self_check()
        result["source_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
        print(json.dumps(result, sort_keys=True))
    else:
        parser.print_help()
