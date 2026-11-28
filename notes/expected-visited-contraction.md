# Averaging the contraction over its actual visited prefixes

Fix one input $N$, with $n=\lceil\log_2N\rceil$. Let $\omega$ be the
randomness of a specified public construction. Different seeds may visit
different prefix queries and acquire very different messages. The
expectation below is over these seeds, with $N$ fixed.

For an acquired affine list the existing profile is
$$
 \Phi=\sum_i2^{R-r_i},\qquad T\le\Phi,\qquad 2^\Delta\le\Phi
$$
when the list is nonempty; the empty list has profile zero. More general
shared prefix representations may use a different size parameter. The
parameter must bound the inputs to a charged exact node algorithm.

## 1. Sum over the nodes that are actually acquired

For each ideal exact execution put
$$
 S_N(\omega)=\sum_{v\text{ visited under }\omega}
                          (1+\Phi_v(\omega)).
$$
Here a node indexes a charged acquisition or update occurrence. Repeated
work on the same prefix is a new occurrence; only genuinely reused
objects avoid reacquisition. The added one charges nodes with zero
profile as well. The same seed determines both visitation and message
sizes. In particular,
$$
 \mathbb E[S_N]
 =\sum_v\Pr(v\text{ visited})\,
          \mathbb E[1+\Phi_v\mid v\text{ visited}],
$$
with zero contribution for nodes of zero visitation probability. For
countably many nonnegative terms the equality follows by monotone
convergence. There is no independence assumption and no uniform average
over all possible prefixes. A bound uniform in reached histories is
sufficient, but this weighted sum is a weaker possible target.

The proposed theorem is that a particular acquired contraction obeys
$$
                  \mathbb E[S_N]\le P(n)
$$
for a fixed polynomial $P\ge1$, for every input in the stated semiprime
family. This permits large profiles on rare seeds. It remains an
arithmetic hypothesis, not a consequence of using random seeds.

## 2. A first moment suffices after capping and restarting

Assume that the ideal construction terminates with the exact required
prefix answers and readout almost surely. Assume also that its next
node, seed generation and bookkeeping can be acquired in at most
$g(n,B)$ bit work when every supplied message size and the accumulated
node count are at most $B$, where $g$ is a fixed polynomial. This bound
must pay for completing the node and measuring its output profile even
if that output exceeds $B$. It excludes an unbounded search hidden
inside normalization. Source messages are acquired through the same
charged nodes, or have a separately proved polynomial size and
preparation bound included in the cap. Initial preparation, terminal
readout, and detecting termination or failure must also have polynomial
work bounds in $n,B$.

For $B=\lceil2P(n)\rceil$, Markov's inequality gives
$$
 \Pr(S_N\le B)\ge\tfrac12.
$$
Run the same construction, coupled to the same seed choices, and stop
after the first completed node for which the accumulated sum of
$1+\Phi$ exceeds $B$. On $S_N\le B$ no stop occurs, so the exact
answers and readout are preserved. Before an overflow all supplied
messages have size at most $B$. There are at most $\lfloor B\rfloor+1$
completed nodes including an overflow node. Thus one capped trial costs
at most
$$
 Q(n,B)=O((B+1)g(n,B))
$$
including the polynomial preparation and readout bounds. Fresh full restarts have
expected total work at most $2Q(n,B)$. The success event and trial cost
may be correlated; the ratio of mean attempt cost to success probability
still gives this bound.

If the ideal construction itself only succeeds with probability
$s_N>0$, the general truncation bound is
$$
 \Pr(\text{success and }S_N\le B)\ge s_N-P(n)/B.
$$
A supplied computable inverse-polynomial lower bound $0<\sigma_N\le s_N$
and the choice $B\ge2P(n)/\sigma_N$ retain at least half the success
probability. This variant charges unsuccessful ideal outcomes too and
keeps the same termination and work premises on all outcomes. Exactness on completed
seeds, or an explicitly accounted failure probability, remains part of
the premise; an average representation identity alone does not supply it.

This first-moment argument does not substitute $\mathbb E[\Phi]$ into
a polynomial node-cost formula. Such substitution would be invalid:
small $\mathbb E[\Phi]$ need not bound $\mathbb E[\Phi^2]$. The cap
bounds the actual supplied sizes before costly subsequent nodes, which
is why the first moment becomes sufficient. Likewise a bound on
$\mathbb E[\Delta]$ alone does not bound the relevant exponential
$\mathbb E[2^\Delta]$.

