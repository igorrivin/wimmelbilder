# Acquiring reducible completions along a free CRT offset

The final positive CRT lift in the
[two-supported source](two-supported-exponent-source.md) can be varied
along its entire arithmetic progression. For a fixed public source
transcript and exponent label, all interpolation and selector data
are integer polynomials in this offset. If one of the resulting
compatibility equations is a nonzero polynomial, its integer roots
give a complete finite search, with polynomial expanded cost and no
numerical offset cutoff.

This freedom has a precise limitation: the selector's necessary
congruence modulo the input integer is unchanged by the offset. That
congruence can be tested directly from the public square images before
constructing the large integer lifts. Neither this test nor the finite
offset search supplies an admission probability.

The [sparse-pattern irreducibility theorem](sparse-exponent-irreducibility.md)
holds at every nonnegative offset. For the two-supported source,
$s\ge25+4d$, with $d=\max(0,-b,b-s-1)$, therefore makes the
entire offset family irreducible. The finite search below is useful
only outside that excluded exponent band or after a changed pattern
has been acquired.

## 1. The actual free parameter

Fix one acquired source transcript for $N=pq$, with distinct odd primes,
and choose even $s\ge6$. Retain the source's public integers
$a,w_j,b_j=aw_j+1$ and write

$$
 B=\prod_{j=3}^s b_j,\qquad
 C_-=\prod_{j=3}^s(b_j-a).
$$

Thus $B,C_->0$, $\gcd(B,C_-)=1$, and $a,B,C_-$ are units
modulo $N$. Let $0<T_0<NC_-$ be the already acquired CRT solution

$$
 BT_0\equiv-1\pmod {C_-},\qquad
 aBT_0\equiv R_1\pmod N.
$$

All positive solutions of these same two congruences are exactly

$$
 T(z)=T_0+NC_-z,\qquad z\in\mathbb Z_{\ge0}.
$$

Define the integer-polynomial coefficient family

$$
 C_1(z)=aBT(z),\qquad C_2(z)=C_1(z)+a,\qquad
 C_j(z)=C_1(z)+b_j\quad(j\ge3).
$$

The differences $C_j(z)-C_i(z)$ are independent of $z$. Every
nonnegative integer specialization has distinct positive coefficients,
the same gaps greater than two, and the same prescribed images
$C_i(z)\equiv R_i\pmod N$. The two supported divisibilities remain
literal:

$$
 D_1=aB,\qquad D_2=-aC_-,\qquad
 \frac{C_1(z)}{D_1}=T(z),\qquad
 \frac{C_2(z)}{D_2}=-\frac{BT_0+1}{C_-}-BNz.
$$

In particular, both displayed quotients belong to $\mathbb Z[z]$.
This extends the canonical CRT choice; it does not redraw any private
seed or change any public square image.

## 2. Polynomial interpolation, including signed exponents

Work first over the coefficient ring $\mathbb Z[z]$. Put

$$
 k_i(z,Y)=Y^2+C_i(z)Y-1,\qquad
 H_z(Y)=\prod_i k_i(z,Y),\qquad J_z(Y)=YH_z(Y).
$$

For $i=1,2$, the same actual supported representative is

$$
 U_i(z,Y)=1-\frac{C_i(z)}{D_i}
       \frac{H_z(Y)}{k_i(z,Y)}(Y+C_i(z))^{s-2}.
$$

Reduce the last power modulo the monic $k_i$, then reduce products
modulo the monic $H_z$. These operations take place in $\mathbb Z[z,Y]$.
The representative has value $y_i^2$ in its selected quadratic
component and one in the other components, as an identity over
$\mathbb Q(z)$.

The quotient $\mathbb Z[z,Y]/(H_z)$ is free of rank $2s$ over
$\mathbb Z[z]$. Multiplication by either supported representative has
determinant one: over $\mathbb Q(z)$, the pairwise coprime quadratic
components give the product of their literal norms, namely one.
The integer-polynomial determinant therefore equals one identically.
Its adjugate supplies an inverse in the same quotient over
$\mathbb Z[z]$. The common representative $Y^2$ has determinant
$H_z(0)^2=1$ and is treated in the same way.

Consequently, for any supplied signed label

$$
 e=b\mathbf1+\kappa_1e_1+\kappa_2e_2,
$$

the actual representative of $Y^{2b}U_1^{\kappa_1}U_2^{\kappa_2}$
can be acquired with coefficients in $\mathbb Z[z]$. Normalize its
value at the coordinate helper zero by

$$
 P_e(z,Y)=P(z,Y)+(1-P(z,0))(-1)^sH_z(Y).
