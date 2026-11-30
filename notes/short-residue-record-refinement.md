# Short residue searches for incremental square records

This refines the target and derivative choices in the
[low-height record compiler](incremental-low-height-records.md).
A short consecutive search replaces the CRT conditions at future
support primes. Requiring the target roots to avoid small primes
then permits a short final derivative search, including the gate
modulo $`N`$. Every search is executable and charged. The only analytic
input is a classical one-dimensional lower-bound sieve, stated below;
no external zero-free theorem is used.

The construction retains the original points, exact prescribed anchor,
monicity, reduction modulo two and private-root fibers. It changes
the public target-selection rule. It does not acquire a useful
global relation or a complete factoring bound. Section 5 gives a growing
record count with two actual factorer-input levels: the old procedure
handles square-root-size inputs, while the new stage can handle the
remaining calls recursively on strict constant fractions of the input.

The [primitive-only point source](primitive-parent-point-source.md)
uses these same target and carry algorithms with a different rational
schedule. For $`m=O(\log n)`$ its construction operands have
$`O((\log n)^{5/2})`$ bits, making preparation polynomial with the
existing complete one-third factorer while retaining the $`n/512`$
later-probe cap. Its arbitrary cofactor prime columns remain in the
incidence data; the old fixed smooth-base rank statement is not used.

## 1. The uniform consecutive-search bound

For a positive integer $`W`$, let $`r=\omega(W)`$. There is an absolute
constant $`C`$ such that every interval of
$`C(r+1)^4`$ consecutive integers contains an integer coprime to $`W`$.
The assertion concerns arbitrary prime support, not only a primorial.
Here is the sufficient classical derivation.

[Iwaniec, *On the error term in the linear sieve* (1971),
p. 2, Corollary (1.4)](https://matwbn.icm.edu.pl/ksiazki/aa/aa19/aa1911.pdf)
applies to an arbitrary interval of $`H`$ consecutive integers: its
divisibility counts differ from $`H/d`$ by at most one, which is
the paper's hypothesis (*). Take its parameter $`k=1`$ and the fixed
sieve ratio $`s=3`$. Its displayed formula
$`f(3)=3-2e^\gamma\log 2`$ makes the main factor strictly positive.
For sufficiently large $`H`$, the corollary therefore gives a positive
absolute multiple of $`H R(H^{1/3})`$, where
$`R(z)=\prod_{p\lt z}(1-1/p)`$.

A self-contained coarse product bound suffices. For $`z\ge e`$ put
$`\delta=1/\log z`$. The finite Euler product and the integral bound
on the positive zeta series give

$$
\sum_{p\le z}p^{-1-\delta}
\le\log\zeta(1+\delta)
\le\log(1+\delta^{-1}),\qquad
\sum_{p\le z}\frac1p\le e\log(1+\log z).
$$

Also,

$$
\sum_p\left(-\log(1-1/p)-1/p\right)
\le\sum_{n\ge2}\frac1{n(n-1)}=1.
$$

Consequently

$$
R(z)\ge e^{-1}(1+\log z)^{-e}
\ge e^{-1}(1+\log z)^{-3}.
$$

No prime number theorem or Mertens estimate is needed for this step.
We obtain absolute constants $`c_0>0,H_0`$ such that

$$
\#\{a\text{ in the interval}:p\nmid a\text{ for every prime }
p\lt H^{1/3}\}\ge c_0H/(1+\log H)^3\qquad(H\ge H_0).
$$

Every prime divisor of $`W`$ not already removed is at least
$`H^{1/3}`$, and excludes at most $`H^{2/3}+1`$ integers. There
are at most $`r`$ such primes. Therefore the number coprime to $`W`$
is at least

$$
c_0H/(1+\log H)^3-r(H^{2/3}+1).
$$

Set $`H=C(r+1)^4`$, with an absolute integer $`C`$ sufficiently
large. The displayed expression is positive uniformly in $`r\ge1`$:
after division by $`H/(1+\log H)^3`$, both error terms tend uniformly
to zero as $`C`$ grows. Indeed the larger one is at most

$$
C^{-1/3}\frac{(1+\log C+4\log(r+1))^3}{(r+1)^{1/3}}.
$$

