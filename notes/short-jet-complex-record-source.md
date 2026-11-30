# Short derivatives and a totally complex record field

This refines the [primitive parent-point compiler](primitive-parent-point-source.md).
It first prescribes small exact derivatives at the retained points, then
makes the defining polynomial positive on the entire real line. The
result is a newly constructed totally complex field with the same
integer record values and public modular images. Both later box norms
and the existing carry probes retain their smaller-input bounds. A
two-term positive weight keeps the final coefficient bit length
polylogarithmic as well.

Use the primitive source's default $`B=m_b\lceil\sqrt{m_b}\rceil`$,
$`m_b=\mathrm{bitlength}(n)`$, $`d_0=\lceil n/B\rceil`$, and
$`1\le m\le C_0m_b`$ for a fixed positive constant $`C_0`$.
All its point, factor, coprimality, separation and finite fallback
rules remain in force. The original supplied private-root fibers are
preserved; roots of arbitrary newly factored cofactors are not acquired.

The [two-prime target variant](two-prime-target-record-source.md) supplies
the target factor lists directly. It permits
$`B=m_b^2\lceil\sqrt{m_b}\rceil`$ with the same positive correction and
both $`n/512`$ recursive caps; each short derivative then needs at most
three candidates. The proof below retains its original default schedule.

The [fixed-parent subpower variant](subpower-record-probe-source.md)
uses the same interpolation and sparse positivity proof with a polynomial
point box. Its old-stage preparation operands have $`O(n^{1/3})`$ bits;
both later norm-call types have $`O(n^{2/3}\log n)`$ bits. This is a
separate parameter choice, with its seed and stopping scope stated there.

## 1. Input records and the degree choice

Write $`E=(r,Q)`$, $`G=QX-rY`$, and $`P_i=(a_i,b_i)`$.
The points have common coordinates modulo eight, odd denominators,
$`V/2\lt b_i\le3V/4`$, and $`0\lt a_i/b_i\lt8/9`$.
Their slopes are separated by
$`\varepsilon=1/(2^{20}mn^2)`$. Put

$$
G_i=G(P_i),\qquad D_{ji}=b_j a_i-a_j b_i,\qquad
L_i=b_iX-a_iY,\qquad L=\prod_{i=1}^m L_i.
$$

The acquired factor lists cover $`G_i,b_i,D_{ji}`$. They are units
modulo $`N`$. The target roots $`s_i>0`$ are units modulo $`N`$ and
at all these support primes, and every prime dividing an $`s_i`$
exceeds $`n^3`$. The existing compiler gives exact values
$`F(P_i)=s_i^2`$, an exact positive anchor $`F(E)=W`$ with
$`W=0\pmod N`$, and a monic polynomial whose reduction modulo two
is irreducible. Its coefficient norm has polylogarithmic bit length.

Choose the initial field degree to be the least even integer
$`d\ge2m+4`$ with $`Q^d\ge NU`$, where $`U=8QR_{\rm odd}`$
is the existing anchor modulus. This replaces only the previous lower
degree floor. In the stated schedule the floor is eventually inactive,
so $`d=d_0+O(m)+o(d_0)`$ and $`Q^d\lt NUQ^2`$.
The same initial construction and coefficient estimate apply.
All displayed finite degree and operand guards are tested literally.

## 2. Acquire small exact derivatives

Process the points in order. At step $`i`$ let $`r_1=i-1`$,
$`L_{\lt i}=\prod_{j\lt i}L_j`$ and $`e=d-m-r_1-2`$.
The proposed correction is

$$
\Delta F=2GLL_{\lt i}YH_i,\qquad \deg H_i=e.
$$

It vanishes at every point and at the anchor. At an earlier point it
has a double linear factor, so it also preserves that exact derivative.
At the new point its $`X`$-derivative is $`M_iH_i(P_i)`$, where the
signed, completely factored integer is

$$
M_i=2G_i b_i^2
       \prod_{j\ne i}D_{ji}\prod_{j\lt i}D_{ji}.
$$

