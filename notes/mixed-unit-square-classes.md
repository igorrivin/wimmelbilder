# Explicit squareclass control in the mixed degree-seven family

The seven nonempty products of the three mixed-family units need not
contain a square. Public CRT choices can force all seven to be
nonsquares, while preserving the original independent seed images,
mixed signature, common ideal direction and polynomial construction
cost. The obstruction is detected modulo four.

A different public choice removes this local obstruction. In that
case, if all seven products remain nonsquares, they generate an
everywhere unramified extension of degree eight. This is a structural
dichotomy, not a polynomial method for finding a square or computing
the class group. All local/order and number-field arguments below are
ordinary mathematics; no numerical experiment is used.

The [finite companion](../formalization/Wimmelbilder/MixedUnitSquareClasses.lean)
checks the literal ring defects, denominator-clearing identities and
exact divisibility criterion for the three characteristic-two
numerators and the septic $X^7+X^3+1$. Its
[scope note](mixed-unit-square-classes-formalization.md) leaves the
local-order interpretation, CRT construction, number-field square
tests, saturation, class-field consequences and all costs ordinary.

## 1. A fully acquired obstructed subfamily

Let $N>3$ be odd with $\gcd(N,6)=1$, after the existing small-prime
factor exits. Acquire the four independent unit seeds of the
[mixed-signature construction](mixed-signature-quadratic-seed-family.md),
and expose their squares $\sigma_0,\ldots,\sigma_3$. Let
$u\in[0,N)$ represent $\sigma_0$.

For $i=1,2,3$, use the CRT to choose $t_i\in[0,12N)$ with

$$
 t_i\equiv\sigma_i-u^2\pmod N,\qquad
 t_i\equiv0\pmod3,\qquad t_i\equiv i\pmod4,
$$

and set $c_i=t_i+12Ni$. These are distinct positive multiples of
$3$, satisfy $c_i<48N$, and have residues $1,2,3$ modulo four.
Choose $A_0\in[0,6N)$ by

$$
 A_0\equiv3\left(u\prod_{i=1}^3\sigma_i\right)^{-1}\pmod N,
 \qquad A_0\equiv1\pmod6,
$$

and set $A=A_0+6N$. Thus $A$ is odd, $6N<A<12N$, and
$a=3/A$ lies in $(0,1/2)$. Define

$$
 P(T)=T\prod_{i=1}^3(T^2+c_i),\qquad
 F(T)=A P(T+u)-3.
$$

The previous proofs apply literally: before translation the polynomial
is primitive and Eisenstein at $3$, its derivative is strictly positive
on the real line, and $F(0)\equiv0\pmod N$. If
$P(\gamma)=a$ and $K=\mathbb Q(\gamma)$, then $[K:\mathbb Q]=7$
and its signature is $(1,3)$. For $J=(\gamma)$, the actual units

$$
 U_i=\frac{\gamma^2+c_i}{\gamma^2}
$$

have norm one, and their modular images are
$\sigma_i\sigma_0^{-2}$. Their formation uses the supplied small
atoms, as before. All CRT choices and original coefficients have
$O(n)$ bits, with $n=\mathrm{bitlength}(N)$; post-seed construction
is deterministic polynomial work. Seed acquisition has its existing
expected polynomial cost and proper-factor exits.

These modified lifts use only the exposed squares. They preserve
every conditional private-root fiber. In the semiprime case, the
[constant-probability modular coverage theorem](mixed-unit-image-coverage.md)
also remains unchanged, because the three modular images are unchanged.

## 2. A rational square root cannot hide a denominator at two

Write $\mathbb Z_{(2)}$ for rationals with odd denominator and put

$$
 R=\mathbb Z_{(2)}[\gamma]
   \simeq\mathbb Z_{(2)}[T]/(P(T)-a),
 \qquad \overline R=R/2R.
$$

This is a free module with basis $1,\gamma,\ldots,\gamma^6$.
Since $A$ is odd, $a$ is a unit in $\mathbb Z_{(2)}$. The product
equation consequently makes $\gamma$ a unit in $R$.

