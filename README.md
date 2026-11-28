# wimmelbilder

Mathematical experiments and Lean proofs about semiprime factorization, structured order sources, and coefficient feedback in polynomial quotients.

The current results are **conditional reductions, tractable contraction classes and measured experiments**. They do not prove a probabilistic polynomial-time factorization algorithm, nor a lower bound against all such algorithms. Open constructions include a sufficiently effective relation source or a polynomially evaluable representation of the multiplication-prefix count.

## Start here

- [Critical path to a polynomial expected-time theorem](notes/critical-path.md)
- [Research status and next proof targets](notes/research-status.md)
- [Polynomiality first: the exact acquisition target](notes/relation-acquisition-target.md)
- [Explicit conditional polynomial reduction](notes/polynomial-reduction.md)
- [Matrix power collisions as relation certificates](notes/acquisition-interface.md)
- [Variable-power graphs and torsion readouts](notes/relation-graphs.md)
- [A sample-dependent trace selector and its probability bound](notes/adaptive-power-selection.md)
- [Image-only collision selection and its exact kernel law](notes/image-collision-pool.md)
- [Shared anchors, independent ratios, and the forest success law](notes/image-collision-forest.md)
- [Graph covers, Reidemeister–Schreier, and compact subgroup families](notes/graph-covers.md)
- [Exact distributions of their arithmetic subgroup images](notes/subgroup-image-distribution.md)
- [Exact character kernels and adaptive subgroup sampling](notes/jacobi-subgroup-filter.md)
- [Shared monomial compilation: constructive and restricted lower bounds](notes/monomial-compilation-complexity.md)
- [Inherited subgroup images and exact projective sampling](notes/subgroup-image-critical-path.md)
- [Projective collision pools: exact probability and shared polynomial readout](notes/projective-collision-pool.md)
- [Local collision mass, concentration, and rejection cost](notes/local-collision-mass.md)
- [Quadratic norm-one sources and their exact conditioning laws](notes/torus-local-concentration.md)
- [Weighted sums, exact base rejection and adaptive close-gap search](notes/weighted-sum-search.md)
- [Gap bits and the actual search exponent at large input sizes](notes/gap-bit-complexity.md)
- [Expected weighted-search work, rare costly runs and checked truncation](notes/expected-weighted-search.md)
- [Precision-preserving counting modulo four: a new contraction target](notes/precision-two-counting-target.md)
- [Uniform prefix parity, its factoring reduction and the proposed lemma](notes/prefix-parity-reduction.md)
- [Shared polynomial contraction for affine parity with even corrections](notes/affine-mod4-contraction.md)
- [Exact local gauge compilation and its multiplication frontier](notes/affine-gauge-compiler.md)
- [Public reciprocal compression and the remaining interval count](notes/arithmetic-parity-frontier.md)
- [What fixed-precision recovery must preserve](notes/precision-preserving-recovery.md)
- [Shared modular tensors and the tensorCSP review](notes/tensorcsp-residue-review.md)
- [Parity-only factor recovery with at most two unary pins](notes/parity-isolation.md)
- [Constructed shared-residue networks and exact capped contraction](notes/shared-residue-network.md)
- [Bounded-degree Boolean closure on multiplication circuits](notes/boolean-linear-closure.md)
- [Direct adders, sampled compression trees and projected divisor checking](notes/adder-presentations.md)
- [Two shared passes for first and selected mixed moments](notes/residue-moment-contraction.md)
- [Streamed quadratic column equations at small arithmetic precision](notes/carry-column-system.md)
- [Exact carry-window restriction and its residual-state cost](notes/carry-window-counter.md)
- [Reverse differentiation for shared parity moments](notes/reverse-moment-contraction.md)
- [Case splits that strengthen projected affine covers](notes/affine-case-closure.md)
- [Random affine splits and the conditional rank-reduction theorem](notes/random-affine-refutation.md)
- [Shared matrix bases and exact case-consequence derivations](notes/case-split-derivations.md)
- [Dynamic sparse splits and their exact geometric law](notes/sparse-case-closure.md)
- [Sparse acquisition: complete catalogues and strengthened inference](notes/sparse-acquisition-path.md)
- [Iterated full affine pools and original-equation checking](notes/iterated-case-pool.md)
- [Cached pin templates with exact branch spaces](notes/cached-case-matrix.md)
- [Quadratic retention and one matrix covering all affine splits](notes/quadratic-case-saturation.md)
- [Certified cubic consequences and one affine refresh](notes/cubic-affine-refresh.md)
- [Incremental quadratic saturation with one persistent matrix](notes/incremental-quadratic-saturation.md)
- [Which changes of operators preserve the fixed point](notes/worklist-generator-invariance.md)
- [Full quadratic saturation and its declared arithmetic runs](notes/quadratic-saturation-experiment.md)
- [Independent provenance, fixed-point and size audit](notes/quadratic-saturation-audit.md)
- [A strictly stronger cubic rule without degree-four columns](notes/cubic-degree-drop.md)
- [Active cubic columns and early projected readout](notes/early-quadratic-readout.md)
- [The declared sixteen-trial public family](notes/early-quadratic-family.md)
- [Independent replay of that family](notes/early-quadratic-family-audit.md)
- [Affine elimination and geometric refresh costs](notes/affine-worklist-compression.md)
- [Boundary moments and a sufficient flatness theorem](notes/boundary-moments-and-flatness.md)
- [Exact completion of a flat space before stability](notes/flat-quotient-completion.md)
- [Fixed-degree flat completion and richer boundary sources](notes/degree-flat-completion.md)
- [Divided Frobenius and exact recursive precision](notes/valuation-frobenius.md)
- [Actual 2048/4096-bit divided-Frobenius column streams](notes/valuation-column-stream.md)
- [Least-space transport and the coefficient-ring distinction](notes/affine-refresh-formalization.md)
- [Precision reduction: candidate coverage and a scoped carry obstruction](notes/precision-reduction-and-candidates.md)
- [Quadratic projection and flatness on the factor boundary](notes/boundary-quadratic-projection.md)
- [A bounded continuation using only boundary variables](notes/boundary-quadratic-probe.md)
- [Geometric refreshes retaining every quadratic](notes/geometric-quadratic-family.md)
- [Independent audit of refreshes and cumulative costs](notes/geometric-quadratic-family-audit.md)
- [Cubic boundary relations from the full retained source](notes/higher-boundary-completion.md)
- [Independent cubic-boundary replay and exact residual zero sets](notes/higher-boundary-completion-audit.md)
- [Shared reduced bases and the improved eligible-cubic bound](notes/eligible-cubic-implementation-plan.md)
- [One exact tensor contraction through shared boundary bits](notes/shared-boundary-tensor.md)
- [All one- and two-bit restrictions from shared moments](notes/shared-boundary-moments.md)
- [Independent replay of the shared moments and all restricted counts](notes/shared-boundary-moments-audit.md)
- [Exact linear-syndrome sharing and preservation of query information](notes/syndrome-message-sharing.md)
- [Quadratic phases: compact column counts and the next compilation target](notes/quadratic-phase-path.md)
- [Exact scalar phase compiler and its coefficient bound](notes/quadratic-phase-compiler-plan.md)
- [Complete-circuit phase counts and retained work limits](notes/quadratic-phase-compiler-runs.md)
- [Two disjoint affine pieces for the original gate quadratics](notes/rank-two-affine-source.md)
- [Four-state contraction preserving all 99 restricted counts](notes/shared-boundary-syndrome.md)
- [Adaptive critical path and the evidence that changes each branch](notes/adaptive-critical-path.md)
- [Complexity results to discuss with Blake](notes/complexity-for-blake.md)
- [Selection-safe relation completion](notes/sprint-relations.md) and [accepted-relation batches](notes/sprint-sources.md)
- [Working manuscript](manuscript/conditional-annihilators-and-feedback.md)
- [Lean statements and build instructions](formalization/README.md)
- [Python experiments and reproduction](code/README.md)

