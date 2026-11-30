# A fixed cubic has few bounded-height unit points

The polynomial one-pair source does not suggest freezing its field
and looking for an independent third point by blind uniform sampling.
For a fixed cubic with one real embedding, the number of bounded-height
points giving a norm-one global-unit ratio to a fixed anchor is only
linear in a coefficient bit bound. This gives an explicit upper bound
for that particular sampling operation. It does not limit a constructor
that chooses the field and all points jointly.

## 1. An exact support bound

Let $F\in\mathbb Z[X,Y]$ be a homogeneous cubic such that
$f(X)=F(X,1)$ has irreducible primitive part of degree three and
one real embedding. Let $A\ne0$ be its integer leading coefficient,
let $C\ge1$ bound the absolute values of all its coefficients, and
let $\alpha$ be a root. Fix an integer anchor $P_0=(a_0,b_0)$ with
$F(P_0)\ne0$. All coordinates of $P_0$ and the candidate points
$P=(a,b)$ have absolute value at most an integer $V\ge1$.

Consider only candidates for which

$$
             \eta_P=\frac{a-b\alpha}{a_0-b_0\alpha}
$$

is a global unit of norm one. Necessarily $F(P)=F(P_0)$, since

$$
                 \mathrm{Norm}(a-b\alpha)=F(a,b)/A.
$$

The denominators are nonzero: a nonzero integer vector cannot give
a rational root of the irreducible cubic. Define the acquired
positive integers

$$
                U=8|A|V^3(1+C)^3,
                \qquad B=\mathrm{bitlength}(U).
$$

Then the number of such points is at most

$$
                              66B+1.
$$

To prove this, the Cauchy bound gives $|\tau(\alpha)|\le1+C$
for every embedding $\tau$, including when $f$ is not monic.
Thus $|\tau(a-b\alpha)|\le2V(1+C)$.
The norm formula and the nonzero integer value $F(P)$ give, at
the unique real embedding $\sigma$,

$$
 |\sigma(a-b\alpha)|
        \ge\frac1{|A|\,[2V(1+C)]^2}.
$$

The same bounds apply to the fixed anchor. The real image of a
norm-one unit is positive, and hence

$$
          U^{-1}\le\sigma(\eta_P)\le U,
          \qquad |\log\sigma(\eta_P)|\le B.
$$

The [elementary cubic separation proof](elementary-cubic-unit-readout.md)
gives a gap of at least $1/33$ between distinct norm-one units'
real logarithms. There can be at most $66B+1$ of them in
$[-B,B]$. Finally, the point-to-unit map is injective: equality
would give $(a-a')-(b-b')\alpha=0$, which forces $a=a'$ and
$b=b'$ because $\alpha$ is not rational.

This proof counts actual global units; it does not assume their
coordinates or a basis of the unit group are supplied. Nor does
the cardinality bound furnish an algorithm enumerating all of them.

## 2. Consequence for a fresh uniform point

Fix the entire public field and anchor state before making a new
point draw. Suppose the actual conditional point law is uniform
on a finite eligible set $\mathcal E$ in the coordinate box above.
This includes the conditional-on-return law of the capped point
sampler when its environment and parent are fixed and the field
was chosen without inspecting this fresh point draw.
The probability that the new point supplies the required
norm-one global-unit ratio is at most

$$
                       \frac{66B+1}{|\mathcal E|}.
$$

Additional target, parity, signature or common-map tests can only
decrease this probability. An independently repeated uniform draw
from the same eligible set has the same upper bound conditional
on each preceding failure. A sequential procedure that changes its
point law, chooses the field after seeing candidates, or acquires
a nonuniform targeted point is outside this assertion.
Proper-factor exits are a separate successful outcome and are not
bounded above by this unit-support count.

For the [square rational-cofactor point source](square-rational-cofactor-point-source.md),
on its common good environment and in the prime-parent range
where the candidate prime roots exceed $N$, the actual eligible
population satisfies

$$
                     |\mathcal E|\ge
                       c\frac{M}{\sqrt p\log M}.
$$

The point map is injective on those primes, and there is no loss
from $\gcd(z,N)$ because the prime root is larger than $N$.
Consequently the upper bound is

$$
                  O\left(B\frac{\sqrt p\log M}{M}\right).
$$

In the acquired prime-coordinate application $M=N^2$ and
$p\asymp\sqrt N$. The points have $V=O(M)$, while the
flexible-scale cubic and its signature completion have polynomial
coefficient bit length. Thus $B=\mathrm{poly}(\log N)$ and this
particular fixed-field resampling event has probability at most

$$
                         \mathrm{poly}(\log N)N^{-7/4}.
$$

The statement is conditional on the actual fixed environment and
eligible-set law, rather than on a conjectural distribution of
unit values. For another acquired label source with population
$|\mathcal E|\gg M/(\sqrt A\log M)$, the same argument would
give the corresponding $O(B\sqrt A\log M/M)$ bound. That
population must be proved for that source; it is not inferred here
for composite labels or another setup scale.

## 3. The construction this rules out, and what it leaves open

Uniformly resampling a third point after freezing the one-real
cubic cannot be assigned an inverse-polynomial success rate in
the displayed prime-coordinate regime. Polynomially many such
queries still have exponentially small probability of acquiring
the required unit by this test. This follows from a count of the actual allowed
outputs, not from an independence heuristic about global squares.

The bound does not apply when the field is selected jointly with
the points, when a point is constructed from an actual unit, or
when a different acquired nonuniform law is used. In particular it
is neither a lower bound for arbitrary factoring algorithms nor
an obstruction to a joint three-anchor or four-point constructor.
The positive next task is to acquire the field and independent
whole-seed incidences together, with their exact compatibility and
full costs, rather than to assume that the existing uniform point
law frequently hits the tiny unit support of a field already fixed.
