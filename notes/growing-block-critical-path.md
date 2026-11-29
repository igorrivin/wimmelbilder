# A complete finite admission trial for the growing block source

The [growing block source](growing-block-square-source.md) acquires
arbitrarily many independent private square-root directions and a
dense integral exponent direction in polynomial expected work. Its
exponent family has two parameters; this does not reduce its $2k$
independent seed directions to two.

For balanced blocks of size $k\ge4$, the actual common-plus-block
family also has a complete finite selector for every reducible integer
completion: each exponent label has at most one candidate parameter.
The two exceptional labels are irreducible. Repeated factors are
allowed and useful here; the earlier sparse-source squarefreeness
theorem is not imported. This gives a paid arithmetic trial whose
remaining unknown is its useful admission rate.

## 1. The acquired input and the three different ranks

Put $s=2k$, where $k\ge4$. The source supplies distinct positive
integer coefficients $C_1,\ldots,C_s$, divided into two blocks
$A,B$ of size $k$, and an actual integral polynomial $W$ with

$$
 W(y_i)=y_i^2\quad(i\in A),\qquad W(y_i)=1\quad(i\in B),
 \qquad y_i^2+C_i y_i-1=0.
$$

The coefficients have polynomial bit length in $n,k$, all $C_i$
are units modulo the semiprime $N$, and their retained private roots
are independent uniform members of the $4^s$ joint root fiber,
conditional on the full public transcript. The source's public gates
and every failed batch are included in its polynomial expected cost.

Let $H=\prod_i(Y^2+C_iY-1)$. In the integral order
$\mathbb Z[Y]/H$, both $Y^2$ and $W$ are acquired units. Thus
for supplied signed integers $b,\tau$ the exponent vector

$$
                         e=b\mathbf1+\tau\mathbf1_A
$$

has an acquired integral representative. Its expansion cost is
polynomial in the numerical exponents. Normalize that representative
at zero to one by adding an integer multiple of $H$, and denote the
result by $P_e$, of degree at most $2s$. Put $J=YH$ and

$$
                    F_{e,t}=(Y+t)J+P_e.
$$

Every integer $t$ gives a monic integer polynomial of degree
$D=2s+2$, with constant term one and the literal remainders
$F_{e,t}(y_i)=y_i^{2e_i}$. Its public root at one is acquired by

$$
                 t\equiv t_e=-1-P_e(1)J(1)^{-1}\pmod N,
 \qquad J(1)=\prod_i C_i.
$$

There are three distinct quantities here. The acquired exponent
parameterization has rank two. The source has $s$ independent private
seed directions. A selected number field currently has one supplied
helper unit, its coordinate $\alpha$, which specializes to one.
No additional helper or relation direction is obtained merely by
having two exponent parameters.

## 2. The component-degree argument permits repeated factors

For every irreducible monic integer factor $f$ of $F_{e,t}$,
$f(0)=\pm1$. The prescribed remainders give
$\mathrm{Res}(F_{e,t},Y^2+C_iY-1)=1$, so each component
resultant is $\pm1$. Write

$$
 R_f(Z)=\mathrm{Res}_Y(f(Y),Y^2+ZY-1).
$$

Its exact degree is $d=\deg f$ and its leading coefficient is
$(-1)^df(0)$. The integer values $R_f(C_i)$ all have one common
sign. Indeed the extreme coefficients differ by at least $s-1>4$,
so their signs cannot differ, since their input difference would
otherwise divide two. Every other input is more than two from at
least one extreme and has the same sign.

Consequently $R_f-\epsilon$ has $s$ distinct zeros, so $d\ge s$.
Since $3s>D$, every reducible completion has exactly two irreducible
factors counted with multiplicity. Their degrees are $(s,s+2)$ or
$(s+1,s+1)$. The latter case may be a whole square $f^2$.

Put $M(Z)=\prod_i(Z-C_i)$. The two factor norms have the form

$$
                  R_f=\epsilon+MU,\qquad R_g=\epsilon+MV,
                  \qquad\deg U+\deg V=2.
$$

