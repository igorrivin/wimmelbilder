# Scope of the parent-root gate formalization

The checked module
[ParentRootGate.lean](../formalization/Wimmelbilder/ParentRootGate.lean)
proves four finite arithmetic statements supporting the
[two-target parent-root gate](planted-parent-root-gate.md).
It acquires a polynomial Taylor remainder, then derives a derivative
congruence from actual point and value congruences. It assumes neither
that derivative congruence nor a simple-root conclusion.

## 1. The four finite claims

1. `parent_root_taylor_quotient`, over any commutative ring, acquires
   a polynomial $Q$ satisfying the literal identity

   $$
   F-F(s)-F'(s)(X-s)=(X-s)^2Q.
   $$

   Scalar constants in this display are constant polynomials. The
   proof uses two actual linear-factor divisions from the checked
   translated-helper module and differentiates the first quotient
   identity to identify its value at $s$ with $F'(s)$.

2. `parent_root_two_value_congruence` is directly over the integers.
   It assumes $\ell\ne0$, the literal Bezout certificate
   $\delta\delta_i+\ell\delta_b=1$, and

   $$
   \ell\mid x_i-s,\qquad
   \ell^2\mid x_1-x_2-\ell\delta\eta,\qquad
   \ell^2\mid F(x_i)-\ell\delta z_i.
   $$

   It derives both

   $$
   \ell\mid F(s),\qquad
   \ell\mid\eta F'(s)-(z_1-z_2).
   $$

   The proof evaluates the acquired Taylor quotient at both points,
   subtracts the resulting equalities, cancels the nonzero integer
   $\ell$, and uses the supplied Bezout identity to cancel $\delta$
   modulo $\ell$. No primality assumption is necessary.

3. `parent_root_simple_iff` adds the actual certificate
   $\eta\eta_i+\ell\eta_b=1$ to those same point/value premises.
   It derives the root, the normalized congruence and the equivalence

   $$
   \ell\mid F'(s)-\eta_i(z_1-z_2),\qquad
   \ell\nmid F'(s)\ \Longleftrightarrow\ \ell\nmid z_1-z_2.
   $$

   This is a divisibility equivalence for any nonzero modulus.
   Its interpretation as simplicity is made over a prime residue
   field in the ordinary source proof.

4. `parent_root_two_choice_separation`, over a field with $2\ne0$,
   assumes $u\ne0$. For every forbidden value $a$, it derives both

   $$
   (u\ne a\ \text{or}\ 3u\ne a),\qquad
   (u^2\ne a\ \text{or}\ (3u)^2\ne a).
   $$

   The proof uses the actual differences $2u$ and $8u^2$.
   Neither a successful choice nor an acquired cardinality is a
   premise. The ordinary shell construction separately ensures that
   multiplication by three preserves its permitted nonzero targets.

## 2. The ordinary specialization and exclusions

The integer derivative theorems use affine coordinate representatives
$x_i$ and their literal congruence certificates modulo $\ell^2$.
The ordinary homogeneous source acquires inverses of $b_i$ modulo
$\ell^2$, sets $x_i=a_i/b_i$, and normalizes its targets by
$b_i^{-d}$. For determinant
$a_1b_2-a_2b_1=\sigma\ell\delta$, it takes
$\eta=\sigma/(b_1b_2)$ modulo $\ell$ and supplies the relevant
Bezout certificates. This homogeneous normalization and acquisition
of inverses remain ordinary; the finite module does not assume their
conclusion under the name of a Taylor theorem.

The module does not formalize the target-shell cardinalities,
uniform target generation, whole-target restart law, coefficient
acceptance probability, source bit cost, private-root distribution,
or acquisition of the two input points. The two-choice result is
arithmetic separation, not a probability theorem. No content,
leading-coefficient, ideal-invertibility or global discriminant
claim is attributed to it. In particular a simple selected root
does not exclude a repeated root elsewhere modulo the same prime.

## 3. Saved validation

The final source SHA-256 is

```text
bc83b9ddcd9f43f8ebf57eeb90ffcea9eceb4a42ea15868c65fd32c6cf0e81b4
```

The only imports are the already checked `NormCertificateReadout`
and `TranslatedHelperUnit` modules. Validation used pinned Lean
4.35.0, the existing pinned packages and the existing derivative
overlay. No dependency build or numerical observation was performed.

The first targeted check, session `28980`, exited zero and proved all
four statements plus the unchanged umbrella. It reported two unused
simplifier arguments, `eval_zero` and `eval_one`. Its saved log is
`/private/tmp/wimmelbilder-parent-root-gate-check.log`, SHA-256

```text
b41d300e5366b465256713d0aaf029453887b18cbc468e96ae3fe7ec5af96437
```

Removing only those arguments produced the final source. The revised
check, session `98894`, exited zero without warnings, checking the
changed target and the unchanged umbrella with 306 registered modules.
Its saved log is
`/private/tmp/wimmelbilder-parent-root-gate-final-check.log`, SHA-256

```text
7addce189450b907f06b37d23757833ff2f202706eb5649d1177c51f934984ee
```

The final log contains exactly these four clean `#print axioms`
reports, each with `[propext, Classical.choice, Quot.sound]`:

```text
SemiprimeDiscussion.parent_root_taylor_quotient
SemiprimeDiscussion.parent_root_two_value_congruence
SemiprimeDiscussion.parent_root_simple_iff
SemiprimeDiscussion.parent_root_two_choice_separation
```

The author made no registry edits. Registration and any subsequent
umbrella-only validation are separate integration steps.

Integration registered this as the 307th theorem-bearing module.
Umbrella-only session `10161` then exited zero without a target
rerun. Its log is
`/private/tmp/wimmelbilder-parent-root-gate-umbrella-check.log`.
