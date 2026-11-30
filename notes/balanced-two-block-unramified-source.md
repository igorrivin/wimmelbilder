# Two acquired unramified classes in one field

Two balanced pairs of prime anchors permit a polynomial-cost
field-or-factor construction with two independent original-seed incidence vectors. The
targets are smaller constant squares within each pair. They avoid the
cross-prime incompatibility of prescribing the full determinant square
at every node and then demanding separate negative-unit prescriptions.

The output is a monic irreducible degree-thirteen field, two totally
positive elements, and explicit invertible square ideals in its written
order. Both associated quadratic algebras are everywhere unramified and
split at every real and dyadic place. No global relation between the two
classes, or probability of such a relation, is asserted.

## 1. Acquire the balanced pairs in one residue class

Let $`N=pq`$ for distinct odd primes.
Use the actual chart and rejection algorithm of the
[balanced prime-coordinate source](balanced-prime-coordinate-source.md)
with $`h=2`$, adding the public requirement that all four prime coordinates
have the same residue modulo sixteen. This requirement is part of each
epoch's final public gate. The parameters and saved roots remain private.

Here is the complete change to its counting argument. Write
$`n=\mathrm{bitlength}(N)`$ and take

$$
 D=2(256n)^4,\qquad T=256D.
$$

Handle $`N<2^{200}`$ by the existing fixed finite fallback and trial divide
through $`\min(T,\lfloor\sqrt N\rfloor)`$. If this does not return a
factor, both unknown prime factors exceed $`T`$ and $`N>T^2`$.
There are at least $`N/(8n)`$ primes in $`(N/2,N)`$. Partition them,
for the proof only, into their four square classes modulo $`N`$ and eight
odd residue classes modulo sixteen. A largest cell has at least
$`N/(256n)`$ primes. Its additive energy gives at least $`N^3/D`$
ordered balanced quadruples before deletions.

The repeated-coordinate and bad-chart deletions in the cited proof are
unchanged. Their relative mass is at most

$$
                 \frac{2D}{T}+\frac{10D}{T^2}<\frac12.
$$

Every remaining quadruple has all $`4^3`$ private root preimages in the
same chart, with equal mass. Thus the raw source probability is at least
$`1/(2D)`$. The trial division, every failed epoch and exact primality test
are charged; the complete mean work is polynomial in $`n`$.
No prime distribution in a specified progression is assumed.

The output consists of four distinct unit primes and three saved roots
relative to one of them, denoted $`v`$:

$$
                 h_i^2=R_i=u_i/v\pmod N,\qquad 1\le i\le3.
$$

All $`4^3`$ choices remain independent and uniform conditional on the full
public transcript. Sort the four primes. The balanced partition pairs
the two outside primes and the two inside primes, since their sums are
equal. Denote these pairs by $`(a_1,a_2)`$ and $`(a_3,a_4)`$ respectively,
and put

$$
 A(X)=(X-a_1)(X-a_2),\qquad
 B(X)=(X-a_3)(X-a_4)=A(X)+c.
$$

Here $`a_1<a_3<a_4<a_2`$, and

$$
 c=a_3a_4-a_1a_2=(a_3-a_1)(a_2-a_3)>0.
$$

All nodes have the same residue modulo sixteen, so $`256\mid c`$ and
$`c\ge256`$. Test each nonzero pair difference by gcd with $`N`$;
its magnitude is below $`N`$, so a nonunit gives a proper factor.
On continuation all pair differences, and hence $`c`$, are $`N`$-units.
Sorting and these public tests preserve the saved-root law.

## 2. Known constant square targets

The common center of the balanced pairs gives the constants directly.
Set

$$
 a=\frac{a_4-a_3}{2},\qquad b=\frac{a_2-a_1}{2},\qquad
 z=\frac{a_1+a_2}{2}=\frac{a_3+a_4}{2}.
$$

Here $`a`$ is the inside half-gap and $`b`$ the outside half-gap.
They are positive multiples of eight, and the exact identities

