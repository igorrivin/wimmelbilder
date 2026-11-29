# A complete bounded-height catalogue of quadratic unit resultants

Let $A\in\mathbb Z[T]$ be monic of degree $g\ge2$, with $g$
distinct real roots, and with all coefficients of absolute value at
most $2^H$, where $H\ge1$. For a supplied integer $L\ge1$, put
$U=2^L$. There is a deterministic algorithm, uniform in $g,H,L$,
that lists every integer pair

$$
 |B|\le U,\qquad |C|\le U,\qquad
 \left|\mathrm{Res}_T(A,T^2+BT+C)\right|=1
$$

in time polynomial in $g,H,L$. The output itself has polynomial
cardinality. Both variables are searched together; the algorithm
does not enumerate constant-term lifts or scan the numerical box.

The proof combines rational sign margins, strict concavity, and exact
integer-hull enumeration in dimension two. All arguments and bit-cost
claims in this note are ordinary mathematics. The previously checked
quadratic compiler supports exact final verification, but does not
formalize the geometric theorem below.

## 1. An integer norm and a uniform separation margin

Write the distinct real roots of $A$ as $\alpha_1,\ldots,\alpha_g$
and define the affine functions of the coefficient pair

$$
 \ell_i(B,C)=\alpha_i^2+B\alpha_i+C,
 \qquad E(B,C)=\prod_{i=1}^g\ell_i(B,C).
$$

The monic resultant formula identifies $E$ with
$\mathrm{Res}(A,T^2+BT+C)$. In particular, $E(B,C)$ is an integer
when $B,C$ are integers. Choose the explicit integer bounds

$$
 R=2^H+1,\qquad M=R^2+UR+U+1.
$$

Cauchy's root bound gives $|\alpha_i|\le R$. Throughout the entire
real box $[-U,U]^2$, every $|\ell_i|$ is less than $M$. Therefore,
at an integer pair for which $E\ne0$,

$$
 1\le |E|\le |\ell_i|M^{g-1},
 \qquad |\ell_i|\ge M^{-(g-1)}\quad\text{for every }i.
$$

This lower bound uses the actual nonzero integer resultant. It does
not assume a separation oracle or a lower bound restricted to unit
solutions.

Let $q=(g-1)\lceil\log_2 M\rceil$ and $\tau=2^{-q}$. Thus
$0<\tau\le M^{-(g-1)}$, with a polynomial-bit rational description.
Choose rational approximants $a_i$ to the roots so that

$$
 |a_i-\alpha_i|\le\varepsilon\le
       \min\left(1,\frac{\tau}{4(2R+U+1)}\right).
$$

Define the rational affine forms

$$
                         \widetilde\ell_i(B,C)=a_i^2+Ba_i+C.
$$

For every real pair in the box, not merely for lattice points,

$$
 |\widetilde\ell_i-\ell_i|
 \le\varepsilon(2R+U+1)\le\tau/4.
$$

For a sign vector $\sigma\in\{1,-1\}^g$, consider the closed
rational polygon

$$
 P_\sigma=\{(B,C)\in[-U,U]^2:
                   \sigma_i\widetilde\ell_i(B,C)\ge\tau/2
                   \text{ for every }i\}.
$$

These polygons have three exact properties.

- Every bounded integer pair with $E\ne0$ belongs to the polygon
  having its true sign vector, because its signed approximate values
  are at least $3\tau/4$.
- No integer pair with $E=0$ belongs to any polygon: at least one
  true factor is zero, and its approximate absolute value is at most
  $\tau/4$.
- Every real point of $P_\sigma$ lies in the true sign cell, with
  $\sigma_i\ell_i\ge\tau/4>0$ for all $i$.

The last property is needed for concavity on the whole polygon.
Exact zero resultants require no exceptional-point enumeration or
factorization of the low-degree factors of $A$; the margin strips
exclude them automatically.

## 2. Only polynomially many sign cells are acquired

There is no loop over all $2^g$ sign vectors. Arrange the $g$ rational
lines $\widetilde\ell_i=0$ in the coefficient plane. Their number of
full-dimensional cells is at most $1+g(g+1)/2$, including degeneracies
such as parallel or coincident lines only decreases this number.

