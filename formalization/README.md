# Checked mathematical statements

Stage 399 registers [CompactKernelPoolProbes](Wimmelbilder/CompactKernelPoolProbes.lean):
eleven checked finite cutoff, compact-parity, modular-readout, integer-span,
root-fiber and lattice-inequality claims. Its
[scope receipt](../notes/compact-kernel-pool-probes-formalization.md)
separates them from the ordinary number-field, HNF and slide-reduction
proofs. Full-pool recombination is complete for the acquired certified
exponent presentation; it does not assume that presentation captures
every actual ideal relation. This stage proves no acquisition frequency
or complete factoring-time improvement.

`Wimmelbilder` is a Lean library for exact algebraic and conditional probability statements used in this project. Import it with:

```lean
import Wimmelbilder
```

The existing declaration namespace is `SemiprimeDiscussion`. The umbrella module imports all theorem-bearing modules, including `Discussion`. It does **not** assert a general polynomial-time factoring algorithm.

## Reproduce the checks

The repository pins Lean **4.35.0** in `lean-toolchain` and mathlib commit **`56a005855ea17e0b0958f73ec801ae140b0a1679`** in both `lakefile.toml` and `lake-manifest.json`. The manifest also pins mathlib's transitive dependencies.

With Lean managed by elan, run these commands from the repository root:

```sh
lake exe cache get
lake build Wimmelbilder
```

The first command obtains mathlib's build cache and requires network access on a fresh checkout. Building mathlib from source is also possible. The default `lake build` target is only the proof library.

The packaged sources were checked individually with Lean 4.35.0 against already compiled dependencies at the pinned commits, then the umbrella module was checked. Lake parsed the package configuration successfully. **A fresh network-dependent Lake build was not performed during packaging.** The completed check therefore establishes elaboration of the packaged proof sources with the pinned local dependencies, rather than success of a new dependency download or native executable build.

For an existing dependency cache, the following portable checker verifies each dependency's Git revision and recompiles the library without downloading or modifying dependencies:

```sh
python3 formalization/check_cached.py --lean lean --packages .lake/packages
```

An external cache can be supplied with `--packages`; an explicit Lean executable can be supplied with `--lean`. No machine-specific paths are stored in this repository. Build outputs go under `.lake/build/lib/lean`.

The proof sources use no `sorry`, custom axiom declarations, `unsafe`, or `native_decide`. The included `#print axioms` commands report only subsets of Lean's standard `propext`, `Classical.choice`, and `Quot.sound`. This statement concerns the library's theorem proofs; it does not turn numerical experiments into kernel-checked propositions.

## Exact proved scopes

| Module | Main checked statement | Important hypotheses and limits |
|---|---|---|
| [StreamPowers](Wimmelbilder/StreamPowers.lean) | Repeated powering satisfies `streamPower (u ^ E) S k = u ^ (E * S ^ k)`. The corresponding `ZMod`, canonical-residue, and executable `Nat.powMod` identities are also proved. | The monoid identity needs no primality or unit assumption. It does not prove the correctness or running time of an external native arithmetic library. |
| [GeometricSupport](Wimmelbilder/GeometricSupport.lean) | A prime divides some `b^j - b^i`, with `i < j ≤ m`, exactly when it divides `b` or some `b^k - 1`, with `1 ≤ k ≤ m`. | The public statement assumes prime `r`, `b ≥ 2`, and `m ≥ 2`. A helper proves the same divisibility equivalence for every natural base. Subtraction is natural truncated subtraction. |
| [SupportSaturation](Wimmelbilder/SupportSaturation.lean) | If every prime divisor of `a` divides `S`, then `a ∣ S^n`. | Requires `a > 0`, `S > 0`, and `a < 2^n`. It assumes support coverage rather than constructing it. |
| [ResidualAnnihilator](Wimmelbilder/ResidualAnnihilator.lean) | Coverage of the prime divisors of `a / gcd(a,E)` implies `a ∣ E*S^n`. Thus `x^a = 1` implies `x^(E*S^n) = 1`. | Requires the same positivity and size bound. `E` may be zero. The element theorem works in any monoid and does not require `a` to be the exact order. |
| [TransportRecurrence](Wimmelbilder/TransportRecurrence.lean) | For `scale(k)=u^(k/r)*v^((N-k)/s)`, increasing `k` multiplies by `u` exactly when `r ∣ k+1`, and by `v⁻¹` exactly when `s ∣ N-k`. Also `scale(0)=v^(N/s)`. | Requires a commutative group, positive `r,s`, and `k < N`. These assumptions justify the inverse and natural-quotient boundary rules. |
| [ControlProbability](Wimmelbilder/ControlProbability.lean) | The explicitly defined rational uniform-control probability lies in `[0,1]`. Reachability within `d` steps with at most `B` available actions implies probability at least `B^(-d)`. At most 60 controls and a path of length at most two give `1/3600`. | Requires `B ≥ 1` and an explicit reachability premise. The theorem does not prove that arbitrary arithmetic states have such a path. Probability is defined by a finite recursion, with fresh uniform choices at each state and success absorbing. |
| [Discussion](Wimmelbilder/Discussion.lean) | `filtered_stream_annihilates` composes residual-support saturation with the powering-stream identity. | It retains the residual-support premise. It does not assert a source-acquisition theorem or a factoring-success probability. |

## Proofs added during the focused sprint

| Module | Checked result | Remaining scope |
|---|---|---|
| [InitialDistribution](Wimmelbilder/InitialDistribution.lean) | A fraction `alpha` of initial states with short successful paths yields success at least `alpha * B^(-d)`. | The good initial set and its reachability are premises. |
| [RestartBound](Wimmelbilder/RestartBound.lean) | `(1-p)^k <= 1/(1+k*p)`; `k*p >= 1` gives failure at most one half. | Interpreting the left side as a failure probability requires independent attempts. |
| [CollisionCertificate](Wimmelbilder/CollisionCertificate.lean) | A collision of filtered powers yields a positive scalar annihilator; finite weighted-catalog inequalities control fresh-sample transfer. | Acquisition rates are not supplied. |
| [SmallPrimeCompletion](Wimmelbilder/SmallPrimeCompletion.lean) | Large-prime coverage and a certified cyclic-coordinate relation imply `a` divides `M*(B!)^n`. | The group-to-coordinate interpretation and halving success law are not formalized here. |
| [CayleyFeedback](Wimmelbilder/CayleyFeedback.lean) | Exact field identities conjugate a particular quadratic feedback map to powering, including the iterate formula. | The separate basin counts and arithmetic acquisition estimates are ordinary mathematical proofs. |
| [PrimeDeficiencyProbability](Wimmelbilder/PrimeDeficiencyProbability.lean) | Exact cyclic-coordinate deficiency probability `1/r`, finite union and cutoff bounds, and subtraction under arbitrary selection. | The full semiprime reduction and expected bit complexity still combine these with ordinary mathematical arguments. |

See [relation completion](../notes/sprint-relations.md) and [accepted batches](../notes/sprint-sources.md) for the conditional reduction and its explicit acquisition premise.

## Polynomiality-first stage

[RelationExistence](Wimmelbilder/RelationExistence.lean) proves that every element of a finite cancellative monoid has a positive relation bounded by the monoid cardinality. In a group of size less than `2^n`, an `n`-bit relation therefore exists for every sample. This is an existence statement, not a polynomial-time algorithm for computing the order.

[AcceptedBatch](Wimmelbilder/AcceptedBatch.lean) checks the conditional deficiency bound `1/(r*tau)`, including finite accepted subsets of cyclic coordinates; finite history-weighted survival; the tail `2^(-t)`; and the union bound becoming at most one half. Its acceptance lower bound, per-history fresh-coordinate law, and correspondence to the actual acquisition algorithm remain explicit assumptions. No independence of accepted outputs is required by these inequalities.

The [acquisition target](../notes/relation-acquisition-target.md) identifies the open algorithmic premise. The [explicit expected-bit-cost reduction](../notes/polynomial-reduction.md) combines these with ordinary mathematical arguments. These proofs do not formalize a machine cost model or establish an unconditional factorization algorithm.

## Matrix-collision compiler

[PowerPermutationCertificate](Wimmelbilder/PowerPermutationCertificate.lean) proves the iterated power-label identity, annihilation from a supplied cycle, positivity of the product of differences, coverage of cycles of length at most `r`, and the explicit bound `P <= a^(r*r)`. The spectral argument producing local permutations from characteristic-polynomial equality and the repeated-prime lift are ordinary mathematical proofs in [the acquisition interface](../notes/acquisition-interface.md). The module does not claim to formalize those steps or to find the required collisions efficiently.

## Variable-power relation graphs

[VariablePowerCycle](Wimmelbilder/VariablePowerCycle.lean) checks propagation along varying edge exponents, the closed-cycle annihilator, positivity when the two products differ, and its bit-size bound. [RootedRelationGraph](Wimmelbilder/RootedRelationGraph.lean) checks the join of two unreduced root-path certificates and the commutative normalization-defect identity. It never cancels a common exponent without retaining its root-of-unity defect.

The [graph extractor](../notes/relation-graphs.md) uses a spanning tree and an edge scan. Its Python search, bit-cost analysis, and the unresolved probability of acquiring useful edges are not formalized by these algebraic lemmas.

## Adaptive trace selector

[TracePowerSelector](Wimmelbilder/TracePowerSelector.lean) checks the reciprocal-trace difference factorization and, over a field, the equivalence between trace equality and two scalar power conditions. Nonzero bases and natural-exponent subtraction hypotheses are explicit. The [selector note](../notes/adaptive-power-selection.md) supplies the separate conditional-fiber counting proof, including the exponentially small upper bound for this particular adaptive rule on balanced inputs. The probability bound is not formalized by these algebraic lemmas.

## Collision fibers

[CollisionFiber](Wimmelbilder/CollisionFiber.lean) proves that ordered pairs in a homomorphism fiber are equivalent to one fiber element and one kernel element. For every specified kernel ratio it checks an exact fiber-cardinality equality. The group need not be commutative. The finite iid interpretation, image-only selection theorem, birthday law, and halving probability are ordinary proofs in [the collision-pool note](../notes/image-collision-pool.md).

[CollisionStar](Wimmelbilder/CollisionStar.lean) extends this to an arbitrary family sharing one anchor. The complete vector of kernel ratios and the anchor determine all the lifts bijectively, and every fixed ratio vector has the same fiber cardinality. The joint iid interpretation across image classes, occupancy recurrence, and expected stopping cost are ordinary proofs in [the forest note](../notes/image-collision-forest.md).

## Covers and integer relation witnesses

[GraphCovers](Wimmelbilder/GraphCovers.lean) checks constant-label cycle closure, containment in the product for bounded lifted lengths, and the distinct squaring and multiplication-transport closure laws. These are group identities with supplied closure hypotheses, not a formalization of combinatorial covers or a construction of the closure.

[MonomialCertificate](Wimmelbilder/MonomialCertificate.lean) checks integer combinations of verified multiplicative relations and the selected-coordinate witness `B*z = M*e_j`. A nonzero signed `M` gives the positive relation with exponent `M.natAbs`. Singular and rectangular relation arrays are allowed; commutation is explicit. The determinant/adjugate specialization, Reidemeister–Schreier arguments, subgroup-family counts, and bit costs are ordinary proofs in [the cover note](../notes/graph-covers.md).

[CompactSubgroups](Wimmelbilder/CompactSubgroups.lean) proves that the graph of a linear map is the kernel of the syndrome `(x,y) ↦ y-Ax`, that the syndrome is surjective, and that distinct maps have distinct graphs. It also checks triangular coordinates and explicit graph/fiber equivalences. These support the ordinary finite binary counts and compact sampler in the cover note; no arithmetic acquisition probability is asserted.

## Arithmetic subgroup images

[SubgroupPowerImage](Wimmelbilder/SubgroupPowerImage.lean) proves that power containment passes through a surjective group homomorphism, and relates it to the exponent of an actual normal quotient. In a commutative group it checks the compiled-monomial containment `K^ell ≤ S ≤ K` through explicit generator membership. The semiprime quotient dimension, number of possible subgroup images, and exact uniform/conditioned matrix laws in [the distribution note](../notes/subgroup-image-distribution.md) are ordinary mathematical proofs.

[CharacterFilteredImage](Wimmelbilder/CharacterFilteredImage.lean) checks the character-kernel upper bound and strictness from a witnessed nontrivial character value. [CharacterKernel](Wimmelbilder/CharacterKernel.lean) proves exact generation of the restricted two-valued character kernel, including positive pivot corrections that require no inversions. The character bits, nontrivial involution, and pivot membership are explicit hypotheses. Jacobi evaluation, the Python implementations, gate-count optimality, and the bit costs in [the kernel note](../notes/jacobi-subgroup-filter.md) remain separate ordinary arguments and checks.

[EqualityPartition](Wimmelbilder/EqualityPartition.lean) identifies absence of a collision in exactly one coordinate with matching equality relations, injective support projections, and a compatible bijection between occupied images. [CollisionDerivative](Wimmelbilder/CollisionDerivative.lean) proves the derivative-product readout identity and its nonunit-difference equivalence over every commutative ring. The exact projective counts, sampling laws, gcd refinement and bit costs in [the pool note](../notes/projective-collision-pool.md) remain ordinary proofs.

`CollisionDerivative` imports `Mathlib.Algebra.Polynomial.Derivative`. A complete pinned Mathlib build supplies it normally. The local partial cache lacked that module and ten dependencies; these were compiled into an ignored `.lake/derivative-overlay` without modifying the pinned sources or existing cache. To reuse such an existing overlay, append `--dependency-overlay .lake/derivative-overlay` to the cached-check command. The checker itself only reads dependencies and still checks all source revision pins.

[LocalCollisionMass](Wimmelbilder/LocalCollisionMass.lean) checks the exact weighted one-coordinate mismatch count, its squared-marginal identity, and the lower bound by the absolute difference of marginal squared masses. It requires no independence between coordinates; normalization and independent sampling remain separate assumptions. [QuadraticNormCoordinates](Wimmelbilder/QuadraticNormCoordinates.lean) checks quadratic norm multiplicativity, the norm-one coordinates over any commutative ring with a supplied scalar inverse, the field division version, and the two field coordinate-collision implications. Finite-field torus orders, uniformity, character conditioning and costs are ordinary proofs in [the torus note](../notes/torus-local-concentration.md).

## Weighted-sum certificates and finite search

[WeightedSumCertificate](Wimmelbilder/WeightedSumCertificate.lean) checks
the weighted discriminant identity, the two integer root candidates, and
the local exponent reduction in a monoid with a supplied relation.
[WeightedSumSearch](Wimmelbilder/WeightedSumSearch.lean) checks the
prime-sum exponent identity from a supplied product annihilator, the
first-simultaneous-divisibility lemma, and exact quotient/remainder
coverage of a finite interval. The cyclic-order counts, CRT interpretation,
Python search and expected bit-cost bound in
[the weighted-sum note](../notes/weighted-sum-search.md) are ordinary
proofs and numerical checks, not asserted by these Lean lemmas.

[GapCost](Wimmelbilder/GapCost.lean) checks the consecutive-square
certificate for a narrow gap, the exact window identity, and the
integer bound `0 ≤ S-L ≤ D^2/(2*L)` under its stated square and
positivity hypotheses. Root computation, bit-scale estimates and
algorithm costs in [the gap note](../notes/gap-bit-complexity.md)
remain ordinary arguments.

[CostTruncation](Wimmelbilder/CostTruncation.lean) proves that a finite
weighted successful mass loses at most total weighted cost divided by
a positive cutoff, and the resulting half-mass retention criterion.
Weights and costs are nonnegative rationals; normalization and
cost-success independence are not required. The interpretation for
randomized algorithms, stochastic stopping times and expected restart
bit costs in [the expected-work note](../notes/expected-weighted-search.md)
remains an ordinary proof.

[SquareZeroContraction](Wimmelbilder/SquareZeroContraction.lean) proves
the finite product and contraction expansions for pairwise annihilating
corrections, including the actual ring `ZMod 4`. Its arbitrary assignment
set can be exponentially large; the identity alone is not an evaluator.
[AffineFiberParity](Wimmelbilder/AffineFiberParity.lean) proves the
fiber/kernel equivalence and the odd-count/unique-solution equivalence
for finite Boolean affine systems. Gaussian correctness and machine
costs in [the shared evaluator note](../notes/affine-mod4-contraction.md)
are ordinary proofs.

[ModularConjunction](Wimmelbilder/ModularConjunction.lean) proves that
pairwise coprime congruences on one shared assignment combine to the
product modulus, and become exact equality under an explicit range bound.
It checks equality of the filtered solution sets and an indicator-count
identity. A separate theorem checks componentwise contraction in a product
coefficient ring. None of these identities presumes independent witnesses
or inexpensive contraction.

