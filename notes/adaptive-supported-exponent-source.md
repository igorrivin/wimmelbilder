# Square images with an acquired supported exponent

There is a polynomial expected-work source of distinct positive quadratic
coefficients carrying saved, fully hidden square-root fibers and an actual
noncommon integral exponent tuple of size one. The lifts are chosen after
the square images. No period, smoothness test, integer factorization, or
lattice reduction is needed for this tuple.

Common exponent shifts are also acquired at their numerical expansion
cost. They do not automatically acquire an eligible field. For these
canonical lifts and a single helper at zero, the whole no-real-root
target is impossible throughout $0\le b\le s+1$ once $s\ge11$.
Sections 5--6 give the initial restrictions; the stronger exclusion
is linked below. Eligible smaller factors, other lifts and shifts
outside that range are not excluded.

## 1. Fresh square images and public lifts

Let $N=pq$ for distinct odd primes. Trial division by three either returns
a proper factor or leaves $p,q\ge5$. Write
$n=\mathrm{bitlength}(N)$ and fix $s\ge2$.

Draw a uniform unit $x_1$ modulo $N$, save it privately, and publish
$R_1=x_1^2$. For each $2\le j\le s$, draw a fresh uniform unit $x_j$
and form $R_j=x_j^2$. Test

$$
                         \gcd(R_j-R_1,N).
$$

A proper gcd is an immediate factor. A gcd equal to $N$ causes a new
draw in that slot. A gcd equal to one retains the root and image.
Uniform unit draws themselves use uniform residues and gcd tests;
their proper-factor exits are charged in the same way.

For a fixed unit square $R_1$, an independent uniform square modulo a
prime $p$ equals $R_1$ with probability $2/(p-1)$. Therefore a raw
unit-square draw passes the difference-unit test with probability

$$
 \left(1-\frac2{p-1}\right)
 \left(1-\frac2{q-1}\right)\ge\frac13.
$$

The minimum uses the distinct primes five and seven. Treating all
non-passes as retries only increases work relative to the actual
factor-or-source algorithm. Each slot thus has at most three expected
unit-square draws. All gcds and inverses have polynomial bit cost.

Let $\delta_j\in\{1,\ldots,N-1\}$ be the canonical residue of
$R_j-R_1$. Choose the distinct positive lifts

$$
 a_j=\delta_j+(j-1)N,\qquad
 D=\prod_{j=2}^s a_j.
$$

Each $a_j$ is a unit modulo $N$. Acquire the unique
$\tau\in\{1,\ldots,N-1\}$ satisfying

$$
                  \tau D=R_1\pmod N,
$$

and set

$$
                  C_1=D\tau,\qquad C_j=C_1+a_j\quad(j>1).
$$

Then every $C_i$ is positive, the coefficients are distinct, and
$C_i\equiv R_i\pmod N$. In particular all are units modulo $N$.
The displayed lifts give $C_i\ge2$ and

$$
              \mathrm{bitlength}(C_i)
                     =O\bigl(s(n+\log(s+1))\bigr).
$$

Only the images and independent public coins enter the gcd tests,
lifts, products and inversion. Conditional on the entire public
transcript of a successful source call, the retained roots therefore
remain independent uniform elements of their four-root fibers. The
accepted images themselves are not asserted to be independent uniform
squares: the difference-unit rejection changes their public law.
Repeated images among slots $j>1$ are allowed; their integer lifts
remain distinct and their retained root fibers remain independent.

## 2. A literal integral tuple with exponent size one

Put

$$
 k_i(Y)=Y^2+C_iY-1,\qquad
 H=\prod_{i=1}^s k_i,\qquad H_1=\prod_{j=2}^s k_j.
$$

These are distinct irreducible quadratic factors over $\mathbb Q$.
In $O_i=\mathbb Z[y_i]/k_i$ one has

$$
                        y_i^{-1}=y_i+C_i.
$$

Since $k_j(y_1)=a_jy_1$, the actual supported-coordinate identity is

$$
                        H_1(y_1)=D y_1^{s-1}.
$$

Acquire by monic polynomial division the degree-below-two remainder

$$
          Q(Y)=\mathrm{rem}_{k_1}
                      \bigl(-\tau(Y+C_1)^{s-2}\bigr),
          \qquad P_\circ(Y)=1+H_1(Y)Q(Y).
$$

Here and below the remainder operation is literal integer polynomial
division by a monic polynomial. The identities give

