# A nine/seven packet separates a baseline dual, and a wrapped triangle repairs it

The [public nine/seven packet](nine-seven-common-preimage-target.md) does
more than intersect the source and target domains. At a concrete uniform
threshold its low pieces are actual unknown-edge cells, so its diagonal
separates an explicit pair of baseline triangle duals. This is a strict
ambient constraint. Nevertheless, a further triangle on its wrapped pieces
repairs that dual and proves no local gain from this **single supplied
diagonal**. Complete scale-component or multi-scale acquisition remains
outside this conclusion. All statements below are ordinary proofs; no new
experiment or protocol change is made.

## 1. Geometry and strict root margins

Assume the distinct odd-semiprime promise, with the smaller factor in the
public class $[L,S]$, where the bit length is $n=2m$,

$$
 L=2^{m-1}\ge256,\qquad K=4L^2,\qquad
 2L^2\le N<4L^2,\qquad S=\lfloor\sqrt N\rfloor<2L.
$$

Split after $j=\lceil M/2\rceil$ of the class's $M$ odd candidates, at
$c=L+2j$. The original obligations are $D_-,D_+$ for

$$
\begin{aligned}
 A_-&=[L,c-1],& B_-&=[\lceil N/(c-1)\rceil,\lfloor N/L\rfloor],\\
 A_+&=[c,S],& B_+&=[b_0,b_1]
       =[\lceil N/S\rceil,\lfloor N/c\rfloor].
\end{aligned}
$$

Their original labels remain unchanged after auxiliary refinement. Each
source has at least three odd points. Sources and windows are disjoint, and
both windows are nonsingletons by the reciprocal-core bound.

Let

$$
 \ell=\max(9c,7b_0),\qquad u=\min(9S,7b_1),\qquad
 I=[\ell,u],\qquad W=I\cap(2\mathbb Z+1),\qquad Z=\sqrt{63N}.
$$

The prior overlap proof gives $S\ge45L/32\ge360$ and
$c\le157S/180$. In fact $Z$ lies **strictly more than 18** from both
ends of $I$. Use $79/10<\sqrt{63}<127/16$ and $N\ge S^2$ to get

$$
 Z-9c>\frac{S}{20}\ge18.
$$

Since $c\le157\sqrt N/180$,

$$
 7b_1-Z\ge7N/c-7-Z
   >\frac{221}{2512}\sqrt N-7
   \ge\frac{221}{2512}S-7>18.
$$

The other two candidate ends obey $b_0\le S+2$ and $N<(S+1)^2$, so

$$
 Z-7b_0>\frac9{10}S-14>18,\qquad
 9S-Z>\frac{17S-127}{16}>18.
$$

Consequently $Z-\ell>18$, $u-Z>18$, and $u-\ell>36$. In particular
$W$ is nonempty and $1<\ell<u\le9S<18L<K$.

## 2. The low and wrapped pieces are actual full cells

Use physical odd coordinates throughout. Write the complete preimages as

$$
 U=9^{-1}W=\bigcup_{a=0}^{8}U_a,\qquad
 U_a=\left[\frac{aK+\ell}{9},\frac{aK+u}{9}\right]\cap(2\mathbb Z+1),
$$

$$
 V=7^{-1}W=\bigcup_{b=0}^{6}V_b,\qquad
 V_b=\left[\frac{bK+\ell}{7},\frac{bK+u}{7}\right]\cap(2\mathbb Z+1).
$$

These formulas retain every wrapped interval; their intersection with the
canonical odd domain is already implicit in $0<\ell\le u<K$.
Each piece has at least two odd points: its real interval has length greater
than $36/9=4$ or $36/7>4$.

The low pieces satisfy $U_0\subseteq A_+$ and $V_0\subseteq B_+$.
They are disjoint because $B_+$ lies strictly above $S$. Every wrapped
piece starts above $K/9>N/L$, since $K>N$ and $L>9$, and therefore misses
all four original query masks.

