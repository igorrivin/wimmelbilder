# Asymmetric-prefix and slide-reduced lattice ideal probes

[Low-degree lattice probes in a retained ideal](short-lattice-ideal-probes.md)
construct short nonzero polynomials inside an ideal $`I\subseteq\mathcal O=\mathbb Z[\alpha]`$
of index $`S=[\mathcal O:I]`$ ($`L=\log_2 S`$) by running LLL on the
degree-$`<r`$ coefficient sublattice $`\Lambda_r\subseteq\mathbb Z^r`$.
That note couples the sampling-box dimension $`t`$ to half the lattice
dimension ($`r=2t`$), yielding the leading field-norm bound


$$
2\sqrt{D(D+2h)L},\qquad h=\log_2\max(2,\lVert f\rVert _1),
$$


where $`D=\deg f`$. Because $`t\asymp n^{\sigma/2}`$ grows polynomially
when $`L=n^{\sigma+o(1)}`$, half of the lattice rank is spent keeping
$`t`$ basis vectors short even though a public sampling box
$`\lbrace -B,\ldots,B\rbrace ^{s_0}\setminus\lbrace 0\rbrace `$ of polynomial or
quasipolynomial cardinality needs only $`s_0=O(1)`$ (with polynomial
$`B`$) or $`s_0=\lceil C\log_2 n\rceil`$ (with $`B=1`$).

This note proves improvements to the acquired probe-norm
envelope while retaining polynomial deterministic preparation and exact
public sampling:

1. **Asymmetric-prefix LLL probes (Sections 1–2):** Decoupling the box
   dimension $`1\le s_0\le r<D`$ inside the **same** $`3/4`$-LLL-reduced
   basis of $`\Lambda_r`$, and choosing $`r=s_0-1+u`$ where $`u\ge1`$ is
   the least integer satisfying the exact polynomial-bit test
   $`2^{Du^2}H_f^{4u^2}\ge S^{4D}`$, lowers the leading norm bound from
   $`2\sqrt{D(D+2h)L}`$ to


$$
\sqrt{D(D+4h)L}
$$


   across **every** parameter regime: a factor-of-$`2`$ reduction in
   probe norm bits when $`h\ll D`$ ($`4D^2L\to D^2L`$ inside the
   radical), and a $`35.4\%`$ bit reduction when $`h\approx D`$
   ($`\sqrt{12}\approx 3.464\to\sqrt 5\approx 2.236`$).
