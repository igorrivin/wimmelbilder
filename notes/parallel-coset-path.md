# Parallel affine cosets: exact merging and the next sharing target

The next sharing goal is to combine affine branches without discarding
shared operand or carry information. The new
[parallel-coset compiler](../code/parallel_coset_compiler.py) merges two
explicit parallel branches exactly. A stronger implicit-bundle identity
below can combine an exponentially indexed family before generating
its children, when its common matrix and affine selector dependence
are acquired symbolically.

This note proves the operations and their distinct acquisition costs.
The declared scaling comparison below gives two additional completed
counts, while every tested operand width of at least eight still hits a
cap. The next target is an acquired implicit bundle, not a claim that
explicit merging already controls arithmetic scaling.

## 1. The parent equations and unchanged weight

Let $A$ be a full-row-rank binary matrix with $r$ rows, and let $b,c$ be
distinct syndrome vectors. The nonempty affine cosets
\[
                     S_b=\{x:Ax=b\},\qquad S_c=\{x:Ax=c\}
\]
are disjoint and have the same direction. Put $\delta=b+c$, and choose
$k$ with $\delta_k=1$. From the augmented rows for $Ax=b$, discard row
$k$ and replace each other row by
\[
                    (A_i,b_i)+\delta_i(A_k,b_k).          \qquad (1)
\]
The resulting parent condition says
\[
              (Ax+b)_i=\delta_i(Ax+b)_k\quad(i\ne k).
\]
The selected coordinate already has this property, since $\delta_k=1$.
Thus $Ax+b=\lambda\delta$ with $\lambda\in\mathbb F_2$, which is
exactly $Ax=b$ or $Ax=c$. Conversely either child satisfies all parent
rows. Therefore the parent is precisely their union, not its merely
sound affine hull with additional points.

The new coefficient rows are independent: a dependence among them
would be a dependence among the original independent rows, and the
coefficients at indices other than $k$ recover every coefficient of
that dependence. The parent has rank $r-1$ and twice either child's
cardinality.

For the same positive weight $w$,
\[
                     w[S_b]+w[S_c]=w[S_b\cup S_c].       \qquad (2)
\]
The parent's weight stays $w$, not $2w$. Unequal weights cannot be
replaced by one constant-weight parent. The first implementation only
uses equal positive integral weights; it does not introduce a residual
weighted-child extension.

[ParallelCosetMerge](../formalization/Wimmelbilder/ParallelCosetMerge.lean)
checks the syndrome membership equivalence, child disjointness and
exact natural-weight identity, including pullback through a supplied
syndrome map. Full row rank, canonicalization, acquisition and compiler
cost are ordinary arguments here. The syndrome identity itself does
not require surjectivity.

## 2. Canonical grouping and a deterministic streaming policy

The inherited normalization stores a consistent affine support in a
fixed reduced row echelon convention. Remove the constant bit from each
augmented row. The resulting ordered coefficient-row tuple is a
canonical key for its direction. Group only terms with the same
coefficient-row tuple and the same positive weight.

The prototype processes a declared input stream as follows:

1. If the incoming support is identical to a resident support, remove
   that resident and add its weight to the incoming weight.
2. Otherwise, if a resident has the same direction and weight, remove
   it and construct the parent by (1).
3. Reinsert the resulting term through the same checks, since its new
   weight or larger support may permit another exact merge.
4. Store it only when neither rule applies.

There is at most one resident per direction/weight group. An identical
support is handled before a merely parallel one. Group records must be
updated when a coefficient changes, not left under their old weight.
All resulting lists preserve the same weighted function at every
surviving assignment, so any later factor on those variables can still
be multiplied correctly.

A completed merge reduces the number of active terms by one. For an
input stream of $R\ge1$ nonzero terms there are at most $R-1$ successful
binary merges, counting identical-support merges too. There is no need
to search all pairs: any two distinct cosets in an eligible group merge.
One parent uses $O(V^2)$ row construction and at most $O(V^3)$ binary
scalar operations for ordinary dense canonicalization on $V$ variables.
With deterministic ordered maps or tries, coefficient and key length
$O(V^2+B)$, and full index work charged, coalescing an explicit list has
an upper bound of the form
\[
              \widetilde O\bigl(R(V^3+M(B)+B)\bigr).     \qquad (3)
\]
Here $B$ bounds coefficient precision and $M(B)$ is integer multiplication
cost. Current coefficients are positive integers; adding identical
supports is the coefficient operation actually needed by this merger.
Resident descriptor storage is $O(R(V^2+B))$ bits plus indices and
scratch. A streaming join still pays for every term product it generates
before calling the merger.