[BooleanConsequences](Wimmelbilder/BooleanConsequences.lean) checks
soundness of evaluated equation combinations and Boolean reduction, and
exact count preservation by rechecking an acquired candidate set that
contains all genuine solutions. It does not prove bounded-degree
completeness. [TwoPointIsolation](Wimmelbilder/TwoPointIsolation.lean)
checks parity partitions, isolation of two distinguishable solutions by
one coordinate pin, and singleton bit readout by a second pin. The
semiprime interpretation, query count and expected-work amplification in
[the parity note](../notes/parity-isolation.md) remain ordinary proofs.
[DirectAdder](Wimmelbilder/DirectAdder.lean) checks direct full/half-adder
equations, their integer interpretation, unique outputs and the direct
equations' derivations from expanded full-adder equations.
[MomentReadout](Wimmelbilder/MomentReadout.lean) checks the selected
mixed-moment row readout over the actual field `ZMod 2`.
[CarryColumns](Wimmelbilder/CarryColumns.lean) checks weighted carry
telescoping over a commutative ring and the natural-number carry bound.
[ProjectionReadout](Wimmelbilder/ProjectionReadout.lean) checks exact
finite count preservation when the observed projection is injective on
genuine solutions and an acquired candidate pool covers its image.
The corresponding compilers, packed coefficient costs, affine-image
algorithm and completeness premises remain ordinary proofs or open
construction targets.
[CarryWindows](Wimmelbilder/CarryWindows.lean) checks finite binary-window
unrolling, its endpoint correction, the recurrence when `2^h = 0`, and
uniqueness from a terminal carry. It does not count the resulting interval
predicates. [ReverseDifferentiation](Wimmelbilder/ReverseDifferentiation.lean)
checks exact square-zero perturbations and the forward/reverse derivative
pairing for fixed addition/product expressions over a commutative ring.
The shared-DAG implementation, tape costs, and the residual-prefix state
bound in the manuscript remain ordinary proofs or numerical checks.
[AffineCaseSplit](Wimmelbilder/AffineCaseSplit.lean) checks Boolean case
partition, sound branch-hull/intersection coverage, gated consequences,
and the exact finite-affine-combination hull of two Boolean points.
It also checks the count of nonzero functionals annihilating a nonzero
vector and the resulting one-third inequality in dimension at least two.
The public ambient rejection sampler, closure implementation, and expected
rank-reduction theorem conditional on an effective refuter are ordinary
arguments, not a proved refutation-rate guarantee.
[SparseAffineSplit](Wimmelbilder/SparseAffineSplit.lean) checks an exact
singleton/pair equation description of two Boolean points, with a unique
extension certificate for its independent rows. It proves that distinct
coordinate labels give nonconstant sparse forms, counts favorable pairs,
and checks both the one-third bound and its sharp finite minimum.
These are structural and sampling statements; acquiring the unknown
equations and proving empty cases remain separate algorithmic tasks.
[PinTemplate](Wimmelbilder/PinTemplate.lean) checks additive normal-form
identities, the sparse pin-template formula, and exact replacement of
extension rows while retaining a fixed base kernel. The replacement
theorem assumes idempotence and preserves intersection with any fixed
predicate, including the affine-column subspace. It does not construct
the elimination map, verify the Python cache, or prove a progress rate.
[QuadraticCaseSplit](Wimmelbilder/QuadraticCaseSplit.lean) checks the
Boolean common-case certificate identity, strict new quadratic AND
consequences despite no nonzero affine consequence, exact quadratic
truth-table completion for AND, and an abstract strict-rank pass bound.
The polynomial-ring degree filtration, saturation operator and matrix
complexity bounds remain ordinary proofs; arithmetic completeness is open.
[QuadraticWorklist](Wimmelbilder/QuadraticWorklist.lean) checks abstract
linear worklist reachability, the stable-envelope invariant, terminal
leastness, and a queue cardinal bound under injective pivot labels.
It assumes the low subspace and multiplication operators; Boolean degree
identification, echelon implementation and bit costs remain ordinary proofs.
[WorklistGenerators](Wimmelbilder/WorklistGenerators.lean) checks that
mutually spanning affine operator families, including the identity, give
the same exact prolongation and low-space step. It makes no assertion
about costs or partial outputs under resource caps.
[SemanticFixedPoint](Wimmelbilder/SemanticFixedPoint.lean) checks the
stability of a low evaluation kernel and an explicit two-point
surjectivity witness. The rank-nullity identification used by the
semantic certificate remains an ordinary proof.
[CubicDegreeDrop](Wimmelbilder/CubicDegreeDrop.lean) checks the identities
and coefficient-kernel calculation of a strict example for a stronger
Boolean multiplication rule. It does not implement that rule or prove
arithmetic completeness.
[EarlyQuadraticReadout](Wimmelbilder/EarlyQuadraticReadout.lean) checks
the active-coordinate low-intersection identity, equality preservation
under an injective encoding, and preservation of a terminal useful event
by monitoring every change of the observed state. The last statement
compares one continued trajectory; it does not equate capped runs with
different costs or pivot orders.
[FilteredProjection](Wimmelbilder/FilteredProjection.lean) checks a
map/intersection equality when the filtered projection kernel is
available, and the resulting transport of a stable space. The Boolean
affine-ideal identification, geometric refresh cost, boundary-dual
extension and flatness theorem in the notes remain ordinary proofs.
[AffineRefresh](Wimmelbilder/AffineRefresh.lean) checks low-preimage
stability and recovery, transport of the least stable space, and a finite
integer geometric-shrink bound. Its filtered-kernel and operator
compatibility hypotheses remain explicit.
[FlatQuotientDescent](Wimmelbilder/FlatQuotientDescent.lean) checks that
an intertwined surjective projection killing the idempotence and
commutator defects gives the corresponding descended identities. It also
checks invariance of the projection kernel. The exact Boolean flat-space
completion algorithm and its complexity are ordinary proofs in
[the completion note](../notes/flat-quotient-completion.md).
[BoundaryProjection](Wimmelbilder/BoundaryProjection.lean) checks
prolongation containment through a supplied affine substitution, stable
preimages, lifting of every reached low boundary row, and transfer of
vanishing. It permits a noninjective substitution. The acquired kernel,
boundary-flatness candidate theorem and spectral readout are separate
ordinary arguments and bounded implementations.
[NilpotentFlatness](Wimmelbilder/NilpotentFlatness.lean) checks that
powers of a surjective scalar action remain surjective, and that a
surjective nilpotent scalar action forces the module to be zero. This
is the lifting step in the module-flatness/reduced-field-flatness
equivalence. The quotient interpretation and carry-system obstruction
remain ordinary proofs.
[ValuationFrobenius](Wimmelbilder/ValuationFrobenius.lean) checks
precision-reduced content cancellation, the exact recursive divisibility
equivalence for the divided Frobenius defect, representative independence,
addition and Boolean-term certificates, and the full-adder identities.
Polynomial support construction, degree growth, and a mixed-precision
inference algorithm are not formalized.
[ValuationPacket](Wimmelbilder/ValuationPacket.lean) checks that a supplied
divided-defect sequence gives an exact finite parity packet for a power
of two, including every initial subpacket. It does not assert cheap
construction of the polynomial sequence.
[ArithmeticCubicWitness](Wimmelbilder/ArithmeticCubicWitness.lean) checks
two cubic product normal forms, their quadratic combination and vanishing
consequence in a commutative algebra over `ZMod 2`. It also checks the
exact disjoint affine decomposition of the cubic's zero set over `ZMod 2`.
Acquisition of this row from the arithmetic source is certified separately
by Python row identities, not by this Lean module.
[RestrictedPivotKernel](Wimmelbilder/RestrictedPivotKernel.lean) checks
that the kernel inside a reduced row span is obtained from the allowed
pivot rows, while retaining all remaining projection equations. The
systematic kernel updates and their improved time/storage bounds remain
ordinary proofs with bounded primitive checks.
[SharedSeparator](Wimmelbilder/SharedSeparator.lean) checks finite
contraction through one shared separator, the conjunction-count identity,
and the contraction of two supplied eight-entry tables. It does not
formalize acquiring those tables from the arithmetic preimage or establish
a general contraction-width bound.
[RestrictedMoments](Wimmelbilder/RestrictedMoments.lean) checks the
additive identities recovering every one- and two-bit restricted count
from supplied total, first and second moments, including the diagonal.
It also checks the conditional product formula for cross-private mixed
moments at a common separator. Table acquisition and bit costs are separate.
[SharedPushforward](Wimmelbilder/SharedPushforward.lean) checks exact
contraction by fiber sums when one factor depends on a supplied quotient
label. The other factor need not be invariant. Its corollaries retain
the cardinalities of pinned, unequal or empty fibers, without division.
Linear-syndrome acquisition and schedule complexity remain ordinary proofs.
[PinRankGrowth](Wimmelbilder/PinRankGrowth.lean) checks local excess
inequalities for a supplied monotone modular lattice rank, under joins,
intersections and adjoining one rank-one element. The subspace
instantiation and induction over a factor-consuming schedule are
ordinary proofs; it does not acquire a small arithmetic rank.
[PrefixParityIsolation](Wimmelbilder/PrefixParityIsolation.lean) checks
unique odd-block isolation for a supplied disjoint cover of a singleton
support, its two-point side specialization, and parity selection inside
a singleton prefix. Dyadic construction, the query bound and the
uniform factoring reduction are ordinary proofs.
[QuadraticPhaseElimination](Wimmelbilder/QuadraticPhaseElimination.lean)
checks Boolean sign multiplication, exact one- and two-variable phase
sums, and even/odd convolution identities. General quadratic elimination,
phase-list compilation and their complexity bounds are ordinary proofs
or explicitly open acquisition targets.
[QuadraticPhaseStep](Wimmelbilder/QuadraticPhaseStep.lean) checks exact
one-variable affine-phase summation and substitution under a supplied
pin, including arbitrary integer-valued functions. Affine pivot
acquisition, the compiler implementation and coefficient bounds are
ordinary proofs or numerical checks.
[RankTwoAffineSplit](Wimmelbilder/RankTwoAffineSplit.lean) checks the
exact two-branch natural-number indicator decomposition of uv+l=0,
its zero-set equivalence and disjointness over ZMod 2. Polar rank and
the extraction of affine u,v,l are not formalized by that module.
[RankTwoOrientations](Wimmelbilder/RankTwoOrientations.lean) checks the
swapped and sum-coordinate decompositions, their exact indicator splits,
and that a nonzero pair difference is distinguished by exactly two of
the three cuts. This is a local finite count, not a global completion
probability or compiler-work bound.
[ParallelCosetMerge](Wimmelbilder/ParallelCosetMerge.lean) checks the
coordinate equations for the affine union of two distinct parallel
fibers, their disjointness, and the exact equal-weight natural-number
indicator identity. Pullback through a supplied syndrome map is included;
canonical row reduction, merging policy and work bounds remain separate.
[AffineBundleCount](Wimmelbilder/AffineBundleCount.lean) checks the exact
equal-weight count of fibers of a supplied additive map, with kernel
multiplicity and a supplied exact quotient test. It includes arbitrary
target pullbacks. Rank-nullity, quotient acquisition and compiler cost
are ordinary mathematical steps, not claims of this module.
[AffineParityStep](Wimmelbilder/AffineParityStep.lean) checks reduction of
finite weighted sums/products to F2, duplicate cancellation, forced
substitution, free-bit cancellation and the parallel-merge parity identity.
All variable-dependent factors and pins must be included before summation.
[QuadraticParitySource](Wimmelbilder/QuadraticParitySource.lean) checks
the overlapping two-affine-piece identity in F2, not an integer partition.
[SwitchedAdderStep](Wimmelbilder/SwitchedAdderStep.lean) checks one
switched full-adder bit after substituting its sum equation.
[CarryStateTelescope](Wimmelbilder/CarryStateTelescope.lean) checks the
natural-number weighted recurrence and its endpoint product certificate.
Bits, unique states and the complete cubic source are ordinary proofs.
[FactorSwapParity](Wimmelbilder/FactorSwapParity.lean) checks evenness of
a finite symmetric factor-pair predicate on a nonsquare input. It needs
no supplied factors. This certifies the unpinned equal-length scalar
query only; pinned queries and intermediate messages remain separate.
[CarryRowAffineSplit](Wimmelbilder/CarryRowAffineSplit.lean) checks the
four-piece natural-number indicator identity, disjoint branch labels,
and the overlapping F2 variant. It requires the explicit shared-selector
decomposition; it does not find one for an arbitrary cubic or formalize
the source builder, witness transport or contraction cost.
[GlobalAffineRefresh](Wimmelbilder/GlobalAffineRefresh.lean) checks exact
substitution of an arbitrary supplied forced tuple, including weighted
observables and restrictions. Gaussian acquisition and compiler costs
remain ordinary arguments and implementation checks.
[AffineMomentCancellation](Wimmelbilder/AffineMomentCancellation.lean)
checks that total, first and second affine moments vanish on a supplied
three-free-bit chart, including arbitrary remaining parameters. Obtaining
that chart from an affine support of dimension greater than two is an
ordinary Gaussian argument. Discarding such terms is justified only
after the full message has been acquired, for the specified moments.
[AffineSmallMoments](Wimmelbilder/AffineSmallMoments.lean) checks total,
first and selected second-moment formulas on supplied line and plane
charts. In particular, a plane's second moments depend only on its two
directions. Gaussian chart acquisition and the full shared readout
implementation remain separate.
[BoundaryObservable](Wimmelbilder/BoundaryObservable.lean) checks that an
all-observable invariant under a supplied injective chart is equivalent
to pointwise pullback and zero weight outside the chart image.
[BooleanDegreeCancellation](Wimmelbilder/BooleanDegreeCancellation.lean)
checks unused-coordinate cancellation for arbitrary finite Boolean
coordinate sets and finite weighted sums of proper-support monomials.
Acquiring degree bounds from affine intersections remains an ordinary
Gaussian argument.
[AffineXorCompression](Wimmelbilder/AffineXorCompression.lean) checks the
XOR of two zero tests as one complementary-sum test, including a common
weight and supplied pullbacks. Acquiring a common affine hull and its
codimension certificate is not formalized by that module.
[RowSpaceIntersectionCertificate](Wimmelbilder/RowSpaceIntersectionCertificate.lean)
checks that the projected dependency kernel of two supplied additive
maps has image exactly their common image. The Gaussian provenance
algorithm and affine consistency checks remain separate.
[HyperplaneSignature](Wimmelbilder/HyperplaneSignature.lean) checks the
adjusted generators of a binary functional's kernel, their spanning
combination formula and its coordinatewise vector lifting. Canonical
signature acquisition and indexing costs are ordinary arguments.
[HyperplaneSignatureCoverage](Wimmelbilder/HyperplaneSignatureCoverage.lean)
checks the equivalence of kernel coefficients and off-pivot coefficients,
exact equality of their row images, and independence under a supplied
injective original row map. Canonical ordering, dimension counts and
indexing costs remain ordinary arguments.
[CommonSupportExtraction](Wimmelbilder/CommonSupportExtraction.lean)
checks that a supplied support common to every summand can be imposed
on their sum, with arbitrary remaining factors and observables. It applies
over a semiring, including F2; acquiring common rows and the randomized
rank-spread hull procedure are not formalized by this module.
[AffineProfilePotential](Wimmelbilder/AffineProfilePotential.lean)
defines the normalized rank profile and checks its term-count bound,
uniform rank-drop invariance, surviving-subset monotonicity and tensor
join bound from supplied rank/intersection hypotheses. Gaussian rank
acquisition, pair-recompression monotonicity and the sampling laws remain
ordinary mathematical arguments.
[BalancedProfileTree](Wimmelbilder/BalancedProfileTree.lean) checks a
supplied binary-tree recurrence bounded by a constant times the sum of
children, including bounds on every subtree and uniform leaf/height
premises. The annotations can be term counts or profiles. Acquisition,
random conditional means and arithmetic recurrence premises are separate.
[CarryPrefixComparator](Wimmelbilder/CarryPrefixComparator.lean) checks
the exact fixed-digit carry/comparator equivalence, its unique private
accumulator and range bounds, plus the free-low-bit variant.
[ComparatorPrefix](Wimmelbilder/ComparatorPrefix.lean) checks the
arbitrary-length positive first-difference expansion, disjointness,
parity cast and equivalence with a three-state comparison fold. The
minimum-profile and affine-escape estimates remain ordinary proofs.
[RandomBalancedCut](Wimmelbilder/RandomBalancedCut.lean) checks exact
rounded cut cardinalities, balanced child bounds, local crossing
cardinalities, the span bound and finite weighted double counting.
Random-bit acquisition, rejection probabilities and conditional size
recurrences remain ordinary arguments.
[ComparatorBorrow](Wimmelbilder/ComparatorBorrow.lean) checks the
unique binary subtraction step, its supplied-row telescope, the final
borrow comparison under explicit bounds, and the parallel product for
supplied Boolean-coordinate masks. The nilpotent-shift series identity,
series-parallel network induction and bounded-pin stack construction
remain ordinary proofs. The two new modules and umbrella passed the
pinned cached checker; this stage did not rebuild all older modules.
[GuardedPermutationMasks](Wimmelbilder/GuardedPermutationMasks.lean)
checks finite masked graph contraction, shared parameters, parallel
restrictions and the affine-unit composition law with its ordered shift.
[SelectorPrefixIntervals](Wimmelbilder/SelectorPrefixIntervals.lean)
checks the exact selector interval, endpoint bounds and finite state count.
[FixedSelectorFiber](Wimmelbilder/FixedSelectorFiber.lean) checks affine
carry states from a supplied prefix baseline, uniqueness, quotient form
and the no-wrap product equivalence. Congruence acquisition, Euclidean
floor summation, digit-mask counting, quantile unranking and the final
inverse-interval count are not asserted to be formalized by these modules.
All three new modules and the registered umbrella passed targeted cached
checks; no full rebuild of the older modules was performed this stage.
[InverseInvolutionParity](Wimmelbilder/InverseInvolutionParity.lean)
checks arbitrary-mask involution cancellation, inverse-map fixed points
and scaled-target parity. [SquareZeroInverse](Wimmelbilder/SquareZeroInverse.lean)
constructs a perturbed unit and proves its exact affine inverse on a
square-zero chart. Chart acquisition and modular square-root algorithms
remain ordinary proofs with separate numerical controls.
[RetryCostComposition](Wimmelbilder/RetryCostComposition.lean) removes a
supplied finite weighted retry self-loop, retains the actual successful
continuation weights, and checks sequential and finite history-weighted
cost bounds. Infinite expectation, termination, conditional histories
and arithmetic completion probabilities are not formalized by that
finite algebra. These three modules and the registered umbrella passed
targeted cached checks; no full rebuild of earlier modules was made.
[MaskedOrbitPeeling](Wimmelbilder/MaskedOrbitPeeling.lean) checks finite
fixed-point/boundary peeling, unique unmatched representatives and the
rectangle remainder bound. [BoundedScaleRay](Wimmelbilder/BoundedScaleRay.lean)
checks bounded cross-product equality, a unique primitive-ray parameter
and its modular converse with explicit coprimality.
[HalfTurnMaskSplit](Wimmelbilder/HalfTurnMaskSplit.lean) checks the exact
two-state mask identity, its finite aggregate, and supplied-bijection
transport of involutions and commutation. Floor-sum boundary acquisition
and dyadic endpoint bounds are separate ordinary proofs. These three
modules and the registered umbrella passed targeted cached checks.
[PrefixBudgetRecurrence](Wimmelbilder/PrefixBudgetRecurrence.lean) checks
finite cost-level and supplied-piece partitions, clipped prefix
differences, and the two-copy lift used by low-prefix budget pools.
[ResidualMenuLowerBound](Wimmelbilder/ResidualMenuLowerBound.lean) checks
the Cartesian sum-of-minima lower bound and its supplied zero-overlap
residual-menu instance. These two new modules and the registered umbrella
passed targeted cached checks; no full rebuild of earlier modules was
performed this stage.
[VisitedProfileCap](Wimmelbilder/VisitedProfileCap.lean) checks finite
weighted first-moment cap bounds over supplied visited occurrences,
including cumulative caps and node-count control when each size is at
least one. A separate complete-attempt cost bound and supplied retry
equation give the checked retry conclusion. Visits, sizes and costs may
depend on the same seed. This module and the registered umbrella passed
targeted cached checks. Its [formal scope](../notes/visited-profile-cap-formalization.md)
is distinct from the ordinary [execution-coupling and expected-work argument](../notes/expected-visited-contraction.md).
[ComplementaryLiftFusion](Wimmelbilder/ComplementaryLiftFusion.lean)
checks the actual two-lift remainder partition, congruence-count fusion
with both operand fiber weights, and the output-vector identity for
unequal coefficient supports. Ordinary set projection cannot replace
fiber parity when two lifts collide. Its [formal scope](../notes/complementary-lift-formalization.md)
separates those identities from mask acquisition and implementation.
[ResidualNormalizationPotential](Wimmelbilder/ResidualNormalizationPotential.lean)
checks structural decrease of $2P+R$ for supplied incidence mass $P$
and active-object count $R$, the exact partial-vector fusion loss,
finite structural trace bounds, and marked-step bounds with arbitrary
nonincreasing administrative steps. Its [scope note](../notes/residual-normalization-potential.md)
does not assert a bound on the number or work of unmarked steps.
Both new modules and the registered umbrella passed targeted cached checks.

[PartialMaskFusion](Wimmelbilder/PartialMaskFusion.lean) extends the
congruence identity to overlapping, unequal masks by an exact five-piece
rectangle partition. It also preserves every output coordinate and
checks the finite weighted Boolean overlap-charge identity on the same
seed space, without an independence assumption. Its
[scope note](../notes/partial-mask-fusion-formalization.md) separates
these identities from endpoint-grid acquisition, evaluator costs and
the ordinary conditional drift argument. The module and registered
umbrella passed targeted cached checks.

The symbolic all-origin profile acquisition theorem, polynomial dependence
of pool count/rank/unrank on the **numerical** budget, and the geometric
all-origin application of the residual-menu bound are ordinary proofs
with separate code checks. They are not formalizations of the Python
implementations. The lower bound concerns the current additive score,
not actual evaluator runtime or arbitrary tensor contraction. Exact
scopes are recorded in the [prefix-budget](../notes/prefix-budget-formalization.md)
and [residual-menu](../notes/residual-menu-lower-bound-formalization.md) notes.
The implemented [restricted inverse-residual normalizer](../code/shared_inverse_residuals.py)
has a separate ordinary [acquisition proof](../notes/shared-residual-acquisition-bound.md):
at most $5(R+P_0)$ events and $C+m$ intervals per acquired mask, with
polynomial bit work and full certificate storage in the supplied sizes.
The normalized-flag policy, interval-piece bound and source correctness
are not formalized by the numerical potential module. Evaluation of the
retained inverse queries remains a separate target.

The [active endpoint-grid implementation](../notes/shared-endpoint-grid-implementation.md)
uses the checked partial-mask identities for unequal overlapping masks.
Its active endpoint closure, four-corner overlay, Python correctness and
polynomial acquisition bounds have ordinary proofs and independent
numerical replay controls. They are not formalized by `PartialMaskFusion`;
the acquired terminal inverse queries still require evaluation.

[TripleOriginOverlap](Wimmelbilder/TripleOriginOverlap.lean) checks the
actual three-category XOR event and its independent product-weight mass
$6p_0p_1p_e$, together with the three fixed-baseline laws and the
zero-empty-mass corollary. The
[source-geometry note](../notes/translated-source-phase-geometry.md)
separates these finite equalities from the ordinary phase-separation and
constant-probability window proofs. Geometry of the Python source and
expected total readout cost are not formalized by this module. Its target
and the registered umbrella passed cached checks.

[TripleOriginCharge](Wimmelbilder/TripleOriginCharge.lean) checks the
actual upper XOR event for three categorical draws, its product-weight
mass, and the combined upper/lower charge. At occupied mass one half,
the expected upper charge remains $C/2$ and the lower charge contributes
$3Dp_0p_1$. Nonnegative lower prices therefore do not yield a decrease
in this particular fixed-point model. The source geometry giving half
density and any whole-expression runtime comparison remain ordinary
proof obligations. The target and registered umbrella passed; all five
new axiom reports use only standard Lean axioms.

[LiftOrbitReadout](Wimmelbilder/LiftOrbitReadout.lean) checks a two-lift
block over $\mathbf F_2$: from $a+b=L$, the query $\alpha a+\beta b$
equals $(\alpha+\beta)a+\beta L$. Nine theorems cover equal weights,
zero constraints, the complete two-solution fiber and constancy exactly
when the weights agree. This last statement ranges over the entire
fiber; additional equations can restrict it. The target and registered
umbrella passed with standard axioms only. Arithmetic grid acquisition
and global elimination bounds are separate ordinary proofs.

[UniformScaleHit](Wimmelbilder/UniformScaleHit.lean) checks an explicit
bijection between eligible scales for one product pair and all solutions
in a supplied rectangle. It proves $C$ eligible scales per edge and
$C^2$ total edge/scale incidences, with their finite rational mass
identities. It also connects eligibility to actual scaled-mask membership
and the checked masked root parity. The expectation interpretation and
independent-retry cost are ordinary consequences; no sampling algorithm
or efficient mask subtraction is formalized. Its target and registered
umbrella passed with standard axioms only.

[NegationOrbitKernel](Wimmelbilder/NegationOrbitKernel.lean) checks the
actual product-solution equivalence under simultaneous scaling by a
supplied involution, its cardinality/parity covariance and the paired-mask
root formula. The quarter-mask classification and enlarged grid span test
have separate ordinary proofs. Its target and registered umbrella passed
with standard axioms only.

