# New information from the scale-three cell-union relation

The scale-three fixture contributes a row outside the **four-scale
alignment menu on the same partition**, for every width $k\ge5$. This
statement survives arbitrary refinement of that partition. It follows
from an explicit eight-point homogeneous witness, without computing any
matrix rank or running a producer.

The comparison is only with the alignment identities for the four
involutions. The existing negation compiler also has row/column counts,
product-span zeros and cross-width lift equations. The witness below
need not annihilate those additional rows; no separation from that entire
compiler menu follows from this theorem.

## 1. The masks and their public endpoints

Put $M=2^k$, $P=M/2$, and use odd indices $j$ for physical residues
$2j+1$. Set

$$
B=[0,P/4+1),\qquad A=\{j:3j+1\pmod P\in B\}.
$$

Thus physical multiplication by three maps $A$ exactly onto $B$. The
physical points of $B$ are $1,3,\ldots,M/4+1$. Both masks have
$P/4+1$ points. The source has precisely three nonempty interval bands:

$$
 A=[0,b_0)\ \sqcup\ [a_1,b_1)\ \sqcup\ [a_2,b_2),
$$

where

$$
 b_0=\lceil P/12\rceil,\quad
 a_1=\lceil(P-1)/3\rceil,\quad b_1=\lceil5P/12\rceil,\quad
 a_2=\lceil(2P-1)/3\rceil,\quad b_2=3P/4.
$$

These formulas come from imposing
$tP\le3j+1<tP+P/4+1$ for $t=0,1,2$ and intersecting with
$0\le j<P$. They acquire the masks using a constant number of integer
operations on $O(k)$-bit inputs. The common endpoint partition of $A,B$
and the full circle has at most eight distinct linear endpoints, hence
at most seven cells. Coincident endpoints only reduce this bound.
Reflection/half-turn closure is a separate refinement; the theorem below
does not require it.

## 2. A witness against every four-scale alignment row

Let

$$
 H_4=\{1,-1,1+M/2,M/2-1\}\subset(\mathbb Z/M\mathbb Z)^\times,
 \qquad y=M/8+1.
$$

This is a four-element group of involutions. Define an eight-point
subset of ordered odd pairs by

$$
 \mathcal O=\{(g,gy),(gy,g):g\in H_4\}.
$$

The $H_4$-orbits of $1$ and $y$ are distinct. Indeed both points have
exactly one orbit representative in $B$, namely themselves, and $1\ne y$.
To see uniqueness, both lie strictly below $M/4-1$ except that the
weaker bound $\le M/4-1$ suffices; their other images are obtained by
adding $M/2$, negating, or subtracting from $M/2$, all outside the
physical interval $[1,M/4+1]$. The inequalities hold for $M\ge32$.
Consequently the eight displayed ordered pairs are distinct.

For any $s\in H_4$, the transformation

$$
 T_s(a,b)=(sb,sa)
$$

permutes $\mathcal O$ and has no fixed point on it: a fixed point would
put $1$ and $y$ in the same $H_4$-orbit. For every set $U$ of odd
residues, its aligned rectangle $U\times sU$ is invariant under $T_s$.
Hence

$$
 \sum_{(a,b)\in\mathcal O}[a\in U][b\in sU]=0\pmod2.
$$

This annihilates every aligned-mask coefficient row for each of the four
scales, including arbitrary unions of the supplied cells. It therefore
annihilates their component diagonal/polar generators as well. The
whole-domain row is also annihilated, since $|\mathcal O|=8$.

For any common cell partition, aggregate the point indicator of
$\mathcal O$ modulo two into its $E^2$ cell-pair coordinates. The resulting
vector is a homogeneous witness for the four-scale alignment system.
This argument is unaffected by refining the partition.

## 3. The matched rectangle detects the witness

The only point of $\mathcal O$ in $A\times B$ is $(1,y)$. In the
unswapped pairs, target membership in $B$ forces $g=1$, and $1\in A$
because $3\in B$. In the swapped pairs target membership again forces
$g=1$, but $y\notin A$: its image $3M/8+3$ lies outside $B$ and is
strictly below $M$, so no wrap changes that conclusion. Thus