The Python prototype uses dictionaries and separately charged key/row
proxies; (3) is not a claim that a hash operation has worst-case constant
bit cost. Its step counter is the declared ledger, not a machine clock.
The retained-list cap is applied after exact reductions and before final
insertion. The incoming term, parent scratch and other factor lists are
additional storage, so that cap is not a physical memory bound. A cap
during a parent construction aborts the count; an unfinished local
merge is not exported as a completed message. All attempted/charged work
and earlier completed trace entries remain reported.

## 3. Exact merging is not a canonical minimum representation

The rule is nonconfluent. Interpret integers $0,\ldots,7$ as vectors in
$\mathbb F_2^3$, and give the six points $\{0,1,2,3,4,5\}$ weight one.
Merging $\{0,1\}$ and $\{2,3\}$ first produces the plane
$\{0,1,2,3\}$, with the remaining line $\{4,5\}$: two pieces.
Another pairing produces
\[
                 \{0,4\},\qquad\{1,3\},\qquad\{2,5\}.
\]
Their respective direction vectors are $4,2,7$, so these three lines
are pairwise nonparallel and no further merge is available. Both
terminal descriptions are exact, but their sizes differ.

Therefore a merge-stable result is not a smallest affine cover. Input
stream order, canonicalization convention and reinsertion policy must
be fixed before comparing costs. A source orientation or elimination
order can change the opportunities for later merges. No monotonic
runtime improvement over the old compiler follows just from adding
this sound operation.

## 4. Why the operation matters, and what positive covers still cannot do

Consider one AND relation $z=ab$ with cut $a$. Its two affine pieces are
\[
                   [a=0,z=0]+[a=1,z=b].
\]
If $z$ is genuinely private, summing it gives $[a=0]+[a=1]$. These are
equal-weight parallel cosets and now merge to the constant one, while
both operand inputs remain available to other factors. Identical-key
merging alone retained the two halfspaces and an artificial dependency
on $a$. This is an exact functional elimination with no input-value
enumeration.

The same mechanism applies to a direct full adder when both output bits
are private. Its affine sum equation and rank-two carry pieces have one
output extension per input triple. Summing the carry removes its forcing
row in each branch, leaving the two complementary cut cosets together
with the common sum equation. Merge them, then sum the sum bit, obtaining
one. If an output is still used or pinned elsewhere, its incident
constraints must be consumed before this elimination is legal.

There is also a sharp limit to keeping every gate interface explicit.
The graph of one AND on its three bits has four points and contains no
affine plane: the XOR of its four points is nonzero, whereas the XOR of
an affine plane is zero. Its largest affine subsets therefore have
dimension one. For $m$ disjoint AND graphs, the projection of an affine
subset onto each triple has dimension at most one. The combined
projection is injective, so that subset has dimension at most $m$ and
at most $2^m$ points. The full graph has $4^m$ points.

Every positive affine cover of the full graph consequently requires at
least $2^m$ supports. Each positive term must lie inside the graph;
otherwise a positive value would be assigned to an excluded point. The
cardinality bound then applies even if positive fractional weights and
overlapping supports were allowed. For exact positive integer covers,
nonempty weights are one and supports must also be disjoint.

This is a representation bound before eliminating those interfaces.
It does not prevent the cheap local output elimination just proved,
or any other efficient contraction. It shows why the arithmetic goal
must control live interfaces and legal elimination, rather than only
improve how an exponentially large complete gate graph is partitioned.

## 5. A stronger implicit bundle that avoids generating all children

