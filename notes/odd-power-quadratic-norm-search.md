# Polynomial norm-direction search for an odd prime-power gap

Let $\ell$ be a supplied odd prime, let $k=2j+1\ge1$, and put

$$
 Q=\ell^k,\qquad C=Q+2,\qquad h(X)=X^2+CX+1.
$$

All integer directions $UX+V$ with norm $\pm\ell^e$,
$0\le e\le2k$, and a supplied coefficient-bit bound can be acquired
in polynomial work in $k$, $\log\ell$, and that bit bound. The
algorithm never enumerates an interval of numerical length $Q$.
It uses an explicit integral quadratic order and a bounded polynomial
root scan, followed by integer-coordinate tests.

This also gives a factor-or-complete-list algorithm for every
non-common-coordinate neighbor with a distinct prescribed modular image
in the scaled pair problem
$F\equiv QX\pmod h$, $F\equiv Q(X+a)\pmod{h_{a,b}}$, provided
$C<N$. Exact interpolation divisibility is tested; a norm dividing
$Q^2$ alone is not treated as sufficient. These are local acquisition
theorems, not a construction of a growing globally compatible family.
All proofs and algorithmic costs here are ordinary mathematics.

## 1. Which global model can use the scale

The original monic $\ell$-Eisenstein polynomial of odd degree $d\ge3$
with constant term $-\ell$ cannot have a quadratic atom

$$
 h_i(T)=(T+v_i)(T+w_i)+1,
 \qquad F\equiv\ell^k(T+v_i)\pmod{h_i}
$$

when $k>1$. Reduction modulo $\ell$ forces $h_i\equiv T^2$.
At the unique prime above $\ell$, normalize the valuation by
$v(\alpha)=1$ and $v(\ell)=d$. In
$h_i(\alpha)=\alpha^2+\ell b\alpha+\ell c$, the first term has
the unique least valuation, namely two. The residue degree is one,
so the norm has $\ell$-valuation two. On the other hand, the literal
resultant gives $\mathrm N(h_i(\alpha))=\ell^{2k}$, because
$\mathrm N_{\mathbb Q[T]/(h_i)}(T+v_i)=1$. Hence $k=1$.

Changing the constant term to $-\ell^k$ and proving a suitable Newton
polygon statement would be a different global construction. No such
constructor is assumed below. The theorem solves the scaled quadratic
pair problem itself, which remains meaningful independently of that
global question.

## 2. An explicit order and its localized norm kernel

Let $\alpha>1$ solve $\alpha^2-C\alpha+1=0$, and define

$$
 \beta=\frac{\alpha-1}{\ell^j},\qquad S=\ell^{j+1}.
$$

Direct substitution gives

$$
 \beta^2-S\beta-\ell=0,\qquad
 \mathrm N(\beta)=-\ell,\qquad
 \alpha=1+\ell^j\beta.
$$

The polynomial for $\beta$ is Eisenstein at $\ell$, so it is the
supplied monic irreducible defining polynomial of the quadratic field.
Write $B=\mathbb Z[\beta]$ and $O=\mathbb Z[\alpha]$. Then

$$
 O[1/\ell]=B[1/\ell],\qquad
 \beta^{-1}=(\beta-S)/\ell.
$$

No maximal order is computed. The following elementary denominator
test identifies the precise kernel needed by the algorithm. For
integers $A,B_1$ not both divisible by $\ell$,

$$
 \mathrm N(A+B_1\beta)=A^2+SAB_1-\ell B_1^2
$$

has $\ell$-valuation zero if $\ell\nmid A$, and valuation one if
$\ell\mid A$. In the second case $B_1$ is an $\ell$-unit; the last
term has valuation one and the other two have valuation at least two.
Consequently an element of $B[1/\ell]$ with norm $\pm1$ cannot have
a nontrivial $\ell$-denominator in its two coordinates. It lies in
$B$, and its conjugate divided by its norm is an inverse in $B$.

