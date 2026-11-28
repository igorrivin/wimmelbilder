# What the baseline can remove after one retained central cut

For the actual safe-annulus geometry, the point-enriched **baseline alone**
has a sharp local limitation: one new source cut removes at most four
candidate integers unless it isolates the true factor as a source singleton.
For a uniform central-rank cut its mean fractional removal is at most
$7/M$. There is also an infinite family with two growing prime factors on
which any persistent central-cut policy using only this baseline needs
$\Omega(\sqrt N)$ cuts before a polynomial terminal threshold can be reached.

These are ordinary arithmetic deductions from the exact
[hub baseline classification](outer-hub-triangle-obstruction.md), not new
numerical observations or Lean claims. They apply to symmetry, identity-scale
root diagonals, all cell margins, full product-range zeros, singleton point
stars, the annular promise and previously certified candidate exclusions.
They **do not bound complete alignment or other added valued rows**, and are
not a factoring lower bound. In particular, direct tests of additional
public points or a different arithmetic method are outside this mechanism.

## 1. Each safe window is one target cell

Let $N=pq$ for distinct odd primes $p<q$, put
$S=\lfloor\sqrt N\rfloor$ and $K=2^{\mathrm{bitlength}(N)}>N$.
Refine the safe annuli by retained source cuts into disjoint integer
intervals $A_i=[\ell_i,r_i]$ covering $[2,S]$. Retain empty odd masks and
their endpoint cuts. As usual,

$$
 B_i=[\lceil N/r_i\rceil,\lfloor N/\ell_i\rfloor],
 \qquad D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}.
$$

Every window is above $S$, because $N>S^2$. If $r_i<\ell_j$, then

$$
 \lfloor N/\ell_j\rfloor<\lceil N/r_i\rceil.
$$

Thus the windows are reverse-disjoint. No other window endpoint lies
strictly inside a nonempty window; an empty window's coincident cut lies in
the corresponding gap. Source endpoints are below all windows. Consequently
each nonempty odd $A_i$ and each nonempty odd $B_i$ is exactly **one** cell
of this full partition. Gap cells remain present. This statement uses the
named source/window partition, not an arbitrary extra target refinement.

Suppose $A_i$ has $m\ge2$ odd points with extrema $a<b$. Every integer point
of its reciprocal core belongs to the safe window, and the real intervals satisfy

$$
 [N/b,N/a]\subseteq[N/r_i,N/\ell_i],\qquad
 \frac Na-\frac Nb
   =\frac{N(b-a)}{ab}>b-a=2(m-1).
$$

An interval of length greater than $2(m-1)$ contains at least $m-1$
odd integers. Every such integer $y$ obeys $ay\le N\le by$.
Therefore $|B_i\cap(2\mathbb Z+1)|\ge m-1$, and the full product-range
test cannot declare $A_i\times B_i$ zero. If both legs have at least two
odd points, their off-diagonal entry is an unknown edge of the baseline
graph. If either leg is empty or a singleton, the whole entry is known.

In particular, **every source cell of odd mass at least three has an unknown
obligation edge**. A source cell of mass two can become completely known
only when its target window is a singleton.

## 2. Exact baseline candidates and known positive rows

The outer-cell hub supplies unknown edges to every nonsingleton source and
window cell. Its triangle witnesses give the exact classification:
if a completely known obligation has value one, that label is the one-hot
answer; otherwise all and only labels with an unknown obligation edge
survive. Prior unit-zero exclusions remove their named labels from this
set. All original-valued constants are retained.

The universal hub-edge argument holds also at $N=K-1$. Strict hub
**fixation under every scale** is not required for this baseline statement.
The separate alignment obstruction does require that additional hypothesis
when it uses fixed triangles. Thus no unproved $N=K-1$ exception is hidden
in the present baseline result.

If the actual smaller prime $p$ belongs to a source cell with at least two
odd points, an odd neighbor $p+2$ or $p-2$ also belongs to that cell.
For the first possibility, $p+2\le S<q$ gives

$$
 \frac{pq}{p+2}<q-2,
$$

so both $q-2$ and $q$ belong to the safe window. In the second possibility,

$$
 \frac{pq}{p-2}>q+2,
$$

so $q$ and $q+2$ belong. Hence the true obligation has an unknown edge
whenever its source has at least two odd points. A completely known
positive obligation therefore requires the **source singleton $\{p\}$**.
False source singletons are removed by the point baseline.

An active baseline candidate union $C$ of mass $M\ge5$, after its complete
point readout, is consequently a union of source cells with masses at
least two. It contains the unique factor $p$.

## 3. One-cut locality and its exact mass formula

Insert one physical cut inside one source interval $A$. Its two children
$A^-,A^+$ have windows contained in $B$. Every newly introduced target
endpoint lies in $B$ or on its boundary. Since the other windows are
disjoint from $B$, their cells, singleton status and obligation range tests
are unchanged. The other source cells are unchanged as well. The exact hub
classification rules out an indirect loss of their candidate labels from
new margin equations. Only discovery of a known positive obligation can
collapse the other one-hot candidates.

Let a central rank $j$ fall in a candidate source cell of mass $m$, and let
$a$ be its within-cell rank, counting from one. Cutting immediately after
that candidate gives odd child masses $a$ and $m-a$; a trailing empty odd
piece is allowed. Let

