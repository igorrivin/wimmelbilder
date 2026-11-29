# `wimmelbilder` — Distilled Core Edition

A self-contained, dependency-closed distillation of the `wimmelbilder` research program on **exact algebraic, geometric, and tensor-network approaches to classical semiprime factorization** ($N = pq$, $n = \lceil \log_2 N \rceil$).

> **Scope & Epistemic Hygiene:** This package **does not** claim an unconditional polynomial-time classical factoring algorithm. Instead, it separates the repository's genuine mathematical results—unconditional algorithms, polynomial-time analytic/geometric subroutines, conditional reductions, and formal no-go obstructions—from the ~500 working notes and ~360 historical experiment logs in the parent repository, without modifying a single file outside `clean/`.

---

## Layout

| Path | Description |
|---|---|
| [`manuscript/algebraic-routes-to-semiprime-factoring.pdf`](manuscript/algebraic-routes-to-semiprime-factoring.pdf) | Compiled LaTeX synthesis paper (also in [`.tex`](manuscript/algebraic-routes-to-semiprime-factoring.tex) and [`.md`](manuscript/algebraic-routes-to-semiprime-factoring.md)) |
| [`formalization/`](formalization/README.md) | Standalone 55-module Lean 4.35.0 library organized into 5 thematic sub-packages (`Collars`, `BinomialSelector`, `FourierGaussian`, `BooleanCarries`, `OrderAndCost`) |
| [`code/`](code/README.md) | Zero-dependency Python 3.10+ reference implementations of all 6 core modules + unified `run_checks.py` test suite |
| [`lakefile.toml`](lakefile.toml), [`lean-toolchain`](lean-toolchain), [`lake-manifest.json`](lake-manifest.json) | Pinned Lake configuration (`leanprover/lean4:v4.35.0`, Mathlib `56a005855ea1...`) |

---

## Core Mathematical Highlights

1. **Adaptive Endpoint-Tangent Collars ($O(N^{1/3}\mathrm{poly}(n))$ deterministic, $\mathrm{poly}(n)$ space):**
   Approximates $Q = N/P$ by nested tangent/secant triangles of exact area $\frac{N(b-a)^3}{2ab(a+b)}$, counts integer points in $O(\log m)$ operations via signed Euclidean floor-sum reciprocity, and resolves any collinear leaf of arbitrarily many points via one quadratic $A_0 P^2 - C_0 P + B_0 N = 0$ ([`Collars/`](formalization/Wimmelbilder/Collars/), [`code/collars.py`](code/collars.py)). At fine scale $K = 2^{\lceil n/2 \rceil}$, $\lvert PQ - N\rvert < 1$ isolates $\{(p, q)\}$ uniquely.

2. **Thin Binomial Bands & Branch-Free Lagrange Digit Descent ($\widetilde{O}(N^{1/4}\mathrm{poly}(n))$):**
   On $0 < k < \min(2p, q)$, $\binom{pq}{k} \equiv q\,\delta_{k,p} \pmod{pq}$, collapsing the Pascal prefix sum to $1 - (-1)^B \binom{N-1}{B} \equiv q \pmod N$ on a guaranteed public $O(n)$-cutoff pool. Furthermore, the truncated sum $S_\ell(a) = \sum_{k<\ell} (-2)^k \binom{-a}{k} \equiv (-1)^{i_*} \pmod p$ extracts the binary digits of $p$ **without parity branching**, governed by a $3\times 3$ polynomial matrix recurrence ([`BinomialSelector/`](formalization/Wimmelbilder/BinomialSelector/), [`code/binomial_selector.py`](code/binomial_selector.py)).

3. **Polynomial-Time Quadratic Character Sums on Rational Polygons:**
   Combines multiscale rational Gaussian lattice windows ($\ell_1(\mathbb{Z}) \le 2^{-b}$) with normalized genus-two Siegel theta reduction (Kieffer's $\mathrm{Sp}_4(\mathbb{Z})$ algorithm) to approximate $\sum_{x \in \mathcal{P}\cap\mathbb{Z}^2} e^{2\pi i Q(x)}$ ($\deg Q \le 2$) to $2^{-b}$ in deterministic $\mathrm{poly}(\mathcal{L}+b)$ bit operations ([`FourierGaussian/`](formalization/Wimmelbilder/FourierGaussian/), [`code/gaussian_polygons.py`](code/gaussian_polygons.py)).

4. **Two-Pin Parity Isolation, $\mathbb{Z}/R^2\mathbb{Z}$ Moments & Positive Layered Permanents:**
   Recovers $(p, q)$ from $\le 2n - 1$ two-bit-pinned parity queries; recovers $4 + R(1 + N + p + q) \bmod R^2$ in a single marked contraction; and reduces $(P_k(A_{L-1})\cdots P_k(A_0))_{V,U}$ to a single $r(L+1)\times r(L+1)$ permanent decidable (when binary) by bipartite matching ([`BooleanCarries/`](formalization/Wimmelbilder/BooleanCarries/), [`code/parity_and_tensors.py`](code/parity_and_tensors.py)).

5. **Proved Structural Obstructions ("Conservation of Difficulty"):**
   Formal lower bounds explaining where direct polynomial compressions stall: $\Omega(N^{1/4})$ leaves on completed coarse collar bands, $\sum_i d_i \ge \min(\lvert X\rvert, \lvert Y\rvert) > \sqrt{N}/2048$ for bivariate polynomial zero-set covers (`GridPolynomialCover.lean`), $2^t \times 2^t$ diagonal identity minors across interleaved carry cuts (`AnchoredCarryBitCut.lean`), upper-half-plane zeros breaking Hurwitz/real stability on Boolean multiplication and bit-copying gates, and $2^{\Omega(\sqrt{n})}$ importance-sampling variance on broad Fourier boxes ([`code/obstructions.py`](code/obstructions.py)).

---

## Quick Verification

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
