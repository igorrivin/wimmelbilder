# Acquiring completion lifts with a prescribed real-root bound

For an explicitly supplied integral interpolant, the real-root test
in the [monic completion](integral-period-monic-completion.md) can be
performed over **all** congruent integer lifts of its completion
coefficient. A polynomial-size list of exact intervals describes the
entire successful set. Its cardinality is acquired, and, when the
set is nonempty, it is sampled exactly uniformly in polynomial
expected bit work. No numerical coefficient scan or supplied height
cap is needed.

The result concerns the number of distinct real roots of the whole
completion polynomial. Component factorization and helper rank can
vary inside an interval with constant real-root count. They are
tested on the actual sampled polynomial, not inferred from one
representative of an interval. Nor is nonemptiness of the successful
set asserted for the arithmetic source.

## 1. Literal input and the finite output

Supply a monic squarefree polynomial $H\in\mathbb Z[Y]$ of degree
$q\ge1$ whose $q$ roots are real, and an integral polynomial $P$ with

$$
                         \deg P<q,
                         \qquad \gcd(H,P)=1.
$$

Supply also $N\ge2$, a residue $t_0\pmod N$, and an integer
$0\le r_{\max}<q+1$. Define

$$
 \begin{split}
 F_t(Y)&=(Y+t)H(Y)+P(Y),\\
 \mathcal T&=\{t\in\mathbb Z:t\equiv t_0\pmod N,
                  \ F_t\text{ has at most }r_{\max}
                    \text{ distinct real roots}\}.
 \end{split}
$$

All hypotheses are polynomially checkable on the explicit input by
gcd and real-root counting. The procedure below either certifies
$\mathcal T=\varnothing$ or returns its exact cardinality and a
disjoint representation by $O(q)$ finite arithmetic progressions
and singleton points. It can then return a uniform member of
$\mathcal T$ in polynomial expected bit work.

In the current interpolation source,

$$
 H=\prod_{i=1}^s(Y^2+C_iY-1)
       \prod_{j=1}^m(Y-a_j),\qquad q=2s+m,
$$

where the $C_i$ are distinct positive integers and the $a_j$ are
distinct integers. Each quadratic is irreducible over $\mathbb Q$:
for positive integer $C$, the integer $C^2+4$ is not a square.
Distinct quadratics have no common root, since their difference is
a nonzero multiple of $Y$, and none has an integer root. Thus $H$
is squarefree and totally real. The acquired interpolant has
$P(y_i)=y_i^{2e_i}>0$ at both roots of each quadratic and
$P(a_j)=1$. This gives $\gcd(H,P)=1$ directly. Positivity is
available in this application, although nonvanishing at the roots
of $H$ is enough for the theorem.

With $a_1=0$, all $a_j\equiv0\pmod N$, and each $C_i$ a unit
modulo $N$, the previously acquired residue is

$$
                     t_0=-1-P(1)H(1)^{-1}\pmod N.
$$

Every lift in this progression preserves monicity, constant term
one, the modular root at one, and all seed and helper remainders.

## 2. An explicit polynomial contains every critical parameter

Form the integer polynomial

$$
                    W=H^2+P'H-PH'.
$$

It is monic of degree exactly $2q$, since the last two summands
have degree at most $2q-2$. The following identity holds for every
parameter $t$:

$$
                         H F_t'-H'F_t=W.
$$

At any root $z$ of $H$,

$$
                         W(z)=-P(z)H'(z)\ne0.
$$

Here the two nonvanishing conditions are precisely coprimality and
squarefreeness. Consequently $\gcd(W,H)=1$.

Acquire the literal resultant polynomial

$$
                    R(T)=\mathrm{Res}_Y\bigl(W(Y),F_T(Y)\bigr)
                          \in\mathbb Z[T].
$$

Because $W$ is monic, its product formula shows that the coefficient
of $T^{2q}$ is $\mathrm{Res}(W,H)\ne0$. Therefore

$$
                              \deg R=2q.
$$

