# Constant-geometry descent using compiled endpoint pools

The [endpoint-pool compiler](fixed-template-endpoint-seed-compilation.md)
can be used repeatedly without accumulating all earlier partition cuts.
Keep a certified current interval containing the smaller factor, split it
at a median odd rank, and retain only the selected child after a readable
query. Every trial then has constant base geometry. Under an actual-history
law that a public template has a nonempty good endpoint pool with probability
at least $\eta(n)$, the true class needs at most $n/\eta(n)$ trials in
expectation. There is no $\eta(n)^n$ penalty.

This is a conditional algorithmic theorem. The template-existence law is
not proved here. It changes the policy by discarding earlier global rows;
their lost information cannot be used for free. No implementation, numerical
call or modification of a frozen experiment is asserted.

## 1. Current intervals have exact safe factor counts

Fix $N=pq$ for distinct odd primes $p<q$, put
$n=\mathrm{bitlength}(N)$, $K=2^n>N$ and $S=\lfloor\sqrt N\rfloor$.
Choose a public dyadic class

$$
 [L,\min(2L-1,S)],\qquad L=2^h\ge2,\quad L\le S.
$$

For now assume the additional true-class premise $p$ belongs to this class.
An accepted state retains an integer interval $C=[\ell,r]$ inside it,
containing $p$, and the certificates of that containment. In particular
$2\le\ell\le r\le S$ and $r<2\ell$. Its safe reciprocal window is

$$
 B_C=[\lceil N/r\rceil,\lfloor N/\ell\rfloor],\qquad
 D_C=1_C\otimes1_{B_C}.
$$

For any integer pair in this rectangle,

$$
 0<xy\le r\lfloor N/\ell\rfloor<2N<N+K.
$$

Since $N-K<0$, the only product in this range congruent to $N$ modulo $K$
is $N$ itself. The source lies in $[2,S]$, where the only divisor of this
semiprime is $p$. Therefore its original inverse-kernel parity is exactly
$[p\in C]$, which is one under the retained promise. An empty integer or
odd window contributes zero; a true-factor source interval cannot have an
empty window.

Let $M$ be the number of odd points of $C$. If $M\ge2$, list them as
$d_1<\cdots<d_M$, take $j=\lfloor M/2\rfloor$, and set $c=d_j+1$.
The children are $C_-=[\ell,c-1]$ and $C_+=[c,r]$, with odd masses $j$
and $M-j$. Each remains inside the same dyadic class and obeys the same
ratio and no-wrap bound. Give each its own reciprocal window and safe
tensor $D_-,D_+$.

The child-count promise is derived, rather than assumed independently:

$$
                   \kappa_N(D_-)+\kappa_N(D_+)=\kappa_N(D_C)=1.
$$

For the coefficient version, both child windows lie in $B_C$. In a child's
lower omitted strip, $y<\lceil N/r_{\rm child}\rceil$ forces $xy<N$;
in its upper omitted strip, $y>\lfloor N/\ell_{\rm child}\rfloor$ forces
$xy>N$. All these pairs still lie in the safe parent rectangle, whose
product is below $N+K$. Thus the omitted strips are exact modular range
zeros, and $D_C=D_-+D_+$ modulo these valued zero rows. Keep their full
coefficients and the parent promise's provenance.

The actual target is the safe tensor $D_+$, not an enlarged unsafe rectangle.
Its value is $[p\in C_+]$. A readable value therefore selects the child
containing $p$, whose mass is at most $\lceil M/2\rceil$.

## 2. Constant geometry and paid certificate retention

Build the trial's base full odd-index partition using only the current
two child sources/windows and the fixed domain ends. There are at most
three source cuts and four window cuts. Include $0,P=K/2$ and odd-index
cut $1$ to retain the point $\{1\}$. Hence there are at most ten distinct
cuts and at most nine nonempty base cells. The parent window's two outer
cuts are already among the child-window cuts. Empty-window and empty-odd
cuts are retained as required; they do not increase this constant bound.

The original local family for this trial consists of the two safe child
obligations, so $q=2$. Supply a fixed number $k$ of modular overlays and a
public finite scale list. The refined atom count is at most $9\,2^k$,
independent of the number of past accepted cuts and of the input width.
Use the restricted known menu of the endpoint compiler; requested targets
are not inserted as known equations.

On a completed readable trial, retain the chosen child, its derived
count-one/containment certificate, and enough prior certificates to justify
that derivation from the original conditional class premise. The global
overlay rows and unused coordinates can then be discarded. The next trial
does not claim to retain the entire old local relation family or old global
span. It uses only the certified current interval promise.

There are at most $\lceil\log_2 M_0\rceil\le n$ accepted nonterminal
refinements: after $s$ such steps the mass is at most
$\lceil M_0/2^s\rceil$. Thus the retained proof chain has at most $n$
links, although each link's construction, storage, verification, indexing
and any remapping must still be charged. It is not part of the constant
geometric dimension. Failed trials retain no new accepted interval or
global rows; their full cost and any required failure log are paid.

At mass one, the unique odd candidate is explicit. Test
$1<d<N$ and $d\mid N$ before returning it. This succeeds in a true class.
Terminal candidate extraction and division are included in the cost bound
or charged as a separate polynomial term.

## 3. The actual template-existence hypothesis

At every reached active true-class history, draw a public template with
fixed $k$, fixed-size base geometry as above, normalized $O(n)$-bit affine
data, and an explicit scale list of polynomial length. The coefficients
and scales are fixed during that template's endpoint search. Apply the
exact compiler to find a readable endpoint seed or certify that none exists
for this template. A growing scale list uses the bounded-scale-witness
existence/search algorithm, not a uniform sample from a compiled union.

