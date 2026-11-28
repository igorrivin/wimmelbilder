# Complete-period character join: checked scope

[`CompletePeriodCharacterJoin.lean`](../formalization/Wimmelbilder/CompletePeriodCharacterJoin.lean)
checks the finite summation used by the complete-period bounded joins in
[`native-arithmetic-gate-compiler.md`](native-arithmetic-gate-compiler.md).
It imports the already checked
[`BilinearCharacterSum`](bilinear-character-sum-formalization.md) core.
The source ring may be composite; character values lie in an integral
domain, and faithfulness is explicitly $\chi(x)=1\iff x=0$.

The input period is an actual labelled finite type

$$
 \mathrm{CompletePeriodIndex}(q,R)
   =(\mathrm{Fin}(q)\times R)\mathbin{\sqcup}\{\ast\}.
$$

Its residue projection sends $(j,r)$ to $r$ and $\ast$ to zero.
Consequently every residue occurs $q$ times and zero occurs once more.
These are distinct summation labels, not a set that forgets repeated
residues. The representation also covers $q=0$.

The five checked statements are:

1. `complete_period_sum`: for every actual function $f:R\to K$, its
   sum on these labels is $q\sum_{r\in R}f(r)+f(0)$.
2. `complete_period_character_sum`: applying the derived character
   orthogonality gives

   $$
   \sum_j\chi(t\,\mathrm{residue}(j))=1+q|R|[t=0].
   $$

3. `weighted_complete_period_join`: for any finite input-label type
   $I$, values $p_i\in R$, and weights $w_i\in K$, the actual affine
   bilinear sum equals

   $$
   \begin{aligned}
   &\sum_{i,j}w_i\chi\bigl(a p_i\,\mathrm{residue}(j)
                       +b p_i+c\,\mathrm{residue}(j)+d\bigr)\\
   &\quad=\chi(d)\left(
        \sum_i w_i\chi(bp_i)
        +q|R|\sum_{i:\,a p_i=-c}w_i\chi(bp_i)\right).
   \end{aligned}
   $$

   No independence between input coordinates or distinctness of their
   values is required. The proof retains the actual affine fiber and
   all its original labelled weights, including signs.
4. `complete_period_affine_join`: the unweighted input family is the
   specialization $w_i=1$.
5. `zmod_complete_period_affine_join`: for every positive modulus $M$,
   the last formula has $qM$ as its period coefficient. Primality and
   division by $M$ are not premises.

The ordinary interval application identifies $[0,qM+1)$, reduced
modulo $M$, with these labels by quotient and remainder for its first
$qM$ integers and the final integer $qM$. That concrete interval
bijection is not proved in this module. Neither are the joint CRT
frequency reduction, physical input-prefix encoding, gcd and affine
congruence solution acquisition, geometric evaluation of the remaining
input sums, the $T\pm1$ applications, or their bit complexity and
statistical consequences. The module proves the period summation, not
a cost bound obtained by enumerating the displayed finite labels.

Validation: final cached target plus the existing registered umbrella,
session `72788`, exited zero. All five axiom reports contain only
`propext`, `Classical.choice`, and `Quot.sound`; there were no warnings.
The check used pinned Lean 4.35.0 and existing package and
derivative-overlay artifacts, with `check_cached.MODULES` set only to
`('CompletePeriodCharacterJoin',)`. No numerical observation or fresh
dependency build was executed. This is not a fresh rebuild of the
whole proof library or external source engine.

After registration, umbrella-only session `43083` exited zero with all
220 modules listed in both the registry and umbrella imports. It reused
the existing module artifacts. The checked source has SHA-256
`a48d087e43ff99cd7d49b0baf0c10ce6e6a0e7da7a971ca4e649bac46263666d`.
