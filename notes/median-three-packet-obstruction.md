# What the explicit median three-preimage packets cannot read

This is a symbolic obstruction for a **specified packet span**, not for the
complete alignment menu on the auxiliary-refined partition. It does not
change the proposed thirty/six controls or assert any numerical result.
The full catalogue in those controls can supply rows outside the span
analyzed here.

## 1. The actual conditional median geometry

Assume the distinct odd-semiprime promise and that its smaller factor belongs
to the class $[L,S]$, where

$$
 L=2^h\ge16,\qquad L\le S=\lfloor\sqrt N\rfloor<2L,
 \qquad K=2^{\mathrm{bitlength}(N)}>N.
$$

Since $N>L^2$ and $L^2$ is a power of two, $K\ge2L^2$. Let the class have
odd mass $M\ge7$. Take $j=\lceil M/2\rceil$ and cut immediately after its
$j$th odd point. The cut is $c=L+2j$, and the two original source intervals
are $A_-=[L,c-1]$ and $A_+=[c,S]$. Their cofactor windows are
$B_-=[\lceil N/(c-1)\rceil,\lfloor N/L\rfloor]$ and
$B_+=[\lceil N/S\rceil,\lfloor N/c\rfloor]$.

Both source odd masses are at least three. The reciprocal-core argument in
the [baseline note](baseline-mean-mass-progress.md) gives nonsingleton
windows and unknown original obligation edges. Before auxiliary refinement,
each of these four masks is one full cell.

There is a useful uniform bound on the upper window. The median definition
gives $c\ge(L+S)/2$. Also $S+1\le2L$, $N<(S+1)^2$, and
$S+4\le3L$. Therefore

$$
 2N<2(S+1)^2\le4L(S+1)
          \le3L(L+S)\le6Lc,
 \qquad \lfloor N/c\rfloor<3L.
$$

Thus every odd point of $A_+$ or $B_+$ is less than $3L$.

## 2. All the new preimage legs are outside the original domains

Let $W$ be $A_+$ or $B_+$ and set $U_W=3^{-1}W$ modulo $K$. Every physical
odd point $x\in U_W$ has the form

$$
                       3x=z+tK,\qquad z\in W,\quad t\in\{0,1,2\}.
$$

For $t=0$, $x=z/3<L$. For $t=1,2$, $x>K/3>N/L$, where the final inequality
uses $L>3$ and $K>N$. Consequently

$$
 U_W\cap\bigl([L,S]\cup[\lceil N/S\rceil,\lfloor N/L\rfloor]\bigr)
                          =\varnothing.
$$

In particular, the preimage endpoints inserted by the source-packet and
both-packets tiers do not split any original source or window odd mask.
An endpoint can coincide with an existing boundary, but cannot lie strictly
inside one of these odd-index intervals. The original four masks remain
single cells; their labels and unknown obligation edges are unchanged.
This claim uses the three-preimage endpoints alone, not arbitrary additional
auxiliary cuts.

## 3. A surviving outer triangle

Let $H_*$ be the final full cell containing $K-1$ after these preimage
endpoints are inserted, and let $h_0$ be its smallest odd point. It is
disjoint from all original source/windows and all $U_W$: the last original
window ends at $\lfloor N/L\rfloor$, and
$3(K-1)\bmod K=K-3>3L$.

Every preimage's greatest odd point is at most $(2K+3L)/3$; the next odd
point is at most two larger. The original endpoints are smaller than this
bound as well. Hence

$$
 h_0\le\frac{2K}{3}+L+2,
 \qquad K-1-h_0\ge\frac K3-L-3.
$$

For $L\ge16$ and $K\ge2L^2$,

$$
 L\left(\frac K3-L-3\right)\ge K-1.
$$

For example, subtracting the right side leaves
$(L/3-1)K-L^2-3L+1$, bounded below by
$2L^3/3-3L^2-3L+1>0$. Thus $H_*$ is nonsingleton and its product range
with each original source or window cell has width at least $K-1$.
The full-cell range test cannot remove any of these hub edges.

For each original label $i\in\{-,+\}$, form the actual unknown-edge
triangle through its source cell $s_i$, its window cell $t_i$, and $H_*$:

$$
 z_i=\mathbf e_{\{s_i,t_i\}}+
     \mathbf e_{\{t_i,H_*\}}+
     \mathbf e_{\{H_*,s_i\}}.
$$

It has zero incidence and original obligation signature $e_i$, exactly as
in the [hub construction](outer-hub-triangle-obstruction.md). Therefore
$z_-+z_+$ kills every baseline row and the class count-one promise, while
changing the upper-obligation value. Additional singleton point rows on
other cells do not meet these triangles.

## 4. The entire supplied packet span still kills this dual

The source tier supplies the alignment $3U_{A_+}=A_+$. The both-packets tier
also supplies $3U_{B_+}=B_+$. Include all their same-scale diagonals, polars,
and all rows obtained from linear combinations of these masks. Every such
row is supported, in its ordered tensor, on

$$
       (U_{A_+}\cup U_{B_+})\times(A_+\cup B_+).
$$

The source-only assertion is the corresponding smaller support. Every
vertex of either triangle lies outside both preimage masks. Hence the row's
alternating coefficient is zero on every triangle edge. All packet rows
annihilate $z_i$ and $z_-+z_+$. Their actual root constants and the exact
point corrections do not alter this homogeneous pairing.

Under the true-class promise, the actual inverse kernel is a feasible affine
assignment. Adding $z_-+z_+$ preserves this baseline-plus-packet system and
exchanges its original one-hot obligation vector. Both labels therefore
survive, the upper query is unreadable, and candidate mass stays $M$ for
this named menu. The perturbation is a formal affine assignment, not a
second inverse graph.

This does **not** show that the full scale-three component family, or the
complete multi-scale family on the same refined partition, annihilates these
triangles. Those families can contain aligned masks outside the two supplied
preimage generators. The numerical protocol acquires that complete family;
its possible local gains remain unconstrained by this packet-only argument.

## 5. A different public packet must reach the query coordinates

The [common-preimage construction](common-preimage-alignment-packets.md)
allows small odd $a,b$ and $U=a^{-1}W$, $V=b^{-1}W$. One public way to aim
its low pieces at a safe rectangle $A=[\ell,r]$, $B=[u,v]$ is to choose
an odd interval in the ordinary overlap

$$
                        [a\ell,ar]\cap[bu,bv]\cap[1,K-1].
$$

Here the displayed sets are ordinary interval hulls, not the sparse sets
of multiples of $a$ or $b$. When nonempty, this forces the nonwrapped
preimage pieces into $A$ and $B$. Their nonemptiness and range-test survival
must still be checked. Small ratios such as $a/b=7/5$ are public proposals,
not a claim that their hulls overlap for every query or factor pair.

There is a precise local test for a supplied packet: if source atom
$s\subseteq U\setminus V$, target atom $t\subseteq V\setminus U$, and
a hub atom lies outside $U\cup V$, its diagonal has pairing one with
the triangle through $s,t$ and that hub. This follows directly from the
three edge coefficients. It breaks that particular triangle, but a pair
dual survives if the other triangle has the same pairing. Neither one
broken triangle nor an interval-hull overlap proves original target
readability or an average useful-gain law. No such law is asserted here.