Use $`(a+b)^3\le4(a^3+b^3)`$ and the finite maximum of
$`(\log u)^3/u^{1/3}`$ for $`u\ge1`$. The other error term has the
still smaller factor $`C^{-1}(r+1)^{-3}`$ in place of
$`C^{-1/3}(r+1)^{-1/3}`$.
Increase $`C`$ to ensure $`H\ge H_0`$. For $`r=0`$ there is no
exclusion. This proves the claimed bound.

This is the elementary comparison used in
[Vaughan, *On the order of magnitude of Jacobsthal's function*,
pp. 329–330](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BD6EBCDD8B8B3EDDF3AF69085DCD8F26/S0013091500026560a.pdf/on-the-order-of-magnitude-of-jacobsthals-function.pdf),
with the fixed ratio three in place of his sharper parameter choice.
The present fourth-power bound is enough. The sieve constant has not
been numerically extracted here. The algorithm below searches until
an actual gcd test passes; it does not require that constant as input
or advice. The uniform bound proves its polynomial running time.
The analytic sieve statement and this argument are ordinary proofs,
not assertions formalized by the finite record modules.

The same bound applies to an arithmetic progression without
factoring $`W`$. Suppose its step $`B>0`$ and starting value $`s_0`$
satisfy

$$
0\lt s_0\le B,\qquad
p\nmid s_0\quad\text{whenever }p\mid\gcd(B,W).
$$

For a prime $`p\mid W`$ dividing $`B`$, every $`s_0+kB`$ is already
a unit modulo $`p`$. Every other prime forbids exactly one residue
of $`k`$. By CRT these residues are those of $`k+u`$ divisible by
the corresponding primes, for some integer $`u`$. The preceding
interval bound is uniform in $`u`$. Consequently sequentially
testing $`k=0,1,\ldots`$ finds

$$
\gcd(s_0+kB,W)=1,\qquad
k=O((\omega(W)+1)^4),\qquad
\log_2(s_0+kB)\le\log_2 B+O(\log(\omega(W)+2)).
$$

The CRT translation is a proof, not an algorithmic request to
factor $`W`$ or compute $`u`$. Only additions and gcd tests are used.

## 2. Apply the search to the actual target progression

Keep the points, anchor $`E=(r,Q)`$, degree and acquired factor
lists of the low-height compiler. In particular its factored
forbidden support $`Z`$ contains $`2`$, every $`G(P_i)`$, every
$`b_i`$, every pair determinant and all primes at most $`m`$;
$`\gcd(Z,N)=1`$. At step $`i`$ retain

$$
M_i=2|G(P_i)|b_i\prod_{j\lt i}|D_{ji}|.
$$

Use the existing explicit roots and Hensel/CRT construction only
at primes dividing $`M_i`$. It gives an actual residue
$`0\lt s_0\lt M_i`$ with

$$
s_0^2=F(P_i)\pmod{M_i},\qquad \gcd(s_0,M_i)=1.
$$

The inductive unit condition needed here is preserved by the search
below. The compiler's initial point calibration gives
$`F_0(P_1)=1\pmod8`$; after the first target is planted the same
congruence follows at every other point from the common mod-eight
coordinate cell. The same square-root bit lifting applies throughout.

Put $`T=n^3`$ and sieve the primes at most $`T`$. A proper gcd of any
such prime with $`N`$ is an immediate factor. Prime inputs and prime
powers are handled by the original preprocessing. Form, or represent
by its factors, the auxiliary product

$$
W=N Z\prod_{p\le T,\ p\ \mathrm{prime}}p.
$$

Search $`s=s_0+kM_i`$ in increasing $`k\ge0`$. At every candidate
test $`\gcd(s,N)`$ first: return a proper factor if found, reject
a full-$`N`$ gcd, and otherwise test coprimality with the rest of
$`W`$. Stop at an actual $`\gcd(s,W)=1`$.
Primes dividing $`M_i`$ are harmless by the acquired unit condition.
Section 1 therefore proves termination and charges every rejected
candidate, even though the prime factors of $`N`$ are unknown.

Write

$$
\rho=\omega(NZ)+\pi(T)\le\mathrm{bitlength}(NZ)+T.
$$

The number of candidates is $`O((\rho+1)^4)`$, and the selected
root satisfies

$$
\mathrm{bitlength}(s_i)
\le\mathrm{bitlength}(M_i)+O(\log(\rho+2)).
$$

