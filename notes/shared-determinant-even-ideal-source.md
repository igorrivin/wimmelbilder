# A shared determinant source with an acquired square ideal

There is a polynomial-cost modification of the shared determinant
trial that removes every finite odd-valuation obstruction, including
index primes and the prime two. It constructs a totally positive
aggregate $\gamma$ and an explicit invertible ideal $I$ in the
written monic order with $I^2=\gamma\mathbb Z[\alpha]$.
Neither a maximal order nor an integer factorization is needed.

This does not make $\gamma$ a global square. Its square test and
private-root readout remain polynomial operations, and the probability
of a positive test under this new public source remains unproved.

## 1. Acquired points and square-valued targets

Let $N=pq$ for distinct odd primes, with bit length $n$. Fix an even
$m\ge2$, put $k=m-1$, and set

$$
                             d=2m+1.
$$

The [full-size prime source](full-size-prime-seed-source.md) returns
either a proper factor or distinct unit primes
$v,u_1,\ldots,u_k\in(N/2,N)$ with saved roots
$h_i^2=R_i=u_i/v\bmod N$. Its complete mean work is polynomial
in $(n,m)$, and the conditional private law consists of all $4^k$
root choices. Put $a_1=v$, $a_{i+1}=u_i$, and define

$$
 L(X)=\prod_{i=1}^m(X-a_i),\qquad
 L_i(X)=\prod_{j\ne i}(X-a_j),\qquad D_i=L_i(a_i).
$$

Test each nonzero difference $a_i-a_j$ by gcd with $N$.
Its absolute value is less than $N$, so a nonunit result is a
proper factor. On the continuing branch every $D_i$ is an
$N$-unit. No differences are factored.

Acquire an auxiliary prime $\ell>144d^2$ avoiding $N$ and all
pair differences by the polynomial sieve in the
[shared determinant source](shared-determinant-target-source.md).
Apply the [finite-field square-value sampler](irreducible-square-values.md)
to the distinct nodes $a_i\bmod\ell$ and value classes $D_i^2$.
It returns a monic irreducible degree-$d$ polynomial $h$ and
nonzero $\bar s_i\in\mathbb F_\ell$ such that

$$
                              h(a_i)=D_i^2\bar s_i^2.
$$

Each trial has polynomial work and succeeds with probability at least
$1/(2d)$. This uses the actual acquired sampler, with no exponentially
enumerated character expansion.

Lift the square roots by the explicit CRT choice

$$
 t_i=[(\bar s_i-1)N^{-1}]_\ell,\qquad
 s_i=1+Nt_i,\qquad 0\le t_i<\ell.
$$

Thus $s_i>0$, $s_i\equiv\bar s_i\pmod\ell$ and
$s_i\equiv1\pmod N$. Every $s_i$ is a unit modulo $N\ell$.
Set the exact integer targets to

$$
                              v_i=D_i^2s_i^2.
$$

The roots $D_i s_i$ of these integer squares are known. There is no
factorer call on a target or on an $s_i$.

## 2. One monic field and the integer square identity

Define the literal interpolation polynomials

$$
 F_*(X)=\sum_i D_i s_i^2 L_i(X),\qquad
 S(X)=\sum_i s_i L_i(X).
$$

They have degree at most $m-1$, and
$F_*(a_i)=D_i^2s_i^2=S(a_i)^2$. Since $L$ is monic,
integer polynomial division acquires

$$
                        R(X)=\frac{S(X)^2-F_*(X)}{L(X)}
                                  \in\mathbb Z[X],
 \qquad \deg R\le m-2.
$$

Indeed the remainder has degree below $m$ and vanishes at the $m$
distinct rational nodes, so it is zero. This derives divisibility;
no integer interpolation promise is supplied.

Over $\mathbb F_\ell$, divide $h-F_*$ by $L$. The quotient is monic
of degree $m+1$. Lift its leading coefficient to one and its other
coefficients to $[0,\ell-1]$, obtaining $Q_0$. Then
$F_1=F_*+LQ_0$ is monic, has the exact targets, and reduces to $h$.

The value $L(0)$ is an acquired $N$-unit. Choose
$c_0\in[0,N-1]$ with
$\ell L(0)c_0=-F_1(0)\bmod N$, and add $\ell c_0L$.
Test the derivative at zero. A proper gcd with $N$ is a factor
exit; a whole-modulus zero is repaired by adding $\ell XL$.
The latter has degree $m+1<d$ and changes the derivative at zero
by the unit $\ell L(0)$.

We now have

$$
                              F_{\rm pre}=F_*+LQ,
$$

