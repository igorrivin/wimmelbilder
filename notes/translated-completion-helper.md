# Acquiring translated helpers from two congruent shifts

There is a finite, polynomial-cost way to test an enlarged readout
event on the existing completion family. One explicit nonzero
polynomial acquires every pair of integer parameters for which both
$\alpha+j$ and $\alpha+j+N$ have full norm $1$ or $-1$.
Their ratio has public image one, without an extra congruence on the
completion parameter. Two independent helpers permit two real roots
in the full-degree field. The intrinsic translate $\alpha+t$ gives
a smaller complete menu as well. No nonempty family or useful
admission rate is asserted.

The later [real-root theorem](paired-helper-signature-profile.md)
excludes the two-helper field criterion on the natural complementary
labels for every $k\ge3$. The finite search below remains valid.
Its uses now include longer unit-shift stacks, other labels, and
directly measured smaller generated ranks. For interior labels,
the [integer range](paired-helper-integer-range.md) and
[quotient-discriminant lift](paired-helper-residue-condition.md)
give stronger necessary tests.

The polynomial quotient, explicit unit inverse and image-one
normalization are [Lean-checked](translated-helper-unit-formalization.md).
The eliminant, resultant prefilter, integer-root acquisition,
number-field interpretation, costs and useful-event probability
remain ordinary arguments or open estimates as specified below.

## 1. The exact unit equation

Use an acquired integral exponent label of the
[growing block family](growing-block-critical-path.md), with $s=2k$,
and its original normalization

$$
 H=\prod_i(Y^2+C_iY-1),\qquad J=YH,\qquad
 F_t=(Y+t)J+P_e,
 \qquad P_e\in\mathbb Z[Y],\quad\deg P_e\le2s,\quad P_e(0)=1.
$$

The degree is $D=2s+2$, the leading and constant coefficients of $F_t$
are one, and the modular-root condition is

$$
                  t\equiv-1-P_e(1)J(1)^{-1}\pmod N.
$$

For the natural complementary labels of the repaired interleaved
source, $F_t$ is irreducible for every integer $t$, including the
[two endpoints](interleaved-complementary-endpoints.md). Let $\alpha$
be its coordinate. The integral element $\beta=\alpha+t$ satisfies

$$
                 \mathrm{Norm}(\beta)=F_t(-t)=P_e(-t),
$$

since $D$ is even. An algebraic integer is a global unit exactly when
its absolute norm is one. Thus the equation

$$
                              P_e(-t)=1\quad\hbox{or}\quad P_e(-t)=-1
$$

is necessary and sufficient here, not a heuristic certificate.

The original parameter is meant throughout this note. In the convenient
endpoint formula for $r=s+1$, the coefficient of $YH$ is instead
$t+\sum_i C_i$; it must not be substituted in this norm identity.

## 2. The complete menu of two individually unit shifts

Use a new indeterminate $X$ for the shift, keeping $t$ for the
original completion parameter. Define

$$
 A(X)=X^2H(-X)+P_e(-X),\qquad B(X)=-XH(-X).
$$

Then $F_t(-j)=A(j)+tB(j)$. For each pair
$\epsilon,\eta\in\{1,-1\}$, acquire the integer polynomial

$$
 G_{\epsilon,\eta}(X)
   =(\epsilon-A(X))B(X+N)
        -(\eta-A(X+N))B(X).
$$

It is never the zero polynomial. Since $A(X)=-XB(X)+P_e(-X)$,
one has the exact identity

$$
 G_{\epsilon,\eta}
 =-NB(X)B(X+N)
 +(\epsilon-P_e(-X))B(X+N)
 -(\eta-P_e(-X-N))B(X).
$$

Equivalently, direct expansion gives

$$
 \begin{aligned}
 G_{\epsilon,\eta}(X)
 ={}&-NX(X+N)H(-X)H(-X-N)\\
 &+(P_e(-X)-\epsilon)(X+N)H(-X-N)\\
 &-(P_e(-X-N)-\eta)XH(-X).
 \end{aligned}
$$

The first term has exact degree $4s+2=2D-2$ and leading
coefficient $-N$. Each other term has degree at most $4s+1$.
Thus every $G_{\epsilon,\eta}$ has that exact degree and nonzero
leading coefficient. Equivalently, the two parameter ratios are
$X+O(X^{-1})$ and $X+N+O(X^{-1})$ at infinity, so their
difference cannot vanish identically.

Only the sign pair $(\epsilon,\eta)=(1,1)$ can survive here.
First, the two integer evaluations are congruent modulo $N$, so
opposite signs would force $N\mid2$. Second, $F_t(0)=1$ means
that an integer $j$ with $F_t(-j)=-1$ divides two. If both signs
were minus one, both $j$ and $j+N$ would be signed divisors of two.
Their difference has absolute value at most four, contrary to $N>4$.