The sieve, product representation and gcd tests have polynomial
bit cost: even the crude bound
$`\log_2 W\le\log_2(NZ)+T\log_2(T+1)`$ suffices.
No failed candidate is sent to the complete factorer. Factor the
selected $`s_i`$ once, put $`v_i=s_i^2`$, and perform the unchanged
carry update. Every target prime now exceeds $`T`$, and every target
root remains a unit at all future forbidden primes in $`Z`$.
The supplementary CRT multiplier
$`\prod_{p\mid Z,\ p\nmid M_i}p`$ has disappeared.

For the original endpoint schedule and fixed polylogarithmic $`m`$,
$`\log M_i=O(\log M+i\log(2V))`$ and $`\log(\rho+2)=O(\log n)`$.
Thus the actual construction factorer operands have the bound

$$
\mathrm{bitlength}(s_i)
=O(\log M+i\log(2V)+\log n)=n^{1/2+o(1)}.
$$

The target-selection algorithm is entirely public. It imposes no
additional random acceptance event on the point source and preserves
the previously proved conditional private-root fibers. Its altered
field law is the law of this specified construction; no former
coefficient-distribution theorem is silently transferred.

## 3. Two small derivative choices finish all gates

After factoring the targets, let $`\mathcal P`$ be the acquired union
of their prime supports and set

$$
\omega_{\rm total}=|\mathcal P|,\qquad J=m\omega_{\rm total}.
$$

Require the executable guards

$$
T\ge J+2,\qquad J+1\lt N.
$$

For each $`p\in\mathcal P`$ and each point with $`p\mid s_i`$,
the final correction

$$
F_c=F_m+2cG L_mY^{d-m-1}
$$

changes the derivative at $`z_i=a_i/b_i\pmod p`$ by a nonzero
multiple of $`c`$. This follows from $`p\nmid Z`$: the coordinates
are units where needed, the point residues are distinct, and
$`2G(z_i)L_m'(z_i)`$ is a unit. Each point-prime pair forbids one
residue of $`c`$. Since $`p>T\ge J+2`$, each such residue excludes
at most one integer in $`\{0,\ldots,J+1\}`$. There are at most
$`J`$ pairs. An exhaustive scan therefore acquires two different
integers $`c_0,c_1\le J+1`$ passing every target derivative gate.
This also covers $`\mathcal P=\varnothing`$, when $`J=0`$.

Test $`\gcd(c_1-c_0,N)`$. The strict difference bound makes any
nonunit a proper factor. Otherwise the two derivatives at
$`x_0=r/Q\pmod N`$ differ by the unit

$$
2(c_1-c_0)Q L_m(x_0)\pmod N.
$$

Test those derivatives by gcd. A proper gcd is a factor; they
cannot both vanish modulo $`N`$, so otherwise one is an $`N`$-unit.
Choose its coefficient. This completes all derivative gates with
$`0\le c\le J+1`$. There is no subsequent addition of the radical
$`\mathrm{rad}(\prod_i s_i)`$.

All tests have polynomial cost in the acquired factor lists and
field description. For fixed polylogarithmic $`m`$, the target-bit
bound gives $`J\le m\sum_i\mathrm{bitlength}(s_i)=n^{1/2+o(1)}`$.
Both guards consequently hold for all sufficiently large inputs.
Guard failures use the same independent finite fallback as the
original source, not a recursive call on the unchanged input.
The actual child-operand and final norm-box guards are still checked.

Every correction still preserves the old values, exact prescribed
anchor, monicity and parity. The existing Taylor and divided-difference
proofs therefore give the same written-order square ideals. Their
arithmetic certificates, rather than an assumed class-group or
maximal-order computation, remain the output.

## 4. Acquire separated points and keep the carry denominator

In a fixed good environment the original padded proposal universe
$`\Omega`$ and its eligible subset have sizes $`T_0,A`$ satisfying
$`T_0\ge V^2/(256p)`$ and $`A\ge T_0/n^2`$.
The source points obey

$$
V/2\lt b\le3V/4,\quad 0\lt a\lt b,\quad12a\le11b,
\qquad MV/16\le rb-Qa\le MV/8.
$$

The incoming prime $`p`$ divides $`G(P)`$ and does not divide $`Q`$.
Choose