$$
             A(X)=(X-z)^2-b^2,\qquad
             B(X)=(X-z)^2-a^2
$$

give $`c=b^2-a^2`$. The earlier difference gcd tests already establish
that both half-gaps are $`N`$-units, since $`2`$ is invertible modulo
the odd input. Thus $`M=ab>0`$ is an acquired $`N`$-unit, with
$`O(n)`$ bits. There is no additional target-constant search or
rejection event.

The targets will be $`a^2`$ at the roots of $`A`$ and $`b^2`$ at the
roots of $`B`$. Their known roots need no factorization and need not be
integer multiples of the individual within-block determinants.

## 3. A paid irreducible-polynomial sampler

Acquire an odd prime $`\ell>10^4`$ avoiding $`NM`$ and all pair
differences. The elementary sieve used in the
[determinant source](shared-determinant-target-source.md) does this in
polynomial work: the excluded integer has $`O(n)`$ bits, hence only
$`O(n)`$ distinct prime divisors. The selected $`\ell`$ has polynomial
numerical size and $`O(\log(n+1))`$ bits.

Over $`\mathbb F_\ell`$, write

$$
                 D_0=AB^2,\qquad C_0=a^2-A.
$$

The four node residues are distinct, $`\deg D_0=6`$, and
$`\gcd(C_0,D_0)=1`$: at the two $`A`$ nodes the residue is $`a^2`$,
and at the two $`B`$ nodes it is $`a^2+c=b^2`$.
Sample a monic polynomial $`\bar H`$ of degree seven uniformly and
test

$$
                         C_0+D_0\bar H
$$

for irreducibility. This samples exactly the monic degree-thirteen
polynomials in that reduced residue class, each with equal probability.

For clarity, the finite-field estimate gives an explicit constant rate.
Put $`q=\ell`$. The modulus has
$`\Phi(D_0)=q^2(q-1)^4<q^6`$. Character orthogonality, the degree
bound of five for a nonprincipal Dirichlet $`L`$-polynomial, and Weil's
inverse-root bound give

$$
 \Psi(13;D_0,C_0)
       \ge \frac{q^{13}}{\Phi(D_0)}-5q^{13/2}-4.
$$

The last term safely bounds the omitted principal-character prime
powers at the four linear factors of $`D_0`$. Since thirteen is prime,
the nonprime terms counted by $`\Psi`$ are only thirteenth powers of
linear polynomials, of total weight at most $`q`$. Consequently the
number of irreducibles is at least

$$
       \frac{q^7-5q^{13/2}-q-4}{13}\ge\frac{q^7}{26}
                         \qquad(q>10^4).
$$