$$
 \begin{aligned}
 H_1(y_1)Q(y_1)&=-D\tau y_1=-C_1y_1,\\
 P_\circ(y_1)&=1-C_1y_1=y_1^2,\\
 P_\circ(y_j)&=1\quad(j>1).
 \end{aligned}
$$

Thus $P_\circ$ is an actual integral representative of the tuple
$(y_1^2,1,\ldots,1)$. In the notation of the
[integral exponent kernel](smooth-integral-exponent-periods.md),

$$
                     (1,0,\ldots,0)\in\Lambda,
                     \qquad E=1.
$$

This is a supplied integral element, not a conclusion from pair
compatibility alone. Its coordinate norms are all one, so its
multiplication-matrix adjugate also supplies an inverse in
$\mathbb Z[Y]/H$.

The recurrence for the two coefficients of $Q$ uses $s-2$ steps.
If $L=\max_i\mathrm{bitlength}(C_i)$, its coefficient bits are
$O(s(L+1))$. Multiplying the $s-1$ quadratics and forming $P_\circ$
cost polynomial work in $s,L$. Its degree is at most $2s-1$ and
its expanded coefficient bits are polynomial in $s,n$.

For $s=2$ there is an additional exact conclusion. Here
$C_1=a_2\tau$ and $C_2=a_2(\tau+1)$, so both supported-coordinate
divisibilities hold:

$$
                  a_2\mid C_1,\qquad -a_2\mid C_2.
$$

Consequently both coordinate generators are integral,
$\Lambda=\mathbb Z^2$, and the least full common period is one.
The source does not assume this conclusion for larger $s$.

### A three-seed source with full period one

There is a different public lift rule that also acquires the full lattice
for three seeds. Preprocess five as well as three, returning a proper
factor if either divides $N$. Draw three saved roots whose images have
all pairwise differences units modulo $N$. Sequentially avoiding at
most two preceding square values has raw success probability at least
$(1-4/(p-1))(1-4/(q-1))\ge1/9$ when $p,q\ge7$.
The same gcd exits and public retries therefore acquire these images
in polynomial expected work and preserve all their private fibers.

For any supplied triple with this property, take a positive lift
$a\in\{1,\ldots,N-1\}$ of $R_2-R_1$. Integer CRT acquires $b>a$
such that

$$
                     b=R_3-R_1\pmod N,\qquad b=1\pmod a.
$$

The second congruence is trivial when $a=1$. One can take the least
CRT representative modulo $aN$ and add $aN$, so $b<2aN$.
Put $d=b-a>0$. Then

$$
                 \gcd(a,d)=\gcd(N,d)=1.
$$

Another integer CRT gives a positive $\tau<Nd$ with

$$
              \tau=R_1(ab)^{-1}\pmod N,\qquad
              a\tau=-1\pmod d.
$$

If $d=1$, the second congruence is again trivial. Define

$$
                    (C_1,C_2,C_3)=(ab\tau,ab\tau+a,ab\tau+b).
$$

These are distinct positive lifts of the three images. Their supported
coordinate factors are

$$
                (D_1,D_2,D_3)=(ab,a(a-b),b(b-a)).
$$

The first divides $C_1$. The other two divisibilities follow from

$$
              C_2=a(b\tau+1),\qquad C_3=b(a\tau+1),
              \qquad b\tau+1=a\tau+1=0\pmod d.
$$

Consequently $D_i\mid C_i$ for all three coordinates. Writing
$H_i=\prod_{j\ne i}k_j$, literal representatives are

$$
             1-\frac{C_i}{D_i}H_i(Y)(Y+C_i),\qquad i=1,2,3.
$$

They have remainder $y_i^2$ in component $i$ and one elsewhere.
Thus $\Lambda=\mathbb Z^3$ and the least full common period is one.
The zero-helper correction below preserves this conclusion if that
helper is appended. Every CRT modulus and expanded coefficient has
$O(n)$ bits. No factorization or order oracle is used.

The size three is exact for this particular full-period-one condition.
For distinct positive $C_i$, if every
$D_i=\prod_{j\ne i}(C_j-C_i)$ divides $C_i$, at most one $C_i$ is
odd: two odd coefficients would give an even divisor of an odd one.
There are at most two even coefficients. Otherwise choose one with
the smallest two-adic valuation $\nu\ge1$ among at least three
even coefficients; the two corresponding difference factors already
give $v_2(D_i)\ge2\nu>\nu=v_2(C_i)$, a contradiction.
This bounds only the all-coordinate period-one case. It gives no
bound on other periods, short integral tuples, or factoring methods.

## 3. Common shifts and a zero helper

For any acquired nonnegative integer $b$, compute

