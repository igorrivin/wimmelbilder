# SparseMomentAffineReadout: sound valued compression

Source: [SparseMomentAffineReadout.lean](../formalization/Wimmelbilder/SparseMomentAffineReadout.lean).
Ordinary construction: [sparse moment alignment compression](sparse-moment-alignment-compression.md).

An actual affine row is a pair $(a,b)$, with coefficient function $a$
and original right-hand side $b$. At a fixed assignment $x$, the module
defines the linear residual functional

$$
                        (a,b)\longmapsto\sum_v a_vx_v-b.
$$

It constructs the moment rows by actual finite sums

$$
                 C_i=\sum_j\delta_j\alpha_j^i A_j.
$$

The coordinate theorem proves the explicit same-weight formulas for both
the coefficient function and the right-hand side. Zero weights, repeated
weights, zero $\alpha_j$ and degree zero need no special nondegeneracy
premise. Applying the residual functional gives exactly the corresponding
finite sum of original residuals.

Consequently every original affine solution satisfies every moment row
for every choice of weights. The source also derives inclusion of the
entire moment row span in the original augmented row span by finite-sum
and span induction; this inclusion is not supplied as an assumption.
Every row in the moment span therefore remains a valid valued equation.

## Binary target relations

The final theorem uses an actual injective ring embedding
$\iota:\mathbb F_2\to F$. Both the coefficients and values of every
original binary row are mapped by $\iota$. A separate identity proves
that this map commutes with the actual affine residual.

For original queries $c_i+w_i\cdot x$, a binary coefficient vector
$\lambda$ and answer $b$, the source constructs the augmented target row

$$
 \left(\sum_i\lambda_iw_i,\quad b-\sum_i\lambda_i c_i\right).
$$

Its residual is proved to be
$\sum_i\lambda_i(c_i+w_i\cdot x)-b$. If its embedded row belongs to
the moment span, preservation of the original solution and injectivity
of $\iota$ give the actual binary relation

$$
                    \sum_i\lambda_i(c_i+w_i\cdot x)=b.
$$

The conclusion uses the existing finite `oneHotPairing` dot-product
definition. It does not assume $x$ is one-hot; in this application $x$
is the unknown graph-edge assignment. The target coefficients and answer
are binary even though elimination can take place over the extension
field. Original query constants are retained throughout. In characteristic
two the minus signs in the generic affine convention agree with the plus
signs in the ordinary augmented-matrix description.

Eight statements cover coordinate formulas, residual moments, original
solution preservation, derived span inclusion and span soundness, scalar
embedding, target residual and sound binary readout. The exact algebra is
valid over a commutative ring where stated; the final readout explicitly
requires an injective binary embedding.

## Boundary of the checked result

No rank-preservation event, determinant identity, random field sampling,
failure probability, field acquisition, sparse input construction,
generating-series algorithm, fast matrix algorithm, or runtime is checked
here. Membership of the derived target in the moment span is a certificate
premise to be acquired by those algorithms. A rank-deficient draw may lose
relations; the theorem establishes that the relations it does supply
remain sound. Equality with the complete original family needs the
separate ordinary rank-preservation proof. Capped whole-pass coupling and
the arithmetic useful-acceptance hypothesis remain ordinary as well.

The target-only cached check and current registered umbrella passed in
session `44010` (exit 0), with eight reports using only the standard
`propext`, `Classical.choice` and `Quot.sound` axioms and no warnings.
No fresh dependency build or numerical observation was executed. The
parent subsequently registered the module. The integrated 178-module
umbrella passed in session `78647` (exit 0), using the separately checked
module objects. No frozen source or dependency changed.
