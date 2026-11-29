# Growing-degree interpolation for independently seeded units

The [short-relation bound](short-unit-relation-admission.md) changes
the degree needed by this construction. If the expanded field and unit
descriptions have polynomial bit size, admitting independent uniform
square images with inverse-polynomial probability requires rank
$r=\Omega(\sqrt{n/\log n})$. It does not require exponential degree.
We therefore keep growing degree available and use the acquired exact
relation algorithm directly, without enumerating a full unit group.

Here is an explicit interpolation problem with the desired consequence.
Its linear completion and subsequent readout have polynomial cost in
the supplied data. The later [two-star selector](two-star-global-selection.md)
also acquires all parameter choices in one shared canonical window
with a supplied base and distinct images. That source's ordinary
independent-base rejection law has sparse admission. A useful joint
source or a changed family remains the next construction.

## 1. The prescribed data and equations

Let $N=pq$ have distinct odd prime factors. Put $s=r+1$ and
$d=2r+1=2s-1$. Draw independent uniform units $z_i$ modulo $N$,
retaining them privately and exposing only

$$
                         R_i=z_i^2\pmod N.
$$

Proper gcd exits during sampling already give a factor. All subsequent
parameter choices and acceptance decisions use only the $R_i$ and
additional independent public coins.

Seek integers $v_i,w_i$ and a monic integer polynomial $F$ of degree
$d$ satisfying

$$
\begin{aligned}
 h_i(T)&=(T+v_i)(T+w_i)+1,\\
 1+v_iw_i&\equiv R_i\pmod N,\\
 F(T)&\equiv T+v_i\pmod{h_i(T)}\quad(1\le i\le s),\\
 F(0)&\equiv0\pmod N.
\end{aligned}
$$

Require also that $F$ be irreducible over $\mathbb Q$ and have exactly
one real root. Its degree, and all expanded coefficient bit lengths,
must be bounded by a fixed polynomial in $n$. Pairwise coprime $h_i$
over $\mathbb Q$ give a particularly definite completion procedure
below. A choice such as $r=\lceil\sqrt n\rceil$ is within the
permitted polynomial degree range; it is not a proved admission rate.

## 2. The exact units and modular map

Let $K=\mathbb Q(\alpha)$, where $F(\alpha)=0$. Its signature is
$(1,r)$. Monicity makes $\alpha$ and each $h_i(\alpha)$ integral.
The remainder identity gives

$$
\begin{aligned}
 \mathrm N_{K/\mathbb Q}(h_i(\alpha))
 &=\mathrm{Res}(F,h_i)
  =\mathrm{Res}(h_i,F)\\
 &=\mathrm{Res}(h_i,T+v_i)=h_i(-v_i)=1.
\end{aligned}
$$

Thus $U_i=h_i(\alpha)$ is a global unit. More specifically, its
multiplication matrix on $\mathbb Z[\alpha]$ has determinant one,
so its inverse also belongs to $\mathbb Z[\alpha]$, by the integer
adjugate. The unique real image of $U_i$ is positive: all complex
embedding pairs contribute positive factors to the norm.

Evaluation at zero defines a ring homomorphism

$$
 \mathbb Z[\alpha]\longrightarrow\mathbb Z/N\mathbb Z,
 \qquad\alpha\longmapsto0,
$$

because $N\mid F(0)$. It sends $U_i$ to $R_i$, and respects their
inverses. No derivative inversion or evaluation of a separately
computed integral generator is needed.

The $s=r+1$ positive units lie in a torsion-free group of rank $r$.
They therefore have a nonzero exact integer relation. Dividing its
coordinates by their gcd gives a primitive relation

$$
              \prod_iU_i^{e_i}=1,\qquad \gcd_i(e_i)=1.
$$

## 3. Polynomial readout also in growing degree

The [shared-atom relation method](s-unit-relation-readout.md) uses
Lenstra--Silverberg's exact multiplicative-relation algorithm. Its
polynomial bound is in the entire supplied commutative algebra and
element descriptions; the degree need not be fixed. The multiplication
table of $\mathbb Q[T]/(F)$ has polynomial size and construction cost
when the degree and coefficient bits are polynomial in $n$.

Apply that algorithm to the actual expanded elements $U_i$. It
produces a basis of their complete integer relation lattice. Take a
nonzero relation and divide its coordinates by their gcd. Torsion
freeness ensures that the resulting relation is still exact. This
division and the binary lengths of the resulting exponents have
polynomial cost in the supplied descriptions.

Modular evaluation then gives

$$
             Z=\prod_i z_i^{e_i},\qquad Z^2=1\pmod N.
$$

At least one $e_i$ is odd. Conditional on all public images, the field,
the chosen relation and every other private root, that coordinate is
still uniform in its four-element square-root fiber. Hence $Z$ is
uniform among the four roots of one. The proper-factor probability
of $\gcd(Z-1,N)$ is exactly $1/2$.

This readout neither enumerates $2^r$ products nor computes a full
unit basis in growing degree. Its remaining premise is acquisition
of the field and the prescribed units. If a whole independent
attempt has mean cost $\mu_N$ and admission probability $a_N>0$,
including every failed construction in that cost, repeated attempts
have expected total work at most $2\mu_N/a_N$. This follows by the
renewal identity; cost and success within one attempt may be correlated.

