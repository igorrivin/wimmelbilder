# Thin square windows through factored Farey drawers

This working note gives a paid factor-or-sampling construction below the
classical two-thirds window. It uses random integers supplied with their
factorizations, complete roots modulo a known square, and exact progression
counts. It does not assume that an occupied drawer can be selected for free.
No novelty claim or improvement to the current complete factoring bound is
made.

Let $N=p_1p_2$ be a product of distinct odd primes, and let $n$ be its binary
length. For an integer $2\le H<N/2$, define the reference set

$$
 \mathcal R_H=\{x\in\{1,\ldots,N-1\}:\gcd(x,N)=1,
     [x^2]_N^{\rm cen}\in[-H,H),
     [x^2]_N^{\rm cen}\text{ is not a nonnegative integer square}\}.
$$

The square exclusion is a residue-only condition. In particular, every
retained residue still has all four roots in $\mathcal R_H$. Its purpose is
to remove one exceptional zero-line contribution in the proof below.
Write $R_H=|\mathcal R_H|$.

For $N\ge128$ and $R_H>0$, the construction below has an explicit integer capacity
$\mathcal W$ and expected polynomial bit work per raw proposal. It is
coupled to a reference sampler whose accepted incidence law is exactly
uniform. The actual algorithm either follows that sampler or returns a
verified proper factor earlier. After the Farey incidence is forgotten
and a fair sign is chosen, the reference point probabilities on
$\mathcal R_H$ have maximum/minimum ratio at most two. Let $A_H^*(N)$
denote the actual expected charged work until the implemented procedure
returns a root or a proper factor. The coupling gives

$$
 A_H^*(N)\le\mathrm{poly}(n)\frac{\mathcal W}{R_H},\qquad
 \mathcal W\le\mathrm{poly}(n)
       \bigl(H+\sqrt N\,H^{1/4}\bigr).
$$

For example, the public guard
$H\ge100\lceil\sqrt N\rceil(n+1)$ implies $R_H=\Omega(H)$, giving

$$
 \mathrm{poly}(n)\left(1+\frac{\sqrt N}{H^{3/4}}\right).
$$

This is a factor-or-reference-sampler statement. Conditional on the actual
program returning a root rather than an earlier factor, its root law need
not retain that ratio: a root might have only nonunit-denominator
incidences. The coupling, proved in Section 6, is what justifies use in
the factoring algorithm. If $R_H=0$, the raw proposals are still defined,
but no finite reference-based stopping bound is asserted.

## 1. The complete Farey cover at an arbitrary order

Choose $K=2^k-1$ with $3\le K<N$. Every reduced fraction $a/q$ with
$0\le a\le q\le K$ is retained, including $0/1$ and $1/1$. Its open drawer
on the half-root range is

$$
 |2Kqx-KaN|<N,\qquad 0<x<N/2.
$$

These drawers cover every half-root, with multiplicity one or two. This is
the ordinary Farey cover used in the
[small-square sampler discussion](batched-square-relation-acquisition.md):
adjacent denominators have sum greater than $K$, so their open intervals
overlap, and only neighboring intervals can contain the same point.
The cover is independent of $H$. In particular, denominators much smaller
than $K$ are not discarded.

For an incidence put

$$
 z=2qx-aN,\qquad w=[x^2]_N^{\rm cen},\qquad
 z^2-4q^2w=Nt.
$$

Here $z,t$ are integers, $|Kz|<N$, and $t\ne0$ on the reference set:
$t=0$ would make the integer $w=(z/(2q))^2$ an integer square. Put

$$
 Z=\left\lceil\frac NK\right\rceil,
 \qquad Z_*=Z-1.
$$

Thus $|z|\le Z_*<N/K$. If $\gcd(q,N)=1$, the incidence is recovered
from $(q,z,t)$ by

$$
 x=[(2q)^{-1}z]_N,\qquad a=(2qx-z)/N.
$$

The half-root condition and $|z|<N/K$ imply $0\le a\le q$.
Primitivity is equivalent to $\gcd(z,q)=1$. Conversely, the congruence
$z^2\equiv Nt\pmod{4q^2}$, the exact band

$$
 -4q^2H\le z^2-Nt<4q^2H,
$$

and these root/primitive tests recover precisely the desired unit-$q$
incidences, after the square exclusion. The quotient $t$ and the exact
$w$ inequality are retained throughout; a larger rectangular cover is
only a proposal domain.

## 2. Integer boxes and progression capacities

The denominator bands are $Q\le q<2Q$ for $Q=2^s$, $0\le s<k$.
For each band define the public integers

