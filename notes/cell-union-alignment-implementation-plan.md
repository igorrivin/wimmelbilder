# Universal cell-union alignment: single-width prototype plan

The new, unrun producer
[cell_union_alignment.py](../code/cell_union_alignment.py) implements the
finite menu proved in
[cell-union-alignment-closure.md](cell-union-alignment-closure.md). Its API is

```python
readout_cell_union_alignments(N, bits, cuts, output_rows, caps=None)
```

`cuts` is a complete strictly increasing partition of the odd-index domain
$[0,P)$, $P=2^{k-1}$, including zero, $P$, and every gap. If there are $E$
cells, a requested coefficient row is an $E^2$-bit nonnegative integer;
bit $iE+j$ denotes $K_{2^k}(N;A_i,A_j)$. The $q$ rows remain separate.
The menu contains exactly the whole-domain permutation count and all
exact cell-union alignment root/polar identities. Ordinary row/column
counts, lift equations, product zeros, arbitrary refinements and source
promises are not silently added.

This is source preparation and a declaration plan. No numerical producer
call, frozen declaration or new experimental result is claimed here.

## 1. Public acquisition

For every pair of cyclic endpoints the producer acquires the slope-two
anchor solutions and the two odd-slope anchor solutions. There are at most
$4E^2$ raw parameters before deterministic sorting and deduplication.
Endpoint odd inverses are shared across catalogue equations. Width one is
handled directly. This is a complete catalogue for proper nonempty aligned
unions; the explicit whole-domain equation handles the constant masks.

For each candidate scale $c$, all $E^2$ source/target interval incidences
are acquired with the immutable Euclidean modular-progression counter.
The producer stores sorted adjacency lists, not huge integer intersection
counts or repeated $E$-bit bigint updates. Charged union-by-size bounds
find depth logarithmically; component labels are normalized separately by
minimum vertex. These labels represent every
aligned source/target union for that scale. No unit group or family of cell
unions is enumerated.

One root target $c^{-1}N\pmod{2^k}$ is acquired per scale, using the
immutable odd inverse and dyadic-root helpers. Its at-most-four roots are
located in source components, supplying all component diagonal constants.
Each ordered cell pair is routed exactly once to its component-diagonal
or unordered component-polar row. This produces the entire alignment span
without enumerating component subsets.

The graph, catalogue and coefficient rows depend only on the partition
and scales. Their right-hand sides depend on $N$. This separation may
support future reuse, but the initial prototype reacquires and charges all
of it on every call.

## 2. Exact span and certificate

Generated equations are inserted into a deterministic highest-pivot
binary basis. Each primitive source row has a certificate label; every
elimination XOR is a node in a separately capped immutable proof graph.
No random sketch or dense source-provenance vector is assumed free.

Each requested row is reduced against that basis. A zero remainder gives
its exact value and a dual proof graph reference. A nonzero remainder
contains only free coordinates. Setting one such coordinate and solving
pivots in ascending order gives a homogeneous witness that changes the
requested row. It certifies non-determination by this menu, not a second
actual inverse permutation. Rank of the whole coefficient menu is recorded
as a diagnostic; successful readout requires only the requested rows to
belong to its span.

The shared certificate retains validated partition/output rows, catalogue
events, scales, complete component graphs and roots, generated equations,
and proof nodes. Each graph records its source-row range. A resource exit
can contain a last generated source row whose `reduction` is `None`, or a
graph whose `row_end` is `None`. These are explicit unfinished prefixes.
The basis contains only completed insertions, and the resource result
contains no final output span, determination mask or parity answer.

## 3. Cost and caps

With $V=E^2$, the catalogue contains $O(E^2)$ scales. Floor-sum graph
acquisition has the conservative bit bound $O(E^4(k+1)^3)$. There are
$O(E^4)$ equations and raw coefficient incidences. The initial deterministic
eliminator has the coarse $O(E^8+qE^4)$ binary-operation bound, with ordinary
index and input-word costs additionally charged.

This implementation retains dense coefficient bitsets for all source rows
and its XOR proof graph. Its storage is therefore larger than the
$O(E^4)$ coefficient basis alone: a safe bound is
$\widetilde O(E^6+E^2k+qE^2)$ bits for retained rows, proof nodes, graphs,
root words and outputs, plus temporary tables and supplied input. No
optimal sparse-elimination or minimal-provenance bound is claimed.

