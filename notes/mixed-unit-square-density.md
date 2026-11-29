# The actual probability of square products in bounded-height seed fields

For every fixed distinct semiprime $N=pq$ with $p,q\ge5$, the
probability that four independent uniform square seeds admit any
compatible degree-seven field of the present form with
$A,c_1,c_2,c_3=O(N)$ and a nonempty square product is

$$
                            O(N^{-1/2}\log N).
$$

The constant is independent of $N$. This includes the public
$c_i\equiv0\pmod8$ repair and arbitrary choices among compatible
lifts in a fixed constant multiple of the numerical-$N$ box. It is
not a bound for all polynomial-bit-height parameters: values of size
$N^C$ still have $O(n)$ bits for fixed $C$.

The proof combines a fixed-polynomial quantitative Hilbert
irreducibility theorem with an exact bound on the fibers of the
actual seed map. It does not assume that the acquired number-field
parameters are uniformly distributed. This note is an ordinary
arithmetic/probability proof, not a Lean complexity theorem.

Here an admissible parameter tuple has $A>0$, positive $c_i$, and
irreducible $A P(T)-3$ of degree seven; in the modular construction
$A$ must also be a unit modulo $N$. Compatibility with the public
seed squares is specified in Section 3. The existing CRT families
meet all these requirements.

## 1. Seven fixed, generically irreducible polynomials

Let $A,c_1,c_2,c_3$ be algebraically independent over $\mathbb Q$,
put $F=\mathbb Q(A,c_1,c_2,c_3)$, and define

$$
 P(T)=T\prod_{i=1}^3(T^2+c_i),\qquad f(T)=A P(T)-3.
$$

This is irreducible of degree seven over $F$. View it first as a
polynomial in $A$ over $\mathbb Q[c_1,c_2,c_3,T]$. Its coefficients
$P(T)$ and $-3$ are coprime, so Gauss's lemma and its linear degree
give irreducibility. It is also primitive as a polynomial in $T$
over the parameter ring, so Gauss's lemma gives the assertion over $F$.

If $\gamma$ is its root, then

$$
 K=F(\gamma)=\mathbb Q(c_1,c_2,c_3,\gamma),
             \qquad A=3/P(\gamma),\qquad [K:F]=7.
$$

For each nonempty $S\subseteq\{1,2,3\}$ write
$H_S(T)=\prod_{i\in S}(T^2+c_i)$ and $s=\lvert S\rvert$.
The generic unit product is $U_S=H_S(\gamma)/\gamma^{2s}$.
In the rational function field $K$, the valuation at the prime
polynomial $c_i+\gamma^2$ is odd in $U_S$ exactly when $i\in S$.
Thus $U_S$ is not a square. Moreover $U_S\notin F$: if $U_S=r$
were in $F$, the minimal polynomial of $\gamma$ would divide
$H_S(T)-rT^{2s}$. This is nonzero, since its constant coefficient
is $\prod_{i\in S}c_i$, and has degree at most $2s\le6$.
Since seven is prime, $F(U_S)=K$.

It follows that $v=\sqrt{U_S}$ generates an extension of degree
fourteen over $F$. Its fixed norm polynomial is

$$
 F_S(Y)=3^{-2s}\mathrm{Res}_T
            \bigl(A P(T)-3,\ Y^2T^{2s}-H_S(T)\bigr).
$$

The resultant's leading coefficient in $Y$ is
$A^{2s}\mathrm N(\gamma)^{2s}=3^{2s}$. Its constant coefficient
is $-3^{2s}$, since the remainder of $f$ modulo every $T^2+c_i$
is $-3$. Thus $F_S\in\mathbb Q[A,c_1,c_2,c_3][Y]$ is monic
of degree fourteen, with constant coefficient $-1$ and no parameter
poles. It is irreducible over $F$ by the degree of $v$. Equivalently,
it is the product of $Y^2-U_S(\gamma_j)$ over the seven conjugates.

## 2. An actual square forces an exceptional specialization

Specialize to any of our integer parameters with $A\ne0$ and
irreducible septic $f$, with positive $c_i$. The specialized $U_S$
is nonzero and still generates the degree-seven field, by the same
constant-term argument. Its seven conjugates are distinct. Their
two square roots are fourteen distinct values, so $F_S$ is
separable at every such parameter tuple.

If $U_S$ is a square in $K$, its root $v$ belongs to the degree-seven
field and generates it. The two minimal polynomials of $v$ and $-v$
have degree seven, are distinct, and their product is $F_S$.
Every successful square test
therefore gives a reducible, separable specialization of one of the
seven fixed generic polynomials.

