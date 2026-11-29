# Classifying compatible quadratics and acquiring targeted neighbors

For a supplied quadratic

$$
                         h(X)=X^2+cX+1,
                         \qquad |c|\ge3,
$$

all integrally compatible quadratic neighbors admit an explicit,
height-independent classification. Apart from the two common-coordinate
families, the list consists of four divisor families of $|c|$, six fixed
exceptions, and four further exceptions when $|c|=3$.

This gives a stronger targeted acquisition: if $|c|<N$ and the two base
linear factors are units at a public evaluation point, all neighbors
with a prescribed modular image can be acquired from a constant number
of integer candidates, plus explicitly described arithmetic
progressions. No integer factorization, divisor enumeration, unit
saturation, or real approximation is needed. A public construction from
the raw uniform-square source also acquires a suitable base with a complete
private square-root fiber.

Neither operation yet acquires a growing jointly compatible family with
independently rooted prescribed images, a monic global interpolant of
the required degree, or a new complete factoring bound. The
[finite companion](quadratic-unit-neighbors-formalization.md) checks
the literal remainder, resultant/norm, inverse, gcd normalization,
division-free pair interpolant and recovery identities. The order-unit
classification, complete neighbor list, modular acquisition, source law
and all costs below remain ordinary proofs.

## 1. The exact pair problem

Translate an original base
$(T+v_0)(T+w_0)+1$ by $X=T+v_0$, and put $c=w_0-v_0$.
A proposed neighbor is

$$
 h_{a,b}(X)=(X+a)(X+c+b)+1.
$$

The desired simultaneous integer remainders are

$$
                  F\equiv X\pmod h,
                  \qquad F\equiv X+a\pmod{h_{a,b}}.
$$

The polynomial $F$ is unrestricted in degree in this pair problem.
Global degree and monicity are separate conditions.
Write

$$
 u=a+b,\qquad v=a(c+b),\qquad p=c+u.
$$

Then $h_{a,b}-h=uX+v$, and the resultant is

$$
 R=u^2-cuv+v^2
   =(a+b)^2+ab(c+b)(a-c).
$$

If an integer $F$ exists, write $F-X=hQ$. Reduction modulo
$h_{a,b}$ gives $hQ=a$. Taking the determinant norm in the free
quadratic integer algebra shows that $R\mid a^2$.

For $R\ne0$, the unique rational interpolant of degree less than four is

$$
 F_0=X+h\frac{a\bigl(uX+up-v\bigr)}R.
$$

Indeed, modulo $h_{a,b}=X^2+pX+1+v$, the product
$h(uX+up-v)$ equals $R$. Monic polynomial division shows that an
integer interpolant of any degree exists exactly when this $F_0$ has
integer coefficients: division of any integer solution by the monic
product $hh_{a,b}$ leaves the same degree-less-than-four remainder.

For this special pair family, the norm divisibility is also sufficient.
For $(a,b)\ne(0,0)$, set

$$
 g=\gcd(a,b)>0,\qquad a=gA,\quad b=gB,
 \qquad \gcd(A,B)=1.
$$

Here and below the gcd uses absolute values. Put

$$
 U=A+B,\qquad V=A(c+gB),\qquad
 R_0=U^2-cUV+V^2,
 \qquad R=g^2R_0.
$$

For $A\ne0$, reduction modulo $A$ gives $R_0\equiv B^2$, so
$\gcd(R_0,A)=1$. Therefore $R\mid a^2$ forces $R_0=\pm1$.
For $A=0$, coprimality gives $B=\pm1$ and directly $R_0=1$.
Conversely, $R_0=\pm1$ makes both coefficients in the displayed
$F_0$ integral. Thus the exact nonzero-resultant criterion is

$$
 \boxed{\quad
       \text{integer pair compatibility}
       \quad\Longleftrightarrow\quad
       R=\pm\gcd(a,b)^2.
       \quad}
$$

Equivalently, the primitive difference

$$
                       L=UX+V\in\mathbb Z[X]/(h)
$$

is a unit, with norm $R_0=\pm1$. Its inverse is its conjugate divided
by that sign, so no factorization is needed. In this case
$(h,h_{a,b})=(h,g)$ as ideals in $\mathbb Z[X]$.

