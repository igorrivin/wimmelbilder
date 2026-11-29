# Acquiring top rows by interpolation, without local-state enumeration

The actual multiplication network has a direct grouping for which every
boundary row has at most one compatible internal state. That state is
acquired in polynomial bit work by modular interpolation followed by
forward verification. This removes both the local-state sums and the
top-grouping search from the ordinary constructor for the
[one-contraction factor moment](one-contraction-factor-moment.md).

The complete boundary tables are still written and the external signed
evaluator is still used. Their combined bound remains
$2^{O(n/\sqrt{\log n})}$. This note proves a more direct constructor,
not a new factoring exponent or polynomial complexity.
It does not claim that the modified constructor is implemented or
formally checked.

The supporting [UnitDifferenceInterpolation core](unit-difference-interpolation-formalization.md)
checks the actual factor theorem, root count and interpolation uniqueness
over a ring with unit node differences, plus a geometric-sum inverse
certificate. Its scope does not include the source-specific modulus and
nodes, the parity DFT, gate reconstruction, grouping or any runtime
bound. Those are ordinary arguments below.

## 1. Actual gates and actual boundary labels

Use the pinned source's parameters

$$
A=2^{s+1},\quad h=A/2,\quad L=A^2/2,\quad
m=4L,\quad M=2^m+1,\quad w=m+1,
$$

with $s=sOf(n)$ and $W=L^2$. The source guarantees $n\le W$,
and the stopping rule gives $W\le\max(4,16n)$.
Thus $A=O((n+1)^{1/4})$ and all modulus/input-digit bit lengths
are polynomial in $n$.

The [actual source definitions](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/MulNet.lean)
have $A$ gates in each of the FA-P, FA-Q, MID and IB layers, and
$A^2$ CARRY gates. An FA gate has $h$ digits in $[0,2^L)$;
a MID gate stores its two incoming residue vectors; an IB gate stores
its incoming residue vector; a CARRY gate stores its coefficient
residue and incoming integer carry. The dependency order is

$$
                 \mathrm{FA}\longrightarrow\mathrm{MID}
                 \longrightarrow\mathrm{IB}
                 \longrightarrow\mathrm{CARRY}.
$$

Carry gates also feed the next carry. Their weights check the digits
of $N$, the initial carry zero and the final outgoing carry zero.
The specified input prefix is checked at the FA-P gates.

Crucially, the source's
[gate-to-network factorization](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Gates.lean)
uses literal equality with the binary edge label. Coarsening concatenates
these fields; padding only forces extra bits to zero. A boundary row
therefore specifies every original crossing-edge message, rather than
a Fourier coefficient or a sum over missing messages. We may equivalently
define a public lexicographic ordering of these fields for the direct
grouping below, using the same ordering at both endpoints.

## 2. Enough exposed FA coordinates determine its complete state

Put $\omega=16$ and $\zeta=\omega^A$ in $\mathbb Z/M\mathbb Z$.
The [actual FA formula](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Transform.lean)
at gate $r$ is

$$
y_k=\omega^{rk}\sum_{i=0}^{h-1}u_i\zeta^{ik},
                         \qquad 0\le k<A.
$$

The other $A-h$ coefficients in the source's transform are zero.
For the explicit grouping in Section 4 there is a particularly simple
interpolation. All internal MID indices have color $\gamma\bmod P$.
Since $P$ is an even power of two, choose $\epsilon\in\{0,1\}$ with
parity opposite to $\gamma$. Every index $k=\epsilon+2j$, $0\le j<h$,
then lies outside the group. Set $\eta=\zeta^2$ and

$$
v_j=\omega^{-r(\epsilon+2j)}y_{\epsilon+2j}
       =\sum_{i<h}u_i\zeta^{\epsilon i}\eta^{ij}.
$$

The source's principal-root sum gives the exact inverse

$$
u_i=h^{-1}\zeta^{-\epsilon i}
                      \sum_{j<h}v_j\eta^{-ij}.
$$

Here $h$ is a power of two and $M$ is odd, so its inverse is a known
unit, acquired by extended gcd. For $h=1$ the formula is literal;
otherwise the principal-root identity follows from
$\eta^{h/2}=\omega^{A^2/2}=-1$. This decoder needs only an $h$-point
transform, not a general linear-system search. Twiddles and the inverse
of $h$ can be acquired once and reused for all rows. Their whole table
has polynomial bit size, so even sequential lookup is covered by the
polynomial per-row charge.

