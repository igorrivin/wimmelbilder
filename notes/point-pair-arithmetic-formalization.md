# Scope of the point-pair arithmetic formalization

The checked module
[PointPairArithmetic.lean](../formalization/Wimmelbilder/PointPairArithmetic.lean)
proves four finite statements supporting the
[compatible point-pair source](square-target-point-pair-source.md).
It derives the actual rectangle separation and determinant conditions,
and bounds the literal finite set of bad determinant points by an
explicit injection. It assumes no residue-density or sampling result.

## 1. Literal arithmetic statements

1. `point_pair_rectangle_separation` works over an ordered field.
   With $V>0$, $0<Q\le M$, it assumes the actual identities
   $t_i=rb_i-Qa_i$ and these needed rectangle endpoints:

   $$
   5V/8<b_1,\qquad 5V/8<b_2\le21V/32,\qquad
   t_1\le5MV/64,\qquad 7MV/64<t_2.
   $$

   It derives, for $D=a_1b_2-a_2b_1$,

   $$
   24D>b_1b_2,\qquad a_1/b_1-a_2/b_2>1/24.
   $$

   In particular the denominators and determinant are positive.
   The source supplies additional rectangle endpoints that this
   inequality does not need. The proof derives $8t_1<Mb_1$ and
   $Mb_2<6t_2$, and combines them with the literal determinant
   identity; it does not assume the slope separation.

2. `point_pair_determinant_parity` is over the integers. From even
   $a_1$, odd $a_2,b_1,b_2$, and the two congruence certificates
   $\ell\mid a_i-sb_i$, it derives that $D$ is odd and
   $\ell\mid D$. The divisibility witness is constructed from
   those of the supplied common-root congruences.

3. `point_pair_determinant_lift` is also integral. Given the actual
   inverse certificate $b_1b_i+mv=1$, it proves

   $$
   m\mid a_1b_2-a_2b_1
   \quad\Longleftrightarrow\quad
   m\mid a_2-a_1b_i b_2.
   $$

   Both directions use explicit integer combinations. The modulus
   need not be prime. The ordinary source specializes $m=\ell^2$
   and acquires the inverse by the extended Euclidean algorithm.

4. `point_pair_bad_box_card` defines the actual finite set

   $$
   \mathcal B=
   \{(a,b)\in\{0,\ldots,V-1\}^2:
                       m\mid a_1b-ab_1\}.
   $$

   Here $m,V$ are natural numbers, while the fixed coordinates and
   inverse certificate are integers. From
   $b_1b_i+mv=1$, it derives

   $$
                       |\mathcal B|\le V(\lfloor V/m\rfloor+1).
   $$

   The proof maps each actual point to $(b,\lfloor a/m\rfloor)$.
   Equal denominator coordinates and the derived residue condition
   force equal remainders; equal quotient coordinates then recover
   $a$ by the integer division identity. Thus the required injection
   and cardinality bound are conclusions, not input hypotheses.
   The Lean expression uses natural division, including its convention
   at $m=0$. That case remains valid under the literal inverse
   certificate, which then forces $b_1=\pm1$. The empty case $V=0$
   is covered without a separate premise.

## 2. Application and boundaries

The actual source points have positive integer coordinates less than
$V$. Its bad determinant set is contained in the finite box above
with $m=\ell^2$. The resulting bound is at most
$V^2/\ell^2+V$, after the ordinary conversion from integer division.
No smoothness condition is needed for this upper bound: imposing the
actual numerator and denominator predicates can only reduce the set.

The module does not prove the eligible-set lower bound, the
large-sieve estimate, parity-restricted smooth-number counts, the
common good-environment event, or any asymptotic comparison. Dividing
the finite upper bound by the separately proved eligible-set lower
bound is an ordinary probability argument. Exact polygon sampling,
whole-pair restarts, proposal caps, rational predicate acquisition,
conditional private-root fibers, expected work, planted coefficient
laws and all subsequent ideal or relation claims remain ordinary.
There is no new complete factoring bound in this finite module.

## 3. Saved validation

The final source SHA-256 is

```text
83ddb254c4ba08d8fa1db0572a78bd22942e9653efa3e708ee5ba1a50e7c7204
```

Validation used pinned Lean 4.35.0, the existing pinned packages and
the existing derivative overlay. All imported dependencies were
already compiled; no dependency build or numerical observation ran.

The first targeted check, session `9788`, failed because the proof
used unqualified `dvd_sub` instead of `Int.dvd_sub`. It also reported
the name of a positivity premise used implicitly by `linarith`.
The saved failure log is
`/private/tmp/wimmelbilder-point-pair-arithmetic-check.log`, SHA-256

```text
a781a861b8d669d653dbb5953f5f27f17c546cda5542a763376e5a7963babb06
```

After the namespace correction and premise-name change, session
`40558` exited zero with all four proofs and the unchanged umbrella,
but reported a redundant tactic-sequencing warning. Its log is
`/private/tmp/wimmelbilder-point-pair-arithmetic-revised-check.log`,
SHA-256

```text
11a34d01ba2b91ce133a7cc505a634c428c5c59088fa965287977dffbbf8c694
```

Changing only that tactic separator produced the final source.
Session `61708` then exited zero without warnings, checking the
changed target and the unchanged 307-module umbrella. Its log is
`/private/tmp/wimmelbilder-point-pair-arithmetic-final-check.log`,
SHA-256

```text
e058ae730d8cc073aa40256b432b05d26dd7879f0d215f3ba7d761c421208529
```

The statements were unchanged throughout these elaboration repairs.
The final log has exactly these four `#print axioms` reports:

```text
SemiprimeDiscussion.point_pair_rectangle_separation
  [propext, Classical.choice, Quot.sound]
SemiprimeDiscussion.point_pair_determinant_parity
  [propext, Quot.sound]
SemiprimeDiscussion.point_pair_determinant_lift
  [propext, Quot.sound]
SemiprimeDiscussion.point_pair_bad_box_card
  [propext, Classical.choice, Quot.sound]
```

The author made no registry edits. Registration and any later
umbrella-only validation are separate integration steps.

Integration registered this as the 308th theorem-bearing module.
Umbrella-only session `28613` then exited zero, without rerunning
the target. Its log is
`/private/tmp/wimmelbilder-point-pair-arithmetic-umbrella-check.log`.
