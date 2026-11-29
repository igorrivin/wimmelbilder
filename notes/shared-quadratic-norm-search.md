# A shared quadratic norm table and complete fixed-value searches

Let $A\in\mathbb Z[T]$ be monic of degree $g\ge1$, with
$A(0)\ne0$. Suppose every coefficient has absolute value at most
$2^H$, where $H\ge1$. One polynomial-size table acquires

$$
             \mathcal R_A(B,C)=\mathrm{Res}_T(A,T^2+BT+C).
$$

For every supplied integer $C$, this table gives all integer $B$
with $\mathcal R_A(B,C)=1$ or $-1$ in deterministic polynomial
bit work in $g,H$ and the bit length of $C$. There are at most
$2g$ such integers, and none is omitted by a coefficient-height
cutoff. The target $+1$ alone gives at most $g$ candidates.

The table is shared by every subsequent query, including unsuccessful
ones. The theorem does not supply a useful distribution of the
integer lifts $C$ or a polynomial simultaneous selection from the
candidate lists. Those costs remain separate.

## 1. An initialized compiler over the polynomial ring

Put $D(T)=T^2+BT+C$ and work first over $\mathbb Z[B,C]$.
Process the coefficients of $A$ by Horner's rule, from highest to
lowest. Start with $U=V=0$. When the next coefficient is $a$, update

$$
                         V'=a-CU,\qquad U'=V-BU.
$$

These are the actual two-coordinate multiplication rules in the
quotient by $D$, not an assumed norm evaluator. If the already
processed polynomial is $Q D+UT+V$, then the next polynomial is

$$
 a+T(QD+UT+V)=(TQ+U)D+(V-BU)T+(a-CU).
$$

Thus the quotient is propagated too, and the final identity is

$$
                          A=QD+UT+V.
$$

The computed scalar is

$$
                         E=V^2-BUV+CU^2.
$$

Over an algebraic closure, let $\theta_1,\theta_2$ be the roots
of $D$, counted with multiplicity. Then

$$
 A(\theta_1)A(\theta_2)
   =(U\theta_1+V)(U\theta_2+V)=E.
$$

Since $D$ is monic, this is $\mathrm{Res}(D,A)$, and the sign
in reversing the resultant is $(-1)^{2g}=1$. Hence
$E=\mathcal R_A(B,C)$. Repeated roots of $D$ cause no problem.
The identity over indeterminates follows in the fraction field and
therefore in the integral polynomial ring.

The same state also has the exact scalar update

$$
 N(V',U')=a^2+a\bigl(-BV+(B^2-2C)U\bigr)+C N(V,U),
 \qquad N(V,U)=V^2-BUV+CU^2.
$$

This provides another way to propagate the norm while reusing the
same initialized states.

## 2. Size and cost of the entire table

Every Horner step increases total degree by at most one. All
intermediate $U,V$ therefore have total degree $O(g)$, and the
temporary products in $E$ have total degree $O(g)$ as well. With
two variables there are only $O(g^2)$ possible monomials, even
before the final cancellations.

For the coefficient one-norm, set $S=\|U\|_1+\|V\|_1$.
Multiplication by $B$ or $C$ only shifts exponents. The literal
updates give

$$
 S'\le |a|+2S,\qquad
 S\le2^H(2^{g+1}-1)<2^{H+g+1}
$$

after all $g+1$ coefficients. Consequently

$$
 \|E\|_1\le\|V\|_1^2+\|U\|_1\|V\|_1+\|U\|_1^2
                 \le S^2<2^{2H+2g+2}.
$$

All table coefficients thus have $O(H+g)$ bits. In fact the scalar
norm recurrence avoids even the final polynomial convolution. Maintain
$U,V,E$ together, using the displayed update for $E$. Every operation
is a monomial shift, addition, or multiplication by an input integer
coefficient. With explicit dense coefficient arrays this takes
$O(g^3)$ coefficient operations, each on $O(H+g)$-bit integers;
schoolbook arithmetic gives $O(g^3(H+g)^2)$ bit work. Writing the
table is included. A short state description is not being counted
as free access to its coefficients.

The same recurrence proves that the norm has total degree at most
the processed anchor degree. For a processed polynomial of degree
$d\ge1$, both $U,V$ have degree at most $d-1$. If $E$ has
degree at most $d$, then $a^2+a[-BV+(B^2-2C)U]+CE$ has
degree at most $d+1$. The constant and first-linear steps initialize
this induction directly. Thus the final degree is at most $g$,
and at most $(g+1)(g+2)/2$ coefficient positions are retained.
The Sylvester determinant gives the same bound: it has exactly $g$
rows containing the affine coefficients of the quadratic and two
rows of coefficients of $A$.

Its $B^g$ coefficient is

$$
                         (-1)^g A(0).
$$

For example, writing the roots of the monic $A$ as $\alpha_j$,
the resultant is $\prod_j(\alpha_j^2+B\alpha_j+C)$ and that
coefficient is $\prod_j\alpha_j=(-1)^gA(0)$.
This argument allows repeated roots of $A$. Since $A(0)\ne0$,
specialization at any integer $C$ has degree exactly $g$ in $B$.

