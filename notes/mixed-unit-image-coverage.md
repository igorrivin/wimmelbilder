# Constant-probability coverage by the acquired mixed-field units

The [mixed-signature construction](mixed-signature-quadratic-seed-family.md)
has an affirmative existence property in degree seven. With constant
probability for every fixed semiprime, its three supplied norm-one units
generate every modular unit square. On that event, every further
prescribed square has a compatible positive-norm atom with a
polynomial-size shared-power description.

This is an existence and description-size result. Finding the binary
exponents in that description is a modular representation problem
which has not been acquired in polynomial expected work. An exact
relation algorithm for supplied algebraic numbers does not by itself
solve this modular lookup. No improved complete factoring bound is
asserted.

## 1. The actual units and their distribution

Let $N=pq$, where $p,q$ are distinct odd primes, after the small-prime
checks of the construction. Put

$$
 G=\{x^2:x\in(\mathbb Z/N\mathbb Z)^\times\}
       \simeq C_{(p-1)/2}\times C_{(q-1)/2}.
$$

This decomposition is used only in the proof. The constructor does
not know either prime or either cyclic order.

Use $m=3$, so $d=7$, and independent uniform unit seeds
$h_0,h_1,h_2,h_3$. Their public squares are $\sigma_i=h_i^2$.
In the acquired field the atoms satisfy

$$
 \mathrm N(\gamma)=a>0,\quad (\gamma)=J,
 \qquad
 \mathrm N(\gamma^2+c_i)=a^2,\quad (\gamma^2+c_i)=J^2.
$$

Consequently the explicitly supplied elements

$$
               U_i=\frac{\gamma^2+c_i}{\gamma^2}
                        \qquad(1\le i\le3)
$$

are global units of norm one. Under the actual localized modular map
their images are

$$
                          R_i=\sigma_i\sigma_0^{-2}\in G.
$$

Conditional on any value of $\sigma_0$, the three $R_i$ are
independent uniform elements of $G$: multiplication by the fixed
$\sigma_0^{-2}$ is a permutation of $G$. The public CRT lifts and
field construction do not alter this distribution.

The degree is fixed and all original coefficients have $O(n)$ bits,
where $n=\mathrm{bitlength}(N)$. Forming the units as quotients of
the supplied atoms has polynomial bit cost. Seed acquisition has
expected polynomial work, as in the original construction.

## 2. An elementary uniform coverage probability

For each prime $\ell\mid|G|$, let $G_\ell$ be the primary
component and let $r_\ell$ be the dimension of
$G_\ell/\ell G_\ell$ over $\mathbb F_\ell$. Here
$r_\ell\in\{1,2\}$. Three elements generate $G_\ell$ exactly
when their images span this quotient. Indeed, if their generated
subgroup is $H$, spanning says
$G_\ell/H=\ell(G_\ell/H)$. Iterating multiplication by $\ell$
until it kills this finite group proves $G_\ell/H=0$.

Three uniform vectors in $\mathbb F_\ell^{r_\ell}$ span it with
probability

$$
                   \prod_{j=0}^{r_\ell-1}(1-\ell^{j-3}).
$$

For example, count the independent rows of an
$r_\ell\times3$ matrix: after $j$ independent rows, their span has
$\ell^j$ vectors among the $\ell^3$ possible next rows. The CRT
primary components of uniform group elements are independent, so

$$
 \Pr(\langle R_1,R_2,R_3\rangle=G)
   =\prod_{\ell\mid|G|}\prod_{j=0}^{r_\ell-1}(1-\ell^{j-3})
   \ge\prod_{\ell\ \mathrm{prime}}(1-\ell^{-3})(1-\ell^{-2})
   =\frac1{\zeta(3)\zeta(2)}>\frac25.
$$

The Euler products are absolutely convergent. The last strict
inequality needs no numerical approximation: integral comparison gives
$\zeta(2)<2$ and
$\zeta(3)<1+1/8+\int_2^\infty x^{-3}\,dx=5/4$.