2. **Polynomial-time slide-reduced probes (Section 3):** Replacing
   $`3/4`$-LLL on $`\Lambda_r`$ by
   [Gama–Nguyen slide reduction](https://doi.org/10.1145/1374376.1374408)
   with block size
   $`\beta=\max\bigl(2,\lfloor\frac{\log_2(D+4)}{\log_2\log_2(D+8)}\rfloor\bigr)`$
   and an exact deterministic block SVP/HKZ subroutine
   still runs in deterministic $`\beta^{O(\beta)}\mathrm{poly}(r,\log S)=\mathrm{poly}(n)`$
   bit work. The first-block volume proof in Section 3 retains the
   prefix factor $`a=\beta/(\beta-s_0+1)`$. For $`s_0=o(\beta)`$, it
   reduces the $`D^2`$ Hermite coefficient inside the radical asymptotically,
   yielding the leading term


$$
\bigl(2+o(1)\bigr)\sqrt{D\left(h+\frac{D\log_2\beta}{2(\beta-1)}\right)L}.
$$


   In low-height fields ($`h=\mathrm{polylog}(n)\ll D`$), this gives
   $`o(D\sqrt L)`$ probe bits in deterministic polynomial time, strictly
   beating every fixed-parameter LLL bound asymptotically.
3. **Anchor height–degree conservation law (Section 4):** In the
   [original-seed square-anchor source](original-seed-square-anchor-source.md),
   rescaling the anchor prime bit-length $`B=\log_2 Q`$ changes
   the anchor-degree requirement and the height of the literal published
   positivity-bump output, with $`D\cdot h>4(n-1)`$. The balanced scale
   $`B\asymp\sqrt n`$ balances the two initial box-cost powers while
   attaining the $`\Theta(n)`$ floor of that compiler's coefficient;
   it is not a unique minimizer of the product bound alone.

As in [short-lattice-ideal-probes.md](short-lattice-ideal-probes.md), all
residual-ideal, retained-root, and guided-factor-product (`IA`) steps
carry over verbatim; no useful-relation rate is inferred from smaller
probe norms alone.

---

## 1. Asymmetric-prefix LLL bound in the truncated lattice

Let $`f\in\mathbb Z[X]`$ be monic irreducible of degree $`D\ge3`$,
$`K=\mathbb Q(\alpha)`$, $`\mathcal O=\mathbb Z[\alpha]`$,
$`H_f=\max(2,\lVert f\rVert _1)`$, and $`h=\log_2 H_f\ge1`$. Supply a nonzero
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
Gram–Schmidt lengths $`\rho_i=\lVert b_i^*\rVert _2`$ in
$`O(r^6(\log(2rS^2))^3)`$ classical bit work.

**Proposition 1.1 (Asymmetric prefix vector and norm bounds).**
*For every $`1\le k\le s_0\le r`$,*


$$
\lVert b_k\rVert _2 \le 2^{\frac{r+k-2}{4}} S^{\frac{1}{r-k+1}}
          \le 2^{\frac{r+s_0-2}{4}} S^{\frac{1}{r-s_0+1}}.
$$


*Consequently, for any integer $`B\ge1`$ and any nonzero coefficient
tuple $`a\in\lbrace -B,\ldots,B\rbrace ^{s_0}\setminus\lbrace 0\rbrace `$, the nonzero ideal
element $`\beta_a=\sum_{k=1}^{s_0} a_k b_k(\alpha)\in I\setminus\lbrace 0\rbrace `$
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
\lVert b_k\rVert _2^2
=\rho_k^2+\sum_{j=1}^{k-1}\mu_{k,j}^2\rho_j^2
\le\left(1+\frac14\sum_{j=1}^{k-1}2^{k-j}\right)\rho_k^2
\le 2^{k-1}\rho_k^2,
$$


with equality at $`k=1`$ and $`\frac14\sum_{j=1}^{k-1}2^{k-j}=\frac12(2^{k-1}-1)`$
for $`k\ge2`$. Taking square roots gives


$$
\lVert b_k\rVert _2
\le 2^{\frac{k-1}{2}} 2^{\frac{r-k}{4}} S^{\frac{1}{r-k+1}}
=2^{\frac{r+k-2}{4}} S^{\frac{1}{r-k+1}}.
$$


Since $`S\ge1`$ and $`1\le k\le s_0\le r`$, both $`(r+k-2)/4`$ and
$`1/(r-k+1)`$ are nondecreasing in $`k`$, proving the uniform prefix
bound.

Because $`b_1,\ldots,b_{s_0}`$ are $`\mathbb Z`$-linearly independent
polynomials of degree at most $`r-1<D`$, $`h_a(X)=\sum_{k=1}^{s_0} a_k b_k(X)`$
is nonzero of degree at most $`r-1`$, so $`\beta_a=h_a(\alpha)\ne0`$.
Cauchy–Schwarz on $`\mathbb R^r`$ gives $`\lVert b_k\rVert _1\le\sqrt r \lVert b_k\rVert _2`$,
whence


$$
\lVert h_a\rVert _1\le s_0 B\sqrt r 2^{\frac{r+s_0-2}{4}} S^{\frac{1}{r-s_0+1}}.
$$


At every complex root $`z`$ of $`f`$,
$`|h_a(z)|\le\lVert h_a\rVert _1\max(1,|z|)^{r-1}`$. Multiplying over all $`D`$
roots of $`f`$ and bounding Mahler's measure
$`\prod_{f(z)=0}\max(1,|z|)\le\lVert f\rVert _2\le\lVert f\rVert _1\le H_f`$ yields
$`|\mathrm{Nm}(\beta_a)|\le\lVert h_a\rVert _1^D H_f^{r-1}`$; taking base-$`2`$
logarithms completes the proof. $`\square`$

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
roots gives $`Cu+A/u=X+Y+C\le 2\sqrt{CA}+C`$. $`\square`$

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


Using $`-h<0`$ and $`\log_2 r<\log_2 D`$ yields the displayed bound. $`\square`$

---

## 3. Slide-reduced first-block prefixes in polynomial time

Block slide reduction improves the Hermite contribution for prefixes
that are small relative to the block size. It is important to work with
the first HKZ block: a projected suffix of the entire lattice need not
be slide-reduced, and a vector shortest in a projected block need not
be shortest in the full projected lattice.

The primary bounds used here are in P. Q. Nguyen,
[Hermite's Constant and Lattice Algorithms](https://www.ionica.nl/wp-content/uploads/2019/04/the-LLL-Algorithms.pdf#page=76),
printed pp. 63–68, Lemma 11, Theorems 13–14 and Algorithm 7.
They give the block-volume inequalities and polynomial oracle-call and
bit-size bounds for [Gama–Nguyen slide reduction](https://doi.org/10.1145/1374376.1374408).
Use slide parameter $`\epsilon=1`$, size-reduce the whole basis, and HKZ-reduce
its first block. Exact SVP/HKZ in block dimension $`\beta`$ takes
$`\beta^{O(\beta)}`$ deterministic bit work times a polynomial in input length.
Thus the preparation cost is


$$
\beta^{O(\beta)} \mathrm{poly}(r,\log S).
$$


Choose


$$
\beta=\max\left(2,\left\lfloor
 \frac{\log_2(D+4)}{\log_2\log_2(D+8)}\right\rfloor\right).
$$


Then $`\beta\log\beta=O(\log(D+4))`$, so this cost is polynomial.
Require an admissible multiple $`r=p\beta<D`$ and $`1\le s_0\le\beta`$.

**Theorem 3.1 (First-block prefix bound).**
*Put $`G=2\beta`$, $`a=\beta/(\beta-s_0+1)`$. A size-reduced slide basis
with first HKZ block satisfies, for every $`1\le k\le s_0`$,*


$$
\lVert b_k\rVert _2\le
 \frac{\sqrt{\beta(s_0+3)}}{2}
 G^{\frac{a(r-\beta)}{2(\beta-1)}}S^{a/r}.
$$


*Consequently every nonzero box probe on this prefix satisfies*


$$
\begin{aligned}
\log_2|\mathrm{Nm}(\beta_c)|\le {}&
D\left(\frac{a(r-\beta)\log_2(2\beta)}{2(\beta-1)}
 +\frac{aL}{r}
 +\log_2\frac{s_0B\sqrt{r\beta(s_0+3)}}{2}\right)
 +(r-1)h. \tag{3}
\end{aligned}
$$


*Proof.* Write $`V_j`$ for the Gram–Schmidt volume of block $`j`$.
The primary block-volume inequality, weakened using $`\gamma_\beta\le\beta`$, is


$$
\frac{V_j}{V_{j+1}}\le G^{\beta^2/(\beta-1)}.
$$


Since $`\prod_jV_j=\Delta\le S`$, multiplying these inequalities gives


$$
V_1\le G^{\frac{\beta(r-\beta)}{2(\beta-1)}}S^{\beta/r}=:W.
$$


The covolume $`\rho_1\cdots\rho_{k-1}`$ of an integer prefix is at least
one. The determinant of the projection of the **first block** at
position $`k`$ is therefore at most $`V_1`$. HKZ and Hermite's bound imply


$$
\rho_k\le\sqrt\beta V_1^{1/(\beta-k+1)}.
$$


Also $`V_1\ge1`$, by the integer Gram determinant of the first block.
For $`j\le k`$, the same bound is at most
$`\sqrt\beta V_1^{1/(\beta-k+1)}`$. Size reduction gives


$$
\lVert b_k\rVert _2^2\le\frac{k+3}{4} \beta V_1^{2/(\beta-k+1)}.
$$


Substitute $`V_1\le W`$ and $`k\le s_0`$. The box combination has
coefficient l1 norm at most $`s_0B\sqrt r`$ times the displayed prefix
bound, so the Mahler norm estimate of Proposition 1.1 gives (3). $`\square`$

For the leading terms of (3), set


$$
C=h+\frac{Da\log_2(2\beta)}{2(\beta-1)},\qquad A=DaL.
$$


The continuous minimum of $`Cr+A/r`$ is $`2\sqrt{CA}`$.
If $`\sqrt{A/C}\ge\beta`$ and rounding it upward to a multiple of
$`\beta`$ leaves $`r<D`$, this choice gives


$$
Cr+A/r\le2\sqrt{CA}+\beta C.
$$


If the continuous optimum is below $`\beta`$, use $`r=\beta`$ and
retain the exact expression (3). If its upward rounding is inadmissible,
retain (3) at an admissible rank; do not assert the optimized bound.
No numerical-log oracle is necessary: loop over all admissible multiples
$`r<D`$, construct their candidate probes, compute their norms exactly,
and retain the smallest. This is a polynomial-size collection.

For $`s_0=o(\beta)`$, $`a=1+o(1)`$, so the leading radical becomes


$$
(2+o(1))\sqrt{D\left(h+
 \frac{D\log_2\beta}{2(\beta-1)}\right)L},
$$


with the rounding term and coefficient-box overhead of (3) retained.
This includes constant prefixes and $`O(\log^*n)`$ prefixes when
$`\log^*n=o(\beta)`$. For arbitrary $`s_0\le\beta`$, retain the
explicit factor $`a`$. No useful-relation frequency is inferred.

---

## 4. The anchor height–degree conservation law

Could we also shrink $`\sqrt{D(D+4h)L}`$ in the
[original-seed square-anchor source](original-seed-square-anchor-source.md)
by changing its anchor prime bit-length $`B=\log_2 Q`$ from
$`\lceil\sqrt n\rceil`$ to $`n^\theta`$ ($`0<\theta<1`$)? Checking the
exact compiler invariants reveals a sharp conservation law:

- The square-anchor condition $`Q^d\ge N^2 Z_{\max}^2>N^2`$ forces
  $`d\log_2 Q>2\log_2 N\ge 2(n-1)`$, so $`d\asymp n/B`$.
- For the **literal published positivity output**, write
  $`k=2m+2`$, $`P(T)=(QT-r)^2\prod_i(bT-a_i)^2`$ and
  $`f_+=f_c+32C_+P(1+T^{d-k-2})`$, where $`d\ge k+2`$,
  $`\lVert f_c\rVert _1=A`$, and $`C_+\ge4^{m+1}(A+1)^2`$.
  The added coefficient at degree $`d-2`$ is
  $`32C_+Q^2b^{2m}`$ (twice this when $`d=k+2`$).
  The old coefficient has absolute value at most $`A`$, so the final
  coefficient has absolute value greater than $`Q^2`$ despite possible
  cancellation. Thus $`h>2\log_2Q=2B`$ for this output.

Multiplying these two inequalities gives, for this specified output,


$$
d\cdot h > 4(n-1),\qquad
d(d+4h)\ge\frac{4(n-1)^2}{B^2}+16(n-1).
$$


For $`\theta>1/2`$ ($`B=n^\theta\gg\sqrt n`$,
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
leading constants on subsequent probes under their stated rank and
prefix guards. This argument is not a height lower bound for every
feasible compiled field or every polynomial preserving the same jets.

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