$$
 D_Q=16Q^2H,\qquad C_Q=\left\lfloor\frac{2D_Q}{N}\right\rfloor,
 \qquad T_Q=\left\lceil\frac{Z^2+D_Q}{N}\right\rceil.
$$

Every actual incidence in this band has $-C_Q\le t\le T_Q$.
All its negative $t$ values are central: $t<0$ implies
$|Nt|<4q^2H<D_Q$.

Use one central box $J_0=[-C_Q,C_Q]\cap\mathbb Z$. Its progression
capacity is

$$
 U_0=4+4\left\lceil\frac{\lceil\sqrt H\rceil}{Q}\right\rceil.
$$

For positive $t>C_Q$, use every full dyadic box
$J_T=[T,2T)\cap\mathbb Z$, $T$ a power of two, that intersects
$[C_Q+1,T_Q]$. Its capacity is

$$
 U_T=2+\left\lceil\frac{4H}{\lfloor\sqrt{NT}\rfloor}\right\rceil.
$$

Proposals in these full boxes are rejected if $t\le C_Q$ or $t>T_Q$.
Keeping the boxes full is important for the nonunit-denominator proof;
their endpoints are not clipped to a short residual interval. Every
actual incidence belongs to exactly one of the retained central/tail
boxes.

For a supplied $q,t$ and root residue $r\pmod{M_q}$, $M_q=4q^2$, the
allowed integer $z$ values are counted exactly. They satisfy

$$
 z\equiv r\pmod{M_q},\quad |z|\le Z_*,\quad
 Nt-M_qH\le z^2<Nt+M_qH.
$$

Intersect the square interval with $[0,Z_*^2]$, take its integer square
roots, and obtain either one interval containing zero or two disjoint
signed intervals. In either interval $[b,c]$, the progression count is

$$
 \max\left(0,
  \left\lfloor\frac{c-r}{M_q}\right\rfloor-
  \left\lceil\frac{b-r}{M_q}\right\rceil+1\right).
$$

The two counts give direct rank/unrank formulas; no progression is
enumerated. Integer square roots also handle every strict endpoint.

The displayed capacities are valid. In the central box,
$z^2<Nt+4q^2H\le3D_Q$, so the full signed interval has length at most
$8\sqrt3 Q\sqrt H$. Dividing by $M_q\ge4Q^2$ and allowing two endpoint
terms gives at most $2+4\sqrt H/Q\le U_0$ representatives per residue.
In the tail, $Nt>2D_Q>2M_qH$. The total length of the two square-root
intervals is at most $4M_qH/\sqrt{Nt}$. Their progression count is
therefore at most $2+4H/\sqrt{Nt}\le U_T$. Intersecting with the source
interval only decreases it.

## 3. Acquiring factored denominators with the right capacity weight

