# Acquiring the alternating-carry transform join

The [bit-reversed boundary construction](bit-reversed-boundary-support.md)
left a normalization over the actual input digits after imposing the
remaining MID-to-IB transform equations. That join can now be sampled
exactly in polynomial expected bit work. The construction acquires both
sides simultaneously on shared input digits; it retains the unjoined
IB-to-carry and carry-to-carry endpoints.

The principal construction uses smaller coefficient and carry boxes
that provably retain every global solution. Their carry fibers have
exactly constant sizes, giving an exact partial-join count and sampler.
A separate extension samples the original inclusive coefficient law
with at most four rejection trials in expectation. The two distributions
are distinguished below. No normalization oracle or useful global factor
probability is assumed.

The supporting [BoundedResidueFiber core](bounded-residue-fiber-formalization.md)
checks actual quotient/remainder bijections, the half-open and inclusive
residue counts, and both carry-range inequalities used below. The
source-specific pair congruences, complete fibers, input masks, joins,
samplers and bit-cost conclusions remain ordinary proofs.

## 1. Source parameters and the precise partial join

Use the actual source parameters

$$
A=2^{s+1},\quad h=A/2,\quad L=A^2/2=2h^2,\quad
B=2^L,\quad W=L^2,\quad M=B^4+1,\quad H=2B^4.
$$

The input $N$ is odd and $N<2^n\le2^W=B^L$.
Write the two candidate inputs as

$$
P=\sum_{u<L}p_uB^u,\qquad Q=\sum_{v<L}q_vB^v,
\qquad 0\le p_u,q_v<B.
$$

Their actual forward product coefficients are

$$
f_j(P,Q)=\sum_{u+v=j}p_uq_v,
\qquad 0\le j<2L=A^2.
$$

They are acquired by an ordinary polynomial-length convolution.
Since $L\le B$,

$$
0\le f_j\le L(B-1)^2<B^4.
$$

Thus every actual product coefficient lies strictly below the extra
source residue $B^4$.

The public coloring and the inverse IB block are those proved in the
linked support note. Color $\gamma$ owns carry blocks with block index
$b\equiv\gamma\pmod2$. Each block has $A$ positions $j=i+Ab$.
Requiring its external MID-to-owned-IB messages to be the actual
forward messages is equivalent to fixing

$$
c_i=f_{i+Ab}(P,Q)\quad\hbox{when }i\equiv\gamma\pmod2.
$$

The other coefficient slots remain free in $[0,B^4]$. They are
incoming messages from external IB gates; equating them to those
external gates' outputs is a later join.

Every block has target digits $d_i\in[0,B)$ of $N$. Its run equations
are $\kappa_i+c_i=d_i+B\kappa_{i+1}$, with incoming carry in $[0,H)$.
The first source block has incoming carry zero; the last has outgoing
carry zero. All other block endpoints are free. The
[exact carry counter](bounded-carry-run-counting.md) acquires each
conditional count and its exact uniform sampler, including prescribed
coefficient slots and zero counts.

## 2. Smaller boxes retain every global solution

Restrict the currently free coefficients and incoming carries to

$$
                       0\le c<LB^2,\qquad 0\le\kappa<2LB.
$$

Every actual convolution coefficient lies in this smaller box.
Moreover, the carries of the actual full multiplication, started at
zero, satisfy $\kappa_j\le L(B-1)$: if this holds at one step, then

$$
\kappa_j+f_j\le L(B-1)+L(B-1)^2=LB(B-1).
$$

Division by $B$ proves the next bound. Thus the new carry box also
retains every global solution. The boxes are invariant for arbitrary
choices made by the restricted sampler, since

$$
\kappa+c<2LB+LB^2\le B(2LB)\qquad(B\ge2).
$$

This is a restriction of the original one-sided support, not a claim
that its complete support has become smaller by a change of notation.

Put $C=B^2$. A prescribed residue modulo $C$ has exactly $L$ lifts
in $[0,LC)$; a prescribed residue modulo $B$ has exactly $LB$ lifts
in $[0,LB^2)$. These lifts are acquired by an arithmetic progression,
not by searching the interval.

### Free even positions, fixed odd positions

Suppose a pair has free coefficient $x$, then fixed coefficient $f$,
with entering carry $\kappa$ and target digits $a,b$. The two digit
conditions are precisely

$$
x\equiv a+Bb-\kappa-Bf\pmod{B^2}.
$$

