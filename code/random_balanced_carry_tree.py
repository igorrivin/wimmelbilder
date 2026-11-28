#!/usr/bin/env python3
"""Exact capped middle-third random carry tree with a public seed ledger.

Frozen algebra helpers and the initial chart are reused without mutation.
Only interval cuts are randomized; private IDs are always summed in
increasing order. A cap supplies the partial plan and no boundary.
"""
from collections import Counter
from random import Random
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


from balanced_carry_tree import profile, term_rows, coordinate_trace, interface_bound


def new_random_ledger(seed):
    return dict(seed=seed,prng="random.Random",draw_method="getrandbits",
                bit_rule="(K-1).bit_length(); rejection of values >= K",
                status="not_started",leaf_count=None,proposal_limit=None,
                actual_proposals=0,actual_random_bits=0,rejections=0,
                accepted_random_cuts=0,forced_cuts=0,cuts=[])


def new_plan():
    return dict(status="not_started",stage="not_started",complete=False,
                root=None,nodes=[],occurrences=[],active_node=None)


def initialize_budget(leaves, ledger, meter):
    if ledger["leaf_count"] is not None:
        if ledger["leaf_count"] != leaves:
            raise ValueError("random budget already bound to another leaf count")
        return
    ledger["leaf_count"] = leaves
    meter.tick("random_budget_integer_bit_proxy",max(1,leaves.bit_length())+3)
    ledger["proposal_limit"] = (4*max(1,leaves-1)-1).bit_length()


def lower_bound(positions, target, meter):
    """Charged binary search; no clipping of global first/last extrema."""
    low,high = 0,len(positions)
    while low < high:
        meter.tick("random_occurrence_search_tests")
        meter.tick("random_occurrence_search_bit_proxy",
                   max(1,target.bit_length(),len(positions).bit_length()))
        mid = (low+high)//2
        if positions[mid] < target:
            low = mid+1
        else:
            high = mid
    return low


def local_statistics(occurrences, lo, hi, lower, upper, cut_record, meter):
    """Acquire the exact conditional crossing numerator before sampling."""
    cut_record.update(local_statistics_complete=False,local_occurrences=[],crossing_numerator=0,
                      private_crossing_numerator=0,protected_crossing_numerator=0)
    for item in occurrences:
        meter.tick("random_local_variable_visits")
        positions = item["positions"]
        begin = lower_bound(positions,lo,meter)
        end = lower_bound(positions,hi,meter)
        if begin == end:
            continue
        first,last = positions[begin],positions[end-1]
        meter.tick("random_local_interval_bit_proxy",8*max(1,hi.bit_length()))
        numerator = max(0,min(upper,last)-max(lower,first+1)+1)
        entry = dict(variable=item["variable"],first=first,last=last,
                     count=end-begin,crossing_cut_count=numerator,
                     protected=item["protected"])
        cut_record["local_occurrences"].append(entry)
        for key in ("crossing_numerator",
                    "protected_crossing_numerator" if item["protected"] else "private_crossing_numerator"):
            meter.tick("random_crossing_sum_bit_proxy",
                       max(1,cut_record[key].bit_length(),numerator.bit_length())+1)
            cut_record[key] += numerator
    cut_record["crossing_denominator"] = upper-lower+1
    cut_record["local_statistics_complete"] = True


def sample_cut(cut_record, ledger, getrandbits, meter):
    """Draw from one recorded interval; injection is only a helper-test API.

Charges occur before a draw. Once a draw happens it is recorded before
any further cap check, so actual proposals never disappear from a cap.
"""
    count = cut_record["choices"]
    if count == 1:
        meter.tick("random_forced_cut_records")
        cut_record.update(status="accepted_forced",accepted_cut=cut_record["lower"])
        ledger["forced_cuts"] += 1
        return cut_record["lower"]
    width = (count-1).bit_length()
    for attempt in range(ledger["proposal_limit"]):
        cut_record.update(status="before_proposal",pending_attempt=attempt+1)
        meter.tick("random_proposal_attempts")
        meter.tick("random_proposal_bit_proxy",width)
        meter.tick("random_proposal_record_bit_proxy",
                   width+max(1,ledger["proposal_limit"].bit_length())+3)
        value = getrandbits(width)
        if type(value) is not int or not 0 <= value < (1 << width):
            raise ValueError("bit source returned a value outside its requested width")
        accepted = value < count
        cut_record["proposals"].append(dict(attempt=attempt+1,bits=width,value=value,
                                            accepted=accepted))
        ledger["actual_proposals"] += 1
        ledger["actual_random_bits"] += width
        cut_record["pending_attempt"] = None
        if accepted:
            answer = cut_record["lower"]+value
            cut_record.update(status="accepted_random",accepted_cut=answer)
            ledger["accepted_random_cuts"] += 1
            return answer
        ledger["rejections"] += 1
        cut_record["status"] = "rejected"
    cut_record["status"] = "proposal_limit"
    raise ResourceLimit("random_cut_proposals")


