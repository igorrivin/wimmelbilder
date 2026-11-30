# Two-prime target roots without target factorization

This refines the [primitive parent-point source](primitive-parent-point-source.md)
and its [totally complex record compiler](short-jet-complex-record-source.md).
Every target root can be acquired with a complete list of at most two
prime factors, in polynomial expected work, without factoring that root
or searching for an integer coprime to the future support. The remaining
construction factor calls concern the original point data only.

The analytic input is the effective, unconditional Theorem 1.1 of
Thorner--Zaman, [author version 2108.10878v2](https://arxiv.org/pdf/2108.10878v2),
printed pages 1--2; the paper appeared in
[Mathematische Zeitschrift 306 (2024), 54](https://doi.org/10.1007/s00209-023-03414-3).
The exceptional real character is retained throughout the argument.
The sampler below is a derived algorithm, rather than a claim that every
unit progression has polynomial primality density.

## 1. An effective favorable-class bound

There is an absolute, effectively computable integer $`C\ge32`$ such that,
for every integer $`q\ge2`$, setting $`X=q^C`$ and
$`I=(X/2,X]`$ gives the following bound, where $`\Theta_I(q,b)`$
is the sum of $`\log p`$ over primes $`p\in I`$ with $`p\equiv b\pmod q`$:

$$
\Theta_I(q,b)\ge\frac{X}{4\varphi(q)}.
$$

in every unit class $`b`$ if the theorem has no exceptional character,
and in every class with $`\chi(b)=-1`$ if it does.

Here is a uniform choice from the primary effective constants. Fix
$`\epsilon=1/100`$. Write $`A\ge1`$ and $`c\gt 0`$ for an effective
upper relative-error constant and positive lower exponential constant
in Theorem 1.1, taking common constants for its two cases. Choose

$$
C\ge\max\left(32,\left(\frac{3\log(2A)}c\right)^2\right).
$$

An entirely rational prescription is
$`C=\max(32,\lceil(6A/c)^2\rceil+1)`$, with rational effective
bounds for $`A,c`$. These are fixed constants of the algorithm.
No exceptional character or zero is computed.

For a favorable class the theorem's multiplier satisfies $`\lambda\ge1`$.
With $`h=X/2`$, its range condition holds for every $`q\ge2`$ because

$$
\frac{\lambda X}{2\varphi(q)}\ge\frac{X}{2q}
\ge X^{32/37+1/100}.
$$

To check the error uniformly, put $`u=\log q\ge\log2`$.
The interval term vanishes since $`\log^+(\log2)=0`$, and the remaining
denominator divided by $`u`$ is at most $`1+2\sqrt C`$.
Indeed $`u^{-3/5}(\log(Cu))^{1/5}`$ decreases on this interval;
at $`u=\log2`$ use $`(\log2)^{-3/5}\lt 2`$ and
$`\log(C\log2)\le\sqrt C`$. Thus the error ratio is at least
$`C/(1+2\sqrt C)\ge\sqrt C/3`$, and the relative error is at most
$`Ae^{-c\sqrt C/3}\le1/2`$. The displayed prime bound follows.
The same bound holds with $`X`$ replaced by every real $`x\ge X`$.
The lower bound $`x/(2q)\ge x^{32/37+1/100}`$ persists as $`x`$
increases. For the error, writing
$`v=\log x`$, the ratio

$$
\frac{v}{\log q+v^{2/5}(\log v)^{1/5}}
$$

is increasing for $`v\ge C\log q`$: the derivative numerator is
$`\log q+v^{2/5}(\log v)^{1/5}(3/5-1/(5\log v))>0`$.
The same exceptional character, depending only on $`q`$, applies at
all these endpoints. This uses the effective theorem, not its ineffective
Remark 1.2. No numerical value of the absolute constant is asserted here.

The checked author PDF is version 2, SHA-256
`588ec896e0820c3620175b25da58850efbefc67b71227acac1d5c3fa4f6b3b09`.
Its proof has two printed estimates that admit direct repairs.
In Lemma 4.1, when $`\nu(\xi)=1`$, the required comparison is
$`5\lt 8(1-e^{-1})\le8\lambda`$.
For the large-$`T`$ case on printed page 11, put
$`a=(1-\theta)(1-\epsilon)`$, $`b=(1+\epsilon)/(1-\theta)`$,
and $`R=(qT)^b/x`$. The relevant zero sum has real parts greater
than $`1-a`$, and is empty if $`\delta(T)\gt a`$. Otherwise
$`0\le\delta(T)\le a`$, so $`R^{\delta(T)}\le\max(1,R^a)`$.
Thus its second error term is at most

$$
\log x\max\lbrace x/T,\ q^{1-\epsilon^2}x^{1-a}T^{-\epsilon^2}\rbrace
\le qx^{\theta+\epsilon-\epsilon\theta}\log x,
$$

using $`T\ge x^a/q`$ and $`T\ge1`$.
This replaces the printed minimum by a maximum and proves the same
terminal bound. Both repairs preserve effectivity and the stated theorem.

## 2. A blind one-or-two-prime sampler

Given $`q\ge2`$ and $`\gcd(a,q)=1`$, compute $`X=q^C`$ and
$`Y=X^2`$ once. Each independent trial flips a fair coin.

* In the first branch, draw one uniform integer $`v\in(Y/2,Y]`$ with
  $`v\equiv a\pmod q`$. Return $`s=v`$ if it is prime.
* In the second branch, draw one uniform integer $`u\in(X/2,X]`$.
  If it is prime, compute $`b=au^{-1}\pmod q`$ and $`x=Y/u`$.
  Draw one uniform integer $`v\in(x/2,x]`$ with $`v\equiv b\pmod q`$.
  Return $`s=uv`$ if $`v`$ is prime. Otherwise end the trial.

Both branches return $`Y/2<s\le Y`$. There is one candidate per
indicated draw; an unsuccessful class never creates an inner prime-search
loop. Euclid supplies the inverse because $`u\gt X/2\gt q`$.
Use an exact deterministic polynomial-time
[primality test](https://annals.math.princeton.edu/2004/160-2/p12).
The complete returned factor list is $`[v]`$ or $`[u,v]`$;
if $`u=v`$, retain exponent two.

Every endpoint is an explicit rational number. For a residue
$`b\pmod q`$, the progression indices in $`(x/2,x]`$ run from
$`\lfloor(x/2-b)/q\rfloor+1`$ to $`\lfloor(x-b)/q\rfloor`$.
Integer division computes both exactly. Fair-bit rejection samples each
finite interval uniformly, with fewer than two binary words on average.

For $`X\le x\lt2X`$, a class contains at most
$`x/(2q)+1\le3x/(4q)`$ candidates, since $`X\ge4q`$.
The favorable-class bound therefore gives conditional prime probability

$$
\frac{q}{3\varphi(q)\log x}
\ge\frac1{3\log(2X)}\ge\frac1{4\log X},
$$

where $`X\ge8`$. If $`a`$ is favorable, the first branch at endpoint
$`Y`$ instead gives probability at least $`1/(8\log X)`$ before
the fair coin. Otherwise $`\chi(a)=+1`$. The negative classes are
exactly half the unit group, so the bound at $`X`$ supplies at least
$`X/(8\log X)`$ negative-character primes in $`(X/2,X]`$.
The raw integer $`u`$ is one of these with probability at least
$`1/(8\log X)`$. Then $`\chi(au^{-1})=-1`$, and its endpoint
$`x=Y/u\in[X,2X)`$ is covered by the uniform bound just proved.
In all cases a complete trial succeeds with probability at least

$$
\frac1{64(\log X)^2}.
$$

All failed draws and primality tests are charged. Their conditional
mean bit cost is polynomial in $`\log X`$ on every trial-reach event,
so expected total work is polynomial in $`\log q`$. The output satisfies

$$
s\equiv a\pmod q,\qquad q^{2C}/2\lt s\le q^{2C},\qquad \Omega(s)\le2,
$$

and every output prime exceeds $`q`$. No factorization of $`q`$,
character oracle, or integer-factorization oracle is used. Output
uniformity is not needed and is not claimed.

## 3. Apply the sampler to the acquired target-root class

Retain the primitive source's complete initial factor lists, common
mod-eight cell, separation, and public unit gates. At stage $`i`$ its
local lifting has already acquired a unit root class $`a_i^*`$ modulo

$$
M_i=2|G_i|b_i\prod_{j\lt i}|D_{ji}|,
\qquad (a_i^*)^2=F(P_i)\pmod{M_i}.
$$

Apply the sampler with $`q=M_i,a=a_i^*`$ and call its output $`s_i`$.
Keep the literal guard $`M_i\gt n^3`$. Every returned prime exceeds
$`M_i`$, and the point geometry gives

$$
M_i\ge2|G_i|b_i\gt MV^2/16\gt \max(2V^2,MV/8,V).
$$

The last comparison follows from the inherited $`M\gt 32,V\ge16`$.
Thus these primes exceed every prime divisor of every future
$`G_j,b_j,D_{jk}`$ and every excluded prime through $`n^3`$.
The target is automatically coprime to the entire future forbidden
support. The congruence retains the already acquired local branches.
No short coprime-shift search, supplementary roughness CRT, or
factorization of $`s_i`$ remains.

Gcd-test each returned prime against $`N`$. For composite $`N`$,
any nonunit gcd is proper: a composite integer cannot divide a prime.
This gate is valid regardless of the size of $`s_i`$ or its factors.
On the unit branch use the unchanged exact carry to set
$`F(P_i)=s_i^2`$.

The derivative gates and ideal proofs apply with the supplied factor
lists. In the short-jet phase $`\omega(s_i)\le2`$, so at most three
candidates acquire each exact small unit derivative. The retained ideals

$$
J_i=(s_i,\alpha-q_i),\qquad J_i^2=(a_i-b_i\alpha)
$$

have at most $`2m`$ prime ideals in their combined support, even counting
multiplicity. This concerns the supports of these particular $`J_i`$:
a full set of primes above the same rational primes can have size
$`2dm`$. It gives no bound on the class group or its two-rank.

Every choice uses public data and coins, preserving the supplied private
root fibers. This is a new target-sampling law. No uniform coefficient
law or useful-relation rate is imported from an earlier source.

## 4. A larger preparation scale with the same recursive operands

The target factor calls were the largest construction factor operands.
Their removal permits the explicit schedule

$$
m_b=\mathrm{bitlength}(n),\qquad
B=m_b^2\lceil\sqrt{m_b}\rceil,\qquad d_0=\lceil n/B\rceil,
\qquad 1\le m\le C_0m_b
$$

for fixed positive $`C_0`$. Keep $`\kappa=4504`$ and the same formulas
for $`e_0,M,V`$ in the primitive source, with every finite geometric,
population, degree and unit guard. They hold uniformly eventually;
failed guards use the inherited independent finite fallback.
The only construction factor operands are now $`b_i,c_i,D_{ij}`$,
each of $`O(B)`$ bits. The existing complete one-third factorer prices
each call by

$$
\exp\left(O\left(m_b^{5/6}(\log m_b)^{2/3}\right)\right)=n^{o(1)}.
$$

No expanded product is newly factored. The AP targets have known lists
and $`\mathrm{bitlength}(s_i)=O(mB+\log n)`$, with constants depending
only on $`C,C_0`$. All target arithmetic and exact prime tests therefore
have polynomial expected written cost. The point sampler continues to
charge every failed epoch.

The separated carries and derivative phase retain polylogarithmic
log-height. The two-term positive correction in the
[short-derivative proof](short-jet-complex-record-source.md#4-an-explicit-positive-correction-on-the-whole-real-line)
retains this bound in the final field:

$$
d=d_0+O(m)+o(d_0),\qquad
\log H_+=O(mB+m^2\log(mn)),\qquad
d\log_2V\le(3/\kappa+o(1))n.
$$

For the support-removal carry its degree satisfies $`\tau=O(m+1)`$.
Hence

$$
\tau\log H_+=\mathrm{polylog}(n)=o(n),\qquad
d\log_2(2\tau)=o(n).
$$

Consequently both later box norms and the carry norms retain their
$`\lfloor n/512\rfloor`$-bit guards. Keep the actual integer checks
from the two cited constructions before each recursive callback.
Preparation, expanded-field arithmetic and all $`2^m`$ individual
square tests have polynomial expected work. Construction followed by
any polynomial number of guarded linear or carry probes has invoice

$$
\mathrm{poly}(n)\left(1+
\overline T_{\rm new}(\lfloor n/512\rfloor)\right).
$$

The retained finite Lean carry, derivative and written-order ideal
identities apply unchanged. The analytic prime estimate, exact sampling
law, and complexity proof here are ordinary proofs; no new formalized
prime-distribution theorem is asserted. A useful global relation or a
quantitative decreasing potential is still needed to turn this paid
source into a complete exponent-lowering operator.
