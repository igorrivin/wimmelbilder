# Least-space transport, geometric refresh, and the coefficient ring

The checked result in [AffineRefresh.lean](../formalization/Wimmelbilder/AffineRefresh.lean)
strengthens the fixed-image statement in
[FilteredProjection.lean](../formalization/Wimmelbilder/FilteredProjection.lean):
it transports the **least** stable space and recovers it by low preimage.
It is an abstract module theorem with explicit compatibility and kernel
hypotheses. It does not verify a refresh implementation, acquire the needed
affine equations, or prove arithmetic completeness.

## 1. The exact transport statement

For linear operators \(f_i:V\to V\), a low submodule \(H\subseteq V\),
and a retained submodule \(R\), write
\[
 T_f(R)=R+\sum_i f_i(R),\qquad L_f(R)=T_f(R)\cap H.
\]
Let \(\rho:V\to W\) be linear, with target low space \(H'\) and
operators \(g_j\). Assume
\[
 \rho(H)=H',\qquad
 \rho(T_f(S))=T_g(\rho(S))\quad\text{for every }S\subseteq H.       \tag{1}
\]
Let \(R_0\subseteq H\), and suppose \(R\) is the least
\(L_f\)-stable submodule containing \(R_0\). Finally, suppose a
higher space \(D\) satisfies
\[
 T_f(R)\subseteq D,\quad H\subseteq D,\quad
 \ker\rho\cap D\subseteq T_f(R).                                  \tag{2}
\]
Then
\[
 \rho(R)=\text{the least }L_g\text{-stable space containing }\rho(R_0),
 \qquad R=H\cap\rho^{-1}(\rho(R)).                                \tag{3}
\]
No separate surjectivity of \(\rho\) on the entire ambient module is
required; its required surjectivity on the low space is explicit in (1).

The proof has two directions. The filtered-intersection lemma and (2)
show that \(\rho(R)\) is stable. Conversely, for every stable target
space \(U\), its low preimage \(P=H\cap\rho^{-1}(U)\) is stable:
if \(x\in T_f(P)\cap H\), then (1) gives
\(\rho(x)\in T_g(U)\cap H'=U\). Containment of \(R_0\) in \(P\)
is equivalent to containment of \(\rho(R_0)\) in \(U\).
Source leastness therefore proves target leastness. Equation (2) and
source stability also imply \(\ker\rho\cap H\subseteq R\); this
recovers the full preimage equality in (3).

The checked theorem names are:

- `affine_refresh_preimage_fixed`;
- `affine_refresh_containment_iff`;
- `affine_refresh_preimage_recovery`;
- `affine_refresh_least_transport`.

They are valid over a general ring and modules. The Boolean application
still needs the ordinary algebraic hypotheses proved in
[affine-worklist-compression.md](affine-worklist-compression.md): known
consistent affine equations define the substitution, their quadratic
multiples supply the low kernel, and their cubic multiples supply (2).
Every learned quadratic must be retained through substitution. Keeping
only the affine rows would not meet this argument.

## 2. A fixed fractional refresh schedule

Suppose the parameter counts satisfy \(bV_{j+1}\le aV_j\), for
fixed natural numbers \(0<a<b\). The checked theorem
`affine_refresh_geometric_power_bound` gives the root-free integer bound
\[
 b^jV_j\le a^jV_0.                                                \tag{4}
\]
For a closure-phase coefficient bound \(O(V_j^9)\), ordinary summation
then gives
\[
 \sum_j V_j^9\le\frac{V_0^9}{1-(a/b)^9}.                           \tag{5}
\]
Thus refreshing only when \(8V_{j+1}\le7V_j\) preserves the
\(O(V_0^9)\) order of this bound. There are \(O(\log(V_0+1))\)
nontrivial phases, with constants depending on the fixed ratio. Handle
a zero- or one-parameter chart directly. The Lean statement is (4),
not the series estimate or a machine-cost theorem.

A refresh does not refund old work. The phase estimate is only one
component of the trial cost: initial circuit acquisition, retained-row
substitution, affine elimination, original-wire chart composition,
certificate transport, active-column construction, storage and readout
must also be charged. Least-space transport concerns a completed
uncapped calculation; it does not identify the partial spaces reached
by different schedules under a common resource cap.

## 3. The compact carry equations need a different coefficient ring

The compact carry-column presentation has \(O(n\log n)\) Boolean
variables and quadratic congruences modulo \(2^b\), with
\(b=O(\log n)\). Its arithmetic modulus is not the parity modulus of
a solution count. Reducing its coefficient rows modulo two can erase
constraints: \(2x=0\pmod4\) becomes the zero equation modulo two.
The existing field worklist cannot simply consume those reduced rows.

There is a sound algebraic module alternative. Put
\[
 A=\mathbb Z/2^b\mathbb Z,\qquad
 \mathcal B_A=A[x_1,\ldots,x_V]/(x_i^2-x_i).
\]
Its degree-at-most-two piece is a free \(A\)-module of rank
\(C_2=1+V+\binom V2\). For a submodule \(R\subseteq F_2\), the
same definition \(L(R)=(R+\sum_i x_iR)\cap F_2\) is sound for
Boolean solutions. Every strict enlargement of \(R\) increases its
cardinality by a factor of at least two. Since
\(|F_2|=2^{bC_2}\), there are at most \(bC_2\) strict enlargements.
This is a genuine polynomial chain-length bound.

That bound is not yet a polynomial implementation or a useful
candidate-space theorem. A correct exact module algorithm must handle
nonunit pivots, torsion, low-degree intersection and changing generators.
For example, a row with leading coefficient \(2^e\) can have a nonzero
annihilator multiple \(2^{b-e}\) times the row whose leading entry
vanishes and whose lower entries remain. Unit-only Gaussian elimination
would miss that consequence. The immutable field-pivot argument and its
one-queue-entry-per-low-row bound cannot be reused without this work.
Coefficient arithmetic and these additional reductions must be charged
in \(b\), not treated as free ring operations.

## 4. Flatness over the ring is not the field readout theorem

A one-variable example isolates an additional obstacle. In
\(\mathcal B_{\mathbb Z/4}=\mathbb Z/4[x]/(x^2-x)\), take
\[
 R=\langle2x\rangle.
\]
Here \(F_1=F_2\), so the affine-to-quadratic quotient is automatically
flat. Also \(x(2x)=2x\), so \(R\) is already \(L\)-stable. Its
only genuine Boolean solution is \(x=0\), but
\[
 F_2/R\simeq\mathbb Z/4\;\times\;\mathbb Z/2.                     \tag{6}
\]
Under evaluation at zero and one, the ideal generated by \(2x\)
is \(\{0\}\times\{0,2\}\); the second component of (6) survives
although the equation has value two at \(x=1\).

Thus the field proof step “a nonzero joint eigenspace forces every
original equation to evaluate to zero” fails in the presence of
torsion. The scalar two annihilates a nonzero component. A free-module
or suitable faithfulness hypothesis would address this particular step,
but is a new condition, not a consequence of flatness or the chain bound.
Likewise, the quotient map need not have the linear section used in a
field normal-form construction. Affine congruences over \(A\), restricted
to Boolean variables, are not automatically an affine space over
\(\mathbb F_2\) with the existing projection-rank readout.

This example concerns this exact inference rule. It is not a lower bound
for stronger valuation-aware reasoning, other presentations, or factoring.
Even dividing a congruence by two changes its precision; an inference
that restores the original precision needs an additional range or
Boolean-value argument.

## 5. The next proof priorities

The module route is a defensible alternative representation project:
first acquire exact torsion-aware module closure and a sound, useful
Boolean readout; then establish that the actual arithmetic family often
meets that readout condition. Smaller variable count alone does not
establish either step.

The field route currently has fewer unresolved layers. Its affine
refresh preserves the completed inference space exactly, and flatness
can be tested by public linear algebra. The proposed defect-repair
construction in a flat field quotient is therefore a more immediate
conditional structural improvement. Neither flatness, small projected
rank, nor a favorable presentation probability has been proved uniformly
for multiplication. The required expected-cost/success statement remains
on each fixed input, including source construction and every failed trial.