[OddMaskAlignment](Wimmelbilder/OddMaskAlignment.lean) checks finite-mask
product covariance, inverse-power decoding from a supplied exponent
certificate, uniqueness of an aligning scale and the exact candidate
verification criterion. Succinct modular-product acquisition and its
precision/runtime bounds remain ordinary proofs. The inverse-power
theorem uses no axioms; the other four reports use standard axioms only.
The target and registered umbrella passed.

[IntegerMixedDifference](Wimmelbilder/IntegerMixedDifference.lean) checks
the integer kernel underlying sparse-boundary alignment: for two supplied
transitive permutations of a finite nonempty set, an invariant first
difference forces the original function to be constant; zero sum then
forces it to vanish. The hypotheses explicitly supply transitivity.
Cyclic arithmetic, sparse term acquisition and collision partitioning
have separate ordinary proofs. Its target and registered umbrella passed
with standard axioms only.

[NegativeCollisionCover](Wimmelbilder/NegativeCollisionCover.lean) checks
that a positive term in a zero integer coefficient class has a negative
term at the same exponent. Supplied covers of those collisions therefore
cover all exact-cancellation parameters, with the union cardinality
bounded by the sum of the supplied bounds. Modular slope arithmetic,
canonical boundaries and algorithm costs remain ordinary proofs.
Its target and registered umbrella passed with standard axioms only.

[ReflectedSpanBound](Wimmelbilder/ReflectedSpanBound.lean) checks the
reflected product-span width identity. Supplied exclusion-width bounds
and even axis diameters force a singleton axis and at most two consecutive
odd points on the other. The implication from modular exclusion to those
width bounds, the lower complementary-arc proof and the complete sparse
negation readout remain ordinary proofs. Its target and registered
umbrella passed with standard axioms only.

[WeightedSymmetricReadout](Wimmelbilder/WeightedSymmetricReadout.lean)
checks invariant weighted involution cancellation, symmetric binary
matrix sums reducing to their diagonals, and the actual finite two-sheet
contraction under a supplied symmetrized-weight invariant and two
symmetric kernels. The arithmetic quarter-domain realization, modular
root bounds and shared mask-basis acquisition remain ordinary proofs.
Its target and registered umbrella passed after two explicit elaboration
repairs, with no weakened statements and standard axioms only.

[SuccessWeightedProfileCap](Wimmelbilder/SuccessWeightedProfileCap.lean)
checks truncation using only the successful-seed profile moment. The
division-free premise $M_+\le Ps$ and cutoff $B\ge2P$ retain at least
half the success mass. A separate all-outcome work bound and supplied
finite retry equation yield $2Q/\sigma$. No conditional sampler, execution
guard or arithmetic success law is formalized. Its target and registered
umbrella passed on the first attempt with standard axioms only.

[CompressedKernelCertificate](Wimmelbilder/CompressedKernelCertificate.lean)
checks that output-side linear compression preserves the original kernel,
and that checking a supplied spanning family for the compressed kernel
proves exact equality. A failed column is an explicit rejection witness.
Acquiring the spanning family, finite-dimensional row-space duality,
random success probability and the elimination cost remain ordinary
proofs. Its target and registered umbrella passed on the first attempt;
the printed axioms are `propext` and `Quot.sound` only.

[OrbitAlignmentSeparation](Wimmelbilder/OrbitAlignmentSeparation.lean)
checks the actual finite orbit functional, cancellation on involutively
aligned mask rows, separation from their linear span, and the concrete
integer inequalities used by the scale-three example. The dyadic group
realization, target pairing and cell aggregation remain ordinary proofs.
Its target and registered umbrella passed after parenthesization and
import repairs; all printed axioms are standard.

[WeightedFloorRecurrence](Wimmelbilder/WeightedFloorRecurrence.lean)
checks finite geometric and suffix identities, the weighted threshold
recurrence over every commutative ring, the actual natural-floor threshold
equivalence, and its direct weighted-floor reciprocity specialization.
The identities use no division in the coefficient ring and include empty
summation length. Euclidean quotient extraction, denominator-zero series
evaluation, field construction and algorithmic costs remain ordinary
proofs. Its target and registered umbrella passed after a finite-sum import
repair; all printed axioms are standard.

[SharedTensorCoordinates](Wimmelbilder/SharedTensorCoordinates.lean)
checks recovery of a two-index coefficient function by applying a supplied
left inverse to each index, injectivity of the tensor evaluation, and its
zero criterion. For finite coordinates over commutative coefficients and
a linear left inverse, this is $L(EZE^{\mathsf T})L^{\mathsf T}=Z$ when
$LE=1$. The large evaluation
domain appears only in the proof. Existence/acquisition of a feature basis,
random evaluation error, finite-field construction and bit costs remain
ordinary arguments. Its target and registered umbrella passed after
import and function-extensionality repairs; printed axioms are standard.

[CyclicRootReadout](Wimmelbilder/CyclicRootReadout.lean) checks twisted
diagonal polarization, self-adjoint products and inverses, square-class
transport, and actual linear-kernel span closure proving a cyclic-orbit
bilinear annihilator is zero. The concrete dyadic generators, their
extension to global self-adjointness, finite-dimensional tensor duality,
augmentation and acquisition costs remain ordinary arguments. Its target
and registered umbrella passed after two equality-orientation repairs;
all nine printed axiom lists contain only `propext` and `Quot.sound`.
The precise hypotheses are recorded in
[the scope note](../notes/cyclic-root-readout-formalization.md).

[OrbitBasisRootReadout](Wimmelbilder/OrbitBasisRootReadout.lean)
checks the actual two-scaled-mask inverse count: the query on $aS,bS$
has parity equal to the roots $x^2=(ab)^{-1}N$ that lie in $S$.
Both unit translations and finite-set cardinality preservation are in
the checked proof. Acquiring an orbit basis, converting target coordinates,
the dyadic root algorithm and bit bounds remain ordinary constructions.
Its target and registered umbrella passed on the first check, with only
standard axioms and no numerical execution.

[MaskDenominatorContinuant](Wimmelbilder/MaskDenominatorContinuant.lean)
checks the actual natural div/mod update preserving
`M = p*v + r*u`, positivity and the bound by `M` for the next exponent
`u + (p/r)*v`, and its monoid-power interpretation. Iteration along the
mask evaluator's Euclidean chain, polynomial root counts, sampling and
expected bit costs remain ordinary arguments.
The target and registered umbrella passed on the first check, with only
`propext` and `Quot.sound` among the printed axioms and no numerical calls.
The ordinary expectation theorem is recorded in
[compact-mask-expected-evaluation.md](../notes/compact-mask-expected-evaluation.md).

[KnownRowTransport](Wimmelbilder/KnownRowTransport.lean) proves an actual
finite inverse-kernel sum is unchanged by reciprocal unit transport,
using the bijection rather than assuming row invariance. It includes
separable semiring weights, every term of finite row combinations and
external additive corrections. Acquisition of a useful row or its compact
descriptors and bit costs remain ordinary. Its target and registered
umbrella passed on the first check; the five axiom reports contain only
standard axioms. See [the scope note](../notes/known-row-transport-formalization.md).

[QuadraticSpanPooling](Wimmelbilder/QuadraticSpanPooling.lean) proves that
the span of every diagonal `B(v,v)` on a generated module equals the span
of generator diagonals and generator-pair polar rows `B(g,h)+B(h,g)`.
The proof works over any commutative ring and does not assume symmetry
or characteristic two. The finite source-label interpretation, bounded
scale catalogue, acquisition, probability and bit-work bounds remain
ordinary. See [the scope note](../notes/quadratic-span-pooling-formalization.md).

[FixedWidthPrefix](Wimmelbilder/FixedWidthPrefix.lean) checks the actual
upper-child ratio bound, cofactor product inequalities and explicit
ceiling/floor endpoints, and the equivalence of the tightened modular
predicate to exact multiplication for every modulus greater than `N`.
The proof permits products above the modulus while excluding every other
lift of `N`. The adaptive schedule, semiprime promise and readout cost are
ordinary statements. Its target and registered umbrella passed the first
check with standard axioms; see [the scope note](../notes/fixed-width-prefix-formalization.md).

[MaximalIdealBilinearCompletion](Wimmelbilder/MaximalIdealBilinearCompletion.lean)
derives annihilation of an alternating bilinear mixed value from the
actual module relations `u • x = 0` and `v • x = u • y`. It proves the
two-generator determinant identity, generated-ideal annihilation and
invariance under reducing every coefficient modulo that ideal. Concrete
dyadic ideals, exterior-generator nonvanishing, root-row identification
and compact acquisition remain ordinary; see
[the scope note](../notes/maximal-ideal-bilinear-formalization.md).

[ScaleSumTransfer](Wimmelbilder/ScaleSumTransfer.lean) derives actual
one-leg inverse-kernel transfer and sums it over any supplied finite scale
set, including finite weighted combinations. A separately proved zero
second-operand sum gives a zero contraction. The compact principal-subgroup
norm compiler, its cancellation and cost bounds remain ordinary; see
[the scope note](../notes/scale-sum-transfer-formalization.md).

[PersistentTensorCells](Wimmelbilder/PersistentTensorCells.lean) proves
the actual finite coefficient-cell split and allocation telescope for
nested retained row and basis labels. Its cost corollary preserves a
separate sum of all nonallocation work. Functional basis acquisition,
Gaussian rewrites and expected profile bounds remain separate; see
[the scope note](../notes/persistent-tensor-cells-formalization.md).

[SharedProbePrefixCoupling](Wimmelbilder/SharedProbePrefixCoupling.lean)
defines actual deterministic oracle runs and proves agreement from replies
on the exact trajectory, a first preceding query discrepancy for any state
disagreement, and exact completed states for an absorbing-abort run.
Polynomial fingerprint bounds, semantic-policy compliance and charged
expected work remain ordinary; see
[the scope and coupling note](../notes/shared-probe-prefix-coupling.md).

[KernelDimensionDescent](Wimmelbilder/KernelDimensionDescent.lean) proves
finite mass and exact square-potential telescopes with newly acquired
dimensions, a gross-acquisition square bound, and separate mixed-incidence
and other-work accounting. Closure-only inequalities give retained-dimension
nonincrease and a per-level incidence bound. Actual kernel dimensions,
coefficient certificates and evaluation costs remain separate; see
[the scope note](../notes/kernel-dimension-descent-formalization.md).

[HalfturnPolarCompletion](Wimmelbilder/HalfturnPolarCompletion.lean)
checks actual characteristic-two bilinear and tensor coefficient identities:
two polars express a fixed-vector mixed coefficient, paired scale/half-turn
diagonals and polars lift through a supplied section, and finite exact
coefficient certificates transport through the actual tensor map. Root
constants, acquisition and multilevel packet formulas remain ordinary; see
[the scope note](../notes/halfturn-polar-completion-formalization.md).

[ExpectedDimensionCredit](Wimmelbilder/ExpectedDimensionCredit.lean)
averages the actual natural dimension trace over finite rational seed
weights, absorbs a strict mean acquisition-credit factor, and derives
a total-cost bound from a separately supplied work inequality. A finite
stagewise-mean version holds at any supplied horizon. Arithmetic mean
laws, actual runtime domination and infinite stopping semantics remain
separate; see [the scope note](../notes/expected-dimension-credit-formalization.md).

[SingleCarryLattice](Wimmelbilder/SingleCarryLattice.lean) checks the affine
odd-output index and range, exact modular-interval and open upper-half
carry-band equivalences, and uniqueness of both auxiliary quotient
coordinates in the three-dimensional encoding. The odd-unit permutation,
global output bijection, lattice generating-function algorithm and binary
field jet specialization remain ordinary proofs in the
[single-carry note](../notes/single-carry-lattice-generating-function.md).
See the [formal scope](../notes/single-carry-lattice-formalization.md).

[PrimitiveRayFirstOrder](Wimmelbilder/PrimitiveRayFirstOrder.lean)
constructs the actual first-order pair multiplication, units and signed
powers, proves the finite integer-power product coefficient, and derives
its nonvanishing from an integer Bézout certificate and binary coefficient
independence. It checks the denominator's constant/nonzero-linear
dichotomy; full formal-series interpretation and lattice generating-function
acquisition remain ordinary. See [the scope note](../notes/primitive-ray-first-order-formalization.md).

[TwoSheetCarryComposition](Wimmelbilder/TwoSheetCarryComposition.lean)
checks actual Boolean-sheet encoding/decoding and pullback composition,
the triangular linear-map product, and lower-sheet projection with its
explicit product of carry operators. The modular cocycle, normalization
cost and transported root-packet formulas remain ordinary; see the
[scope note](../notes/two-sheet-carry-composition-formalization.md).

[DegreeFourJetExponent](Wimmelbilder/DegreeFourJetExponent.lean) proves
that fifth-order nilpotence in characteristic two makes `1+x` an actual
unit of exponent dividing eight, then reduces every signed exponent to
a natural exponent below eight. Truncated-array correctness and runtime
remain separate; see [the scope note](../notes/degree-four-jet-exponent-formalization.md).

[InverseCarryPairs](Wimmelbilder/InverseCarryPairs.lean) checks actual
gated pullbacks by an equivalence and its inverse: their products are
point masks, the alternating triples reduce, complemented gates give
zero products, and translation transport gives the correctly oriented
mask. Arithmetic gate identification and whole-readout cost remain
separate; see [the scope note](../notes/inverse-carry-pairs-formalization.md).

[SingleCarryBoxGeometry](Wimmelbilder/SingleCarryBoxGeometry.lean)
checks lattice-equivalent half-expanded integer bands, their actual carry
index linkage, an exact rational affine-box inverse, distinct exposed
corners and a complete supporting-normal characterization with explicit
covector reconstruction. Normal and primal determinant formulas are
separate from primitive lattice and cone-decomposition interpretations;
see [the scope note](../notes/single-carry-box-geometry-formalization.md).

[UnimodularConeLattice](Wimmelbilder/UnimodularConeLattice.lean) derives
the actual rational-apex cone lattice set from compatible rational and
integer linear equivalences. Coordinatewise ceilings give its integer
numerator and unique natural offsets; changing the apex gives an exact
integer translation. Matrix-certificate acquisition and the rational
generating-function valuation remain separate; see
[the scope note](../notes/unimodular-cone-lattice-formalization.md).

[RepeatedTripleCarry](Wimmelbilder/RepeatedTripleCarry.lean) checks the
actual scale-three modular carry gate and recursive paths, their exact
centered interval and affine endpoint, sharp odd-source nonemptiness,
reflection compatibility and the corresponding gated-pullback power.
Four-scale operator-algebra compilation and compact fingerprints remain
ordinary consequences; see
[the scope note](../notes/repeated-triple-carry-formalization.md).

[CanonicalTripleCarry](Wimmelbilder/CanonicalTripleCarry.lean) checks the
actual quotient, remainder and carry identities for complementary
canonical scales. The lift $K-1$ has zero carry on canonical odd inputs;
$K-3$ has the scale-three gate and reflected modular step. The resulting
gated pullback identities are checked directly. Full pushforward algebra,
square-class generation and acquisition bounds remain ordinary; see
[the scope note](../notes/canonical-triple-carry-formalization.md).

[BoundedFiberCost](Wimmelbilder/BoundedFiberCost.lean) checks exact
finite cost transport through a map, the bound from its fiber sizes,
and sums of costs from several maps sharing one source sample. The
finite cardinality-ratio mean inequality is checked as well. The
three-preimage property of the field power maps and its execution-cost
application are ordinary arguments; see
[the scope note](../notes/bounded-fiber-cost-formalization.md).

[CyclicGateInverse](Wimmelbilder/CyclicGateInverse.lean) checks the
actual quotient/parity fold of the scale-three gate and the ring
identities supporting its recursive inverse. The cyclic realization,
implicit expression size and quotient readout bounds remain ordinary;
see [the scope note](../notes/cyclic-gate-inverse-formalization.md).

[MixedCarryBlocks](Wimmelbilder/MixedCarryBlocks.lean) checks actual
odd-index multiplication between two gated scale-three paths, their
unique two-quotient encoding and affine output with its range and
reflection. The three-dimensional generating-function acquisition and
output-prefix catalogue are ordinary consequences; see
[the scope note](../notes/mixed-carry-blocks-formalization.md).

[OrbitPrefixContraction](Wimmelbilder/OrbitPrefixContraction.lean) checks
the finite rectangular convolution identity as three parity-selected
prefixes, including the universal geometric-power specialization.
The carry-orbit and dyadic-root realization remains ordinary; see
[the scope note](../notes/orbit-prefix-contraction-formalization.md).

[GuardedCarryMask](Wimmelbilder/GuardedCarryMask.lean) checks the actual
quotient/mask and odd-index formulas for the two-residue compiler, the
physical half-prefix carry identity, and exact preservation of finite
shared cost sums by the fourth-power field bijection. Full compiler
and running-time statements remain ordinary; see
[the scope note](../notes/guarded-carry-mask-formalization.md).

[LazyGramExpectation](Wimmelbilder/LazyGramExpectation.lean) checks exact
finite weighted identities for distinct used keys and count tails, and
the work bound from their first moment. All other costs remain in a
separate supplied ledger. Arithmetic success laws and infinite-execution
expectations are not constructed by this module; see
[the scope note](../notes/lazy-gram-expectation-formalization.md).

[CachedPrefixLift](Wimmelbilder/CachedPrefixLift.lean) checks the actual
half-endpoint carry and group-power reuse identities, full-prefix
recovery and the retained endpoint-shift phase. The modular-unit
realization and quadratic amortized pair cost are ordinary consequences;
see [the derivation](../notes/cached-orbit-prefix-readout.md).

[QuarterPrefixCarry](Wimmelbilder/QuarterPrefixCarry.lean) checks actual
quarter-threshold carries, their residue-class compact-mask arithmetic
and finite shared-cost preservation under squaring. The base-five group,
root and periodic multiscale realization remains ordinary; see
[the scope note](../notes/quarter-prefix-carry-formalization.md).

[DiagonalPrefixQuotient](Wimmelbilder/DiagonalPrefixQuotient.lean) checks
injective coefficient duplication, finite row-sum and relation-submodule
preservation, and the finite defect ledger. Arithmetic partitions, actual
ranks, promise-based active cells and expected acquisition costs have
separate ordinary arguments; see
[the scope note](../notes/diagonal-prefix-quotient-formalization.md).

[BoundaryCarryPool](Wimmelbilder/BoundaryCarryPool.lean) checks the actual
odd-ceiling construction, its admissible product bands and exact carry
quotients on the requested child and two outside intervals. Pool counting,
group compilation and the full initial-catalogue span consequence are
ordinary applications; see
[the derivation](../notes/boundary-directed-carry-pool.md).

[AlignedPrefixKernel](Wimmelbilder/AlignedPrefixKernel.lean) checks the
actual common-pattern localization criterion, an explicit equivalence
between the two coefficient-sum fibers of a useful binary kernel, and
the implication from repeated outside evaluation rows to zero supported
span. Coordinate acquisition and useful-catalogue probability remain
separate; see [the scope note](../notes/aligned-prefix-kernel.md).

[TranslatedBoundaryPool](Wimmelbilder/TranslatedBoundaryPool.lean)
checks the actual quotient under a divisible inverse lift, its canonical
preimage and even translation shift, and the general carry quotient band.
The common-multiple witness and function-span application remains an
ordinary proof; see [the scope note](../notes/translated-boundary-pool-formalization.md).

[DyadicLogBitLift](Wimmelbilder/DyadicLogBitLift.lean) proves the exact
odd coefficient in $9^{2^j}-1$ and the resulting next-bit toggle for
any odd current value. The full logarithm loop and its acquisition cost
are ordinary applications; see
[the scope note](../notes/dyadic-log-bit-lift-formalization.md).

[LowSlopePullback](Wimmelbilder/LowSlopePullback.lean) checks actual
carry composition, reflected scales and modular-step exclusion.
[FiniteSupportAtomReduction](Wimmelbilder/FiniteSupportAtomReduction.lean)
checks the atom-constant remainder and finite covered-fiber counts.
The [container theorem](../notes/low-slope-source-localization.md) uses
these cores with separate ordinary breakpoint acquisition and readout
arguments; the full compiler and its expected gain are not formalized.

[OutsideKernelAmalgamation](Wimmelbilder/OutsideKernelAmalgamation.lean)
checks matched outside lifts and the exact criterion for pooling to create
new supported functions. It uses actual submodules and their images;
the dimension formula and algorithmic gain law remain ordinary applications.
See [the scope note](../notes/outside-kernel-amalgamation-formalization.md).

[LabelledGramDescent](Wimmelbilder/LabelledGramDescent.lean) constructs the
unique symmetric bilinear form on the actual feature span exactly when
label dependencies annihilate the supplied Gram form. Two spanning-list
checks give the finite matrix interface; see
[the scope note](../notes/labelled-gram-descent-formalization.md).

[PublicPointKernelProjection](Wimmelbilder/PublicPointKernelProjection.lean)
proves exact removal of a finite set of coordinate lines from the actual
inverse kernel. Both mixed point stars are read, their overlap is counted
once, and projected transport rows receive the proved scalar correction.
The finite-sum proof does not acquire the point set or compact evaluations;
see [the scope note](../notes/public-point-kernel-projection-formalization.md).

[PairedOverlapPolarSpan](Wimmelbilder/PairedOverlapPolarSpan.lean)
proves equality of the paired-overlap and scaled-alignment polar spans
after adjoining ordinary symmetric polars, including actual tensor rows
and inverse-domain reparameterization. Catalogue coverage and acquisition
cost remain ordinary applications; see
[the scope note](../notes/paired-overlap-polar-span-formalization.md).

