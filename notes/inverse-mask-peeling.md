# Exact matched-mask peeling and acquired boundary corrections

Matched inverse masks admit a cheap parity computation. This note
acquires the correction when the masks are only approximately matched,
and identifies where that operation helps and where it does not. The
construction is implemented in
[inverse_boundary_parity.py](../code/inverse_boundary_parity.py), with
bounded checks described in §6. No general factoring bound is claimed.

Let $M=2^m$, $m\ge1$, and let $G$ be its odd residue representatives.
All sets below are subsets of $G$. For odd public $N$, put
$f(a)=Na^{-1}\bmod M$ and

$$
 K(I,J)=\#\{a\in I:f(a)\in J\}.
$$

Interval notation means its odd members. Scale multiplication is modulo
$M$ throughout unless an ordinary integer equality is explicitly stated.

## 1. Exact rectangle peeling

Choose a public odd scale $u$ and set

$$
 T=u^{-1}J,\qquad S=I\cap T,\qquad g(a)=u^{-1}Na^{-1}.
$$

The graph test becomes $a\in I$, $g(a)\in T$, and $g$ is an involution.
The matched rectangle $S\times uS$ is contained in $I\times J$.
The three rectangles

$$
 S\times uS,\qquad (I\setminus S)\times J,
 \qquad S\times(J\setminus uS)
$$

partition $I\times J$. Thus their inverse-graph counts add over the
integers. Only the first term has the immediate involution parity rule:

$$
 K(S,uS)\equiv\#\{a\in S:a^2=u^{-1}N\}\pmod2.
$$

The roots must stay in $S$. There are at most four for an odd target
modulo $2^m$, and the existing
[root routine](../code/inverse_involution_parity.py) acquires them by
lifting. This fixed-point count is not the full integer count of the
matched rectangle.

Peeling one selected residual rectangle creates at most two residual
rectangles. After $k$ individual peel operations, at most $k+1$ residual
rectangles remain. This counts operations rather than rounds: applying a
peel to every rectangle can still double the number in each round.
Mask acquisition and evaluation must be charged as well. Intersections,
complements, and scaled preimages are compact predicates, but repeatedly
substituting predicates is not automatically a small explicit interval
list or a cheap membership circuit.

Even one ordinary scale can destroy interval closure. If $u=3$ does not
wrap and $J=3I$'s enclosing interval, then $S=I$ and the target residual
is $J\setminus3I$. It has a number of interval components proportional
to $|I|$: every third odd position is deleted. A progression-complement
descriptor stays short, so this is an interval-list obstruction, not a
general representation lower bound.

## 2. A concrete boundary correction instead of recursive rectangles

Write

$$
 A=I\setminus T,\qquad B=T\setminus I,\qquad S=I\cap T.
$$

Separate the source into $A$ and $S$, then use $g^{-1}=g$ on the
remaining $S$-to-$B$ edges. The exact parity identity is

$$
 \boxed{
 K(I,J)\equiv
 \#\{x\in S:x^2=u^{-1}N\}
 +\sum_{x\in A}[g(x)\in T]
 +\sum_{y\in B}[g(y)\in S]\pmod2.}
$$

Every boundary word is tested once. The two sums correspond to disjoint
sets of original graph edges; no independence or approximate cancellation
is used. Their combined candidate set has size

$$
 D(u)=|I\mathbin\triangle u^{-1}J|
     =|I|+|J|-2|I\cap u^{-1}J|.
$$

Equivalently, the unmatched graph edges inject into this symmetric
difference: map an edge's source $x$ to $x$ when $x\notin T$, and to
$g(x)$ otherwise. The two cases land in $A$ and $B$, respectively, and
the second map is injective because $g$ is. This explains the boundary
size bound, but the displayed formula also specifies the actual evaluator.

For ordinary interval masks, **the size $D(u)$ is publicly acquired in
polynomial bit work for every supplied scale**. List the odd source
interval as $a_0+2i$, $0\le i<n_I$. Then

$$
 |S|=\#\{i<n_I:(u(a_0+2i)\bmod M)\in J\},
$$

which is one call to the existing
[modular progression counter](../code/carry_interval_counts.py).
Thus choosing a scale does not require enumerating its intersection.

The correction words are acquired exactly as follows.

* A prefix of the odd source interval contains $k$ words and a known
  floor-sum intersection count; subtracting gives its $A$-count. Binary
  search on these monotone prefix counts unranks each word of $A$.
* For $B$, enumerate instead the corresponding words $y\in J$ for which
  $u^{-1}y\notin I$. Its prefix counts have the same floor-sum form.
  Map each output to $u^{-1}y$. The map is bijective, so this neither
  repeats nor omits boundary words even though their mapped order changes.
* At most four lifted roots are tested for membership in $S$. Each
  acquired correction word needs one inverse and the displayed mask tests.

