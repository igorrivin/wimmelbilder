# A paid private class source from two discriminants

Let $N=pq$ be a product of distinct odd primes. There is an actual
sampler which either finds a proper factor or prepares a private ideal
class $I$ and publishes its square $Y=I^2$ in one imaginary quadratic
class group. Conditional on the published discriminant and square, the
unpreempted source has the exact uniform square-root fiber.

The field is selected from the two fundamental discriminants belonging
to $\mathbb Q(\sqrt{-N})$ and $\mathbb Q(\sqrt{-3N})$. The multiplier is
resampled at every raw proposal. For $n=\mathrm{bitlength}(N)\ge8$,
the raw acceptance probability, including a public balanced-coefficient
guard, is at least $1/(2560n^2)$. All private preparation has polynomial
expected bit work. Factored integers are generated directly, not
factored after an ordinary uniform draw. Every modular-root computation
is at a known prime or prime power; the algorithm never requests a
square root modulo $N$.

The returned public square has three integer coefficients bounded by
$\sqrt{|D|}\,n^6$. Their optional complete factor records require at most
three calls on integers of bit length
$\lceil n/2\rceil+6\mathrm{bitlength}(n)+3$.

The class source is a positive acquisition result. An algorithm which
extracts a class square root from its public square is still required
for the resulting factoring procedure. No polynomial class-halving
algorithm or complete faster factoring bound is supplied here.

## 1. Two fields with one common analytic parameter

For $n\lt8$, direct trial division handles the finite range. An initial
gcd with three gives a proper factor if $3\mid N$. Otherwise,
for $\nu\in\{1,3\}$ put

$$
D_\nu=
\begin{cases}
-\nu N,&-\nu N\equiv1\pmod4,\\
-4\nu N,&\text{otherwise},
\end{cases}
\qquad \Delta_\nu=|D_\nu|.
$$

Both are negative fundamental discriminants, because $\nu N$ is odd
and squarefree. They are distinct, satisfy
$N\le\Delta_\nu\le12N$, and give distinct primitive real quadratic
characters of conductors $\Delta_\nu$. Write $G_\nu$ for the ordinary
ideal class group and $h_\nu=|G_\nu|$.

The effective input is
[Tatuzawa, “On a Theorem of Siegel,” Theorem 1, printed page 164](https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf/-char/en).
For each fixed $\epsilon>0$, it gives
$L(1,\chi)>\epsilon/(10k^\epsilon)$ for primitive real characters of
conductor $k$, with at most one exception. This version has no
large-conductor threshold; the more precise Theorem 2 is unnecessary.

For this input take the same $\epsilon=1/n$ for both characters. Since
$n\ge4$ and

$$
\Delta_\nu\le12N\lt2^{n+4}\le2^{2n},
$$

at least one of the two fields satisfies

$$
L(1,\chi_{D_\nu})>\frac1{40n}.
$$

The imaginary quadratic class-number formula, with $\Delta_\nu>4$,
and $\pi\lt4$ then give

$$
h_\nu=\frac{\sqrt{\Delta_\nu}}{\pi}L(1,\chi_{D_\nu})
>\frac{\sqrt{\Delta_\nu}}{160n}.
$$

The possible exceptional character may depend on $n$. The argument
only needs that two distinct characters cannot both be exceptional
for this one common value of $\epsilon$. It does not identify which
field has the lower bound, approximate an $L$-value, or compute a class
number.

## 2. A finite, computable normalizer

Fix one of the discriminants $D\lt0$, put $\Delta=|D|$, and define

$$
A_D=\left\lfloor\sqrt{\Delta/3}\right\rfloor,\qquad
L_D=\lfloor\log_2 A_D\rfloor,\qquad Q_j=2^j\quad(0\le j\le L_D).
$$

All these integers are computed by integer arithmetic. Let

$$
Z_D=\sum_{j=0}^{L_D}Q_j(j+1)=L_D2^{L_D+1}+1.
$$

There are $O(n)$ summands, and the weights and $Z_D$ have $O(n)$ bits.
The bounds $A_D\le2\sqrt N$ and $L_D+1\le n$ imply

