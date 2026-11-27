# Shared modular constraints and the tensorCSP implementation

This review pins
[`igorrivin/tensorcsp-modern`](https://github.com/igorrivin/tensorcsp-modern/tree/b07871ddc7187af57d8f7974b554be7a472f8f3d)
at commit `b07871ddc7187af57d8f7974b554be7a472f8f3d`.
The inspected files are its README, `tensorcsp_modern.py`,
`grut_modern.py`, and the small contraction tests. No source in that
repository was changed.

The useful idea is to preserve the common assignment while using several
small modular constraints and to search for a favorable elimination order.
The code supplies a framework for representing the shared variables and
trying orders. It does not supply a theorem that the resulting intermediate
tensors for multiplication have polynomial size.

## 1. What the pinned implementation does

The source creates dense COPY tensors of shape \(q^d\) and dense gate
truth tables of the same local shape. Its parameter `q` is the **domain
size**, not the coefficient characteristic or a directive to reduce counts
modulo \(q\). The default gates use Boolean bit masks; other domain
semantics require appropriate custom gate tables.
See [`var_tensor` and `clause_tensor`][tables].

The important exact representation is an incident-bond label list together
with each tensor. [`attr_contract`][contract] finds the labels common to two
tensors and sums over those same indices, using NumPy or `opt_einsum`.
This is the right operation for shared-assignment constraints. Disjoint
networks instead multiply independent counts.

[`grut_modern.py`][ordering] supplies greedy and separator-based ordering
heuristics. The greedy score uses graph degrees; it is not a proved
polynomial-width ordering for arithmetic networks. The referenced primary
paper likewise presents tensor encodings and graph-based contraction
heuristics for counting problems, rather than a general polynomial-time
counting theorem. See Kourtis, Chamon, Mucciolo and Ruckenstein,
[“Fast counting with tensor networks”](https://arxiv.org/abs/1805.00475v2).

There is no coefficient-ring CRT engine, symbolic residue-state compiler,
or exact tensor-rank compression in these two inspected core files.
Changing the NumPy dtype or the local domain size is not such a compiler.

## 2. Three different operations involving moduli

Let \(\Omega\) be one finite assignment set and let
\(P_j(\omega)\in\{0,1\}\) say that assignment \(\omega\) satisfies
the \(j\)-th arithmetic congruence.

**Shared conjunction.** The required count is

\[
C=\sum_{\omega\in\Omega}\prod_j P_j(\omega).                 \tag{1}
\]

All modular predicates must receive the same factor bits or block digits.
COPY constraints enforce this identification.

**Independent tensor products.** Contracting independent copies of the
assignment space gives instead

\[
\prod_j\left(\sum_{\omega_j\in\Omega}P_j(\omega_j)\right).
                                                                    \tag{2}
\]

It counts tuples of possibly different witnesses. Already on one Boolean
variable, the predicates \([x=0]\) and \([x=1]\) have individual counts
one but joint count zero. An ordinary tensor product does not identify the
assignment variables; the diagonal/COPY connection is essential.

**CRT for a fixed output count.** If one fixed network is contracted over
\(\mathbb Z/q_j\mathbb Z\), its outputs are the residues of the same
integer count. Pairwise coprime coefficient moduli reconstruct that count
modulo \(Q=\prod_jq_j\). A known bound \(0\le C<Q\) makes the answer
unique. This differs from replacing the predicate by a different
arithmetic congruence for each \(j\).

Equivalently, contraction over a product coefficient ring computes the
tuple of component contractions. It does not turn the separate predicate
counts into their intersection count. Even residues modulo two and three
do not determine an arbitrary count modulo four: counts zero and six have
the same first two residues and different residues modulo four.

The literal algebraic tensor product of coefficient rings is different
again: \((\mathbb Z/r)\otimes_{\mathbb Z}(\mathbb Z/s)\) is
\(\mathbb Z/\gcd(r,s)\), and is zero for coprime \(r,s\). CRT uses a
direct product of rings, not this tensor product.

For the proper ordered-factor prefix count of a distinct semiprime, the
count lies in \(\{0,1,2\}\). A cheap exact contraction modulo three
alone would therefore suffice. Modulo four is useful here because of the
specific affine-parity plus even-correction algorithm, not because many
output moduli are information-theoretically necessary. Nested arithmetic
moduli \(2,4,8\) impose only the strongest congruence modulo eight; their
product is not the relevant modulus. In general it is the least common
multiple, which is a product in the pairwise coprime case.

The shared-conjunction and product-ring distinctions are checked in
[`ModularConjunction.lean`](../formalization/Wimmelbilder/ModularConjunction.lean),
including `shared_modular_family_conjunction`,
`shared_modular_solution_filter`, and
`product_ring_contraction_componentwise`. These are finite algebraic
identities, not efficient contraction theorems.

## 3. Exact arithmetic reconstruction and a small example

Suppose \(m_1,\ldots,m_s\) are pairwise coprime. On a **common** pair
of candidate integers \((x,y)\),

\[
\bigwedge_j xy\equiv N\pmod{m_j}
\quad\Longleftrightarrow\quad
xy\equiv N\pmod M,\qquad M=\prod_jm_j.                       \tag{3}
\]

If every candidate satisfies \(|xy-N|<M\), (3) is equivalent to
\(xy=N\). For example, a sufficient bound for
\(1\le x\le X,\ 1\le y\le Y\) is
\(M>\max(N-1,XY-N)\). For two unrestricted \(n\)-bit candidates,
choosing \(M>2^{2n}\) is a simple safe bound. A polynomial number of
small moduli can have such a product, but this bounds the product's
**bit length**, not the number of its residue states.

For the declared small model \(N=77\) and
\(\Omega=\{2,\ldots,15\}^2\), the individual counts for moduli
\(2,3,5,13\) are

\[
49,\quad40,\quad30,\quad14.
\]

Their product is \(823200\). The actual shared-assignment counts after
successively adjoining those moduli are

\[
49,\quad8,\quad2,\quad2.
\]

The final witnesses are \((7,11)\) and \((11,7)\).
Here \(|xy-77|\le148<390\), so the last conjunction has a rigorous
no-aliasing guarantee. The fact that modulus thirty already happens to
give two answers on this small pool is not used as a general guarantee.
The independently implemented bounded checks are in
[`modular_conjunction_probe.py`](../code/modular_conjunction_probe.py) and
its [saved results](../code/results/modular-conjunction-checks.json).

## 4. A precise boundary for dense or single-bond compression

Let \(M\) be a product of distinct primes not dividing \(N\). Testing
those gcds is public and a proper gcd is already a factor. On the unit
residues, define

\[
P_M(x,y)=[xy=N\pmod M].                                     \tag{4}
\]

For every unit \(x\), exactly one unit \(y\) is allowed:
\(y=Nx^{-1}\bmod M\). Thus \(P_M\) is a permutation matrix of order
\(\varphi(M)\), and has rank \(\varphi(M)\) over **every** field.
The CRT identification makes it the tensor product, up to row and column
permutation, of the local matrices \(P_{m_j}\). Their ranks multiply.
For distinct odd prime moduli,

\[
\varphi(M)=\prod_{\ell\mid M}(\ell-1)\ge\sqrt M.             \tag{5}
\]

Consequently a factorization of this full matrix through one ordinary
bond over a field needs at least \(\varphi(M)\) bond states. The same
obstruction applies to a factorization through free modules modulo four
by reducing it modulo two. This concerns the full unit-residue matrix and
the all-\(x\) versus all-\(y\) cut, not every possible tensor layout or
an arbitrary interval-restricted submatrix.

The inverse permutation is nevertheless succinctly evaluable: a single
entry, or its allowed column for a given row, can be obtained using the
extended Euclidean algorithm. Thus (5) is not a lower bound on succinct
descriptions or on factoring. The useful open representation problem is
to support **exact interval filtering and summation** on this succinct
permutation without expanding all its rows.

For example, choose \(M\) above both the product-error bound and the
upper endpoints of the candidate factor intervals. The desired
factor-prefix count is then the number of unit residues \(x\) in the
chosen integer interval for which the least residue
\(Nx^{-1}\bmod M\) lies in the permitted \(y\)-interval, with the trivial
endpoints excluded. The endpoint bound prevents multiple integer lifts
of a residue; without it those lifts must be counted explicitly. Choosing small
prime factors for \(M\) makes point evaluation easy; it does not yet
make this rectangle count easy. A representation closed under that
filtering operation would be substantive progress.

## 5. A constructive shared-digit residue network

There is a useful polynomial-size **encoding** to try before any dense
product-residue tensor is formed. Write each candidate in base
\(B=2^b\), using \(h=\lceil n/b\rceil\) blocks. For each arithmetic
modulus, a most-significant-digit accumulator has the deterministic
transition

\[
r_{j,t+1}=B r_{j,t}+d_t\pmod{m_j}.                          \tag{6}
\]

All tracks use the same block digit \(d_t\). One transition has
\(B m_j\) nonzero entries, rather than the \(B m_j^2\) entries of its
dense three-leg table. There are two such accumulator systems, one for
each factor, and a final multiplication predicate for each modulus.
Ordinary finite-state comparison tracks impose the integer intervals.

With \(B\), every \(m_j\), and the number of moduli polynomial in
\(n\), this construction has polynomially many explicit sparse entries.
Even dense local transitions cost only
\(O(hB\sum_jm_j^2)\) entries. It therefore gives a concrete input for
the repository's ordering proposals without first materializing an
\(M\)-dimensional residue leg.

High-degree COPY tensors must also be split. A tree of ternary COPY
tensors enforces the same boundary equality with unique internal labels,
so it preserves the count and needs only linearly many nodes. This
matters because the pinned `var_tensor` directly allocates \(q^d\)
entries for degree \(d\). Splitting COPY avoids this particular local
allocation; it does not guarantee small intermediate contractions.

A straightforward cut across all residue tracks still has \(M\)
possible states for one factor, or \(M^2\) for both. Likewise, a
digit-source block has only \(B\) possible shared residue tuples, but
successive blocks can generate many more accumulator states. The useful
question is whether the chosen elimination order or symbolic state
representation preserves only polynomially many **distinct continuation
states**, with polynomial-time joins and interval restrictions. A small
local alphabet alone does not establish that property.

Carry bounds clarify another possible block strategy. For two \(h\)-digit
base-\(B\) operands, a schoolbook column has

\[
c_t+\sum_{i+j=t}a_i b_j=n_t+B c_{t+1},
\qquad 0\le c_t\le h(B-1).                                \tag{7}
\]

The bound follows inductively from at most \(h\) products of size
\((B-1)^2\). Thus \(B=\operatorname{poly}(n)\) keeps individual carry
alphabets polynomial. Small modular constraints can encode each bounded
column equation exactly. The unresolved part is the repeated use of old
operand digits in different columns; the carry bound alone does not
remove those correlations.

## 6. Exact arithmetic and implementation prerequisites

The code is useful as an ordering prototype, but the inspected revision
needs a few explicit safeguards before serving as an exact counting
backend for this project.

* **Retain disconnected scalar components.** In a bounded direct check,
  `contract_tensor_network(cnf_tngraph([[1,2],[3,4]]))` returns three,
  whereas the two independent OR clauses have \(3\cdot3=9\)
  assignments. The final cleanup in [`contract_greedy`][isolated] removes
  all but one isolated scalar instead of multiplying them. One OR clause
  and the connected repeated clause `[[1,2],[1,2]]` both return their
  correct count three. No large network was used for this check.
* **Measure surviving bonds, not just simple-graph degree.** The source
  graph is a simple `nx.Graph`. After a merge, several distinct surviving
  tensor bond labels can lead to the same graph neighbor. The attribute
  contraction retains those labels, while the simple graph merges the
  adjacency. Its degree history can therefore understate tensor arity.
  Record actual tensor shapes, common bond labels and proposed output
  sizes before allocating an intermediate tensor.
* **Use a specified exact coefficient backend.** Floating point is not
  an exact modulo-four count. Unsigned word arithmetic can legitimately
  preserve reduction modulo four, because \(4\mid2^w\), if every
  operation is proved to be arithmetic in \(\mathbb Z/2^w\mathbb Z\).
  That argument does not cover arbitrary odd moduli. An explicit modular
  backend must control reductions and intermediate accumulation bounds;
  simply reducing an already overflowed ordinary-integer answer modulo
  an unrelated prime is insufficient.

These are bounded source-audit findings, not claims about the underlying
tensor-network identities. The source check used NumPy 2.4.4 and
NetworkX 3.6.1, with the pinned repository left unchanged.

## 7. What can be used now

The concrete reuse is: generate a shared-digit residue network, split
high-degree COPY nodes, obtain candidate orders from the graph routines,
and execute only orders whose actual tensor sizes and exact arithmetic
fit declared caps. Completed small contractions can be compared with
literal assignment counts. This is a testable compiler path; no
polynomial bound on its multiplication instances is currently supplied.

A second exact route is the already implemented
[affine-parity compiler](affine-gauge-compiler.md) and
[`affine_mod4_contraction.py`](../code/affine_mod4_contraction.py).
Successful residue blocks or fused patches may be passed to that backend
when their parity tables are affine, using the actual modulo-four tables.
The fixed AND/COPY obstruction means that this test must be applied to the
chosen representation, not assumed for a standard multiplier.

For completeness, a fixed modulus \(2^k\) admits a related finite
expansion: after writing each tensor as its zero-one parity lift plus an
even correction, only subsets of at most \(k-1\) correction positions
survive. With fixed \(k\), bounded arity and affine parity supports,
enumerating those subsets and their local assignments is polynomial.
The exponent of that algorithm depends on \(k\); allowing \(k\) to
grow is not automatically polynomial. Several modular reductions do not
remove this precision or state-size accounting.

[tables]: https://github.com/igorrivin/tensorcsp-modern/blob/b07871ddc7187af57d8f7974b554be7a472f8f3d/tensorcsp_modern.py#L47-L86
[contract]: https://github.com/igorrivin/tensorcsp-modern/blob/b07871ddc7187af57d8f7974b554be7a472f8f3d/tensorcsp_modern.py#L300-L347
[ordering]: https://github.com/igorrivin/tensorcsp-modern/blob/b07871ddc7187af57d8f7974b554be7a472f8f3d/grut_modern.py#L257-L296
[isolated]: https://github.com/igorrivin/tensorcsp-modern/blob/b07871ddc7187af57d8f7974b554be7a472f8f3d/grut_modern.py#L439-L443
