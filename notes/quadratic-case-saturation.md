# Retaining quadratic consequences and pooling all affine splits

The current case pools retain only common affine rows. A stronger sound
operation retains every common quadratic row. More strongly, one explicit
cubic matrix can acquire a space containing the common quadratic rows of
**every affine selector at once**, without listing exponentially many
selectors. This changes the acquired space; a normal-form cache alone does
not.

The operators and polynomial work bounds below are ordinary proofs. The
pointwise Boolean certificates, strict AND example, and abstract finite
strict-rank bound are
[Lean-checked](../formalization/Wimmelbilder/QuadraticCaseSplit.lean).
No arithmetic completeness or useful-rank theorem is claimed. Full
fixed-point saturation is a proposed algorithm, not an implemented result
in this note.

## 1. One polynomial matrix that covers all affine selectors

Work in the Boolean algebra
\[
 \mathcal B_V=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i).
\]
Use its unique squarefree-monomial representation. Let \(F_d\) be the
subspace of degree at most \(d\), and put
\(C_d=\sum_{j=0}^{\min(d,V)}\binom Vj\).
Let \(R\subseteq F_2\) be an explicitly acquired row space whose members
vanish at every genuine assignment of the original system.

For an affine selector \(\ell\), define the full common row space
\[
 Q_\ell(R)=(R+\ell F_1)\cap(R+(\ell+1)F_1).                 \tag{1}
\]
The previous affine-only output is \(Q_\ell(R)\cap F_1\).
If \(q=r_0+\ell h_0=r_1+(\ell+1)h_1\), then
\[
 q=(1+\ell)r_0+\ell r_1
   =r_0+\ell(r_0+r_1).                                    \tag{2}
\]
This uses \(\ell^2=\ell\) in the Boolean algebra. At a genuine assignment,
\(r_0=r_1=0\), so the common row is sound. The evaluated identity is
checked by `common_case_row_selector` and `common_case_row_lift`; the
polynomial degree accounting is an ordinary argument.

Define the larger operator
\[
 \boxed{\quad L(R)=\left(R+\sum_{i=1}^V x_iR\right)\cap F_2.\quad} \tag{3}
\]
Every generating row in the parentheses still vanishes at every genuine
assignment, and has degree at most three. Equation (2), with
\(\ell=c+\sum_i a_ix_i\), proves
\[
       Q_\ell(R)\subseteq L(R)\qquad\text{for every affine }\ell. \tag{4}
\]
Thus computing (3) is a polynomial-size implicit pool containing the
quadratic case consequences of all affine directions, including those
outside the sparse catalogue. No equality with the span of all the
\(Q_\ell\) is asserted. Collective cancellation of cubic terms in (3)
need not have one common affine multiplier.

The implementation recipe is explicit: start from a basis of \(R\),
form each basis row and its \(V\) coordinate multiples, reduce monomials
by \(x_i^2=x_i\), and eliminate in \(C_3\) columns ordered with cubic
columns first. The echelon rows whose leading columns have degree at
most two span exactly the intersection in (3). This intersection is not
obtained by simply deleting cubic coefficients from the input rows.

For original generators \(G\subseteq F_2\), if initially \(R=M_2(G)\)
under the inherited multiplier convention, then
\[
 R+\sum_i x_iR=M_3(G),\qquad L(R)=M_3(G)\cap F_2.           \tag{5}
\]
Every allowed degree-three multiplier is either already allowed at degree
two or is one variable times such a multiplier; the reverse containment
is immediate. This first-pass equality assumes the full \(M_2(G)\)
space, not an arbitrary selected set of quadratic rows. It gives a direct
way to compare with the existing cubic-matrix routine while retaining
quadratic output as well as affine output.

## 2. Strict gain when affine consequences are exhausted

Consider the single AND equation
\[
                       g=xy+z=0.
\]
Its four genuine assignments \((x,y,xy)\) have no nonzero affine
vanishing equation. Hence no sound affine-only case pool, however many
selectors it tests, can learn a new affine relation on this gate alone.
Nevertheless the quadratic
\[
                       q_x=z+xz
\]
has the two inherited degree-two representations
\[
 q_x=g+x(y+z)=(x+1)z.                                     \tag{6}
\]
It belongs to \(Q_x(\langle g\rangle)\), is sound, and is not a constant
linear combination of \(g\). Symmetrically \(q_y=z+yz\) is new. Also
\(q_x=(1+x)g\), illustrating the degree-three certificate whose Boolean
reduction has degree two.

The checked module proves (6), soundness, strictness relative to the old
one-row span, absence of any affine consequence on the full truth table,
and the exact local quadratic-completion identity. In fact every
multilinear quadratic that vanishes on the AND truth table is a combination
of
\[
                        xy+z,\quad xz+z,\quad yz+z.        \tag{7}
\]
These are output-implies-input relations. The example establishes a strict
space gain, not that this one gate needs a complicated solver.

