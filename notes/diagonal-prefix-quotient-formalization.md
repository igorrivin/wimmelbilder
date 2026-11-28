# Checked coefficient refinement for the diagonal prefix quotient

[DiagonalPrefixQuotient.lean](../formalization/Wimmelbilder/DiagonalPrefixQuotient.lean)
checks eight statements supporting the
[local interval quotient](diagonal-prefix-quotient.md). It uses a
commutative ring and a supplied module; the application specializes to
binary coefficients and a tensor space modulo certified zero rows.

The coefficient refinement is an actual linear map. For a finite index
set $I$ and selected cell $i_0$, its codomain has indices $I\sqcup\{*\}$:

$$
 (J\lambda)_i=\lambda_i,\qquad
 (J\lambda)_*=\lambda_{i_0}.
$$

Restriction to the old indices is a proved left inverse, so $J$ is
injective. The module then defines the actual finite linear combinations
of old and refined rows. From the generator-wise identities

$$
 D_i=A_i+[i=i_0]B
$$

it proves equality of the old combination and the refined combination
at $J\lambda$. The receiving module can be the quotient by the new zero
space, so these identities express a split modulo those certified zeros.
Membership in any supplied available-row submodule is preserved; a
further theorem maps the entire old coefficient-relation submodule into
the new one. Neither injectivity nor finite-sum preservation is assumed.
The arithmetic validity of the supplied generator identities is ordinary.

The final three statements are exact natural-number consequences: a
supplied nondecreasing relation rank permits at most one additional
defect after adding one coordinate; a finite trace satisfying
$\psi_{j+1}+g_j\le\psi_j+a_j$ satisfies

$$
 \sum_{j<T}g_j+\psi_T\le\psi_0+\sum_{j<T}a_j;
$$

and supplied initial-defect and injection bounds give the corresponding
total-gain bound. The identification of these ranks with finite-dimensional
relation spaces, arithmetic interval partitions, product-range exclusion,
the matrix intersection algorithm, costs, and conditional expected-work
law remain ordinary proofs. No dimension or runtime claim is hidden in
the natural-number hypotheses.

The first two target checks found unavailable helper-lemma names and a
finite-sum rewrite elaboration issue. These were repaired with explicit
finite-sum arguments; no statement was weakened. The final target and
then-current umbrella check passed in session 60434, exit zero, with no
warnings. All eight printed axiom lists contain only the standard
propext, Classical.choice and Quot.sound where needed; the refinement
left inverse and injectivity use only Quot.sound. There are no custom
axioms, sorry or native_decide. No numerical observation or fresh
dependency build was run. The module is registered; the 158-module
umbrella passed in session 36771, exit zero.
