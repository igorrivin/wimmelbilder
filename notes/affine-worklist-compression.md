# Affine elimination preserves the completed quadratic space

This is a construction and ordinary proof for compressing the quadratic
worklist. The current early-readout implementation keeps its inference
chart fixed; it does not yet implement these refreshes. The linear lifting
lemma is checked in
[FilteredProjection](../formalization/Wimmelbilder/FilteredProjection.lean).
The Boolean ideal identification and the total-cost argument below are
ordinary proofs.

## 1. A filtered projection with an available kernel

Write
\[
 \mathcal B=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i),
 \qquad T(R)=R+\sum_i x_iR,
 \qquad L(R)=T(R)\cap F_2.
\]
Let \(R_0\subseteq F_2\), and let \(R_\infty\) be its least
\(L\)-stable enlargement. Suppose a consistent affine relation space
\(A\subseteq F_1\) is already contained in \(R_0\). If these relations
were acquired later, replace \(R_0\) by the whole currently acquired
quadratic space: its saturation is still \(R_\infty\) by leastness.

An invertible affine coordinate change makes a basis of \(A\) into
coordinates \(y_1,\ldots,y_k\). Setting these coordinates to zero defines
a filtered algebra surjection
\[
 \rho:\mathcal B\longrightarrow\mathcal B',\qquad
 \rho(F_d)=F_d'.
\]
Remaining-coordinate inclusion is a filtered section. An affine
coordinate change and its inverse preserve the degree filtration; this
justifies the same description before changing coordinates. Consistency
is necessary: an affine contradiction terminates the class instead.

For \(J_d=\ker\rho\cap F_d\), the eliminated-coordinate monomials give
\[
 J_d=\operatorname{span}(A F_{d-1})\quad(d\ge1).
\]
Indeed, in the \(y\) coordinates, a kernel monomial contains at least
one eliminated coordinate, which can be factored off. Stability and
\(A\subseteq R_\infty\) now imply
\[
 J_2\subseteq R_\infty,
 \qquad J_3\subseteq T(R_\infty).                         \tag{1}
\]
For the second inclusion, every product of an affine relation by a
quadratic monomial is a variable multiple of a row already in
\(R_\infty\), or a lower-degree such product.

The relevant general linear statement is
\[
 \rho(S\cap H)=\rho(S)\cap\rho(H)
 \quad\text{if }S,H\subseteq D\text{ and }\ker\rho\cap D\subseteq S.
                                                               \tag{2}
\]
To lift an element on the right, choose \(s\in S,h\in H\) with
\(\rho(s)=\rho(h)\). Then \(s-h\in\ker\rho\cap D\subseteq S\),
so \(h\in S\cap H\). The other inclusion is immediate.
`filtered_map_intersection` checks (2), and
`filtered_worklist_fixed_image` checks its stable-space consequence under
explicit prolongation-compatibility and filtration hypotheses.

## 2. Equality of the completed spaces

Multiplication by the images \(\rho(x_i)\), together with the identity,
spans the same operators as multiplication by the remaining coordinates
together with the identity. Hence
\[
 \rho(T(R))=T'(\rho(R)).                                  \tag{3}
\]
Apply (2) with \(S=T(R_\infty)\), \(H=F_2\), and \(D=F_3\).
Using (1) and (3) proves that \(\rho(R_\infty)\) is \(L'\)-stable.

Conversely, for any \(L'\)-stable \(U\subseteq F_2'\), its low
preimage \(K=F_2\cap\rho^{-1}(U)\) is \(L\)-stable. If
\(h\in T(K)\cap F_2\), then
\(\rho(h)\in T'(U)\cap F_2'=U\), so \(h\in K\).
Inflationarity supplies the reverse inclusion. Applying leastness in
both spaces gives
\[
 \boxed{\rho(R_\infty)=\operatorname{sat}_{L'}(\rho(R_0))},\qquad
 R_\infty=F_2\cap\rho^{-1}
       \bigl(\operatorname{sat}_{L'}(\rho(R_0))\bigr).      \tag{4}
\]
The second equality uses \(J_2\subseteq R_\infty\). Thus eliminating
known affine equations neither strengthens nor weakens the completed
quadratic consequence space, when all acquired quadratics are retained.

At a partial worklist state, every stored cubic is an initial quadratic
or a combination of products of already acquired low rows. Therefore
\(S\subseteq T(R)\) for its acquired quadratic space \(R=S\cap F_2\).
Dropping the cubic workspace, substituting all rows of \(R\), and
restarting loses previously paid work but not the completed result.
The original equations, chart map and derivations must remain available
for verification and reconstruction.

This restart description presumes that all phase input generators have
entered the retained space. If an affine trigger interrupts initial
generator loading, the next seed space must also contain every input
generator not yet inserted. Retain and substitute those generators along
with all acquired low rows. Discarding them could change the original
problem; the invariant \(S\subseteq T(R)\) alone does not prove that an
unfinished input list has already entered \(R\).

This also places raw common quadratic affine-case consequences followed
by global affine elimination inside the same completed saturation. It
does not prove equivalence with arbitrary branch-local iterated inference;
that is a different rule whose simulation would need a separate proof.

## 3. A geometric refresh schedule

Refresh only after the acquired affine equations can reduce the current
parameter count from \(V_i\) to \(V_{i+1}\le V_i/2\). Otherwise continue
the same worklist. Handle \(V_i\le1\) directly. The inference bound from
the fixed-chart worklist sums as
\[
 \sum_i \widetilde O(V_i^9)
       =\widetilde O(V_0^9),\qquad
 \sum_i V_i^9\le\frac{512}{511}V_0^9.                   \tag{5}
\]
Each partial phase costs at most the corresponding full worst-case
bound. A dimension drop does not refund earlier work. There are at most
\(1+\lfloor\log_2 V_0\rfloor\) nontrivial phases, unlike a schedule
that may restart after each one-dimensional drop.

Equation (5) bounds the closure phases. Substitution, source acquisition,
affine elimination, chart composition, parent certificates and public
readout must also be charged. For example, directly substituting a basis
of at most \(C_2(V_i)\) quadratics uses at most
\(O(V_i^6)\) coefficient operations by dense expansion of every
quadratic monomial into at most \(O(V_i^2)\) terms. Chart composition
depends also on the number of original wires. These are polynomial
operations; they must not be erased from a complete-trial cost formula.

This schedule gives an exact compression option and preserves a
conservative polynomial inference bound. It proves no uniform boundary
rank, small active support, or useful-presentation probability. Those
remain arithmetic questions in the
[critical path](critical-path.md) and
[boundary-moment note](boundary-moments-and-flatness.md).
