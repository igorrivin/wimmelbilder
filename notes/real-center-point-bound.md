# A value bound for separated points in a field with one real embedding

The unit-rank route asks for at least $`(d+3)/2`$ equal-value
points in one odd-degree field with one real embedding. There is
an elementary quantitative restriction on their geometry. It applies
to the actual point coordinates before any coefficient search.

Let $`F\in\mathbb Z[X,Y]`$ be homogeneous of degree
$`d=2g+1`$, with nonzero leading coefficient $`A`$.
Suppose $`f(T)=F(T,1)`$ has one real root and $`g`$ conjugate
pairs of nonreal roots, counted with multiplicity. Supply at least
$`g+2`$ integer points $`P_i=(a_i,b_i)`$ with

$$
 b_i\ge V>0,\qquad
 \left|\frac{a_i}{b_i}-\frac{a_j}{b_j}\right|
       \ge \delta>0\quad(i\ne j),\qquad
 |F(P_i)|\le M.
$$

Then

$$
                    M\ge |A|(V\delta/2)^d
                         \ge (V\delta/2)^d.                 \qquad(1)
$$

In particular, a common target $`F(P_i)=v`$ must satisfy
$`|v|\ge(V\delta/2)^d`$. No uniformity, prime distribution or
independence assumption enters this statement.

## 1. Center avoidance and the product bound

Write the real factorization

$$
 f(T)=A(T-r)\prod_{j=1}^g\bigl((T-u_j)^2+v_j^2\bigr).
$$

There are only $`g+1`$ real centers $`r,u_1,\ldots,u_g`$.
An open interval of radius $`\delta/2`$ about one center
contains at most one of the separated slopes. If every slope were
in such an interval, assigning it a center would give an injection
from $`g+2`$ points to $`g+1`$ centers. Consequently some slope
$`t_i=a_i/b_i`$ satisfies

$$
             |t_i-r|\ge\delta/2,\qquad
             |t_i-u_j|\ge\delta/2\quad\text{for all }j.
$$

At that point each quadratic factor is at least
$`(\delta/2)^2`$, while the real factor has absolute value at
least $`\delta/2`$. Hence

$$
                   |f(t_i)|\ge |A|(\delta/2)^{2g+1}.
$$

Homogeneity gives $`|F(a_i,b_i)|=b_i^d|f(t_i)|`$ because
$`b_i>0`$. This proves the first inequality in (1).
The second uses the actual nonzero integer leading coefficient,
so $`|A|\ge1`$. For more than $`g+2`$ supplied points, apply
the argument to any $`g+2`$ of them.

The finite argument works in any linearly ordered field and does
not require $`v_j\ne0`$. That nonvanishing belongs only to the
interpretation as a polynomial with the stated signature.

## 2. An exact feasibility test

All inputs to (1) can be rational. The minimum positive denominator,
the minimum pairwise slope distance and a supplied target bound are
computed by integer arithmetic. Comparing

$$
                         2^dM\quad\text{and}\quad(V\delta)^d
$$

after clearing the rational denominators has polynomial
bit cost in the expanded point data and $`d`$. If the first
quantity is smaller, no integer form with one real root and those
target bounds exists. This is a necessary feasibility test. Passing
it does not acquire a form, a seed image, or a useful relation.

The test concerns the written coordinate chart. It does not exclude
points with strongly unequal denominators, closely spaced slopes,
or a different acquired point law. A projective change can alter
these geometric quantities; it must carry the exact targets and
the modular corrections with it.

## 3. Consequence for extending the existing point rectangles

The [two-point source](square-target-point-pair-source.md) supplies
large denominators and separated slopes. Its two-point theorem is
unaffected by (1): in a cubic the inequality needs three points.
It becomes relevant when extending that setup to the number of
points that would force a unit relation.

For example, suppose every denominator is at least $`V_0/2`$,
all selected slopes remain separated by a fixed $`\delta_0>0`$,
and the proposed common target is bounded by $`C V_0^4`$.
Any such unit-surplus batch in degree $`d`$ must satisfy

$$
                  C V_0^4\ge (V_0\delta_0/4)^d.             \qquad(2)
$$

For fixed $`d\ge5`$ this is impossible once $`V_0`$ exceeds
the explicit threshold obtained from (2). If the target is instead
the much smaller parent prime, the restriction is stronger.
For a degree-dependent separation, (2) remains the exact test;
one must insert its actual value before drawing an asymptotic
conclusion.

Thus a successful extension cannot simply keep all those rectangles
and their small targets while increasing the point count. A joint
constructor must change the slope spacing, denominator profile or
target sizes and prove the corresponding source law. This is a
restriction on that proposed extension, not a lower bound for
factoring or for arbitrary unit sources.

## 4. Finite Lean scope

[RealCenterValueBound.lean](../formalization/Wimmelbilder/RealCenterValueBound.lean)
checks three statements over an arbitrary linearly ordered field:
the actual finite center-avoidance argument, the bound for the
explicit factored expression, and its homogeneous integer-leading
coefficient version. The last statement assumes a common absolute
value $`M`$ and derives the scaling and $`|A|\ge1`$ from its supplied
data. The ordinary statement above also allows unequal absolute
values bounded by $`M`$.

Existence of the real factorization for a polynomial of the stated
signature, the point-source interpretation and the comparison's
bit cost are ordinary arguments above. No signature or source
probability theorem is asserted by the finite module.
