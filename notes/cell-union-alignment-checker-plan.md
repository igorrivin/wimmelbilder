# Independent cell-union alignment checks: declaration plan

The new checker is [check_cell_union_alignment.py](../code/check_cell_union_alignment.py).
This document describes an unexecuted, fixed suite. At this handoff only
syntax compilation and static review are permitted; no producer result or
completed control is claimed. The producer and its exact menu are specified
in [the implementation plan](cell-union-alignment-implementation-plan.md).

## 1. Independent mathematical checks

The checker imports the producer only to read its declared caps and make
the explicitly requested call. It does not import either arithmetic helper,
the producer's graph construction, or its elimination routines.

For small moduli it enumerates every odd unit. If the partition has at most
six cells, it enumerates every source-cell union, computes its actual image,
keeps exactly the images that are target-cell unions, and inserts the
original masked-root equation. For larger small partitions it computes
every unit's incidence graph from literal point images, then obtains the
component diagonal and polar equations. An independent lowest-pivot
augmented row space must equal the producer's entire source-equation span.
These are verifier costs; no such enumeration is attributed to the producer.

Every complete small case also constructs the actual inverse-permutation
cell parities and checks all source constants and output expressions. For
every requested output it checks exact span membership, the supplied dual
XOR proof, and, when unresolved, a homogeneous vector that annihilates all
source rows while changing that output. Such a vector is a formal witness
for this equation menu, not another inverse permutation.

Large replay independently reconstructs every endpoint candidate, incidence
graph and component row. Its modular interval counter uses a different
floor-sum recurrence: after reducing the slope and offset, let
$q=\lfloor(a(n-1)+b)/m\rfloor$. Counting crossed levels gives

$$
\sum_{i<n}\left\lfloor\frac{ai+b}{m}\right\rfloor
=qn-\sum_{j<q}\left\lfloor\frac{mj+m-b+a-1}{a}\right\rfloor.
$$

The zero-$q$ case terminates before division by a zero slope. Integer
quotients removed from the original slope and offset are added separately.
Connected components use breadth/depth-first traversal rather than the
producer's union-find. Modular inverses use Python's independent built-in
inverse. Supplied root completeness is checked by distinctness, direct
squaring, and the exact odd-target dyadic root-count theorem, with widths
one and two handled separately. The four-scale comparison uses an
independent ascending root lift tower. No large unit, point or union
enumeration occurs.

The proof graph is replayed from independently acquired source rows. The
checker also reconstructs each completed highest-pivot producer insertion;
these checks are separate from its own lowest-pivot augmented-span oracle.
All caps preserve prefixes: a last generated row may have no completed
reduction, and the last acquired graph may have no completed row range.
Only completed insertions enter the returned basis. Resource results must
omit every final rank, determination mask and output answer field.

## 2. Fixed cases

The declaration materializes and hashes the complete list before any call.
There is exactly one producer call per case, no retry, and no outcome-driven
change of input, grid or cap.

* The regular small suite has 179 calls. Widths one through eight use each
  feasible uniform partition with one, two, four or eight cells. Widths
  four through eight also use the scale-three preimage partition below.
  Widths at most four use every odd numerator; later widths use the fixed
  distinct targets $1,3,5,7,M/2+3,M-3$. Two additional cases use a negative
  odd numerator and an empty output list.
* Twenty-one separate cap controls set each of the fourteen producer caps
  to zero, and additionally set row, proof-node and scale limits to one,
  incidence tests to 26, selected bit work to 100,000, and payload and
  certificate bits separately to 20,000. These are declared independently
  of the regular results. A legitimate complete cap control is retained
  as complete; a resource exit is never interpreted as a zero answer.
* Twelve large cases use widths 2048 and 4096, uniform four/eight-cell grids
  and the nonuniform scale-three grid, each with $N=M/2+3$ and $N=M-3$.
  All use the unchanged producer defaults. They are modular representation
  controls, not factorization runs. Large execution requires a matching
  successful small-suite artifact and a separate parent clearance.

For the nonuniform grid put $P=M/2$, $L=P/4+1$ and $B=[0,L)$ in odd-index
coordinates. The three source bands are the clipped nonempty intervals

$$
\left[\left\lceil\frac{qP-1}{3}\right\rceil,
      \left\lceil\frac{qP+L-1}{3}\right\rceil\right),
\qquad q=0,1,2.
$$

The grid contains zero, $P$, $L$ and every source-band endpoint. Thus
$A=f_3^{-1}(B)$ is represented exactly, without a silently refined grid.
The requested $A\times B$ parity is one for the fixed large positive target
and zero for the negative target, by the pre-existing root calculation in
the producer plan. Neither input contains factors.

