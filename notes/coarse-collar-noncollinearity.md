# Coarse noncollinearity in the current collar trees

This tests the actual [adaptive endpoint algorithm](adaptive-collar-refinement.md)
and [random-offset intersections](random-offset-collar-refinement.md).
Their empty/affine-leaf rules cannot finish a wide balanced source band
with polynomially many leaves: every completed tree has
$\Omega(N^{1/4})$ leaves there. For the specific policy that processes
roots in a uniform random order and stops only at a verified target,
this also gives expected $\Omega(N^{1/4})$ visited pieces for every
sufficiently large fixed semiprime. It does not lower-bound every early
search order, additional factor-producing tests, or other factoring
algorithms.

Use $N=pq$ with distinct odd primes, $S=\lfloor\sqrt N\rfloor$,
$T=2^{\mathrm{bitlength}(N)}>N$, and the full source interval
$[2,S]$. A node's assigned source interval is half-open; its integer
candidates have odd $P$ and $1\le Q<T$.

## 1. An upper cap survives every retained mask

Write $f(x)=N/x$ and $U_{a,b}(x)=N(a+b-x)/(ab)$. On an assigned
interval $[a,b)$, consider the real upper cap

$$
           a\le x<b,\qquad f(x)\le y\le U_{a,b}(x).
$$

This cap is contained in the node's retained geometric masks. Indeed,
every old lower constraint is a tangent
$L_c(x)=N(2c-x)/c^2$ with $c>0$, and

$$
                    f(x)-L_c(x)=\frac{N(x-c)^2}{xc^2}\ge0.
$$

Every old secant belongs to an interval containing $[a,b]$. Its
difference from $U_{a,b}$ is affine and is nonnegative at both $a,b$,
because the old secant is above $f$ there. It is therefore nonnegative
throughout the assigned interval. The argument applies to every old
grid cell, including a clipped edge cell: the assigned interval is a
subset of each of them.

This invariant also handles the random policy's initial midpoint
tangent. The full canonical endpoint triangle need not lie above that
interior tangent; the upper cap always does. Integer points of this cap
that satisfy the source and cofactor box restrictions are thus actual
retained candidates, not points in a larger surrogate region.

## 2. An explicit integer rectangle in every wide interval

Suppose $A\ge2$, $2A\le S$, and
$A\le a<b\le2A$. Put $w=b-a$. If

$$
                             w\ge16\sqrt A,
$$

the cap contains four integer points forming a rectangle with two odd
source columns. Choose an odd integer $P$ nearest to $(a+b)/2$, so
$|P-(a+b)/2|\le1$. Since $w>6$, both $P$ and $P+2$ are strictly
inside $[a,b)$. The secant is decreasing, and

$$
\begin{aligned}
 U_{a,b}(P+2)-\frac NP
 &=\frac{N(P-a)(b-P)}{abP}-\frac{2N}{ab}\\
 &\ge\frac{N(w^2-4)}{32A^3}-\frac{2N}{A^2}\\
 &=\frac{N(w^2-4-64A)}{32A^3}>2.
\end{aligned}
$$

Here $(P-a)(b-P)\ge(w^2-4)/4$, $abP\le8A^3$,
$ab\ge A^2$, and $N\ge A^2$. The last inequality follows from
$w^2\ge256A$ and $A\ge1$.

Set $Q=\lceil N/P\rceil$. The common vertical interval
$[N/P,U_{a,b}(P+2)]$ contains both $Q,Q+1$. Since $f$ and the
secant decrease, all four points

$$
                 (P,Q),\ (P,Q+1),\ (P+2,Q),\ (P+2,Q+1)
$$

belong to the upper cap. Also $Q\ge1$ and
$Q+1\le U_{a,b}(P+2)\le N/a\le N/A<T$. Their sources lie in the
full factor interval and are odd. Three of them have nonzero integer
determinant $2$, so the actual candidate set is noncollinear.

Consequently no empty, singleton or affine leaf in this full band can
have assigned width at least $16\sqrt A$. The result is independent
of all previously chosen offsets and all retained tangent constraints.

## 3. Completed trees and a specific early-stopping policy

Continue the algorithm after any factor discovery to define its
completed tree on $[A,2A)$. Its terminal half-open source intervals
partition that entire band, including intervals whose integer candidate
sets are empty. Each terminal interval has width less than
$16\sqrt A$ by the preceding lemma. If $L_A$ is their number, then

$$
                      L_A>\frac{\sqrt A}{16}.
$$

The random policy has at most three children per split, so its number
of noncollinear splits is at least $(L_A-1)/2$. This is a pathwise
bound on every offset sequence. A band with $A$ comparable to $\sqrt N$
therefore requires $\Omega(N^{1/4})$ completed-tree nodes. It cannot
have a polynomial bound for complete exploration merely from random
offsets and the present affine stopping rule.

Early factor discovery must be treated separately. There is, however,
an exact consequence for **uniform random root order**, when a root is
fully explored before moving to the next and only a verified $PQ=N$
output stops the search. Let $V$ be the largest power of two at most
$S$. For $V\ge8$, both full dyadic bands

$$
                    [V/4,V/2),\qquad[V/2,V)
$$

are present, and their lower endpoints satisfy $A>\sqrt N/8$.
At most one contains the unique smaller factor $p$. Fix a false band
among the two, solely in the proof. Its root and the target's root are
distinct. A uniform root permutation places this false root before the
target root with probability exactly $1/2$.

On that event the whole false band must be resolved, whatever the
offsets and internal child ordering. Thus the expected number of
visited pieces is at least

$$
                  \frac{N^{1/4}}{32\sqrt8}.
$$

This expectation is over internal coins for each fixed $N$; no input
distribution or prime-spacing hypothesis is used. With source-ascending
root order the same completed false-band cost is forced whenever
$p>S/2$, since the lower of the two displayed bands precedes the target.
Other early-search policies are not covered by these ordering arguments.

The construction therefore needs an additional operation or a different
search law to attain polynomial expected work. Examples of genuinely
different work would be a collective resolver for these noncollinear
caps, or a verified factor-producing test that avoids finishing a false
root. A mere change to the finite offset distribution cannot remove the
completed-band invariant proved here.
