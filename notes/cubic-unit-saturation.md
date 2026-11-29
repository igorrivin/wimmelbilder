# Acquiring full unit groups from supplied short units

In the complex cubic family already constructed here, the supplied short
unit has only polynomial index in the positive-norm unit group. Exact
power-root tests therefore acquire a fundamental unit and the exact
exponent of the supplied unit in polynomial bit work. This does not
require a maximal order, an ideal factorization, or a general regulator
algorithm. Section 6 extends the construction to a fixed odd degree
with one real place and a supplied full-rank collection of short units.

The construction changes what is acquired in the fixed field. Section 8
also acquires the complete monic-quadratic unit search within a supplied
coefficient-bit budget. It does not find arbitrary unrestricted modular
exponents, increase the probability that the old unit is a square, or
improve the complete factoring bound. The algorithm, number-field and
cost proofs below are ordinary mathematics. The narrow
[finite companion](cubic-unit-saturation-formalization.md) checks the
real-gap arithmetic, the resulting root-index bound, and the odd/even
power-readout identities. It does not formalize the unit-group
constructor, lattice packing, bounded-height search or their costs.

## 1. The actual input and an explicit index bound

Let $A>6$ and $c>0$ be integers with $\gcd(A,3)=1$ and $3\mid c$.
Put $a=3/A$ and let $\gamma$ be the positive real root of

$$
 f(T)=T^3+cT-a.
$$

The primitive polynomial $Af(T)$ is Eisenstein at three. Its derivative
is positive on the real line, so its field $K$ has signature $(1,1)$.
The [mixed-family ideal calculation](mixed-signature-quadratic-seed-family.md)
applies with one quadratic atom and proves that

$$
 U=\frac{\gamma^2+c}{\gamma^2}
$$

is a global unit of norm one. In the real embedding, $U>1$.
An integral defining element is $\beta=A\gamma$, with monic polynomial

$$
 g(T)=T^3+A^2cT-3A^2.
$$

The positive-norm unit group is infinite cyclic. Indeed the unit rank is
one, the only roots of unity in a cubic field are $\pm1$, and $-1$ has
negative norm. Write its unique real generator greater than one as
$\varepsilon$. There is a unique integer $k\ge1$ such that
$U=\varepsilon^k$.

There is an elementary uniform gap above one. The two complex
conjugates of $\varepsilon$ have absolute value
$\varepsilon^{-1/2}<1$, since its norm is one. The nonzero algebraic
integer $\varepsilon-1$ has nonzero integer norm, whence

$$
 1\le|\mathrm N(\varepsilon-1)|
   =(\varepsilon-1)|\varepsilon'-1|^2
   <4(\varepsilon-1).
$$

Thus $\varepsilon>5/4$ and, in particular, $\varepsilon^4>2$.
No numerical approximation to its logarithm is used.

The supplied $a<1$ and $c>0$ imply $0<\gamma<1$. From
$\gamma=a/(\gamma^2+c)$ we obtain

$$
 \gamma\ge\frac{a}{c+1},\qquad
 U\le1+\frac{c(c+1)^2}{a^2}
   <Z:=1+A^2c(c+1)^2.
$$

Compute the positive integer $H=\mathrm{bitlength}(Z)$. Then
$U<2^H$. If $k\ge4H$, the strict inequality
$\varepsilon^4>2$ would give $U>2^H$. Consequently

$$
                         1\le k<4H.
$$

If $L$ is the total bit length of $A,c$, then $H=O(L)$. The bound is
public and directly computable from the supplied coefficients.

## 2. A finite exact algorithm for the generator

For each integer $1\le j\le4H$, factor

$$
                         X^j-U\in K[X]
$$

