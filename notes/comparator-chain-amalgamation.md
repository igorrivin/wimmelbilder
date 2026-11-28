# Comparator chains form an exactly closed tensor family

This is a repeated amalgamation identity for the comparator marginal from
[the carry-prefix construction](carry-prefix-amalgamation.md). It proves
polynomial work for a specified family of joined tensors. Membership in
this family must be acquired; it is not a replacement for arbitrary
coupled carry constraints.

## 1. The closed family

Work over F2. Let Q=2^k, and index both retained word variables by
0,…,Q−1. For 0≤a<Q define

$$
 H_a(u,w)=[u\le w][(w-u)\mathbin{\&}a=0].
$$

Here & is the bitwise intersection of two nonnegative integers, evaluated
only when w≥u. If matrix multiplication means summing one shared word,
then

$$
 \boxed{H_aH_b=H_{(a+b+1)\bmod Q}},\qquad H_{Q-1}=I.
$$

Thus a supplied typed descriptor is just (k,a), and joining two such
descriptors takes O(k) bit work. Arbitrarily many consecutive joins remain
in the same family. This is stronger than keeping each individual
comparator compact: the joined boundary is compact as well.

## 2. Proof by a nilpotent shift

Let S have entry one at (u,u+1) and zero elsewhere. Then S^Q=0 and

$$
 G=I+S+\cdots+S^{Q-1}=(I+S)^{-1},\qquad G(u,w)=[u\le w].
$$

In characteristic two, repeated squaring gives (I+S)^Q=I+S^Q=I.
Consequently G^Q=I. The k-bit expansion of Q−1−a is the complement
of the k-bit expansion of a, hence

$$
 G^{a+1}=(I+S)^{Q-1-a}
       =\prod_{i:a_i=0}(I+S^{2^i}).
$$

Each subset of those powers contributes a distinct binary exponent d.
Its coefficient is one exactly when d&a=0. The entry (u,w) is therefore
H_a(u,w). Multiplying powers of G and reducing the exponent modulo Q
proves the boxed identity, including the wraparound case and k=0.

Equivalently, a chain of ℓ≥1 comparators has

$$
 (G^\ell)(u,w)
  =[u\le w]\binom{w-u+\ell-1}{\ell-1}\pmod2
  =H_{(\ell-1)\bmod Q}(u,w).
$$

The binomial coefficient counts weakly increasing internal words, or
weak compositions of w−u into ℓ increments. The shift proof establishes
its parity identity directly; no unproved distributional assumption is
used. A huge supplied length can be reduced modulo Q without expanding
its chain. If the chain is supplied as ℓ separate constraints, acquiring
those constraints still costs at least ℓ operations.

## 3. Two-state tensor and actual work

The displayed word-length cost bounds assume k≥1. At k=0 the unique
word gives the scalar identity, with constant descriptor work per node;
replace k by k+1 for a uniform bound including that case.

Scan bits from least significant to most significant. Let b_i∈{0,1}
be the subtraction borrow, with b_0=b_k=0. At position i require a bit
d_i∈{0,1} satisfying

$$
             w_i+2b_{i+1}=u_i+b_i+d_i,\qquad a_i d_i=0.
$$

For supplied u_i,w_i,b_i, both d_i and b_(i+1) are unique. Define the
local 0/1 tensor R_(a_i)(u_i,w_i,b_i,b_(i+1)) by this condition,
summing the uniquely determined d_i. Multiplying the local tensors and
summing the borrow states gives H_a. The final borrow enforces u≤w;
the second condition enforces the difference mask. Each boundary word
pair has at most one surviving state path, so there is no unrecorded
multiplicity or cancellation.

There are k local tensors, 16 entries each, and bond dimension two.
Acquiring them from the typed label costs O(k) bit work. Adding two
k-bit labels, truncating to k bits and reconstructing the result has
O(k) bit work and O(k) storage. A full supplied ℓ-leaf chain therefore
has an O(kℓ) acquisition-and-join bound, with endpoints retained.
Evaluating the acquired boundary on two supplied words is O(k).

The implementation uses byte extraction for the long operand bit
streams. Repeated shifts of a k-bit Python integer must not silently be
charged as constant-time bit access. The independent large controls do
use a simple shifting reference loop, and their timing includes that
additional reference work.

