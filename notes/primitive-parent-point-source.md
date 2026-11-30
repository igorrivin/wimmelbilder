# Primitive parent points and polynomial record preparation

The rational phase of the [low-height record compiler](incremental-low-height-records.md)
can use completely factored arbitrary cofactors. An explicit primitivity
test replaces both smoothness and denominator roughness. A direct lattice
count gives constant acceptance for every admitted environment, so the
old smoothness-dependent good-environment theorem is unnecessary.

Here is the resulting actual component. Fix a positive constant $`C`$ and
$`1\le m\le C\,\mathrm{bitlength}(n)`$. Given an odd composite
$`N`$ of bit length $`n`$ and an admitted supplied parent prime, the
construction returns a proper factor or one monic field with $`m`$
fully factored square-value records and their explicit invertible
square ideals. Its initialization and all $`2^m`$ bounded-list square
tests have polynomial expected work, using the existing
[complete one-third factorer](joint-parameter-complete-descent.md).
Every later nonzero norm in the acquired point box has at most
$`\lfloor n/512\rfloor`$ bits, with an executable coefficient check.

This preserves supplied private-root fibers. It does not acquire roots
of the new rational prime factors, inherit the old fixed smooth-base
rank bound, or prove that a useful relation exists. In particular,
polynomial preparation and inspection are not a complete factorer.

The [short-derivative refinement](short-jet-complex-record-source.md)
preserves these records while making the final field totally complex.
It acquires short exact point derivatives before adding an explicit
positive correction. Preparation remains polynomial, and both linear
box norms and the carry-support probes retain their $`n/512`$ recursive
input cap. The resulting ratio extensions are everywhere unramified;
this statement does not supply a global relation or a stopping rate.

The [two-prime target sampler](two-prime-target-record-source.md) returns
each target root with at most two known prime factors. It removes target
factorization and the coprime-shift search, and permits
$`B=m_b^2\lceil\sqrt{m_b}\rceil`$ while preserving polynomial preparation
and both later recursive norm caps. Its target law is specified separately.

The [fixed-parent subpower schedule](subpower-record-probe-source.md)
instead uses geometric parent three and a polynomial point box.
It factors $`O(n^{1/3})`$-bit preparation operands with the old stage,
while later probe operands have $`O(n^{2/3}\log n)`$ bits. This changes
the cost tradeoff; it acquires neither a private root of three nor
independent parent directions.

## 1. The point sampler and its finite guards

Put $`\kappa=4504`$. Let the supplied parent be a verified odd prime
$`p\in(2^{e_0},2^{e_0+1}]`$, with its unit check against $`N`$.
Take a known prime $`Q\in(3M/4,M]`$ coprime to $`N`$, and
$`r\in(M/2,3M/4]`$. Require

$$
V=2^{6e_0},\quad e_0\ge1,\quad V\ge16,\quad V\ge32p,
\quad V\lt M/4,\quad MV\lt N,\quad2V^2\lt N,
$$

$$
V\ge4096p\bigl(\mathrm{bitlength}(V)+6\bigr).
$$

These are integer tests. They imply $`0\lt r\lt Q`$ and $`p\lt Q`$.
Propose points in the same parent-congruence polygon as before:

$$
V/2\lt b\le3V/4,\qquad MV/16\le rb-Qa\le MV/8,
\qquad b\text{ odd},\qquad p\mid rb-Qa.
$$

Write $`L=MV/(16Q)`$ and $`A_{\rm geom}=VL/4`$. Then
$`V/16\le L\lt V/12`$ and
$`V^2/64\le A_{\rm geom}\lt V^2/48`$. The allowed numerator
interval has length $`L`$ independently of $`b`$. The polygon implies
$`0\lt a\lt b`$ and $`a/b\lt8/9\lt11/12`$.