The denominator of the sampling law is exactly $`q^7`$, so acceptance
is at least $`1/26`$. The character sum is used only in the proof; no
characters or $`q^7`$ candidates are enumerated by the algorithm.
The relevant primary statements are in
[Rudnick's prime-polynomial progression notes](https://www.math.tau.ac.il/~rudnick/courses/analytic%20number%20theory%202022/lecture_7_PPT_%20for_APs.pdf),
Theorem 1, Weil's Theorem 5 and the explicit-formula proof in Section 2.1.
For imprimitive characters the extra inverse roots have absolute value
one, so the same bound applies.

## 4. Integer lifting, source root and both real signs

Lift $`\bar H`$ by coefficientwise CRT to an integer monic degree-seven
polynomial $`H`$ with

$$
                     H\equiv\bar H\pmod\ell,
              \qquad H\equiv AX^5\pmod M.
$$

Choose each lower coefficient in $`[0,\ell M-1]`$. Thus all coefficients
are nonnegative. Define

$$
                       F=a^2-A+AB^2H.
$$

This is monic of degree thirteen, with the four exact targets above.
Its reduction modulo $`\ell`$ is the acquired irreducible polynomial.
The values $`A(0),B(0)`$ are $`N`$-units. Adding $`\ell M c_0`$ to
$`H`$, for the acquired $`0\le c_0<N`$, therefore imposes
$`F(0)=0\pmod N`$. If $`F'(0)`$ has a proper gcd with $`N`$, return
that factor. If its gcd is $`N`$, add $`\ell MX`$ to $`H`$; this
changes $`F'(0)`$ by the unit $`\ell M A(0)B(0)^2`$ and leaves
$`F(0)`$ fixed. These changes preserve both coefficient congruences,
monicity, nonnegative coefficients and every target.

Finally set

$$
       \nu=1+\left\lfloor\frac{H(N)}{\ell NM}\right\rfloor.
$$

Replace $`H`$ by $`H-\ell NM\nu`$.
The modified $`H`$ is strictly negative on $`[0,N]`$. All targets,
coefficient congruences, the modular root and its derivative unit survive.
Where $`A(x)<0`$, its two real roots bound an interval inside $`(0,N)`$,
and

$$
                  F(x)=a^2-A(x)+A(x)B(x)^2H(x)>0.
$$

Neither an $`A`$ node nor a $`B`$ node is a root of $`F`$ because all
targets are positive. At every real root of $`F`$ we therefore have
$`A>0`$ and $`B=A+c>0`$. This is one simultaneous real-sign repair,
not separate sign changes that could interfere.

## 5. Two explicit square ideals and their local classes

Let $`K=\mathbb Q(\alpha)`$, $`F(\alpha)=0`$, and
$`\mathcal O=\mathbb Z[\alpha]`$. Put

$$
                 \gamma_A=A(\alpha),\qquad\gamma_B=B(\alpha).
$$

Both are nonzero, integral and totally positive. The exact identities are

$$
 a^2=-\gamma_A J_A,\qquad J_A=-1+\gamma_B^2H(\alpha),
$$

$$
 b^2=-\gamma_B J_B,\qquad J_B=-1+\gamma_A\gamma_BH(\alpha).
$$

Since $`H=AX^5+MV`$ for an acquired integer polynomial $`V`$,
$`J_A=-1+\gamma_A T_A+MV_A`$ with explicit $`T_A,V_A`$.
Also $`J_B=-1+\gamma_B T_B`$ exactly. Their norms are

$$
                   \mathrm{Norm}(\gamma_A)=a^4,
          \qquad \mathrm{Norm}(\gamma_B)=b^4.
$$

The adjugate and geometric-sum argument in the
[unramified source](shared-determinant-unramified-source.md) consequently
acquires explicit written-order certificates

$$
 I_A=(\gamma_A,a)\mathcal O,\quad I_A^2=\gamma_A\mathcal O,
 \qquad
 I_B=(\gamma_B,b)\mathcal O,\quad I_B^2=\gamma_B\mathcal O.
$$

For example $`M^4=a^4b^4`$ is an explicit integer multiple of either
norm, so each adjugate supplies the required fourth-power relation.
These ideals are invertible and their bases are acquired by integer HNF.
No maximal order or factorization of $`M`$ is needed.

At any odd prime dividing $`\gamma_A`$, its rational prime divides
$`a`$ and hence $`M`$; the first prescription makes $`-J_A\equiv1`$.
At any odd prime dividing $`\gamma_B`$, the second identity makes
$`-J_B\equiv1`$. Hensel's lemma makes the corresponding aggregate a
local square. At odd places outside its support, each aggregate is a
unit, so its quadratic algebra is unramified.

At a dyadic prime write $`e=v(2)>0`$. If it divides $`\gamma_A`$,
the unit $`J_A`$ gives $`v(\gamma_A)=2v(a)\ge4e`$.
Since $`256\mid c`$ and $`\gamma_B=\gamma_A+c`$, we also have
$`v(\gamma_B)\ge4e`$. Therefore
$`v(J_A+1)=v(\gamma_B^2H(\alpha))\ge8e>2e`$.
If it divides $`\gamma_B`$, the unit $`J_B`$ gives
$`v(\gamma_B)=2v(b)\ge4e`$, and again $`v(\gamma_A)\ge4e`$;
then $`v(J_B+1)\ge8e>2e`$. The same Hensel criterion makes each
supported aggregate a local square. At a dyadic place outside an
aggregate's support, its two unit factors differ by a multiple of
sixteen. Dividing their product by the square of one factor gives
an element of $`1+16\mathcal O_{K_v}`$, again a square.

Thus both quadratic algebras are unramified at every finite place and
split at all real and dyadic places. The complete field-or-factor trial
has polynomial mean work; on its field branch both elements have
polynomial written heights. All degrees here are fixed. Hensel and class-field consequences
are ordinary mathematics, as in the cited unramified-source proof.

## 6. Two useful incidence directions, but no assumed dependence

The public permutation into outside and inside pairs does not change
the three saved-root fibers. For either block, its modular aggregate is
$`v^2`$ times the product of those $`R_i`$ whose non-denominator labels
belong to that block. The two resulting binary rows are independent:
the block containing $`v`$ uses one original coordinate, and the other
block uses the remaining two.

The existing polynomial square test tests both classes and their
product, extracts every positive certificate, and applies the common legal
map at $`\alpha=0`$. The trace-dual denominator is still the acquired
unit $`F'(0)`$; divide the block square root by $`v`$, or the product root
by $`v^2`$, for the exact original parity correction. All operations are
public. Let $`r\in\{0,1,2\}`$ be the rank of the two global square
classes. Their square kernel has rank $`2-r`$, and the independent
original incidences give conditional success

$$
                         1-2^{-(2-r)}.
$$

These probabilities are $`3/4`$, $`1/2`$ and zero for $`r=0,1,2`$
respectively. Testing the product matters: it detects equal nonzero
classes even when neither individual class vanishes.

The construction does not force $`r<2`$. Its two unramified characters
live in the same ordinary class group, but their equality or vanishing
is a further arithmetic event. There is no fixed universal squareclass
relation: before specialization, the coefficient of the free constant
coefficient of $`H`$ is $`AB^2`$, coprime to $`a^2-A`$. The defining
polynomial is therefore irreducible over the rational parameter field.
Solving for that constant coefficient identifies the universal field
with a rational function field
in $`X`$ and the remaining coefficients; $`A(X)`$ and $`B(X)`$ have disjoint
simple zero divisors and hence independent square classes there.
This rules out an algebraic identity claiming automatic dependence;
it is not a probability bound for the integer source.

Let $`\mu`$ be the complete trial mean, including all three square tests,
and let $`\pi_0,\pi_1`$ be the raw probabilities of returning a field
with class rank zero or one, before private comparisons. Earlier factor
exits are excluded from those events and only help termination. Fresh
repetitions have expected work at most

$$
                    \frac{\mu}{3\pi_0/4+\pi_1/2}
                    \le\frac{2\mu}{\pi_0+\pi_1}
$$

when $`\pi_0+\pi_1>0`$. Here $`\mu=\mathrm{poly}(n)`$, while a
useful lower bound on $`\pi_0+\pi_1=\Pr(r<2)`$ is not supplied.

There is also a finite exhaustive variant. The degree of $`\bar H`$ is
fixed at seven, and $`\ell`$ has polynomial numerical size, so its
$`\ell^7`$ possible values form a polynomial-size menu. For each one,
perform the exact irreducibility test and, on its positive branch, the
integer lift, corrections and three square tests. Choose the first
useful certificate by this public ordering before any private comparison;
factor exits may terminate earlier. This remains polynomial work and
preserves the same private fibers. Its new unresolved event is that at
least one member of this particular finite menu yields class rank below
two. It does not search arbitrary integer coefficient lifts or prove a
positive coverage rate.

The positive acquisition result is simultaneous compatibility, two
independent retained seed directions, complete polynomial work, and
two unramified classes in one actually constructed field. No improved
complete factoring bound follows without a useful-relation rate.
