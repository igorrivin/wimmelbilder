# Carry prefixes: small disjoint messages with a large rank profile

A concrete addition boundary separates two useful representation targets.
It has a polynomial-size disjoint affine prefix partition and an exact
polynomial-time support sampler. Nevertheless every affine XOR list for
that same boundary function has an exponentially large profile Φ. Thus
Φ is a sufficient invariant for the proposed contraction route, not a
necessary measure of tractability. A carry compiler may need to preserve
prefix/interval structure rather than force every message through a
small-Φ representation.

This is an exact family calculation, not a new numerical run by this note.
It does not assert that the current factoring schedule must construct this boundary.
The final section realizes the example inside a fixed-public-digit carry
cofactor while retaining the state-range condition.

## 1. Eliminate the private accumulator of one addition

Let m≥2 and put k=m−2. Take an odd leading-one m-bit multiplicand

$$
                         a=2^{m-1}+2u+1,
                  \qquad 0\le u<2^k.
$$

Consider the overflow-zero addition relation S=C+a, with C and S m-bit
nonnegative words. Sum over C and the internal adder carries, while
retaining a and S. Every feasible boundary has exactly one C=S−a and
one sequence of internal carries. The resulting natural count, hence
also its parity, is [S≥a]. This is a statement about the complete single
addition row; it does not infer uniqueness for an arbitrary partial
multiplication block. In a full carry chain C also occurs in the preceding
row. This isolated-row marginal cannot replace that coupled product
unless all incident constraints and query pins have been consumed. We
do not claim that this exact marginal occurs at a legal node of the
currently declared full contraction tree.

A feasible output has leading bit one. Remove that forced bit and write

$$
                         S=2^{m-1}+2v+t,
              \qquad 0\le v<2^k,\quad t\in\{0,1\}.
$$

The exact retained function on 2k+1 free bits is

$$
 F_k(u,v,t)=[v>u]+[v=u,\ t=1].
$$

The two cases are disjoint, so this identity holds over the natural
numbers and over F₂. The private value is

$$
                           C=2(v-u)+t-1.
$$

For every accepted boundary it lies in [0,2^(m−1)), hence also in [0,a).
Thus explicitly requiring the usual carry-state range C<a would not
remove any point of this example.

## 2. An exact disjoint affine partition

Index the k-bit words from their least significant bit zero. There is
one equality piece

$$
                 E=[u=v,\ t=1],
$$

and, for each i=0,…,k−1, one first-difference piece

$$
 P_i=[u_j=v_j\text{ for all }j>i,\ u_i=0,\ v_i=1].
$$

Lower bits and t are free in P_i. The pieces are pairwise disjoint and
cover precisely F_k=1: i is the highest differing bit when v>u.
They have equation ranks and cardinalities

| Piece | Rank | Cardinality |
|---|---:|---:|
| E | k+1 | 2^k |
| P_i | k+1−i | 2^(k+i) |

There are k+1 terms, and

$$
           |\mathrm{supp}F_k|
           =2^k+\sum_{i=0}^{k-1}2^{k+i}=2^{2k}.
$$

For k=0 the only piece is t=1, a singleton. For k≥1 the largest rank
is k+1 and this partition has

$$
                    \Phi=1+\sum_{i=0}^{k-1}2^i=2^k.
$$

Its descriptor is acquired directly from the public word length. No
factor values, solution enumeration, affine-hull oracle or successful
experimental outcome is needed.

## 3. The profile lower bound applies to every affine XOR list

Every Boolean function has a unique squarefree polynomial over F₂.
The coefficient of t in F_k is the equality indicator

$$
             [u=v]=\prod_{i=0}^{k-1}(1+u_i+v_i).
$$

Therefore the monomial t·u_0···u_(k−1) occurs with coefficient one.
It has degree k+1. Conversely, using the top bits a,b of u,v,

$$
 F_k=b(1+a)+(1+a+b)F_{k-1},\qquad F_0=t.
$$