Because $|c|\ge3$, $h$ is irreducible over $\mathbb Q$.
If $R=0$, a common root forces $h_{a,b}=h$. Equating coefficients
gives either $(a,b)=(0,0)$ or $(a,b)=(c,-c)$.
The second choice asks for different remainders modulo the same
polynomial and is incompatible. The first is the identical ordered
pair and is retained only once.

## 2. The relevant quadratic order has explicit units

Let $C=|c|\ge3$, let

$$
 \alpha=\frac{C+\sqrt{C^2-4}}2>1,
 \qquad \alpha^{-1}=C-\alpha,
 \qquad \mathcal O=\mathbb Z[\alpha].
$$

The order $\mathbb Z[X]/(X^2+cX+1)$ identifies with $\mathcal O$
by taking $\alpha=-\mathrm{sgn}(c)X$. Only units of this
literal order are required, since $U,V$ are integers. The maximal
order may have additional units that are irrelevant to the pair test.

Here is a complete elementary description. Multiply any order unit by
$-1$ if necessary to make its first real value positive. Multiplication
by an integer power of the order unit $\alpha$ reduces it to
$1\le\varepsilon<\alpha$. Write $\varepsilon=x+y\alpha$ with
$x,y\in\mathbb Z$ and let $\varepsilon'$ be its conjugate.

If its norm is $+1$, then $\varepsilon'=1/\varepsilon$ and

$$
 0\le y=\frac{\varepsilon-\varepsilon^{-1}}{\sqrt{C^2-4}}<1.
$$

Thus $y=0$ and $\varepsilon=1$.
If its norm is $-1$, then $\varepsilon'=-1/\varepsilon$, so

$$
 0<y=\frac{\varepsilon+\varepsilon^{-1}}{\sqrt{C^2-4}}
       <\frac C{\sqrt{C^2-4}}<2.
$$

Consequently $y=1$ and

$$
            -1=\mathrm N(x+\alpha)=x^2+Cx+1,
            \qquad x(x+C)=-2.
$$

The integer factor pairs force $C=3$ and $x=-1$ or $-2$.
The latter gives a value below one and is excluded. For $C=3$,
$\varepsilon=\alpha-1$ and $(\alpha-1)^2=\alpha$.
It follows that

$$
 \mathcal O^\times=
 \begin{cases}
     \{\pm\alpha^k:k\in\mathbb Z\},&C\ge4,\\
     \{\pm(\alpha-1)^k:k\in\mathbb Z\},&C=3.
 \end{cases}
$$

This acquires a generator of exactly the order-unit group needed here.
There is no regulator computation, field-factorization call, or integer
factorization. Write this positive generator as $\epsilon$.
In both cases $\epsilon^2>2$.
Its inverse is also explicit: $C-\alpha$ for $C\ge4$, and
$\alpha-2$ for $C=3$.

## 3. Only the first few unit powers can be neighbors

It suffices first to take $c=C\ge3$; negating $X,a,b,c$ transports the
answer for negative $c$. Consider a neighbor with $a,b\ne0$ and the
normalized coordinates $A,B,g,U,V$ of Section 1.

There are two useful exact symmetries. Reflecting $X\mapsto-X-c$ and
swapping both displayed endpoint labels sends

$$
 (a,b)\longmapsto(-b,-a),\qquad
 (U,V)\longmapsto(-U,V-cU).
$$

This conjugates the order unit. For an exclusion argument we may also
negate the unit: replacing $(A,B,g,V)$ by $(-A,-B,-g,-V)$ preserves
$V=A(c+gB)$. The resulting $g$ may be negative, but it is still a
nonzero integer. Thus exclusion for all signed nonzero $g$ is sufficient.

Here is the exact tail test. Suppose a unit direction has

$$
                    0<V<U/2,\qquad U-V>c.
$$

Because $V=A(c+gB)$, the nonzero integer $A$ divides $V$, so
$|A|\le V$ and $B=U-A>0$. If $A>0$ and $g>0$, then

$$
 0<g=\frac{V-cA}{AB}\le\frac V{U-V}<1.
$$

