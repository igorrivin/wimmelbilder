# Controls for shared inverse residual normalization

The declared normalizer completed all six large expression acquisitions and preserved every requested output under independent rule replay. It removed 27 product-impossible descriptors and made two strict modulus reductions. It performed no duplicate merge or complementary-lift fusion on these six families. The retained inverse queries were not evaluated: this is a checked acquisition result, not a large parity answer or factor readout.

The producer is [shared_inverse_residuals.py](../code/shared_inverse_residuals.py). Its algebra is explained in [shared residual normalization](shared-residual-normalization.md), and its polynomial bound for the supplied finite family is proved in the [restricted acquisition note](shared-residual-acquisition-bound.md). The new observations identify a specific broader overlap-fusion test, described below, without changing the frozen producer.

## 1. Declared interface and scope

`normalize_residuals(records, output_count, caps=None)` accepts a finite XOR family. A record supplies `bits`, odd `N`, `incoming_indices`, `target_indices`, and a nonzero output bit vector `outputs`. An odd-index interval `[l,h)` represents the odd words `2j+1` for `l <= j < h`; each mask is a canonical union of such intervals. An output bit labels a separate requested scalar parity. Sharing a query descriptor does not combine different requested answers.

A complete result supplies `constant_outputs`, the retained records, their node IDs, and an immutable transformation certificate. Each event consumes parent nodes, creates child nodes, and supplies an output-constant XOR. A resource exit supplies the partial certificate and work, but no completed expression or constant answer. Original root obligations and integer-lift information remain caller-owned.

The fixed policy performs whole-half numerator transport, product exclusion, singleton/full-image reductions, one simultaneous unique-product tightening per visited width, strict smaller-modulus replacement, exact-key XOR merging, and complementary-numerator fusion with identical masks. Fiber masks are parity pushforwards, not ordinary images. Coefficient-only remnants retain their normalized flag. In particular, the implementation does not iterate same-width endpoint tightening to a fixed point; that could hide [endpoint trial division](product-tightening-cost.md). It creates no new dyadic decomposition and calls no inverse, root, chart, or factor evaluator.

The [declaration](../code/results/shared-inverse-residuals-declaration.json) precedes all producer calls. Default limits are 8,192 modulus bits, 16,384 input-integer bits, 4,096 outputs, 100,000 input records/nodes/events, 500,000 input/stored intervals, 268,435,456 logical payload bits, and 2,000,000,000 charged work units. The large phase declared the same limits except `max_bit_work = 10^13` and `max_payload_bits = 10^9`. The larger descriptor budgets were declared before the large calls, rather than selected after a failure. Every source acquisition has its separately recorded source cap and ledger.

The work and payload counters are explicit logical proxies. They include input acquisition, integer/index/vector work, candidate tests, interval processing, and certificate construction. They are not measurements of Python resident memory or a guarantee about adversarial dictionary collisions. The ordinary polynomial acquisition proof even permits a linear exact-key scan, so its conclusion does not depend on constant-time hashing. It does not include solving terminal inverse queries.

## 2. Small controls and cap exits

The [independent checker](../code/check_shared_inverse_residuals.py) recomputes every transformation from its supplied parents, checks active-node conservation and final-ID uniqueness, and compares small local and complete output parities with literal inverse counts. Its rule replay does not use the producer's transformation helpers.

The fixed suite includes all ordinary interval pairs and odd numerators at widths 1–4; 100 seeded arbitrary-mask/vector families at each width 3–8; complementary-lift shapes at widths 3–9 with equal, disjoint and partially overlapping output vectors; unique-product boxes; duplicate cancellation; and the empty family. The [saved small record](../code/results/shared-inverse-residuals-small.json) reports:

| Quantity | Result |
|---|---:|
| Regular complete calls | 17,880 |
| Cap controls | 84 |
| Complete cap controls / resource exits | 16 / 68 |
| Total actual producer calls / complete calls | 17,964 / 17,896 |
| Literal inverse values / scalar queries | 300,466 / 72,440 |
| Replayed certificate events | 47,781 |
| Strict modulus drops / complementary fusions | 119 / 60 |
| Exact-query duplicate merges | 2 |

