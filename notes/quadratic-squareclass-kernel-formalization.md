# Checked quadratic square-class calculations

The mathematical algorithm is in
[the complete kernel note](quadratic-squareclass-kernel.md).
Its two rational calculations replace enumeration of binary products.

## Exact Lean statements

All files use the pinned Lean 4.35.0 and mathlib revision.

| Module | Checked mathematical content |
|---|---|
| [QuadraticSquareClassKernel](../formalization/Wimmelbilder/QuadraticSquareClassKernel.lean) | Explicit quadratic basis, scalar square criterion, necessity of a square norm, nonzero norm descent, and the complete finite-subset second-pass equivalence. |
| [GcdFreeSquareClasses](../formalization/Wimmelbilder/GcdFreeSquareClasses.lean) | Independence of pairwise-coprime nonsquare integer bases and the exact signed rational square criterion as binary matrix equations. No prime factors are supplied. |
| [KernelParityLift](../formalization/Wimmelbilder/KernelParityLift.lean) | Exact correction from an integer combination of basis rows to its binary exponent vector, the converse square equivalence, and specialization. |
| [QuadraticKernelComposition](../formalization/Wimmelbilder/QuadraticKernelComposition.lean) | Composition of the corrected original-row product with the quadratic second-pass criterion. |
| [QuadraticSquareExtraction](../formalization/Wimmelbilder/QuadraticSquareExtraction.lean) | Coordinate square formula, norm necessity, complete reconstruction and both zero-second-coordinate branches. |
| [CycleConicSource](../formalization/Wimmelbilder/CycleConicSource.lean) | Parameter equivalence, indexed fiber reconstruction, and exact product cardinality, including $4^k$ under the four-element individual-fiber hypothesis. |
| [QuadraticSquareClassDeficit](../formalization/Wimmelbilder/QuadraticSquareClassDeficit.lean) | Rank-nullity yields a nonzero common-kernel vector under explicit bounds for valuation rank and the exceptional square-class subspace. The arithmetic genus bound remains a hypothesis. |

The central theorem **quadratic_two_pass_kernel_iff** is an equivalence
for every finite subset of descended rows. It does not only verify
selected examples. Norm descent constructs its nonzero scalar
representatives; the rational matrix theorems characterize their entire
remaining kernel. The parity-lifting theorem retains the exact square
factor created by adding basis columns modulo two.

The formal statements supply the algebraic correctness deductions.
The concrete gcd-refinement loop, Gaussian implementation, and complete
bit-operation count are ordinary algorithmic proofs in the kernel
note. No theorem here asserts the unresolved acquisition-frequency
estimate.

## Validation

Check the new modules with the repository's pinned dependency cache,
then check the complete umbrella import. No dependency revision is
changed. The dimension module's missing pinned dependencies were
compiled locally into a separate overlay, without downloading or
changing a package. No numerical observation is needed.

The committed proof sources use no placeholders, custom axioms,
unsafe declarations or native proof evaluation. Each module prints
the axioms of its principal results for the checking log.
