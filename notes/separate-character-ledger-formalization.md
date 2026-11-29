# Separate character estimates: finite ledger formalization

The checked source is
[SeparateCharacterLedger.lean](../formalization/Wimmelbilder/SeparateCharacterLedger.lean).
It proves the rational cutoff threshold and all three comparisons
for the supplied ledger $(33914,9120,33712)$ with child equations
$2\theta^3=1$ and $1471\lambda^3=1$. The
[analytic character estimates and derivation of the ledger](rational-character-range-retuning.md)
are separate ordinary proofs.

The statements hold over any field $K$ with a linear order compatible
with its ring operations. For a natural $\kappa\ge7$, the first
exported theorem, `separate_character_cutoff_iff`, proves

$$
 \frac{12}{(\kappa:K)-7/2}<\frac1{375}
       \quad\Longleftrightarrow\quad4504\le\kappa.
$$

The denominator is proved positive. Clearing it gives a strict
inequality between rational affine functions of $\kappa$; the natural
number condition selects the threshold 4504. This proves the exact
threshold for this supplied cutoff, not the least possible parameter
for the analytic method.

Assume next $\theta\ge0$, $2\theta^3=1$ and $1471\lambda^3=1$.
The theorem `separate_character_cube_brackets` gives

$$
 \frac{35087}{44207}<\theta<\frac{35088}{44208},
 \qquad \lambda<\frac1{11}.
$$

Both brackets are derived by monotonicity of nonnegative cubes and
exact arithmetic. In particular,

$$
 2(44207-9120)^3-44207^3=-880130737<0,
$$

$$
 2(44208-9120)^3-44208^3=643756032>0.
$$

The second child bound uses $11^3<1471$. It does not require a
separate nonnegativity premise for $\lambda$.

Finally `separate_character_ledger_integer_iff` proves, for every
natural $C$,

$$
 \left(
 33914<(C:K)\ \land\
 9120+\theta C<C\ \land\
 33712+\lambda C<C
 \right)
 \quad\Longleftrightarrow\quad44208\le C.
$$

The middle comparison excludes $C\le44207$. For $C\ge44208$,
monotonicity of $(1-\theta)C$ proves that comparison, and the other
two follow with strict slack. No desired ledger fit is a hypothesis.

The real application identifies $\theta=2^{-1/3}$ and
$\lambda=1471^{-1/3}$. Existence, real-power identification,
the character sums, the source and recursive call counts,
the endpoint induction, and the expected-bit-work bound are outside
this module. It certifies no general optimality or factoring lower
bound.

The source passed independent static mathematical review. Cached
session `89750` exited zero on the new target and unchanged
300-module umbrella. All three axiom reports contain only
`propext`, `Classical.choice` and `Quot.sound`. There were no
warnings, admissions, custom axioms or `native_decide` calls.
The check used pinned Lean 4.35.0 and existing pinned dependencies;
no dependency build, download or numerical observation was run.

After registration, cached session `7058` checked only the
updated 301-module umbrella and exited zero. The unchanged target
was not recompiled.

Source SHA-256:

`4b375cefdc9de6511400c382e3706abd64d0f35909ffb1619e73c7e5580e85fe`.

Saved log:
`/private/tmp/wimmelbilder-separate-character-ledger-check.log`.

Log SHA-256:

`3994d5d53a5e1635d80c862bcd5539b6d97defefbd8054fcff7e9c5180ada501`.
