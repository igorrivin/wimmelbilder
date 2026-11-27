#!/usr/bin/env python3
"""Finite diagnostic checks of conditional relation completion.

This supplies cyclic-group orders to an adversary. It does not implement
a public relation finder and is not used by the large order-stream trials.
Only Python's standard library is required.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial, gcd, lcm
from pathlib import Path
import json


def factors(value):
    out = {}; d = 2
    while d * d <= value:
        while value % d == 0:
            out[d] = out.get(d, 0) + 1
            value //= d
        d += 1
    if value > 1:
        out[value] = out.get(value, 0) + 1
    return out


def rat(value):
    value = Fraction(value)
    return [value.numerator, value.denominator]


def small_primary_completion(n, B):
    bound = 2**n - 1
    C = 1; powers = []
    for r in range(2, B + 1):
        if factors(r) != {r: 1}:
            continue
        power = 1
        while power * r <= bound:
            power *= r
        C *= power; powers.append([r, power])
    return C, powers


def single_model(a, b, B):
    n = max(a, b).bit_length(); common = lcm(a, b)
    fa, fb, fc = factors(a), factors(b), factors(common)
    C = factorial(B)**n
    optimized, powers = small_primary_completion(n, B)
    rows = []; events = {(side, r): 0 for side, f in enumerate((fa, fb)) for r in f if r > B}
    for i in range(a):
        for j in range(b):
            bad = False
            for side, r in events:
                failed = (i if side == 0 else j) % r == 0
                events[side, r] += failed; bad |= failed
            M = lcm(a // gcd(a, i), b // gcd(b, j))
            assert M > 0 and M * i % a == M * j % b == 0
            complete = M * C % common == 0
            assert complete == (M * optimized % common == 0)
            assert bad or complete
            rows.append((bad, complete, i, j))
    total = a * b
    bad_count = sum(row[0] for row in rows)
    failed = sum(not row[1] for row in rows)
    good = Fraction(1); refined_good = Fraction(1)
    for side, r in events:
        assert events[side, r] == total // r
        good *= 1 - Fraction(1, r)
    for r, e in fc.items():
        if r > B:
            c = int(fa.get(r, 0) == e) + int(fb.get(r, 0) == e)
            refined_good *= 1 - Fraction(1, r**c)
    assert Fraction(bad_count, total) == 1 - good
    assert Fraction(failed, total) == 1 - refined_good
    assert Fraction(bad_count, total) <= sum((Fraction(1, r) for _, r in events), Fraction(0)) <= Fraction(2*n, B)
    # A deliberately adverse acquisition event: all bad points first.
    accepted_good = completed = 0
    for size, row in enumerate(sorted(rows, key=lambda x: not x[0]), 1):
        accepted_good += not row[0]; completed += row[1]
        assert accepted_good == max(0, size - bad_count)
        assert completed >= size - bad_count
        assert Fraction(completed, total) >= Fraction(size, total) - Fraction(2*n, B)
    return dict(a=a, b=b, B=B, n=n, population=total, coordinate_bad=bad_count,
                exact_completion_failures=failed, coordinate_bad_probability=rat(1-good),
                refined_bad_probability=rat(1-refined_good), adversarial_prefix_checks=total,
                factorial_completion_bits=C.bit_length(), optimized_completion_bits=optimized.bit_length(),
                optimized_prime_powers=powers)


def batch_model(p, q, tau):
    assert factors(p) == {p: 1} and factors(q) == {q: 1} and p != q
    N = p*q; a=p-1; b=q-1; n=N.bit_length(); lam=lcm(a,b); total=a*b
    K=(tau.numerator*total+tau.denominator-1)//tau.denominator
    actual_tau=Fraction(K,total)
    B=(2*tau.denominator+tau.numerator-1)//tau.numerator
    t=(4*n-1).bit_length(); C,powers=small_primary_completion(n,B)
    large={r:r**e for r,e in factors(lam).items() if r>B}
    rows=[(lcm(a//gcd(a,i),b//gcd(b,j)),i,j) for i in range(a) for j in range(b)]
    distributions=[{1:Fraction(1)}]; cached={}; states_checked=0; transitions_checked=0
    conditional_records=[]
    for step in range(t):
        next_distribution=defaultdict(Fraction)
        for current,mass in distributions[-1].items():
            if current not in cached:
                missing=[(r,power) for r,power in large.items() if current%power]
                # Secret group parameters are used ONLY to create an adverse
                # diagnostic acquisition subset, never as a proposed algorithm.
                selected=sorted(rows,key=lambda row:(-sum(row[0]%power!=0 for r,power in missing),row))[:K]
                counts=Counter(lcm(current,row[0]) for row in selected)
                bounds=[]
                for r,power in missing:
                    deficient=sum(row[0]%power!=0 for row in selected)
                    conditional=Fraction(deficient,K)
                    assert conditional<=Fraction(1,r)/actual_tau<=Fraction(1,2)
                    bounds.append(dict(prime=r,conditional_deficiency=rat(conditional)))
                cached[current]=counts
                conditional_records.append(dict(current_lcm=current,accepted_points=K,missing_prime_bounds=bounds))
                states_checked+=1;transitions_checked+=len(rows)
            for following,count in cached[current].items():
                next_distribution[following]+=mass*Fraction(count,K)
        assert sum(next_distribution.values())==1
        for r,power in large.items():
            assert sum(mass for M,mass in next_distribution.items() if M%power)<=Fraction(1,2**(step+1))
        distributions.append(dict(next_distribution))
    failure=sum(mass for M,mass in distributions[-1].items() if M*C%lam)
    assert failure<=Fraction(len(large),2**t)<=Fraction(2*n,2**t)<=Fraction(1,2)
    return dict(N=N,p=p,q=q,n=n,tau_promised=rat(tau),tau_actual=rat(actual_tau),
                accepted_per_state=K,population=total,B=B,accepted_relation_count=t,
                expected_raw_acquisition_attempts=rat(Fraction(t,1)/actual_tau),
                exact_final_failure=rat(failure),failure_bound=rat(Fraction(2*n,2**t)),
                primary_completion_bits=C.bit_length(),optimized_prime_powers=powers,
                hypothetical_relation_bit_bound=lam.bit_length(),
                arbitrary_relation_lcm_bit_bound=t*lam.bit_length(),
                adversarial_states_checked=states_checked,coordinates_inspected=transitions_checked,
                conditional_records=conditional_records,
                lcm_distributions=[[[M,*rat(mass)] for M,mass in sorted(d.items())] for d in distributions])


def main():
    singles=[single_model(*v) for v in [(12,20,3),(21,55,5),(35,77,5),(49,25,5),(343,25,5),
                                      (83,113,61),(97,101,31),(2,4,1),(7,1,3)]]
    batches=[batch_model(p,q,tau) for p,q,tau in
             [(23,29,Fraction(1,2)),(23,29,Fraction(2,3)),(11,23,Fraction(1,2)),
              (47,59,Fraction(1,2)),(7,11,Fraction(1))]]
    # Actual semiprime example refuting independent-goodness multiplication.
    N=145; units=[u for u in range(1,N) if gcd(u,N)==1]
    selected=[u for u in units if pow(u,4,N)==1]
    assert Fraction(len(selected),len(units))==Fraction(1,7)
    assert 4*factorial(3)**N.bit_length()%28!=0
    out=dict(all_passed=True,record_type='finite_diagnostic_relation_completion',
             public_relation_finder_implemented=False,single_models=singles,batch_models=batches,
             adverse_selection=dict(N=N,relation=4,condition='u^4=1 modN',accepted=len(selected),
                                    unit_population=len(units),probability=[1,7],B=3,full_annihilator=False),
             scope='Groups and factors supplied only for complete finite diagnostic checks; relation acquisition remains a premise.')
    dest=Path(__file__).resolve().parents[1]/'results'/'orders-completion-checks.json'
    dest.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(all_passed=True,single_coordinates=sum(r['population'] for r in singles),
        adversarial_prefixes=sum(r['adversarial_prefix_checks'] for r in singles),batch_models=len(batches),
        adaptive_states=sum(r['adversarial_states_checked'] for r in batches),
        batch_coordinates=sum(r['coordinates_inspected'] for r in batches))))


if __name__=='__main__':main()