$$
                 P_b(Y)=\mathrm{rem}_H
                              \bigl(Y^{2b}P_\circ(Y)\bigr).
$$

Its exact remainders are $y_1^{2(b+1)}$ and $y_j^{2b}$ for
$j>1$. Thus it acquires

$$
                     e=(b+1,b,\ldots,b)
$$

without a period or a new exponent search. The resulting tuple is
noncommon for every $b$. Polynomial multiplication and monic reduction
take polynomial work in $s,b,n$, including the expanded coefficients.
This is polynomial in the numerical shift $b$, not merely its bit length.

Signed common shifts can also be used. Write
$H(Y)=h_0+YJ(Y)$, where $h_0=(-1)^s$. Then
$Y^{-1}=-h_0J(Y)$ modulo $H$, so negative shifts use a supplied
integral inverse and cost polynomial work in $s,|b|,n$.

To append the helper at zero, replace any such representative by

$$
           P_b^*(Y)=P_b(Y)+(1-P_b(0))h_0H(Y).
$$

It keeps every quadratic remainder, has value one at zero, and has
degree at most $2s$, below $\deg(YH)=2s+1$. In the unshifted case,
writing $Q=q_1Y+q_0$ gives the simpler formula

$$
                         P_0^*=P_\circ+q_0H.
$$

The diagonal tuple remains integral after this helper is appended;
one is not treating $Y$ itself as a unit at the zero helper. No
additional helper or full period is asserted to be acquired here.

## 4. Public monic completion and automatic helper rank

The [monic completion](integral-period-monic-completion.md) now applies
to the explicitly supplied $P_b^*$. Choose

$$
             u=-1-P_b^*(1)H(1)^{-1}\pmod N
$$

and form

$$
                  F_u(Y)=(Y+u)YH(Y)+P_b^*(Y).
$$

This is monic of degree $2s+2$, has $F_u(0)=1$, and has the
acquired modular root $F_u(1)=0\pmod N$. Its seed resultants are
one and its zero-helper resultant is a unit. All congruent integer
lifts of $u$ preserve these properties. The
[signature selector](signature-conditioned-monic-completion.md)
can acquire the full family satisfying a specified whole-polynomial
real-root cap, or certify that it is empty.

The coordinate helper is automatically non-torsion in every field
component. Indeed, if $\alpha$ is a root of a monic irreducible factor
of $F_u$, the integer resultant identities make $\alpha$ and all
$k_i(\alpha)$ global units. If $\alpha$ were torsion, every conjugate
$\zeta$ would lie on the unit circle, and

$$
 |k_i(\zeta)|
   =|\zeta(C_i+\zeta-\zeta^{-1})|
   \ge C_i\ge2.
$$

Here $\zeta-\zeta^{-1}$ is purely imaginary. The absolute norm of
$k_i(\alpha)$ would exceed one, contradicting that it is a unit.
Thus the one-helper rank is exactly one in every component; there
is no helper-rank rejection or exceptional-parameter catalogue to
acquire for this source.

If the whole $F_u$ has no real roots, every component has $r_j=0$
and degree $d_j\le2s+2$. It therefore satisfies

$$
                        d_j+r_j\le2s+2h_j,
                        \qquad h_j=1.
$$

Factoring $F_u$ and testing $\gcd(f_j(1),N)$ consequently returns
a proper factor or a full-modulus root-bearing component meeting
the several-helper readout criterion. There is no further component
rank rejection within this no-real family. Smaller components can
also qualify outside this sufficient whole-polynomial target.

Outside the exclusion below, one sufficient admission target is
nonemptiness of the congruent no-real completion family for an acquired
shift. For these canonical lifts with $s\ge11$ and $0\le b\le s+1$,
that family is empty. Every completion choice and test remains public,
so it does not consume or manufacture a private root direction.
Component admission remains possible outside this whole signature
target and requires its own proof.

## 5. The literal supported tuple has a large-degree signature obstruction

This section concerns only $b=0$ and the displayed zero-helper
completion. It does not apply unchanged to the shifted tuple.
Using $Q=q_1Y+q_0$ gives the exact identity

$$
 F_u(Y)=1+YH_1(Y)T_u(Y),\qquad
 T_u(Y)=(Y+u)k_1(Y)+q_0Y+C_1q_0+q_1.
$$

The polynomial $T_u$ is a monic cubic. At the $s-1$ integer points
$x_i=-C_i$, $i>1$, ordered by their distinct $C_i$,

$$
                      k_j(x_i)=C_i(C_i-C_j)-1.
$$