Concretely, start with the box and insert the lines one at a time,
splitting the current rational polygons and keeping their
full-dimensional pieces and sign labels. This is a polynomial-size
planar arrangement computation. For each resulting sign label, form
the corresponding $P_\sigma$ using the margin inequalities, and
discard it if empty. Each has at most $g+4$ displayed inequalities.

Discarding lower-dimensional arrangement pieces loses no relevant
lattice point. Every integer point with nonzero resultant has strict
approximate signs, and has a small neighborhood preserving them.
Even if it is on the box boundary, an inward part of that neighborhood
lies in a full-dimensional cell. Its point is retained in the closed
margin polygon. Thus at most $O(g^2)$ acquired polygons contain all
the possible answers.

## 3. Unit points are vertices of the actual integer hull

On a true sign cell define

$$
 f(B,C)=\log|E(B,C)|
               =\sum_{i=1}^g\log\bigl(\sigma_i\ell_i(B,C)\bigr).
$$

For a nonzero vector $v=(v_B,v_C)$ its Hessian has quadratic form

$$
 v^{\mathsf T}(\nabla^2 f)v
     =-\sum_{i=1}^g\frac{(\alpha_i v_B+v_C)^2}{\ell_i(B,C)^2}<0.
$$

The strict inequality follows because the distinct roots
$\alpha_1,\alpha_2$ make the vectors $(\alpha_1,1)$ and
$(\alpha_2,1)$ linearly independent. Hence $f$ is strictly concave
on every margin polygon. This uses $g\ge2$ and the stated simple,
totally real hypothesis.

Let $S_\sigma=P_\sigma\cap\mathbb Z^2$ and
$I_\sigma=\mathrm{conv}(S_\sigma)$. It is the convex hull of a finite
set, since the box is bounded. Every member of $S_\sigma$ has nonzero
integer resultant, so $f\ge0$ at all those lattice points.

Suppose $z\in S_\sigma$ has $|E(z)|=1$, but is not a vertex of
$I_\sigma$. Express it as a convex combination of vertices of this
integer hull, with at least two distinct vertices having positive
weights. These vertices belong to $S_\sigma$. Strict concavity gives

$$
                 0=f(z)>\sum_j\lambda_j f(v_j)\ge0,
$$

a contradiction. Thus every unit-resultant point is an integer-hull
vertex. This conclusion also covers a segment or a point integer
hull; no full-dimensionality of $I_\sigma$ is assumed.

Logarithms and Hessians are used only to prove this vertex property.
The enumeration algorithm never evaluates them.

## 4. Exact enumeration and all bit costs