$$
 \chi(A')=[\,|A'\cap\mathrm{odd}|\ge2
               \ \text{and}\ |B'\cap\mathrm{odd}|\ge2\,].
$$

Absent a true source singleton, the next baseline mass is exactly

$$
 M'=M-m+a\chi(A^-)+(m-a)\chi(A^+).
$$

An empty physical child contributes zero. A cut already at a source
boundary is interpreted as the unchanged cell. A new physical cut which
only strips an even endpoint can still tighten a mass-two cell's window;
the formula allows this and does not identify physical novelty with an
odd-mask split.

Every removed nonempty child has mass at most two. Therefore

$$
                      0\le M-M'\le4
$$

unless the cut isolates $p$, in which case $M'=1$. For a fixed true source
cell with at least two odd points, **at most one rank** can isolate $p$:
$p$ must be its first or last odd point, and the cut must be immediately
after that first point or immediately before that last point. For a
mass-two cell these describe the same unique internal rank. If $p$ is an
interior odd point, no single cut isolates it.

## 4. Exact endpoint dependence and mean drift

Let $c$ be the number of candidate source cells and let

$$
 L=\lceil M/3\rceil,\quad U=\lfloor2M/3\rfloor,
 \quad T=U-L+1\ge(M-1)/3.
$$

For a uniform draw from these ranks, the preceding pointwise bounds imply

$$
 \mathbb E[M-M']\le4+\frac{M-1}{T}\le7,
 \qquad
 \mathbb E\!\left[1-\frac{M'}M\right]\le\frac7M.
$$

This expectation is over the actual complete baseline update at this fixed
state. It is not conditioned on a successful reduction. Additional caps on
this one trial which leave the old mass unchanged cannot improve this drift.
This per-trial statement starts from a completely acquired baseline state;
a later acquisition with a backlog of capped refinements must charge and
count all those cuts, rather than apply the bound to their combined removal
as if only one new cut had been inserted.

There is a sharper endpoint bound when no central rank isolates the true
factor. For a cell of mass $m\ge5$, a nonzero loss requires within-cell
rank $a$ in $\{1,2,m-2,m-1\}$. For $m\le4$ there are at most four
possible ranks in total, including any even-endpoint tightening. Thus at
most $4c$ central ranks can remove mass, each by at most four. Consequently

$$
 \mathbb E[M-M']\le\frac{16c}{T},\qquad
 \mathbb E\!\left[1-\frac{M'}M\right]
       \le\frac{48c}{M(M-1)}.
$$

These formulas identify the arithmetic bottleneck: baseline progress is
confined to a bounded odd-rank distance from current source-cell endpoints.
Many new central cuts through large cell interiors change geometry without
excluding any candidate. A uniform inverse-polynomial fractional drift
cannot follow merely from the supply of new cuts when $M$ is exponential.

## 5. A growing-prime family with a deterministic cut lower bound

Choose any prime $p\ge5$ and a prime $q$ with

$$
                         64p<q<128p.
$$

Such a choice exists by Bertrand's postulate. Both primes grow; their
bit lengths differ by at most seven. Here $S\ge8p$. In the initial safe
annuli, the true source interval has upper endpoint less than $2p$ and is
not the final truncated annulus. It has at least two odd points. The only
possible initial baseline exclusions are $3$ and at most two odd points
in the final truncated annulus: every other full annulus has mass at least
three, except $[4,7]$, whose window has many odd points for these inputs.
There is no known positive obligation. The initial retained mass obeys

$$
 M_{\mathrm{init}}\ge\left\lfloor\frac{S-1}{2}\right\rfloor-3
                         \ge S/2-4.
$$

Every candidate in the true source annulus has candidate rank less than
$p$, regardless of exclusions elsewhere. While $M>3p$, every central rank
is larger than $p$, so no central cut touches that annulus. Its source and
window remain intact, and the baseline cannot discover the true singleton.
Each attempted one-cut update removes at most four candidates.

Consider a persistent policy which retains such cuts and uses only this
baseline, stopping at a verified singleton factor or at mass $B(n)\ge4$.
Before either kind of completion it needs at least

$$
 \frac{M_{\mathrm{init}}-\max\{3p,B(n)\}}4
$$

cuts whenever this numerator is positive. If $B(n)\le S/16$, then
$3p\le3S/8$ and this is at least $S/32-1$. Every polynomial threshold
has this property for all sufficiently large members of the family.
Thus the baseline-only policy requires $\Omega(S)=\Omega(\sqrt N)$
cuts, for **every** choice of central ranks; randomness does not remove
this bound. Caps add paid incomplete work. Delaying a baseline acquisition
cannot beat the cumulative bound: each retained cut changes only one
source/window pair, and its virtual complete baseline update removes at
most four points before the true annulus is touched.

Already at the initial state, no central rank touches the true annulus,
$c=O(n)$ and $M=\Theta(\sqrt N)$. The sharper mean-drift upper bound is
therefore $O(n/N)=O(n2^{-n})$. This family bounds the specified exclusion
mechanism, not arbitrary factorization methods.

## 6. The remaining algebraic target

Combining these small baseline gains by sharing endpoints or reusing their
proofs can reduce the work paid per gain. It cannot turn their bounded
integer removal into a uniform fractional drift. A useful improvement must
add information that removes a large source-cell mass while that cell still
has an unknown source/window edge, or must change the acquisition policy
substantially.

For complete alignment, the
[protected-triangle criterion](outer-hub-triangle-obstruction.md) specifies
what to break: paired triangles for the true label and other large candidate
labels must cease to annihilate the new valued rows. Movement elsewhere, or
a cheaper way to recompute unchanged baseline relations, does not establish
that event. The present proof does not show those triangles remain protected
under all complete-alignment scales. A positive alignment gain law, an
additional readable row family, or an explicit alternative point-testing
policy remains a separate arithmetic task.