[GraphCutPromiseReadout](Wimmelbilder/GraphCutPromiseReadout.lean)
derives the exact cut-plus-one-promise readout from actual walks, together
with a one- or two-cycle separating chain and scalar margin readout.
Forest acquisition and arithmetic substitutions are ordinary; see
[the scope note](../notes/graph-cut-promise-readout-formalization.md).

[ComponentFixedAlignment](Wimmelbilder/ComponentFixedAlignment.lean)
proves that components moving only removed point cells contribute no new
projected alignment span, and gives a local edge-dual annihilation test.
The statement concerns actual label functions; see
[the scope note](../notes/component-fixed-alignment-formalization.md).

[ComponentBucketReadout](Wimmelbilder/ComponentBucketReadout.lean)
identifies component-bin parities with actual alignment generators.
All bins vanish exactly when the complete scale span is annihilated;
a nonzero bin gives a strict span extension. Algorithmic search and
cost bounds remain ordinary; see
[the scope note](../notes/component-bucket-readout-formalization.md).

[OneHotPrefixReadout](Wimmelbilder/OneHotPrefixReadout.lean)
derives one-hot counts from a unique event, exact candidate signatures,
constant-on-candidates readout, and saturation after adjoining excluded
coordinates. The actual noninjective linear-map preimage identity is
also checked; arithmetic instantiation and dimensions are ordinary.
See [the scope note](../notes/onehot-prefix-readout-formalization.md).

[IntervalFilterAmalgamation](Wimmelbilder/IntervalFilterAmalgamation.lean)
proves that actual Boolean filter conjunction preserves a commonly
retained point and has adjacent boundaries contained in the union of
the input boundaries, with the additive cardinality bound. Compact
endpoint sweeps, costs and probability laws remain ordinary; see
[the scope note](../notes/interval-filter-amalgamation-formalization.md).

[CentralCandidateCuts](Wimmelbilder/CentralCandidateCuts.lean)
derives the exact central-rank balance and at-least-one-third new-cut
cardinality bound from actual cumulative cell masses of at least two.
Point cleanup, compact sampling and useful-gain probability are ordinary;
see [the scope note](../notes/central-candidate-cuts-formalization.md).

[OneHotRefinementTransport](Wimmelbilder/OneHotRefinementTransport.lean)
derives candidate-point inclusion and mass monotonicity from explicit
linear combinations transporting both old coefficients and original
values into the new family. The arithmetic menu embedding is ordinary;
see [the scope note](../notes/onehot-refinement-transport-formalization.md).

[MovementSupportedAlignment](Wimmelbilder/MovementSupportedAlignment.lean)
proves support of the entire supplied alignment span on edges incident
to moved cells, the actual injection bound $|F|\le |U|\,|I|$, and exact
restriction of dual pairings. Forest projection and costs remain ordinary;
see [the scope note](../notes/movement-supported-alignment-formalization.md).

[HubTriangleReadout](Wimmelbilder/HubTriangleReadout.lean)
derives fixation of a majority cell from permutation incidence, constructs
actual triangle cycles, and proves protected-label indistinguishability
for the named complete alignment family. Arithmetic interval and range
conditions remain ordinary; see
[the scope note](../notes/hub-triangle-readout-formalization.md).

[SparseMomentAffineReadout](Wimmelbilder/SparseMomentAffineReadout.lean)
constructs actual same-weight coefficient/value moments, derives span
inclusion and preservation of every original solution, and proves sound
binary target readout through an injective field embedding. Probability,
rank preservation and fast acquisition remain ordinary; see
[the scope note](../notes/sparse-moment-affine-readout-formalization.md).

[SafeBatchEndpointCuts](Wimmelbilder/SafeBatchEndpointCuts.lean)
derives exact floor/ceiling endpoint inversions, constructs bounded cut
witnesses and proves the physical-to-odd-index admissibility test.
Simultaneous partition construction and useful packet acquisition remain
ordinary; see [the scope note](../notes/safe-batch-endpoint-cuts-formalization.md).

[CappedMeanDrift](Wimmelbilder/CappedMeanDrift.lean)
derives finite weighted drift tails, covers actual sampled-oracle failure
by exact-run failure and query discrepancies, and obtains half-success
from quarter-tail and quarter-error bounds. Conditional probability,
arithmetic drift and bit complexity remain ordinary; see
[the scope note](../notes/capped-mean-drift-formalization.md).

[DyadicClassVerifiedReadout](Wimmelbilder/DyadicClassVerifiedReadout.lean)
constructs the actual unique binary-logarithm class, proves proper-divisor
verification sound in every class, and derives the finite class/seed success
and total-cost identities. Only the correct class needs a success premise;
see [the scope note](../notes/dyadic-class-verified-readout-formalization.md).

[HypothesisRefutationReadout](Wimmelbilder/HypothesisRefutationReadout.lean)
derives an original query value zero from an actual finite affine refutation
whose sole unvalidated hypothesis is that query's value one. A separate
unique-event bridge permits an empty-class interpretation without assuming
the inverse kernel is one-hot; see
[the scope note](../notes/hypothesis-refutation-readout-formalization.md).

[ConditionalPotentialCost](Wimmelbilder/ConditionalPotentialCost.lean)
derives total paid cost by summing actual finite history fibers and
telescoping their potential differences. Stopped costs pay for the actual
active-stage count and its finite tail; see
[the scope note](../notes/conditional-potential-cost-formalization.md).
Arithmetic progress laws and infinite-horizon expectations remain ordinary
application obligations.

[HarmonicMassPotential](Wimmelbilder/HarmonicMassPotential.lean)
constructs the rational potential $H_M-1$ for positive integer candidate
mass. Its decrease dominates fractional mass loss and its initial value
is at most $n$ for $M\le2^n$. The finite conditional mass-loss law then
gives paid cost at most $A(n)n$ plus explicit overhead; see
[the scope note](../notes/harmonic-mass-potential-formalization.md).

[FixedOverlayQuotientCount](Wimmelbilder/FixedOverlayQuotientCount.lean)
constructs the simultaneous canonical-quotient equivalence for modular-band
atoms, proves its exact count and unique integer quotients, and bounds
realized base-cell/predicate labels by $e2^k$. The fixed-dimensional counting
algorithm and declared-scale acquisition are ordinary; see
[the scope note](../notes/fixed-overlay-quotient-count-formalization.md).

[SharedPacketLinearRepair](Wimmelbilder/SharedPacketLinearRepair.lean)
constructs a finite column repair that matches every supplied packet jointly,
then proves equality of the original homogeneous and valued affine query
images. Actual optional hub triangles supply one column construction; an
endpoint-product inequality supports their arithmetic placement. The latter
placement and multi-triangle application remain ordinary; see
[the scope note](../notes/shared-packet-linear-repair-formalization.md).

[BoundedScaleSpanWitness](Wimmelbilder/BoundedScaleSpanWitness.lean)
uses coordinate elimination to select at most $d$ original labelled rows in
$d$ coordinates, then takes their supplying-scale image. These scales
preserve the entire added span, an arbitrary baseline and target readability.
The ordinary endpoint-seed compiler can consequently search a growing
declared scale list through bounded subsets; see
[the scope note](../notes/bounded-scale-span-witness-formalization.md).

[ConstantGeometryDescent](Wimmelbilder/ConstantGeometryDescent.lean)
derives the disjoint partition of actual safe modular rectangles into
children with their own reciprocal windows, then their count and parity
identities. Exact odd-index median masses give
$2^t(M_t-1)\le M_0-1$ and a singleton within $n$ accepted steps when
$M_0\le2^n$. It reuses the checked no-wrap arithmetic. Template acquisition,
the nine-cell geometric bound and expected costs remain ordinary; see
[the scope note](../notes/constant-geometry-descent-formalization.md).

[FiniteBinaryDualHitting](Wimmelbilder/FiniteBinaryDualHitting.lean)
constructs a coordinate separator, represents it by its actual binary dot
coefficients, and proves target readability exactly when all baseline target
witnesses are hit by selected scale rows. Its finite weighted unreadability
bound is $2^d\delta$ from individual survival mass at most $\delta$.
The independent-draw product law, expected rank progress and arithmetic
hit-rate premise remain ordinary; see
[the scope note](../notes/finite-binary-dual-hitting-formalization.md).

