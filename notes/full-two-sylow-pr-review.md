# Review of the full two-Sylow elliptic capture pull request

The review covers [PR #2](https://github.com/sashakolpakov/wimmelbilder/pull/2),
original head `099617311b10b6f441ab2bfff73695ecdd98e195`, by Igor Rivin.
It includes two independent readings of the complete ordinary proof,
a fresh pinned Lean check, and the supplied executable controls.
The original source and full-capture theorem are preserved. The streamed
probe cache was added during the consequence review.

## Mathematical result

The source has exactly 32 preimages over each nonempty local public
curve-and-point fiber. Its explicit involutions balance the signs of
each saved root needed by the terminal cases. The product fiber over a
distinct odd semiprime has 1,024 members, and each applicable public-root
comparison factors on exactly 512 of them.

Every accepted local curve has a subgroup isomorphic to
`Z/2Z × Z/4Z`; its prescribed point lies in `2E` and is not two-torsion.
The Hasse-surjectivity argument was checked against Waterhouse's original
Theorems 4.1 and 4.2(2), including the exceptional order-16 case over
`F_23`. This is an existence statement, not a smooth-order density theorem.

The complete doubling ladder handles unequal local annihilation depths
by a proper gcd. At equal depths, the four terminal cases acquire a
public root of `R`, `B`, `B/R`, or the discriminant, with its matching
balanced saved root. Thus, for the new source and its actual capture
events,

$$
s_N\ge\Pr(S_p\mathbin\triangle S_q)
       +\tfrac12\Pr(S_p\cap S_q)
       \ge\tfrac12\Pr(S_p\cup S_q).
$$

No independence of the two local smoothness events is used. Independent
restarts give the stated mean-cost quotient, even if trial duration and
success are correlated.

## Corrections completed during review

- Added the missing final ring-normalization step in the prescribed-point
  Lean proof. All thirteen theorem statements are unchanged.
- Removed the false claim that even curve order implies a majority of
  prescribed points have even order, and corrected the claim that the old
  algorithm discarded every mixed odd/even trial.
- Kept the changed source law explicit: neither the new gate nor Hasse
  surjectivity proves domination of the old smooth-order probability.
- Corrected the circle-inversion index and distinguished the polynomial
  order discriminant from the quadratic field discriminant.
- Matched the evidence description to eight symbolic families, complete
  local fibers at the tested primes, and selected CRT fixtures.
- Corrected the smooth-product implementation when `L > N`: primes above
  `N` have exponent zero and are omitted.
- Updated the active complete-bound reference while retaining the
  exegesis as an explicitly historical record.

## Checked artifacts

The thirteen-theorem source passed Lean 4.35.0 with all nine exact
repository dependency pins. Every axiom report is a subset of
`{propext, Classical.choice, Quot.sound}`; no warning, `sorryAx`, or
custom axiom remained. The full receipt is recorded in the
[formalization scope](full-two-sylow-annihilator-formalization.md).

The revised Python checker passed its `L > N` boundary cases, eight
symbolic families, all 8,306 local fibers at ten primes from 13 through
47, and all eight capture-branch fixtures. Its final log is
`/private/tmp/wimmelbilder-pr2-final-check.log`, SHA-256
`946cafac330704e3483c8df757288a6892f6f31f84021bb8c8a52825f6da9228`.
These finite controls do not establish an asymptotic source probability.
The Python verifier retains the expanded-product reference schedule;
the streamed refinement below is specified and proved separately.

The three cache identities have a separate pinned Lean check and
independent ordinary-proof reviews. Their scope and exact source hash
are in the [cache note](full-two-sylow-probe-cache.md).
Both modules are registered. A subsequent umbrella-only check passed
all 388 registered imports with all nine pins; its log is
`/private/tmp/wimmelbilder-pr2-388-umbrella.log`, SHA-256
`447f6a45cf8997be5be22ced5ea4ca8f7037b749c46bcdf9c82eff5668ace27b`.

## Consequences for the factoring discussion

The active elliptic target can use arbitrary-parity smooth point orders.
The [streamed cache](full-two-sylow-probe-cache.md) retains `C_m` and
`H_m`, extends both with one short scalar multiplication, and avoids
constructing the expanded annihilator. Public failed checkpoints can
reuse this state; a private comparison ends the epoch.

For the unobserved residual odd point order, the exact progress law is

$$
o_\ell(mu)=o_\ell(m)/\gcd(o_\ell(m),u).
$$

The next exponent-lowering step must acquire multipliers that give
quantitative progress in this law at a proved charged rate. The residual
order is not an explicit integer supplied to a smaller factorer. The
order-eight subgroup saves a constant number of bits, and the cache
saves repeated work; neither alone proves a smaller complete exponent.
The complete bound remains
`L_N[1/3,72935/852]`.
