# A nonnegative bound for the actual interleaved block source

The later [integral-coefficient proof](interleaved-integral-height-exclusion.md)
uses the analytic inequality below to exclude the entire natural
complementary nonnegative family, including the repaired and
prime-filtered sources. This note supplies that inequality and the
earlier lcm-specific comparison.

Use the [interleaved conic block source](interleaved-conic-block-source.md),
with its actual least-common-multiple choice of the multiplier, block
size $k\ge3$, and $s=2k$. Put

$$
             T_k=96k^4(45k^4)^k.
$$

For complementary exponents

$$
 e_A=(s+1+r)/2,\qquad e_B=(s+1-r)/2,
 \qquad 1\le r\le s+1,\quad r\text{ odd},
$$

global nonnegativity of a monic constant-one degree-$2s+2$
completion is impossible if $k\ge64$, independently of $N$.
For $3\le k<64$, it is impossible whenever $N\ge T_k$.
The exchanged labels satisfy the same conclusions. The adjacent
$r=1$ labels are excluded for every such source input, without the
extra numerical condition.

The proof uses the actual lcm multiplier. It does not replace it by
the much larger product of slope differences. It concerns the whole
nonnegative completion family; reducible components, stronger
generated-unit-rank tests, other labels, and proper-gcd exits are
outside this exclusion. No factoring lower bound is asserted.

## 1. Paired values force a large derivative

Write the coefficient nodes in their actual order

$$
 A_1<B_1=A_1+1<A_2<B_2=A_2+1<\cdots<A_k<B_k=A_k+1,
$$

and let $\ell=A_1$, $D=B_k-A_1$, and
$\mathcal P(z)=\prod_i(z-A_i)(z-B_i)$.
Let $F$ be any real monic degree-$2s+2$ polynomial with constant
one and the stated quadratic remainders. No modular congruence on
its completion parameter is used below.

For $y>0$, set

$$
 z=y^{-1}-y,\qquad w=y+y^{-1}=\sqrt{z^2+4},
 \qquad \bar y=-y^{-1}.
$$

Pairing Laurent powers gives polynomials $\mathcal A,\mathcal B$
of degree at most $s$ such that

$$
 \frac{F(y)}{y^{s+1}}=\frac{w\mathcal A(z)+\mathcal B(z)}2,
 \qquad
 \frac{F(\bar y)}{\bar y^{s+1}}
                    =\frac{-w\mathcal A(z)+\mathcal B(z)}2.
$$

The leading coefficient of $\mathcal A$ is two. The integer
polynomials

$$
 V_r(z)=y^{-r}-y^r,\qquad
 U_r(z)=\frac{y^r+y^{-r}}{y+y^{-1}}
$$

are monic of degrees $r$ and $r-1$. For positive $z$, $V_r$
has positive nonzero coefficients and satisfies $V_r(z)\ge z^r$.
For example, its odd-index terms are supplied by
$V_0=2$, $V_1=z$, $V_{j+1}=zV_j+V_{j-1}$, where the even
terms are used only to define that recurrence.

The prescribed values at both roots of each quadratic imply

$$
 \mathcal B(A_i)=-V_r(A_i),\qquad
 \mathcal B(B_i)=V_r(B_i).
$$

They also give

$$
 \mathcal A=
 \begin{cases}
 2\mathcal P+U_r,&r\le s-1,\\
 \mathcal P+U_r,&r=s+1.
 \end{cases}
$$

The second case is important: $U_{s+1}$ already has degree $s$
and leading coefficient one. It must not be treated as a
degree-below-$s$ remainder.

Since $s+1$ is odd, global nonnegativity would require
$w\mathcal A\ge|\mathcal B|$ on the real line. In both cases
this implies the conservative bound

$$
       |\mathcal B(z)|\le w\,[2|\mathcal P(z)|+U_r(z)]
                       \qquad(z>0).
$$

The mean-value theorem on each unit interval $[A_i,B_i]$ gives
an actual point where

$$
                   |\mathcal B'(z)|
                    \ge V_r(A_i)+V_r(B_i)\ge2\ell^r.
$$

Thus the paired unit gaps have an analytic consequence even though
the two blocks no longer form separated clusters.

## 2. A self-contained derivative bound on a finite interval

Center all nodes at their mean $\mu$, and put
$q(x)=\mathcal B(\mu+x)$. The centered nodes lie in $[-D,D]$.
Suppose first that

