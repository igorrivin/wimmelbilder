# One common field with factored determinant targets

There is an actual polynomial-work joint completion of many primitive
points into one irreducible field form. Its target values are products
of pairwise determinants and small known squares. The construction
itself needs no integer factorization. If complete target factor records
are wanted, factoring the determinants separately avoids a call on a new
integer whose bit length is the sum of all the determinant lengths.

At the endpoint of the [one-point transfer](planted-point-exponent-transfer.md),
this acquires up to $d-1$ fully factored values in one field with complete
mean work

$$
 \mathrm{poly}(n,m,d)
 \left(1+\overline T_A\bigl(C\sqrt{n\,\mathrm{bitlength}(n)}\bigr)\right).
$$

Here $A$ is any supplied correct complete integer factorer, and $C$ is a
fixed constant. Thus the optional factored-record component exponent
$\alpha/2$ survives even for $m$ comparable to $d$. Section 7 instead
uses full-size prime coordinates and omits all these factorer calls.
The field law is a new public construction, not
the original coefficient-window law conditioned on several events.
The values need not be $B$-smooth. Nor do factored values alone give
global units, global square roots or a useful seed relation. Those
boundaries are explicit below.

## 1. Supplied arithmetic data

Let $N$ be odd and composite, with bit length $n$. Supply an odd degree
$d\ge3$, an integer $1\le m\le d-1$, and primitive integer points

$$
 P_i=(a_i,b_i),\qquad |a_i|,|b_i|\le V\quad(1\le i\le m).
$$

Require that the points be pairwise nonproportional. The endpoint
application has $0<a_i<b_i$; the full-size prime application has $b_i=1$.

Supply $G(X,Y)=QX-rY$, with $\gcd(r,Q)=1$, $|r|,Q\le M$ and $Q>0$.
Require $Q$, each $b_i$, and each $G_i=G(P_i)$ to be units modulo $N$.
Extended Euclid acquires all their inverse certificates. A proper gcd
is a factor exit. A whole-modulus gcd is an unsupported input to this
completion, not a claimed successful point source. Section 6 acquires
the inputs with a source-or-factor guarantee, where the size bounds
exclude that whole-modulus case.

For the stated bit bound, assume $2\le V\le M\le N^{C_0}$ for a fixed
$C_0$, and $N<(M+1)^d$. These hold in the endpoint application. All
polynomial work below includes the expanded input and output sizes.

Put

$$
 L_i(X,Y)=b_iX-a_iY,\qquad
 \Delta_{ij}=a_i b_j-a_j b_i,
$$

$$
 L=\prod_{i=1}^mL_i,\qquad
 D_i=\prod_{j\ne i}\Delta_{ij}.
$$

The projective distinctness implies $\Delta_{ij}\ne0$ for $i\ne j$.
For $m=1$, the empty product $D_1$ is one. The determinant bounds are
$|\Delta_{ij}|\le2V^2$ and $|D_i|\le(2V^2)^{m-1}$.

Use extended Euclid to obtain an integral linear form $U_i$ with
$U_i(P_i)=1$ and coefficients of absolute value at most $2V$. The
literal degree-$d$ interpolation forms

$$
 B_i=U_i^{\,d-m+1}\prod_{j\ne i}L_j
$$

satisfy $B_i(P_j)=0$ for $j\ne i$ and $B_i(P_i)=D_i$.
Their coefficients have polynomial bit length in $d$ and $\log V$.

## 2. Acquire a small prime and factored targets

Form the nonzero positive integer

$$
 T=2N\left(\prod_i |b_i|\right)
                  \left(\prod_{i<j}|\Delta_{ij}|\right),
 \qquad J=144d^2+m+\mathrm{bitlength}(T)+8.
$$

At most $\mathrm{bitlength}(T)$ primes divide $T$, and at most $144d^2$
primes are at most $144d^2$. The elementary bound $\pi(2J^2)\ge J$ for
$J\ge8$, proved by the central-binomial estimate in the
[prescribed-character source](prescribed-character-source.md), therefore
supplies a prime

$$
                  144d^2<\ell\le2J^2,\qquad \ell\nmid T.
$$

A sieve through $2J^2$, followed by exact remainder tests, acquires
one in polynomial work. No factorization of $T$ is used. Since
$\log T=O(n+m^2\log(2V))$, both this sieve and all written integers
have polynomial size. A proper factor detected along the way may be
returned instead.

