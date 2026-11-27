# Exact counting by restricting carry-free quadratic windows

The [counter](../code/carry_window_counter.py) evaluates the carry-free
description from [the column system](carry-column-system.md), using only
operand bits. It restricts quadratic residue predicates, rejects false
constant predicates, and caches exact residual conjunctions in a binary
trie. A completed run gives an exact natural count and hence its parity.
A resource exit supplies no count. The number of distinct states is an
explicit cost, not a consequence of the short window length.

## 1. The public predicates

Let N be odd, n its bit length, and let the public operand lengths satisfy
alpha,beta >= 2 and L=alpha+beta in {n,n+1}. Write these parameters
mathematically as \(\alpha,\beta,L\), and put

\[
 m=\min(\alpha,\beta),\qquad
 b=\lceil\log_2m\rceil,\qquad C=2^b-1,\qquad M=2^{b+1}.
\]

For Boolean operand bits define

\[
 S_k=\sum_{i+j=k}x_i y_j,
 \qquad R_k=\left[\sum_{j=0}^{b}2^j(N_{k+j}-S_{k+j})\right]_M.
 \tag{1}
\]

Terms beyond the product length are zero; brackets select the least
nonnegative residue. The predicates are

\[
 R_0=0,\qquad R_k\le C\quad(1\le k<L).                 \tag{2}
\]

The builder also pins the low and high bit of both operands to one and
accepts at most two additional arbitrary first-factor bit pins. An
inconsistent public pin gives an exact zero count.

For completeness, the windows satisfy
\(R_k\equiv N_k-S_k+2R_{k+1}\pmod M\), with \(R_L=0\).
If (2) holds, regard \(R_k\) as the carry \(c_k\), including
\(c_0=c_L=0\). Both sides of

\[
 S_k+c_k\equiv N_k+2c_{k+1}\pmod M
\]

are in \([0,M)\), so they are equal as integers. Weighted summation
telescopes to \(xy=N\). Conversely, ordinary multiplication has unique
carries \(0\le c_k<m\); nilpotent backward unrolling identifies each
carry with (1). Thus (2) is equivalent to the integer product even
before oddness and leading-bit pins. There are no uncounted carry
assignments.

The checked [CarryWindows](../formalization/Wimmelbilder/CarryWindows.lean)
module proves the finite boundary correction, the recurrence under
\(2^{b+1}=0\), unrolling of a supplied recurrence, and endpoint
uniqueness. The interval lifting and multiplication specialization
above are ordinary proofs using the bounds already established in
the column-system note. Neither that module nor this representation
proves that the predicates are easy to count.

The builder lists the windows after a term-count preflight. The exact
number of partial-product occurrences is

\[
 \sum_{i<\alpha,j<\beta}\bigl(1+\min(i+j,b)\bigr).
 \tag{3}
\]

There is at most one additional constant per window. This is
\(O(n^2\log n)\) terms, with coefficient bit length \(O(\log n)\).
The inherited carry compiler is imported read-only for its public
parameter plan; neither builder takes factors as inputs.

## 2. Restriction and exact state equivalence

A polynomial is a sorted tuple of (Boolean monomial mask, coefficient)
pairs. Coefficients are normalized modulo M and zero coefficients are
removed. Restricting a bit to zero removes every monomial containing it;
restricting it to one removes that bit from the mask. Equal resulting
monomials are combined modulo M. Degree and the number of nonzero terms
cannot increase.

Each predicate retains its upper bound: zero for the first window,
C for the rest. A constant predicate is either removed as true or makes
the whole conjunction false. Identical predicates are deduplicated;
this changes neither conjunction nor assignment count. Predicates are
sorted by their complete polynomial tuples, not by a fingerprint.

For one fixed public variable order, a state is

\[
       (j,\mathcal P),                                  \tag{4}
\]

where j is the next position and \(\mathcal P\) is the full canonical
residual conjunction. Including j is essential: two equal predicates
with different numbers of remaining free variables need not have equal
counts. Fixed-width fields encode (4) injectively as a binary key. A
deterministic binary trie stores the computed count for each key.
SHA-256 values in the saved trace are only reproducibility metadata;
they are not the equivalence test used by the counter.

The recursion is exact:

* A false conjunction contributes zero.
* An empty conjunction contributes \(2^{q-j}\), where q is the number
  of unpinned operand bits.
* If the next variable is absent, recurse once and double the result.
* Otherwise restrict it both ways and add the two results.

A cache hit returns this same suffix count. It does not discard the
number of prefixes reaching the state: each parent still adds its own
branch contribution. Thus equivalent residual states may be shared
without losing multiplicities. Induction on the remaining variables
proves the count agrees with the original windows and pins.

This is a concrete counting strategy beyond reevaluating the full
formula independently on every operand pair. Constant predicates may
reject an entire suffix cube, and exact nonconstant residual states may
in principle share a count. The bounded data below distinguish these
two mechanisms.

## 3. Charged work and the missing state bound

The implementation caps distinct states, branch transitions, term
visits, retained logical key/count bits, retained key terms, and depth.
Its construction separately caps input bit length and acquired window
terms. Every resource exit is inconclusive and has no top-level count
or parity. Partial state records are retained for inspection.

The counters include coefficient additions, canonical sorting bounds,
predicate-deduplication inputs, exact key lookups, key-encoding bit work,
trie bit steps and bit work, trie nodes and index storage, and count
additions/doublings. All assignment counts have at most L+1 bits.
Within-state dictionaries and sets have only polynomially many entries;
even their worst comparison cost is polynomial per state. The outer
lookup does not rely on average hash-table performance.

