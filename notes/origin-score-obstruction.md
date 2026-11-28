# A uniform lower bound for the present independent-residual score

The exact seed-pool machinery can find very rare admitted origins. For
the current chart/boundary score, however, the first factor-prefix boxes
have no origin below an exponential threshold. This is a statement about
that acquired score and its admission rule, not a lower bound on actual
chart work, joint tensor contraction, or factorization.

## 1. Hypotheses and the four symmetry orbits

Let $M=2^m$, $m\ge3$, $H=M/2$, and let the odd masks satisfy
$$
 I\subseteq J\subseteq[0,M/4),\qquad
 a=|I|,\quad b=|J\setminus I|,\qquad
 a\le R=2^{\lceil m/2\rceil-1}.
$$
The residual score is exactly the one in
[random-dyadic-origins](random-dyadic-origins.md): translate back each
emitted ordinary rectangle, then charge one plus the minimum of its
chart-leaf bound and the four mask-boundary sizes for
$u\in\{1,-1,1+H,-1-H\}$.

The four images of an odd first-quarter point lie in four different
quarters. Distinct first-quarter points therefore have disjoint orbits
under this four-element group. In particular the orbit saturations of
$I$ and $J\setminus I$ are disjoint.

## 2. Every origin retains the same two masses at the top

Fix any even origin $v$. Folding the translated $J$ modulo $H$ is
injective: two original elements of the first quarter cannot differ by
$H$. Thus the lower/upper XOR masks at the root are ordinary disjoint
unions, not cancellations of repeated points. In the notation of the
dyadic recurrence,
$$
 A=\mathrm{fold}(I-v),\qquad
 B=\mathrm{fold}(J-v),\qquad
 D=B\setminus A=\mathrm{fold}((J\setminus I)-v).
$$
Consequently $|A|=a$ and $|D|=b$ for every origin.

The root emits $A\times(H+D)$. Translating its source back sends each
original point of $I$ either to itself or to its half-turn. Translating
the target back does the same for the original points of $J\setminus I$.
Their masses are preserved. Splitting wraps into ordinary intervals gives
genuine disjoint partitions with masses $a_i,b_j$, satisfying
$$
 \sum_i a_i=a,\qquad \sum_j b_j=b.
$$
The nested loops emit their full Cartesian product. Canonical merging of
adjacent interval pieces does not change that property.

Every source piece is in the orbit saturation of $I$, and every target
piece is in that of $J\setminus I$. The four catalogue overlaps are
therefore all zero. Each boundary size is $a_i+b_j$. Since $a_i\le a\le R$,
the scored rectangle contributes exactly
$$
                       1+\min(a_i,b_j).
$$

## 3. The bound holds for all seeds

For nonnegative finite arrays,
$$
 \sum_{i,j}\min(a_i,b_j)
                 \ge\min\!\left(\sum_i a_i,\sum_j b_j\right).
$$
Indeed $\min(c,x)+\min(c,y)\ge\min(c,x+y)$; apply this first to
each row and then to the row totals. Hence
$$
 \boxed{h_{m-1}(v/2)\ge\min(a,b),\qquad
                       \Lambda(v)\ge\min(a,b).}
$$
When both masses are positive there is at least one rectangle, giving
the stronger lower bound $\min(a,b)+1$ with the setup charges included.
The proof concerns every even origin; a distribution over those origins
cannot lower its expectation below this value.

For the usual initial box
$I=[2,\lfloor\sqrt N\rfloor+1)$, $J=[2,N)$ and
$m=n+\lceil n/2\rceil$, all hypotheses hold. Here
$a=\lfloor(\lfloor\sqrt N\rfloor-1)/2\rfloor$ and $b\ge a$.
At origin zero the top residual is a single rectangle, so its score is
exactly $a+1$. Thus
$$
                      \min_v h_{m-1}(v/2)=a+1.
$$
The source has exponentially many words as a function of $n$. The same
argument applies to broad early prefix refinements and suitable balanced
one-pin boxes. It makes no claim about later prefixes with few remaining
words.

## 4. Consequence for the route

Counting admitted seeds removes a rarity penalty only when that pool is
nonempty. No origin can pass this particular geometric screen with a
threshold below the displayed bound. Raising a numerical budget until
this screen admits a seed does not establish polynomial complexity.

The next improvement must therefore change what is charged: acquire a
stronger bound for actual residual evaluation, or contract the related
residual obligations jointly before adding their separate costs. The
four-symmetry score and its current individual chart bounds cannot supply
that improvement through a different origin alone. This identifies the
specific place where information reuse is still needed.

## 5. Actual-width certificate check

The [saved symbolic-profile audit](../code/results/dyadic-origin-profile-audit.json)
checks every cell in the two declared large profiles, without evaluating
any origin or inverse query. Their source integers have 2048 and 4096
bits; the inverse moduli have 3072 and 6144 bits. In both profiles the
minimum top-level score is exactly $a+1$, whose bit lengths are 1023 and
2047 respectively. The lower bound is attained, not estimated by sampled
seeds.

The audit covers 9,214 levels and 64,524 symbolic cells. These numerical
records confirm the recorded profiles; the all-origin proof above is an
ordinary theorem. The finite Cartesian sum-of-minima core is checked in
[ResidualMenuLowerBound](../formalization/Wimmelbilder/ResidualMenuLowerBound.lean),
with its precise scope recorded in the
[formalization note](residual-menu-lower-bound-formalization.md).
