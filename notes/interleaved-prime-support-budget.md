# A computable prime-support budget for interleaved gcd repair

The [gcd-repaired source](interleaved-gcd-repair-source.md) admits
two additional paid operations. First, structured integer lifts can
remove every collision prime below a chosen public cutoff. Second,
an exact finite table of repeated slope residues gives a computable
upper bound for the expected logarithmic repair weight under the
actual fresh public multiplier choices.

The bound conditions on the actual accepted public source batch. It
does not assume that the terminal multiplier is uniform, factor the
slope-difference product, or establish that useful public batches are
frequent. A sufficiently small certificate gives a probability bound
for a necessary span condition, not for field admission.

All logarithms in this note are to base two. The numerical prime
filter cutoff is $P$, the numerical certificate sieve bound is $B$,
and the public multiplier amplitude is $H$. These are separate
parameters with separately charged costs.

The finite inverse, collision-pair image and exact forbidden-unit
count are [Lean-checked](prime-support-collisions-formalization.md).
The structured lifts, integer prime-power interpretation, adaptive
probabilities, expected-weight bound and complete cost analysis
remain ordinary proofs.

## 1. Structured lifts remove selected collision primes

Let $N=pq$ be a distinct-odd-prime semiprime, let $k\ge2$, and
use the repaired conic sampler with its $k(k-1)$ cross-image gates.
It supplies public $r_i,r_i+1$ and all $2k$ independent private
root fibers. Trial division through $16k^2+5$ remains part of that
source.

Choose an integer $P\ge1$, enumerate the primes up to $P$, and
test their gcds with $N$. A divisor is a proper factor and ends the
trial. Otherwise form the squarefree public integer

$$
                             Q=\prod_{\substack{\ell\le P\\ \ell\text{ prime}}}\ell,
                             \qquad \gcd(Q,N)=1.
$$

Acquire $Q^{-1}\pmod N$. Let $r_i'$ be the canonical integer
in $\{1,\ldots,N-1\}$ congruent to $Q^{-1}r_i$, and set

$$
 v_i=i+(2k+1)i^2,\qquad
 w_i'=r_i'+4Nv_i,\qquad w_i=Qw_i'.
$$

Then $w_i\equiv r_i\pmod N$, while every $w_i$ is divisible
by $Q$. The same compact ruler proves that the ordered nonzero
slopes

$$
                    h_{ij}'=w_j'-w_i',\qquad h_{ij}=Qh_{ij}'
$$

are distinct. For every integer multiplier $a$,

$$
                      ah_{ij}+1\equiv1\pmod Q.
$$

Thus no repair divisor can contain a prime dividing $Q$. This
holds for every multiplier choice and every repair history. The
terminal multiplier itself need not be coprime to $Q$; no such
condition is required.

Write $\mathcal H'$ for the $m=k(k-1)$ normalized slopes and
form

$$
 \Delta_0=\prod_{\{h',g'\}\subset\mathcal H'}|h'-g'|,
                  \qquad L=\mathrm{bitlength}(\Delta_0).
$$

The integer $\Delta_0$ is positive and has
$O(k^4(n+\log k))$ bits, where $n=\mathrm{bitlength}(N)$.
This bound has no extra $k^4\log Q$ term. Indeed the normalized
lifts $w_i'$ have the same size bound as the original compact
lifts, regardless of the value of their canonical residues.

The repair invariant improves correspondingly. A failed edge gcd
$d$ is coprime to $Q$ and divides
$h-g=Q(h'-g')$, so $d\mid h'-g'$. Successive repair divisors
have disjoint prime support as before. Their accumulated product
$C$ therefore divides $\Delta_0$, not merely the larger product
of the scaled slope differences. The algorithm has at most
$\lfloor\log\Delta_0\rfloor$ failed iterations and at most $L$
iterations including its final successful test.

This filter has an explicit size charge. Enumerating primes through
$P$ is polynomial in the numerical $P$, and $\log Q=O(P)$
has an elementary proof. For integer $u\ge1$, the primes in
$(u,2u]$ divide $\binom{2u}{u}\le2^{2u}$. Summing over
dyadic intervals gives $\log Q\le4P$ for $P\ge2$.
There is no need for a prime-number asymptotic or factorization of
$\Delta_0$. The filter transfers this weight into the coefficient
span; it does not remove it from the total height budget.

## 2. The exact local forbidden-residue condition

Fix the entire accepted public batch and its scaled slopes
$\mathcal H=Q\mathcal H'$. For a prime power $q=\ell^v$,
let $n_q(c)$ be the multiplicity of the residue $c$ among these
ordered off-diagonal slopes. Define the actual finite count

$$
 \nu_q=\#\{c\in\mathbb Z/q\mathbb Z:
                    \gcd(c,\ell)=1, n_q(c)\ge2\}.