Thus every $z\in O$ with norm $\pm\ell^e$ satisfies

$$
                         z\beta^{-e}\in B^\times.
$$

This is an explicit order statement, not an invocation of a general
$S$-unit algorithm. It also explains the odd-$k$ guard. For even $k$,
$\ell$ splits in the auxiliary field and the analogous localization
has an additional valuation direction; the two original supplied
elements do not by themselves span its full unit group.

## 3. Acquiring the exact positive unit generator

The positive units of $B$ form an infinite cyclic group, with a
generator $\varepsilon>1$. Here this can be proved without finding a
maximal order: positive units in any compact interval inside $(0,\infty)$ are finite,
because the conjugate has absolute value equal to the reciprocal and
the two integral coordinates are then bounded. The known unit
$\alpha>1$ makes the finite set of positive units in $(1,\alpha]$ nonempty. Choose its
least element greater than one, and reduce any positive unit by its
powers; minimality proves cyclicity.

There is a uniform gap. For a positive unit $u>1$, its norm is $\pm1$
and its trace is integral. Norm $+1$ gives $u+u^{-1}\ge3$; norm $-1$
gives $u-u^{-1}\ge1$. In either case $u^2>2$. In particular, if
$\alpha=\varepsilon^m$ and $H_0=\mathrm{bitlength}(C)$, then

$$
                         1\le m<2H_0,
$$

since $\alpha<C<2^{H_0}$.

