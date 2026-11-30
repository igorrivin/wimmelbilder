# A calibrated value bound for short rational parents

The [deterministic parent-point source](deterministic-parent-point-source.md)
acquires clustered primitive points with $`G(P_i)=-p_i`$ and preserves
their original parent incidences. Its small rational values impose an
additional restriction on an equal-target field completion. The public
root congruence makes one leading coefficient at least $`N`$ in
absolute value. A weighted version of the
[real-center argument](real-center-point-bound.md) then proves

$$
                   Nq^{d-2}\le(2P_{\max})^d.                 \qquad(1)
$$

Here $`q`$ is the positive gcd of the pair determinants, and the
common target is a positive divisor of $`q^2`$. More generally, when
the actual integer form is primitive and its equal-value ratios are
global units, the same argument gives $`N\le(2P_{\max})^d`$ without
the restriction $`v\mid q^2`$: Section 5 proves the necessary
divisibility $`v\mid q^d`$.

These are deterministic necessary conditions. At the guarded short-parent
schedule below they fail, so these completions do not exist. The point
source itself remains valid. Factor exits and constructions outside the
stated common-field and global-unit hypotheses are not excluded.

## 1. Exact assumptions and a calibrated coordinate chart

Supply an integer $`N>1`$, an integer source vector $`E=(r,Q)`$
with $`Q\ne0`$, and distinct projective integer points
$`P_i=(a_i,b_i)`$. Suppose

$$
 G(X,Y)=QX-rY,\qquad G(P_i)=-p_i,\qquad
                         0<p_i\le P_{\max}.
$$

The actual application has distinct positive prime parents and primitive
points. The inequality only uses the displayed positive parent values
and the nonzero pair determinants. Set

$$
 D_{ij}=a_i b_j-a_j b_i,\qquad
                    q=\gcd_{i<j}|D_{ij}|>0.
$$

Let $`d=2g+1\ge3`$, and supply at least $`g+2`$ points. Suppose an
integer homogeneous form $`F`$ of degree $`d`$ is irreducible over
$`\mathbb Q`$, has one real embedding, and satisfies

$$
 F(P_i)=v>0,\qquad v\mid q^2,\qquad F(r,Q)\equiv0\pmod N.
                                                               \qquad(2)
$$

The divisibility condition is the existing sufficient condition for
global-unit ratios; no assertion that every possible unit construction
must use it is made here. All of (2), including the actual root
congruence, belongs to the completion being tested.

Use the rational vector $`V=(-1/Q,0)`$ and put

$$
 H(X,Y)=F(XE+YV),\qquad c_i=b_i/Q.
$$

The basis $`(E,V)`$ has determinant one, and the point identity is

$$
                 P_i=c_iE+p_iV,\qquad H(c_i,p_i)=v.
$$

Consequently

$$
              D_{ij}=c_i p_j-c_j p_i,\qquad |D_{ij}|\ge q.
                                                               \qquad(3)
$$

Although the other coefficients of $`H`$ may be rational, its leading
coefficient is the actual integer

$$
                       A=H(1,0)=F(r,Q).
$$

It is nonzero: otherwise $`F`$ would have a rational projective root
and hence a rational linear factor, contrary to irreducibility in
degree greater than one. The last condition in (2) therefore gives
$`|A|\ge N`$. The invertible rational change preserves the field and
its signature, and this nonzero leading coefficient puts every root
in the finite chart.

No inverse modulo $`N`$ is used in this argument. The separate unit
gates needed by a modular field map remain part of its source.

## 2. Weighted center avoidance

The real factorization is

$$
 H(X,Y)=A(X-tY)
          \prod_{j=1}^{g}\bigl((X-u_jY)^2+w_j^2Y^2\bigr).
$$

There are $`g+1`$ real centers $`t,u_1,\ldots,u_g`$. A center
$`z`$ cannot satisfy

$$
 |c_i-zp_i|<\frac{q}{2P_{\max}},\qquad
 |c_j-zp_j|<\frac{q}{2P_{\max}}
$$

at two different points. Indeed the determinant identity and the
triangle inequality would give

$$
 \begin{aligned}
 |D_{ij}|
 &\le |c_i-zp_i|p_j+|c_j-zp_j|p_i\\
 &<\frac{q(p_i+p_j)}{2P_{\max}}\le q,
 \end{aligned}
$$