Every incomplete cap result omits an expression answer. The cap controls that complete are also checked. The record's `counts.complete_calls` field counts regular calls only; the 16 complete cap controls are additional. The one declared pass passed without a source correction, retuned suite, or producer rerun. Its measured wall time was about 2.55 seconds.

The checked finite algebra is deliberately narrower than this Python audit. [ComplementaryLiftFusion.lean](../formalization/Wimmelbilder/ComplementaryLiftFusion.lean) proves the two-lift/fiber and output-coefficient identities. [ResidualNormalizationPotential.lean](../formalization/Wimmelbilder/ResidualNormalizationPotential.lean) proves supplied numerical potential drops and finite trace bounds; the normalized flags, interval-piece bounds and algorithmic bit costs remain ordinary implementation arguments. See the corresponding [fusion scope](complementary-lift-formalization.md) and [potential scope](residual-normalization-potential.md).

## 3. Six large expression acquisitions

The inputs use the existing public 2,048- and 4,096-bit integer fixtures. Their initial inverse moduli have 3,072 and 6,144 bits respectively; the fixture bit length and residual modulus width are different quantities.

For each fixture, the saved batch combines four previously acquired outputs: the initial factor box, its left half, a matched quarter, and a long skew box. Two additional raw even origins per fixture were fixed by the declared seed, with no selection or retry. Each origin acquires the initial and left-half decompositions through the frozen translated source. Thus the phase made six normalizer calls and eight translated-source calls. Existing saved decompositions were read, not regenerated. Root obligations and their constants were retained unchanged outside the normalized residual families.

All six acquisitions completed and passed rule replay. The [large summary](../code/results/shared-inverse-residuals-large-summary.json) binds each full compressed certificate.

| Family | Input → retained descriptors | Product exclusions | Tightenings | Strict modulus drops | Largest width before → after |
|---|---:|---:|---:|---:|---:|
| Saved 2048 | 4,115 → 4,108 | 7 | 7 | 1 | 3,072 → 3,071 |
| Origin 2048–0 | 4,099 → 4,096 | 3 | 2 | 0 | 3,072 → 3,071 |
| Origin 2048–1 | 4,100 → 4,097 | 3 | 2 | 0 | 3,072 → 3,071 |
| Saved 4096 | 8,211 → 8,204 | 7 | 7 | 1 | 6,144 → 6,143 |
| Origin 4096–0 | 8,198 → 8,194 | 4 | 2 | 0 | 6,144 → 6,143 |
| Origin 4096–1 | 8,194 → 8,191 | 3 | 2 | 0 | 6,144 → 6,143 |

Every row has zero duplicate merges, zero complementary-lift fusions, and `constant_outputs = 0`. A lower largest retained width is not itself evidence of a strict modulus replacement: all four raw-origin runs have zero such replacements, and their largest-width descriptor disappears by exclusion.

The bit length of `separate_chart_leaf_bound_sum` remains 1,034 on every 2048 case and 2,059 on every 4096 case. These are large separate-query upper-bound diagnostics, not measured evaluation costs or lower bounds on an exact joint evaluator. The completed normalization has not made the remaining factor-prefix answers cheaply available.

| Family | Charged normalizer work | Normalizer seconds | Rule-replay seconds | Compressed artifact MB |
|---|---:|---:|---:|---:|
| Saved 2048 | 61,783,131,917 | 0.304 | 0.087 | 8.03 |
| Origin 2048–0 | 69,171,444,622 | 0.276 | 0.082 | 20.03 |
| Origin 2048–1 | 69,178,852,268 | 0.302 | 0.087 | 20.08 |
| Saved 4096 | 475,984,811,202 | 0.723 | 0.214 | 30.95 |
| Origin 4096–0 | 537,148,109,749 | 0.740 | 0.193 | 77.76 |
| Origin 4096–1 | 537,044,744,769 | 0.708 | 0.195 | 77.71 |

The six calls total 1,750,311,094,527 charged work units and 104,592 replayed events. The full large phase took about **77.86 seconds**, including translated-source acquisition, replay, diagnostic construction, serialization and compression. The 0.28–0.74-second normalizer timers exclude those activities. Logical payload peaks are recorded separately; compressed file sizes are neither resident-memory measurements nor the full transient allocation. The artifacts retain full expressions and certificates, not merely summary counts.