The point reductions are distinct, and all $b_i$ are nonzero modulo
$\ell$. Put $t_i=a_i/b_i$ in $\mathbb F_\ell$. One trial draws
independent $s_i\in\mathbb F_\ell^\times$, then samples a uniform monic
degree-$d$ polynomial $h$ satisfying

$$
                    h(t_i)=|D_i|b_i^{-d}s_i^2.
$$

Lagrange interpolation of these values minus $t_i^d$, followed by a
uniform multiple of $\prod_i(Z-t_i)$ of degree below $d-m$, acquires
this polynomial with $d-m$ free field coefficients. Test its
irreducibility and repeat on failure. The exact Frobenius-power and
polynomial-gcd criterion has polynomial cost; factoring the numerical
degree $d$ by trial division is polynomial in $d$.

This loop has mean at most $2d$ trials. Here is the count, including
the simultaneous square conditions. Write $q=\ell^d$, and use its
quadratic character $\chi$. For $\theta\in\mathbb F_q$, impose

$$
             \chi\bigl((a_i-b_i\theta)/|D_i|\bigr)=1
                        \quad(1\le i\le m).
$$

Every nonempty product of the displayed linear polynomials is
squarefree. Expanding the sign indicators and applying the
[finite-field Weil bound](https://fanchung.ucsd.edu/wp/sum.pdf),
Introduction item 2, gives at least

$$
                 q/2^m-(m/2)\sqrt q-m
$$

points satisfying all conditions; the final $m$ removes zero arguments.
Because $d$ is odd, all proper subfields together contain at most
$d q^{1/3}$ elements. The bound $\ell\ge144d^2$ makes

$$
 (m/2)\sqrt q+m+dq^{1/3}\le q/2^{m+1}.
$$

For example the left side is at most $(5d/2)\sqrt q$, while
$\sqrt q\ge(12d)^d\ge5d\,2^m$. Thus there are at least
$q/2^{m+1}$ full-degree admissible elements. For a full-degree
$\theta$ with minimal polynomial $h$, the norm identity and oddness
of $d$ give

$$
 \chi\bigl((a_i-b_i\theta)/|D_i|\bigr)
       =\chi_\ell\bigl(b_i^d h(t_i)/|D_i|\bigr).
$$

Dividing by $d$ counts the admissible irreducible polynomials.
The entire sampled monic family has exactly
$\ell^{d-m}((\ell-1)/2)^m\le q/2^m$ members, and each has
exactly $2^m$ preimages among the $s_i$ choices. The sampled
polynomial is therefore uniform on this family, and its irreducible
fraction is at least $1/(2d)$. The character expansion is only a
proof; the algorithm never enumerates $2^m$ subsets.

Retain an accepted $h_d$ and lift each $s_i$ to $\{1,\ldots,\ell-1\}$.
Homogenize $h_d$ and set the actual integer targets

$$
                         c_i=s_i^2,\qquad v_i=|D_i|s_i^2.
$$

For optional complete factor records, call $A$ on each
$|\Delta_{ij}|>1$ separately and on each lifted $s_i>1$.
Canonicalize and verify the returned prime lists. Multiplying these
lists, doubling the $s_i$ multiplicities and retaining repeated factors, gives the
complete factorization of every $v_i$. There is no call on the large
product $D_i$, nor on a new residue modulo that product.

Each determinant operand has at most $2\log_2 V+2$ bits. Also

$$
 \log\ell=O(\log n+\log d+\log\log(2V))
          =O(\log(2V)+\log(2M)+\log(2d)).
$$

The last comparison uses $m\le d$ and $N<(M+1)^d$. This is the
advertised smaller-input bound for every factorer call.

## 3. One integral form with all target values

Start with the explicit integral form

$$
                  F_* =\sum_i \frac{v_i}{D_i} B_i.
$$

Here $v_i/D_i$ is the signed integer $\pm c_i$.
Thus $F_*(P_i)=v_i$ exactly. Modulo $\ell$, the form $h_d-F_*$
vanishes at all the distinct point reductions. Consequently $L$ divides
it over $\mathbb F_\ell[X,Y]$. This division is acquired, for example,
by dehomogenizing at $Y=1$, performing polynomial division by $L(Z,1)$,
and homogenizing the quotient to degree $d-m$. Its leading coefficient
is invertible because every $b_i$ is an $\ell$-unit.

Lift the quotient coefficients to integers in $[0,\ell-1]$, obtaining
$S_0$, and put

$$
                  F_1=F_*+LS_0.
$$

Then $F_1(P_i)=v_i$ and $F_1\equiv h_d\pmod\ell$.
No evaluation-lattice compatibility is assumed: the displayed
interpolation forms and correction derive it.

Let $x_0=rQ^{-1}\pmod N$. The identity

$$
 L(x_0,1)=(-1)^mQ^{-m}\prod_iG_i\pmod N
$$

gives an acquired unit. Compute the least nonnegative residue $c_0$
satisfying

$$
                  \ell L(x_0,1)c_0=-F_1(x_0,1)\pmod N,
$$

and set

$$
                  F_2=F_1+\ell c_0 L Y^{d-m}.
$$

This preserves every target value and the irreducible reduction, and
derives $F_2(x_0,1)=0\pmod N$. Equivalently $F_2(r,Q)=0\pmod N$.

## 4. Acquired leading, derivative and content guards

Write $t=d-m-1\ge0$. The two integral correction forms

$$
                  E_X=\ell LGX^t,\qquad E_Y=\ell LGY^t
$$

vanish at every $P_i$, vanish at $(x_0,1)$ modulo $N$, and vanish
coefficientwise modulo $\ell$. The leading coefficient of $E_X$ is

$$
                       a_* =\ell Q\prod_i b_i,
$$

an $N$-unit. The $X$-derivative of $E_Y$ at $(x_0,1)$ is

$$
                       e_* =\ell QL(x_0,1),
$$

also an acquired $N$-unit.

If $t>0$, first test the leading coefficient of $F_2$ against $N$.
A proper gcd returns a factor. If the gcd is $N$, add $E_X$; the
new leading coefficient is then a unit. Next test the derivative at
$x_0$. A proper gcd again returns a factor. If its gcd is $N$, add
$E_Y$; this makes the derivative a unit and leaves the leading
coefficient unchanged, since $t>0$.

If $t=0$, the two forms coincide. Test $F_2+j\ell LG$ for
$j=0,1,2$. Return any proper leading or derivative gcd. Otherwise
each test is either a unit or a whole-modulus zero. Each of the two
affine sequences has a unit step and can have at most one such zero
among these three indices: their nonzero differences are 1 or 2,
both units modulo odd $N$. At least one candidate therefore has
both guards. This is a finite acquired choice, not a positive
probability assumption.

Call the resulting form $F$, and let its leading coefficient be $A_F$.
It still has all the values $v_i$, the specified root modulo $N$, and
irreducible reduction $h_d$ modulo $\ell$. Its degree is exactly $d$.
Its primitive part $f=F/c$, where $c$ is the positive coefficient gcd,
is irreducible over $\mathbb Q$. The derivative guard forces $c$ to be
an $N$-unit: any prime dividing both would divide every coefficient
and hence the derivative value. Thus primitive normalization preserves
the root and both unit guards.

No factorization of $A_F$, $c$ or the field discriminant is needed.
Since $c\mid v_i$, the known factorization of $v_i$ gives the exact
prime list of $v_i/c$ by division through its already known primes.
The field $K=\mathbb Q(\alpha)$ with $f(\alpha)=0$ therefore has the
legal polynomial specialization $\alpha\mapsto x_0$ after inverting
its leading coefficient. The displayed derivative inverse is also
available. Each linear atom $a_i-b_i\alpha$ has the unit image
$G_i/Q$, so ratios of these atoms have legal displayed denominators.
This does not assert that arbitrary later algebraic denominators are
automatically legal.

## 5. Exact norm support and complete cost

The common determinant support has the exact integer identity

$$
       \prod_i v_i
          =\left(\prod_{i<j}\Delta_{ij}\right)^2\prod_i c_i.
$$

For the actual nonmonic field form one must retain its leading
coefficient. The corresponding norm identity is

$$
 \mathrm N_{K/\mathbb Q}\left(\prod_i(a_i-b_i\alpha)\right)
       =\frac{\left(\prod_{i<j}\Delta_{ij}\right)^2\prod_i c_i}
                    {A_F^m}.
$$

For a fixed anchor $P_1$, the legal ratios satisfy

$$
 \mathrm N_{K/\mathbb Q}\left(
       \prod_{i=2}^m\frac{a_i-b_i\alpha}{a_1-b_1\alpha}\right)
       =\frac{\left(\prod_{i<j}\Delta_{ij}\right)^2\prod_i c_i}
                    {v_1^m}.
$$

In particular all pair determinants cancel from the product of target
squareclasses, and now each $c_i=s_i^2$ is a known square. If $m$ is even,
the displayed field product has the acquired rational norm square

$$
 \mathrm N_{K/\mathbb Q}\left(\prod_i(a_i-b_i\alpha)\right)
    =\left(\frac{(\prod_{i<j}\Delta_{ij})(\prod_i s_i)}
                         {A_F^{m/2}}\right)^2.
$$

Determinants need not cancel as ideals of $K$. None of these identities
asserts a global square or global unit; a square rational norm is
strictly weaker than that conclusion.

The supplied-point completion itself uses no factorer. If full records
are requested, there are at most $\binom m2+m$ complete factorer calls.
Each input has at most

$$
                   C(\log(2V)+\log(2M)+\log(2d))
$$

bits for a fixed $C$. Immediately before each call that integer is
fixed by the public history, so the uniform mean bound for $A$ applies.
Every coefficient operation, prime sieve, irreducibility trial, gcd,
inverse, interpolation and output costs polynomial complete mean work
in $(n,m,d)$. For example the written form coefficients have
$O(n+d\log(2V)+d\log(2d)+\log\ell)$ bits, and the output factor lists
have polynomial total length. Consequently

$$
 \mathbb E W_{\rm completion}
 \le \mathrm{poly}(n,m,d)
 \left(1+\overline T_A\bigl(
 C(\log(2V)+\log(2M)+\log(2d))\bigr)\right).
$$

All choices and gates are public. Canonical factor lists prevent the
factorer's internal randomness from changing the chosen arithmetic
record. Conditional on any preceding public history, the construction
preserves every supplied private-root fiber law. It creates no new
independent private directions.

## 6. Actual endpoint acquisition of the points

Use the fixed endpoint parameters of the
[one-point source](planted-point-exponent-transfer.md), and supply
$m\le d-1$ admitted top labels $p_i\in(Y_0,2Y_0]$. Repetitions are
allowed. Alternatively these labels can be acquired by its capped
uniform prime proposals; this supplies labels, not independent private
seed incidences.

Keep one environment $g$ for all the point draws. For row $i$, use its
actual parent-congruence geometric proposals, with the complete
rational factor tests, and reject any point already retained. The
common good-environment event of B.1 holds for all labels. Each
eligible set has at least

$$
                    c\frac{V^2}{p_i\log B}
$$

points, with fixed $c>0$, because the rational smoothness argument is
bounded. This count exceeds $2d$ eventually. Deleting at most $d-1$
old points therefore retains at least half the eligible mass. Use the
same $n^3$ proposal cap for each row. On the common good event, a union
bound over $m\le d$ rows gives completion probability $1-o(1)$.
If a cap expires, discard the whole point batch and environment.

Test $\gcd(b_i,N)$ and $\gcd(G_i,N)$ on each eligible point. Both
$0<b_i<N$ and $0<|G_i|<N$ hold at this scale, so every nonunit test
returns a proper factor; there is no unpriced unit-point rejection.
The same finite guards and persistent finite-exception fallback as in
the one-point source apply. Every unsuccessful environment and every
completed rational factorer call is charged.

Now apply Sections 1--5. The common point batch and the completion
have the combined uniform bound

$$
 \mathbb E W_{\rm shared}(N)
 \le \mathrm{poly}(n,m,d)
 \left(1+\overline T_A\bigl(C\sqrt{n m_b}\bigr)\right),
 \qquad m_b=\mathrm{bitlength}(n),
$$

including the endpoint choice $m=d-1$. Large target products are
assembled from small, already factored determinants. They need not
fit the old central smooth shell, and the form need not lie in the
old coefficient windows. These are deliberate changes of experiment.

The resulting law is the explicit public pushforward of the point
batch, the sampled irreducible finite-field polynomial, the specified
residue choices and finite correction algorithm. No equality with an
old conditioned field law is claimed. The known factor records and
common legal field are acquired; useful relation rank, field-unit
properties and a complete factoring bootstrap remain unproved.

## 7. A fully acquired prime-seed trial without norm factor records

Here specialize to $N=pq$ with distinct odd primes. For an even
$m\ge2$, put $k=m-1$ and $d=m+3$. The
[full-size prime source](full-size-prime-seed-source.md) acquires either
a proper factor or distinct unit primes

$$
                       v,u_1,\ldots,u_k\in(N/2,N),
$$

together with saved roots $h_i^2=R_i=u_i/v\pmod N$. It has polynomial
expected work in $(n,k)$, including its finite-guard factor fallback,
and its conditional private law is the full product of the $k$ root
fibers. This requires no repeated-column search.

Use the $m$ points $(v,1),(u_1,1),\ldots,(u_k,1)$ and take
$G=X$, so $(r,Q)=(0,1)$, $x_0=0$, and $M=V=N$. All the input
unit conditions hold. A nonzero prime difference has absolute value
less than $N$, so a gcd with $N$ either is a unit or returns a proper
factor. Apply the completion without requesting prime factorizations
of the determinant targets, using $U_i=Y$. Then $F_*(X,1)$ has degree
at most $m-1$, while $L(X,1)$ is monic of degree $m$. The quotient
$(h_d-F_*)/L$ modulo $\ell$ is therefore monic of degree three.
Its canonical coefficient lift $S_0$ has leading coefficient exactly
one, so $F_1$ is monic over the integers. The root correction
$\ell c_0LY^3$ preserves this monicity.

Only the derivative gate remains. Test $\gcd(F_2'(0),N)$; a proper
gcd is a factor exit. If the gcd is $N$, add $\ell LXY^2$. This
changes the derivative at zero by the unit $\ell L(0,1)$ and has
univariate degree $m+1<d$, so it preserves monicity, all target
values, the irreducible reduction and the root at zero. The resulting
$F(X,1)$ is a monic irreducible integer polynomial with content one
and $F'(0)$ an $N$-unit. One further public correction, given next,
is part of the selected trial. It preserves all these properties
and removes an obstruction at the real embeddings.
The [Lean companion](determinant-real-sign-formalization.md) checks
the finite shift, residue bound and resulting root positivity.

### 7.1. A finite correction of the real signs

Order the integer nodes as $a_1<\cdots<a_m$. This only permutes the
point records; it does not change their retained seed incidence.
Write $L(X)=\prod_i(X-a_i)$ and

$$
\varepsilon_i=\mathrm{sgn}(D_i)=(-1)^{m-i}.
$$

Before this last correction the literal polynomial is

$$
f_{\rm can}(X)=L(X)Q(X)
       +\sum_i\varepsilon_i s_i^2\prod_{j\ne i}(X-a_j),
$$

where $Q$ is monic cubic with nonnegative integer coefficients.
Indeed its coefficients come from the canonical lift of $S_0$,
the nonnegative root correction $\ell c_0$, and the possible
derivative repair $+\ell X$.

Put

$$
B=m\ell^2,\qquad
K=1+\left\lfloor\frac{Q(N)+B}{\ell N}\right\rfloor,\qquad
f=f_{\rm can}-\ell NKL.
$$

The corresponding homogeneous correction is
$-\ell NKLY^3$. It vanishes at every prescribed point, is zero
coefficientwise modulo both $\ell$ and $N$, and has degree $m<d$
after setting $Y=1$. Thus it preserves monicity, every exact target,
irreducibility modulo $\ell$, the root at zero modulo $N$, and the
derivative unit. This is a deterministic operation on the public data.

Let $Q_-=Q-\ell NK$. Since $Q$ has nonnegative coefficients,
for every $0\le x\le N$,

$$
Q_-(x)\le Q(N)-\ell NK<-m\ell^2.
$$

We prove that $f$ has no real zero where $L$ is negative.
Such a point lies in $(a_i,a_{i+1})$ for an odd $i$.
Away from the nodes the exact quotient is

$$
\frac{f(x)}{L(x)}
   =Q_-(x)+\sum_j\frac{\varepsilon_j s_j^2}{x-a_j}.
$$

The two adjacent-node terms are both negative:
$\varepsilon_i=-1$, $\varepsilon_{i+1}=1$, and their
denominators have opposite signs. Every other node is at
distance greater than one, since the nodes are distinct integers.
Its term is therefore at most $(\ell-1)^2<\ell^2$.
Consequently the whole sum is less than $(m-2)\ell^2$, and

$$
\frac{f(x)}{L(x)}<0,\qquad f(x)>0
                         \quad\text{whenever }L(x)<0.
$$

At a node, $f(a_i)=|D_i|s_i^2>0$. Outside the node hull,
$L$ is positive because $m$ is even. It follows that every
real root $\alpha_*$ of $f$ satisfies $L(\alpha_*)>0$.
Thus the field element $\gamma=L(\alpha)$ used below is
totally positive.

The integer $K$ and the correction coefficients have polynomial
bit length in $(n,m)$: evaluating the cubic at $N$ and doing
one integer division adds $O(n+\log m+\log\ell)$ bits.
No rejection, integer factorization or unproved probability
estimate is used. The corrected field law is exactly the public
pushforward including this final operation. Total positivity does
not imply a square in that field.

For clarity, this correction is necessary for the displayed
canonical lift, not merely optional. If

$$
                         N^3>16m(\ell-1)^2,
$$

put $x=a_1+1/2$. Then $a_1<x<a_2$, $L(x)<0$, and all
node distances are at least $1/2$. For the uncorrected polynomial,

$$
\frac{f_{\rm can}(x)}{L(x)}
 \ge x^3-2m(\ell-1)^2>0.
$$

Hence $f_{\rm can}(x)<0$ while $f_{\rm can}(a_1)>0$.
The intermediate value theorem gives a real root in this interval,
where $L$ is negative. The uncorrected aggregate is therefore
not a square. This guard eventually holds uniformly for any fixed
polynomial choice of $m(n)$, since the acquired $\ell$ is polynomial
in $(n,m)$. The assertion concerns this uncorrected square branch;
earlier proper-gcd exits are separate.

### 7.2. The actual square test and retained seed parity

Use the corrected monic polynomial $f$ for the field and for every
following operation. This acquires a single common field and a legal
specialization at zero in polynomial expected work in $(n,m)$,
with no leading-coefficient or content factor in the norm.

Let the points' first coordinates be $a_1=v,a_{i+1}=u_i$, and define
the explicit nonzero field element

$$
                        \gamma=\prod_{j=1}^m(a_j-\alpha).
$$

It has polynomial expanded size and satisfies

$$
                       \psi(\gamma)=v^m\prod_{i=1}^k R_i.
$$

Its rational norm is already an explicit square by Section 5.
An exact square test in the supplied number field, and extraction of a
root on success, have polynomial bit cost for this expanded input;
one implementation decomposes the finite rational algebra
$K[Z]/(Z^2-\gamma)$, as described in the
[determinant parity analysis](shared-determinant-target-parity.md).
This is a single actual square test, not enumeration of $2^k$ parities.

The acquired monicity and derivative guard give a concrete legal
readout of a successful root. Write $f(Z)=F(Z,1)$. If
$\zeta^2=\gamma$, then $\zeta$ is integral because its square is
a product of integral atoms $a_j-\alpha$. The monogenic trace-dual
identity gives

$$
             \zeta f'(\alpha)=S(\alpha),\qquad S\in\mathbb Z[Z],
             \quad\deg S<d.
$$

Acquire $S$ by exact multiplication and reduction in the given field;
its coefficients are integral by this identity. Since $f'(0)$ is
an $N$-unit,

$$
               z=\frac{S(0)}{f'(0)}\pmod N
$$

is a legally evaluated root of $\psi(\gamma)$. Dividing further by the
known unit $v^{m/2}$ gives a public square root of
$\prod_iR_i$. Comparing it once with $\prod_i h_i$ returns a proper
factor with conditional probability exactly $1/2$.

Every construction and square test before that comparison uses only
public data. Thus conditioning on its success preserves the required
nonzero all-ones private parity. The complete trial is polynomial in
$(n,m)$, including construction and a negative square test. This does
not prove a lower bound for the global-square event. If its raw
probability is $\sigma_N$, the verified comparison supplies success
at least $\sigma_N/2$, with earlier proper-factor exits only helping.
The acquisition is proved; the required frequency of useful squares
under the corrected, totally positive source remains the arithmetic
question. No success rate from the discarded canonical lift is used.