$$
\varepsilon=\frac1{2^{20}mn^2},\qquad
V\ge2^{20}mpn^2,\qquad m\le n^2.
$$

These are executable guards. A strip $`|a/b-x|\lt\varepsilon`$
contains at most $`2\varepsilon V^2/p+2V`$ parent-lattice points:
for each denominator the numerator interval has length at most
$`2\varepsilon V`$ and occupies one residue modulo $`p`$.
At any prefix of fewer than $`m`$ retained slopes, their excluded
strips therefore contain at most

$$
2m\varepsilon V^2/p+2mV
\le V^2/(2^{18}pn^2)\le A/1024.
$$

Use the previous first-eligible selector and retain its mod-eight
cell, discarding the selector point. At most half the eligible mass
lies in cells with occupancy below $`A/128`$. Within a good cell,
every separated prefix leaves at least
$`A/128-A/1024\ge A/256`$ eligible choices. Reject the other cells
and all excluded strips at each stage, with the same cap of $`n^3`$
completed proposals. The conditional good-environment completion
probability is at least

$$
\frac{1-e^{-n}}2\left(1-me^{-n/256}\right).
$$

Every failed environment or cell still costs at most
$`(m+1)n^3`$ completed predicate calls. The original paid
good-environment theorem thus supplies a polynomial expected source
cost whenever the displayed failure terms are bounded away from one.
Cross multiplication tests the strips exactly. No factorer operand
is enlarged by the filter.

The tuple law changes. If a prefix has $`U`$ available eligible
points, each particular next point has unconditioned probability

$$
\frac{1-(1-U/T_0)^{n^3}}{U}
$$

of being chosen at that capped stage. Multiply these factors over
prefixes for the unnormalized probability of a completed tuple.
Given the prefix and current-stage completion, the next point is
uniform on its available set; conditioning on all future completion
need not preserve that uniformity. If $`A_j`$ is the original cell
occupancy and $`a_j`$ its separated-batch completion probability,
final cell weights are proportional to $`A_j a_j`$. These are the
unpreempted laws. Proper-factor exits remain coupled successes,
without a uniform nonfactor posterior assertion. All selection is
public and preserves the retained private-root fibers.

The acquired separation gives
$`|D_{ij}|\ge\varepsilon V^2/4`$. Use it in the actual carry update.
After $`r_1`$ records write $`H_{r_1}=\|F_{r_1}\|_1`$,
$`L=\prod_{j\le r_1}(b_jX-a_jY)`$, $`\ell=L(P)`$ and
$`e=d-r_1-2`$. The next target $`v=s^2`$ gives

$$
t=\frac{v-F_{r_1}(P)}{2G(P)b\ell},\qquad
\|C_P\|_1\le |t|/b^e+2eb,
\qquad F_{r_1+1}=F_{r_1}+2GLYC_P.
$$

Keep this denominator instead of bounding $`t`$ separately. Since
$`|F_{r_1}(P)|\le H_{r_1}b^d`$,

$$
H_{r_1+1}\le H_{r_1}+4eb\|G\|_1\|L\|_1
+\frac{\|G\|_1\|L\|_1}{|G(P)\ell|}
\left(vb^{-e-1}+H_{r_1}b^{r_1+1}\right).
$$

Use $`\|G\|_1\le2M`$, $`\|L\|_1\le(2V)^{r_1}`$,
$`|G(P)|\ge MV/16`$ and
$`|\ell|\ge(\varepsilon V^2/4)^{r_1}`$.
The last coefficient of $`H_{r_1}`$ is at most
$`32(8/\varepsilon)^{r_1}`$. The coefficient of $`v`$ is that
same actual coefficient divided by $`b^d`$, hence no larger.
The carry-digit term is at most $`4dM(2V)^{r_1+1}`$.
Put $`T_v=\max_i s_i^2`$ and
$`K_{r_1}=1+32(8/\varepsilon)^{r_1}`$. Iterating gives

$$
H_m\le[H_0+m(T_v+4dM(2V)^m)]
\prod_{r_1=0}^{m-1}K_{r_1},\qquad
\prod_{r_1=0}^{m-1}K_{r_1}
\le33^m(8/\varepsilon)^{m(m-1)/2}.
$$

