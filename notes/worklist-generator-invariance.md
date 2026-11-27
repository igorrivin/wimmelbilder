# Which changes of operators leave saturation unchanged?

Let R be a subspace of a module, and let f_i be linear operators. Write
\[
 T_f(R)=R+\sum_i f_i(R),\qquad L_f(R)=T_f(R)\cap F_{\le2}.
\]
Suppose a second finite family satisfies
\[
 g_j=a_j\operatorname{id}+\sum_i b_{ji}f_i.
\]
Every g_j(r), for r∈R, belongs to T_f(R). Hence T_g(R)⊆T_f(R).
If each f_i also has an affine linear expression in the g_j and the
identity, the reverse inclusion holds. Thus
\[
 T_f(R)=T_g(R),\qquad L_f(R)=L_g(R)
\]
for every supplied R. These statements are checked in
[WorklistGenerators.lean](../formalization/Wimmelbilder/WorklistGenerators.lean),
including the one-sided inclusion. The coefficients are fixed for each
operator, independently of the vector on which it acts.

For Boolean polynomials, take f_i(r)=x_i r. Replacing the variables used
as multipliers by an invertible affine coordinate family
z_j=a_j+Σ_i b_ji x_i gives exactly such mutually spanning operator
families. The identity contribution is already available through R.
The complete step and its least fixed point are therefore unchanged
when these new multipliers act on the same polynomial space.

Transporting the entire presentation through an invertible affine change
of coordinates gives the corresponding covariance statement: the Boolean
algebra automorphism preserves F_{≤2}, F_{≤3}, multiplication and sums,
so it transports the fixed point. This last coordinate identification
is an ordinary proof, not a formalized Boolean-polynomial automorphism
construction in the linked module.

Queue order, row order and legal echelon choices likewise cannot change
the exact terminal space, by the leastness theorem in
[QuadraticWorklist](../formalization/Wimmelbilder/QuadraticWorklist.lean).
They can change cost and the partial relations obtained under a finite
resource limit. No statement here identifies those capped distributions.

This distinguishes two probabilistic questions. Randomizing only these
choices cannot improve the completed fixed point for a fixed initial
relation space. A randomized arithmetic presentation can change that
space through different auxiliary equations, and therefore still needs
its own useful-rank and total-cost law. Polynomial termination supplies
the cost bound for this inference step; it does not supply the required
probability of a small factor image.