[RobustFourPieceDescent](Wimmelbilder/RobustFourPieceDescent.lean)
derives the actual alternating four-label candidate fibers, physical odd-rank
cuts and their hull masses. It checks the rounded contraction
$4(M'-3)_+\le3(M-3)_+$ and termination at at most three candidates within
$3n$ accepted steps. The general robust code-fiber compiler and useful
template law remain ordinary; see
[the scope note](../notes/robust-four-piece-descent-formalization.md).

[InverseMatchingRepair](Wimmelbilder/InverseMatchingRepair.lean)
constructs an actual finite functional from three inverse matchings and
proves all marginal, same-scale diagonal/polar and ordinary symmetry
cancellations. The scale need not be involutive. Coarse atom diagonal and
avoided-star identities, and an original-query signature from actual edge
tests, are checked. Arithmetic orbit placement and the complete obstruction
application remain ordinary; see
[the scope note](../notes/inverse-matching-repair-formalization.md).

[RankDeficitProfileTail](Wimmelbilder/RankDeficitProfileTail.lean)
derives the exact rank-deficit histogram of the supplied affine list and
its finite weighted form. The critical tail $2^d\mathbb E A_d\le B$ gives
$2\mathbb E\Phi\le2\mathbb ET+DB$. Seed-dependent visited occurrence sets
give the same identity and bound for a whole prefix family, including its
node count. These statements permit correlated ranks and visits; acquiring
the arithmetic tail law and coupling an implemented work cap remain
separate. The [scope note](../notes/rank-deficit-profile-tail-formalization.md)
records all eight checked statements.

[RetainedCarryRowAddition](Wimmelbilder/RetainedCarryRowAddition.lean)
checks the actual addition cofactor of a full retained carry row, its
width/state bounds, and its three-versus-one finite solution counts and
odd parity. It also checks the multiplication-by-three digit recurrence
and telescope for the anchored two-row descriptor. The degree, support
and affine-profile lower bounds are ordinary deductions;
see [the scope](../notes/retained-carry-row-addition-formalization.md).

[ThreeStateCarryRow](Wimmelbilder/ThreeStateCarryRow.lean) constructs the
actual three-state full-row transition and proves local and finite-path
uniqueness, output width, and exact whole-word readout iff. The
six-state guarded tensor and joined-row cost remain ordinary;
see [the scope](../notes/three-state-carry-row-formalization.md).

[OddMomentScaleCatalogue](Wimmelbilder/OddMomentScaleCatalogue.lean)
derives the first-moment transport of actual finite unit masks, constructs
the moment inverse from odd cardinality, and proves unique alignment
decoding and its exact candidate-image test. An actual extra-coordinate
finite set has cardinality equal to the physical first moment.
Succinct lattice counting, catalogue coverage and costs remain ordinary;
see [the scope](../notes/odd-moment-scale-catalogue-formalization.md).

[MomentScaleLifts](Wimmelbilder/MomentScaleLifts.lean) constructs the
exact finite solution list after cancelling a common divisor from a moment
congruence. Its membership, cardinality and oddness are checked, including
the dyadic $2^t$ count. Valuation extraction and the acquired catalogue's
component coverage remain ordinary;
see [the scope](../notes/moment-scale-lifts-formalization.md).

[AnchoredCarryIntervalOrder](Wimmelbilder/AnchoredCarryIntervalOrder.lean)
checks the actual anchored product quotient, endpoint equation and converse,
guard, ordered-selector regime, suffix quotient/remainder equivalence and
inverse-residue bijection. Binary-search cost, the full weighted inverse
rectangle and the specific separator-rank bound are ordinary;
see [the scope](../notes/anchored-carry-interval-order-formalization.md).

[QuadraticLogMoment](Wimmelbilder/QuadraticLogMoment.lean) checks first and
square moments of an actual finite mask under an additive character, then
eliminates the quadratic translation term to obtain a linear scale
constraint. Dyadic logarithm acquisition and valuation-based decoding are
ordinary; see [the scope](../notes/quadratic-log-moment-formalization.md).

[FiniteIntegerDifferenceKernel](Wimmelbilder/FiniteIntegerDifferenceKernel.lean)
checks actual orbit telescoping and the equality of every positive-power
kernel of an integer finite-permutation difference with its first kernel.
The sum-of-squares proof depends on integer order. Dyadic product kernels,
boundary acquisition and the binary valued readout remain ordinary;
see [the scope](../notes/finite-integer-difference-kernel-formalization.md).

[PairedSelectorRefinement](Wimmelbilder/PairedSelectorRefinement.lean)
constructs the protected-cell selector patch, derives its complementarity,
and reconstructs every old-label function by an explicit decoder. Its
integer indicator and boundary identities are checked, as is the exact
number of occupied new labels. Physical cut acquisition, kernel values
and all-scale acquisition costs are ordinary;
see [the scope](../notes/paired-selector-refinement-formalization.md).

[PairedTriangleKernelReadout](Wimmelbilder/PairedTriangleKernelReadout.lean)
constructs the actual two-sheet triangle functional and proves that it
annihilates ordinary, half-turn and periodic-selector rows and their
entire named span. The original rectangle signature follows from point
memberships. Low-return rigidity, edge geometry, the all-scale reduction
and the local no-progress conclusion remain ordinary;
see [the scope](../notes/paired-triangle-kernel-readout-formalization.md).

[AnchoredCarryBitCut](Wimmelbilder/AnchoredCarryBitCut.lean) derives the
hidden selector and the actual crossed endpoint equation at an interleaved
low/high bit cut. Every crossed guard and both retained word coordinates
are checked. The resulting identity minor and tensor bond consequence
remain ordinary; see [the scope](../notes/anchored-carry-bit-cut-formalization.md).

[SemiprimeBinomialThreshold](Wimmelbilder/SemiprimeBinomialThreshold.lean)
checks actual low binomial coefficient divisibility, the vanishing finite
jet, and invariance of the public power under small nilpotent perturbations
in any commutative semiring where $N=0$. First-separator and rank formulas,
residue products and compressed acquisition remain ordinary;
see [the scope](../notes/semiprime-binomial-threshold-formalization.md).

[SemiprimeThinBinomialBand](Wimmelbilder/SemiprimeThinBinomialBand.lean)
derives the actual first coefficient $q$, every zero elsewhere in the thin
band, the complete delta-function jet and its arbitrary weighted finite
contraction. It uses Pascal recurrence and prime cancellation, without
division by a nonunit. Public cutoff selection, retry bounds and scalar
acquisition remain separate; see
[the scope](../notes/semiprime-thin-binomial-band-formalization.md).

[BinomialBlockCutoffDensity](Wimmelbilder/BinomialBlockCutoffDensity.lean)
derives the actual binomial block recurrence, excludes adjacent zero
blocks, and constructs an injective shift from bad cutoffs to good ones.
Its finite counts prove the endpoint-or-one-third-density alternative.
The semiprime identification, public mixture and expected-cost reduction
remain ordinary; see
[the scope](../notes/binomial-block-cutoff-density-formalization.md).

[BinomialFactorialReadout](Wimmelbilder/BinomialFactorialReadout.lean)
checks the actual factorial gcd, its invariance under modular reduction,
the coefficient in the unit branch and the tagged factor-or-value
readout. A correct acquired factorial residue is an explicit input;
its block acquisition and bit cost remain ordinary. See
[the scope](../notes/binomial-factorial-readout-formalization.md).

[BinomialCartierNumerator](Wimmelbilder/BinomialCartierNumerator.lean)
defines the finite polynomial parity section and proves its actual
step and iteration invariants. Unit evaluation at one prevents a
linear denominator cancellation along every Boolean path. Formal-series,
degree and cost conclusions remain ordinary. See
[the scope](../notes/binomial-cartier-numerator-formalization.md).

[SemiprimeSingularStride](Wimmelbilder/SemiprimeSingularStride.lean)
derives the actual binomial affine law at the public modulus stride,
using the exceptional coefficient, off-index vanishing and a mapped
integer telescope. The actual first and second differences follow.
Acquiring its hidden slope is not proved; generating functions and the
shift module remain ordinary. See
[the scope](../notes/semiprime-singular-stride-formalization.md).

[CyclicTraceNormalization](Wimmelbilder/CyclicTraceNormalization.lean)
checks the actual cyclic coefficient-matrix diagonal sum, its vanishing
modulo the dimension and the information lost by that trace. Natural
residue division checks the extra-modulus precision rule. Two explicit
geometric-sum certificates support the ordinary normalized-resolvent
argument. Quotient-algebra powers, the factor readout and minimal
recurrence order remain ordinary; see
[the scope](../notes/cyclic-trace-normalization-formalization.md).

[SparseJetEvaluation](Wimmelbilder/SparseJetEvaluation.lean)
checks the actual retained binomial sum at any scalar, its proper gcd
at every unit on the thin-band promise, and its vanishing at nilpotent
scalars on that promise. Evaluation at
minus one distinguishes this sum from the untruncated power circuit.
These seven statements specify the required readout; they do not
acquire it. See [the scope](../notes/sparse-jet-evaluation-formalization.md).

[HalfExponentBinomialReadout](Wimmelbilder/HalfExponentBinomialReadout.lean)
checks the actual even-child numerator, its unit multiple of the odd
factorial product, and the proper gcd of both the numerator and binomial
coefficient on the separating band. An acquired numerator residue
suffices. The public cutoff pool and acquisition cost remain ordinary;
see [the scope](../notes/half-exponent-binomial-readout-formalization.md).

[ProgressionPrefixBlocks](Wimmelbilder/ProgressionPrefixBlocks.lean)
checks exact prefix splitting, full blocks, residue-class blocks and their
shifted tail, the canonical quotient and remainder, overlap and zero
propagation over any commutative semiring.
No invertibility premise is used. The shared query compiler and its
total-work bound are ordinary arguments; see
[the scope](../notes/progression-prefix-blocks-formalization.md).

[ProgressionCofactorChildren](Wimmelbilder/ProgressionCofactorChildren.lean)
checks selection by the actual finite cofactor moments, unit-scaled grid
evaluation and the root-index identity. In a domain, simultaneous zero
child products force a zero parent rectangle; its contrapositive supports
the other prime component's transfer. The CRT descent, complete tree and
acquisition bounds remain ordinary; see
[the scope](../notes/progression-cofactor-children-formalization.md).

[NormalizedProgressionSelector](Wimmelbilder/NormalizedProgressionSelector.lean)
constructs actual Lagrange cofactors over a field and checks their
partition of unity, quotient-digit values, zero-child products and
binary sign. The finite grid is explicitly injective; no selector value
is assumed. The factorial specialization, Newton/binomial identity,
matrix recurrence, CRT readout and acquisition costs remain ordinary;
see [the scope](../notes/normalized-progression-selector-formalization.md).

[BinaryCovarianceTail](Wimmelbilder/BinaryCovarianceTail.lean)
checks the actual retained square, its shared boundary factor and the
same-child paired-prefix telescope over a commutative ring. It also
checks the finite progression-coefficient split and reconstruction
over a field, without dividing by the boundary coefficient. Identifying
the multiplied square with the parent binomial series, the endpoint's
closed formula, CRT and acquisition costs remain ordinary; see
[the scope](../notes/binary-covariance-tail-formalization.md).

[SharedTailRecurrence](Wimmelbilder/SharedTailRecurrence.lean)
derives the retained differential-operator coefficients and recurrence
from the actual finite progression polynomials over a field. It checks
the initialized four-coordinate scaled state, its concrete step and both
correction readouts, with explicit nonzero integer denominators. Matrix
block construction, its square-root work bound, full composition and CRT
remain ordinary; see [the scope](../notes/shared-tail-recurrence-formalization.md).

[UniformTensorRate](Wimmelbilder/UniformTensorRate.lean)
checks finite rational estimates for the existing uniform tensor
algorithm: the product of its variable contraction factors, every
contiguous segment, the accumulated additive width errors and the
local table-cost coefficient. The group-count lower bound is explicit.
Instantiation with the external evaluator, its complete cost envelopes,
logarithmic asymptotics and finite-alphabet compilation remain ordinary;
see [the scope](../notes/uniform-tensor-rate-formalization.md).

[TranslatedCrossingSampler](Wimmelbilder/TranslatedCrossingSampler.lean)
checks the concrete three-bit permutation, character cancellation,
translated crossing sum, row factorization and finite weighted
environment identity over the integers. It also checks the division-free
product identity for the square-tower width correction. Padded strings,
network composition, variance, complete sample acquisition and bit costs
remain ordinary; see
[the scope](../notes/translated-crossing-sampler-formalization.md).

[BilinearCharacterSum](Wimmelbilder/BilinearCharacterSum.lean)
derives finite character cancellation, the actual bilinear congruence
fiber, kernel and translated-coset sums, and the degenerate coefficient
case. The source ring may be composite; character faithfulness is
explicit. Its standard complex instantiation, gcd parameterization,
arithmetic-gate application and costs remain ordinary; see
[the scope](../notes/bilinear-character-sum-formalization.md).

[CompletePeriodCharacterJoin](Wimmelbilder/CompletePeriodCharacterJoin.lean)
checks the affine bilinear sum over labelled complete residue periods
and one extra zero, retaining arbitrary finite input labels and weights.
The physical interval bijection, correlated modulus composition and
acquisition costs remain ordinary; see
[the scope](../notes/complete-period-character-join-formalization.md).

[CharacterBandKernel](Wimmelbilder/CharacterBandKernel.lean)
checks the actual finite reciprocal kernel, its Horner recurrence,
telescoping residual, recursively acquired polynomial of degree at most
the truncation index, and weighted power-sum expansion. The complex
band estimates, lattice generating functions, precision and polynomial
bit-cost theorem remain ordinary; see
[the scope](../notes/character-band-kernel-formalization.md).

[FourierImportance](Wimmelbilder/FourierImportance.lean)
derives the actual finite importance sample's normalized mean, second
moment, Cauchy bound and centered variance. Positive proposal weights
and the original index count are explicit. The Fourier coefficient
witnesses, arithmetic constructions and readout implications remain
ordinary; see [the scope](../notes/fourier-importance-formalization.md).

[PublicEvenRootCover](Wimmelbilder/PublicEvenRootCover.lean) defines the
even cutoff pool using only `N`. It proves the pool's cardinal bound,
evenness, thin-band coverage and existence of a factor-bearing numerator
request. The numerator's acquisition, composite selector execution and
expected work remain outside this finite theorem; see
[the scope](../notes/public-even-root-cover-formalization.md).

[QuadraticTriangleCharacter](Wimmelbilder/QuadraticTriangleCharacter.lean)
checks the actual triangle-index equivalence, product phases, even and
odd layers, and the opposite-frequency contraction into two quadratic
prefix products. The division-free identity holds in a commutative ring;
complex specialization and acquisition costs remain ordinary. See
[the scope](../notes/quadratic-triangle-character-formalization.md).

[FiniteMaskProductError](Wimmelbilder/FiniteMaskProductError.lean)
checks the actual finite product error, coordinate mass and box error,
and their composition with facet masks. The weighted version retains
repeated occurrences and their supplied nonnegative weights. Gaussian
smoothing, infinite summability, period reduction and bit complexity
remain ordinary proofs; see
[the scope](../notes/finite-mask-product-error-formalization.md).

[FourierAliasRefinement](Wimmelbilder/FourierAliasRefinement.lean)
derives the actual weighted integer congruence split and its odd-grid
Fourier packet from finite geometric cancellation. Negative product
defects and repeated occurrences are retained, and composite moduli
are allowed. The normalized complex application, random-shift variance
and acquisition costs remain ordinary; see
[the scope](../notes/fourier-alias-refinement-formalization.md).

[ProductCollisionParameters](Wimmelbilder/ProductCollisionParameters.lean)
constructs positive coprime parameters from an actual product collision
using gcd and natural division. Its decoder proves injectivity and a
finite cardinality bound by positive four-factor tuples. The harmonic
estimate, Fourier variance and algorithmic cost remain ordinary;
see [the scope](../notes/product-collision-parameters-formalization.md).

[ProductWindowCandidates](Wimmelbilder/ProductWindowCandidates.lean)
checks the actual encoding $(P,Q)\mapsto(PQ,P)$, its natural-division
decoder, injectivity on positive first coordinates, forward and reverse
membership in a positive product window, and the finite candidate bound
by the sum of divisor cardinalities. The finite divisor sets are counting
objects, not an acquired list or a factoring procedure. Exact polygon
counting, candidate enumeration, the divisor growth estimate, sampling
and bit complexity remain ordinary arguments in the
[candidate readout](../notes/collar-candidate-readout.md); see the
[formalization scope](../notes/product-window-candidates-formalization.md).

[EndpointTangentCollars](Wimmelbilder/EndpointTangentCollars.lean)
checks the actual rational tangent and secant defects, boundary
comparisons, both subdivision inclusions, exact-product retention and
the common defect width. These are closed masks; discrete half-open
source ownership and adaptive counting remain ordinary. See the
[geometry scope](../notes/endpoint-tangent-collars-formalization.md).

[CollarLineReadout](Wimmelbilder/CollarLineReadout.lean) checks the
quadratic and square-discriminant consequences of the actual line and
product equations, a guarded converse, and the boundary coordinates and
signed area of the specified collar triangle. The integer-lattice area
argument, exact line counts, integer-square-root readout and
$O(N^{1/3}\,\mathrm{poly}(n))$ adaptive complexity remain ordinary
proofs. The [line/area scope](../notes/collar-line-readout-formalization.md)
separates those arguments from the seven checked statements. The
[random refinement law](../notes/random-offset-collar-refinement.md)
is also an ordinary proof; it does not establish polynomial expected
tree size.

[CollarGramVolume](Wimmelbilder/CollarGramVolume.lean) defines the
actual three-feature integer Gram entries and their explicit determinant.
It checks the six-moment formula, the ordered-triple identity
$6\Gamma=\sum\Delta^2$, nonnegativity, zero exactly when all triangle
determinants vanish, and the resulting common line through two distinct
points. The [scope](../notes/collar-gram-volume-formalization.md)
allows empty index types and repeated coordinates without hiding their
multiplicity. The [moment acquisition and correlated offset law](../notes/collar-gram-refinement.md)
remain ordinary proofs, as does the separate
[coarse-cap search bound](../notes/coarse-collar-noncollinearity.md).
No useful mean-progress or expected factoring bound is asserted by this
module.

[FixedSlabGram](Wimmelbilder/FixedSlabGram.lean) checks signed integer
division as the actual half-open slab test, then derives the fiber Gram
identity, common-index aggregation and its linear-inequality encoding.
The [scope](../notes/fixed-slab-gram-formalization.md) retains repeated
labels, empty fibers and all denominator guards. The ordinary
[joint acquisition](../notes/fixed-slab-gram-acquisition.md) lifts the
degree-four weight to a constant number of fixed-dimensional unweighted
lattice counts. Its range queries, sparse listing and exact Gram-weighted
sampler do not require an initial loop over every slab. These acquisition
and complexity claims, and rational parameter conversion, remain
ordinary; the module does not resolve factors in zero-Gram slabs.

[GridPolynomialCover](Wimmelbilder/GridPolynomialCover.lean) checks
actual nested-polynomial evaluation on Cartesian grids, separate and
total coefficient-degree bounds, multiplication of those bounds, and
the complete-cover inequalities $m\le BD$ and $m\le\sum_i d_i$.
The root-count argument is proved from linear factors. Its
[scope](../notes/grid-polynomial-cover-formalization.md) separates this
finite algebra from the ordinary placement of a large nontarget grid
in a [fixed root collar](../notes/fixed-root-algebraic-cover-budget.md).
This is a degree budget for complete zero-covers, not a factoring bound.

[FiniteFeatureLeverage](Wimmelbilder/FiniteFeatureLeverage.lean) defines
the actual finite feature Gram and kernel. From a left-inverse equation
verified against that Gram, it derives feature reproduction, kernel-row
squared norm, total leverage mass, nonnegativity and squared-feature
domination. The [scope](../notes/finite-feature-leverage-formalization.md)
states the positive-denominator guard and the distinction between field
identities and ordered-field inequalities. The ordinary
[moment sampler](../notes/polynomial-moment-sampling.md) constructs the
basis, inverse and integer adjugate weight and pays for exact unranking;
those algorithms and their bit costs are not encoded in this module.
No target concentration or expected factoring bound is assumed proved.

[IndexedCollarSlack](Wimmelbilder/IndexedCollarSlack.lean) checks the
actual midpoint-tangent and secant formulas for one indexed collar,
their half-open source conversion and their joint common-slack form.
At the aligned fine index the same slack factors exactly by $N-PQ$.
The [scope](../notes/indexed-collar-slack-formalization.md) states every
positive-denominator guard and leaves integer ownership, fine-family
isolation and the external prefix-count compiler ordinary. The
[active critical step](../notes/polynomial-critical-step.md) requires a
faster acquired contraction of this actual family; the finite encoding
does not assume or prove polynomial counting work.

[UniqueTensorImportance](Wimmelbilder/UniqueTensorImportance.lean)
defines the actual product of natural local table entries and its finite
contraction. Total one forces a single positive assignment with unit
local multiplicities. The actual importance sample then has second
moment equal to the reciprocal proposal mass of that assignment, and
variance one less. Its [scope](../notes/unique-tensor-importance-formalization.md)
distinguishes field identities from their probability interpretation,
unsigned arithmetic tensors from signed pieces, and a hit from paid
reconstruction of internal states. It supplies no proposal sampler or
arithmetic success bound.

[SquareZeroMarkedMoment](Wimmelbilder/SquareZeroMarkedMoment.lean)
specializes the existing finite product expansion to a common mark,
then to the actual ring modulo $R^2$. It checks weighted and local-factor
contractions and canonical-residue digit decoding with the required
no-wrap bounds. Its [scope](../notes/square-zero-marked-moment-formalization.md)
leaves the external digit ownership, marked-table constructor and
half-rate cost proof ordinary. The resulting
[adapter](../notes/one-contraction-factor-moment.md) uses the external
integer evaluator, with no assumption that its internal divisions
work over a quotient ring.

[UnitDifferenceInterpolation](Wimmelbilder/UnitDifferenceInterpolation.lean)
proves the polynomial factor theorem, a root bound and interpolation
uniqueness when distinct evaluation nodes differ by units. These hold
over a nontrivial commutative ring with zero divisors. An actual finite
geometric sum also certifies the unit differences used in dyadic
transforms. The [scope](../notes/unit-difference-interpolation-formalization.md)
leaves the concrete source modulus, Fourier inverse and complete
[row reconstruction](../notes/interpolated-top-row-acquisition.md)
ordinary. No factoring or contraction runtime is asserted by these
five finite algebraic statements.

[BoundedCarryRun](Wimmelbilder/BoundedCarryRun.lean) derives the inclusive
four-digit coefficient alphabet and the actual floor-carry arithmetic.
It checks carry-range preservation, telescoping, equivalence of all
local digit checks to one word congruence, the final-zero equality,
and the bound of six on the carry used by the column counter. Its
[scope](../notes/bounded-carry-run-formalization.md) distinguishes these
eight finite statements from the ordinary 112-state count, exact
sampler, bit-cost proof and source-specific boundary bijection.

[BoundedResidueFiber](Wimmelbilder/BoundedResidueFiber.lean) constructs
the actual quotient/remainder bijections for half-open and inclusive
integer windows. Their cardinalities give the constant progression
choices and the single-endpoint correction used in the alternating
carry join. It also checks preservation of the global coefficient-based
carry bound and of the smaller rectangular carry range. Its
[scope](../notes/bounded-residue-fiber-formalization.md) leaves the
source-specific pairing, endpoint masks, full partial-join count,
exact sampling and bit costs ordinary. Nine declarations, including
the two explicit bijections, are checked.

## Exact batch smooth-part arithmetic

[BatchedSmoothPart](Wimmelbilder/BatchedSmoothPart.lean) proves that
the actual gcd with a sufficiently powered base product is the greatest
base-supported divisor of a positive candidate. Its quotient is coprime
to the base product. A defined residue-squaring recurrence gives the
same gcd at every divisor of a shared modulus, without coprimality or
distinctness assumptions on the candidates. The final theorem identifies
all divisors of the computed smooth part for a finite prime base.
The [scope record](../notes/batched-smooth-part-formalization.md) separates
these eight checked arithmetic statements from the ordinary batch-tree,
probability, density and expected-bit-cost proofs.

## Separated-prime product counting

[SeparatedPrimeProducts](Wimmelbilder/SeparatedPrimeProducts.lean)
derives the actual binary-swap description of integer-product fibers
for words choosing primes from disjoint bins. Each fiber has at most
$2^J$ elements. Finite Cauchy counting on four classes then proves
$M^2\le4\cdot2^J\lvert V\rvert$ for the actual image of the
same-class pair set. The
[scope record](../notes/separated-prime-products-formalization.md)
lists seven checked statements and leaves the CRT interpretation,
prime-bin population, sampler and complete expected-bit-cost proof
ordinary.

## A kernel from the actual padded relation map

[SparseRelationKernel](Wimmelbilder/SparseRelationKernel.lean) defines
the zero-row extension of a rectangular linear map and its actual
iterated vectors. The appended coordinate forces every monic dependence
to have zero constant coefficient. Shifting the first such dependence
gives a concrete nonzero vector in the original kernel. Finiteness
proves that a dependence exists, so the final existence theorem does
not assume a supplied kernel or dependence. The
[scope record](../notes/sparse-relation-kernel-formalization.md)
distinguishes its six checked statements from the ordinary sharp
dimension bound, coordinate recurrence algorithm and complete
expected-bit-cost proof.

## Dyadic divisor and root capacities

[DyadicRootCapacity](Wimmelbilder/DyadicRootCapacity.lean) derives the
two-sign classification for actual product square roots with one
coordinate fixed, and bounds the resulting finite fiber by two. It
also proves $d\,|\{t\in[T,2T):d\mid t\}|\le2T$ for $T>0$,
including $d=0$. The
[scope record](../notes/dyadic-root-capacity-formalization.md)
separates these three checked statements from the ordinary CRT,
prime-power root, sampling, population and complexity arguments in the
thin-window construction.

## Cancellation for the squaring map

[ClassSquareCancellation](Wimmelbilder/ClassSquareCancellation.lean)
derives the actual square-fiber cardinality, the corresponding finite
preimage count, and equality between square-kernel and square-quotient
cardinalities. Same-coset pair counting and an explicit product-fiber
bound give $|W|^2\le B|s^{-1}(S)|$ for the actual product image $S$.
The [scope record](../notes/class-square-cancellation-formalization.md)
separates these six checked statements from the ordinary ideal-source,
prime-density, factor-readout and complexity proofs. In particular,
the arithmetic bound $B=2^J$ remains an explicit input to this finite
group theorem.

## Primitive ideals in an arbitrary quadratic order

[PrimitiveOrderIdeal](Wimmelbilder/PrimitiveOrderIdeal.lean) derives
the literal product identity
$\langle a,x\rangle\langle a,-b-x\rangle=\langle a\rangle$
from $x^2+bx+ac=0$ and an integer gcd condition. Both product inclusions
and the three-term Bézout equation are proved. The
[scope record](../notes/primitive-order-ideal-formalization.md)
separates these six checked algebraic statements from the ordinary
quadratic-order construction, general-input factorer and recursive
complexity proof. No invertibility premise is supplied.

## Shared atoms and signed-relation readout

[SUnitRelationReadout](Wimmelbilder/SUnitRelationReadout.lean) proves
the actual product expansion through a shared integer exponent matrix,
its relation equivalence, and an integral-preimage certificate. It then
splits signed exponents into Euclidean parity and half exponents and
derives the explicit public and private products with equal squares in
$\mathbb Z/N\mathbb Z$. The
[scope record](../notes/s-unit-relation-readout-formalization.md)
distinguishes these eleven checked identities from literal ideal descent,
S-unit rank, relation-lattice acquisition, probability and bit complexity.

## Exact kernels for pooled valuations

[PooledValuationKernel](Wimmelbilder/PooledValuationKernel.lean)
derives the exact kernel of retained valuation rows and opaque singleton
coordinates, then preserves it through the saved row-exponent matrix.
It also proves $\ker(WE)=\ker(E)$ when each basis column of $W$ has
a nonzero private label, the finite identity used after coprime ideal
refinement. The [scope record](../notes/pooled-valuation-kernel-formalization.md)
separates these eight checked statements from ideal saturation,
refinement, integer-kernel acquisition, rank, probability and costs.

## Actual top counts and their second moments

[TopCountSecondMoment](Wimmelbilder/TopCountSecondMoment.lean)
expands the actual weighted Boolean count, separates its diagonal,
and derives the count's second-moment bound from the off-diagonal
pair estimates. It also proves the centered variance identity and
the finite deviation bound. The
[scope record](../notes/top-count-second-moment-formalization.md)
distinguishes these eight checked statements from the arithmetic pair
estimates, independent field-pool coverage and complete runtime proof.

## Exact compression of quotient rows

[QuotientStarCompression](Wimmelbilder/QuotientStarCompression.lean)
defines the signed edge incidence, proves component-sum conservation,
and constructs an explicit star lift. It preserves both the integer
seed exponents and the actual quotient product, and derives the exact
relation image of the star. The
[scope record](../notes/quotient-star-compression-formalization.md)
separates these eight checked statements from acquiring arithmetic
representations, finding a forest in an arbitrary graph, visible-rank
bounds, root probabilities and bit-work estimates.

## Integer-centered cubic endpoints

[CubicIntegerEndpoints](Wimmelbilder/CubicIntegerEndpoints.lean)
derives the six signed values of the actual doubled cubic and transfers
them to half-unit endpoints in any linearly ordered field. Every shift
of magnitude at most one retains a margin of at least one eighth.
The [scope record](../notes/cubic-integer-endpoints-formalization.md)
separates these four checked statements from real-root existence,
number-field signatures, ideals, seed probabilities and acquisition.

## A two-coordinate quadratic norm contraction

[MixedQuadraticNorm](Wimmelbilder/MixedQuadraticNorm.lean) computes
the remainder of the actual odd product polynomial modulo a monic
quadratic, then proves its factored norm, trace and shifted root-product
identity over any commutative ring. Its
[scope record](../notes/mixed-quadratic-norm-formalization.md) separates
the seven finite statements from number-field norms, ideal equality,
signatures, acquisition costs and finding a useful coefficient pair.

## Complete conic root fibers

[ConicRootSource](Wimmelbilder/ConicRootSource.lean) constructs the
actual unit-to-conic bijection and its fixed-offset restriction to all
square roots. The fiberwise unit test works over a commutative ring
with unit two. The [scope record](../notes/conic-root-source-formalization.md)
separates its seven checked statements from CRT probabilities, exact
sampling, expected bit cost and the joint arithmetic construction.

## Actual mixed-unit squareclass defects

[MixedUnitSquareClasses](Wimmelbilder/MixedUnitSquareClasses.lean)
proves the actual square-lift defects, their product expansion and
denominator clearing, then derives the independence of the three
concrete characteristic-two numerators modulo the actual septic.
The [scope record](../notes/mixed-unit-square-classes-formalization.md)
separates these ten finite statements from local orders, number fields,
square acquisition, density theorems and expected bit-work arguments.

## An explicit cubic square construction

[CubicSquareConstruction](Wimmelbilder/CubicSquareConstruction.lean)
checks the literal cubic factors, polynomial square defect, initialized
integer coefficients, guarded square roots and bad-denominator
implication. It also checks the actual one-parameter map used in the
solvability count. The
[scope record](../notes/cubic-square-construction-formalization.md)
separates its ten identities from field classification, irreducibility,
character counts, modular root acquisition and expected complexity.

## Uniform bootstrap cost bounds

[BootstrapCostFloor](Wimmelbilder/BootstrapCostFloor.lean) derives
polynomial total cost for the square-size child recurrence, retaining
repeated calls and an ambient cost multiplier. It also proves the
general rate bound $T(n)\le K n^{C g(n)}$ for nondecreasing positive
integer $g$ and the literal child guard
$m^{g(n)}\le n^{g(n)-1}$. The
[scope record](../notes/bootstrap-cost-floor-formalization.md)
separates these eleven finite recurrence statements from conditional
expectations and the arithmetic construction required to apply them.

## Finite bounds for unit saturation

[CubicUnitSaturation](Wimmelbilder/CubicUnitSaturation.lean) proves
the norm-product gap, its fourth-power consequence and the explicit
finite root-index bound. Its odd/even root identities hold in a
commutative ring, with a genuine unit used for the odd-index inverse.
The [scope record](../notes/cubic-unit-saturation-formalization.md)
separates these six claims from number-field unit acquisition,
fixed-rank packing, bounded-height enumeration and bit complexity.

## Exact primitive-monomial fibers

[PrimitiveMonomialFibers](Wimmelbilder/PrimitiveMonomialFibers.lean)
constructs the Bézout section and explicit kernel and fiber equivalences
for the actual integer monomial on a commutative group. It derives
equal finite fiber cardinalities and the finite relation-union bound.
The [scope record](../notes/primitive-monomial-fibers-formalization.md)
separates its nine statements from unit-height bounds, field selection,
source probabilities and arithmetic acquisition costs.

## Arithmetic of compatible quadratic neighbors

[QuadraticUnitNeighbors](Wimmelbilder/QuadraticUnitNeighbors.lean)
derives the actual shifted remainder, its two-root resultant product,
conjugate inverse, gcd normalization and explicit integral pair
interpolant. It also proves the integer quadratic and discriminant
identities used to recover offsets. The
[scope record](../notes/quadratic-unit-neighbors-formalization.md)
separates these ten claims from the real-order unit classification,
the complete neighbor list, source probabilities and bit costs.

## A finite bound for selections from two stars

[TwoStarSelection](Wimmelbilder/TwoStarSelection.lean) defines the
actual filtered neighbor sets and proves that a compatible selection
using both sides has at most $2D$ vertices when each opposite degree
is at most $D$. Larger selections use one side only. The
[scope record](../notes/two-star-selection-formalization.md)
separates these five finite statements from the arithmetic degree
bound $D=21$, the complete selector and its source probability.

## Odd-power quadratic norm arithmetic

[OddPowerQuadraticNorm](Wimmelbilder/OddPowerQuadraticNorm.lean)
checks the initialized quadratic generator, its explicit inverse and
square identity, and the actual integer implication
$p^{2r}\mid(a^2+ptab-pb^2)\Rightarrow p^r\mid a,b$.
The [scope record](../notes/odd-power-quadratic-norm-formalization.md)
separates these seven claims from the ordinary unit-generator algorithm,
complete norm enumeration, interpolation tests and bit costs.

## Torsion image counts and the actual dictionary

[TorsionImagePooling](Wimmelbilder/TorsionImagePooling.lean)
bounds the actual union of power-root pairs in two fields by
$\sum_{t=1}^T t^2$. It defines chronological first occurrences and
repeats, proves their exact partition, and derives the finite repeat
budget, including a preseeded dictionary. The
[scope record](../notes/torsion-image-pooling-formalization.md)
separates these nine statements from cyclotomic degrees, specialization,
the conditional root law, stopping times and all acquisition costs.

## Initialized Gram anchors and complete prefix fibers

[TridiagonalGramAnchor](Wimmelbilder/TridiagonalGramAnchor.lean)
derives the literal continuant constant terms from the unit pivots,
proves that the public diagonal determines those pivots, and constructs
an integer-polynomial Bezout certificate for adjacent continuants.
It also gives actual cumulative-product equivalences on complete
prescribed square fibers. The
[scope record](../notes/tridiagonal-gram-anchor-formalization.md)
separates these eight declarations from the Gram determinant and
spectrum interpretation, conditional sampling laws, product split,
component extraction and bit costs.

## Quadratic norm compilation and certified margins

[QuadraticNormCompiler](Wimmelbilder/QuadraticNormCompiler.lean)
constructs the actual Horner quotient and remainder for an arbitrary
coefficient list, propagates its quadratic norm, and builds an integral
Bezout certificate from a unit norm value. Its seven declarations are
described in the [compiler scope](../notes/quadratic-norm-compiler-formalization.md).

[NormMarginCells](Wimmelbilder/NormMarginCells.lean) derives a factor
gap from a nonzero integral product and bounds the literal quadratic
approximation error. Its eleven declarations prove retention of
nonzero products and exclusion of zeros by the offset halfspaces.
The [margin scope](../notes/norm-margin-cells-formalization.md)
distinguishes these finite statements from root isolation, strict
concavity, integer-hull enumeration and all polynomial bit costs.
The ordinary [catalogue theorem](../notes/bounded-quadratic-unit-catalogue.md)
combines these ingredients to acquire every bounded quadratic unit
atom for a simple totally real anchor; its complete complexity
theorem is not attributed to Lean.

## Independent digits for the compatible exponent source

[ExponentComponentDigits](Wimmelbilder/ExponentComponentDigits.lean)
defines expansion from actual representative digits and restriction
back to those representatives. Seven declarations prove both inverse
laws, the resulting equivalence and its exact cardinal product.
The [scope](../notes/exponent-component-digits-formalization.md)
separates these finite statements from the acquired component graphs,
Lucas tests, prime-power assembly, CRT, uniform sampling and bit costs
in the [exponent construction](../notes/adaptive-exponent-compatibility.md).

## Principal-unit carries and digit removal

[PrincipalUnitFiltration](Wimmelbilder/PrincipalUnitFiltration.lean)
derives second-order power and finite-product remainders, the increase
of divisibility under powering, and removal of a specified leading
digit by an actual unit inverse. Ten declarations include an explicit
geometric inverse and annihilation in the concrete prime-power residue
ring. The identities hold for every natural base in a commutative ring.
The [scope](../notes/principal-unit-filtration-formalization.md)
separates these checked identities from the complete finite presentation,
integer lattice acquisition, local-global argument, exact count and
uniform sampling proved in the ordinary
[integral exponent theorem](../notes/integral-exponent-period-kernel.md).
No total algorithmic cost or admission probability is attributed to Lean.

## Conductor descent and computed coprime powers

[ConductorUnitDescent](Wimmelbilder/ConductorUnitDescent.lean)
derives subring membership of a principal unit and its inverse from
literal conductor containment. Iterated carries then derive a power
of a unit that matches a subring unit modulo the base. Lean's computed
extended-gcd coefficients combine this power with a verified coprime
power to recover the original unit in the subring. Six claims are
checked. The [scope](../notes/conductor-unit-descent-formalization.md)
keeps local-order construction, residue matching, complete exponent
kernels, lattice reduction, sampling and all algorithmic costs outside
these algebraic statements.

## Literal supported-exponent interpolation

[SupportedExponentInterpolation](Wimmelbilder/SupportedExponentInterpolation.lean)
derives the values of an actual finite-product polynomial at its base
quadratic root and every shifted quadratic root. The root equation
supplies the inverse and power cancellation; the initialized coefficient
product supplies the base value. All six identities hold in an arbitrary
commutative ring, including rings with zero divisors. The
[scope](../notes/supported-exponent-interpolation-formalization.md)
keeps monic remainder compression, source acquisition, root distributions,
signature restrictions and complete costs outside these finite claims.

## Simultaneous cross coprimality

[SupportedCrossCoprimality](Wimmelbilder/SupportedCrossCoprimality.lean)
proves an explicit Bezout identity from the source's cross-difference
divisibility, then derives coprimality of the actual finite products.
The computed extended-gcd coefficient supplies the inverse congruence
used by the second CRT. The six reported statements allow signed
integers and empty finite products; they do not assume coprimality
as an oracle. The
[scope](../notes/supported-cross-coprimality-formalization.md)
separates these identities from source generation, CRT heights,
positivity, component admission and complete costs.

## Reciprocal quadratic products and diagonal brackets

[ReciprocalQuadraticProduct](Wimmelbilder/ReciprocalQuadraticProduct.lean)
derives the literal quadratic products on the two reciprocal branches,
their actual inverse coordinates and the even diagonal normalization.
Its ordered-field consequences rule out the two even brackets when
the shared product is at most minus one, and derive the common scalar
inequality from the two odd brackets. The six statements and their
[scope](../notes/reciprocal-quadratic-product-formalization.md)
do not formalize the sum-of-squares interpolation, CRT geometry or
whole nonnegative-completion exclusion.

## The affine norm selector

[AffineNormSelector](Wimmelbilder/AffineNormSelector.lean) derives the
literal quadratic norm expansion, its supported quotient and a genuine
degree-bounded affine remainder. Actual component norm multiplication,
nonzero-factor cancellation and polynomial degree uniqueness force
the high coefficient tests. A nonzero slope then gives parameter
uniqueness. The six statements and their
[scope](../notes/affine-norm-selector-formalization.md) do not establish
the source degree theorem, trace classification, sparse irreducibility,
admission probability or bit-cost bound.

## Rectangle interpolation and the actual square-root fibers

[RectangleBlockCompiler](Wimmelbilder/RectangleBlockCompiler.lean)
derives the literal rectangle coefficient identities, quadratic-product
difference and both integral interpolation quotients. It constructs
the product-root homomorphism, identifies its kernel, and gives an
explicit equivalence between a prescribed-square preimage and one
latent square-root fiber. The cardinality follows from that equivalence.
The six statements and their
[scope](../notes/rectangle-block-compiler-formalization.md)
do not formalize the conic sampling probabilities, semiprime CRT,
growing general block source, field admission or expected costs.

## Cross-edge coprimality and prime-support stars

[GrowingBlockCrossCoprimality](Wimmelbilder/GrowingBlockCrossCoprimality.lean)
constructs explicit cross-edge Bezout coefficients from the actual
common-multiple identity. It derives integer gcd one, then proves
that every nonempty nonunit-divisor support in the source's array
lies in a single row or column. The five claims and their
[scope](../notes/growing-block-cross-coprimality-formalization.md)
leave the valuation-based CRT compatibility, general ideal
certificate, sampling law and expected costs as ordinary proofs.

## Exact square-product candidate coverage

[SquareProductSelector](Wimmelbilder/SquareProductSelector.lean)
derives the integer-denominator gap, the literal polynomial residual
equation and its divisibility filter. It proves uniqueness of a
progression point below a shorter threshold, identifies its least
positive representative, and combines these facts into actual
square-point candidate coverage. The five claims and their
[scope](../notes/square-product-selector-formalization.md)
leave the analytic tail bound, residual degree and nonvanishing,
root acquisition, source period comparison and expected costs as
ordinary proofs.

## Interleaved block gcds and CRT compatibility

[InterleavedBlockCRT](Wimmelbilder/InterleavedBlockCRT.lean)
derives explicit affine-edge Bezout coefficients from the actual
slope-divisibility witness. It then proves the exact gcds of the
row and column products and all pairwise compatibility conditions
for their prescribed residues. The five claims and their
[scope](../notes/interleaved-block-crt-formalization.md)
leave source sampling, the conic fiber law, CRT solution acquisition,
the integral block certificate and expected costs as ordinary proofs.

## Gcd repair without the full slope lcm

[GcdRepairMultiplier](Wimmelbilder/GcdRepairMultiplier.lean)
derives the new slope divisor, its coprimality with the current
accumulator, and preservation of the product-divisor invariant.
It proves doubling at every failed pass and the finite trace bound
$2^t\le C_t\le\Delta$. The five claims and their
[scope](../notes/gcd-repair-multiplier-formalization.md)
leave the loop, logarithmic iteration count, bit costs, sampler,
private-root law and final CRT acquisition as ordinary proofs.

## Exact prime-power collision counts

[PrimeSupportCollisions](Wimmelbilder/PrimeSupportCollisions.lean)
derives the unique zero-edge slope from a literal inverse.
It identifies repeated unit slope values as the image of actual
unordered collision pairs and bounds their number by the pair
count. Negative inversion then gives the exact number of bad unit
multipliers in a finite commutative ring. The five claims and their
[scope](../notes/prime-support-collisions-formalization.md)
leave the integer prime-power interpretation, adaptive sampling,
weighted tail, expected support budget and height-conditioned
sampler as ordinary proofs.

## Explicit translated-unit inverses and normalized images

[TranslatedHelperUnit](Wimmelbilder/TranslatedHelperUnit.lean)
acquires the literal quotient of $F-F(-j)$ by $X+j$.
A sign-valued evaluation then gives an explicit unit inverse at
every actual root. It checks the completion evaluation and the
image-one normalization for two congruent shifts using the acquired
second inverse. The five claims and their
[scope](../notes/translated-helper-unit-formalization.md)
leave the eliminant, complete integer-parameter acquisition,
number-field interpretation, helper independence, signatures and
admission probability as ordinary arguments.

[PairedHelperIntegerRange](Wimmelbilder/PairedHelperIntegerRange.lean)
derives the actual positive and bounded-negative quadratic margins,
their strict finite-product bounds, integer nondivisibility, and
value-one exclusions from the literal polynomial divisor. Its five
claims use a positive exponent no larger than the number of factors;
the zero-exponent endpoint is deliberately outside the exclusion.
The [scope record](../notes/paired-helper-integer-range-formalization.md)
keeps the source acquisition, final shift-range deduction,
discriminant lift, real-root count, and admission probability ordinary.

[BinaryPowerRelationReadout](Wimmelbilder/BinaryPowerRelationReadout.lean)
defines a recursive binary recovery procedure and proves that its
literal output is either a bounded exponent or an actual residual
involution distinct from the two prescribed signs. It also constructs
the odd-power equivalence of square-root fibers and checks relation
reduction, the state-upgrade powers and the known-root comparison.
The [scope record](../notes/binary-power-relation-readout-formalization.md)
keeps the CRT gcd interpretation, conditional probabilities,
the bound of $n+2$ admitted calls, and total bit costs ordinary.
No source-admission rate is asserted.

[UnimodularRootFibers](Wimmelbilder/UnimodularRootFibers.lean)
expands the actual finite monomial products and proves their matrix
composition. Two supplied integer inverse-array equations then
give inverse monomial maps on the full Cartesian square-root fibers.
Coordinatewise odd powers preserve this equivalence. The five
[checked claims](../notes/unimodular-root-fibers-formalization.md)
leave normal-form acquisition, rational seed rank, joint finite
uniformity and expected-work estimates as ordinary proofs.

[PrimeHelperSelector](Wimmelbilder/PrimeHelperSelector.lean)
derives the common-helper quotient identity from actual polynomial
factors, now including the offset $A=(S-1)/B$ of a supplied
interpolant. Exact division certificates construct the affine
remainder and force its high coefficients to vanish. A nontrivial
coefficient pair supplies the explicit rational candidate. Its eight
[checked statements](../notes/prime-helper-selector-formalization.md)
retain the original five statements as zero-offset specializations.
The source-specific Descartes argument, irreducibility classification,
real embeddings, helper rank, relation acquisition, bit costs and
event frequency remain ordinary mathematics.

[ComponentUnitSeedCount](Wimmelbilder/ComponentUnitSeedCount.lean)
derives exceptional-root proximity from a literal finite unit product,
proves uniqueness of an integer in an open half-unit disk, and bounds
the resulting integer-target set by an actual injection. Its four
[checked statements](../notes/component-unit-seed-count-formalization.md)
use squared distances over an ordered field. The helper-root geometry,
resultant identification, finite target acquisition and completion
irreducibility are ordinary proofs.

[NormalizedRatioUnits](Wimmelbilder/NormalizedRatioUnits.lean)
derives explicit polynomial inverse and ratio identities, constructs
the corresponding unit at a zero of the completion, and proves its
specialization. Its seven
[checked statements](../notes/normalized-ratio-units-formalization.md)
work over any commutative ring, including the new normalization of a
numerator outside the original factor list and construction of an inverse
from actual integer multiplication coordinates. Norms, the acquired
Eisenstein source, the complete quadratic catalogue, conditional root law,
generated rank and bit costs remain ordinary.

[WeightedRelationExtrema](Wimmelbilder/WeightedRelationExtrema.lean)
checks actual finite recentering and weighted balance, excludes linear
maximum and minimum coordinates, and bounds a seed row with one possible
negative off-diagonal term. Its five
[checked statements](../notes/weighted-relation-extrema-formalization.md)
support the ordinary independence proof; embeddings, logarithms, the
canonical source classification and retry consequences remain ordinary.

[FullTensorRelationCoordinates](Wimmelbilder/FullTensorRelationCoordinates.lean)
derives constant factors from literal outer-product coordinates,
reconstructs their scalar values and inverses, and constructs the
common-image fiber equivalence. Its four
[checked statements](../notes/full-tensor-relation-coordinates-formalization.md)
do not assume the desired support or equivalence conclusion.
The tensor basis interpretation, field intersection, projected relation
rank, component compiler and total costs remain ordinary.

[CatalogueTraceFilter](Wimmelbilder/CatalogueTraceFilter.lean) proves
the initialized quadratic trace recurrence's coefficient and degree bounds,
its evaluation at two roots, and the exact degree and finite root bound
of the original-image catalogue filter. Its four
[checked statements](../notes/catalogue-trace-filter-formalization.md)
leave resultant specialization, CRT probability and source cost ordinary.

[CatalogueSquareCorrection](Wimmelbilder/CatalogueSquareCorrection.lean)
derives the public correction from an exact relation with even auxiliary
exponents, the original-only private square equality, and the corrected
root of one. Its three
[checked statements](../notes/catalogue-square-correction-formalization.md)
assume no roots of unmatched units. Relation acquisition, binary-image
completeness, conditional success and expected work remain ordinary.

[NormalizedSquareCandidates](Wimmelbilder/NormalizedSquareCandidates.lean)
checks the cleared quadratic square approximation, its error bracket,
the Newton residual and the actual inverse-clearing formula for the
source derivative. Its six
[checked statements](../notes/normalized-square-candidates-formalization.md)
also derive the filter's degree two and finite root count. Local
valuations and convergence, the real-sign kernel, global factorization,
legal specialization, source probability and complexity remain ordinary.

[ReferencePowerGate](Wimmelbilder/ReferencePowerGate.lean) proves
literal integral-unit certificates for the generalized reference power,
derives an actual unit at a completion zero, computes the derivative
change from reference power two to four, and gives an explicit integer
Bezout proof for the repaired gcd branch. Its four
[checked statements](../notes/reference-power-gate-formalization.md)
leave Eisenstein irreducibility, real and dyadic eligibility, the
private-root law, number-field readout and expected work ordinary.

[LocalSquareCharacter](Wimmelbilder/LocalSquareCharacter.lean) proves
descent through an actual polynomial divisibility certificate and
denominator inverse, the finite-group power character's action on
squares, its value on the literal selected product, and removal of
the fourth-power pair denominator. Its four
[checked statements](../notes/local-square-character-formalization.md)
leave residue-field acquisition and cardinalities, binary-character
interpretation, the matrix sampling law and all learner costs ordinary.

[GenericSquareObstruction](Wimmelbilder/GenericSquareObstruction.lean)
proves actual prime-division descent, a strict denominator-degree
contradiction, the finite selected-product obstruction and literal
fraction clearing under an injective polynomial embedding. Its four
[checked statements](../notes/generic-square-obstruction-formalization.md)
leave generic-field identification, the quadratic primality checks,
specialization, the norm-resultant test and all source rates ordinary.

[PrescribedCharacterSource](Wimmelbilder/PrescribedCharacterSource.lean)
proves pair-product and completion-value preservation, the literal
formal-derivative identity, its exact quadratic degree, a bound of
two bad nonzero rescalings and an acquired good choice from a larger
finite pool. The five
[checked statements](../notes/prescribed-character-source-formalization.md)
leave the explicit three-square pool, character assignments, prime
acquisition, CRT, field construction and all source rates ordinary.

[NormCertificateReadout](Wimmelbilder/NormCertificateReadout.lean)
proves a literal denominator inverse from a square and Bezout
identity, differentiates the actual weighted polynomial norm, and
constructs a residue-ring square root from explicit leading-weight
and cofactor-times-derivative inverses. Its three
[checked statements](../notes/norm-certificate-readout-formalization.md)
leave certificate acquisition, bounded-cofactor existence and
uniqueness, rational denominator handling and all source rates ordinary.

[OrderFiberPotential](Wimmelbilder/OrderFiberPotential.lean)
checks the literal failure-potential rule: unequal dimensions receive
zero potential, equal positive dimensions are retained, and two zero
dimensions receive the old dimension. Its four-sign sum is at most twice the old
dimension, so the rational average is at most half. The three
[checked statements](../notes/order-fiber-potential-formalization.md)
leave order acquisition, ideal indices, the private-sign law, iteration
and bit complexity ordinary.

[DescentLedgerThreshold](Wimmelbilder/DescentLedgerThreshold.lean)
uses a nonnegative ordered-field element satisfying $2\theta^3=1$.
It proves an exact rational bracket and that all three stated ledger
comparisons hold for a natural constant $C$ exactly when $159380\le C$.
The two [checked statements](../notes/descent-ledger-threshold-formalization.md)
leave the acquired recurrence, real asymptotics, same-program endpoint
and expected bit complexity ordinary.

[SupportTranslationFibers](Wimmelbilder/SupportTranslationFibers.lean)
constructs the actual translation stabilizer of a subset of a group.
Its matching translations form a fiber equivalent to that subgroup;
the subgroup cardinality divides the support size and is at most half
the ambient cardinality for a nonempty proper support. The five
[checked statements](../notes/support-translation-fibers-formalization.md)
leave the residue-algebra interpretation, occupied prefix algorithm,
binary dimension, private-root law and expected work ordinary.

[RetunedShapeLedger](Wimmelbilder/RetunedShapeLedger.lean)
checks the changed three-comparison ledger for the private-shape
parameter $12004$. The child parameters satisfy $2\theta^3=1$ and
$3922\lambda^3=1$ with nonnegative $\theta,\lambda$. Its two
[checked statements](../notes/retuned-shape-ledger-formalization.md)
derive rational bounds and prove that the least natural comparison
constant is $116918$. All analytic range checks, source costs,
recursive calls and expected-work conclusions remain ordinary.

[BinaryTraceMask](Wimmelbilder/BinaryTraceMask.lean)
defines the actual integer Walsh coefficients on every binary cube.
It proves character orthogonality, inversion at zero, divisibility
of the total when all nonzero coefficients vanish, and existence of
a nonzero mask when that divisibility fails. The four
[checked statements](../notes/binary-trace-mask-formalization.md)
leave the algebra-trace interpretation, bounded gcd scan, Gram
full-span acquisition and expected work ordinary.

[SeparateCharacterLedger](Wimmelbilder/SeparateCharacterLedger.lean)
checks the supplied rational conductor threshold and the three
comparisons for the separately retuned ledger. Its
[scope note](../notes/separate-character-ledger-formalization.md)
records the exact natural cutoff $\kappa\ge4504$ and comparison
constant $C\ge44208$. The character estimates, acquisition costs,
complete recursion and expected-work conclusion remain ordinary.

[AcquisitionBudgetMinimax](Wimmelbilder/AcquisitionBudgetMinimax.lean)
proves the exact lower bound and attainment for the three-term
scalar budget from a supplied positive fixed point and a loss
monotone on positive arguments. Its
[scope note](../notes/acquisition-budget-minimax-formalization.md)
separates those two general statements from the logarithmic
fixed-point existence, asymptotics and source-cost interpretation.

[BalancedBandWords](Wimmelbilder/BalancedBandWords.lean)
constructs reflection of actual bounded integer words, identifies
equal-sum pairs with central-sum pairs, and derives their finite
Cauchy--Schwarz count. Its four
[checked statements](../notes/balanced-band-words-formalization.md)
leave prime populations, distinct-product counting, private-shape
probability and recursive work to the ordinary proofs.

[BroadBandLedger](Wimmelbilder/BroadBandLedger.lean)
derives the child-parameter cube brackets and checks both the
broad-shape and refined-density ledgers. The former has binding
raw-value threshold and least natural comparison 30378; the latter
has binding coordinate threshold and least natural comparison 15098.
Its five [checked statements](../notes/broad-band-ledger-formalization.md)
concern those supplied finite ledgers. The acquired source,
probability and complete expected-work proof remain ordinary.

[PaddedCoefficientFiber](Wimmelbilder/PaddedCoefficientFiber.lean)
constructs the actual bijection between accepted padded indices
and signed residue windows, the integer coefficient-tail states,
their exact evaluation identity, and uniqueness of the state/index
path. Its four [checked statements](../notes/padded-coefficient-fiber-formalization.md)
support the one-point conditioned source. Sampling probabilities,
constant acceptance, smooth-value generation and bit costs remain
ordinary proofs.

[TwoPointCoefficientKernel](Wimmelbilder/TwoPointCoefficientKernel.lean)
derives the literal quadratic coefficient convolution, preservation
of both finite homogeneous evaluations, the two forced terminal
coefficients, and uniqueness of the second-order integer path and
its padded indices. Its four
[checked statements](../notes/two-point-coefficient-kernel-formalization.md)
support the two-value conditioned source. The integral evaluation
lattice, randomized law, acceptance estimate and expected bit work
remain ordinary proofs.

[ParentRootGate](Wimmelbilder/ParentRootGate.lean)
derives a polynomial Taylor remainder, the parent root and derivative
congruence from two actual value congruences modulo the square of a
modulus, and the two-choice linear and square separation identities.
Its four [checked statements](../notes/parent-root-gate-formalization.md)
leave homogeneous-coordinate acquisition, target distributions,
acceptance, ideal certificates and bit costs to the ordinary proofs.

[PointPairArithmetic](Wimmelbilder/PointPairArithmetic.lean)
derives separation from the actual rational rectangles, determinant
parity and its parent divisor, the higher-valuation residue criterion,
and the finite bad-box count by an explicit quotient-coordinate
injection. Its four
[checked statements](../notes/point-pair-arithmetic-formalization.md)
leave smooth-number estimates, common-environment probabilities,
uniform sampling and runtime to the ordinary point-source proof.

[CommonValueBinaryForm](Wimmelbilder/CommonValueBinaryForm.lean)
derives the missing linear-coefficient divisibility from two actual
homogeneous values, constructs their transformed integral quotient
with its degree and endpoint coefficients, and gives a signed monic
polynomial and explicit inverse in the equal-value case. Its three
[checked statements](../notes/common-value-binary-form-formalization.md)
leave unimodular coordinate acquisition, the number-field
interpretation, group ranks, source laws and costs to the ordinary
proof. The unit conclusion at an actual ring root is formalized.

[BroadSquareCofactor](Wimmelbilder/BroadSquareCofactor.lean)
derives a point-primitivity certificate, the actual one-root and
two-root finite pair counts, and the full signed square correction
in a unit group. Its four
[checked statements](../notes/broad-square-cofactor-formalization.md)
support the square rational-cofactor source. Interval injections,
character estimates, prime counts, source probabilities, field
construction and expected bit work remain ordinary proofs.

[CubicUnitSpecialization](Wimmelbilder/CubicUnitSpecialization.lean)
derives the cubic homogeneous substitution, cancels the common value
over the integers, and specializes the acquired quotient through one
verified denominator inverse. It also expands the cubic discriminant
under the source perturbation. Its four
[checked statements](../notes/cubic-unit-specialization-formalization.md)
leave signature acquisition, common-ring maps, source laws and bit
costs to the ordinary proof.

[ThreeAnchorCubic](Wimmelbilder/ThreeAnchorCubic.lean) derives
the common coefficient divisibility from two actual cubic values,
normalizes those values to one, proves their local cubic congruences,
acquires the monic source identity and its specialization without
inverting the determinant, and computes the discriminant of three
linear factors. Its six
[checked statements](../notes/three-anchor-cubic-formalization.md)
leave point acquisition, integer normal forms, signature selection,
conditional laws and bit costs to the ordinary proofs.

[PrimeAnchorWitness](Wimmelbilder/PrimeAnchorWitness.lean) derives
the short multiple-coordinate exclusion, bounds determinant quotients,
recovers coordinates from actual Bezout and quotient data, and counts
the resulting finite witness records by an acquired injection.
Its four [checked statements](../notes/prime-anchor-witness-formalization.md)
leave prime populations, shortest-vector acquisition, source probability
and expected bit work to the ordinary proof.

[ConicCubicSource](Wimmelbilder/ConicCubicSource.lean) derives
the conic parametrization and its reconstruction, the cubic root
from the public coefficient equation, two explicit unit inverses,
and the derived third-unit relation. Its sixth statement derives
the Pell equation and square-certificate identity from the actual
coefficient equations. These six
[checked statements](../notes/conic-cubic-source-formalization.md)
leave source counts, private laws, minimal-polynomial arguments,
signatures, Pell-solution counts and expected work to the ordinary
proofs.

[ManyAnchorCubic](Wimmelbilder/ManyAnchorCubic.lean) derives one
normalized cubic coefficient and all value-one equations from
an indexed family of actual common values, inverse certificates
and one finite Bezout identity. Its
[checked statement](../notes/many-anchor-cubic-formalization.md)
supplies the extra divisibility step for four anchors; interpolation,
field norms, source laws, the three-unit reader and all bit costs
remain ordinary proofs.

[JointSquareFeedback](Wimmelbilder/JointSquareFeedback.lean)
checks the three literal square corrections with one common
translation and proves preservation of their pairwise differences.
The [scope note](../notes/joint-square-feedback-formalization.md)
separates these ring identities from the ordinary distribution and
probability arguments.

[OddAnnihilatorCertificate](Wimmelbilder/OddAnnihilatorCertificate.lean)
checks the prescribed curve point and the square identity for its
doubling formula. Its
[scope note](../notes/odd-annihilator-certificate-formalization.md)
keeps odd-annihilator acquisition and the probability law separate.

[OddOrderCharacterCount](Wimmelbilder/OddOrderCharacterCount.lean)
checks the literal torsion translation and the finite sign count
including the common-zero correction. Its
[scope note](../notes/odd-order-character-count-formalization.md)
separates these identities from the group, Hasse and probability
arguments.

[QuadraticSquareClassKernel](Wimmelbilder/QuadraticSquareClassKernel.lean)
formalizes quadratic norm descent and the complete second-pass
square-class criterion for every finite subset, using an explicit
quadratic basis. Together with
[GcdFreeSquareClasses](Wimmelbilder/GcdFreeSquareClasses.lean), which
identifies the full signed rational criterion with binary matrix
equations, and
[KernelParityLift](Wimmelbilder/KernelParityLift.lean), which retains
the exact even-exponent correction, it supplies the algebraic
equivalences for the two-rational-pass kernel calculation.
[QuadraticKernelComposition](Wimmelbilder/QuadraticKernelComposition.lean)
composes these with the original row exponents.
[The scope note](../notes/quadratic-squareclass-kernel-formalization.md)
separates these checked equivalences from the ordinary algorithm and
bit-cost proof.

[QuadraticSquareExtraction](Wimmelbilder/QuadraticSquareExtraction.lean)
proves the coordinate square test, its converse reconstruction and
specialization. [CycleConicSource](Wimmelbilder/CycleConicSource.lean)
constructs the parameter and indexed root-fiber equivalences, including
the exact product cardinality over a commutative ring.

[QuadraticSquareClassDeficit](Wimmelbilder/QuadraticSquareClassDeficit.lean)
proves the accompanying rank-nullity deduction with the valuation and
quadratic genus bounds retained as explicit arithmetic hypotheses.
Its pinned dimension dependencies can be compiled locally in a separate
overlay when they are absent from the supplied cache; no package
revision is changed.

[TwoPassKernelRank](Wimmelbilder/TwoPassKernelRank.lean) constructs the
actual kernel projection and proves its exact rank sum. Its pooled
version identifies the vertical kernel with the helper-column kernel,
so dependent helpers contribute their rank rather than their number.
[PooledQuadraticCertificates](Wimmelbilder/PooledQuadraticCertificates.lean)
proves the two integral descent identities, their local nonvanishing
alternative, the shared unit-group root formula, and its correction to
the original binary exponents. No common field for the blocks is a
premise. The [scope note](../notes/pooled-quadratic-formalization.md)
separates these proofs from the ordinary algorithm and source estimates.

[SquareClassPivotWeight](Wimmelbilder/SquareClassPivotWeight.lean)
proves the weighted finite projection bound from an actual injective
pivot projection. [SquareClassCountBound](Wimmelbilder/SquareClassCountBound.lean)
proves separable finite counting and a direct integer-pair majorant for
the count of square multiples. The
[counting proof](../notes/square-class-small-representatives.md)
uses these finite statements in an ordinary real-power and series
argument; those analytic estimates and their asymptotic source
interpretation are not asserted by these Lean modules.

[RelativeSignMass](Wimmelbilder/RelativeSignMass.lean) derives the
cardinality of an actual surjective binary linear fiber, bounds its
unnormalized rational mass, proves the one-half success criterion
under a point-mass cap, and sums the joint failure masses of disclosure
labels. It assumes neither uniformity after each disclosure nor a
fiber cardinality conclusion. The [scope note](../notes/relative-sign-mass-formalization.md)
keeps the source-law and factor-extraction interpretation separate.

[DegreeScaledLedger](Wimmelbilder/DegreeScaledLedger.lean) proves the
exact change of variable for the three scaled recurrence comparisons,
their binding coordinate threshold, the one-tenth threshold bracket
and integer cutoff, and the rational parameter margins. The
[scope note](../notes/degree-scaled-ledger-formalization.md) distinguishes
these six finite theorems from the analytic acquisition and complete
expected-work proof.

[PlantedLinearSource](Wimmelbilder/PlantedLinearSource.lean) defines an
actual uniform coefficient-hyperplane source over a finite commutative
ring and derives its exact pushforward mass and row likelihood ratio.
[RelativeSignLikelihood](Wimmelbilder/RelativeSignLikelihood.lean)
replaces a label-cardinality bound by normalized baseline weights,
giving failure mass at most $K2^{-u}$ under a joint likelihood cap.
[PlantedSubsetFiber](Wimmelbilder/PlantedSubsetFiber.lean) derives
uniform single and paired subset-sum fibers from actual incidence-map
surjectivity. The [scope note](../notes/planted-linear-source-formalization.md)
separates these 23 finite theorems from the ordinary moment and CRT
argument, and from the unacquired compressed quotient-rank operation.

[RepresentationReuse](Wimmelbilder/RepresentationReuse.lean) derives
the size-biased pushforward from actual finite fibers, the exact
reciprocal-cost cancellation, a half-mass set of large fibers, and
the remaining uniform-proposal mass after distinct outputs are removed.
Its [scope note](../notes/representation-reuse-formalization.md)
separates these four finite statements from the acquired prime-column
sources and their expected-work analysis.

[PlantedPointParameters](Wimmelbilder/PlantedPointParameters.lean) checks
the endpoint's rational margins, its actual single-cutoff formula,
the square-root bound on the integer coordinate quotient, and the
scalar halving identity. The
[scope note](../notes/planted-point-parameters-formalization.md)
distinguishes these four finite statements from the ordinary uniform
one-point acquisition proof. Iterating the scalar identity is not a
proof that the record generator can replace a complete factorer.

[SharedDeterminantSource](Wimmelbilder/SharedDeterminantSource.lean)
derives the simultaneous determinant-multiple interpolation values,
their preservation under the explicit common kernel, the modular-root
correction and the prime-batch root pullback.
[SharedDeterminantProduct](Wimmelbilder/SharedDeterminantProduct.lean)
counts every unordered determinant twice and retains the literal
square calibration factors.
[SquarePatternCount](Wimmelbilder/SquarePatternCount.lean) derives
the finite sign-pattern count from an actual product expansion,
with character-sum bounds as explicit hypotheses.
The [scope note](../notes/shared-determinant-formalization.md)
separates these 24 finite statements from the ordinary finite-field
source, field-square decision, retained-root law and work estimates.

[DeterminantRealSign](Wimmelbilder/DeterminantRealSign.lean) proves the
explicit floor shift, interpolation-value preservation, residue bounds
and resulting positivity at every real root of the corrected form.
Its [scope note](../notes/determinant-real-sign-formalization.md)
separates these six finite claims from the sorted-node geometry,
coefficient and complexity arguments, and global-square frequency.

[DeterminantIdealCorrection](Wimmelbilder/DeterminantIdealCorrection.lean)
constructs the actual coefficient-residue correction and explicit
Bezout certificate, proves the ideal-square equality in a commutative
ring, and extends the real-sign correction to higher degree.
Its [scope note](../notes/determinant-ideal-formalization.md) records
the six finite claims and the ordinary acquisition steps.

[SplitSphereSource](Wimmelbilder/SplitSphereSource.lean) proves ten
finite statements for the balanced prime-coordinate source: weighted
stereographic algebra and both inverse certificates, root-square and
label compatibility, the zero-carry criterion, and finite additive energy.
Its [scope note](../notes/balanced-prime-coordinate-formalization.md)
separates these statements from prime supply, deletion counts, CRT root
fibers, the public transcript law and the ordinary expected-work proof.
The acquired correlation costs $n^{O(h)}$; a useful squareclass relation
or maximal isotropic plane is not supplied by those statements.

[DeterminantLocalSquare](Wimmelbilder/DeterminantLocalSquare.lean)
proves the negative coefficient prescription and its ideal equality,
the square-times-one-plus-eight factorization, and the finite
equal-depth valuation contradiction.
Its [scope note](../notes/determinant-local-square-formalization.md)
separates these five statements from the ordinary local-field,
class-field and complete-source arguments.

[QuadraticNormKernel](Wimmelbilder/QuadraticNormKernel.lean) constructs
the norm from an actual quadratic basis, proves its multiplicativity
and nonvanishing, and proves exact norm-kernel descent. Its ten
statements provide the relative first pass used at each tower level.
[QuadraticTowerBudget](Wimmelbilder/QuadraticTowerBudget.lean) proves
ten finite list-envelope, call-tree and height-envelope statements.
The list envelope bounds the actual second-pass width; it is not a
typed implementation of the recursive field algorithm. The
[scope note](../notes/quadratic-tower-kernel-formalization.md) separates
these twenty statements from the ordinary complete-kernel induction,
number-field height and coordinate bounds, and bit-cost proof. The
acquired-input algorithm has cost polynomial in its explicit data
times a factor with exponent proportional to tower depth; it supplies
no useful-kernel frequency or new complete factoring bound.

[BalancedBlockSource](Wimmelbilder/BalancedBlockSource.lean) proves
five finite statements for two balanced blocks: both presentations
of the actual defining form, its root prescriptions, both square-ideal
equalities, the affine correction and simultaneous pointwise positivity.
The [scope note](../notes/balanced-block-formalization.md) separates
these from the ordinary polynomial field-or-factor source, auxiliary
irreducibility count and local-field arguments. The three element-square
tests are polynomial; the frequency of a useful relation is not supplied.

[NormSimpleRoot](Wimmelbilder/NormSimpleRoot.lean) proves four finite
statements used in the norm-based bootstrap audit. The differentiated
norm identity supplies an actual denominator inverse and modular root;
the integral-domain theorem preserves one global sign under a common
ring map. The [scope note](../notes/norm-simple-root-formalization.md)
separates these algebraic claims from the ordinary canonical-menu,
coefficient-height, private-law and recurrence arguments. No useful
source rate or complete factoring recurrence is supplied.

[OddNormSquareDescent](Wimmelbilder/OddNormSquareDescent.lean)
proves six actual norm and scalar-square descent statements. An odd-degree
extension creates no new scalar square classes, with the explicit root
$`N(\beta)/\gamma^r`$ in degree $`2r+1`$. A square-norm quadratic
adjunction over such an extension also preserves original-base scalar
square classes, including zero. The norm is Mathlib's multiplication
determinant, not an assumed oracle.
[AdaptiveCharacterKernel](Wimmelbilder/AdaptiveCharacterKernel.lean)
proves seven statements for actual linear-character cuts: truth
preservation, strict witness cuts, dimension charges, finite termination
in the original label dimension, and a stopping span certificate.
The [scope note](../notes/number-field-kernel-formalization.md) separates
these thirteen statements from the ordinary complete number-field
kernel algorithm, explicit closure and fixed-field construction, height
control, analytic prime supply and expected bit-cost theorem. Supplied
atoms of sufficiently slowly growing degree can be read within the
slowly growing target budget; a useful source relation is still needed.

[FlexiblePointParameters](Wimmelbilder/FlexiblePointParameters.lean)
proves three finite bounds for the degree-flexible point source:
the actual adaptive minimum cutoff has its two dyadic upper bounds;
integer exponent bounds imply its lower sampling guard; and the
literal degree-dependent floor gives the operand cap
$`8\lfloor n/d\rfloor`$. The
[scope note](../notes/flexible-point-formalization.md) separates these
integer statements from the ordinary source law, analytic supply,
expected work and shared-field composition question.

[ConicClusterSource](Wimmelbilder/ConicClusterSource.lean) proves fifteen
commutative-ring statements for the short prime cluster: the actual
forward conic, unique line parameter, square-only unit gates, shifted
roots and a complete inverse chart with explicit denominator inverses.
[ClusteredSquareIdeal](Wimmelbilder/ClusteredSquareIdeal.lean) proves
five structured-form and ideal statements, including the actual
equality $`(x,C)^2=(x)`$ and its pair-product consequence. The
[scope note](../notes/clustered-source-formalization.md) separates these
twenty statements from the ordinary prime count, private-root law,
degree-seven field acquisition, local arguments and bit-cost proof.
The source retains two independent original seed incidences; a positive
useful-kernel frequency is still needed for a complete factoring bound.

[CubicConicUnitParity](Wimmelbilder/CubicConicUnitParity.lean)
checks five finite statements for a conic-generated cubic: its literal
unit inverse, the equation for the actual squared-coordinate element,
both symmetric identities for three squared roots, the integer
trace-parity implication, and the discriminant sign identity.
The [working source audit](../notes/conic-unit-source-parity.md)
supplies the ordinary source law, number-field interpretation and
resulting zero one-row square kernel. This concerns the stated family;
it does not exclude other modular readouts or factor exits.

[ClusteredCubicSource](Wimmelbilder/ClusteredCubicSource.lean) proves
six finite source statements: the cubic collision identity and fiber
balances, the actual reciprocal monic model and its derivatives, an
explicit derivative inverse and denominator clearing.
[CubicHalvingCore](Wimmelbilder/CubicHalvingCore.lean) proves four
integer statements, deriving the cube decomposition from the actual
gcd of the halving slope and the coefficient. The
[scope note](../notes/clustered-cubic-formalization.md) separates these
ten claims from the ordinary polynomial cubic source and its actual
admission estimate. A cheap field construction supplies no favorable
kernel rate: the specified prime-calibrated law has the proved small
admission bound recorded in that audit.

[OddTensorSquareKernel](Wimmelbilder/OddTensorSquareKernel.lean)
proves four statements over an arbitrary base field: the actual
partial determinant norm of a pure tensor, explicit square-root
reconstruction, the complete two-field square criterion for odd
degrees, and its square-norm specialization. The tensor algebra
need not be a field. The
[scope note](../notes/odd-field-norm-pooling-formalization.md)
separates these algebraic proofs from the ordinary many-field kernel
algorithm, certificate sizes and modular evaluation. Square-norm
lists in separate fields acquire no new cross-field relations in
the full tensor algebra; a common selected component is different.

[RealCenterValueBound](Wimmelbilder/RealCenterValueBound.lean) checks
finite center avoidance, the resulting factored-value lower bound,
and its homogeneous form with an actual nonzero integer leading
coefficient. [PrimeTargetCubic](Wimmelbilder/PrimeTargetCubic.lean)
checks the literal cubic transformation, three common values,
modular root equivalence, unit identities and integer trace
divisibility. The [joint scope](../notes/prime-target-geometry-formalization.md)
separates these eight proofs from real factorization, the acquired
CRT source, signature, probability and bit work. The source preserves
one complete private root fiber; its two units have zero useful
kernel incidence on that one fiber.

[AngularClusterSampling](Wimmelbilder/AngularClusterSampling.lean)
proves thirteen finite statements for the capped angular sampler:
actual occupancy and point-fiber sums, low-density and small-cell mass
bounds, quarter good-cell mass, and remaining distinct-point density.
The [scope note](../notes/angular-cluster-formalization.md) separates
these from the ordinary exact polygon draws, capped random process,
successful-batch law, determinant bounds and bit costs. The sampler
acquires many points in one narrow cell under a supplied density
promise. Compatible field values and new independent saved-root
incidences remain separate source requirements.

[DeterministicParentPoints](Wimmelbilder/DeterministicParentPoints.lean)
checks five statements constructing primitive points with exact rational
parent values, two-candidate parity selection and small nonzero
determinants. [CalibratedCenterBound](Wimmelbilder/CalibratedCenterBound.lean)
checks four weighted geometric statements, including the actual
integer-multiple leading coefficient and both target-power bounds.
The [joint scope](../notes/deterministic-parent-formalization.md)
separates these nine proofs from source costs, private product-root
incidence, the number-field interpretation and the ordinary
primitive-form argument for global units.

[PrincipalAnchorUnit](Wimmelbilder/PrincipalAnchorUnit.lean) checks five
public statements deriving an integer quotient from an actual homogeneous
square target, constructing its integral unit candidate, and proving a
norm-one unit from the two explicit norm values. Its private helper proves
the homogeneous coefficient expansion.
[UniversalCubicUnitSource](Wimmelbilder/UniversalCubicUnitSource.lean)
checks six statements for the direct cubic: monicity and constant term,
the explicit unit inverse, the actual root and derivative calibration,
the polynomial reduction modulo two, absence of roots in that field,
and negativity of the displayed discriminant expression. The
[ordinary proof and formal scope](../notes/principal-anchor-unit-compiler.md)
give irreducibility, signature, the actual polynomial-cost source,
the retained private-root law and conditional readout. These two modules
do not assert a useful square-event rate or a complete factoring bound.

[KnownSquareParentPoints](Wimmelbilder/KnownSquareParentPoints.lean)
checks five finite statements for parent values multiplied by known
squares. Three parity-preserving candidates acquire the actual primitive
point; checked coprimality of the parent and auxiliary bases gives
pairwise coprime whole targets and determinants coprime to both targets.
The module also checks the size bounds and the modulo-eight identity.
The [scope note](../notes/known-square-parent-formalization.md) separates
these from prime supply, expected bit work, preservation of original
private fibers and the common-lattice normalization argument. Compatible
field values and useful relations are not conclusions of this module.

[CanonicalCubicSquareCount](Wimmelbilder/CanonicalCubicSquareCount.lean)
checks five statements for the actual canonical single-unit source:
integer trace bounds, its calibrated sextic equation, monicity and degree
six, at most six roots in a finite field, and at most 36 pairs of local
roots. The [admission audit](../notes/universal-cubic-square-admission.md)
uses these with ordinary minimal-polynomial, CRT and integer-lift arguments
to bound its square probability by $7560/\sqrt N$. Its exact raw epoch
probability includes the specified procedure's initial gcd exits. Neither
this module nor the audit gives a lower bound for factoring in general.

[CommonFieldEndpointSource](Wimmelbilder/CommonFieldEndpointSource.lean)
checks five statements for the actual endpoint polynomial: its prescribed
values, calibrated derivative, separation of the two endpoint derivatives,
degree and leading coefficient, and coefficient conditions for its
reciprocal to be Eisenstein at two. The
[scope note](../notes/common-field-endpoint-formalization.md) separates
these finite proofs from Chinese remaindering, signature, the norm-one
identification, legal specialization, private-root fibers and bit work.
The two field-algebra modules below now formalize actual irreducibility
and global-unit integrality.
The ordinary construction acquires a common field for any list of unit
images, or returns a factor. It supplies as many units as the ambient
unit rank; no useful-kernel probability is asserted.

[EndpointDyadicSquareclasses](Wimmelbilder/EndpointDyadicSquareclasses.lean)
checks four finite statements for the endpoint units: the actual
odd-weight product identity, the square-removal identity, the
modulo-four weight comparison, and termination of the exponent
recurrence at an even exponent below the field degree. The
[scope note](../notes/endpoint-dyadic-formalization.md) separates these
from the ordinary local-field and Hensel arguments. Together they give
an exact local squareclass row and a public CRT variation removing it.
No class-group rank bound or useful global-square rate is assumed.

[EndpointIrreducibility](Wimmelbilder/EndpointIrreducibility.lean)
proves two actual irreducibility statements for the endpoint polynomial,
over the integers and the rationals, from its coefficient congruence.
[EndpointUnitIntegrality](Wimmelbilder/EndpointUnitIntegrality.lean)
proves three statements deriving monic annihilators, integrality of the
actual endpoint ratio and its inverse, and a unit in the actual integral
closure. Neither desired conclusion is a supplied premise. The
[field-algebra scope](../notes/endpoint-field-algebra-formalization.md)
gives the hypotheses and the isolated official dependency build.
Signature, norm-one interpretation, probabilities and costs remain
ordinary proofs. The full cached check uses `endpoint-irred-overlay`
before the other Mathlib overlays; standard Lake builds resolve its
same pinned dependencies normally.

[EndpointPositiveIrreducibility](Wimmelbilder/EndpointPositiveIrreducibility.lean)
proves actual endpoint positivity, a general positive unit-value
irreducibility criterion, and integer/rational irreducibility for
every coefficient of the selected sign. It uses IVT and root counting;
no coefficient congruence is needed.
[EndpointSquareCoefficient](Wimmelbilder/EndpointSquareCoefficient.lean)
checks the acquired anchor square root, its actual product identities,
the monic-model equation and square-coefficient calibration.
[EndpointSquareTransport](Wimmelbilder/EndpointSquareTransport.lean)
derives the actual retry quadratic, proves it nonzero of degree at most
two, and bounds its local roots and CRT root pairs. These twelve public
claims support the [square-coefficient source](../notes/endpoint-square-coefficient-source.md);
its [formal scope](../notes/endpoint-square-coefficient-formalization.md)
keeps sampling, the mean-two-epoch law, Hensel, source costs and private
fibers distinct from the checked statements. No favorable global-square
rate follows merely from choosing a square coefficient.

[EndpointSquareCalibration](Wimmelbilder/EndpointSquareCalibration.lean)
proves both directions of the actual rational calibration, the public
square root and gate factorization, and the favorable global square
from its defining equation. Its ring statements use explicit inverse
witnesses and do not require the parameter to be square.
[EndpointCalibrationFibers](Wimmelbilder/EndpointCalibrationFibers.lean)
proves that the literal quartic has degree four, bounds its actual
fibers by four and relates the good-parameter set to its actual image.
These eight conclusions support the
[rational square-unit family](../notes/endpoint-rational-square-calibration.md).
Its [formal scope](../notes/endpoint-rational-calibration-formalization.md)
keeps the deleted-parameter count, CRT density, conditional-root law
and complete expected work separate. Forward calibration does not
acquire an inverse for a supplied residue.

[JointParameterLedger](Wimmelbilder/JointParameterLedger.lean) proves six
exact arithmetic statements for the joint degree, coefficient-spread,
smoothness and cutoff parameters. The direct-work term now dominates
both derived recursive thresholds, and the three strict comparisons
hold exactly above $`72935/852`$. The
[complete cost proof](../notes/joint-parameter-complete-descent.md)
retains the original acquisition, character and reconstruction work;
its [formal scope](../notes/joint-parameter-ledger-formalization.md)
keeps the analytic estimates and expected-work recurrence separate
from these finite checked statements. The growth exponent remains
one third.

[FactoredClassSource](Wimmelbilder/FactoredClassSource.lean) proves six
finite arithmetic statements for the two-discriminant class source:
the literal shell sum, its size and weight bounds, a valid thinning
coin, the exact proposal-mass cancellation and the integer coefficient
bound from the public guard. The
[complete source proof](../notes/two-discriminant-class-source.md)
uses directly generated factorizations and an effective two-character
class-number bound to pay for private preparation in polynomial mean
work. Its [formal scope](../notes/two-discriminant-class-source-formalization.md)
keeps the analytic, ideal-root, conditional-law and runtime proofs
separate. It supplies no class-halving algorithm.

[ConductorEulerBound](Wimmelbilder/ConductorEulerBound.lean) proves the
finite product inequality and the positive Euler-factor lower bound
used for an unknown conductor.
[PrimeDivisorCutoff](Wimmelbilder/PrimeDivisorCutoff.lean) bounds the
cardinality of an actual finite product set and then the actual set of
distinct prime divisors. Its cutoff is computed from bit length alone.
These four conclusions support the
[arbitrary-order class source](../notes/all-order-class-source.md).
The [formal scope](../notes/all-order-class-source-formalization.md)
keeps the class-number, local-root, sampling and expected-work proofs
separate. The source pays for arbitrary composite inputs and short
public coefficients; it does not acquire a class half.

[ConicPrimitiveReadout](Wimmelbilder/ConicPrimitiveReadout.lean) proves
the actual denominator-gcd alternatives for a primitive integral conic
point, without assuming squarefreeness of the modulus. Its second
theorem gives the residue root from a denominator inverse.
The [readout proof](../notes/smaller-input-transfer-audit.md#2-class-halving-the-short-coefficient-is-not-the-missing-certificate)
and [formal scope](../notes/conic-primitive-readout-formalization.md)
separate this polynomial written-input operation from acquiring the
point or a new class half.

[RandomShearForm](Wimmelbilder/RandomShearForm.lean) proves six
statements about the actual public change of variables: substitution,
discriminant preservation, inverse coefficient formulas, simultaneous
zero equivalence, positive coefficients and the integer height bound.
The [source proof](../notes/random-shear-coefficient-source.md)
uses this change to bound the mean number of distinct coefficient
primes uniformly and to price every rejected coefficient factorization.
Its [formal scope](../notes/random-shear-formalization.md) separates
those ordinary estimates and a conditional complete-cost calculation
from the six checked algebraic statements. The required public
class-root reader remains unacquired.

[QuadraticFormNormRelations](Wimmelbilder/QuadraticFormNormRelations.lean)
proves four statements for a binary form with an arbitrary integer
middle coefficient: the embedding norm, multiplication with its
anchor correction, the norm of an actual recursive product, and an
explicit nonzero integer conic point from an odd square-product
relation. The [supplied-list algorithm and scope](../notes/quadratic-form-odd-norm-relations.md)
combine this decoder with the existing gcd-free squareclass kernel.
No integer factor records are needed for that algorithm. Gcd
normalization, runtime and the acquisition of useful point values
remain ordinary statements; no source success rate is asserted.

[ForcedSquareLattice](Wimmelbilder/ForcedSquareLattice.lean) proves
five statements for the actual square-divisor construction: composite
discriminant-root lifting, acquisition of a form root by a gcd inverse,
the quotient form's pullback and discriminant, primitive-coordinate
preservation under a determinant-one substitution, and the shear
identity for different representatives of the same residue root.
The [working proof and scope](../notes/forced-square-lattice-source.md)
derive short reduced values with an explicit square correction.
Ideal interpretation, reduction, bit costs and useful-relation
frequency are outside these five finite identities.

[ClassRootTransport](Wimmelbilder/ClassRootTransport.lean) proves two
literal residue-ring identities: transporting an acquired unit root of
a form's leading coefficient to a represented value when the
discriminant vanishes, and acquiring the transported root's inverse
from an inverse of that value.
[FixedSplitPrimeTwists](Wimmelbilder/FixedSplitPrimeTwists.lean) proves
the actual two-multiplier menu from coprimality with six, the
discriminant of the norm-three form, and the mod-four obstruction to a
primitive norm-three point. The
[working source proof and scope](../notes/fixed-split-prime-class-source.md)
acquire a fixed split correction ideal with a certified nonsquare
class while preserving the class sampler's bounds. Class-group
interpretation, sampling costs and retained-root laws are ordinary
proofs outside these five finite claims; no useful-relation frequency
is proved.

[MixedNormIdealHalf](Wimmelbilder/MixedNormIdealHalf.lean) proves
three statements: the actual square-root ideal identity from quadratic
and Bézout data, its conjugate-product inverse certificate, and the
integer-exponent correction giving a half of the original class.
The [mixed-power decoder](../notes/mixed-class-norm-relations.md)
uses all mixed rows, including odd helper exponents, and the gcd-free
rational kernel. HNF acquisition, automatic helper parity, bit costs and
the retained source law are ordinary proofs; useful-relation frequency
remains unproved.

[ExhaustiveCharacterKernel](Wimmelbilder/ExhaustiveCharacterKernel.lean)
proves two finite statements: the actual character-intersection loop
equals the kernel of its coordinate map, and exhaustive separation is
equivalent to exact recovery of the true subspace. The
[polynomial supplied-field algorithm](../notes/polynomial-number-field-square-kernel.md)
uses the explicit numerical cutoff $`X=(64\Lambda)^{64}`$ from the
universal zero-free theorem. Its
[analytic appendix](../notes/smoothed-prime-ideal-estimate.md) derives
the error constant 20, uniformly in the field degree. Arithmetic and
bit costs remain ordinary; the
[scope](../notes/polynomial-kernel-formalization.md) distinguishes
verification of the external theorem from local finite verification.
No useful source-relation probability follows from this computation.

[FullTwoSylowAnnihilator](Wimmelbilder/FullTwoSylowAnnihilator.lean)
proves thirteen finite ring and indicator identities for the
[full two-Sylow elliptic source](../notes/full-two-sylow-annihilator-capture.md).
The actual source fibers, elliptic-group interpretation, Hasse-order
surjectivity and stopping cost are ordinary proofs; the
[verification scope](../notes/full-two-sylow-annihilator-formalization.md)
records the fresh pinned checks and finite-control limits. No smooth-order
density or smaller complete factoring exponent follows from the module.

[EllipticProbeCache](Wimmelbilder/EllipticProbeCache.lean)
proves three actual abelian-group identities for extending both cached
point multiples with one short scalar multiplication and translating the
half-scalar by a point killed by two. The
[streamed-probe proof](../notes/full-two-sylow-probe-cache.md) charges the
public updates and states the remaining residual-order progress question.

[IncrementalFieldRecords](Wimmelbilder/IncrementalFieldRecords.lean)
proves four actual polynomial statements: the correcting seed's values,
the next value and retained records, characteristic-two and axis
preservation, and monicity with exact degree. The
[incremental compiler](../notes/incremental-field-records.md) acquires
its integer data and charges the complete factorer calls.

[IncrementalSquareIdeal](Wimmelbilder/IncrementalSquareIdeal.lean)
derives the two-generator ideal-square identity from literal Taylor
and Bezout equations. The [square-record source](../notes/incremental-square-ideal-records.md)
acquires those equations and the explicit fractional inverse in the
written order; no maximal-order computation is used.

[HomogeneousCarry](Wimmelbilder/HomogeneousCarry.lean) proves that
the selected integer residue acquires an exact carry and that the
recursive coefficient list has its prescribed homogeneous value.
The [low-height construction](../notes/incremental-low-height-records.md)
uses these carries to retain old records and the exact prescribed anchor.
Its ordinary CRT and height refinement bounds every later box norm by
$`\lfloor n/512\rfloor`$ bits.

[ShortResidueDerivative](Wimmelbilder/ShortResidueDerivative.lean)
proves the explicit root of a unit-slope affine equation, derives two
actual admissible integers for the bounded list of modular conditions,
and proves the unit-separation test for the two remaining values.
The [separated source refinement](../notes/short-residue-record-refinement.md)
acquires $`\lfloor d_0/100\rfloor`$ records: old-stage factorer operands
have square-root size, target-root factorizations use at most
$`n/16384`$ bits, and later box norms use at most $`n/512`$ bits.
The classical sieve, geometric source count, heights and complete
component costs are ordinary mathematics, not claims of this module.

[CarrySupportRemoval](Wimmelbilder/CarrySupportRemoval.lean)
derives the actual generator equality for a carry probe and substitutes
the acquired ideal-square identity. The
[support-removal algorithm](../notes/carry-ideal-support-removal.md)
uses it to acquire a coprime ideal representative, exact residual norm
and transported root. Its $`n/512`$ probe bound retains the fixed
polylogarithmic-width hypothesis. Fractional-ideal arithmetic and costs
remain ordinary. No useful-relation frequency, general norm decrease,
or lower complete factoring exponent is asserted by these five claims.

[ShortHermiteRecords](Wimmelbilder/ShortHermiteRecords.lean) proves two
literal polynomial corrections: a linear factor preserves its root value
and gives the exact derivative increment, while a squared linear factor
preserves both value and derivative. The
[short-derivative construction](../notes/short-jet-complex-record-source.md)
acquires the integer data and constructs a totally complex record field.
Its ordinary height proof preserves both box and carry probe norms below
$`n/512`$ with polynomial preparation for $`m=O(\log n)`$.
Positivity, local ramification, source laws and costs are ordinary proofs;
these two claims do not assert a useful relation or a complete factorer.

[SmoothedZetaWeight](Wimmelbilder/SmoothedZetaWeight.lean) proves the
actual complex weight comparison on the closed critical strip, its
finite indexed sum, and the explicit three-term cutoff inequality.
These three claims do not assert the infinite zero sum, contour shift,
prime-ideal estimate or external nonvanishing theorem.

[DividedDifferenceSeed](Wimmelbilder/DividedDifferenceSeed.lean) derives
an actual divided difference's value at the selected root by polynomial
differentiation, and constructs the inverse and original root from a
square root of the inverse seed. The
[original-seed source](../notes/original-seed-square-anchor-source.md)
has polynomial expected preparation and square-root-size recursive
probe operands. Its counting, CRT acquisition, heights, ideal and
private-fiber arguments are ordinary; the two finite claims and their
checks have a separate [scope](../notes/original-seed-square-anchor-formalization.md).
Neither claim asserts a useful original-row hit or recursive stopping.

[FiniteIdealProbe](Wimmelbilder/FiniteIdealProbe.lean) proves evaluated
annihilation by polynomial factors along an ideal filtration, and
preservation of a generated ideal under actual polynomial remainder.
The [finite-quotient probe](../notes/finite-quotient-ideal-probes.md)
uses these steps to acquire a short first-layer element for an invertible
HNF ideal in the written monogenic order, given its norm factorization.
The finite-module generator, sampling costs and norm invoice are ordinary
proofs. The accompanying
[certified block reduction](../notes/certified-block-ideal-reduction.md)
minimizes norm over an acquired same-order cone and preserves the full
cochain; it does not assume an overorder factorization supplies that cone.
Neither the two finite claims nor these bounded procedures prove a
useful relation or a complete stopping bound.

[QuadraticAlgebraStateCompression](Wimmelbilder/QuadraticAlgebraStateCompression.lean)
proves two scalar coefficient identities from an actual norm-one equation
over a commutative ring. The ordinary
[quadratic-algebra compression](../notes/quadratic-algebra-state-compression.md)
constructs the cubic source, computes its relative unit generator, and
uses an integral trace to compress the retained state. It acquires the
new order and square ideal in the same field and preserves the private
root through a legally evaluated public multiplier. Unit recovery,
order reconstruction, height bounds and costs are ordinary proofs;
the two finite identities do not prove an overall probe or failure bound,
a decreasing iteration, or a complete factoring algorithm.

The new target and its canonical import passed Lean 4.35.0 with all
nine dependency pins; both identities report only `propext`. The 398-module
umbrella then passed from a snapshot containing exactly the registered
sources, reusing the checked targets and dependencies. Its receipt is
`/private/tmp/wimmelbilder-quadratic-compression-398-umbrella.log`, SHA-256
`2d3722ca1bd11c40baceb766d408fe461a6225423b1c7255bb37a53faa42f071`.
This was an umbrella check, without an external-project import or a
rebuild of earlier proofs.

The library now has 399 theorem-bearing modules
plus its umbrella.

## Optional numerical observations


[observations/LargeStreamChecks.lean](observations/LargeStreamChecks.lean) retains two endpoint fixtures from the R114 2048- and 4096-bit experiments. It checks them by executing `fastResidueStream`. It is a separate executable, is not imported by `Wimmelbilder`, and contains no theorem certifying the literal expected endpoints.

To build and run it explicitly:

```sh
lake exe largeStreamChecks
```

The packaging check elaborated this executable but did not run it or build a native binary. With the cache checker, `--check-observation` likewise only elaborates it; there is no `#eval` in the packaged file. The generic stream identity remains a proof, while endpoint comparisons and timings remain numerical observations.

[observations/QuadraticFamilyInputs.lean](observations/QuadraticFamilyInputs.lean)
is a different optional artifact: kernel-checked finite primality and
product identities for the declared quadratic family. It uses `decide`,
not native evaluation, and is not imported by the main library or counted
among its proof modules. Add `--check-quadratic-family-inputs` to the cache
checker command to verify it. The separate
[fixture builder](../code/build_quadratic_family_inputs.py) records exact
trial-divisor certificates and the first/next/largest-prime recipe.
These finite input certificates do not certify the Python inference runs.

## Remaining mathematical work

The binomial route now has a checked affine sequence at the public
singular stride. Its two-state recurrence still needs initialization
or direct scalar readout with polynomial expected work. The factorial
readout accepts an acquired residue; it does not assume that the
classical block computation is polynomial in the input bit length.

The current counting target is a stronger residual evaluator or joint contraction with polynomial expected total work for each fixed input along the prefixes actually visited. This permits rare expensive seeds; acquisition, failed attempts, shared-state updates and verification must all be charged. The present additive score is exponentially large for every origin on the initial nested first-quarter factor masks, so an improved origin sampler cannot make that score polynomial there.

The order-source route separately needs a public construction that obtains enough residual prime support with a proved useful probability or weighted drift. Saturation and annihilator theorems make the consequence of coverage exact; they do not supply that source.

For controlled feedback, a general short-reachability theorem remains unproved. The formal probability bound applies once reachability has been established, and finite model observations do not establish that premise for arbitrary inputs.

Early halving exits, their factoring-success laws, adaptive stopping-time bounds, and total bit-complexity bounds discussed in the notes have not been formalized in this library. Nor does the library prove general AKS-to-factorization implications, general semiprime recognition, or a polynomial-cost coefficient/sign-mask evaluator. These are separate proof obligations, not hidden assumptions discharged by the current modules.