Using elementary arithmetic, $O(m)$ prefix-count calls per unrank and
$O(m^3)$ per floor-sum count give a conservative total
$O((D(u)+1)m^4)$ bit-work bound, with separately charged input reduction.
Boundary words and the parity accumulator can be streamed. A resource
policy may acquire $D(u)$ first and reject the chosen representation
before any boundary enumeration when it exceeds a declared cap.

A supplied finite scale catalogue can likewise be scored exactly before
enumeration. For $c$ scales its acquisition costs $O(c\,\mathrm{poly}(m))$;
selecting the smallest $D$ then has the stated correction cost. Publicly
finding a useful scale is still part of the algorithm. This is a
parameterized parity evaluator, not a free minimum over all odd scales.

As a genuine large-set example, take $u=1$ and two equal-length intervals
whose endpoints differ by $d$, without wrapping. Their odd-set symmetric
difference has at most $|d|+2$ members, irrespective of the interval
length. The formula evaluates their inverse-intersection parity in
polynomial work when $|d|$ is polynomial in $m$, even if the intervals
contain exponentially many words. It does not require square-zero charts.

## 3. Rational scales have acquired progression masks

There is a second useful representation for $S$. Supply coprime positive
odd integers $A_0,B_0$ and set $u=A_0B_0^{-1}\bmod M$. A matched pair
$(a,b)$ obeys

$$
 B_0b-A_0a=\ell M.
$$

For $a\in[L_I,U_I)$ and $b\in[L_J,U_J)$, the public endpoints give
the inclusive winding range

$$
 \left\lceil\frac{B_0L_J-A_0(U_I-1)}M\right\rceil
 \le\ell\le
 \left\lfloor\frac{B_0(U_J-1)-A_0L_I}M\right\rfloor.
$$

Empty intervals are handled first. The number $W$ of candidate windings
is at most

$$
 W\le\left\lfloor
       \frac{B_0|J_{\rm int}|+A_0|I_{\rm int}|}{M}
       \right\rfloor+2
 \le A_0+B_0+2,
$$

where the lengths on the left are ordinary interval lengths. The actual
range can be much smaller than the numerator/denominator values; it is
that range which should be acquired and charged.

For each $\ell$, solve
$a_\ell\equiv-\ell M A_0^{-1}\pmod{B_0}$, with the modulus-one case
handled directly, and put
$b_\ell=(A_0a_\ell+\ell M)/B_0$.
All integer solutions are

$$
 a=a_\ell+B_0t,\qquad b=b_\ell+A_0t.
$$

Because $M$ is even and $A_0,B_0$ are odd, the two base values have the
same parity. Choose $e\in\{0,1\}$ making $a_\ell+B_0e$ odd, and write
$t=e+2z$. The result is one progression pair

$$
 a=\alpha_\ell+2B_0z,\qquad
 b=\beta_\ell+2A_0z,
$$

restricted by the intersection of two ordinary integer intervals in
$z$. This restriction can be empty; negative base values and indices
are harmless before the interval guards are imposed. Distinct windings
give disjoint matched assignments. Thus $S$ has an exactly acquired union
of at most $W$ progression segments, with counts and rank/unrank obtained
from their lengths. The cost is polynomial in the actual $W$, supplied
bit widths, and arithmetic acquisition, not in $\log W$ alone.

For an integer scale $u=k$ with no wrap on $I$, this reduces to the simple
interval

$$
 S=I\cap[\lceil L_J/k\rceil,\lceil U_J/k\rceil),
$$

with odd members retained; $uS$ is its step-$2k$ progression image.
This representation is useful for explicit residual masks. It does not
make many arbitrary simultaneous progression-complement restrictions
one floor-sum interval query.

### Every nonwrapping matched mask is one rational ray

There is a stronger acquisition theorem for the actual nonwrapping box,
with **no small-rational-scale hypothesis**. Suppose
$I\subseteq[1,A)$, $J\subseteq[1,B)$ and $AB\le M$. If two matched
points satisfy $b_i\equiv ua_i\pmod M$, then

$$
                 a_1b_2\equiv a_2b_1\pmod M.
$$

Both crossproducts are positive and below $M$, so they are equal as
integers. If a matched point exists, acquire one by the floor-sum count
and prefix unranking of §2. Write it as $(a_0,b_0)=(dr,ds)$ with
$d=\gcd(a_0,b_0)$ and $\gcd(r,s)=1$. All these integers are odd.
Every matched point has the form $(rt,st)$ for an odd positive integer
$t$. Conversely, dividing $udr\equiv ds\pmod M$ by the unit $d$ gives
$ur\equiv s\pmod M$, so every such pair satisfying both intervals is
matched. Thus the whole mask is exactly