$$
                          \ell\ge10r(D+1).
$$

On $|x|\le4D$, $z=\mu+x$ is positive and at most $\ell+5D$.
As in the [separated-block estimate](complementary-block-nonnegative-bound.md),

$$
 |\mathcal P(z)|\le(5D)^s,\qquad 2w\le3\ell,\qquad
 wU_r(z)<3\ell^r.
$$

For the last inequality take
$\lambda=(z+\sqrt{z^2+4})/2\le z+1$ and use
$wU_r=\lambda^r+\lambda^{-r}$ together with
$(1+1/(2r))^r<2$. Therefore

$$
                   S:=\sup_{|x|\le4D}|q(x)|
                         \le3\ell^r+3\ell(5D)^s.
$$

The following elementary polynomial derivative estimate suffices:

$$
              \sup_{|x|\le4D}|q'(x)|\le\frac{s^3}{2D}S.
$$

To verify it, expand $q(4Dt)$ in Chebyshev polynomials $T_j(t)$,
$0\le j\le s$. Orthogonality of $\cos(j\theta)$ gives absolute
coefficient bounds $2S$ for $j\ge1$. From
$T_j(\cos\theta)=\cos(j\theta)$ and
$|\sin(j\theta)|\le j|\sin\theta|$, one obtains
$|T_j'|\le j^2$ on $[-1,1]$, including the endpoints by continuity.
Rescaling and using $\sum_{j=1}^s j^2\le s^3$ proves the estimate.
This argument does not use any root-location or algorithmic oracle.

Combining it with the actual derivative lower bound in Section 1,

$$
                    (4D-3s^3)\ell^{r-1}
                         \le3s^3 5^s D^s.
$$

When $D\ge2s^3$ and $r\ge3$, this yields

$$
 \ell\le C_kD^{k-1/2},\qquad
                         C_k=\sqrt{24k^3}\,5^k.
$$

The same conclusion holds in the omitted small-$\ell$ case:
$r\le2k+1$ gives $10r(D+1)\le40(k+1)D$, while
$C_k>40(k+1)$ for $k\ge3$ and $D^{k-1/2}\ge D$.
Thus the displayed necessary bound has no additional hypothesis on
$\ell$, once $D\ge2s^3$.

## 3. Actual source products bound the span

Use the source's literal ruler and multiplier:

$$
 v_i=i+(2k+1)i^2,\qquad w_i=\widetilde r_i+4Nv_i,
 \qquad A_i=M+aw_i,\quad B_i=A_i+1.
$$

For $i<j$, the ruler spacing and canonical lift error give

$$
 h_{ij}=w_j-w_i>24Nk,\qquad w_k<16Nk^3.
$$

Indeed the smallest positive ruler difference is
$v_2-v_1=6k+4$, and the error in a difference of canonical lifts
has magnitude less than $N$. The upper bound follows directly from
$v_k=2k^3+k^2+k$.

The lcm includes the difference of a slope and its reverse. Hence
$a\ge2h_{1k}$. In particular

$$
 D=ah_{1k}+1>2h_{1k}^2>1152N^2k^2\ge2s^3,
 \qquad D>N.
$$

Here the source cutoff gives $N\ge5k$. These estimates verify the
geometric guards used in Section 2 for the actual source.

The exact cross product is

$$
 K=\prod_{i<j}\bigl(a^2h_{ij}^2-1\bigr)
       >(12aNk)^{k(k-1)}
       >\left(\frac{3D}{4k^2}\right)^{k(k-1)}.
$$

For the final inequality use $D<aw_k<16aNk^3$.
Both positive block products $\prod_i A_i$ and $\prod_iB_i$
are integer multiples of $K$. Since $B_i=A_i+1$,

$$
 K\le\prod_i B_i-\prod_iA_i\le k(\ell+D)^{k-1}.
$$

This is the actual certificate's product constraint, with no
assumption that the multiplier was a product rather than an lcm.
Combining it with $\ell\le C_kD^{k-1/2}$ gives

$$
 \begin{aligned}
 D
 &<4k^{2/(k-1)}C_k^2\left(\frac{4k^2}{3}\right)^{2k}\\
 &\le96k^4\left(\frac{400k^4}{9}\right)^k
 <96k^4(45k^4)^k=T_k.
 \end{aligned}
$$

We used $\ell+D\le2C_kD^{k-1/2}$ and
$k^{2/(k-1)}\le k$ for $k\ge3$. Therefore global
nonnegativity requires $D<T_k$, and since $D>N$, necessarily
$N<T_k$ as well.