There are also no cross-family intersections between wrapped pieces. If
$(a,b)\ne(0,0)$, then $a/9\ne b/7$ for the indicated ranges, and

$$
 \left|\frac a9-\frac b7\right|K\ge\frac K{63}
       >\frac{18L}{7}.
$$

The offsets within the corresponding real intervals are positive and at
most $u/7<18L/7$, so this gap separates them. Pieces within each family
are disjoint as well. Inserting their endpoints into the original full
partition consequently makes every $U_a,V_b$ exactly one nonsingleton full
cell. In particular, $U_a$ lies outside $V$, and $V_b$ lies outside $U$.
The original lower source/window cells are not split.

Let $s=U_0$ and $t=V_0$, with odd extrema $x_0,x_1$ and $y_0,y_1$.
Rounding an interval endpoint inward to an odd point moves it by less than
two. The strict 18 margins therefore give

$$
 x_0<Z/9<x_1,\qquad y_0<Z/7<y_1,
 \qquad x_0y_0<N<x_1y_1.
$$

Thus the full product-range test cannot mark $s\times t$ zero. Both
cells are nonsingletons and distinct, so $\{s,t\}$ is an actual unknown
edge after root diagonals, point stars and range zeros are substituted.

## 3. The final hub and the separated pair dual

Let $H_*$ be the final cell containing $K-1$, and let $h_0$ be its least
odd point. It lies outside all original query masks and all preimage pieces:
$9(K-1)\bmod K=K-9>u$ and $7(K-1)\bmod K=K-7>u$.
The largest preimage endpoint comes from $U_8$, since

$$
 \frac{8K+u}{9}-\frac{6K+u}{7}=\frac{2(K-u)}{63}>0.
$$

The next odd point is at most two larger, whence

$$
 h_0\le\frac{8K}{9}+\frac u9+2
       \le\frac{8K}{9}+S+2
       <\frac{8K}{9}+2L+2.
$$

The hub is nonsingleton, and its odd-extrema width satisfies

$$
 L(K-1-h_0)\ge L(K/9-2L-3)\ge K-1.
$$

For the last inequality substitute $K=4L^2$: the difference is
$4L^3/9-6L^2-3L+1>0$ for $L\ge256$. Every cell used below has least
odd point at least $L$. Its product range with $H_*$ therefore has width
at least $K-1$, so the public range test leaves that hub edge unknown.

The upper triangle $z_+$ uses $U_0,V_0,H_*$. For the lower triangle
$z_-$ use the unchanged cells $A_-,B_-,H_*$. Their source/window edge is
unknown by the reciprocal-core argument, and their hub edges by the bound
above. Both are genuine cycles in the unknown-edge graph. Their original
obligation signatures are respectively $e_+$ and $e_-$, while each has
promise signature one.

The supplied alignment is $\beta U=V$, with $\beta=7^{-1}9\bmod K$.
Its ordered diagonal is $D=\mathbf1_U\otimes\mathbf1_V$, with original
value equal to the parity of $z^2=63N\bmod K$ inside $W$. On an unordered
edge its homogeneous coefficient is

$$
 d_{F,G}=\mathbf1_U(F)\mathbf1_V(G)
             +\mathbf1_U(G)\mathbf1_V(F).
$$

The hub lies outside both masks. On the upper triangle $U_0$ belongs only
to $U$ and $V_0$ only to $V$, while both lower cells lie outside both masks.
Thus

$$
 d\cdot z_+=1,\qquad d\cdot z_-=0,
                 \qquad d\cdot(z_-+z_+)=1.
$$

The last equality is the promised **paired** distinction. The old pair
annihilates every baseline row and the count-one promise, but not this new
diagonal. Hence the coefficient row is independent of that baseline row
space. Under the true-class promise, its acquired root value is consistent
with the actual inverse kernel. This proves a strict ambient addition,
not yet an original two-obligation relation. Constants and exact point
corrections do not change homogeneous pairings.

## 4. An explicit wrapped repair prevents single-packet local gain