This remains true when $f=g$. In particular reducibility forces the
remainder modulo $M$ of $(R_F-1)/M$ to have degree at most two.
The former two-supported source's squarefreeness and nonzero-quartic-
square criterion do not automatically extend to this dense family.
Actual rational polynomial factorization handles both cases below.

## 3. At most one completion candidate per nonexceptional label

The literal quadratic norm gives

$$
 [t^2]R_F=(-1)^{s+1}M^2.
$$

Hence monic integer division acquires the actual affine remainder

$$
 \mathrm{rem}_{M}\frac{R_F-1}{M}
                         =A^{(0)}(Z)+tA^{(1)}(Z),
 \qquad\deg A^{(0)},\deg A^{(1)}<s.
$$

Every reducible parameter satisfies all equations

$$
 [Z^j]A^{(1)}\,t+[Z^j]A^{(0)}=0\qquad(3\le j<s).
$$

A nonzero slope fixes at most one rational $t$. All remaining
equations, its integrality and its residue $t_e$ are exact tests.

The zero-slope classification is still complete for this new family.
Define $T_r(Z)=y^r+\bar y^r$, where $y\bar y=-1$ are the
two quadratic roots. The actual slope satisfies

$$
                  A^{(1)}(C_i)=T_{s+1-2e_i}(C_i),
$$

because $s$ is even. The trace identities are
$T_0=2$, $T_1=-Z$, $T_{r+2}=-ZT_{r+1}+T_r$ and
$T_{-r}=(-1)^rT_r$. For positive $r$,
$(-1)^rT_r$ has nonnegative coefficients and leading coefficient
one. Thus for $|r|\ge3$, the third derivative of $T_r$ has a
fixed nonzero sign on the positive real line.

Suppose all coefficients of $A^{(1)}$ above degree two vanish.
On the $k\ge4$ common-block inputs it agrees with
$T_r$, where $r=s+1-2b$. Three applications of Rolle's theorem
force $|r|\le2$. Since $s$ is even, $r$ is odd, hence $r=\pm1$.
Those common inputs determine $A^{(1)}=T_r$ as polynomials.

For a fixed positive $C$, the odd traces have distinct signs for
opposite indices and strictly increasing absolute values with the
positive odd index magnitude. This follows by writing the two roots
as $\lambda^{-1},-\lambda$, with $\lambda>1$. Therefore equality
at any input in block $A$ forces
$s+1-2(b+\tau)=r$, so $\tau=0$.

Exactly two labels have zero high slope:

$$
                       (b,\tau)=(s/2,0),\quad((s+2)/2,0).
$$

Both are irreducible for every integer completion parameter. For the
first, the actual completion is
$Y^s+H(Y^2+tY+1)$ and its norm is

$$
 R_F=1+(Z^2-Zt+4)M+(Z^2+4-t^2)M^2.
$$

Reducibility would give
$\epsilon(U+V)=Z^2-Zt+4$ and $UV=Z^2+4-t^2$.
The degree-two sum forces one factor quotient to be a constant
$\delta=\pm1$, and the other to be
$\delta(Z^2+4-t^2)$. Leading coefficients give
$\epsilon\delta=1$, linear coefficients give $t=0$, and constants
would give $5=4$. The second label reciprocates to the first with
parameter $-t$, preserving reducibility. This proof allows repeated
factors and makes no signature assumption.

Thus all reducible integer completions in the required progression
are acquired by discarding these two labels and checking the one
possible rational parameter for every other label.

## 4. The paid trial and its exact readout event

For a numerical cap $E$, enumerate $|b|,|\tau|\le E$. There are
$(2E+1)^2$ labels. Interpolants, norms, affine equations and candidate
heights have polynomial size in $n,k,E$. At each surviving integer
candidate factor the actual $F$ over $\mathbb Q$, retaining
multiplicities. Test each $\gcd(f(1),N)$. A proper gcd returns a
factor. If none does, some component has $N\mid f(1)$, because
$N\mid F(1)$ and all other gcds would otherwise be one.

In a selected full-root component, every $k_{C_i}(\alpha)$ is an
actual global unit and specializes to its original public square.
The coordinate $\alpha$ is a global unit specializing to one.
It is non-torsion: if it were a root of unity, each conjugate $\zeta$
would satisfy