$$
Z_D\le2A_D(L_D+1)\le2\sqrt{\Delta}\,n.
$$

No class number or root count is part of this normalizer.

## 3. The raw coefficient proposal

Each raw trial begins with a fresh fair choice $\nu\in\{1,3\}$. In its
discriminant $D=D_\nu$ perform the following operations privately.

1. Choose $j$ with probability $Q_j(j+1)/Z_D$.
2. Choose $i$ uniformly from $\{0,\ldots,j\}$ and a factored integer $u$
   exactly uniformly from $[2^i,2^{i+1}-1]$.
3. Put $V=\lfloor(2Q_j-1)/u\rfloor$, and choose a factored integer $v$
   exactly uniformly from $[1,V]$.
4. Reject unless $Q_j\le a=uv\le A_D$ and $\gcd(u,v)=1$.
   Retain the pair with probability $2^iV/(2Q_j)$; otherwise reject.
5. Merge the known prime factorizations of $u,v$ to obtain the
   factorization of $a$.

The probability in step 4 lies in $[0,1]$ and has a power-of-two
denominator. Every uniform range draw is exact, with all its fair-bit
rejections included in the expected cost.

For any fixed ordered coprime pair $(u,v)$ whose product lies in
$[Q_j,\min(2Q_j-1,A_D)]$, its shell and $i$ are uniquely determined.
Its raw probability is

$$
\frac{Q_j(j+1)}{Z_D}\,
\frac1{j+1}\,\frac1{2^i}\,\frac1V\,
\frac{2^iV}{2Q_j}
=\frac1{2Z_D}.
$$

Thus all retained ordered coprime pairs have the same probability,
across all the shells. The two factors $u,v$ are an orientation
string; their number is not a quantity that needs to be enumerated.