A cheap preliminary acquisition variant is local truth-table completion:
for each original constant-arity gate, compute all its degree-at-most-two
vanishing rows once and install them globally. A direct full adder or an
AND gate has a fixed-size table, so this preprocessing has polynomial total
cost for a polynomial-size circuit. Its extra rows are sound global
consequences, though local completion need not equal (3) for the assembled
system. No experiment or arithmetic completeness claim for this variant
is supplied here.

## 3. Fixed-chart saturation and exact cost bounds

Both (1) and (3) are monotone in \(R\), contain \(R\), and preserve
vanishing on genuine solutions. Iterate (3) until the row space stops
changing, comparing exact spans rather than their dimensions alone.
Every strict change increases row rank in the fixed \(C_2\)-dimensional
space. Starting at rank \(d_0\), there are at most
\[
                 C_2-d_0\text{ strict changes},
 \qquad C_2-d_0+1\text{ calls including the stopping test}. \tag{8}
\]
The elementary rank-sequence implication in (8) is checked as
`strict_rank_pass_bound`, assuming strict growth and the ambient rank cap.
It does not formalize the matrix operator.
The final space is the least \(L\)-stable space containing the initial
space: monotonicity proves by induction that every iterate is contained
in any such stable space. It contains the fixed point obtained by iterating
common-quadratic pooling over any fixed selector family. Indeed (4) and
monotonicity give the inclusion inductively.

With a basis of size \(d\le C_2\), one call forms at most
\((V+1)d\) rows in \(C_3\) columns. Elementary dense elimination costs
\[
 O((V+1)C_2 C_3^2)
\]
bit-row work, apart from explicit index overhead. Generating products and
ordering columns is additional polynomial-size work. For a conservative
bound, multiply by \(O(\log(C_3+1))\) for index manipulations. Combining
with (8) gives
\[
 O((V+1)C_2^2C_3^2\log(C_3+1))=\widetilde O(V^{11})         \tag{9}
\]
bit work on a fixed chart. A streamed echelon basis uses
\(O(C_3^2)\) row bits, plus the retained \(O(C_2^2)\) quadratic space,
monomial indices and optional certificate/trace storage. These deliberately
loose bounds establish polynomial work, not practical performance.

For comparison, directly pooling (1) over \(s\) explicit selectors takes
\(O(sC_2^3)\) dense bit-row work per pass and at most \(C_2-d_0+1\)
passes. It can be cheaper numerically, but (3) includes all affine
selectors without needing such an explicit family. The cache in
[PinTemplate](../formalization/Wimmelbilder/PinTemplate.lean) can accelerate
construction of the same fixed case spaces; it does not strengthen them.

## 4. Affine refresh must preserve learned quadratics

When a new affine equation is acquired, eliminate it and express the
original variables in a smaller affine chart. Retain **all** acquired
quadratic rows, not just the affine rows or just their first-factor
projections. Substitute the new chart into them and into every immutable
original equation. Affine substitution does not increase quadratic degree.
The new system still represents exactly the genuine original assignments
within its covering chart.

The existing anchored charts give a concrete way to retain rows globally.
If current parameters are the values of specified original coordinates,
replace each parameter by its original anchor in an acquired quadratic.
Its restriction to the current chart is the original row, and every genuine
original assignment satisfies it. Repeated affine composition preserves
this invariant. Alternatively, retain explicit substitution/certificate
maps; silently discarding a learned quadratic can lose the new inference.

Each independent affine refresh removes a parameter, so at most the initial
\(V_0\) such refreshes occur. Applying the fixed-chart bound independently
between them gives a conservative closure-phase bound
\(\widetilde O(V_0^{12})\) for an already acquired quadratic basis of at
most \(C_2(V_0)\) rows. Reading and compressing the original input is charged
separately. Lifted global rows can likewise be maintained as a basis in
the original \(C_2(V_0)\) columns to bound their stored representation.
Substitution, preservation checks and each original-equation candidate
check have additional polynomial cost; no bound on the number of candidate
checks is supplied here. None requires expanding an original-generator certificate.
An expanded certificate's degree need not stay three after iteration.

## 5. The remaining acquisition statement

No result here identifies a fixed point of (3) with the full quadratic
vanishing ideal of the original Boolean solution set. Stability under this
particular prolongation-and-projection rule is not a completeness certificate. No theorem
here says that a distinct-semiprime multiplication system reaches the
one-dimensional true hull, or even a first-factor projection of logarithmic
rank.

The [persistent worklist](incremental-quadratic-saturation.md) now preserves
the quadratic output and executes this stronger inference on the declared
stalled arithmetic charts. Its [audited runs](quadratic-saturation-audit.md)
acquire rank-one factor images and exact certificates, while retaining
every resource status and paid operation. These outcomes concern those
declared systems and budgets. A sufficient general theorem would
instead supply useful low projected rank, or completed rank-progress at a
conditional polynomial cost/rate, on a factor-containing public length
class for every promised input. Such a theorem remains open.
