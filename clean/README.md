# `wimmelbilder` — Selected Historical Edition

This package collects selected algebraic, geometric, and tensor approaches to classical semiprime factorization from snapshot `a4af522`, whose reference manuscript ended at Section 237. It includes a dependency-closed selection of Lean proofs and standalone Python examples.

This is a historical selection, not a replacement for the [current project overview](../README.md), [full reference manuscript](../manuscript/conditional-annihilators-and-feedback.md), or [current critical path](../notes/polynomial-critical-step.md). Its open problems are not an exhaustive list of the project's present targets. Packaging these results does not establish a new factoring bound or an unconditional polynomial-time algorithm.

Mathematical algorithm bounds, finite Lean statements, and supplied reference implementations have different scopes. In particular, the Python selector uses sequential polynomial products and Horner evaluation, and the Gaussian examples use floating-point evaluation; the faster and certified analytic algorithms discussed in the manuscript are not implemented by those routines.

---

## Layout

| Path | Description |
|---|---|
| [`manuscript/algebraic-routes-to-semiprime-factoring.pdf`](manuscript/algebraic-routes-to-semiprime-factoring.pdf) | Compiled LaTeX synthesis paper (also in [`.tex`](manuscript/algebraic-routes-to-semiprime-factoring.tex) and [`.md`](manuscript/algebraic-routes-to-semiprime-factoring.md)) |
| [`formalization/`](formalization/README.md) | Standalone 55-module Lean 4.35.0 library organized into 5 thematic sub-packages (`Collars`, `BinomialSelector`, `FourierGaussian`, `BooleanCarries`, `OrderAndCost`) |
| [`code/`](code/README.md) | Six Python 3.10+ standard-library modules containing exact reference routines, numerical illustrations, and finite checks |
| [`lakefile.toml`](lakefile.toml), [`lean-toolchain`](lean-toolchain), [`lake-manifest.json`](lake-manifest.json) | Pinned Lake configuration (`leanprover/lean4:v4.35.0`, Mathlib `56a005855ea1...`) |
| [`LICENSE`](LICENSE) | Original MIT license and Sasha Kolpakov's copyright notice |

---

## Selected Mathematical Results

1. **Adaptive Endpoint-Tangent Collars ($O(N^{1/3}\mathrm{poly}(n))$ deterministic, $\mathrm{poly}(n)$ space):**
   Approximates $Q = N/P$ by nested tangent/secant triangles of exact area $\frac{N(b-a)^3}{2ab(a+b)}$, counts integer points in $O(\log m)$ operations via signed Euclidean floor-sum reciprocity, and resolves any collinear leaf of arbitrarily many points via one quadratic $A_0 P^2 - C_0 P + B_0 N = 0$ ([`Collars/`](formalization/Wimmelbilder/Collars/), [`code/collars.py`](code/collars.py)). At fine scale $K = 2^{\lceil n/2 \rceil}$, $\lvert PQ - N\rvert < 1$ isolates $\{(p, q)\}$ uniquely.

2. **Thin Binomial Bands & Branch-Free Lagrange Digit Descent ($\widetilde{O}(N^{1/4}\mathrm{poly}(n))$):**
   On $0 < k < \min(2p, q)$, $\binom{pq}{k} \equiv q\,\delta_{k,p} \pmod{pq}$, collapsing the Pascal prefix sum to $1 - (-1)^B \binom{N-1}{B} \equiv q \pmod N$ on a guaranteed public $O(n)$-cutoff pool. Furthermore, the truncated sum $S_\ell(a) = \sum_{k<\ell} (-2)^k \binom{-a}{k} \equiv (-1)^{i_*} \pmod p$ extracts the binary digits of $p$ **without parity branching**, governed by a $3\times 3$ polynomial matrix recurrence ([`BinomialSelector/`](formalization/Wimmelbilder/BinomialSelector/), [`code/binomial_selector.py`](code/binomial_selector.py)).
   The displayed fast bound belongs to the mathematical algorithm using fast polynomial products and multipoint evaluation. The supplied blocked routine uses $O(\ell)$ ring work for a complete evaluation, and its thin-boundary reference calculation uses $O(B)$ work.

3. **Polynomial-Time Quadratic Character Sums on Rational Polygons:**
   Combines multiscale rational Gaussian lattice windows ($\ell_1(\mathbb{Z}) \le 2^{-b}$) with normalized genus-two Siegel theta reduction (Kieffer's $\mathrm{Sp}_4(\mathbb{Z})$ algorithm) to approximate $\sum_{x \in \mathcal{P}\cap\mathbb{Z}^2} e^{2\pi i Q(x)}$ ($\deg Q \le 2$) to $2^{-b}$ in deterministic $\mathrm{poly}(\mathcal{L}+b)$ bit operations ([`FourierGaussian/`](formalization/Wimmelbilder/FourierGaussian/), [`code/gaussian_polygons.py`](code/gaussian_polygons.py)).
   This is an ordinary analytic theorem using external results. The Python file illustrates selected formulas numerically; it supplies neither a certified whole-lattice error bound nor the polynomial-time polygon evaluator. The Lean modules check finite identities and error-composition statements, not the analytic acquisition theorem.

4. **Conditional Readouts: Two-Pin Parity, $\mathbb{Z}/R^2\mathbb{Z}$ Moments & Positive Layered Permanents:**
   Recovers $(p, q)$ from $\le 2n - 1$ two-bit-pinned parity queries; recovers $4 + R(1 + N + p + q) \bmod R^2$ in a single marked contraction; and reduces $(P_k(A_{L-1})\cdots P_k(A_0))_{V,U}$ to a single $r(L+1)\times r(L+1)$ permanent decidable (when binary) by bipartite matching ([`BooleanCarries/`](formalization/Wimmelbilder/BooleanCarries/), [`code/parity_and_tensors.py`](code/parity_and_tensors.py)).

5. **Selected Structural Obstructions:**
   Ordinary proofs and finite Lean cores establish limitations of specific constructions: $\Omega(N^{1/4})$ leaves on completed coarse collar bands, $\sum_i d_i \ge \min(\lvert X\rvert, \lvert Y\rvert) > \sqrt{N}/2048$ for bivariate polynomial zero-set covers (`GridPolynomialCover.lean`), $2^{t-1}\times2^{t-1}$ guarded identity minors across interleaved carry cuts (`AnchoredCarryBitCut.lean`), non-stability of multiplication and bit-copying gates, and $2^{\Omega(\sqrt{n})}$ importance-sampling variance on broad Fourier boxes. The [Python checks](code/obstructions.py) illustrate finite cases; they do not establish asymptotic lower bounds.

---

## Quick Verification

Run each command block independently from the repository root. The Python suite contains both exact checks and finite floating-point comparisons; passing it does not certify the analytic error or fast-arithmetic complexity bounds.

### 1. Python Reference Suite (Standard Library Only)

```sh
cd clean
python3 code/run_checks.py
```

### 2. Lean 4 Formalization (Requires Lean `4.35.0` via `elan`)

```sh
cd clean
lake exe cache get
lake build Wimmelbilder
```

### 3. Rebuild PDF Manuscript (Requires `pdflatex`)

```sh
cd clean/manuscript
pdflatex algebraic-routes-to-semiprime-factoring.tex
pdflatex algebraic-routes-to-semiprime-factoring.tex
```
