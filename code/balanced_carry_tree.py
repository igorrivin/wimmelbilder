#!/usr/bin/env python3
"""Exact protected-boundary parity contraction on a balanced source tree.

The chart is fixed after initial affine preprocessing. Source order, not
variable order, determines the midpoint tree. Every private coordinate is
summed once at the first/last-occurrence LCA. Actual affine-list scopes
determine these occurrences, including any variables retained by witnesses.
"""
from collections import Counter
import argparse
import json

from quadratic_phase_compiler import (
    DEFAULT_CAPS, ResourceLimit, parity_terms, normalize, multiply, eliminate, scope,
    preprocess, digest, affine_row,
)
from common_hull_xor import Meter, coalesce, linear_rref, intersection
from common_hull_refresh import restrict_row
from carry_state_parity_compiler import (
    WITNESS_KEYS, verify_witness, transport, source_terms as original_source_terms,
)


def profile(terms, meter):
    """Exact representation profile; rank-zero identity has profile one."""
    ranks = []
    for term in terms:
        meter.tick("tree_profile_terms")
        ranks.append(len(term.rows))
    if not ranks:
        return dict(terms=0, phi=0, min_rank=None, max_rank=None,
                    spread=0, rank_histogram=[])
    high, low = max(ranks), min(ranks)
    phi = 0
    histogram = Counter()
    for rank in ranks:
        # Charge before allocating the shifted integer or adding it.
        meter.tick("tree_profile_integer_bit_proxy",
                   max(1, phi.bit_length(), high-rank+1)+1)
        phi += 1 << (high-rank)
        histogram[rank] += 1
    meter.tick("tree_profile_histogram_entries", len(histogram))
    return dict(terms=len(ranks), phi=phi, min_rank=low, max_rank=high,
                spread=high-low, rank_histogram=[list(x) for x in sorted(histogram.items())])


def term_rows(terms, meter):
    """A charged immutable-in-use audit snapshot, not a memory measurement."""
    bits = 1 + sum(1+sum(max(1,r.bit_length()) for r in t.rows) for t in terms)
    meter.tick("tree_trace_payload_bit_proxy", bits)
    return [list(t.rows) for t in terms]


def coordinate_trace(rows, allowed_mask, meter):
    """Row-span intersection with the supplied augmented coordinate space.

Dependencies of forbidden-coordinate projections retain full original
rows as tags. Merely masking each row would give an incorrect trace.
"""
    basis, generators = {}, []
    for original in rows:
        meter.tick("tree_trace_projection_bit_proxy",
                   max(1, original.bit_length(), allowed_mask.bit_length()))
        projected, tag = original & ~allowed_mask, original
        for pivot in sorted(basis, reverse=True):
            meter.tick("tree_trace_projection_pivot_tests")
            if projected & (1 << pivot):
                old, oldtag = basis[pivot]
                projected = meter.xor(projected, old)
                tag = meter.xor(tag, oldtag)
        if projected:
            basis[projected.bit_length()-1] = (projected, tag)
        elif tag:
            generators.append(tag)
            meter.tick("tree_trace_projection_dependencies")
    answer = linear_rref(generators, meter)
    assert all(not row & ~allowed_mask for row in answer)
    return answer


def interface_bound(left, right, meter):
    """Acquire a public overlap-variation bound before pair expansion."""
    ls, rs = scope(left, meter), scope(right, meter)
    meter.tick("tree_interface_mask_bit_proxy", max(1, ls.bit_length(), rs.bit_length()))
    shared = ls & rs
    allowed = (shared << 1) | 1
    left_traces = [coordinate_trace(t.rows, allowed, meter) for t in left]
    right_traces = [coordinate_trace(t.rows, allowed, meter) for t in right]
    core = None
    for rows in left_traces + right_traces:
        meter.tick("tree_interface_core_visits")
        core = rows if core is None else intersection(core, rows, meter)
    core = () if core is None else core
    a = max((len(r) for r in left_traces), default=0)
    b = max((len(r) for r in right_traces), default=0)
    k = len(core)
    assert k <= min(a,b)
    meter.tick("tree_interface_record_bit_proxy", 1+shared.bit_length()
               +sum(max(1,r.bit_length()) for r in core)
               +len(left_traces)+len(right_traces))
    return dict(shared_scope=shared, shared_variables=shared.bit_count(),
                left_trace_ranks=[len(r) for r in left_traces],
                right_trace_ranks=[len(r) for r in right_traces],
                max_left_trace_rank=a, max_right_trace_rank=b,
                common_rows=list(core), common_rank=k, omega_upper=min(a,b)-k)


