# Sparse exponent patterns force a large common-shift displacement

Let $s$ be even. Let $C_1,\ldots,C_s$ be distinct integers at least
two, and put $k_i(Y)=Y^2+C_iY-1$. Suppose an integer monic
polynomial $F$ of degree $2s+2$ has constant term one and

$$
                         F(y_i)=y_i^{2e_i},
$$

where $y_i\in(0,1)$ is the positive root of $k_i$ and each $e_i$
is an integer. Let $h$ be a nonnegative integer, and suppose at least
$s-h$ of these exponents equal one integer $b$. Define its integer
distance from the natural shift range by

$$
                          d=\max(0,-b,b-s-1).
$$

Then

$$
               \boxed{s\ge7h+4d+11\quad\Longrightarrow\quad
                      F\text{ is irreducible over }\mathbb Q.}
$$

No bound on the exceptional exponents is needed. The theorem uses
neither the CRT completion congruence nor the size of a common
coefficient offset. Distinct positive integer coefficients suffice;
pairwise gaps greater than two are unnecessary.

For the acquired two-supported source, $h=2$. Thus every natural-window
completion is irreducible once $s$ is even and $s\ge26$, for every
integer parameter and both arbitrary exceptional increments. This
strengthens the earlier nonnegative-family exclusion. It sets the
reducible-candidate admission probability to zero in that whole range.

## 1. A sparse Laurent polynomial has few positive zeros

A nonzero real Laurent polynomial with at most $r$ nonzero monomials
has at most $r-1$ distinct positive zeros. Here is an elementary proof
that also covers negative exponents. Divide by its lowest monomial;
this does not change positive zeros. The resulting expression has a
nonzero constant and at most $r-1$ positive-power terms. Its derivative
has at most $r-1$ monomials. Induction on $r$, together with Rolle's
theorem between consecutive positive zeros, proves the bound.

In particular a Laurent polynomial with at most $r$ monomials and
at least $r$ distinct positive zeros is identically zero. Coefficient
cancellation only reduces the number of monomials.

We use the change of variable

$$
                         Z=Y^{-1}-Y,\qquad Y>0.
$$

The two roots of $Y^2+ZY-1$ are $Y$ and $-Y^{-1}$. A trace
of $Y^aQ(Y)$ with $\deg Q\le d$ therefore has at most
$2(d+1)$ Laurent monomials, for every integer $a$. A polynomial
in $Z$ of degree at most $d$ becomes a Laurent polynomial supported
on exponents between $-d$ and $d$, hence at most $2d+1$ monomials.

## 2. The component degree bound needs only distinct integer coefficients

Every $k_i$ is irreducible: $C_i^2<C_i^2+4<(C_i+1)^2$.
The prescribed even powers give $\mathrm{Res}(F,k_i)=1$.
For an irreducible monic integer factor $f$ of $F$, its constant
term is $\pm1$, and

$$
 R_f(Z)=\mathrm{Res}_Y(f(Y),Y^2+ZY-1)
$$

has degree $\deg f$ and leading coefficient $(-1)^{\deg f}f(0)$.
Its values at the $C_i$ are all $1$ or $-1$.

For an integer polynomial, an input difference divides the corresponding
value difference. Let $C_{\min},C_{\max}$ be the extreme coefficients.
Since $s\ge6$ distinct integers are present,
$C_{\max}-C_{\min}\ge5$. Their values must have the same sign.
Every other coefficient has distance greater than two from at least
one extreme: being within two of both would give an extreme gap at
most four. Its value has that same sign as well.

Thus $R_f-\epsilon$ has $s$ distinct roots for one sign $\epsilon$,
and $\deg f\ge s$. If $F$ is reducible, it has exactly two
irreducible factors counted with multiplicity, since $3s>2s+2$.
Writing $F=fg$ and

$$
 M(Z)=\prod_i(Z-C_i),
$$

the two norm polynomials have the form

$$
 R_f=\epsilon+MU,\qquad R_g=\epsilon+MV,\qquad
                         \deg U+\deg V=2.
$$

The signs agree since $R_f(C_i)R_g(C_i)=1$.
The argument permits $f=g$; no prior squarefreeness theorem is needed.
In particular

$$
             R_F=1+\epsilon M(U+V)+M^2UV,\qquad
                              \deg(U+V)\le2.
$$

## 3. Too many common slots force every exceptional exponent to be common

First suppose $d=0$, so $0\le b\le s+1$.

Choose $s-h$ common slots and let $G$ be their quadratic product.
Write $m=s-h$ and

$$
 M_0(Z)=\prod_{\rm common}(Z-C_i),\qquad
 D(Z)=\prod_{\rm exceptional}(Z-C_i),\qquad M=D M_0.
$$

The common remainder equations give the actual integer quotient

$$
                       F=Y^{2b}+GQ,\qquad \deg Q\le2h+2.
$$

Indeed $0\le2b\le2s+2$, the common quadratics are distinct irreducibles,
and division by their monic product preserves integer coefficients.
This includes both endpoints $b=0,s+1$.