Each case requests separate zero, full-domain, diagonal, two directed
corner, their XOR, and repeated full-domain rows; nonuniform cases also
request the matched rectangle. The explicitly empty-output control is the
exception. Nonuniform cases additionally request all five source-prefix
rows $F(t)=K([0,t),B)$ at $t=b_0,a_1,b_1,a_2,b_2$, where the three bands
are $[0,b_0),[a_1,b_1),[a_2,b_2)$. Their coordinate rows must XOR to the
matched rectangle, while all five answers remain separate. This tests
repeated and distinct output coordinates rather than merging their answers.

Every complete result is compared against the whole-domain equation plus
the alignment menu for $1,-1,1+M/2,M/2-1$, deduplicated at small widths, on
the identical supplied partition. Rank gain and newly determined requested
outputs are reported separately. A new candidate scale alone is not called
new information. This comparison does not add the larger negation/lift/
product-zero menu from earlier experiments.

Two pre-existing analytic predictions are also checked. For scale-three
cases of width at least five, the matched row must be newly determined
relative to the four-scale menu; width four makes no such assertion.
For a uniform $E=2^s$ partition with $k\ge\max(2s,s+2)$, the entire two
row spaces must be equal. These are fixed before calls, following
[the new-information proof](cell-union-new-information.md) and the
[uniform-grid theorem](uniform-dyadic-alignment-collapse.md).

## 3. Budgets and retained work

The declaration binds producer, checker and both immutable helper sources,
their exact bytes and hashes, both plan documents and the new-information
proof, all fixtures and all caps. Producer defaults remain 8192 word bits, 16,384 input integer bits,
64 cells, 4096 variables, 256 output rows, 16,384 raw candidates/scales,
one million incidence tests and rows, ten million primitive steps, two
million proof nodes, one billion certificate bits, two billion logical
payload bits and $10^{16}$ selected bit-work units.

Independent replay has separate per-case ceilings: 8192 bits, 64 cells,
one million source rows, two million proof nodes, four billion logical
reservation bits, $10^{18}$ selected bit-work units and 100 million literal
oracle iterations. Reservations accumulate conservatively even for
temporary verifier objects; they are not a physical Python memory meter.
Proof storage, coefficient scans, inverse/floor arithmetic, graph visits,
literal construction and row operations are charged independently. Source
and verification work are not conflated.

Each encoded case is limited to 512 MiB uncompressed, and a whole phase to
4 GiB. JSON traversal has 20 million objects, depth 128, 16,384-character
string tokens, 32,768-bit integers
and $10^{16}$ selected conversion/traversal units per artifact operation.
Integer conversion is charged quadratically in width for both serialization
passes. A depth-sized iterator walk precedes encoding; it does not copy the
whole list of proof nodes. The CLI temporarily installs a bounded 10,000-
decimal-digit policy and restores the prior Python setting afterward.
Metadata files have a 16 MiB ceiling; failure capsules have 4 MiB.
Hashing uses bounded 64 KiB reads, with a one-MiB logical stream-buffer
allowance. JSON/gzip and Python object overhead are separate from the
producer's logical coefficient payload.

The small phase has a 30-minute between-call guard; this does not interrupt
or conceal an already started call. Per-phase independent replay work has
a $10^{20}$ ceiling. Per-case ledgers, their sums and maximum individual
producer payload are retained. A producer cap is replayed and the fixed
next case continues. A checker, wall-guard or artifact failure stops the
remaining list, records the attempted call and unattempted labels, and
retains completed archives. It does not retry the call.
Measured and emitted serialization bytes are recorded progressively, and
any existing partial archive is located and hashed in the failure capsule.
An unsuccessful diagnostic archive attempt remains charged. A capsule's
own bounded metadata emission is an additional bounded output operation.

## 4. Declaration and commands

The following commands are plans, not claims of execution:

```sh
python3 code/check_cell_union_alignment.py declare
python3 -u code/check_cell_union_alignment.py small --execute
python3 -u code/check_cell_union_alignment.py large --execute
```

The declaration is written once, to
`code/results/cell-union-alignment-declaration.json`. Case archives use
`cell-union-alignment-{small,large}-artifacts/case-NNNN.json.gz` under that
directory. Each archive binds compressed and decoded bytes. A separately
bounded progress checkpoint is replaced after every committed case; final
summary files are new files. Existing paths are rejected before any call.
The large phase cannot run against a different declaration or source hash.

This checker establishes the exact acquired alignment-menu span and its
requested readouts on the declared cases. It does not establish arithmetic
completeness, a general favorable expected profile, or a polynomial bound
for all grids encountered by a factoring procedure.
