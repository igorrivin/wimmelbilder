# Fixed batching of inherited affine case matrices

The [implementation](../code/batched_case_pool.py) divides a fixed sparse
selector catalogue into consecutive groups of at most eight. Every group
uses exactly the same residual equations. It combines their full internal
affine consequences and performs one refresh after the whole catalogue.
This reduces the per-call merge requirement without increasing any old
cap. Rebuilding the base matrix in each group is explicitly charged.

On the two predeclared direct presentations of \(N=10403\), the previously
rejected 15-selector calls now execute. Both computations reduce internal
dimension, then stop at no common affine gain. The projected first-factor
rank remains five, and neither computation reports a factor or a solution
count. These are completed bounded experiments with inconclusive arithmetic
outcomes.

## 1. Exact row-space equivalence

Work in the Boolean polynomial algebra over \(\mathbb F_2\), with an explicit
current variable set. Let \(F_j\) denote the space spanned by squarefree
monomials of degree at most \(j\). For a fixed residual generator list, let
\(M_D\) be its inherited-budget Macaulay row space: a generator \(g\) is
multiplied by squarefree monomials of degree at most
\(D-\deg g\), before Boolean reduction.

For a nonconstant affine selector \(\ell\), the two raw affine spaces are
\[
 E_{\ell,c}=\bigl(M_D+(\ell+c)F_{D-1}\bigr)\cap F_1,
 \qquad c\in\{0,1\}.
\]
Define
\[
 Q_\ell=E_{\ell,0}\cap E_{\ell,1}.
\]
Every row in \(Q_\ell\) vanishes on all genuine residual solutions. The
spaces are raw linear intersections, not semantic saturation of a
contradictory branch. The single-step inherited \(D+1\) certificate statement
from [case-split derivations](case-split-derivations.md) applies unchanged.

Partition a selector list \(S\) into fixed batches \(S_1,\ldots,S_B\). The
old shared-matrix routine returns a basis of
\[
                      Q^{(b)}=\sum_{\ell\in S_b}Q_\ell.
\]
Gaussian union of these bases returns
\[
                \sum_{b=1}^B Q^{(b)}=\sum_{\ell\in S}Q_\ell.       \tag{1}
\]
Thus completed batching gives exactly the full unbatched pooled row space,
not an approximation. This assertion relies on keeping the residual
generator list, variable coordinates, degree and multiplier budget fixed
across all batches. The implementation saves a common residual digest and
checks that every rebuilt base has the same digest. No relation from one
batch changes a later batch in the same round.

The Gaussian union is followed by one refresh. All common full-variable
rows are lifted through the original-variable anchors, installed globally,
and retained in later rounds. Each later residual system is reconstructed
from the immutable original quadratics. The lift and chart composition are
the same as in [the iterated pool](iterated-case-pool.md). The next round is
attempted only after a strict decrease in the full chart dimension.

If a batch or union caps, the routine does not return a completed pooled
row space. Earlier sound relations and the last sound chart remain usable,
but the result is explicitly inconclusive. Equation (1) is a statement
about the completed calculation, not a claim that every capped execution
has inspected the whole catalogue.

## 2. Work and caps

Let \(v\) be the current variable count, \(s=|S|\), and
\[
 C=\sum_{j=0}^{D}\binom vj,\qquad
 P=\sum_{j=0}^{D-1}\binom vj,\qquad
 R_0=\sum_g\sum_{j=0}^{D-\deg g}\binom vj.
\]
With \(B=\lceil s/8\rceil\), the completed calls generate exactly
\[
                             B R_0+2sP                              \tag{2}
\]
matrix rows. The corresponding unbatched call generates \(R_0+2sP\).
Batching therefore costs \((B-1)R_0\) extra base rows, as well as their
elimination work. The implementation does not claim to retain the base
matrix across calls.

Each batch returns at most \(v+1\) independent affine rows. If the total
number of returned rows is \(m\le B(v+1)\), the final union reserves
\(m(v+1)\) XOR operations and \(m(v+1)^2\) operand-bit work before building
its basis. Its logical row-storage bound is
\[
                         (m+3(v+1)+8)(v+1)
\]
bits. The row and XOR ledgers receive the actual union counts; the selected
bit-work ledger receives the conservative reserved union bound. These
union insertions are additional to the matrix-row count (2).

The shared solver's old affine-merge bound for a batch of \(b\) selectors
is \(8(b+1)(v+1)^3\). At \(v=48\), the rejected 15-selector bound was
\(15{,}059{,}072\), above the unchanged \(10^7\) per-call cap. The two
batch bounds for sizes eight and seven are \(8{,}470{,}728\) and
\(7{,}529{,}536\), respectively. Each fits, but their sum exceeds the
unbatched bound; this extra work remains in the outer ledger.

Each presentation has its own unchanged aggregate limits, including its
actually executed public preprocessing:

