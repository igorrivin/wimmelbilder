# Quadratic inference on the observed factor coordinates

A quadratic space can be restricted to the observed first-factor bits
without assuming that every boundary candidate extends to all internal
wires. This gives two exact constructions: acquire the boundary quadratic
relations by a linear kernel calculation, and run the same saturation rule
on those fewer variables. Boundary flatness then suffices for a polynomial
candidate list even when the full space is not flat. These are conditional
algebraic results, not a uniform arithmetic acquisition theorem.

## 1. Acquire the exact low boundary preimage

Work over \(\mathbb F_2\), with Boolean rings
\[
 \mathcal B_x=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i),\qquad
 \mathcal B_y=\mathbb F_2[y_1,\ldots,y_\alpha]/(y_i^2-y_i).
\]
Use \(F_d^x,F_d^y\) for their degree-at-most-\(d\) spaces. Suppose
the original first-factor bits are represented in the current chart by
explicit affine forms \(f_i(x)\). Substitution \(y_i\mapsto f_i(x)\)
defines a filtered algebra homomorphism
\[
                 \phi:\mathcal B_y\longrightarrow\mathcal B_x.    \tag{1}
\]
Every affine Boolean form is idempotent, so (1) respects the Boolean
relations. Neither injectivity nor surjectivity is assumed. Repeated,
constant and linearly dependent observed coordinates are permitted.

Given a retained row space \(R\subseteq F_2^x\), define
\[
                         R_B=F_2^y\cap\phi^{-1}(R).                \tag{2}
\]
Assume \(R\) vanishes on every genuine original solution represented by
the current chart. For such a solution \(x\), its observed vector
\(y=(f_1(x),\ldots,f_\alpha(x))\) vanishes on every row of \(R_B\):
\(q(y)=\phi(q)(x)=0\). This is the only direction needed for candidate
coverage. A zero of \(R_B\) need not extend to any full solution.

The preimage is explicitly acquired. Choose the squarefree monomial basis
of \(F_2^y\), of size \(C_B=1+\alpha+\binom\alpha2\). Substitute each
basis monomial into the affine \(f_i\), Boolean-reduce, and take its exact
linear normal form modulo a supplied basis of \(R\). Put these normal
forms into the columns of a matrix \(Q\). Then
\[
                             R_B=\ker Q.                           \tag{3}
\]
A kernel vector supplies the coefficients of an actual boundary equation.
Dependencies caused by \(\ker\phi\) are retained automatically; no
inverse substitution or independence assumption is needed.

Let \(C_X=1+V+\binom V2\). After the basis of \(R\) is acquired,
a conservative dense coefficient-bit bound for substitution, normal forms
and kernel extraction is
\[
 O(C_BC_X^2+C_XC_B^2+C_B^2),                                       \tag{4}
\]
with explicit index costs adding logarithmic factors. The larger of input
reading and these bounds must still be charged. Initial row acquisition,
charts, stored coefficients, certificates and output are not free. Formula
(4) is a polynomial construction in \(V,\alpha\), not an assumption of
an available projected-row oracle.

## 2. Boundary saturation lifts into completed ambient inference

Define the two operators
\[
 L_x(S)=\bigl(S+\sum_i x_iS\bigr)\cap F_2^x,
 \qquad
 L_y(T)=\bigl(T+\sum_j y_jT\bigr)\cap F_2^y.
\]
Let \(R_\infty\) be the least \(L_x\)-stable space containing \(R\).
Its low preimage
\[
                       P=F_2^y\cap\phi^{-1}(R_\infty)
\]
is \(L_y\)-stable. Indeed, \(\phi(y_j q)=f_j\phi(q)\).
Multiplication by the affine \(f_j\) is a linear combination of identity
and coordinate multiplication, so
\[
 \phi\left(T+\sum_j y_jT\right)
       \subseteq \phi(T)+\sum_i x_i\phi(T).                       \tag{5}
\]
For a row in \(L_y(P)\), the image in (5) is also quadratic because
\(\phi\) preserves degree. Ambient stability places that image in
\(R_\infty\); inflationarity gives the reverse containment needed for
\(L_y(P)=P\). Since \(R_B\subseteq P\), leastness proves
\[
                   \phi\bigl(\operatorname{sat}_{L_y}(R_B)\bigr)
                         \subseteq R_\infty.                      \tag{6}
\]
The same inclusion holds for every low row reached before a boundary
worklist finishes. It does not require completed boundary saturation.

