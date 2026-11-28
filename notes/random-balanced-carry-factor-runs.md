# Four fixed seeds for public middle-third carry trees

The [declared policy](../code/results/random-balanced-carry-factor-declaration.json)
ran all 160 trials exactly once: the ten saved public inputs, two affine
source choices, two source-order orientations and seeds 0,1,2,3. The
[complete record](../code/results/random-balanced-carry-factor-runs.json)
retains every proposal, acquired incidence statistic, completed node,
unfinished contraction and cap. Its SHA256 is
`165098e17ac4d6d933ac7dfa585f38914106dd8a568d07c6e19a2214ad57f763`.
Compact JSON whitespace keeps the full record to 47,493,577 bytes.

Source and dependency hashes were frozen after producer synthetic
controls and independent predeclaration checks. There was no factor
fixture call before declaration, no retuning, and no retry of a trial.
The midpoint and earlier compiler sources remain unchanged. The
[implementation note](random-balanced-carry-implementation.md) specifies
the new partial-event and random-ledger interfaces.

## 1. All outcomes and charged work

| Source and orientation | Trials | Verified factors | Contraction plus moments | Term products |
|---|---:|---:|---:|---:|
| Disjoint, ascending | 40 | 6 | 109,841,885 | 27,825 |
| Disjoint, descending | 40 | 6 | 109,596,917 | 23,017 |
| Overlap, ascending | 40 | 3 | 114,545,826 | 29,837 |
| Overlap, descending | 40 | 2 | 115,980,481 | 19,998 |
| Total | 160 | 17 | 449,965,109 | 100,677 |

The total consists of 449,960,016 contraction work units and 5,093 moment
units. Source acquisition adds a separately recorded 15,516,384 units.
These are the program's declared logical work proxies, not total machine
bit operations or physical-memory measurements. Every trial made one
class call. Public arithmetic, verification, serialization and audit
execution must not be silently described as included in those proxies.

There are 143 resource exits: 115 during joins, 11 during private
elimination, one during interface acquisition and 16 during planning.
All 127 contraction exits retain their unfinished active event. There
are 144 complete plans. No trial reached its rejection-proposal limit.

Factors were returned only for N=1517 and N=2257. The first has 13
returns among its 16 controls. For N=2257, disjoint ascending succeeds
at seeds 1 and 3, and disjoint descending at seeds 0 and 3. The largest
successful input remains 12 bits. The other eight inputs have no
completed factor return under these caps.

The midpoint baseline has five returns among forty source/order labels;
repeating those deterministic outcomes four times would give twenty
among 160 labels. The random policy gives seventeen. One previously
unsuccessful label, N=2257 with disjoint ascending leaves, now returns
at two seeds; several formerly successful labels fail at some seeds.
This is an observed scheduling tradeoff under the stated budget. It is
neither a uniform improvement nor a bound against a different randomized
construction.

## 2. Exact finite-seed expectation versus an ideal cut law

The experiment uses Python `random.Random(seed)`, resetting the same
seed at each public length class. The four declared values are
reproducibility controls; they do not estimate the general ideal-bit
cut distribution. The implementation's ideal rejection-cap bound of
one quarter applies to one acquired class tree, excluding work caps.
A whole class forest needs its own failure allocation.

There is nevertheless a legitimate exact probability statement about
the **finite four-seed policy**. Fix N, source and orientation, and
choose uniformly from precisely {0,1,2,3} on each fresh attempt. All four
outcomes have been evaluated. Write C_s for recorded source acquisition
plus contraction and moments. If r seeds return a factor, then

$$
 s_N=r/4,\qquad \mu_N=\tfrac14\sum_s C_s,\qquad
              \mu_N/s_N=\frac{\sum_s C_s}{r}\quad(r>0).
$$

For N=2257 with disjoint ascending leaves, r=2 and the four costs sum
to 9,533,642. Thus this finite policy has success probability exactly
one half and expected restart cost 4,766,821 **recorded units**. For
the descending orientation the sum is 9,218,545 and the ratio is
9,218,545/2. These values include the unsuccessful capped attempts.
They are statements about these fixed inputs and this four-point seed
law, not an extrapolation to larger inputs or all possible seeds.

When r=0, repeatedly sampling this same finite seed support cannot
succeed under the fixed caps. That does not exclude a larger seed law,
a different cap or a different representation. Finite failures alone
cannot establish a general expected-time lower bound.

## 3. What the internal records show

The planner records 8,015 cut entries. It made 4,473 actual random-bit
proposals totaling 9,507 bits, rejected 740, accepted 3,733 random cuts,
and took 4,274 forced cuts without bits. Some recorded cuts remain
unfinished because planning work reached its cap.

There are 4,742 completed node events, including 2,183 internal joins
and 563 published private projections. Among those completed nodes:

- The largest term count is 128, at N=17947, overlap/descending, seed 2,
  node 25.
- The largest profile is 1,883, at N=8402929, overlap/ascending, seed 3,
  node 4.
- The largest term ratio is 105/26, at N=4757,
  disjoint/descending, seed 1, node 32.
- The largest profile ratio is 1579/89, at N=2257,
  overlap/ascending, seed 0, node 17.

These maxima are censored by the resource exits. They do not bound
unseen node outputs or establish a conditional mean-size recurrence.
The exact local crossing law concerns acquired leaf incidence, not
those term/profile ratios.

Incidence acquisition itself is visible: 619,334 variable visits and
3,398,743 binary-search tests, with 18,349,048 search bit-proxy units.
This motivates a separately declared sparse occurrence-union or sweep
implementation if those statistics are retained. Such an optimization
must reproduce the same local extrema; clipping global spans is invalid.

## 4. Proof target and reproducibility

The observed schedule variation gives a concrete fixed-input example
of why one failed seed is inconclusive. The sought theorem still
concerns a public acquisition procedure uniformly over input size.
One sufficient target is the conditional mean-size inequality before
the cut and recursive children, together with polynomial node work and
capped-restart control. The exact compact comparator family supplies
an alternative descriptor where repeated joins already have a
deterministic polynomial bound, without a small-profile requirement.

The [independent audit](random-balanced-carry-audit.md) checks the new
random plan and full saved arithmetic transcripts; its own work is
separate from the producer's trial ledger. Reproduce to new filenames:

```sh
python3 code/run_random_balanced_carry_factor.py --declaration code/results/random-balanced-carry-factor-declaration.json --output code/results/random-balanced-carry-factor-runs.local.json
python3 code/check_random_balanced_carry_tree.py --output code/results/random-balanced-carry-audit.local.json
```

The second command replays the frozen declared result and runs its local
controls. It does not reinterpret a newly named producer output unless
that path is explicitly supplied to `--runs`.