Parallel merging has a useful family version. Suppose a public block
identity supplies a common matrix $A$, syndrome $b$, positive weight
$w$, and a binary matrix $B$ with $d$ columns such that its exact message
is
\[
                  \sum_{\sigma\in\mathbb F_2^d}
                         w[Ax=b+B\sigma].               \qquad (4)
\]
Let $Q$ be a full-row-rank annihilator with $\ker Q=\mathrm{im}B$.
Every consistent $B\sigma=Ax+b$ has exactly $2^{d-\mathrm{rank}B}$
solutions. Hence (4) equals
\[
             w\,2^{d-\mathrm{rank}B}[Q(Ax+b)=0].        \qquad (5)
\]
Gaussian elimination constructs the parent directly. If $B$ has full
column rank, its weight remains $w$ and the $2^d$ child cosets are
disjoint. There is no need to materialize them when the identity and
its affine dependence on the private selector are already acquired.
The single-pair rule is $d=1$. Dependent columns cannot be treated as
distinct children without multiplicity: when $B=0$, the answer is
$w2^d[Ax=b]$. The coefficient shift creates $d-\mathrm{rank}B$ additional
weight bits, which are charged. No polynomial-in-$\log d$ output-cost
claim is made. The pointwise identity itself does not require $A$ to be
surjective.

Affine restrictions on the private selector can be included before
projection by appending their rows to $B$ and their required values to
the right-hand side. The resulting consistent fibers have the kernel
multiplicity of that augmented map. Arbitrary selector-dependent
weights require a weighted pushforward, not the constant-weight formula.
A private selector pin cannot be recovered afterward from a scalar
that discarded its information.

If $A$ has $m$ rows and $V$ columns, the supplied descriptor consists of
$O(m(V+d))$ binary entries plus the weight. Ordinary Gaussian elimination
and matrix multiplication acquire and canonicalize the parent in
$O((m+V+d)^3+B+d)$ elementary bit work as a conservative bound, where
$B$ bounds the initial weight bits. Input acquisition and the additional
output weight bits are included; proving that an arithmetic block has
this descriptor remains a separate task. This is polynomial in the
explicit descriptor dimensions, rather than in the number $2^d$ of
selector assignments.

[AffineBundleCount](../formalization/Wimmelbilder/AffineBundleCount.lean)
checks the exact fiber-cardinality and equal-natural-weight formula for
a supplied additive map and an exact quotient, including arbitrary
target pullback. The multiplicity is the cardinality of the supplied
map's kernel. The binary rank-nullity formula, Gaussian acquisition and
complexity bound above remain ordinary proofs.

This is a concrete next sharing target for consumed arithmetic blocks:
prove a common direction, affine selector-to-syndrome map and equal
multiplicity from the block equations. If the coefficient matrix or
weight varies with the selector, (5) does not automatically apply.
Shared selector couplings must be included before that selector is
summed; independent copies cannot replace them. An explicit list of
children that happens to satisfy (4) still costs its actual size to
acquire and check.

The current prototype merges already-generated children. It does not
recognize or acquire a general implicit bundle, and its current work
bound cannot omit their generation. An exact multiplication-block rule
establishing (4) before expansion would be progress beyond mere closure.

## 6. Declared scaling and measured limits

The preceding [independent affine audit](rank-two-affine-compiler-audit.md)
checks 45 completed counts and one step-cap exit on the fixed 46-row
suite, versus 44 completions for the phase baseline. That completed
stage establishes the source conversion and weighted-list accounting;
it does not provide a scaling law.

The comparison fixes the eight public inputs from the existing
quadratic-family fixture,
\[
1517,2257,4757,8509,17947,32881,67591,130813,
\]
covering operand widths six through nine, and appends the two constructed
fixture inputs $2053\cdot4093$ and $32771\cdot65521$, at widths twelve
and sixteen. Those new fixture factors are independently trial-certified;
the public compiler receives only the resulting $N$, lengths and pins.
They are declared before inference, not selected after a successful run.
Their factor data may be used by the outer audit, never by compilation,
source selection or acceptance.

