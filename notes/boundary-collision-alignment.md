# All exact interval-union alignments from sparse boundary collisions

Exact multiplicative alignment of two supplied interval unions of odd residues modulo $2^k$ has a deterministic polynomial acquisition procedure for **every cardinality**. It returns a compact description of all aligning scales, including an empty answer, without enumerating the mask points or the unit group.

The construction uses sparse boundary polynomials with **integer coefficients**. Pairwise exponent collisions occur on nested low-bit residue classes. A polynomial-size trie therefore partitions the scale space into regions on which exact cancellation is constant. This is an ordinary constructive theorem; no implementation, numerical call or new Lean registration is reported in this note.

## 1. Inputs and the exact sparse identity

Let $M=2^k$, $P=2^{k-1}$ and $k\ge1$. Represent a physical odd residue by $2j+1$, where $j\in\mathbb Z/P\mathbb Z$. Every unit scale modulo $M$ is uniquely

$$
 c=2u+1,\qquad 0\le u<P,
$$

and its action on odd indices is

$$
                       f_u(j)=(2u+1)j+u\pmod P.
$$

Let $A,B$ be masks supplied as disjoint unions of $r_A,r_B$ nonempty index intervals. Wrapped cyclic intervals can first be split at zero. Reject unequal cardinalities immediately; henceforth let $|A|=|B|$.

For the proof, use their indicator polynomials in

$$
 R=\mathbb Z[X]/(X^P-1),\qquad
 A(X)=\sum_{j\in A}X^j,\quad B(X)=\sum_{j\in B}X^j.
$$

These potentially huge polynomials are never materialized by the algorithm. Their boundaries are sparse:

$$
 D_A=(1-X)A(X),\qquad D_B=(1-X)B(X).
$$

An interval $[l,h)$ contributes $X^l-X^h$; endpoints are reduced modulo $P$, and coincident terms may cancel. Thus the boundaries have at most $2r_A$ and $2r_B$ signed terms.

For each scale parameter $u$, form only the sparse expression

$$
 F_u(X)=(1-X^{2u+1})D_B(X)
       -X^u(1-X)D_A(X^{2u+1}).
$$

**Exact criterion.** Under equal cardinality,

$$
                         f_u(A)=B\quad\Longleftrightarrow\quad F_u=0\text{ in }R.
$$

To prove sufficiency, put $D=B(X)-X^uA(X^{2u+1})$. Multiplication by $X$ is a cyclic shift $T$ of its integer coefficient vector, and

$$
                       F_u=(1-T^{2u+1})(1-T)D.
$$

If this vanishes, $Y=(1-T)D$ is fixed by $T^{2u+1}$. Since $2u+1$ is a unit modulo $P$, that shift has a single orbit, so $Y$ is a constant vector. Its coefficient sum is zero, hence $P$ times that integer constant is zero and $Y=0$. Now $D$ itself is fixed by $T$, so it is constant. Its sum is $|B|-|A|=0$, because $f_u$ is a permutation. Thus $D=0$. Necessity is immediate.

The torsion-free coefficient ring matters. Replacing these integer cancellations by parity arithmetic would invalidate the inference from $P$ times a constant being zero when $P$ is even. This criterion concerns exact set equality, not a parity relaxation.

## 2. Every exponent is affine in the unknown scale

Write $D_A=\sum_p d_pX^p$ and $D_B=\sum_q e_qX^q$. Retain the following signed terms, allowing duplicates:

| Boundary term | Coefficient in $F_u$ | Exponent modulo $P$ |
|---|---:|---|
| $e_qX^q$ | $e_q$ | $q$ |
| $e_qX^q$ | $-e_q$ | $2u+q+1$ |
| $d_pX^p$ | $-d_p$ | $(2p+1)u+p$ |
| $d_pX^p$ | $d_p$ | $(2p+1)u+p+1$ |

There are at most $t=4(r_A+r_B)$ such terms. Write them as

$$
                F_u=\sum_{i=1}^t w_iX^{a_i u+b_i}\pmod{X^P-1},
$$

where the fixed weights are signed integers. With uncombined interval boundaries they are simply $\pm1$. All exponents and affine parameters use $O(k)$ bits after reduction.

For a fixed $u$, this polynomial is zero exactly when the integer weights sum to zero in every class of equal exponents. Thus the only events at which its zero status can change are the pairwise collisions

$$
                   (a_i-a_j)u\equiv b_j-b_i\pmod P.
$$

This includes cancellations among many terms and repeated exponents; no pairing of positive and negative terms is assumed.

## 3. Acquire the complete collision partition

Write $P=2^p$, where $p=k-1$. Each linear congruence $\alpha u\equiv\beta\pmod{2^p}$ is solved exactly as follows.

* If $\alpha\equiv0\pmod{2^p}$, its solution set is all parameters when $\beta\equiv0$, and empty otherwise.
* Otherwise let $d=v_2(\alpha)$, with $0\le d<p$. There is no solution unless $2^d$ divides $\beta$.
* When divisible, division by $2^d$ gives an odd coefficient modulo $2^{p-d}$. One odd inverse yields a unique residue

