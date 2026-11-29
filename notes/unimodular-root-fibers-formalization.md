# Checked scope of unimodular root fibers

[`UnimodularRootFibers.lean`](../formalization/Wimmelbilder/UnimodularRootFibers.lean)
checks the actual monomial change of coordinates used by the
[saturated seed-relation construction](saturated-seed-relation-basis.md).
Two explicit integer inverse-array equations give a full Cartesian
square-root-box equivalence. The desired bijection, a binary rank
assertion, or an independence conclusion is not supplied as a premise.

## The five checked claims

Let $I$ be a finite index type and $G$ any commutative group. For
an integer array $E:I\times I\to\mathbb Z$, define the literal
row-wise transform

$$
                      T_E(x)_i=\prod_{j\in I}x_j^{E_{ij}}.
$$

Negative exponents use the actual group inverse. No finiteness
assumption on $G$ is needed for the algebraic claims.

1. `root_monomial_transform_comp` proves

   $$
             T_E(T_F(x))=T_{EF}(x),\qquad
                         (EF)_{ik}=\sum_jE_{ij}F_{jk}.
   $$

   The proof expands and exchanges the actual finite products,
   and reuses `MonomialCertificate.monomial_zpow_sum` for the
   integer exponent sum. It applies before any inverse or root
   equation is assumed.

2. `root_monomial_transform_identity` proves $T_{I_I}(x)=x$ for
   the literal integer array $(I_I)_{ij}=1$ when $i=j$ and zero
   otherwise.

3. `unimodularRootMonomialEquiv` takes the actual equations

   $$
       \sum_jE_{ij}F_{jk}=\delta_{ik},\qquad
       \sum_jF_{ij}E_{jk}=\delta_{ik}
                           \quad(i,k\in I),
   $$

   and constructs $(I\to G)\simeq(I\to G)$ with forward map
   $T_E$ and inverse $T_F$. Both inverse identities follow from
   claims 1 and 2. The equations concern integer coefficients,
   not assumed inverse maps on the group.

4. `unimodularRootSquareBoxEquiv` restricts those actual maps to
   the full Cartesian square-root boxes:

   $$
       \prod_{i\in I}\{x:x^2=R_i\}
       \simeq
       \prod_{i\in I}\{y:y^2=T_E(R)_i\}.
   $$

   A private helper proof derives the square compatibility
   $T_E(x)_i^2=T_E(x^2)_i$ by multiplying the literal powers.
   The supplied integer inverse equations then prove both root-box
   inverse identities. The inverse map uses $F$ on the actual
   output roots. No selected reference roots or root-existence
   assumptions are needed.

5. `unimodularOddRootSquareBoxEquiv` allows a separate natural
   number $j_i$ at each output coordinate and constructs

   $$
       \prod_{i\in I}\{x:x^2=R_i\}
       \simeq
       \prod_{i\in I}
          \{z:z^2=T_E(R)_i^{\,2j_i+1}\}.
   $$

   It composes claim 4 with the previously checked
   `binaryPowerOddSquareFiberEquiv` at each coordinate. That
   coordinate equivalence has forward map $y\mapsto y^{2j_i+1}$
   and inverse $z\mapsto z/T_E(R)_i^{j_i}$. Thus the full
   transformed box is acquired from explicit inverse maps, rather
   than a supplied output-independence assertion.

The empty index type is allowed, as are empty individual root
fibers. All output coordinates are retained by the formal
equivalence. Projection onto the first $r$ basis rows is an
ordinary use of this full-box result.

## Ordinary scope

Acquiring Smith normal form and its multiplier matrices, the
saturated lattice and its basis, and the integer annihilator
witnesses all remain ordinary. The module starts with the
explicit two-sided integer inverse equations; it does not claim
an algorithm for finding those arrays.

For a finite modular unit group, the equivalence transports
uniform measure on the full Cartesian box. The interpretation as
independent four-root fibers, selection of a maximum-order
reference, conditional independence after revealing that root,
comparison success bounds, adaptive spent-parity-span rules and
all source-conditioning arguments remain ordinary. No probability
or expected-cost theorem is attributed to this finite core.

The module does not formalize CRT factor extraction, relation
acquisition, algebraic specialization, rational surplus bounds,
normal-form or modular bit costs, or a useful model-admission
rate. It does not treat abstract shared-row labels as new private
roots; applying the construction to the actual seed coordinates
is part of the ordinary interface.

## Validation record

Final source SHA-256:
`ebcd1cf37bea9ce845131eff51571f37258c7015b98229f897b360d0c2557d62`.

Initial cached session **49985** exited one. The product-power
rewrite needed explicit arguments and the symmetric orientation
of `Finset.prod_zpow`. A private square-compatibility lemma was
also moved before the unnecessary `DecidableEq` section variable
to remove an unused-variable warning. No exported mathematical
statement changed. The initial log is
`/private/tmp/wimmelbilder-unimodular-root-fibers-check.log`,
SHA-256
`9834a9319f61acbf66ea4f128d852815ef18f51296cf9b7b774caa18173f5d69`.

Final cached session **6339** exited zero after checking this
target and the unchanged registered **281-module umbrella**.
It used the pinned Lean 4.35.0 executable, existing package
artifacts, the derivative overlay, and a local `MODULES` override
containing only `UnimodularRootFibers`. Its log is
`/private/tmp/wimmelbilder-unimodular-root-fibers-final-check.log`,
SHA-256
`faa87699666201c7a09bfd29e449c380cc908d5887d193a5d8ce129e6a9fa110`.

All five exported claims report exactly `propext`,
`Classical.choice` and `Quot.sound`. The successful log has no
warnings or admissions. No new local instances, registry edits,
dependency fetches, fresh dependency builds, numerical observations
or experiments were used. The unchanged successful target was
not rerun.

After registration, session **6319** exited zero checking only the
updated **282-module umbrella**, with an empty local target override.
The new source was not rerun. The log is
`/private/tmp/wimmelbilder-unimodular-root-fibers-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
