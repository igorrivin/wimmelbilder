# Retuned shape ledger: finite formalization scope

The checked source is
[RetunedShapeLedger.lean](../formalization/Wimmelbilder/RetunedShapeLedger.lean).
It certifies the exact least natural comparison constant for the
three inequalities in the
[12004 retuning proof](minimal-shape-parameter-retuning.md).
It does not formalize the source estimates or complete expected cost.

The statements work over a field $K$ with a linear order compatible
with its ring operations, with supplied parameters satisfying

$$
 \theta\ge0,\qquad 2\theta^3=1,\qquad
 \lambda\ge0,\qquad 3922\lambda^3=1.
$$

The ordinary real application uses $\theta=2^{-1/3}$ and
$\lambda=3922^{-1/3}$. Their real-power identification and existence
are not claims of this module.

## 1. Actual checked inequalities

The literal predicate is

$$
 \mathrm{retunedShapeLedgerFits}(\theta,\lambda,C)
 \quad\Longleftrightarrow\quad
 73484<C,\quad 24120+\theta C<C,\quad 73282+\lambda C<C.
$$

The first exported statement, `retuned_shape_cube_brackets`,
derives both

$$
 \frac{92797}{116917}<\theta<\frac{92798}{116918},
 \qquad \lambda<\frac1{15}.
$$

The two bounds for $\theta$ follow by comparing nonnegative cubes
with the exact adjacent rational values. They correspond to

$$
 2(116917-24120)^3-116917^3=-4360576067<0,
$$

$$
 2(116918-24120)^3-116918^3=6298574552>0.
$$

The bound for $\lambda$ follows from its actual cube equation and
$15^3=3375<3922$. It is derived, not substituted as a hypothesis.
The nonnegative $\lambda$ premise is retained in the common
interface, although this particular upper-bound proof needs only
the cube equation.

The second exported statement, `retuned_shape_ledger_integer_iff`,
proves, for every natural number $C$,

$$
 \mathrm{retunedShapeLedgerFits}(\theta,\lambda,(C:K))
                       \quad\Longleftrightarrow\quad116918\le C.
$$

The bracket gives $\theta<1$, so multiplying by $1-\theta$
preserves order. The middle comparison excludes every
$C\le116917$ and holds for every $C\ge116918$. The direct comparison
then holds, and the acquired $\lambda<1/15$ bound proves the
actual third comparison for every such $C$. The theorem therefore
checks the full three-term predicate and least natural threshold,
rather than only displaying arithmetic at one selected constant.

## 2. Ordinary scope

The coefficient bounds $(73484,24120,73282)$, the actual smaller
recursive inputs, the changed private-shape parameter and all
conductor, density and source estimates remain ordinary mathematical
inputs. No claim about their acquisition is a consequence of
the finite theorem.

The module does not prove the same-program endpoint argument,
the complete recurrence, an asymptotic or expected-bit-work bound,
or a minimal permissible arithmetic parameter. It does not prove
that 116918 is optimal among algorithms, sources, or alternative
ledgers. The distinction from the earlier exact
[16384-ledger module](descent-ledger-threshold-formalization.md)
is the actual changed coefficients and the second child-scale
equation; neither finite module formalizes the analytic descent.

## 3. Validation

The source received independent static mathematical review before
execution. The first cached session `55351` exited zero for
the target and unchanged registered 298-module umbrella. It
reported one unused-premise-name warning. Renaming that binder
from `hlambda` to `_hlambda` preserved every mathematical
statement and produced the final warning-free check.

Final cached session `78155` exited zero for the changed
target and the unchanged 298-module umbrella. Both axiom reports
contain exactly `propext`, `Classical.choice` and
`Quot.sound`. There are no warnings, admissions, custom
axioms or `native_decide` calls in the final result.

The check used pinned Lean 4.35.0, the pinned existing package
cache and the existing dependency overlay. No dependency was
downloaded or rebuilt, and no numerical observation was run.

Source SHA-256:

`7c489ac8b2b63ce7bae46d6407235cdaf147a68d77b1734b2cb62eb55cc98654`.

Saved final log:
`/private/tmp/wimmelbilder-retuned-shape-ledger-final-check.log`.

Final log SHA-256:

`bb61af749a8b6cd1cfcf1bf440e13701700e679d62082b2d9c156b6e93e6ecc7`.

The initial successful check with its warning is retained at
`/private/tmp/wimmelbilder-retuned-shape-ledger-check.log`.
No registry or ordinary arithmetic-proof file was changed by
this finite formalization.