$$

If $\ell\mid a$, every edge $ah+1$ is nonzero modulo $\ell$,
so no pair gcd contains $\ell$. If $\ell\nmid a$, two or
more edges vanish modulo $q$ exactly when

$$
                 n_q(-a^{-1})\ge2.
$$

Inversion and negation biject the unit classes, so there are exactly
$\nu_q$ forbidden multiplier classes modulo $q$. This concerns
the existence of a colliding pair; the particular pair selected by
the repair algorithm can only decrease its probability of acquiring
$q$.

For a prime $\ell$, this criterion also has a point-multiplicity
form. If $b_x=\#\{i:w_i\equiv x\pmod\ell\}$, then for
$t\ne0$ the number of slopes equal to $t$ is

$$
                            \sum_x b_xb_{x+t}.
$$

Thus $\nu_\ell$ counts the nonzero differences whose ordered-pair
multiplicity is at least two. It is not determined by the number of
primes alone. For example, if the support of the point residues has
size greater than $(\ell+1)/2$, every nonzero difference has at
least two representations. Then $\nu_\ell=\ell-1$, and every
successful multiplier is divisible by $\ell$. This constrains the
terminal $a$, not necessarily the accumulator $C$: an allowed
factor can also occur in the modular-inverse or random multiplier
part of $a$.

For primes dividing the filter $Q$, all slopes are nonunits modulo
every $\ell^v$, so $\nu_{\ell^v}=0$ for every $v\ge1$.
The structured lift therefore removes their entire prime-power
contribution, not just the first residue level.

## 3. Actual conditional sampling bounds at every repair step

Fix an integer $H\ge0$. At each iteration, independently of the
previous public coins conditional on the current history, draw a
fresh uniform $t\in\{0,\ldots,H\}$ and use

$$
                   a=C(z+Nt),\qquad
                   1\le z<N,\quad Cz\equiv1\pmod N.
$$

These are the actual public multiplier choices already permitted by
the repair algorithm. Every such choice preserves $C\mid a$,
$a\equiv1\pmod N$, the fixed divisor invariant and the finite
iteration bound. Bounded-integer sampling costs polynomial expected
work in $\log(H+1)$.

Condition on any reached public repair history. If $\ell\mid C$,
all edges are one modulo $\ell$ and there is no new repair weight
at that prime. If $\ell\mid N$, the cross-image gates likewise
exclude it from every edge gcd. Otherwise $CN$ is invertible
modulo $q=\ell^v$. Each of the $\nu_q$ forbidden multiplier
classes then pulls back to one residue class of $t$ modulo $q$.
An interval of $H+1$ consecutive integers meets each class at most
$(H+1)/q+1$ times. Hence, for the selected repair divisor $d$,

$$
 \Pr(d\equiv0\pmod q\mid\mathcal F)
                    \le\frac{\nu_q}{q}+\frac{\nu_q}{H+1}.
$$

Here $\mathcal F$ is the complete current public history. On a
successful final test take $d=1$, and pad a stopped run with $d=1$
to obtain $L$ fixed slots. The bound is valid for the deterministic choice of
which failed pair to repair, because its event is contained in the
event that some pair collides modulo $q$.

There are at most $L$ iterations, and each prime can enter the
accumulator in only one iteration. Therefore

$$
 \Pr(q\mid C_{\mathrm{final}})
 \le\min\left(1,\frac{L\nu_q}{q}\right)
                              +\frac{L\nu_q}{H+1}.
$$

This is a union bound over actual adaptive histories; it uses no
independence between repair steps or uniform law for the final
multiplier. Fresh uniform public $t$ at each reached step is the
only sampling premise. Choosing deterministic $t$ instead does
not inherit this estimate unless separately justified.

