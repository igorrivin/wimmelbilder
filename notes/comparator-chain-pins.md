# Comparator chains with pinned internal words

The comparator family has an exact compact closure even though its affine
XOR profile can be exponentially large. A bounded number of internal
word queries does not destroy that closure: it changes one borrow chain
into a bounded stack of borrow chains. The construction below preserves
the endpoint function and charges acquisition of the new local tensors.
It is an ordinary theorem, not a reported pinned implementation run.

## 1. The unpinned segment interface

Let Q=2^k and work over F₂. For k-bit words define

$$
 H_a(u,w)=[u\le w][((w-u)\mathbin{\&}a)=0],\qquad 0\le a<Q.
$$

The [unpinned closure](comparator-chain-amalgamation.md) is

$$
            H_aH_b=H_{(a+b+1)\bmod Q},\qquad H_{Q-1}=I.
$$

In particular the ordinary nondecreasing comparator G=H_0 satisfies
G^ell=H_((ell−1) mod Q). Segment length may be represented in binary.
Using that description presumes that the complete segment is certified
to be the stated chain; it does not excuse acquiring unrelated source
constraints or silently dropping outside factors.

For one segment, write u_j,w_j for its endpoint bits and use borrow
states b_0,…,b_k with b_0=b_k=0. The local relation is

$$
                   w_j+2b_{j+1}=u_j+b_j+d_j,
                  \qquad a_jd_j=0,
$$

where b_j,b_(j+1),d_j are bits. For given u_j,w_j,b_j, the outputs are
unique:

$$
 \begin{aligned}
 d_j&=w_j\mathbin\oplus u_j\mathbin\oplus b_j,\\
 b_{j+1}&=(\neg w_j\wedge(u_j\vee b_j))\vee(u_j\wedge b_j).
 \end{aligned}
$$

The natural telescope is

$$
              w+2^kb_k=u+d+b_0.
$$

Therefore the zero endpoint states impose w=u+d and nonnegative
difference. The mask constraints impose d & a=0. Conversely ordinary
binary subtraction supplies the unique path and difference bits whenever
the segment kernel is one. Each bit gives a zero/one tensor with two
endpoint-bit indices and two borrow indices, at most 16 entries. Its
bond dimension is two.

[ComparatorBorrow](../formalization/Wimmelbilder/ComparatorBorrow.lean)
checks the bit step and its uniqueness, the supplied-row telescope, zero
endpoint identity, and final-borrow comparison under a bounded difference
word. It also checks the exact parallel product for supplied Boolean
mask coordinates. It does not formalize the binomial/series matrix
closure or the multi-segment tensor construction below.

## 2. Split only at queried internal word positions

Start with a chain of ell≥1 G kernels and pins of the form

$$
                     (x_t)_j=\epsilon,
        \qquad 0\le t\le\ell,\quad 0\le j<k.
$$

Contradictory duplicate pins give the zero function immediately;
identical duplicates are retained once. Pins at endpoints remain endpoint
restrictions. Let t_1<⋯<t_h be the distinct strictly internal word
positions that receive at least one pin, and put t_0=0,t_(h+1)=ell.
Different bits pinned in the same word do not create extra segments.
Set r=h+1 and

$$
                     a_s=(t_{s+1}-t_s-1)\bmod Q,
                         \qquad 0\le s<r.
$$

The exact pinned endpoint function is

$$
 K(u,w)=\sum_{z_1,\ldots,z_h\in\{0,\ldots,Q-1\}}
       \left(\prod_{s=0}^{r-1}H_{a_s}(z_s,z_{s+1})\right)
       \left(\prod_{\text{internal pins}}[(z_t)_j=\epsilon]\right),
$$

where z_0=u and z_r=w, with the pin-word indices relabelled by their
position in the sorted list. Endpoint pin indicators multiply this
function. This follows by summing all unqueried chain words within each
segment first. The same queried word occurs in both neighboring segment
kernels; it is not replaced by two independent copies.

This identity requires that the eliminated chain words have no other
unconsumed incident factors. Arbitrary outside weights on an internal
word must remain in the contraction and may invalidate this small-state
representation. The stated pins are the permitted extra incidences.

## 3. Sum intermediate word bits locally

Give each of the r segments its own borrow chain. At column j the incoming
and outgoing state vectors are in {0,1}^r. Keep u_j,w_j as retained local
indices, and sum the h intermediate bits (z_1)_j,…,(z_h)_j within that
column, imposing every pin whose bit index is j. Multiply all r segment
constraints on the same assignment of those bits.

