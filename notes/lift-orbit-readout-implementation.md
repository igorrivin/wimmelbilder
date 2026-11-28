# A compact implementation of the baseline orbit readout

[lift_orbit_readout.py](../code/lift_orbit_readout.py) implements the finite
equation menu proved in [lift-orbit-linear-readout.md](lift-orbit-linear-readout.md).
It acquires a complete span test for that menu and an equivalent residual
expression when some outputs remain free. It does not include the later
negation extension, generate origins, enumerate inverse values, or test
factors. This draft has received syntax and static checks only. No numerical
producer call or new experiment has been made.

## 1. Public inputs and exact output contract

The entry point is

```python
readout_lift_orbits(N, records, output_count, caps=None)
```

The fixed `N` is odd. Each record has exactly the existing five fields:
`bits`, `N`, `incoming_indices`, `target_indices`, and `outputs`. At width
$k$, its reduced numerator must be $N\bmod2^k$ or the opposite lift obtained
by toggling bit $k-1$. At width one only the odd base phase is allowed.
Masks are canonical sorted, disjoint, nonadjacent half-open intervals of
odd indices in $[0,2^{k-1})$. Empty masks and an empty input family are
allowed. A record's output vector is nonzero and confined to the declared
output coordinates. Invalid inputs raise `ValueError`; resource caps have
the distinct return status `resource_limit`.

A `complete` result means the structural readout was acquired, not that
every requested inverse parity was determined. Its fields include:

* `constant_outputs`, the constant vector in the exact compiled expression;
* `free_queries`, compact entries `(bits,i,j,outputs,free_id)`;
* `determined_mask`, identifying the output coordinates determined by this
  equation menu;
* `values_on_determined_outputs`, meaningful only on that mask;
* `unresolved_mask` and `unresolved_witnesses`, giving a free parameter whose
  toggle changes each unresolved output;
* `committed_free_parameters`, counting all structural free parameters,
  including those with zero coefficient in every requested output.

Each compact free query references the shared cut table at
`certificate.widths[bits-1]`. With $A_i,A_j$ its lower-half cells, it means

$$
                \mathrm{outputs}\cdot K_{2^{\mathrm{bits}}}(N;A_i,A_j),
                       \qquad i<j.
$$

These remain actual unevaluated inverse queries. The global `N` appears
once; numerators and long endpoints are not duplicated in every query.
There is no automatic expansion to the old five-field format. Any later
adapter needing that format must charge its own materialization.

For every output, the original residual expression equals the returned
constant plus the indicated free queries. If its free coefficients vanish,
its parity is the constant bit. A nonzero free coefficient certifies
insufficiency of the specified linear equation menu, not arithmetic
ambiguity or failure of every exact evaluator. Caller-owned source roots
and older constants are not API arguments and must still be combined before
claiming an answer to the whole original prefix.

## 2. Acquisition and sparse propagation

The compiler first validates the explicit source. Phase reduction reserves
scratch for both the fixed and raw record numerator widths, including
negative supplied integers. Integer width checks use `int.bit_length()`
without first allocating an absolute-value copy.

It then acquires full common grids from the highest width downward. At each
width, it projects the preceding cuts, inserts endpoints of the current
inputs, includes both domain ends, and closes under the half-turn. All gaps
are retained. Lower-width source cuts do not refine higher grids. Sorting
and adjacent deduplication are explicit, and the acquired lower grid is
checked to contain every projected representative endpoint.

Root acquisition is a separate ascending pass. Width one starts with the
single odd residue one. At width $k\ge2$, each root of the preceding
base target has two candidate lifts, $r$ and $r+2^{k-1}$, whose squares
agree modulo $2^k$. One charged square test classifies both lifts into the
current base or opposite target. Thus both root sets are complete without
enumerating the odd domain. The small widths are included explicitly;
each later target has at most four roots.

Original rectangles are compiled into ranges of shared cell indices. Each
level overlays these rectangles and transfers from the preceding upper
level by four-corner vector XOR updates. Two prefix scans acquire the full
phase coefficient tables. Their stored shape is `stride = cell_count+1`;
the final boundary row and column are zero. Retaining those boundaries
avoids an extra copy of the coefficient tables.

For each unordered pair of representative orbits, the compiler gathers all
phase, transpose and half-turn copies: eight entries for a diagonal orbit,
sixteen for a distinct pair. It recomputes the two base product-range
exclusions from the shared endpoint extrema. No duplicated product integers
are stored in the certificate. Diagonal coefficients use the acquired root
parities. For a distinct pair with $a+b=L$, the rules are:

| Known values | Free output coefficient | Coefficient sent to $L$ |
|---|---:|---:|
| Neither excluded | $\alpha+\beta$ on a new parameter $a$ | $\beta$ |
| $a=0$ only | none | $\beta$ |
| $b=0$ only | none | $\alpha$ |
| Both zero | none | zero |

