# A public central cut of the retained candidate integers

This is a concrete proposed refinement policy for the
[candidate-mass criterion](onehot-candidate-mass-progress.md).
It randomizes a cut of the actual retained candidate integers, acquires
the new complete valued relation family, and applies the exact one-hot
readout. A conditional probability that this cut becomes readable gives
a conditional mass-contraction law. That arithmetic probability remains
unproved. The current first-upper-prefix engine does not implement this
adaptive policy, and no new numerical execution is proposed here.

## 1. State and the exact central-rank sampler

Fix $N=pq$ with distinct odd primes $p<q$, let
$n=\mathrm{bitlength}(N)$, $K=2^n>N$ and
$S=\lfloor\sqrt N\rfloor$. Retain a partition of $[2,S]$ refining
the safe annuli $[2^j,\min(2^{j+1}-1,S)]$, along with all certified
exclusions. The current candidate odd set $C$ is a union of its source
cells' odd masks, and contains $p$. Let $M=|C|$ and fix a public integer
threshold $B(n)\ge3$.

If $M\le B(n)$, enumerate and test the remaining candidates. Otherwise
$M\ge4$. Define the integer rank bounds

$$
 L=\lceil M/3\rceil=\lfloor(M+2)/3\rfloor,
 \qquad U=\lfloor2M/3\rfloor.
$$

They satisfy $1\le L\le U\le M-1$. Choose $j$ uniformly among the
integers $L,L+1,\ldots,U$. Here $j$ is **one-based**: if
$d_1<\cdots<d_M$ are the candidates, unrank the zero-based rank $j-1$
to obtain $d_j$. Insert the physical integer cut

$$
                         c=d_j+1.
$$

Thus the left side $[2,c-1]$ contains exactly $j$ candidates and the
right side $[c,S]$ contains exactly $M-j$. Both counts lie between
$M/3$ and $2M/3$, inclusively; in integer form they lie in $[L,U]$.
The next candidate is at least $d_j+2$, so both sides are nonempty and
the cut is internal to the source domain. Gaps between surviving
intervals cause no ambiguity: the cut is immediately after $d_j$, not
after an arbitrary cell label. It may already be a retained boundary,
in which case no new source cell is created. For completeness, $M=2$
would have the sole central rank one, and $M=3$ would have ranks one
and two; the stated policy handles both by terminal enumeration.

Exact interval masses and their cumulative sums give the rank-unrank
map described in the mass note. To choose $j$, uniformly draw an integer
in $[0,U-L]$ by binary rejection and add $L$. If this range has one
element, the draw is deterministic. Otherwise the bit length is $O(n)$,
the acceptance probability exceeds one half, and the mean number of raw
draws is less than two. A bounded implementation can instead fix a
positive raw-draw cap before the attempt. Conditional on acceptance,
$j$ is still exactly uniform; a capped rejection is an attempted update
with no cut and no mass gain. Every random word, lookup, unranking and
failure is charged. This is ideal uniform sampling, not a probability
claim about a finite list of deterministic seeds.

## 2. One cut gives only a constant number of new boundaries

If $c$ lies inside a source cell $[l,r]$, replace it by
$[l,c-1]$ and $[c,r]$. Every child remains inside the same safe annulus,
so its upper endpoint is less than twice its lower endpoint. An empty
odd child is retained as a zero obligation. This changes at most one
source cell into two.

For every source cell define its original safe rectangle

$$
 D_i=\mathbf1_{[l_i,r_i]}\otimes
       \mathbf1_{[\lceil N/r_i\rceil,\lfloor N/l_i\rfloor]}.
$$

The parent's two outer cofactor boundaries are reused by its children.
The only possibly new cofactor cuts are

$$
                    \lceil N/(c-1)\rceil,
                    \lfloor N/c\rfloor+1.
$$

Consequently one attempt adds at most one source boundary and two
cofactor boundaries to the retained physical cut set. Mapping them to
odd-index cuts may merge some of them. Empty windows still retain their
cuts. The full common odd partition, including gaps and the outside
domain, therefore acquires $O(1)$ new cells per attempt. Retaining all
earlier cuts gives $E_t,q_t=O(n+t)$ after $t$ attempts, where $q_t$ is
the number of original source obligations. The endpoint arithmetic and
the two new divisions have polynomial bit cost in $n$; updated masks,
root values, point corrections and all coefficient work remain paid.

Old source obligations and their values are transported to the refinement
by the [safe diagonal refinement](diagonal-prefix-quotient.md).
Within the safe parent, the difference between its rectangle and the sum
of its two tightened child rectangles is a union of certified zero
cells. Indeed every product in the parent is positive and below $2N$,
while $N+K>2N$; outside a child's cofactor window the ordinary product
is strictly below or above $N$. Thus no other modular lift can appear.
This does not declare cross-annulus rectangles zero.