Each of its $L$ lifts is valid. The intermediate and outgoing
carries are the usual nonnegative quotients, and remain below $2LB$.
Consequently a whole run with $h$ such pairs and free incoming and
outgoing carries has exactly

$$
                         (2LB)L^h=2B L^{h+1}
$$

states, independently of the fixed coefficients and target digits.
Uniformly choose the incoming carry and then the quotient selecting
one of the $L$ lifts at each pair. Every full state has the same
probability, because every branch has the same number of continuations.

### Fixed even positions, free odd positions

Write $f_j$ for the fixed coefficient at position $2j$, and $a_j,b_j$
for the corresponding target digits. The carry entering that fixed
position must be congruent to $a_j-f_j$ modulo $B$.

With a free incoming carry there are exactly $2L$ choices for
its required residue. After the fixed step, let $z$ be the carry
entering the free coefficient $x$. For a nonfinal pair put
$r=[a_{j+1}-f_{j+1}]_B$. Enforcing the current free-position digit
and the next fixed-position digit is exactly

$$
                    x\equiv b_j+Br-z\pmod{B^2}.
$$

Again there are $L$ lifts. At the last free position there is no
next fixed digit, so only $x\equiv b_j-z\pmod B$ is required,
giving $LB$ lifts. The total is therefore

$$
                         (2L)L^{h-1}(LB)=2B L^{h+1}.
$$

If the incoming carry is pinned to zero, the run is empty unless
$f_0\equiv a_0\pmod B$. When that check passes its count is

$$
                                  L^{h-1}(LB)=B L^h.
$$

These arguments also give exact uniform samplers by choosing the
displayed progression quotients uniformly. They include $h=1$,
where the list of nonfinal pairs is empty. All quotient and residue
computations use polynomial-bit integers. The smaller-box carry-range
argument above applies to every generated path. Exact random interval
choices take polynomial expected bit work by binary rejection.

## 3. The initial input mask

Color zero owns the first block. Its only extra feasibility condition is

$$
                       p_0q_0\equiv N\pmod B.
$$

Since $N$ is odd and $B$ is a power of two, choose any odd $p_0$;
there is exactly one $q_0=[Np_0^{-1}]_B$. The inverse is acquired by
extended gcd. All other input digits are free. Thus this mask
$\mathcal M_0$ has exact size

$$
                         K_0=B^{2L-1}/2,
$$

and a direct uniform sampler. Outside this mask color zero's
conditional carry fiber is empty, even with the inclusive endpoint.
Inside it, the restricted fiber size is the constant

$$
                       D_0=B L^h(2B L^{h+1})^{h-1}.
$$

## 4. The terminal input mask

The last block begins at coefficient index $2L-A\ge L$. Every one
of its target digits is zero. With outgoing carry zero, nonnegativity
in the run equality forces the incoming carry and every coefficient
in this block to be zero. Its conditional count is therefore exactly
one if all its fixed odd-index coefficients vanish, and zero otherwise.

These fixed indices are
$2L-A+1,2L-A+3,\ldots,2L-1$. Nonnegative convolution gives an exact
support condition: no nonzero input-digit pair of opposite parity
may have index sum at least $2L-A+1$.

Let $t=L/2=h^2$ and $r=h-1$. Split each input into its even and odd
digit lists, each of length $t$. On each of the two independent cross
pairs

$$
(P_{\mathrm{even}},Q_{\mathrm{odd}}),\qquad
(P_{\mathrm{odd}},Q_{\mathrm{even}}),
$$

the largest nonzero indices must satisfy $i+j\le2t-h-1$.
Equivalently their numbers $a,b$ of leading zero digits satisfy
$a+b\ge r$. An all-zero list has leading-zero count $t$; since
$t\ge r$, this convention also covers empty supports correctly.

There are $h=r+1$ disjoint boxes:

* $a\ge r$, with $B^{2t-r}$ choices;
* for each $0\le i<r$, $a=i$ and $b\ge r-i$, with
  $(B-1)B^{2t-r-1}$ choices.

The second case fixes the top $i$ digits of the first list to zero,
its next digit to a nonzero value, and the top $r-i$ digits of the
second list to zero; every remaining digit is free. Thus the exact
count for one cross pair is

$$
Z=B^{2t-r}+r(B-1)B^{2t-r-1}
 =B^{L-h}(hB-h+1).
$$

The terminal mask $\mathcal M_1$ has size $K_1=Z^2$. Choose each
box by its displayed integer cardinality, then choose its free and
nonzero digits uniformly. This is an exact polynomial-expected-time mask
sampler, not a test on an unpriced list of inputs.