## 3. Complete integer searches for supplied constants

Given $C_0\in\mathbb Z$, substitute it in the acquired table.
If $|C_0|<2^L$ with $L\ge1$, the resulting coefficients have
$O(H+g(L+1))$ bits by the preceding norm bound and total degree.
For each desired sign $\sigma\in\{1,-1\}$, form the nonzero
degree-$g$ polynomial

$$
                       f_\sigma(B)=\mathcal R_A(B,C_0)-\sigma.
$$

Factor it over $\mathbb Q$ and retain precisely its linear factors
whose root is an integer. This is the polynomial-time rational
factorization algorithm used in
[component extraction](factor-or-field-extraction.md), with all
degrees and coefficient bits charged. Computing the integer content
requires only gcds; no factorization of that integer, of $C_0$, or
of the leading coefficient is needed. The rational-root theorem is
not implemented by enumerating divisors.

Every integer solution is a retained linear factor, so the list is
complete and has at most $g$ entries per sign. Cauchy's root bound
also gives polynomial bit length for every returned integer: since
the nonzero leading coefficient is integral, a root has absolute
value at most one plus the largest absolute coefficient of
$f_\sigma$. Thus there is no unpriced search through large $B$.
Recompute each literal resultant or compiled norm before returning
the candidate quadratic.

For $q$ explicitly supplied constants of at most $L$ bits, total
work, including every failed query and output, is polynomial in
$q,g,H,L$. Adaptive choice of the queries does not change this
deterministic per-query bound. It does not bound how many queries
are needed to obtain a useful atom.

For the current no-real-root completion $F=\prod_{i=1}^s h_i-A$
with $g<2s$, only
resultant $+1$ can survive. A monic polynomial with no real roots
is positive on $\mathbb R$, and its nonzero resultant with a monic
real-coefficient quadratic is positive: use the product of its values at two real
roots, or the squared absolute value at a conjugate pair. Therefore
$\mathrm{Res}(A,h_i)=\mathrm{Res}(F,h_i)=1$. The signed search
above remains useful for other field signatures.

## 4. Public evaluation points other than zero

Suppose $A(u)\ne0$ for a supplied integer $u$, and fix the actual
integer value $h(u)=W$. Write

$$
                h_B(T)=T^2+B(T-u)+(W-u^2).
$$

Its norm is obtained from the same table by

$$
       \mathcal R_{A,u}(B,W)
           =\mathcal R_A(B,W-u^2-Bu).
$$

Total degree at most $g$ gives degree at most $g$ in $B$ after this
affine substitution. Its leading coefficient is
$\prod_j(\alpha_j-u)=(-1)^gA(u)$, so it has degree exactly $g$.
The preceding integer-root algorithm and bit bounds apply, charging
the bits of $u,W$. In the modular application, a verified unit
$A(u)\pmod N$ already proves $A(u)\ne0$ as an integer.

A congruence $h(u)=R\pmod N$ allows infinitely many integer values
$W\equiv R\pmod N$. This theorem solves the complete search for
each supplied $W$; it does not silently replace that congruence by
a complete lift enumeration.

## 5. Exact unit certificates and the next acquisition

The initialized compiler gives an explicit integer certificate once
the scalar norm is $\sigma\in\{1,-1\}$. Put

$$
                      r=UT+V,\qquad r^*=V-BU-UT.
$$

Then $rr^*=E-U^2D$, and $A=QD+r$ gives

$$
                   A r^*+D(U^2-Qr^*)=E.
$$

Multiplying by $\sigma$ yields an actual Bezout identity equal to
one. In particular, $D$ has a polynomially represented inverse
modulo $A$. This certificate is obtained directly from the compiled
states and quotient, without a maximal order or unit-group oracle.
After specialization at integer $B,C$, quotient propagation and the
certificate have polynomial coefficient size and work. If the quotient
is retained symbolically instead, its three fixed variables $T,B,C$
and total degree $O(g)$ give $O(g^3)$ coefficient positions; the
recurrence $Q'=TQ+U$ gives the same polynomial height control.

The [finite Lean core](quadratic-norm-compiler-formalization.md)
checks this arbitrary-anchor Horner compiler, its quotient identity,
root evaluation, norm update and explicit Bezout certificate. The
resultant identification, exact total-degree bound, coefficient
norm estimates, rational factorization and all bit costs are ordinary
proofs.

The [branch reduction](quadratic-atom-branch-reduction.md) acquires
some entire classes of atoms without fixing a constant lift. For a
simple totally real anchor, the stronger
[bounded catalogue](bounded-quadratic-unit-catalogue.md) now acquires
every quadratic unit atom in a supplied coefficient-bit box, including
the real irreducible branch, in uniform polynomial work. It uses this
norm table for exact filtering, together with certified rational cells
and their integer hulls. No separate lift source is needed inside that
box. The remaining construction must couple the anchor and square
images and acquire a compatible family with the required real-root
profile. The local catalogue does not by itself supply that admission
rate or change the complete factoring exponent.