The last row is valid because every refined lower cell is already
product-excluded, as proved in the theory note. A new structural parameter
is assigned an ID even if its output coefficient is zero. Only nonzero
coefficients emit actual compact free queries. The lower contribution is
one rectangle on the next grid, represented by the parent width and cell
indices rather than copied endpoints.

The exact two-lift identities and full-fiber constancy criterion are checked
in [LiftOrbitReadout.lean](../formalization/Wimmelbilder/LiftOrbitReadout.lean).
That module does not verify this Python implementation, root acquisition,
the grid parameterization, or its cost. Independent replay and comparison
with a separately assembled full structural matrix are the next checks.

## 3. Compact certificates and resource prefixes

The schema identifier is `lift-orbit-readout-v1`. Its certificate has three
shared collections:

* `widths[bits-1]`: the cut list, input IDs, lower projection ranges, and the
  two acquired root sets. An unacquired grid is `None`; unacquired root
  fields remain `None`.
* `inputs`: the committed original-input descriptors, including their phase,
  output vector and source/target cell ranges.
* `levels`: completed readout levels in descending width order, including
  the two coefficient tables and each orbit's gathered coefficients,
  exclusion flags, rule, constant delta, lower coefficient and free ID.

Each completed level also retains its parameter-ID range, emitted compact
free queries, constant delta and incoming/outgoing transfer counts. A
checker can recompute product exclusions from the shared cuts, root
completeness from the ascending tower, and all overlays from the inputs
and preceding committed orbit records. A free witness consists of setting
one indicated parameter differently and reconstructing upward. It is a
witness in the stated structural system, not a second inverse permutation.

A resource exit returns the grids, root data, input descriptors and levels
already committed, together with `stage`, `active_event`, caps and paid
work. It omits **all** final-expression, determined-mask and final-parity
fields. No partial orbit level is installed as a completed level. Work and
successful reservations spent on abandoned partial work remain charged;
a rejected payload reservation does not increase payload counters.
Completed levels retain their own constant/free-query data, so their
certificate prefix remains reconstructible even without a final answer.

The producer returns Python objects. It does not serialize an archive or
claim that JSON conversion, input-file loading, hashing, or filesystem
storage is included. A declaration/driver must bind the source and supplied
inputs, acquire serialization under its own explicit limits, and preserve
all capped outcomes.

## 4. Caps and cost scope

The default limits are fixed in `DEFAULT_CAPS`:

| Limit | Default |
|---|---:|
| Modulus width | 8,192 bits |
| Unreduced integer input width | 16,384 bits |
| Output coordinates | 4,096 |
| Input records | 100,000 |
| Input intervals | 500,000 |
| Acquired cut candidates | 2,000,000 |
| Squared cell count at one level | 65,536 |
| Sum of squared cell counts | 1,000,000 |
| Rectangle updates | 2,000,000 |
| Classified unordered orbit pairs | 300,000 |
| Emitted nonzero free queries | 300,000 |
| Root candidate lifts | 100,000 |
| Certificate reservations | 268,435,456 bits |
| Total logical payload reservations | 536,870,912 bits |
| Selected bit-work charge | $10^{12}$ |

The cell limits count $s_k^2$ for the full common axis grid. The actual
allocation guard additionally charges both $(s_k+1)^2$ coefficient tables,
including their boundary rows/columns, vector widths and logical references.
Certificate reservations include the shared cuts and root values, input
index ranges, tables, compact orbit records, free-query descriptors and
output witnesses. Scratch covers candidate sorting, phase and root
arithmetic, and pending transfers. The raw inputs stay caller-owned.

Counters record actual acquired cut candidates, performed root lift tests,
rectangle updates and completed orbit classifications. Their cap checks
precede the corresponding allocations or operations. An attempted bit-work
charge can cross its cap before the associated operation occurs; that
attempted charge remains in the ledger. The payload units are bits, not
bytes. Reservations are conservative logical accounting, not measured
Python resident memory, allocator overhead, CPU instructions or wall time.

For the theoretical cost, let $G=\sum_k s_k^2$, $J$ be the supplied Cartesian
interval-pair count and $q$ the output width. The reviewed baseline theorem
gives $O(J+G)$ rectangle updates/scans and polynomial root/product/cut work.
The coefficient and local-proof representations remain polynomial in the
explicit input, $m,G,J,q$. Index arithmetic, root squares, comparisons and
vector operations are charged separately; no inverse-domain enumeration
is hidden in acquisition. Full expanded dual matrices are neither built
nor assumed free.

These are finite resource controls, not an expectation of completing the
old large families. A common grid with both axes united and half-turn
closure can be substantially larger than an earlier separate-axis grid.
The large-case limits and input selection must therefore be declared before
execution. Any later change uses a new declaration and retains the earlier
capped outcome.
Even a completed readout with free queries does not give a completed prefix
oracle or an expected factoring bound.