where $Q$ is monic of degree $m+1$ with nonnegative integer
coefficients. The polynomial $F_{\rm pre}$ has all targets,
irreducible reduction $h$, a root at zero modulo $N$, and a
derivative unit there. All later changes preserve these properties.

## 3. A factorization-free prescription at every relevant prime

Put

$$
 P=\prod_{i<j}|a_i-a_j|,\qquad
 s=\prod_i s_i,\qquad M=Ps.
$$

The previous gcd tests and CRT lifts give
$\gcd(M,N\ell)=1$. The numerical value of $M$ may be large;
its bit length is polynomial, and it is never factored.

Divide the integer polynomial $Q-R-1$ by the monic $L$:

$$
                         Q-R-1=LT+E,\qquad \deg E<m.
$$

For each coefficient $E_j$, choose the least nonnegative
$U_j<M$ satisfying

$$
                              E_j+\ell N U_j\equiv0\pmod M.
$$

The inverse of $\ell N$ modulo $M$ exists and is acquired by
extended Euclid. Set $U(X)=\sum_{j=0}^{m-1}U_jX^j$ and
$V=(E+\ell NU)/M\in\mathbb Z[X]$. Replacing the form by

$$
               F_0=F_{\rm pre}+\ell NLU=S^2+LJ_0
$$

gives the exact identity

$$
                            J_0=1+LT+MV.
$$

The correction has degree at most $2m-1<d$. It therefore preserves
monicity, and it preserves every target, the reduction modulo $\ell$
and every coefficient modulo $N$. In particular, the root and
derivative at zero remain legal. Because the coefficients of $U$
are nonnegative, the new quotient $Q_1=Q+\ell NU$ still has
nonnegative coefficients.

This is an acquired local prescription, rather than a probability
assumption about prime splitting or a computed cluster tree.

## 4. Preserve the prescription while fixing all real signs

The negative constant shift from the
[real-sign repair](shared-determinant-target-parity.md) applies with
the larger, explicitly known amplitudes. Set

$$
 C=\max_i |D_i|s_i^2,\qquad B=mC,\qquad c=\ell NM,
$$

$$
 \nu=1+\left\lfloor\frac{Q_1(N)+B}{c}\right\rfloor,\qquad
 F=F_0-c\nu L=S^2+LJ,
$$

$$
                     J=1+LT+MV_1,\qquad V_1=V-\ell N\nu.
$$

Thus the same integer identity survives the real-sign correction.
It also preserves every target, monicity, irreducible reduction,
and every coefficient modulo $N$.

For completeness, sort the nodes as $a_1<\cdots<a_m$ while
permuting their records with them. For $0\le x\le N$,
$Q_1(x)-c\nu<-mC$, since all coefficients of $Q_1$ are
nonnegative. Moreover

$$
                  \frac{F_*(x)}{L(x)}
                         =\sum_i\frac{D_i s_i^2}{x-a_i}.
$$

An interval with $L(x)<0$ is $(a_i,a_{i+1})$ for odd $i$.
The two adjacent summands are negative: the signs of $D_i$ and
$D_{i+1}$ are respectively minus and plus. Every other denominator
has absolute value greater than one, so the sum of the remaining
terms is at most $(m-2)C$. Consequently $F/L<0$ and $F>0$
throughout every such interval. No node is a root, since its target
is positive. Outside the node hull, $L>0$ because $m$ is even.
Every real root $\alpha_*$ of $F$ therefore has $L(\alpha_*)>0$.

Let $K=\mathbb Q(\alpha)$ for a root of this final monic irreducible
polynomial, and let $\mathcal O=\mathbb Z[\alpha]$ be the written
order. The actual aggregate

$$
                   \gamma=\prod_i(a_i-\alpha)=L(\alpha)
$$

is nonzero, integral and totally positive. No assertion that the
field is totally real is needed.

## 5. Even valuations, including every index prime

Write $S_\alpha=S(\alpha)$ and $J_\alpha=J(\alpha)$.
The exact root equation is

$$
                             S_\alpha^2=-\gamma J_\alpha.
$$

Let $\mathfrak p$ be any prime of the maximal order dividing
$\gamma$, and let $p$ be its underlying rational prime.
Some $a_i-\alpha$ lies in $\mathfrak p$, so $p$ divides its
integer norm $F(a_i)=D_i^2s_i^2$. Hence $p\mid M$.
The acquired identity $J=1+LT+MV_1$ gives
$J_\alpha\equiv1\pmod{\mathfrak p}$. Taking valuations in the
root equation now proves

$$
                     v_{\mathfrak p}(\gamma)
                            =2v_{\mathfrak p}(S_\alpha).
$$

