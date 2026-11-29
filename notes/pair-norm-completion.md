# Polynomial norm certificates for one pair

The single-pair elliptic model gives an explicit sufficient construction
problem: produce rational polynomials whose norm is twice the defining
polynomial. This note reduces that problem to two literal polynomial
equations and records its degree and modular constraints. These are
ordinary algebraic statements. They neither acquire a successful
certificate nor estimate its frequency under the public square source.

The [finite Lean companion](norm-certificate-readout-formalization.md)
checks the derivative and explicit denominator inverse in Section 5,
including a weighted norm and a polynomial cofactor. The norm
construction, its degree restrictions and source statements remain
ordinary.

## 1. The source and the strict norm ansatz

Use the [reference-power source](reference-power-gate.md), including its
controlled coefficient-lift variants. Thus $N$ and $t$ are odd,
$s\ge3$ is odd, $r\in\{1,2\}$, and the distinct positive coefficients
$C_i$ are multiples of four. Put

$$
 L=Y+N,\qquad q_i=Y^2+C_iY-1,\qquad
 F=2+L^{2r}\left(\prod_iq_i\right)(Y+t),\qquad
 d=2s+2r+1.
$$

The acquired $F$ is monic and irreducible, $F(1)=0$ modulo $N$, and
$F'(1)$ is a unit modulo $N$. Fix one pair of distinct coefficients
$C,D$ and write

$$
 q_C=Y^2+CY-1,\qquad q_D=Y^2+DY-1,\qquad Q=q_Cq_D,
 \qquad W=L^{2r}\prod_{i:\,C_i\notin\{C,D\}}q_i\,(Y+t).
$$

Thus $F=2+QW$, and $W$ is monic of odd degree $d-4$.
The proposed certificate is

$$
                    A^2-QB^2=2F,\qquad A,B\in\mathbb Q[Y].
$$

It is sufficient for the pair unit to be square. Indeed $A,B$ are
coprime: a nonconstant common divisor would have its square dividing
the irreducible polynomial $F$. Hence $B(\alpha)\ne0$ at a root of
$F$, and

$$
 Q(\alpha)=\left(\frac{A(\alpha)}{B(\alpha)}\right)^2,
 \qquad
 U_CU_D=\left(\frac{A(\alpha)}{B(\alpha)L(\alpha)^2}\right)^2.
$$

Here $L(\alpha)\ne0$ because $F(-N)=2$. The condition is deliberately
stronger than the general square certificate
$F\mid A^2-QB^2$ in the
[generic squareclass discussion](generic-pair-squareclasses.md).
No necessity of the particular constant cofactor two is asserted.

## 2. Exactly two CRT sign cases

For $C\ge4$, the discriminant $C^2+4$ lies strictly between $C^2$
and $(C+1)^2$, so $q_C$ is irreducible over $\mathbb Q$. The two
quadratics are coprime: their difference is $(D-C)Y$, and neither
has zero constant term. Reducing the norm identity modulo either
quadratic gives $A^2=4$ in a field. Thus each residue of $A$ is
exactly $2$ or $-2$.

Changing $A$ to $-A$ does not change its norm. Up to this change,
there are exactly two cases. Set $\delta=D-C\ne0$.

In the equal-sign case, $A=2+QV$ for a unique $V\in\mathbb Q[Y]$.
The norm identity is equivalent to

$$
                       B^2-QV^2=4V-2W.
$$

For opposite signs, define the explicit cubic

$$
 A_0=2+\frac4\delta q_C(Y)(Y+D).
$$

It has residue $2$ modulo $q_C$ and $-2$ modulo $q_D$, because
$q_C=-\delta Y$ and $Y(Y+D)=1$ modulo $q_D$. The literal identities

$$
 q_C(Y)(Y+D)-q_D(Y)(Y+C)=-\delta,
 \qquad
 \frac{A_0^2-4}{Q}=\frac{16}{\delta^2}(Y+C)(Y+D)
$$

then show that $A=A_0+QV$ and the norm identity is equivalent to

$$
 B^2-QV^2
   =2A_0V+\frac{16}{\delta^2}(Y+C)(Y+D)-2W.
$$

Both implications in these reductions are polynomial expansions.
The CRT signs introduce no square-root oracle. The remaining equations
are still quadratic polynomial norm equations in the unknowns $B,V$;
the displayed linear terms in $V$ do not make them linear systems.

## 3. Degree constraints and a free norm-preserving operation

Since $2F$ has odd degree, $A$ and $B$ are nonzero and their two
even-degree leading terms must cancel. Consequently

