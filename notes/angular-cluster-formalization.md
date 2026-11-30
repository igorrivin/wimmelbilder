# Lean scope for the angular-cluster sampler

The [source theorem](angular-cluster-point-source.md) gives a capped
algorithm for one fixed eligible subset of a geometric point set.
Its first eligible selector chooses a cell with the correct eligible
mass; repeated proposals there acquire a distinct batch. Choosing the
cell width from the actual geometric count makes all parent-removed
pair determinants small.

[AngularClusterSampling.lean](../formalization/Wimmelbilder/AngularClusterSampling.lean)
checks thirteen finite statements used by this proof. Occupancies,
filtered masses and actual point fibers are natural-number objects.
No low-density mass bound or abstract sampling oracle is assumed as
the desired conclusion.

| Theorem | Checked conclusion |
| --- | --- |
| `angular_mass_partition` | An actual predicate and its complement partition the full eligible mass. |
| `angular_cell_mass_le_total` | Restriction to a finite set of cells cannot increase its actual mass. |
| `angular_eligible_total_le` | Pointwise eligible occupancies below geometric occupancies imply the total inequality. |
| `angular_low_density_mass` | The actual low-density filter has at most half the eligible mass, derived by summing its defining inequalities. |
| `angular_small_cell_mass` | The actual small-cell filter has mass at most twice the requested batch size times the number of cells. |
| `angular_mass_cover` | Good, low-density and small cells cover the eligible mass. The two bad sets need not be disjoint. |
| `angular_good_quarter_mass` | The stated size guard implies that the actual good cells contain at least a quarter of eligible mass. |
| `angular_remaining_half` | Removing at most the requested batch size leaves at least half the eligible points of a sufficiently large cell. |
| `angular_remaining_density` | The remaining-point density estimate follows by literal cross multiplication. |
| `angular_good_cell_remaining` | Membership in the actual good-cell filter supplies that density estimate. |
| `angular_fiber_total` | The sum of actual finite point-fiber cardinalities is the size of the point set. |
| `angular_fiber_mono` | A supplied eligible subset gives the required occupancy inequality in every actual fiber. |
| `angular_fiber_good_quarter_mass` | The quarter-mass result applies to those actual point fibers, with their totals and inequalities derived. |

The ordinary proof instantiates the finite cell type by the actual
angular bins. Its density input concerns the same eligible subset
throughout the batch. It does not transfer a cell-density estimate
between different seed-dependent eligible sets.

The selector and local stopping-time bounds, the exact successful-batch
law, finite caps and complete work bound are ordinary probability
arguments. Exact polygon counting and uniform sampling use the acquired
Euclidean floor-sum procedure, whose bit cost is also proved ordinarily.
The determinant geometry, its full factor records and the rational-point
source specialization are ordinary proofs. The module does not assert
those algorithms or a probability, prime-supply or runtime theorem.

In particular, the fixed-environment guarantee is a finite batch
success probability at least $`1/16`$, with complete repeated mean at
most $`192\mu m/\delta_0`$ under the stated density promise.
Outside that promise the finite epoch still returns a batch or FAIL
after its capped number of completed proposals. A future field compiler
must separately acquire compatible values and original saved-seed
incidences; these finite lemmas assume neither result.

The frozen target passed pinned Lean 4.35.0 with all nine dependency
revisions checked and the existing norm overlay first. No dependency
was built or changed, no numerical experiment was performed, and no
warnings, placeholders or custom axioms occurred. The thirteen axiom
reports contain only standard Lean axioms.

Source SHA-256:
`357b6b34fb9f3226b471719c5c25601248cd562c3990f405ed05ffa24d5dd2b3`.
Saved target-log SHA-256:
`b77d6a138389cc80bab87fe73a7f64e0f58d8f0a865b6b3b413a5b1b0865ada7`.

The integrated 359-module umbrella passed with all nine pins verified.
The registry and import order matched all cached target artifacts;
the checked target was reused. Umbrella-log SHA-256:
`85c508c66034e017bd61abc1d9a06d70a449a93b824f914ff949111db0bd063c`.
