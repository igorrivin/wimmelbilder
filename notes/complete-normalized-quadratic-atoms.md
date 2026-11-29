# The complete normalized quadratic atom list in one acquired field

Every integer coefficient giving raw quadratic norm $4$ or $-4$
in the canonical normalized field can be acquired without a height cutoff.
Each such quadratic normalizes to an actual unit of the integral
power order, with an acquired integral inverse.

This tests for an enlargement inside one fixed acquired field. It avoids a
compositum and retains the original seed coordinates when a new atom
matches an already represented modular image. The original canonical
unit list is [proved independent](normalized-seed-relation-rank.md);
the present operation does not assert that an additional matched
atom exists or creates a new seed relation.

## 1. Acquired field and the raw norm catalogue

Use the actual field from the
[anchored normalized source](normalized-helper-ratio-source.md).
Thus $N$ is odd, $a_0=N$, $L_0(Y)=Y+N$, and

$$
             F(Y)=2+L_0(Y)^2A(Y),\qquad A=JH(Y)(Y+t).
$$

The monic irreducible $F$ has degree $d=2s+h+3\ge5$,
$F(1)\equiv0\pmod N$, and

$$
                        F(Y)\equiv(Y+1)^d\pmod2.
$$

Let $K=\mathbb Q(\alpha)$ with $F(\alpha)=0$.
The power order $\mathbb Z[\alpha]$ has its actual specialization
$\alpha\mapsto1\pmod N$. Put

$$
           q_C(Y)=Y^2+CY-1,\qquad
           R_F(C)=\mathrm{Res}_Y(F(Y),q_C(Y)).
$$

The existing [quadratic norm compiler](shared-quadratic-norm-search.md)
acquires $R_F\in\mathbb Z[C]$ in polynomial bit work in the
expanded $F$. It is the fixed-quadratic-constant specialization
of that compiler, not a new general resultant algorithm.
Its leading coefficient is
$(-1)^dF(0)\ne0$, so its degree is exactly $d$.

Acquire all integer roots of the two nonconstant polynomials

$$
                              R_F(C)-4,\qquad R_F(C)+4.
$$

The existing rational-factorization and integer-root operation
therefore gives the complete set

$$
             \mathcal C_F=\{C\in\mathbb Z:|R_F(C)|=4\},
             \qquad |\mathcal C_F|\le2d.
$$

This list includes all signed and unbounded integer lifts.
Its output bit lengths and acquisition work are polynomial in
the full input degree and coefficient length. The canonical
coefficients $C_i$ belong to it because $F\bmod q_{C_i}=2$.
No noncanonical output is guaranteed.

## 2. Every listed quadratic gives an integral order unit

Resultants commute with reduction modulo two. Since $F$ reduces
to $(Y+1)^d$ and $q_C(1)\equiv C\pmod2$,

$$
                              R_F(C)\equiv C^d\pmod2.
$$

Every $C\in\mathcal C_F$ is therefore even. As $N$ is odd,
the actual polynomial

$$
 D_C(Y)=\frac{q_C(Y)-L_0(Y)^2}{2}
       =\frac{C-2N}{2}Y-\frac{N^2+1}{2}
$$

has integer coefficients. Define

$$
                              U_C(Y)=1-D_C(Y)A(Y).
$$

Its degree is at most $d-1$, and the literal identity is

$$
                         L_0^2U_C=q_C-D_CF.
$$

Thus

$$
               U_C(\alpha)=\frac{q_C(\alpha)}{L_0(\alpha)^2}
                              \in\mathbb Z[\alpha].
$$

This integrality follows from the displayed polynomial, not from
a claim that a norm-one quotient is automatically integral.
Also $L_0(\alpha)\ne0$ because $F(-N)=2$.

The multiplication norm of $L_0(\alpha)$ has absolute value two,
and hence the norm of its square is four. It follows that

$$
                    \mathrm N_{K/\mathbb Q}(U_C(\alpha))
                             =R_F(C)/4\in\{1,-1\}.
$$

Multiplication by $U_C(\alpha)$ on the integer basis
$1,\alpha,\ldots,\alpha^{d-1}$ is therefore an integer matrix
with determinant $1$ or $-1$. Its adjugate acquires the integral
coordinates of the inverse. Equivalently, it gives
$V_C\in\mathbb Z[Y]$ of degree less than $d$ with

