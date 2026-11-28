# First-upper prefix readout by the complete alignment menu

This is the source-only contract for a new pure core,
`code/prefix_alignment_readout.py`, with proposed public API

```python
readout_first_upper_prefix(N, caps=None)
```

No producer, helper, arithmetic reference, preparation or declaration call
is authorized by this document. The independent checker and fixed cases
will be reviewed and declared separately. Existing executed sources remain
immutable. The core uses deterministic certified elimination and exact
target separation. The randomized $E^6$ sketch algorithm is **not** used.

## 1. Actual geometry and the declared promise

The input is an odd integer $N\ge15$. Its conditional semantic premise is
that $N$ is a product of two distinct odd primes. The core does not acquire
or test that premise by factoring. Let

$$
 n=\mathrm{bitlength}(N),\quad K=2^n,\quad P=K/2,
 \quad S=\lfloor\sqrt N\rfloor,\quad a=\lfloor(2+S)/2\rfloor+1.
$$

Use exactly the first-upper geometry of the frozen
[`global_transport_prefix.py`](../code/global_transport_prefix.py): split
the safe annuli $[2^j,\min(2^{j+1}-1,S)]$ at the reached cut $a$.
Retain every original source interval $A_i=[l_i,r_i]$, including an empty
odd mask, and its exact window

$$
 B_i=[\lceil N/r_i\rceil,\lfloor N/l_i\rfloor],
 \qquad D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}.
$$

Retain all window cuts, including cuts from empty windows. The original
target partition subdivides
$[\lceil N/S\rceil,\lfloor N/2\rfloor]$ at these cuts. The one valued
promise is $\sum_i\kappa_N(D_i)=1$. All tensor identities and range tests
remain valid without the promise, but this supplied value need not.

The actual requested rectangle is

$$
 Q=\mathbf1_{[a,S]}\otimes
       \mathbf1_{[\lceil N/S\rceil,\lfloor N/a\rfloor]}.
$$

Acquire its full coefficient row as well as the incidence vector
$u_i=[A_i\subseteq[a,S]]$. Retain an explicit coefficient certificate
$Q=\sum_i u_iD_i+Z_\mathrm{upper}$ in acquired zero rows. This prevents
mistaking a broad wrapping rectangle for the annular promise or silently
dropping the target gaps.

## 2. One full partition, then one explicit point quotient

Convert every original source/target half-open physical cut $t$ to the
odd-index cut $\lfloor t/2\rfloor$. Add $0,P$, sort and deduplicate.
All resulting nonempty index intervals form the **full** common partition,
including every gap and the outside region. Original intervals and windows
are mapped to unions of these cells. This is an explicit enlargement from
the earlier proper-support atom menu.

Let the number of cells be $E$. Full tensor coordinates are ordered cell
pairs, with width $E^2$. Public points are **all singleton cells of this
full partition**, not only singleton source cells. This is a fixed rule
from the original geometry, before any alignment outcome. Let this set be
$\mathcal P$; it has at most $E$ members.

For each $p\in\mathcal P$, acquire $Np^{-1}\bmod K$ and locate its full
cell. The removed inverse-graph positions are the union of the row and
column positions incident to point cells. Deduplicate positions having
both coordinates in $\mathcal P$. Their parity in any full coefficient
row is its exact point-star correction.

The projected space has only the nonpoint cells, with tensor width
$(E-|\mathcal P|)^2$. Projection deletes exactly the singleton coordinate
rows and columns, with the scalar correction retained for **every whole
known row and output**. All nonpoint gaps and outside coordinates remain.
Point deletion is not assumed to commute with a scale action.

All scale components are acquired on the **original full partition**.
Running the sparse helper only on the remaining nonpoint atoms would
define a different alignment family and is excluded from this version.

## 3. Three comparable menus

The baseline known rows are:

* the original annular count-one promise and the exact original
  source/target range-zero rows, with their source geometry retained;