In the quadratic algebra with parameter $Z$,
$G(Y)=(-1)^mM_0(Z)Y^m$. Denote its quadratic trace and norm
by $\mathrm{Tr}$ and $\mathrm{Norm}$. Direct multiplication gives

$$
 \begin{split}
 R_F&=1+M_0 A+M_0^2 B,\\
 A&=(-1)^m\mathrm{Tr}\bigl(Y^{m-2b}Q(Y)\bigr),\\
 B&=(-1)^m\mathrm{Norm}(Q).
 \end{split}
$$

All these expressions are polynomials in $Z$; negative powers of
$Y$ are integral because $Y^{-1}=Y+Z$.
If $F$ were reducible, comparison with Section 2 would give

$$
             A-\epsilon D(U+V)=M_0(D^2UV-B).
$$

The left side vanishes at every common coefficient. After
$Z=Y^{-1}-Y$, its trace part has at most $4h+6$ Laurent
monomials. Its other part has degree at most $h+2$ in $Z$,
hence at most $2h+5$ Laurent monomials. In total there are at most
$6h+11$ terms.

The $s-h$ common positive roots $y_i$ are distinct. Under
$s\ge7h+11$, their number is at least $6h+11$. Section 1
therefore forces the Laurent expression to vanish identically.
The substitution has infinite image, so the polynomial identity is
also zero. Cancelling the nonzero $M_0$ gives

$$
                               B=D^2UV.
$$

At every exceptional coefficient, $\mathrm{Norm}(Q)=0$.
The quadratic algebra there is a field, so $Q(y_i)=0$.
Consequently $F(y_i)=y_i^{2b}=y_i^{2e_i}$.
Since $0<y_i<1$, its integer powers are distinct, and $e_i=b$.
Every exceptional exponent is therefore common too.

## 4. The even diagonal family is irreducible throughout the window

Now all $s$ exponents equal $b$. Write

$$
                  F=Y^{2b}+HQ_2,\qquad H=\prod_i k_i,
                                      \qquad\deg Q_2\le2.
$$

Since $s$ is even, the norm comparison at every coefficient gives

$$
        \mathrm{Tr}\bigl(Y^{s-2b}Q_2(Y)\bigr)
                                     =\epsilon(U+V).
$$

Initially this equality holds at the $s$ source coefficients.
Its difference has at most six plus five Laurent monomials.
Because the present hypotheses give $s\ge12$, Section 1 makes it
an identity. The trace must therefore have degree at most two in $Z$.

Let $T_j(Z)=\mathrm{Tr}(Y^j)$. These traces obey
$T_{-j}=(-1)^jT_j$, and $\deg T_j=|j|$ for $j\ne0$.
If $b=0$, the actual quotient is $Q_2=Y^2+tY$, and the trace
is $T_{s+2}+tT_{s+1}$, of degree $s+2$.
If $b=s+1$, it is $Q_2=tY+1$, and the trace is
$tT_{-s-1}+T_{-s-2}$, again of degree $s+2$.
Both are impossible.

For $1\le b\le s$, monicity and the constant term give
$Q_2=Y^2+tY+1$. With the odd integer $r=s+1-2b$, its trace is

$$
                              T_{r+1}+tT_r+T_{r-1}.
$$

For $|r|\ge3$, the unique highest-degree term has degree $|r|+1$,
so cancellation cannot make the degree at most two. The only remaining
shifts are $b=s/2$ and $b=(s+2)/2$.

For the first shift the exact norm identity is

$$
 R_F=1+(Z^2-Zt+4)M+(Z^2+4-t^2)M^2.
$$

Reducibility would require
$\epsilon(U+V)=Z^2-Zt+4$ and $UV=Z^2+4-t^2$.
The quadratic sum forces one of $U,V$ to be a constant
$\delta=\pm1$; the other is $\delta(Z^2+4-t^2)$.
Leading coefficients force $\epsilon\delta=1$, linear coefficients
force $t=0$, and constants then force $5=4$.
The reciprocal $Y^{2s+2}F(-1/Y)$ sends the second shift to
the first with parameter $-t$. This excludes the last case and
proves the theorem.

## 5. The same argument controls shifts outside the window

Now let $d>0$. For an upper shift $b=s+1+d$, the quotient in
$F=Y^{2b}+GQ$ has degree at most $2h+2d+2$.
The same trace has at most $4h+4d+6$ Laurent monomials.
Adding the correction of degree at most $h+2$ gives at most
$6h+4d+11$ terms. The hypothesis $s\ge7h+4d+11$ supplies
at least that many positive common roots. Thus the same norm identity
forces every exceptional exponent to equal $b$.

In the resulting diagonal equation
$F=Y^{2b}+HQ_2$, the quotient has degree at most $2d+2$ and
constant term one. The trace
$\mathrm{Tr}(Y^{s-2b}Q_2)$ uses indices from $-s-2d-2$ through
$-s$. Its highest-degree term is uniquely supplied by the nonzero
constant coefficient of $Q_2$ and has degree $s+2d+2$.
Its difference from $\epsilon(U+V)$ has at most $4d+11$
Laurent monomials. The $s\ge4d+11$ common zeros force equality
as polynomials, contradicting that highest degree.

