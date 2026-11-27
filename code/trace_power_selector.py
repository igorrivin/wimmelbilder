#!/usr/bin/env python3
"""A bounded, sample-dependent two-probe relation selector and exact small checks.

Only the diagnostics receive prime factors. The public selector takes N and u.
No third-party modules or files outside this repository are needed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, isqrt
from pathlib import Path
import sys
from time import perf_counter

DECLARED_PAIRS = ((101, 157), (173, 211))
DECLARED_CONTROLS = ((77, 2), (91, 9), (91, 2), (143, 2), (65, 8), (85, 2))


def ratio(value):
    value = Fraction(value)
    return dict(numerator=value.numerator, denominator=value.denominator)


def trace_power_selector(N, u, *, max_input_bits=8192, max_modular_powers=2,
                         max_gcd_calls=3, max_modular_products=2):
    """Return a checked proper factor, positive original-u relation, or a miss.

    All necessary work is preflighted; a resource exit is inconclusive. The
    source gcd is retained before the power budget is consulted.
    """
    caps = (max_input_bits, max_modular_powers, max_gcd_calls, max_modular_products)
    if any(type(v) is not int for v in (N, u, *caps)):
        raise ValueError("integer inputs and caps required")
    if N < 3 or N % 2 == 0 or not 1 <= u < N:
        raise ValueError("odd N>=3 and a canonical source 1<=u<N required")
    if min(caps) < 0:
        raise ValueError("caps must be nonnegative")
    work = dict(modular_powers=0, modular_inversions=0, modular_products=0, gcd_calls=0)
    out = dict(N=N, u=u, factor=None, relation_exponent=None, probes=[], work=work,
               public_arguments_only=True,
               plan=dict(input_bits=N.bit_length(), power_exponent_bit_bound=N.bit_length(),
                         output_exponent_bit_bound=(N+2).bit_length(),
                         maximum_modular_powers=2, maximum_modular_products=2,
                         maximum_modular_inversions=1, maximum_gcd_calls=3))
    if N.bit_length() > max_input_bits:
        return dict(out, status="resource_limit", resource="max_input_bits")
    if max_gcd_calls < 1:
        return dict(out, status="resource_limit", resource="max_gcd_calls")
    raw = gcd(u, N)
    work["gcd_calls"] += 1
    out["raw_gcd"] = raw
    if 1 < raw < N:
        return dict(out, status="factor", route="raw_source", factor=raw)
    for required, allowed, name in ((2, max_modular_powers, "max_modular_powers"),
                                    (3, max_gcd_calls, "max_gcd_calls"),
                                    (2, max_modular_products, "max_modular_products")):
        if required > allowed:
            return dict(out, status="resource_limit", resource=name)
    z = pow(u, N, N)
    work["modular_powers"] += 1
    z_inverse = pow(z, -1, N)
    work["modular_inversions"] += 1
    w = (z + z_inverse) % N
    A = w + 2
    out.update(z=z, z_inverse=z_inverse, trace_representative=w, selected_A=A)
    value = pow(u, A-1, N)
    work["modular_powers"] += 1
    for channel, exponent in (("lower", A-1), ("upper", A+1)):
        if channel == "upper":
            square = u*u % N
            value = value*square % N
            work["modular_products"] += 2
        divisor = gcd(value-1, N)
        work["gcd_calls"] += 1
        out["probes"].append(dict(channel=channel, exponent=exponent,
                                  residue=value, gcd=divisor))
        if 1 < divisor < N:
            return dict(out, status="factor", route=channel, factor=divisor)
        if divisor == N:
            assert exponent > 0 and value == 1
            return dict(out, status="relation", route=channel, relation_exponent=exponent)
    return dict(out, status="miss", route="both_unit_gcds")


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def literal_order(x, prime):
    value = 1
    for k in range(1, prime):
        value = value*x % prime
        if value == 1:
            return k
    raise AssertionError("prime-field unit did not return to one")


def totient(n):
    return sum(gcd(k,n) == 1 for k in range(1,n+1))


def local_data(prime, cofactor):
    rows = []
    for x in range(1, prime):
        order = literal_order(x, prime)
        z = pow(x, cofactor, prime)
        trace = (z + pow(z, -1, prime)) % prime
        rows.append(dict(source=x, order=order, trace=trace, conditional_hit_count=0))
    fibers = Counter(r["trace"] for r in rows)
    assert max(fibers.values()) <= 2
    histogram = Counter(r["order"] for r in rows)
    divisor_rows = []
    S = Fraction(0)
    for d in range(1, prime):
        if (prime-1) % d == 0:
            phi = totient(d)
            assert histogram[d] == phi
            S += Fraction(phi,d)
            divisor_rows.append(dict(divisor=d, totient=phi, order_count=histogram[d]))
    assert sum(Fraction(1,r["order"]) for r in rows) == S
    assert S <= len(divisor_rows) and len(divisor_rows)**2 <= 4*(prime-1)
    return rows, fibers, divisor_rows, S


def fiber_model(p, q, *, max_local_prime=1000, max_unit_pairs=100000):
    """Exact finite diagnostic, with supplied factors explicitly separated.

    Every CRT unit pair is checked by both local-order conditions and direct
    global powering. No table or factor is used by trace_power_selector.
    """
    if any(type(v) is not int for v in (p,q,max_local_prime,max_unit_pairs)):
        raise ValueError("integer diagnostic inputs required")
    if not 3 <= p < q < 2*p or min(max_local_prime,max_unit_pairs) < 0:
        raise ValueError("balanced positive diagnostic inputs required")
    pair_count = (p-1)*(q-1)
    base = dict(p=p,q=q,N=p*q,unit_pairs=pair_count,
                diagnostic_factors_only=True,global_enumeration_performed=False)
    if q > max_local_prime:
        return dict(base,status="resource_limit",resource="max_local_prime")
    if pair_count > max_unit_pairs:
        return dict(base,status="resource_limit",resource="max_unit_pairs")
    assert trial_prime(p) and trial_prime(q)
    assert gcd(p,q-1) == gcd(q,p-1) == 1
    left, left_fibers, left_divisors, S_p = local_data(p,q)
    right, right_fibers, right_divisors, S_q = local_data(q,p)
    N = p*q
    pinverse = pow(p,-1,q)
    outcomes, patterns, joint_hits = Counter(), Counter(), Counter()
    selected_examples = {}
    digest = sha256()
    direct_global_checks = 0
    for row_p in left:
        x,d,t_p = row_p["source"],row_p["order"],row_p["trace"]
        for row_q in right:
            y,e,t_q = row_q["source"],row_q["order"],row_q["trace"]
            u = x + p*((y-x)*pinverse % q)
            w = t_p + p*((t_q-t_p)*pinverse % q)
            assert 0 <= w < N and 1 <= u < N
            A = w+2
            lower_p,upper_p = (A-1)%d == 0,(A+1)%d == 0
            lower_q,upper_q = (A-1)%e == 0,(A+1)%e == 0
            p_hit,q_hit = lower_p or upper_p,lower_q or upper_q
            row_p["conditional_hit_count"] += int(p_hit)
            row_q["conditional_hit_count"] += int(q_hit)
            bits = ''.join(str(int(v)) for v in (lower_p,upper_p,lower_q,upper_q))
            patterns[bits] += 1
            joint_hits[str(int(p_hit))+str(int(q_hit))] += 1
            expected_lower = (p if lower_p else 1)*(q if lower_q else 1)
            expected_upper = (p if upper_p else 1)*(q if upper_q else 1)
            if expected_lower != 1:
                category = "relation_lower" if expected_lower == N else "factor_lower"
            elif expected_upper != 1:
                category = "relation_upper" if expected_upper == N else "factor_upper"
            else:
                category = "miss"
            outcomes[category] += 1
            # Independent arithmetic path, with no multiplicative-order input.
            z = pow(u,N,N)
            assert (z + pow(z,-1,N)) % N == w
            lower = pow(u,A-1,N)
            upper = pow(u,A+1,N)
            assert gcd(lower-1,N) == expected_lower
            assert gcd(upper-1,N) == expected_upper
            # Direct trace identity also checks the exact simultaneous gate.
            at_A = lower*u % N
            trace_difference = (at_A+pow(at_A,-1,N)-u-pow(u,-1,N))%N
            assert trace_difference == pow(at_A,-1,N)*(lower-1)*(upper-1)%N
            assert (trace_difference == 0) == (p_hit and q_hit)
            digest.update(f'{u}:{w}:{lower}:{upper}:{expected_lower}:{expected_upper};'.encode())
            direct_global_checks += 1
            if category not in selected_examples:
                public = trace_power_selector(N,u)
                assert public["selected_A"] == A
                assert public["status"] == category.split('_')[0]
                if public["factor"] is not None:
                    assert 1 < public["factor"] < N and N%public["factor"] == 0
                if public["relation_exponent"] is not None:
                    assert pow(u,public["relation_exponent"],N) == 1
                selected_examples[category] = public
    for rows,other_prime,local_prime in ((left,q,p),(right,p,q)):
        for row in rows:
            d,t = row["order"],row["trace"]
            admissible = sum((t+local_prime*j+1)%d == 0 or
                             (t+local_prime*j+3)%d == 0 for j in range(other_prime))
            ceiling = (other_prime+d-1)//d
            assert admissible <= 2*ceiling
            assert row["conditional_hit_count"] <= 2*admissible <= 4*ceiling
            row.update(canonical_AP_length=other_prime,
                       admissible_AP_indices=admissible,
                       twice_admissible_bound=2*admissible,
                       four_ceiling_bound=4*ceiling)
    p_count = sum(row["conditional_hit_count"] for row in left)
    q_count = sum(row["conditional_hit_count"] for row in right)
    useful = pair_count-outcomes["miss"]
    assert useful == joint_hits["10"]+joint_hits["01"]+joint_hits["11"]
    B_p = Fraction(4*q, (p-1)*(q-1))*S_p + Fraction(4,q-1)
    B_q = Fraction(4*p, (p-1)*(q-1))*S_q + Fraction(4,p-1)
    assert Fraction(p_count,pair_count) <= B_p
    assert Fraction(q_count,pair_count) <= B_q
    assert Fraction(useful,pair_count) <= B_p+B_q
    raw_gcd_count = p+q-2
    raw_useful = Fraction(raw_gcd_count+useful,N-1)
    exact_raw_upper = Fraction(raw_gcd_count,N-1)+Fraction(pair_count,N-1)*(B_p+B_q)
    assert raw_useful <= exact_raw_upper
    assert raw_useful**2*(p-1) <= 32**2
    return dict(base,status="complete",global_enumeration_performed=True,
                local_p=left,local_q=right,
                trace_fibers_p=[dict(trace=t,count=c) for t,c in sorted(left_fibers.items())],
                trace_fibers_q=[dict(trace=t,count=c) for t,c in sorted(right_fibers.items())],
                divisors_p=left_divisors,divisors_q=right_divisors,
                S_p=ratio(S_p),S_q=ratio(S_q),
                exact_unit_outcomes=dict(sorted(outcomes.items())),
                channel_pattern_order=["lower_p","upper_p","lower_q","upper_q"],
                channel_patterns=dict(sorted(patterns.items())),
                joint_component_hits=dict(sorted(joint_hits.items())),
                simultaneous_trace_gates=joint_hits["11"],
                unit_useful_probability=ratio(Fraction(useful,pair_count)),
                raw_useful_probability=ratio(raw_useful),raw_gcd_count=raw_gcd_count,
                exact_p_hit_probability=ratio(Fraction(p_count,pair_count)),
                exact_q_hit_probability=ratio(Fraction(q_count,pair_count)),
                bound_p=ratio(B_p),bound_q=ratio(B_q),
                exact_raw_upper=ratio(exact_raw_upper),
                direct_global_pair_checks=direct_global_checks,
                transcript_sha256=digest.hexdigest(),
                selected_public_branch_examples=selected_examples,
                no_independence_of_probes_assumed=True)


def self_check():
    started = perf_counter()
    expected = ((48,50,72,57,"factor",7),(90,92,9,1,"relation",93),
                (69,71,23,1,"relation",72),(48,50,28,112,"miss",None),
                (0,2,8,57,"miss",None),(40,42,2,8,"miss",None))
    controls = []
    for (N,u),(w,A,lower,upper,status,value) in zip(DECLARED_CONTROLS,expected):
        row = trace_power_selector(N,u)
        assert row["trace_representative"] == w and row["selected_A"] == A
        assert [r["residue"] for r in row["probes"]] == [lower,upper]
        assert row["status"] == status
        if status == "factor":
            assert row["factor"] == value and N%value == 0
        elif status == "relation":
            assert row["relation_exponent"] == value and value > 0 and pow(u,value,N) == 1
        assert row["work"] == dict(modular_powers=2,modular_inversions=1,modular_products=2,gcd_calls=3)
        controls.append(row)
    resources = []
    for caps in (dict(max_input_bits=6),dict(max_modular_powers=1),
                 dict(max_gcd_calls=2),dict(max_modular_products=1)):
        row = trace_power_selector(91,2,**caps)
        assert row["status"] == "resource_limit" and row["work"]["modular_powers"] == 0
        resources.append(dict(inputs=caps,result=row))
    raw = trace_power_selector(91,7,max_modular_powers=0)
    assert raw["factor"] == 7 and raw["work"]["modular_powers"] == 0
    early = trace_power_selector(91,1)
    assert early["status"] == "relation" and early["route"] == "lower"
    assert early["work"]["modular_products"] == 0 and early["work"]["gcd_calls"] == 2
    diagnostic_caps = [fiber_model(101,157,max_local_prime=100),
                       fiber_model(101,157,max_unit_pairs=100)]
    assert all(r["status"] == "resource_limit" and not r["global_enumeration_performed"]
               for r in diagnostic_caps)
    malformed = []
    for N,u in ((2,1),(91,0),(91,91),(91,True)):
        try:
            trace_power_selector(N,u)
        except ValueError as exc:
            malformed.append(dict(N=N,u=u,error=str(exc)))
        else:
            raise AssertionError("malformed input accepted")
    models = [fiber_model(p,q) for p,q in DECLARED_PAIRS]
    return dict(all_passed=True,source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                declaration=dict(pairs=[list(t) for t in DECLARED_PAIRS],
                                 chosen_controls=[list(t) for t in DECLARED_CONTROLS],
                                 optional_509_521_model_run=False,
                                 complete_unit_enumerations_not_statistical_samples=True,
                                 no_large_input_benchmark=True),
                controls=controls,resource_controls=resources,raw_factor_control=raw,
                early_relation_control=early,diagnostic_cap_controls=diagnostic_caps,
                malformed_controls=malformed,models=models,
                summary=dict(complete_unit_pairs=sum(r["unit_pairs"] for r in models),
                             direct_global_pair_checks=sum(r["direct_global_pair_checks"] for r in models),
                             conditional_source_rows=sum(len(r["local_p"])+len(r["local_q"]) for r in models),
                             chosen_public_controls=len(controls),
                             elapsed_seconds=perf_counter()-started,
                             python_version=sys.version.split()[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command",choices=("check","select"))
    parser.add_argument("--N",type=int)
    parser.add_argument("--u",type=int)
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    if args.command == "select":
        if args.N is None or args.u is None:
            parser.error("select requires --N and --u")
        result = trace_power_selector(args.N,args.u)
    else:
        result = self_check()
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,indent=2)+"\n")
    if args.command == "check":
        print(json.dumps(dict(all_passed=result["all_passed"],**result["summary"])))
    else:
        print(json.dumps(result))


if __name__ == "__main__":
    main()