## 3. What must be averaged for the present inverse family

The [all-origin score theorem](origin-score-obstruction.md) gives
$\Lambda(v)\ge a+1$ for every origin on the broad initial boxes, with
$a=\lfloor(\lfloor\sqrt N\rfloor-1)/2\rfloor$. Every distribution
over those origins therefore has $\mathbb E[\Lambda]\ge a+1$.
That particular sum of independent chart/boundary bounds cannot be the
polynomial first moment on these boxes.

The joint contraction may have a different cost. Residuals can share
states, cancel in parity, or admit an arithmetic normalization that their
separate geometric bounds ignore. The next target is an actual acquired
joint representation and its $S_N$ or total-work law. The existence of
an expensive conservative bound neither proves nor disproves such a law.

The ordinary mean-profile argument for a fixed balanced tree already
appears in [tensor amalgamation](tensor-amalgamation-route.md), Section 6.
Here the sum of visited sizes also charges adaptive prefix selection and
the number of nodes. It does not require every possible prefix or every
individual seed to have a polynomial profile.

The finite cap algebra is checked in
[VisitedProfileCap](../formalization/Wimmelbilder/VisitedProfileCap.lean).
`visited_profile_cumulative_half` gives the half-mass statement;
`visited_node_count_le_sum` charges occurrence count; and
`visited_profile_capped_bellman_bound` gives the supplied-work retry
bound. The [formalization note](visited-profile-cap-formalization.md)
states the exact finite scope. The arithmetic mean bound,
acquisition-cost premise, and coupling of an implemented execution
remain ordinary proof obligations.

The [successful-seed refinement](success-weighted-shared-work.md) needs
only $\mathbb E[S_N\mid G_N]\le P(n)$, where $G_N$ is verified exact
completion. Then $B\ge2P(n)$ retains at least half the original success
mass without any moment bound on failed ideal seeds. Every real attempt
must still obey its public work guards. Its finite weighted cap and
supplied-work retry algebra are checked in `SuccessWeightedProfileCap`.

## 4. The overlap moment retained by a shared cell

For one output coordinate of one acquired grid cell, let
$X,Y\in\{0,1\}$ denote its two numerator-phase coefficients. They may
depend on the same seed and on every earlier operation. The complementary
fusion transfers $XY$ to the lower width and retains $X\oplus Y$ at the
current width, in the one phase where the coefficients differ. Hence
$$
 \mathbb E[X\oplus Y]
       =\mathbb E[X]+\mathbb E[Y]-2\mathbb E[XY].
$$
In particular, retaining only the marginal coefficient frequencies
discards the quantity that controls cancellation. No independence is
needed or generally appropriate.

Let $c$ be a common supplied charge for either upper-phase query, and
let $d$ charge the entire projected lower obligation, including any
necessary representation splitting. For this cost model the exact
identity is
$$
 \mathbb E[c(X\oplus Y)+dXY]
  =c\bigl(\mathbb E[X]+\mathbb E[Y]\bigr)
       +(d-2c)\mathbb E[XY].
$$
It holds as well for arbitrary finite rational weights, without
normalizing their sum. The finite equality is checked by
`finite_weighted_overlap_charge` in
[PartialMaskFusion](../formalization/Wimmelbilder/PartialMaskFusion.lean).
If $d\le2c$, the overlap cannot increase this
supplied query charge. Acquiring the grid, performing the fusion and
maintaining every requested output are additional charges. A lower
modulus alone does not establish $d\le2c$ after all partitioning and
readout costs. Summing coordinate charges can also overcount reuse
between outputs; it is a valid upper-bound policy only when each
coordinate can actually be evaluated for the stated charge.

For adaptive cells, condition the displayed equality on the reached
history, with $c,d$ fixed by that history, and then sum the charged
occurrences in a finite or truncated execution. Passing the separated,
possibly signed overlap terms to an infinite sum additionally requires
integrability; the nonnegative total-work ledger can instead be handled
directly by monotone convergence. This retains both visitation bias and within-cell
correlation. It supplies a measurable overlap term for the desired
expected-work theorem, rather than an assumption that averaging must
make that theorem true.