This is positive exactly when $C_j<C_i$, and negative otherwise.
Hence the nonzero integers $x_iH_1(x_i)$ alternate in sign, and
their absolute values are at least $C_i\ge2$.

If the monic even-degree $F_u$ had no real root, it would be strictly
positive everywhere. Since $T_u(x_i)$ is an integer, positivity at
these nodes forces $T_u(x_i)$ to have the same weak sign as
$x_iH_1(x_i)$. Each interval between consecutive nodes must therefore
contain a zero of $T_u$, with endpoints allowed. One zero can belong
to at most two of those intervals. A cubic has at most three distinct
real zeros, so

$$
                              s-2\le6.
$$

Thus for $s\ge9$ the whole no-real-root target is empty for every
integer $u$, including every congruent completion lift. This does
not exclude usable smaller factors, common exponent shifts, or
different acquired integral tuples.

## 6. Only central common shifts can meet this whole signature target

There is a further exact reduction within a specified shift range.
Let $s\ge11$ and let the distinct positive coefficients satisfy
$C_i\ge s$. The source in Section 1 already has this property,
since $D\ge(N+1)^{s-1}\ge s$. Suppose an integral monic polynomial
$F$ of degree $2s+2$ satisfies $F(0)=1$ and

$$
 F\equiv Y^{2(b+k)}\pmod{k_1},\qquad
 F\equiv Y^{2b}\pmod{k_i}\quad(i>1),
 \qquad 0\le b\le s+1,
$$

where $k$ is any integer and negative exponents are interpreted in
the actual quadratic unit rings. If $F$ has no real root, then

$$
                              s-3<2b<s+5.
$$

Thus at most four integer shifts in this range survive the necessary
signature test. This includes the source pattern $k=1$ but does not
assume a particular completion parameter or its modular-root condition.

For the lower bound, suppose $2b\le s-3$ and put
$G=\prod_{i=2}^s k_i$. Monic division and the stated remainders give

$$
                            F=Y^{2b}+GQ
$$

with $Q\in\mathbb Z[Y]$ a monic quartic. At $x_i=-C_i$, $i>1$,
the signs of $G(x_i)$ alternate. The other quadratic factors have
absolute value at least $C_i-1$, so Bernoulli's inequality gives

$$
 \begin{aligned}
 |G(x_i)|&\ge(C_i-1)^{s-2}\\
 &\ge C_i^{s-3}(C_i-s+2)
 \ge2C_i^{s-3}>C_i^{2b}.
 \end{aligned}
$$

Strict positivity of $F(x_i)$ therefore forces the integer $Q(x_i)$
to have the same weak sign as $G(x_i)$. Each of the $s-2$ closed
intervals between adjacent nodes contains a root of $Q$, and one
root can cover at most two such intervals. This would require
$s-2\le8$, contradicting $s\ge11$.

For the upper bound, use the actual reciprocal polynomial

$$
                        F^\#(Y)=Y^{2s+2}F(-1/Y).
$$

It is again integral and monic with constant term one. It has no
real roots whenever $F$ has none. The identity
$k_i(-1/Y)=-Y^{-2}k_i(Y)$ shows that its exponent in component
$i$ is $s+1-e_i$. Thus the new common shift is
$b'=s+1-b$ and the exceptional increment is $-k$. If $2b\ge s+5$,
then $0\le2b'\le s-3$, contradicting the lower case.

This reciprocal argument transfers signature impossibility only:
it sends a modular root at $Y=1$ to one at $Y=-1$. It is not a
replacement source preserving the completion's public evaluation.
The reduction does not exclude shifts outside $[0,s+1]$, other
relative exponent patterns, or eligible smaller factors. For the
specific canonical lifts and $k=1$, the
[stronger central-shift proof](supported-source-central-obstruction.md)
excludes all the surviving central shifts as well. It compares the
actual completion-parameter bounds at adjacent negative coefficient
nodes; the canonical spacing makes their error intervals disjoint.
Thus no integer completion parameter meets the whole no-real target
anywhere in this range when $s\ge11$.

The proved acquisition gain is the joint source of hidden square
fibers, positive integer lifts, and explicit short integral exponents.
It removes period existence and exponent search from this particular
source. It does not establish a new complete factoring bound.
The [finite interpolation companion](supported-exponent-interpolation-formalization.md)
checks the actual unreduced polynomial's base-root and shifted-root
values, including the derived inverse and finite-product power
cancellation. Monic remainder compression, source acquisition,
private-root law, the CRT corollary, helper rank, signature arguments
and all costs remain ordinary mathematics.
