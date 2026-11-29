# Complete norm certificates with a bounded cofactor

Every actual square specialization in the
[ratio family](ratio-square-specializations.md) has a polynomial norm
certificate with a small cofactor. For one pair the cofactor has degree
at most one, and for each chosen square root the bounded certificate
is unique up to rational scaling. It is acquired by rational linear algebra once a square root
has been acquired. This is a complete certificate theorem, not a new
algorithm for finding useful completion parameters.

The certificate, degree, uniqueness and cost arguments below are
ordinary mathematics. A separate
[finite Lean companion](norm-certificate-readout-formalization.md)
checks direct residue-ring readout from an already supplied norm
certificate, with its explicit inverse hypotheses. It does not
formalize certificate acquisition or its source frequency.

## 1. The ratio certificate

Let the acquired defining polynomial $F\in\mathbb Z[Y]$ be monic and
irreducible of odd degree $d=2h+1$. Put
$K=\mathbb Q(\alpha)$, where $F(\alpha)=0$. Use a nonempty selected
set of $m$ pairs from the source and write

$$
 E=\prod_{j\in J}q_{2j},\qquad
 O=\prod_{j\in J}q_{2j+1},\qquad
 V=O(\alpha)/E(\alpha),\qquad
 q_i=Y^2+C_iY-1.
$$

Thus $E,O$ are coprime squarefree polynomials of degree $2m<d$.
Their ratio is not a square in $\mathbb Q(Y)$, as its valuations
at the quadratic factors are odd. The following are equivalent:

- $V$ is a square in $K$.
- There are $A,B,H\in\mathbb Q[Y]$ with $B\ne0$,
  $\deg A,\deg B\le h$, and nonzero $H$ of degree at most $2m-1$
  such that

$$
                         EA^2-OB^2=FH.
$$

For the forward implication, acquire a root $\gamma\in K$ and write
it in the rational power basis of degree less than $d$. Solve

$$
                         A(\alpha)-\gamma B(\alpha)=0
$$

with the displayed degree bounds. This is a homogeneous system of
$d$ rational equations in $2h+2=d+1$ unknown coefficients, so it
has a nonzero solution. If $B=0$, then $F\mid A$, forcing $A=0$;
thus $B\ne0$, and its degree bound gives $B(\alpha)\ne0$.
The polynomial $EA^2-OB^2$ vanishes at $\alpha$ and is nonzero:
otherwise $O/E=(A/B)^2$ in $\mathbb Q(Y)$, contrary to the odd
valuations. Its degree is at most $2m+2h=d+2m-1$.
Division by $F$ gives the required $H$.

Conversely, reduce the norm identity modulo $F$. The nonzero
element $B(\alpha)$ gives the root $A(\alpha)/B(\alpha)$ of $V$.
Multiplying this root by the acquired product of the even-indexed
units recovers the root for the original product query.

## 2. A single pair has a canonical cofactor of degree at most one

For one pair, $m=1$, so $\deg H\le1$. Every bounded nonzero
solution has $\gcd(A,B)=1$ in $\mathbb Q[Y]$. Indeed, the square
of a common irreducible factor would divide $FH$. It cannot divide
$F$, since both $A$ and $B$ have degree less than $d$, and it
cannot divide a nonzero polynomial of degree at most one.

Fix one of the two roots $\gamma$ of $V$. For two bounded
solutions $(A_1,B_1)$ and $(A_2,B_2)$, reduction modulo $F$ gives

$$
                      F\mid A_1B_2-A_2B_1.
$$

The polynomial on the right has degree at most $2h=d-1$, so it
is zero. The coprimality just proved implies that the two pairs
differ by a nonzero rational scalar. Thus the solution space of
the displayed linear system has dimension exactly one.

Clear denominators, divide the joint content of $A,B$, and fix the
sign of the first nonzero coefficient. This acquires primitive
integer polynomials $A,B$. Since $F$ is monic, exact division
then gives $H\in\mathbb Z[Y]$. Replacing $\gamma$ by $-\gamma$
changes the sign of $A$ or $B$ and leaves the same normalized
cofactor. The cofactor is therefore canonical; the polynomial pair
is canonical after choosing $\gamma$ and the stated sign convention.
There is no pencil of bounded certificates whose cofactor can be
adjusted freely.

If $H$ is genuinely linear, let $a\in\mathbb Q$ be its root.
Neither quadratic $q_C,q_D$ has a rational root. The norm identity
and coprimality consequently force $B(a)\ne0$, and give

$$
                         \left(\frac{A(a)}{B(a)}\right)^2
                              =\frac{q_D(a)}{q_C(a)}.
$$

Thus the cofactor supplies an actual rational point on the
single-pair genus-one curve. Its first coordinate is $a$, which
need not be a root of $F$. This differs from constructing a
rational point in a fibre of the completion map: such a point
would give a rational root of $F$ and would be inadmissible.