Kalai's primary
[Generating Random Factored Numbers, Easily](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf)
gives an exact uniform integer in $[1,B]$ together with its factorization,
using an expected polynomial number of bit operations when primality
tests are exact polynomial-time tests, for example
[AKS](https://annals.math.princeton.edu/2004/160-2/p12).
Its expected number of primality
tests is $O((\log B)^2)$. Abort an internal trial when its accumulated
prime product exceeds $B$; this preserves successful outputs and bounds
all intermediate integer lengths. This construction generates random
factored integers; it does not factor a prescribed denominator.

For the band $Q=2^s$, perform the following raw procedure.

1. Choose $j$ uniformly in $\{0,\ldots,s\}$, put $D=2^j$, and generate
   a uniform factored $d\in[D,2D)$. Generate a factored integer at most
   $2D-1$ and reject values below $D$; this internal rejection has mean
   less than two.
2. Put $E=\lfloor(2Q-1)/d\rfloor$ and generate a uniform factored
   $e\in[1,E]$.
3. Reject the raw proposal unless $q=de\ge Q$ and $\gcd(d,e)=1$.
   The upper product bound $q<2Q$ already holds.
4. Accept this pair with the exact probability $DE/(2Q)$; otherwise
   reject the raw proposal. This is at most one because $D\le d$.

Every retained ordered coprime factor pair has the same raw probability

$$
 \frac1{(s+1)DE}\frac{DE}{2Q}
       =\frac1{2Q(s+1)}.
$$

A positive integer $q$ has exactly $2^{\omega(q)}$ such pairs: each of
its full prime powers belongs to one side. Thus its raw mass is
$2^{\omega(q)}/(2Q(s+1))$, and its factorization is available. The
post-draw failures above are global failures, not an inner loop with an
unknown normalizer. No maximum bound on $2^{\omega(q)}$ is used in a
rejection test.

For unit $q$, define the root capacity

$$
 R(q)=4\,2^{\omega(q)}.
$$

The primitive roots $r\pmod{4q^2}$ of $r^2\equiv Nt$ are indexed by
exactly this many slots, with unused slots declared failures. For each
odd $p^e\parallel q$, reject if $Nt$ is not a unit quadratic residue
modulo $p$, otherwise compute its two roots modulo $p^{2e}$ and select
one sign bit.
Tonelli--Shanks with a fresh nonresidue search and ordinary Hensel lifting
take polynomial expected bit work. The power of two contributes at most
four roots, found by binary lifting. For odd $q$ use four two-adic slots;
for even $q$ use eight, padding unused slots. This gives exactly $R(q)$
slots in either case. CRT reconstructs a chosen root. There is no loop
over the $2^{\omega(q)}$ sign patterns.

## 4. The exact raw incidence law for unit denominators

For each central/tail box $(Q,J,U)$ assign the integer weight

$$
 B_{Q,J}=Q(s+1)|J|U,\qquad
 \mathcal W=\sum_{Q,J}B_{Q,J}.
$$

There are $O(n^2)$ boxes and all their weights have polynomial binary
length. Choose a box by its exact weight. Run the raw factored-pair
procedure. If $1<\gcd(q,N)<N$, return that proper factor immediately.
Otherwise choose $t$ uniformly from $J$, one of the $R(q)$ root slots,
and one of the $U$ progression slots. Reject unused slots and apply all
the actual source, root, primitive, band and square-exclusion tests.
For $1<\gcd(x,N)<N$, a verified proper factor may be returned instead.
Finally retain a unit-$q$ incidence with probability $1/6$.

Before this last thinning, each particular unit-$q$ incidence has raw
probability

$$
 \frac{Q(s+1)|J|U}{\mathcal W}
 \frac{2^{\omega(q)}}{2Q(s+1)}
 \frac1{|J|R(q)U}
 =\frac1{8\mathcal W}.
$$

After thinning it is $1/(48\mathcal W)$. The source-band ownership,
signed progression ownership and tail-box ownership prevent duplicate
representations inside this formula. The only remaining multiplicity
is the intended one or two Farey incidences of an original half-root.

## 5. Nonunit denominators: divisibility cancels root inflation

This section is a counting argument for an analytical coupling; the
algorithm already returns a factor upon encountering such a denominator.
Because $q<N$ and $N$ is squarefree with two prime factors,
$d_0=\gcd(q,N)>1$ is one of those primes. For an actual primitive Farey
incidence,

$$
 \gcd(z,q)=d_0,\qquad d_0\mid t.
$$

The first equality follows from $z\equiv-aN\pmod q$ and
$\gcd(a,q)=1$. Since $d_0^2\mid z^2$ and $d_0^2\mid4q^2w$, the
second follows from $z^2-4q^2w=Nt$.

For fixed $t$, the roots modulo $4q^2$ satisfying
$\gcd(z,q)=d_0$ number at most $d_0R(q)$. At the prime $d_0$, if its
exponent in $q$ is one there are at most $d_0$ roots. If the exponent is
at least two, the gcd condition forces valuation exactly one for $z$;
after division by $d_0^2$, the usual unit equation gives at most
$2d_0$ roots. Every other odd prime contributes at most two, and the
two-adic part at most four.

The reference excludes $t=0$. In the central box the number of nonzero
multiples of $d_0$ is at most $2C_Q/d_0$. In a full positive dyadic box
$[T,2T)$, an occupied multiple implies $d_0<2T$, and the number of
multiples is at most

$$
 \frac{T}{d_0}+1\le\frac{3T}{d_0}.
$$

Thus, in either type of box, the number of possible pairs $(z,t)$ is at
most $3R(q)|J|U$. The extra factor $d_0$ in the number of roots has
cancelled against the divisibility restriction on $t$.

There is one further multiplicity. A fixed $(q,z,t)$ need not determine
$x$ for nonunit $q$. The linear congruence determines $x$ modulo
$N/d_0$, and the actual condition $x^2\equiv w\pmod{d_0}$ leaves at
most two residues for the other CRT coordinate. Consequently there are
at most two actual half-roots per $(q,z,t)$; $a$ is then unique. Retaining
the actual square-root condition is essential here. Altogether a bad
denominator in one box has at most

$$
 6R(q)|J|U
$$

actual reference incidences.

The narrow [checked finite core](dyadic-root-capacity-formalization.md)
proves the actual two-coordinate square-root fiber bound by two and the
stronger positive dyadic count $d_0\,|\{t\in[T,2T):d_0\mid t\}|\le2T$.
Its CRT application, the prime-power counts, signed central block,
proposal construction, coupling and bit costs remain ordinary.

## 6. The factor-or-reference-sampler coupling

For a bad denominator, imagine a list of all its actual reference
incidences padded to exactly $6R(q)|J|U$ slots. This list is never
constructed. In the analytical experiment, choose a uniform slot and
reject a dummy. The raw probability of reaching this bad denominator
and box is

$$
 \frac{R(q)|J|U}{8\mathcal W}.
$$

Each virtual incidence therefore also has mass $1/(48\mathcal W)$,
matching the implemented unit-denominator branch exactly. This defines
an ideal fresh sampler uniformly on every Farey incidence of the
reference half-root set. A fair sign then gives a full-root law whose
point probabilities are proportional to a multiplicity in $\{1,2\}$.

The actual program agrees with this experiment until a bad denominator,
when it returns a proper factor in place of either the ideal root or
its rejection. Extra direct gcd exits are treated the same way. Thus a
factoring algorithm using independent fresh draws from the ideal law
couples to the actual one with no later successful termination. This
does not assert that conditioning away the early factor exits preserves
the returned-root law.

There are between $R_H/2$ and $R_H$ half-root incidences. The raw ideal
acceptance probability is therefore between
$R_H/(96\mathcal W)$ and $R_H/(48\mathcal W)$. The implemented cost of
any raw attempt has conditional mean at most $\mathrm{poly}(n)$,
uniformly over the prior history. Its probability of being reached is
at most that in the ideal reference experiment. Summing these survival
probabilities therefore bounds the actual work by
$\mathrm{poly}(n)\mathcal W/R_H$. No cost for constructing the virtual
bad-denominator list is assumed: that branch has already terminated
with a factor in the actual program. Runtime/output correlation inside
a proposal does not change this calculation; each next independent
proposal is started based only on earlier failures.

## 7. Paying the capacity and choosing the order

The elementary central and dyadic-tail sums give, for one denominator
band,

$$
 \sum_J |J|U
 =O\!\left(1+\frac{Z^2}{N}+\frac{Q^2H}{N}
       +\frac{\sqrt H}{Q}+\frac{HZ}{N}
       +\frac{QH^{3/2}}{N}+\frac H{\sqrt N}\right).
$$

For the tail use
$\sum_{T\text{ dyadic}\le T_Q}T(1+H/\sqrt{NT})
=O(T_Q+H\sqrt{T_Q/N})$. Full endpoint boxes cost only a constant factor.
The central term is
$O((1+Q^2H/N)(1+\sqrt H/Q))$.
Summing the geometric denominator bands, and paying their factors
$s+1$, yields for $K\le\sqrt N$

$$
 \mathcal W\le\mathrm{poly}(n)
  \left(K+\frac NK+\frac{K^3H}{N}+\sqrt H+H
                    +\frac{K^2H^{3/2}}N\right).
$$

Here $Z\le N/K+1=O(N/K)$; the summed term
$KH/\sqrt N$ is at most $H$.

Use integer arithmetic to form
$b=\lfloor (\lfloor N^2/H\rfloor)^{1/4}\rfloor$ and take
$K=2^{\lfloor\log_2(b+1)\rfloor}-1$. For $N\ge128$ and
$2\le H<N/2$, this has $3\le K<N$, $K\le\sqrt N$, and

$$
 K=\Theta\!\left((N^2/H)^{1/4}\right).
$$

The two main terms $N/K$ and $K^3H/N$ balance at
$\Theta(\sqrt N H^{1/4})$, while $K^2H^{3/2}/N=O(H)$.
All public parameter arithmetic, the $O(n^2)$-box list and weighted
selection are polynomial in $n$. Every raw proposal uses polynomial
expected bit work: exact factored-integer generation, primality and
prime-power square roots, CRT, integer square roots, rational Bernoulli
choices and progression unranking. No loop scans $q$, $t$, a root sign
cube, or the allowed progression. Finitely many $N<128$ can be handled
directly.

## 8. Population, relation collection, and the precise gain

The rate denominator can be bounded without assuming equidistribution.
For the interval $[-H,H)$, let $\chi_i$ be the Legendre character modulo
$p_i$. The unit-root count is exactly

$$
 \sum_{w\in[-H,H)\cap\mathbb Z}
   (1_{p_1\nmid w}+\chi_1(w))
   (1_{p_2\nmid w}+\chi_2(w)).
$$

The indicator product sums to $2H\varphi(N)/N+O(4)$. Each cross term
is an interval character sum minus one over multiples of the other
prime; both have the usual complete-Gauss Fourier bound
$\sqrt{p_i}(1+\log p_i)$. The product character is primitive modulo
$N$ and has bound $\sqrt N(1+\log N)$. These bounds follow by Fourier
completion: a nontrivial primitive quadratic Gauss sum has magnitude
$\sqrt m$, while the normalized absolute sum of interval Fourier
coefficients is at most $1+\log m$. Hence the total error is at most
$5\sqrt N(1+\log N)+4$.

Since $\varphi(N)/N\ge4/9$, deleting at most $4\lfloor\sqrt H\rfloor$
roots over nonnegative square residues still leaves $R_H=\Omega(H)$
under, for example, the public guard
$H\ge100\lceil\sqrt N\rceil(n+1)$. Without such a guard, the proved
cost retains the actual $R_H$ denominator; no $\Theta(H)$ population
claim is made for arbitrarily small windows.

The [separated-prime product lower bound](separated-prime-product-density.md)
survives the square exclusion without a population hypothesis. Subtract at most $\lfloor\sqrt H\rfloor$
integer products from its lower count. At the parameters used there the
lower count is $H\exp(-O(\sqrt{\log H\log\log H}))$, so the subtraction
is asymptotically negligible. The reference distribution has global
distortion at most two and retains every root of each remaining residue.
Thus smoothness acceptance loses only a constant factor, and the
fresh-root split probability is at least $1/3$. The actual early-factor
algorithm is dominated by this ideal relation procedure as in Section 6.

More explicitly, if the separated-bin notation gives $M_{\rm bin}$
words in $J_{\rm bin}$ bins, the uniform reference's positive smooth
acceptance is at least

$$
 \frac{M_{\rm bin}^2}{8H\,2^{J_{\rm bin}}}
       -\frac1{2\sqrt H},
$$

whenever the right side is positive. The incidence law loses at most
another factor two. For the complete factoring algorithm a direct raw
calculation is stronger, because the reference population cancels.
Let $G$ be the number of positive unit nonsquare smooth residues below
$H$. Each has four reference roots, and each full root has raw mass
at least $1/(96\mathcal W)$. Consequently

$$
 \Pr(\text{raw smooth acceptance})\ge G/(24\mathcal W).
$$

Batch raw geometric proposals, marking every rejected, negative or
ineligible draw as a dummy smoothness leaf. Do not first fill a batch
with completed reference draws. Acquiring $h+1$ accepted relations
then uses expected $O(h\mathcal W/G)+h$ raw proposals, including the
last batch. With the paid sparse kernel and fresh whole-block retries,
the complete expected work is

$$
 T_{\mathcal F}+\mathrm{poly}(n)
                         (h\mathcal W/G+h^2).
$$

The retuned separated bins give
$G\ge H\exp(-(1/\sqrt2+o_H(1))t_H)$ and
$h=\exp((1/\sqrt2+o_H(1))t_H)$, where
$t_H=\sqrt{\log H\log\log H}$.
Thus, uniformly over $N>2H$ as $H\to\infty$, the complete factoring
bound is

$$
 \mathrm{poly}(n)\left(1+\frac{\sqrt N}{H^{3/4}}\right)
 \exp\bigl((\sqrt2+o(1))\sqrt{\log H\log\log H}\bigr)
$$

without the population guard needed for the standalone $A_H^*$ bound.
The ordinary finite guards test bin emptiness, $Y\ge N$, and positivity
of the displayed finite lower bound for $G$. Their exceptional $H$
values are bounded; trial division costs $\sqrt N\,\mathrm{poly}(n)$
there, which is absorbed by the same expression with a fixed constant.
No uncomputed asymptotic threshold is an input to the algorithm.

For a fixed $1/2<\alpha<2/3$ and $H=N^{\alpha+o(1)}$, the new window
work bound is

$$
 N^{(2-3\alpha)/4+o(1)}\,\mathrm{poly}(n).
$$

This is smaller than simple rejection from the classical window, whose
corresponding bound is $N^{2/3-\alpha+o(1)}\mathrm{poly}(n)$.
Nevertheless it is still exponential in $n$ at any such fixed $\alpha$.
Combining it with the current sparse relation bound and optimizing the
window does not improve the leading $2/\sqrt3$ constant already obtained
at $H=N^{2/3+o(1)}$. Nor is it a reusable constant-cost refinement: the
capacity term records the remaining occupied-line work. The gain is the
explicit smaller paid window proposal, not a polynomial bootstrap or a
new complete factoring record.
