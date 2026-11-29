# Complete exceptional branches of quadratic atom acquisition

For a supplied simple totally real anchor, all nonreal monic quadratic
atoms with unit resultant can be acquired in polynomial bit work,
without a bound on their coefficients. For the completion
$F=\prod_i h_i-A$ with no real roots, all reducible quadratic atoms
and the remaining quadratic torsion-value atoms are acquired as well.
The only branch left by this reduction consists of real irreducible
quadratics on which $A$ takes a non-torsion, totally negative
norm-one unit value.

The subsequent [bounded catalogue theorem](bounded-quadratic-unit-catalogue.md)
also acquires that real non-torsion branch within any supplied
coefficient-bit box, uniformly in growing anchor degree. For even
Gram degree, the spectral bounds below provide such a box for every
real atom in an admissible completion. The unrestricted exceptional
catalogues in this note remain available without a height cutoff.

This is a complete search for the stated branches, not a construction
of a jointly admissible family. In particular, the polynomial-time
search does not assert that the supplied square images occur in its
finite output.

## 1. Supplied data and the completion sign test

Let $A\in\mathbb Z[T]$ be monic of degree $g\ge2$, with $g$
distinct real roots. The Gram source in
[the anchor construction](tridiagonal-gram-anchor.md) supplies such an
$A$, with all its roots negative. The first two results below only
need the stated simple, totally real hypothesis.

The atom condition is

$$
 h(T)=T^2+BT+C\in\mathbb Z[T],\qquad
                       \mathrm{Res}(A,h)\in\{1,-1\}.
$$

When discussing completion, suppose $g<2s$, the atoms $h_1,\ldots,h_s$
are monic quadratics satisfying this condition, and

$$
                         F=\prod_{i=1}^s h_i-A
$$

has no real roots. Its even degree and positive leading coefficient
then imply $F(t)>0$ for every real $t$. At any real root $\rho$ of
any atom,

$$
                            A(\rho)=-F(\rho)<0.
$$

For a real quadratic atom with roots $\rho_1,\rho_2$, including a
double root, the resultant therefore satisfies

$$
              \mathrm{Res}(A,h)=A(\rho_1)A(\rho_2)=1.
$$

For a nonreal atom the same product is $|A(\rho_1)|^2>0$, so its
unit resultant is also $1$. Thus every atom of a successful no-real-root
completion has resultant $+1$; permitting $-1$ during local search does
not supply another successful branch.

The sign test is necessary. It is not sufficient for $F$ to have no
real roots, even when applied to every atom.

## 2. All nonreal atoms have discriminant minus three

Write $\Delta=B^2-4C<0$. For real $t$,

$$
              h(t)=\left(t+\frac B2\right)^2-\frac\Delta4.
$$

If $\Delta\le-4$, every factor $h(\alpha)$ at a root $\alpha$ of
$A$ is at least one. Equality can occur only at the single point
$-B/2$, and only when $\Delta=-4$. Since $g\ge2$ and the roots
of $A$ are distinct, at least one factor is strictly greater than one.
Consequently

$$
                  \mathrm{Res}(A,h)=\prod_{A(\alpha)=0}h(\alpha)>1.
$$

The discriminant of a monic integer quadratic is zero or one modulo
four. The only remaining negative discriminant is $-3$. Therefore
every nonreal atom is exactly

$$
                    h_b(T)=(T+b)^2+(T+b)+1,
                    \qquad b\in\mathbb Z.
$$

Define the single integer polynomial

$$
                     P_A(Z)=\mathrm{Res}_T(A(T),h_Z(T))-1.
$$

It is monic of degree $2g$: over the roots of $A$, the resultant is
the product of the $g$ monic quadratics
$Z^2+(2\alpha+1)Z+\alpha^2+\alpha+1$.
It is therefore not the zero polynomial. Its integer roots are in
bijection with all the nonreal atom candidates, with at most $2g$
distinct candidates in total.

Construct $P_A$ by a polynomial Sylvester determinant, or by the shared
quadratic norm table. Factor it over $\mathbb Q$, retain its linear
factors with integer roots, and form the corresponding $h_b$. This
acquires the entire branch, with no coefficient-height cutoff and no
scan through constant-term lifts. An optional prescribed residue
$C\equiv R\pmod N$ is tested on the resulting finite list.

The restriction $g\ge2$ matters: for a linear anchor the quadratic
$(T-\alpha)^2+1$ has resultant one at its integer root $\alpha$.

## 3. Reducible atoms and the full quadratic torsion branch

A reducible monic integer quadratic has the form

$$
                         h=(T-m)(T-n),\qquad m,n\in\mathbb Z.
$$

For a no-real-root completion, Section 1 gives $A(m),A(n)<0$.
They are integers whose product is one, so

$$
                              A(m)=A(n)=-1.
$$

Conversely, every unordered pair, with repetition allowed, of integer
roots of $A+1$ gives a reducible quadratic with unit resultant. It
does not automatically give a successful completion. There are at
most $g(g+1)/2$ such quadratics. Factoring $A+1$ and retaining its
integer linear roots acquires all of them without a height bound.

There is also a finite real irreducible branch. If $h$ is real
irreducible and $\theta$ is its class in $\mathbb Q[T]/(h)$, then
$A(\theta)$ can be a root of unity only when it is $1$ or $-1$.
The completion sign test excludes $1$. Hence

$$
 A(\theta)\text{ is torsion}
           \quad\Longleftrightarrow\quad h\mid A+1
$$

within this real irreducible, no-real-root completion branch.
All such atoms are exactly the real irreducible monic quadratic
factors of $A+1$. There are at most $\lfloor g/2\rfloor$ of them,
and the same rational factorization acquires them.

