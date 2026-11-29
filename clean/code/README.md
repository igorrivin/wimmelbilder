# Historical Reference Code (`clean/code/`)

These six Python 3.10+ standard-library modules accompany the selected historical snapshot `a4af522` (reference manuscript through Section 237). They combine exact reference routines, finite checks, and numerical illustrations. See the [edition scope](../README.md) and the [current critical path](../../notes/polynomial-critical-step.md).

Public factoring interfaces use $N$ and public search parameters, without receiving its factors. Known factors are used in finite checks. These checks do not prove asymptotic complexity or certify an infinite analytic error bound.

## Run All Checks

From the `clean/` directory:

```sh
python3 code/run_checks.py
```

From the repository root instead:

```sh
python3 clean/code/run_checks.py
```

## Module Map

| File | Supplied routines and scope |
|---|---|
| [collars.py](collars.py) | $O(\log m)$ signed Euclidean floor sums $F(\ell, m, a, b)$, exact non-enumerative lattice point counting and rank/unrank on tangent–secant collars, collinear leaf resolution via $A_0 P^2 - C_0 P + B_0 N = 0$, fine-collar uniqueness check ($K = 2^{\lceil n/2 \rceil}$), and the complete deterministic $O(N^{1/3}\mathrm{poly}(n))$ adaptive collar factoring algorithm. |
| [binomial_selector.py](binomial_selector.py) | Exact cutoff and binomial identities, division-free selector recurrence, and branch-free digit descent. Both the direct and sequential-product/Horner blocked selector take $O(\ell)$ ring work for a complete sum; thin-boundary evaluation takes $O(B)$ work. The mathematical $\widetilde{O}(\sqrt{\ell})$ algorithm requires fast polynomial products and multipoint evaluation absent from this implementation. |
| [gaussian_polygons.py](gaussian_polygons.py) | Rational-parameter Gaussian window construction with floating-point evaluation and finite-range comparisons; bilinear and triangular character-sum illustrations and truncated squared-product Gaussian sums. No certified whole-lattice error bound, arbitrary-precision polygon evaluator, or polynomial-time theta implementation is supplied. |
| [parity_and_tensors.py](parity_and_tensors.py) | Deterministic 2-pin parity factor isolation in $\le 2n - 1$ queries (`TwoPointIsolation`), single marked contraction over $\mathbb{Z}/R^2\mathbb{Z}$ recovering $4 + R(1 + N + p + q) \bmod R^2$ (`SquareZeroMarkedMoment`), and the explicit $r(L+1)\times r(L+1)$ layered bipartite matrix whose permanent equals $(P_k(A_{L-1})\cdots P_k(A_0))_{V,U}$. |
| [close_prime_search.py](close_prime_search.py) | Public adaptive baby-step/giant-step $p + q$ interval search (`WeightedSumSearch`) and verification of the exact order-guard rejection count $1 + \sum_{d \mid \gcd(p-1, q-1),\, d < m} \varphi(d)^2$. |
| [obstructions.py](obstructions.py) | Finite examples for grid-cover, carry-cut rank, non-stability, and importance-variance identities. The general lower bounds belong to the ordinary proofs and Lean statements, not to these finite checks. |
