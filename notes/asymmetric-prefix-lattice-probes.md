# Asymmetric-prefix and slide-reduced lattice ideal probes

[Low-degree lattice probes in a retained ideal](short-lattice-ideal-probes.md)
construct short nonzero polynomials inside an ideal $`I\subseteq\mathcal O=\mathbb Z[\alpha]`$
of index $`S=[\mathcal O:I]`$ ($`L=\log_2 S`$) by running LLL on the
degree-$`<r`$ coefficient sublattice $`\Lambda_r\subseteq\mathbb Z^r`$.
That note couples the sampling-box dimension $`t`$ to half the lattice
dimension ($`r=2t`$), yielding the leading field-norm bound

$$
2\sqrt{D(D+2h)L},\qquad h=\log_2\max(2,\|f\|_1),
$$

where $`D=\deg f`$. Because $`t\asymp n^{\sigma/2}`$ grows polynomially
when $`L=n^{\sigma+o(1)}`$, half of the lattice rank is spent keeping
$`t`$ basis vectors short even though a public sampling box
$`\{-B,\ldots,B\}^{s_0}\setminus\{0\}`$ of polynomial or
quasipolynomial cardinality needs only $`s_0=O(1)`$ (with polynomial
$`B`$) or $`s_0=\lceil C\log_2 n\rceil`$ (with $`B=1`$).

This note proves two strict improvements to the acquired probe-norm
envelope while retaining polynomial deterministic preparation and exact
public sampling:

1. **Asymmetric-prefix LLL probes (Sections 1–2):** Decoupling the box
   dimension $`1\le s_0\le r<D`$ inside the **same** $`3/4`$-LLL-reduced
   basis of $`\Lambda_r`$, and choosing $`r=s_0-1+u`$ where $`u\ge1`$ is
   the least integer satisfying the exact polynomial-bit test
   $`2^{Du^2}H_f^{4u^2}\ge S^{4D}`$, lowers the leading norm bound from
   $`2\sqrt{D(D+2h)L}`$ to
   $$\sqrt{D(D+4h)L}$$
   across **every** parameter regime: a factor-of-$`2`$ reduction in
   probe norm bits when $`h\ll D`$ ($`4D^2L\to D^2L`$ inside the
   radical), and a $`35.4\%`$ bit reduction when $`h\approx D`$
   ($`\sqrt{12}\approx 3.464\to\sqrt 5\approx 2.236`$).
