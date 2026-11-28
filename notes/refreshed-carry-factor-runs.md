# Global affine refresh: matched complete factor readouts

The new scalar compiler consumes an acquired singleton affine factor
globally: solve its pivots, substitute into every other factor, remove
the pivots from the live domain, and repeat if another singleton appears.
It also installs a partial bucket join as soon as that join becomes one
nonconstant affine term. All unjoined factors remain active.
The [proof and next boundary interface](global-affine-refresh-path.md)
explain the current-parity scope and the no-branching property.

## Frozen declaration and full outcomes

The [declaration](../code/results/refreshed-carry-factor-declaration.json)
was written before adaptive execution. It fixes the same ten public
inputs, two source identities and three orders as the
[carry-state baseline](carry-state-factor-runs.md), for sixty matched
policies. Each algorithm receives only N, source and order.
The source/build/query/trial caps are unchanged. The complete declared
run was performed once, with no tuning or restart.

The [full result](../code/results/refreshed-carry-factor-runs.json)
retains every query, source-acquisition record, preprocessing/witness
certificate, refresh event, elimination trace and cap.
Its SHA256 is:

    47599b7ad285d0093cf71b49df16cca81cd83e3f0b1d61defcf5ea8ddca47285

The baseline SHA256 is:

    c869a32e55f174e2db8da4c51e4314936c84cda1d216f66d619676a4de8df5a2

Source hashes are included in the declaration.

| Source / order | Verified returns / 10 | Query calls | Counting-step proxy | Term products |
|---|---:|---:|---:|---:|
| Disjoint / ascending | 5 | 35 | 17,167,244 | 8,030 |
| Disjoint / descending | 6 | 40 | 16,055,287 | 12,251 |
| Disjoint / states forward | 6 | 40 | 15,956,631 | 11,029 |
| Overlapping / ascending | 1 | 15 | 29,787,563 | 37,611 |
| Overlapping / descending | 2 | 21 | 31,952,028 | 48,816 |
| Overlapping / states forward | 1 | 15 | 28,082,486 | 48,044 |

There are 21 verified returns, compared with 16 in the baseline.
Both suites return factors on the same six distinct inputs; the largest
successful input remains the 17-bit N=67591. Five previously capped
policies now complete: disjoint ascending at N=4757; disjoint ascending
and states forward at N=17947 and N=67591. No formerly completed policy
becomes capped in this suite. This is improved contraction on the same
inputs, not an extension of the successful size range.

Of 166 queries, 127 complete and 39 reach the per-query work cap:
38 in a bucket join and one in private elimination. The wider declared
23- and 31-bit inputs remain capped for all six policies.
No resource exit is interpreted as parity zero.

Across all trials there are 139,001,239 counting-step charges and
165,781 term products, compared with 154,101,971 and 180,321 in the
baseline. Source construction adds 8,456,302 separately recorded charges.
These are implementation counters, not machine-independent bit counts
or wall-clock measurements. A checked aggregate operation can exceed
the cap by its last charged increment.

## What the new operation actually did

The traces record 222 completed nontrivial refresh passes, removing 961
pivots in total across queries; 33 partial joins trigger refresh before
the selected private sum. There are also 32 scalar-one removal events,
five inconsistent singleton systems, and seven zero factors detected
after restriction and cancellation.

One recorded refresh reduces 104 live terms to 62 while removing seven
pivots from a 34-coordinate state. Every restriction updates the whole
current product. The removed variables are never subsequently summed as
free bits. A refresh may use equations that became valid only after
earlier parity cancellation; no equation is exported to another query.

Different ordering and coalescence policies can change later lists.
The local nonincrease theorem does not guarantee improvement under every
fixed work cap. The six deterministic policies are not a random sample,
and 21/60 is not an estimate of fixed-input success probability.

## Verification and scale

The [independent audit](global-affine-refresh-audit.md) checks literal
factor values, composed affine charts and observable restrictions,
small exhaustive carry systems, resource exits and the complete adaptive
replay against integer-factor references. Its verification work is
additional to the declared algorithm trials.

The new Lean modules check tuple substitution with supplied observables,
three-free-bit moment cancellation and direct line/plane moment formulas.
They do not formalize the Python
compiler or certify these numerical results. Existing source and compiler
files remain frozen; the variant is in
[refreshed_carry_compiler.py](../code/refreshed_carry_compiler.py).

The previous full 2048/4096-bit sparse source traversals remain the
large-input acquisition controls. Their unchanged builder was not rerun.
This stage adds no completed count or factorization at those sizes.
The current dense adapter and retained-term caps are explicit.

## Next construction

Retain the original factor coordinates and their affine reconstruction,
sum only private states, and acquire a single boundary XOR list by
charging its final joins. Only then discard terms of dimension greater
than two for the required moments, and perform the two point-XOR passes.
That shared readout is proved at the interface level; it is not the
scalar adaptive algorithm measured in this record.