$$
 u\equiv r\pmod{2^s},\qquad s=p-d.
$$

These nontrivial solution sets are low-bit residue classes, or $2$-adic balls. Two such classes are either disjoint or one contains the other: their intersection is nonempty exactly when the shorter low-bit prefix agrees with the longer one.

There are at most $\binom t2$ nontrivial collision balls. Insert their prefixes into a binary trie, reading bits from least significant to most significant. Include every node on each inserted path. Whenever a node has a continuation in only one direction, include the missing child as a terminal region as well. The leaves then partition the entire parameter set $\mathbb Z/P\mathbb Z$.

At most $O(t^2k)$ nodes and leaves are needed: every input ball contributes at most $p$ path nodes, and completing missing children adds at most one node per existing nonterminal node. This construction does not enumerate $2^p$ words.

On each leaf, every pairwise collision predicate is constant. A collision ball is either an ancestor of that leaf, in which case it contains the whole leaf, or is disjoint from it. A leaf cannot be a proper ancestor of an inserted ball because its path would then have continued. The all/empty collision predicates are already constant.

For a leaf $u\equiv r\pmod{2^s}$, evaluate one representative, for example $u=r$ with all remaining high bits zero. Compute and sort its $t$ exponent residues, and add the integer weights within each equal-exponent group. Accept the whole leaf exactly when every group sum is zero. Since the equality partition is constant there, this decision is exact for every parameter in the leaf.

The union of accepted leaves is precisely the set of all scales satisfying $cA=B$, under $c=2u+1$. If there are no nontrivial collision balls, the root itself is the single leaf. Empty boundaries, complete cancellations and $P=1$ are therefore handled without a special exponential branch. Unequal cardinalities have already been rejected.

## 4. Bit cost and exact access to all accepted scales

Each congruence uses $O(k)$-bit integers, a power-of-two divisibility test and one odd inverse; a coarse schoolbook bound is $O(k^2)$ bit work per pair. Trie paths have length at most $k-1$. Building and storing explicit node prefixes and child references costs $O(t^2k^2)$ bits/work up to ordinary indexing factors.

Evaluating one leaf uses $t$ affine modular evaluations and a deterministic sort of $t$ $O(k)$-bit exponents. Including weight sums, this costs

$$
                         O(tk^2+tk\log(t+2))
$$

schoolbook bit work. There are $O(t^2k)$ leaves. For canonical nonempty disjoint interval inputs, $r_A+r_B\le2P$ and therefore $\log(t+2)=O(k+1)$. A conservative overall bound is

$$
               O\big((t+1)^3(k+1)^3\big)\text{ bit work},
 \qquad O\big((t+1)^2(k+1)^2\big)\text{ stored bits}.
$$

The space bound processes one leaf's sorted term list at a time and retains the trie and leaf decisions. It does not store a dense $P$-coefficient polynomial. A verifier can reconstruct each collision ball and each leaf's grouped sum from the supplied masks; a fully expanded transcript of every group would be a separate, still polynomial, storage choice. No hash-table constant-time assumption is needed.

An accepted leaf of depth $s$ contains exactly $2^{p-s}$ parameters. Since leaves are disjoint, summing these weights gives the exact number of aligning scales with $O(k)$-bit arithmetic. If the count is nonzero, any accepted leaf's representative supplies an alignment immediately.

Rank and unrank may use a declared leaf order followed by ordinary order of the free high bits. If numerical order of $u$ is preferred, the number of accepted parameters below $x$ is the sum over accepted leaves of

$$
 \max\!\left(0,\min\!\left(2^{p-s},
           \left\lceil\frac{x-r}{2^s}\right\rceil\right)\right).
$$

This gives polynomial rank evaluation and unranking by at most $p$ binary-search steps. Multiplication by two and addition of one preserves the order when converting to canonical unit scales $c$.

Uniform sampling from the accepted set also avoids inverse-density cost. Draw an exact uniform rank below its acquired cardinality and unrank it. Rejection from the next larger power-of-two rank range has acceptance at least one half, independently of how rare the accepted scales were among all $P$ units. An empty set is reported directly. This is a consequence of acquiring the whole matching set, not an assumption about a favorable seed distribution.

## 5. Scope relative to the other alignment constructions

For nondegenerate single intervals, [the four-scale classification](interval-scale-classification.md) remains a much cheaper complete procedure. For odd-cardinality unions, [product-based decoding](odd-mask-product-alignment.md) remains a valid independent construction and also supplies huge-mask products for other uses. The boundary-collision construction extends exact alignment acquisition to even cardinalities and returns all scales compactly.

This does not solve an arbitrary inverse-rectangle query: two supplied masks can have no exact scale alignment. Nor does it prove that the unresolved factor-prefix expressions contain enough useful aligned pieces, or that peeling partial root blocks leaves polynomial total work. Once a matched scale is acquired, the existing masked-root parity identity applies, but selecting and contracting sufficiently useful relations remains a separate mathematical target.

The special modulus is essential to the simple partition proof. Linear congruence solution sets modulo powers of two form a laminar low-bit family. No corresponding polynomial-size arrangement bound for arbitrary composite moduli is asserted here.
