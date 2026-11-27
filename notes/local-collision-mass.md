# Local concentration as a quantitative source target

For a joint local label distribution $\pi_{xy}$, write
\[
\alpha_x=\sum_y\pi_{xy},\quad\beta_y=\sum_x\pi_{xy},\quad
A=\sum_x\alpha_x^2,\quad B=\sum_y\beta_y^2,\quad
Q=\sum_{x,y}\pi_{xy}^2.
\]
Two independent draws disagree in exactly one coordinate-equality test
with probability $s$. Dependence between the two coordinates of each
draw is allowed. Independence between draws is part of this model.

## 1. The checked finite-weight identity

[LocalCollisionMass.lean](../formalization/Wimmelbilder/LocalCollisionMass.lean)
defines row and column masses and the exact one-coordinate mismatch
indicator. For any finite table $w$ over a commutative semiring it proves
\[
S+2Q=A+B,                                                  \tag{1}
\]
where $S$ is the weighted sum of ordered mismatching pairs and $A,B,Q$
are the corresponding unnormalized squared sums. This subtraction-free
identity applies directly to natural counts. For nonnegative rational
weights it also proves
\[
Q\le A,\qquad Q\le B,\qquad
\boxed{|A-B|\le S\le A+B.}                               \tag{2}
\]
The relevant declarations are `pair_mismatch_add_diagonal_squares`,
`joint_squares_le_row_squares`, `joint_squares_le_column_squares`, and
`marginal_concentration_absolute_lower`.

For normalized weights, $S=s$. For a count table with total mass $T>0$,
divide all squared quantities by $T^2$. The probability interpretation
and the sampling algorithm are ordinary consequences; the Lean file
does not assert normalization or independence of a random process.

The inequalities have a direct proof: each cell satisfies
$0\le\pi_{xy}\le\alpha_x,\beta_y$. Multiplying by the cell mass and
summing gives $Q\le A,B$. Substitution in (1) proves (2). Thus an
inverse-polynomial gap between the two marginal collision probabilities
is sufficient for inverse-polynomial pair success. A public procedure
that creates such a gap with polynomial expected cost is not yet supplied.

## 2. Coupling uniform marginals cannot increase this pair rate

Suppose the two local marginals are uniform on sets of sizes $a,b>0$.
Then $A=1/a$ and $B=1/b$. Cauchy--Schwarz gives
\[
Q\ge\frac1{ab},\qquad
s\le\frac1a+\frac1b-\frac2{ab}.                         \tag{3}
\]
Equality holds exactly for the independent uniform joint distribution.
Indeed, expanding the nonnegative sum
$\sum_{x,y}(\pi_{xy}-1/(ab))^2$ gives $Q-1/(ab)$, with equality
precisely when every cell equals $1/(ab)$. This is an ordinary proof,
separate from the checked finite-weight algebra.

Consequently a public filter which preserves these uniform local
marginals cannot improve the iid pair rate simply by coupling them.
The statement permits both positive and negative correlations. It does
not cover a filter that actually changes the marginals, changes the
readout, or generates dependent successive draws.

The lower bound $s\ge|1/a-1/b|$ follows from (2). Merely making the
two local set sizes unequal is therefore a quantitative effect, but the
bound need not be inverse-polynomial in $\log N$.

## 3. Rejection cost must accompany a conditional gain

Fix a source distribution, its output map, and a pair-success event.
Let a single draw pass a possibly randomized rejection predicate with
probability $\eta>0$. Use independent predicate coins for different
draws. If $s_C$ is success for two independently accepted draws, then
\[
\eta^2s_C
 =\Pr(\text{base pair succeeds and both draws pass})\le s.
\]
Hence
\[
\boxed{s_C\le s/\eta^2.}                                \tag{4}
\]
The expected number of base draws per acceptance is $1/\eta$. A
polynomial-cost rejection scheme requires an appropriate inverse-polynomial
acceptance bound. Such a predicate alone cannot turn a superpolynomially
small base pair rate into an inverse-polynomial one. The inequality is
about the same source map and pair event. A factor obtained during rejected
draws, a changed output map, or a dependent multi-draw construction has
its own event and must be counted separately.

## 4. What pooling can improve once a source is specified

As in [the pool note](projective-collision-pool.md), define
\[
h(x,y)=\alpha_x+\beta_y-2\pi_{xy},\qquad
r=\sum_{x,y}\pi_{xy}h(x,y)^2.
\]
For $Z$, the number of successful pairs in $m$ iid draws,
\[
\mathbb EZ=\binom m2s,\qquad
\mathbb EZ^2=\binom m2s+6\binom m3r+6\binom m4s^2.       \tag{5}
\]
These are the identical-edge, overlapping-edge and disjoint-edge counts.
For $m\ge2$ and $s>0$, Cauchy--Schwarz bounds success from below by
$(\mathbb EZ)^2/\mathbb EZ^2$.

In particular,
\[
m\ge 4\max(s^{-1/2},r/s^2)
\]
gives success probability at least $4/9$. To verify this,
divide (5) by $\binom m2^2s^2$: the terms are bounded respectively by
$4/(m^2s)$, $4r/(ms^2)$ and $1$ for $m\ge2$.
This is a sufficient sample bound; the dependence on $r$ is not claimed
necessary for every distribution. When $r=O(s^{3/2})$, the usual
$O(s^{-1/2})$ pool is sufficient. Rare source types can make $r$ larger
and remove that square-root gain.

For polynomiality within this iid pair model, a proved usable lower
bound $s\ge n^{-d}$ and polynomial expected sampling cost already suffice
by repeated disjoint pairs. Conversely, a polynomial-size pool with
inverse-polynomial success needs inverse-polynomial $s$, by the union
bound. The remaining source-construction problem is therefore about an
actual lower bound for $s$, while $r$ determines a useful possible gain
from sharing samples. Neither quantity may be inferred from an unproved
mixing assumption.

## 5. Exact bounded checks

Run
```sh
python3 code/local_collision_mass.py --output code/results/local-collision-mass-replay.local.json
```
The [saved record](../code/results/local-collision-mass-checks.json)
enumerates all 256 count tables with two rows, two columns and entries
in $0,\ldots,3$, and all 729 tables with two rows, three columns and
entries in $0,1,2$. There are 983 nonempty tables. It checks (1)--(3),
including equality in the uniform-marginal bound, and all 46,031 nonempty
cell-rejection cases for (4). Twenty bounded pool laws are independently
counted by enumerating weighted sample lists and agree with both moments
in (5). These are exact finite controls; they do not supply a public
semiprime source with the desired concentration.