## 4. A finite rational certificate for the complete expected weight

Choose an integer sieve bound $B\ge1$. For every prime power
$q=\ell^v\le B$, compute the slope histogram modulo $q$ and
the literal $\nu_q$. Put

$$
 S_B=\sum_{\ell^v\le B}
       \lceil\log\ell\rceil
               \min\left(1,\frac{L\nu_{\ell^v}}{\ell^v}\right).
$$

This is an acquired rational number. The integer weight
$\lceil\log\ell\rceil$ is computed from binary length, and
all other operations are finite residue counts and rational arithmetic.
Prime-power enumeration and the complete table have polynomial bit
cost in the numerical $B$ and the expanded source size. In
particular this cost is not claimed polynomial in $\log B$.

The complete repair satisfies the actual conditional mean bound

$$
 \boxed{\quad
 \mathbb E[\log C_{\mathrm{final}}\mid\text{public batch}]
             \le S_B+\frac{L^2}{B}+\frac{L^2}{H+1}.
 \quad}
$$

Here is the tail argument, including prime powers. A repeated unit
slope class contributes at least one unordered colliding slope pair.
For $\ell\nmid Q$, such a collision modulo $\ell^v$ forces
$\ell^v\mid h'-g'$ for normalized slopes, since $Q$ is
invertible at that prime. For $\ell\mid Q$ the count is zero.
Consequently

$$
 \sum_{\ell,v\ge1}\nu_{\ell^v}\log\ell
 \le\sum_{\{h',g'\}}
                  \sum_{\ell^v\mid h'-g'}\log\ell
 =\log\Delta_0\le L.
$$

The sum is finite; a nonzero count entails a prime-power divisor of
$\Delta_0$. Using the preceding probability bound in

$$
 \mathbb E\log C_{\mathrm{final}}
   =\sum_{\ell,v\ge1}\log\ell\,
                           \Pr(\ell^v\mid C_{\mathrm{final}})
$$

gives the displayed result. Prime powers at most $B$ contribute
at most $S_B$. For the remaining main terms, $1/q<1/B$ gives
at most $L^2/B$. All interval-rounding terms together contribute
at most $L^2/(H+1)$. No prime factors of $\Delta_0$ are
computed in this proof or certificate algorithm.

For example $B=L^3$ and $H=L^3-1$ make the two error terms
at most $2/L$, with a polynomial numerical sieve and
$\log(H+1)=O(\log L)$. This does not prove that the actual
low-prime table $S_B$ is small. It isolates that arithmetic question
in a public quantity instead of assuming a uniform terminal
multiplier or a prime-support distribution.

There is a direct acquired height consequence for every supplied
public batch. Put

$$
 U=\min\left\{L,\ S_B+L^2/B+L^2/(H+1)\right\},
                         \qquad b_C=\lceil2U\rceil.
$$

The deterministic bound $C\mid\Delta_0$ also gives
$\mathbb E\log C\le L$, so the same expectation is at most
$U$. Run the complete repair with fresh public coins until

$$
                              C\le2^{b_C}.
$$

For $U>0$, Markov's inequality shows that each run passes with
probability at least $1/2$. Thus at most two complete runs are
needed in expectation, and the output has the displayed guaranteed
height. If $b_C\ge L$, the original deterministic bound already
ensures acceptance, so no repetition is needed. If a zero expected
weight is certified, $C=1$ almost surely and no repetition is
needed in that case either.

The threshold has polynomial bit length because $U\le L$.
This is a paid public height-conditioned sampler for the supplied
batch, not an assumption that its computed $U$ is small. The
selection uses only public repair data and preserves all private
root fibers. It supplies no fresh private roots after a readout.

## 5. Paid height and an optional span certificate

The repair accumulator still divides $\Delta_0$. Thus, with the
filter and the public sampling range, its returned multiplier has

$$
                  a<CN(H+1),\qquad
 \mathrm{bitlength}(a)=O(k^4(n+\log k)+\log(H+1)).
$$

The scaled ruler has $w_k<16NQk^3$. The final cross-product CRT
has the same exact modulus $NK$, preserves all public images, and
gives coefficient bit lengths