The stored-bit cap measures the complete encoded keys plus their bounded
counts. The trie has at most one node per stored key bit plus its root;
its child/value indices incur an additional logarithmic storage factor,
reported separately. Active recursive polynomials require at most L
polynomial-sized frames. Trace metadata, digests, Python object overhead,
JSON serialization and the immutable source description are separate
from the logical key payload. No claim equates that payload with process
memory or gives a machine-instruction timing bound.

Let U be the number of distinct states visited by an uncapped run,
including terminal states. Every state has polynomial description size,
and each nonterminal state requests at most two children. The exact trie,
normalization and arithmetic therefore give

\[
       \operatorname{poly}(n)\,(U+1)
       \quad\text{bit work and storage}.                 \tag{5}
\]

Here index lengths remain polynomial because the full depth-q binary
tree has fewer than \(2^{q+1}\) nodes. This bound includes key construction
and comparison; it is not based solely on the number of scalar arithmetic
operations.

A uniform theorem \(\mathbb E[U]\le n^{O(1)}\) for a publicly generated
arithmetic presentation/order, with polynomial expected generation cost,
would consequently give an expected-polynomial counter for that family.
For a capped restart implementation the actual conditional mean trial
cost and completion probability must instead be bounded together. The
same-input cost and success events may be correlated. See
[expected weighted search](expected-weighted-search.md).

The current fixed orders supply no such theorem. Each window contains
only b+1 multiplication columns, but a column can involve linearly many
operand bits. Window length \(O(\log n)\) is therefore not an operand
separator-width bound. An empty length class finishing cheaply is also
not evidence of useful direct factor acquisition.

### A narrow exact-key nonmerging observation

There is a useful limit on this particular descriptor equivalence.
Assume the low t bits of both operands are fixed, top and low bits have
their public pins, and

\[
             2t\le\min(\alpha-2,\beta-2).                \tag{6}
\]

Consider surviving nonfalse states at this cut. Put
\(j=\beta-2\), the highest free y bit. For each \(i<t\), the
linear coefficient of \(y_j\) modulo two in residual
\(R_{j+i}\) is exactly \(x_i\): only the weight-one multiplication
column contributes an odd coefficient. Its odd quadratic support is
nonempty, since it contains
\(x_t y_{\beta-2+i-t}\); both indices are free by (6).

Moreover, that odd quadratic support identifies its column k uniquely:
every such monomial has index sum k, and distinct columns have disjoint
supports. Therefore sorting the conjunction does not hide the relevant
predicate, and its nonempty quadratic support prevents constant removal.
Deduplication cannot identify it with a different column. Reading these
linear coefficients recovers the assigned x prefix. The symmetric
argument using \(x_{\alpha-2}\) recovers the y prefix.

Consequently distinct surviving low-prefix pairs have distinct exact
canonical residual descriptors at this cut. This statement is only
about the retained polynomial representation and its equality test.
It does not bound how many prefixes survive, the work of other orders,
semantic equivalences between different descriptors, or any other
factoring algorithm.

Section 33 of the [manuscript](../manuscript/conditional-annihilators-and-feedback.md)
adds a survival argument under the stronger conditions
\(b+1\le t\) and \(2t+2\le\min(\alpha,\beta)\), without extra pins.
All \(2^{t-1}\) odd prefix pairs satisfying
\(xy\equiv N\pmod{2^t}\) survive constant-only pruning. Together with
the injectivity above, this gives at least \(2^{t-1}\) distinct
nonterminal states for the completed uncapped low-interleaved counter.
This ordinary theorem concerns the specified representation and order;
it is not inferred from the bounded data below.

## 4. Declared bounded controls

The model grid was declared before computation:

| N | Operand lengths |
|---:|:---|
| 15 | 2,3 |
| 21 | 2,3 |
| 35 | 3,3 |
| 77 | 3,4 |
| 143 | 4,4 |
| 2491 | 6,6 |
| 10403 | 7,7 |

Each uses low-interleaved, high-interleaved and first-factor-first
orders. On the first five models the checks cover all 512 full operand
strings before oddness/length pins, and all 89 pin maps of size at most
two on the first factor. Four declared pin controls on the two larger
models use each of the three orders. Caps were fixed at 4,096 states,
8,192 transitions, 2,000,000 term visits, 250,000 stored terms,
8,000,000 logical stored bits, and depth 32; no cap was raised.

All 21 main counts and 12 selected-pin counts complete and match literal
integer products. The 84 additional nonempty small-pin counter calls
also match. Eight explicit resource controls return inconclusive, and
three malformed pin inputs are rejected. The saved result binds both
producer and inherited carry-source hashes.

The main computations use 1,362 distinct states and 2,612 transitions.
They have **zero nonterminal cache hits**, including zero positive
nonterminal hits. The observed sharing is only of constant acceptance
or rejection states; no nonconstant suffix-sharing gain is established.
Restriction still rejects branches before all operand bits are fixed.

| N | Low-order states / transitions | High-order states / transitions | First-factor-first states / transitions |
|---:|:---|:---|:---|
| 2491 | 90 / 174 | 179 / 348 | 146 / 286 |
| 10403 | 138 / 266 | 378 / 744 | 320 / 632 |

For comparison, the full binary operand trees would use 510 and 2,046
transitions. But the multiplication-specific first-factor baseline needs
only 16 and 32 trial divisions, respectively. The counter is not claimed
to outperform that baseline. These are finite working diagnostics, not
evidence for a uniform expected state bound or a universal obstruction.

Reproduce the bounded suite with:

    python3 code/carry_window_counter.py

The complete records are in
[carry-window-checks.json](../code/results/carry-window-checks.json).