A polynomial $F_t$ has a multiple complex root if and only if
$R(t)=0$. In one direction the displayed derivative identity gives
a common root of $W,F_t$. Conversely, a common root cannot be a
root of $H$, so the identity gives $F_t'=0$ there. Real roots of
$R$ coming from collisions of nonreal roots can be retained; they
only subdivide the parameter line further.

Let the distinct real roots of $R$ be
$\xi_1<\cdots<\xi_b$, with $b\le2q$. On each of the $b+1$ open
complementary intervals, $F_t$ is squarefree and its real-root count
is constant. Indeed, a simple real root cannot become nonreal
without a collision, a conjugate pair cannot become real without
a collision, and roots cannot escape to infinity at a finite
parameter because $F_t$ is monic with continuously varying
coefficients. Local constancy on a connected interval proves the
claim. The counts at the endpoints themselves are computed
separately, allowing repeated roots.

## 3. Exact arithmetic-progression intersections

Isolate all real roots of the squarefree part of $R$, retaining exact
algebraic descriptions. This uses an actual polynomial-time root
isolation algorithm; for example,
[Sagraloff, *On the Complexity of Real Root Isolation*, Theorem 18](https://arxiv.org/pdf/1011.0344)
provides deterministic polynomial bit complexity for integer
polynomials. Subsequent interval refinement and Sturm counting use
exact rational and integer arithmetic.

Floors, ceilings and integer endpoint tests must be exact. They can
be acquired with polynomial additional precision, not by rounding
an uncontrolled approximation. To see this directly, let $\beta$
bound the coefficient bits of $R$, put $d_R=2q$, and choose an
integer Cauchy bound $B_R=2^{\beta+2}$ for all its roots. On
$[-B_R-1,B_R+1]$ the derivative has an explicit upper bound

$$
              S_R=d_R(d_R+1)2^\beta(B_R+2)^{d_R}.
$$

Its bit length is polynomial in $q,\beta$. If an integer $k$ in
this range is not a root of $R$, then $|R(k)|\ge1$. The mean value
theorem gives, for any real root $\xi$ near $k$,

$$
                              |\xi-k|\ge S_R^{-1}.
$$

Refine an isolating interval below this precision. If it contains
an integer, test that integer in $R$ exactly; a zero identifies
the endpoint, and otherwise further refinement separates it.
This acquires $\lfloor\xi\rfloor$, $\lceil\xi\rceil$ and the
truth of $\xi\in\mathbb Z$ in polynomial bit work.

For a bounded open cell $(\xi_i,\xi_{i+1})$, its integer range is
exactly

$$
                  L_i=\lfloor\xi_i\rfloor+1,
                  \qquad U_i=\lceil\xi_{i+1}\rceil-1.
$$

The first integer in that range congruent to $t_0$ is

$$
          b_i=t_0+N\left\lceil\frac{L_i-t_0}{N}\right\rceil.
$$

The progression is empty if $b_i>U_i$; otherwise its cardinality is

$$
                  c_i=1+\left\lfloor\frac{U_i-b_i}{N}\right\rfloor.
$$

Use $b_i$ as a representative and count the distinct real roots of
$F_{b_i}$ by applying Sturm counting to its squarefree part. Keep
the entire progression exactly when the requested root bound
holds. For each critical endpoint $\xi_i$ that is an integer
congruent to $t_0$, perform the same count on $F_{\xi_i}$ and keep
that singleton exactly when it qualifies. Open cells and endpoints
are disjoint, so this does not duplicate parameters or lose an
integer lying exactly at a transition.

The unbounded cells are also decidable by choosing the nearest
congruent integer beyond their finite endpoint. The next section
shows that they never qualify when $r_{\max}<q+1$. There are at
most $4q+1$ representative or endpoint counts in total.

## 4. The good set is finite and all its lifts have small bit length

For both signs of sufficiently large $t$, $F_t$ has $q+1$
distinct real roots. Here is a direct proof using the actual
totally real $H$. Choose disjoint small real intervals around its
$q$ simple roots, with nonzero values of $H$ at all endpoints.
For sufficiently large $|t|$, the term $(Y+t)H(Y)$ dominates
$P(Y)$ at this finite set of endpoints, and $Y+t$ has constant
sign there. Opposite endpoint signs give a distinct real root of
$F_t$ in each of the $q$ intervals. A real polynomial of degree
$q+1$ with these $q$ distinct real roots has one further real
root, by conjugation of any remaining roots. Finally take $|t|$
past all roots of $R$; then all $q+1$ roots are simple.

Thus both exterior parameter cells have real-root count $q+1$.
Every member of $\mathcal T$ lies between the extreme real roots
of $R$. If $R$ has no real roots, the whole parameter line is one
cell and $\mathcal T$ is empty. In every case

$$
                        t\in\mathcal T\quad\Longrightarrow\quad
                        |t|\le B_R.
$$

This is a proved output-height bound, not a guessed search box.
It also proves finiteness without enumerating the integers in
that box.

If $L$ bounds the coefficient bits of $H$ and $P$, coefficient
addition, differentiation and multiplication give polynomial-size
$W$. The Sylvester determinant for $R$ has dimension $3q+1$ and
entries of degree at most one in $T$. Its determinant bound gives
coefficient bits $O(q(L+\log(q+1)))$. The resultant polynomial
can be acquired in polynomial work, for example by evaluating at
$2q+1$ distinct small integers, computing the scalar resultants
and interpolating exactly. The known degree $2q$ makes those
values sufficient.

Root isolation, exact floors and ceilings, all progression counts
and all representative Sturm counts therefore cost
$\mathrm{poly}(q,L,n)$ bit operations, where
$n=\mathrm{bitlength}(N)$. Every selected parameter and completion
has polynomial bit length. The potentially large numerical size
of $B_R$ is not a running-time factor.

## 5. Exact uniform sampling and what it does not condition away

Sum the retained progression cardinalities and singleton weights
to obtain $Z=|\mathcal T|$ exactly. If $Z=0$, return an explicit
empty-set certificate consisting of the cell decomposition and
its counts. Otherwise draw a uniform integer in $[0,Z)$ by fair
bits and rejection, using fewer than two attempts in expectation
when $Z>1$ and no random draw when $Z=1$. Cumulative interval
weights choose a block; its offset selects $b_i+Nk$ or its unique
endpoint. Each member of $\mathcal T$ has exactly one such index.
The output law is therefore exactly uniform, with polynomial
expected bit work. This draws the actual parameter, rather than
choosing one representative per cell.

Apply the operation to the current completion with
$r_{\max}=m-1$. This is the whole-polynomial signature bound
needed by the ambient rank test when the full degree is
$2s+m+1$ and all $m$ helpers are independent. The procedure
acquires the entire signature-eligible lift family, or certifies
that this particular whole-polynomial target is unavailable.

Several distinctions remain necessary:

* The good lift family can be empty. No probability bound for
  nonemptiness under a seed, center or exponent source is asserted.
* Helper ranks are measured in the actually selected field
  component. The condition remains
  $d_j+r_j\le2s+2h_j$, or an acquired generated-rank deficiency.
  Whole real-root count alone does not certify $h_j=m$.
* Component factorization, modular component choice and helper
  rank need not be constant in a root-count cell. Testing one
  representative cannot certify or exclude all model admissions
  in that cell. They are tested after sampling the actual $t$.
* An empty $\mathcal T$ does not exclude a usable smaller factor
  of a polynomial with more real roots, or another sufficient
  generated-rank test outside this chosen signature family.
* All costs start from the expanded $H,P$. This operation does
  not make a large numerical exponent or the acquisition of $P$
  free.

Every coefficient choice, cell test and random weight depends only
on the public polynomial data and fresh public coins. If the
original seed roots have full conditional fibers given those data,
the same law holds after this sampling and subsequent public
component selection. Uniformity of the public square images is
not inferred after conditioning on the good family.

The acquired operation replaces a completion-lift signature search
by exact counting and sampling. A complete factoring bound still
needs the cost of obtaining expanded interpolants with nonempty
good families and sufficiently frequent admissible helper/component
ranks. No smaller-child recurrence or new complete factoring bound
is proved here. All claims in this note are ordinary mathematics;
no additional Lean scope is asserted.
