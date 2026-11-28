# Complete factor trials for the carry-state source

The [declared experiment](../code/results/carry-state-factor-declaration.json) changes the arithmetic source while retaining the public factor-swap readout and its query limits. The [record](../code/results/carry-state-factor-runs.json) contains 60 deterministic trials: the same ten inputs, two source choices, and three fixed orders. The original ascending/descending policies form a matched 40-trial subset; `states_forward` adds 20 explicitly declared trials.

Every factor return follows the full adaptive sequence of acquired parity queries and a final division check. Fixture factors certify inputs only and never enter the algorithm. Source construction, dense conversion, witness verification, and all counting work are retained.

| Source | Order | Factor returns / trials | Queries | Counting-step proxy | Term products |
|---|---|---:|---:|---:|---:|
| disjoint | ascending | 2 / 10 | 19 | 25,224,010 | 15,514 |
| disjoint | descending | 6 / 10 | 40 | 16,409,597 | 13,885 |
| disjoint | states_forward | 4 / 10 | 29 | 22,652,144 | 16,363 |
| overlap | ascending | 1 / 10 | 15 | 29,787,017 | 37,614 |
| overlap | descending | 2 / 10 | 21 | 31,941,480 | 48,844 |
| overlap | states_forward | 1 / 10 | 15 | 28,087,723 | 48,101 |

The matched 40-policy subset completes **11 factor trials**, versus **3** in the frozen direct-quadratic baseline. The additional state-first order completes five trials, for 16 returns across all 60. These represent six distinct inputs; the largest is the 17-bit fixture 67591 = 263 × 257. No large integer was factored by these trials. The fixed fixtures include both next-prime and widely separated same-length pairs; their structured selection and these finite outcomes do not establish an average-case or fixed-input probabilistic law.

The 139 acquired queries include 95 complete parity values and 44 step-cap exits. Of the exits, 43 occur in a bucket join and one in private elimination. All source builds and preprocessing stages reach the contraction stage. The 12- and 16-bit factor-width fixtures remain inconclusive under the declared caps. A cap supplies no parity value.

The query source builds add 7,361,517 source-step proxy charges, separately from the counting columns above. Integer square-root checking and final division also run; their ordinary polynomial bit costs are not included in the counting-step proxy. Different variable encodings and certificate work make these diagnostic ledgers rather than a machine-level speedup theorem.

The core correctness checks and complete independent replay are recorded in [the audit](carry-state-compiler-audit.md). The audit also verifies every available transported witness through independent affine preprocessing and exact polynomial identities.

## Development and scale accounting

This is the first declared 60-trial producer run. Before declaration, one sanity count was run at N=1517, lengths (6,6), pin a1=1, disjoint source and state-first order: parity zero, 52,111 counting-step charges and 65 products. Two source builds were also performed during that check/setup. This extra work is disclosed in the declaration; independent audit calls are additional.

The separate [large-source traversal](../code/results/carry-state-large-sources.json) emits and hashes all sparse equations and witnesses at actual 2048- and 4096-bit input sizes. It performs source acquisition only. Its encoded bytes, source work, dense preflight exits and timing are documented in [the compiler path](carry-state-compiler-path.md). These traversals do not evaluate a large parity count or recover a factor.

## Next mathematical operation

The observed cap locations prioritize propagation during contraction. A single-term current parity factor [Ax=b] supplies a unique affine substitution that can be applied to every other live factor before further joins. All updated terms must be charged, eliminated pivots must be removed from the live variable set, and the resulting relation is local to the current pin query. This refresh is the next implementation target; the present recorded compiler does not perform it.