The required fixed-dimensional bound and enumeration are supplied by
[Cook--Hartmann--Kannan--McDiarmid, *On integer points in polyhedra*,
Theorem 2.1 and Remarks 2.4--2.5, printed pp. 29 and 31](https://www.math.uwaterloo.ca/~bico/papers/ippoints.pdf).
For a rational polyhedron in dimension two, described by $m$
inequalities of encoding size at most $\phi$, their bound is
$48m^2\phi$ integer-hull vertices. Their fixed-dimensional algorithm
enumerates them in polynomial time; this is an enumeration result,
not only a cardinality bound.

The constructive alternative in their optimization-oracle formulation
also fits the acquired polygon machinery. Integer linear optimization
over a bounded rational polygon can be performed by binary search on
the objective value using integer feasibility, with lexicographic tie
breaking. Coordinate extrema initialize a hull. Maximizing outward
edge normals either certifies its edges or adds a new actual hull
vertex. Empty, point, and segment cases are detected separately.
Only polynomially many additions are possible by the vertex bound.

Here the inputs to those algorithms have uniformly polynomial bit
size. More explicitly:

- $\log_2 M=O(H+L)$, so $q=O(g(H+L))$. The required root-approximation
  precision is $O(g(H+L))$ bits, with an additional polynomial
  separation budget if first isolating individual roots.
- Such approximations are acquired by exact Sturm isolation and
  dyadic refinement in polynomial bit work. A direct separation
  budget is available: the nonzero discriminant of the monic simple
  integer $A$ has absolute value at least one, while every root
  difference is at most $2R$. Therefore the smallest root difference
  is at least $(2R)^{-(g(g-1)/2-1)}$. A polynomial number of
  refinement levels isolates and approximates all roots. At each
  level at most $g$ root-containing intervals need refinement;
  exact rational endpoints that are roots are recorded separately.
  Fraction-free Sturm or subresultant arithmetic has polynomial
  coefficient size: its coefficients are determinants of polynomial
  size formed from the integer input coefficients. After isolation,
  approximate a little more accurately than required and round to the
  stated dyadic precision; the output $a_i$ need not retain the larger
  denominators used to separate very close roots.
- The $a_i$, $a_i^2$, the dyadic margin, and all cleared polygon
  inequalities consequently have encoding size
  $\phi=O(g(H+L+\log(g+2)))$, with an inessential absolute constant.
  Rational line intersections and box clipping preserve polynomial
  bit size.
- There are $O(g^2)$ polygons, each with $m\le g+4$ inequalities.
  Their integer-hull vertices therefore form a polynomial-size list.
  Every vertex has integer coordinates in the original box, hence
  has $O(L)$ coordinate bits. Lower-dimensional and empty hulls do
  not enlarge the bound.

Finally, evaluate the actual integer resultant at every listed
vertex and retain precisely the values $1$ and $-1$. The
[shared quadratic norm compiler](shared-quadratic-norm-search.md)
does this in polynomial bit work, and can supply explicit integer
Bezout certificates for the retained quadratics. Deduplication is
polynomial too. All unit points occur among the vertices by Section 3;
the exact final test removes every false candidate.

This proves both the uniform polynomial running time and polynomial
output cardinality. For example, the displayed estimates give a
cardinality bounded by
$O(g^2(g+4)^2\,g(H+L+\log(g+2)))$; the particular polynomial is
not needed for the algorithm. The cost is polynomial in the height
parameter $L$, not in $\log L$.

## 5. Fixed-anchor target admission

Let $N=pq$ for distinct odd primes $p,q$. Fix the entire public
anchor, including its integer lifts, before
using the Gram product split with $s\ge2$. Also fix a coefficient
box bound $L$, or a common public bound that covers all later
permitted lifts. Write $G=\mathrm{QR}_N$. Conditional on this anchor,
the target tuple is uniform subject to
$\prod_iR_i=A(0)\pmod N$, and each individual $R_i$ is uniform on
$G$.

Let $V_{A,L}$ be the acquired bounded catalogue and
$M_{A,L}=|V_{A,L}|$. Its constant terms give at most $M_{A,L}$
residues modulo $N$. Therefore

$$
 \Pr[\text{some }R_i\text{ occurs as a catalogue constant term}\mid A]
                 \le \frac{sM_{A,L}}{|G|}.
$$

No independence of the targets is used. A simultaneous successful
family inside the box is a subevent. Indeed, if every target must be
matched, the marginal for any one designated target already gives
the bound $M_{A,L}/|G|$.

The statement permits all public choices among the acquired
candidates. It does not apply to an anchor chosen after seeing the
target tuple, to the $s=1$ product source, or to coefficients outside
the stipulated box. Proper factor exits in acquiring the source are
separate earlier successes. If $g,H,L,s$ are polynomial in $n$, the
catalogue is polynomial in $n$, while $|G|=(p-1)(q-1)/4$ is of order
$N$; the specified fixed-anchor source consequently has small
admission probability. This is not a lower bound for other sources
or for factoring.

## 6. The complete real branch for an even-degree Gram anchor

For the positive-diagonal Gram anchor, every root is negative and
lies in

$$
            [-D_{\max}-2,\,-D_{\min}+2],
            \qquad D_{\min}\ge3.
$$

Consider any potential completion $F=\prod_{i=1}^s h_i-A$ with
$g<2s$ and no real roots. It is monic of even degree and positive
on the real line.
At a real root $\rho$ of one of its atoms, $A(\rho)=-F(\rho)<0$.
When $g$ is even, this forces $\rho$ to lie strictly between the
extreme roots of $A$. In particular, for any real quadratic atom,
including a reducible or repeated-root atom,

$$
                  0<B<2(D_{\max}+2),\qquad
                  0<C<(D_{\max}+2)^2.
$$

Choose $L$ so that the coefficient box contains these bounds.
Since $D_{\max}\le N+2$, one may take $L=O(n)$. The bounded
catalogue, followed by exact discriminant and sign filters, therefore
acquires every real quadratic unit-resultant atom that could occur
in such a completion. This includes the real non-torsion branch;
there is no remaining enumeration over its constant lifts.

All nonreal atoms can independently be acquired without a height
bound by the discriminant-minus-three search in
[the quadratic branch reduction](quadratic-atom-branch-reduction.md).
Together these give a complete polynomial-size candidate catalogue
for a no-real-root completion from a fixed even-degree Gram anchor.
They do not guarantee any candidate matches a supplied target, or
that a jointly valid completion exists. The combined catalogue has
at most $M_{A,L}+2g$ entries, so its corresponding fixed-anchor
source bound is $s(M_{A,L}+2g)/|G|$ for the event that even one
target matches an entry.

For odd $g$, the interval where $A<0$ extends to negative infinity,
so the same argument supplies no global coefficient bound for the
real branch. The bounded-height catalogue theorem still applies to
each supplied box. No unbounded search or improved complete
factoring rate is asserted.

The [quadratic compiler's checked scope](quadratic-norm-compiler-formalization.md)
covers the literal Horner reduction, norm identities, and integer
Bezout certificate. The [checked margin core](norm-margin-cells-formalization.md)
derives the reciprocal-power factor gap from an actual nonzero
integral product, proves the quadratic approximation bound, and
verifies retention and zero exclusion by the offset halfspaces.
Algebraic root isolation, acquisition of the rational arrangement,
strict concavity, integer-hull enumeration, the admission estimate,
and the spectral and cost arguments in this note remain ordinary
mathematics.

## 7. Monicity of the anchor is unnecessary

The catalogue algorithm extends to any integer anchor of degree
$g\ge2$ with distinct real roots and nonzero leading coefficient
$a$. Keep the coefficient bound $2^H$ and the same coefficient box.
The exact norm is now

$$
               E(B,C)=a^2\prod_{i=1}^g
                         (\alpha_i^2+B\alpha_i+C).
$$

It is still the integer resultant. The Cauchy root bound
$R=2^H+1$ remains valid because $|a|\ge1$. With $M$ bounding the
affine factors as before, a nonzero resultant gives the gap

$$
                         |\ell_i|\ge\frac1{a^2M^{g-1}}.
$$

Choose a positive dyadic margin below that value and use the same
quarter-margin root approximation and half-margin inequalities.
Their precision has polynomial bit length. Alternatively, include
the constant factor $a^2$ in the literal finite product and bound
all $g+1$ factors by $M'=\max(M,a^2)$. The already checked finite
margin theorem then supplies the sufficient gap $(M')^{-g}$.
This use of the Lean product statement requires no new formal claim.

The concave function is

$$
                  \log|E|=2\log|a|+\sum_i\log|\ell_i|.
$$

Its Hessian is unchanged. Integrality still makes its value
nonnegative at every retained lattice point, and unit points still
have value zero. Thus the entire integer-hull argument and exact
filtering apply, with deterministic $\mathrm{poly}(g,H,L)$ work.

Root isolation also remains polynomial. In the explicit separation
argument, replace the monic discriminant by
$a^{2g-2}\prod_{i<j}(\alpha_i-\alpha_j)^2$, a nonzero integer.
This gives minimum separation at least

$$
 |a|^{-(g-1)}(2R)^{-(g(g-1)/2-1)},
$$

which adds only polynomially many isolation bits. The arbitrary-
coefficient Horner compiler already computes the same norm and
Bezout certificate. If its leading coefficient in $B$ is needed,
it is $(-1)^g aA(0)$.

This extension retains the distinct-real-root hypothesis. In
particular, a common-power anchor with a repeated zero is not
covered merely because its leading coefficient is allowed to be
negative. The fixed-anchor admission bound also extends with the
same sampling-order and coefficient-box guards.