Before factoring $G_{1,1}$, there is a cheaper necessary public
filter. Let $\bar t$ be the canonical residue of the completion
parameter prescribed by the modular-root condition, and acquire

$$
 \mathcal D_e=\mathrm{Res}_Y(F_{\bar t}(Y)-1,F'_{\bar t}(Y)).
$$

Every surviving pair must satisfy $N\mid\mathcal D_e$. Indeed,
the integer Taylor identity gives

$$
 F_t(-j-N)-F_t(-j)=-N F'_t(-j)+N^2K
$$

for an integer $K$. If both evaluations are one, then
$F'_t(-j)\equiv0\pmod N$, while $F_t(-j)-1=0$ exactly.
Thus $F_t-1$ and $F'_t$ have the common linear factor $Y+j$
over $\mathbb Z/N\mathbb Z$, and their resultant is zero modulo
$N$. This argument works over the composite ring; it does not
assume it is a field. Finally $t\equiv\bar t\pmod N$ makes
the coefficient lists, derivatives and resultant residues agree.

Compute $\gcd(\mathcal D_e,N)$ once per exponent label. A gcd
of one certifies that its paired menu is empty; a proper gcd returns
a factor; a gcd equal to $N$ retains the menu. One exact Sylvester
determinant and gcd have polynomial bit cost in the expanded input.
The retained case is only a necessary test: it supplies neither
an integer parameter pair nor a useful helper or field, and no
frequency estimate for any of the three gcd outcomes is asserted.

Thus factor only $G_{1,1}$ over $\mathbb Q$ and retain all its
integer roots $j$. For each root solve

$$
A(j)+tB(j)=1,\qquad
 A(j+N)+tB(j+N)=1.
$$

At least one coefficient of $t$ is nonzero. Indeed an integer root
of $Y^2+C_iY-1$ would be $1$ or $-1$, and substitution gives
$C_i$ or $-C_i$, not zero. Therefore $H$ has no integer roots,
$B(j)=0$ only when $j=0$, and $B(j+N)=0$ only when $j=-N$.
These cases are disjoint. Use a nonzero coefficient to acquire the
unique rational $t$, then test both displayed equations literally.
At $j=0$ the first equation is automatic; at $j=-N$ the second
is automatic. No division by zero or unbounded family is hidden
in these cases.

Retain $t$ only when it is an integer and satisfies the original
modular-root congruence. This list exhausts all integer pairs $(t,j)$
with the two full-polynomial evaluations equal to signs. It has at
most $4s+2$ entries before duplicate removal. Polynomial
factorization, exact division, root heights and the translation by
$N$ all have polynomial bit cost in the expanded input.

In an irreducible retained field, both $\alpha+j$ and
$\alpha+j+N$ are global units. The acquired helper

$$
                       V_2=\frac{\alpha+j}{\alpha+j+N}
$$

has norm and public image one, since both shifts have norm one
and specialize to $1+j$.
That image is automatically a unit: the integral unit inverse
specializes to its inverse. There is no additional congruence on
$t$ or unknown modular root to acquire. Inverses and the ratio are
acquired in polynomial work from the explicit polynomial field;
the sign-valued norm certificate also gives integral polynomial inverses
by division of $F_t(Y)-F_t(-j)$ by $Y+j$.

Measure the independence of $\alpha,V_2$ and apply the rank and
signature tests in Section 3. The completeness assertion concerns
the two individual full norms being signs. It does not exhaust
ratios that happen to be units while their two factors are not
units. For arbitrary reducible completions it also does not exhaust
units confined to one selected component: the full-norm condition
is sufficient in every component but need not be necessary there.

## 3. The intrinsic subfamily, rank tests and costs

For a nonconstant $P_e$, factor the two integer polynomials
$P_e(-T)-1$ and $P_e(-T)+1$ over $\mathbb Q$. Retain all their integer
roots. There are at most $4s$ distinct candidates in total. Exact
rational factorization and integer-root tests are polynomial in the
expanded polynomial degree and coefficient bit length; Cauchy's root
bound also gives polynomial bit length for every output parameter.
This is an unbounded integer-parameter acquisition, without an integer
scan or an auxiliary integer-factorization oracle.

At each candidate:

1. Test the original modular-root congruence above.
2. Retain $t\equiv0$ or $t\equiv-2\pmod N$.
3. In the first case take the helper $V_2=\alpha+t$; in the second
   take $V_2=(\alpha+t)^2$. Its public image is one in both cases.
4. Acquire the actual free rank of $\alpha,V_2$ using the existing
   exact relation algorithm. Require rank two for the new two-helper
   branch; a duplicate or dependent helper does not raise the rank
   allowance.
5. Count the real roots of $F_t$ exactly by Sturm's method, and retain
   the field-profile branch when that count is at most two. One may
   alternatively test the actual generated rank of all supplied units,
   as in the existing readout theorem.

The coordinate $\alpha$ is already a non-torsion global unit. Indeed,
if it were a root of unity, every conjugate $\zeta$ would satisfy
$|\zeta^2+C_i\zeta-1|\ge C_i\ge2$, contradicting the absolute norm
one of that seed unit. This does not prove independence of the second
helper; Step 4 is essential.

For two independent helpers, the
[several-helper readout](several-kernel-unit-readout.md) requires
generated free rank at most $s+1$. If $r_{\mathbb R}$ is the real-root
count, the full field has unit rank

$$
             r_{\mathbb R}+(D-r_{\mathbb R})/2-1
                        =s+r_{\mathbb R}/2.
$$

Thus $r_{\mathbb R}\le2$ is a sufficient certificate. The new
helper supplies no new private seed. All choices, root tests and rank
tests use only public data and public coins, so the original independent
private-root fibers survive.

For a numerical exponent cap $E$, the existing signed block compiler
and its $O((2E+1)^2)$ label menu give polynomial expanded work in
$n,k,E$ for both finite searches. If labels beyond the irreducible
natural complementary family are included, acquire an irreducibility
check before using the full-field necessary-and-sufficient unit
statement or its signature formula. Alternatively use the existing
component-extraction rule, with the component-only completeness
limitation stated above.

The intrinsic helpers have degree at most two in $\alpha$; the
two-shift ratio is acquired by polynomial field inversion. All have
polynomial expanded coefficient bit length, so their house bounds
are paid and the fixed-two-helper readout remains polynomial. All
source retries and rejected candidates remain charged.

## 4. Exact pruning of the intrinsic subfamily

The natural complementary exponents are nonnegative, and one block
has common exponent $0\le e_B\le k$. This already removes the
norm-minus-one branch of the menu.

Since $P_e(0)=1$, an integer root of $P_e(-T)+1$ must divide two.
Under $t\equiv0$ or $-2\pmod N$, with $N>4$, only $t=-2$ could
survive. But then $F_t(2)=-1$. The integral divisibility

$$
             \prod_{i\in B}(Y^2+C_iY-1)\mid F_t(Y)-Y^{2e_B}
$$

would imply

$$
             \prod_{i\in B}(3+2C_i)\mid 2^{2e_B}+1.
$$

Its left side is at least $7^k$, whereas its right side is at most
$4^k+1$. This is impossible for $k\ge3$.

For an interior label $1\le r\le s-1$, the low-block exponent
satisfies $1\le e_B\le k$. If $a=-t\ge2$ and $F_t(a)=1$, the
same divisibility is impossible, since

$$
 \prod_{i\in B}(a^2+C_i a-1)>a^{2k}
                         >a^{2e_B}-1>0.
$$

The case $t=-1$ contradicts the modular root at one. At $t=0$ the
second helper is the coordinate itself. Thus every genuinely new
interior candidate has

$$
                              t>0,\qquad P_e(-t)=1.
$$

There is also a literal integer-divisibility filter. For those labels,
the normalized representative is

$$
 P_e=H+Y^{s+1}(Y^r+R_r(Y^{-1}-Y)),
$$

or its exchanged-label counterpart. Its second term has no linear
coefficient, so $P_e'(0)=-\sum_i C_i$. Every nonzero integer root of
$P_e(Y)-1$ therefore divides $\sum_i C_i$. In particular,

$$
                         t\mid\sum_i C_i.
$$

No factorization of this integer sum is needed: the polynomial-root
algorithm already acquires all candidates. The $t\equiv0\pmod N$
subcase additionally requires $N\mid\sum_i C_i$. These are exact
restrictions, not a claim that the remaining candidates occur often.

The case $P_e\equiv1$ is recognizable before factorization. In this
source it occurs only when both exponents are zero, because the positive
quadratic roots lie strictly between zero and one. It is outside the
natural complementary menu and is not silently included in the finite
root count above.

## 5. What remains to construct

The original one-helper nonnegative profile and this two-helper profile
are different events. The present operation completely acquires the
two specified translated-unit menus, including all failures, but does
not prove that any retained parameter has two independent helpers
and at most two real roots. Nor does it prove a lower bound on the
frequency of such a model among fresh public source batches.

No nontrivial symbolic source family meeting those joint conditions is
currently acquired. The primary exact target is an integer root of
$G_{1,1}$ whose uniquely recovered integer
completion parameter satisfies the original root congruence, and whose
two measured helper classes and actual field profile or generated rank
pass. The intrinsic menu is an additional finite subfamily, with the
explicit pruning above. A uniform history-conditional useful
probability, together with the already charged complete-trial work,
is still required for any improved whole factoring exponent.