[BoundaryProjection.lean](../formalization/Wimmelbilder/BoundaryProjection.lean)
checks the underlying abstract linear statements:

- `boundary_projection_prolong_le`: (5) under supplied affine operator forms;
- `boundary_projection_preimage_fixed`: stable low preimages under degree preservation;
- `boundary_projection_reached_low_lift`: (6) for every reached low row;
- `boundary_projection_vanishing`: sound evaluation at the same assignment.

The module does not formalize Boolean substitution construction, kernel
basis computation, flatness ranks, costs, or Python behavior. It assumes
no injectivity, no independent coordinates and no separate local source
probability.

This is an inference schedule using at most \(\binom\alpha3\) cubic
boundary monomials instead of \(\binom V3\) ambient ones. Preimage
acquisition may dominate the saving and must be paid. Lifting the new rows
back into the ambient space can advance a partial calculation, but adds
nothing outside its completed least \(L_x\)-closure. Different schedules
can have different capped output; (6) is not a universal runtime or
success-domination theorem. Repeated feedback must retain all original
constraints and sound chart maps.

## 3. Boundary flatness alone gives a polynomial candidate list

For \(d=1,2\), the first isomorphism theorem gives
\[
 F_d^y/(R_B\cap F_d^y)\ \simeq\ (\phi(F_d^y)+R)/R.                 \tag{7}
\]
Consequently the public rank equality
\[
 \dim\bigl((\phi(F_2^y)+R)/R\bigr)
   =\dim\bigl((\phi(F_1^y)+R)/R\bigr)                              \tag{8}
\]
is exactly flatness of \(R_B\). It is not flatness of the full ambient
space. Noninjectivity of \(\phi\) is already accounted for by the kernel
in (7).

If (8) holds, apply [flat quotient completion](flat-quotient-completion.md)
to \(R_B\) on the \(\alpha\) boundary variables. It constructs the
exact least boundary saturation. This preserves the Boolean zero set and
leaves a flat stable quotient of dimension at most \(\alpha+1\).
The commuting-idempotent, cyclic-vector argument identifies its joint
characters with precisely the zeros of \(R_B\). Successive eigenspace
splits acquire them using polynomial linear algebra: there are at most
\(\alpha+1\) nonzero joint components. The zero quotient gives no
candidates. Thus
\[
                         |Z(R_B)|\le\alpha+1.                    \tag{9}
\]
The normal-form repair costs \(\widetilde O(\alpha^6)\) after the
boundary input basis has been acquired; (4) is additional work.

Every true factor vector belongs to this list by soundness of (2).
Interpret each candidate as an integer \(d\), check \(1<d<N\),
\(d\mid N\), and any prescribed length or pin restrictions. If a full
original assignment is required, reconstruct its partner and deterministic
internal wires and recheck those original constraints as well. Extra
boundary zeros cause only extra checks; they are not asserted to have
internal extensions. On a promised factor-containing class, at least one
checked factor is therefore found. An empty class may still have spurious
boundary zeros; the final original restriction and divisibility checks
reject them. The candidate-count bound alone supplies no factor event.
No factor input is used in the kernel calculation or the flatness test.

## 4. Flatness and small affine rank are different sufficient conditions

Boundary flatness does not imply that the **initial affine** candidate
space has logarithmic rank. For example, take
\[
              R_B=\operatorname{span}\{y_i y_j:i<j\}.              \tag{10}
\]
There is no affine equation, so the affine cover has rank \(\alpha\).
Nevertheless the quotient is flat with basis \(1,y_1,\ldots,y_\alpha\).
Its exact zeros are \(0,e_1,\ldots,e_\alpha\), giving only
\(\alpha+1\) candidates. This is why enumerating the affine cover would
lose information already present in a flat quadratic space.

Conversely, leave two Boolean coordinates free and set every other
coordinate to zero, including their degree-at-most-two multiples in
\(R_B\). The affine cover has rank two and only four candidates. Its
quadratic quotient has dimension four, while its affine quotient has
dimension three; hence it is not flat. These examples show that small
initial affine rank and boundary flatness are incomparable conditions.
Both can serve a direct public candidate-readout route.

A sufficient probabilistic target remains a public factor-containing
length class and a presentation for which one of these usable conditions
is acquired at polynomial mean work per checked-factor success. A bound
only averaged over unrelated input integers does not establish this.
Neither (6), the rank test (8), nor the existence of only two genuine
factor vectors supplies a uniform acquisition probability. The arithmetic
premise and the cost of discovering the needed boundary relations remain
open.
