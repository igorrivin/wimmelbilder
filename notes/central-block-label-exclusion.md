# The adjacent central block labels have no field-rank admission

For the [growing block source](growing-block-square-source.md), the
two adjacent central complementary labels

$$
 e_A=k+1,\quad e_B=k,\qquad\text{or}\qquad e_A=k,\quad e_B=k+1
$$

give irreducible completions for every integer parameter when $k\ge4$.
They also cannot be globally nonnegative. Thus their sole component
fails the current field-rank condition. This does not exclude early
proper-gcd exits or a stronger readout based on the actual generated
subgroup. It is an exclusion of these two labels, not of the growing
block source or its other exponent patterns.

## 1. An actual integral central remainder

Put $s=2k$, $D=2s+2$, and let the two blocks have coefficient
polynomials

$$
 M_A(Z)=\prod_{i\in A}(Z-C_i),\qquad
 M_B(Z)=\prod_{i\in B}(Z-C_i),\qquad M=M_AM_B.
$$

The $C_i\ge2$ are distinct integers. The acquired general block
certificate gives $Z\in(M_A,M_B)\subset\mathbb Z[Z]$ after
the change of sign from the source's coefficient variable. Its
integer Sylvester solution supplies a unique polynomial $R$ of
degree below $s$ with

$$
                    R\equiv0\pmod {M_A},\qquad
                    R\equiv Z\pmod {M_B}.
$$

For example, from $U M_A+V M_B=Z$ with $\deg U,\deg V<k$,
take $R=UM_A$. It is nonzero and has degree $d_R\ge k$: otherwise
the $k$ roots of $M_A$ would force it to be zero, contrary to its
values at the positive coefficients in block $B$.

Consequently $R-Z$ also has degree $d_R$, and the actual polynomial

$$
                          J_0(Z)=\frac{R(Z)(R(Z)-Z)}{M(Z)}
$$

is integral. Divisibility follows from the two displayed congruences
and monic coprime division. It is nonzero, with

$$
                  \deg J_0=2d_R-s<d_R,\qquad
                  \mathrm{lc}(J_0)=\mathrm{lc}(R)^2.
$$

Now put $H(Y)=\prod_i(Y^2+C_iY-1)$ and
$z=Y^{-1}-Y$. Since $s$ is even,
$H(Y)=Y^sM(z)$. The literal expression

$$
                   P_*(Y)=Y^{s+1}\bigl(Y+R(Y^{-1}-Y)\bigr)
$$

is an integer polynomial of degree at most $2s$ and constant zero.
Indeed $\deg R<s$, so its smallest possible power of $Y$ is at
least two. At a quadratic root in block $A$ its value is
$Y^{s+2}$; in block $B$, the identity $Y+C_i=Y^{-1}$ makes
its value $Y^s$. Therefore every monic constant-one degree-$D$
completion for this label is exactly

$$
 F_t(Y)=H(Y)(Y^2+tY+1)+P_*(Y),\qquad t\in\mathbb Z.
$$

To see completeness, subtract $P_*$, divide by the monic $H$, and
use monicity and the constant term to determine the quadratic
quotient. The integer parameter $t$ here need not be in the public
root progression for the impossibility result.

## 2. Its exact norm excludes every reducible parameter

In the quadratic algebra $Y^2+ZY-1=0$, the preceding formula gives

$$
 \frac{F_t(Y)}{Y^s}
      =M(Z)(Y^2+tY+1)+Y^2+YR(Z).
$$

The norm of $Y^s$ is one. Reducing the right side to constant and
linear coordinates gives

$$
 (1+2M)+\bigl(R-Z+(t-Z)M\bigr)Y.
$$

Using the literal norm $N(a+bY)=a^2-Zab-b^2$ yields

$$
 R_{F_t}(Z)=1+
 M\bigl[Z^2+4-J_0+t(Z-2R)\bigr]
 +M^2(Z^2+4-t^2).
$$

The bracket has degree below $s$. If $F_t$ were reducible, the
[component-degree argument](growing-block-critical-path.md) would
give exactly two factor norms, with multiplicity allowed,