contradicting (3). If every one of $`g+2`$ selected points were
close to some center, choosing one such center for each would therefore
give an injection into only $`g+1`$ centers. Some point instead obeys

$$
 |c_i-tp_i|\ge\frac q{2P_{\max}},\qquad
 |c_i-u_jp_i|\ge\frac q{2P_{\max}}\quad\text{for every }j.
$$

At that point every quadratic factor is at least
$`(q/(2P_{\max}))^2`$. Multiplication yields

$$
              v=|H(c_i,p_i)|
                 \ge |A|\left(\frac q{2P_{\max}}\right)^d
                 \ge N\left(\frac q{2P_{\max}}\right)^d.
$$

Since $`v\le q^2`$ and $`q>0`$, canceling $`q^2`$ proves
(1). In particular $`q\ge1`$ and $`d\ge3`$ imply

$$
                              N\le(2P_{\max})^d.               \qquad(4)
$$

A large determinant gcd cannot repair a violation: its factor
$`q^{d-2}`$ occurs on the left of (1). No lower bound for the
individual parents, comparable-size hypothesis, angular width, or
coefficient-height restriction was used.

## 3. The actual short-parent schedule fails this completion

The [degree-flexible one-point source](degree-flexible-planted-point.md)
uses the actual integer

$$
 e_0=\left\lfloor\frac{n-5}{9008d}\right\rfloor-1,
       \qquad Y_0=2^{e_0},\qquad Y_0<p_i\le2Y_0,
$$

where $`n=\mathrm{bitlength}(N)`$. On its guarded branch
$`d\ge5`$ and $`e_0\ge2`$. Replacing its rational-point operation
by the deterministic cofactor-one compiler would give

$$
              (2P_{\max})^d\le2^{d(e_0+2)}.
$$

The floor definition gives
$`9008d(e_0+1)\le n-5`$. Since $`d>0`$ and $`e_0\ge2`$,

$$
                  d(e_0+2)\le n-5<n-1.
$$

But $`N\ge2^{n-1}`$, contradicting (4). This is an exact
contradiction on every guarded input, not an eventual probability
estimate. It applies when there are at least $`(d+3)/2`$ points
and all the completion conditions in (2) are imposed.

It does not contradict the existing one-point theorem, which has
neither the surplus point count nor these common targets. Section 5
extends the contradiction to arbitrary positive common values when the
actual primitive form has global-unit ratios. Merely increasing the
target cannot repair that case. Larger parent labels, nontrivial rational
cofactors that enlarge $`|G(P_i)|`$, different signatures, and sources
without these common global-unit ratios remain outside this conclusion.
The deterministic point algorithm preserves its private fibers, but
that fact cannot supply a field ruled out by the inequality.

All determinants, gcds and comparisons in (1) have polynomial bit
cost in the written point data and degree. The bound gives no lower
bound for factoring in general and does not estimate any earlier
proper-factor exit.

## 4. The exact integer common-target test remains executable

For $`m`$ supplied primitive projectively distinct points and
$`d\ge m-1`$, form the integer evaluation matrix

$$
 E_{ij}=a_i^{d-j}b_i^j,\qquad 0\le j\le d.
$$

It has row rank $`m`$: products of the other points' vanishing linear
forms, multiplied by a Bezout linear form for the selected point to
reach degree $`d`$, give rational interpolation at that point alone.
Acquire Smith normal form with multiplier matrices,

$$
 UEV=\begin{pmatrix}\mathrm{diag}(s_1,\ldots,s_m)&0\end{pmatrix},
                    \qquad s_i>0.
$$

For the all-ones column $`\mathbf1`$, the integer common-value
condition is exactly $`s_i\mid v(U\mathbf1)_i`$ for every row.
Thus its positive targets are precisely the multiples of

$$
       v_{\min}=\mathrm{lcm}_{1\le i\le m}
                \frac{s_i}{\gcd(s_i,(U\mathbf1)_i)}.
$$