and test whether it has a linear factor over $K$. Use the exact
number-field polynomial-factorization algorithm of
[A. K. Lenstra, Theorem 4.5](https://ir.cwi.nl/pub/2541/2541D.pdf).
Its input is the supplied monic integral defining polynomial $g$ and
the rational coordinates of $U$. The theorem is polynomial in these
input sizes and in the polynomial degree. Section 4.4 uses the full
defining-polynomial discriminant as a denominator bound; no factorization
of that discriminant is required.

Every root $W\in K$ of one of these polynomials is a global unit.
It is integral because $W^j=U$ and $U$ is integral; applying the same
argument to $W^{-1}$ and $U^{-1}$ proves that its inverse is integral.
Its norm is therefore $1$ or $-1$. Compute that norm exactly by a
three-dimensional multiplication matrix. If it is $-1$, then $j$ is
even and replacing $W$ by $-W$ retains $W^j=U$ and makes its norm one.
In a field of signature $(1,1)$ the sign of the norm equals the sign
at the real place, so this selects the positive root without a numerical
sign test. Necessarily $W>1$ in the real embedding.

It follows that $W=\varepsilon^e$ for some positive integer $e$, and
$je=k$. Thus the integers $j$ for which a linear factor exists are
exactly the positive divisors of $k$. The largest successful $j$ is
therefore $k$ itself, and its positive root is $\varepsilon$.

This computes the entire positive-norm unit group
$\langle\varepsilon\rangle$, not merely a subgroup or a relation.
Adjoining $-1$ gives the full unit group. All returned identities,
including $\varepsilon^k=U$, are verified by exact arithmetic in
$\mathbb Q[T]/(g)$.

## 3. Complete coefficient and operation costs

There are $4H=O(L)$ tests, each of degree $O(L)$. The coefficients of
the defining polynomial and the initial unit have $O(L)$ bits in
fixed degree. The polynomial-factorization theorem therefore gives
polynomial total bit work, including its intermediate factors and
the tests for linear factors.

For clarity, there is also a uniform bound on every extracted root's
coordinates; repeated root extraction does not create an unpriced
height recurrence. A positive root $W$ satisfies

$$
 1<W\le U,\qquad |W'|=|W''|=W^{-1/2}\le1.
$$

The trace/Lagrange numerator from the
[safe square-readout proof](mixed-unit-square-readout.md) applies to
any algebraic integer $W$:

$$
 H_W(\beta)=g'(\beta)W,
 \qquad H_W(T)=\sum_{j=1}^3
      W_j\frac{g(T)}{T-\beta_j}\in\mathbb Z[T],
 \qquad\deg H_W<3.
$$

If $B_\beta$ bounds the absolute values of the three roots of $g$,
each coefficient is at most $3U(1+B_\beta)^2$ in absolute value.
The elementary root bound $B_\beta\le1+\max|g_i|$ makes these
integer coefficients $O(L)$ bits. Inverting $g'$ modulo the separable
monic cubic $g$ has $O(L)$-bit rational coefficients as well, by the
fixed-size resultant/adjugate formulas. Hence $W$ has $O(L)$-bit
rational coordinates in the supplied power basis. Norms, sign choices,
and the final exponent verification are polynomial bit operations.

These bounds also justify a prime-peeling implementation, but the
finite list of all $j\le4H$ already supplies a complete algorithm.
No real regulator or maximal-order basis is an algorithmic input.

## 4. Safe modular evaluation and the original private root

Suppose the actual public source supplies a unit $u\pmod N$ with
$u^3+cu=a\pmod N$, and $A$ is a unit modulo the odd $N$. The
integral model has public root $m=Au$. Compute

$$
 D=\gcd(g'(m),N)
   =\gcd(A^2(3u^2+c),N).
$$

A proper gcd is a verified factor; $D=N$ is a public failure of
this evaluator, requiring a separate continuation or a fresh trial.
For $D=1$, compute the actual integer numerator $H_\varepsilon$
above and set

$$
 \bar\varepsilon=H_\varepsilon(m)\,g'(m)^{-1}\pmod N.
$$

This evaluates the generator in the order localized at $g'(\beta)$.
It does not reduce arbitrary rational coordinate denominators modulo
$N$. The integral-numerator argument supplies the map on algebraic
integers, and the unit inverse ensures that $\bar\varepsilon$ is a
modular unit. Exact evaluation preserves
$\bar\varepsilon^k=\bar U$.

Let $z$ be the retained fresh private root of $\bar U$. For example,
if $u^2+c=\sigma=h^2$ was the exposed square, then $z=h/u$.
The field, $k$, generator extraction and derivative gate depend only
on public data. Therefore they preserve the conditional full root
fiber of $z$ on every branch where the map is defined.

If $k$ is even, $Y=\bar\varepsilon^{k/2}$ is a public square root
of $\bar U$. For a distinct semiprime, comparing it with $z$ gives
a proper factor with conditional probability exactly one half. For an
odd input with more distinct prime factors the usual root-kernel law
gives $1-2^{1-\omega(N)}$. A failed private comparison needs a fresh
trial unless a separately tracked independent root direction is available.

If $k$ is odd, there is instead an exact transport of the same private
root:

$$
                  z_\varepsilon
                    =z\,\bar\varepsilon^{(1-k)/2},
             \qquad z_\varepsilon^2=\bar\varepsilon.
$$

Conditional on the public transcript, this is a bijection of the two
root fibers, so it preserves the existing private randomness. It does
not create a second independent seed. The extracted generator is then
itself a public square modulo $N$, despite not being a square in $K$.

## 5. What remains after full saturation

Any further global positive-norm unit in this same field is exactly
$\varepsilon^e$ for an integer $e$. Thus allowing arbitrary rational
quadratic coordinates does not enlarge the attainable modular unit
subgroup beyond $\langle\bar\varepsilon\rangle$. It can change the
presentation, but the missing prescribed-image operation is still

$$
                        \bar\varepsilon^e=R\pmod N
$$

for the desired fresh public image $R$. Without an expanded-height
budget, the generator computation does not acquire such an exponent,
recognize its existence efficiently, or give a large subgroup-density
bound. This unrestricted modular representation problem is distinct
from exact relations in the characteristic-zero field. Section 8
supplies a complete algorithm when a coefficient-bit budget is imposed.

Finally, $U$ is a square in $K$ exactly when the computed $k$ is even.
The single test $X^2-U$ already recognizes that event. Full saturation
acquires more algebraic structure but does not enlarge that event or
prove a better fixed-input probability for it. The
[exceptional cubic construction](cubic-square-construction.md) forces
the event once its modular quartic has been solved; that modular search
is not performed by the saturation algorithm above.

## 6. Fixed-rank saturation without a regulator oracle

The same principle applies when $K$ has fixed degree $d=2r+1$ and
signature $(1,r)$, with $r\ge1$ fixed. Suppose the input supplies
an integral primitive element $\beta$, its monic irreducible polynomial,
and $r$ multiplicatively independent positive-norm global units
$U_1,\ldots,U_r$ in the power basis. These are actual units and an
actual full-rank family, not arbitrary norm-one elements. Their
independence is proved for the degree-seven modulo-four family in
[mixed-unit-square-classes.md](mixed-unit-square-classes.md); for a
general supplied family it can be checked by the already acquired
exact atom-relation algorithm. Integrality and norm can be checked
by their characteristic polynomials in fixed degree.

Let $E^+$ be the positive-norm unit group. It is free abelian of rank
$r$. Use the weighted complex logarithm coordinates

$$
 \lambda(W)=(2\log|\sigma_1(W)|,\ldots,
                         2\log|\sigma_r(W)|).
$$

The real logarithm is $-\sum_j\lambda_j(W)$. These logarithms are
used only in the proof; the algorithm does not numerically compute a
regulator or lattice of logarithms.

There is an explicit gap for every nonidentity $W\in E^+$. Put

$$
 \delta=\frac1{4\cdot3^{d-1}},\qquad
                         \eta=\frac{\delta}{2r}.
$$

If $\|\lambda(W)\|_\infty<\eta$, then the absolute value of every
embedding logarithm is at most $\delta$. Positivity at the real place
and integrality give the contradiction

$$
 1\le|\mathrm N(W-1)|
 \le(e^\delta-1)(e^\delta+1)^{d-1}
 \le2\delta\,3^{d-1}=\tfrac12.
$$

Here $e^\delta-1\le2\delta$ and $e^\delta+1\le3$ follow from
$0<\delta\le1/4$. Thus distinct unit logarithms have sup-distance
at least $\eta$.

Acquire a public integer $H\ge1$ bounding every supplied
$|\lambda_j(U_i)|$. This needs no transcendental calculation. For
example, if the defining polynomial's coefficients have at most $n_0$
bits and the unit coordinates, in a common-denominator presentation,
have at most $L_0$ bits, the integer

$$
                  H=2d\bigl(L_0+d(n_0+1)+d+2\bigr)
$$

is sufficient. The root bound $|\sigma(\beta)|\le1+2^{n_0}$ bounds
all upper embedding logarithms from the coordinate formula; norm one
bounds each negative logarithm by the sum of the other upper bounds.

One representative of every coset of
$\langle U_1,\ldots,U_r\rangle$ in $E^+$ has a logarithm in the
half-open parallelepiped spanned by the supplied units. It lies in
$[-rH,rH]^r$. Partitioning this box into cubes of side $\eta/2$
and using the gap bounds the actual index by the explicit integer

$$
 [E^+:\langle U_1,\ldots,U_r\rangle]
 \le B:=\left(2+\left\lceil\frac{4rH}{\eta}\right\rceil\right)^r.
$$

This is polynomial in the supplied size for fixed $r$. The
parallelepiped and its points are not enumerated by the algorithm.

Maintain a multiplicatively independent basis $V_1,\ldots,V_r$ of
the subgroup already acquired, initially the supplied basis. For each
prime $p\le B$ and each nonzero vector
$e\in\{0,\ldots,p-1\}^r$ whose first nonzero coordinate equals one,
factor

$$
                          X^p-\prod_i V_i^{e_i}
$$

over $K$. A linear root is again a unit by integrality of it and its
inverse. Choose its positive-norm sign as in Section 2. If $j$ is the
first nonzero coordinate, replace $V_j$ by this root $W$. The identity

$$
                  W^p=V_j\prod_{i\ne j}V_i^{e_i}
$$

shows that the new independent basis contains the old subgroup and
enlarges it by index exactly $p$: in the old basis coordinates its
new vector has $j$th coordinate $1/p$. Restart the tests after such
an enlargement.

If the current subgroup is proper, its finite quotient in $E^+$ has
an element of some prime order $p\le B$. A representative $W$ then
satisfies $W^p=\prod_iV_i^{a_i}$. Reduce the exponents modulo $p$
by dividing $W$ by known unit powers. The resulting vector is nonzero,
since $E^+$ is torsion-free. Multiplying it by a nonzero scalar modulo
$p$ and applying the same integer corrections normalizes its first
nonzero coordinate to one. Hence one of the listed polynomial tests
must succeed. When all tests fail, the acquired subgroup is exactly
$E^+$, so this is a complete saturation algorithm.

Each successful replacement decreases the remaining index by at least
two. There are at most $\lfloor\log_2B\rfloor$ replacements. One
complete scan uses at most $B^{r+1}$ tests, and primes up to the
numerical polynomial bound $B$ can be generated with polynomial work.

All element heights are also paid. A replacement has logarithm
$p^{-1}\sum_i e_i\lambda(V_i)$, so the maximum absolute logarithm
in the current basis grows by at most the fixed factor $r$ per
replacement. Throughout it is at most $H B^r$, a convenient polynomial
upper bound. Products supplied to a test have exponents below $B$,
so their embedding logarithms have polynomial size as well. For each
integral element, the trace/Lagrange numerator $g'(\beta)W$ bounds its
power-basis coordinate bits polynomially in these logarithmic bounds
and the supplied field size, exactly as in Section 3 with degree $d$.
Lenstra's factorization theorem therefore prices every degree-$p$
test and its outputs in polynomial bit work. Literal field arithmetic
and the recorded replacement identities suffice; a maximal order,
integer norm factorization, regulator oracle or expanded infinite unit
search is not required.

A final exact normalization keeps the output basis short relative to
the original units. Track each replacement's rational exponent column
in the original independent basis. These columns generate an
overlattice $\mathcal L\supseteq\mathbb Z^r$, whose index
$D=[\mathcal L:\mathbb Z^r]$ is the product of the successful
primes and is at most $B$. Therefore $D\mathcal L$ is an integer
lattice containing $D\mathbb Z^r$. Its reduced column Hermite normal
form has basis columns $h_j$ with entries of absolute value at most
$D$. This follows from the pivot bounds supplied by $D\mathbb Z^r$
and the reduced off-diagonal entries. The fixed-rank integer-lattice
calculation is polynomial in its binary input.

For each column, factor

$$
                         X^D-\prod_iU_i^{h_{ij}}.
$$

Its positive unit root is guaranteed to exist because
$h_j/D\in\mathcal L$. These roots form a full basis: their actual
rational exponent columns are the basis $h_j/D$, since positive-unit
logarithms are injective. The input powers have numerical exponents
at most $B$ and polynomial coefficient height, and the polynomial
degree is $D\le B$, so all these extractions are paid. This avoids
computing potentially large canceling products in an arbitrary basis.
Every normalized basis logarithm now has sup-norm at most $rH$.

The fixed-degree qualification is essential. The index bound and the
enumeration exponent depend on $r$; this is not a polynomial bound
uniform in a growing field degree, and it does not by itself replace
the growing-degree parent epoch in the factoring bootstrap.

This acquires a full basis in the actual degree-seven modulo-four
family as well as in the cubic. In that septic family the supplied
units already have odd index, so this acquisition does not manufacture
a square relation among their original independent seed directions.
More generally, changing the basis through odd-index enlargements is
invertible modulo two and creates no new such dependence. The modular
representation and source-probability limitations of Section 5 remain.

## 7. An exact filter for rational quadratic candidates

For comparison with a search over rational quadratic atoms, return to
the cubic and write its coefficient as $c_0$ to avoid confusion. For
arbitrary rational $b,t$, put

$$
 q(\gamma)=\gamma^2+b\gamma+t,\qquad
 \chi=q(\gamma)/\gamma^2.
$$

The exact prescribed-norm equation is

$$
 \mathrm N(q(\gamma))=a^2
 \quad\Longleftrightarrow\quad
 t(t-c_0)^2+c_0b^2t+ab(b^2+c_0-3t)=0.
$$

It does not by itself make $\chi$ a global unit. Define
$\kappa=c_0/a$ and $h=1/a$. Since $\gamma^{-1}$ has minimal
polynomial $X^3-\kappa X^2-h$, the first two characteristic
coefficients of $\chi$ are exactly

$$
 T=3+\kappa b+\kappa^2t,
 \qquad
 S=3+2\kappa b+2\kappa^2t-3hbt-2h\kappa t^2.
$$

When the norm equation holds, its characteristic polynomial is
$X^3-TX^2+SX-1$. Thus $\chi$ is integral if and only if
$T,S\in\mathbb Z$, and in that case its inverse is integral too.
These two rational integrality tests are exactly the global-unit
condition, and hence exactly the desired ideal equality
$(q(\gamma))=(\gamma)^2$. They are polynomial acquired tests;
they are not a parametrization of their simultaneous solutions.
Every candidate passing them is already a power of the fundamental
unit acquired above.

There is also a pointwise admission restriction on two independent
prescribed images. Here let $N=pq$ with distinct odd primes. In a
complex cubic the positive unit group is
cyclic, so the two images must generate a cyclic subgroup of
$\mathrm{QR}_N$. If a prime $\ell$ divides both
$(p-1)/2$ and $(q-1)/2$, their images in the quotient
$\mathbb F_\ell^2$ must be linearly dependent. For two independent
uniform square images the exact dependence probability is

$$
              1-(1-\ell^{-2})(1-\ell^{-1})
                    =\ell^{-1}+\ell^{-2}-\ell^{-3}.
$$

The restriction holds even when the field is chosen after seeing the
two squares: it is a necessary property of the two prescribed group
elements themselves. It bounds this particular two-image constructor;
it does not preclude other factor exits or a different source law.

## 8. Enumerating all bounded-height quadratic atoms

The acquired basis also makes a bounded-height search executable.
Let $V_1,\ldots,V_r$ be the normalized full basis from Section 6, and
use the public bound $H'=rH$ on its weighted logarithm entries. The full
logarithm lattice has covolume at least $\eta^r$: open cubes of side
$\eta$ centered at its points are disjoint, so one such cube injects
up to its boundary into a fundamental quotient. Its volume cannot
exceed that quotient's volume. This is an elementary packing
inequality; the algorithm need not compute the covolume.

Let $L_1\ge1$ be a supplied bound on the sup-norm of a target unit's
weighted logarithm. The logarithm matrix has entries bounded by $H'$
and determinant of absolute value at least $\eta^r$. The cofactor
formula for its inverse therefore proves that the unique integer
exponent vector of every such unit satisfies

$$
 |e_i|\le
 E:=\left\lceil\frac{r!\,L_1(H')^{r-1}}{\eta^r}\right\rceil.
$$

Enumerate the actual integer box $[-E,E]^r$, compute
$W=\prod_iV_i^{e_i}$ by exact field arithmetic, and retain whichever
exact algebraic predicates are desired. Every target unit with the
stated bound is on this list. The list may include larger units;
this does not require comparing numerical logarithms at its boundary.
Its size and every element's expanded coordinate height are polynomial
in the supplied input sizes and numerical $L_1$ for fixed $r$.
When $H,L_1=O(n)$, the exponent bound is $O_d(n^r)$ and the list
has $O_d(n^{r^2})$ elements. This is a list-size bound, not a claimed
numerical exponent for the whole polynomial-factorization backend.

In particular, fix a numerical coefficient-bit budget $L_q\ge1$ for
a monic quadratic $q(T)=T^2+bT+t$, in the cubic or the existing
fixed-degree mixed family. A completely integer target bound is
available. Set

$$
 M=1+\max_i|g_i|,\qquad V=A M^{d-1},\qquad
 B_q=L_q+\mathrm{bitlength}(1+V+V^2),\qquad L_1=2dB_q.
$$

Here $g$ is the supplied monic polynomial of $\beta=A\gamma$.
Its root bound and $\mathrm N(\gamma)=a=3/A$ give
$|\gamma_j|\le M$ and $|\gamma_j^{-1}|\le V$. If the rational
coefficients have numerators and positive denominators of at most
$L_q$ bits, then

$$
 |q(\gamma_j)/\gamma_j^2|
 \le1+2^{L_q}V+2^{L_q}V^2<2^{B_q}.
$$

For a global norm-one unit, its other embeddings bound any negative
logarithm, so $L_1$ indeed bounds every weighted log coordinate.
It has size $O_d(L_q+\text{field input bit length})$ as a numerical
integer, and no logarithmic approximation is computed.

For each enumerated $W$, compute $q_W(\gamma)=\gamma^2W$ and use
its unique representation in the $\beta$ power basis to test, exactly:

- all coefficients above degree two vanish and the coefficient of
  $\beta^2$ equals $1/A^2$;
- $b=A$ times the coefficient of $\beta$, and the constant $t$, have
  the required rational or integer presentation and at most $L_q$ bits;
- any required divisibility conditions, such as $3\mid b,t$, hold;
- the actual localized modular evaluation equals the desired public
  image, with all required denominators verified to be units.

This lists **all** quadratics in the bit budget with
$(q(\gamma))=(\gamma)^2$ and positive norm $a^2$ satisfying those
tests. Conversely each retained element has that ideal and norm law
because $W$ is a positive-norm global unit. For integer quadratic
coefficients the modular test is simply $q_W(u)$, so it does not
require reducing an arbitrary rational representation of $W$, or
modularly evaluating any fundamental unit. The derivative gate in
Section 4 is not a premise of this enumeration and integer-quadratic
evaluation. A subsequent relation readout must retain its own actual
safe atom-evaluation interface.

Thus the earlier bounded quadratic-atom search in a supplied fixed
field no longer requires enumerating a numerical coefficient box or
assuming a conditional sampler. For any polynomial coefficient-bit
budget it has polynomial total work, given the supplied full-rank
short unit family. The allowance is a bit budget: unrestricted binary
power exponents may describe units whose expanded coefficients lie far
outside it.

This does not guarantee that a fresh independent target image appears.
If the field and candidate constraints are fixed before a uniform
target in $G=\mathrm{QR}_N$ is drawn, a list of $J$ candidates admits
that target with probability at most $J/|G|$. A field selected jointly
from several new images has a different acquisition problem; neither
this enumeration nor its packing proof establishes a good law for
that selection. No new complete factoring bound is claimed.