For comparison, there is a uniform independent catalogue for every
irreducible quadratic torsion-value atom. In an imaginary quadratic
field, the algebraic integer $w=A(\theta)$ with norm one has
$|w|=1$. Its trace is an integer between $-2$ and $2$, so its order
is one of $1,2,3,4,6$. In a real quadratic field a torsion element is
$\pm1$. Thus every such $h$ divides $A^{12}-1$. Conversely, an
irreducible monic quadratic factor of $A^{12}-1$ has a root-of-unity
value of $A$, and its resultant is a unit. Factoring this degree-$12g$
polynomial gives the same complete torsion catalogue before the
completion sign filters. The discriminant argument above is the
sharper nonreal specialization for a simple totally real anchor.

## 4. The exact remaining arithmetic branch

After the acquired branches have been removed, an atom is a monic
real irreducible quadratic

$$
                  h=T^2+BT+C,\qquad B^2-4C>0
$$

whose two roots both lie in $\{t:A(t)<0\}$. Its value $A(\theta)$
is an integral, totally negative, norm-one unit of the real quadratic
order $\mathbb Z[\theta]$, and is not $-1$. Norm one gives an
inverse in that order by the integer multiplication-matrix adjugate.
It is a non-torsion unit.

The literal remainder gives another exact form of the condition.
Compute

$$
                          A(T)\equiv uT+v\pmod h.
$$

Then this remaining branch has

$$
 \begin{gathered}
 u\ne0,\qquad v^2-Buv+Cu^2=1,\\
 v+u\rho_1<0,\qquad v+u\rho_2<0,\qquad
                         2v-Bu\le-3.
 \end{gathered}
$$

Indeed, $u=0$ would force $v=-1$ by the norm and sign conditions,
which is the already acquired divisor-of-$A+1$ branch. For $u\ne0$
the two conjugate unit values are distinct and negative. Their product
is one, so their integer sum is strictly less than $-2$.
Equivalently, for an integer $t\ge3$,

$$
                    h\mid A^2+tA+1,
                    \qquad t=Bu-2v.
$$

The latter display does not acquire or bound the number of values of
$t$ to search. It identifies the remaining non-torsion unit parameter.

For a Gram anchor, all roots of $A$ are negative. Every real root of
an admissible atom is therefore negative too, so $B>0$ and $C>0$.
When $g$ is even, $\{A<0\}$ is contained between the extreme roots
of $A$. With diagonal lifts $D_i\ge3$, the elementary tridiagonal
spectral bound puts those roots in

$$
             [-\max_i D_i-2,\,-\min_i D_i+2].
$$

In this even-degree case the atom coefficients consequently satisfy
$0<B<2(\max_iD_i+2)$ and $0<C<(\max_iD_i+2)^2$.
For odd $g$, $A$ is negative on the unbounded interval to the left of
its smallest root, so this bounded-interval argument does not apply.
These numerical bounds alone would not make a direct enumeration
polynomial in the bit length of $N$. The later integer-hull catalogue
does acquire the entire bounded search in polynomial work.

## 5. Full acquisition cost and the actual product-source law

Let the supplied coefficients of $A$ have bit length at most $L$.
The polynomial $P_A$ has degree $2g$ and polynomial coefficient bit
length in $g,L$: its Sylvester determinant has polynomial dimension,
bounded-degree polynomial entries, and polynomial coefficient heights.
The same is true of $A+1$ and $A^{12}-1$. The actual
[polynomial factorization algorithm over the rationals](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf)
therefore acquires the finite lists in polynomial bit work, including
their output coefficients. Rational-root filtering and pairing the
integer roots are polynomial operations. No integer factorization or
unknown unit group is used.

The union of the nonreal, reducible and real torsion branches has at
most

$$
              L_g=2g+\frac{g(g+1)}2+\left\lfloor\frac g2\right\rfloor
$$

quadratic candidates. For the following source observation, fix the
public anchor before splitting its hidden constant-term root. Let
$N=pq$ be the fixed product of two distinct odd primes, write
$G=\mathrm{QR}_N$, and use
the Gram product source with $s\ge2$. Conditional on this anchor,
the tuple $(R_1,\ldots,R_s)$ is uniform subject to
$\prod_iR_i=A(0)$. Each individual $R_i$ is still uniform on $G$.

The finite catalogue determines at most $L_g$ constant-term residues
modulo $N$. A union bound therefore gives

$$
 \Pr[\text{some target }R_i\text{ is the constant term of a catalogue atom}
          \mid A]
                  \le \frac{sL_g}{|G|}.
$$

The bound allows every public choice among the catalogue atoms; it
does not assume the targets are mutually independent. It requires
that the anchor, including its integer lifts, was fixed before the
product-split targets. It does not apply to a later anchor chosen
adaptively from all the target images, to $s=1$, or to a different
public-image source. Proper factor exits in acquiring the source are
separate earlier successes.

When $g$ and $s$ are polynomial in $n=\mathrm{bitlength}(N)$, the
displayed hit probability is exponentially small in $n$, since
$|G|=(p-1)(q-1)/4\ge N/9$. Thus acquiring these complete local
branches does not make the same fixed-anchor target source useful on
them at inverse-polynomial rate. This is a bound for the specified
source event, not a lower bound for
factoring or for other constructions. The positive acquisition result
is the complete finite catalogue and the exact reduction to the real
non-torsion branch. Joint compatible-atom construction, its admission
law, and the later real-root condition are not supplied by this note.
All proofs and bit-cost claims here are ordinary; no new Lean module
is asserted.