For completeness, any $h$ distinct exposed coordinates also suffice.
The following explains why arbitrary-node interpolation would remain
valid over the actual composite modulus.
Every prime divisor $\ell$ of $M$ is odd and satisfies
$2^m=-1\pmod\ell$. Since $m$ is a power of two, the order of $2$
modulo $\ell$ is exactly $2m=4A^2$. For $0<|k-k'|<A$,
$\ell$ cannot divide $2^{4A|k-k'|}-1$. Thus

$$
                 \gcd(\zeta^k-\zeta^{k'},M)=1.
$$

All twiddles and Vandermonde differences are units. Either the displayed
parity transform or ordinary Lagrange interpolation therefore acquires
the canonical coefficient residues. Reject the row if a coefficient
is outside $[0,2^L)$ or any other prescribed output disagrees.
Since $2^L<M$, each coefficient has at most one valid digit lift.
No factorization of $M$ or of $N$ is used.

Suppose a group contains at most $A/2$ MID gates. Every FA gate inside
it then has at least $h$ MID neighbors outside it. Its output messages
to those neighbors are present in the boundary row, so the preceding
algorithm reconstructs that FA state uniquely.

## 3. Reconstruction and verification of a whole row

After decoding the boundary fields and rejecting nonzero padding:

1. Reconstruct every internal FA-P and FA-Q state by Section 2.
   Check the digit ranges and all applicable prefix predicates.
2. For each internal MID gate, each incoming coordinate is either an
   output of a reconstructed internal FA gate or the supplied boundary
   coordinate from an external FA gate. These determine its complete
   state. Compute all its outgoing messages.
3. Reconstruct each internal IB gate in the same manner from its MID
   inputs, then compute its outputs.
4. Process internal carry gates in increasing index. Their coefficient
   comes from the reconstructed internal IB gate or from the boundary.
   The incoming carry is the preceding internal gate's output, its
   boundary value if the predecessor is external, or zero at index
   zero. Check the canonical residue and carry ranges, the digit
   predicate and the final-carry condition.
5. Verify all original internal equalities, weights and crossing
   messages against the supplied row.

Residue-message fields must be less than $M$; a larger $w$-bit
integer is rejected rather than silently reduced. Carry fields use
their original integer range $[0,2^w)$. These checks handle arbitrary
invalid rows as well as valid ones.

Every compatible state must equal the reconstructed state, stage by
stage. Conversely, a state passing all the original tests is a valid
one. The unmarked row value is therefore exactly zero or one. The
marked row is exactly zero, or

$$
                          [\,1+R d_\gamma\,]_{R^2},
                       \qquad R=2^{n+3},
$$

where $d_\gamma$ is the sum of its owned factor-input digit values
with their original place weights. No state sum remains.

There are $O(A^2)$ gates and polynomially many original edge fields.
Lagrange interpolation, source transform evaluation, integer carry
arithmetic and all checks take polynomially many operations on
polynomial-bit integers. Reading the whole row and writing its answer
are included. Empty groups and rows with only padding obey the same
verification rule.

## 4. An explicit grouping removes the search as well

Let $P\ge2$ be a power of two dividing $A$. Use groups
$0,\ldots,P-1$. Color FA-P, FA-Q, MID and IB gate $i$ by $i\bmod P$.
Color carry $j=j_1+Aj_2$ by $j_2\bmod P$.
Each group contains exactly $A/P\le A/2$ MID gates, so the preceding
row algorithm applies.

Write $d=A/P$. For an unordered pair of distinct groups, the numbers
of original crossing fields are bounded as follows:

| Source edge type | Fields between the two groups |
|---|---:|
| FA-P/FA-Q to MID | $4d^2$ |
| MID to IB | $2d^2$ |
| IB to CARRY | $2d^2$ |
| Consecutive CARRY gates | at most $2d$ |

For IB-to-carry, $j_1$ determines the IB index while $j_2$ determines
the carry color. For the carry chain, the color changes only at a
boundary between consecutive blocks of $A$ indices. This also covers
$P=2$, when both color directions concern the same unordered pair.
Since $d\ge1$, the uniform pair width

$$
                              \lambda=10d^2w
$$

is sufficient. Pad any unused trailing coordinates with zero.
This gives an explicit $P$-vertex clique representing the original
network, or its marked version, with

$$
                P^2\lambda=10A^2w=O(n+1).
$$

The color map, field order and all width data are constructed in
polynomial bit work. There is no search over group assignments.

## 5. The row representation survives repeated raw merging

The explicit color maps are compatible with halving $P$. For $P\ge4$,
merging colors $\gamma$ and $\gamma+P/2$ gives exactly color
$\gamma$ in the construction with $P/2$ groups. This holds both
for the four ordinary layers and for the carry block colors.
The merged group still has at most $A/2$ MID gates. Consequently its
entire local state is reconstructed from the new exterior row by the
same polynomial algorithm.

This evaluates an actual contraction of the two child rows without
enumerating their internal boundary label. For the unmarked rows the
identity is exact over the integers: each compatible pair of child
states and their agreeing internal messages is precisely a merged
state. For the marked rows the identity holds modulo $R^2$, since

$$
 (1+Rd_0)(1+Rd_1)\equiv1+R(d_0+d_1)\pmod{R^2}.
$$

Canonical marked representatives are reduced again after the merge;
they need not equal the unreduced integer child contraction. Any extra
padding in the child labels is forced to zero. A row procedure for
the merged color is obtained directly from its new color map and
the original source, without expanding a recursion tree.

Thus this representation is closed under every such merge down to
two groups. For the unconditioned factor-moment query $k=W$, $y=0$,
let $z$ at two groups be their common actual boundary
label, $a_0(z),a_1(z)\in\{0,1\}$ their unmarked row predicates,
and $d_0(z),d_1(z)$ their decoded first-factor contributions, set to
zero on invalid rows. Every one of these values is acquired in
polynomial work. The final scalar
still requires

$$
 \sum_z a_0(z)a_1(z)(d_0(z)+d_1(z))=\sigma_1(N).
$$

There are exactly four labels with $a_0(z)a_1(z)=1$ on the distinct
odd-semiprime promise: reconstruction is unique on both sides, and
the unconditioned source has four valid global settings. With a
prescribed input prefix, the same construction instead gives the
restricted count and first moment. Counting the four labels does not
locate them or evaluate their marked sum. The shared boundary has
$(2A^2+A-1)w=\Theta(n)$ actual bits for sufficiently large $n$;
the formula follows from Section 4's exact non-carry counts and all
$A-1$ carry-block transitions. It is not a logarithmic separator.

The final merge to one group exposes no MID values, so the row
reconstruction argument does not apply there. Nor does raw merging
establish closure for the external evaluator's signed, rank-reduced
piece tensors. The useful new invariant is an acquired row procedure
through all raw merges with at least two groups; its final common-label
sum remains the required contraction.

## 6. Written-table and evaluator costs

Use the external evaluator's fixed schedule $P=K_x(\ell)$, choosing
the greatest level with $P\le A$. These $K_x(\ell)$ are powers of
two, so $P\mid A$. For all sufficiently large inputs this level
exists and has $P\ge2$; the finitely many remaining lengths can be
handled by elementary trial division.

The source schedule satisfies $K_x(\ell+1)\le K_x(\ell)^{10}$ and
$\log K_x(\ell)=\Theta(2^\ell)$. Maximality gives
$A<K_x(\ell+1)\le P^{10}$. Hence, for
$r=2^{\lfloor\ell/2\rfloor}$,

$$
           r=\Omega(\sqrt{\log n}),\qquad r\le P\le A.
$$

There are $P\,2^{(P-1)\lambda}$ full boundary rows. Generating them
sequentially and applying the polynomial row algorithm costs

$$
                P\,2^{(P-1)\lambda}\,\mathrm{poly}(n).
$$

This is an actual written table; the row oracle is not substituted
for the external program's input. Marked entries have bit bound
$B'=2n+6$. The generic
[integer evaluator interface](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/ExplicitPad.lean)
requires the public pad exponent

$$
q'=\left\lfloor P^2\lambda/r\right\rfloor+1+
        C_0P^2\,\mathrm{size}(P(\lambda+B')).
$$

Here $(P-1)\lambda=O(n/P)$ and
$q'=O(n/r+P^2\log n)$. Since
$rP^2\log n\le A^3\log n=O(n^{3/4}\log n)=O(n)$,
both construction and evaluation take $2^{O(n/r)}$ bit work,
including the finite-alphabet simulation. The exact output has at
most $1+P^2\lambda+PB'=O(n+Pn)$ bits, as in the marked adapter.
Decoding its residue gives $\sigma_1(N)$ and then the factors.

## 7. What this removes, and what remains

The previous constructor enumerated up to $2^{B_{\mathrm{state}}}$
local states per row and searched for a suitable top grouping.
The direct construction removes both operations while preserving
the exact marked-factor moment. Its validity uses the full original
boundary messages and the actual short FA input polynomial.

The remaining explicit boundary table and signed recursive evaluator
still have the half-rate cost. Indeed, for this specified grouping
$P^2\lambda=80W+20L\ge80n$. Since $P\le A=O(n^{1/4})$, the table
contains at least $2^{\Omega(n^{3/4})}$ entries. Its physical
materialization alone is not a polynomial implementation.

Likewise the existing schedule has $\log_2 P\ge x2^\ell$, so
$r^2\le\log_2 A/x=O(\log n)$. The specified adapter writes a unary
pad with
$q'\ge\lfloor P^2\lambda/r\rfloor=\Omega(n/\sqrt{\log n})$.
Retuning an admissible level cannot make this particular written-table,
padded program polynomial. These are costs of the stated implementation,
not lower bounds on other ways to evaluate its scalar or factor $N$.

The next contraction improvement must use the now-acquired row
procedure without materializing all boundary rows, and replace the
current aggregate evaluation bound. Later signed piece tensors are not
asserted to retain the interpolation property, and arbitrary Boolean
row predicates are not automatically positive compound transfers.
This is a concrete improvement to input acquisition, not a proof
that a pointwise row constructor alone contracts the entire tensor
in polynomial work.