def build_plan(leaf_scopes, live, factor_width, meter):
    """Midpoint intervals with once-only LCA ownership of private variables."""
    live = sorted(live)
    live_mask = 0
    protected_mask = 0
    for variable in live:
        meter.tick("tree_live_mask_bit_proxy", variable+1)
        live_mask |= 1 << variable
        if variable < factor_width:
            protected_mask |= 1 << variable
    first, last = {}, {}
    for index, mask in enumerate(leaf_scopes):
        meter.tick("tree_incidence_mask_bit_proxy", max(1, mask.bit_length(), live_mask.bit_length()))
        if mask & ~live_mask:
            raise ValueError("source scope contains a nonlive coordinate")
        remaining = mask
        while remaining:
            meter.tick("tree_incidence_bit_proxy", max(1, remaining.bit_length()))
            bit = remaining & -remaining
            variable = bit.bit_length()-1
            first.setdefault(variable, index)
            last[variable] = index
            remaining ^= bit
    nodes = []

    def node(lo, hi):
        meter.tick("tree_plan_nodes")
        index = len(nodes)
        item = dict(id=index, lo=lo, hi=hi, children=[], private=[], union_scope=0)
        nodes.append(item)
        if hi-lo > 1:
            middle = (lo+hi)//2
            left, right = node(lo,middle), node(middle,hi)
            item["children"] = [left,right]
            lm, rm = nodes[left]["union_scope"], nodes[right]["union_scope"]
            meter.tick("tree_plan_scope_bit_proxy", max(1,lm.bit_length(),rm.bit_length()))
            item["union_scope"] = lm | rm
        elif hi-lo == 1:
            item["union_scope"] = leaf_scopes[lo]
        return index

    root = node(0,len(leaf_scopes))
    occurrences = []
    for variable in live:
        owner = None
        if variable >= factor_width:
            owner = root
            if variable in first:
                while nodes[owner]["children"]:
                    meter.tick("tree_lca_tests")
                    left,right = nodes[owner]["children"]
                    middle = nodes[left]["hi"]
                    if last[variable] < middle:
                        owner = left
                    elif first[variable] >= middle:
                        owner = right
                    else:
                        break
            nodes[owner]["private"].append(variable)
        meter.tick("tree_incidence_record_bit_proxy", 1+variable.bit_length()
                   +2*max(1,len(leaf_scopes).bit_length()))
        occurrences.append(dict(variable=variable, first=first.get(variable),
                                last=last.get(variable), owner=owner,
                                protected=variable < factor_width))
    # Build exact subtree elimination masks bottom-up; no later cancellations
    # modify these ownership/domain records.
    for item in reversed(nodes):
        eliminated = 0
        for child in item["children"]:
            meter.tick("tree_plan_scope_bit_proxy", max(1,nodes[child]["eliminated_scope"].bit_length()))
            eliminated |= nodes[child]["eliminated_scope"]
        for variable in item["private"]:
            meter.tick("tree_plan_scope_bit_proxy", variable+1)
            eliminated |= 1 << variable
        item["eliminated_scope"] = eliminated
        meter.tick("tree_plan_scope_bit_proxy", max(1,live_mask.bit_length()))
        item["boundary_scope"] = (item["union_scope"] | protected_mask) & ~eliminated
    assert nodes[root]["eliminated_scope"] == live_mask & ~protected_mask
    assert nodes[root]["boundary_scope"] == protected_mask
    return dict(root=root, nodes=nodes, occurrences=occurrences,
                protected_scope=protected_mask, live_scope=live_mask,
                empty_identity_root=not leaf_scopes)


