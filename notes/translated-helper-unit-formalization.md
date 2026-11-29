# Checked scope of translated helper units

[`TranslatedHelperUnit.lean`](../formalization/Wimmelbilder/TranslatedHelperUnit.lean)
checks an actual polynomial quotient and explicit unit inverse used
by the [translated-helper operation](translated-completion-helper.md).
The source works over arbitrary commutative rings, including rings
with zero divisors. It does not assume a number field or an
irreducible polynomial.

## The five checked claims

1. `translated_polynomial_quotient` proves, for every actual
   polynomial $F$ and scalar $t$, the existence of $Q$ with

   $$
               F(X)-F(-t)=(X+t)Q(X).
   $$

   The proof constructs divisibility witnesses by polynomial
   induction. Its monomial step proves the difference-of-powers
   identity recursively. A quotient or linear-factor divisibility
   conclusion is not supplied as a premise. The displayed constants
   are represented by the actual polynomial constant map.

2. `translated_completion_eval` uses the literal polynomial

   $$
                    F_t(X)=X(X+t)H(X)+P(X)
   $$

   and proves $F_t(-t)=P(-t)$ by evaluation.

3. `translated_polynomial_unit_inverse` takes an arbitrary actual
   polynomial $F$ and scalar equations $F(-j)=\epsilon$ and
   $\epsilon^2=1$. It acquires a polynomial $Q$ satisfying
   $F-\epsilon=(X+j)Q$, and proves at every actual ring root
   $\alpha$ of $F$ that

   $$
                 (\alpha+j)\bigl(-\epsilon Q(\alpha)\bigr)=1.
   $$

   It also constructs the corresponding unit and derives
   `IsUnit (α+j)`. The coefficient value, its square identity and
   the root equation are the premises; quotient existence, the
   inverse, and unit membership are conclusions.

4. `translated_helper_specialization` uses an actual ring
   homomorphism $\phi$ with $\phi(\alpha)=1$. It proves
   $\phi(\alpha+t)=1$ when $\phi(t)=0$, and
   $\phi((\alpha+t)^2)=1$ when $\phi(t)=-2$.
   Neither a characteristic restriction nor a field inverse is
   required. These are literal ring identities, not claims that a
   specialization map has been acquired.

5. `translated_pair_kernel_image` takes the actual inverse equation
   $(\alpha+j+N)v=1$ and a ring homomorphism with $\phi(N)=0$.
   It derives $\phi((\alpha+j)v)=1$. The inverse can be supplied
   by claim 3 at the second shift. No image-one conclusion, modular
   field property, or value of $\phi(\alpha)$ is required for this
   identity.

## Ordinary scope

The quotient and inverse claims apply at both chosen translates in
the ordinary construction, and claim 5 verifies the actual normalized
helper image. They do not formalize the elimination polynomials or
the complete acquisition of their integer parameters. Independence
of the resulting helper is not claimed.

All number-field interpretation remains ordinary: integrality,
absolute norms, the necessary-and-sufficient global-unit criterion
in an irreducible field, and the distinction from one component of
a reducible polynomial. So do polynomial factorization and root
acquisition, scalar-height and bit-cost bounds, exact relation-rank
tests, signatures, and the construction of a modular specialization.
No conditional private-root law, source-admission probability or
factoring exponent is asserted by this finite core.

## Validation record

Final source SHA-256:
`da2484175804a7c8b3100eb70af958b7d525a37ec4a471b6e56cf72603c6ffb8`.

Initial cached session **10275** failed because the linear
divisibility witness needed to be explicitly unpacked into the
existential quotient and the literal polynomial definition needed
the `noncomputable` annotation used by the cached polynomial
representation. Its log is
`/private/tmp/wimmelbilder-translated-helper-unit-check.log`, SHA-256
`af12042464c898518e271caea57674b1d06470d70ef2ac0964dfc7e3f0a4be90`.
Neither repair changed a mathematical statement.

The initial four-claim version passed cached session **79326**, target
plus the unchanged registered **278-module umbrella**. Its source
was `eaf24ac336062fe587c0af37bc71918447ce758d9a7e105d89335b423c286cc9`.
That successful log is
`/private/tmp/wimmelbilder-translated-helper-unit-final-check.log`,
SHA-256
`8a579f18864acbd2432909459896dd2821b89e1b5a04922c12ccfb09080ca8d2`.

The selected paired-helper construction then required a genuine
statement change: generalize the inverse theorem to arbitrary $F,j$
and add the fifth shifted-image identity. Final cached session
**41590** exited zero after checking this changed target and the same
unchanged registered **278-module umbrella**. It used the pinned Lean
4.35.0 executable, existing package artifacts, the derivative overlay,
and a local `MODULES` override containing only `TranslatedHelperUnit`.
Its log is `/private/tmp/wimmelbilder-translated-helper-unit-paired-check.log`,
SHA-256
`b73a88ef13922b596a35d5d05c521d0fb730f6e53a6e75c67b135e13e29ec17d`.

The first three exported claims report exactly `propext`,
`Classical.choice`, and `Quot.sound`; the specialization claim
reports `propext` and `Quot.sound`; the paired-image claim reports
`propext` only. The successful log has no
warnings or admissions. No new local instances, registry edits,
dependency fetches, fresh dependency builds, numerical observations
or experiments were used. The unchanged target was not rerun after
its successful check.

After registration, umbrella-only session **85370** exited zero with
the ordered registry at **279** modules. Its log is
`/private/tmp/wimmelbilder-translated-helper-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The unchanged target was not rerun.