This probability is uniform for every fixed admitted $N$ and every
fixed value of $\sigma_0$. It concerns the actual uniformly sampled
unit seeds. If the implementation returns a proper gcd during seed
acquisition, that is already a factor exit. Coupling with the same
uniform-unit source continued after such exits gives a factor-or-
coverage probability greater than $2/5$ without conditioning away
successful factor branches. Detecting the coverage event is not an
additional acquired output.

## 3. Every target has a short shared-power description on that event

Suppose the coverage event holds. For every $\sigma\in G$, there
are integers $e_1,e_2,e_3$ such that

$$
                     \prod_{i=1}^3 R_i^{e_i}
                              =\sigma\sigma_0^{-2}.
$$

Reduce each exponent modulo the order of its own $R_i$. This proves
the simultaneous bounds

$$
          0\le e_i<\mathrm{ord}(R_i)\le|G|<N.
$$

No order computation is used to prove existence of these bounded
representatives. The algebraic element

$$
                        \chi=\gamma^2\prod_{i=1}^3 U_i^{e_i}
$$

then satisfies all three required identities:

$$
                   (\chi)=J^2,
                   \qquad\mathrm N(\chi)=a^2>0,
                   \qquad\chi\longmapsto\sigma\pmod N.
$$

The three exponents require at most $3n$ binary digits. Together
with the already supplied field and atoms, they give a polynomial-size
shared-power description. The original atoms are stored once; powers
of numerical size $N$ are not expanded into field-coordinate lists.
An expanded representation can have much larger height and is not
claimed to be polynomial-size by this argument.
The existing [shared-atom relation method](s-unit-relation-readout.md)
can retain this binary exponent column once it is supplied; expansion
of the powers is not required. That method does not acquire the
unknown column from its desired modular image.

This existence statement is simultaneous for every target $\sigma$.
In particular it covers a further independently sampled square, and
it does not require the new atom to be a monic quadratic in $\gamma$.
The monic-quadratic restrictions in the earlier note are restrictions
of that smaller family, not of these shared-power descriptions.

## 4. The remaining lookup is specific and unpaid

The missing computation is explicit: from the public units
$R_1,R_2,R_3\bmod N$ and the public target
$\sigma\sigma_0^{-2}$, find a representing exponent triple when
one exists, at a proved fixed-input expected cost. The construction
and the probability estimate do not supply that procedure. They
also do not supply the orders or a certificate that the three images
generate all of $G$.

A proposed triple is checked in polynomial bit work by modular
binary powering. This does not turn enumeration of the numerical
exponent box into a polynomial search. Likewise, the existing exact
relation algorithms operate on supplied algebraic atoms; they do not
automatically find a preimage under this modular evaluation map.

The seed rule still matters. Once a triple has been found from public
data, its compatible root can be computed from the old private seeds:

$$
              k=h_0^2\prod_{i=1}^3(h_i h_0^{-2})^{e_i}
                        \pmod N,
                       \qquad k^2=\sigma.
$$

If $\sigma$ came with a fresh independent private root, comparison
with $k$ retains the usual four-root ambiguity. If instead the target
and its root are manufactured using this same expression, no fresh
seed direction has been acquired. Thus choosing exponents first and
declaring their image to be a new seed does not solve the prescribed-
target lookup.

The affirmative change is that the acquired degree-seven source has
constant-probability coverage, with uniformly short binary-exponent
descriptions for all targets. The remaining issue is the paid modular
representation computation, rather than existence within a monic
quadratic coefficient box.

The later [unit-basis and bounded-height algorithm](cubic-unit-saturation.md)
applies to the modulo-four variant of this degree-seven construction,
or to a separately verified full-rank family of supplied short units.
It acquires a full global unit basis and searches every fixed expanded
coefficient-bit bound for the required common-ideal, norm-prescribed
atoms in polynomial work in that bound. This does
not solve the lookup above: exponents below $N$ have only $O(n)$
binary digits, while their expanded unit coordinates can require
exponentially many bits. The two description sizes remain distinct.
