# Fixed-parent primitive records with subpower probe operands

The later [original-seed square-anchor construction](original-seed-square-anchor-source.md)
acquires an original saved-root row in polynomial expected preparation,
with no preceding factorer calls. Its original-helper probes have
$`O(\sqrt n\log^2n)`$-bit operands. That construction and this earlier
fixed-parent schedule remain separate source laws; neither supplies a
useful-hit or complete stopping theorem.

This changes the integer schedule of the
[primitive point](primitive-parent-point-source.md),
[AP target](two-prime-target-record-source.md), and
[short-jet](short-jet-complex-record-source.md) component, not its exact
interpolation or ideal identities. It supplies a field and paid probes,
not a useful-relation frequency or a complete exponent-lowering factorer.

## 1. Independent parent and point-box scales

Let $`N`$ be an odd composite integer of bit length $`n`$. Trial division
by three gives a factor or makes $`p=3`$ an $`N`$-unit. Put

$$
m_b=\mathrm{bitlength}(n),\quad v=8m_b,\quad V=2^v,\quad
B=\lceil n^{1/3}\rceil,\quad d_0=\lceil n/B\rceil,\quad
M=\lfloor N^{1/d_0}\rfloor,\quad 1\le m\le C_0m_b,
$$

where $`C_0\gt0`$ is fixed. All roots and ceilings here are exact integer
operations. Acquire a prime $`Q\in(3M/4,M]`$, testing $`\gcd(Q,N)`$,
and draw $`r`$ uniformly in $`(M/2,3M/4]`$. Retain the literal guards

$$
d_0\ge3,\quad M\ge2^{200},\quad V\ge16,\quad V\ge32p,\quad
V\lt M/4,\quad MV\lt N,\quad 2V^2\lt N,
$$

$$
V\ge4096p(\mathrm{bitlength}(V)+6),\quad V\ge2^{20}mpn^2,\quad
m\le n^2,\quad n\ge256(2m_b+4).
$$

We expressly drop the old requirements $`p\in(2^{e_0},2^{e_0+1}]`$
and $`V=2^{6e_0}`$, and do not use $`e_0`$. The primitive count below
needs only the displayed geometry and guards. For convenient later
bounds also test $`B\ge5`$, $`Q\ge2^{B-4}`$ and $`B\ge2mv+m+2`$.
All tests eventually hold uniformly for $`m\le C_0m_b`$:
$`\log_2M=B+O(1)`$, $`V`$ is polynomial in $`n`$, and $`M`$ is
exponential in $`n^{1/3}`$. Failed guards use independent finite fallback,
never a recursive call on unchanged $`N`$.

The existing explicit prime-interval estimate gives at least
$`M/(100\ln M)`$ primes in $`(3M/4,M]`$ when $`M\ge2^{200}`$.
Uniform integer proposals and exact primality tests therefore acquire
$`Q`$ in $`O(\log M)`$ mean proposals. Every proposal has $`O(B)`$ bits.
No AP prime theorem or integer factorization is used for this environment.

## 2. The actual primitive point count and law are unchanged

Propose the same polygon points:

$$
V/2\lt b\le3V/4,\quad b\text{ odd},\quad
MV/16\le rb-Qa\le MV/8,\quad p\mid rb-Qa.
$$

Put $`L=MV/(16Q)`$, $`A_{\rm geom}=VL/4`$. Then
$`V/16\le L\lt V/12`$ and $`V^2/64\le A_{\rm geom}\lt V^2/48`$.
Each numerator interval has length $`L`$. Draw $`b`$ uniformly from its
odd denominator interval; choose the first numerator in the required
class $`rQ^{-1}b\pmod p`$, and a uniform offset among
$`J_{\rm pad}=\lfloor L/p\rfloor+2`$ positions. Reject a position beyond
the upper endpoint. Every geometric point has raw mass $`1/T_0`$, where

$$
V^2/(256p)\le T_0\le V^2/(24p).
$$

