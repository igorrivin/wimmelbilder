# Seven acquired algebraic square tests and their modular readout

For the three actual units in the degree-seven
[mixed-signature family](mixed-signature-quadratic-seed-family.md),
all seven nonempty products can be tested for being algebraic squares
in polynomial bit work. A computed square root has a polynomial-cost
modular readout whenever the selected public root of the defining
polynomial is simple. This needs neither a maximal order nor a
factorization of its discriminant.

The simple-root test is public. Its total-modulus failure branch has
probability at most $1/6$ under the original seed law; a proper gcd is
already a factor. These facts do not prove that a nonempty square
product occurs with useful probability. In particular, square
existence may be correlated with the rejected branch.

The subsequent [actual density bound](mixed-unit-square-density.md)
shows that the square event has probability $O(N^{-1/2}\log N)$
for all compatible parameters of numerical size $O(N)$. Thus the
paid tests below should be retained for a changed constructor, rather
than repeated with an assumed positive rate in the same bounded source.

All acquisition, probability and number-field statements below are
ordinary proofs, not new Lean claims. No numerical experiments are used.

## 1. Actual inputs and seven bounded-size tests

Let $N=pq$ for distinct primes $p,q\ge5$, with $\gcd(N,6)=1$.
Use the degree-seven construction with three quadratic atoms. Its
independent unit seeds are $h_0,h_1,h_2,h_3$, and only their squares
$\sigma_i$ are exposed. Write $u=\sigma_0$ for the chosen integer
lift, and retain the public integers $A,c_1,c_2,c_3$ from that
construction. Thus $\gcd(3A,N)=1$, $c_i>0$, and

$$
 P(T)=T\prod_{i=1}^3(T^2+c_i),\qquad
 P(\gamma)=3/A,\qquad \gamma\longmapsto u\pmod N.
$$

Put $\beta=A\gamma$. Its monic integral defining polynomial and
public residue are

$$
 g(T)=T\prod_{i=1}^3(T^2+A^2c_i)-3A^6,
 \qquad m=Au\pmod N.
$$

The three supplied global units are

$$
 U_i=\frac{\gamma^2+c_i}{\gamma^2}
     =\frac{\beta^2+A^2c_i}{\beta^2},
 \qquad R_i=\sigma_i\sigma_0^{-2}\pmod N.
$$

Their being global units follows from the already proved ideal
equalities $(\gamma^2+c_i)=(\gamma)^2$. Their positive norm is one.
The modular map is only used on the explicit localized atom ring;
the image of $\beta$ is a verified unit.

For each nonempty subset $S\subseteq\{1,2,3\}$, form
$U_S=\prod_{i\in S}U_i$ and factor $X^2-U_S$ over $K=\mathbb Q(\beta)$.
It has a linear factor exactly when $U_S$ is a square in $K$.
If so, acquire one of its two roots $v_S$ by a deterministic public
choice. The seven tests have no numerical subset-enumeration cost
depending on $N$.