For a fixed monic irreducible polynomial over
$\mathbb Q(t_1,t_2,t_3,t_4)$, the Cohen–Serre quantitative Hilbert
irreducibility theorem bounds the integer specializations of height
at most $H$ with smaller Galois group, outside the pole/discriminant
locus, by $O(H^{7/2}\log H)$. We use the formulation in
[Zywina, *Hilbert's irreducibility theorem and the larger sieve*,
Theorem 1.2](https://pi.math.cornell.edu/~zywina/papers/Quantitative-HIT.pdf).
A reducible separable specialization has an intransitive group,
whereas the generic irreducible polynomial has a transitive group.
It is therefore counted by that theorem. Its constant depends on
the fixed generic polynomial, not on the specialization or on $N$.

Taking the union over the seven $S$ bounds the number of admissible
parameter tuples with
$\max(\lvert A\rvert,\lvert c_1\rvert,\lvert c_2\rvert,\lvert c_3\rvert)
\le H$ and any square product by

$$
                              C_0 H^{7/2}\log H
                              \qquad(H\ge2),
$$

for a fixed constant $C_0$. Our admissible points avoid the pole and
discriminant locus by the preceding argument; no uncounted exceptional
points remain.

## 3. Push the count through the actual seed map

Let $G=\mathrm{QR}_N$. The four public squares are uniform on
$G^4$, with probability $\lvert G\rvert^{-4}$ per tuple.
For a compatible parameter tuple the construction requires

$$
 u=\sigma_0\pmod N,\qquad
 \sigma_i=u^2+c_i\pmod N,\qquad A P(u)=3\pmod N.
$$

Here $A$ is a unit modulo $N$. The last polynomial has degree seven
and nonzero leading coefficient modulo each of $p$ and $q$, so it
has at most seven roots in each prime field, and at most $49$ roots
modulo $N$. Each root fixes all four public squares. Their membership
in $G$ and the additional CRT rules can only reduce that number.

One parameter tuple is thus compatible with at most $49$ seed tuples.
This bounds even the event that **some** compatible tuple in the
entire height box has a square product. It allows arbitrary public
selection, randomized or deterministic, among the lifts. Consequently

$$
 \Pr[\text{an admissible compatible square-producing tuple of height }\le H]
       \le \min\left(1,
          \frac{49C_0 H^{7/2}\log H}{\lvert G\rvert^4}\right).
$$

For distinct $p,q\ge5$,
$\varphi(N)/N=(1-1/p)(1-1/q)\ge24/35$, whence
$\lvert G\rvert=\varphi(N)/4\ge6N/35$. Setting $H=C_1N$
for any fixed $C_1$ proves the asserted $O(N^{-1/2}\log N)$
bound, uniformly for every such fixed semiprime.

The original, modulo-four obstructed, and modulo-eight repaired
families all satisfy this numerical height condition. A constant local
modulus changes only the box constant. The joint square-and-simple-root
event is already a subset of the square event bounded here, regardless
of correlation with the derivative gate.

## 4. Factoring exits and the scope of the restriction

The bound above concerns the field-square source. It does not discard
proper factors found while drawing a nonunit seed or testing the
derivative. Those exits can be frequent with a small prime factor.

For the implementation drawing each of four seeds uniformly from
$[1,N)$ and returning a proper seed gcd, their total probability is
$O(1/p+1/q)$. Conditional on four units, a zero derivative modulo
one prime has probability at most $2/(p-1)$ or $2/(q-1)$, by the
[exact derivative calculation](mixed-unit-square-readout.md).
Thus one fresh bounded-height attempt, using only these exits and
one of the seven square readouts, has success probability at most

$$
                  O(1/p+1/q+N^{-1/2}\log N).
$$

For balanced $p,q\asymp\sqrt N$ this is $O(N^{-1/2}\log N)$.
Independent repetitions of this particular attempt need
$\Omega(\sqrt N/\log N)$ expected trials when the success probability
is positive, and never complete when it is zero. This restricts the
specified fresh-attempt algorithm; it is not a lower bound for
semiprime factoring or adaptive algorithms retaining additional
arithmetic information.

## 5. What the next construction must change

The polynomial square tests and guarded readout remain available.
What fails is obtaining their input merely by reseeding four uniform
squares and selecting among $O(N)$-sized compatible parameters.
The local repair is valid but does not alter this global count.

For $H=N^{1+\delta}$ the general bound is of order
$N^{-1/2+7\delta/2}\log N$. It is useful for every fixed
$\delta<1/7$ and ceases to obstruct constant probability at the
$N^{8/7}$ scale. This is not an existence or acquisition claim at
that scale; numerical search is not paid by a short bit description.

A continuation should construct exceptional square-producing
parameters directly at a controlled bit height, with a simple
modular root and complete private fibers, or change the atom family
or seed law and prove its new distribution. The conic source is one
available different law, but it requires a new joint arithmetic
argument. The present theorem does not supply that constructor or
lower the complete bound $L_N[1/3,200000]$.