* product-range-zero rows for **every full-cell pair** whose actual odd
  extrema contain no lift $N+jK$;
* all whole-leg margins
  $\kappa_N(F_i,\mathbf1)=\kappa_N(\mathbf1,F_i)=|F_i|\bmod2$;
* ordinary cell diagonals, valued by roots of $x^2=N\pmod K$, and
  cell swap polars, valued zero.

The full-cell range rows are a declared cheap enrichment. They contain
the original local zero information; the implementation retains its exact
mapping rather than pretending every cross-annulus rectangle is zero.
The whole-domain count is supplied once, or explicitly obtained from the
margin rows. No inverse-permutation points are enumerated.

Menu A uses these rows in the full coordinates, without public point
stars. Menu B uses the same whole rows after the exact point quotient and
their corrected values. Menu C extends B with the complete all-scale
alignment menu. Thus the effects of the public point baseline and of
alignment are measured separately on the same original target obligations.

Menu C obtains the endpoint catalogue by the frozen
[`cell_union_alignment.py`](../code/cell_union_alignment.py) congruences,
with at most $4E^2$ raw parameters before deduplication. For each candidate
$c$, the frozen
[`sparse_copy_intersection.py`](../code/sparse_copy_intersection.py)
acquires complete components at scales $(c,1)$. Their left/right cell
unions $U_C,V_C$ satisfy $cU_C=V_C$. One root set for $c^{-1}N$ supplies
all component diagonal values. Add the full rows

$$
 U_C\otimes V_C=r_C,
 \qquad U_C\otimes V_D+U_D\otimes V_C=0\quad(C\ne D),
$$

as an implicit complete family. When the target separator selects a row,
materialize its whole coefficient vector and project it with its point
correction before elimination. Acquire roots only for a selected diagonal,
sharing the one root set across that scale; polar values are already zero.
Each scale also records `moved_nonsingleton_cells`: full cells outside the
public point set whose source and target component labels differ. If
this list is empty, every aligned function and its image agree after point
deletion, so that scale's projected diagonals/polars are already ordinary
symmetry/root rows. This is a necessary-information diagnostic, not a
sufficient target-gain condition. The exact dual scan below decides whether
a scale contains a row that the current certificate needs.
The identity scale is already supplied by the baseline diagonals/polars;
its covered status is explicit, and its roots are reused. Constant-mask
alignments are supplied by the whole-domain row. This is the complete
alignment menu on the original full partition, with the coverage proof in
[the sparse complete-alignment note](sparse-complete-alignment-acquisition.md).

This menu contains paired-overlap polars modulo ordinary symmetry. It is
not proved to contain every constraint obtained from higher-order joint
dependencies of a separately expanded global-transport feature space.
Those policies are not silently identified.

## 4. Exact target quotient and certificates

Menu C does not materialize all $O(E^4)$ alignment rows. For a current
homogeneous dual on the nonpoint coordinates, baseline symmetry and root
diagonals make it symmetric with zero diagonal. For every supported
unordered cell pair $\{i,j\}$, a scale's component labels toggle the two
unordered bins $\{L_i,R_j\}$ and $\{L_j,R_i\}$. These bin values are
exactly its component diagonal/polar row pairings. Use mutable indexed bins,
not a full-width integer XOR for every individual edge.

A nonzero bin chooses one row outside the current known coefficient span.
Acquire its actual value, materialize it, and insert it. If every bin at
every catalogue scale is zero, the dual annihilates the complete alignment
family. It is then an exact separation certificate for the requested
target combination. A single comparison of matrix ranks is not substituted
for this certificate.

To acquire the **whole local relation space**, keep the signatures of these
full-menu duals on the original $D_i$ coordinates. Seek a coefficient vector
in their common kernel whose current tensor remainder is nonzero. Each
alignment hit adds an independent known row, at most $E^2$ times overall;
each complete zero scan adds an independent target signature, at most the
number of original obligations. When every remaining signature-kernel
vector has zero remainder, that kernel is exactly the complete valued
local relation space. Independent tests of the individual $D_i$ would not
alone establish this assertion.

