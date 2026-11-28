# Finite bilinear character sums: checked scope

[`BilinearCharacterSum.lean`](../formalization/Wimmelbilder/BilinearCharacterSum.lean)
checks the finite algebra behind the two-variable entry in
[`native-arithmetic-gate-compiler.md`](native-arithmetic-gate-compiler.md).
The source ring is any finite commutative ring, so the specialization to
$\mathbb Z/M\mathbb Z$ does not assume that $M$ is prime. The character
takes values in a commutative integral domain. Its explicit faithfulness
hypothesis is $\chi(x)=1\iff x=0$; no character-sum formula is assumed.

The eight checked statements are:

1. `finite_character_sum`: an actual additive-character sum is the
   source cardinality when the character is trivial, and zero otherwise.
   The proof translates the finite sum by an element where the character
   is not one and uses cancellation in the target domain.
2. `faithful_character_scalar_sum`: summing $\chi(cx)$ over the entire
   source ring gives its cardinality for $c=0$ and zero otherwise.
3. `bilinear_character_fiber`: the actual double sum satisfies

   $$
   \sum_{x,y\in R}\chi(cxy+ax+by)
   =|R|\sum_{y:\,cy=-a}\chi(by).
   $$

   This includes empty congruence fibers. It keeps the affine equation
   rather than replacing it by an unproved primality or invertibility
   premise.
4. `character_kernel_sum`: on the actual subgroup
   $K_c=\{z:cz=0\}$, the sum of $\chi(bz)$ is $|K_c|$ if that restricted
   character is trivial, and zero otherwise.
5. `character_fiber_translate`: for an actual solution $cy_0=-a$, the
   explicit bijection $z\mapsto y_0+z$ from $K_c$ to the affine fiber
   derives its sum as $\chi(by_0)\sum_{z\in K_c}\chi(bz)$.
6. `bilinear_character_coset`: combining these results gives either
   $|R||K_c|\chi(by_0)$ or zero, according to the actual restricted
   character. The supplied datum is one solution, not the sum or its
   claimed evaluation.
7. `bilinear_character_zero_coefficient`: for $c=0$ the value is
   $|R|^2$ exactly when $a=b=0$, and zero otherwise. No division or
   inverse modulo one occurs.
8. `zmod_bilinear_character_fiber`: the displayed affine-fiber identity
   is specialized to every positive modulus, with $|\mathbb Z/M\mathbb Z|=M$.

For the ordinary application, use
$\chi(t)=\exp(2\pi i t/M)$. Mathlib's
[`ZMod.stdAddChar` and `ZMod.injective_stdAddChar`](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Analysis/SpecialFunctions/Complex/CircleAddChar.lean)
give this concrete character and its injectivity; together with
$\chi(0)=1$, injectivity gives exactly the hypothesis above. This
analytic instantiation is stated here as an ordinary application: the
new source imports the cached basic `AddChar` API and does not build or
import the uncached analytic character construction.

The arithmetic identification $|K_c|=\gcd(c,M)$, the two divisibility
tests, and the extended-gcd construction of $y_0$ remain ordinary in the
gate-compiler note. So do the Fourier changes of coordinates of the
actual `MID` gate, products over coordinates, exact amplitude/phase
encoding, the `IB` contraction, bounded-digit and carry entries,
precision, storage, bit cost, and any global sampler or second-moment
claim. The checked finite identities do not assert that enumerating
their displayed sums is the acquisition algorithm.

Validation: final cached target plus the existing registered umbrella,
session `68041`, exited zero. All eight axiom reports contain only
`propext`, `Classical.choice`, and `Quot.sound`; there were no warnings.
The check used the pinned Lean 4.35.0 executable and existing package and
derivative-overlay artifacts, with `check_cached.MODULES` set only to
`('BilinearCharacterSum',)`. No numerical observation or fresh dependency
build was executed. This check does not claim a fresh rebuild of the
whole proof library or the external source engine.

After registration, umbrella-only session `10266` also exited zero,
with all 219 modules listed in both the registry and umbrella imports.
It reused their existing artifacts rather than rebuilding all modules.
The checked `BilinearCharacterSum.lean` source has SHA-256
`b71d21b6cbe9c241a71a6bba5f592c37345b2f4186733409eeb4ca70c3402ac9`.
