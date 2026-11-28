# New central cuts after public singleton cleanup

This refines the proposed [central-candidate policy](central-candidate-cut-policy.md).
It gives an exact finite supply of cuts which genuinely split a retained
source cell, and an explicit sampler which avoids the old boundaries.
It gives no probability that a new cut is readable. No new numerical
execution or implementation is asserted.

## 1. Clean the actual candidate source cells

Use the same distinct-odd-semiprime promise, safe source refinement and
original valued obligations as in the policy note. The retained odd set
$C$ is a union of source cells' odd masks and contains the unique smaller
prime $p$. Its mass $M$ counts integers, not source labels.

Before sampling, test every surviving source cell with exactly one odd
point $d$. The original safe obligation of this cell is exactly
$[d\mid N]$. Thus a nonzero answer returns the factor, while a zero answer
removes this cell. This can use the fully acquired public-point baseline,
or directly compute $N\bmod d$. The latter makes the cleanup available
even after an incomplete or capped refinement: old sound exclusions are
retained, and any newly created singleton is directly tested before the
next sample. The source domain has $3\le d\le S$, so a successful test
is a proper divisor test. Charge the scan and all divisions, for example
$O(q(n+1)^2)$ bit work for $q$ retained source cells with schoolbook
division. Removing cells adds no new boundary.

If this operation has not returned the factor, discard zero-mass cells
from the candidate list. Write the remaining cells in source order with
odd masses $m_1,\ldots,m_q$. They satisfy $m_i\ge2$. Their cumulative
candidate ranks are

$$
 b_0=0,\qquad b_i=\sum_{k=1}^i m_k,\qquad b_q=M.
$$

Consequently any two distinct cumulative boundaries differ by at least
two. This is an operational invariant at the time of sampling; an earlier
point cleanup does not justify it after an unprocessed refinement.

## 2. At least one third of the central ranks are new

Take an enumeration threshold $B\ge4$. While $M>B$, set

$$
 L=\lceil M/3\rceil,\qquad U=\lfloor2M/3\rfloor,
 \qquad T=U-L+1.
$$

For every $j\in[L,U]$, the cut immediately after the $j$th candidate has
candidate masses $j$ and $M-j$. Both are between $M/3$ and $2M/3$.
The cut splits the odd mask of a surviving source cell exactly when
$j\notin\{b_0,\ldots,b_q\}$. Indeed, such a rank lies strictly between
two consecutive cumulative boundaries, and the two child odd masses are
$j-b_{i-1}>0$ and $b_i-j>0$.

This is a statement about **odd-index boundaries**. A physical cut at
$d_j+1$ can be a new integer endpoint yet give no new odd mask: for
example, if a source cell ends at the even integer $d_j+1$, its trailing
piece has no odd point. An excluded gap between consecutive surviving
cells also supplies no new candidate split. Both situations are correctly
counted as old cumulative boundaries.

In $T$ consecutive integer ranks, a set with no adjacent elements has at
most $\lceil T/2\rceil$ elements. Therefore the number $V$ of new central
cuts satisfies

$$
 V\ge\lfloor T/2\rfloor.
$$

For $M\ge5$ one has $T\ge2$, hence

$$
 \frac VT\ge\frac{\lfloor T/2\rfloor}{T}\ge\frac13.
$$

The integer bound is sharp for arbitrary block-mass compositions. This
does not assert that every extremal composition occurs in the arithmetic
menu. At $M=4$, the pool is the single rank $2$; two surviving cells of
masses $2,2$ make it an old boundary. Choosing $B\ge4$ removes this small
exception by final enumeration.

## 3. Acquire and sample the new ranks directly

The cumulative list $b_i$ is already sorted. Filter it to $[L,U]$ in one
scan, obtaining $f_1<\cdots<f_k$, with $k\le q-1$. The new ranks are the
nonempty intervals among

$$
 [L,f_1-1],\ [f_1+1,f_2-1],\ldots,
 [f_k+1,U].
$$

When $k=0$, use the single interval $[L,U]$. Keep each interval's exact
integer length and their cumulative lengths, whose total is $V$.
There are at most $k+1\le q$ gaps (the looser bound $q+1$ also suffices).
All integers have $O(n)$ bits. The cumulative boundaries, clipped forbidden
list and gaps cost $O(qn)$ bit work and storage with ordinary addition;
their inherited source intervals and previously acquired proofs remain
separately charged.

Choose an exact uniform integer $r\in[0,V)$, locate its gap by the
cumulative gap lengths, and add its within-gap offset to that gap's left
endpoint. This is a bijection from $[0,V)$ to the allowed central ranks,
so $j$ is uniform over the new cuts. Then unrank candidate $j-1$ in the
original candidate intervals and set $c=d_j+1$. Binary search and unranking
cost $O(n\log(q+2))$ bit work after the cumulative lists are acquired.
If $V=1$, the choice is deterministic. Otherwise binary rejection for the
uniform integer costs fewer than two raw draws in expectation. A fixed
raw-draw cap preserves uniformity conditional on acceptance and creates
a paid no-update event on rejection. There is no repeated proposal of an
old source boundary, nor enumeration of all $M$ candidates.

For a fixed clean state, the resulting rank law is exactly the original
uniform-central law **conditioned on the new-cut event** $G$. With the
same conditional continuation law after choosing a rank,

$$
 \Pr_{\mathrm{new}}(R)
   =\frac{\Pr_{\mathrm{central}}(R\cap G)}
           {\Pr_{\mathrm{central}}(G)}.
$$

This need not be at least $\Pr_{\mathrm{central}}(R)$ merely because
$\Pr(G)\ge1/3$. A proof that $R$ can occur only on $G$ would justify that
comparison, but it is an additional property of the declared acquisition
state and policy. In particular, an old rank may permit completion of
previously capped work or a different menu; those events cannot silently
be discarded. Sampling guards add their own success probability. The
conditional readable-cut law for the new policy must be stated over
its actual paid attempts.

## 4. What follows, and what does not

Every accepted new rank splits a nonempty odd source mask into two
nonempty masks, while retaining the central mass balance. It still adds
at most one source cut and two new cofactor-window cuts, as established
in the policy note. Singleton cleanup and the gap sampler therefore
preserve the additive endpoint-count accounting.

Splitting a mass-two cell creates two singleton children. Direct testing
then finds the factor or removes both children. Splitting next to an end
of a larger cell creates one singleton and similarly tests that one point.
There is no uniform fractional mass improvement from these observations:
one large retained cell can have every central cut new while every such
cut leaves both child masses at least two. New geometry is not a valued
relation or a proof that the upper query is readable.

If the explicitly changed, fully charged policy has an actual-history
readability probability at least $\rho(n)$, the previously proved
conditional implication $\delta\ge\rho/3$ and its endpoint-aware
expected-work bound apply unchanged. The present new-cut probability
does not supply this missing arithmetic $\rho$ law.

## 5. Checked finite scope

[CentralCandidateCuts](../formalization/Wimmelbilder/CentralCandidateCuts.lean)
proves separation of actual cumulative blocks, exclusion of adjacent
boundaries, strict block splitting and child masses, the filtered-rank
cardinality bounds, exact central balance, and the one-third inequality.
The [scope note](central-candidate-cuts-formalization.md) records its check.
The arithmetic identification of singleton counts, the interval rank map,
the random sampler and its cost, and useful-readout probabilities remain
the ordinary arguments above. No factorization complexity claim follows
without the additional readable-cut law and the paid stage-cost hypotheses.
