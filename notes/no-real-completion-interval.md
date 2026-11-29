# An exact interval of nonnegative completion parameters

For the actual one-parameter completion, global nonnegativity is an
acquired closed interval condition. Its interior is exactly the no-real-root
condition. Both endpoints and the exact congruent-integer count are acquired
in deterministic polynomial bit work; exact uniform sampling takes polynomial
expected bit work. A singleton can
therefore contribute a valid parameter even when the no-real family is
empty.

In the quadratic seed source, every nonnegative completion automatically
has eligible field components. This includes the interval endpoints and
is stronger than the perfect-square sufficient case. No lower bound on
the probability of obtaining a nonempty congruent interval is proved.

## 1. Literal input and endpoint formulas

Supply a monic squarefree integer polynomial $J$ of odd degree $q\ge1$
with all its roots real. Supply $P\in\mathbb Z[Y]$ with

$$
                    \deg P<q,\qquad P(r)>0
                         \text{ at every root }r\text{ of }J.
$$

These hypotheses are exactly checkable by polynomial gcd, root isolation
and signs at real algebraic roots. They imply $\gcd(J,P)=1$. Put

$$
 F_t(Y)=(Y+t)J(Y)+P(Y),\qquad
 \phi(x)=-x-\frac{P(x)}{J(x)}\quad(J(x)\ne0).
$$

Define the two real numbers

$$
       \lambda_- =\max_{J(x)>0}\phi(x),\qquad
       \lambda_+ =\min_{J(x)<0}\phi(x).
$$

Both extrema exist and are finite; their ordering is not assumed.
To see attainment, consider each interval between consecutive roots of
$J$, including the exterior intervals. On a component where $J>0$,
$\phi$ tends to $-\infty$ at every finite endpoint, since $P$ is
positive there. The sole unbounded positive-sign component ends at
$+\infty$, where $\phi(x)=-x+o(1)\to-\infty$. It thus has an
attained finite maximum. There are finitely many such components.
The negative-sign components similarly have $\phi\to+\infty$ at
both ends, including $x\to-\infty$, and attained finite minima.

For $J(x)\ne0$ the exact factorization is

$$
                          F_t(x)=J(x)(t-\phi(x)).
$$

At a root of $J$, $F_t=P>0$. Therefore

$$
 \begin{aligned}
 F_t(x)\ge0\ \text{for all real }x
       &\quad\Longleftrightarrow\quad
                         \lambda_-\le t\le\lambda_+,\\
 F_t\text{ has no real root}
       &\quad\Longleftrightarrow\quad
                         \lambda_-<t<\lambda_+.
 \end{aligned}
$$

For the second equivalence, a monic even-degree polynomial with no real
root is strictly positive everywhere. Conversely the attained endpoint
extrema give an actual real zero when $t=\lambda_-$ or
$t=\lambda_+$, so neither endpoint belongs to the strict family.

If $\lambda_->\lambda_+$, the closed family is empty. If equality
holds, it consists of one real parameter and its polynomial is
nonnegative with real zeros. If $\lambda_-<\lambda_+$, its interior
is the strict family and its two endpoints are nonnegative boundary
polynomials. All three possibilities are decided exactly.

## 2. The endpoints are acquired critical values

Form

$$
              W=J^2+P'J-PJ',\qquad
              R(T)=\mathrm{Res}_Y(W(Y),F_T(Y)).
$$

As in the [signature selector](signature-conditioned-monic-completion.md),
$W$ is monic of degree $2q$, and
$W(r)=-P(r)J'(r)\ne0$ at every root of $J$. Thus
$\gcd(W,J)=1$, and $R$ is a nonzero integer polynomial of degree
exactly $2q$, with leading coefficient $\mathrm{Res}(W,J)\ne0$.

Differentiating the actual rational function gives

$$
                            \phi'(x)=-\frac{W(x)}{J(x)^2}.
$$

Every extremum from Section 1 is interior to a sign component, so it
occurs at a real root of $W$. Consequently the following finite
formulas acquire the same endpoints:

$$
 \begin{aligned}
 \lambda_-&=\max\{\phi(z):W(z)=0,\ z\in\mathbb R,\ J(z)>0\},\\
 \lambda_+&=\min\{\phi(z):W(z)=0,\ z\in\mathbb R,\ J(z)<0\}.
 \end{aligned}