def build_plan(leaf_scopes, live, factor_width, meter, *, seed,
               plan=None, random_ledger=None, getrandbits=None):
    """Public random interval plan, retaining partial state on any cap.

The contract entry point never passes getrandbits. Independent primitive
tests may supply it to force rejection/cap paths without changing the RNG.
"""
    if type(seed) is not int:
        raise ValueError("integer seed required")
    plan = new_plan() if plan is None else plan
    ledger = new_random_ledger(seed) if random_ledger is None else random_ledger
    if ledger["seed"] != seed:
        raise ValueError("seed mismatch")
    if random_ledger is None:
        plan["random_ledger"] = ledger
    plan.update(status="planning",stage="budget",leaf_count=len(leaf_scopes))
    ledger["status"] = "planning"
    try:
        initialize_budget(len(leaf_scopes),ledger,meter)
        plan["stage"] = "seed_initialization"
        meter.tick("random_seed_bit_proxy",max(1,seed.bit_length()))
        if getrandbits is None:
            getrandbits = Random(seed).getrandbits
        else:
            ledger["prng"] = "injected_helper_test_source"
        plan["stage"] = "occurrence_acquisition"
        live = sorted(live)
        meter.tick("random_live_sort_comparison_proxy",len(live)*max(1,len(live).bit_length()))
        live_mask,protected_mask = 0,0
        by_variable = {}
        for variable in live:
            meter.tick("random_live_mask_bit_proxy",variable+1)
            live_mask |= 1 << variable
            if variable < factor_width:
                protected_mask |= 1 << variable
            item = dict(variable=variable,positions=[],first=None,last=None,owner=None,
                        protected=variable < factor_width)
            by_variable[variable] = item
            plan["occurrences"].append(item)
        plan.update(live_scope=live_mask,protected_scope=protected_mask,
                    empty_identity_root=not leaf_scopes)
        for index,mask in enumerate(leaf_scopes):
            meter.tick("random_incidence_mask_bit_proxy",max(1,mask.bit_length(),live_mask.bit_length()))
            if mask & ~live_mask:
                raise ValueError("source scope contains a nonlive coordinate")
            remaining = mask
            while remaining:
                meter.tick("random_incidence_bit_proxy",max(1,remaining.bit_length()))
                bit = remaining & -remaining
                variable = bit.bit_length()-1
                meter.tick("random_occurrence_record_bit_proxy",
                           max(1,index.bit_length())+max(1,variable.bit_length()))
                item = by_variable[variable]
                item["positions"].append(index)
                if item["first"] is None:
                    item["first"] = index
                item["last"] = index
                remaining ^= bit

        nodes = plan["nodes"]

        def node(lo,hi,parent=None):
            node_id = len(nodes)
            item = dict(id=node_id,lo=lo,hi=hi,children=[],private=[],union_scope=0,
                        stage="creating",complete=False)
            nodes.append(item)
            if parent is None:
                plan["root"] = node_id
            else:
                nodes[parent]["children"].append(node_id)
            plan.update(active_node=node_id,stage="interval_creation")
            meter.tick("random_plan_node_bit_proxy",4*max(1,hi.bit_length())+1)
            if hi-lo > 1:
                length = hi-lo
                meter.tick("random_cut_range_bit_proxy",6*max(1,length.bit_length(),lo.bit_length()))
                relative_lower,relative_upper = (length+2)//3,(2*length)//3
                lower,upper = lo+relative_lower,lo+relative_upper
                cut = dict(id=len(ledger["cuts"]),node_id=node_id,lo=lo,hi=hi,
                           lower=lower,upper=upper,relative_lower=relative_lower,
                           relative_upper=relative_upper,choices=upper-lower+1,
                           bits=(upper-lower).bit_length(),proposal_limit=ledger["proposal_limit"],
                           proposals=[],accepted_cut=None,status="local_statistics")
                ledger["cuts"].append(cut)
                item["cut_id"] = cut["id"]
                item["stage"] = "local_statistics"
                plan["stage"] = "local_statistics"
                local_statistics(plan["occurrences"],lo,hi,lower,upper,cut,meter)
                item["stage"] = "sampling"
                plan["stage"] = "sampling"
                middle = sample_cut(cut,ledger,getrandbits,meter)
                item["middle"] = middle
                item["stage"] = "realized_crossings"
                plan["stage"] = "realized_crossings"
                cut.update(realized_crossings_complete=False,shared_at_cut=0,
                           shared_private_at_cut=0,shared_protected_at_cut=0)
                for entry in cut["local_occurrences"]:
                    meter.tick("random_realized_crossing_bit_proxy",2*max(1,hi.bit_length()))
                    crosses = entry["first"] < middle <= entry["last"]
                    entry["crosses"] = crosses
                    cut["shared_at_cut"] += int(crosses)
                    cut["shared_protected_at_cut" if entry["protected"] else "shared_private_at_cut"] += int(crosses)
                cut["realized_crossings_complete"] = True
                item["stage"] = "children"
                plan["stage"] = "children"
                left,right = node(lo,middle,node_id),node(middle,hi,node_id)
                plan["active_node"] = node_id
                lm,rm = nodes[left]["union_scope"],nodes[right]["union_scope"]
                meter.tick("random_plan_scope_bit_proxy",max(1,lm.bit_length(),rm.bit_length()))
                item["union_scope"] = lm | rm
            elif hi-lo == 1:
                item["union_scope"] = leaf_scopes[lo]
            item["stage"] = "interval_complete"
            return node_id

        root = node(0,len(leaf_scopes))
        plan["stage"] = "private_ownership"
        for item in plan["occurrences"]:
            meter.tick("random_owner_records")
            if item["protected"]:
                continue
            owner = root
            if item["positions"]:
                while nodes[owner]["children"]:
                    meter.tick("random_lca_bit_proxy",3*max(1,len(leaf_scopes).bit_length()))
                    left,right = nodes[owner]["children"]
                    middle = nodes[owner]["middle"]
                    if item["last"] < middle:
                        owner = left
                    elif item["first"] >= middle:
                        owner = right
                    else:
                        break
            item["owner"] = owner
            nodes[owner]["private"].append(item["variable"])
        plan["stage"] = "boundary_domains"
        for item in reversed(nodes):
            plan["active_node"] = item["id"]
            eliminated = 0
            for child in item["children"]:
                meter.tick("random_plan_scope_bit_proxy",max(1,nodes[child]["eliminated_scope"].bit_length()))
                eliminated |= nodes[child]["eliminated_scope"]
            for variable in item["private"]:
                meter.tick("random_plan_scope_bit_proxy",variable+1)
                eliminated |= 1 << variable
            meter.tick("random_plan_scope_bit_proxy",max(1,live_mask.bit_length()))
            item["eliminated_scope"] = eliminated
            item["boundary_scope"] = (item["union_scope"]|protected_mask)&~eliminated
            item.update(stage="complete",complete=True)
        assert nodes[root]["eliminated_scope"] == live_mask & ~protected_mask
        assert nodes[root]["boundary_scope"] == protected_mask
        plan.update(status="complete",stage="complete",complete=True,active_node=None)
        ledger["status"] = "plan_complete"
        return plan
    except ResourceLimit as error:
        plan.update(status="resource_limit",reason=str(error),complete=False)
        ledger.update(status="resource_limit",reason=str(error))
        raise