The same geometry supplies a third triangle, now through $U_8,V_6,H_*$.
Its first two cells are disjoint nonsingletons lying outside every original
query domain. If their minima are $x,y$, then $x>8K/9$ and $y>6K/7$.
Each cell's maximum is at least its minimum plus two, so their product
range has width at least

$$
 (x+2)(y+2)-xy=2x+2y+4
       >2K\left(\frac89+\frac67\right)
       =\frac{220K}{63}>K-1.
$$

Their mutual edge is therefore unknown, as are their two hub edges.
Let $z_*$ denote this actual triangle. It has zero incidence and zero
signature for **both original obligations**, because none of its vertices
belongs to any original source or window. Yet $U_8$ belongs only to $U$,
$V_6$ only to $V$, and the hub to neither, so $d\cdot z_*=1$.

Consequently

$$
 z=z_-+z_++z_*,\qquad
 Bz=0,\qquad p\cdot z=0,\qquad d\cdot z=0,
 \qquad(w_-\cdot z,w_+\cdot z)=(1,1).
$$

Here $B$ is the actual unknown-edge incidence matrix, $p$ its corrected
promise coefficient, and $w_\pm$ the original obligation coefficients
after all known-entry substitutions. The perturbation uses only unknown
coordinates and respects all substituted point/root/range values. It is
therefore a homogeneous dual for the baseline plus the supplied packet.

Add $z$ to the actual affine assignment. Under the true-class promise this
exchanges the original one-hot vectors $(1,0)$ and $(0,1)$ while preserving
every row of the named menu. Both labels remain candidates, the upper query
is unreadable, and the candidate mass remains $M$ for this menu. The alternate
assignment is an affine witness, not another inverse graph or factor pair.

This conclusion concerns one supplied common-preimage generator and its
diagonal; its one-generator polar is zero. It also holds after taking linear
combinations with the named baseline rows. Further supplied generators,
their cross polars, the full scale-$\beta$ component family, or the complete
multi-scale menu can detect $z$ and are not covered. The exact escape target
is now concrete: an enriched packet family must remove this wrapped
zero-obligation freedom as well as distinguish the low obligation triangles.
No positivity law or general obstruction is inferred from one packet.

## 5. The joint packet test is a target quotient, not ambient rank

The repair has the following exact finite formulation. Let $\mathcal Z$ be
the homogeneous solution space of the named baseline, including its promise.
Let $Q:\mathcal Z\to\mathbb F_2^q$ be the original obligation-signature map
and $R:\mathcal Z\to\mathbb F_2^k$ the simultaneous pairings with $k$ added
packet rows. Put $\mathcal Z_0=\mathcal Z\cap\ker Q$. Assume the valued
system has a common actual assignment, as it does under the true-class
promise with verified row values.

All old query signatures survive the additional rows exactly when

$$
 R(\mathcal Z)=R(\mathcal Z_0).
$$

Indeed a perturbation $z\in\mathcal Z$ can retain its signature while
annihilating the new rows precisely when some $z_0\in\mathcal Z_0$ satisfies
$Rz_0=Rz$. The finite dimension identity is

$$
 \dim Q(\mathcal Z)-\dim Q(\mathcal Z\cap\ker R)
   =\mathrm{rank}(R|\mathcal Z)-\mathrm{rank}(R|\mathcal Z_0).
$$

The right side is the gain in original local relation dimension. For the
single row above, both ranks are one: $z_-+z_+$ witnesses the first, and
$z_*$ witnesses the second. Thus the ambient row gain is absorbed entirely
by a zero-query direction. For several packets the repair must match their
**joint** pairing vector; one separate ambient rank gain per packet does
not establish a local gain.

This is the dual form of the existing
[nuisance-block elimination criterion](transport-dependency-gram-compiler.md),
not a new general linear-algebra acquisition theorem. Its concrete content
here is the acquired arithmetic witness $z_*$. Acquiring a useful packet
family means reducing the remaining original-query freedom after these
joint zero-query repairs have been accounted for, with all coefficients,
root constants and full wrapped supports retained.