| Quantity | Cap |
|---|---:|
| Phase calls | 20 |
| Generated matrix and union rows | 20,000 |
| Polynomial term operations | 1,000,000 |
| Bitset XORs | 1,000,000 |
| Selected XOR/merge/verification bit-work ledger | \(10^9\) |

For these 15-selector catalogues, three complete rounds require at most
16 phases: one prefix phase and, per round, substitution, two batch calls,
union, and refresh. A stopped round may omit refresh. All original
per-call variable, matrix-column, matrix-storage, row and operation caps
remain unchanged. The union reserves its work before allocating its new
basis. A cap does not trigger a larger allowance, a changed circuit, or an
extra selector policy.

These are explicit algorithmic counters, not every machine operation.
Indexing, integer-address costs, output serialization, and Python object
overheads are separate. The matrix and union storage bounds concern their
working rows; the diagnostic file also retains traces from completed calls
and does not assert that the whole retained file fits one call's matrix
cap. Public circuit construction has separately recorded work and caps.

## 3. Declared arithmetic outcomes

The only arithmetic input in this suite is the public integer \(10403\)
with factor lengths \((7,7)\). Two direct compression presentations were
declared: canonical LIFO (tree seed `None`) and tree seed `0`. Each public
builder emits 147 variables and 151 equations. Its preprocessing is
actually run and reaches 48 free coordinates with projected first-factor
rank five. No factor is supplied to construction, preprocessing, selection,
the matrix pools, or refresh.

At every reached chart, the catalogue is formed from a greedy independent
set of original first-factor bit restrictions. It contains the five
singletons followed by the ten lexicographic pairs. All 15 forms are used,
with consecutive batch sizes eight and seven. There is no truncation.

| Presentation | Round | Pooled relation rank | Full dimension | Factor-image rank | Matrix rows |
|---|---:|---:|---:|---:|---:|
| Canonical LIFO | 1 | 3 | \(48\to42\) | \(5\to5\) | 1,570 |
| Canonical LIFO | 2 | 3 | \(42\to35\) | \(5\to5\) | 1,382 |
| Canonical LIFO | 3 | 0 | \(35\to35\) | \(5\to5\) | 1,172 |
| Tree seed 0 | 1 | 2 | \(48\to43\) | \(5\to5\) | 1,570 |
| Tree seed 0 | 2 | 0 | \(43\to43\) | \(5\to5\) | 1,412 |

Both terminate at `no_common_affine_gain`. Neither reaches the candidate
enumeration threshold, and no solution count or factor is inferred. The
original unbatched resource exits remain in their earlier saved results;
this new experiment does not overwrite or reinterpret them as mathematical
failures.

| Presentation | Phases | Generated rows, including union | Term operations | XORs | Charged bit-work |
|---|---:|---:|---:|---:|---:|
| Canonical LIFO | 15 | 4,474 | 42,391 | 16,046 | 35,727,280 |
| Tree seed 0 | 10 | 3,237 | 35,787 | 11,481 | 29,996,457 |

The [saved results](../code/results/batched-case-pool-checks.json) retain
every batch, unchanged residual/base digest, pooled full row, lift, chart,
projection and ledger. Only after each production result, literal small
factor pairs are used to check retention of actual assignments. These
diagnostics verify 20 chart reconstructions and 16 lifted-row evaluations;
their known factors do not affect production choices. If the generic
iteration interface completes a candidate calculation, it reconstructs and
checks every candidate against the original equations before reporting
completion. That branch is not reached by these two arithmetic controls.

## 4. Equivalence and resource checks

Two fixed synthetic systems from the
[case-split examples](../code/case_split_examples.py), with \(k=1,2\), use
ten and fifteen selectors, respectively. The full unbatched calls fit
their unchanged caps. The tests compare each branch basis digest, each
selector's common row span, and the final batched/unbatched span. Both
produce exactly the proved correlation relations. Their matrix row counts
are 104 versus 102, and 248 versus 244: precisely one extra base copy in
each two-batch case.

Five capped batch controls exercise phase, generated-row, term, XOR and
bit-work limits. Three separate capped unions exercise row, XOR and
bit-work reservations. They all return resource exits without a completed
pooled row list. Source and dependency hashes are saved.

Run this declared suite with:

    python3 code/batched_case_pool.py \
      --output code/results/batched-case-pool-checks.json

The principal interfaces are `batched_pool` for a fixed residual system and
`iterate_batched` for an original system with an already sound anchored
chart. Acquiring that chart remains a charged caller obligation. The
bounded arithmetic driver records the actual public acquisition.

Batching is an exact implementation improvement for this output contract.
It does not strengthen the inherited row space, prove that a nontrivial
consequence exists at every stage, or establish a general factoring rate.
The missing acquisition statement in the sparse-split argument remains
separate from the polynomial size of its selector catalogue.