Test $`\gcd(a,b)=1`$ before any factor call. The
[primitive count proof](primitive-parent-point-source.md#2-every-environment-has-enough-primitive-points)
applies literally: for odd $`k\le V`$, put $`h_k=p`$ when
$`p\nmid k`$, and $`h_k=1`$ otherwise. The divisibility count is

$$
C_k=\frac{A_{\rm geom}}{2h_k k^2}+E_k,\qquad
|E_k|\le V/(4k)+1.
$$

Its Möbius main term is at least $`A_{\rm geom}/(8p)`$, and the
complete error and tail give at least $`V^2/(1024p)`$ primitive points.
Raw primitive acceptance exceeds $`1/64`$ in every admitted environment,
including $`r=0\pmod3`$. Primitivity then forces $`p\nmid b`$.

Use the first eligible point to select a mod-eight cell, discard that
selector, and acquire $`m`$ separated points with
$`\varepsilon=1/(2^{20}mn^2)`$. The
[strip count and cap proof](short-residue-record-refinement.md#4-acquire-separated-points-and-keep-the-carry-denominator)
use only the displayed population and $`V\ge2^{20}mpn^2`$.
With $`n^3`$ completed proposals per selector and stage, epoch completion
has probability at least $`1/8`$. Every failed cell and prefix is charged;
every fair-bit finite draw has constant mean rejection overhead.

For a prefix having $`U_{\rm avail}`$ available eligible points, a
specified next point has unconditioned capped-stage mass

$$
\frac{1-(1-U_{\rm avail}/T_0)^{n^3}}{U_{\rm avail}}.
$$

Multiply these masses along the prefix. Completed cell weights are their
eligible occupancies times completion probabilities. No uniform posterior
after future completion or proper-factor exits is asserted.

Let $`G=QX-rY`$, $`G_i=G(P_i)`$ and $`D_{ji}=b_j a_i-a_j b_i`$.
The polygon gives $`0\lt a_i\lt b_i`$, $`a_i/b_i\lt8/9`$ and
$`MV/16\le|G_i|\le MV/8`$. Gcd-test all $`b_i,G_i`$ and nonzero
$`D_{ji}`$ against $`N`$. Their strict bounds below $`N`$ make every
nonunit gcd proper. After a completed batch, factor only $`b_i`$,
$`c_i=(rb_i-Qa_i)/3`$ and nontrivial $`|D_{ji}|`$, retaining complete
lists. Assemble the list for $`|G_i|=3c_i`$; do not newly factor it.

$$
\mathrm{bitlength}(c_i)\le B+v+2,\quad
\mathrm{bitlength}(b_i)\le v+1,\quad
\mathrm{bitlength}(|D_{ji}|)\le2v+2.
$$

There are $`O(m^2)`$ records per returned batch. Since $`b_i,|D_{ji}|`$
are polynomially bounded numerically, trial division factors them in
polynomial work in $`n`$. Only $`c_i`$ needs $`A_j`$; its bound
$`B+v+2\le2B`$ follows from the retained guards. No rejected point is factored.

## 3. AP square targets and the same field compiler

Retain the geometric lists, mod-eight cell and separation. At stage
$`i`$ the unchanged local lifting acquires a unit square root of the
current $`F(P_i)`$ modulo

$$
M_i=2|G_i|b_i\prod_{j\lt i}|D_{ji}|.
$$

Odd-prime roots come from the monic even-degree leading term, an old
square value, or the anchor value one at $`G`$-support. Their unit lifts
are acquired by Hensel and CRT. The first dyadic root is supplied by the
existing mod-eight point calibration; later values retain that cell.
Shared support, including the common prime three, needs no independence.
Denote the acquired unit root modulo $`M_i`$ by $`a_i^{\ast}`$.

Apply the [blind one-or-two-prime AP sampler](two-prime-target-record-source.md#2-a-blind-one-or-two-prime-sampler)
to this unit class. Put $`C_{\rm AP}=2C`$, where $`C`$ is its fixed
effective exponent. It returns the full factor list of a target satisfying

$$
s_i\equiv a_i^{\ast}\pmod{M_i},\qquad
s_i\le M_i^{C_{\rm AP}},\qquad \Omega(s_i)\le2,
$$

in polynomial conditional expected work in $`\log M_i`$. Every output
prime exceeds $`M_i`$. Keep $`M_i\gt n^3`$. Since

$$
M_i\gt MV^2/16\gt\max(MV/8,2V^2,V),
$$

each output prime avoids all future $`G_i,b_i,D_{ji}`$ and all primes
at most $`n^3`$. Gcd-test each output prime against $`N`$; a nonunit is a
proper factor even if the target product is large. No factorization of
$`s_i`$ or Jacobsthal search remains. Uniformly over accepted targets,

$$
\log_2M_i\le B+2iv+i+2,\qquad
\mathrm{bitlength}(s_i)\le1+C_{\rm AP}(B+2mv+m+2)=:L_s.
$$

The AP constant is retained in all bounds; its numerical value is not optimized.

Use the existing monic initialization: $`U=8QR_{\rm odd}`$, where
$`R_{\rm odd}`$ is the odd radical of the $`G_i`$ support, and choose
the least even $`d\ge2m+4`$ with $`Q^d\ge NU`$. Sample and test the
monic binary irreducible polynomial, calibrate the first point modulo
eight, acquire the CRT anchor $`W`$, and apply the integer carry.
The moduli $`N,Q,8,R_{\rm odd}`$ are pairwise coprime; $`Q\nmid G_i`$
because $`0\lt b_i\lt Q`$ and $`0\lt r\lt Q`$. All prerequisites are
acquired. No prime distribution of the coefficients is used.

Here $`\log_2U\le3+(m+1)B+mv`$ and $`\log_2Q\ge B-4`$. Consequently

$$
d=n/B+O(n/B^2+m+mv/B+1)=(1+o(1))n/B.
$$

The lower degree floor is eventually inactive, so $`Q^d\lt NUQ^2`$.
The $`O(n/B^2)`$ term is not dropped. The binary irreducibility sampler
has mean at most $`d`$ and polynomial written work, including elementary
factorization of the degree.

Perform the separated exact-value carries, short exact derivative
corrections, and two-candidate anchor derivative gate. Since
$`\omega(s_i)\le2`$, each short derivative uses at most three candidates.
Finally use the [sparse positive correction](short-jet-complex-record-source.md#4-an-explicit-positive-correction-on-the-whole-real-line)
with weight $`1+T^{2k}`$. Its proof and all double-zero preservation
identities are unchanged. The final polynomial is monic, irreducible,
positive on the real line, and has the acquired simple $`N`$-root.

Writing $`H`$ for its actual coefficient $`\ell_1`$ norm, the explicit bounds give

$$
\log_2H=O((m+C_{\rm AP})B+m^2\log n).
$$

Indeed target bits are $`O(C_{\rm AP}B)`$ under $`B\ge2mv+m+2`$;
the separated and short-jet losses are $`O(B+m^2\log n)`$; and
$`\log_2\lceil Q^d/W\rceil\le(m+3)B+mv+O(1)`$. The sparse weight has
coefficient norm two, so no additive $`O(d)`$ appears in $`\log H`$.
Constants depend only on the fixed AP theorem and record schedule.
The written-order certificates $`J_i^2=(\xi_i)`$ and the
everywhere-unramified ratio conclusion are retained.

## 4. Actual smaller probe operands and complete cost

For every nonzero linear atom in $`|a|,|b|\le V`$,

$$
|\mathrm{Nm}(a-b\alpha)|\le HV^d.
$$

For the carry at a retained original record, take the least $`\tau\ge1`$
with $`b_i^\tau\ge s_i`$. Then

$$
\tau\le1+\left\lceil\frac{L_s}{v-1}\right\rceil=:\tau_{\max}
=O\left(C_{\rm AP}(B/\log n+m)\right),\qquad
|\mathrm{Nm}(\beta)|\le H^\tau(1+2\tau V)^d.
$$

The guard $`\tau_{\max}\lt d`$ is eventual. The height and degree bounds give

$$
\tau_{\max}\log H+d\log(1+2\tau_{\max}V)
=O\left(\frac{mB^2}{\log n}+m^2B+m^3\log n+\frac{n\log n}{B}\right)
=O(n^{2/3}\log n).
$$

Before any such call test the actual integer guard

$$
\mathrm{bitlength}\left(H^{\tau_{\max}}(1+2\tau_{\max}V)^d\right)
\le\lfloor n/512\rfloor.
$$

For a carry, factor the actual integral residual norm obtained by dividing
by the old ideal norm. For a box atom, factor its nonzero norm after any
certified known factors are removed. Require the operand's gcd with $`N`$
to be one or return a proper factor. The envelope eventually passes this
strict-size guard, which also covers the box norm bound.

These are the acquired linear box and original-presentation carry probes.
No assertion that an updated HNF ideal admits another such carry is used.
If a rational carry numerator is also factored, its bound is
$`M^{\tau_{\max}}(1+2\tau_{\max}V)`$, again $`O(n^{2/3}\log n)`$ bits.
Charge it as another new-stage call after its actual bit-length guard.
Rational gcd-free squareclass computation can instead use it unfactored.

Condition on the full past and each actual fixed operand before applying
the complete-factorer bound to fresh call randomness. For any polynomially
bounded number of these guarded calls the complete invoice is

$$
\mathrm{poly}(n)\left[
1+\overline T_{A_j}(O(n^{1/3}))+
\overline T_{\rm new}(O(n^{2/3}\log n))\right].
$$

A larger proved probe budget multiplies the per-probe work and must be
charged separately.

All failed point epochs, AP attempts, prime tests, gcd gates, interpolation,
field arithmetic and children are included. The initial $`2^m`$ individual
square tests are polynomial; a larger appended probe pool has its own
inspection cost and is not silently exhaustively enumerated.

If $`\overline T_{A_j}(L)=\exp(L^{\alpha_j+o(1)})`$, the preparation
factor cost is $`\exp(n^{\alpha_j/3+o(1)})`$. The smaller new-stage
operands do not themselves close a recurrence: a useful relation and
paid stopping law are still required. Setting $`p=3`$ acquires no private
square root of three modulo $`N`$ and no independent parent direction.
Literal rational incidence remains $`-G_i=3c_i`$, with every cofactor
column retained. All choices preserve only private fibers supplied upstream.

This is an ordinary parameter and construction proof. Existing finite
carry, derivative and ideal identities apply unchanged. No new Lean
statement, module count, global relation rate or complete factoring bound
is claimed.
