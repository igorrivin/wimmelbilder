# Compact-exponent square-kernel readout and a degree-32 prime cutoff

The [supplied-element square-kernel reader](polynomial-number-field-square-kernel.md)
computes the binary square-product kernel of explicit field elements
$`a_1,\ldots,a_M\in K^\times`$ in deterministic polynomial bit time.
However, multi-round ideal probes and certified recombinations in
[finite-quotient ideal probes](finite-quotient-ideal-probes.md#5-norm-invoice-and-reusable-retained-state)
and [certified block reduction](certified-block-ideal-reduction.md#4-preserve-the-original-root-and-the-same-field)
maintain their cochains and retained square generators as multiplicative
straight-line expressions or compact power products


$$
\gamma_r=\prod_{i=1}^M a_i^{e_{r,i}},
\qquad e_{r,i}\in\mathbb Z,
\qquad 1\le r\le k,
$$


whose integer exponents $`e_{r,i}`$ have polynomial *bit length* (so
$`|e_{r,i}|`$ may be as large as $`2^{\mathrm{poly}(n)}`$). Expanding
$`\gamma_r`$ in the power basis of $`K=\mathbb Q(\alpha)`$ can require
exponentially many bits, which previously prevented passing multi-round
or high-exponent cochains into the global square-kernel reader.

This note resolves that bottleneck completely and simultaneously sharpens
the separating-prime bound of the underlying reader:

1. **Degree-32 separating-prime cutoff:** Replacing $`B=64\Lambda`$,
   $`X=B^{64}`$ in [equation (2) of the reader](polynomial-number-field-square-kernel.md)
   by


$$
K=512\Lambda,\qquad X=K^{32}=(512\Lambda)^{32}
$$


   preserves both exact integer powers $`X^{31/32}=K^{31}`$ and
   $`\sqrt X=K^{16}`$, satisfies the smoothed zero-free error inequality
   with strict margin $`\frac{642}{8192}X<\frac1{12}X`$ for every real
   $`\Lambda\ge1`$, and cuts the upper bound on the number of potential
   character rows from $`O(d\Lambda^{64})`$ to $`O(d\Lambda^{32})`$.
   Actual deterministic prime and root enumeration remains polynomial;
   this row count is not a linear-time root-enumeration claim.
2. **Unexpanded compact square-kernel basis:** Reducing $`E_{\rm exp}=(e_{r,i})`$
   modulo two to $`\bar E\in\mathbb F_2^{k\times M}`$ identifies the
   global square kernel of $`\gamma_1,\ldots,\gamma_k`$ in
   $`K^\times/K^{\times 2}`$ with $`\ker_{\mathbb F_2}(C_X\bar E^\top)`$,
   computed using the character matrix $`C_X`$ of the **unexpanded**
   polynomial-height base atoms $`a_1,\ldots,a_M`$ alone.
3. **Non-maximal order Dedekind-trace modular root readout:** For every
   kernel vector $`c\in\lbrace 0,1\rbrace ^k`$, writing
   $`\sum_{r=1}^k c_r e_{r,i}=2z_i(c)+b_i(c)`$ with $`b_i(c)\in\lbrace 0,1\rbrace `$
   produces a **nonnegative** 0–1 exponent vector $`b(c)`$ even when
   $`e_{r,i}<0`$. Clearing only the base denominators $`q_i`$ on
   $`b_i(c)=1`$ yields an algebraic integer square
   $`\eta_c(\alpha)\in\mathbb Z[\alpha]\cap K^{\times 2}`$ of polynomial
   bit length independent of $`E_{\rm exp}`$. Its global square root
   $`y_c\in\mathcal O_K`$ gives an **integer** Dedekind trace polynomial


$$
S_c(T)=\mathrm{Tr}_{K/\mathbb Q}\left(y_c\frac{f(T)-f(\alpha)}{T-\alpha}\right)\in\mathbb Z[T]
$$


   satisfying $`S_c(T)^2\equiv f'(T)^2\eta_c(T)\pmod{f(T)}`$ in
   $`\mathbb Z[T]`$ — even when the monogenic order $`\mathbb Z[\alpha]`$
   is non-maximal and its conductor or $`\mathrm{disc}(f)`$ shares
   factors with $`N`$. Combining $`S_c(g)`$ with binary modular
   exponentiation by $`z_i(c)`$ in $`(\mathbb Z/N\mathbb Z)^\times`$
   extracts the exact modular square root in deterministic polynomial bit
   work without ever expanding $`\gamma_r`$.

This is an algorithmic backend improvement: it makes arbitrary
polynomial-bit compact multiplicative outputs legible to the polynomial
square-kernel reader and modular root extractor, without asserting a
useful-relation frequency on its own.

---

## 1. Input model and straight-line exponent accumulation

Supply a monic irreducible polynomial $`f\in\mathbb Z[T]`$ of degree
$`d\ge1`$, put $`K=\mathbb Q[T]/(f(T))=\mathbb Q(\alpha)`$, and supply
nonzero base atoms


$$
a_i=\frac{p_i(\alpha)}{q_i},\qquad
p_i\in\mathbb Z[T]\setminus\lbrace 0\rbrace ,\quad \deg p_i<d,\quad q_i\in\mathbb Z_{>0},
\qquad 1\le i\le M.
$$


Let $`L`$ bound the total written bit length of $`f`$ and
$`(p_i,q_i)_{i=1}^M`$, together with $`d+M+k+1`$.
Write $`H_f=\max(2,\lVert f\rVert_1)`$ for the coefficient-norm bound.

The compact elements $`\gamma_1,\ldots,\gamma_k\in K^\times`$ may be
supplied either directly by an integer exponent matrix
$`E_{\rm exp}=(e_{r,i})\in\mathbb Z^{k\times M}`$:


$$
\gamma_r=\prod_{i=1}^M a_i^{e_{r,i}}\qquad(1\le r\le k),
$$


or by an acyclic multiplicative straight-line program (DAG) of $`W`$
nodes starting from the $`M`$ input atoms $`a_1,\ldots,a_M`$, where each
internal node applies one of:

- binary multiplication $`g_u\cdot g_v`$,
- inversion $`g_u^{-1}`$, or
- integer powering $`g_u^m`$ ($`m\in\mathbb Z`$).

In the DAG presentation, assign each node $`v`$ its exact exponent vector
$`\mathbf e(v)\in\mathbb Z^M`$ by topological dynamic programming:
$`\mathbf e(a_i)`$ is the $`i`$-th standard basis vector,
$`\mathbf e(g_u\cdot g_v)=\mathbf e(g_u)+\mathbf e(g_v)`$,
$`\mathbf e(g_u^{-1})=-\mathbf e(g_u)`$, and
$`\mathbf e(g_u^m)=m \mathbf e(g_u)`$. If the product of
$`\max(2,|m|)`$ over the powering gates (and factor $`2`$ per binary
multiplication gate) is at most $`2^{B_{\rm dag}}`$ with
$`B_{\rm dag}=\mathrm{poly}(n)`$, then every coordinate of every node
vector satisfies $`|\mathbf e(v)_i|\le 2^{B_{\rm dag}}`$ and topological
accumulation computes $`E_{\rm exp}\in\mathbb Z^{k\times M}`$ in
$`O(W M B_{\rm dag}^2)`$ deterministic bit work. In particular, the
$`\le\lfloor\log_2 S_0\rfloor`$ halving rounds of
[certified block reduction](certified-block-ideal-reduction.md#5-a-bounded-adaptive-reduction-loop)
and the straight-line cochain updates
$`c_{t+1}=\beta_t/(c_t\eta_0)`$ of
[finite-quotient ideal probes](finite-quotient-ideal-probes.md#5-norm-invoice-and-reusable-retained-state)
have polynomial $`B_{\rm exp}:=1+\sum_{r,i}\mathrm{bitlength}(|e_{r,i}|)`$.

---

## 2. Halving the separating-prime cutoff to degree 32

Retain the two positive determinant integers computed from the base
atoms alone (independent of $`E_{\rm exp}`$):


$$
M_{\rm disc}=|\mathrm{disc}(f)|^2 4^d
  \prod_{i=1}^M |N_{K/\mathbb Q}(p_i(\alpha))|
  \prod_{i=1}^M q_i^d,
\qquad
Q_{\rm ram}=\left|2 \mathrm{disc}(f)
  \prod_{i=1}^M q_i\prod_{i=1}^M N_{K/\mathbb Q}(p_i(\alpha))\right|,
$$


and set


$$
\Lambda=2d+\lceil\log_2 M_{\rm disc}\rceil+\lceil\log_2 Q_{\rm ram}\rceil+2\ge4.
$$


As proved in
[the supplied-element reader](polynomial-number-field-square-kernel.md)
and [its smoothed explicit-formula proof](smoothed-prime-ideal-estimate.md)
from [Cureton–Thorner, Theorem 1.1](https://hexagonmath.org/pdf/2610.00200v2)
($`\zeta_F(s)\ne0`$ for $`\Re s>31/32`$, $`s\ne1`$), for every nonsquare
0–1 subset product $`\gamma=\prod_{i=1}^M a_i^{b_i}`$ ($`b_i\in\lbrace 0,1\rbrace `$)
and $`E=K(\sqrt\eta)`$ with $`\eta=\prod_{b_i=1}(q_i p_i(\alpha))`$,
the unramified degree-one inert prime sum above rational primes
$`\sqrt x<p\le x`$ with $`p\nmid Q_{\rm ram}`$ is at least


$$
\frac{x}{12}
-\Bigl(40\Lambda x^{31/32}+\Lambda^2\log x+\Lambda\sqrt x\log x\Bigr)
\qquad(x\ge2).
$$


**Proposition 2.1 (Degree-32 prime cutoff).** *For every real
$`\Lambda\ge1`$, set*


$$
K=512\Lambda,\qquad X=K^{32}=(512\Lambda)^{32}.
$$


*Then $`\log X<32K`$ and*


$$
40\Lambda X^{31/32}+\Lambda^2\log X+\Lambda\sqrt X\log X
<40\Lambda K^{31}+32\Lambda^2 K+32\Lambda K^{17}
\le\frac{642}{8192}X<\frac{X}{12}.
$$


*Proof.* Since $`K\ge512>1`$ and $`\log u\le u-1<u`$ for all $`u>0`$,
$`\log X=32\log K<32K`$. Also $`X^{31/32}=K^{31}`$ and
$`\sqrt X=K^{16}`$ are exact powers of $`K`$. Substituting
$`\Lambda=K/512`$ into the three upper terms gives:

1. $`40\Lambda K^{31}=40(K/512)K^{31}=\frac{5}{64}K^{32}=\frac{640}{8192}X`$;
2. $`32\Lambda^2 K=32(K/512)^2 K=\frac{1}{8192}K^3\le\frac{1}{8192}K^{32}=\frac{1}{8192}X`$,
   since $`K\ge512\ge1`$;
3. $`32\Lambda K^{17}=32(K/512)K^{17}=\frac{1}{16}K^{18}`$. Because
   $`K\ge512`$, $`K^{14}\ge 512^{14}\ge512`$, so
   $`\frac{1}{16}K^{18}\le\frac{1}{16\cdot512}K^{32}=\frac{1}{8192}X`$.

Summing the three bounds yields
$`\frac{640+1+1}{8192}X=\frac{642}{8192}X<\frac{1}{12}X`$ because
$`642\cdot12=7704<8192`$. $`\square`$

*(Remark: In the previous bound $`B=64\Lambda`$, $`X=B^{64}`$, choosing
exponent $`64`$ made $`X^{1/32}=B^2=4096\Lambda^2`$ quadratic in
$`\Lambda`$. Because $`32`$ is already divisible by both $`32`$ and $`2`$,
$`X=(512\Lambda)^{32}`$ keeps both fractional powers polynomial in $`K`$
while halving the degree of $`X`$ in $`\Lambda`$ from $`64`$ to $`32`$.)*

---

## 3. Exact parity reduction of the compact square kernel

Form the binary character matrix $`C_X`$ exactly as in
[the supplied-element reader](polynomial-number-field-square-kernel.md#the-finite-matrix-and-exact-roots),
using Proposition 2.1's cutoff $`X=(512\Lambda)^{32}`$: its columns are
indexed by $`1\le i\le M`$, its rows are indexed by pairs $`(p,r)`$ with
$`p\le X`$ an odd prime not dividing $`Q_{\rm ram}`$ and
$`r\in\mathbb F_p`$ satisfying $`f(r)=0`$, and entry $`c_{(p,r),i}\in\mathbb F_2`$
is $`0`$ if $`p_i(r)q_i^{-1}\in\mathbb F_p^{\times 2}`$ and $`1`$
otherwise. By Proposition 2.1 and the separating-prime argument,


$$
\ker_{\mathbb F_2}(C_X)
=V_{\rm base}
:=\left\lbrace b\in\mathbb F_2^M:
  \prod_{i=1}^M a_i^{\tilde b_i}\in K^{\times 2}\right\rbrace,
$$


where $`\tilde b_i\in\lbrace 0,1\rbrace `$ lifts $`b_i\in\mathbb F_2`$.

Now reduce the integer exponent matrix $`E_{\rm exp}=(e_{r,i})\in\mathbb Z^{k\times M}`$
entrywise modulo two to $`\bar E=(\bar e_{r,i})\in\mathbb F_2^{k\times M}`$,
where $`e_{r,i}=2u_{r,i}+\tilde e_{r,i}`$ with $`u_{r,i}\in\mathbb Z`$
and $`\tilde e_{r,i}\in\lbrace 0,1\rbrace `$.

**Theorem 3.1 (Unexpanded compact square-kernel characterization).**
*For every binary vector $`c\in\mathbb F_2^k`$ with $`0`$–$`1`$ lift
$`\tilde c\in\lbrace 0,1\rbrace ^k`$, write*


$$
w_i(c)=\sum_{r=1}^k \tilde c_r e_{r,i}\in\mathbb Z,
\qquad
w_i(c)=2z_i(c)+b_i(c),
\qquad
z_i(c)=\lfloor w_i(c)/2\rfloor\in\mathbb Z,\quad b_i(c)=w_i(c)\bmod2\in\lbrace 0,1\rbrace .
$$


*Then in $`K^\times`$,*


$$
\prod_{r=1}^k \gamma_r^{\tilde c_r}
=\left(\prod_{i=1}^M a_i^{z_i(c)}\right)^2
 \cdot\prod_{i=1}^M a_i^{b_i(c)},
$$


*the residue vector $`(b_1(c),\ldots,b_M(c))\bmod 2`$ equals $`c\bar E\in\mathbb F_2^M`$,
and consequently*


$$
V_{\rm compact}
:=\left\lbrace c\in\mathbb F_2^k:
  \prod_{r=1}^k\gamma_r^{\tilde c_r}\in K^{\times 2}\right\rbrace
=\ker_{\mathbb F_2}\bigl(C_X\bar E^\top\bigr).
$$


*Proof.* Interchanging the finite products in the commutative group
$`K^\times`$ gives


$$
\prod_{r=1}^k \gamma_r^{\tilde c_r}
=\prod_{r=1}^k\prod_{i=1}^M a_i^{\tilde c_r e_{r,i}}
=\prod_{i=1}^M a_i^{\sum_{r=1}^k \tilde c_r e_{r,i}}
=\prod_{i=1}^M a_i^{2z_i(c)+b_i(c)}
=\left(\prod_{i=1}^M a_i^{z_i(c)}\right)^2
 \cdot\prod_{i=1}^M a_i^{b_i(c)}.
$$


Since $`\prod_{i=1}^M a_i^{z_i(c)}\in K^\times`$, its square lies in
$`K^{\times 2}`$, so the left-hand side lies in $`K^{\times 2}`$ if and
only if $`\prod_{i=1}^M a_i^{b_i(c)}\in K^{\times 2}`$. Modulo two,
$`b_i(c)\equiv\sum_{r=1}^k \tilde c_r e_{r,i}\equiv\sum_{r=1}^k c_r\bar e_{r,i}\pmod2`$,
so the $`\mathbb F_2`$-vector of $`b(c)`$ is $`c\bar E`$. Therefore
$`\prod_{i=1}^M a_i^{b_i(c)}\in K^{\times 2}`$ holds if and only if
$`c\bar E\in V_{\rm base}=\ker_{\mathbb F_2}(C_X)`$, which is
$`C_X\bar E^\top c^\top=0`$. $`\square`$

Note that $`C_X`$ has at most $`dX`$ rows and $`M`$ columns, so the
matrix product $`C_X\bar E^\top`$ (or even better, reducing $`C_X`$ to
an $`\mathbb F_2`$-row basis of at most $`M`$ rows first, then
multiplying an $`(\le M)\times M`$ matrix by $`\bar E^\top`$!) takes
$`O(d X M^2 + M^2 k)`$ bit operations, completely independent of the
magnitude of the integer exponents $`e_{r,i}`$.

---

## 4. Dedekind-trace root extraction in non-maximal monogenic orders

Computing a basis of $`V_{\rm compact}=\ker_{\mathbb F_2}(C_X\bar E^\top)`$
supplies at most $`k`$ binary vectors $`c`$. In factoring applications,
we must also evaluate a genuine global square root $`\beta_c\in K^\times`$
of $`\prod_{r=1}^k\gamma_r^{\tilde c_r}`$ under a public ring
homomorphism $`\mathbb Z[\alpha]\to\mathbb Z/N\mathbb Z`$,
$`\alpha\mapsto g\pmod N`$, **without**:

1. expanding $`\prod_{i=1}^M a_i^{z_i(c)}`$ in $`K`$ (whose coefficients
   have $`\Theta(2^{B_{\rm exp}})`$ bits), or
2. inverting $`\mathrm{disc}(f)`$ or the index
   $`[\mathcal O_K:\mathbb Z[\alpha]]`$ modulo $`N`$ (which need not be
   coprime to $`N`$).

The key observation is that Euclidean division by $`2`$ always produces
$`b_i(c)\in\lbrace 0,1\rbrace `$ **nonnegative**, even when $`w_i(c)<0`$.

Fix $`c\in V_{\rm compact}`$ and keep $`w_i=w_i(c)`$, $`z_i=z_i(c)`$,
$`b_i=b_i(c)\in\lbrace 0,1\rbrace `$. Define the positive integer and integer
polynomial


$$
q_c:=\prod_{b_i=1} q_i\in\mathbb Z_{>0},
\qquad
\eta_c(T):=\prod_{b_i=1}\bigl(q_i p_i(T)\bigr)\in\mathbb Z[T].
$$


*(When the base atoms are already integral elements of $`\mathbb Z[\alpha]`$,
$`q_i=1`$ for all $`i`$ and $`q_c=1`$.)*

In $`K^\times`$,


$$
\eta_c(\alpha)
=\prod_{b_i=1}\bigl(q_i^2 a_i\bigr)
=q_c^2\prod_{i=1}^M a_i^{b_i}\in\mathbb Z[\alpha]\cap K^{\times 2}.
$$


Because $`\eta_c`$ is a product of at most $`M`$ polynomials of degree
below $`d`$, reducing modulo $`f(T)`$ after each multiplication acquires
$`\bar\eta_c(T)=\eta_c(T)\bmod f(T)\in\mathbb Z[T]`$ of bit length
$`\mathrm{poly}(L)`$ — **independent of $`B_{\rm exp}`$**. For example,
coefficient growth is bounded by multiplying the base coefficient norms
and using $`(1+\lVert f\rVert _1)^{M(d-1)}`$ as a bound for reducing the powers
of $`\alpha`$ that occur. Factoring
$`Y^2-\bar\eta_c(\alpha)\in K[Y]`$ by
[A. K. Lenstra's deterministic polynomial-time algorithm](https://ir.cwi.nl/pub/2541/2541D.pdf)
acquires an exact power-basis element


$$
y_c=\sum_{\ell=0}^{d-1} u_\ell\alpha^\ell\in K^\times
\quad(u_\ell\in\mathbb Q),
\qquad y_c^2=\eta_c(\alpha).
$$


Now write $`f(T)=\sum_{m=0}^d f_m T^m`$ ($`f_d=1`$) and consider the
divided-difference polynomial in $`\mathbb Z[\alpha][T]`$:


$$
\Delta_f(T,\alpha)
:=\frac{f(T)-f(\alpha)}{T-\alpha}
=\sum_{j=0}^{d-1}\left(\sum_{m=j+1}^d f_m\alpha^{m-1-j}\right)T^j.
$$


Define the Dedekind trace polynomial


$$
S_c(T)
:=\mathrm{Tr}_{K/\mathbb Q}\bigl(y_c \Delta_f(T,\alpha)\bigr)
=\sum_{j=0}^{d-1}\left(\sum_{m=j+1}^d f_m
  \mathrm{Tr}_{K/\mathbb Q}(y_c\alpha^{m-1-j})\right)T^j.
$$


**Theorem 4.1 (Integrality, polynomial congruence, and modular square-root readout).**

1. *Every trace $`t_s:=\mathrm{Tr}_{K/\mathbb Q}(y_c\alpha^s)`$
   ($`0\le s<d`$) is a rational integer, computed exactly by
   $`t_s=\sum_{\ell=0}^{d-1} u_\ell\mathrm{Tr}_{K/\mathbb Q}(\alpha^{\ell+s})`$,
   and $`S_c(T)\in\mathbb Z[T]`$ has degree below $`d`$ and coefficient
   bit length polynomial in $`L`$, independently of $`B_{\rm exp}`$.*
2. *In $`K`$, $`S_c(\alpha)=f'(\alpha) y_c`$. Moreover, there exists an
   **integer** polynomial $`Q_c(T)\in\mathbb Z[T]`$ such that identically
   in $`\mathbb Z[T]`$:*


$$
S_c(T)^2 - f'(T)^2\eta_c(T) = f(T) Q_c(T).
$$


3. *Let $`N\ge2`$ be any integer and $`g\in\mathbb Z/N\mathbb Z`$ satisfy
   $`f(g)=0`$ in $`\mathbb Z/N\mathbb Z`$. Suppose $`f'(g)`$, $`q_i`$,
   and $`p_i(g)`$ ($`1\le i\le M`$) are units in $`\mathbb Z/N\mathbb Z`$,
   and define $`\gamma_r(g):=\prod_{i=1}^M(p_i(g)q_i^{-1})^{e_{r,i}}\in(\mathbb Z/N\mathbb Z)^\times`$.
   Then the element*


$$
r_c:=S_c(g)\cdot\bigl(q_c f'(g)\bigr)^{-1}\cdot\prod_{i=1}^M\bigl(p_i(g)q_i^{-1}\bigr)^{z_i(c)}\in(\mathbb Z/N\mathbb Z)^\times
$$


   *satisfies*


$$
r_c^2 = \prod_{r=1}^k \gamma_r(g)^{\tilde c_r}\qquad\text{in }\mathbb Z/N\mathbb Z.
$$


*Proof.*
(1) Since $`\alpha`$ is a root of monic $`f\in\mathbb Z[T]`$,
$`\eta_c(\alpha)\in\mathbb Z[\alpha]`$ is integral over $`\mathbb Z`$.
Since $`y_c\in K`$ satisfies the monic equation $`y_c^2-\eta_c(\alpha)=0`$,
$`y_c`$ is integral over $`\mathbb Z`$ (i.e. $`y_c\in\mathcal O_K`$),
and hence $`y_c\alpha^s\in\mathcal O_K`$ for every $`s\ge0`$. The trace
from $`K`$ to $`\mathbb Q`$ of any algebraic integer lies in
$`\mathbb Z`$, so $`t_s\in\mathbb Z`$ and $`S_c(T)\in\mathbb Z[T]`$.
For the height bound, let $`\sigma_1,\ldots,\sigma_d:K\hookrightarrow\mathbb C`$
be the complex embeddings of $`K`$. By Cauchy's root bound
$`|\sigma_\nu(\alpha)|\le 1+\lVert f\rVert _\infty\le H_f`$,
$`|\sigma_\nu(\eta_c(\alpha))|\le\prod_{b_i=1}(q_i\lVert p_i\rVert _1 H_f^{d-1})`$,
hence $`|\sigma_\nu(y_c)|=\sqrt{|\sigma_\nu(\eta_c(\alpha))|}`$ has
logarithm at most $`\Psi/2`$, where


$$
\Psi=\sum_{b_i=1}\bigl(\log q_i+\log\lVert p_i\rVert _1+(d-1)\log H_f\bigr).
$$


Therefore $`|t_s|\le d H_f^s\max_\nu|\sigma_\nu(y_c)|`$,
and the coefficients of $`S_c(T)`$ have bit length
$`O(1+\Psi+d\log H_f+\log d+\log\lVert f\rVert _1)=\mathrm{poly}(L)`$.
The bound is polynomial rather than linear in total input length when
the field degree also grows.

(2) Fix $`\sigma_1(\alpha)=\alpha`$; because $`f`$ is irreducible over
$`\mathbb Q`$, $`\sigma_1(\alpha),\ldots,\sigma_d(\alpha)`$ are distinct
roots of $`f`$ in $`\overline{\mathbb Q}`$. In $`\overline{\mathbb Q}[T]`$,


$$
S_c(T)=\sum_{\nu=1}^d \sigma_\nu(y_c) \frac{f(T)-f(\sigma_\nu(\alpha))}{T-\sigma_\nu(\alpha)}.
$$


Evaluating this polynomial identity at $`T=\alpha=\sigma_1(\alpha)`$,
every term with $`\nu\ge2`$ has numerator
$`f(\alpha)-f(\sigma_\nu(\alpha))=0-0=0`$ and nonzero denominator
$`\alpha-\sigma_\nu(\alpha)\ne0`$, whereas the $`\nu=1`$ quotient
polynomial $`(f(T)-f(\alpha))/(T-\alpha)`$ evaluates at $`T=\alpha`$ to
the formal derivative $`f'(\alpha)`$. Thus $`S_c(\alpha)=f'(\alpha)y_c`$
in $`K`$. Squaring in $`K`$ gives


$$
S_c(\alpha)^2 = f'(\alpha)^2 y_c^2 = f'(\alpha)^2 \eta_c(\alpha).
$$


Hence the **integer** polynomial
$`D_c(T):=S_c(T)^2-f'(T)^2\eta_c(T)\in\mathbb Z[T]`$ maps to $`0`$ in
$`K=\mathbb Q[T]/(f(T))`$, so $`f(T)`$ divides $`D_c(T)`$ in
$`\mathbb Q[T]`$. Because $`f(T)\in\mathbb Z[T]`$ is **monic**,
Euclidean division of $`D_c(T)`$ by $`f(T)`$ uses only ring operations
in $`\mathbb Z`$; uniqueness of quotient and remainder over $`\mathbb Q[T]`$
shows that the remainder is $`0`$ and the quotient $`Q_c(T)`$ lies in
$`\mathbb Z[T]`$.

(3) Reduce the identity $`S_c(T)^2-f'(T)^2\eta_c(T)=f(T)Q_c(T)`$ under
the ring homomorphism $`\mathbb Z[T]\to\mathbb Z/N\mathbb Z`$,
$`T\mapsto g`$. Since $`f(g)=0`$, we obtain in $`\mathbb Z/N\mathbb Z`$:


$$
S_c(g)^2 = f'(g)^2\eta_c(g)
= f'(g)^2 q_c^2 \prod_{i=1}^M \bigl(p_i(g)q_i^{-1}\bigr)^{b_i(c)},
$$


using $`\prod_{b_i(c)=1}(q_i p_i(g))=q_c^2\prod_{b_i(c)=1}(p_i(g)q_i^{-1})`$.
Multiplying by $`\bigl(q_c f'(g)\bigr)^{-2}\prod_{i=1}^M(p_i(g)q_i^{-1})^{2z_i(c)}`$
in $`(\mathbb Z/N\mathbb Z)^\times`$ gives


$$
r_c^2
=\left(\prod_{i=1}^M\bigl(p_i(g)q_i^{-1}\bigr)^{b_i(c)}\right)
 \left(\prod_{i=1}^M\bigl(p_i(g)q_i^{-1}\bigr)^{2z_i(c)}\right)
=\prod_{i=1}^M\bigl(p_i(g)q_i^{-1}\bigr)^{2z_i(c)+b_i(c)}
=\prod_{i=1}^M\bigl(p_i(g)q_i^{-1}\bigr)^{w_i(c)}
=\prod_{r=1}^k\gamma_r(g)^{\tilde c_r}.\ \square
$$


---

## 5. Complete written-work ledger and application to ideal cochains

Let $`n=\mathrm{bitlength}(N)`$. The complete deterministic algorithm
performs:

1. **DAG exponent accumulation (if supplied as a DAG):**
   $`O(W M B_{\rm dag}^2)`$ bit work, yielding $`E_{\rm exp}\in\mathbb Z^{k\times M}`$
   with total exponent bit length $`B_{\rm exp}`$.
2. **Determinant bounds and prime scan up to $`X=(512\Lambda)^{32}`$:**
   Computing $`\mathrm{disc}(f)`$, $`N_{K/\mathbb Q}(p_i(\alpha))`$,
   $`\Lambda=\mathrm{poly}(L)`$, enumerating primes $`p\le X`$, scanning residues
   $`r\in\mathbb F_p`$ with $`f(r)=0`$, and reducing $`C_X`$ online to
   an $`\mathbb F_2`$-row basis of at most $`M`$ rows takes
   $`\mathrm{poly}(L,\Lambda^{32})=\mathrm{poly}(L)`$ bit work (storing
   at most $`M^2`$ bits rather than all $`dX`$ rows).
3. **Compact kernel linear algebra:** Reducing $`E_{\rm exp}\bmod 2`$ to
   $`\bar E`$, forming $`C_{\rm red}\bar E^\top\in\mathbb F_2^{(\le M)\times k}`$,
   and computing a basis of $`V_{\rm compact}`$ takes
   $`O(B_{\rm exp}+M^2 k+M k^2)`$ bit work.
4. **Root extraction and modular evaluation:** For each of at most $`k`$
   basis vectors $`c`$, computing $`\bar\eta_c(T)\in\mathbb Z[T]`$,
   factoring $`Y^2-\bar\eta_c(\alpha)\in K[Y]`$ via Lenstra's algorithm,
   forming $`S_c(T)\in\mathbb Z[T]`$ via precomputed power traces
   $`\mathrm{Tr}(\alpha^j)`$ ($`0\le j<2d-1`$), and evaluating $`r_c\bmod N`$
   by $`M`$ binary modular exponentiations with exponents $`z_i(c)`$ takes
   $`\mathrm{poly}(L,B_{\rm exp},n)`$ deterministic bit work.

In particular, in [finite-quotient ideal probes](finite-quotient-ideal-probes.md)
and [certified block reduction](certified-block-ideal-reduction.md),
every retained state $`T^2=(\eta_T)`$ is an exact multiplicative word in
the initial anchor/helper atoms and the polynomial-height probe elements
$`\beta_i\in\mathcal O=\mathbb Z[\alpha]`$, all of which have verified
unit images modulo $`N`$ and simple-root derivative unit
$`f_+'(g)=Q^{1-d}R^{-1}\in(\mathbb Z/N\mathbb Z)^\times`$. Whenever one
or more retained states reach norm one ($`T=\mathcal O`$, so
$`\eta_T\in\mathcal O^\times`$), they can now be combined directly with
$`\xi_0,\ldots,\xi_{m-1},W_0`$ in the global square-kernel reader in
deterministic $`\mathrm{poly}(n)`$ bit work without ever expanding their
cochains in $`K`$.

---

## Formal scope

The companion Lean 4 module
[CompactKernelPoolProbes.lean](../formalization/Wimmelbilder/CompactKernelPoolProbes.lean)
formally proves:

- `degree_thirty_two_prime_cutoff`: the exact real inequality of
  Proposition 2.1 for all $`\Lambda\ge1`$;
- `compact_zpow_parity_split` and `compact_square_iff_mod_two`: the
  commutative-group integer-exponent parity factorization and square-kernel
  equivalence of Theorem 3.1;
- `dedekind_trace_mod_square_readout`: the exact commutative-ring
  polynomial congruence and modular square-root readout of Theorem 4.1(3)
  from the supplied polynomial identity $`S^2-f'^2\eta=f Q`$ and unit
  inverses.

Number-field zero-free regions, explicit formulas, Lenstra polynomial
factorization, algebraic-integer trace integrality, and Turing bit-cost
bounds remain the ordinary mathematical proofs given above; see
[compact-kernel-pool-probes-formalization.md](compact-kernel-pool-probes-formalization.md)
for the exact correspondence and Python verification suite.
