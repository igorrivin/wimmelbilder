# Selected Historical Lean Formalization (`Wimmelbilder`)

This directory packages a dependency-closed selection of 55 theorem-bearing modules from snapshot `a4af522`, whose reference manuscript ended at Section 237. Five thematic import files and the umbrella organize that selection. This is not the full current library: see the [current formalization](../../formalization/README.md), [reference manuscript](../../manuscript/conditional-annihilators-and-feedback.md), and [critical path](../../notes/polynomial-critical-step.md).

None of these modules asserts an unconditional polynomial-time factoring algorithm. The theorem-bearing sources set `autoImplicit false`, contain no `sorry`, `admit`, custom `axiom`, `unsafe`, or `native_decide`, and include explicit `#print axioms` checks using only subsets of `propext`, `Classical.choice`, and `Quot.sound`. Import-only aggregators contain no proofs. The statements below specify the finite checked scope; analytic acquisition, algorithm runtime, and the behavior of the separate Python examples require their own arguments.

## Building

From `clean/` (with Lean `4.35.0` via `elan`):

```sh
lake exe cache get
lake build Wimmelbilder
```

Or against an existing compiled Mathlib cache at commit `56a005855ea17e0b0958f73ec801ae140b0a1679`:

```sh
python3 formalization/check_cached.py --lean lean --packages .lake/packages
```

---

## Thematic Sub-Libraries

### 1. `Wimmelbilder.Collars` — Hyperbola Collars, Lattice Readout & Cover Obstructions (8 modules)

| Module | Main Kernel-Checked Results |
|---|---|
| [EndpointTangentCollars.lean](Wimmelbilder/Collars/EndpointTangentCollars.lean) | Nested endpoint-tangent and secant inequalities around $PQ = N$, child-collar inclusion, target retention, and defect bound $\lvert PQ - N\rvert \le N(b-a)^2/(4ab)$. |
| [CollarLineReadout.lean](Wimmelbilder/Collars/CollarLineReadout.lean) | Line–hyperbola quadratic reduction $AP^2 - CP + BN = 0$, square discriminant identity, and exact collar triangle area $N(b-a)^3 / (2ab(a+b))$. |
| [CollarGramVolume.lean](Wimmelbilder/Collars/CollarGramVolume.lean) | Six-moment $3\times 3$ Gram determinant $6\Gamma(S) = \sum \Delta^2 \ge 0$ and vanishing iff all points in $S$ are collinear. |
| [FixedSlabGram.lean](Wimmelbilder/Collars/FixedSlabGram.lean) | Shared-index aggregation and signed fiber identities for range sums $\sum_{l \le j < r} \Gamma(S_j)$ across equal-width slabs. |
| [ProductWindowCandidates.lean](Wimmelbilder/Collars/ProductWindowCandidates.lean) | Injective encoding $(P, Q) \mapsto (PQ, P)$ bounding candidate counts in $\lvert PQ - N\rvert \le H$ by $\sum_{\lvert d\rvert \le H} \tau(N + d)$. |
| [IndexedCollarSlack.lean](Wimmelbilder/Collars/IndexedCollarSlack.lean) | Exact integer-slack reformulation $0 \le 4(E - F) \le A^2 Q$ of the indexed midpoint-tangent collar family. |
| [GridPolynomialCover.lean](Wimmelbilder/Collars/GridPolynomialCover.lean) | **Obstruction:** Any cover of a Cartesian grid $X \times Y \subseteq F^2$ by zero sets of nonzero polynomials $f_i$ of degree $\le d_i$ satisfies $\sum_i d_i \ge \min(\lvert X\rvert, \lvert Y\rvert)$. |
| [FiniteFeatureLeverage.lean](Wimmelbilder/Collars/FiniteFeatureLeverage.lean) | Christoffel / leverage-score lower bound comparing $v(x)^{\mathsf T} G^{-1} v(x)/r$ simultaneously against every squared polynomial weight $g(x)^2 / \sum_S g^2$. |

### 2. `Wimmelbilder.BinomialSelector` — Thin Binomial Bands & Branch-Free Digit Descent (12 modules)