## 4. Scope of an arithmetic replacement

The internal word summed at a join must have no unconsumed incidence
outside the joined block. Endpoint words remain retained, with their
original identities. In particular an isolated carry marginal
[v≥u] cannot be substituted into a full carry chain while its eliminated
accumulator is still coupled to a preceding constraint.

The compiler can preserve a comparator-chain label once a valid local
certificate establishes it. Detecting the same relation inside an
arbitrary affine XOR list is a different operation, with a separate
cost. No such general recognizer is claimed here.

This family answers one limited averaging question more strongly than
required: its repeated joins already have deterministic polynomial cost,
so no rare-branch compensation is necessary within the family. The next
arithmetic task is to obtain a public decomposition into a controlled
number of these blocks and a controlled residual coupling, or prove an
expected-cost bound for acquiring such a decomposition.

## 5. Recorded controls

[The implementation](../code/comparator_chain_tensor.py) and
[independent matrix controls](../code/check_comparator_chain_tensor.py)
are bound by hashes in
[the result](../code/results/comparator-chain-tensor-controls.json).
For widths k=0,…,4 the controls check 67 matrix powers, every one of 341
pairwise descriptor joins, 4,681 tensor entries and 9,703 binomial
parities. The matrix products use ordinary finite F2 multiplication.

At each actual word width 2048 and 4096, four predetermined masks give
16 label joins and 196 boundary evaluations. All checks pass. Recorded
wall times, including the scalar reference calculations, are about
1.58 and 2.83 seconds. These are large **retained-word descriptor**
controls; they do not factor a 2048- or 4096-bit integer or enumerate the
corresponding full matrix convolution. The general closure claim is
proved above, not inferred from these finite outcomes.


## 6. Closure under parallel amalgamation as well

There is a second exact operation on the same descriptors. Pointwise
multiplication, corresponding to identifying both terminals of two
blocks with disjoint private interiors, gives

$$
                H_a(u,w)H_b(u,w)=H_{a\,\mathrm{OR}\,b}(u,w).
$$

Indeed a nonnegative difference avoids both masks exactly when it avoids
their bitwise union. The common order indicator is idempotent. The
coordinate mask identity and its semiring indicator product are checked
in [ComparatorBorrow](../formalization/Wimmelbilder/ComparatorBorrow.lean).
That module also checks the subtraction step, its unique extension and
the supplied-row telescope; the series matrix identity above is an
ordinary proof.

Consequently every **supplied two-terminal directed series-parallel
decomposition** of H-labeled edges reduces to a single H label. At a
series node add the labels plus one modulo Q; at a parallel node take
their bitwise union. Each recursive occurrence has fresh private
vertices, with only the indicated terminals identified. Induction on
the decomposition proves the boundary identity, with no vertex count or
assignment enumeration. With I edges, the explicit binary decomposition
has 2I−1 nodes and O(kI) label acquisition/join bit work, plus graph-index
bookkeeping. The output remains a width-two tensor. The decomposition
is part of the supplied certificate; arbitrary graph recognition or
conversion of arithmetic blocks is not included for free.

[The new network compiler](../code/comparator_network_tensor.py) preserves
the frozen chain implementation. Its
[control record](../code/results/comparator-network-tensor-controls.json)
checks 28 literal finite graphs at widths 0,…,3: 73,359 full assignments,
595 boundary values and 4,369 parallel-product entries. Two supplied
1024-edge decompositions at word widths 2048 and 4096 each collapse to
two-state outputs after 682 series and 341 parallel operations. Their
acquisition/descriptor checks took about 0.035 and 0.071 seconds. These
are representations of the declared graphs, with small supplied masks;
full large-domain graph sums are justified by the proof, not enumerated
in those controls. The final compiler uses explicit postorder storage and
also passes a depth-2500 decomposition control. One earlier development
pass checked the recursive version; the recorded final pass follows the
change that removes dependence on Python’s recursion limit. No general carry block or factor count is asserted.

[A bounded set of internal pins](comparator-chain-pins.md) has a different
closure: split a comparator chain at its h queried internal word
positions, then stack h+1 borrow chains. The bond dimension is at most
2^(h+1), hence at most eight for two unary pins. That exact construction
preserves endpoints and all permitted pin incidences, with explicitly
charged local tensor acquisition; its implementation is a next step.
