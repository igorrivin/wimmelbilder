# Installing certified cubic affine equations

The [one-pass cubic calculation](cubic-affine-quotient.md) acquires two
new affine equations on the canonical N=10403 chart and one on its
seed-0 presentation. The separate [continuation](../code/cubic_affine_refresh.py)
installs those equations and performs one degree-two refresh under the
existing refresh limits. Its [records](../code/results/cubic-affine-refresh-checks.json)
retain both declared outcomes.

| Presentation | Full affine dimension | First-factor image rank | Refresh | 16-candidate readout |
|---|---:|---:|---|---|
| Canonical | 35→33 | 5→5 | Degree stalled | Capped |
| Seed 0 | 43→37 | 5→5 | Degree stalled | Capped |

The new equations produce actual internal affine progress, including
further degree-two consequences in the second presentation. They do not
yet reduce the number of candidate divisors. Both before and after
readouts have the same cap of16, below the32 candidates in the rank-five
image; neither enumerates candidates or returns a count.

The continuation loads the saved public charts and binds both preceding
artifacts and all source dependencies by hashes. It rebuilds residuals
from the immutable original equations, checks all earlier installed
relations, and independently replays every new affine certificate
against those residuals before installing it. Witness indices use
the cubic pass's explicit convention for rows g and x_i g.

The lift uses the old original-variable anchors. The new chart is composed
with the old chart and must enforce every installed relation. Only after
the continuation and readout have finished are literal factors used to
check reconstruction and all original/learned equations diagnostically.
No factor, successful direction or diagnostic outcome selects the update.

Prior construction and chart acquisition, the cubic pass, and its residual
rebuild remain charged in their separate saved ledgers. The continuation
adds three phases: residual rebuilding, certificate replay, and one
refresh with chart composition. Certificate replay charges both term
visits and witness-width operations. Both projected readouts additionally
retain their own complete work counters. These named counters are not a
count of every Python instruction or serialization operation.

This is a continuation of an acquired state, not a factorization run from
N with preprocessing omitted. The two preceding degree-three calculations
use their explicitly declared larger matrix budgets; the continuation
does not alter the old degree-two or candidate limits.

Only certified affine rows are installed here. The many new quadratic
rows from the cubic pass are not installed, and no additional cubic pass
is run. Thus these outcomes do not test fixed-point iteration of
L(R)=(R+Σ_i x_iR)∩F_2. That stronger polynomial saturation procedure is
derived in [the quadratic-retention note](quadratic-case-saturation.md).
Its proposed multiplication-specific completion theorem remains open.

```sh
python3 code/cubic_affine_refresh.py --output code/results/cubic-affine-refresh-replay.local.json
```