| Module | Main Kernel-Checked Results |
|---|---|
| [SemiprimeBinomialThreshold.lean](Wimmelbilder/BinomialSelector/SemiprimeBinomialThreshold.lean) | Divisibility of low binomial coefficients $\binom{N}{k}$ and nilpotent Frobenius threshold $(x + z)^N = x^N$ for $z^d = 0$, $d \le p$. |
| [SemiprimeThinBinomialBand.lean](Wimmelbilder/BinomialSelector/SemiprimeThinBinomialBand.lean) | On $0 < k < \min(2p, q)$, $\binom{pq}{k} \equiv 0 \pmod{pq}$ for $k \ne p$ and $\binom{pq}{p} \equiv q \pmod{pq}$ (the defect jet is $q\delta_p$). |
| [BinomialBlockCutoffDensity.lean](Wimmelbilder/BinomialSelector/BinomialBlockCutoffDensity.lean) | Public randomized cutoff density $\ge 1/4$ for exact boundary scalar queries $1 - (-1)^B \binom{N-1}{B} \bmod N$. |
| [BinomialFactorialReadout.lean](Wimmelbilder/BinomialSelector/BinomialFactorialReadout.lean) | Exact factor-or-binomial readout from $B! \bmod N$ when $B < q$. |
| [HalfExponentBinomialReadout.lean](Wimmelbilder/BinomialSelector/HalfExponentBinomialReadout.lean) | Odd-factorial equivalence and $\gcd(\text{halfExponentNumerator}(pq, b), pq) = p$ for $p \le 2b < \min(2p, q)$. |
| [PublicEvenRootCover.lean](Wimmelbilder/BinomialSelector/PublicEvenRootCover.lean) | Public $O(\log N)$-element cutoff pool constructed solely from $N$ guaranteed to contain a separating even root $2b \in [p, \min(2p, q))$. |
| [SemiprimeSingularStride.lean](Wimmelbilder/BinomialSelector/SemiprimeSingularStride.lean) | Public stride-$N$ collapse $(-1)^B \binom{Nt - 1}{B} \equiv 1 - tq \pmod N$ on the separating band and its two-state linear recurrence. |
| [ProgressionPrefixBlocks.lean](Wimmelbilder/BinomialSelector/ProgressionPrefixBlocks.lean) | Block-product decomposition and zero propagation for arithmetic progression prefixes. |
| [ProgressionCofactorChildren.lean](Wimmelbilder/BinomialSelector/ProgressionCofactorChildren.lean) | Cofactor selector identities and factor-preserving child-progression product transfers. |
| [NormalizedProgressionSelector.lean](Wimmelbilder/BinomialSelector/NormalizedProgressionSelector.lean) | Lagrange basis normalization $\sum_{i \in s} L_i(X) = 1$, quotient-digit interpolation $H_{\ell,d}(-i) = -\lfloor i/d \rfloor$, and binary parity sign $1 - 2i - 4H_{2m,2}(-i) = (-1)^i$. |
| [BinaryCovarianceTail.lean](Wimmelbilder/BinomialSelector/BinaryCovarianceTail.lean) | Exact binary covariance identity splitting $S_{2m}(a)$ into $(-1)^b S_m((a+b)/2)^2$ plus a single boundary-factor tail. |
| [SharedTailRecurrence.lean](Wimmelbilder/BinomialSelector/SharedTailRecurrence.lean) | Initialized 4-coordinate polynomial-matrix transfer acquiring both child-tail corrections simultaneously. |

### 3. `Wimmelbilder.FourierGaussian` — Quadratic Character Sums, Gaussian Masks & Alias Variance (8 modules)

| Module | Main Kernel-Checked Results |
|---|---|
| [BilinearCharacterSum.lean](Wimmelbilder/FourierGaussian/BilinearCharacterSum.lean) | Complete-ring bilinear character sum evaluation and exact orthogonality / gcd fiber identities. |
| [CompletePeriodCharacterJoin.lean](Wimmelbilder/FourierGaussian/CompletePeriodCharacterJoin.lean) | Correlated multi-modulus character joins preserving shared bounded interval inputs. |
| [CharacterBandKernel.lean](Wimmelbilder/FourierGaussian/CharacterBandKernel.lean) | Reciprocal band kernel and residual polynomial dataflow for bounded bilinear character sums. |
| [QuadraticTriangleCharacter.lean](Wimmelbilder/FourierGaussian/QuadraticTriangleCharacter.lean) | Opposite-frequency pairing reducing triangular 2D quadratic character sums to 1D Gauss sums. |
| [FiniteMaskProductError.lean](Wimmelbilder/FourierGaussian/FiniteMaskProductError.lean) | Telescoping coordinate-and-facet $\ell_1$ error bound for approximating lattice polygons by products of 1D Gaussian windows. |
| [FourierAliasRefinement.lean](Wimmelbilder/FourierGaussian/FourierAliasRefinement.lean) | Radix-2 FFT alias refinement showing the first $n$ odd-grid packets vanish and the $(n+1)$-st tests inverse-quotient bits. |
| [FourierImportance.lean](Wimmelbilder/FourierGaussian/FourierImportance.lean) | **Obstruction:** Cauchy–Schwarz lower bound on importance-sampling second moments for broad-box Fourier readouts. |
| [ProductCollisionParameters.lean](Wimmelbilder/FourierGaussian/ProductCollisionParameters.lean) | Gcd parameterization injecting product collisions $P_1 Q_1 = P_2 Q_2$ into 4-tuples, bounding product-band variance by $O(N \log^3 N)$. |

### 4. `Wimmelbilder.BooleanCarries` — Parity Isolation, Square-Zero Jets & Carry-Cut Rank Obstructions (10 modules)

