# Exact descent-ledger threshold: finite formalization scope

The checked source is
[DescentLedgerThreshold.lean](../formalization/Wimmelbilder/DescentLedgerThreshold.lean).
It verifies the exact rational bracket and least natural comparison
constant for the three inequalities used in the
[closed-ledger proof](closed-descent-ledger-constant.md). It does not
verify the arithmetic construction or the complete complexity theorem.

The statements work over a field $K$ with a linear order compatible
with its ring operations. Their supplied parameter satisfies

$$
                   \theta\ge0,\qquad 2\theta^3=1.
$$

In the ordinary real application, $\theta=2^{-1/3}$. The module does
not import real-power definitions or assert existence of such an element
in every ordered field.

## 1. The two checked statements

The literal predicate is

$$
 \mathrm{descentLedgerFits}(\theta,C)
 \quad\Longleftrightarrow\quad
 82244<C,\quad 32880+\theta C<C,\quad 82042+C/16<C.
$$

The first exported statement, `descent_ledger_cube_bracket`, derives

$$
 \frac{126499}{159379}<\theta<
 \frac{126500}{159380}.
$$

Its proof compares nonnegative cubes and checks the rational arithmetic
exactly. No decimal approximation or desired bracket is supplied as a
hypothesis. The strict inequalities correspond to

$$
 2(159379-32880)^3-159379^3=-18830937941<0,
$$

$$
 2(159380-32880)^3-159380^3=976328000>0.
$$

The second exported statement, `descent_ledger_integer_iff`, proves
for every natural number $C$ that

$$
 \mathrm{descentLedgerFits}(\theta,(C:K))
       \quad\Longleftrightarrow\quad 159380\le C.
$$

It derives $\theta<1$ from the bracket, so $1-\theta$ is positive.
Monotonicity then rules out every $C\le159379$ through the middle
comparison and proves all three comparisons for every $C\ge159380$.
Thus the conclusion checks the entire literal ledger predicate,
including the direct-work and second-child terms. It is not merely
a collection of evaluations at the candidate integer.

## 2. What remains ordinary

The identification of the real parameter with $2^{-1/3}$, the
coefficient and child-scale estimates, and the uniform conditional
recurrence are ordinary inputs to the
[complete proof](closed-descent-ledger-constant.md). The existing
[finite bootstrap module](bootstrap-cost-floor-formalization.md)
concerns a different supplied natural-number recurrence; neither
module proves that the retuned arithmetic source realizes its ledger.

The same-program endpoint argument, logarithmic limit superior,
finite backup and outer factor worklist, expected running time,
source success law and all asymptotic statements remain ordinary.
In particular the finite result does not prove an
$L_N[1/3,C_{\mathrm{crit}}]$ bound, validate the imported analytic
descent, establish a running-time lower bound, or show that $159380$
is optimal among algorithms or alternative ledgers.

## 3. Validation

The source received independent static review before execution.
The first cached check, session `11819`, exited zero for this new
target and the unchanged registered 296-module umbrella. It used the
repository-pinned Lean 4.35.0 and pinned package cache with the existing
dependency overlay. No package was downloaded or rebuilt, no numerical
observation was executed, and no unchanged individual target was rerun.

Both axiom reports contain exactly `propext`, `Classical.choice`
and `Quot.sound`. The log contains no warnings or failed checks.
There are no admissions, custom axioms or `native_decide` calls.

Source SHA-256:

`1ea734d0930282f54e61e2a33db28cf2af0d4e9e769caa1832f2435a2867f733`.

Durable log:
`/private/tmp/wimmelbilder-descent-ledger-threshold-check.log`.

Log SHA-256:

`177a6cbd927f4bc18797cbf5ccf650da029a1da86ad72b94a0bba96aafb7cced`.

The ordinary closed-ledger note was not changed by this formalization;
its reviewed SHA-256 remained
`142644d8bc6e817871c1412a15776b4f6584ee5c229e28e301a0488a974eef53`.
