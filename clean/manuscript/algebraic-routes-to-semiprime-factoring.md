# Exact Algebraic, Geometric, and Tensor Routes to Semiprime Factorization: Reductions, Algorithms, and Obstructions

*A Distilled Synthesis of the `wimmelbilder` Development (Original repository copyright © 2026 Sasha Kolpakov, MIT License)*

---

## Abstract

We present a self-contained mathematical synthesis of the `wimmelbilder` research program on classical deterministic and randomized factorization of semiprimes $N = pq$ of bit length $n = \lceil \log_2 N \rceil$. Crucially, **no unconditional polynomial-time factoring algorithm is claimed**. Instead, the development establishes five families of exact reductions, unconditional algorithms, polynomial-time analytic/geometric subroutines, and formal structural obstructions, backed by a dependency-closed 55-module Lean 4 formalization ([formalization/](../formalization/README.md)) and standalone zero-dependency Python implementations ([code/](../code/README.md)):

1. **Geometric hyperbola collars:** Nested endpoint-tangent and secant polygons around $PQ = N$, paired with $O(\log m)$ Euclidean floor-sum lattice counting and quadratic resolution of collinear leaves, yield an unconditional deterministic $O(N^{1/3}\mathrm{poly}(n))$-time, polynomial-space algorithm, while isolating $\{(p, q)\}$ uniquely at width $K = 2^{\lceil n/2 \rceil}$.
2. **Thin binomial bands and branch-free digit descent:** On $0 < k < \min(2p, q)$, binomial coefficients modulo $N$ collapse to a single Kronecker delta $\binom{pq}{k} \equiv q\,\delta_{k,p} \pmod{pq}$. Lagrange quotient-digit interpolation yields a truncated binomial sum $S_\ell(a) = \sum_{k<\ell} (-2)^k \binom{-a}{k} \equiv (-1)^{i_*} \pmod p$ that extracts the bits of $p$ *without parity branching*, governed by a $3\times 3$ polynomial matrix recurrence evaluable in $\widetilde{O}(N^{1/4})$ ring operations.
3. **Rational-polygon quadratic Gauss sums:** Multiscale rational Gaussian lattice masks combined with normalized genus-two Siegel theta reduction compute $\sum_{x \in \mathcal{P}\cap\mathbb{Z}^2} e^{2\pi i Q(x)}$ for any quadratic rational phase $Q$ on a bounded convex rational polygon $\mathcal{P}$ to error $2^{-b}$ in deterministic $\mathrm{poly}(\mathcal{L}+b)$ bit work.
4. **Boolean parity isolation, $\mathbb{Z}/R^2\mathbb{Z}$ jets, and positive permanents:** Two-bit unary pins reduce semiprime factoring to at most $2n - 1$ parity queries; a single $\mathbb{Z}/R^2\mathbb{Z}$-marked contraction recovers $\sigma_1(N) = 1 + p + q + N$; and boundary contractions of degree-$k$ permanental compounds $(P_k(A_{L-1})\cdots P_k(A_0))_{V,U}$ reduce to a single $r(L+1)\times r(L+1)$ permanent.
5. **Formal obstructions:** Proved lower bounds—on coarse collar trees ($\Omega(N^{1/4})$), bivariate polynomial grid covers ($\sum d_i \ge \min(\lvert X\rvert, \lvert Y\rvert)$), interleaved carry-cut tensor ranks ($2^{t-1}$), Fourier importance-sampling variance ($2^{\Omega(\sqrt{n})}$), and real-stability violations of multiplication/copying gates—explain precisely where naive polynomial-time compressions fail.

---

## 1. Introduction and Summary of Established Scope

Let $N = pq$ be the product of two unknown distinct odd primes $2 < p < q$, and let $n = \lfloor \log_2 N \rfloor + 1$ (even integers and perfect squares are handled in $\mathrm{poly}(n)$ preprocessing).