Large rule replay checks arithmetic witnesses, canonical masks, coefficient vectors and the active ledger without evaluating retained inverses. It establishes equivalence of the acquired input and output expressions. It does not numerically certify the value of the large input expression. This phase made zero large root calls, zero residual-evaluator calls and no factor-readout attempt.

## 4. Why the identical-mask fusion did not fire

The separate [descriptor-pattern audit](../code/audit_shared_residual_patterns.py) reads the frozen certificates, verifies their compressed and uncompressed bindings, and compares exact interval masks. Its [record](../code/results/shared-residual-pattern-audit.json) contains no producer or inverse-evaluation calls. It scanned all relevant same-output, same-width phase pairs, with 48 recorded pair comparisons across the six cases. Reading, decompressing and diagnosing the artifacts took about 20.71 seconds, additional to the declared large phase.

For the saved decompositions, all input cross-half rectangles acquire numerator phase $N-2^{k-1}$ at their own width $k$. Consequently unchanged descriptors at a common width do not supply opposite phases. The one strict width reduction creates one opposite-phase pair in each saved family:

| Saved family | Output | Width | Certificate node IDs | Geometric relation |
|---|---|---:|---|---|
| 2048 | `factor_left_half` | 2,045 | 10,269 and 10,276 | Both axes overlap; neither whole mask is equal |
| 4096 | `factor_left_half` | 4,093 | 20,509 and 20,516 | Both axes overlap; neither whole mask is equal |

These are actual eligible overlaps for a broader rule, but not keys accepted by the current identical-mask fusion. The audit found no opposite-phase exact-mask pair, even before requiring common output bits.

Each raw-origin family has four same-output opposite-phase pairs: two have disjoint source masks and two have disjoint target masks. None overlaps on both axes. Applying the broader overlap rule to those particular pairs would therefore give no common rectangle. This is a reason to test a different exact operation on the saved witnesses, rather than infer progress from more random origins.

## 5. Next prototype: common endpoint grids

This section is an ordinary exact construction and a proposed next test. It is not implemented or run in the present artifacts.

Write $K_k(n;A,B)$ for inverse-rectangle parity modulo $2^k$. Suppose two queries have complementary numerators $n$ and $n+2^{k-1}$ and possibly different masks. Put $E=A\cap C$ and $F=B\cap D$. Partitioning their rectangles gives

$$
\begin{aligned}
K_k(n;A,B)+K_k(n+2^{k-1};C,D)
={}&K_{k-1}(n;\pi E,\pi F)\\
 &+K_k(n;A\setminus C,B)+K_k(n;E,B\setminus D)\\
 &+K_k(n+2^{k-1};C\setminus A,D)
   +K_k(n+2^{k-1};E,D\setminus B),
\end{aligned}
$$

where $\pi$ denotes fiber-parity pushforward, and the formula is used for $k\ge2$. Every addition is over the two-element field. Only common output coordinates participate: for vectors $\alpha,\beta$, use $\gamma=\alpha\mathbin{\&}\beta$ in this identity and leave their other coordinates untouched. The formula can turn two descriptors into five, so applying it recursively without controlling partitions would require a new growth argument.

A fixed endpoint grid supplies that control. Freeze the input family, disable new quotient tightening in this phase, and process widths in descending order. At width $k$, include zero, the odd-index domain end $2^{k-1}$, and the residues modulo $2^{k-1}$ of every initial source endpoint; do the same for target endpoints. If there are $E_A,E_B$ distinct initial endpoints, each width has $O((E_A+1)(E_B+1))$ rectangular cells, and all widths together have

$$
                  O\bigl(m(E_A+1)(E_B+1)\bigr)
$$

cells. Intersections only select existing boundaries. Fiber projection truncates an existing endpoint, and truncation through two widths equals direct truncation. A projected single interval has at most two linear pieces, so a projected cell has at most four rectangle pieces. No new endpoint value outside the fixed truncation family is needed.