The factored draws use
[Kalai's exact generator](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf),
also used in the [existing raw ideal source](raw-ideal-class-source.md).
It produces a uniform integer in $[1,X]$ with its factorization using
polynomial expected bit work in $\log X$. Use the exact generator with
upper bound $2^{i+1}-1$ and reject values below $2^i$ to obtain $u$;
this extra rejection accepts with probability greater than one half.
For $i=0$ and for upper bound one the draw is deterministic.

For precision, the generator's nonincreasing uniform integer chain
gives each prime-product candidate $r\le X$ probability $M_X/r$, where
$M_X=\prod_{\ell\le X}(1-1/\ell)$. Accepting it with probability $r/X$
makes every integer in $[1,X]$ have the same raw mass $M_X/X$.
No primes are enumerated: exact polynomial-time primality tests are
applied only to visited chain entries. The product can be rejected as
soon as it exceeds $X$; intermediate products then have at most twice
the input bit length. Its $O((\log X)^2)$ expected primality-test bound
pays for all generator rejections.

Thus all factors of $a=uv$ arrive with the proposal, and there is no
integer-factorization subroutine in private preparation. If ordinary
uniform integer draws are preferred, factoring $a$ once after checking
$a\le A_D$ is an alternative: its operand is at most $2\sqrt N$.
That alternative is unnecessary for the polynomial source stated here.

## 4. Turning one pair into one primitive ideal

For every known prime power $\ell^e\Vert a$, the whole prime power
belongs to exactly one of $u,v$. Use this bit as follows.

* If $\ell$ is unramified and split in the quadratic field, compute
  its two primitive local roots. Fix a deterministic ordering of them,
  and select the first or second according to membership in $u$ or $v$.
* If $\ell$ is ramified, retain only exponent $e=1$ and membership in
  $u$, and use the unique primitive local root.
* If $\ell$ is inert, or a ramified prime has $e>1$, reject.

For odd primes these are the roots of $b^2\equiv D\pmod{\ell^e}$.
For $\ell=2$, use the usual primitive ideal-root convention: roots are
taken modulo $2^{e+1}$ with square congruent to $D$ modulo $2^{e+2}$.
For odd $D$ there are two choices precisely when $D\equiv1\pmod8$,
and otherwise none. For even fundamental $D$ in this construction,
$D\equiv12\pmod{16}$, so there is one choice at $e=1$ and none at
higher exponents: at $e=1$ take $b\equiv2\pmod4$, giving an odd
trailing coefficient; at $e\ge2$ the square congruence modulo 16 is
impossible. These constant-size dyadic root sets are computed
by successive lifting.

CRT and the parity of $D$ now give exactly one residue $b$ modulo $2a$
with

$$
b^2\equiv D\pmod{4a}.
$$

Choose its representative in $-a\lt b\le a$, and put

$$
c_f=\frac{b^2-D}{4a}.
$$

For a fundamental discriminant, every such integral form is primitive.
Indeed an odd common prime divisor would force its square to divide
$D$. At the prime two, all three coefficients even would give
$D\equiv0$ or $4\pmod{16}$, whereas the even fundamental discriminants
in this family satisfy $D\equiv12\pmod{16}$. Neither is possible here.

This procedure gives a bijection between retained ordered coprime pairs
and the primitive ideal-root data $(a,b\bmod2a)$ with $a\le A_D$.
At a split prime the two pair assignments give exactly the two
orientations. At a ramified prime precisely one assignment survives.
The zero- and one-root cases are rejected or fixed locally.
In particular a norm with many distinct prime factors causes no
exponential list of modular roots or ideal orientations.

Modular square roots at known odd primes take polynomial expected bit
work, and prime-power lifting and CRT take polynomial bit work. There
are at most $\log_2 a$ prime factors with multiplicity. Thus this whole
step costs polynomial expected work in $n$, including failures.

## 5. Exact rejection to canonical reduced forms

Retain the form $f=(a,b,c_f)$ precisely when

$$
a\le c_f,\qquad
b\ge0\ \text{if }a=c_f.
$$

Together with $-a\lt b\le a$, these are the standard canonical
reduction conditions. Every primitive positive definite class of
discriminant $D\lt-4$ has exactly one such representative. Conversely,
a reduced form satisfies

$$
\Delta=4ac_f-b^2\ge3a^2,
$$

so its leading coefficient belongs to the sampled range $a\le A_D$.
Its unique centered $b$ and its unique local orientations determine
exactly one surviving pair $(u,v)$ in the preceding construction.

Consequently every canonical reduced form, and hence every class of
$G_D$, has exactly the same raw probability

$$
\Pr(\text{this trial returns }I\mid D)=\frac1{2Z_D}.
$$

The raw acceptance probability at this discriminant is exactly
$h(D)/(2Z_D)$. No reduction-fiber multiplicity is being approximated:
the sampler rejects to the canonical reduced domain before output.

The convention at the boundaries is necessary. Centering in
$(-a,a]$ selects $b=a$ rather than $b=-a$; at $a=c_f$ only the
nonnegative $b$ is retained. Without these conditions ambiguous
classes would have different multiplicities.

## 6. A public balanced-coefficient guard

Square the saved private form and reduce the result canonically, writing
the public class $Y=I^2$ as $F=(a_F,b_F,c_F)$. Retain it only if

$$
a_F n^6\ge S_D,\qquad S_D=\lceil\sqrt\Delta\rceil.
$$

This predicate depends only on the public square. In particular it
does not select one private root of that square over another.

Here is an elementary bound for the discarded cusp. For every integer
$a$, there are at most $2^{\omega(a)}\le\tau(a)$ primitive ideal roots
and hence at most that many canonical reduced forms with leading
coefficient $a$. For real $X\ge1$,

$$
\#\{F:a_F\lt X\}
\le\sum_{a\le X}\tau(a)
\le X(1+\log X).
$$

The first bound deliberately overcounts both the boundary and norms
equal to $X$. The second follows by summing $\lfloor X/d\rfloor$.
For $X\lt1$ there are no such leading coefficients.

A failed guard has $a_F n^6\lt S_D$. Its left side is an integer, so
it is at most $S_D-1\lt\sqrt\Delta$. Thus all failed squares lie in
the cusp with $X=\sqrt\Delta/n^6$, with no ceiling-factor loss.
Also $1+\log X\le n$ whenever $X\ge1$, using
$\Delta\le12N$ and $n\ge8$.

For these fundamental discriminants the class-group kernel
$K_D=G_D[2]$ has size at most eight. This follows equivalently from
the standard ambiguous-form partition rule: the odd part has at most
three distinct primes, its unordered coprime partitions have at most
four choices, and the even-discriminant case has fibers of size two.
Since the unguarded $I$ is uniform on $G_D$, its square is uniform on
$G_D^2$, of size $h(D)/|K_D|$.

At the good discriminant of Section 1, the fraction of squares removed
by the guard is therefore at most

$$
\frac{8X(1+\log X)}{h(D)}
\lt\frac{1280}{n^4}\le\frac12.
$$

For a retained public form, reduction gives
$|b_F|\le a_F\le\sqrt{\Delta/3}$, and the guard gives
$a_F\ge\sqrt\Delta/n^6$. Consequently

$$
0\lt c_F=\frac{b_F^2+\Delta}{4a_F}
\le\frac{a_F}{4}+\frac{\Delta}{4a_F}
\le\sqrt\Delta\,n^6.
$$

The same final bound holds for $a_F$ and $|b_F|$.
The public guard thus has a proved constant admission fraction in at
least one of the two fields and gives the stated short public
coefficients. It is not a bound on the largest coefficient of the
private saved form.

## 7. Paying for normalization and failures

At the good one of the two discriminants, Sections 1--2 give

$$
\frac{h(D)}{2Z_D}>
\frac{\sqrt{\Delta}/(160n)}{4\sqrt{\Delta}\,n}
=\frac1{640n^2}.
$$

The additional public guard accepts at least half those squares.
Choosing the multiplier afresh at every raw trial therefore gives
overall acceptance probability at least $1/(2560n^2)$. Fresh proposals
have this bound after every earlier rejection, including a rejection
by the public guard. In particular the algorithm does not get stuck
repeatedly sampling in a possibly exceptional field.

One proposal has conditional expected cost at most a polynomial
$\mu(n)$. This includes all failed coefficient proposals, factored
draws and their primality tests, local root computations, CRT, form
tests, class squaring, reduction and the public guard. Summing the
conditional cost over reached trials gives total expected preparation
cost at most $2560n^2\mu(n)$. No independence between cost and
acceptance is assumed.

The source terminates almost surely and has the claimed finite mean.
A complete factoring algorithm can additionally interleave its
persistent deterministic backup; any factor obtained that way only
preempts later work.

Let $m_b=\mathrm{bitlength}(n)$. From $\Delta\lt2^{n+4}$ and
$n\lt2^{m_b}$, every retained public coefficient has at most

$$
\ell_{\rm pub}=\lceil n/2\rceil+6m_b+3
$$

bits, allowing a sign bit. If an application requires complete factor
records for these three public coefficients, it may call a factorer
$A$ for arbitrary positive integers on each nonzero absolute
coefficient. These are at most three
calls on $\ell_{\rm pub}$-bit inputs, after the source has already
completed. Zero and one need no factorization. With
$\mathcal T_A(\ell)=\max_{\mathrm{bitlength}(m)\le\ell}\mathbb E T_A(m)$,
the combined mean is at most

$$
\mathrm{poly}(n)+3\mathcal T_A(\ell_{\rm pub}).
$$

These factor records depend only on the public square and do not alter
its private-root fiber. No private trailing coefficient is factored.
An application making these calls recursively must keep the actual
child-smaller-than-parent test; $\ell_{\rm pub}\lt n$ eventually, so a
finite fallback handles that size guard. This only settles the
operand-size issue. The present class source is proved for squarefree
semiprimes, whereas the public coefficient inputs are arbitrary
integers. Iterating this source as a complete factorer would require an
all-input extension as well as the class-halving algorithm; neither is
established by the optional coefficient calls.

## 8. What remains hidden after publishing a class square

All proposal descriptors, local orientations, generated factor records
and the saved form remain private. The public output is $D$ and the
canonical reduced class square

$$
Y=I^2.
$$

The stated public transcript excludes the sampler's internal random
tape, its successful proposal's metadata and its elapsed running time.
The fiber claim does not condition on disclosure of those private
data.

Before the public guard, conditional on $D$, the unpreempted output
$I$ is uniform on $G_D$. After the guard it is uniform on the preimage
of the eligible square classes. The public square is uniform on that
eligible subset of $G_D^2$. The final discriminant itself need not be
uniform: acceptance reweights it by its actual class count and guard
admission.

Let $K_D=G_D[2]$. Every $Y\in G_D^2$ has exactly $|K_D|$ square roots.
For every eligible $Y$, the guard is constant on its whole fiber, and

$$
\Pr(I=I_0T\mid D,Y)=\frac1{|K_D|}
\qquad(T\in K_D)
$$

for any one root $I_0$ of $Y$. The same statement holds conditional on
the number of earlier failed proposals and their published multiplier
choices, since the current proposal is fresh. It also holds after
conditioning on independent public reader coins and any decisions
computed from $D,Y$ and those coins. It does not authorize publishing
the successful private form's leading coefficient or its orientation
string.

In particular, suppose an independent procedure, given only the
public $D,Y$, returns any valid class square root $J$ of $Y$. Then
$IJ^{-1}$ is exactly uniform on $K_D$, conditional on all of that
procedure's public data and successful verification. This remains
true if the procedure sometimes reports failure; its success event
uses no saved-form information.

The finite fiber equivalence and preimage-cardinality identities behind
this argument are checked in
[ClassSquareCancellation.lean](../formalization/Wimmelbilder/ClassSquareCancellation.lean).
The arithmetic class-group interpretation, actual sampling distribution
and conditional probability law here remain ordinary proofs.

## 9. Factor readout and the scope of preemption

For these fundamental discriminants, ambiguous classes represent the
elements of $K_D$. Their standard reduced-form identities give
unordered coprime factorizations of the odd part of $D$, with equal
fibers, as in the
[class-square readout](class-square-relation-acquisition.md#1-the-class-square-and-its-factor-readout).
For odd $D$ the partition fibers have size one, and for even
$D=-4\nu N$ they have size two. Fix the side containing $p$ in an
unordered partition. The side of $q$ is a free binary choice, and the
known prime three, when present, is another free choice. Exactly half
the partitions, and hence exactly half of $K_D$, separate $p$ and $q$.
Thus a verified root $J$ obtained from the public square gives a
proper factor with conditional probability exactly $1/2$.

Explicitly, reduce $IJ^{-1}$ to its ambiguous form $(a,b,c)$. If
$b=0$ or $b=a$, compute $\gcd(a,N)$; if $a=c$, compute
$\gcd(2a-b,N)$. The identities $D=-4ac$, $D=a(a-4c)$ and
$D=(b-2a)(b+2a)$ respectively show that this gcd is proper precisely
when the associated partition separates $p$ and $q$. Powers of two
and the known prime three do not affect that test.

A generated prime factor or a gcd during preparation may already reveal
a proper factor of $N$. Such an exit can be taken immediately. Its
justification is a coupling with the unpreempted sampler above:
replace that whole later path by an earlier successful factor return.
This cannot reduce factor success or increase work. One must not
instead delete those forms and claim that the remaining conditional
class law is still uniform on every square fiber.

For fixed $D=-N$ or $-4N$ alone, the same unguarded finite sampler is
valid, but its exact raw normalization is still $h(D)/(2Z_D)$. The
inverse-polynomial rate proved here uses two distinct fundamental
discriminants and resamples their multiplier at each raw trial.
The public balanced guard additionally uses the lower bound on that
good field's class number.
Likewise, the fundamental-discriminant root rules above are not an
unproved extension to arbitrary nonmaximal orders.

The remaining constructive task is an actual class-halving algorithm
on these public squares, with its own complete cost and success law.
The sampler supplies the saved-class ambiguity and pays for its
acquisition; it does not supply that arithmetic operation.
