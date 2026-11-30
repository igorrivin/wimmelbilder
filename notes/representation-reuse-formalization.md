# Finite size bias and representation reuse

[RepresentationReuse.lean](../formalization/Wimmelbilder/RepresentationReuse.lean)
proves four finite counting statements used by the
[one-ratio source](repeated-prime-coordinate-source.md) and the
[shared-column source](repeated-shared-prime-columns.md). The accepted
objects form an actual finite set $P$ with an actual map to a finite
label type $Y$. Define

$$
 n_y=\#\{x\in P:\mathrm{label}(x)=y\},\qquad
 Z=\#P,\qquad w_y=n_y/Z.
$$

The cardinality identity $\sum_y n_y=Z$ is derived from those fibers.
Neither a size-biased law nor the desired cancellation is supplied as
a hypothesis. The ambient object type need not be finite.

The four exports are:

- `representation_uniform_pushforward`: for nonempty $P$, the sum
  of the uniform point weights $1/Z$ over the actual fiber is $w_y$,
  and $\sum_y w_y=1$.
- `representation_reciprocal_wait_bound`: for $S\ge0$ and an explicit
  $0<z_0\le Z$, it derives

  $$
  \sum_y w_y\frac S{n_y}
    =\frac{S\,\#\{y:n_y>0\}}Z
    \le\frac{S\,\#Y}{z_0}.
  $$

  Empty fibers have zero weight and contribute zero in the formal
  rational sum; no waiting experiment on an empty fiber is asserted.
- `representation_good_mass_half`: the derived weights give mass
  at least $1/2$ to the labels with $n_y\ge Z/(2\#Y)$. Nonempty
  $P$ supplies a label, so the denominator $\#Y$ is positive.
- `representation_distinct_success_bound`: let a finite proposal set
  contain the actual fiber, and let the used set be a subset of that
  fiber. The accepted proposal filter is proved equal to the fiber
  minus the used set. Its cardinality is therefore $n_y-j$. If
  $n_y\ge T$ and $2j\le T$, its literal uniform-proposal mass is at
  least $T/(2\#\mathrm{proposal})$.

All weights and cost expressions in these statements are rational.
The geometric waiting-time interpretation, the actual source callback,
prime populations, primality algorithms, capped retries and restart
costs, public-output laws, and conditional private-root fibers remain
ordinary proofs. The module does not create more independent seed
directions from multiple representations of one saved seed, and does
not prove a field-admission rate or a complete factoring bound.

## Saved validation

Final source SHA-256:
`f9072bf79c3f7c2e34bbfdc9f86ac6701b2edba72767b5915b07704bf07cac73`.
The target-only check, session `56152`, exited zero with no warnings
and four reports, each exactly
`[propext, Classical.choice, Quot.sound]`.
It used pinned Lean 4.35.0, verified all cached package revisions
against `lake-manifest.json`, and reused the existing cached overlays.
No dependency was built and no umbrella was rerun.

The final log is
`/private/tmp/wimmelbilder-representation-reuse-final-check.log`,
SHA-256
`bb014985e17fd206f0d96a46274142f5d2e9aebf59ad321ec8f7b47e28d719ca`.

Earlier target checks required rational-expression normalization,
replacement of a deprecated conditional lemma, and removal of an
unused finite-type instance from the last theorem. Their logs remain
at `/private/tmp/wimmelbilder-representation-reuse-check.log`
(session `90696`, SHA-256
`f6bb53514abc0a75ecfed89c4e51750e1afe3381256eb0aa7e23c25a5cf86761`)
and `/private/tmp/wimmelbilder-representation-reuse-revised-check.log`
(session `96723`, SHA-256
`e70299e044cad3959bf5b5a7f05bda17ae0891d1f1b8aebdf4835e6f4413401e`).
The repairs did not change the mathematical statements or add a
dependency.