def contract(nvars, records, *, factor_width, order="ascending", source="disjoint", caps=None):
    if type(nvars) is not int or nvars < 0:
        raise ValueError("nonnegative variable count required")
    if order not in ("ascending", "descending"):
        raise ValueError("unknown source order")
    if source not in ("disjoint", "overlap"):
        raise ValueError("unknown four-piece source")
    if type(factor_width) is not int or not 0 <= factor_width <= nvars:
        raise ValueError("invalid public factor width")
    meter = Meter(caps)
    trace = []
    metadata = dict(variables=nvars, factor_width=factor_width, order=order, source=source,
                    caps=meter.caps, stage="input", coefficient_ring="F2",
                    variant="balanced_contiguous_source_tree", hull_trace=meter.hull_trace,
                    tree_order="chosen_source_index", private_order="increasing_id",
                    chart_policy="initial_preprocessing_only")

    def zero(reason):
        return dict(metadata, status="complete", boundary=dict(zero=True,live=[],tracked_rows=[],terms=[]),
                    zero_reason=reason, trace=trace, work=meter.work)

    try:
        if nvars > meter.caps["max_variables"]:
            raise ResourceLimit("input_variables")
        if len(records) > meter.caps["max_equations"]:
            raise ResourceLimit("input_equations")
        cleaned = []
        for record in records:
            poly = record["polynomial"]
            for monomial in poly:
                meter.tick("input_monomials")
                if type(monomial) is not int or monomial < 0 or monomial.bit_length() > nvars or monomial.bit_count() > 3:
                    raise ValueError("invalid cubic monomial")
            poly = parity_terms(poly,meter)
            witness = record["witness"]
            if witness is not None:
                if set(witness) != set(WITNESS_KEYS):
                    raise ValueError("incomplete witness keys")
                for value in witness.values():
                    meter.tick("input_witness_forms")
                    if type(value) is not int or value < 0 or value.bit_length() > nvars+1:
                        raise ValueError("invalid affine witness form")
                verify_witness(poly,witness,meter)
            elif affine_row(poly) is None:
                raise ValueError("nonlinear source needs a witness")
            cleaned.append(poly)
        meter.tick("tree_input_digest_bit_proxy", 1+sum(1+sum(max(1,x.bit_length()) for x in p) for p in cleaned))
        metadata.update(equations=len(cleaned), equation_digest=digest(cleaned),stage="affine_preprocessing")
        prep = preprocess(nvars,cleaned,meter)
        if prep is None:
            metadata["preprocessing"] = "inconsistent"
            return zero("inconsistent_preprocessing")
        metadata["preprocessing"] = dict(affine_rank=len(prep["rows"]),rows=list(prep["rows"]),
            free_variables=len(prep["variables"]),nonlinear_equations=len(prep["polynomials"]),
            passes=prep["passes"],remaining_variables=prep["variables"],polynomial_digest=digest(prep["polynomials"]))
        metadata["stage"] = "witness_transport"
        chosen = transport(records,cleaned,prep,meter)
        metadata["stage"] = "initial_factor_chart"
        tracked = tuple(restrict_row(1 << (i+1),prep["rows"],meter) for i in range(factor_width))
        live = set(prep["variables"])
        protected = sorted(i for i in live if i < factor_width)
        protected_mask = sum(1 << i for i in protected)
        meter.tick("tree_initial_chart_bit_proxy", 1+sum(max(1,r.bit_length()) for r in tracked)+len(live))
        assert all(not (r >> 1) & ~protected_mask for r in tracked)
        assert all(tracked[i] == 1 << (i+1) for i in protected)
        metadata["tracked_rows"] = list(tracked)
        metadata["stage"] = "source_affine_lists"
        meter.tick("tree_source_order_comparison_proxy", len(chosen)*max(1,len(chosen).bit_length()))
        ordered = sorted(chosen, key=lambda p:chosen[p]["source_index"],reverse=order=="descending")
        metadata["source_certificates"] = []
        leaves,leaf_scopes = [],[]
        for poly in ordered:
            origin = chosen[poly]
            terms,certificate = original_source_terms(poly,origin["witness"],meter,source=source)
            terms = coalesce(terms,meter)
            certificate.update(source_index=origin["source_index"],leaf_index=len(leaves),
                               normalized_pieces=[dict(rows=r,weight=1) for r in term_rows(terms,meter)])
            metadata["source_certificates"].append(certificate)
            leaves.append(terms)
            leaf_scopes.append(scope(terms,meter))
            if not terms:
                return zero("empty_source_list")
        metadata["stage"] = "tree_planning"
        plan = build_plan(leaf_scopes,live,factor_width,meter)
        metadata["tree_plan"] = plan

        def visit(node_id):
            item = plan["nodes"][node_id]
            event = dict(node_id=node_id,interval=[item["lo"],item["hi"]],children=item["children"],
                         private_order=list(item["private"]),protected_scope=plan["protected_scope"],
                         planned_boundary_scope=item["boundary_scope"],eliminations=[])
            if item["children"]:
                left,lp = visit(item["children"][0])
                if not left:
                    return (),profile((),meter)
                right,rp = visit(item["children"][1])
                if not right:
                    return (),profile((),meter)
                metadata.update(stage="tree_interface",active_node=node_id)
                overlap = interface_bound(left,right,meter)
                event.update(child_profiles=[lp,rp],interface=overlap)
                raw_ranks,raw_overlaps = Counter(),Counter()
                before = meter.work["term_products"]
                metadata["stage"] = "tree_join"

                def products():
                    for a in left:
                        for b in right:
                            term = multiply(a,b,meter)
                            meter.tick("tree_raw_pair_records")
                            if term is not None:
                                rank = len(term.rows)
                                raw_ranks[rank] += 1
                                raw_overlaps[len(a.rows)+len(b.rows)-rank] += 1
                            yield term

                terms = coalesce(products(),meter)
                event.update(raw_pairs=meter.work["term_products"]-before,
                             raw_consistent_pairs=sum(raw_ranks.values()),
                             raw_rank_histogram=[list(x) for x in sorted(raw_ranks.items())],
                             raw_overlap_histogram=[list(x) for x in sorted(raw_overlaps.items())])
                meter.tick("tree_raw_histogram_entries",len(raw_ranks)+len(raw_overlaps))
                raw_phi = 0
                if raw_ranks:
                    high = max(raw_ranks)
                    for rank,count in raw_ranks.items():
                        meter.tick("tree_raw_profile_bit_proxy",max(1,raw_phi.bit_length(),high-rank+count.bit_length())+1)
                        raw_phi += count << (high-rank)
                    observed = max(raw_overlaps)-min(raw_overlaps)
                    assert observed <= overlap["omega_upper"]
                else:
                    observed = 0
                event.update(raw_phi=raw_phi,observed_overlap_spread=observed)
                meter.tick("tree_ratio_integer_bit_proxy",
                           max(1,lp["phi"].bit_length(),rp["phi"].bit_length())+1)
                denom = lp["phi"]+rp["phi"]
            else:
                metadata.update(stage="tree_leaf",active_node=node_id)
                terms = leaves[item["lo"]] if item["hi"] > item["lo"] else (normalize(1,(),(),meter),)
                event.update(child_profiles=[],source_index=None if not leaves else chosen[ordered[item["lo"]]]["source_index"],
                             raw_pairs=0,raw_consistent_pairs=0)
                denom = None
            event["pre_projection_profile"] = profile(terms,meter)
            event["pre_projection_rows"] = term_rows(terms,meter)
            for variable in item["private"]:
                if not terms:
                    break
                metadata.update(stage="tree_private_elimination",active_node=node_id,active_variable=variable)
                terms = coalesce((eliminate(t,variable,meter) for t in terms),meter)
                meter.tick("tree_private_eliminations")
                event["eliminations"].append(dict(variable=variable,profile=profile(terms,meter),
                                                   output_rows=term_rows(terms,meter)))
            output_profile = profile(terms,meter)
            actual_scope = scope(terms,meter)
            meter.tick("tree_boundary_check_bit_proxy",max(1,actual_scope.bit_length(),item["boundary_scope"].bit_length()))
            assert not actual_scope & ~item["boundary_scope"]
            event.update(output_profile=output_profile,output_rows=term_rows(terms,meter),
                         output_scope=actual_scope,completed=True,
                         profile_ratio=None if denom is None else dict(numerator=output_profile["phi"],denominator=denom))
            meter.tick("tree_completed_nodes")
            trace.append(event)
            return terms,output_profile

        terms,_ = visit(plan["root"])
        if not terms:
            return zero("zero_subtree")
        metadata.update(stage="boundary_output")
        metadata.pop("active_node",None)
        metadata.pop("active_variable",None)
        rows = term_rows(terms,meter)
        meter.tick("boundary_output_terms",len(terms))
        boundary = dict(zero=False,live=protected,tracked_rows=list(tracked),
                        terms=[dict(rows=r,weight=1) for r in rows])
        return dict(metadata,status="complete",boundary=boundary,trace=trace,work=meter.work)
    except ResourceLimit as error:
        return dict(metadata,status="resource_limit",reason=str(error),trace=trace,work=meter.work)