If $A>0$ and $g<0$, then
$|g|<c/B\le c/(U-V)<1$.
If $A<0$, put $k=|A|\ge1$; then

$$
 |g|=\frac{V+ck}{k(U+k)}
       \le\frac{V+c}{U+1}<1.
$$

Every case contradicts nonzero integrality. Such a direction cannot
come from a neighbor with both coordinates nonzero.

For norm-one powers, define the integer recurrence

$$
 P_0=0,\quad P_1=1,\quad
                    P_{j+1}=cP_j-P_{j-1}.
$$

Up to the preceding sign and conjugation choices, the positive power
$\alpha^j$ has direction $(U,V)=(P_j,P_{j-1})$.
For $j=3$ this is $(c^2-1,c)$, which satisfies the tail test for every
$c\ge3$. The recurrence preserves $U>2V$ and makes $U-V$ increase.
Thus all powers with $|j|\ge3$ are excluded. For $c\ge4$ there are
no norm-minus-one units, so only powers $j=0,\pm1,\pm2$ remain.

For $c=3$, use the generator $\phi=\alpha-1$ from Section 2. Its first
positive power directions, up to a unit sign, are

$$
\begin{array}{c|rrrrrrr}
 j&1&2&3&4&5&6&7\\\hline
 U&1&1&2&3&5&8&13\\
 V&1&0&1&1&2&3&5.
\end{array}
$$

These are literal recurrences in the quadratic order, not numerical
observations. Multiplication by $\alpha=\phi^2$ sends
$(U,V)$ to $(3U-V,U)$. Starting at $j=6$ and $j=7$, the tail test
therefore excludes every $|j|\ge6$. Negative powers are covered by
conjugation and signs.

## 4. Complete classification

For $c=C\ge4$, all compatible pairs with $a,b\ne0$ are the following.
For each positive divisor $d\mid C$, include

$$
             (C+d,-C),\quad(C-d,-C),\quad
             (C,-C+d),\quad(C,-C-d),
$$

omitting any pair with a zero coordinate. In addition include

$$
                    (C-1,-C+1),\qquad(C+1,-C-1),
$$

and

$$
                  (1,-C-1),\quad(-1,-C+1),\quad
                  (C+1,-1),\quad(C-1,1).
$$

There are at most $4\tau(C)+6$ entries before removing zero coordinates
or duplicates. The final four pairs have square quadratics as their
neighbors; they are retained because the pair problem itself does not
require each quadratic to be irreducible.

For $C=3$, the same list applies, with the four additional pairs

$$
                         (2,-4),\quad(4,-2),\quad
                         (-2,-2),\quad(2,2).
$$

For $c=-C$, negate both coordinates in the positive-$C$ list.
This is a complete classification, independent of an endpoint-height
cap.

For clarity, the finite small-power calculation proving the list is as
follows. If $(U,V)=(0,\pm1)$, then $A=-B=\pm1$ and the positive
$g$ equation gives the two constant-difference pairs. For units
$\pm X$, $V=0$ forces $gB=-C$; hence $g\mid C$ and
$(a,b)=(C\pm g,-C)$. Conjugation gives the other two divisor families.
For units $\pm X^2$, one has $(U,V)=\pm(C,1)$. Since $A\mid V$,
$A=\pm1$, giving $(1,-C-1)$ and $(-1,-C+1)$; conjugation gives
the other two square-quadratic entries.

When $C=3$, the odd generator powers remain to be checked.
Directions $\pm(1,1)$ yield only $(2,-4)$, and conjugation yields
$(4,-2)$. Directions $\pm(2,1)$ yield only $(-2,-2)$, with conjugate
$(2,2)$. For $\pm(5,2)$, $A$ is one of $\pm1,\pm2$; substituting
in

$$
                         g=\frac{V-3A}{A(U-A)}
$$

gives only the signed values
$1/4,2/3,5/6,4/7$, none of which is an integer.
Every listed pair satisfies the exact resultant test directly, so the
calculation proves sufficiency as well as exhaustiveness.

The common-coordinate families have separate exact descriptions:
$a=0$ permits every integer $b$, with common remainder $F=X$;
$b=0$ permits every integer $a$, with the usual common-$w$
interpolation formula. Include the identical pair $(0,0)$ once.
The swapped identical polynomial $(C,-C)$, or its negative-$c$
transport, is incompatible and does not occur in the list.

