# Finite parameters for the planted-point transfer

[`PlantedPointParameters.lean`](../formalization/Wimmelbilder/PlantedPointParameters.lean)
checks four finite arithmetic claims supporting the ordinary
[one-point source](planted-point-exponent-transfer.md):

* `planted_point_parameter_margins` proves the literal normalization
  $1801600=4\cdot4504\cdot100$, the ratio two, the coefficient margin,
  and $12/1801600+3/4504=303/450400<1/1471$.
* `planted_point_single_cutoff` derives the actual ceiling-and-maximum
  cutoff $100dm$ from $100dm<e_0\le200dm$. The ceiling is represented
  exactly by natural-number division after adding 4096.
* `planted_point_coordinate_square_bound` derives
  $(\lfloor n/d\rfloor)^2\le Knm$ from $d>0$ and $n\le Kd^2m$.
  It proves the floor multiplication bound and cancels the positive
  factor $d^2$; the desired operand bound is not a premise.
* `planted_point_half_exponent` proves that the recursively defined
  rational scalar sequence $a_{j+1}=a_j/2$, $a_0=\alpha$, equals
  $\alpha/2^j$.

The degree-selection algorithm, rounding-to-asymptotic estimates,
prime and smooth-number supply, coordinate-factorer costs, conditional
field law, and expected-work bound remain ordinary mathematics.
In particular, the final scalar identity does not assert that a planted
record generator can replace a complete factorer or be iterated as one.
The existing [BootstrapCostFloor companion](bootstrap-cost-floor-formalization.md)
handles supplied finite recursive budgets; no such complete recursive
source is claimed here.

The first target-only check, session 45955, exited zero with four clean
axiom reports and no warnings. No source repair, dependency build or
umbrella rerun was needed. It used Lean 4.35.0 and the repository-pinned
cached packages, with the existing local overlays. The reports are:

| Export | Reported axioms |
|---|---|
| `planted_point_parameter_margins` | `propext`, `Classical.choice`, `Quot.sound` |
| `planted_point_single_cutoff` | `propext`, `Quot.sound` |
| `planted_point_coordinate_square_bound` | `propext` |
| `planted_point_half_exponent` | `propext`, `Classical.choice`, `Quot.sound` |

Source SHA-256:
`e2447a8015b75ca836d1e48c4faf8d39198018f9974278dd774aa685d20c5978`.

Saved log: `/private/tmp/wimmelbilder-planted-point-parameters-check.log`.
Log SHA-256:
`1cd239b9375bc81b99ad3cc59847f15eaec6a40e713a295cdb7a7c73dbe31599`.