$$

Both finite sets are nonempty by the attainment proof. Each value is
a real root of $R$, because $F_{\phi(z)}(z)=0$. This also proves a
polynomial-bit Cauchy bound for the endpoints. Critical values arising
only from nonreal roots of $W$ do not enter the two extrema.

Here is an exact polynomial-cost implementation. Isolate the real roots
of the squarefree parts of $W$ and $R$, determine the sign of $J$ at
each real root of $W$, and evaluate $-z-P(z)/J(z)$ as a real algebraic
number. Identify its isolated root of $R$ and take the indicated
maximum or minimum. The degree is $O(q)$ and the polynomial coefficient
bits are polynomial in the coefficient bits and degree of $J,P$.

The divisions and comparisons require only polynomial precision, not
an assumed separation from zero. For example, let $d=2q$, choose an
integer bound $B_W$ for the absolute values of all complex roots of
$W$, and let $M_J\ge1$ bound $|J(z)|$ on $|z|\le B_W+1$.
Their bit lengths are polynomial in the input. Since

$$
             0\ne\mathrm{Res}(W,J)=\prod_{W(z)=0}J(z)\in\mathbb Z,
$$

with multiplicities, every such denominator satisfies
$|J(z)|\ge M_J^{-(d-1)}$. Bounds on the derivatives of $J,P$
then control the precision needed for the rational evaluation.
Polynomial-time exact real-root isolation and refinement, such as
[Sagraloff's Theorem 18](https://arxiv.org/pdf/1011.0344), together with
the same separation argument after clearing rational denominators,
distinguish all different values and handle equal ones. Specifically,
at a rational isolating endpoint $a/b$ which is not a root,
$|R(a/b)|\ge b^{-\deg R}$. A derivative bound on the containing
root box therefore separates that endpoint from every nearby root
using polynomially many bits, just as for the integer boundaries in
the signature selector.
No numerical sign decision or floating-point boundary guess is used.

The width can be represented exactly as
$\lambda_+-\lambda_-$. Comparisons with a supplied rational or
integer bound use these same algebraic descriptions. A nonempty
interval is not assigned a favorable width without such a proof.

## 3. Every congruent integer in one progression segment

Supply $N\ge2$ and $t_0\pmod N$. The complete nonnegative integer
family is

$$
 \mathcal I=\{t\in\mathbb Z:t\equiv t_0\pmod N,
                               \lambda_-\le t\le\lambda_+\}.
$$

Acquire the exact integers

$$
 k_- =\left\lceil\frac{\lambda_--t_0}{N}\right\rceil,
 \qquad
 k_+ =\left\lfloor\frac{\lambda_+-t_0}{N}\right\rfloor.
$$

Then $\mathcal I$ is empty precisely when $k_->k_+$. Otherwise
it has cardinality $k_+-k_-+1$ and consists of
$t_0+Nk$ for $k_-\le k\le k_+$. Exact integer endpoint tests
include a congruent algebraic endpoint precisely when it is actually
an integer. Floors and ceilings of the scaled endpoints can be
computed using the integer polynomial $R(t_0+NX)$ and the exact
integer-boundary procedure already proved for the signature selector.
This is one progression segment, not a scan through its elements.

The strict no-real family instead uses

$$
 k_-^{\rm strict}
       =\left\lfloor\frac{\lambda_--t_0}{N}\right\rfloor+1,
 \qquad
 k_+^{\rm strict}
       =\left\lceil\frac{\lambda_+-t_0}{N}\right\rceil-1.
$$

Its count is again the nonnegative part of the difference plus one.
The closed family can add at most two parameters, including the
possible singleton when the strict family is empty.

All endpoint, count and output bit lengths are polynomial in the
expanded input and $\log N$. Drawing a uniform integer in the acquired
index interval gives an exact uniform member in polynomial expected
bit work. Deterministic preprocessing acquires both counts and
emptiness decisions.

A width at least $N$ guarantees a congruent point in the closed
interval; the strict interval requires width greater than $N$ for
this unconditional guarantee. Width alone is otherwise insufficient:
for $J=Y$, $P=1$, the interval is $[-2,2]$, which misses the class
$3\pmod N$ whenever $N\ge7$.

If an interval were fixed independently of a uniformly drawn residue
class, its hit probability would be
$\min\{1,K/N\}$, where
$K=\max\{0,\lfloor\lambda_+\rfloor-\lceil\lambda_-\rceil+1\}$.
The actual source has no such independence: its required class and
these endpoints are computed from the same images and lifts. This
elementary fixed-interval formula supplies no admission estimate for
that source.

## 4. Nonnegative source completions need no component-rank rejection

Specialize to the [two-supported source](two-supported-exponent-source.md),
where

$$
 J=Y\prod_{i=1}^s(Y^2+C_iY-1),\qquad q=2s+1,
 \qquad P(0)=1,
$$

and the acquired quadratic remainders are positive even powers of
their nonzero real roots. Thus all the hypotheses above hold. The
required progression gives $F_t(1)=0\pmod N$ and preserves the
constant term and all unit resultants.

Factor an acquired nonnegative $F_t$ into monic irreducible factors
over $\mathbb Q$, retaining their multiplicities. If a factor $f_j$
has a real root, its multiplicity must be even: the root is simple
in $f_j$ in characteristic zero, and an odd multiplicity would make
$F_t$ change sign. Therefore, with $D=2s+2$,

$$
 r_j>0\ \Longrightarrow\ d_j\le D/2,
 \qquad d_j+r_j\le2d_j\le D.
$$

For a component with $r_j=0$, directly $d_j+r_j=d_j\le D$.
Every component thus satisfies $d_j+r_j\le2s+2$.

All seed values and the coordinate helper are global units by the
actual resultant identities. The helper has rank one in every
component: if its root $\alpha$ were torsion, every conjugate
$\zeta$ would have absolute value one, whereas
$|\zeta^2+C_i\zeta-1|\ge C_i\ge2$, contradicting unit norm.
Factoring and checking $\gcd(f_j(1),N)$ consequently returns a
proper factor or an eligible full-root component. This covers
nonnegative boundary completions, not just perfect squares.

Selecting the parameter and component uses only public data, so the
saved private-root fibers remain intact. For each bounded exponent
triple, the complete closed family and its exact count are acquired
in polynomial work in its expanded input. Combining all the bounded
triples retains the polynomial expected cost in $n,s,E_*$ already
proved for the source. Nonemptiness of the resulting labeled closed
family is still an unproved source event.

The [critical-component search](critical-component-completion.md)
is a further paid extension. Boundary parameters are critical, but
that search also tests critical polynomials which change sign.
Arbitrary noncritical component admission remains outside these
two exhaustive families.

## 5. What the exact interval does and does not settle

Any supplied real points with known signs of $J$ give rigorous
outer bounds:

$$
 \lambda_-\ge\max_{x\in X_+,\ J(x)>0}\phi(x),\qquad
 \lambda_+\le\min_{x\in X_-,\ J(x)<0}\phi(x).
$$

If the second finite bound is smaller than the first, even the
closed family is empty. This is exactly the kind of certificate
supplied by the
[canonical one-supported obstruction](supported-source-central-obstruction.md).
That proof also excludes weak nonnegativity in its stated range:
its integer-node magnitude comparison is strict, and its neighboring
critical-center intervals are strictly disjoint. Replacing strict
positivity by weak positivity leaves the contradiction unchanged.
Thus that canonical closed family is empty for $s\ge11$ and
$0\le b\le s+1$. This does not concern the changed two-supported
lift geometry or sign-changing critical components.

For the changed two-supported geometry, a separate
[clustered interpolation proof](two-supported-nonnegative-obstruction.md)
now also excludes the closed family throughout $0\le b\le s+1$
when $s\ge12$, for all integer exceptional increments. The interval
algorithm remains valid, but its success probability is zero there.
The later [component-degree theorem](two-supported-component-degree.md)
also excludes every integer critical parameter and acquires an affine
selector for squarefree reducible completions. Inside the natural range,
these sign-changing components replace the exhausted whole-signature
target. Outside the range, nonempty congruent intervals remain a
possible admission event without a proved rate.
No source-dependent width lower bound or independent-residue law is
being inferred.

These are ordinary real-algebraic, component and cost proofs. The
existing finite interpolation and cross-coprimality Lean statements
do not assert the interval theorem, positivity, root isolation,
component eligibility, source probability, or the complete factoring
work bound.