def self_check():
    """Disclosed bounded local controls; no integer factorization calls."""
    from itertools import product
    from random import Random
    from quadratic_phase_compiler import affine_polynomial
    from rank_two_affine_compiler import polynomial_product

    def witnessed(w):
        m = Meter()
        f = {k:affine_polynomial(w[k]) for k in WITNESS_KEYS}
        p0 = parity_terms(polynomial_product(f["u0"],f["v0"],m)+f["ell0"],m)
        p1 = parity_terms(polynomial_product(f["u1"],f["v1"],m)+f["ell1"],m)
        p = parity_terms(p0+polynomial_product(f["L"],parity_terms(p0+p1,m),m),m)
        return dict(polynomial=p,witness=w)

    def val(poly,word):
        return sum((word & monomial)==monomial for monomial in poly)%2

    rng = Random(20261128)
    models = [(0,0,[]),(2,2,[]),(2,1,[]),
              (2,1,[dict(polynomial=(2,),witness=None)]),
              (2,2,[dict(polynomial=(0,),witness=None)])]
    for variables in range(1,5):
        for _ in range(8):
            records = [witnessed({k:rng.randrange(1 << (variables+1)) for k in WITNESS_KEYS})
                       for _ in range(rng.randrange(1,4))]
            models.append((variables,rng.randrange(variables+1),records))
    checks = Counter()
    last = None
    for variables,width,records in models:
        truth = Counter()
        for word in range(1 << variables):
            if all(not val(r["polynomial"],word) for r in records):
                truth[word & ((1 << width)-1)] ^= 1
        for order,source in product(("ascending","descending"),("disjoint","overlap")):
            result = contract(variables,records,factor_width=width,order=order,source=source)
            assert result["status"] == "complete",result
            boundary = result["boundary"]
            actual = Counter()
            if not boundary["zero"]:
                for bits in range(1 << len(boundary["live"])):
                    word = sum(((bits >> j)&1) << i for j,i in enumerate(boundary["live"]))
                    original = sum((((r >> 1 & word).bit_count()+(r&1))%2) << j
                                   for j,r in enumerate(boundary["tracked_rows"]))
                    value = sum(all(((r >> 1 & word).bit_count()+(r&1))%2==0 for r in t["rows"])
                                for t in boundary["terms"])%2
                    actual[original] ^= value
            assert all(actual[x]==truth[x] for x in range(1 << width))
            checks["completed_contracts"] += 1
            checks["literal_boundary_values"] += 1 << width
            if result.get("tree_plan"):
                owners = [v for n in result["tree_plan"]["nodes"] for v in n["private"]]
                assert len(owners)==len(set(owners))
                checks["plans"] += 1
            if len(result["trace"]) >= 3:
                last = (variables,width,records,result)
    assert last is not None
    variables,width,records,full = last
    for caps in (dict(max_steps=0),dict(max_variables=0),dict(max_equations=0),
                 dict(max_steps=full["work"]["steps"]-1)):
        capped = contract(variables,records,factor_width=width,source="overlap",order="descending",caps=caps)
        assert capped["status"]=="resource_limit" and "boundary" not in capped
        checks["resource_controls"] += 1
    return dict(status="pass",scope="bounded synthetic parity-boundary controls only",counts=dict(checks))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-check",action="store_true")
    args = parser.parse_args()
    if not args.self_check:
        parser.error("use --self-check; public factor trials require a separate declared driver")
    print(json.dumps(self_check(),sort_keys=True))
