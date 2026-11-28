# Two exact affine pieces for a rank-two source quadratic

The [first phase-compiler runs](quadratic-phase-compiler-runs.md)
motivate changing the initial representation while preserving the full
original equations. This note proves the conversion. The resulting
positive affine compiler and its same-suite comparison are now
[implemented and independently audited](rank-two-affine-compiler-audit.md).

Let \(q\) be a Boolean quadratic over \(\mathbb F_2\), whose polar
bilinear form has rank at most two. If \(q\) is affine, its zero set is
already one affine piece. Otherwise choose a quadratic monomial
\(x_i x_j\) and write
\[
 q=x_i x_j+x_i a(z)+x_j b(z)+r(z),
\]
where \(a,b\) are affine and \(z\) contains the other variables. Define
\[
 u=x_i+b(z),\qquad v=x_j+a(z),\qquad
 \ell=r(z)+a(z)b(z).
\]
Boolean expansion gives \(q=uv+\ell\). This change of coordinates is
invertible with \(z\) retained. Its polar form is the orthogonal sum
of the nonsingular two-dimensional \(uv\) block and the polar form
of \(\ell\). Rank at most two therefore forces the latter to vanish:
\(\ell\) is affine. Constant and square terms are reduced using
\(x^2=x\).

The conversion can simply compute and verify that the residual
\(\ell\) has no quadratic monomials, as well as the identity
\(q=uv+\ell\). It does not need to trust an external rank declaration.
All displayed polynomial operations have polynomial bit cost in the
explicit quadratic description.

The exact disjoint decomposition is
\[
 [q=0]=[u=0,\ell=0]+[u=1,v+\ell=0].
\]

Equation (1).
When \(u=0\), the equation is \(\ell=0\); when \(u=1\), it is
\(v+\ell=0\). The branches are disjoint.
[RankTwoAffineSplit](../formalization/Wimmelbilder/RankTwoAffineSplit.lean)
checks (1), its logical zero-set equivalence and disjointness over
\(\mathbb F_2\). The polar-rank argument and extraction algorithm
above are ordinary proofs, not assertions of that Lean module.

An AND equation \(z+xy=0\) has polar rank two. A majority equation
\(c+xy+xz+yz=0\) has polar rank two: its three-variable alternating
polar matrix has rank two. Affine equations have rank zero.
Affine substitution cannot increase polar rank. Thus every individual
source equation in the direct-adder presentation, after the current
affine preprocessing, admits this conversion. Arbitrary sums of learned
quadratics need not: \(ab+cd\) has polar rank four. Each supplied row
must be verified rather than inheriting this claim from unrelated rows.

The source now has two nonnegative affine-support terms of weight one,
instead of two signed half-weight phase terms. Products intersect
affine supports. Summing private variables gives an affine projection
with its exact power-of-two fiber multiplicity. The class is closed;
no quadratic phase is needed in this variant.

After projection, formerly disjoint pieces may overlap. They are still
a sum of counts, not an unweighted union. Equal pieces have their
coefficients added. Every active message counts completions of a
factor-consuming subproblem; with \(e\) eliminated bits its value at
each boundary assignment is at most \(2^e\). Nonnegativity implies
that every surviving coefficient of a nonempty piece is at most
\(2^e\), so \(e+1\) bits suffice for that coefficient.

This precision bound does not bound the number of pieces or joins.
Negative phase terms can cancel in ways positive affine pieces cannot.
The useful next experiment is an explicit comparison of constructed
products, normalization and retained lists under unchanged public
inputs and limits. A polynomial bound on their total work, or a
fixed-input expected cost/success theorem, remains the global target.