def contract(nvars, records, *, factor_width, seed, order="ascending", source="disjoint", caps=None):
    if type(nvars) is not int or nvars < 0:
        raise ValueError("nonnegative variable count required")
    if order not in ("ascending", "descending"):
        raise ValueError("unknown source order")
    if source not in ("disjoint", "overlap"):
        raise ValueError("unknown four-piece source")
    if type(factor_width) is not int or not 0 <= factor_width <= nvars:
        raise ValueError("invalid public factor width")
    if type(seed) is not int:
        raise ValueError("integer seed required")
    meter = Meter(caps)
    trace = []
    metadata = dict(variables=nvars, factor_width=factor_width, order=order, source=source,
                    caps=meter.caps, stage="input", coefficient_ring="F2",
                    variant="random_balanced_contiguous_source_tree", hull_trace=meter.hull_trace,
                    seed=seed, random_ledger=new_random_ledger(seed), tree_plan=new_plan(),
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
        initialize_budget(len(prep["polynomials"]), metadata["random_ledger"], meter)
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
        plan = build_plan(leaf_scopes,live,factor_width,meter,seed=seed,
                          plan=metadata["tree_plan"],random_ledger=metadata["random_ledger"])
        metadata["tree_plan"] = plan

        def visit(node_id):
            item = plan["nodes"][node_id]
            event = dict(node_id=node_id,interval=[item["lo"],item["hi"]],children=item["children"],
                         cut_id=item.get("cut_id"),
                         private_order=list(item["private"]),protected_scope=plan["protected_scope"],
                         planned_boundary_scope=item["boundary_scope"],eliminations=[],
                         completed=False,stage="children" if item["children"] else "leaf")
            metadata["active_event"] = event
            if item["children"]:
                left,lp = visit(item["children"][0])
                if not left:
                    return (),profile((),meter)
                right,rp = visit(item["children"][1])
                if not right:
                    return (),profile((),meter)
                metadata["active_event"] = event
                event.update(stage="interface",child_profiles=[lp,rp])
                metadata.update(stage="tree_interface",active_node=node_id)
                overlap = interface_bound(left,right,meter)
                event.update(child_profiles=[lp,rp],interface=overlap)
                raw_ranks,raw_overlaps = Counter(),Counter()
                event["raw_progress"] = dict(pairs_completed=0,consistent=0,
                                             rank_counts={},overlap_counts={})
                before = meter.work["term_products"]
                metadata["stage"] = "tree_join"
                event["stage"] = "join"

                def products():
                    for a in left:
                        for b in right:
                            term = multiply(a,b,meter)
                            event["raw_progress"]["pairs_completed"] += 1
                            if term is not None:
                                rank = len(term.rows)
                                overlap = len(a.rows)+len(b.rows)-rank
                                raw_ranks[rank] += 1
                                raw_overlaps[overlap] += 1
                                event["raw_progress"]["rank_counts"][str(rank)] = raw_ranks[rank]
                                event["raw_progress"]["overlap_counts"][str(overlap)] = raw_overlaps[overlap]
                                event["raw_progress"]["consistent"] += 1
                                meter.tick("random_raw_histogram_key_bit_proxy",
                                           max(1,rank.bit_length(),overlap.bit_length()))
                            meter.tick("tree_raw_pair_records")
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
                event.update(stage="private_elimination",active_variable=variable)
                terms = coalesce((eliminate(t,variable,meter) for t in terms),meter)
                meter.tick("tree_private_eliminations")
                event["eliminations"].append(dict(variable=variable,profile=profile(terms,meter),
                                                   output_rows=term_rows(terms,meter)))
            output_profile = profile(terms,meter)
            event["stage"] = "output"
            actual_scope = scope(terms,meter)
            meter.tick("tree_boundary_check_bit_proxy",max(1,actual_scope.bit_length(),item["boundary_scope"].bit_length()))
            assert not actual_scope & ~item["boundary_scope"]
            if denom is not None:
                meter.tick("random_term_ratio_bit_proxy",max(1,lp["terms"].bit_length(),rp["terms"].bit_length())+1)
            event.update(output_profile=output_profile,output_rows=term_rows(terms,meter),
                         output_scope=actual_scope,
                         profile_ratio=None if denom is None else dict(numerator=output_profile["phi"],denominator=denom),
                         term_ratio=None if denom is None else dict(numerator=len(terms),
                             denominator=lp["terms"]+rp["terms"]))
            meter.tick("tree_completed_nodes")
            event.update(stage="complete",completed=True)
            event.pop("active_variable",None)
            trace.append(event)
            metadata.pop("active_event",None)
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