## 5. A large initial score can still admit a short normalization phase

There is another sufficient route when a large score has a compact
description. Suppose a public, exact update policy preserves the entire
requested prefix family. Let $W_t$ be a nonnegative score with zero
absorbing, and assume that a positive score is at least one. Suppose
the initial value $W_0$ is deterministic and
$$
 \mathbb E[W_{t+1}\mid\mathcal F_t]\le(1-\delta)W_t,
 \qquad 0<\delta\le1,
$$
where $\mathcal F_t$ is the actual reached history. Let
$\tau=\min\{t:W_t=0\}$. For $0<\delta<1$,
$$
 \Pr(\tau>t)\le
 \min\{1,\mathbb E[W_t]\}
 \le\min\{1,W_0(1-\delta)^t\}.
$$
For $W_0\ge1$, take
$t_0=\lceil\ln(W_0)/\delta\rceil$. The tail starting at $t_0$ has
sum at most $1/\delta$, since
$(1-\delta)^{t_0}\le e^{-\delta t_0}\le1/W_0$. Consequently
$$
                 \mathbb E[\tau]
          \le \lceil\ln(W_0)/\delta\rceil+1/\delta.
$$
If $W_0=0$, then $\tau=0$; if $\delta=1$ and $W_0>0$, nonnegativity
gives $\tau\le1$ almost surely.

Thus $W_0\le2^{p(n)}$ and $\delta\ge1/q(n)$ would suffice for a
polynomial expected number of updates. For polynomial expected *work*,
each update, its acquired representation, seed generation and score
computation must have a uniform polynomial cost on reached states;
zero score must certify a polynomial-cost exact readout. Initial
preparation and all remaining root obligations must also be charged.
The cost cannot be proportional to the exponentially large $W_t$ itself.

This conditional argument explains how a compact large score could be
reduced before evaluating it. The present fixed-grid compiler has
polynomial acquisition, but no random update policy or uniform
multiplicative-drift law for its terminal inverse obligations has yet
been established. Its local overlap identity is one possible ingredient
for such a law, not a proof of it.

## 6. One retained tensor basis across the visited path

The [persistent coefficient ledger](persistent-prefix-tensor-cost.md)
now gives an exact sharing identity. For nested basis labels $B_t$ and
row labels $E_t$, put $d_t=|B_t|$, $e_t=|E_t|$. Then
$$
 \sum_{t<h}|(E_{t+1}\times B_{t+1}^2)\setminus(E_t\times B_t^2)|
                         =e_hd_h^2-e_0d_0^2.
$$
Its finite-set proof is Lean-checked in `PersistentTensorCells`.
This charges distinct coefficient positions once; reductions and
repeated writes remain occurrences in the work ledger. In particular,
averaging requires the joint endpoint quantity, not
$\mathbb E[e_h](\mathbb E[d_h])^2$.

A [single-point coupling](shared-probe-prefix-coupling.md) can preserve
this basis through adaptive prefixes. Fix every non-probe random choice
and define the exact semantic path. Its visited feature union is fixed
independently of the point, even if acquired lazily. Uniform evaluation
is injective on its binary polynomial span except with probability less
than $2^{d+k-D}$, for span rank $d$ and degree bound $2^k$. On that event
the sampled path follows the exact path by induction. No unvisited
prefix family enters the bound. Point-dependent resource guards may
abort; they may not reroute a continuing trial under this argument.

Thus the successful-size first moment can concern one actual shared
state, all failed proposals and its visited updates. It still needs a
proved arithmetic bound. The first moment plus caps is the precise
sense in which large exceptional profiles may average out; neither
every profile nor the uncapped higher cost moment must be polynomial.

The [rank-deficit histogram](rank-deficit-profile-tail.md) gives a concrete
first-moment target. Across visited occurrences, count all terms of deficit
at least $d$ by $M_d$. The exact identity
$S=J+M_0+\sum_{d=1}^D2^{d-1}M_d$ implies
$\mathbb ES\le\mathbb E[J+M_0]+DB/2$ from
$2^d\mathbb EM_d\le B$. Since $D$ is bounded by the polynomial variable
count, even the critical decay exponent one suffices. The counts include
visitation and term multiplicities, with no independence assumption.