For a lower shift $b=-d$, set $F_*=Y^{2d}F$. Its quadratic norm
is still the norm of the original $F$, because
$\mathrm{Norm}(Y^{2d})=1$. The component degree argument always
applies to the original $F$; it is not applied to $F_*$, which
has a zero constant term and an extra power of $Y$.
The common equations instead give

$$
                  F_*=1+GQ,\qquad \deg Q\le2h+2d+2.
$$

At an exceptional slot its value is $y_i^{2(e_i-b)}$.
The identical sparse trace count again forces $\mathrm{Norm}(Q)$
to vanish at every exceptional coefficient, hence $e_i=b$.

Now $F_*=1+HQ_2$, where $Q_2$ is monic of degree $2d+2$
and has constant term minus one. The trace
$\mathrm{Tr}(Y^sQ_2)$ has the unique highest degree $s+2d+2$,
coming from the monic term. Its difference from the quadratic
component sum again has at most $4d+11$ Laurent monomials and
$s$ positive zeros. This is the same contradiction. Both outside
cases are proved, completing the stated distance theorem.

## 6. Outside-window nonnegativity is also excluded in a wider band

Irreducibility alone would leave an eligible irreducible polynomial
with no real roots. For $d>0$, a separate integer-node argument
excludes this possibility whenever

$$
                                  s\ge5h+4d+6.
$$

This assertion does not require $s$ to be even. Suppose first that
$b=-d$ and $F$ is nonnegative on the real line. Then
$F_*=Y^{2d}F$ is nonnegative and
$F_*=1+GQ$, with $\deg Q=2h+2d+2$.
The quotient is nonzero and monic.

Order the $m=s-h$ common coefficients increasingly. At $Y=-C_i$,
the own quadratic is minus one. Every earlier factor is
$C_i(C_i-C_j)-1>0$, and every later factor is negative.
The signs of $G(-C_i)$ therefore alternate. Moreover
$|G(-C_i)|>1$: when $C_i\ge3$, every other magnitude is at
least two; when $C_i=2$, it is the smallest common coefficient
and every other magnitude is at least three. The stated threshold
ensures $m\ge2$.

Since $Q(-C_i)$ is an integer, the inequality
$1+G(-C_i)Q(-C_i)\ge0$ forces its sign to weakly match that
of $G(-C_i)$. Each of the $m-1$ consecutive closed intervals
therefore contains a zero of $Q$. A distinct zero can serve at
most two such intervals. Thus

$$
                  m-1\le2\deg Q\le4h+4d+4,
$$

contrary to $s\ge5h+4d+6$. For $b=s+1+d$, apply the same
argument to $Y^{2s+2}F(-1/Y)$. This reciprocal remains monic,
integer and nonnegative with constant term one, and its common
exponent is $-d$. The outside-window nonnegativity claim follows.

For the actual two-supported source, combine this with the earlier
[clustered nonnegative exclusion](two-supported-nonnegative-obstruction.md)
at $d=0$. If $s$ is even and $s\ge25+4d$, the completion
is irreducible and cannot be nonnegative. A monic even-degree polynomial
is positive sufficiently far in both directions; a negative value
therefore forces real roots. Its sole component fails the current sufficient condition
$d_j+r_j\le2s+2$. Thus the entire component-admission event for
that criterion is empty in this band, not only its reducible part.
The statement does not exclude early proper-gcd exits or a stronger
readout based on additional generated-subgroup relations.

## 7. Consequence for the source and the next construction

For even $s\ge26$, the two-supported source's complete affine selector
has no accepted reducible parameter anywhere in the natural shift
window. Changing its CRT offset, increasing the two exceptional
exponents, or repeating source draws does not alter this conclusion.
The generic selector and its
[quartic norm certificate](quartic-norm-admission.md) remain valid
outside the excluded family.

More generally, a reducible completion of this form requires

$$
                                7h+4d\ge s-10.
$$

In the natural range, this becomes

$$
                          h\ge\left\lceil\frac{s-10}{7}\right\rceil
$$

noncommon slots. For the two-supported source, any reducible candidate
must instead have $d\ge\lceil(s-24)/4\rceil$ when this bound is
positive. These are restrictions on the support of the relative
exponent pattern, not on the dimension of a parameterization. One
direction supported on an entire block can change linearly many slots;
it is not excluded merely for using one exponent parameter.

Thus a proposed log-star iteration cannot rely on only
$O(\log^*n)$ isolated exceptional coordinates when $s$ grows faster.
The next source construction must acquire a dense relative pattern,
use common shifts outside the natural range, or change the quadratic
remainder family. Each must still establish its actual paid admission
or progress law.

The sparse-zero, norm, irreducibility and source consequences above
are ordinary proofs. The separately checked finite norm selector does
not formalize this root-count argument. No numerical experiment,
general factoring lower bound or new complete factoring rate is used.