For several pairs, the same cross-product argument shows that all
bounded solutions represent the same rational function $A/B$.
After removing a polynomial gcd, its primitive numerator and
denominator are unique up to rational scaling. Their maximum
degree is at least $h-m+1$, by comparing the nonzero norm's
degree with $d$. Hence the bounded solution space has dimension
at most $m$; any extra freedom consists only of multiplying that
primitive pair by a polynomial. It does not change the cofactor of that primitive pair or supply a
new square root.

## 3. The product version and the strict norm ansatz

For one pair put $Q=q_Cq_D$. The original product query is square
exactly when $Q(\alpha)$ is square. A root $\beta$ gives a parallel
linear system

$$
 A(\alpha)-\beta B(\alpha)=0,\qquad
 \deg A\le h+1,\qquad \deg B\le h-1.
$$

Again there are $d+1$ unknowns and $d$ equations. The same proof
gives

$$
                         A^2-QB^2=FH,\qquad 0\le\deg H\le1.
$$

The notation means that $H$ is nonzero and may be constant. The
cross-product degree is again at most $2h=d-1$, so this bounded
product certificate is also unique up to scaling for each chosen
product root and has a
primitive integral normalization. A nonconstant cofactor yields
a rational point $(a,A(a)/B(a))$ on $w^2=Q(a)$.

In particular, the stronger ansatz $2F=A^2-QB^2$ cannot be imposed
for free. Even if the bounded cofactor is constant, rescaling it
to exactly two requires its ratio to two to be a rational square.
At the actual source, integer $A,B$ cannot satisfy that ansatz:
$F(0)=2-N^{2r}t$ is odd and $Q(0)=1$, whereas a difference of two
integer squares is never two modulo four. Rational solutions to
that exact ansatz would have to use an even common denominator.
This observation does not obstruct the primitive integral
certificate with its acquired cofactor.

There is also an exact geometric condition behind constant
cofactors. On the smooth quartic curve $w^2=Q(Y)$ let $P_+,P_-$
be the two rational points at infinity. A chosen square root
modulo $F$ chooses one degree-$d$ divisor $D$ over the roots of
$F$. A polynomial $A+Bw$ of norm $cF$, with $c\ne0$, must have
divisor

$$
                          D-aP_+-bP_-,\qquad a+b=d,
$$

for integers $a,b$. Thus its existence requires, and is equivalent
to, the rational principal-divisor condition

$$
             [D-dP_+]=b[P_--P_+]
             \quad\text{in the rational divisor-class group}.
$$

Here equivalence means linear equivalence by a rational function
over $\mathbb Q$. Such a function is regular on the affine curve,
so has the form $A+Bw$ with rational polynomial $A,B$; taking its
norm gives $cF$. The scalar condition for $c=2$ is additional.
This isolates the condition that a continued-fraction or Pell-type
construction would have to acquire. The present argument supplies
neither its occurrence nor a bound on the necessary integer $b$.
Increasing the polynomial degree does not remove that condition.
The relation between quartic continued fractions and successive
additions of the infinity divisor is described in
[van der Poorten's primary account](https://cs.uwaterloo.ca/journals/JIS/VOL8/Poorten/vdp40.html).

## 4. Acquired work and the remaining source problem

The preceding constructions use only polynomial arithmetic,
rational linear systems, polynomial gcds and exact monic division
after the square root has been acquired. The matrix has $d$ rows
and $d+1$ columns. Its entries are obtained by reducing products
of the supplied root representative and powers of $Y$ modulo
$F$. Their binary lengths are polynomial in $d$ and the supplied
coefficient lengths. Clearing denominators and using minors to
obtain a rational kernel vector gives polynomial output lengths:
the determinant bound adds only a factor polynomial in the matrix
dimension to the entry-bit bound. The subsequent primitive
normalization and cofactor have polynomial binary cost and size.

The existing exact number-field square test can acquire the root
or certify its absence with the previously charged polynomial
cost. The norm certificate then gives a smaller explicit witness
for the same event. It does not avoid that square test or acquire
an integer completion parameter before the event is known.

For a new constructive source, the actual target is to produce the
polynomial identity with the required source-shaped quotient

$$
 \frac{EA^2-OB^2}{H}
       =2+(Y+N)^{2r}\left(\prod_iq_{C_i}(Y)\right)(Y+t),
 \qquad C_i\equiv R_i\pmod N,
$$

while retaining the positivity, parity, coefficient-size and legal
specialization requirements of the selected source. Choosing a
rational cofactor point alone does not enforce this identity or
the congruences. No bounded search for such points or parameters,
positive source frequency, or improved complete expected bound
has been proved here.