Let $`B_0=\max(1,H_0,T_v)`$. The bracket is at most
$`6dmM B_0(2V)^m`$. The final correction from Section 3 adds
at most $`4M(J+1)(2V)^m`$ to the coefficient norm.
Since $`J+1\le2m^2B_0`$ and $`d\ge m+2`$, a convenient full bound is

$$
H_{\rm final}\le
16dmM B_0(2V)^m33^m
(8/\varepsilon)^{m(m-1)/2}.
$$

Thus the extension-height loss is now $`m\log V`$ plus
$`m^2\log(1/\varepsilon)`$, and the large final derivative radical
has also disappeared. Every record and the exact prescribed anchor
are retained throughout these updates.

## 5. Growing width and the two actual call levels

Here logarithms are base two. Keep
$`\kappa=4504`$, $`K_0=1801600`$ and
$`m_b=\mathrm{bitlength}(n)`$ from the original endpoint schedule.
Let $`d_0`$ be its least odd integer at least three with
$`K_0d_0^2m_b\ge n`$. Allow

$$
1\le m\le\lfloor d_0/100\rfloor.
$$

If this interval is empty use the existing finite fallback.
The old source still has
$`\log V\le3n/(\kappa d_0)`$ and $`\log M\le n/d_0`$.
The new strip guard holds eventually because $`V/p`$ grows as
$`2^{5e_0+O(1)}`$, whereas $`mn^2`$ is polynomial in $`n`$.
Also $`me^{-n/256}\to0`$. Thus the source caps and polynomial
expected-work proof apply uniformly over this whole width range.

Use the current mod-eight initialization and CRT anchor of the
low-height compiler: $`U=8Q R_{\rm odd}`$, where $`R_{\rm odd}`$
is the odd radical of $`\prod_i|G(P_i)|`$. The monic lift
$`\overline F`$ has the acquired value $`\overline F(P_1)=1\pmod8`$.
Its prescribed anchor obeys

$$
0\lt W\lt NU\le Q^d,\qquad W=0\pmod N,
\quad W=1\pmod{R_{\rm odd}},\quad W=r^d\pmod Q,
\quad W=\overline F(E)\pmod8.
$$

The degree $`d`$ is the least even integer at least $`\max(4,m+2)`$
with $`Q^d\ge NU`$. Since
$`\log R_{\rm odd}\le m(\log M+\log V)`$ and
$`\log Q\ge n/d_0-3`$ eventually, the unrounded threshold divided
by $`d_0`$ has uniform upper limit at most
$`1+(1+3/\kappa)/100\lt1.015`$.
Rounding up to an even integer adds less than two. In particular
the existing conservative executable guard

$$
100d\le203d_0
$$

is still eventual; the following child-size bounds need no change.
Under it, $`d\log V\le609n/(100\kappa)`$.

The local target modulus satisfies
$`\log M_i\le\log M+i+2i\log V`$. Section 2 consequently gives

$$
\mathrm{bitlength}(s_i)
\le n/d_0+2m\log V+m+O(\log n).
$$

The constant is uniform: $`NZ`$ and the primorial through $`n^3`$
have polynomial bit length for all these $`m`$. In particular the
uniform upper limit of the target-bit ratio is at most
$`6/(100\kappa)\lt1/16384`$.
Before invoking the factorer on any selected target, test

$$
\mathrm{bitlength}(s_i)\le\lfloor n/16384\rfloor.
$$

This is an eventual guard on the actual operand. Rejected search
candidates were only tested by gcd.

The following additional finite checks certify the whole norm box:
require $`n\ge8192`$,

$$
\mathrm{bitlength}(H_0)\le\lfloor n/8192\rfloor,
\qquad C_h\le\lfloor n/16384\rfloor,
$$

where the explicitly computed integer is

$$
C_h=\mathrm{bitlength}(16dmM)+7m
+\frac{m(m-1)}2\left(23+\mathrm{bitlength}(m)+2m_b\right).
$$

The first check is eventual because the initial carry gives
$`H_0\le18dQ`$. Also $`d_0^2m_b/n\to1/K_0`$, and hence
$`\limsup C_h/n\le3/(20000K_0)\lt1/16384`$ uniformly in this
width range. All remaining contributions to that ratio tend to zero.
The guards in Section 3 hold eventually too:
$`J\le m^2n/16384\le n^3/16384`$ and $`J+1\lt N`$ for large inputs.