The cases $c=0,\pm1,\pm2$ are outside the stated real-order input;
they are not silently processed by this proof.

## 5. Paid acquisition, including a prescribed modular image

The classification already acquires the entire neighbor set from the
divisors of $C$ and the two common-coordinate rays. It does not make
integer factorization free. One way to list every divisor is the
explicit scan $1\le d\le C$, using exact division; this costs
polynomial work in numerical $C$. A supplied complete prime
factorization instead permits output-sensitive divisor generation.
Returning the two rays symbolically avoids an exponential output list
when endpoints are specified by a bit cap.

There is a substantially cheaper **targeted** algorithm requiring no
divisor acquisition. Suppose first that $c=C\ge3$,

$$
 C<N,\qquad \gcd(m(m+C),N)=1,\qquad
                         R=h(m)\pmod N,
$$

and a public target image $S\pmod N$ is supplied.
The images of the four divisor families are respectively

$$
                 R+md,\quad R-md,\quad
                 R+(m+C)d,\quad R-(m+C)d.
$$

Thus each family determines at most one candidate integer
$1\le d\le C<N$: compute the corresponding residue
$\pm(S-R)m^{-1}$ or $\pm(S-R)(m+C)^{-1}$, take its canonical
representative, and check $1\le d\le C$ and $d\mid C$.
This uses four modular inversions/multiplications and four divisibility
tests, up to shared inverses. Evaluate the six fixed exceptions and,
for $C=3$, the four extra exceptions directly.

Every returned non-common-coordinate neighbor has image $S$, and the
classification proves that none is missed. Endpoint bit caps can be
tested on these actual candidates. For $c<0$, first replace the public
evaluation point by $-m$, use the positive-$C$ algorithm, and negate
the returned $(a,b)$; this preserves the polynomial values.

The two common-coordinate rays are also acquired exactly. Their image
conditions are the linear congruences

$$
                 mb\equiv S-R\pmod N\quad(a=0),
 \qquad (m+C)a\equiv S-R\pmod N\quad(b=0).
$$

Under the same unit gates these are single residue classes. Intersect
with a supplied integer interval or endpoint bit cap and return an
arithmetic progression, with its count and usual quotient/remainder
unranking. There is no need to list a long progression to describe or
sample it uniformly.

If each endpoint is restricted to an integer interval containing at
most $N$ integers, each common-coordinate progression contributes at
most one point. The total candidate count is then at most twelve for
$C\ge4$: four divisor candidates, six fixed exceptions, and two
common-coordinate candidates. For $C=3$ the four extra exceptions give
the bound sixteen. These are safe upper bounds before deduplication.

All integer heights in this targeted operation are polynomial in
$\log N$, $\log C$, and the endpoint bit budget. The number of finite
candidates is bounded by an absolute constant. The algorithm therefore
has polynomial bit cost even when $C$ is exponentially large in its
bit length, provided $C<N$. It solves a literal target-image search;
it does not assert that any candidate exists for a random target or
that a target's private root has been acquired.

A proper gcd discovered at an inversion gate is a factor exit.
A full gcd does not justify silently applying the unit-case formula;
one must change the base or solve the resulting linear congruence with
its true fiber size. The base construction below supplies all these unit gates directly
with constant expected repetitions after small-prime preprocessing.

## 6. Acquiring a canonical base from the actual square source

Let $N=pq$ with distinct primes $p,q\ge5$; the fixed primes two and
three can be tested first by division. Draw a uniform unit $z$ and
expose only $R=z^2\pmod N$. Compute $\gcd(R-1,N)$.
A proper gcd is a verified factor. If it equals $N$, then $z$ itself
is a square root of one: perform the usual gcd readout and start a
fresh trial if it returns no proper factor. For an upper bound on the
acquisition work, it suffices to ignore those exits and reject all
cases in which $R-1$ is not a unit.

Given $R-1$ a unit, draw an independent uniform unit $v\pmod N$ and
set

$$
                       w=(R-1)v^{-1}\pmod N,
$$