After each new pivot, update all stored obligation remainders by that one
pivot; do not rerun all their Gaussian reductions from scratch. Upper-query
determination follows from its original incidence vector and the explicit
zero-row reduction certificate. Retain enough dual signatures to certify
failure, even when no single saved dual separates a newly requested linear
combination without combining signatures.

Each materialized known row retains its full coefficient vector and original value,
its point correction and projected vector/value, and geometric or
component provenance. Source rows and elimination XORs form a shared proof
DAG. Proof references have a named full or projected coordinate space;
a projected certificate is never presented as equality of the original
full tensors without its readable point-star difference.

For each menu reduce every original $D_i$ while retaining its original
coordinate $i$, including zero masks. A second exact elimination of the
remainders gives the complete valued relation space on these $i$
coordinates. Record its basis, relation dimension and defect. This is
the diagonal target quotient, not the rank of the large known-row matrix.

Reduce the actual full upper rectangle $Q$ too. Return its exact
determination status, its value and proof when determined, and a formal
homogeneous witness when unresolved. Check its agreement with the retained
zero-row certificate and the combination $\sum_i u_iD_i$. Compare A/B/C
relation dimensions and target statuses; a larger global rank alone is
not reported as useful gain.

The original obligation values are additionally **one-hot** under the
supplied premise. For each menu's valued relation basis $(\lambda,b)$,
retain exactly the candidate indices $i$ with $\lambda_i=b$ for every
basis row. These are original obligation values: projected constants
already include the restored point-star corrections. The upper target
has a semantic value precisely when its incidence bit is constant on
this nonempty candidate set, even if it is not linearly determined.
Return this status separately from the linear status. Empty candidates
produce `inconsistent_semiprime_premise`, never a parity answer.

For candidate set $J$, all one-hot-readable local coefficient vectors
have dimension $q-|J|+1$. The one-pass conclusion is exact for this class:
adjoining the excluded original obligations as zeros cannot shrink $J$
again. Such a zero would have its acquired point correction as the
projected right-hand side, not necessarily zero. This version records
the consequences; it does not alter the tensor basis using semantic
rows or claim a larger alignment menu.

Every value using the annular row is conditional on its supplied premise.
An inconsistency among selected valued rows is reported as such, not as a
parity answer. On arbitrary nonpromised inputs the method does not claim
to test consistency of every unmaterialized right-hand side. Under the
stated premise the actual kernel supplies simultaneous consistency of the
entire family. Homogeneous witnesses describe the declared equations and
are not asserted to be other arithmetic inverse graphs.

## 5. Bounded integration and retention

The schema is `prefix-alignment-readout-v1`. Complete results
include geometry, the three completed menus, local relation certificates,
target results and explicit premise/scope metadata. Resource exits retain
their completed geometry, source rows, graph calls, proof nodes and active
event, but omit top-level final menu comparisons and parity answers.
Already completed phase records, values and certificates remain in the
certificate prefix. Geometry is attached as a mutable prefix before its
construction. In particular, full source/window/cut information and the
derived variable count are retained before the cell/variable guards;
a wide geometry cap is not an empty partition.

The new core has its own caps for input/intermediate widths, geometry
cells, tensor variables, candidate/scale counts, primitive calls, sparse
calls, rows, proof nodes, elimination work, cumulative bit work, logical
payload and certificate retention. Defaults and exact fields will be
fixed with the reviewed source; this document supplies no numerical run
budget yet.

Sparse helper entry, return, and adoption are separate counters. Before
entry reserve a derived polynomial arena for the call's possible live
state and returned certificate; use the remaining outer work and storage
budgets to bound its caps. The child's fixed diagnostic allowance is paid
before entry; its returned operational work is adopted exactly once,
before any further outer guard.
Retain its full returned prefix even when it caps or adoption exhausts
the outer budget. No child resource exit is treated as an empty
intersection or permission to omit that scale. This version stops the
whole acquisition on a child resource outcome.

