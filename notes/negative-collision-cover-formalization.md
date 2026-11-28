# A positive boundary anchor gives a complete candidate cover

[NegativeCollisionCover.lean](../formalization/Wimmelbilder/NegativeCollisionCover.lean)
checks the finite integer cancellation step behind a smaller exact-alignment
candidate set. A positive term in an exponent class whose total coefficient
is zero must share that class with a negative term. If the collision
parameters for every negative term have supplied finite covers, their union
contains every parameter with exact cancellation.

The weights may be arbitrary integers. Let $I$ be a supplied finite term
set, with weights $w_i$, exponent labels $e_i$, and anchor $a\in I$ with
$w_a>0$. If

$$
                    \sum_{i\in I:e_i=e_a}w_i=0,
$$

then some $j\in I$ satisfies $e_j=e_a$ and $w_j<0$. Otherwise every
weight in the class is nonnegative, and its sum is at least the positive
anchor weight, a contradiction. Cancellation need not pair equal-magnitude
terms; the conclusion only asserts the existence of one negative term.

For parameter-dependent labels $e_i(u)$, let $C_j$ be a supplied finite
set containing every relevant parameter at which the negative term $j$
collides with the anchor. Then exact cancellation at $u$ implies

$$
                    u\in\bigcup_{j\in I:w_j<0}C_j.
$$

If $|C_j|\le b_j$, the union has cardinality at most
$\sum_{j:w_j<0}b_j$. The formal statement permits overlapping covers;
their union deduplicates them. It does not establish a modular root bound
or claim that membership in this candidate union suffices for cancellation.

## Application to the sparse boundary identity

In the ordinary construction of
[boundary-collision-alignment.md](boundary-collision-alignment.md), put
$P=2^{k-1}$ and $c=2u+1$. For a proper nonempty target mask $B$, acquire
its canonical cyclic boundary $D_B=(1-X)B$. Choose a coefficient $+1$
at exponent $b$. This contributes a fixed positive anchor to

$$
 F_u=(1-X^{2u+1})D_B-X^u(1-X)D_A(X^{2u+1}).
$$

Canonicalization matters: the other fixed terms of $D_B$ have distinct
exponents, so no fixed negative term can meet this anchor. If the input
descriptions have $r_A,r_B$ interval pieces, their canonical boundaries
have at most $r_A,r_B$ positive terms and the same respective numbers of
negative terms. The remaining possible negative collisions are:

* at most $r_B$ shifted positive terms of $D_B$, each with exponent
  $2u+q+1$; its collision equation has at most two solutions modulo $P$;
* at most $2r_A$ terms from the two transformed copies of $D_A$, each
  with an odd coefficient $2p+1$ on $u$; each collision equation has
  exactly one solution modulo $P$.

For the first case $P\ge2$, since a proper nonempty mask does not exist
when $P=1$. Thus every exact alignment belongs to a candidate set of size
at most $2(r_A+r_B)$ before deduplication. Solve the displayed congruences
and test each candidate by grouping all signed terms of $F_u$; the
integer mixed-difference theorem makes that test sufficient under equal
cardinalities. Empty/full masks and unequal cardinalities are treated
separately. All these modular slope, boundary and acquisition claims are
ordinary arguments, not conclusions of the new Lean module.

The checked declarations are:

* `positive_anchor_negative_collision`, the integer cancellation witness;
* `negative_collision_candidate_cover`, membership in the union of
  supplied negative-collision covers;
* `negative_collision_candidate_card_bound`, the summed bound on that
  union's cardinality.

The target and registered umbrella, now 120 modules, passed the pinned
cached checker with exit zero on the first run. All three axiom reports
use only `propext`, `Classical.choice`, and `Quot.sound`. No numerical
observation or fresh dependency build occurred. The theorem does not
formalize the entire alignment algorithm, its bit cost, useful partial
root-block acquisition, or a factoring success law.
