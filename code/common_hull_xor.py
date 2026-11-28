#!/usr/bin/env python3
"""Exact F2 affine-list compression through common equation spaces.

Augmented rows are linear vectors here: the constant row 1 is allowed
in intermediate row spaces. Only final support normalization interprets
it as an inconsistent affine equation.
"""
from affine_parity_compiler import Meter as ParityMeter
from quadratic_phase_compiler import normalize
from parallel_coset_compiler import direction, parallel_parent


class Meter(ParityMeter):
    def __init__(self,caps=None):
        super().__init__(caps)
        self.hull_trace = []


def linear_rref(rows,meter):
    basis = {}
    for original in rows:
        if type(original) is not int or original < 0:
            raise ValueError("nonnegative binary row vector required")
        meter.tick("hull_linear_rows")
        row = original
        for pivot in sorted(basis,reverse=True):
            meter.tick("hull_linear_pivot_tests")
            if row & (1 << pivot):
                row = meter.xor(row,basis[pivot])
        if not row:
            continue
        pivot = row.bit_length()-1
        for oldpivot in list(basis):
            meter.tick("hull_linear_backward_tests")
            if basis[oldpivot] & (1 << pivot):
                basis[oldpivot] = meter.xor(basis[oldpivot],row)
        basis[pivot] = row
    return tuple(basis[p] for p in sorted(basis,reverse=True))


def intersection(left,right,meter,*,max_union_rank=None):
    """Project dependencies, or return None after exceeding a supplied rank bound."""
    if max_union_rank is not None and (type(max_union_rank) is not int or max_union_rank < 0):
        raise ValueError("nonnegative union-rank bound required")
    basis, common = {},[]
    for rows,is_left in ((left,True),(right,False)):
        for original in rows:
            if type(original) is not int or original < 0:
                raise ValueError("nonnegative binary row vector required")
            meter.tick("hull_intersection_rows")
            row,tag = original,original if is_left else 0
            for pivot in sorted(basis,reverse=True):
                meter.tick("hull_intersection_pivot_tests")
                if row & (1 << pivot):
                    old,oldtag = basis[pivot]
                    row,tag = meter.xor(row,old),meter.xor(tag,oldtag)
            if row:
                basis[row.bit_length()-1] = (row,tag)
                if max_union_rank is not None and len(basis) > max_union_rank:
                    meter.tick("hull_union_rank_rejections")
                    return None
            elif tag:
                common.append(tag)
                meter.tick("hull_dependency_generators")
    return linear_rref(common,meter)


def extra_form(rows,common,meter):
    for original in rows:
        row = original
        for equation in common:
            meter.tick("hull_extra_pivot_tests")
            if row & (1 << (equation.bit_length()-1)):
                row = meter.xor(row,equation)
        if row:
            return row
    return 0


def merge_pair(left,right,meter):
    """Return (eligible, normalized parent or None, supplied certificate).

Inputs must be canonical consistent unit-weight phase-free terms.
The generic linear routines themselves also accept the constant vector.
"""
    if left.weight != 1 or right.weight != 1 or left.poly or right.poly:
        raise ValueError("canonical unit-weight affine terms required")
    meter.tick("hull_pair_tests")
    lr,rr = len(left.rows),len(right.rows)
    if abs(lr-rr) > 1:
        meter.tick("hull_rank_rejections")
        return False,None,dict(kind="rank_rejection",left_rank=lr,right_rank=rr)
    union_bound = min(lr,rr)+1
    common = intersection(left.rows,right.rows,meter,max_union_rank=union_bound)
    if common is None:
        return False,None,dict(kind="union_rank_rejection",left_rank=lr,
                               right_rank=rr,union_rank_bound=union_bound)
    lc,rc = lr-len(common),rr-len(common)
    assert lc >= 0 and rc >= 0 and 1 not in common
    if max(lc,rc) > 1:
        meter.tick("hull_codimension_rejections")
        return False,None,dict(kind="codimension_rejection",common_rows=list(common),
                               left_codimension=lc,right_codimension=rc)
    u,v = extra_form(left.rows,common,meter),extra_form(right.rows,common,meter)
    assert bool(u)==bool(lc) and bool(v)==bool(rc)
    newrow = meter.xor(meter.xor(u,v),1)
    parent = normalize(1,common+(newrow,),(),meter)
    if left.rows == right.rows:
        kind = "identical"
    elif lc == 0 or rc == 0:
        kind = "nested_half"
    elif tuple(r >> 1 for r in left.rows)==tuple(r >> 1 for r in right.rows):
        kind = "parallel"
    else:
        kind = "intersecting"
    certificate = dict(kind=kind,left_rows=list(left.rows),right_rows=list(right.rows),
        common_rows=list(common),left_extra=u,right_extra=v,
        left_codimension=lc,right_codimension=rc,
        parent_rows=None if parent is None else list(parent.rows))
    meter.tick("hull_certified_"+kind)
    return True,parent,certificate


def coalesce(terms,meter):
    """Duplicate/parallel lookups, then rank-bucket common-hull partners."""
    table,groups,ranks = {},{},{}

    def remove(term):
        meter.tick("hull_index_removals")
        del table[term.rows]
        assert groups.pop(direction(term,meter)) == term.rows
        del ranks[len(term.rows)][term.rows]

    for term in terms:
        if term is None:
            continue
        if term.weight != 1 or term.poly:
            raise ValueError("unit-weight phase-free terms required")
        meter.coefficient(term.weight)
        meter.tick("hull_input_terms")
        while term is not None:
            key = direction(term,meter)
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
                term = parallel_parent(term,other,meter)
                continue
            matched = False
            for rank in range(max(0,len(term.rows)-1),len(term.rows)+2):
                meter.tick("hull_rank_bucket_lookups")
                for rows in ranks.get(rank,{}):
                    other = table[rows]
                    eligible,parent,certificate = merge_pair(term,other,meter)
                    if not eligible:
                        continue
                    assert parent is not None
                    meter.tick("hull_certificate_bit_proxy",1+
                        sum(max(1,r.bit_length()) for field in
                            ("left_rows","right_rows","common_rows","parent_rows")
                            for r in certificate[field])+
                        certificate["left_extra"].bit_length()+certificate["right_extra"].bit_length())
                    if hasattr(meter,"hull_trace"):
                        meter.hull_trace.append(certificate)
                    remove(other)
                    term,matched = parent,True
                    meter.tick("hull_nonparallel_merges")
                    break
                if matched:
                    break
            if matched:
                continue
            meter.list_size(len(table)+1)
            table[term.rows] = term
            groups[key] = term.rows
            ranks.setdefault(len(term.rows),{})[term.rows] = None
            meter.tick("hull_index_insertions")
            break
    meter.tick("hull_sort_comparison_proxy",len(table)*max(1,len(table).bit_length()))
    return tuple(table[rows] for rows in sorted(table))