Primes not dividing $\gamma$ have valuation zero. This covers
every finite prime, including two, ramified primes and primes
dividing the index of $\mathcal O$. It uses no root-label
uniqueness, unramified hypothesis or factorization of a determinant.

## 6. An explicit square ideal in the written order

There is also an acquired integral ideal certificate directly in
$\mathcal O$, so computing the maximal order is unnecessary.
The exact norm is

$$
                    D=\mathrm{Norm}_{K/\mathbb Q}(\gamma)
                              =P^4s^2,\qquad M^4=Ds^2.
$$

The integer multiplication matrix of $\gamma$ on the basis
$1,\alpha,\ldots,\alpha^{d-1}$ has determinant $D$.
Its adjugate, applied to the vector of one, acquires
$w\in\mathcal O$ with $\gamma w=D$. Put $W=ws^2$, so
$\gamma W=M^4$. All these identities are verified exactly.

Evaluate $T,V_1$ at $\alpha$, and put

$$
 Z=MV_1(\alpha),\qquad B_0=1-Z+Z^2-Z^3.
$$

Since $(1+Z)B_0=1-Z^4$, the following is a literal Bezout
certificate in the written order:

$$
 1=J_\alpha B_0+
       \gamma\bigl(W V_1(\alpha)^4-T(\alpha)B_0\bigr).
$$

Thus $(\gamma,J_\alpha)=\mathcal O$. Define the actual ideal

$$
                              I=(\gamma,S_\alpha)\mathcal O.
$$

Its square satisfies

$$
 I^2=(\gamma^2,\gamma S_\alpha,S_\alpha^2)
      =\gamma(\gamma,S_\alpha,-J_\alpha)
      =\gamma\mathcal O.
$$

In particular $I$ is invertible, with explicit fractional inverse
$\gamma^{-1}I$. Integer Hermite normal form applied to the
columns of the two multiplication matrices acquires a basis of $I$.
The displayed generators and Bezout identity certify the square
identity without prime ideals, an index or a class-group computation.

## 7. Complete work, private law and the remaining event

All operations above have polynomial complete mean work in $(n,m)$.
For explicit height accounting, put
$H=n+\log(2m)+\log\ell$. The auxiliary sieve gives
$\log\ell=O(\log(n+1)+\log(m+1))$. The integer $M$ has
$O(m^2H)$ bits. The coefficients of $L,S,F_*$ have
$O(mH)$ bits; monic division gives the conservative
$O(m^2H)$ bound for $R,E$, the corrected quotient and the
final polynomial. Evaluating $Q_1$ at $N$ and forming the
floor shift preserve this polynomial bound.

The written order has rank $d=2m+1$. Multiplication matrices,
their adjugates, the explicit Bezout elements and the Hermite
normal form all have polynomial dimension and bit length.
Their computation uses exact integer and rational arithmetic.
No factorization of $M$, a target, a discriminant or an order
index occurs. The only repetitions are the already charged
prime-seed source and the finite-field irreducibility sampler.

The exact square test for this expanded $\gamma$, and extraction
on its positive branch, remain polynomial by the
[rational-algebra square test](shared-determinant-target-parity.md).
If $\beta^2=\gamma$, then $\beta$ is integral. The trace-dual
identity acquires $A(\alpha)=F'(\alpha)\beta\in\mathbb Z[\alpha]$.
Because $F'(0)$ is still an $N$-unit, $A(0)/F'(0)$ is a legal
public root of

$$
                        \psi(\gamma)=v^m\prod_i R_i.
$$

Divide by the known unit $v^{m/2}$ and compare with
$\prod_i h_i$. This is the nonzero all-ones original seed
parity. Conditional on the public square event, the comparison
factors the distinct odd semiprime with probability exactly one half.
Every preceding choice is public and preserves the complete
independent private fibers.

Let $\mu_{N,m}$ denote the complete trial mean, including a
negative square test, and let $\sigma_{N,m}$ be its raw probability
of producing a globally square aggregate. Then
$\mu_{N,m}=\mathrm{poly}(n,m)$, and fresh repetitions cost at most
$2\mu_{N,m}/\sigma_{N,m}$ when $\sigma_{N,m}>0$.
Earlier factor exits only help. The acquired square ideal and
total positivity do not establish a lower bound on this
source-specific square probability. The remaining possible
obstruction is the element square class, including ideal-class
two-torsion and unit square classes. Even valuations alone do
not assert that $K(\sqrt\gamma)/K$ is unramified above two.
No generic class-group estimate is assumed.

The [Lean companion](determinant-ideal-formalization.md) proves the
actual coefficient correction, explicit Bezout certificate,
ideal-square equality and higher-degree sign repair. The source,
norm acquisition and complete expected work above are ordinary proofs.
