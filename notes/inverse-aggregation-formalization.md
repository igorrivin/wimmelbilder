# Checked inverse-map aggregation identities

Two new Lean modules check exact algebraic mechanisms for the
[inverse-interval interface](inverse-interval-parity-path.md): orbit
pairing on a finite set, and affine inversion on a square-zero chart.
They preserve the masks and parameters appearing in their statements.
Neither module acquires a general inverse-interval count or a bounded
number of charts.

## 1. Pairing an inverse-image intersection

Let S be any finite set, and let g be an involution on the ambient type.
Then

$$
 \#\{a\in S:g(a)\in S\}\equiv
                    \#\{a\in S:g(a)=a\}\pmod2.
$$

S need not be invariant under g. The subset
T={a in S : g(a) in S} is invariant. Partition T into its fixed points
and nonfixed points; the latter form disjoint two-element orbits.
The fixed points of T are exactly the fixed points that lie in S.
[InverseInvolutionParity](../formalization/Wimmelbilder/InverseInvolutionParity.lean)
checks the invariant-set lemma and this arbitrary-set intersection
corollary, with the parity equality expressed in ZMod 2.

In a supplied commutative group put

$$
                           g(a)=t a^{-1}.
$$

The module proves both g(g(a))=a and

$$
                           g(a)=a\quad\Longleftrightarrow\quad a^2=t.
$$

It follows that the intersection parity is the parity of the square
roots of t that remain inside the same supplied S. For a scaled target
set uS and a target N, the explicitly checked form is

$$
 \#\{a\in S:Na^{-1}\in uS\}\equiv
                  \#\{a\in S:a^2=u^{-1}N\}\pmod2.
$$

Here u, N, and every element of S belong to the group. For an
application modulo 2^m, one may take the group of units; in particular
odd N and odd u are required for this instance. Residue representatives,
square-root acquisition, and membership tests on those representatives
are separate arithmetic operations.

The theorem is not an identity for arbitrary unrelated source and
target intervals. Its two masks must be the same finite set after the
specified scaling. Additional restrictions can be included by changing
S, but both appearances must then use that same changed set. Counting
all roots and forgetting whether they lie in S would be incorrect.

## 2. An exact square-zero inverse chart

Let R be a commutative ring, x an explicitly supplied unit, and d an
element satisfying d²=0. The checked multiplication identity is

$$
                    (x+d)(x^{-1}-x^{-2}d)=1.
$$

[SquareZeroInverse](../formalization/Wimmelbilder/SquareZeroInverse.lean)
uses it to construct a unit whose value is x+d and whose inverse is
exactly x^(-1)−x^(-2)d. Thus invertibility of the perturbation is
proved, rather than assumed. The module also proves the same formula
for any independently supplied unit with value x+d, by uniqueness of
its inverse.

If q²=0, then (qt)²=0 for every t in R. The checked chart formula is

$$
                 N(x+qt)^{-1}=Nx^{-1}-(Nq x^{-2})t.
$$

The same t is retained on both sides; this is exact in R, with no
approximation or remainder. The scalar N need not be a unit for this
ring identity. A restriction on the original x+qt remains a restriction
on that same chart assignment.

For R=Z/2^m Z and q=2^s, the ordinary divisibility condition 2s≥m
ensures q²=0. An odd base x supplies a unit, so the inverse is affine
on that residue chart. Deriving these hypotheses from the chosen
integers, selecting canonical representatives, and proving a chart
partition or parameter range are not new Lean theorems in this module.
In particular, one cheap chart does not bound the number of charts
needed for an arbitrary interval.

## 3. Formal scope and checks

`InverseInvolutionParity` imports the existing finite-pairing foundation
`AffineFiberParity`. It checks the finite intersection, involution,
fixed-square and scaled-target statements. `SquareZeroInverse` uses
cached unit-group and ring-normalization imports and checks the explicit
unit construction and affine inverse formula.

Both modules are registered in the pinned checker and umbrella. Printed
axioms are at most `propext`, `Classical.choice`, and `Quot.sound`; there
are no custom axioms, `sorry`, or `native_decide`. No numerical experiment
or dependency build belongs to this stage. The finite count and algebra
proofs do not assert a probability law, polynomial root acquisition,
polynomial chart count, or a general factoring algorithm.