Some positive common target dividing $`q^2`$ exists if and only if
$`v_{\min}\mid q^2`$. On acceptance, solve the diagonal system
at the maximal target $`q^2`$ and apply $`V`$ to acquire actual
integer coefficients. This is polynomial bit work, including the
multiplier matrices and intermediate integer sizes, by the
[Kannan--Bachem normal-form algorithms](https://epubs.siam.org/doi/abs/10.1137/0208040).
The matrix entries have $`O(d\log(2+\max_i(|a_i|+|b_i|)))`$ bits.
No determinant factorization is needed by this test.

If $`d\ge m`$, $`\gcd(r,Q)=1`$, and every $`G(P_i)`$ is a
verified unit modulo $`N`$, the root congruence is separately
acquired. Set

$$
 L(X,Y)=\prod_i(b_iX-a_iY),
       \qquad L(r,Q)=(-1)^m\prod_iG(P_i).
$$

Extended gcd supplies an integer linear form $`T`$ with
$`T(r,Q)=1`$. Replace an acquired equal-value form $`F_*`$ by

$$
              F_*+cL T^{d-m},\qquad
              c\equiv-F_*(r,Q)L(r,Q)^{-1}\pmod N.
$$

This preserves every point value and imposes the public root with
polynomial written height and work. It does not prove irreducibility,
the desired signature, or a positive probability of a useful field.
In particular, on the short-parent inputs of Section 3 any form
obtained this way necessarily fails at least one of those remaining
field conditions. Smith-normal-form acquisition and this source
correction are ordinary algorithms; the finite geometric proof does
not formalize them.

## 5. Global units force a degree-power target bound

Retain the points, source-root congruence, irreducibility and one-real
signature of Section 1. Now suppose that $`F`$ is **primitive** and
that its common positive value $`v`$ is arbitrary. For a root
$`\alpha`$ of $`F(X,1)`$, assume that the actual ratios

$$
           \eta_{ij}=\frac{a_i-b_i\alpha}{a_j-b_j\alpha}
$$

are global units. It is enough to assume this for the ratios against
one anchor, since quotients give all other pairs. The denominators
are nonzero because the point values are nonzero.

Fix distinct $`i,j`$. Their nonzero determinant makes this a
nonconstant invertible rational fractional-linear change of
$`\alpha`$. Thus $`\eta_{ij}`$ generates the same degree-$`d`$
field. The degree-$`d`$ polynomial

$$
              \Phi_{ij}(Z)=\frac{F(P_i-ZP_j)}{v}
$$

has root $`\eta_{ij}`$, constant coefficient one and leading
coefficient $`(-1)^d`$. Up to that sign it is the monic minimal
polynomial of $`\eta_{ij}`$. Integrality of the unit therefore
gives $`\Phi_{ij}\in\mathbb Z[Z]`$. Homogenizing gives

$$
       H_{ij}(X,Y)=\frac{F(XP_i-YP_j)}v\in\mathbb Z[X,Y].
$$

Let $`T_{ij}`$ be the integer matrix with columns $`P_i,-P_j`$.
Its determinant is $`-D_{ij}`$. Substituting its integer adjugate
into this identity gives

$$
 v H_{ij}\bigl(\mathrm{adj}(T_{ij})(X,Y)\bigr)
                     =(-D_{ij})^d F(X,Y).
$$

Hence $`v`$ divides $`D_{ij}^d`$ times every coefficient of
$`F`$. The primitive coefficients have an integer Bezout combination
equal to one, so $`v\mid D_{ij}^d`$. Taking the gcd over all pairs
proves the exact necessary condition

$$
                               v\mid q^d.
$$

The weighted lower bound from Section 2 now gives

$$
 q^d\ge v\ge N\left(\frac q{2P_{\max}}\right)^d,
              \qquad N\le(2P_{\max})^d.
$$

This removes the earlier sufficient small-target restriction for the
primitive global-unit case. It needs no maximal-order computation,
prime-factor oracle, or source-probability assumption. The exact
short-parent contradiction in Section 3 consequently applies to
arbitrarily large common targets as well, under these hypotheses.

The primitive-form condition and the root congruence concern the same
written form. If a source instead supplies content $`c>1`$, its
primitive part preserves the root modulo $`N`$ when $`c`$ is a
verified unit modulo $`N`$; then this argument applies to that part
and the common target $`v/c`$. A proper gcd of $`c`$ with $`N`$
is a separate factor exit. A full gcd cannot be silently canceled.
Without such a condition the primitive reduction need not retain the
required $`N`$-multiple leading value.

The finite module derives the geometric bound for a supplied cap
$`M\le q^d`$. The minimal-polynomial, homogenization and primitive
content argument acquiring that cap is the ordinary proof above.