$$
 |k_{C_i}(\zeta)|=|C_i+\zeta-\zeta^{-1}|\ge C_i\ge2,
$$

contradicting the absolute norm one of that seed unit.

The existing [one-helper readout](kernel-unit-rank-readout.md) applies
whenever the actual supplied unit group generated by these $s$ seed
units and $\alpha$ has free rank at most $s$. Its exact relations and
rank are acquired by the existing polynomial relation algorithm.
The field condition $d+r\le2s+2$ is a sufficient certificate for
that rank bound, not a necessary one. One may accept a full-root
component either by this field bound or by the directly acquired
supplied-group rank. These tests are applied at the acquired candidate;
the selector does not exhaust all possible generated-rank admissions
at arbitrary irreducible parameters.

Every component of degree at most $s+1$ automatically satisfies the
field bound. Degree $s+2$ fails it only when totally real. In
particular a successful whole-square completion $F=f^2$ supplies a
degree-$s+1$ component and is useful regardless of its signature.
An additional already paid branch is the
[closed nonnegative-parameter interval](no-real-completion-interval.md)
for each label: every component of a nonnegative completion satisfies
the same field bound. Its exact progression test can detect and
acquire such an admission without inspecting every integer parameter.

All selections use public images and public coins, so the new source's
independent private fibers survive. Source failures, every exponent
expansion, rejected affine candidate, factorization and rank test are
charged. For polynomial $k,E$, this complete trial has polynomial
history-conditional expected work. The readout's bounded-key pooling
also remains polynomial under the common degree and coefficient-height
caps supplied by these actual outputs.

What is missing is a uniform history-conditional lower bound for a
proper factor or an accepted model in this acquired family. A bound
$\rho(n)\ge n^{-O(\log^*n)}$ would give the corresponding whole
expected-work bound after the paid readout. Neither the constant
success probability of constructing the block source nor its two
exponent parameters supplies that model-admission estimate.

## 5. A concrete useful-square subevent

There is a finite sufficient subevent that needs no signature theorem.
For supplied signed $b,v$, acquire the unique representative

$$
                  K_{b,v}=\mathrm{rem}_{H}(Y^bW^v),
                  \qquad\deg K_{b,v}<2s.
$$

Here $Y$ itself is an integral unit since $H(0)=1$. Check that
$1\le\deg K_{b,v}\le s+1$, its leading coefficient is $\pm1$,
its constant term is $\pm1$, and $K_{b,v}(1)=0\pmod N$.
Normalize its leading sign. The actual quadratic norm of its
remainder is $(-1)^b$, so all its seed resultants are units.
Factoring $K_{b,v}$ and testing component values at one therefore
returns a proper factor or a full-root component of degree at most
$s+1$. That field has unit rank at most $s$, and its coordinate
helper is non-torsion by the same unit-circle norm argument.
It is a useful readout input regardless of signature.

If the acquired degree is exactly $s+1$, there is also a literal
whole-square completion $F=K_{b,v}^2$ with exponent label

$$
                           e=b\mathbf1+2v\mathbf1_A.
$$

It is an actual member of the preceding completion pencil: $F-P_e$
is divisible by $H$, and both polynomials have constant one, so it
is divisible by $J=YH$; its monic quotient has degree one.
The component-degree argument also shows that every factor of a
passing $K_{b,v}$ has degree at least $s$. Thus the possible degrees
are actually $s$ or $s+1$, and $K_{b,v}$ is irreducible. The
degree-$s$ case is used directly; it is not asserted to produce a
full-degree member of the preceding completion pencil.

This is a separate optional bounded menu with $|b|,|v|\le E$,
containing $(2E+1)^2$ pairs. In its square-completion case the block
increment is $2v$, so that label lies within increment cap $2E$,
not necessarily $E$. All displayed tests and factorizations have
polynomial expanded cost in $n,k,E$.

This identifies an exact sufficient construction target, not a source
rate: the low-degree, leading-coefficient, constant and modular-value
conditions have not been forced or shown frequent. A sign-normalized
representative need not pass any of them. Other signs in the quadratic
slots are not exhausted by this particular sufficient subfamily.