Persist old exclusions as an explicit integer filter, with their proofs.
Every refined source cell is either contained in or disjoint from an
old source-cell union. Therefore these exclusions can be represented on
the new labels without adding a boundary beyond the retained refinement.
An excluded original count has value zero; if a point quotient is used,
its projected row receives the removed scalar correction, not an
unjustified zero right-hand side.

## 3. Read the weighted safe obligations, not a broad rectangle

Acquire the complete valued local relation family for the refined full
partition and its declared baseline/alignment menu. Restore all original
count corrections before applying the one-hot candidate test. Intersect
the resulting candidate set with all retained old exclusions. Let this
sound new odd set be $C'\subseteq C$ and let $M'=|C'|\ge1$.

The requested cut predicate is the coefficient vector

$$
                w_i=[A_i\subseteq[c,S]].
$$

Its original value is $\sum_i w_i\kappa_N(D_i)$, which is exactly
$[p\ge c]$ under the one-hot promise. This finite weighted sum of safe
annular obligations is the query interface. The potentially unsafe
large rectangle $[c,S]\times[\lceil N/S\rceil,\lfloor N/c\rfloor]$
is not supplied as an equivalent modular query without an independent
zero-row certificate.

Define the readable event $R$ to mean that the actually completed,
validated acquisition makes $w$ constant on the surviving one-hot
labels, with its correct original value. Either value is useful. If it
is one, every retained candidate lies to the right; if it is zero, every
retained candidate lies to the left. Therefore

$$
                    R\quad\Longrightarrow\quad
                    M'\le\lfloor2M/3\rfloor\le2M/3.
$$

This bound is independent of the unknown location of $p$. It also holds
when $C'$ was already made smaller by other sound relations. A linear
readout is a sufficient way to realize $R$, but constancy on the exact
one-hot candidates can be stronger than linear membership.

If acquisition is inconclusive or the cut remains unreadable, retain
only actually certified new information. It may yield a smaller sound
intersection; otherwise keep $C'=C$. A resource exit supplies no invented
value. The event $R$ concerns a completed readable result under the real
guards, not readability of an ideal unlimited calculation whose cost
was never paid.

## 4. The arithmetic readable-cut law that would suffice

Let $\mathcal H_t$ contain the fixed input, all retained geometry,
candidate filters, relation proofs, failed proposals and other state
before an active attempt. The next central-rank choice is public and
uniform as above. Suppose a positive function $\rho(n)\le1$ satisfies

$$
                  \Pr(R_t\mid\mathcal H_t)\ge\rho(n)
$$

at every reached history with $M_t>B(n)$. If a bounded rank sampler is
used, its rejection failures are included in this probability. No
independence from the acquired geometry or earlier readable events is
assumed. Since all outcomes preserve $M_{t+1}\le M_t$,

$$
 \mathbb E[M_{t+1}\mid\mathcal H_t]
 \le\tfrac23M_t\Pr(R_t\mid\mathcal H_t)
       +M_t\bigl(1-\Pr(R_t\mid\mathcal H_t)\bigr)
 \le(1-\rho(n)/3)M_t.
$$

Thus the candidate-mass tail theorem applies with $\delta=\rho/3$.
It gives an exponential threshold tail and all fixed moments of the
number of attempts. With the exact complete-alignment rebuild and
$E_t,q_t=O(n+t)$, its conditional expected rebuild cost is

$$
                         \widetilde O((n/\rho(n))^7),
$$

plus separately paid preparation/policy work and
$O(B(n)\,\mathrm{poly}(n))$ final divisor enumeration. The exponent
accounts for summing a sixth-degree rebuild bound over a random number
of growing partitions. It does not insert a mean partition size into a
nonlinear cost. The cut sampling and endpoint operations above fit
lower-degree paid costs; any additional policy work must be priced too.

For this conclusion, the policy continues with valid transitions until
the threshold or a verified factor is reached. Capped and unreadable
attempts are charged and may retain unchanged mass. The proposed policy
**persists inserted cuts**, including cuts from failed acquisitions;
this makes the additive count $O(n+t)$ literal and prevents old
certificates from losing their coordinate meaning. Sampling an existing
cut is permitted and may produce no new information; the claimed
$\rho$ law must cover such histories as well.

Resetting failed refinements is a different policy. It must either keep
the required finer coordinates/proofs explicitly, or separately price
their loss and re-acquisition. It cannot claim both a smaller retained
partition and free reuse of certificates that require discarded cuts.
In particular, an unresolved stop is not threshold completion.

The sampler and the implication from readability to one-third mass
removal are exact. The missing theorem is a fixed-input, actual-history
lower bound on readable central cuts at their fully paid acquisition
cost. Random pivots or scan order in an unchanged complete menu do not
supply it. This proposal changes the public partition through actual
candidate ranks, but it does not yet prove that such changes usually
make the cut readable.