For every integer $1\le r\le2H_0$, factor $Z^r-\alpha$ over the
supplied quadratic field. Use the polynomial-time number-field
factorization algorithm of
[A. K. Lenstra, Theorem 4.5](https://ir.cwi.nl/pub/2541/2541D.pdf),
with defining polynomial $T^2-ST-\ell$. Its input is the defining
polynomial and rational power-basis coordinates; it does not require
a maximal order or factorization of the defining discriminant.

For each linear factor, retain the root only if both of its
$\beta$-coordinates are integers and its first real value is positive.
These are exact rational-coordinate and quadratic sign tests. Verify
the power identity and norm explicitly. Every retained root is a unit
of the actual order $B$, and the successful exponents $r$ are exactly
the divisors of $m$. The largest successful exponent therefore returns
$\varepsilon$. The integral-coordinate filter is essential: an
algebraic integer in a larger order is not automatically an element
of $B$.

There are $O(\log C)$ tests of degree $O(\log C)$. Defining and
coefficient bit lengths are $O(\log C)=O(k\log\ell)$. Extracted
positive roots satisfy $1<u\le\alpha<C$ and $|u'|\le1$; inversion
of the two-embedding coordinate matrix bounds their integral
coordinates by quantities of bit length $O(\log C)$. Thus this
one-shot scan and all its outputs have polynomial bit cost, without
an uncontrolled chain of root extractions.

## 4. Complete bounded-height norm enumeration

Given an integer $H\ge1$, seek all $U,V\in\mathbb Z$ satisfying

$$
 |U|,|V|<2^H,\qquad
 V^2-CUV+U^2=\pm\ell^e,\qquad 0\le e\le2k.
$$

Identify $X=-\alpha$. The preceding kernel calculation gives the
exact representation

$$
                      UX+V=\pm\varepsilon^t\beta^e,
                      \qquad t\in\mathbb Z.
$$

The signs of the norm are retained: $\mathrm N(\beta)=-\ell$ and
$\mathrm N(\varepsilon)$ may be $-1$. The algorithm computes these
norms and filters the required sign, rather than assuming all powers
have positive norm.

Both embeddings of a target have absolute value below
$M=(C+2)2^H$. Since its norm is a nonzero integer, its first absolute
value is at least $1/M$. Also $1<\beta<C$, so for $0\le e\le2k$

$$
 \frac1{MC^{2k}}
     <\left|\frac{UX+V}{\beta^e}\right|<M.
$$

Put $J=\mathrm{bitlength}(MC^{2k})$. The gap
$\varepsilon^2>2$ proves $|t|<2J$. Enumerate
$0\le e\le2k$, $-2J\le t\le2J$, and both overall signs.
All powers are exact products in a quadratic algebra.

An enumerated element has integral $\beta$-coordinates $a+b\beta$.
It belongs to $O$ precisely when $\ell^j\mid b$. In that case its
original coordinates are

$$
                         U=-b/\ell^j,\qquad V=a+U.
$$

Test this divisibility, the requested height and norm conditions, and
deduplicate. The representation proves that no solution is missed.
The list has $O(k(H+k\log C))$ candidates before filtering. Their
coordinate bit lengths and all arithmetic work are polynomial in
$k$, $\log\ell$, and numerical $H$. This is the promised replacement
for enumeration of numerical length $Q$.

## 5. Applying the list to scaled neighbors

Set $h_{a,b}(X)=(X+a)(X+C+b)+1$ and consider the pair conditions

$$
                F\equiv QX\pmod h,\qquad
                F\equiv Q(X+a)\pmod{h_{a,b}}.
$$

For $a,b\ne0$, set $g=\gcd(a,b)>0$, $a=gA$, $b=gB_1$ and

$$
 U=A+B_1,\quad V=A(C+gB_1),\quad
 \delta=V^2-CUV+U^2.
$$

The literal resultant is $g^2\delta$. Taking norms of the pair
remainder equation gives $\delta\mid Q^2A^2$.
Since $\delta\equiv B_1^2\pmod A$ and $\gcd(A,B_1)=1$, one has
$\gcd(\delta,A)=1$, so $\delta\mid Q^2$.
The zero-resultant swapped copy of the base is incompatible and is
discarded; thus $\delta=\pm\ell^e$ for some $0\le e\le2k$.

No endpoint-height bound is needed to cover genuine pairs. If
$|U|>2\max(C,Q)=2C$, an overall sign and conjugation arrange
$U>0$, $0<V<U/2$ and $U-V>C$: the norm equation and
$|\delta|\le Q^2$ exclude the other ranges. Explicitly, the norm is
at least $U^2$ outside $0<V<CU$. Reflection $V\mapsto CU-V$
then makes $V\le CU/2$; if $V\ge U/2$, the norm is at most
$(5/4-C/2)U^2\le-U^2/4<-Q^2$, a contradiction. But $A\mid V$,
$B_1=U-A$, and $V=A(C+gB_1)$ then give $|g|<1$, exactly as in the
[neighbor tail argument](quadratic-unit-neighbor-search.md).
The sign normalization may replace $g$ by $-g$, which remains a
nonzero integer and yields the same contradiction. Therefore

$$
                 |U|\le2C,\qquad |V|\le C|U|+Q\le2C^2+Q.
$$

The second bound follows directly from the norm equation, including
negative $U$ or $V$. Choose, for example,
$H=\mathrm{bitlength}(2C^2+Q+1)$. Section 4 now acquires every
possible direction with polynomial work in $k$ and $\log\ell$.

The same equations bound the actual positive gcd by $g\le C+Q$.
For $U\ge0$, the norm bound gives $-Q\le V\le CU+Q$.
If $A,B_1>0$, this bounds the absolute numerator of
$g=(V-CA)/(AB_1)$ by $C\max(A,B_1)+Q$. If $A<0<B_1$, it bounds
that numerator by $CB_1+Q$; if $B_1<0<A$, by $CA+Q$.
Division by $|AB_1|$, with both factors nonzero integers, gives
$|g|\le C+Q$ in each case.
If $U=0$, the norm bounds $|V|\le Q$, and the same conclusion
follows directly. Negating the normalized unit covers $U<0$.

## 6. Prescribed image recovery and exact interpolation tests

Suppose $C<N$, the base is evaluated at a public $m$, and a target
$S_0$ distinct modulo $N$ from $R=h(m)$ is supplied. Let
$\Delta=S_0-R\ne0\pmod N$. For each acquired direction, the actual
image equation is

$$
                         \Delta=g(Um+V)\pmod N.
$$

Test $d=\gcd(Um+V,N)$. A proper $d$ is a factor exit. If $d=N$,
this direction has no solution because $\Delta\ne0$. Otherwise
invert the direction and compute $g\pmod N$. The range

$$
                        1\le g\le C+Q=2Q+2<2N
$$

contains at most two lifts of that residue. This is explicitly a
factor-or-complete-list algorithm: a factor exit may stop the list
construction. It does not solve an unpriced nonunit congruence fiber.
For each surviving lift solve

$$
                    gA^2-(C+gU)A+V=0
$$

by an integer discriminant square test and exact division by $2g$.
There are at most two integer roots. Put $B_1=U-A$ and reconstruct
$a=gA,b=gB_1$. Test nonzero coordinates, primitive gcd, the literal
target equation, and any externally imposed endpoint congruences or
height windows.

Finally test the two necessary and sufficient scaled-interpolant
divisibilities

$$
 \delta\mid QAU,\qquad
 \delta\mid QA\bigl(U(C+gU)-V\bigr).
$$

Indeed the unique rational degree-less-than-four interpolant is

$$
 F_0=QX+h\frac{QA\bigl(UX+U(C+gU)-V\bigr)}\delta.
$$

Its quotient is integral exactly under the two displayed tests;
division by the monic product of the quadratics proves the converse
for an arbitrary integer interpolant. Norm divisibility alone does
not replace these tests when $e>k$.

All queries per direction have polynomial bit cost, so the entire
target search is polynomial in $k$, $\log\ell$, and $\log N$.
For the intended factoring application, test $\gcd(\ell,N)$ and
$\gcd(m(m+C),N)$ first. A proper gcd is a factor exit; the remaining
application assumes both are one. A full gcd does not authorize the
unit-case formulas. The common-coordinate rays $a=0$ or $b=0$ are handled separately by
their actual linear image congruences, as in the existing neighbor
search; under unit endpoint gates they are single arithmetic
progressions, with exact interval counts and unranking.

If the additional endpoint conditions force $\ell\mid g$ and
$C\equiv2\pmod\ell$, there is a useful optional simplification.
For $e\ge1$, reduction of $\delta$ modulo $\ell$ gives
$\delta\equiv(A-B_1)^2$. Primitivity implies
$A\equiv B_1\not\equiv0\pmod\ell$; since $\ell$ is odd,
$A(A+B_1)$ is an $\ell$-unit. The first interpolation divisibility
then forces $e\le k$. Conversely $e\le k$ makes
$\delta\mid Q$, so both interpolation tests hold automatically.
These congruences are imposed hypotheses here, not consequences
asserted for an unconstructed higher-power global polynomial.

## 7. Scope of the gain

The algorithm acquires a complete bounded norm list and a complete
local target-neighbor list with polynomial dependence on the exponent
$k$, instead of on $Q=\ell^k$. It uses no integer factorization,
maximal-order computation, supplied fundamental unit, or free modular
square-root operation. The only polynomial factorization is the
explicit characteristic-zero root scan in Section 3.

It does not construct a monic odd-degree polynomial with all scaled
remainders, establish its signature or irreducibility, acquire fresh
private roots for returned images, or prove that a random target has
a compatible neighbor. The obstruction in Section 1 means that the
original constant-$-\ell$ Eisenstein family cannot simply reuse this
higher scale. No new complete factoring bound is inferred.

The [checked finite core](odd-power-quadratic-norm-formalization.md)
proves the initialized generator identities and the actual integer
denominator step $p^{2r}\mid N_{p,t}(a,b)\Rightarrow p^r\mid a,b$.
The order interpretation, unit-generator acquisition, height and
enumeration bounds, target search, global model and all bit costs
remain ordinary proofs with the scope stated above.
