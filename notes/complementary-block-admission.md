# Complementary block exclusions and a direct square-product event

For the actual separated growing block source, every complementary
completion with odd $1\le r\le2k-3$, $k\ge3$, and exponents
$e_A=(2k+1+r)/2$, $e_B=(2k+1-r)/2$ is irreducible for every
integer completion parameter. Section 5 proves this stronger statement
from the exact degree and size of the block interpolant. The exchanged
labels obey the same conclusion. Together with the separate
[nonnegative bound](complementary-block-nonnegative-bound.md) and
[adjacent-label proof](central-block-label-exclusion.md), this removes
these labels from the current whole-field signature route. For $k=3$
and $r=1$, the same paired-evaluation nonnegative argument still
applies, as stated explicitly at the end of Section 5.

The earlier norm calculation remains useful for more general block
certificates: when $k>r+1$, a reducible complementary completion forces
the total integer coefficient product to be a square. Independently of
any field completion, that public event permits a direct comparison
with the saved product root, giving a proper factor with conditional
probability $1/2$. The square test therefore remains an actual source
event even where the complementary completions are all irreducible.
No useful frequency for that event is proved. Smaller actual
generated-unit ranks and early proper-gcd exits are not excluded.

## 1. The literal trace-three completion

Use the [growing source](growing-block-square-source.md), put $s=2k$,
and write

$$
 M_A(Z)=\prod_{i\in A}(Z-C_i),\quad
 M_B(Z)=\prod_{i\in B}(Z-C_i),\quad M=M_AM_B.
$$

The coefficients are distinct positive integers at least two. The
general ideal certificate supplies an integer polynomial $R$ of
degree below $s$ with $R=0\pmod {M_A}$ and $R=Z\pmod {M_B}$.
Define

$$
 V_3(Z)=Z^3+3Z,\qquad U_3(Z)=Z^2+1,\qquad
 R_3=\mathrm{rem}_{M}\bigl((Z^2+3)R\bigr).
$$

Thus $R_3$ is integral, is zero modulo $M_A$, and equals $V_3$
modulo $M_B$. It is nonzero because $V_3(C_i)>0$ in block $B$.
Writing $d_3=\deg R_3$, one has $k\le d_3<s$. In particular
$d_3>4$ under the stated $k\ge5$ guard.

The actual polynomial

$$
                       J_3=\frac{R_3(R_3-V_3)}{M}
$$

is integral. Since $\deg V_3=3<d_3$, it has exact degree
$2d_3-s<d_3$ and leading coefficient $\mathrm{lc}(R_3)^2$.

Let $H(Y)=\prod_i(Y^2+C_iY-1)$ and $z=Y^{-1}-Y$.
The trace identities

$$
             y^{-3}-y^3=V_3(z),\qquad
             \frac{y^3+y^{-3}}{y+y^{-1}}=U_3(z)
$$

give a literal integer interpolant

$$
                   P_*(Y)=Y^{s+1}\bigl(Y^3+R_3(Y^{-1}-Y)\bigr).
$$

It has degree at most $2s$, constant zero, and values
$Y^{s+4}$ on block $A$ and $Y^{s-2}$ on block $B$.
Consequently every monic constant-one degree-$2s+2$ completion for
this label has the exact form

$$
                 F_t=H(Y)(Y^2+tY+1)+P_*(Y),\qquad t\in\mathbb Z.
$$

No public-root congruence is used in the exclusion below.

## 2. The actual norm and the two impossible cases

In $Y^2+ZY-1=0$, one has $H=M Y^s$. Reducing the preceding
formula to constant and linear coordinates gives

$$
 \frac{F_t}{Y^s}
   =(U_3+2M)+\bigl(R_3-Z^3-2Z+(t-Z)M\bigr)Y.
$$

Its norm, using $N(a+bY)=a^2-Zab-b^2$, is exactly

$$
 R_{F_t}=1+
 M\bigl[(Z^2+4)U_3-J_3+t(V_3-2R_3)\bigr]
 +M^2(Z^2+4-t^2).
$$

If $F_t$ were reducible, the
[component-degree argument](growing-block-critical-path.md) gives
exactly two irreducible factors counted with multiplicity. Their
norm quotients $U,V$ satisfy

$$
 R_f=\epsilon+MU,\quad R_g=\epsilon+MV,\quad
 \deg U+\deg V=2.
$$

Comparison of the actual remainder modulo $M$ gives

