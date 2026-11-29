# Checked padded Krylov kernel construction

The source is [SparseRelationKernel.lean](../formalization/Wimmelbilder/SparseRelationKernel.lean).
It checks the finite algebraic kernel readout used in
[Sparse square-relation kernel acquisition](sparse-square-relation-kernel.md).
It does not formalize the minimal-polynomial algorithm or its running time.

Let $K$ be a commutative ring and $V$ a $K$-module with an additive
commutative group structure. For an actual linear map
$A:V\times K\to V$, the source defines

$$
 T_A(v,t)=(A(v,t),0),\qquad b=(0,1),\qquad
 k_0=b,\quad k_{i+1}=T_Ak_i.
$$

Thus $T_A$ is the zero-row padding of $A$. A degree-$d$ dependence means
the actual equality $k_d=\sum_{i<d}c_i k_i$ for some coefficient function.
The source defines the shifted vector

$$
 v_{n,c}=k_n-\sum_{i<n}c_{i+1}k_i.
$$

The six reported statements establish the following facts.

1. If $K$ is nontrivial, the actual seed $b$ is outside the image of
   $T_A$, because every image has last coordinate zero.
2. The recursively defined $k_i$ equals $T_A^i b$.
3. Every actual dependence at degree $n+1$ has $c_0=0$. Applying the
   last-coordinate map to the finite sum proves this directly.
4. If that dependence is the first one, $v_{n,c}\ne0$ and
   $A v_{n,c}=0$. A zero shifted vector would give a dependence at degree
   $n$; applying $T_A$ to the shifted vector and using $c_0=0$ proves
   its kernel property. Neither a nonzero kernel vector nor a
   minimal-polynomial equation is supplied as a premise.
5. If $K$ and $V$ are finite, an actual dependence exists. Two equal
   Krylov vectors give one using an explicitly chosen coefficient
   function with a single coefficient equal to one.
6. If additionally $K$ is nontrivial, choosing the least actual
   dependence gives a positive degree and the concrete nonzero vector
   above in the original kernel. The theorem retains the dependence,
   its minimality, and the zero constant coefficient in its conclusion.

The first-dependence implications do not require a field or finite
dimension. Finiteness is used only for the two existence statements;
nontriviality is explicitly required for the seed and final positive
degree conclusions. The algebra also covers the empty first shifted
sum, when $n=0$.

For the ordinary binary relation problem, take $K=\mathbb F_2$ and
$V=\mathbb F_2^h$, so $A$ is the actual $h\times(h+1)$ relation map.
Writing
$m(X)=X^{n+1}-\sum_{i\le n}c_iX^i$, the checked shifted vector is the
ordinary expression $(m/X)(T_A)b$. This polynomial notation and the
identification with the efficiently acquired vector minimal polynomial
remain ordinary; the source proves its finite-sum content.

The sharp degree bound $\deg m\le h+1$, coordinate filtering,
Berlekamp--Massey with its retained forward span, saved-power tables,
convolution and sparse matrix-vector bit costs are not checked here.
The finite-orbit existence proof is not an implementation of that paid
algorithm. Relation collection, smoothness, selection independent of
the roots, the fresh whole-trial square-root law, restart analysis and
the resulting factoring bound also remain ordinary.

## Validation

Source SHA-256:
`32b8c83a21933be872c25835a17a0feaec8d04aea77fcca45803b6320920418b`.
The pinned cached checker ran this target followed by the unchanged
registered 242-module umbrella; final session `40078` completed with exit
code zero. The target produced six axiom reports, using only subsets of
`propext`, `Classical.choice`, and `Quot.sound`, with no warnings.
The durable log is
`/private/tmp/wimmelbilder-sparse-relation-kernel-final-check.log`.
No fresh dependency was built and no numerical observation was executed.

After registration, the 243-module umbrella alone was checked in session
`14489`, with exit code zero. Its log is
`/private/tmp/wimmelbilder-sparse-relation-kernel-umbrella-check.log`.
Unchanged module targets were not rebuilt.