Let $z$ denote the image of $\gamma$ in $\overline R$. In
characteristic two put $Q(T)=\prod_i(T+\overline c_i)$. The
reduced defining polynomial and its derivative are

$$
                   \overline f(T)=TQ(T)^2+1,
                   \qquad \overline f'(T)=Q(T)^2.
$$

They are coprime, since their displayed difference is $1$.
Thus $\overline f$ is squarefree and $\overline R$ is reduced.
In particular, an element of $\overline R$ whose square is zero
must itself be zero. No factorization of this polynomial is required.

Suppose $W\in R$ and $y\in K$ satisfy $y^2=W$. In the rational
power basis write $y=2^{-e}y_0$, where $e\ge0$, $y_0\in R$,
and, if $e>0$, $y_0\notin2R$. If $e>0$, reducing
$y_0^2=2^{2e}W$ modulo two gives a nonzero element of
$\overline R$ with square zero, a contradiction. Therefore $y\in R$.
This proves the needed denominator guard directly, without computing
a maximal order.

## 3. The actual modulo-four defect

For an integer $c$ equal to one of the $c_i$, set

$$
 U(c)=1+c\gamma^{-2},\qquad B(c)=1+c\gamma^{-1},
 \qquad
 D(c)=-c\gamma^{-1}-\frac{c(c-1)}2\gamma^{-2}.
$$

The integer $c(c-1)/2$ makes $D(c)$ an actual element of $R$, and
direct expansion gives

$$
                         U(c)=B(c)^2+2D(c).
$$

The image of $B(c)$ in $\overline R$ is a unit. For even $c$ it
is $1$. For odd $c$ it is $(z+1)/z$; here $z$ is a unit, and
$z+1$ is a unit because the presence of this odd $c_i$ gives
$\overline f(1)=1$. Define the defect

$$
                 \delta(c)=\overline{D(c)}\,
                               \overline{B(c)}^{-2}
                               \in\overline R.
$$

It has the following exact table:

| $c\bmod4$ | $\delta(c)$ |
|---|---|
| $0$ | $0$ |
| $1$ | $z/(z+1)^2$ |
| $2$ | $z^{-2}$ |
| $3$ | $(z+1)^{-1}$ |

For $S\subseteq\{1,2,3\}$ put $W_S=\prod_{i\in S}U_i$ and
$B_S=\prod_{i\in S}B(c_i)$. Expanding the actual product modulo
four, all terms involving two factors $2D(c_i)$ vanish. Hence

$$
 \overline{\frac{W_S-B_S^2}{2}}\,\overline{B_S}^{-2}
                         =\sum_{i\in S}\delta(c_i).
$$

The quotient by two here is in $R$, before reduction modulo two;
it is not division by two inside $\overline R$.

If $W_S=y^2$ in $K$, Section 2 gives $y\in R$. Reduction modulo
two gives $\overline y^2=\overline{B_S}^2$. Reducedness implies
$y-B_S\in2R$. Writing $y=B_S+2v$ then shows
$W_S-B_S^2\in4R$. Consequently every actual square must satisfy

$$
                           \sum_{i\in S}\delta(c_i)=0.
$$

Conversely, this last equality says exactly that $B_S$ is a root
of $W_S$ modulo four. It is not a converse for squareness in $K$.

## 4. All seven products fail in the chosen subfamily

For residues $1,2,3$, multiply a putative $\mathbb F_2$-linear
relation among the three nonzero defects by the unit
$z^2(z+1)^2$. Its numerator is

$$
 \lambda_1 z^3+\lambda_2(z^2+1)+\lambda_3(z^3+z^2)
  =(\lambda_1+\lambda_3)z^3
     +(\lambda_2+\lambda_3)z^2+\lambda_2.
$$

No nonzero polynomial of degree at most three vanishes in the
degree-seven quotient $\overline R$. Thus $\lambda_2=0$, then
$\lambda_3=0$, then $\lambda_1=0$. The defects are independent.
Every nonempty subset has nonzero defect and hence gives a nonsquare
$W_S$ in $K$.