$$
 \epsilon(U+V)=(Z^2+4)U_3-J_3+t(V_3-2R_3),\qquad
 UV=Z^2+4-t^2.
$$

Every term on the first right side except $-2tR_3$ has degree
below $d_3$: the fixed term has degree four, $V_3$ has degree
three, and $\deg J_3<d_3$. Its left side has degree at most
two. Hence $t=0$.

The quadratic $UV=Z^2+4$ is irreducible over $\mathbb Q$.
One quotient is a constant $\pm1$, and the other is its signed
copy of $Z^2+4$. Therefore

$$
 J_3=(Z^2+4)(Z^2+1)\mp(Z^2+5).
$$

The two possibilities are

$$
                     J_3=Z^4+4Z^2-1,\qquad
                     J_3=(Z^2+3)^2.
$$

The first is already impossible at zero:
$M(0)=\prod_i C_i>0$, $V_3(0)=0$, and
$M(0)J_3(0)=R_3(0)^2\ge0$, whereas the proposed constant is
minus one. This avoids needing a separate quartic irreducibility test.

In the second case $\deg J_3=4$, so $d_3=k+2$.
The literal divisibilities supply integral quadratics $L_A,L_B$ with

$$
 R_3=M_A L_A,\qquad R_3-V_3=M_B L_B,\qquad
                         L_A L_B=(Z^2+3)^2.
$$

Both quadratics have the same leading coefficient. Since $Z^2+3$
is irreducible over $\mathbb Q$, they must both equal
$\delta(Z^2+3)$ for one $\delta\in\{1,-1\}$. Subtracting
the two expressions for $R_3$ and cancelling $Z^2+3$ gives

$$
                              M_A-M_B=\delta Z.
$$

These are split monic integer polynomials of degree $k$. The
[self-contained characteristic-two and characteristic-three restriction](growing-block-critical-path.md)
forces $k\le3$, contrary to $k\ge5$. Thus the second case is
impossible too, proving irreducibility for every integer $t$.

The reciprocal exchanges the two block exponents and preserves
irreducibility, so it proves the assertion for $e_A=k-1$, $e_B=k+2$
as well. Reciprocity need not preserve the modular root at one;
the proof excludes every integer parameter before that gate.

## 3. A general complementary-trace mechanism

Let $r\ge1$ be odd and assume $k>r+1$. Define the actual integer
polynomials

$$
 V_r(Z)=y^{-r}-y^r,\qquad
 U_r(Z)=\frac{y^r+y^{-r}}{y+y^{-1}},\qquad
                         Z=y^{-1}-y.
$$

They have degrees $r$ and $r-1$, respectively. $V_r$ is divisible
by $Z$, has leading coefficient one, and is positive at $Z>0$;
$U_r(0)=1$. Explicitly, $U_1=1$, $U_3=Z^2+1$,
$V_1=Z$, $V_3=Z^3+3Z$, and both sequences satisfy
$S_{r+2}=(Z^2+2)S_r-S_{r-2}$ for odd $r\ge3$.
The identities follow from $y^2+Zy-1=0$, and the recurrence proves
integrality, degrees, leading coefficients and the displayed value
at zero. Positivity of $V_r$ follows from $0<y<1$ when $Z>0$.

Acquire

$$
 R_r=\mathrm{rem}_{M}\bigl((V_r/Z)R\bigr),\qquad
 J_r=R_r(R_r-V_r)/M.
$$

Again $d_r=\deg R_r\ge k>r+1$, $d_r<s$, and
$\deg J_r=2d_r-s<d_r$, with square leading coefficient.
The complementary exponents are

$$
             e_A=(s+1+r)/2,\qquad e_B=(s+1-r)/2.
$$

Their literal completion is obtained by replacing $Y^3,R_3$ above
with $Y^r,R_r$. It is an integer polynomial because the powers
in $Y^{s+1}R_r(Y^{-1}-Y)$ are nonnegative and
$s+1+r\le2s$. The exact same norm calculation gives

$$
 R_{F_t}=1+
 M\bigl[(Z^2+4)U_r-J_r+t(V_r-2R_r)\bigr]
 +M^2(Z^2+4-t^2).
$$

Reducibility forces $t=0$ by its highest $R_r$ coefficient, and then

$$
                         J_r=(Z^2+4)U_r\pm(Z^2+5).
$$

This is an exact necessary polynomial test in universal degree
$r+1$, coupled to the acquired coefficient blocks. It does not assume
that a factorization pattern valid at $r=3$ persists at larger $r$.
The polynomials and tests have polynomial bit cost in the expanded
source and numerical $r$.