$$
                              U_CV_C\equiv1\pmod F.
$$

Consequently every listed atom is an actual unit of the power
order, with its inverse explicitly supplied. This proof uses no
maximal-order computation, prime-ideal factorization, or local
ramification algorithm.

The literal normalization and construction of the inverse element
from its integer coordinate column are
[checked in Lean](normalized-ratio-units-formalization.md).
The resultant, evenness, norm, determinant and complete catalogue
arguments remain ordinary proofs.

Specializing the same literal identity at $Y=1$ gives

$$
                    U_C(\alpha)\longmapsto C\pmod N,
$$

because $L_0(1)\equiv1$, $q_C(1)=C$ and $F(1)\equiv0$.
In particular every catalogue image is automatically a unit
modulo $N$: its displayed inverse specializes as well.

## 3. Exact pruning in the canonical source

Here use the actual canonical lifts: $N\ge15$ is odd,
$C_i$ are positive even integers with successive gaps at least four,
$a_j=N(2j+1)$, and $t$ is the odd representative in $(0,2N)$.
Put

$$
 M_-(C)=\prod_i(C_i-C),\qquad
 T(Y)=Y^sL_0(Y)^2J(Y)(Y+t).
$$

At both roots of $q_C$, the literal identity is
$H(Y)=M_-(C)Y^s$. Taking trace and norm in the quadratic
algebra gives the polynomial identity

$$
 R_F(C)=4+2M_-(C)\mathrm{Tr}_{q_C}(T)
                      +M_-(C)^2\mathrm{N}_{q_C}(T),
$$

where both trace and norm are integer polynomials in $C$, and

$$
 \mathrm{N}_{q_C}(T)
   =(-1)^s(N^2-NC-1)^2
        \prod_{j=1}^h(a_j^2-a_jC-1)(t^2-tC-1).
$$

In particular $M_-(C)$ divides $R_F(C)-4$ at every integer $C$.
If $s\ge3$ and an even $C$ is not a seed coefficient, each
distance $|C_i-C|$ is at least two, and the third smallest
distance is at least six. Indeed, three distinct centers at
distance at most four would lie among $C-4,C-2,C+2,C+4$;
every three of those contain a pair at distance two.
Consequently $|M_-(C)|\ge24$. A norm $-4$ would force this
nonzero integer to divide eight, which is impossible.
The seed coefficients themselves have norm $4$.
Thus, for $s\ge3$, the catalogue has at most $d$ elements
and at most $d-s$ noncanonical elements. One can acquire the
latter from the integer roots of
$(R_F-4)/\prod_i(C-C_i)$, discarding any original coefficients.

There is also an exact sign restriction, valid for every $s\ge1$.
First $C=0$ cannot occur: $R_F(0)=F(1)F(-1)$ is divisible
by $N$, whereas $N\ge15$ does not divide four.
If $C=-M<0$ is even, write the roots of $q_C$ as
$y=M+\delta>0$ and $z=-\delta$, where
$\delta=1/(M+\delta)<1/2$. Then

$$
 |k_i(z)|=\frac{C_i+M}{M+\delta}>1,\qquad
 |F(z)-2|>\frac{(N-1/2)^2}{2}>4.
$$

The second bound uses $|L_0(z)|>N-1/2$, every helper factor
greater than one, and $t-\delta>1/2$. At the positive root,
all factors in $F(y)-2$ are positive, so $F(y)>2$.
Hence $|R_F(C)|>4$, excluding every negative $C$.

Now let $C>0$ be even and not a seed coefficient. Its negative
quadratic root is $z=-C-\delta$, with $0<\delta<1/2$, and

$$
 |H(z)|=|M_-(C)|\,|z|^s>(2C)^s.
$$

Among the odd linear centers $N,a_1,\ldots,a_h,t$, the only
one whose factor at $z$ can have magnitude below one is $C+1$.
That magnitude is greater than $1/2$. If it is not the reference
center $N$, its multiplicity is at most one: the canonical $t$
is below $2N$, while every helper center is at least $3N$.
For $C\ge4$ this gives $|F(z)-2|>(2C)^s/2\ge C\ge4$.
For $C=2$, additionally retaining
$|L_0(z)|^2>(N-5/2)^2$ gives the same strict bound.

