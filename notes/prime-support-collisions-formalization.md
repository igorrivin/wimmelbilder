# Checked scope of prime-support collision counts

[`PrimeSupportCollisions.lean`](../formalization/Wimmelbilder/PrimeSupportCollisions.lean)
checks the finite residue algebra and collision counts used in the
[prime-support budget](interleaved-prime-support-budget.md). It derives
the actual local forbidden-residue count; no probability estimate or
expected repair bound is supplied as a formal conclusion.

## The five checked claims

1. `support_affine_zero_iff` works in any commutative ring. From the
   literal identity $ab=1$ it proves

   $$
                         ah+1=0\quad\Longleftrightarrow\quad h=-b.
   $$

   Multiplying the edge by $b$ gives $h+b=0$. No integral-domain,
   field, or absence-of-zero-divisors assumption is used.

2. `support_zero_multiplier_edges` proves that if the scalar $a$
   is zero in the ring, every actual edge $ah_i+1$ equals one.
   For a residue ring modulo a prime this supplies the local
   exclusion once that prime divides the accumulated multiplier.
   The integer divisibility interpretation itself remains ordinary.

3. `support_collision_image` concerns an arbitrary finite set $S$
   of linearly ordered index labels and actual slopes $h_i$ in a
   commutative ring. The file defines the collision pairs literally as

   $$
   \{(i,j)\in S\times S:i<j,\ h_i=h_j,\ h_i\text{ is a unit}\}.
   $$

   The order retains one orientation of each unordered pair. It also
   defines repeated unit slope values by actual witnesses $i<j$.
   The theorem proves that the image of the collision-pair set under
   $(i,j)\mapsto h_i$ is exactly that repeated-value set.

4. `support_repeated_card_le_pairs` derives that the number of
   repeated unit values is at most the number of actual collision
   pairs. It uses the image equality, rather than taking a collision
   budget as a premise. Distinct labels may have equal slope values;
   empty sets and singleton sets are allowed.

5. `support_bad_units_exact_count` adds finiteness of the residue
   ring. The bad unit multipliers are defined by actual witnesses
   $i<j$ for which both affine edges vanish. The theorem proves both

   $$
   \{-a^{-1}:a\text{ is a bad unit multiplier}\}
      =\{\text{repeated unit slope values}\}
   $$

   and equality of the two cardinalities. Forward membership follows
   from claim 1. For a repeated unit value $v$, the proof constructs
   the multiplier $-v^{-1}$. Negative inversion is injective, giving
   the exact count without assuming an inverse map or a fiber count.

The first two statements do not require finite rings. The last three
use actual finite index sets; only the last needs the whole residue
ring to be finite. Explicit decidable equality is used for finite-set
images. There are no new local instances. The trivial ring is also
included: none of the five assertions relies on $0\ne1$.

## Ordinary scope

At $R=\mathbb Z/q\mathbb Z$, where $q=\ell^v$, the repeated
unit-value cardinality is the actual $\nu_q$ in the budget note.
Identifying ring units with integer residues coprime to $\ell$ is
ordinary here. So are the fact that a nonunit multiplier cannot make
an edge zero, integer prime-power divisibility, and the use of the
zero-scalar claim modulo $\ell$.

The file does not formalize the structured $Q$-scaled ruler, its
normalized difference product, prime-power enumeration, or interval
sampling. In particular the conditional probability estimate,
adaptive first-support union bound, weighted prime-power tail,
expected logarithmic accumulator bound and Markov span certificate
remain ordinary proofs. No factorization algorithm, private-root
sampling law, source-admission rate, or factoring complexity bound is
attributed to this module.

## Validation record

Final source SHA-256:
`96873ab8d8d5821d5c2295f15307608e87a1d1d457a7c6cb31e9add4e298d944`.

Initial cached session **14959** failed during elaboration of finite
set expressions: the image statement needed explicit decidable
equality, and a private membership lemma was needed to keep the
decidability instances uniform when the finite-ring hypothesis was
introduced. No mathematical statement was weakened. Its diagnostic
log is `/private/tmp/wimmelbilder-prime-support-collisions-check.log`,
SHA-256
`84e5f92f0cc344edff3958494d296b5b181551b131c3542e69ab6c5b693ce1b0`.

Final cached session **17566** exited zero after checking the changed
target and the unchanged registered **277-module umbrella**. The
command used the pinned Lean 4.35.0 executable, existing package
artifacts, the existing derivative overlay, and a local `MODULES`
override containing only `PrimeSupportCollisions`. No registry was
edited. The successful log is
`/private/tmp/wimmelbilder-prime-support-collisions-final-check.log`,
SHA-256
`de23ee8b3f82c8c7d58d612af4aec0f2976996c84ed4cfaf6201a4f62419db8e`.

The five final axiom reports are:

- `support_affine_zero_iff`: `propext` only.
- `support_zero_multiplier_edges`: no axioms.
- `support_collision_image`, `support_repeated_card_le_pairs`, and
  `support_bad_units_exact_count`: `propext`, `Classical.choice`,
  `Quot.sound`.

The successful check has no warnings or admissions. No dependency
fetch, fresh dependency build, numerical observation, or experiment
was performed. No unchanged target was rerun after its successful
check.

After registration, umbrella-only session **28741** exited zero with
the ordered registry at **278** modules. Its log is
`/private/tmp/wimmelbilder-prime-support-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The unchanged target was not rerun.
