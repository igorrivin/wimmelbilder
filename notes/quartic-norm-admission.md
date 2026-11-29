# An exact quartic norm test for the acquired completion candidate

For the actual two-supported source with even $s\ge6$, reducibility
of its acquired affine candidate is equivalent to a polynomial-square
test of degree at most four. When the test succeeds, a polynomial gcd
extracts both irreducible factors. No rational polynomial factorization
of the completed polynomial is needed for this step.

This gives a complete public algebraic description of the candidate's
reducibility event. It does not show that the event occurs often, that
the candidate has the required residue, or that its full-root component
meets the readout criterion. In particular, the constant degree of the
last square test is not a probability estimate.

The later [sparse-pattern theorem](sparse-exponent-irreducibility.md)
proves that this actual source has no reducible completion when
$s\ge25+4d$, where $d=\max(0,-b,b-s-1)$ and $s$ is even.
In particular the whole natural window is excluded for $s\ge26$.
The test below remains exact; a positive-rate target must use a range
or pattern outside that exclusion.

## 1. Actual source input and the low-degree remainder

Use the [two-supported source](two-supported-exponent-source.md) and
the [complete even-source selector](two-supported-component-degree.md).
Thus $s\ge6$ is even, the $C_i$ are the actual distinct integer lifts,
and every pair has $|C_i-C_j|>2$. Write

$$
 k_i(Y)=Y^2+C_iY-1,\qquad H=\prod_i k_i,\qquad J=YH,
 \qquad F_t=(Y+t)J+P,\qquad D=2s+2.
$$

The integral monic $F_t$ has constant term one and remainders
$F_t(y_i)=y_i^{2e_i}$ in all quadratic slots. The exponent vector
is the acquired common-plus-two-exceptions pattern, with signed
exponents allowed. Consequently every $F_t$ with integer $t$ is
squarefree and every irreducible factor has degree at least $s$.
A reducible $F_t$ has exactly two factors, of degrees $(s,s+2)$
or $(s+1,s+1)$.

Set

$$
 M(Z)=\prod_i(Z-C_i),\qquad
 R_t(Z)=\mathrm{Res}_Y(F_t(Y),Y^2+ZY-1).
$$

This norm polynomial is monic of degree $D$. At an integer
candidate passing the necessary affine equations, exact monic division
gives

$$
                R_t=1+A M+B M^2,\qquad
                \deg A\le2,\qquad
                B\in\mathbb Z[Z]\text{ monic of degree two}.
$$

The degree and leading coefficient of $B$ follow from those of
$R_t$ and $M$. The coefficient data are acquired from the actual
norm, rather than chosen independently. A tuple whose affine equations
are inconsistent has already been rejected. For even $s$, the two
zero-slope diagonal pencils are already proved irreducible.

## 2. The norm polynomial is squarefree too

For a polynomial $f$ with nonzero constant term define
$f^\#(Y)=Y^{\deg f}f(-1/Y)$. For a monic factor of $F_t$,
$f(0)=\pm1$, so $f(0)f^\#$ is its monic reciprocal. This is
an involution on the irreducible factors with unit constant term.

First, the whole $F_t$ cannot equal $F_t^\#$. At a positive
quadratic root $0<y_i<1$, that equality would give

$$
                       y_i^{2e_i}=y_i^{D-2e_i},
                       \qquad 2e_i=s+1.
$$

The last equality is impossible for even $s$. This argument works
for all signed integer exponents and does not use a signature premise.

Next, a proper irreducible factor $f$ cannot be fixed by monic
reciprocity. Such a factor has degree $d\le s+2$. If $\alpha$
is its root, reciprocity gives the nontrivial conjugation
$\alpha\mapsto-\alpha^{-1}$. It is nontrivial because a fixed
root would satisfy $\alpha^2=-1$, contrary to $d\ge s\ge6$.
Put $z=\alpha^{-1}-\alpha$. Since $\alpha$ is an algebraic unit,
$z$ is an algebraic integer. The equation
$\alpha^2+z\alpha-1=0$ and this conjugation show that
$[\mathbb Q(\alpha):\mathbb Q(z)]=2$.

If $m_z\in\mathbb Z[Z]$ is the monic minimal polynomial of $z$,
then the actual norm polynomial of $f$ is $\pm m_z^2$, with
$\deg m_z=d/2$. Its values at all $C_i$ are $\pm1$, forcing
$m_z(C_i)=\pm1$. Integer-polynomial difference divisibility and
the gaps greater than two force one common sign at all $s$ inputs.
Hence $\deg m_z\ge s$, contrary to
$d/2\le(s+2)/2<s$.

If two distinct reciprocal factors were both present, they would
exhaust the at-most-two factors of $F_t$. Their product would make
$F_t^\#=F_t$, already excluded. These cases prove