Default caps are 8192 word bits, 16,384 input integer bits, 64 cells,
4096 cell variables, 256 outputs, 16,384 raw candidates and scales,
1,000,000 incidence tests and generated rows, 10,000,000 primitive ledger
steps, 2,000,000 proof nodes, 1,000,000,000 certificate bits,
2,000,000,000 logical payload bits and $10^{16}$ selected bit-work units.
Input, temporary-array, candidate, helper, row and proof acquisition are
charged before dependent work. The numerator uses a metered power-of-two
mask, including negative inputs. Logical payload does not measure physical
Python memory.

The frozen dependencies are `carry_interval_counts.py` and
`inverse_involution_parity.py`. Their arithmetic ledgers feed the same
caller meter through a capped adapter. A declaration must bind those two
sources, the producer and the independent checker. Caller input loading,
hashing, certificate replay and serialization require separate recorded
budgets. No failed attempt may be treated as a zero count or span result.

## 4. Independent oracle and declaration plan

The checker is a separate source owned by the independent reviewer.
Before any call its declaration will fix every partition, target, output,
budget and artifact destination. The following is the required design,
not an executed or frozen case list:

* Small cases enumerate every unit. For $E\le6$, they also enumerate every
  source-cell union, retain precisely those whose literal images are target
  cell unions, and build the original masked-root equation directly. This
  oracle must agree in augmented row span with the generated component
  diagonal/polar equations. Larger small partitions can instead use every
  unit's incidence graph built from literal point images, independently of
  endpoint candidate acquisition.
* Every small case checks original literal inverse cell values, source-row
  right-hand sides, Gaussian rank, each requested output's span membership,
  dual proofs and homogeneous witnesses. The checker must replay capped
  partial rows/proof graphs as prefixes, without exposing incomplete answers.
* Include width one, empty requested-output lists, repeated/zero output
  rows, negative odd $N$, uniform dyadic partitions, nonuniform few-cut
  partitions and fixed resource caps. Cap cases are declared before calls
  and retained without retries.
* Include the positive partition obtained from all endpoints of
  $B=[0,P/4+1)$ and its three-band preimage under $3j+1$, plus zero and $P$.
  The requested rectangle $A\times B$ must be represented exactly in cell
  coordinates. A half-turn/reflection closure, if included, is a separately
  declared case rather than an outcome-driven refinement.

For each grid, independently acquire the same alignment component menu
using only the four involutive scales
$1,-1,1+2^{k-1},2^{k-1}-1$ (deduplicated at small widths). Compare that
row space and the universal catalogue row space on the **same partition**.
Report rank differences and, separately, whether each requested row becomes
newly determined. A new scale such as three is not itself proof of new
linear information. Uniform partitions are useful controls and may show
no new span.

The later large plan uses fixed modular widths 2048 and 4096, uniform
partitions with four/eight cells and the nonuniform scale-three partition.
The fixed positive target $N=M/2+3$ and negative target $N=M-3$ are both
actual $k$-bit odd inputs. For scale three their root targets are
$1+M/2$ and $-1$, respectively. For the positive case the roots are
$\pm(1+M/4)$ and those residues shifted by $M/2$. Exactly the root
$3M/4-1$ has its image under three in the physical target interval
$\{1,3,\ldots,M/4+1\}$, at $M/4-3$; thus the matched query has parity
one. The negative case has no roots and parity zero. These derivations
hold for $k\ge4$ and precede any numerical calls.
Their exact targets and output rows must be fixed in the declaration;
there is no saved residual-family replay in this stage. No large unit or
cell-union enumeration is permitted. Their catalogue, graphs, roots,
equations, proof graph and output certificates receive independent arithmetic
replay with explicit caps. Such modular-width controls are not factoring
experiments.

## 5. Separate expected-time refinement

The first prototype remains deterministic. A possible later exact-retry
eliminator can sketch an acquired augmented equation matrix with
$t=v+2$ independent random binary rows, where $v=E^2+1$. Rank is preserved
with probability greater than three quarters. Certification consists of
verifying that a complete kernel basis of the sketch is killed by the
original matrix; together with the known sketch construction this proves
identical row spaces.

Sparse transposed-column accumulation, sparse kernel verification and
Gaussian elimination can then give expected $O(E^6)$ binary work. A dense
row-vector update for every selected sketch coefficient would lose that
bound. Provenance must retain the shared sketch coefficients and reductions
without expanding every final output into an uncharged full source vector.
No version of this randomized refinement is implemented or declared here.

This stage acquires an exact, stronger finite equation menu. It does not
prove that every requested factor-prefix row lies in that menu, or that
the grids reached by a general arithmetic process have polynomial total
acquisition cost.