Here the lower function uses the remaining bits and the same t. The
first summand is the top-bit strict inequality; the multiplier of the
second is top-bit equality. Induction gives degree at most k+1. Hence

$$
                              \deg F_k=k+1.
$$

Now take any affine XOR representation of F_k on its 2k+1 free bits.
For a nonempty term of equation rank r, its indicator is a product of r
affine linear polynomials and has degree at most r. Thus the largest term
rank R is at least k+1. Its tagged support mass S_mass is at least the
size of the represented support: an odd-covered point occurs in at
least one term. Consequently

$$
 \Phi=S_{\rm mass}\,2^{R-(2k+1)}
       \ge2^{2k}\,2^{(k+1)-(2k+1)}=2^k.
$$

The prefix partition attains this lower bound. The profile here is
computed after solving the public forced coordinates. Reattaching those
coordinate equations to every term adds equally to its rank and the
ambient dimension, leaving Φ unchanged for that representation.

This excludes a uniform additive-profile theorem for a family of
contractions required to retain exactly this boundary while starting
from bounded-profile adder gates in logarithmic-height trees: their root
already requires exponential Φ. It does not exclude a different legal
schedule that eliminates an output word earlier, nor a different compact
message representation, nor the actual factor-only boundary target.

## 4. Exact support sampling needs only 2k random bits

The partition is disjoint and its total size is 2^(2k). Draw one uniform
integer J in [0,2^(2k)). Use the following component intervals:

- E receives [0,2^k).
- P_i receives [2^(k+i),2^(k+i+1)).

These intervals partition the whole rank range. The residual rank inside
a chosen interval unpacks directly into that piece's free coordinates.
For E, choose the common k-bit word and set t=1. For P_i, choose the
k−1−i shared higher bits, the 2i independent lower bits, and the bit t.
Set u_i=0 and v_i=1. These are exactly k+i free bits.

This gives a bijection from the rank interval onto the support, not
sampling a component uniformly. Every output is accepted and uniformly
distributed on the distinct supported words. At k=0 it returns the
single word t=1 without a random bit. A simple implementation uses
O(k²) bit work conservatively, including interval/rank handling; no
exponential table is acquired.

Arbitrary unary pins can also be counted exactly without point
enumeration. In each piece, fixed coordinates and the higher equal-bit
pairs decide consistency. Count its remaining independent bits and add
the corresponding power of two. The pieces stay disjoint. Scanning all
k+1 pieces gives a direct polynomial algorithm for any supplied unary-pin
set, including the one-/two-bit and prefix queries used for recovery.
Bit lengths of these counts are O(k). This describes an algorithm for
this prefix family, not a replacement for the general affine compiler.

There is a more compact tensor implementation that shares the repeated
prefix. Scan bit pairs from most significant to least significant with
three states: less, equal, greater, describing u versus v. Start in equal.
While equal, the current bit pair either preserves equality or determines
the comparison; less and greater are absorbing. Accept less, or accept
equal when t=1. For any retained operand word there is exactly one state
path, so summing only the internal states produces F_k pointwise.

Each step has two binary operand indices and two three-valued state
indices: a constant-size 3×3×2×2 zero/one tensor. The whole representation
has O(k) tensor entries up to a constant factor, and O(k log(k+1)) label
bits. It avoids storing the repeated longer prefix equations of all
k+1 affine pieces. For the fixed-digit comparator of Section 6, accept
both less and equal instead.

Unary pins simply restrict the allowed bit pairs in the corresponding
local tensors. A three-state suffix-count pass then uses O(k) additions
of O(k)-bit integers. Its terminal weights for unpinned t are respectively
2,1,0 on less,equal,greater; a pin on t changes those exact weights.
Uniform unranking uses the same suffix counts to choose successive
bit-pair intervals and the final allowed t. Preparation and unranking
therefore have O(k²) bit work conservatively, with no state or word
enumeration exponential in k.

