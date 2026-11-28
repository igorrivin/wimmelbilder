#!/usr/bin/env python3
"""Declared pool counting/unranking at saved 2048/4096-bit public inputs."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter
from carry_prefix_pool import OddProgression, count_free_incoming, unrank_free_incoming

HERE = Path(__file__).resolve().parent
INPUT = HERE/"results/large-carry-incidence-declaration.json"


def sources():
    names = ("run_large_carry_prefix_pool.py","carry_prefix_pool.py","carry_interval_counts.py")
    return {n:sha256((HERE/n).read_bytes()).hexdigest() for n in names}


def declaration():
    raw = INPUT.read_bytes()
    saved = json.loads(raw)
    cases = []
    for item in saved["inputs"]:
        N, alpha, beta = item["N"], item["alpha"], item["beta"]
        assert N.bit_length() == item["input_bits"] and alpha == beta
        P = OddProgression((1 << (alpha-1))+1, 2, 1 << (alpha-2))
        M = 1 << beta
        v = N & (M-1)
        for recipe, interval in (("leading_101", (5*(M//8),6*(M//8))),
                                 ("digit_window", (v//3,v//3+M//4))):
            cases.append(dict(input_bits=item["input_bits"],N=N,alpha=alpha,r=beta,v=v,
                progression=asdict(P),recipe=recipe,selector_interval=interval,
                rank_rule="floor(total/2), if the pool is nonempty"))
    return dict(schema="large-carry-prefix-pool-declaration-v1",sources=sources(),
        input_path=str(INPUT.relative_to(HERE.parent)),input_sha256=sha256(raw).hexdigest(),
        cases=cases,planned_cases=4,attempts_per_case=1,
        policy="Use only N and public word widths from the saved declaration. All odd alpha-bit a are included. "
               "Two fixed selector intervals; count once and unrank the middle element once. No tuning or retry.",
        scope="Unknown multiplicand bulk count and unranking with free incoming state. "
              "No initial-zero condition, fixed final arithmetic endpoint, or factor readout.")


def run(declared, output):
    assert json.loads(json.dumps(declaration())) == declared
    records = []
    for case in declared["cases"]:
        P = OddProgression(**case["progression"])
        count_work, unrank_work = {}, {}
        started = perf_counter()
        total = count_free_incoming(P,case["r"],case["v"],case["selector_interval"],work=count_work)
        count_time = perf_counter()-started
        started = perf_counter()
        witness = unrank_free_incoming(P,case["r"],case["v"],case["selector_interval"],
                                      total//2,work=unrank_work) if total else None
        unrank_time = perf_counter()-started
        if witness:
            a,C,D,b = (witness[key] for key in ("a","incoming","outgoing","selector"))
            assert (1 << case["r"])*D+case["v"] == C+a*b
            assert a.bit_length() == case["alpha"] and a%2 == 1
            assert 0 <= C < a and 0 <= D < a
            assert case["selector_interval"][0] <= b < case["selector_interval"][1]
        record = dict(input_bits=case["input_bits"],recipe=case["recipe"],total=total,
            count_bits=total.bit_length(),count_work=count_work,unrank_work=unrank_work,
            count_seconds=count_time,unrank_seconds=unrank_time,witness=witness,
            status="complete")
        records.append(record)
        output.with_suffix(".partial.json").write_text(json.dumps(dict(declaration=declared,records=records),
                                                        sort_keys=True)+"\n")
        print(json.dumps(dict(input_bits=case["input_bits"],recipe=case["recipe"],count_bits=total.bit_length(),
            count_seconds=count_time,unrank_seconds=unrank_time,
            floor_iterations=count_work.get("floor_sum_iterations",0),
            unrank_iterations=unrank_work.get("floor_sum_iterations",0))),flush=True)
    assert sources() == declared["sources"] and len(records) == declared["planned_cases"]
    return dict(schema="large-carry-prefix-pool-runs-v1",declaration=declared,records=records,
                all_completed=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--declare-only",action="store_true")
    parser.add_argument("--declaration",type=Path)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    if args.declare_only:
        result = declaration()
    else:
        if args.declaration is None:
            parser.error("--declaration required")
        result = run(json.loads(args.declaration.read_text()),args.output)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    if result.get("all_completed"):
        args.output.with_suffix(".partial.json").unlink()


if __name__ == "__main__":
    main()