$$
 (a,b)=(rt,st),\qquad t\text{ odd},\qquad
 \max(\lceil L_I/r\rceil,\lceil L_J/s\rceil)
 \le t<
 \min(\lceil U_I/r\rceil,\lceil U_J/s\rceil).
$$

There is one progression, not a winding list. Counting, acquiring one
point, taking its gcd and acquiring this descriptor cost polynomial bit
work, independently of how large the original modular scale is. This
identifies the exact structure of an acquired matched mask in a factor
box; it does not acquire the inverse edges outside that mask.

It also limits near-perfect alignment. If $I,J$ each contain $n\ge2$
odd points and $|S|>n/2$, then $r=s=1$ and hence $u=1\pmod M$.
Indeed, an odd primitive coefficient at least three permits at most
$\lceil n/3\rceil\le n/2$ multiples within its interval's consecutive
odd positions. The cardinality condition matters: singleton masks can
match perfectly on a nontrivial ray.

## 4. What a matched block can reveal in a unique factor box

Assume now that $I\times J$ is a nonwrapping box containing exactly one
proper ordered factor pair $(p,q)$ of a distinct odd semiprime $N$.
If a contained matched block $S\times uS$ contains $(p,q)$, its
involution partner is

$$
                     (u^{-1}q,up).
$$

That partner lies in the same original box and has product $N$ modulo
$M$, hence product $N$ as an integer by the box bounds. Uniqueness forces
it to be $(p,q)$. Therefore

$$
                            up\equiv q\pmod M.
$$

The true edge is then a fixed point of the matched involution and is
found by the masked square-root computation. A matched block with no
selected root has no true edge at all under this promise, not merely an
even number of edges. Overlapping root-free blocks can consequently be
discarded as empty regions without pretending their parity cancellations
are independent. Outside the unique-edge promise, only the parity
identity is available and overlapping removals need exact accounting.

For the rational scale of §3, true-edge visibility requires
$A_0p\equiv B_0q\pmod M$. If both products are below $M$, this is the
ordinary equality $A_0p=B_0q$. With $A_0,B_0$ coprime and $p,q$ distinct
primes, it forces $A_0=q$, $B_0=p$. Integer scales without wrap cannot
contain the edge at all. Small reduced rational scales with these
product bounds therefore remove empty regions rather than directly
reveal the factor. This conclusion concerns that scale class; a modular
scale with wrap need not have a small ordinary ratio representation.

Uniform scaling is also a weak direct discovery law here. Exactly one
unit scale is $q p^{-1}$, so a uniformly selected odd scale contains the
true edge in its full matched block with probability $1/|G|=2^{1-m}$.
Separately, transitivity of unit multiplication gives

$$
             \mathbb E_u|I\cap u^{-1}J|=|I||J|/|G|.
$$

Neither identity says that a carefully selected public geometric scale
is useless; it rules out attributing a favorable discovery rate to
uniform scaling alone.

## 5. A limitation of boundary size and of removed grid area

The acquired boundary parameter always satisfies

$$
                    D(u)\ge\bigl||I|-|J|\bigr|.
$$

In the current proper-factor bisection interface, the source has roughly
$\sqrt N$ possible integers and the target roughly $N$. Hence $D$ is
$\Theta(N)$ for every scale before further restrictions. The boundary
enumerator of §2 would be worse there than the existing square-root-scale
chart bound. Its positive near-alignment family must not be advertised
as a new factoring rate on these tall boxes.

Even balancing the two masks does not by itself fix this mechanism.
For **disjoint positive nonwrapping interval masks**, each containing at
least two odd points, the ray theorem proves

$$
                         D(u)\ge\min(|I|,|J|)
                         \quad\text{for every scale }u.
$$

If the matched set is empty this is immediate. Otherwise, if some
primitive ray coefficient is at least three, its side of $S$ has at most
half the interval's odd points. Substituting in
$D=|I|+|J|-2|S|$ gives at least the other side's cardinality. If both
coefficients equal one, the matched points require $a=b$, excluded by
disjointness. Hence on these oriented factor boxes, boundary enumeration
cannot even improve its candidate-count parameter over directly checking
the smaller mask. This is a limitation of this particular correction
algorithm, not a lower bound for another inverse-count representation.

There is also an elementary limit on a proposed area-shrinking argument.
Every contained matched block removes $|S|^2\le|I|^2$ grid pairs from the
original rectangle, since multiplication by $u$ is injective. Removing
half an $|I|\times|J|$ box therefore requires at least
$|J|/(2|I|)$ individual matched blocks. This holds for arbitrary chosen
scales and overlapping deletions. It is a lower bound for that geometric
progress measure only, not for inverse counting or factoring.

Partitioning the target into source-sized pieces can improve mask
balance, but the number and acquisition of those pieces must be charged.
The next useful closure theorem would aggregate the resulting residual
pieces, or exhibit a different publicly acquired correction measure that
stays small on the actual nonwrapping prefix queries. The operation now
available is explicit: exact matched-mask acquisition, exact boundary
size, and exact boundary-rank readout when that size is small. The
remaining question is how multiplication-specific geometry makes that
operation useful along the visited factor-query chain.