using canonical representatives $1\le v,w\le N-1$. Both endpoints
are units. Reject this endpoint pair if $|w-v|\le2$; otherwise put

$$
 h_0(T)=(T+v)(T+w)+1,\qquad
 c=w-v,\qquad X=T+v.
$$

Then $h_0(0)=R$, and in the translated coordinate this is the base
$X^2+cX+1$ evaluated at $m=v$. It satisfies

$$
           3\le|c|<N,\qquad
           \gcd(m(m+c),N)=\gcd(vw,N)=1.
$$

These are precisely the gates for Section 5. All endpoints and
coefficients have $O(\log N)$ bits. When $c<0$, the normalization
$X\mapsto-X$ uses the evaluation point $-m$ and preserves all image
values. At the level of a later monic odd-degree interpolant, the
corresponding substitution $F(T)\mapsto-F(-T)$ also preserves monicity
and changes the linear remainder $T+v_i$ to $T-v_i$.

The rejection costs are fully bounded. At each prime $\ell\mid N$,
a uniform square $R$ equals one with probability $2/(\ell-1)$.
Therefore

$$
 \Pr[R-1\text{ is a unit}]
       =\left(1-\frac2{p-1}\right)
        \left(1-\frac2{q-1}\right)\ge\frac14.
$$

For a fixed such $R$, every forbidden integer difference
$j=w-v\in\{-2,-1,0,1,2\}$ implies

$$
                       v^2+jv-(R-1)=0\pmod N.
$$

Each of these five monic quadratics has at most four roots modulo the
squarefree semiprime. Thus at most twenty of the $\varphi(N)$ unit
choices of $v$ can be rejected. Since distinct $p,q\ge5$ give
$\varphi(N)\ge24$, the endpoint acceptance probability is at least
$1/6$. A raw trial drawing both $R$ and $v$ consequently acquires a
valid base with probability at least $1/24$. Alternatively, retain a
fixed eligible $R$ and retry only $v$; its expected number of endpoint
attempts is at most six.

Uniform units are acquired by uniform residue draws and gcd tests,
with constant expected repetitions since
$\varphi(N)/N\ge24/35$. Proper gcds are factor exits, and full gcds
cause a retry. Exact bounded integers can be sampled by binary
rejection. Hence the complete base construction has polynomial
expected bit cost, including unsuccessful trials.

All selection tests use only $R$ and public randomness independent of
the retained private root. Conditional on the complete public output,
$z$ is still uniform among all four roots of its square $R$.
The success-conditioned distribution of $R$ is not claimed to remain
uniform. This construction starts with the actual uniform-square source
and pays its acceptance, rather than assuming a uniform output law
after rejection.

The base construction and Section 5 therefore acquire all local
target-image candidates with polynomial expected bit work. Additional
private roots supplied for new targets must retain their own actual
fiber law. The construction does not obtain roots of the returned
neighbor images for free.

## 7. What the local acquisition leaves to construct

The target-image neighbor search is now fully acquired from a supplied
base with the stated gates, even for large $C<N$. It either supplies
all finite exceptional/divisor candidates and the two exact
common-coordinate progressions, or certifies that these sets are empty.
No high power of a quadratic unit or hidden factorization remains in
this local operation.

The global target is a jointly compatible family, a monic
degree-$2s-1$ polynomial with all required remainders, a common public
root modulo $N$, irreducibility, and signature $(1,s-1)$. Pair
compatibility alone is not a proof of simultaneous integer CRT
feasibility, and a returned local neighbor need not extend a chosen
partial family.
Even a constant number of candidates per seed can produce exponentially
many joint choices as the family grows; the local bounds do not pay
that global search.
Common-coordinate choices and manufactured root products must retain
their actual seed-incidence accounting; the
[common-$w$ construction](integral-quadratic-unit-crt.md) still has its
product-of-images constraint. No global success probability or
complete factoring-cost improvement is inferred from the local
acquisition.

The subsequent [two-star selector](two-star-global-selection.md) now
acquires this complete joint predicate in polynomial work for distinct
images and one shared endpoint interval of at most $N$ integers.
Its separate source analysis proves sparse admission for the ordinary
independent-base sampler. The local classification and the joint
selector remain available for a differently coupled source.