$$
                             \gcd(F_t,F_t^\#)=1.
$$

Finally, for every complex root $\alpha$ of $F_t$ the corresponding
root of $R_t$ is $z=\alpha^{-1}-\alpha$. Two distinct roots have
the same $z$ exactly when they are $\alpha$ and $-\alpha^{-1}$.
The established gcd excludes that collision. Since $F_t$ is
squarefree, so is $R_t$.

This proof separates a proper self-reciprocal factor from the whole
polynomial; the bound $d/2<s$ is used only in the proper-factor case.

## 3. Reducibility is exactly a nonzero polynomial square

Define the explicitly acquired polynomial

$$
                              \Delta=A^2-4B,
                              \qquad \deg\Delta\le4.
$$

Then

$$
 F_t\text{ is reducible over }\mathbb Q
 \quad\Longleftrightarrow\quad
 \Delta\text{ is a nonzero square in }\mathbb Z[Z].
$$

For necessity, the two actual factors have norm polynomials
$\epsilon+M U$ and $\epsilon+M V$, for one common sign
$\epsilon\in\{1,-1\}$. The component-degree argument gives
$\deg U+\deg V=2$. Comparing the exact division by $M$ yields
$A=\epsilon(U+V)$ and $B=UV$. Therefore
$\Delta=(U-V)^2$. It is nonzero because $R_t$ is squarefree.

Conversely, suppose $\Delta=D_0^2\ne0$ with $D_0\in\mathbb Z[Z]$.
Reduction modulo two gives $A^2=D_0^2$ in the integral domain
$\mathbb F_2[Z]$, so $A\equiv D_0\pmod2$. Thus the polynomials

$$
 U=\frac{A+D_0}{2},\qquad V=\frac{A-D_0}{2},\qquad
 W_1=1+MU,\qquad W_2=1+MV
$$

are integral, with $U+V=A$, $UV=B$, and $R_t=W_1W_2$.
Both $U,V$ are nonzero and their degrees sum to two. Hence both
$W_1,W_2$ are nonconstant. They are coprime because $R_t$ is
squarefree.

Let $d_1=\deg W_1$, and form the literal integer polynomial

$$
                  L_1(Y)=Y^{d_1}W_1(Y^{-1}-Y).
$$

All negative powers cancel. For a root $\alpha$ of $F_t$,
$L_1(\alpha)=0$ exactly when
$W_1(\alpha^{-1}-\alpha)=0$. The root map is a bijection onto
the roots of the squarefree $R_t$, and both coprime norm factors
have roots. Consequently

$$
                             f=\gcd(F_t,L_1)
$$

is a proper nonconstant monic integer factor. Its degree is exactly
$d_1=s+\deg U$. It is irreducible: its degree is at most $s+2<2s$,
whereas two irreducible components would already have degree at least
$2s$. The quotient $F_t/f$ is the other irreducible factor.

The zero-discriminant case cannot occur in this actual low-degree
representation. If $\Delta=0$, the same reduction modulo two
makes $A/2$ integral and
$R_t=(1+(A/2)M)^2$, contradicting its squarefreeness. It is
nevertheless harmless for an implementation to reject that case.

## 4. The two explicit scalar and quadratic tests

Write $B=Z^2+\beta Z+\gamma$. The square condition can be tested
without a variable-degree factorization algorithm. Since $UV=B$,
the leading coefficients of $U,V$ are the same sign $\delta=\pm1$.
Their degrees are either $(0,2)$ or $(1,1)$.

In the first case the constant factor is $\delta$, the other is
$\delta B$, and the exact criterion is

$$
                                  A=\pm(B+1).
$$

It automatically gives $\Delta=(B-1)^2\ne0$.

In the second case, the exact criterion is

$$
 A=\pm(2Z+\beta),\qquad
 \beta^2-4\gamma=\ell^2>0,\qquad
 \ell\equiv\beta\pmod2
$$

for an integer $\ell$. Equivalently, $A$ is linear with leading
coefficient $\pm2$ and $\Delta$ is a positive integer square
constant, with the displayed parity. The parity also follows from
the discriminant identity modulo four, but can be checked explicitly.
These two cases exhaust all possibilities and supply $U,V$ directly.
Integer square root, coefficient comparisons and parity checks have
polynomial bit cost.

## 5. Complete cost, readout and the unresolved rate

The existing selector acquires at most one rational candidate per
signed triple. Check its integrality and required residue first.
The present operation then acquires $A,B$, performs the degree-at-most-four
square test, and, on success, takes one polynomial gcd and one exact
division. All coefficient bit lengths and degrees are polynomial in
the expanded source data. Across bounded triples the work remains
polynomial in $n,s,E_*$, including expected source work and every
failed candidate. No integer factorization, large polynomial-factor
allocation, or modular square-root oracle is introduced.

Evaluate both acquired factors at the public root one modulo $N$.
A proper gcd with $N$ returns a factor. Otherwise use the actual
full-root component only when it meets $d+r\le2s+2$. Degrees
at most $s+1$ meet this automatically; degree $s+2$ does so unless
it is totally real. Exact real-root counting completes that test.
The coordinate helper is non-torsion in every component by the
source's unit-norm argument, so the existing one-helper readout
applies to every accepted component.

Every choice uses public data only. The source's full conditional
private-root fibers therefore remain available to the final readout.
The exact admission event is now a proper-factor exit, or a candidate
which is integral, has the prescribed residue, passes one of the two
norm tests, and supplies an eligible full-root component. A useful
history-conditional lower bound for that event is still missing.

For polynomial $s,E_*$, a rate $n^{-O(\log^*n)}$ would imply the
corresponding expected whole-work bound through the paid readout.
The quartic test does not imply such a rate: its coefficients depend
on the same acquired source and candidate, and are not independent
random coefficients. No recursive exponent transformation is supplied.
All new norm, reciprocal and gcd-lifting claims here are ordinary
proofs; no new Lean or numerical claim is made.
