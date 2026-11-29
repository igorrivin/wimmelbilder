# Primitive monomial fibers: finite formalization scope

The source
[PrimitiveMonomialFibers.lean](../formalization/Wimmelbilder/PrimitiveMonomialFibers.lean)
checks the finite group-counting core of
[short-unit relation admission](short-unit-relation-admission.md).
It reuses the signed exponent-sum identity from
[MonomialCertificate.lean](../formalization/Wimmelbilder/MonomialCertificate.lean).

Let $G$ be a commutative group, and let $e,a:\mathrm{Fin}(s)\to\mathbb Z$
satisfy the actual Bézout identity

$$
                         \sum_i a_i e_i=1.
$$

The source defines the literal homomorphism and section

$$
\Phi_e(x)=\prod_i x_i^{e_i},\qquad
                         s_a(g)=(g^{a_i})_i.
$$

It derives $\Phi_e(s_a(g))=g$ using integer exponent multiplication and
the finite sum identity. Surjectivity, equal fiber sizes and a probability
bound are not supplied as premises.

The source then constructs the explicit equivalence

$$
\ker\Phi_e\times G\simeq G^s,
\qquad (k,g)\longmapsto k\,s_a(g),
$$

whose inverse is

$$
             x\longmapsto\bigl(x/s_a(\Phi_e(x)),\Phi_e(x)\bigr).
$$

Here the kernel is the actual subtype of tuples with monomial value one.
Both inverse laws are proved. Division by $s_a(g)$ separately constructs
an equivalence from the actual fiber $\Phi_e^{-1}(g)$ to that kernel.
These constructions work before any finiteness assumption.

For finite $G$, the derived equivalences prove

$$
|\ker\Phi_e|\,|G|=|G|^s,
\qquad
|\Phi_e^{-1}(g)|=|\ker\Phi_e|=|G|^{s-1}.
$$

The source derives $s>0$ from the Bézout identity and uses the group
identity to ensure $|G|>0$, so neither natural subtraction nor cardinal
cancellation hides an empty-domain exception. The trivial group is
allowed; exponent coordinates and Bézout coefficients may be zero or
negative.

Finally, for a supplied finite set $E$ of exponent vectors, each with a
Bézout witness, the source defines the actual union

$$
\mathcal U_E=\{x\in G^s:\exists e\in E,\ \Phi_e(x)=1\}
$$

and derives

$$
                     |\mathcal U_E|\le |E|\cdot|G|^{s-1}.
$$

Overlapping fibers are deduplicated in the union; the finite sum bounds
its cardinality from above. For $s=0$, the witness condition forces $E$
to be empty, and the displayed union bound remains valid. The family
itself is not enumerated by a claimed algorithm.

The nine reported statements are the section identity, the two explicit
equivalences, positive arity, the kernel product cardinality, the kernel
cardinality, the fixed-fiber cardinality, the actual union membership
characterization, and the union cardinality bound. This module takes
literal Bézout witnesses; it does not derive them from a particular gcd
implementation or construct a bounded relation family from number-field
units.

Uniform finite probability follows ordinarily by dividing these counts
by $|G|^s$. The number-field logarithm map and separation bound, Dimitrov's
theorem, cube packing, primitive relation construction, field-adaptive
admission argument, source-law comparisons, private-root probabilities,
and all acquisition and bit costs remain outside Lean. In particular,
the source does not prove that a factoring input admits the requested
unit system or that such a system can be constructed efficiently.

The initial cached target and unchanged 257-module umbrella passed in
session `24864`; its log remains
`/private/tmp/wimmelbilder-primitive-monomial-fibers-check.log`. That
umbrella did not yet import the new module. The first registered umbrella
check then detected an anonymous local-instance name collision with an
existing module. Giving this module's instance the explicit unique name
`primitiveMonomialPropDecidable` fixed the integration issue without
changing any statement or mathematical proof.

The changed target and the registered 258-module umbrella both passed the
pinned cached checker in final session `22639`, exit zero. The final log
is `/private/tmp/wimmelbilder-primitive-monomial-fibers-final-check.log`.
All nine reports use only `propext`, `Classical.choice` and `Quot.sound`.
The final check had no warnings or admissions; no fresh dependency build
or numerical experiment was performed. The final source SHA-256 is
`3758ab52f26340a3ddbf05434934a01d58a3490d127f4935d346dc8aa43ec24e`.