The resulting local tensor is

$$
 T_j(u_j,w_j;\beta,\gamma)
  =\sum_{z_{1,j},\ldots,z_{h,j}\in\{0,1\}}
       \prod_{s=0}^{r-1}L_{a_s,j}
          (z_{s,j},z_{s+1,j};\beta_s,\gamma_s)
       \prod_{\text{pins at column }j}[z_{t,j}=\epsilon],
$$

where L is the one-segment borrow tensor. Start with the all-zero borrow
vector and finish at the all-zero vector. Finite distributivity permits
moving the sums over intermediate word bits into their columns: pins are
local to these bits, and the only remaining between-column coupling is
the r-component borrow vector. Thus the contracted chain equals K(u,w)
pointwise, including every parity cancellation caused by multiple
intermediate assignments.

The bond dimension is 2^r=2^(h+1). With at most two unary pins there are
at most two distinct internal pinned words, hence r≤3 and bond dimension
at most eight. Pins on one shared word, or on endpoints, give smaller
bounds. No complete intermediate k-bit word is enumerated.

## 4. Acquisition, evaluation, and retained endpoints

The construction cost is explicit. At a column, enumerate four endpoint
bit pairs, 2^r incoming borrow vectors, and 2^(r−1) internal-bit tuples.
For each assignment compute the r unique outgoing borrow/difference
bits, test their masks and pins, and XOR one tensor entry. This uses
O(r·4^r) elementary Boolean operations per column, up to pin bookkeeping.
A dense local tensor has at most 4·4^r coefficient bits. Hence all local
tensors are acquired in O(k r·4^r) Boolean work and O(k·4^r) coefficient
storage, plus O(kr) mask bits and polynomial index/label overhead.
For fixed h≤2 this is linear in k in coefficient operations; the labels
and address manipulation have their actual O(log k+r) bit costs.

The sorted query positions and segment lengths have O(log(ell+1))-bit
integers. Sorting, duplicate checks, differences and extraction of the
low k mask bits are separately charged polynomial work in that supplied
query data and k. Only h+1 segment parameters are acquired, even if ell
has a compact binary description. There is no unit-cost claim for those
integer operations.

For fixed endpoints u,w, evaluate the acquired chain by propagating a
2^r-entry vector. Dense transfer costs O(k·4^r) F₂ operations and can
stream with O(4^r) coefficient working space. If both endpoint words are
legitimately private, sum their local bit indices into T_j before the
same propagation; unary endpoint pins restrict those local sums. This
also costs O(k r·4^r), including construction, without listing all word
pairs.

If endpoints remain shared with outside constraints, retain the local
u_j,w_j indices instead. The construction still gives an exact compact
tensor for their whole function, but it does not contract those outside
couplings for free. More general endpoint factors can enlarge the width
of the eventual network. This distinguishes an acquired function
representation from an already completed global count.

The zero-width case k=0 has only the word zero and no valid bit query;
the unpinned chain is the scalar identity. Bit-index validation must occur
before the pinned construction.

## 5. Consequence for the representation-size question

Unpinned series joins update one k-bit mask. Parallel products on the
same oriented terminals also remain in the family:

$$
                         H_a(u,w)H_b(u,w)=H_{a\mathbin{\mathrm{OR}}b}(u,w).
$$

The two mask exclusions are exactly exclusion by their union, and the
common comparison indicator is idempotent. `comparator_mask_union` and
`comparator_parallel_product` check this supplied-coordinate interface.
Consequently a supplied directed two-terminal series-parallel network
of these kernels collapses by label updates, provided child internal
variables are disjoint and every identified internal terminal is truly
private. Series uses addition modulo Q; parallel uses bitwise OR.
The label arithmetic is O(k) per operation, besides acquiring and
validating the network description. Reversing an edge or identifying
extra internal words is outside this closure statement.

A constant number of queried internal word positions along a chain
instead yields a constant number of stacked borrow states. These are deterministic closure theorems for a supplied
family, so no favorable-cut probability is needed to keep its descriptors
small. They give a concrete example of tensor amalgamation doing more
than controlling overlap ranks in an expanded affine XOR list.

They are not a theorem that arbitrary carry blocks or arbitrary joins of
prefix predicates stay in this family. The relevant acquisition question
is whether the arithmetic block has this chain interface, with the
required internal privacy and query incidences. The current results do
not install a new profile cap, alter the frozen random-tree experiment,
or imply a polynomial factoring algorithm.
