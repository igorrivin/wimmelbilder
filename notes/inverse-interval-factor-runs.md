# Public factor readout through exact inverse-interval counts

One declared deterministic pass of the new
[public wrapper](../code/inverse_interval_factor.py) returned verified
proper factors for all ten existing inputs, from 11 to 31 bits. This is
an actual factor readout from $N$ alone. It is a bounded result on the
declared family, not a polynomial-time or success-frequency theorem.
The [chart analysis](inverse-affine-charts.md) retains an exponential
worst-case bound.

## 1. The public query and shared trial budget

For $n=\mathrm{bitlength}(N)$ the wrapper sets

$$
 m=n+\lceil n/2\rceil,\qquad M=2^m,\qquad
 I_0=[2,\lfloor\sqrt N\rfloor+1),\qquad J=[2,N).
$$

Every queried product satisfies $ab<M$, and $N<M$. Thus
$ab\equiv N\pmod M$ in the box is exactly $ab=N$. Under the distinct
odd-semiprime promise, $I_0$ contains just the smaller proper factor.
The wrapper queries the exact count on the lower half of its current
interval, keeps that half for count one and the other for count zero,
then verifies the final singleton by ordinary division. Counts outside
$\{0,1\}$ are rejected as outside the promise. Public square detection
precedes the queries.

The only arithmetic input to the wrapper is $N$. Length metadata and
factor certificates occur in the declaration but are not passed to the
inference routine. In particular, neither the interval selection nor the
bisection order uses a known factor or a factor gap.

All queries in a trial share the same limits: 100,000 acquired chart
nodes, 100,000 retained chart records, and 2,000,000,000 selected bit-work
units. The wrapper subtracts prior query work and its own charged work
before each call. Failed-query work is retained. Input/square-root,
bisection bookkeeping and final division have separate wrapper charges.
A cap returns no inferred factor and does not turn an unfinished count
into a parity decision. These are logical arithmetic-work proxies, not
measured CPU operations or a physical-memory ceiling.

## 2. The complete declared outcomes

The [declaration](../code/results/inverse-interval-factor-declaration.json)
was saved before the single run. It reuses the eight earlier public
width-six-through-nine models and the previously declared width-12 and
width-16 extensions. There were exactly ten arithmetic wrapper calls
and three zero-cap controls; no earlier wrapper calls or reruns occurred.
The independent audit below makes no producer calls.

| Public $N$ | Bits | Verified factors | Exact queries | Chart nodes | Work proxy |
| ---: | ---: | --- | ---: | ---: | ---: |
| 1,517 | 11 | $37\cdot41$ | 6 | 18 | 67,149 |
| 2,257 | 12 | $37\cdot61$ | 6 | 26 | 87,661 |
| 4,757 | 13 | $67\cdot71$ | 7 | 31 | 132,325 |
| 8,509 | 14 | $67\cdot127$ | 6 | 50 | 182,074 |
| 17,947 | 15 | $131\cdot137$ | 7 | 59 | 266,529 |
| 32,881 | 16 | $131\cdot251$ | 7 | 99 | 406,034 |
| 67,591 | 17 | $257\cdot263$ | 8 | 122 | 574,432 |
| 130,813 | 17 | $257\cdot509$ | 8 | 194 | 854,246 |
| 8,402,929 | 24 | $2053\cdot4093$ | 12 | 1,530 | 10,982,914 |
| 2,147,188,691 | 31 | $32771\cdot65521$ | 15 | 24,455 | 284,058,012 |

The totals are 82 completed exact queries, 26,584 chart nodes and
297,611,376 selected work units. The saved producer times sum to about
0.464 seconds; the largest case records about 0.424 seconds. These are
observations from this one run, not controlled comparisons to trial
division or other implementations. The three cap controls use public
$N=15$, setting the node, trace or work budget to zero separately; all
return explicit resource limits without factors.

The full [saved run](../code/results/inverse-interval-factor-runs.json)
retains every query and its chart trace. The 2048/4096-bit full-image
controls in the chart note are different representation controls. They
are not large factorization runs and are not counted as outcomes here.

## 3. Independent readout and ledger audit

[check_inverse_interval_factor.py](../code/check_inverse_interval_factor.py)
imports none of the producer modules. It verifies the declaration and
all recorded source hashes, then reconstructs every interval and cap
allocation directly. Expected query counts are obtained from literal
public divisibility in the queried nonwrapping box, without calling an
inverse-chart routine or reading factor certificates as an oracle.

The single audit pass checks:

| Check | Count |
| --- | ---: |
| Exact query answers and bisection decisions | 82 |
| Literal odd candidate divisions for those counts | 25,192 |
| Saved chart records checked for ledger/leaf-sum consistency | 26,584 |
| Final factor divisions | 10 |
| Trial divisions certifying the returned prime factors | 702 |
| Zero-cap control exits | 3 |

It also checks complete-trace node numbering and leaf-count sums, every
query's remaining shared budget, and the aggregate work identity including
wrapper charges. The final prime checks establish the promised distinct
semiprime structure independently for these saved cases. This readout
audit does not replay every arithmetic operation inside every chart;
the chart's separate generic controls and independent chart audit check
chart identities on their own declared inputs. They do not replay every
primitive operation in these 82 saved public queries. No producer timing
is rerun by the readout checker.

The frozen [audit result](../code/results/inverse-interval-factor-audit.json)
binds the following source and record hashes:

| Artifact | SHA-256 |
| --- | --- |
| Public wrapper | `d081679040ed17da0991430f327589e6e320dadf859e040d922ba47757f67ab1` |
| Declared runner | `0f20bcc31c1da00dace9376ad465299ee0a608283d840b66fc46293e5886c73b` |
| Readout auditor | `1b33d18f8492294fcb2bcfebd02de64515a7082e34719da08aba4abc9a010124` |
| Saved producer run | `695905698b2480d54102da78b0f94f3126413783952224d73751b93f93fa32e9` |
| Saved readout audit | `9aae18b088d2b220431de66da6e7a3e7a1057544d5c76048785ad33f952884e0` |

Reproduce the read-only audit into a fresh local record:

```sh
python3 code/check_inverse_interval_factor.py \
  --output code/results/inverse-interval-factor-audit.local.json
```

## 4. What advances and what remains

The inverse-interval route now has a public, completely charged exact
counter and a complete verified factor-readout demonstration on the
declared small inputs. Its masks remain coupled; it does not substitute
a pointwise inverse computation for the count. Product-range exclusions
and tightening are actual parts of the acquired counting policy.

The unresolved uniform question is the cost of acquiring enough charts
or a representation that aggregates them more effectively. Repeating this
deterministic counter does not create a favorable seed distribution.
The [local-retry composition theorem](prefix-retry-composition.md)
explains how a future public randomized acquisition law could suffice:
the cost/completion ratios need only sum polynomially along the exact
prefix chain actually visited for each fixed input. This run supplies
neither that law nor a polynomial deterministic chart bound.