$$
 R_f=\epsilon+MU,\qquad R_g=\epsilon+MV,\qquad
 \deg U+\deg V=2.
$$

Comparison of the actual remainder modulo $M$ therefore forces

$$
 \epsilon(U+V)=Z^2+4-J_0+t(Z-2R),\qquad
 UV=Z^2+4-t^2.
$$

Since $d_R=\deg R\ge k\ge4$ and $\deg J_0<d_R$, the coefficient
of $Z^{d_R}$ in the first equation is $-2t\,\mathrm{lc}(R)$.
Its left side has degree at most two, so $t=0$. It then also
follows that $\deg J_0\le2$.

At $t=0$, the polynomial $UV=Z^2+4$ is irreducible over
$\mathbb Q$. One factor quotient must therefore be a constant
$\delta=\pm1$, and the other is $\delta(Z^2+4)$. The sign
restriction follows from the unit leading coefficients of the
actual component norm polynomials. Hence

$$
                       Z^2+4-J_0=\pm(Z^2+5).
$$

The positive sign would require $J_0=-1$. A constant $J_0$,
however, equals the square of the nonzero integer leading coefficient
of $R$. The negative sign would require $J_0=2Z^2+9$, whose
leading coefficient two is not such a square. Both are impossible.
Thus every $F_t$ is irreducible. No squarefreeness premise or
nonzero-discriminant criterion was used.

## 3. Its paired real evaluations exclude nonnegativity

Suppose there is a real $z_0$ with $M(z_0)<-1/2$. This holds for
the actual source: its coefficient gaps exceed two, so an integer
strictly between the smallest two coefficients has $M(z_0)\le-1$.
Here the even degree of $M$ makes the sign on that first interval
negative, and all factors at this integer point are nonzero integers.

For any real $z$, choose the unique positive $y$ with
$z=y^{-1}-y$, and put $w=y+y^{-1}>0$. Directly from Section 1,

$$
 \frac{F_t(y)}{y^{s+1}}
       =w(M+1/2)+C,\qquad C=tM+R-z/2.
$$

At the paired point $\bar y=-1/y$, the value of $z$ is unchanged,
the value of $w$ is negated, and

$$
                   \frac{F_t(\bar y)}{\bar y^{s+1}}
                         =-w(M+1/2)+C.
$$

If $F_t$ were globally nonnegative, the first normalized value
would be nonnegative. The second would be nonpositive because
$s+1$ is odd and $\bar y<0$. These two inequalities require
$-w(M+1/2)\le C\le w(M+1/2)$, hence $M(z)\ge-1/2$.
This contradicts the acquired negative witness $z_0$. Thus no
parameter gives a globally nonnegative completion.

The argument uses only the indicated negative value of $M$;
the source's separated positive integer coefficients give a simple
explicit witness. It requires no bounds on the size of $R$, $J_0$
or $t$.

## 4. Reciprocal label and the exact readout scope

The reciprocal $Y^D F_t(-1/Y)$ is again monic and integer with
constant one. It exchanges the two central block exponents:
$k+1$ becomes $k$, and $k$ becomes $k+1$. It preserves
irreducibility and nonnegativity. Thus the same exclusions hold for
the other label. This use does not assume that reciprocity preserves
the public root congruence at one; both impossibility statements hold
for every integer completion parameter before that test.

An irreducible degree-$D$ monic polynomial that is not nonnegative
takes a negative value and is positive far in both directions. It
therefore has real roots. Its sole component has $d=D$ and $r>0$,
so it fails $d+r\le2s+2$. The current field-rank admission event
is empty for both central labels.

The growing source's independent private-root law remains correct.
An early proper-gcd exit, or an exact supplied-group rank smaller than
the field-unit rank, is not ruled out. Other block exponent labels
must be tested on their own; this result does not prove admission
for the next complementary trace indices, such as $\pm3$.
All claims are ordinary proofs, with no numerical experiment, new
Lean statement or complete factoring-rate claim.