## 4. Supplied-parameter completion is integer linear algebra

For fixed $v_i,w_i$, compute $T^j\bmod h_i$ as pairs of integer
coefficients, for $0\le j\le d$. The recurrence

$$
 T^2\equiv-(v_i+w_i)T-(v_iw_i+1)\pmod{h_i}
$$

keeps all pair bit lengths polynomial in $d$ and the parameter bits.
Writing $F=T^d+\sum_{j<d}f_jT^j$, the remainder requirements are
$2s$ ordinary integer linear equations in the $f_j$. Add an integer
unknown $t$ and the equation $f_0-Nt=0$.

Hermite or Smith normal form decides integral feasibility in
polynomial bit work and gives an affine description of every solution.
When the $h_i$ are pairwise coprime over $\mathbb Q$, there is at most
one $F$ of degree below $2s$ with the prescribed remainders. The
linear procedure therefore either rejects or obtains the unique monic
degree-$d$ candidate. Rational polynomial factorization and real-root
counting check its irreducibility and signature in polynomial work.
The resulting coefficient bit lengths are polynomially bounded by
the linear system size. No clearing of rational CRT denominators is
assumed to preserve monicity or the norm-one equations.

Without pairwise coprimality, a feasible affine family can have many
members. Selecting a signature-good irreducible member of that family
is an additional acquisition problem; the linear procedure alone
does not perform that selection.

## 5. Exact completion for a pair

Write $a=v_j-v_i$, $b=w_j-w_i$ and $c=w_i-v_i$. Shifting to
$X=T+v_i$ gives

$$
 h_i=X^2+cX+1,\qquad
 h_j-h_i=(a+b)X+a(c+b).
$$

Taking the norm of this linear remainder in the quadratic algebra
gives the exact resultant

$$
 R_{ij}=\mathrm{Res}(h_i,h_j)
       =(a+b)^2+ab(c+b)(a-c).
$$

If $F$ has both required remainders, then
$a\in(h_i,h_j)\subseteq\mathbb Z[T]$. Modulo either monic
quadratic, multiplication determinants therefore give

$$
                              R_{ij}\mid a^2.
$$

This condition is necessary, not sufficient for all the interpolation
equations. It includes the singular case correctly: if $R_{ij}=0$,
a common root forces $a=0$, and the displayed resultant then forces
$b=0$. Only identical ordered pairs survive that case.

For $R_{ij}\ne0$, the pair itself has an exact test. Put
$u=a+b$, $v=a(c+b)$ and $p=c+u$. The unique rational interpolant
of degree below four is

$$
 F_0(X)=X+h_i(X)\frac{a(uX+up-v)}{R_{ij}}.
$$

Indeed $h_i\equiv-uX-v\pmod{h_j}$ and

$$
 (-uX-v)(uX+up-v)\equiv R_{ij}\pmod{h_j}.
$$

Consequently an integer interpolant of any degree exists for this
pair exactly when

$$
                  R_{ij}\mid au,\qquad R_{ij}\mid a(up-v).
$$

To see necessity, reduce any integer interpolant modulo the monic
product $h_i h_j$. Its remainder is the unique $F_0$ and remains
integral. Dividing $F_0-X$ by the monic $h_i$ then shows that both
coefficients of its displayed linear quotient must be integers.
Sufficiency follows by using $F_0$ itself.

In this special quadratic family the norm divisibility already
implies both divisibilities. Let $g=\gcd(a,b)>0$, write $a=gA$,
$b=gB$ with $\gcd(A,B)=1$, and put $R_{ij}=g^2R_0$. The
resultant formula gives

$$
 R_0=(A+B)^2+AB(c+gB)(gA-c)\equiv B^2\pmod A.
$$

Thus $\gcd(R_0,A)=1$. The condition $R_{ij}\mid a^2$ implies
$R_0\mid A^2$ and hence $R_0=\pm1$. Conversely, if
$R_{ij}=\pm g^2$, both $au$ and $a(up-v)$ are visibly divisible
by $g^2$. Exact pair compatibility is therefore equivalent to

$$
                 R_{ij}\mid a^2
                 \quad\Longleftrightarrow\quad
                 R_{ij}=\pm\gcd(a,b)^2.
$$

The case $A=0$ is included: coprimality gives $B=\pm1$ and
$R_0=1$. Testing every pair takes polynomial bit work in the
supplied parameters. These tests do not
replace the complete linear system, its degree constraint or the
signature and irreducibility tests.

Taking all $w_i=w$ makes these pair divisibilities automatic. But
the resulting special interpolant

$$
                    F=\frac{\prod_i h_i-1}{T+w}
$$

is the already analyzed
[common-factor family](integral-quadratic-unit-crt.md). If $w$ is a
unit modulo $N$, its modular root condition is exactly
$\prod_iR_i=1$. Increasing the degree does not remove that specific
restriction. The next parameter construction must use the full
compatibility equations and its actual public source distribution.

The norm argument, completion algorithm and cost analysis here are
ordinary proofs. The separate
[finite monomial module](primitive-monomial-fibers-formalization.md)
checks the counting identity used in the rank-admission restriction;
it does not formalize this interpolation construction or its
number-field consequences.