$$
                  O\bigl(k^6(n+\log k)+k^2\log Q
                                      +k^2\log(H+1)\bigr).
$$

The complete source, repair and certificate costs are polynomial in
$n,k,P,B,\log(H+1)$. All gates, filter choices, histograms and
repair coins are public functions of the squared data. The full
conditional private-root fibers remain unchanged. Repeating public
multiplier choices on an existing batch does not refresh its private
roots after a root-dependent readout.

With the acquired height conditioning from Section 4, the final
coefficient bit lengths improve to the explicit certified bound

$$
              O\bigl(k^2(n+\log Q+\log(H+1)+U+\log k)\bigr).
$$

This follows from $\log C\le\lceil2U\rceil$ in the returned
run, the actual bound $a<CN(H+1)$, and the $O(k^2)$ edge
factors in the CRT modulus. Constructing the original normalized
slopes and the finite certificate still costs polynomial work in
their full input sizes; the smaller output bound does not hide that
work. It may equal the old bound when the certificate gives no
improvement.

For $k\ge3$, let $T_k=96k^4(45k^4)^k$ be the necessary
span threshold for complementary nonnegative completion. The same
geometric proof applies to the $Q$-scaled ruler: its lower and upper
spacing estimates both gain the factor $Q$, while their ratios and
the cross-product certificate are unchanged. In particular a
nonnegative complementary completion still requires $D<T_k$,
and the actual output satisfies

$$
                  D<16aNQk^3<16CN^2Q(H+1)k^3.
$$

Choose an integer budget $b\ge1$ satisfying the exact test

$$
                       16N^2Q(H+1)k^3\,2^b\le T_k.
$$

Its largest possible value is acquired by integer division and binary
length; if no positive value exists, this span certificate fails.
No real logarithm comparison is needed. Use the clipped
rational certificate $U$ from Section 4. If $U<b$, Markov's
inequality gives

$$
       \Pr(D<T_k\mid\text{public batch})\ge1-U/b>0.
$$

Indeed $\log C_{\mathrm{final}}\ge0$, and
$\log C_{\mathrm{final}}<b$ suffices for the strict span
inequality. The estimate is entirely conditioned on this actual
public batch, its filter and the chosen finite table.

If $U\le b/2$, repeated complete repairs starting from $C=1$
with fresh public coins acquire an output satisfying $D<T_k$
in at most two trials in expectation. More generally the bound is
$1/(1-U/b)$. Each complete trial includes its repair, CRT and
exact span test and has the polynomial expected cost already
charged above. Public span rejection on a fixed batch preserves
every private root fiber; these retries do not create new private
roots after a root-dependent readout.

This is an actual conditional span acquisition theorem when the
public certificate passes. It is not a field-admission probability.
The source has no proved useful frequency of batches satisfying the
certificate, and even a passing span can have no suitable completion.
Every source rejection, sieve computation and failed subsequent
proposal remains charged.

## 6. What the prime-counting scale does not decide

The necessary size $n=O(k\log k)$ resembles a prime-counting
scale because the product of the primes up to a cutoff has logarithmic
weight bounded by a constant times that cutoff. But the actual repair weight is

$$
               \log C=\sum_\ell v_\ell(C)\log\ell,
$$

which depends on the forbidden residue multiplicities and their
prime-power levels, not just on how many primes are available.
The filter pays $\log Q$ to remove chosen primes, and the local
table accounts for the rest under the actual fresh public sampler.
Both costs enter the displayed budget; neither is free sharing.

The [subsequent fixed sieve](interleaved-wheel-multiplier.md)
acquires an entire successful finite multiplier family, and its
[source average](interleaved-wheel-average-height.md) gives a
smaller output-height cap with a proved constant acceptance bound.
The conditional support and span theorems here remain valid.
However, a stronger
[integral-coefficient restriction](interleaved-integral-height-exclusion.md)
excludes every natural complementary nonnegative completion,
regardless of a small span.

The active admission extension is therefore a
[second normalized unit helper](translated-completion-helper.md),
with its independence and the resulting field profile explicitly
tested. The useful rate of this larger complete trial remains to
be proved. The present budget theorem supplies no such rate and
proves no $n^{O(\log^* n)}$ factoring bound.