This is exact tensor reuse with retained variables. Other factors may
still couple the same operand bits to distant blocks; those bits cannot
be summed independently when such factors remain. The three-state
internal chain alone does not bound the width of that larger network.

## 5. The hull sampler has constant escape probability

Assume k≥1 and sample uniformly from the support. Let a,b now denote
the top bits of u,v. The support splits into three cells:

- (a,b)=(0,1): a full affine cube, of mass 1/2;
- (a,b)=(0,0): a copy of F_(k−1), of mass 1/4;
- (a,b)=(1,1): a copy of F_(k−1), of mass 1/4.

The fourth cell is empty. These masses follow from the exact sizes in
Section 2 and include k=1, where F_0 is a singleton.

Let ℓ be an affine Boolean form that is not identically zero. If it is
nonconstant on the full (0,1) cube, half that cube has ℓ=1, giving total
mass at least 1/4. If it is constantly one there, the mass is at least
1/2. Otherwise it vanishes there and is independent of every lower bit
and t. Write ℓ=αa+βb+γ. Vanishing at (0,1) forces γ=β; if ℓ is not the
zero form, at least one of α,β is one. On the two diagonal cells its
values are β and α. At least one whole cell, of mass 1/4, then has ℓ=1.
Thus

$$
                    \Pr(\ell(X)=1)\ge1/4
$$

for every nonzero affine form. In particular the support's affine hull
is the whole (2k+1)-dimensional space. If H is the proper affine hull of
previous samples, choose a nonzero affine form vanishing on H. A fresh
sample escapes H with probability at least 1/4, conditional on all old
history. The first sample from the empty hull succeeds with probability
one. At k=0 one sample already gives the exact singleton hull.

Stopping after ceil(4 log((2k+3)/δ)) consecutive failures at a stage
recovers the hull with probability at least 1−δ, using at most O(k log
((k+1)/δ)) samples. Gaussian updates and the explicit support sampler
have polynomial bit cost. The bound 1/4 is attained by the top bit of u. This is much stronger here
than the generic 1/(2Φ) escape bound: Φ is exponential even though the
exact sampler and its hull progress are cheap.

## 6. A fixed-public-digit carry cofactor

The previous example leaves t free. The same phenomenon remains when
the public low digit is fixed. In the actual carry equation

$$
                       2D+\nu=C+\sigma a,
$$

choose the public digit ν=1 and the cofactor σ=1, with the top bit of
the m-bit D pinned to zero. Positivity forces its next bit to be one.
Write

$$
             a=2^{m-1}+2u+1,\qquad D=2^{m-2}+v.
$$

Then C=2(v−u), and the exact boundary condition is v≥u. Every accepted
C is even and satisfies 0≤C<a, so σ=ν+(C mod2)=1 as required. No state
range or selector-consistency condition has been dropped.

For k≥1 this comparator has 2^(k−1)(2^k+1) supported points and Boolean
degree k+1. The degree follows from

$$
 G_k=b(1+a)+(1+a+b)G_{k-1},\qquad G_1=1+a+ab.
$$

The degree-(k+1) part inherited from the lower function cannot cancel:
its products with the two new top-bit variables are distinct, and the
standalone top term has degree two. The k=1 base is explicit.
The same mass/degree argument gives the exact minimum

$$
                         \Phi_{\min}=2^k+1.
$$

The prefix partition attains it: equality has rank k, while its k
strict first-difference pieces have ranks k+1−i. Their disjoint natural
weights give an exact uniform sampler with fewer than two rank-rejection
proposals in expectation. For k=0 the boundary is a singleton and Φ=1;
the displayed minimum formula is asserted only for k≥1.

In fact the minimum hit probability of a nonzero affine form is exactly

$$
             \frac{S_{k-1}}{S_k}
               =\frac{2^k+2}{4(2^k+1)}>\frac14,
       \qquad S_j=2^{j-1}(2^j+1)\ (j\ge1),\quad S_0=1.
$$