This is an application of
[A. K. Lenstra, *Factoring polynomials over algebraic number fields*,
Theorem 4.5, printed p. 253](https://ir.cwi.nl/pub/2541/2541D.pdf).
The input convention in §2 is a monic integral defining polynomial
and rational power-basis coefficients. The theorem gives deterministic
polynomial bit work, including the output coefficients. In §4.4 the
algorithm explicitly uses the full polynomial discriminant as a
denominator bound, avoiding a need to factor that integer or compute
a maximal order.

Here all these input descriptions have polynomial size in
$n=\mathrm{bitlength}(N)$. The degree is fixed at seven, and the
original coefficient heights are $O(n)$. Inversion of $\beta$ can
be performed explicitly from

$$
       \beta\prod_i(\beta^2+A^2c_i)=3A^6.
$$

Its only scalar denominator is $3A^6$, which is coprime to $N$.
There are at most three unit factors in each tested product; ordinary
power-basis multiplication and reduction therefore have polynomial
coefficient heights. Lenstra's output root also has polynomial bit
length. This argument does not claim polynomial work for arbitrary
unexpanded shared powers with numerically large exponents.

## 2. An integral multiplier for the acquired root

The following elementary fact removes the returned coordinate
denominator without calculating an integral basis.

Let $g\in\mathbb Z[T]$ be monic and irreducible of degree $d$,
let $\beta$ be a root, and let $v\in\mathbb Q(\beta)$ be an
algebraic integer. Then

$$
                         g'(\beta)v\in\mathbb Z[\beta].
$$

To prove it, let $\beta_1,\ldots,\beta_d$ be all roots of $g$,
and let $v_j$ be the corresponding conjugate of $v$. In a normal
closure form the polynomial

$$
               H(T)=\sum_{j=1}^d v_j\frac{g(T)}{T-\beta_j}.
$$

Each summand has algebraic-integer coefficients. Galois automorphisms
permute the summands, so every coefficient is rational and hence an
integer. The degree is at most $d-1$. Evaluation at each $\beta_j$
gives $H(\beta_j)=g'(\beta_j)v_j$, proving the assertion.

This conjugate formula is a proof, not an instruction to acquire a
splitting field. Given the already computed rational coordinates of
$v$, simply multiply by $g'(\beta)$ and reduce modulo $g$ in the
power basis. The unique degree-below-$d$ result is the polynomial
$H$ above, so its coefficients are integers. These computations have
polynomial bit cost and coefficient height in the input and acquired
root sizes. Their integrality can also be checked by exact rational
arithmetic.

In degree seven this height bound is particularly direct. If the
returned root's common denominator and numerators have at most $L$
bits, the product with $g'$ has degree at most twelve. At most six
monic reductions by $g$ leave degree below seven. Since $g$ has
$O(n)$-bit coefficients and all these operation counts are constant,
the resulting integer coefficients of $H$ have $O(L+n)$ bits.
Lenstra's bound makes $L$ polynomial in $n$; no hidden expansion of
a numerically large power occurs here.

In the present application $v_S^2=U_S$ and $U_S$ is a global unit.
The root $v_S$ is integral by transitivity of integrality applied
to $X^2-U_S$; its inverse is integral as well. The multiplier lemma
therefore applies directly to $v_S$.

This addresses arbitrary denominators in the **returned root
coordinates**. It does not assume that they are invertible modulo
$N$. More generally, if a supplied square value is $A_0(\beta)/B_0(\beta)$
with $A_0,B_0\in\mathbb Z[T]$ and verified unit $B_0(m)$, then
$B_0(\beta)v$ is integral because its square is
$A_0(\beta)B_0(\beta)$. The same proof gives an integer polynomial
representing $g'(\beta)B_0(\beta)v$. Its safe readout divides by
$g'(m)B_0(m)$, not by an unverified coordinate denominator.

## 3. The exact public derivative gate

Compute $d_N=\gcd(g'(m),N)$ before attempting a modular readout.
If $1<d_N<N$, return the verified factor. If $d_N=N$, discard this
seed family. If $d_N=1$ and a square test returned $v_S$, acquire
$H_S=g'(\beta)v_S$ as above and compute

$$
                         Y_S=H_S(m)g'(m)^{-1}\pmod N.
$$

This satisfies $Y_S^2=\prod_{i\in S}R_i$ under the actual atom map.
For an explicit check with no extension of that map assumed, the
integer polynomial

$$
 H_S(T)^2T^{2|S|}
   -g'(T)^2\prod_{i\in S}(T^2+A^2c_i)
$$

vanishes at $\beta$ and is divisible by the monic polynomial $g$
in $\mathbb Z[T]$. Evaluate at $m$, then invert the verified units
$m$ and $g'(m)$. This derives the claimed modular square identity.

The derivative gate has an explicit law in this family. Since
$g'(Au)=A^6P'(u)$ and $u^2+c_i=\sigma_i$ modulo $N$,

$$
 g'(m)=A^6\prod_i\sigma_i
          \left(1+2u^2\sum_i\sigma_i^{-1}\right)
       =A^6\prod_i\sigma_i
          \left(1+2\sum_iR_i^{-1}\right)\pmod N.
$$

Conditional on $\sigma_0$, the three $R_i$ are independent
uniform elements of the unit-square group. Fix also $R_1,R_2$.
Modulo either prime $r\in\{p,q\}$, vanishing of the last
parenthesis specifies at most one possible $R_3$ in a set of
size $(r-1)/2$. The two coordinates of $R_3$ are independent.
Consequently

$$
 \Pr(d_N=N)\le\frac4{(p-1)(q-1)}\le\frac16.
$$

The last inequality uses distinct primes at least five. Thus each
fresh family passes to a simple root or gives a proper factor with
probability at least $5/6$. Repeating just this public gate has
constant expected trials and polynomial expected bit work. Gcd
exits during initial seed generation can only help: the calculation
above is for the independent uniform-unit source, and the actual
factor-or-source implementation can be coupled to it.

Neither this calculation nor the constant-probability modular-image
[coverage theorem](mixed-unit-image-coverage.md) supplies a square
in the field. In particular, no independence between the derivative
gate and the event that one of the seven products is a square is
assumed.

## 4. Conditional factor readout and the remaining success event

Choose the first successful nonempty square test using only public
data. The corresponding available private root is

$$
                  X_S=\prod_{i\in S}(h_i h_0^{-2}),
                     \qquad X_S^2=\prod_{i\in S}R_i.
$$

Conditional on all exposed squares and all public choices, the
original private roots retain their independent complete fibers.
The selected subset is nonempty, so some $h_i$ for $i\ge1$
appears with odd exponent. Hence $X_S/Y_S$ is uniform on the four
square roots of one modulo the fixed semiprime. The gcd
$\gcd(X_S-Y_S,N)$ is proper with probability exactly $1/2$.
Both $X_S$ and $Y_S$ are units, as their common square is a unit.

This remains valid after the public derivative rejection and public
choice of a square subset. It is not a statement about reusing roots
after revealing failed private readouts. A trial makes one such
readout; on a trivial gcd, discard the private roots before a fresh
trial.

The complete work of one family, seven tests, gate, and conditional
readout is polynomial in expectation in $n$; after seed acquisition,
the remaining work is deterministically polynomial. The probability of the still necessary
joint event

$$
       d_N=1\quad\text{and}\quad
       \exists\varnothing\ne S\subseteq\{1,2,3\}:
                             U_S\in K^{\times2}
$$

has not been bounded below. Therefore this note does not prove a
polynomial expected factoring algorithm by indefinite repetition.

## 5. A double cover forces exactly the excluded map behavior

There is an explicit example where a desired algebraic square is
easy to construct, yet its modular readout is not supplied by the
chosen public primitive-element map.

Keep $N=pq$ and $\gcd(N,6)=1$ as above. Choose an integer $u\equiv0\pmod3$ for which
$u^2+3$ is a unit square modulo $N$. Such values exist, for example
by taking $u\equiv1\pmod N$ as well; this example is an algebraic
map test, not a new private-root sampler. Define

$$
        G(T)=(T^2-2uT-3)(T-3)+3N.
$$

It is monic Eisenstein at three: its nonleading coefficients are
$-(2u+3)$, $6u-3$, and $3(N+3)$, and the constant coefficient is
not divisible by nine. Let $\delta$ be a root. Its field has degree
three, and $G(0)=3(N+3)$ is coprime to $N$. Put

$$
 \gamma=\frac{\delta-3/\delta}{2},\qquad
 w=\frac{\delta+3/\delta}{2}.
$$

Then $w^2=\gamma^2+3$ and $\delta=\gamma+w$.
The equation $\delta^2-2\gamma\delta-3=0$ shows that
$[\mathbb Q(\delta):\mathbb Q(\gamma)]\le2$. This index divides
three, so $\gamma$ is primitive and the square root $w$ genuinely
lies in the same cubic field.

For each prime $r\mid N$, choose either nonzero root $h$ of
$u^2+3$ modulo $r$. The two distinct values $u+h,u-h$ are nonzero
and are roots of $G$ modulo $r$. The corresponding evaluation maps
on $\mathbb Z[\delta,1/(2G(0))]$ give

$$
                 \gamma\longmapsto u,
                    \qquad w\longmapsto h\ \text{or}\ -h.
$$

If an identity $w=P_0(\gamma)/D$ with
$P_0\in\mathbb Z[T]$ and nonzero integer $D$ had $r\nmid D$, both evaluations would
give the same value $P_0(u)/D$. This contradicts $h\ne-h$.
Thus every such coordinate denominator is divisible by every prime
of $N$, and in the semiprime case $N\mid D$. The gcd equal to
$N$ is forced, not evidence of a poorly chosen output fraction.

The simple-root gate fails too. Put $s=2G(0)$ and
$\beta_0=s\gamma$. This is an integral primitive element because
$G(0)/\delta\in\mathbb Z[\delta]$, and $s$ is coprime to $N$.
Let $F_0$ be its monic integral minimal polynomial. Both distinct
residue roots $u\pm h$ of $G$ map to $\beta_0=su$.
The characteristic polynomial of multiplication by $\beta_0$
is $F_0$, since $\beta_0$ is primitive. Reducing its resultant
description modulo $r$, the quadratic factor of $G$ therefore
contributes $(X-su)^2$. Hence

$$
                    F_0'(su)=0\pmod r
               \quad\text{for every }r\mid N.
$$

Thus $\gcd(F_0'(su),N)=N$. Extending the public map to include
$w$ is exactly a choice between its square-root branches; the
primitive-element inversion does not acquire that choice.
In a general double cover, if $\gamma$ is not primitive, the
extension instead has degree two and $w\notin\mathbb Q(\gamma)$.
Neither branch of this dichotomy supplies a missing modular readout.

This is a restriction of the displayed double-cover construction.
It is not a lower bound for other square-saturation constructors or
other ways of finding a nonempty square product in the mixed family.