This is a uniform theorem for the displayed public CRT construction,
not a claim about every permissible lift in the mixed family. It also
does not limit other factoring exits. It shows concretely that modular
coverage and algebraic squareclass dependence are different properties:
the former still occurs with probability greater than $2/5$ in the
semiprime source, while the latter never occurs among these seven tests.

There is also an exact saturation consequence. The positive-norm unit
group of this signature-$(1,3)$ field is torsion-free of rank three;
the odd field degree and positive norm exclude the only possible
nontrivial root of unity, $-1$. The $U_i$ are multiplicatively
independent: in this torsion-free group, divide a putative nonzero
integer relation by the largest common power of two in its exponents.
Its odd coordinates would make a nonempty squarefree product a square,
contradicting the theorem. Consequently
$\langle U_1,U_2,U_3\rangle$ has finite index in it. This index is
odd: an even index would make the three generator columns dependent
modulo two in an integral basis of that unit group, again producing
a forbidden square product. Thus this subgroup is already saturated
at two. This is a structural conclusion, not an acquired fundamental
unit basis or index computation; blindly repeating the same first
halving step cannot create a missing square relation.

## 5. A public local repair and its precise global alternative

Instead choose every $c_i\equiv0\pmod8$, while retaining
$c_i\equiv0\pmod3$ and $c_i\equiv\sigma_i-u^2\pmod N$.
Canonical CRT representatives modulo $24N$, followed by successive
multiples of $24N$, give distinct positive $c_i<96N$. Keep the same
odd $A$ construction. Every earlier source, norm and ideal property
is preserved at the same polynomial description and construction cost.

Now $U_i\in1+8R$. In the two-adic completion $\widehat R$, each
such element has a square root. Here is a direct lifting proof. Start
with $x_3=1$, so $x_3^2\equiv U_i\pmod{2^3}$. Given
$x_k^2\equiv U_i\pmod{2^k}$, choose $\epsilon\in R$ whose
reduction modulo two cancels $(x_k^2-U_i)/2^k$, and set

$$
                       x_{k+1}=x_k+2^{k-1}\epsilon.
$$

Since $x_k\equiv1\pmod2$ and $k\ge3$, the square changes by
$2^k\epsilon$ modulo $2^{k+1}$. The sequence converges to a root
in $\widehat R$, and hence in every completion of $K$ above two.
This acquires local roots to any supplied finite precision in
polynomial work in that precision; it does not produce a root in $K$.

There is nevertheless an exact global conclusion. Each $U_i$ is a
global unit, so at an odd finite place the polynomial $X^2-U_i$ has
unit discriminant $4U_i$; its quadratic extension is unramified or
trivial. At two it is split by the preceding local root. At the unique
real embedding, $\gamma>0$ and $c_i>0$, so $U_i>0$ and no real
place becomes complex. Thus

$$
                  E=K(\sqrt{U_1},\sqrt{U_2},\sqrt{U_3})
$$

is an abelian extension unramified at every finite and infinite place.
If the three squareclasses are independent, elementary Kummer theory
gives $\mathrm{Gal}(E/K)\simeq(C_2)^3$. The Hilbert class field
theorem then makes this group a quotient of the ordinary ideal class
group, so its two-rank is at least three. These standard implications
are stated in [Milne, *Class Field Theory*, Theorem 0.4 and Appendix A,
Theorem A.3](https://www.jmilne.org/math/CourseNotes/CFT.pdf).

Therefore, for this repaired subfamily, either one of the seven square
tests succeeds, or the ordinary class group has two-rank at least
three. No class group is computed by this argument, and no upper bound
on that rank or probability of the first alternative is proved.
The repair removes the explicit local obstruction; it does not yet
acquire a useful squareclass dependence at a proved positive rate.

The later [density theorem](mixed-unit-square-density.md) gives an
upper bound for this actual source: the square alternative has
probability $O(N^{-1/2}\log N)$ for all compatible $O(N)$-sized
parameters, including these repaired lifts. Thus the unramified
extension alternative predominates under that seed law. This does
not exclude different larger-height constructors or changed sources.
