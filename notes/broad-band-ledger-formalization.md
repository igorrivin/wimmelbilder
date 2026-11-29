# Broad-band ledger: finite formalization

The checked source is
[BroadBandLedger.lean](../formalization/Wimmelbilder/BroadBandLedger.lean).
It certifies the exact finite comparisons in the
[complete broad-band cost proof](broad-band-descent-ledger.md) and its
[refined density continuation](elementary-smoothness-density-retuning.md).
The source construction, analytic estimates, recursive work accounting
and endpoint expected-cost theorem remain ordinary mathematics.

Work over a field $K$ with a compatible linear order. The supplied
parameters satisfy

$$
 \theta\ge0,\qquad\lambda\ge0,\qquad
 2\theta^3=1,\qquad1471\lambda^3=1.
$$

The source defines the literal three-comparison predicate

$$
 \frac{83726}{3}<C,\qquad
 \frac{9344}{3}+\theta C<C,\qquad
 \frac{83120}{3}+\lambda C<C
$$

and the expression

$$
 C_{\rm field}=\frac{83120/3}{1-\lambda}.
$$

The first three exported theorems certify this ledger.

1. `broad_band_cube_brackets` derives
   $\theta<4/5$ and
   $8011/91131<\lambda<8014/91134$ by monotonicity of cubes.
   The nonnegativity premise for $\theta$ is retained in the
   interface but is not needed for this upper bound.
2. `broad_band_field_threshold` proves
   $30377<C_{\rm field}<30378$ and shows that it strictly
   exceeds both $83726/3$ and $(9344/3)/(1-\theta)$.
   Positivity of both denominators follows from the derived
   parameter bounds. In particular the coordinate-recursion
   threshold is already less than $30377$.
3. `broad_band_ledger_integer_iff` proves that the three literal
   strict comparisons hold for a natural number $C$ if and only
   if $30378\le C$. The forward proof excludes every
   $C\le30377$ using the actual field-child inequality and
   monotonicity of multiplication by $1-\lambda$. The reverse
   proof verifies all three inequalities at every $C\ge30378$.

A private integer certificate also checks the exact values

$$
 \begin{aligned}
 1471(3\cdot30377-83120)^3-(3\cdot30377)^3
     &=-567094459190,\\
 1471(3\cdot30378-83120)^3-(3\cdot30378)^3
     &=208105226320.
 \end{aligned}
$$

Neither a desired ledger fit nor a threshold comparison is assumed.
Identifying $\theta=2^{-1/3}$ and $\lambda=1471^{-1/3}$ as the
asymptotic child ratios, proving the source coefficients, and closing
one fixed recursive program at the limiting real threshold are not
formalized here. This is not an algorithmic lower bound or an
optimality theorem over different source parameters.

## The refined density ledger

Two further exports retain the same nonnegative parameters and cube
equations. They use the actual new predicate

$$
 \frac{34562}{3}<C,\qquad
 \frac{9344}{3}+\theta C<C,\qquad
 \frac{33956}{3}+\lambda C<C
$$

and define

$$
 C_{\rm sharp}=\frac{9344/3}{1-\theta}.
$$

4. `refined_density_coordinate_threshold` proves
   $15097<C_{\rm sharp}<15098$ and strict domination of
   $34562/3$ and $(33956/3)/(1-\lambda)$.
   Private cube comparisons derive
   $35947/45291<\theta<35950/45294$. The earlier checked
   bound for $\lambda$ gives $\lambda<1/11$, hence the field
   threshold is less than $186758/15<15097$. The necessary
   positive denominators are derived in the proof.
5. `refined_density_ledger_integer_iff` proves that the new
   three-comparison predicate holds for natural $C$ exactly
   when $15098\le C$. Its necessity uses the coordinate
   inequality; its sufficiency proves all three comparisons.

A private integer certificate verifies

$$
 \begin{aligned}
 2(3\cdot15097-9344)^3-(3\cdot15097)^3&=-3803130925,\\
 2(3\cdot15098-9344)^3-(3\cdot15098)^3&=995477816.
 \end{aligned}
$$

The original three exported statements and their proofs are unchanged.
The Dickman integral, its iteration and smooth-number comparison,
the executable proposal bound, conditional search guarantees, complete
cost repricing and same-program limiting argument remain ordinary.
No density or runtime claim is among the five finite exports.

## Original validation

After the target check below, registration as the 304th theorem-bearing
module passed umbrella-only session `4182`. The checked target was not
rerun. The log is
`/private/tmp/wimmelbilder-broad-band-ledger-umbrella-check.log`.

First cached session `17117` exited zero on the new target and the
unchanged 303-module umbrella, with three axiom reports. It emitted
one unused-section-variable warning for the private numerical
certificate, which did not require the declared ordered-field
structure. That certificate was restated directly over the integers.
All three exported statements and their proofs were unchanged.

Revised cached session `19338` exited zero on the changed target and
the unchanged 303-module umbrella. Its log has exactly these three
reports and no warnings:

```
SemiprimeDiscussion.broad_band_cube_brackets
  [propext, Classical.choice, Quot.sound]
SemiprimeDiscussion.broad_band_field_threshold
  [propext, Classical.choice, Quot.sound]
SemiprimeDiscussion.broad_band_ledger_integer_iff
  [propext, Classical.choice, Quot.sound]
```

The check used pinned Lean 4.35.0 and existing cached dependencies.
There are no admissions, custom axioms or `native_decide` calls.
No dependency was built or downloaded, no numerical observation was
run, and the registry was unchanged for these checks.

Source SHA-256 before the refined density extension:

`0ba10f40cfee77363f33b6bd859e875c49e68c0a15b72f5e838990a5823b8acf`.

Initial successful log with the warning:
`/private/tmp/wimmelbilder-broad-band-ledger-check.log`.

Initial log SHA-256:

`c165496dc9e178e198ed11113cf526d13ec4f21093a8d7e2637c33e907bb278a`.

Final successful log:
`/private/tmp/wimmelbilder-broad-band-ledger-final-check.log`.

Final log SHA-256:

`e7021a65f9b736dba4422cd84b51c024a241bff7a88c52ff4ba3ec29c80a0848`.

## Refined extension validation

First cached session `50211` for the extension exited zero on the
changed `BroadBandLedger` target and the unchanged 304-module umbrella.
It required no repair or second check. All five exports printed the
standard report `[propext, Classical.choice, Quot.sound]`:

```
SemiprimeDiscussion.broad_band_cube_brackets
SemiprimeDiscussion.broad_band_field_threshold
SemiprimeDiscussion.broad_band_ledger_integer_iff
SemiprimeDiscussion.refined_density_coordinate_threshold
SemiprimeDiscussion.refined_density_ledger_integer_iff
```

The saved log has no warnings. The extension adds no imports and
uses the same pinned compiler and cached dependencies. No dependency
build, download or numerical observation occurred. No module or
registry entry was added.

Current source SHA-256:

`305d553a370c2db04b4e97f0d877cae45a2777b38d863c5e11df36962d2d5595`.

Extension log:
`/private/tmp/wimmelbilder-refined-density-ledger-check.log`.

Extension log SHA-256:

`bc8b6bcbecc501beb9fa94d1a1e9a6d56637f54d0c3c5f4c9a5c81fc397669f0`.
