#!/usr/bin/env python3
"""Bounded coefficient feedback over Z/NZ, with no factors as algorithm inputs.

Requires python-flint (see requirements.txt).  The readout enumerates the complete
coefficient/within-block 2x2-minor family directly.  Historical measurements used
an optimized ratio/collision readout for the same family; their timings are not
measurements of this portable implementation.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations
import json
from math import comb, gcd, lcm
from pathlib import Path
from random import Random
import sys
from time import perf_counter

import flint
from flint import fmpz_mod_ctx, fmpz_mod_poly_ctx

HERE = Path(__file__).resolve().parent
POLICIES = ("first_two_power", "certified_mixed_character")
CONDUCTORS = ((2, 3), (3, 4))
SWEEP = ((2, 3), (3, 4), (3, 8))


def digest(value):
    return sha256(json.dumps(value, separators=(",", ":"), sort_keys=True).encode()).hexdigest()


def metadata():
    # Deliberately omit host, account, interpreter path and hardware identifiers.
    return dict(timestamp_utc=datetime.now(timezone.utc).isoformat(),
                python_version=sys.version.split()[0], python_flint=flint.__version__,
                flint_version=str(flint.__FLINT_VERSION__),
                flint_threads=getattr(flint.ctx, "threads", None),
                timing_scope="Fresh portable direct-minor replay; not historical timing")


def jacobi(a, n):
    """Jacobi symbol for positive odd n, by reciprocity."""
    if n <= 0 or n % 2 == 0:
        raise ValueError("positive odd denominator required")
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def bezout(a, b):
    """Return e,f with a*e-b*f=1 for coprime positive a,b."""
    old_r, new_r, old_s, new_s, old_t, new_t = a, b, 1, 0, 0, 1
    while new_r:
        q = old_r // new_r
        old_r, new_r = new_r, old_r - q * new_r
        old_s, new_s = new_s, old_s - q * new_s
        old_t, new_t = new_t, old_t - q * new_t
    if old_r != 1:
        raise ValueError("coprime inputs required")
    return old_s, -old_t


def preflight(N, r, s, c, *, max_input_bits=8192, max_period=64,
              max_cells=4096, max_minors=4096, max_native_powers=1):
    values = (N, r, s, c, max_input_bits, max_period, max_cells,
              max_minors, max_native_powers)
    if any(type(x) is not int for x in values):
        raise ValueError("integer inputs required")
    if N < 3 or N % 2 == 0 or min(r, s) < 1 or not 1 <= c < N:
        raise ValueError("odd N>=3, positive conductors, and 1<=c<N required")
    if min(values[4:]) < 0:
        raise ValueError("caps must be nonnegative")
    base = dict(N=N, r=r, s=s, c=c, factor=None, quotient_powers=0,
                public_arguments_only=True)
    if N.bit_length() > max_input_bits:
        return dict(base, status="resource_limit", resource="max_input_bits")
    raw = gcd(c, N)
    base["raw_seed_gcd"] = raw
    if 1 < raw < N:
        return dict(base, status="factor", route="raw_seed", factor=raw)
    g = gcd(r, s)
    L = r // g * s
    count = g * comb(r // g, 2) * comb(s // g, 2)
    plan = dict(period=L, matrix_cells=r*s, minor_count=count,
                full_readout_gcds=L+count, minor_products=2*count)
    base["plan"] = plan
    for value, cap, name in ((L, max_period, "max_period"),
                             (r*s, max_cells, "max_cells"),
                             (count, max_minors, "max_minors"),
                             (1, max_native_powers, "max_native_powers")):
        if value > cap:
            return dict(base, status="resource_limit", resource=name)
    if N < L:
        return dict(base, status="unsupported_range", route="N_below_period")
    return dict(base, status="ready")


def transport(N, r, s, c, coefficients):
    """Canonical rectangular fold using the Lean-proved transport recurrence."""
    L = lcm(r, s)
    if N < L or len(coefficients) != L or gcd(c, N) != 1:
        raise ValueError("unit twist and N>=period required")
    g = gcd(r, s)
    a, b = s // g, r // g
    e, f = bezout(a, b)
    u, v = pow(c, e, N), pow(c, f, N)
    scale = int(fmpz_mod_ctx(N)(v) ** (N // s))
    inverse = pow(v, -1, N)
    matrix = [[0] * s for _ in range(r)]
    mapping, updates = [], []
    products = 0
    for k, value in enumerate(coefficients):
        i, j = k % r, (N-k) % s
        mapping.append([k, i, j, k//r, (N-k)//s, scale])
        matrix[i][j] = value * scale % N
        products += 1
        if k+1 < L:
            mul_u, mul_inverse = (k+1) % r == 0, (N-k) % s == 0
            if mul_u:
                scale = scale * u % N
                products += 1
            if mul_inverse:
                scale = scale * inverse % N
                products += 1
            updates.append([k, mul_u, mul_inverse, scale])
    return dict(canonical_lift=dict(a=a, b=b, e=e, f=f, u=u, v=v),
                matrix=matrix, mapping=mapping, transport_scale_updates=updates,
                transport_inverse=inverse, transport_modular_products=products)


def literal_readout(N, r, s, coefficients, matrix):
    """Complete family, no inversions or division by pivots; global zeros allowed."""
    coefficient_gcds = [gcd(value, N) for value in coefficients]
    characters = [jacobi(value, N) for value in coefficients]
    minors = []
    g = gcd(r, s)
    for block in range(g):
        rows = range(block, r, g)
        columns = range((N-block) % g, s, g)
        for a, b in combinations(rows, 2):
            for x, y in combinations(columns, 2):
                value = (matrix[a][x]*matrix[b][y] - matrix[a][y]*matrix[b][x]) % N
                minors.append(dict(rows=[a,b], columns=[x,y], value=value, gcd=gcd(value,N)))
    witness = None
    for k, divisor in enumerate(coefficient_gcds):
        if 1 < divisor < N:
            witness = dict(kind="coefficient", index=k, value=coefficients[k], factor=divisor)
            break
    if witness is None:
        for minor in minors:
            if 1 < minor["gcd"] < N:
                witness = dict(kind="minor", **minor, factor=minor["gcd"])
                break
    return dict(status="factor" if witness else "no_factor",
                factor=witness["factor"] if witness else None, witness=witness,
                coefficient_gcds=coefficient_gcds, coefficient_characters=characters,
                coefficient_nonzero_mask=sum((v != 0) << k for k,v in enumerate(coefficients)),
                coefficient_unit_mask=sum((v == 1) << k for k,v in enumerate(coefficient_gcds)),
                character_counts={str(v):characters.count(v) for v in (-1,0,1)},
                minors=minors,
                minor_nonzero_mask=sum((m["value"] != 0) << k for k,m in enumerate(minors)),
                minor_unit_mask=sum((m["gcd"] == 1) << k for k,m in enumerate(minors)),
                gcd_calls=len(coefficients)+len(minors), jacobi_calls=len(coefficients),
                minor_products=2*len(minors), all_checks_completed=True)


def acquire(N, r, s, c, **caps):
    """Public bounded acquisition: inputs contain no factors or local tables."""
    start = perf_counter()
    plan = preflight(N, r, s, c, **caps)
    if plan["status"] != "ready":
        return plan
    L = plan["plan"]["period"]
    now = perf_counter()
    ctx = fmpz_mod_poly_ctx(N)
    X = ctx([0, 1])
    modulus = X**L-c
    context_seconds = perf_counter()-now
    now = perf_counter()
    polynomial = pow(X+1, N, modulus)
    power_seconds = perf_counter()-now
    now = perf_counter()
    endpoint = int(fmpz_mod_ctx(N)(c) ** (N//L))
    polynomial = (polynomial-1-ctx([0]*(N % L)+[endpoint])) % modulus
    coefficients = [int(polynomial[k]) for k in range(L)]
    conversion_seconds = perf_counter()-now
    now = perf_counter()
    moved = transport(N, r, s, c, coefficients)
    transport_seconds = perf_counter()-now
    now = perf_counter()
    readout = literal_readout(N, r, s, coefficients, moved["matrix"])
    readout_seconds = perf_counter()-now
    return dict(plan, status=readout["status"], factor=readout["factor"], quotient_powers=1,
                coefficients=coefficients, coefficient_sha256=digest(coefficients),
                **moved, endpoint_residue=endpoint, readout=readout,
                work=dict(native_polynomial_powers=1, working_degree=L,
                          residue_degree_bound=L-1,
                          reference_product_degree_bound=2*L-2,
                          native_internal_scratch_not_instrumented=True,
                          endpoint_scalar_powers=1, canonical_scalar_powers=2,
                          canonical_negative_exponents=sum(moved["canonical_lift"][k] < 0 for k in ("e","f")),
                          transport_scalar_powers=1, transport_inversions=1,
                          transport_products=moved["transport_modular_products"],
                          readout_gcds=readout["gcd_calls"], minor_products=readout["minor_products"],
                          readout_jacobi_calls=L),
                timings=dict(context_seconds=context_seconds, native_power_seconds=power_seconds,
                             conversion_seconds=conversion_seconds, transport_seconds=transport_seconds,
                             direct_readout_seconds=readout_seconds, total_seconds=perf_counter()-start))


class AcquisitionPool:
    """Cache only identical public arguments; count each new quotient once."""
    def __init__(self, max_acquisitions=96, **caps):
        if type(max_acquisitions) is not int or max_acquisitions < 0:
            raise ValueError("nonnegative pool cap required")
        self.cap, self.caps = max_acquisitions, caps
        self.records, self.index, self.hits = [], {}, 0

    def acquire(self, N, r, s, c):
        key = (N, r, s, c)
        if key in self.index:
            self.hits += 1
            i = self.index[key]
            return i, self.records[i], True
        if len(self.records) >= self.cap:
            return None, dict(status="resource_limit", resource="pool_cap", factor=None, quotient_powers=0), False
        row = acquire(N, r, s, c, **self.caps)
        i = len(self.records)
        self.index[key] = i
        self.records.append(row)
        return i, row, False


def feedback_trial(N, r, s, c, policy, pool=None, *, horizon=3, max_horizon=3):
    """One retained-source trajectory; restart callers supply a fresh raw seed."""
    if policy not in POLICIES or type(horizon) is not int or horizon < 0:
        raise ValueError("declared policy and nonnegative horizon required")
    if type(max_horizon) is not int or max_horizon < 0:
        raise ValueError("nonnegative horizon cap required")
    if type(N) is not int or N < 3 or N%2 == 0 or not 1 <= c < N:
        raise ValueError("odd N>=3 and 1<=c<N required")
    out = dict(N=N,r=r,s=s,initial_source=c,policy=policy,horizon=horizon,steps=[],updates=[],
               logical_readouts=0,new_quotient_powers=0,cache_hits=0,factor=None,
               public_arguments_only=True)
    if horizon > max_horizon:
        return dict(out,status="resource_limit",resource="max_horizon")
    if horizon == 0:
        return dict(out,status="horizon_exhausted",route="zero_horizon")
    raw = gcd(c,N)
    out["raw_gcd"] = raw
    if 1 < raw < N:
        return dict(out,status="factor",route="raw_seed",factor=raw)
    if pool is None:
        pool = AcquisitionPool(max_acquisitions=horizon)
    seen = {}
    L = lcm(r,s)
    for step in range(horizon):
        seen[c] = step
        index,row,hit = pool.acquire(N,r,s,c)
        out["steps"].append(dict(source=c,acquisition_index=index,cache_hit=hit,
                                 status=row["status"],factor=row["factor"]))
        out["logical_readouts"] += row["quotient_powers"]
        out["new_quotient_powers"] += 0 if hit else row["quotient_powers"]
        out["cache_hits"] += int(hit)
        if row["factor"] is not None:
            return dict(out,status="factor",route="readout",factor=row["factor"])
        if row["status"] != "no_factor":
            return dict(out,status=row["status"],route="acquisition_abort")
        coeff,readout = row["coefficients"],row["readout"]
        units = [k for k,d in enumerate(readout["coefficient_gcds"]) if d == 1]
        if len(units) < 2:
            out["updates"].append(dict(from_source=c,indices=units,next_source=c,route="identity_insufficient_units"))
            return dict(out,status="cycle_exhausted",route="identity",cycle_start=step,cycle_length=1)
        i,j = units[:2]
        exponent = L
        signs = readout["coefficient_characters"]
        if policy == "certified_mixed_character":
            opposite = [k for k in units if signs[k] != signs[i]]
            if opposite:
                j,exponent = opposite[0],1
        inverse = pow(coeff[j],-1,N)
        ratio = coeff[i]*inverse%N
        ratio_power = pow(ratio,exponent,N)
        following = c*ratio_power%N
        before,after = jacobi(c,N),jacobi(following,N)
        if exponent == 1 and before != -after:
            raise AssertionError("Jacobi flip identity failed")
        out["updates"].append(dict(from_source=c,indices=[i,j],exponent=exponent,
                                  numerator=coeff[i],denominator=coeff[j],inverse=inverse,
                                  ratio=ratio,ratio_power=ratio_power,next_source=following,
                                  selected_characters=[signs[i],signs[j]],source_character=before,
                                  next_character=after,certified_character_flip=exponent==1,
                                  scalar_inversions=1,scalar_power_calls=1,scalar_products=2))
        if following in seen:
            return dict(out,status="cycle_exhausted",route="observed_cycle",
                        cycle_start=seen[following],cycle_length=step+1-seen[following])
        c = following
    return dict(out,status="horizon_exhausted",route="declared_horizon")


def plain_power(N,L,c):
    """Independent bounded plain-list power for the smoke checks only."""
    def multiply(a,b):
        out = [0]*L
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                k = i+j
                out[k%L] = (out[k%L]+x*y*(c if k>=L else 1))%N
        return out
    result = [1]+[0]*(L-1)
    base = [0]*L
    base[0] = 1
    if L == 1:
        base[0] = (1+c)%N
    else:
        base[1] = 1
    power = N
    while power:
        if power&1:
            result = multiply(result,base)
        power >>= 1
        if power:
            base = multiply(base,base)
    result[0] = (result[0]-1)%N
    result[N%L] = (result[N%L]-pow(c,N//L,N))%N
    return result


def smoke():
    cases = [(35,2,3,1),(35,2,3,2),(91,2,3,2),(101,2,3,2),(49,2,3,2),
             (77,3,4,2),(143,3,4,2),(221,3,8,2),(91,3,3,2),(91,2,4,2),(35,3,2,2)]
    checks = []
    for N,r,s,c in cases:
        row = acquire(N,r,s,c)
        L = lcm(r,s)
        literal = [0]*L
        for k in range(1,N):
            literal[k%L] = (literal[k%L]+comb(N,k)*pow(c,k//L,N))%N
        assert row["coefficients"] == literal == plain_power(N,L,c)
        lift = row["canonical_lift"]
        for k,i,j,a,b,scale in row["mapping"]:
            assert scale == pow(lift["u"],a,N)*pow(lift["v"],b,N)%N
            assert row["matrix"][i][j] == literal[k]*scale%N
        if row["factor"] is not None:
            assert 1 < row["factor"] < N and N%row["factor"] == 0
        checks.append(dict(N=N,r=r,s=s,c=c,status=row["status"],factor=row["factor"],
                           coefficient_sha256=row["coefficient_sha256"]))
    strict = acquire(91,2,3,2)
    assert all(d in (1,91) for d in strict["readout"]["coefficient_gcds"])
    assert strict["readout"]["witness"]["kind"] == "minor" and strict["factor"] == 7
    zero_controls = []
    for matrix in ([[1,4,11],[1,1,1]], [[0,1,1],[1,0,1]], [[1,1,1],[1,1,1]]):
        row = literal_readout(15,2,3,[1]*6,matrix)
        zero_controls.append(dict(matrix=matrix,result=row))
    assert [r["result"]["status"] for r in zero_controls] == ["factor","no_factor","no_factor"]
    caps = []
    for kw in (dict(max_period=5),dict(max_input_bits=1),dict(max_minors=0),dict(max_native_powers=0)):
        row = acquire(91,2,3,2,**kw)
        assert row["status"] == "resource_limit" and row["quotient_powers"] == 0
        caps.append(dict(inputs=kw,result=row))
    assert acquire(91,2,3,7)["factor"] == 7
    assert feedback_trial(91,2,3,2,POLICIES[0],horizon=0)["status"] == "horizon_exhausted"
    assert feedback_trial(91,2,3,2,POLICIES[0],horizon=4)["status"] == "resource_limit"
    assert feedback_trial(91,2,3,2,POLICIES[0],AcquisitionPool(0))["status"] == "resource_limit"
    return dict(all_passed=True,checks=checks,zero_controls=zero_controls,cap_controls=caps,
                independent_comparisons=["native power", "plain-list binary power", "literal binomial sum"],
                raw_factor_and_horizon_and_pool_caps_checked=True)


def load(name, folder="fixtures"):
    return json.loads((HERE/folder/name).read_text())


def verify_fixtures():
    results = []
    for model in load("feedback-large.json")["models"]:
        verified = set()
        for cert in model["winning_prime_certificates"]:
            prime = cert["prime"]
            assert prime.bit_length() == cert["bits"]
            if cert["kind"] == "power_two":
                t,h,a = cert["t"],cert["h"],cert["base"]
                assert prime == h*2**t+1 and prime < 2**(2*t)
                assert pow(a,(prime-1)//2,prime) == prime-1 == cert["half_power"]
            elif cert["kind"] == "large_prime_divisor":
                R,k,a = cert["certified_divisor"],cert["cofactor"],cert["base"]
                assert R in verified and prime == k*R+1 and prime < R*R
                assert pow(a,prime-1,prime) == 1 == cert["full_power"]
                value = pow(a,k,prime)
                assert value == cert["cofactor_power"] and gcd(value-1,prime) == 1 == cert["cofactor_gcd"]
            else:
                raise AssertionError("unknown certificate")
            verified.add(prime)
        p,q = model["diagnostic_factors"]["p"],model["diagnostic_factors"]["q"]
        assert p in verified and q in verified and p < q and model["N"] == p*q
        assert model["N"].bit_length() == model["bits"]
        results.append(dict(bits=model["bits"],verified_prime_certificates=len(verified),product_checked=True))
    return results


def compare_archived(row, old):
    source = old["source"]
    assert row["coefficients"] == source["univariate_coefficients"]
    assert row["canonical_lift"] == old["canonical_lift"]
    assert row["matrix"] == source["matrix"] and row["mapping"] == source["mapping"]
    assert row["transport_scale_updates"] == source["transport_scale_updates"]
    assert row["status"] == old["status"]
    # In general the first factor can differ between literal and collision order.
    assert (row["factor"] is None) == (old["factor"] is None)
    for key in ("coefficient_gcds","coefficient_characters","coefficient_nonzero_mask",
                "coefficient_unit_mask","character_counts","minors","minor_nonzero_mask","minor_unit_mask"):
        assert row["readout"][key] == old["patterns"][key], key


def verify_archive(all_records=False):
    archive = load("feedback-historical.json","results")
    fixture_checks = verify_fixtures()
    selected, seen = [], set()
    for index,old in enumerate(archive["acquisitions"]):
        key = (old["N"].bit_length(),lcm(old["r"],old["s"]))
        if all_records or key not in seen:
            selected.append((index,old))
            seen.add(key)
    replay = []
    for index,old in selected:
        row = acquire(old["N"],old["r"],old["s"],old["c"])
        compare_archived(row,old)
        replay.append(dict(historical_acquisition_index=index,bits=old["N"].bit_length(),
                           r=old["r"],s=old["s"],coefficient_sha256=row["coefficient_sha256"],
                           exact_coefficient_matrix_mapping_patterns=True,status=row["status"],timings=row["timings"]))
    equivalences = []
    for case in load("feedback-equivalence.json")["cases"]:
        if not all_records and case["reference"]["kind"] != "R113_small":
            continue
        row = acquire(case["N"],case["r"],case["s"],case["c"])
        for key in ("coefficients","matrix","mapping","canonical_lift"):
            assert row[key] == case[key]
        assert row["status"] == case["status"]
        assert (row["factor"] is None) == (case["factor"] is None)
        equivalences.append(dict(reference=case["reference"],exact_values=True,status=row["status"]))
    # Bind every recorded source/feedback transition using saved exact coefficients;
    # only selected acquisitions above are freshly powered in the default replay.
    controls = 0
    class ArchivedPool:
        def acquire(self,N,r,s,c):
            for i,old in enumerate(archive["acquisitions"]):
                if (N,r,s,c) == (old["N"],old["r"],old["s"],old["c"]):
                    return i,dict(status=old["status"],factor=old["factor"],quotient_powers=1,
                                  coefficients=old["source"]["univariate_coefficients"],
                                  readout=old["patterns"]),False
            raise AssertionError("unrecorded feedback source")
    for model in archive["models"]:
        for source in model["raw_sources"]:
            assert Random(source["seed"]).randrange(1,model["N"]) == source["c"]
        for trial in model["trials"]:
            old = trial["result"]
            new = feedback_trial(old["N"],old["r"],old["s"],old["initial_source"],old["policy"],ArchivedPool())
            assert new["status"] == old["status"] and new["factor"] == old["factor"]
            assert [s["source"] for s in new["steps"]] == [s["source"] for s in old["steps"]]
            for a,b in zip(new["updates"],old["updates"]):
                assert all(b[k] == v for k,v in a.items())
            assert len(new["updates"]) == len(old["updates"])
            controls += 1
    return dict(all_passed=True,metadata=metadata(),fixture_checks=fixture_checks,
                smoke=smoke(),new_native_acquisition_replays=replay,
                equivalence_replays=equivalences,archived_control_paths_checked=controls,
                all_records_requested=all_records,
                historical_timing_used_as_new_measurement=False)


def large(bits="all"):
    """Repeat the declared finite experiment; no new inputs or seed search."""
    pool = AcquisitionPool(96)
    models = []
    for fixture in load("feedback-large.json")["models"]:
        if bits != "all" and fixture["bits"] != int(bits):
            continue
        N = fixture["N"]  # Diagnostic factors are not passed to any public routine.
        model = dict(bits=fixture["bits"],N=N,raw_sources=[],trials=[],degree_sweep=[])
        for seed in fixture["seeds"]:
            c = Random(seed).randrange(1,N)
            model["raw_sources"].append(dict(seed=seed,c=c,gcd=gcd(c,N)))
            for r,s in CONDUCTORS:
                for policy in POLICIES:
                    model["trials"].append(dict(seed=seed,result=feedback_trial(N,r,s,c,policy,pool)))
        c = model["raw_sources"][0]["c"]
        for r,s in SWEEP:
            index,row,hit = pool.acquire(N,r,s,c)
            model["degree_sweep"].append(dict(r=r,s=s,L=lcm(r,s),source=c,
                                               acquisition_index=index,cache_hit=hit,status=row["status"],factor=row["factor"]))
        models.append(model)
    # Match every new acquisition to the full archive, independently of timings.
    archive = load("feedback-historical.json","results")
    old_rows = {(r["N"],r["r"],r["s"],r["c"]):r for r in archive["acquisitions"]}
    for row in pool.records:
        compare_archived(row,old_rows[(row["N"],row["r"],row["s"],row["c"])])
    return dict(all_passed=True,metadata=metadata(),models=models,acquisitions=pool.records,
                summary=dict(unique_quotient_powers=sum(r["quotient_powers"] for r in pool.records),
                             cache_hits=pool.hits,
                             logical_trajectory_readouts=sum(t["result"]["logical_readouts"] for m in models for t in m["trials"]),
                             outcome_counts=dict(Counter(t["result"]["status"] for m in models for t in m["trials"])),
                             every_new_acquisition_equals_archive=True,
                             historical_timings_are_not_portable_readout_timings=True))


def sprint_checks():
    """Small exact controls for the distinct full-power Cayley feedback map.

    This does not change either archived endpoint-removed feedback policy.
    Local primes/factors appear only in these diagnostic tests.
    """
    def multiply(u,v,c,p):
        return ((u[0]*v[0]+c*u[1]*v[1])%p,
                (u[0]*v[1]+u[1]*v[0])%p)
    def power(u,e,c,p):
        result = (1,0)
        while e:
            if e&1:
                result = multiply(result,u,c,p)
            e >>= 1
            if e:
                u = multiply(u,u,c,p)
        return result
    def inverse(u,c,p):
        det = (u[0]*u[0]-c*u[1]*u[1])%p
        scale = pow(det,-1,p)
        return (u[0]*scale%p,-u[1]*scale%p)
    def residual(N,p,c):
        A,B = power((1,1),N,c,p)
        endpoint = power((0,1),N,c,p)
        return ((A-1-endpoint[0])%p,(B-endpoint[1])%p)

    basin_records, conjugacy_checks = [], 0
    for p in (5,7,11,13,17,19,29,31):
        for E in (2,3,5,6,10,15):
            first_hits = []
            for initial in range(1,p):
                c,first = initial,None
                for depth in range(1,5):
                    A,B = power((1,1),E,c,p)
                    if c != 1 and A:
                        z = multiply((1,1),inverse((1,-1),c,p),c,p)
                        slope = B*pow(A,-1,p)%p
                        new_z = multiply((1,slope),inverse((1,-slope),c,p),c,p)
                        assert new_z == power(z,E,c,p)
                        conjugacy_checks += 1
                    if A == 0 or B == 0:
                        first = depth
                        break
                    c = c*pow(B*pow(A,-1,p)%p,2,p)%p
                first_hits.append(first)
            for depth in range(1,5):
                count = sum(h is not None and h<=depth for h in first_hits)
                predicted_twice = gcd(p-1,2*E**depth)+gcd(p+1,2*E**depth)-4
                assert predicted_twice == 2*count
                basin_records.append(dict(prime=p,exponent=E,depth=depth,
                                          hit_count=count,denominator=p-1,
                                          gcd_numerator=predicted_twice))
    semiprime_records = []
    # Two empty cases, and q-1=4p and q-1=4p^2 cases with genuine growth.
    for p,q in ((11,17),(17,29),(13,53),(5,101)):
        N = p*q
        for depth in (1,2,3):
            local_counts = []
            for ell in (p,q):
                hits = 0
                for initial in range(1,ell):
                    c = initial
                    for step in range(depth):
                        A,B = power((1,1),N,c,ell)
                        if not A or not B:
                            hits += 1
                            break
                        c = c*pow(B*pow(A,-1,ell)%ell,2,ell)%ell
                local_counts.append(hits)
            assert local_counts[0] == 0
            predicted = (gcd(q-1,2*N**depth)+gcd(q+1,2*N**depth)-4)//2
            assert local_counts[1] == predicted
            semiprime_records.append(dict(N=N,p=p,q=q,depth=depth,
                                           local_hit_counts=local_counts,
                                           exact_unit_factor_numerator=predicted,
                                           exact_unit_factor_denominator=q-1))
    twin_records = []
    for p,q in ((5,7),(11,13),(17,19),(29,31),(41,43)):
        N = p*q
        for c in range(1,p):
            A,B = residual(N,p,c)
            assert A and B
            following = c*pow(A*pow(B,-1,p)%p,2,p)%p
            assert following == pow(c,3,p)
        count = 0
        for c in range(1,q):
            if pow(c,(q-1)//2,q) != 1:
                continue
            A,B = residual(N,q,c)
            assert A and B
            assert c*pow(A*pow(B,-1,q)%q,2,q)%q == pow(c,5,q)
            count += 1
        twin_records.append(dict(p=p,q=q,N=N,smaller_field_unit_checks=p-1,
                                  larger_field_square_checks=count,
                                  permanent_global_unit_pairs=(p-1)*(q-1)//2,
                                  total_global_unit_pairs=(p-1)*(q-1),
                                  already_factored_by_square_root_of_N_plus_one=True))
    return dict(all_passed=True,metadata=metadata(),
                scope="Distinct full-power reversed-ratio map plus L=2 residual controls; no large sweep",
                conjugacy_checks=conjugacy_checks,basin_records=basin_records,
                semiprime_records=semiprime_records,twin_records=twin_records,
                finite_field_arithmetic="Independent pairs modulo x^2-c; no production acquisition imports")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command",choices=("smoke","verify-archive","large","sprint-checks"))
    parser.add_argument("--output",type=Path,help="Write a new JSON report; no historical file is overwritten")
    parser.add_argument("--all",action="store_true",help="verify-archive: power all 42 experiment and 26 equivalence records")
    parser.add_argument("--bits",choices=("2048","4096","all"),default="all",help="large: fixed input size(s)")
    args = parser.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):
        sys.set_int_max_str_digits(100000)
    started = perf_counter()
    result = (smoke() if args.command == "smoke" else verify_archive(args.all)
              if args.command == "verify-archive" else sprint_checks()
              if args.command == "sprint-checks" else large(args.bits))
    result["portable_replay_wall_seconds"] = perf_counter()-started
    if args.output:
        protected = [HERE/"results"/"feedback-historical.json",HERE/"fixtures"/"feedback-large.json",HERE/"fixtures"/"feedback-equivalence.json"]
        if args.output.resolve() in [p.resolve() for p in protected]:
            parser.error("refusing to overwrite fixture or historical measurements")
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,indent=2)+"\n")
    summary = dict(command=args.command,all_passed=result["all_passed"],seconds=result["portable_replay_wall_seconds"])
    if "summary" in result:
        summary.update(result["summary"])
    if "new_native_acquisition_replays" in result:
        summary["new_acquisition_replays"] = len(result["new_native_acquisition_replays"])
        summary["equivalence_replays"] = len(result["equivalence_replays"])
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