For all ten inputs, use the direct LIFO presentation, fixed source cut
zero, both original-variable elimination orders, and pin maps
\[
                    \varnothing,\qquad\{1:1\},
                    \qquad\{1:1,2:1\}.
\]
Compare the frozen affine baseline and the new coalescer on each source:
120 count calls in total. The variable/equation caps are predeclared as
4,096/8,192 to admit the larger sources. The other limits stay at
20,000 term products, 2,048 retained terms, 3,000,000 charged steps and
16,384 coefficient bits. Every merge loop, row construction,
normalization and index operation has its declared charge; no separate
unmetered coalescence loop is allowed. The threshold can be exceeded by
one aggregate charge under the inherited stop-after-charge convention.
The counting caps are unchanged throughout the arithmetic comparison.
A separate planning-cap correction and descriptor-only continuation are
recorded below.

Separate descriptor controls use ambient Boolean dimensions 2,048 and
4,096, a rank-24 canonical coefficient matrix and sixteen equal-weight
cosets whose right-hand sides vary in four independent coordinates.
In a declared basis-aligned order their exact target is one rank-20
parent. These are affine descriptor operations, not semiprime
sizes or factoring runs. Their represented point count is never
explicitly enumerated.

The [saved comparison](../code/results/parallel-coset-runs.json) records:

| Compiler | Completed / 60 | Cap exits | Generated term products | Charged steps | Peak retained terms |
|---|---:|---:|---:|---:|---:|
| Identical-support baseline | 11 | 49 | 51,565 | 154,940,962 | 646 |
| Parallel-coset merger | 13 | 47 | 36,879 | 151,353,692 | 496 |

The merger performs 5,278 parallel merges. The two additional completed
queries concern $N=8509$ at operand width seven. Every query at widths
8, 9, 12 and 16 remains capped for both compilers. No factor readout is
performed by this comparison. The finite improvement supports the local
operation; it supplies neither an asymptotic scaling bound nor a
completion-probability estimate. Step totals are the declared work
ledger, not wall time or a complete machine bit-cost measurement. The
[independent audit](parallel-coset-audit.md) checks the completed counts,
resource exits, source identities and recorded comparison scope.

The first producer attempt performed 108 arithmetic calls before the
width-sixteen source planner exceeded its 100,000-step default. The
[initial record](../code/results/parallel-coset-initial-attempt.json)
preserves that attempt. Increasing only the planning cap to 200,000
permitted the fixed 120-call comparison to run; counting caps, arithmetic
inputs and compilers were unchanged. Total arithmetic work therefore
includes **228 calls**, with an additional 270,274,386 charged steps and
86,632 generated products from the first attempt. The final table alone
is not the execution-history total.

Both initial descriptor calls also reached the unchanged 3,000,000-step
cap. A [separate descriptor declaration](../code/results/affine-descriptor-declaration.json)
then fixed the linear cap $4096V$ for two additional descriptor-only calls;
no arithmetic count was rerun. These
[additional results](../code/results/affine-descriptor-runs.json) complete:

| Ambient Boolean coordinates | Step cap | Charged steps | Parallel merges | Input / output terms | Input / output rank |
|---|---:|---:|---:|---:|---:|
| 2,048 | 8,388,608 | 3,677,245 | 15 | 16 / 1 | 24 / 20 |
| 4,096 | 16,777,216 | 7,363,645 | 15 | 16 / 1 | 24 / 20 |

The output weight is three in both cases. The two earlier cap exits are
retained, so the descriptor history contains four calls in addition to
the 228 arithmetic calls. This checks explicit descriptor merging at
large ambient dimension; it does not test acquiring a compact implicit
bundle or factoring a 2,048/4,096-bit input.

The next ledger must continue to distinguish generated products, live
interfaces, transient construction, acquired descriptor dimensions,
coefficient bits, merge/canonicalization work and every cap status. A
small final scalar achieved after expensive expansion is not a cheap
contraction. A capped count supplies no arithmetic nonexistence claim.

The next arithmetic question is whether legally consumed multiplication
blocks repeatedly expose inexpensive parallel families or implicit
bundles of form (4), while retaining every still-shared operand and
carry interface. A uniform bound on the resulting acquired interfaces
and total work would support exact pinned counting; a randomized public
construction could instead establish a fixed-input conditional
cost/success theorem. The completed local identities and finite controls do not yet provide
either general theorem.