This calculation uses distinct positive integer coefficient blocks
and their integral block certificate. It does not use separation of
the two blocks or the growing source's mandatory translation bound.
Thus its square-product consequence below applies to that more general
certificate setting as well.

## 4. Every such reducible candidate has a direct square-product test

At $Z=0$, the two universal possibilities have constants minus one
and nine, because $U_r(0)=1$. The minus-one case is impossible by
positivity of $M(0)$. The remaining case gives

$$
                       R_r(0)^2=9\prod_i C_i.
$$

Thus $3\mid R_r(0)$ and the total integer coefficient product
$\prod_i C_i$ is a perfect square. This necessary event can be
tested before the exponent search by one integer square root.

If it occurs, let $q>0$ be that public integer square root, and let
$Z_0$ be the product of all retained private seed roots modulo $N$.
Then $Z_0^2\equiv q^2\pmod N$, and $q$ is a unit modulo $N$.
Conditional on the entire public transcript, $Z_0$ is uniform on the
four roots of this square: the source retained every independent
private root fiber. Hence $\gcd(Z_0-q,N)$ is a proper factor with
probability $1/2$. All work is polynomial in the acquired data.

There is an equivalent exact test using the source's general ideal
certificate. Write

$$
 P_A^0=\prod_{i\in A}C_i,\qquad P_B^0=\prod_{i\in B}C_i,
 \qquad K=\gcd(P_A^0,P_B^0),\qquad
 a=P_A^0/K,\quad b=P_B^0/K.
$$

The source theorem also identifies $K$ with the absolute cross-block
resultant. The positive integers $a,b$ are coprime, and
$\prod_iC_i=K^2ab$. Thus the square-product event is exactly that
both $a$ and $b$ are integer squares. This equivalence follows from
coprimality; implementing it uses only products, gcd, exact division
and integer square roots, without factoring $K$, $a$ or $b$.

For a complete fresh trial, run the growing source, return any proper
factor exit, and otherwise perform this direct square test and root
comparison. Let $\mu$ be a uniform history-conditional expected cost
bound for the entire trial, including all source retries and these
tests. It is polynomial in $n,k$ by the actual source theorem.
Suppose, additionally, that for every surviving history the probability
of either an early proper factor or a source output with square
coefficient product is at least $\pi>0$. Conditional trial success
is then at least $\pi/2$. Summing the surviving-trial probabilities
gives complete expected work at most $2\mu/\pi$. This argument does
not require within-trial cost to be independent of success.

The useful lower bound on $\pi$ is not established. This is a direct
comparison on a publicly recognizable event, not an algorithm for
forcing that event. A failed comparison does not supply new independent
roots of the same public source without another paid source operation.

The necessary square-product condition concerns reducible completions
in the guarded complementary regime. For the actual separated source,
the stronger result below excludes those completions throughout the
stated range, while the direct integer-square test remains independent
of that exclusion. The
[complete translation selector](block-square-product-selector.md)
further proves that only the canonical positive CRT translation can
pass this test; changing only the translation cannot enlarge its event.
No new Lean statement, numerical experiment or complete factoring rate
is claimed.

## 5. Exact degree excludes the full actual complementary range

Assume now the actual source, with $k\ge3$, $s=2k$, and odd
$1\le r\le s-3$. All coefficients in block $A$ lie strictly
below all coefficients in block $B$. Put

$$
                 L=\min_i C_i,\qquad D=\max_i C_i-L\ge1.
$$

The polynomial $R_r$ still denotes the unique degree-below-$s$
interpolant that is zero in block $A$ and $V_r$ in block $B$.
The integral block certificate acquires it by the same monic remainder
as before. No assumption $k>r+1$ is needed in this section.

Let $T$ be the degree-below-$k$ interpolant to $V_r/M_B$ on the
$A$ nodes. Then

$$
                         V_r-R_r=M_BT.
$$

On the interval containing the $A$ nodes,

$$
 \frac{V_r(x)}{M_B(x)}
       =(-1)^k V_r(x)\prod_{j\in B}(C_j-x)^{-1}.
$$

Every derivative of $V_r$ is nonnegative at positive $x$, while
every derivative of the reciprocal product is positive there. The
divided-difference mean-value formula for $[x^{k-1}]T$, retaining
only the term that differentiates the reciprocal
product $k-1$ times, gives

$$
 |[x^{k-1}]T|
 \ge\binom{2k-2}{k-1}\frac{L^r}{D^{2k-1}}>0.
