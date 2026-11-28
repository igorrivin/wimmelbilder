#!/usr/bin/env python3
"""Literal unknown-multiplicand pool counts and complete small unranking."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from carry_prefix_pool import OddProgression, count_free_incoming, unrank_free_incoming

HERE = Path(__file__).resolve().parent


def row_path(a, r, v, incoming):
    C, b = incoming, 0
    for j in range(r):
        digit = (v >> j) & 1
        selector = (digit+C) & 1
        assert (C+selector*a-digit) % 2 == 0
        D = (C+selector*a-digit)//2
        assert 0 <= D < a
        b |= selector << j
        C = D
    return C, b


def run():
    counts = dict(pools=0, literal_trajectories=0, ranks=0, invalid_calls=0)
    progressions = (OddProgression(1,2,0), OddProgression(1,2,4),
                    OddProgression(3,4,3), OddProgression(5,2,4))
    for P in progressions:
        for r in range(4):
            for v in range(1 << r):
                paths = []
                for index in range(P.length):
                    a = P.start+P.step*index
                    for C in range(a):
                        D,b = row_path(a,r,v,C)
                        paths.append((a,D,C,b,index))
                        counts["literal_trajectories"] += 1
                for lower in range((1 << r)+1):
                    for upper in range(lower,(1 << r)+1):
                        expected = sorted(p for p in paths if lower <= p[3] < upper)
                        work = {}
                        total = count_free_incoming(P,r,v,(lower,upper),work=work)
                        assert total == len(expected) and work["floor_sum_calls"] == 2
                        counts["pools"] += 1
                        for rank, wanted in enumerate(expected):
                            result = unrank_free_incoming(P,r,v,(lower,upper),rank)
                            assert (result["a"],result["outgoing"],result["incoming"],
                                    result["selector"],result["progression_index"]) == wanted
                            assert result["rank"] == rank and result["total"] == total
                            counts["ranks"] += 1
                        try:
                            unrank_free_incoming(P,r,v,(lower,upper),total)
                        except ValueError:
                            counts["invalid_calls"] += 1
                        else:
                            raise AssertionError("out-of-range rank accepted")
    names = ("carry_prefix_pool.py","carry_interval_counts.py","check_carry_prefix_pool.py")
    return dict(schema="carry-prefix-pool-controls-v1",all_passed=True,counts=counts,
        sources={n:sha256((HERE/n).read_bytes()).hexdigest() for n in names},
        scope="Unknown odd multiplicand progression and free incoming state, selector interval. Initial/final factor endpoints are not imposed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))


if __name__ == "__main__":
    main()
