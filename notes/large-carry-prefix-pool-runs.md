# Declared large prefix pools and exact rank localization

The [pool count](carry-prefix-pools.md) was run on the saved public
2048- and 4096-bit integers. Only their public N and operand widths were
read. For each, the multiplicand ranges over **all** odd α-bit integers,
with α=n/2; the carry block uses r=α low public digits. The incoming
state is free, and no fixed final factor endpoint is imposed.

Two selector windows were declared for each input before execution:
the leading prefix 101, and a window of width 2^(r−2) starting at
floor(v/3). Both were counted exactly, followed by unranking the middle
element. All four cases completed. The baseline record is
[large-carry-prefix-pool-runs.json](../code/results/large-carry-prefix-pool-runs.json),
with SHA256 `fd8f379b0d9f52e2402130e5b66a2cd28d5360a9cbd5798c810a628f70cf8376`.

The subsequent quantile construction has a separate frozen declaration,
source and [matched result](../code/results/large-carry-prefix-quantile-runs.json).
It uses the same four inputs, windows and ranks. Its interval radius
comes from the proved rounding bound, not an observed success. Every
returned trajectory is identical to the baseline result.

| Public input bits | Selector window | Count bit length | Count seconds | Baseline unrank seconds | Localized unrank seconds |
|---|---|---:|---:|---:|---:|
| 2048 | Leading 101 | 2043 | 0.000278 | 0.1407 | 0.000876 |
| 2048 | Public digit window | 2044 | 0.02599 | 22.7138 | 0.09233 |
| 4096 | Leading 101 | 4091 | 0.000258 | 0.5272 | 0.001767 |
| 4096 | Public digit window | 4092 | 0.07066 | 125.3793 | 0.24673 |

These are elapsed times from individual recorded executions, not a
timing distribution or asymptotic estimate. The last pool has a
4092-bit cardinality, represented as an integer; its elements were not
enumerated. The public input size is distinct from the α-bit
multiplicand/state width and from that count bit length.

## Work and proof of the smaller search

For a progression a_i=A+di, let n be its length and w the selector-window
width. The proved rank radius is ceil(n·2^r/(wA)). It is four for the
leading-prefix windows and two for the digit windows, giving candidate
index intervals of length nine and five. The implementation performs
four and two binary-search steps respectively, after acquiring the
quadratic center by integer square root.

| Input bits / window | Baseline floor iterations | Localized floor iterations |
|---|---:|---:|
| 2048 / leading 101 | 4,096 | 24 |
| 2048 / digit window | 1,281,024 | 5,004 |
| 4096 / leading 101 | 8,192 | 24 |
| 4096 / digit window | 4,859,904 | 9,492 |

All integer/index operations have their recorded logical work proxies;
the square-root proxy is deliberately a coarse classical bit bound.
These counters are not CPU cycles or physical-memory measurements.
The general full-range unrank bound is O(B⁴), for B including the
numerical word width r and the other integer bit lengths. The localized
bound is O(B³) for the stated broad-window family because only a bounded
number of O(B³) floor-sum queries remains. This mathematical bound does
not follow from the timing ratio.

## Independent checks

The baseline small controls check 1,740 exact pools and all 10,005 legal
ranks, using original carry-row trajectories. The quantile controls check
2,175 pools, 9,570 rounding bounds and all 28,275 ranks, including sparse
progressions, a negative quadratic linear coefficient, zero-weight
plateaus, width zero and endpoint ranks.

The [independent baseline audit](../code/results/large-carry-prefix-pool-audit.json)
uses a complementary Euclidean recurrence, not the producer routine,
to verify every total and exact rank bracket. It reconstructs all 6,144
rows of the four selected trajectories. The
[quantile audit](../code/results/large-carry-prefix-quantile-audit.json)
independently verifies the quadratic-center inequalities, radius and
rank brackets. Its witnesses match the already certified trajectories,
whose row checks are reused by hash binding. Each audit uses 24 reference
floor sums and makes zero producer count/unrank calls. No large baseline
run was repeated.

The related [fixed-selector masks](carry-mask-composition.md) also acquire
unknown-multiplicand prefix counts with initial state zero. Their
twelve separate large controls preserve state intervals, state low
prefixes and factor bit pins. All acquisitions complete; one pool is
empty and one contains a single word. A separate
[candidate follow-up](../code/results/fixed-prefix-candidate-checks.json)
checks every one of their 31 saved unrank outputs by public division;
none is a proper divisor. No other ranks or selector prefixes were
searched. These remain prefix-relaxation counts, with the absent full
endpoint clearly identified.

## Reproduce without replacing the records

```sh
python3 code/run_large_carry_prefix_pool.py --declaration code/results/large-carry-prefix-pool-declaration.json --output code/results/large-carry-prefix-pool-runs.local.json
python3 code/run_large_carry_prefix_quantile.py --declaration code/results/large-carry-prefix-quantile-declaration.json --output code/results/large-carry-prefix-quantile-runs.local.json
python3 code/check_large_carry_prefix_pool.py --output code/results/large-carry-prefix-pool-audit.local.json
python3 code/check_large_carry_prefix_quantile.py --output code/results/large-carry-prefix-quantile-audit.local.json
```

Both audit commands check the frozen named producer records. Their
reference work is separate from the measured producer times. The new
quantile variant leaves every baseline source/result binding intact.