Every result below carries an explicit verification tag:
- **[Lean]**: Kernel-checked in Lean 4.35.0 against Mathlib inside `clean/formalization/Wimmelbilder/` using zero `sorry`s and only standard axioms (`propext`, `Classical.choice`, `Quot.sound`).
- **[Proved]**: Complete unconditional mathematical proof and bit-complexity analysis.
- **[External]**: Imported via explicit citation (e.g., Kieffer's genus-2 reduction, Jerrum–Sinclair–Vigoda permanent FPRAS).
- **[Open]**: Unproved complexity hypothesis required to reach $\mathrm{poly}(n)$ factoring.

| Route / Construction | Unconditional Bound | Lean Core & Remaining Complexity Barrier |
|---|---|---|
| **Adaptive endpoint-tangent collars** (§2) | Deterministic $O(N^{1/3}\mathrm{poly}(n))$ bit work, $\mathrm{poly}(n)$ space | `EndpointTangentCollars`, `CollarLineReadout`. Fine width $K=2^{\lceil n/2\rceil}$ isolates $(p,q)$, but summing $K$ pieces hits divisor-prefix counting. |
| **Blocked Lagrange digit-selector descent** (§3.2) | $\widetilde{O}(N^{1/4}\mathrm{poly}(n))$ bit work ($O(n^2)$ states total) | `PublicEvenRootCover`, `NormalizedProgressionSelector`. Branch-free descent; compressing length-$\ell$ $3\times 3$ matrix product hits Strassen's factorial barrier. |
| **Thin binomial boundary pool** (§3.1) | $\widetilde{O}(\sqrt{p}\,n + \mathrm{poly}(n))$ via factorial blocks | `SemiprimeThinBinomialBand`, `HalfExponentBinomialReadout`. Defect jet is $q\delta_p$; single coefficient $[T^B](1+T)^{N-1}\bmod N$ remains $\widetilde{O}(\sqrt{B})$. |
| **Quadratic character sums on rational polygons** (§4) | Deterministic $\mathrm{poly}(\mathcal{L}+b)$ for error $2^{-b}$ | `FiniteMaskProductError`, `QuadraticTriangleCharacter`. Handles degree-$\le 2$ phases; $PQ=N$ projection introduces cubic $\tau PQ$ or quartic $(PQ-N)^2$. |
| **Close-prime $p+q$ group search** (§6) | Expected $\widetilde{O}(1 + (q-p)/N^{1/4})$ group ops | `WeightedSumCertificate`, `WeightedSumSearch`. Polynomial when $q - p \le N^{1/4}\mathrm{poly}(n)$; exponential for balanced primes. |
| **Parity isolation & positive permanents** (§5) | $\le 2n-1$ two-pin parity queries; $\mathrm{poly}(r,L)$ matching | `TwoPointIsolation`, `SquareZeroMarkedMoment`. Multiplication & bit-copying gates fail real stability; carry cuts have rank $\ge 2^{t-1}$. |

---

## 2. Route I: Hyperbola Collars and Adaptive Lattice Resolution

Every divisor pair $(P, Q)$ of $N$ with $2 \le P \le \lfloor\sqrt{N}\rfloor$ lies on the convex hyperbola $Q = N/P$ inside $[3, \lfloor\sqrt{N}\rfloor] \times [1, 2^n - 1]$ with $P$ odd. Partition $[2, \lfloor\sqrt{N}\rfloor]$ into $R = O(n)$ dyadic bands $[A, 2A)$. For rational endpoints $0 < a < b$ in $[A, 2A)$, define the tangent lower bounds and secant upper bound:

$$L_v(P) = \frac{N(2v - P)}{v^2}, \qquad U_{a,b}(P) = \frac{N(a + b - P)}{ab}.$$

The **endpoint-tangent collar** $\mathcal{C}(a, b)$ retains integer pairs $(P, Q)$ with $P \in [\lceil a\rceil, \lceil b\rceil - 1]$ odd, $1 \le Q < 2^n$, and $\max\{L_a(P), L_b(P)\} \le Q \le U_{a,b}(P)$.

### Proposition 2.1 ([Lean: `EndpointTangentCollars`, `CollarLineReadout`])
For $N > 0$ and $0 < a < c < b$ in $\mathbb{Q}$:
1. **Target retention:** Every $(P, Q)$ with $a \le P \le b$ and $PQ = N$ satisfies $\max\{L_a(P), L_b(P)\} \le Q \le U_{a,b}(P)$.
2. **Nesting:** Splitting at $c$ partitions integer $P$ disjointly and strictly tightens the vertical bounds ($\mathcal{C}(a, c) \cup \mathcal{C}(c, b) \subseteq \mathcal{C}(a, b)$).
3. **Product defect:** Every $(P, Q) \in \mathcal{C}(a,b)$ obeys $\lvert PQ - N\rvert \le \frac{N(b - a)^2}{4ab}$.
4. **Triangle area:** The closed real region bounded by $L_a$, $L_b$, and $U_{a,b}$ is the triangle with vertices $(a, N/a)$, $(\frac{2ab}{a+b}, \frac{2N}{a+b})$, and $(b, N/b)$, of exact area:
   $$\mathcal{A}_{a,b} = \frac{N(b - a)^3}{2ab(a + b)}.$$

### Theorem 2.2 ([Proved; reference implementation in `code/collars.py`])
*Adaptive depth-first midpoint refinement of $\mathcal{C}(a, b)$ factors every semiprime $N = pq$ deterministically in $O(N^{1/3}\mathrm{poly}(n))$ bit operations and $\mathrm{poly}(n)$ space.*

**Mechanism:** Writing $P = 2u + 1$, splitting the $u$-interval at the $O(1)$ pairwise crossings of the rational boundary lines reduces $|\mathcal{C}(a,b)|$ to $O(1)$ signed Euclidean floor sums $F(\ell, m, \alpha, \beta) = \sum_{i=0}^{\ell-1} \lfloor (\alpha i + \beta)/m \rfloor$, each evaluated in $O(\log m)$ steps via reciprocity:
$$F(\ell, m, \alpha_0, \beta_0) = \ell y_{\max} - F(y_{\max}, \alpha_0, m, m - \beta_0 + \alpha_0 - 1), \qquad y_{\max} = \left\lfloor \frac{\alpha_0(\ell - 1) + \beta_0}{m} \right\rfloor.$$
When $M = |\mathcal{C}(a, b)| \ge 2$, unranking two points $(P_1, Q_1), (P_2, Q_2)$ defines a candidate line $A_0 P + B_0 Q = C_0$. One extra floor-sum count certifies whether all $M$ points lie on this line; if so, substituting $PQ = N$ yields the single univariate quadratic
$$A_0 P^2 - C_0 P + B_0 N = 0, \qquad \Delta = C_0^2 - 4A_0 B_0 N,$$
resolving the entire collinear set in $O(1)$ integer square roots. Any remaining noncollinear set contains three noncollinear integer points (area $\ge 1/2$); since $\mathcal{A}_{a,b} \le \frac{N}{4\cdot 8^j}$ at depth $j$, splitting terminates by $8^j \ge N$, bounding total visited nodes by $O(n N^{1/3})$.

At the finer public subdivision $K = 2^{\lceil n/2 \rceil}$, $\lvert PQ - N\rvert \le \frac{N}{4K^2} < 1$ forces $PQ = N$ everywhere, isolating $\{(p, q)\}$ uniquely, though summing across all $K$ indices reduces to evaluating $\sum_{P \in I} (\lfloor N/P \rfloor - \lfloor (N-1)/P \rfloor)$.

---

## 3. Route II: Thin Binomial Bands and Branch-Free Digit Descent

### 3.1 The Thin Binomial Separating Band

**Theorem 3.1 ([Lean: `SemiprimeThinBinomialBand`, `PublicEvenRootCover`, `HalfExponentBinomialReadout`]).** *For odd primes $p < q$ and $N = pq$:*
1. *For $0 < k < \min(2p, q)$ with $k \ne p$, $\binom{N}{k} \equiv 0 \pmod N$, whereas $\binom{N}{p} \equiv q \pmod N$.*
2. *For every $B$ in the separating band $p \le B < \min(2p, q)$, Pascal cancellation collapses the alternating prefix sum to a single boundary binomial coefficient:*
   $$A_N(B) := \sum_{k=1}^{B} (-1)^{k-1}\binom{N}{k} = 1 - (-1)^B \binom{N-1}{B} \equiv q \pmod N.$$
3. *The public $O(n)$-element pool $\mathcal{B}(N) = \{ \min(2^{j+1}, 2\lfloor(\lfloor\sqrt{N}\rfloor + 1)/2\rfloor) : 0 \le j \le \lfloor\log_2 N\rfloor \}$ depends solely on $N$ and always contains an even $B = 2b \in [p, \min(2p, q))$, for which $\gcd\bigl(((N-1)/2)^{\underline{b}}, N\bigr) = p$.*

### 3.2 Branch-Free Lagrange Binary Digit Selector Descent

Initialize $(a_0, L_0) = (2^{-1} \bmod N, B/2)$ for $B \in \mathcal{B}(N)$. On a separating root ($p \le B < \min(2p, q)$), modulo $p$ the progression $a_0 + i$ ($0 \le i < L_0$) has a unique zero at $i_* = \frac{p-1}{2} < L_0 < p$, while modulo $q$ no term vanishes because $L_0 \le \frac{q-1}{2}$.

**Theorem 3.2 ([Proved; interpolation core in `NormalizedProgressionSelector`; code in `code/binomial_selector.py`]).** *Let $(a, L)$ be separating modulo $r \in \{p, q\}$ with unique zero $0 \le i_* < \ell := 2\lfloor L/2\rfloor < p$. Define:*
$$S_\ell(a) := \sum_{k=0}^{\ell - 1} (-2)^k \binom{-a}{k} \pmod N.$$
1. *Modulo $r$, $\binom{-a}{k} \equiv \binom{i_*}{k}$ vanishes for $i_* < k < \ell$, so $S_\ell(a) \equiv \sum_{k=0}^{i_*} (-2)^k \binom{i_*}{k} = (1 - 2)^{i_*} = (-1)^{i_*} \pmod r$.*
2. *Testing $\gcd(S_\ell(a) \mp 1, N)$ either splits $N$ immediately or forces $S_\ell(a) \equiv (-1)^b \pmod N$ globally for a unique bit $b = i_* \bmod 2 \in \{0, 1\}$, yielding the single continuing child $((a + b)2^{-1} \bmod N, \ell/2)$ with zero branching.*
3. *Writing $y_j = j! \sum_{k=0}^{j} (-2)^k \binom{-a}{k}$ ($y_{-1} = 0, y_0 = 1$), $S_\ell(a) = y_{\ell-1}/(\ell - 1)! \bmod N$ is computed by the division-free $3\times 3$ recurrence:*
   $$\begin{pmatrix} y_{j+1} \\ y_j \\ (j+1)! \end{pmatrix} = \begin{pmatrix} 3j + 2a + 1 & -2j(j+a) & 0 \\ 1 & 0 & 0 \\ 0 & 0 & j + 1 \end{pmatrix} \begin{pmatrix} y_j \\ y_{j-1} \\ j! \end{pmatrix}, \qquad 0 \le j \le \ell - 2.$$

Evaluating this polynomial matrix product in blocks of $\lceil\sqrt{\ell}\rceil$ takes $\widetilde{O}(\sqrt{\ell}) = \widetilde{O}(N^{1/4})$ ring operations; compressing it to $\mathrm{poly}(\log \ell)$ modulo composite $N$ is the classical Strassen–Shamir factorial barrier.

---

## 4. Route III: Rational-Polygon Quadratic Gauss Sums and Gaussian Masks

With $T = 2^n > N$ and $D = T^2 - 1$, character orthogonality writes $[p \in I] = \frac{1}{D}\sum_{\tau \bmod D} e^{-2\pi i \tau N/D} \sum_{P \in I, Q < T} e^{2\pi i \tau PQ / D}$.

- **Multiscale Rational Gaussian Windows (`FiniteMaskProductError`, `code/gaussian_polygons.py`):** Telescoping smoothed error-function windows $W_s(x) = \frac{1}{s}\int_{l-1/2}^{h+1/2} e^{-\pi(x-u)^2/s^2}\,du$ across dyadic scales $s_j = 2^j s_0$ and applying rational Lagrange quadrature produces a $\mathrm{poly}(\mathcal{L}+b)$-term sum of rational Gaussians $g(x) = \sum_\nu (u_\nu x + v_\nu) e^{-\pi\gamma_\nu(x-\mu_\nu)^2}$ satisfying $\sum_{x\in\mathbb{Z}} \lvert g(x) - [l \le x \le h]\rvert \le 2^{-b}$.
- **Deterministic $\mathrm{poly}(\mathcal{L}+b)$ Polygon Quadratic Sums:** Triangulating any bounded convex rational polygon $\mathcal{P} \subseteq \mathbb{R}^2$, multiplying coordinate and facet Gaussian masks, and reducing the resulting 2D complex period $\tau \in \mathcal{H}_2$ via Kieffer's symplectic genus-two algorithm evaluates $\sum_{x \in \mathcal{P}\cap\mathbb{Z}^2} e^{2\pi i Q(x)}$ ($\deg Q \le 2$) to error $2^{-b}$ in deterministic $\mathrm{poly}(\mathcal{L}+b)$ bit work.
- **Squared-Product Gaussian Target:** For $\kappa = n + 4$ and $I \subseteq [2, \lfloor\sqrt{N}\rfloor]$,
  $$H_N(I) := \sum_{P \in I}\sum_{Q=1}^{2^n-1} e^{-\pi\kappa(PQ - N)^2} \quad\Longrightarrow\quad 0 \le H_N(I) - [p \in I] < 2^{2n} e^{-\pi(n+4)} < \frac{1}{16}.$$
  Rounding $H_N(I)$ within error $1/8$ gives $[p \in I]$, but $(PQ - N)^2$ is quartic (just as $\tau PQ$ with variable $\tau$ is cubic), stepping outside the degree-2 theta regime.

---

## 5. Route IV: Parity Isolation, $\mathbb{Z}/R^2\mathbb{Z}$ Jets, and Layered Permanents

1. **Two-Pin Parity Recovery ([Lean: `TwoPointIsolation`], `code/parity_and_tensors.py`):** Because $(p, q)$ and $(q, p)$ differ in at least one first-factor bit $i_{\mathrm{iso}}$, scanning unary pins $\{d_i = 1\}$ finds parity $1$ in $\le n$ queries, and $n - 1$ two-bit pins $\{d_{i_{\mathrm{iso}}} = 1, d_j = 1\}$ recover every remaining bit of that unique factor ($\le 2n - 1$ parity queries total).
2. **Single $\mathbb{Z}/R^2\mathbb{Z}$ Contraction ([Lean: `SquareZeroMarkedMoment`]):** Partitioning the bits of $d$ into disjoint groups $\gamma$ ($d = \sum_\gamma d_\gamma$) and weighting valid local states by $(1 + R d_\gamma) \bmod R^2$ ($R = 2^{n+3}$) yields $\sum_{d\mid N} \prod_\gamma (1 + R d_\gamma) \equiv 4 + R(1 + N + p + q) \pmod{R^2}$, recovering $p + q = \lfloor (V \bmod R^2)/R \rfloor - N - 1$ in one contraction.
3. **Layered Permanent Reduction (`code/parity_and_tensors.py`):** For $A_0, \dots, A_{L-1} \in \mathbb{Q}_{\ge 0}^{r\times r}$ and $|U| = |V| = k$, the compound-matrix entry $(P_k(A_{L-1})\cdots P_k(A_0))_{V,U}$ equals $\operatorname{per}(M)$ for an explicit $r(L+1)\times r(L+1)$ matrix $M$ with layer-to-layer blocks $A_i^{\mathsf T}$, self-loops outside $(L, V)$, and fixed closing edges $(L, v) \to (0, \phi(v))$. When promised to lie in $\{0, 1\}$, positivity is decided deterministically in $O(r^3 L^3)$ steps via bipartite matching.

---

## 6. Route V: Order Guards, Close-Prime Search, and Drift Potentials

- **Close-Prime $p + q$ Search ([Lean: `WeightedSumSearch`], `code/close_prime_search.py`):** Baby-step/giant-step search for $S = p + q \ge \lceil\sqrt{4N}\rceil$ using $x^{N+1-S} \equiv 1 \pmod N$ pre-filters bases via $\gcd(x^i - 1, N)$ ($1 \le i < m$). Exactly $1 + \sum_{d\mid\gcd(p-1,q-1),\, d<m} \varphi(d)^2 \le N/2$ residues in $\mathbb{Z}/N\mathbb{Z}$ are rejected, yielding expected $\widetilde{O}(1 + (q - p)/N^{1/4})$ group operations.
- **Harmonic Potential Bounds ([Lean: `HarmonicMassPotential`, `CostTruncation`]):** Formalizes stopping-time and potential bounds showing that if conditional expected step cost is at most $A(n)$ times expected fractional candidate-mass loss along visited histories, total expected work is $O(n A(n))$ without step-to-step independence.

---

## 7. Proved Obstructions and Open Problems

The repository formally proves why direct instantiations of each route hit exponential walls (`code/obstructions.py`):
- **Coarse collar trees:** Every wide cap ($\ge 16\sqrt{A}$ on $A > \sqrt{N}/8$) retains an odd-source $2\times 2$ integer rectangle, forcing $\Omega(N^{1/4})$ leaves on completed false roots.
- **Polynomial grid covers (`GridPolynomialCover.lean`):** Covering $X \times Y \subseteq \mathbb{F}^2$ by zero sets of nonzero polynomials of degree $\le d_i$ requires $\sum_i d_i \ge \min(\lvert X\rvert, \lvert Y\rvert)$, forcing $> \sqrt{N}/(2048 D)$ degree-$D$ pieces on coarse balanced roots.
- **Carry-cut tensor rank (`AnchoredCarryBitCut.lean`):** Interleaved $t$-bit anchored multiplication cuts contain an exact $2^t \times 2^t$ diagonal identity minor ($2^{t-1}$ with leading-bit guards).
- **Non-stability & Fourier variance (`FourierImportance.lean`):** The multiplication gate $1 + x + y + xyz$ vanishes at $z = 2, x = y = (-1+i)/2$ ($\Im > 0$) and bit-copying $x_0 y_0 + x_1 y_1$ vanishes at $x_0 = y_0 = 1+i, x_1 = y_1 = -1+i$ ($\Im > 0$), ruling out gate-by-gate real-stable compilation; broad-box single-frequency Fourier importance sampling has variance $\ge 2^{\Omega(\sqrt{n})}$.

### Three Distilled Open Problems
Any one of the following would suffice for expected or deterministic $\mathrm{poly}(n)$ classical factoring via the reductions proved above:
1. **Truncated Binomial Sign:** Compute $\delta \equiv (-1)^{i_*} \pmod p$ from $S_\ell(c\cdot 2^{-(t+1)}) = \sum_{k<\ell} (-2)^k \binom{-a}{k} \bmod N$ ($\ell < p$) in expected $\mathrm{poly}(n)$ bit work, beating $\widetilde{O}(\sqrt{\ell})$.
2. **Quartic Defect Gaussian:** Approximate $H_N(I) = \sum_{P\in I}\sum_{Q=1}^{2^n-1} e^{-\pi(n+4)(PQ - N)^2}$ to additive error $< 1/8$ in expected $\mathrm{poly}(n)$ bit work.
3. **Global Positive Compound Word:** Compile $(N, I)$ in $\mathrm{poly}(n)$ bit work into $A_0, \dots, A_{L-1} \in \mathbb{Q}_{\ge 0}^{r\times r}$ ($r, L \le \mathrm{poly}(n)$) with $(P_k(A_{L-1})\cdots P_k(A_0))_{V,U} = [p \in I]$.
