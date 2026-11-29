# Clean Reference Implementations (`clean/code/`)

Self-contained, **zero-dependency** (Python 3.10+ standard library only) reference implementations and executable checks for the six mathematical components of the synthesis manuscript.

All public factoring algorithms accept **only** the composite integer $N$—factors $(p, q)$ appear exclusively inside test-suite assertions.

## Run All Checks

From the `clean/` directory (or repository root):

```sh
python3 code/run_checks.py
```

## Module Map

| File | Algorithms & Verified Theorems |
|---|---|
| [collars.py](collars.py) | $O(\log m)$ signed Euclidean floor sums $F(\ell, m, a, b)$, exact non-enumerative lattice point counting and rank/unrank on tangent–secant collars, collinear leaf resolution via $A_0 P^2 - C_0 P + B_0 N = 0$, fine-collar uniqueness check ($K = 2^{\lceil n/2 \rceil}$), and the complete deterministic $O(N^{1/3}\mathrm{poly}(n))$ adaptive collar factoring algorithm. |
| [binomial_selector.py](binomial_selector.py) | Public $O(\log N)$ even-cutoff pool (`PublicEvenRootCover`), thin-band binomial identity $\binom{pq}{k} \equiv q\delta_p \pmod{pq}$ (`SemiprimeThinBinomialBand`), singular stride-$N$ collapse, division-free $3\times 3$ matrix recurrence for $S_\ell(a) = \sum_{k<\ell} (-2)^k \binom{-a}{k} \bmod N$ in both $O(\ell)$ and baby-step/giant-step $\widetilde{O}(\sqrt{\ell})$ ring operations, and complete branch-free binary digit selector factoring. |
| [gaussian_polygons.py](gaussian_polygons.py) | Multiscale rational Gaussian window constructor $g(x) = \sum_\nu (u_\nu x + v_\nu) e^{-\pi\gamma_\nu(x-\mu_\nu)^2}$ with certified whole-lattice $\ell_1$ error $\le 2^{-b}$, complete bilinear Gauss sums $G_N(c) = N\gcd(c, N)$, opposite-frequency triangular quadratic sum reduction, and the squared-product Gaussian rounding identity $0 \le H_N(I) - [p \in I] < 1/16$. |
| [parity_and_tensors.py](parity_and_tensors.py) | Deterministic 2-pin parity factor isolation in $\le 2n - 1$ queries (`TwoPointIsolation`), single marked contraction over $\mathbb{Z}/R^2\mathbb{Z}$ recovering $4 + R(1 + N + p + q) \bmod R^2$ (`SquareZeroMarkedMoment`), and the explicit $r(L+1)\times r(L+1)$ layered bipartite matrix whose permanent equals $(P_k(A_{L-1})\cdots P_k(A_0))_{V,U}$. |
| [close_prime_search.py](close_prime_search.py) | Public adaptive baby-step/giant-step $p + q$ interval search (`WeightedSumSearch`) and verification of the exact order-guard rejection count $1 + \sum_{d \mid \gcd(p-1, q-1),\, d < m} \varphi(d)^2$. |
| [obstructions.py](obstructions.py) | Concrete finite verifiers for the proved structural barriers: bivariate polynomial grid-cover degree lower bound (`GridPolynomialCover`), $2^t \times 2^t$ diagonal identity minor across interleaved carry cuts (`AnchoredCarryBitCut`), upper-half-plane zeros disproving real stability of Boolean multiplication and bit-copying gates, and importance-sampling variance $1/q_* - 1$. |
