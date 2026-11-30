# Actual field and global-unit proofs for the endpoint source

The [common-field construction](common-field-endpoint-source.md) now has
Lean proofs of actual irreducibility and global-unit integrality, extending
its earlier [five coefficient certificates](common-field-endpoint-formalization.md).
The new statements derive these conclusions; they do not take an
irreducibility or integrality conclusion as a hypothesis.

## Irreducibility over the integers and rationals

[`Wimmelbilder.EndpointIrreducibility`](../formalization/Wimmelbilder/EndpointIrreducibility.lean)
exports two theorems. For the actual polynomial

$$
 f(T)=1+c(T-w_e)\prod_{j\ne e}(T-w_j)^2,
$$

membership of $e$ in the supplied finite set and $c\equiv2\pmod4$
imply both $\mathrm{Irreducible}(f)$ over $\mathbb Z$ and
irreducibility of its coefficient image over $\mathbb Q$.
Distinct node values are not needed for these algebraic statements.

The proof acquires primitivity from the actual value $f(w_e)=1$.
It uses the previously checked reciprocal coefficient conditions in
Mathlib's Eisenstein criterion at $(2)$, then proves the reciprocal
factor-transfer step. The nonzero constant coefficient needed there
comes from the odd reciprocal top coefficient. Mathlib's primitive
Gauss theorem supplies the transfer to $\mathbb Q$.

The two public names are
`endpoint_source_irreducible_int` and
`endpoint_source_irreducible_rat` in namespace `SemiprimeDiscussion`.
In particular, the field construction can use the actual irreducible
polynomial over $\mathbb Q$.

## Actual units in the integral closure

[`Wimmelbilder.EndpointUnitIntegrality`](../formalization/Wimmelbilder/EndpointUnitIntegrality.lean)
exports three theorems. Let $f\in\mathbb Z[T]$, let $K$ be a field
with an integer algebra structure, and suppose

$$
                  f(w_i)=f(w_0)=1,\qquad f(\alpha)=0\text{ in }K.
$$

The actual endpoint equations first prove that both
$w_i-\alpha$ and $w_0-\alpha$ are nonzero. The module constructs
a monic integer annihilator of

$$
                         \eta=\frac{w_i-\alpha}{w_0-\alpha}.
$$

It translates $f$ to the first endpoint, uses the acquired
common-value polynomial, and proves that its evaluation at this
fraction vanishes. The padded homogeneous degree
$\mathrm{natDegree}(f)+2$ permits the existing coefficient theorem
to apply without a separate low-degree case; it does not change the
annihilator conclusion. Swapping endpoints constructs the annihilator
of $\eta^{-1}$.

Thus `endpoint_ratio_and_inverse_integral` derives both actual
`IsIntegral` statements. Finally `endpoint_ratio_global_unit` packages
the two integral elements and their inverse equations as an actual
`IsUnit` in `integralClosure` $\mathbb Z\ K$. The conclusion is
stronger than being a nonzero element of the ambient field.

The third public name is `endpoint_ratio_monic_annihilator`.
These statements assume neither monicity nor irreducibility of the
input $f$, and they allow coincident endpoints. Their hypotheses
specialize directly to the acquired endpoint polynomial.

## Reproduction and exact scope

Both modules passed pinned Lean 4.35.0 and all nine dependency revision
checks. Their axiom reports contain only `propext`, `Classical.choice`
and `Quot.sound`; no proof placeholders or additional axioms occur.

With the repository's pinned Lake environment, build the targets by

```sh
lake build Wimmelbilder.EndpointIrreducibility Wimmelbilder.EndpointUnitIntegrality
```

The local cached verification completed 96 previously missing official
Mathlib dependencies, including Eisenstein and Gauss, in an isolated
`.lake/endpoint-irred-overlay`. It used the unchanged pinned source and
the official `autoImplicit=false` and `maxSynthPendingDepth=3` options;
existing source files and compiled artifacts were not replaced. For the
cache checker this complete overlay must precede the other Mathlib
overlays. A normal Lake build compiles the same dependency closure.

The ordinary proof still supplies the one-real signature, the norm-one
identification, legal modular square-root readout, source probabilities
and bit costs. These five new public algebraic theorems prove no useful
square-kernel probability and change no complete factoring bound.