$$
 \sum_{(a,b)\in\mathcal O}[a\in A][b\in B]=1\pmod2.
$$

It follows that the coefficient row of $K_M(N;A,B)$ is outside the
four-scale alignment span on every partition that represents $A$ and
$B$. Its coefficient separation is independent of $N$. On the other
hand the universal alignment menu contains this row, with exact value

$$
 K_M(N;A,B)=\#\{a\in A:a^2\equiv3^{-1}N\pmod M\}\pmod2.
$$

For the fixed positive target $N=M/2+3$, the four roots of $1+M/2$
have images under three equal to
$3M/4+3,M/4-3,M/4+3,3M/4-3$. Only $M/4-3$ belongs to $B$, giving
parity one. The fixed negative target $N=M-3$ gives root target $-1$
and parity zero. These target-value statements hold already for $k\ge4$;
the eight-point separation above uses $k\ge5$.

## 4. A constant-size ordinary prefix family

Define the five ordinary source-prefix queries

$$
 F(t)=K_M(N;[0,t),B),\qquad
 t\in\{b_0,a_1,b_1,a_2,b_2\}.
$$

Their XOR is exactly $K_M(N;A,B)$. Consequently the universal menu
acquires at least one new independent known linear combination of this
five-query family relative to the four-scale alignment menu. At least
one of the five individual rows is outside the latter menu, since their
sum is outside it.

This does not prove that any particular individual prefix becomes
determined by the universal menu. Nor does it identify these deliberately
constructed modular queries with the factor-prefix boxes of a saved
arithmetic computation. It is a scalable analytic example of shared
prefix information, with all five output coordinates preserved.

## 5. Applying the menu to already acquired free queries

Suppose an earlier exact compiler has supplied a constant vector plus
actual free-query terms

$$
 \mathbf c+\sum_t\boldsymbol\gamma_t
       K_{2^{k_t}}(N;A_t,B_t),
 \qquad\boldsymbol\gamma_t\in\mathbb F_2^q.
$$

The constants may already include other root contributions; their source
bindings and caller-root obligations remain part of the expression.
Group the terms by width. At width $k$, form a complete common partition
using the endpoints of all its active interval masks, plus zero and the
domain end. Include all gaps. Compile the $q$ **whole-group output rows**
against the universal alignment menu. This permits an output combination
to be determined even when none of its individual terms is determined.

The required certificate is an equation identity for each requested row:
the original coefficient row equals a generated-equation combination plus
the returned remainder. Add the same equation combination's right-hand
side to the output constant, and retain every remainder as actual cell
queries with its full output coefficient vector. Unresolved homogeneous
witnesses remain witnesses for a formal equation system, not alternative
inverse graphs.

For $r_k$ supplied single-interval pairs, the common partition has
$E_k\le4r_k+1$ cells. The current deterministic producer therefore has
the conservative supplied-descriptor cost

$$
 \sum_k O\bigl(E_k^4(k+1)^3+E_k^8+qE_k^4\bigr),
$$

plus input extraction, proof retention and output materialization. This
uses active query endpoints rather than reacquiring an earlier complete
multilevel grid. It is polynomial in the acquired descriptor size, not a
claim that these potentially large exponents are inexpensive.

Every width and output must be retained. On any resource stop, use the
**original entire width group** as the exact fallback, retaining all paid
failed work; an incomplete certificate supplies no replacement answer.
A completed reduction can still have more residual terms than its input,
so any choice between original and reduced representations must charge
its comparison and preserve the corresponding constants. There is no
cross-width cancellation in this proposal.

This is the next bounded composition to test after the single-width
checker passes. The eight-point theorem proves new information is
possible in the four-scale comparison; actual gain on saved queries, and
gain over their broader original equation menu, require separate exact
output-span tests. No new numerical run is reported here.