For this fixed-$N$ family there are only two numerator phases at each width. Overlay all incoming rectangles by XOR updates to their cell coefficient vectors. At each cell, transfer $\gamma$ to the lower width using the parity-projected masks; retain $\alpha\mathbin{\oplus}\gamma$ and $\beta\mathbin{\oplus}\gamma$ at the current width. At width one there is no further complementary-lift step. This preserves every requested output separately, including cancellations within one requested answer and reuse across several answers.

The geometric cell count is not a free-work claim. Grid sorting, locating and applying every rectangle update, all $q$-bit output-vector operations, lower-grid redistribution and certificate storage must be charged. Even distributing each projected rectangle by a full scan of the lower grid gives a polynomial bound in the explicitly supplied family, $m,E_A,E_B,q$; a better range-update structure is an implementation choice to audit separately. Inserting new quotient-derived endpoints during this phase would invalidate the fixed-endpoint proof unless separately bounded.

The first test should use the two saved overlap witnesses above. Their common part projects to numerator phase $N$ one width lower, where it may meet an existing phase $N-2^{k-2}$ obligation. That creates a precise possible cascade. Whether it occurs, how far it reaches, and whether total terminal work falls are untested. The raw-origin nonoverlap findings must be retained alongside any positive saved-family result. No grid-acquisition theorem alone bounds the cost of the remaining terminal cell queries.

## 6. Reproduction and bindings

The frozen checker's default destinations already contain the archived records, and its small-result existence check occurs after the numerical work. Do not rerun its default CLI in the populated checkout. The following reproduction snippet checks the original bindings first and redirects every generated outcome to a new directory; `mkdir` refuses an existing destination before any producer call. The original declaration and saved fixtures remain unchanged.

```sh
python3 - <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, str(Path('code').resolve()))
import check_shared_inverse_residuals as checker

declaration = checker.load_declaration(checker.DECL)
destination = checker.ROOT / 'code/results/local-shared-residual-replay'
destination.mkdir()
checker.RESULTS = destination
small = checker.check_small(declaration)
small['declaration_binding'] = checker.binding(checker.DECL)
small['sources'] = checker.source_bindings()
checker.write_json(destination / 'shared-inverse-residuals-small.json', small)
# Optional complete large replay; retains all local artifacts and source work:
# checker.check_large(declaration, checker.DECL)
PY
```

This makes producer calls and is a reproduction recipe, not an additional run reported here.

The read-only diagnosis can safely write a separate record:

```sh
python3 code/audit_shared_residual_patterns.py \
  --output code/results/shared-residual-pattern-audit.local.json
```

The large summary records the compressed and uncompressed SHA-256 bindings for all six full artifacts. The principal source/result bindings are:

| File | SHA-256 |
|---|---|
| `code/shared_inverse_residuals.py` | `80723771a9d62943f2fec80c8da838f7e50b4b4da81803a46e4916ed2189c85a` |
| `code/check_shared_inverse_residuals.py` | `d2bd81df111e89676c3bdca335718a2e356fe329bf343c8f41337925e10f1f0d` |
| `code/results/shared-inverse-residuals-declaration.json` | `5fab3a8077808734bb044b94d1ce0185b4bc16eba7f79614e3f0028be870f46c` |
| `code/results/shared-inverse-residuals-small.json` | `9ba3124cc596f80907fa87deba7b234cf454599c4998b815a0e752cbaa7c8168` |
| `code/results/shared-inverse-residuals-large-summary.json` | `6e85d774d13ea8ab43aae5a1c129bc9fcc9f47dc4c601db84238c68b3e5d9ddb` |
| `code/audit_shared_residual_patterns.py` | `b877075d223154583b9c5aa1baf57b3bc4d519ab4ed2572532072176afa158a1` |
| `code/results/shared-residual-pattern-audit.json` | `e122325976f07082f6ebf89f210394251653ea95d8822992c97c93e60e1a6c7c` |

The useful completed result is exact, polynomially bounded acquisition for this restricted normalization policy. An expected polynomial factoring argument still needs a bound on charged joint residual evaluation along the actual visited prefix family, including failed attempts and retained root obligations. Neither the small controls, the six large acquisitions nor the current separate-query upper bounds supply that arithmetic law.