$$
 \deg A=\deg B+2\ge\frac{d+1}{2}=s+r+1,
 \qquad \deg B\ge s+r-1,
 \qquad \deg V\ge s+r-3.
$$

The last statement follows in either CRT case because the fixed
representative has degree at most three. In the minimal-degree ansatz
$\deg V=s+r-3$, both reduced right-hand sides above have degree exactly
$d-4$: their correction terms have smaller degree than $W$. For larger
$V$, that degree assertion need not hold.

There is an explicit linear operation on an already acquired rational
function certificate. Put

$$
 T_0=2Y^2+(C+D)Y-2,
 \qquad T_0^2-4Q=\delta^2Y^2.
$$

The rational function $(T_0+2\sqrt Q)/(\delta Y)$ has norm one.
Accordingly

$$
 (A,B)\longmapsto
 \left(\frac{T_0A+2QB}{\delta Y},
       \frac{2A+T_0B}{\delta Y}\right)
$$

preserves $A^2-QB^2$ exactly. Iteration has only powers of $\delta Y$
as new denominator factors. Clearing those denominators produces
polynomial norm identities with a known square multiplier on $2F$.
This operation can change the presentation of a certificate; it does
not supply an initial certificate or preserve polynomial coefficients
without denominator clearing.

## 4. Integer coefficients are excluded, rational ones are retained

At zero, $Q(0)=1$ and

$$
                       F(0)=2-N^{2r}t
$$

is odd. If $A,B$ had integer coefficients, their norm identity would
give $A(0)^2-B(0)^2\equiv2\pmod4$. A difference of integer squares
cannot have this residue. Thus the strict ansatz has no solution in
$\mathbb Z[Y]$.

More precisely, if $wA=a$ and $wB=b$ are integral polynomials for a
nonzero integer common denominator $w$, then

$$
                         a^2-Qb^2=2w^2F.
$$

An odd $w$ gives the same contradiction at zero. Every such denominator
must therefore be even. This does not exclude rational solutions:
two is a unit modulo the odd modulus $N$. It also does not exclude
general square certificates with a nonconstant cofactor.

## 5. The derivative gate forces a legal denominator

The relevant denominator extraction works in any commutative ring.
If $a^2=qb^2$ and $au+bv=1$, squaring the latter equality gives the
literal inverse

$$
                 b\bigl(qbu^2+2auv+bv^2\bigr)=1.
$$

There is no reduced-ring or squarefree-modulus hypothesis here.
For a polynomial norm identity $a^2-Qb^2=cF$, specialize at a ring
point where $F=0$. Its differentiated identity is

$$
 D:=cF'=2aa'-Q'b^2-2Qbb'.
$$

If $D$ is a unit, choose

$$
              u=2a'D^{-1},\qquad
              v=-(Q'b+2Qb')D^{-1}.
$$

These satisfy $au+bv=1$, so the previous identity constructs an
inverse of $b$. In particular, for the cleared certificate
$a^2-Qb^2=2w^2F$, if $w$ is coprime to $N$, then the source's unit
$F'(1)$ makes $D=2w^2F'(1)$ a unit modulo $N$. Therefore $b(1)$ is
automatically a unit, and

$$
                \left(a(1)b(1)^{-1}\right)^2
                    =Q(1)=R_C R_D\pmod N.
$$

This is already a public modular root. Comparison with the saved
independent private product $x_Cx_D$ has the existing conditional
factor probability $1/2$. Simultaneous vanishing of $a(1),b(1)$ at
a modulus prime is incompatible with the derivative gate and a legal
common denominator; it is not an additional failure event.

If a supplied rational certificate has a common denominator sharing
$N$, it cannot simply be evaluated by this formula. A proper gcd is
a factor exit. The remaining case requires the existing integral
derivative-multiplier square reader, or another actually acquired
legal representation. No denominator is assumed invertible merely
because it is nonzero over $\mathbb Q$.

## 6. What would constitute a source improvement

All displayed identities can be verified and their legal modular
readouts computed in polynomial work in the expanded degrees and
coefficient bit lengths of a supplied certificate. The norm-preserving
recurrence is charged for its actual number of steps and the resulting
expanded size.

The open construction problem remains to acquire $A,B$, or the
equivalent $B,V$ in one of the two CRT cases, while preserving the
required public coefficient images and paying for all unsuccessful
proposals. A public construction with controlled complete-trial cost
and useful frequency would give the existing saved-root readout; the
algebra above establishes neither that frequency nor a new expected
factoring bound.
