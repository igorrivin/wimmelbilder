# Torsion translation and the exact character count

[OddOrderCharacterCount.lean](../formalization/Wimmelbilder/OddOrderCharacterCount.lean)
checks two finite steps in the
[odd-order frequency proof](odd-order-curve-frequency.md).

The export `odd_order_torsion_translation` takes the actual
curve equation $y^2=x^3+Ax^2+Bx$ and an acquired inverse $xz=1$.
It derives

$$
                         (yz)^2-A-x=Bz
$$

over any commutative ring. This is the abscissa of the chord
through $(0,0)$ and $(x,y)$; the formula $B/x$ is a conclusion.

The export `odd_order_character_count` is an exact count
over a supplied finite set $S$. Let $b_i,d_i$ take values in
$\{-1,0,1\}$, and require that a zero value in one coordinate
is paired with zero or one in the other. Then it proves

$$
 4\,\#\{i\in S:b_i=d_i=-1\}
 +\#\{i\in S:b_i=d_i=0\}
   =|S|-\sum_{i\in S}b_i-\sum_{i\in S}d_i+\sum_{i\in S}b_id_i.
$$

The proof checks the permitted sign pairs and sums their literal
indicator identity. It includes the common-zero correction, so
the same finite statement supports the separable and repeated-root
cases of the ordinary proof. It does not assume the desired count
or a character-sum estimate.

The actual polynomial zero conditions, finite-field characters and
their sums, the elliptic group interpretation, the Hasse bound,
sampling and private-root laws, the $1/64$ probability and existence
of a short odd annihilator remain ordinary arguments. Acquisition
of that annihilator is not asserted by either export.

## Validation

Pinned cached check **6024** exited **0**, checking the new target
and the unchanged 317-module umbrella. The two clean reports are
respectively `[propext]` and
`[propext, Classical.choice, Quot.sound]`. The saved log is
`/private/tmp/wimmelbilder-odd-order-character-count-check.log`.

The check used Lean 4.35.0, the existing pinned dependencies and
the derivative overlay. No dependency build, download or numerical
observation was performed. The source imports only the already
checked `OddAnnihilatorCertificate` and `BroadSquareCofactor`.

After registration as module 318, umbrella-only check **15459**
exited **0**, importing the checked artifacts without rechecking
the target. Its log is
`/private/tmp/wimmelbilder-odd-order-character-umbrella-check.log`.