## 6. Implemented acquisition, caps and declared controls

The new API is
`inverse_boundary_parity(N,m,incoming,target,scale=1,caps=...)`.
It returns `value_mod2` only on `complete`. A resource exit retains its
acquired descriptor, paid work, completed boundary witnesses and active
word, with no parity answer. It never reports the root count as the full
inverse-pair count.

The predetermined policy has two branches. If the reduced scale is one,
ordinary interval intersections and differences acquire $S,A,B$ directly,
and their odd words are streamed. This avoids unnecessary floor sums and
rank searches. Otherwise the implementation uses exactly the floor-sum
prefix acquisition and rank binary searches of §2. There is no search for
a favorable scale or a hidden enumerator for difference sets.

It acquires $D$ before roots, inverse images, or boundary enumeration and
stops if $D$ exceeds the declared boundary cap. The defaults are 4096
modulus bits, 8192 supplied integer bits, 4096 boundary words, 100,000
prefix-count calls and 2,000,000,000 selected bit-work units. Adapters
charge the frozen floor-sum, inverse and root routines at their existing
arithmetic counters; boundary acquisition, unranking, membership and trace
payload are charged as well. These are selected logical work proxies,
not CPU counts or strict physical-allocation ceilings. Retained trace
payload is $O((D+1)m)$ bits, with Python object overhead additional.
For scale one the direct-difference path has the better ordinary bound
$O((D+1)m^2)$ after input reduction, using the existing quadratic-bit-work
inverse/root routines. The general conservative bound remains
$O((D+1)m^4)$.

The [declaration](../code/results/inverse-boundary-parity-declaration.json)
was saved before any call to this new producer. One completed run of the
[checker](../code/check_inverse_boundary_parity.py) produced the
[frozen result](../code/results/inverse-boundary-parity-checks.json):

| Control | Count |
| --- | ---: |
| Every odd $N,u$ and interval pair at widths 1–3, plus fixed-seed width-4–8 controls | 33,976 |
| Literal source words used for independent inverse parity | 54,971 |
| Literal boundary words checked for unique complete acquisition | 72,064 |
| Bit-work, boundary, prefix-call and input cap controls | 1,251 |

Small references use literal inverse maps and independently construct
$S,A,B$, all roots, and every boundary contribution. They import neither
the floor-sum nor the root routine as a reference oracle.

Four actual-width controls fix $N=2^m-159$, $u=1$,
$I=[M/4,3M/4)$, and $J=I+d$, before execution:

| Modulus bits $m$ | Shift $d$ | Acquired $D$ | Exact parity | Selected work |
| ---: | ---: | ---: | ---: | ---: |
| 2048 | 0 | 0 | 0 | 79,799,263 |
| 2048 | 2 | 2 | 1 | 198,885,701 |
| 4096 | 0 | 0 | 0 | 318,982,100 |
| 4096 | 2 | 2 | 1 | 794,864,954 |

These controls contain exponentially large masks but use the direct
scale-one path. Their independent reference acquires the entire root
set by branching bit lifts, then checks the at-most-two boundary words
using ordinary modular inverses. The saved producer times are about
0.006 seconds at width 2048 and 0.012–0.013 seconds at width 4096.
No primality or factorization claim is attached to these public integers,
and these boxes do not satisfy the nonwrapping product bound.

Two further predeclared controls use tall nonwrapping box shapes at
modulus widths 2048 and 4096, with $n=\lfloor2m/3\rfloor$,
$N=2^n-159$, $I=[2,\lfloor\sqrt N\rfloor+1)$ and $J=[2,N)$.
They reject on the acquired boundary size before any inverse, root or
boundary enumeration. Their public input widths are 1365 and 2730,
respectively; they are not 2048-/4096-bit factorization trials. This
records the limitation from §5 instead of disguising it with an easy
large mask.

Reproduce into new local files:

```sh
python3 code/check_inverse_boundary_parity.py \
  --declaration code/results/inverse-boundary-parity-declaration.local.json \
  --output code/results/inverse-boundary-parity-checks.local.json
```

The finite residual identity and injection bound are checked in
[MaskedOrbitPeeling](../formalization/Wimmelbilder/MaskedOrbitPeeling.lean).
The two explicit correction sums and their acquired enumerator are
ordinary proofs and checked Python. The supplied primitive-ray bridge
is checked in [BoundedScaleRay](../formalization/Wimmelbilder/BoundedScaleRay.lean);
the gcd acquisition and odd-unit specialization are ordinary steps here.
These modules do not formalize the Python cost ledger, the whole boundary
algorithm, or a uniform arithmetic progress law.