Assume that, at each such actual history,

$$
 \Pr\{\text{the selected legal template has a nonempty GOOD pool}
                    \mid\mathcal H\}\ge\eta(n)>0.
$$

Also assume the full trial costs at most $B(n)$, including template
sampling, every successful or empty-pool compilation, selected row values,
certificate acquisition, proof-history maintenance and required output.
The same bound must cover trials under false classes. A bounded sampler
may count a draw-cap failure as unsuccessful, but then that loss belongs
in the displayed probability. An uncapped rejection sampler's finite mean
is not a deterministic all-outcome cost cap.

Here a legal template in GOOD must complete its exact compilation and
valued readout within the declared bound. If a resource guard can instead
interrupt that work, the probability premise must refer to completed useful
trials, including that loss; nonemptiness alone would not suffice.

Exact compilation removes the density of good endpoints from this law:
whenever GOOD is nonempty, the compiler finds a seed and acquires its actual
target value. A true-class trial of that kind completes a certified median
step. Empty GOOD, resource failure or an inconclusive result keeps the
accepted interval unchanged. The arithmetic lower bound on the probability
of a **nonempty template** remains the substantive unproved hypothesis.

Let $\tau$ count trials until the true class reaches a verified singleton.
For a finite horizon, the expected number of useful trials is at least
$\eta\,\mathbb E\min(T,\tau)$, by conditioning at each reached trial.
The pathwise number of useful trials is at most $n$. Consequently

$$
 \mathbb E\min(T,\tau)\le n/\eta,
 \qquad \mathbb E\tau\le n/\eta.
$$

The limit also gives almost-sure completion. This proof permits correlations
between templates, profiles and past outcomes, provided the stated law holds
at the actual reached histories. It never demands $n$ consecutive successes;
successful interval refinements are retained while failed trials retry.

## 4. A public class selector pays for every false class

There are $J=O(n)$ publicly acquired nonempty odd dyadic classes,
exactly one of which contains $p$. Pad their list with dummy failing slots
to a power-of-two size $\Lambda$, where $J\le\Lambda<2J$ (and $\Lambda=1$
if $J=1$). A fixed-length fair-bit draw selects a slot exactly uniformly;
no rejection loop is hidden in the all-outcome cap. Charge the list,
padding, draw and dummy outcomes. For a genuine class, run a fresh pass
for at most

$$
                         H\ge2n/\eta
$$

trial slots. In the true class, Markov's inequality gives completion by
this cap with probability at least $1/2$. Including terminal verification,
a class pass has a declared all-outcome cost $O(HB)$; bounded setup and
terminal costs are absorbed or added explicitly.

A false class's count-one premise is false. It can yield a contradiction,
an inconclusive result, or formally consistent readouts under that premise;
none is accepted as a factor. Any retained interval there remains inside
the selected class, so a singleton not dividing $N$ fails final verification.
Contradiction or premature failure may end that pass early. All its work
is paid, and no generic status is treated as a proved empty-class value.

Each fresh capped slot pass therefore returns a verified factor with
probability at least $1/(2\Lambda)$ and costs $O(HB)$ on every outcome.
Repeating gives expected total work

$$
                         O(\Lambda nB(n)/\eta(n)),
$$

plus any explicitly separated preparation/verification costs. The classes
share the fixed public input; they do not share uncharged failed state.

## 5. The algorithm need not know the useful-template rate

Use stages $j=0,1,\ldots$ with $H_j=2^j n$ trial slots per class pass.
At each stage make at most $4\Lambda$ fresh class passes, stopping only on
a verified factor, then double the cap. For analysis, let $j_*$ be the first
stage with $H_{j_*}\ge2n/\eta$; then $H_{j_*}<4n/\eta$.

At and beyond this stage, conditional failure of one entire stage is at most

$$
 \left(1-\frac1{2\Lambda}\right)^{4\Lambda}\le e^{-2}<\frac14.
$$

Reaching stage $j_*+t$ has probability at most $e^{-2t}$, while its work
bound is $O(\Lambda\,2^tH_{j_*}B)$. The product is summable because
$2e^{-2}<1$. Earlier stages form a geometric work sum. Thus the same
$O(\Lambda nB/\eta)$ expected order holds without supplying $\eta$ or a
polynomial degree to the algorithm.

This statement uses the full all-outcome pass bound, including setup,
budget handling, random draws and output. Failure records may be streamed
and discarded rather than retained as an ever-growing randomly accessed
cache. If an implementation instead incurs extra work depending on the
stage or trial index, that work must be included in the pass bound; fixed
polynomial factors in their bit lengths give the corresponding logarithmic
factors, not free overhead. The schedule does not authorize retries of a
frozen experiment.

For polynomial $B$ and inverse-polynomial $\eta$, this is a conditional
expected polynomial-time route. Its arithmetic existence law is for the
actual interval-only, row-discarding policy, and cannot be borrowed from a
policy that retains all failed refinements or all earlier alignment rows.
Constant geometry and exact endpoint search make each trial acquired and
priced; they do not prove that useful templates occur.

The checked arithmetic core is
[`ConstantGeometryDescent.lean`](../formalization/Wimmelbilder/ConstantGeometryDescent.lean).
It derives the actual safe-box equivalence, child partition and finite
count/parity identities, then the physical odd-median split and shifted-mass
termination bound. The [formalization scope](constant-geometry-descent-formalization.md)
separates these facts from semiprime containment, coefficient certificates,
endpoint compilation, probability, class selection and runtime.
