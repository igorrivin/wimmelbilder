#!/usr/bin/env python3
"""Run all verification and public-factoring test suites in `clean/code/`."""
from __future__ import annotations

import json
from time import perf_counter

import binomial_selector
import close_prime_search
import collars
import gaussian_polygons
import obstructions
import parity_and_tensors


SUITES = (
    ("collars", collars.run_checks),
    ("binomial_selector", binomial_selector.run_checks),
    ("gaussian_polygons", gaussian_polygons.run_checks),
    ("parity_and_tensors", parity_and_tensors.run_checks),
    ("close_prime_search", close_prime_search.run_checks),
    ("obstructions", obstructions.run_checks),
)


def main() -> None:
    t0 = perf_counter()
    results = {}
    for name, fn in SUITES:
        s0 = perf_counter()
        summary = fn()
        elapsed = round(perf_counter() - s0, 4)
        results[name] = {"passed": True, "seconds": elapsed, "summary": summary}
        print(f"[PASS] {name:20s} ({elapsed:.3f}s) -> {json.dumps(summary)}")

    total_sec = round(perf_counter() - t0, 4)
    print(f"\nAll {len(SUITES)} suites passed in {total_sec:.3f}s.")


if __name__ == "__main__":
    main()
