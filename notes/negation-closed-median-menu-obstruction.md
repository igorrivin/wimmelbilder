# A complete negation menu preserves the median-class obstruction

This is an obstruction for a specific, explicitly acquired full partition
and the declared scales $\{1,-1\}$. It covers the **entire component
alignment family** at those scales, rather than only selected common-preimage
packets. It does not assert that GOOD is empty over arbitrary endpoint seeds:
new endpoints can split the cells used in the proof.

All statements are ordinary proofs. No numerical test or change to the
sealed auxiliary-prefix protocol is reported here.

## 1. Fixed median geometry and its negation closure

Let $N$ satisfy the distinct odd-semiprime promise, with its smaller factor
in the public class $[L,S]$, where

$$
 n=2m,\qquad L=2^{m-1}\ge256,\qquad K=4L^2,
 \qquad 2L^2\le N<K,\qquad S=\lfloor\sqrt N\rfloor.
$$

Let $M$ be the odd mass of $[L,S]$, split after $\lceil M/2\rceil$ odd
points, and put $c=L+2\lceil M/2\rceil$. The two original obligations are
$D_\pm=\mathbf1_{A_\pm}\otimes\mathbf1_{B_\pm}$, with

$$
\begin{aligned}
 A_-&=[L,c-1],& B_-&=[\lceil N/(c-1)\rceil,\lfloor N/L\rfloor],\\
 A_+&=[c,S],& B_+&=[\lceil N/S\rceil,\lfloor N/c\rfloor].
\end{aligned}
$$

Every displayed interval denotes its canonical odd points. The original
labels remain these two obligations. Form the full odd-domain partition
using all their endpoints and the forced point $\{1\}$, then close those
cuts under $\sigma(x)=K-x$. There are no other auxiliary cuts. This is a
constant-size partition, and negation permutes its cells.

The four low query masks are separate cells. The source cells lie below
the windows because $N>S^2$, and the windows are reverse-disjoint. All
four lie below $4L<K/2$. Their negatives are four separate high cells.
The inequality $S\ge5L/4$ follows by squaring, and gives $M\ge L/8$;
both source children therefore have at least sixteen odd points.

For either source child, write $\ell,r$ for its odd extrema. Its target
window contains the rounded reciprocal core
$[\lceil N/r\rceil,\lfloor N/\ell\rfloor]$. Since $r-\ell\ge4$ and
$N>r^2$, the underlying real interval has width

$$
 \frac N\ell-\frac Nr
   =\frac{N(r-\ell)}{\ell r}>4.
$$

It therefore contains at least two odd integers, both retained in the
rounded core. Thus the target window is nonsingleton. Also

$$
 N(r-\ell)>2\ell r.
$$

Rounding the target endpoints inward to odd points loses less than two.
Thus, for its target odd extrema $y_0,y_1$,

$$
 \ell y_0<N<r y_1.
$$

Thus the source/window edge survives the full product-range zero test.
This argument applies to both
children, regardless of which contains the actual factor.

Let $D_0$ be the largest odd point of $B_-$. Then $D_0<4L$, and the
middle cell is exactly

$$
 H=\{x\text{ odd}:D_0<x<K-D_0\}.
$$

It is fixed by negation, outside every original query mask, and has
odd-extrema width

$$
 K-2D_0-4>K-8L-4.
$$

The points $1,K-1$ and any singleton gaps are different cells; none of the
nine cells $A_\pm,B_\pm,\sigma A_\pm,\sigma B_\pm,H$ is singleton.

## 2. The actual unknown-edge cycles

Use unordered off-diagonal variables after ordinary symmetry, identity
root diagonals, all public singleton point stars and range-zero entries
have been substituted. Marginal equations are vertex-incidence rows.

Each low edge $\{A_i,B_i\}$ is unknown by the reciprocal-core argument.
The reflected cells have minima greater than $K/2$ and odd-extrema width
at least two. Their mutual product interval consequently has width greater
than $K$, so their edge is not a range zero.

Every low or high query cell has least odd point at least $L$. Its product
range with $H$ has width at least

$$
 L(K-2D_0-4)>L(K-8L-4)>K-1.
$$