$$

Here $P$ denotes the representative of degree below $2s$ before
normalization. Then $\deg_Y P_e\le2s$, $P_e(z,0)=1$, and its
values in the seed components are $y_i^{2e_i}$.

If $L$ bounds the bit length of the fixed acquired source data and
$E=1+|b|+|\kappa_1|+|\kappa_2|$, all these polynomial degrees,
coefficient bit lengths and arithmetic costs are polynomial in
$s,L,E$. For example, monic reductions preserve polynomial coefficient
rings, an adjugate has matrix size $2s$, and the degrees and
heights of a power grow at most linearly in its numerical exponent
after charging the fixed matrix and reduction bounds. This statement
charges numerical $E$, not only its binary encoding length.

The actual completion family is

$$
 F_{z,t}(Y)=(Y+t)J_z(Y)+P_e(z,Y).
$$

At every integer $z\ge0$ and integer $t$, it has the same constant
term, unit resultants and component-degree properties as the original
source. Its required public-root progression is

$$
 t\equiv t_e:=-1-P_e(z,1)J_z(1)^{-1}\pmod N.
$$

The next section proves that this residue is independent of $z$.

## 3. An exact prefilter on the public square images

Every coefficient $C_i(z)$ is constant modulo $N$. The two supported
quotients in Section 1 are also constant modulo $N$. Hence $U_i$,
their multiplication matrices and their adjugate inverses are constant
modulo $N$. The same holds for the normalized $P_e$, $J_z$ and all
their polynomial norm and monic-division data. In particular $t_e$
is one fixed residue, since $J_z(1)=\prod_iR_i$ is a unit modulo $N$.

This invariance can be used before acquiring the integer lifts. In
$\mathbb Z/N\mathbb Z$, the supported denominators are the units

$$
 D_1=(R_2-R_1)\prod_{j\ge3}(R_j-R_1),\qquad
 D_2=-(R_2-R_1)\prod_{j\ge3}(R_j-R_2).
$$

Use these inverses and the literal supported formulas to construct
$P_e$ directly from the public $R_i$. Common-slot images need not
be distinct: no inverse of a common-slot difference is used. Adjugate
inversion remains valid over this composite ring because the relevant
determinants equal one.

Write

$$
 M_z(Z)=\prod_i(Z-C_i(z)),\qquad
 R(z,Z,t)=\mathrm{Res}_Y(F_{z,t},Y^2+ZY-1).
$$

The exact integer-polynomial identities from the
[affine selector](two-supported-component-degree.md) give

$$
 Q(z,Z,t)=\frac{R(z,Z,t)-1}{M_z(Z)},\qquad
 \mathrm{rem}_{M_z}Q=A^{(0)}(z,Z)+tA^{(1)}(z,Z).
$$

Both divisions are by monic polynomials, so they can also be executed
after reduction modulo $N$. Their exact quotient identities survive
even if $M_z$ has repeated factors in that ring. Put

$$
 \alpha_j(z)=[Z^j]A^{(1)}(z,Z),\qquad
 \beta_j(z)=[Z^j]A^{(0)}(z,Z)\qquad(3\le j<s).
$$

Every admitted reducible completion necessarily satisfies the public
residue vector condition

$$
                  \alpha_jt_e+\beta_j=0\pmod N
                  \qquad(3\le j<s).
$$

This vector depends only on the public images and the exponent label,
and is unchanged throughout the free CRT progression. If an entry is
nonzero modulo $N$, no offset can give a reducible completion in the
required progression. A proper gcd of such an entry with $N$ is
instead an immediate factor. These exact tests cost polynomial work
in $n,s,E$; they give no probability estimate for passing.

For a chosen slope that is a unit modulo $N$, the equivalent scalar
necessary condition is

$$
 \beta_jJ_z(1)-\alpha_j\bigl(J_z(1)+P_e(z,1)\bigr)
                         \equiv0\pmod N.
$$

Thus integer offset freedom can improve integrality or factorization
only after the unchanged residue obstruction has passed. It does not
make the candidate residue uniform.

## 4. A complete finite search when a compatibility minor is nonzero

Discard the two even diagonal labels already proved irreducible for
every integer completion parameter. For any other label, the exact
zero-slope classification implies that at every integer $z\ge0$ the
vector $(\alpha_j(z))_{3\le j<s}$ is nonzero.

The necessary affine equations are

$$
                       \alpha_j(z)t+\beta_j(z)=0.
$$

Acquire all their compatibility minors