Choose $`b`$ uniformly among the odd integers in its interval. Let
$`a_{\rm first}`$ be the least integer at or above the lower numerator
endpoint in the progression $`a=rQ^{-1}b\pmod p`$. Choose uniformly
$`j\in\{0,\ldots,J_{\rm pad}-1\}`$, where
$`J_{\rm pad}=\lfloor L/p\rfloor+2`$, and propose
$`a=a_{\rm first}+jp`$. Reject a numerator beyond its upper endpoint.
Each geometric point has the same raw mass $`1/T_0`$, with

$$
V^2/(256p)\le T_0\le V^2/(24p).
$$

Indeed the odd-denominator count lies between $`V/16`$ and $`V/4`$,
and $`L/p\le J_{\rm pad}\le2L/p`$ since $`L/p\ge2`$.
Exact fair-bit rejection implements each uniform finite draw with
constant expected repetitions; these costs are included throughout.

Test $`\gcd(a,b)=1`$ directly. A primitive point automatically has
$`p\nmid b`$, because the parent congruence would otherwise give
$`p\mid a`$. Define $`c=(rb-Qa)/p>0`$. Since $`b\lt Q`$,
the identity $`Qa=rb-pc`$ also gives $`\gcd(b,c)=1`$.
No smoothness or roughness predicate is used.

## 2. Every environment has enough primitive points

For odd $`k\le V`$, count the geometric points with $`k\mid a,b`$.
Write $`a=kx,b=ky`$. The number of odd $`y`$ in the scaled interval
is $`V/(8k)`$ with error at most one. Each numerator interval has
length $`L/k`$. If $`p\nmid k`$, its parent congruence selects one
residue modulo $`p`$; if $`p\mid k`$, that congruence is automatic.
Thus, putting $`h_k=p`$ or $`1`$ respectively, the count is

$$
C_k=\frac{A_{\rm geom}}{2h_k k^2}+E_k,
\qquad |E_k|\le\frac V{8k}+1+\frac L{h_k k}
\le\frac V{4k}+1.
$$

Möbius inversion over odd $`k`$ is exact, since $`b`$ is odd and
$`\gcd(a,b)\lt V`$. The infinite main term is

$$
\frac{A_{\rm geom}}{2p}(1-1/p)
\prod_{\ell\ne2,p}(1-\ell^{-2})
=\frac{A_{\rm geom}}p
\frac{p/(p+1)}{2\zeta(2)(1-1/4)},
$$

where the product runs over primes. The elementary estimate
$`\prod_\ell(1-\ell^{-2})\ge1/4`$ suffices: apply
$`\prod(1-u_j)\ge1-\sum u_j`$ and
$`\sum_{j\ge2}j^{-2}\le1/4+\int_2^\infty x^{-2}\,dx=3/4`$.
The main term is therefore at least $`A_{\rm geom}/(8p)`$.

The sum of the finite errors is at most $`V(\ln V+5)/4`$.
Extending the main term past $`V`$ costs at most
$`(A_{\rm geom}/2)\sum_{k>V}k^{-2}\le A_{\rm geom}/(2V)\lt V/96`$.
Consequently the number $`A_{\rm prim}`$ of primitive odd-denominator
points satisfies

$$
A_{\rm prim}\ge\frac{V^2}{512p}-\frac{V(\ln V+6)}4
\ge\frac{V^2}{1024p}.
$$

The last inequality follows from the displayed finite guard, using
$`\mathrm{bitlength}(V)\ge\ln V`$. Raw primitive acceptance is
at least $`24/1024>1/64`$, uniformly in every admitted $`r,Q,p`$.
This count uses no prime equidistribution, smoothness estimate or
factorization of a rejected candidate.