## 4. The actual lcm gives an absolute large-block exclusion

There are $m=k(k-1)$ distinct ordered off-diagonal integer slopes.
For every integer $1\le d<m$, two slopes agree modulo $d$ by
pigeonhole. Their nonzero difference is one of the entries in the
source lcm. Consequently, if $L_{\rm lcm}$ denotes that actual lcm,

$$
        \mathrm{lcm}(1,2,\ldots,m-1)\mid L_{\rm lcm}\mid a.
$$

This uses all distinct slopes, not an unsupported lower bound on an
lcm by the product of its entries.

The elementary bound

$$
             \mathrm{lcm}(1,\ldots,m-1)
                         \ge\frac{2^{m-2}}{m-1}
$$

can be checked without any prime computation. Every
$\binom{m-2}{j}$ divides this lcm: for a prime $p$, the factorial
valuation formula is a sum of zero-or-one carries, with at most
$\lfloor\log_p(m-2)\rfloor$ nonzero possible levels. That
valuation does not exceed the corresponding lcm valuation. The
largest of the $m-1$ binomial coefficients is at least their sum
$2^{m-2}$ divided by $m-1$.

Since $D>a$, the actual source therefore satisfies

$$
                       D>\frac{2^{k^2-k-2}}{k^2-k-1}.
$$

For every $k\ge64$, this exceeds $T_k$. Here is a conservative
explicit comparison. Writing $u=\log_2k$, the difference between
the logarithmic lower bound and an upper bound for $\log_2T_k$
is greater than

$$
                        k^2-7k-9-(4k+6)u.
$$

For $k\ge64$, $u\le\sqrt k$, $4k+6\le5k$,
$5k\sqrt k\le5k^2/8$, and $7k+9\le k^2/8$.
The last display is therefore at least $k^2/4>0$. This contradicts
the necessary span bound from Section 3, for every admissible $N$.

For $3\le k<64$, Section 3 already excludes $N\ge T_k$.
In particular there is also a uniform finite cutoff, such as $T_{64}$,
above which no $k\ge3$ in this source can admit these nonnegative
complementary completions. This numerical cutoff is a proof bound;
the algorithm need not trial divide or enumerate up to it.

The preceding conclusions have different multiplier scopes. The
necessary inequality $D<T_k$ in Sections 1--3 also holds for any
positive integer $a$ using the same short ruler, provided its actual
edges and CRT output retain the integral block certificate. To check
the only guard that was verified using the lcm, replace the estimate
$D>2h_{1k}^2$ by

$$
                 D=ah_{1k}+1>24Nk>16k^3=2s^3,
$$

using $a\ge1$ and the source's existing $N>k^2$ preprocessing
guard. Every other cross-product and product-difference estimate in
Section 3 is unchanged. Thus $N\ge T_k$ still excludes global
nonnegativity for such an acquired alternative multiplier. In
contrast, the absolute $k\ge64$ exclusion and the resulting
uniform finite cutoff in this section require that $a$ be divisible
by the complete slope-difference lcm. They must not be transferred
to a smaller multiplier that only makes the actual edges pairwise
coprime.

## 5. The adjacent labels and the remaining scope

For $r=1$, the necessary Laurent inequality already forces
$\mathcal P(z)\ge-1/2$ everywhere, because
$\mathcal A=2\mathcal P+1$. At $z=A_1+1/2$, the first pair
contributes $-1/4$, while every other pair contributes at least
$(3/2)(5/2)=15/4$. Thus

$$
              \mathcal P(A_1+1/2)
                   \le-\frac14(15/4)^{k-1}<-\frac12
$$

for $k\ge2$, contradicting nonnegativity. Reversing the block
labels negates $\mathcal B$ and preserves all inequalities above;
equivalently one may use reciprocity, without claiming that it
preserves the modular root at one.

The finite source and its complete conditional private-root fibers
remain acquired. The inequalities establish no factorization lower
bound and make no assertion about other exponent patterns. They also
do not discard a reducible completion merely because its whole real
polynomial changes sign. The source note's separate low-trace
irreducibility statements can be combined with this result only in
their stated range; actual generated-unit rank and every proper-gcd
exit remain separate possibilities.

All statements in this note are ordinary proofs. No numerical
experiment, dependency build, signature-admission probability, or new
Lean claim is used.