## Layout

| Directory | Contents |
|---|---|
| `notes/` | Derivations, complexity assessments, experiment interpretation, and open questions |
| `manuscript/` | Developing mathematical exposition with explicit proof status |
| `formalization/` | Lean source, with hypotheses retained in theorem statements |
| `code/` | Portable Python experiments, constructed input fixtures, and saved numerical results |

## What is checked

The Lean development covers geometric-table prime support, saturation of that support into divisibility, removal of an existing exponent's contribution via a gcd, streamed powering, a coefficient-transport recurrence, and a finite controlled-process probability bound. It uses Lean's standard foundations and mathlib, with no `sorry` or additional axioms in the proofs.

Native numerical evaluations are recorded separately from kernel-checked proofs. The 2048- and 4096-bit measurements use two constructed, certified semiprimes. Their factors appear only in input certification and explicitly labeled diagnostic calculations; the public routines receive the modulus and public parameters.

The historical order-source and feedback runs found no factors. For the fixed order-source recipes, exact residual-order calculations provide much stronger information than the small sample of misses. For coefficient feedback, the saved misses supply no general success-probability conclusion. The later prime-sum search succeeds on separately constructed, certified 2048- and 4096-bit close-prime inputs. These controls test the gap-dependent branch and do not establish a general acquisition rate.

## Build and reproduce

With the pinned Lean toolchain installed:

```sh
lake exe cache get
lake build
```

The exact mathlib revision is pinned in `lakefile.toml`. See [formalization](formalization/README.md) for verification scope and optional numerical checks.

For Python:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r code/requirements.txt
```

Then follow the self-contained commands in [code/README.md](code/README.md). Large runs report actual wall time; historical times are retained as historical measurements, not promised performance.