Here is an induction proving the lower bound and full affine hull at once.
The k=1 support is three points spanning F₂², so its minimum nonzero hit
count is S_0=1. For k≥2 put M=2^k. The full top-difference cube has size
M²/4, and each diagonal top cell is a copy of the comparator on k−1 bits,
of size S_(k−1). A form constantly one on the cube hits at least M²/4≥
S_(k−1) points. A form vanishing there and not identically zero depends
only on the two top bits and is one on at least one whole diagonal cell.
If the form is nonconstant on the cube, it has a nonzero lower-bit
coefficient. It hits half the cube, and its restriction to each diagonal
cell retains that nonzero linear part. The induction hypothesis then gives
at least

$$
             M^2/8+2S_{k-2}
               =3M^2/16+M/4
               \ge M^2/8+M/4=S_{k-1}
$$

hits. The top bit of u attains S_(k−1), proving the exact minimum.
Every nonzero affine form has a hit, so the support spans the whole
retained space, as needed by the induction. A fresh support sample thus
escapes any proper accumulated affine hull with probability at least 1/4.
The singleton k=0 is handled separately. The earlier simpler lower bound
1/5 remains valid, but this argument sharpens it without a new experiment.

[CarryPrefixComparator](../formalization/Wimmelbilder/CarryPrefixComparator.lean)
checks the supplied natural-number row equivalence, uniqueness and range
of the private carry, and the free-low-bit condition of Section 1.
[ComparatorPrefix](../formalization/Wimmelbilder/ComparatorPrefix.lean)
checks arbitrary-length numeric word comparison, its natural first-difference
indicator expansion/disjointness, the parity cast, and equivalence to the
three-state fold. The degree/profile lower bound, finite support sizes,
sampler cost and affine-form hit counts remain ordinary proofs.

The example therefore belongs to a genuine carry cofactor, not just an
unrelated Boolean relation. It proves a limit of one proposed invariant
and a constructive replacement on a specified message family: preserve
disjoint prefix/interval structure when it gives exact counts and fresh
sampling directly. It does not establish that all joined carry blocks
remain in that family, and no profile cap or normalizer behavior in the
current prototype is changed by this note.

## 7. What may average out

Expected-work analysis remains a viable route. For a specified public
random policy at each fixed input N, a branch costing W_k and visited
with probability ε_k contributes ε_k times its conditional expected work.
For example, work bounded by a constant times 2^k on an event of
probability at most a constant times 2^(−k) has constant expected
contribution. A complete argument must specify and prove that event law,
retain all other work, and handle every reached history or a justified
aggregate alternative.

The present lower bound has a narrower implication. Conditional on
constructing F_k in the affine-XOR interface, every representation has
Φ≥2^k. Randomizing its decomposition cannot reduce that conditional mean.
A randomized schedule may avoid constructing this boundary, and a small
visit probability can reduce its contribution to an unconditional
profile or work ledger. No such visit law is assumed here. More directly,
the prefix representation already has polynomial actual work, despite
its exponential affine profile; there is no expensive prefix computation
that needs to be averaged away.

For a compiler whose exact node cost is uniformly polynomial in the
supplied list lengths and V, one can instead seek

$$
 \mathbb E[T_{\rm out}\mid\text{acquired children and history}]
                  \le C(T_A+T_B).
$$

With a constant C and a logarithmic-height public tree, the same
expectation, union-of-Markov-bounds and capped-trial argument used for Φ
applies to this list-size annotation. Stop only after a completed node
exceeds the public size budget; the polynomial node-work hypothesis pays
for that last computation. The deterministic part is already covered by
[BalancedProfileTree](../formalization/Wimmelbilder/BalancedProfileTree.lean),
whose annotations are arbitrary natural numbers. Its formal theorem does
not establish the conditional-mean premise or the arithmetic node-cost
bound. This target is weaker than controlling Φ and is compatible with
the comparator's small disjoint list. It remains to prove it, or another
adequate expected-work law, for the full arithmetic policy.