The last inequality holds for $K=4L^2$ and $L\ge256$. An integer product
interval of width at least $K-1$ contains every residue class modulo $K$,
so none of these hub edges passes the range-zero test. All vertices are
distinct nonsingletons, excluding point-known and diagonal entries.

For $i\in\{-,+\}$, the actual unknown graph therefore contains

$$
 z_i=\triangle(A_i,B_i,H)
       +\triangle(\sigma A_i,\sigma B_i,H),
$$

where a triangle is the sum over $\mathbb F_2$ of its three edges. Each
$z_i$ has zero incidence and hence annihilates all marginal equations.
Its original obligation signature is $e_i$: only the low source/window
edge meets an original obligation. The reflected triangle and the hub
edges have zero original signature.

Consequently $z=z_-+z_+$ annihilates the count-one promise and has
original signature $(1,1)$. It respects all substituted values because its
support consists exclusively of the verified unknown edges.

## 3. Why every negation alignment row also vanishes

Let $P$ be the permutation matrix of negation on the full cells. Then
$P^T=P$ and $P^2=I$. Represent an edge vector $z_i$ by its symmetric
zero-diagonal matrix $Z_i$. Pairing with an ordered rank-one tensor
$f\otimes g$ is $f^T Z_i g$.

Negation exchanges the two triangles defining $z_i$, so

$$
 PZ_iP=Z_i,\qquad PZ_i=Z_iP.
$$

No edge in $z_i$ joins a cell to its own negative. Its two low query
vertices are from different negation orbits, and $H$ is in a third orbit.
It follows that $Z_iP$ has zero diagonal. It is symmetric by the displayed
commutation. Over $\mathbb F_2$, therefore,

$$
 f^T Z_iP f=0\qquad\text{for every full-cell coefficient vector }f.
$$

These are exactly the pairings with every negation diagonal
$f\otimes T_{-1}f$. Polarizing the identity also annihilates every
same-scale polar. Negation preserves the whole full-cell function space,
so this is its **complete** aligned domain: the bipartite overlap components
are the matched left/right cell pairs. No missing component family is being
discarded. Identity-scale symmetry and diagonals already vanish on $z_i$.

Under the true-class premise, the actual inverse kernel supplies a common
affine assignment for every row value, including the negation root
constants. Adding $z$ preserves the entire valued menu while changing the
original one-hot pair from $(1,0)$ to $(0,1)$ or conversely. Thus neither
original child is readable, the original relation space remains the
one-dimensional count-one relation, and both source labels remain one-hot
candidates. Their mass remains $M$.

The alternate assignment is a homogeneous certificate added to the true
affine assignment; it need not be another inverse graph. No root constant
has been set arbitrarily or omitted to obtain it.

## 4. Precise extension boundary and a useful criterion

The same proof remains valid for a negation-invariant refinement **only
when** the named low/high cells and central hub remain intact and all
required edges retain the proved unknown status. Arbitrary overlay endpoints
need not satisfy this condition. In particular this note does not certify
that every seed of an endpoint template fails, and it does not address
additional noninvolutive scales or the complete all-unit catalogue.

More generally, suppose an atom partition is permuted by an elementary
two-subgroup of scales. A baseline homogeneous matrix $Z$ annihilates all
complete alignment families in that subgroup if it is invariant under
each simultaneous permutation and has zero entries between vertices in
the same subgroup orbit. For each supplying permutation $P_g$, these
conditions make $ZP_g$ symmetric with zero diagonal. Its original target
signature must still be checked; averaging an arbitrary cycle can cancel
that signature.

This criterion does not extend just by replacing the subgroup with a long
scaling chain. For general $g$, simultaneous invariance gives commutation,
whereas full diagonal/polar annihilation requires
$P_g^{-1}Z=ZP_g$. The two conditions coincide for involutions but not in
general. Acquiring a genuinely new noninvolutive interaction, or changing
the cells so that these actual cycles disappear, is a concrete escape
target; neither operation alone proves useful original-query gain.

The [endpoint compiler](fixed-template-endpoint-seed-compilation.md) can
search a fixed template once specified. The present obstruction eliminates
one explicit complete-component menu and its stated stable refinements,
not the unresolved arithmetic coverage question for all such templates.