Outside $\mathcal M_1$ the last run is impossible. Inside it, that
run is unique and the other $h-1$ restricted runs have their usual
constant count. Hence the restricted color-one fiber size is

$$
                            D_1=(2B L^{h+1})^{h-1}.
$$

## 5. Separate extension to the original inclusive coefficient law

The original law uses free coefficients in $[0,B^4]$ and incoming
carries in $[0,2B^4)$. It has the same feasibility masks, but different
fiber sizes. First remove only the endpoint $B^4$, leaving the original
incoming-carry range. The progression counts in Section 2 become
$B^2$ for a two-digit residue, $B^3$ for a one-digit residue, and
$2B^3$ for the initial required carry residue. Hence the corresponding
exact baseline fiber sizes are

$$
\widehat D_0=B^{A+1}(2B^{A+4})^{h-1},\qquad
\widehat D_1=(2B^{A+4})^{h-1}.
$$

For the original free range $[0,B^4]$, a prescribed residue modulo
$B^2$ has $B^2$ or $B^2+1$ lifts. A prescribed residue modulo $B$
has $B^3$ or $B^3+1$ lifts. The extra lift occurs exactly at residue
zero. All the recursive carry bounds remain valid at the endpoint.

Let $w_\gamma(P,Q)$ be the product of the actual inclusive run
counts on color $\gamma$, acquired by the bounded carry counter.
On $\mathcal M_\gamma$, these endpoint-free choices give the lower
bound $\widehat D_\gamma$. Applying the upper lift count at every branch
gives

$$
1\le\frac{w_0}{\widehat D_0}
 \le(1+B^{-2})^{h(h-1)}(1+B^{-3})^h,
$$

$$
1\le\frac{w_1}{\widehat D_1}
 \le(1+B^{-2})^{h(h-1)}.
$$

The unique terminal run has no endpoint perturbation. Both bounds
are less than two. For an elementary uniform estimate, replace
$1+B^{-3}$ by $1+B^{-2}$ and bound the number of factors by
$h^2+h\le L$. Since $B^2=4^L>2L$,

$$
(1+B^{-2})^L
 \le\sum_{j=0}^{L}(L/B^2)^j
 <\frac{1}{1-L/B^2}<2.
$$

No average over inputs is used in this bound. It holds for every
fixed input pair in the explicit mask, including large carries and
zero fixed coefficients.

To sample the original first-MID join on one side, propose a uniform
input pair from $\mathcal M_\gamma$, compute $w_\gamma$ exactly,
and accept with probability $w_\gamma/(2\widehat D_\gamma)$. Acceptance is
at least $1/2$. After acceptance, sample each of its carry runs
uniformly using the exact counter, then reconstruct the boundary.
The resulting boundary law is exactly uniform: the input law is
proportional to its fiber size, and each fiber is sampled uniformly.
The exact total normalization is not required by this sampler.

## 6. Joining both transform sides on shared inputs

The two masks can also be imposed together with a paid count and
sampler. The terminal boxes constrain only parity-list indices at
least $t-r=h^2-h+1\ge1$. The two lowest actual input digits $p_0,q_0$
are therefore independent free digits in every box. They can be
replaced by the odd-inverse choice of Section 3 without changing any
terminal condition. The common mask has exact size

$$
              K=|\mathcal M_0\cap\mathcal M_1|=\frac{Z^2}{2B}.
$$

This quotient is integral: the terminal count has two explicit free
lowest-digit factors $B^2$, replaced by $B/2$ choices. Sampling the
terminal boxes with their original probabilities and making this
replacement gives the uniform common-mask law, since the same
factor $1/(2B)$ applies to every box.

For the smaller boxes of Section 2, every common-mask
input pair has exactly $D_0D_1$ pairs of carry configurations. The
partially joined network therefore has exact count $KD_0D_1$, acquired
in polynomial bit work, and an exact uniform sampler in polynomial
expected bit work.

For the original inclusive coefficients, the two fibers, conditioned
on the shared input pair, remain independent and satisfy

$$
\widehat D_0\widehat D_1\le w_0(P,Q)w_1(P,Q)
                         \le4\widehat D_0\widehat D_1.
$$

Propose a uniform common-mask input pair, compute both weights, and
accept with probability $w_0w_1/(4\widehat D_0\widehat D_1)$. The expected number of
trials is at most four. Sample both carry fibers uniformly after
acceptance and complete both local states. This gives the exact
uniform law on the original partially joined network, without its
unknown exact normalizer.

