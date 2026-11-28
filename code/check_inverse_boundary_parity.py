#!/usr/bin/env python3
"""Declared literal and actual-width checks for inverse_boundary_parity."""

import argparse
from collections import Counter
import hashlib
import json
from math import isqrt
from pathlib import Path
import random
import time

import inverse_boundary_parity as producer


HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def interval_words(interval):
    return set(range(interval[0] | 1, interval[1], 2))


def independent_roots(target, m):
    roots = [1]
    for bits in range(2, m + 1):
        step = 1 << (bits - 1)
        modulus = step * 2
        roots = [x for r in roots for x in (r, r + step) if (x * x - target) % modulus == 0]
    return sorted(roots)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--declaration", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    bindings = {name: sha(HERE / name) for name in
                ("inverse_boundary_parity.py", "carry_interval_counts.py",
                 "inverse_involution_parity.py", "check_inverse_boundary_parity.py")}
    declaration = {
        "source_sha256": bindings, "caps": producer.DEFAULT_CAPS,
        "policy": "scale1 direct interval differences; other scales exact floor-prefix unranking; no scale search",
        "small": "m1..3 every odd N,scale and every interval pair; m4..8 128 seeded signed cases each",
        "seed": 99991,
        "large": "m2048/4096,N=2^m-159,u1,I=[M/4,3M/4),J=I shifted by0 or2",
        "tall": "m2048/4096,n=floor(2m/3),N=2^n-159,I=[2,isqrtN+1),J=[2,N),u1; default Dcap",
        "cap_controls": "all budgets0..511 plus every503 through one fixed generic completion; Dcap,prefixcap,widthcap,inputcap",
        "development": "No calls to this new producer before this declaration; frozen primitives have their own prior records",
        "scope": "parity only; no public factor readout or semiprimality claim for large inputs",
    }
    args.declaration.parent.mkdir(parents=True, exist_ok=True)
    args.declaration.write_text(json.dumps(declaration, indent=2) + "\n")
    started = time.perf_counter()
    totals = Counter()
    decisions = Counter()
    transcript = hashlib.sha256()

    def small_case(N, m, scale, incoming, target):
        modulus = 1 << m
        I, J = interval_words(incoming), interval_words(target)
        invu = pow(scale, -1, modulus)
        T = {invu * b % modulus for b in J}
        S, A, B = I & T, I - T, T - I
        expected = sum(N * pow(a, -1, modulus) % modulus in J for a in I) % 2
        result = producer.inverse_boundary_parity(N, m, incoming, target, scale=scale)
        assert result["status"] == "complete", (N, m, scale, incoming, target, result)
        assert result["value_mod2"] == expected
        d = result["descriptor"]
        assert (d["intersection_size"], d["A_size"], d["B_size"], d["boundary_size"]) == (len(S), len(A), len(B), len(A)+len(B))
        by_kind = {kind: [r["word"] for r in result["boundary_trace"] if r["kind"] == kind]
                   for kind in ("A", "B")}
        assert set(by_kind["A"]) == A and len(by_kind["A"]) == len(A)
        assert set(by_kind["B"]) == B and len(by_kind["B"]) == len(B)
        root_target = N * invu % modulus
        roots = [a for a in range(1, modulus, 2) if a*a % modulus == root_target]
        assert d["roots"] == roots
        assert d["selected_roots"] == [a for a in roots if a in S]
        for row in result["boundary_trace"]:
            image = root_target * pow(row["word"], -1, modulus) % modulus
            assert row["image"] == image
            assert row["contributes"] == (image in (T if row["kind"] == "A" else S))
        totals["small_cases"] += 1
        totals["literal_source_words"] += len(I)
        totals["literal_boundary_words"] += len(A) + len(B)
        decisions[d["method"]] += 1
        transcript.update(json.dumps([N,m,scale,incoming,target,expected]).encode())
        return result

    for m in range(1, 4):
        modulus = 1 << m
        intervals = [(a,b) for a in range(modulus+1) for b in range(a,modulus+1)]
        for N in range(1, modulus, 2):
            for scale in range(1, modulus, 2):
                for incoming in intervals:
                    for target in intervals:
                        small_case(N,m,scale,incoming,target)
    rng = random.Random(99991)
    for m in range(4, 9):
        modulus = 1 << m
        for _ in range(128):
            N, scale = (2*rng.randrange(-modulus,modulus)+1 for _ in range(2))
            incoming = tuple(sorted((rng.randrange(modulus+1),rng.randrange(modulus+1))))
            target = tuple(sorted((rng.randrange(modulus+1),rng.randrange(modulus+1))))
            small_case(N,m,scale,incoming,target)

    large = []
    for m in (2048,4096):
        modulus = 1 << m
        N = modulus - 159
        incoming = (modulus//4,3*modulus//4)
        for shift in (0,2):
            target = (incoming[0]+shift,incoming[1]+shift)
            start = time.perf_counter()
            result = producer.inverse_boundary_parity(N,m,incoming,target)
            producer_seconds = time.perf_counter()-start
            assert result["status"] == "complete", result
            roots = independent_roots(N,m)
            lower, upper = max(incoming[0],target[0]), min(incoming[1],target[1])
            selected = [a for a in roots if lower<=a<upper]
            A = list(range(incoming[0]|1,target[0],2))
            B = list(range(incoming[1]|1,target[1],2))
            expected = len(selected)%2
            for a in A:
                image=N*pow(a,-1,modulus)%modulus
                expected ^= int(target[0]<=image<target[1])
            for b in B:
                image=N*pow(b,-1,modulus)%modulus
                expected ^= int(lower<=image<upper)
            assert result["value_mod2"] == expected
            assert result["descriptor"]["roots"] == roots
            assert result["descriptor"]["selected_roots"] == selected
            assert result["descriptor"]["boundary_size"] == len(A)+len(B) == shift
            assert [r["word"] for r in result["boundary_trace"] if r["kind"]=="A"]==A
            assert [r["word"] for r in result["boundary_trace"] if r["kind"]=="B"]==B
            large.append({"m":m,"N":N,"incoming":incoming,"target":target,
                          "shift":shift,"producer_seconds":producer_seconds,"result":result,
                          "reference":"independent full root-set bit lifts plus at most two builtin-pow boundary inverses"})

    tall = []
    for m in (2048,4096):
        n=2*m//3
        N=(1<<n)-159
        incoming,target=(2,isqrt(N)+1),(2,N)
        result=producer.inverse_boundary_parity(N,m,incoming,target)
        assert result["status"]=="resource_limit" and result["reason"]=="max_boundary"
        assert "value_mod2" not in result and result["work"]["boundary_words"]==0
        assert not result["primitive_work"]
        tall.append({"m":m,"input_bits":n,"N":N,"incoming":incoming,"target":target,"result":result})

    base=producer.inverse_boundary_parity(77,8,(2,60),(30,100),scale=3)
    assert base["status"]=="complete"
    cap_records=[]
    budgets=sorted(set(range(512)) | set(range(0,base["work"]["bit_work"]+504,503)))
    for budget in budgets:
        result=producer.inverse_boundary_parity(77,8,(2,60),(30,100),scale=3,caps={"max_bit_work":budget})
        if result["status"]=="resource_limit":
            assert "value_mod2" not in result and "parity" not in result
        else:
            assert result["value_mod2"]==base["value_mod2"]
        cap_records.append({"cap":"max_bit_work","value":budget,"status":result["status"],"stage":result.get("stage"),"work":result["work"]})
    for cap,budget in (("max_boundary",base["descriptor"]["boundary_size"]-1),
                       ("max_prefix_counts",0),("max_word_bits",7),("max_input_bits",3)):
        result=producer.inverse_boundary_parity(77,8,(2,60),(30,100),scale=3,caps={cap:budget})
        assert result["status"]=="resource_limit" and result["reason"]==cap
        assert "value_mod2" not in result
        cap_records.append({"cap":cap,"value":budget,"status":result["status"],"stage":result["stage"],"work":result["work"]})
    output={"all_passed":True,"source_sha256":bindings,"declaration_sha256":sha(args.declaration),
            "totals":dict(totals),"methods":dict(decisions),"transcript_sha256":transcript.hexdigest(),
            "large":large,"tall_preflights":tall,"cap_controls":cap_records,
            "wall_seconds":time.perf_counter()-started}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps({"all_passed":True,"totals":dict(totals),"caps":len(cap_records),"wall_seconds":output["wall_seconds"]}))


if __name__=="__main__":
    main()