For $`n\ge8`$ it implies the earlier weaker bounds
$`T_0\ge V^2/(256p)`$ and $`A_{\rm prim}\ge T_0/n^2`$.
Thus the [separated batch proof](short-residue-record-refinement.md#4-acquire-separated-points-and-keep-the-carry-denominator)
applies with this eligible set. Retain $`m\le n^2`$,
$`\varepsilon=1/(2^{20}mn^2)`$, $`V\ge2^{20}mpn^2`$, and
$`n^3`$ completed proposals per selector and stage. Every environment
has epoch-completion probability at least

$$
\frac{1-e^{-n}}2\left(1-me^{-n/256}\right).
$$

Impose the integer guard
$`n\ge256(2\,\mathrm{bitlength}(n)+4)`$. Together with $`m\le n^2`$
it gives $`me^{-n/256}\le1/16`$, so the epoch bound is at least
$`1/8`$ for $`n\ge8`$. Failed guards use the inherited finite fallback.
All failed cells and prefixes are charged. There is no exceptional
good-environment event left to average over.

## 3. Complete records and the actual conditional law

Gcd-test $`b`$ and $`rb-Qa`$ against $`N`$ before returning a point.
Their strict positive bounds below $`N`$ make any nonunit gcd proper.
After a separated batch, apply the same test to every nonzero
$`D_{ij}=b_i a_j-a_i b_j`$, whose absolute value is below $`2V^2\lt N`$.
Factor only returned $`b,c`$ and nontrivial $`|D_{ij}|`$, keeping
canonical complete lists. Assemble the list for $`|G(P)|=pc`$
from the known parent and that for $`c`$. Expanded products are not
newly factored. These calls may all be deferred until batch completion.

At a fixed environment the unpreempted primitive-point law is uniform.
For a separated prefix with $`U`$ available eligible points, the
unconditioned probability of a particular next point is
$`[1-(1-U/T_0)^{n^3}]/U`$. Completed tuple probabilities multiply
these factors over prefixes. Final cell weights are its original
occupancy times its batch-completion probability. Conditioning on
future completion need not preserve a uniform next-point law.
Proper-factor exits are coupled successes; no new uniform survivor
posterior is claimed. All choices are public, so every supplied
conditional private-root fiber is preserved.

The literal incidence remains $`-G(P)=pc`$, with **every** prime
column of arbitrary $`c`$ retained. Factoring $`c`$ does not acquire
a square root of $`c\pmod N`$. A same-parent ratio has image
$`c_i/c_j`$, not an independently supplied parent direction by itself.
The former fixed smooth-base support/rank theorem is not inherited.
One may acquire a uniform public parent prime by interval proposals
and primality tests; that does not acquire its private square root.
The cost and law of the original private seeds remain those of their
actual upstream source.

## 4. The new integer schedule and its operative factor calls

Put $`m_b=\mathrm{bitlength}(n)`$ and choose the explicit default

$$
B=m_b\lceil\sqrt{m_b}\rceil,\qquad d_0=\lceil n/B\rceil,
\qquad e_0=\left\lfloor\frac{n-5}{2\kappa d_0}\right\rfloor-1,
\qquad M=\lfloor N^{1/d_0}\rfloor.
$$

Here $`B`$ is an operand-bit schedule, not a smoothness cutoff.
Test $`d_0\ge3,e_0\ge1`$ before forming $`V=2^{6e_0}`$, and
all guards above. Drop the old $`e_B`$, $`e_0>e_B`$,
$`d_0^2m_b`$, $`1471`$ raw-field and coefficient-window guards:
none is used by this point sampler or the incremental compiler.
Require $`M\ge2^{200}`$. The same primary Rosser--Schoenfeld
[interval calculation](square-rational-cofactor-point-source.md#2-prime-supply-and-character-estimates)
gives at least $`M/(100\ln M)`$ primes in $`(3M/4,M]`$.
Uniform integer proposals with exact primality tests therefore acquire
a uniform $`Q`$ in $`O(\log M)`$ mean proposals, with all rejections
charged. Draw $`r`$ uniformly in its interval.

For each fixed polylogarithmic record schedule,

$$
n/d_0\sim B,\qquad \log_2M\sim B,
\qquad e_0\sim B/(2\kappa),\qquad V/p\gg mn^2.
$$

All geometric and population guards are therefore eventual. The
actual initial factor operands satisfy the convenient bounds

$$
\mathrm{bitlength}(c)\le2+n/d_0+5e_0\le8B,
\quad\mathrm{bitlength}(b)\le1+6e_0\le8B,
\quad\mathrm{bitlength}(|D_{ij}|)\le2+12e_0\le8B.
$$

The compiler requires exactly primitivity, odd denominators, one
mod-eight cell, the stated geometry, unit $`b,G,D`$ gates and these
complete lists. No local CRT or ideal-square argument uses smoothness.
The factor outputs are operative: they determine the local target
moduli, the future forbidden support $`Z`$, and the explicit odd-prime
roots. Factoring each selected target root determines the final
derivative exclusions and the written-order square-ideal certificates.

Use the current least-even-degree initialization with
$`U=8QR_{\rm odd}`$, $`Q^d\ge NU`$ and the mod-eight point calibration.
The [short-residue rule and separated carry](short-residue-record-refinement.md)
then give, uniformly for fixed polylogarithmic $`m`$,

$$
d=d_0+O(m)+o(d_0),\qquad H_0\le18dQ,
$$

$$
\mathrm{bitlength}(s_i)=O(B+i\log V+\log n)=O(mB+\log n),
\qquad \log\lVert F_{\rm final}\rVert_1=O(mB+m^2\log(mn)).
$$

The support products and roughness primorial through $`n^3`$ have
polynomial written size. The small-derivative guards remain eventual.
Also $`d\log_2V\le(3/\kappa+o(1))n`$ while the log-height is
polylogarithmic, so the actual check

$$
\mathrm{bitlength}(\lVert F_{\rm final}\rVert_1)
+d\lceil\log_2V\rceil+1\le\lfloor n/512\rfloor
$$

is eventual. It bounds every later nonzero box norm. The existing
[carry support-removal probe](carry-ideal-support-removal.md) also
keeps its paid bound: its degree is polylogarithmic,
$`t\log\|F\|_1=o(n)`$, and $`d\log(2t)=o(n)`$ because
$`B\gg\log n`$. No progress frequency is inferred.
Guard failures use independent finite fallback, never a recursive
call on unchanged $`N`$. Expanded field arithmetic is polynomial;
in particular the binary irreducibility sampler has mean at most $`d`$.

## 5. The complete invoice and its limits

For uniform complete-factorer bounds $`\overline T_A,\overline T_{\rm new}`$,
construction and any polynomially bounded number of later probes cost

$$
\mathrm{poly}(n,m)\left[
1+\overline T_A\bigl(C_0(mB+\log n)\bigr)
+\overline T_{\rm new}(\lfloor n/512\rfloor)\right].
$$

Condition before every complete call on its actual fixed operand.
This includes failed source epochs, searches and all child work.
The new-stage callback may be the same procedure already defined
on smaller inputs; the component does not supply its stopping rule.

The existing complete bound on an $`L`$-bit input is
$`\exp(O(L^{1/3}(\log L)^{2/3}))`$.
For the default above and $`m\le C m_b`$, every construction operand
has $`L=O(m_b^{5/2})`$ bits. Its factorization therefore costs

$$
\exp\bigl(O(m_b^{5/6}(\log m_b)^{2/3})\bigr)=n^{o(1)}.
$$

There are polynomially many calls. Initialization has polynomial
expected work, and $`2^m=n^{O(C)}`$ polynomial-cost individual field
square tests give polynomial bounded-list inspection. Including later
probes, the invoice becomes
$`\mathrm{poly}(n)(1+\overline T_{\rm new}(\lfloor n/512\rfloor))`$.
The factors $`(\log L)^{2/3}`$ were charged: choosing $`B=m_b^2`$
instead would give $`L=O(m_b^3)`$ and only a
$`n^{O((\log\log n)^{2/3})}`$ construction bound by this argument.

All count, mean-work, source-law and height statements here are ordinary
proofs. The existing finite carry, derivative and ideal identities are
reused without changing their statements; no new Lean theorem is
claimed. The acquired records still need an actual useful dependence
with the original incidence before they complete an exponent-lowering
factorer.