| Module | Main Kernel-Checked Results |
|---|---|
| [TwoPointIsolation.lean](Wimmelbilder/BooleanCarries/TwoPointIsolation.lean) | Isolating two distinct Boolean solutions via 1-bit unary pins and reading all remaining bits via 2-bit pins ($\le 2n - 1$ parity queries). |
| [PrefixParityIsolation.lean](Wimmelbilder/BooleanCarries/PrefixParityIsolation.lean) | Odd-block isolation in disjoint covers and dyadic prefix parity descent. |
| [SquareZeroContraction.lean](Wimmelbilder/BooleanCarries/SquareZeroContraction.lean) | Pairwise-annihilating perturbation expansion $\prod_i (a_i + \delta_i) = \prod_i a_i + \sum_i \delta_i \prod_{j \ne i} a_j$, including over $\mathbb{Z}/4\mathbb{Z}$. |
| [SquareZeroMarkedMoment.lean](Wimmelbilder/BooleanCarries/SquareZeroMarkedMoment.lean) | $\mathbb{Z}/R^2\mathbb{Z}$ marked tensor contraction recovering $4 + R(1 + N + p + q) \bmod R^2$ and exact `val / R` digit extraction without wraparound. |
| [UniqueTensorImportance.lean](Wimmelbilder/BooleanCarries/UniqueTensorImportance.lean) | Exact variance $1/q_* - 1$ for importance sampling a nonnegative tensor network with unique valid assignment. |
| [CarryPrefixComparator.lean](Wimmelbilder/BooleanCarries/CarryPrefixComparator.lean) | Exact equivalence between binary carry chains and 3-state prefix comparators. |
| [CarryStateTelescope.lean](Wimmelbilder/BooleanCarries/CarryStateTelescope.lean) | Weighted binary carry telescoping $\sum_j 2^j (\text{col}_j + c_j - 2c_{j+1}) = A \cdot B$. |
| [RetainedCarryRowAddition.lean](Wimmelbilder/BooleanCarries/RetainedCarryRowAddition.lean) | Addition cofactor identities and odd-count witnesses on retained carry rows. |
| [AnchoredCarryIntervalOrder.lean](Wimmelbilder/BooleanCarries/AnchoredCarryIntervalOrder.lean) | Strict endpoint ordering and inverse bijection for anchored carry blocks. |
| [AnchoredCarryBitCut.lean](Wimmelbilder/BooleanCarries/AnchoredCarryBitCut.lean) | **Obstruction:** Explicit $2^{t-1} \times 2^{t-1}$ diagonal identity minor across interleaved low/high bit cuts of anchored multiplication blocks. |

### 5. `Wimmelbilder.OrderAndCost` — Group-Order Annihilators, Close-Prime Search & Expected-Work Potentials (17 modules)

| Module | Main Kernel-Checked Results |
|---|---|
| [StreamPowers.lean](Wimmelbilder/OrderAndCost/StreamPowers.lean), [GeometricSupport.lean](Wimmelbilder/OrderAndCost/GeometricSupport.lean), [SupportSaturation.lean](Wimmelbilder/OrderAndCost/SupportSaturation.lean), [ResidualAnnihilator.lean](Wimmelbilder/OrderAndCost/ResidualAnnihilator.lean), [ControlProbability.lean](Wimmelbilder/OrderAndCost/ControlProbability.lean), [TransportRecurrence.lean](Wimmelbilder/OrderAndCost/TransportRecurrence.lean), [Discussion.lean](Wimmelbilder/OrderAndCost/Discussion.lean) | Repeated-powering monoid stream $u^{E S^k}$, prime support of $b^j - b^i$, residual order annihilation, and finite Markov control bounds. |
| [WeightedSumCertificate.lean](Wimmelbilder/OrderAndCost/WeightedSumCertificate.lean), [WeightedSumSearch.lean](Wimmelbilder/OrderAndCost/WeightedSumSearch.lean) | Quadratic discriminant certificate $(p+q)^2 - 4N = (q-p)^2$, first-hit local-order divisibility, and baby-step/giant-step window coverage. |
| [CostTruncation.lean](Wimmelbilder/OrderAndCost/CostTruncation.lean), [RetryCostComposition.lean](Wimmelbilder/OrderAndCost/RetryCostComposition.lean), [SharedProbePrefixCoupling.lean](Wimmelbilder/OrderAndCost/SharedProbePrefixCoupling.lean), [CappedMeanDrift.lean](Wimmelbilder/OrderAndCost/CappedMeanDrift.lean), [KernelDimensionDescent.lean](Wimmelbilder/OrderAndCost/KernelDimensionDescent.lean), [ExpectedDimensionCredit.lean](Wimmelbilder/OrderAndCost/ExpectedDimensionCredit.lean), [ConditionalPotentialCost.lean](Wimmelbilder/OrderAndCost/ConditionalPotentialCost.lean), [HarmonicMassPotential.lean](Wimmelbilder/OrderAndCost/HarmonicMassPotential.lean) | Markov cost-truncation lemmas, retry self-loop elimination, credit-weighted dimension drift, and harmonic potential bounds bounding total expected adaptive search cost from local cost-to-progress ratios. |