$$
 E_{jk}(z)=\alpha_j(z)\beta_k(z)-\alpha_k(z)\beta_j(z).
$$

Suppose at least one is a nonzero polynomial. Compute the gcd $G(z)$
over $\mathbb Q[z]$ of the nonzero minors and take its primitive
integer representative. Every reducible offset is an integer root
of $G$. A nonzero constant gcd proves that there are none.

Otherwise factor $G$ over $\mathbb Q$, retain all its integer roots
$z\ge0$, and process each exactly. Evaluate the slope vector, choose
one nonzero slope, acquire $t=-\beta_j(z)/\alpha_j(z)$, and check
all affine equations. Require $t$ to be an integer in its prescribed
progression. Finally apply the exact norm-factor test or factor the
actual $F_{z,t}$, and perform the gcd and component-eligibility tests.
This list exhausts every reducible completion over the whole positive
CRT progression.

All polynomial degrees and coefficient bit lengths are polynomial
in the expanded input from Section 2. Rational polynomial factorization
and integer-root extraction therefore have polynomial bit cost. Root
bounds give polynomial bit length for every listed integer $z$, even
though its numerical value need not be polynomially bounded. Substituting
such a root into the polynomial data preserves polynomial output bit
length. The actual $t$ and all subsequent factor and real-root tests
also have polynomial bit cost. No integer factorization or numerical
offset scan is required.

If all minors vanish identically, the affine equations define a
rational candidate curve over $\mathbb Q(z)$. Choose a nonzero
polynomial slope $\alpha_j$ and write $t(z)=-\beta_j(z)/\alpha_j(z)$.
The finite roots of this chosen denominator are handled separately by
the original pointwise selector, using a different nonzero slope when
necessary. The identity case does not by itself acquire all integer
offsets on the remaining rational curve.

## 5. Additional finite equations from the exact norm test

The [quartic norm criterion](quartic-norm-admission.md) provides further
exact equations on that rational curve. Over $\mathbb Q(z)$, the
candidate has

$$
 R=1+A M_z+B M_z^2,\qquad \deg_ZA\le2,\qquad
 B=Z^2+\beta Z+\gamma.
$$

Here the symbols $A,B,\beta,\gamma$ are rational functions of the
offset where appropriate. Every accepted integer offset satisfies one
of four coefficient-equality types:

$$
 A=B+1,\quad A=-(B+1),\quad
 A=2Z+\beta,\quad A=-(2Z+\beta).
$$

For either linear type there is also the exact scalar requirement
$\beta^2-4\gamma=\ell^2>0$, with integral $\ell$ of the correct
parity. All these are conditions on the actually acquired norm data.

For each type, clear rational-function denominators in its coefficient
equalities. If any resulting polynomial is nonzero, their nonzero gcd
again gives a complete finite list of possible integer offsets for
that type. At these offsets perform the original integrality,
congruence, norm and component checks; denominator roots are already
handled separately. In particular the square-value requirement is
tested only at acquired candidates, rather than assumed to be cheap
to solve over an infinite parameter set.

If all equalities for a type vanish identically, record that explicit
identity branch. The constant-times-quadratic type still needs the
integer completion and component tests along the curve; the linear
type additionally retains its rational square-value condition.
No algorithm for all such integer specializations is asserted here.
Thus the procedure either acquires a complete finite list or identifies
the exact remaining identity branches, instead of hiding them in a
height cutoff.

## 6. Source law and the rate still required

All constructions, offset equations and selections use only public
data and independent public coins. The retained private roots keep
their original independent uniform four-root fibers conditional on
the complete public transcript. There is no new private-root direction
from choosing an offset.

For polynomial $s$ and numerical exponent cap, source acquisition and
every finite search above have polynomial expected whole work, including
failed source draws and rejected candidates. A finite branch's exact
success event is a proper factor, or an acquired offset whose candidate
is integral, lies in the required progression, passes the norm test,
and supplies an eligible full-root component. The latter is checked
using the actual factor values at one and their degrees and signatures.

No useful lower bound for this joint event has been proved. In
particular, varying the offset cannot repair a failed residue vector,
and polynomial output descriptions do not imply that the integer-root
list is nonempty. Identity branches are not counted as successful or
as completed finite searches. A whole expected $n^{O(\log^*n)}$
bound would still require the corresponding uniform conditional
admission estimate, or a new paid source that constructs the joint
event. This note supplies no recursive arithmetic reduction and makes
no positivity or signature-existence assertion for the natural common-
shift range.

All claims here are ordinary polynomial and source-law arguments. No
new Lean theorem, numerical observation or experiment is asserted.