## 6. Why the old linear split certificate cannot grow

For completeness, suppose monic integer polynomials $P,Q$ of the same
degree $k$ split completely into integer linear factors and satisfy
$P-Q=\epsilon X$, $\epsilon=\pm1$. Then $k\le3$.
Here is a self-contained proof, without a polynomial-abc theorem.

Certainly $k\ge2$. Modulo two, if the common constant term were one,
every root would be one, forcing $P=Q=(X+1)^k$. Hence both constants
are zero. At $X=1$ exactly one polynomial vanishes, so the other is
$X^k$. The zero multiplicity of their difference is one; consequently
the first is $X(X+1)^{k-1}$. With $m=k-1$ this gives

$$
                         (X+1)^m+X^m=1\quad\text{over }\mathbb F_2.
$$

Write $m=2^a u$ with $u$ odd. Frobenius injectivity reduces the
identity to $(X+1)^u+X^u=1$. If $u>1$, its coefficient of
$X^{u-1}$ is one, a contradiction. Thus $m$ is a power of two.

Now reduce modulo three. If the common constant is nonzero, $P,Q$
are coprime and their roots lie in the two nonzero residue classes.
The nonzero polynomial

$$
                P'Q-PQ'=\epsilon(P-XP')
$$

has degree at most $k$; it is nonzero because its constant is
$\epsilon P(0)\ne0$. Each root multiplicity minus one from $P$
and $Q$ divides this polynomial. Their root sets are disjoint, so
its degree is at least $2k-r$, where $r\le2$ counts their distinct
roots. Hence $2k-r\le k$ and $k\le2$.

If the common constant is zero, their gcd is exactly $X$, since
their difference has zero multiplicity one. Put $A=P/X$, $B=Q/X$.
They are coprime split monic polynomials of degree $m=k-1$, with
$A-B=\epsilon$. Their equal derivative is nonzero: $m$ is a power
of two, so its leading coefficient does not vanish in characteristic
three. Every root multiplicity minus one from both $A$ and $B$
divides that derivative. If $r\le3$ counts their distinct roots,

$$
                          2m-r\le\deg A'\le m-1.
$$

Therefore $m\le2$ and $k\le3$. The multiplicity divisibilities
used here hold even when a multiplicity vanishes in the characteristic:
differentiation then increases the vanishing order, which only
strengthens the inequality.

The growing source escapes precisely by replacing $P-Q=\pm X$
with the general ideal membership $X\in(P_A,P_B)$, acquired by its
star CRT and integer Sylvester certificate. It also need not impose
equal block constant products, so it does not consume the rectangle's
known product-root direction.

## 7. Additional cuts are a separate source operation

One balanced block already changes $k$ of the $s=2k$ slots. The
[sparse-pattern restriction](sparse-exponent-irreducibility.md) does
not exclude it merely because two parameters describe it: its
support parameter is $h=k$, not the rank two of its exponent family.
No theorem here says that more cut directions are necessary before
this family can admit a useful component.

Nor does the current source automatically supply several partitions.
Its row/column construction controls the cross differences of its
chosen bipartite cut. A different cut generally introduces previously
uncontrolled within-block differences. Each new partition requires its
own verified integral ideal certificate and the same public source
law. Those certificates can be tested and acquired by polynomial
linear algebra once the coefficients are given, but their simultaneous
existence or a source that forces them is not established here.

The immediate arithmetic target is therefore the admission event of
Section 4, with the useful-square construction of Section 5 as a
concrete sufficient subevent. All new claims in this note are ordinary
proofs. No new Lean theorem, numerical experiment, recursive active-size
reduction or complete factoring rate is asserted.

The first two central complementary patterns are now
[excluded for the field-rank test](central-block-label-exclusion.md):
$e_A=k+1,e_B=k$ and its exchange give irreducible completions
with real roots for every completion parameter. This does not
exclude proper-factor exits or the stronger actual generated-rank
test. The paid trial remains as stated; a useful signature-based
rate must come from its other labels.
