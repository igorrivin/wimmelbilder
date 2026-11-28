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