The selected-target and initial-height checks imply
$`\log B_0\le n/8192`$. The bound of Section 4, with
$`\log(8/\varepsilon)=23+\log m+2\log n`$ and
$`\log66\lt7`$, now yields

$$
\log H_{\rm final}
\le\frac n{8192}+\frac n{16384}+\frac{3n}{100\kappa}
\lt\frac n{4096}.
$$

For every later nonzero value with $`|a|,|b|\le V`$, its bit length
is at most $`2+\log H_{\rm final}+d\log V`$.
The exact rational margin

$$
\frac{609}{100\cdot4504}+\frac2{4096}\lt\frac1{512}
$$

and $`2\le n/4096`$ therefore bound it by
$`\lfloor n/512\rfloor`$ bits. One may additionally check the
actual coefficient norm directly. Every failed finite guard uses
the independent finite fallback; none invokes the new procedure
recursively on the unchanged input. Uniform eventual validity was
proved above, rather than assumed from a typical output.

There are two distinct levels of complete-factorer calls. The original
rational predicates, retained $`b,G`$ factor lists and new determinant
factorizations use $`A_j`$ on $`O(\sqrt{nm_b})`$-bit inputs.
Selected roots $`s_i`$ can use the next stage $`A_{j+1}`$ on at most
$`\lfloor n/16384\rfloor`$ bits. Later box-norm probes can use that
same stage on at most $`\lfloor n/512\rfloor`$ bits. These are strict
smaller-input calls, so this use is compatible with recursive assembly.

Writing $`\overline T_j(u)`$ for a uniform mean complete-factorer
bound on all inputs of at most $`u`$ bits, the construction, together
with any polynomially bounded number of such later probes, has invoice

$$
\mathrm{poly}(n)\left[
1+\overline T_j\left(C\lceil\sqrt{nm_b}\rceil\right)
+\overline T_{j+1}\left(\lfloor n/512\rfloor\right)
\right]
$$

for an absolute operand constant $`C`$. All failed source epochs,
searches and completed child calls are included. The procedures can
be supplied as complete callbacks, or the second can be the new stage
already defined on smaller inputs. This component does not define
a complete next-stage factorer or assert its successful relation rate.

The [carry probes removing old ideal support](carry-ideal-support-removal.md)
have a separate paid norm bound in the fixed-polylogarithmic mode.
That bound is not imported into this growing-width result.
Similarly, at $`m=\Theta(\sqrt{n/\log n})`$ the exhaustive
$`2^m`$ small-list reader no longer has the earlier polynomial or
$`n^{O(g(n))}`$ invoice. No reader improvement is claimed here.

## 6. Finite formal scope

[ShortResidueDerivative.lean](../formalization/Wimmelbilder/ShortResidueDerivative.lean)
proves three finite facts: the actual root of a unit-slope affine
equation; at least two integers in $`0,\ldots,B+1`$ avoiding $`B`$
such equations over moduli exceeding $`B+1`$; and nonvanishing of
at least one of two affine values whose difference and slope are units.
The interval injectivity and exclusion counts are derived, not supplied.
The sieve, source law, gcd interpretations, geometry, height and complete
work bounds above remain ordinary proofs.

Frozen source SHA-256:
`5e9cd27227b5071bcb3cf5f7c22d7d7f17dd87212808da6188280704ac0dace2`.
The pinned target-only check passed with three clean axiom reports and
all nine dependency pins; no dependency build or umbrella run belonged
to that target check. Saved log
`/private/tmp/wimmelbilder-short-residue-derivative-final-check.log`,
SHA-256 `be285122b00242fdd0ca4750fc241628e746776bf7bdacd5655a94c1f4e17c15`.

The intended 393-module umbrella snapshot also passed, with registry
agreement, all nine dependency pins and the frozen target artifacts
reused. Its umbrella source SHA-256 is
`5586a7def392fbb196deb2b699aa7343680b16c8396891f1fdff80c066e40753`;
saved log `/private/tmp/wimmelbilder-incremental-393-umbrella.log`,
SHA-256 `ad9cd4eca85313f0897f677678a59c31dc798d28f6ef443e45b23499739fff7e`.
This check excludes the pending external-theorem stage-394 drafts and
does not attribute the ordinary sieve or source analysis to Lean.