$$

Indeed, after division by $(k-1)!$, that derivative is the sum
over $m_1+\cdots+m_k=k-1$ of
$\prod_j(C_j-x)^{-m_j-1}$. There are
$\binom{2k-2}{k-1}$ terms; every distance is at most $D$,
and $V_r(x)\ge L^r$. Hence $\deg T=k-1$. Since
$r<s-1$, the displayed polynomial identity proves the exact facts

$$
 \deg R_r=s-1,\qquad
 |\mathrm{lc}(R_r)|
 \ge\binom{2k-2}{k-1}\frac{L^r}{D^{s-1}},\qquad
 \deg J_r=s-2,\quad
 \mathrm{lc}(J_r)=\mathrm{lc}(R_r)^2.
$$

The source also forces the following inequality before any completion
or signature test:

$$
                              L>(5D)^k.
$$

Here is its direct source proof. Write the source's common translation
as $m_0$, so $A_i=m_0+d_i$, $B_j=m_0+Gq_j$, and set
$K=\prod_{i,j}(Gq_j-d_i)$. The integral certificate makes both
block products positive multiples of $K$. Since every $B_j$ exceeds
every $A_i$,

$$
 K\le\prod_jB_j-\prod_iA_i\le kD(L+D)^{k-1}.
$$

The actual source has $K>G^{k^2}$, $D<Gq_{\max}$,
$G>(2Nq_{\max})^k$, and $q_{\max}\le(2k+1)N$.
If $L\le(5D)^k$, substitution in the preceding estimate gives

$$
       (2N/5)^{k(k-1)}
          <k2^{k-1}q_{\max}\le k2^{k-1}(2k+1)N.
$$

This is impossible for $k\ge3$, $N\ge5k$: after dividing by
$N$, the left side is at least $(2/5)(2k)^{k+2}$, which is
larger than $k2^{k-1}(2k+1)$. The source preprocessing ensures
the required lower bound on $N$. This proof of $L>(5D)^k$
does not assume nonnegativity of a completion.

Now suppose an integer completion $F_t$ is reducible. The component
degree and norm comparison from Section 2 still applies, including
possible repeated factors. Its coefficient of $M$ must have degree
at most two. The term $-2tR_r$ has degree $s-1$, while every
other term in

$$
                (Z^2+4)U_r-J_r+t(V_r-2R_r)
$$

has degree at most $s-2$. Therefore $t=0$. If $r\le s-5$,
then $(Z^2+4)U_r$ has degree $r+1<s-2=\deg J_r$,
so the required degree-at-most-two condition is impossible.

The only remaining odd case is $r=s-3=2k-3$. Its two leading
terms could cancel only if $\mathrm{lc}(R_r)^2=1$, because
$(Z^2+4)U_r$ is monic of degree $s-2$. But the source bound
and the exact divided-difference bound give

$$
 \begin{aligned}
 |\mathrm{lc}(R_r)|
 &\ge\binom{2k-2}{k-1}\frac{L^{2k-3}}{D^{2k-1}}\\
 &>5^{k(2k-3)}D^{\,2k^2-5k+1}>1.
 \end{aligned}
$$

The exponent of $D$ is already four when $k=3$, and increases
thereafter. This excludes the boundary case too. Reciprocity proves
the same irreducibility for the exchanged labels; preservation of the
modular root under reciprocity is not assumed or needed.

Thus the actual separated source has no reducible complementary
completion for any odd $1\le r\le2k-3$, $k\ge3$, or any
integer parameter. For $r\ge3$, the separate quantitative
nonnegative theorem has exactly this $k\ge3$ guard. For $r=1$,
the paired-evaluation argument in the adjacent-label note forces
$M(Z)\ge-1/2$ at every real $Z$ if $F_t\ge0$; an integer
strictly between the first two coefficient nodes has $M(Z)\le-1$.
That argument needs only the actual gaps greater than two and also
works when $k=3$, independently of the stronger guard on that note's
original irreducibility proof. Hence none of these completions is
globally nonnegative. An irreducible monic even-degree polynomial
that is not nonnegative has real roots, and its full degree $2s+2$
then fails the current field-rank criterion $d+r_{\mathrm{real}}
\le2s+2$.

Neither conclusion rules out stronger tests on the actual generated
unit group, proper-gcd exits, other exponent labels, or changed block
geometries. The direct square-product source event in Section 4
remains valid without a reducible field completion.