Primitive inverse/root calls have prepaid width bounds and entered/completed
counters. Their outputs are committed only into reserved certificate
slots. Every native integer product, endpoint division, bit-vector row,
sort, scan, projection, proof node, component table, homogeneous witness
and local relation reduction is charged. Logical payload is separate from
Python RSS; serialization, archive and independent audit costs belong to
the future outer driver.

The default caps are fixed in the source as follows; they are proposed
invocation defaults, not an experimental declaration.

| Cap | Default |
|---|---:|
| `max_word_bits` | 8192 |
| `max_input_bits` | 16384 |
| `max_intermediate_bits` | 65536 |
| `max_source_cells` | 4096 |
| `max_cells` | 128 |
| `max_variables` | 16384 |
| `max_raw_candidates`, `max_scales`, `max_sparse_calls` | 65536 each |
| `max_primitive_calls` | 262144 |
| `max_rows` | 1000000 |
| `max_proof_nodes` | 2000000 |
| `max_elimination_steps` | 10000000 |
| `max_separator_events` | 32768 |
| `max_bin_updates` | 100000000 |
| `max_certificate_bits` | 1000000000 |
| `max_payload_bits` | 2000000000 |
| `max_bit_work` | $10^{18}$ |

Arithmetic intermediates are bounded in advance by $4(n+1)+16$ bits;
tensor vectors have their separate `max_variables` guard. Exact cap
overrides are nonnegative integers of at most 64 bits; malformed cap
dictionaries raise before an invocation. Input contract failures return
`invalid_input`; contradictory selected equations return
`inconsistent_selected_rows`; bounded internal arithmetic/allocation
failures return `internal_error`. The core has no serialization or file
side effects. A separately prepaid 32768-bit/131072-work diagnostic
allowance covers returned headers outside ordinary caps.

`certificate.menu_progress[A/B/C]` retains original obligation remainders,
valued relation rows, the upper reduction and one-hot candidate/exclusion
records. `certificate.separator_events` retains coefficient vectors,
duals, completed scale prefixes, the selected bin and row, and the exact
cursor through incremental target updates. Full-menu misses retain their
independent target signatures in `certificate.dual_signatures`.
An unresolved C upper result uses one of these full-menu duals, not an
arbitrary witness for the smaller materialized row basis. Final menu
fields `materialized_known_rank`, `value_proof`, `homogeneous_witness`,
`candidate_indices`, `semantic_target_determined`,
`semantic_target_value`, and `semantic_readable_dimension` distinguish
the named conclusions. No global rank of the implicit C family is returned.

Graph records retain each child result once, and refer to its component
lists rather than duplicating them. The identity graph is explicit and
uses the baseline root set. A selected diagonal acquires one shared root
set for its scale; no root set is acquired merely to scan coefficient
bins. An uncommitted rectangle or temporary bin array can be discarded
on a cap, but its paid work and deterministic active locator remain;
completed source rows, returned children and committed reductions remain.
The temporary bin arrays are never archived. The graph arena is reserved
before entry and only unused capacity is released after return; the
child's complete or capped certificate and fixed header stay charged.

The sparse graph stage has the ordinary bound
$O(E^3(n+1)^2\log(E+2))$. Target separation aims at deterministic
$O(E^6+qE^4)$ binary field operations for the actual $q=O(E)$ obligation
family, with explicit logarithmic index/address and proof costs. Its
implementation accounting must be checked independently; this is not a
claim of implemented randomized compression. Full $E=O(n)$ geometry can
still produce a large $E^2$ tensor space and many operations. Wide controls must preserve explicit cap outcomes
when this full menu is unaffordable; a cap is not a wide-width rejection
of the target or of the alignment span.

No complete-prefix factorization or expected gain theorem follows from
constructing this test. The measured objective will be actual target or
local relation gain beyond the fixed public baselines, with every
acquisition, failure and proof operation retained.