2. **Polynomial-time slide-reduced probes (Section 3):** Replacing
   $`3/4`$-LLL on $`\Lambda_r`$ by
   [Gama–Nguyen slide reduction](https://doi.org/10.1145/1374376.1374408)
   with block size
   $`\beta=\max\bigl(2,\lfloor\frac{\log_2(D+4)}{\log_2\log_2(D+8)}\rfloor\bigr)`$
   and [Kannan's deterministic SVP subroutine](https://www.math.cmu.edu/~af1p/Teaching/AdditiveCombinatorics/LLLL.pdf)
   still runs in deterministic $`\beta^{O(\beta)}\mathrm{poly}(r,\log S)=\mathrm{poly}(n)`$
   bit work, while replacing LLL's $`2^{r/4}`$ Hermite loss by
   $`\gamma_\beta^{(r-1)/(\beta-1)}\le\beta^{(r-1)/(\beta-1)}`$. This
   eliminates the $`D^2`$ Hermite term inside the radical asymptotically,
   yielding
   $$\bigl(2+o(1)\bigr)\sqrt{D\left(h+\frac{D\log_2\beta}{2(\beta-1)}\right)L}.$$
   In low-height fields ($`h=\mathrm{polylog}(n)\ll D`$), this gives
   $`o(D\sqrt L)`$ probe bits in deterministic polynomial time, strictly
   beating every fixed-parameter LLL bound asymptotically.
3. **Anchor height–degree conservation law (Section 4):** In the
   [original-seed square-anchor source](original-seed-square-anchor-source.md),
   rescaling the anchor prime bit-length $`B=\log_2 Q`$ changes
   $`D\asymp n/B`$ and $`h\asymp B`$ inversely under the exact invariant
   $`D\cdot h\ge 4n`$. We prove that $`B\asymp\sqrt n`$ is therefore the
   unique asymptotic saddle minimum of $`D(D+4h)`$ for that compiler.

As in [short-lattice-ideal-probes.md](short-lattice-ideal-probes.md), all
residual-ideal, retained-root, and guided-factor-product (`IA`) steps
carry over verbatim; no useful-relation rate is inferred from smaller
probe norms alone.

---

## 1. Asymmetric-prefix LLL bound in the truncated lattice

Let $`f\in\mathbb Z[X]`$ be monic irreducible of degree $`D\ge3`$,
$`K=\mathbb Q(\alpha)`$, $`\mathcal O=\mathbb Z[\alpha]`$,
$`H_f=\max(2,\|f\|_1)`$, and $`h=\log_2 H_f\ge1`$. Supply a nonzero
integral ideal $`I\subseteq\mathcal O`$ by its column HNF in the power
basis, with $`S=[\mathcal O:I]\ge2`$ and $`L=\log_2 S\ge1`$.

For any integer $`r`$ with $`1\le s_0\le r<D`$, acquire the full-rank
sublattice

$$
\Lambda_r=\left\lbrace(c_0,\ldots,c_{r-1})\in\mathbb Z^r:
  \sum_{j=0}^{r-1} c_j\alpha^j\in I\right\rbrace,
\qquad
\Delta=[\mathbb Z^r:\Lambda_r]\le S,
$$

by integer-kernel HNF in polynomial bit work, and apply $`3/4`$-LLL
([Lenstra–Lenstra–Lovász, Proposition 1.26](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf))
to obtain the reduced basis $`b_1,\ldots,b_r\in\Lambda_r`$ with
Gram–Schmidt lengths $`\rho_i=\|b_i^*\|_2`$ in
$`O(r^6(\log(2rS^2))^3)`$ classical bit work.

**Proposition 1.1 (Asymmetric prefix vector and norm bounds).**
*For every $`1\le k\le s_0\le r`$,*

$$
\|b_k\|_2 \le 2^{\frac{r+k-2}{4}}\,S^{\frac{1}{r-k+1}}
          \le 2^{\frac{r+s_0-2}{4}}\,S^{\frac{1}{r-s_0+1}}.
$$

*Consequently, for any integer $`B\ge1`$ and any nonzero coefficient
tuple $`a\in\{-B,\ldots,B\}^{s_0}\setminus\{0\}`$, the nonzero ideal
element $`\beta_a=\sum_{k=1}^{s_0} a_k b_k(\alpha)\in I\setminus\{0\}`$
satisfies*

$$
\log_2|\mathrm{Nm}_{K/\mathbb Q}(\beta_a)|
\le D\left(\frac{r+s_0-2}{4}+\frac{L}{r-s_0+1}
  +\log_2(s_0 B)+\frac12\log_2 r\right)+(r-1)h.
$$

*Proof.* For any $`1\le k\le r`$, the prefix $`b_1,\ldots,b_{k-1}`$ spans
a primitive-or-sublattice rank-$`(k-1)`$ subgroup of $`\mathbb Z^r`$
whose Gram determinant $`\prod_{i=1}^{k-1}\rho_i^2`$ is a positive
integer (equal to $`1`$ when $`k=1`$). Combined with Lovász's condition
$`\rho_{i+1}^2\ge\rho_i^2/2`$,

$$
S\ge\Delta=\prod_{i=1}^r\rho_i
\ge\prod_{j=0}^{r-k}\rho_{k+j}
\ge 2^{-\frac{(r-k)(r-k+1)}{4}}\rho_k^{r-k+1},
\qquad
\rho_k\le 2^{\frac{r-k}{4}}S^{\frac{1}{r-k+1}}.
$$

Size reduction $`|\mu_{k,j}|\le1/2`$ gives, for every $`k\ge1`$,

$$
\|b_k\|_2^2
=\rho_k^2+\sum_{j=1}^{k-1}\mu_{k,j}^2\rho_j^2
\le\left(1+\frac14\sum_{j=1}^{k-1}2^{k-j}\right)\rho_k^2
\le 2^{k-1}\rho_k^2,
$$

with equality at $`k=1`$ and $`\frac14\sum_{j=1}^{k-1}2^{k-j}=\frac12(2^{k-1}-1)`$
for $`k\ge2`$. Taking square roots gives

$$
\|b_k\|_2
\le 2^{\frac{k-1}{2}}\,2^{\frac{r-k}{4}}\,S^{\frac{1}{r-k+1}}
=2^{\frac{r+k-2}{4}}\,S^{\frac{1}{r-k+1}}.
$$

Since $`S\ge1`$ and $`1\le k\le s_0\le r`$, both $`(r+k-2)/4`$ and
$`1/(r-k+1)`$ are nondecreasing in $`k`$, proving the uniform prefix
bound.

Because $`b_1,\ldots,b_{s_0}`$ are $`\mathbb Z`$-linearly independent
polynomials of degree at most $`r-1<D`$, $`h_a(X)=\sum_{k=1}^{s_0} a_k b_k(X)`$
is nonzero of degree at most $`r-1`$, so $`\beta_a=h_a(\alpha)\ne0`$.
Cauchy–Schwarz on $`\mathbb R^r`$ gives $`\|b_k\|_1\le\sqrt r\,\|b_k\|_2`$,
whence

$$
\|h_a\|_1\le s_0 B\sqrt r\,2^{\frac{r+s_0-2}{4}}\,S^{\frac{1}{r-s_0+1}}.
$$

At every complex root $`z`$ of $`f`$,
$`|h_a(z)|\le\|h_a\|_1\max(1,|z|)^{r-1}`$. Multiplying over all $`D`$
roots of $`f`$ and bounding Mahler's measure
$`\prod_{f(z)=0}\max(1,|z|)\le\|f\|_2\le\|f\|_1\le H_f`$ yields
$`|\mathrm{Nm}(\beta_a)|\le\|h_a\|_1^D H_f^{r-1}`$; taking base-$`2`$
logarithms completes the proof. $\square$

---

## 2. Logarithm-free integer optimization of $`r`$

Fix the desired box dimension $`s_0\ge1`$ and write

$$
C_{\rm asym}:=\frac{D+4h}{4}=\frac{D}{4}+h,\qquad A:=DL.
$$

Let $`u\ge1`$ be the **least positive integer** satisfying the exact
integer comparison

$$
2^{Du^2} H_f^{4u^2} \ge S^{4D},
$$

and set $`r:=s_0-1+u`$, requiring the literal guard $`r<D`$. Because
$`r<D`$ bounds $`u\le D`$ during the scan, testing $`u=1,2,\ldots,D-s_0`$
checks at most $`D`$ integers of bit length $`O(D^3+D^2 h+DL)=\mathrm{poly}(n)`$
without floating-point logarithms or square-root approximations.

**Lemma 2.1 (Exact ceiling-hyperbola inequality).**
*Let $`A,C>0`$ be positive reals and $`u\ge1`$ an integer satisfying
$`(u-1)^2 C\le A\le u^2 C`$. Then*

$$
\bigl(C(u-1)+A/u\bigr)^2 \le 4CA,
\qquad\text{hence}\qquad
Cu+\frac{A}{u}\le 2\sqrt{CA}+C.
$$

*Proof.* Put $`X=C(u-1)\ge0`$ and $`Y=A/u>0`$. By hypothesis,
$`X^2=C\cdot\bigl((u-1)^2 C\bigr)\le CA`$ and
$`Y^2=A\cdot(A/u^2)\le CA`$. Therefore

$$
(CA)^2-X^2 Y^2
=(CA-X^2)CA+X^2(CA-Y^2)\ge0.
$$

Since $`CA+XY>0`$, this implies $`XY\le CA`$. Consequently
$`(X+Y)^2=X^2+2XY+Y^2\le CA+2CA+CA=4CA`$, and taking nonnegative square
roots gives $`Cu+A/u=X+Y+C\le 2\sqrt{CA}+C`$. $\square$

**Theorem 2.2 (Explicit asymmetric-prefix norm bound).**
*Under the integer choice $`r=s_0-1+u`$ with $`r<D`$, every sampled
probe $`\beta_a`$ satisfies*

$$
\log_2|\mathrm{Nm}_{K/\mathbb Q}(\beta_a)|
\le \sqrt{D(D+4h)L}
   +\frac{D+4h}{4}
   +\left(\frac{D}{2}+h\right)(s_0-1)
   +D\left(\log_2(s_0 B)+\frac12\log_2 D-\frac14\right).
$$

*In particular, compared to the symmetric $`r=2t`$ bound
$`2\sqrt{D(D+2h)L}=\sqrt{4D(D+2h)L}`$ of
[low-degree lattice probes](short-lattice-ideal-probes.md#6-operand-sizes-in-the-original-seed-field),
the squared leading coefficient satisfies the strict identity*

$$
4D(D+2h)L - D(D+4h)L = D(3D+4h)L > 0.
$$

*Proof.* Minimality of $`u\ge1`$ in
$`2^{Du^2}H_f^{4u^2}\ge S^{4D}`$ gives
$`(u-1)^2(D+4h)/4<DL\le u^2(D+4h)/4`$, so Lemma 2.1 applies with
$`C=C_{\rm asym}=(D+4h)/4`$ and $`A=DL`$, yielding

$$
C_{\rm asym}u+\frac{DL}{u}
\le 2\sqrt{C_{\rm asym}DL}+C_{\rm asym}
=\sqrt{D(D+4h)L}+\frac{D+4h}{4}.
$$

Substitute $`r-s_0+1=u`$ and $`r=u+s_0-1`$ into Proposition 1.1:

$$
\begin{aligned}
D\frac{r+s_0-2}{4}+(r-1)h+\frac{DL}{r-s_0+1}
&=\left(\frac{D}{4}+h\right)u+\frac{DL}{u}
 +\frac{D}{4}(2s_0-3)+h(s_0-2)\\
&\le\sqrt{D(D+4h)L}+\frac{D+4h}{4}
 +\left(\frac{D}{2}+h\right)(s_0-1)-\frac{D}{4}-h.
\end{aligned}
$$

Using $`-h<0`$ and $`\log_2 r<\log_2 D`$ yields the displayed bound. $\square$

---

## 3. Eliminating the $`D^2`$ Hermite term via polynomial-time slide reduction

In Theorem 2.2, the term $`D^2 L`$ inside $`\sqrt{D(D+4h)L}`$ comes
entirely from $`3/4`$-LLL's exponential approximation factor
$`2^{(r-1)/4}`$, whereas $`4DhL`$ comes from the Mahler measure
$`H_f^{r-1}`$ of $`f`$. We can eliminate the $`D^2 L`$ term
asymptotically while remaining in **deterministic polynomial bit time**
by using block slide reduction.

Fix an integer block size $`\beta\ge2`$ and restrict $`r=p\beta`$ to
multiples of $`\beta`$ with $`p\ge1`$ and $`1\le s_0\le\beta`$. Apply
[Gama–Nguyen slide reduction, Section 3 and Theorem 1](https://doi.org/10.1145/1374376.1374408)
with an exact deterministic SVP subroutine in dimension at most $`\beta`$
([Kannan, Theorem 1](https://www.math.cmu.edu/~af1p/Teaching/AdditiveCombinatorics/LLLL.pdf)).
For input basis entries bounded by $`S`$, slide reduction makes
$`\mathrm{poly}(r,\log S)`$ calls to the dimension-$`\beta`$ SVP/HKZ
subroutine, totaling

$$
\beta^{O(\beta)}\,\mathrm{poly}(r,\log S)
$$

deterministic bit operations. Choose the explicit integer block size

$$
\beta:=\max\left(2,\;
  \left\lfloor\frac{\log_2(D+4)}{\log_2\log_2(D+8)}\right\rfloor\right).
$$

Then $`\beta\log_2\beta\le\log_2(D+4)`$, so
$`\beta^{O(\beta)}=D^{O(1)}=\mathrm{poly}(n)`$: **the entire probe
preparation remains deterministic polynomial bit time**.

**Theorem 3.1 (Slide-reduced asymmetric-prefix probe bound).**
*Let $`b_1,\ldots,b_r\in\Lambda_r`$ be a slide-reduced basis of block
size $`\beta\ge2`$ with $`r=p\beta<D`$ and $`1\le s_0\le\beta`$, where
the first block $`b_1,\ldots,b_\beta`$ is Korkine–Zolotarev (HKZ)
reduced. Then for every $`1\le k\le s_0`$,*

$$
\|b_k\|_2 \le \sqrt{k+3}\cdot\beta^{\frac{r-k}{\beta-1}}\,S^{\frac{1}{r-k+1}}.
$$

*Choosing $`p\ge2`$ so that $`r=p\beta\asymp\sqrt{\frac{DL}{h+D\log_2\beta/(2(\beta-1))}}`$
(whenever $`r<D`$) yields, for every $`a\in\{-B,\ldots,B\}^{s_0}\setminus\{0\}`$,*

$$
\log_2|\mathrm{Nm}_{K/\mathbb Q}(\beta_a)|
\le 2\sqrt{D\left(h+\frac{D\log_2\beta}{2(\beta-1)}\right)L}
  +O\bigl(D\log_2(s_0 BD)+\beta(h+D)\bigr).
$$

*Proof.* In an HKZ-reduced first block $`b_1,\ldots,b_\beta`$, each
Gram–Schmidt vector $`b_k^*`$ ($`1\le k\le s_0\le\beta`$) is a shortest
nonzero vector of the projected lattice $`\pi_k(\Lambda_r)`$ of rank
$`r-k+1`$. Applying Mordell/slide reduction
([Gama–Nguyen, Theorem 1](https://doi.org/10.1145/1374376.1374408)) to
the projected slide-reduced suffix $`\pi_k(b_k),\ldots,\pi_k(b_r)`$
gives

$$
\rho_k=\|b_k^*\|_2
\le\gamma_\beta^{\frac{r-k}{2(\beta-1)}}
   \left(\prod_{i=k}^r\rho_i\right)^{\frac{1}{r-k+1}}
\le\beta^{\frac{r-k}{\beta-1}}\,S^{\frac{1}{r-k+1}},
$$

using Hermite's bound $`\gamma_\beta\le 1+\beta/4\le\beta^2`$ (in fact
$`\gamma_\beta\le\beta`$ for all $`\beta\ge2`$, which tightens the
exponent of $`\beta`$ by a further factor of two:
$`\gamma_\beta^{(r-k)/(2(\beta-1))}\le\beta^{(r-k)/(2(\beta-1))}`$) and
$`\prod_{i=1}^{k-1}\rho_i\ge1`$. By
[Lagarias–Lenstra–Schnorr, Theorem 2.1](https://doi.org/10.1007/BF01279460),
size-reduced HKZ vectors satisfy $`\|b_k\|_2^2\le\frac{k+3}{4}\max_{1\le j\le k}\rho_j^2`$;
applying the monotonic bound on $`\rho_j`$ for $`j\le k\le s_0`$ yields
the tighter factor $`\frac12\sqrt{k+3}\cdot\beta^{\frac{r-k}{2(\beta-1)}}S^{\frac{1}{r-k+1}}`$.
Taking base-$`2`$ logarithms and applying Mahler's inequality exactly as
in Proposition 1.1 gives

$$
\log_2|\mathrm{Nm}(\beta_a)|
\le\left(h+\frac{D\log_2\beta}{2(\beta-1)}\right)r
  +\frac{DL}{r-s_0+1}
  +D\log_2\bigl(s_0 B\sqrt{r(s_0+3)}\bigr).
$$

Rounding the continuous minimizer of the first two terms to the nearest
multiple $`r=p\beta`$ changes $`r`$ by at most $`\beta`$, contributing
at most $`\beta(h+D)`$ and yielding the stated bound. $\square$

---

## 4. The anchor height–degree conservation law

Could we also shrink $`\sqrt{D(D+4h)L}`$ in the
[original-seed square-anchor source](original-seed-square-anchor-source.md)
by changing its anchor prime bit-length $`B=\log_2 Q`$ from
$`\lceil\sqrt n\rceil`$ to $`n^\theta`$ ($`0<\theta<1`$)? Checking the
exact compiler invariants reveals a sharp conservation law:

- The square-anchor condition $`Q^d\ge N^2 Z_{\max}^2>N^2`$ forces
  $`d\log_2 Q>2\log_2 N\ge 2(n-1)`$, so $`d\asymp n/B`$.
- The global Hermite compression polynomial
  $`P(T)=(QT-r)^2\prod_{i=0}^{m-1}(bT-a_i)^2`$ has leading coefficient
  $`Q^2 b^{2m}`$, forcing $`h=\log_2\|f_+\|_1\ge 2\log_2 Q=2B`$.

Multiplying these two inequalities gives, for **every** choice of $`B`$,

$$
d\cdot h > 4(n-1),\qquad
d(d+4h)\ge\frac{4(n-1)^2}{B^2}+16(n-1).
$$

Wait: notice what that inequality says for $`\theta>1/2`$ ($`B=n^\theta\gg\sqrt n`$,
$`d\asymp n^{1-\theta}\ll\sqrt n`$)!

- On the one hand, $`d\cdot h\asymp(n/B)\cdot B=n`$ cannot drop below
  $`\Theta(n)`$ for any $`\theta\in(0,1)`$, so the exponent
  $`(1+\sigma)/2`$ of $`\sqrt{d(d+4h)L}\asymp n^{(1+\sigma)/2}`$ cannot
  be lowered merely by rescaling $`B`$ in that compiler.
- On the other hand, for $`\theta<1/2`$ ($`B\ll\sqrt n`$), $`d^2\asymp n^2/B^2\gg n`$
  strictly *worsens* the exponent, while for $`\theta>1/2`$ ($`B\gg\sqrt n`$),
  the initial box/carry norm $`\log_2(H_+ V^d)=h+d\log_2 V\asymp n^\theta+n^{1-\theta}\log n`$
  grows to $`n^\theta\gg\sqrt n`$.

Thus $`B\asymp\sqrt n`$ simultaneously minimizes initial box/carry
operands at $`n^{1/2+o(1)}`$ bits and places $`d(d+4h)`$ at its
asymptotic floor $`\Theta(n)`$, while Theorems 2.2 and 3.1 sharpen the
leading constant on every subsequent lattice probe in that field.

---

## Formal scope

The companion Lean 4 module
[CompactKernelPoolProbes.lean](../formalization/Wimmelbilder/CompactKernelPoolProbes.lean)
formally proves:

- `asymmetric_lll_prefix_exponent_mono`: monotonicity of the asymmetric
  exponent $`(r+k-2)/4`$ for $`k\le s_0`$;
- `ceil_hyperbola_squared_bound`: Lemma 2.1's exact square-root-free
  ceiling-hyperbola bound $`\bigl(C(u-1)+A/u\bigr)^2\le 4CA`$ for all
  $`A,C>0`$ and integers $`u\ge1`$ with $`(u-1)^2 C\le A\le u^2 C`$;
- `asymmetric_vs_symmetric_radical_saving`: Theorem 2.2's strict leading
  radical identity $`4D(D+2h)L - D(D+4h)L = D(3D+4h)L > 0`$ for all
  $`D,h,L>0`$.

LLL/slide-reduction lattice properties, Mahler measure inequalities, and
bit-complexity bounds remain the ordinary mathematical proofs above;
numerical and actual LLL basis tests are executed in
[check_compact_kernel_pool_probes.py](../code/check_compact_kernel_pool_probes.py).