If the small factor is the reference, then $C=N-1\ge14$.
For $t\ne N$ its multiplicity is two, giving
$|F(z)-2|>(2C)^s/4\ge C/2>4$.
For $t=N$ its multiplicity is three. The bound
$(2C)^s/8>4$ suffices when $s\ge2$.
When $s=1$, the modular root condition and canonical lift force
$C_1=2N-2=2C$; thus
$|H(z)|=C|z|>C^2$, and $|F(z)-2|>C^2/8>4$.
All cases prove $|F(z)|>2$.

If such a $C$ belongs to the catalogue, its positive quadratic
root $y$ must therefore satisfy $|F(y)|<2$. Since the other
factors are positive and $H(y)=M_-(C)y^s$, this forces

$$
                         C>0,\qquad M_-(C)<0.
$$

This retains the alternating negative-sign intervals, including
the final unbounded interval when $s$ is odd. It does not exclude
them: $H(y)$ is negative there, and $F(y)$ can have small magnitude.
The finite catalogue operation still decides all integer targets
without scanning those intervals. No extra target or useful
matched relation is proved to exist.

## 4. Match existing seed images without inventing private directions

Supply a polynomial-size public monomial pool on the original
seed images. Write its columns as $b_\nu\in\mathbb Z^s$, with
binary exponents, and put

$$
                     T_\nu=\prod_i R_i^{(b_\nu)_i}\pmod N.
$$

The pool may consist just of the original images, in which case
$b_\nu$ are the standard basis vectors. The corresponding saved
root formula is $\prod_i x_i^{(b_\nu)_i}$; no private computation
or filtering is needed to test membership in this public pool.

For every $C\in\mathcal C_F$ and every pool entry, compute

$$
                             \gcd(C-T_\nu,N).
$$

A proper gcd is a factor exit. A gcd equal to $N$ is a full
image match, and acquires the row $U_C(\alpha)$ with the
actual original-seed incidence column $b_\nu$. A gcd equal
to one supplies no such match.

Distinct algebraic atoms with the same modular image can all be
retained. Their columns must retain that same seed incidence;
they do not acquire independent private roots merely by having
different polynomial descriptions. Likewise, when one atom
matches several monomial columns, those actual columns and
their shared-root law are retained.

The already supplied kernel helpers have incidence zero and can
be kept. Acquire the exact relation lattice of the resulting
expanded atom list, project it through these actual incidence
columns, and apply
[saturation with annihilator witnesses](saturated-seed-relation-basis.md).
This tests whether the enlarged list produces a nonzero seed
direction. New unit count or match count alone proves no rank
gain.

An unmatched catalogue atom has no assigned private square root.
It cannot be inserted as an independent seed row merely because
its algebraic norm is $1$ or $-1$.

## 5. Complete work and the remaining arithmetic event

There are at most $2d$ catalogue values. Each has polynomial
bit length. The normalized polynomials, multiplication matrices,
integer adjugates, modular products and matching gcds therefore
have polynomial cost in the expanded $F$, the pool size, its
binary exponent lengths and $\log N$. Exact relation acquisition
has its existing polynomial cost on these actual expanded atoms;
large stored row powers are handled by the established integer
kernel pullback instead of numerical expansion.

Every catalogue and matching decision uses only the original
public squares and the acquired public field. Conditional on
that whole transcript, the saved original roots retain their
full fibers. After a previous private readout, the usual
spent-span conditioning rule remains necessary.

The complete acquired event is now a proper matching gcd, or
a nonzero seed-image relation from the enlarged list. Its
frequency has not been proved. The canonical independence theorem
still excludes the original list alone. The sign and norm pruning
above does not classify all integer coefficients in the retained
negative-sign intervals.
Proving that the enlarged operation contributes useful mean rank,
or proving that it does not, requires a new arithmetic argument.
The catalogue and its normalized units are supplied here without
assuming the answer.

The subsequent [fixed-pool density theorem](monomial-catalogue-density.md)
bounds this matching event, including proper matching gcds, for every
prescribed monomial pool. Its degree budget uses numerical exponent
sizes; it does not cover arbitrary adaptive choices for free.
A distinct [square-correction test](catalogue-square-correction.md)
retains unmatched units as auxiliary values. Even auxiliary exponents
in an exact relation give a public square correction; no private root
is assigned to an unmatched atom. Its useful parity probability is a
separate arithmetic event.