In particular $`\gcd(M_i,s_i)=1`$. Let $`D_i^{(0)}`$ be the least
positive representative of the current $`F_X(P_i)`$ modulo $`|M_i|`$.
Put $`\rho_i=\omega(s_i)`$ and test $`\rho_i\lt n^3`$.
For each prime dividing $`s_i`$, the progression
$`D_i^{(0)}+k|M_i|`$ has a unit slope and forbids just one residue
of $`k`$. Since that prime exceeds $`n^3`$, it excludes at most one
of $`k=0,\ldots,\rho_i`$. Thus at least one of these
$`\rho_i+1`$ candidates is coprime to $`s_i`$.
Gcd tests acquire a positive integer $`D_i`$ with

$$
D_i=F_X(P_i)\pmod{|M_i|},\qquad
\gcd(D_i,s_i)=1,\qquad D_i\le(\rho_i+1)|M_i|.
$$

This includes $`s_i=1`$. No new sieve estimate or factorization of
$`D_i`$ is required. The target-bit bound makes the guard on $`\rho_i`$
eventual. Form the exact integer

$$
t_i=\frac{D_i-F_X(P_i)}{M_i}.
$$

The [integer carry](incremental-low-height-records.md#2-a-short-initial-polynomial-with-prescribed-anchor-residues)
constructs $`H_i(P_i)=t_i`$ with
$`\|H_i\|_1\le |t_i|/b_i^e+2eb_i`$.
The correction therefore sets $`F_X(P_i)=D_i`$ exactly.
Its factor two preserves every coefficient modulo two, and its factor
$`Y`$ preserves monicity. The exact old values and anchor are retained.

The known support bounds give

$$
\log_2|M_i|\le\log_2 M+(4m-1)\log_2V+O(m),\qquad
\mathrm{bitlength}(D_i)=O(mB+\log n).
$$

Here and below constants are absolute apart from the fixed record
schedule. All searches and polynomial evaluations have polynomial
written cost.

## 3. The derivative corrections retain small coefficients

Let $`H_{r_1}`$ denote the coefficient $`\ell_1`$ norm before a
derivative correction, and put $`q=m+r_1`$.
Since $`a_i\le b_i`$,
$`|F_X(P_i)|\le dH_{r_1}b_i^{d-1}`$.
Keep the actual denominator $`M_i`$ in the carry estimate.
The multiplier of $`dH_{r_1}`$ is at most

$$
\frac{\lVert G\rVert_1\lVert L\rVert_1\lVert L_{\lt i}\rVert_1 b_i^{q-1}}
 {|G_i|\prod_{j\ne i}|D_{ji}|\prod_{j\lt i}|D_{ji}|}
\le64(8/\varepsilon)^{q-1}.
$$

This uses $`\lVert G\rVert_1\le2M`$, $`\lVert L\rVert_1\le(2V)^m`$,
$`|G_i|\ge MV/16`$ and $`|D_{ji}|\ge\varepsilon V^2/4`$.
All powers of $`V`$ multiplying the old height cancel. The coefficient
of $`D_i`$ is the same fraction divided by $`b_i^{d-1}`$, so is no
larger. The carry-digit contribution is at most
$`4dM(2V)^{q+1}`$.

With $`D_* =\max_i D_i`$ and $`H_{\rm in}`$ the height before this
phase, iteration consequently gives

$$
H_{\rm jet}\le
[H_{\rm in}+m(D_*+4dM(2V)^{2m})]
(65d)^m(8/\varepsilon)^{3m(m-1)/2}.
$$

Finish the anchor derivative by testing $`c=0,1`$ in

$$
F_c=F_{\rm jet}+2cGL^2Y^{d-2m-1}.
$$

This preserves all exact point values and derivatives, the exact anchor,
parity and monicity. At $`g=r/Q\pmod N`$ the two affine derivatives
differ by the unit $`2QL(g)^2`$. Their gcd tests therefore return a
proper factor or select an $`N`$-unit derivative. The additional
coefficient norm is at most $`4M(2V)^{2m}`$.
Let $`f(T)=F_c(T,1)`$ and $`H=\|f\|_1`$. We have

$$
\log_2H=O(mB+m^2\log(mn)),\qquad
f'(a_i/b_i)=D_i/b_i^{d-1}.
$$

In particular the node derivatives remain units at their target support.

## 4. An explicit positive correction on the whole real line

Define the integer polynomial

$$
A(T)=(QT-r)\prod_i(b_iT-a_i),\qquad h=m+1,
\qquad k=(d-2m-4)/2\ge0.
$$

All its zeros lie in $`(0,1)`$. Besides the acquired separation of the
point slopes, the anchor satisfies
$`r/Q-a_i/b_i\ge M/(12Q)\ge1/12`$.
Thus every two zeros are separated by at least $`\varepsilon`$.
Write $`E_\varepsilon=1/\varepsilon`$ and compute

$$
B_g=\max(1,\lceil Q^d/W\rceil),\qquad
T_{\ast} =\max(1,\max_iD_i^2,d^2H^2B_g),\qquad M_2=d^2H2^{2m+2},
$$

$$
C=\max\lbrace (T_{\ast}+M_2)(2E_\varepsilon)^{2m},
             4^{m+1}(H+1)^2\rbrace,
\qquad f_+(T)=f(T)+2CA(T)^2(1+T^{2k}).
$$

The corresponding homogeneous degree-$`d`$ update is exactly
$`F_+=F_c+2C(GL)^2(X^{2k}+Y^{2k})Y^2`$.
These are integer computations; there is no real-root search.
At a point zero $`z=a_i/b_i`$, put $`v=f(z)>0`$. Then

$$
\frac{f'(z)^2}{v}
=\frac{D_i^2}{s_i^2b_i^{d-2}}\le D_i^2\le T_{\ast}.
$$

At the anchor zero, $`v=W/Q^d>0`$ and
$`|f'(r/Q)|\le dH`$, so the same ratio is at most
$`d^2H^2B_g\le T_{\ast}`$.

For any $`x\in[-2,2]`$, choose the nearest zero $`z`$ of $`A`$
and put $`u=|x-z|`$, $`M_x=\max(1,|x|)`$ and
$`w_x=1+x^{2k}`$. Every point $`t`$ on the segment joining $`x`$
and $`z\in(0,1)`$ satisfies $`|t|\le M_x\le2`$. Since
$`d-2=2k+2m+2`$ and $`M_x^{2k}\le w_x`$, the Taylor remainder
has the pointwise bound

$$
|f''(t)|\le d^2H M_x^{d-2}
\le d^2H2^{2m+2}w_x=M_2w_x.
$$

Every other zero of $`A`$ is at distance at least
$`\varepsilon/2`$ from $`x`$: otherwise the nearest-zero inequality
and the triangle inequality would violate their separation.
Since all integer linear leading coefficients are at least one,
$`|A(x)|^2\ge u^2(\varepsilon/2)^{2m}`$.
Taylor's theorem, $`w_x\ge1`$ and
$`|f'(z)|u\le v/2+f'(z)^2u^2/(2v)`$ yield

$$
f(x)\ge v/2-(T_{\ast}+M_2)w_xu^2/2,
\qquad f_+(x)\ge v/2+3(T_{\ast}+M_2)w_xu^2/2\gt0.
$$

For $`|x|\ge2`$, all zeros of $`A`$ lie in $`(0,1)`$, so
$`|A(x)|\ge(|x|/2)^h`$. Monicity and even degree give

$$
f(x)\ge |x|^{d-2}(x^2-H|x|-H),\qquad
2CA(x)^2(1+x^{2k})\ge2C4^{-h}|x|^{d-2}.
$$

The first bracket is at least $`-H^2/4-H`$, while
$`2C4^{-h}\ge2(H+1)^2`$. Thus $`f_+(x)>0`$ on both tails as well.

The correction has degree $`d-2`$, is even coefficientwise, and has
a double zero at every point and the anchor. It preserves monicity,
irreducibility modulo two, all exact values and derivatives, and the
public simple root modulo $`N`$.

## 5. Field, ideals, and both smaller-input bounds

Construct the final field using $`f_+`$, with root $`\alpha`$.
It has no real embeddings. This rebuilds the field; it is not a claim
that the preceding defining polynomial has the same field or law.
The unchanged values and derivative gates give the same explicit
divided-difference and Taylor certificates

$$
J_i^2=(\xi_i),\qquad \xi_i=a_i-b_i\alpha,
\qquad |\mathrm{Nm}(\xi_i)|=s_i^2
$$

in the new written order. Extension to the maximal order preserves
these equalities, without requiring an index computation.
Every ratio $`\xi_i/\xi_j`$ therefore has even finite valuations.
At primes above two the $`\xi_i`$ are units, since the $`s_i`$ are odd,
and common mod-eight coordinates give $`\xi_i/\xi_j\in1+8\mathcal O_2`$.
Hensel's inequality $`v(8)>2v(2)`$ makes each such ratio a local square.
At odd primes an even valuation gives an unramified quadratic extension;
there are no real places. Thus every ratio defines an everywhere
unramified quadratic extension, possibly trivial. This does not say the
ratios are global units or global squares.

Put $`H_+=\|f_+\|_1`$. The actual coefficient bound is

$$
H_+\le H+4C(2Q)^2(2V)^{2m}.
$$

Here $`\lVert 1+T^{2k}\rVert_1=2`$, including $`k=0`$.
Eventually $`B_g\le UQ^2+1`$, since $`W\ge N`$ and
$`Q^d\lt NUQ^2`$. Consequently
$`\log C=O(mB+m^2\log(mn))`$ and
$`\log H_+=O(mB+m^2\log(mn))=\mathrm{polylog}(n)`$.
The fixed AP constant is included when using the two-prime variant.
Every later box norm has at most
$`(3/\kappa+o(1))n\lt n/512`$ bits. Before invoking its recursive callback,
test the actual integer guard

$$
\mathrm{bitlength}(H_+V^d)\le\lfloor n/512\rfloor.
$$

The carry probe also remains paid. Its degree
$`\tau=\min\{t\ge1:b_i^t\ge s_i\}=O(m+1)`$ is eventually below $`d`$,
and

$$
\log|\mathrm{Nm}(\beta)|
\le\tau\log H_++d\log(1+2\tau b_i)
\le(3/\kappa+o(1))n\lt n/512.
$$

Indeed $`\tau d=O(nm/B)=o(n)`$, all products of fixed
polylogarithms are $`o(n)`$, and $`d\log(2\tau)=o(n)`$.
Before the carry's factor call test $`\tau\lt d`$ and

$$
\mathrm{bitlength}\left(H_+^\tau(1+2\tau b_i)^d\right)
\le\lfloor n/512\rfloor.
$$

All failed guards use the inherited independent finite fallback.

Preparation still has polynomial expected work: the original
construction factors only $`O(m_b^{5/2})`$-bit operands using the
complete one-third factorer; the derivative and positivity phases
add polynomial written arithmetic and gcd tests. Neither $`C`$ nor
the $`D_i`$ is factored. Expanded field arithmetic and $`2^m`$
individual square tests remain polynomial. All changes use public data,
so the supplied root fibers and their exact modular images are retained.
No old coefficient distribution is transferred. This is an ordinary
construction proof; it supplies neither a useful-relation frequency nor
a completed recursive factoring algorithm, and makes no class-rank claim.

## 6. Finite verification

[ShortHermiteRecords.lean](../formalization/Wimmelbilder/ShortHermiteRecords.lean)
proves two literal polynomial identities over a commutative ring.
`short_hermite_linear_update` derives the value preservation and exact
derivative increment of a linear-factor correction;
`short_hermite_double_update` derives preservation of both quantities
for a squared linear factor. Their conclusions are not hypotheses.
The homogeneous specialization, derivative acquisition, source law,
height estimates, positivity, local unramifiedness and work bounds above
remain ordinary proofs outside these two finite claims.

Frozen source SHA-256:
`0729b6e08a9f54bec949447dbf604f8023384b4a0692be36beb051086dfeefcb`.
Its first pinned target-only check exited zero without warnings; both
reports contain only `propext`, `Classical.choice` and `Quot.sound`,
and all nine dependency pins were checked. No dependency or umbrella
build belonged to that check. Saved log
`/private/tmp/wimmelbilder-short-hermite-records-first-check.log`, SHA-256
`4a5cd8b677d456bf312dae1b6ae2b566626962c80f083ed1742246b6f6cb75dd`.

The intended 394-module umbrella also passed with all nine dependency
pins and the frozen target artifacts reused. Its source SHA-256 is
`bb9afb893a4aefcf2acc207456adb3e2c65b24df26c8efee9aa2bb9f3795cfea`;
saved log `/private/tmp/wimmelbilder-short-jet-394-umbrella.log`,
SHA-256 `977fdb26edf4097915550b50c52dd00498f87de52d79b4fe4a8608bcb338cd6a`.
The pending external-theorem draft is excluded from this check.
