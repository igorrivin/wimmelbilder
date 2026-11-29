# Checked signed-relation modular readout

The source is
[SUnitRelationReadout.lean](../formalization/Wimmelbilder/SUnitRelationReadout.lean).
It checks the finite exponent and residue-ring identities used by the
[ordinary S-unit construction](s-unit-relation-readout.md). It does not
formalize S-units or acquire a relation lattice.

The first three statements check the actual shared-atom interface.
For finite atom and row labels, integer matrix $C$, and atoms $a_k$
in a commutative group, they derive

$$
 \prod_i\left(\prod_k a_k^{C_{ki}}\right)^{e_i}
      =\prod_k a_k^{\sum_i C_{ki}e_i}.
$$

Thus a row relation is equivalent to an atom relation at the combined
integer vector. If supplied columns $R_{kj}$ are verified atom relations
and an actual integer vector $z$ satisfies $Ce=Rz$, the source derives
the row relation. The shared expansion, column-product identity and
integer equality are explicit; no acquired kernel or field-coefficient
expansion is assumed by these three statements.

For an actual integer exponent $e$, the source derives

$$
 e\bmod2\in\{0,1\},\qquad
 e=(e\bmod2)+2\lfloor e/2\rfloor.
$$

This includes negative exponents. In an arbitrary commutative group,
the identity is propagated through powers and an actual finite product.
Given a checked relation

$$
                       \prod_{i\in s}R_i^{e_i}=1,
$$

the source derives

$$
 \left(\prod_{i\in s}R_i^{-\lfloor e_i/2\rfloor}\right)^2
                         =\prod_{i\in s}R_i^{e_i\bmod2}.
$$

It separately derives that the explicit private selector product
$\prod_{i\in s}(\text{if }e_i\bmod2=1\text{ then }h_i\text{ else }1)$
has that same square when each $h_i^2=R_i$. An actual odd coordinate
makes the filtered index set nonempty. The last two statements
specialize to units in the **supplied** numerical ring $\mathbb Z/N\mathbb Z$,
coerce the resulting products into that ring, and prove
$X^2=Y^2$ and $(X-Y)(X+Y)=0$.

There are eleven reported statements: the three shared-atom identities,
integer parity decomposition,
power decomposition, finite product decomposition, public square-root
identity, explicit private-selector identity, nonempty odd selection,
the numerical equal-square identity, and the numerical difference-times-sum
identity. The integer relation is an explicit premise; its acquisition
is not encoded as a theorem. The odd-selection premise is also explicit.
No finite-group order, factorization of $N$, or supplied public square
root is used.

Literal signed ideal cancellation, support and rank bounds, the
Lenstra–Silverberg/Ge atom-relation algorithm, integer-lattice pullback, modular
exponentiation costs, gcd readout, and the conditional private-root
probability remain ordinary. In particular the finite source does not
claim a polynomial factoring algorithm or a smaller complete exponent.

## Validation

Source SHA-256:
`7701d6e9e78cfffba11365440711414256637a549ab575fca92cf2938a38a94b`.
The pinned cached checker ran the new target followed by the unchanged
registered 246-module umbrella. Session `64463` completed with exit code
zero. All eleven axiom reports contain only `propext`, `Classical.choice`,
and `Quot.sound`, with no warnings. The durable log is
`/private/tmp/wimmelbilder-s-unit-relation-readout-final-check.log`.
No fresh dependency was built, no numerical observation was executed,
and this module was not registered by its author.

The integration check subsequently imported this exact source in the
registered 247-module umbrella. Its saved log,
`/private/tmp/wimmelbilder-s-unit-relation-readout-umbrella-check.log`,
ends with successful umbrella completion and confirms that no numerical
observation or fresh dependency build ran. The integration checker used
the already checked module artifacts rather than rerunning all targets.