The equalities acquired here are substantive. The two sides share
the same complete FA inputs; all FA-to-MID messages agree. Every
owned IB gate receives its actual full forward MID vector, so all
MID-to-IB messages agree as well. The inputs to the carry gates from
external IB gates and the carries crossing block boundaries are
still represented by their separate endpoint values. They are not
declared equal by this construction.

## 7. Precision, cost and the remaining contraction

All counts and bounds above are integers, and the sampling probabilities
are rational numbers, with polynomial binary length: $W=O(n)$, $A,L$ are polynomial in
$n$, and the logarithms of $K,D_\gamma,\widehat D_\gamma,w_\gamma$
are $O(W+AL)$.
The input masks have $O(h)$ boxes per cross pair. Modular inversion,
convolution, the run counters and the forward/inverse transforms
have already been charged in polynomial bit work.

The principal smaller-box construction needs no rejection based on
input values: every proposed masked input has the same fiber size.
Its residual carry entropy across the two sides is explicitly

$$
\log_2(D_0D_1)
 =(A-1)L+(L+h-2)\log_2L+(A-2)
 =O(n^{3/4}+\sqrt n\log n).
$$

The input mask itself is still exponentially large; this entropy
calculation is not a factoring-time bound.

All factors of $D_0D_1=2^{A-2}B^{A-1}L^{L+h-2}$ are powers of two.
The progression choices in Section 2 therefore give an actual
bijection from a bit cube of this displayed dimension to the two
carry fibers, for each admitted input pair. This is a parametrization
with a paid forward map, not just a cardinality comparison.

For each rejection step of the separate inclusive-law extension,
draw an exact uniform integer below $2\widehat D_\gamma$ or
$4\widehat D_0\widehat D_1$ using binary rejection and compare it to
the acquired weight. Every trial has polynomial expected bit cost,
uniformly in its proposed input pair; its acceptance probability is
at least the stated constant. The subsequent carry and digit samplers
are exact. Hence the complete sampler has polynomial expected work
for every fixed $N$, with no average-input or finite-precision
sampling premise.

The original inclusive normalizer can also be approximated relatively
with polynomial expected bit work: its ratio to $2\widehat D_\gamma K_\gamma$ (or
$4\widehat D_0\widehat D_1K$) is the acceptance mean, bounded below by $1/2$ (or
$1/4$). Independent trials and elementary bounded-variable
concentration give relative error $\varepsilon$ and failure
probability $\delta$ using
$O(\varepsilon^{-2}\log(1/\delta))$ trials. This is an acquired
approximation to this positive partial-join count; an exact inclusive
normalizer is not asserted.

The smaller-box partial join also has an exact untruncated first-input
moment

$$
                D_0D_1\sum_{(P,Q)\in\mathcal M_0\cap\mathcal M_1}P.
$$

It is acquired by finite sums over the $h^2$ terminal box pairs.
In each box the lowest $P$ digit is uniform among the odd digits,
with mean $B/2$; its inverse determines $q_0$ but does not change
this marginal. Every other $P$ digit is fixed to zero, uniform in
$[0,B)$ with mean $(B-1)/2$, or uniform in $[1,B)$ with mean $B/2$.
Multiply the resulting place-weighted mean by the exact common-mask
box cardinality and sum. There are $O(h^2L)$ arithmetic terms of
polynomial bit length; no loop over $B$ or the input integers occurs.
This moment concerns the partial join, not the four fully matched
factor states.

For a supplied input pair, all remaining carry-chain equalities can
also be joined conditionally. They give the single global word
equality $\sum_{j<2L}c_jB^j=N$, with the checkerboard coefficients
already fixed as in Section 1. A free coefficient in $[0,LB^2)$ has
two base-$B$ digits and one top digit in $[0,L)$, independently.
Since $L\le B$, each column receives at most three such digits.
The arithmetic column carry has only three states: from $t\le2$,
$t+3(B-1)\le3B-1$. The same bounded-composition counts and high-tail
checks as in the carry note thus acquire this conditional count in
polynomial work. Its aggregation over the shared input digits is not
evaluated here, and the external IB-output equalities are still distinct.

Every global factor solution is retained by the restricted and
inclusive constructions. For a distinct odd semiprime, only four
fully matched global settings remain after all the omitted equalities
are imposed. This note supplies no inverse-polynomial probability
for those final equality tests, nor for the remaining marked sum.
The outstanding contraction is now the correlation of the actual
IB outputs with the still-free carry inputs and the adjacent carry
endpoints, on the explicitly acquired partially joined distribution.
