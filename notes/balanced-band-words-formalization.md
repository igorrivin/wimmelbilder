# Balanced band words: finite formalization

The checked source is
[BalancedBandWords.lean](../formalization/Wimmelbilder/BalancedBandWords.lean).
It proves the central word-count inequality used in the
[broad-band private-shape count](broad-band-private-shapes.md).
The prime populations, product representations, shape probability and
algorithmic costs in that application remain ordinary mathematics.

For arbitrary natural numbers $k,W$, a word is an actual function
$v:\mathrm{Fin}(k)\to\mathrm{Fin}(W+1)$. Write

$$
 \sigma(v)=\sum_i v_i,\qquad \rho(v)_i=W-v_i.
$$

Natural subtraction is used in the reflection; every coordinate
satisfies $v_i\le W$. The source defines the literal finite sets

$$
 E_{k,W}=\{(u,v):\sigma(u)=\sigma(v)\},\qquad
 B_{k,W}=\{(u,v):\sigma(u)+\sigma(v)=kW\}.
$$

There are four exported theorems.

1. `band_word_reflect_involutive` derives $\rho(\rho(v))=v$
   from the coordinate bounds.
2. `band_word_reflect_weight` derives
   $\sigma(v)+\sigma(\rho(v))=kW$ by summing the actual
   coordinate identities.
3. `balanced_band_pairs_card` proves $|B_{k,W}|=|E_{k,W}|$.
   Its explicit equivalence sends $(u,v)$ to $(u,\rho(v))$ in
   both directions; neither the bijection nor its cardinality
   is assumed.
4. `balanced_band_word_count` proves

   $$
    (W+1)^{2k}\le(kW+1)|B_{k,W}|.
   $$

   The proof first derives $\sigma(v)\le kW$ and maps each word
   into $\mathrm{Fin}(kW+1)$. The actual fiber cardinalities sum
   to the word count, and the sum of their squares equals the
   equal-weight pair count. Finite Cauchy--Schwarz and the
   reflection equivalence give the displayed inequality.

All statements include $k=0$ and $W=0$. No central-coefficient
bound, symmetry-of-counts premise, unimodality, local limit theorem,
or supplied fiber law is used. Translating bands $[A,B]$ to
$[0,W]$, acquiring good primes, removing repeated primes or shared
factors, dividing ordered words by factorial multiplicities, and
the resulting source and expected-cost claims are outside this core.

## Validation

First cached session `78166` exited zero on the new target and the
unchanged 302-module umbrella, using pinned Lean 4.35.0 and existing
dependency artifacts. No source repair or second check was needed.
The log contains exactly four reports:

```
SemiprimeDiscussion.band_word_reflect_involutive
  [propext, Quot.sound]
SemiprimeDiscussion.band_word_reflect_weight
  [propext, Classical.choice, Quot.sound]
SemiprimeDiscussion.balanced_band_pairs_card
  [propext, Classical.choice, Quot.sound]
SemiprimeDiscussion.balanced_band_word_count
  [propext, Classical.choice, Quot.sound]
```

There are no warnings, admissions, custom axioms or `native_decide`
calls. No dependency was built or downloaded and no numerical
observation was run. The registry was unchanged for this check.

The module was then registered as the 303rd theorem-bearing module.
Umbrella-only session `81222` exited zero; the already checked target
was not rerun. Its log is
`/private/tmp/wimmelbilder-balanced-band-umbrella-check.log`.

Source SHA-256:

`f517c1c9ee186dad6b95eedb78e36b4a9a6fd9338c70ee6c8f7296722c4324a0`.

Successful log:
`/private/tmp/wimmelbilder-balanced-band-words-check.log`.

Log SHA-256:

`b7182a32d8e60b389f6e9b7f4a6c71bcf4a9a27fc623b17f49cf27ad4c8c62cb`.
