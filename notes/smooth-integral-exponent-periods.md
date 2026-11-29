# Full integral exponent kernels with smooth periods

The [prime-power kernel](integral-exponent-period-kernel.md) extends to
any period with a supplied small-prime factorization. For a prescribed
finite prime support, there is also a complete compact procedure that
acquires the least common period or certifies that none with this
support exists. The local unit presentations are acquired separately
at the supplied primes; the conductor is not factored.

There is a concrete sufficient condition for period existence. A
supported-coordinate annihilator can be tested for smoothness. When
it passes, an explicit factored period follows, even with linear
helpers. This annihilator omits helper-helper differences, which would
unnecessarily introduce factors of the unknown modulus when helper
centers are multiples of it. Numerical period size, expanded output,
helper rank, and favorable component admission remain separate costs.

## 1. The actual integral lattice and finite quotient

Use distinct positive integers $C_1,\ldots,C_s$, with $s\ge1$, and
optionally distinct integers $a_1,\ldots,a_m$. Set

$$
 \begin{gathered}
 k_i(Y)=Y^2+C_iY-1,
 \qquad B_m(Y)=\prod_{j=1}^m(Y-a_j),\\
 H(Y)=\left(\prod_{i=1}^s k_i(Y)\right)B_m(Y),
 \qquad R=\mathbb Z[Y]/H,\\
 S=\prod_{i=1}^s\mathbb Z[y_i]/k_i(y_i)\times\mathbb Z^m,
 \qquad n_S=2s+m.
 \end{gathered}
$$

Empty helper products equal one. Positive $C_i$ make the distinct
quadratics irreducible over $\mathbb Q$; no linear helper factor
coincides with one. The literal remainder map embeds $R$ as an
integer sublattice of $S$. Acquire its matrix and index

$$
                         \Delta=[S:R]>0.
$$

Equivalently, $\Delta$ is the product of the absolute pairwise
resultants of all the displayed component polynomials. If their
coefficients and centers have at most $L$ bits, then
$\log(2\Delta)=O(n_S^2(L+1))$. The integer adjugate proves
$\Delta S\subset R$.

Let $g_i$ have coordinate $y_i^2$ in quadratic component $i$ and
one in every other component, including the helpers. Define

$$
 u(e)=\prod_i g_i^{e_i},
 \qquad
 \Lambda=\{e\in\mathbb Z^s:u(e)\in R\}.
$$

All these elements are units of norm one. If such an element belongs
to $R$, its multiplication-matrix adjugate gives its inverse in $R$.
Thus $\Lambda$ is a genuine integer subgroup, including signed
exponents. The inverse $y_i^{-1}=y_i+C_i$ is explicit.

For $\Delta>1$, the actual finite group controlling periods is

$$
 Q_\Delta=(S/\Delta S)^\times/(R/\Delta S)^\times,
 \qquad |Q_\Delta|\le\Delta^{n_S}.
$$

An ambient unit in the finite subring $R/\Delta S$ has its inverse
there, because its multiplication is an injective endomorphism of a
finite set. Hence the displayed denominator really is a subgroup.
The class of $g_i^r$ is trivial precisely when $g_i^r\in R$.
The group is not enumerated: binary powering modulo $\Delta$ and
integer-lattice membership perform every test. If $\Delta=1$, then
$R=S$, all coordinate periods are one, and $\Lambda=\mathbb Z^s$.

## 2. A supplied factored period gives the full kernel

Supply a positive integer $M$ with a verified factorization

$$
                     M=\prod_{p\in\mathcal P}p^{a_p},
                     \qquad a_p\ge1.
$$

Here $\mathcal P$ is a finite set of distinct primes. Empty support
means $M=1$. Primality and factorization verification cost polynomial
work in the numerical primes and $\log(2M)$. A promise that all
prime factors are at most a public bound $B$ can instead be verified
by sieving those primes and dividing them out; a nonunit residual
is a failed support test, not a request to factor that residual.

Verify every **full** coordinate period $g_i^M\in R$ modulo
$\Delta$. Pair tests alone do not replace this verification. If all
pass, $M\mathbb Z^s\subset\Lambda$ and $u(e)^M\in R^\times$ for
every $e\in\mathbb Z^s$. If $M=1$, this already proves
$\Lambda=\mathbb Z^s$, so no local computation is needed.

The exact pair conditions are

$$
 \begin{aligned}
 y^{2(e_i-e_{i'})}&=1
       &&\text{in }(\mathbb Z/(C_{i'}-C_i))[y]/k_i,\\
 a_j^{2e_i}&=1
       &&\pmod{k_i(a_j)}.
 \end{aligned}
$$

Helper-helper pairs have equal prescribed value one and impose no
exponent condition. A modulus of absolute value one is trivial.
The bases in the other pair quotients are units. Their orders divide
the verified $M$ and are acquired exactly by repeatedly removing
each supplied prime whenever the smaller power is one. Thus pair
compatibility is an acquired system of integer congruences, not a
bounded exponent search. Write its lattice as
$\Lambda_{\mathrm{pair}}$.

For each $p\in\mathcal P$, set

$$
       \Lambda_p=\{e:u(e)\in R_{(p)}\},
       \qquad b_p=v_p(\Delta).
$$

The exact global identity is

$$
                \Lambda=\Lambda_{\mathrm{pair}}
                              \cap\bigcap_{p\in\mathcal P}\Lambda_p.
$$

The inclusion from left to right is immediate. For the converse, let
$\ell\notin\mathcal P$ be a prime dividing $\Delta$ and put
$b=v_\ell(\Delta)$. Pair compatibility gives a common polynomial
residue modulo $\ell$ by generalized CRT in $\mathbb F_\ell[Y]$.
Choose a lift $r\in R$ agreeing with $u(e)$ modulo $\ell S$.
All its component residues are units, so its multiplication
determinant is prime to $\ell$ and $r\in R_{(\ell)}^\times$.
Now

$$
     u(e)/r\in1+\ell S_{(\ell)},
     \qquad
     (u(e)/r)^{\ell^{b-1}}
                  \in1+\ell^bS_{(\ell)}\subset R_{(\ell)}.
$$

The second assertion follows by the actual binomial principal-unit
filtration, including $\ell=2$. It implies
$u(e)^{\ell^{b-1}}\in R_{(\ell)}^\times$; norm one supplies the
inverse there. The full period supplies $u(e)^M\in R^\times$.
Since $\gcd(M,\ell^{b-1})=1$, an integer Bezout combination of
these two powers proves $u(e)\in R_{(\ell)}^\times$.
At primes not dividing $\Delta$, the two localized orders coincide.
At primes in $\mathcal P$, the separate local tests apply. Belonging
to all localizations of the integer lattice $R$ proves global
membership. No factorization of $\Delta$ occurs in this proof's
implementation.

## 3. Local presentations, count, and sampling are acquired

Only $b_p=v_p(\Delta)$ for the supplied primes are computed, by
repeated division. A prime with $b_p=0$ contributes no constraint.
For $b_p>0$, acquire

$$
 R^{(p)}=R+p^{b_p}S=S\cap R_{(p)},
 \qquad
 Q_p=(S/p^{b_p}S)^\times/(R^{(p)}/p^{b_p}S)^\times.
$$

The [complete prime-power construction](integral-exponent-period-kernel.md#4-a-complete-presentation-of-the-ambient-unit-group)
acquires an integer presentation of this quotient. Its steps do not
depend on $M$ having only one prime factor:

* Enumerate each quadratic or linear residue-unit table modulo $p$.
  Each component has at most $p^2$ elements.
* Adjoin the literal generators $1+p^k e_l$ for the additive basis
  of $S$ and $1\le k<b_p$. Residue tables and triangular $p$th-power
  carries give a complete abelian presentation, because they reduce
  every word to the unique residue-and-principal-digit normal form.
* Acquire the subring's residue units by generalized polynomial CRT.
  Its residue image is $\mathbb F_p[Y]$ modulo the least common
  multiple of the component polynomials. All primary blocks have
  degree at most two, even when linear helpers coincide with a
  quadratic root modulo $p$.
* Acquire the principal subgroup layers from
  $R^{(p)}\cap p^kS$ by integer lattice arithmetic. Their lifted
  units $1+z$ and the residue lifts generate the entire subring unit
  image by actual layer peeling.

Encoding $g_i$ in this presentation and projecting an integer kernel
acquires the full preimage lattice $\Lambda_p$. Intersect the
finitely many acquired lattices with the pair congruences. The
identity in Section 2 proves that the result is the entire
$\Lambda$, not merely a sublattice with a sufficient condition.

Let $L_\Lambda$ be its integer basis matrix. The matrix
$K=L_\Lambda^{-1}MI_s$ is integral. Smith form acquires the exact
quotient $\Lambda/M\mathbb Z^s$, the count

$$
       Z=\frac{M^s}{[\mathbb Z^s:\Lambda]},
$$

and the explicit independent-digit bijection giving a uniform tuple
in $\Lambda\cap\{0,\ldots,M-1\}^s$. This is exactly the
[previous quotient sampler](integral-exponent-period-kernel.md#6-the-full-lattice-exact-count-and-uniform-sampling)
with a general $M$. It does not enumerate $M^s$ tuples. The case
$M=1$ has its single zero representative.

Without helpers, the whole diagonal belongs to $\Lambda$. Thus
$M\mid Z$; either $Z=M$ and all representatives are common, or
uniform noncommon sampling costs at most two expected draws.
With helpers, acquire the actual intersection with the diagonal by
adding $e_i-e_1\equiv0\pmod M$. If its count is $Z_0<Z$, then
$Z_0/Z\le1/2$, again giving exact uniform noncommon sampling in at
most two expected draws. Equality certifies that the acquired box
contains no noncommon tuple. No diagonal inclusion is assumed for
fixed helper values one.

The residue-table construction uses $O(n_Sp^4)$ table relations at
prime $p$ and polynomially many principal-layer relations. Integer
kernels and normal forms have polynomial bit complexity in their
explicit inputs, as justified in the linked kernel note. Consequently
deterministic preprocessing and expected compact sampling have bounds
polynomial in

$$
              n_S,\ L,\ \log(2M),\ 1+\sum_{p\in\mathcal P}p^4.
$$

All local moduli have polynomial bit length, since
$b_p\log p\le\log\Delta$. In particular, a support contained in
the primes at most $B$ gives a polynomial bound in $n_S,L,B$ and
$\log(2M)$. The bound is not polynomial in $\log B$; the numerical
small-prime tables are charged.

## 4. Acquire the least period on a prescribed prime support

The full common period is not required as an input. Supply only a
finite allowed prime set $\mathcal P$. Suppose first $\Delta>1$.
For each $p\in\mathcal P$, acquire the least nonnegative integer
$A_p$ such that

$$
                         p^{A_p}\ge\Delta^{n_S}.
$$

Integer powers and comparisons compute it without real logarithms;
$A_p\le n_S\,\mathrm{bitlength}(\Delta)$. Set

$$
                           E=\prod_{p\in\mathcal P}p^{A_p}.
$$

Every coordinate class in $Q_\Delta$ whose order is supported on
$\mathcal P$ is killed by $E$: its order is at most
$\Delta^{n_S}$, so every prime valuation is bounded by the
corresponding $A_p$. Conversely, a class killed by $E$ has order
supported on $\mathcal P$. Thus the exact tests

$$
                              g_i^E\in R\quad\text{for all }i
$$

decide whether any full common period with this prime support exists.
A failed test certifies its absence for the supplied support.
If all pass, repeatedly remove a prime factor from $E$ whenever all
coordinate tests still pass. The final integer is the least common
multiple of the actual coordinate-class orders, hence the **least
full common period** $M$. Its small-prime factorization is retained.
Prime removal is complete because a failed removal witnesses a
necessary prime valuation in at least one coordinate order; removing
other primes cannot change that valuation.

If $\mathcal P$ is empty, $E=1$ and the tests simply decide whether
all $g_i$ already belong to $R$. If $\Delta=1$, the answer is always
the least period $M=1$, for any allowed support. More generally a
least period one implies $\Lambda=\mathbb Z^s$. When a nontrivial
box is desired and $\mathcal P$ is nonempty, one may replace $1$
by any supplied prime; this remains a verified full period. With
empty support the only supported period is one.

The binary length of the universal $E$ satisfies

$$
 \log E\le |\mathcal P|\,n_S\log\Delta
                              +\sum_{p\in\mathcal P}\log p.
$$

All prime-removal counts are polynomial as well. Thus this detector,
least-period acquisition, and the subsequent compact kernel/sampler
have polynomial cost in $n_S,L$ and the numerical prime-support
budget above. They never factor $\Delta$ or solve an unknown-order
discrete logarithm. The least numerical $M$ can still be exponentially
large; only its binary description has been paid at this point.

## 5. A supported-coordinate smoothness test supplies a period

Testing smoothness of the full $\Delta$ can impose unnecessary
conditions when helpers are present. In particular, distinct centers
congruent to zero modulo the factoring input have differences
divisible by that input. Those helper-helper resultants appear in
$\Delta$ even though every $g_i$ has the same value one in all
helper coordinates.

Use instead the explicitly acquired integers

$$
 D_i=\prod_{i'\ne i}(C_{i'}-C_i),
 \qquad N_i=\prod_{j=1}^m k_i(a_j),
 \qquad J_i=|D_iN_i|,
 \qquad \delta=\mathrm{lcm}_{1\le i\le s}J_i.
$$

All are nonzero, and their bit lengths are polynomial in $n_S,L$.
They require polynomial evaluation and integer gcd/lcm operations,
with no factorization. Let $S_{\mathrm{seed}}\subset S$ be the
additive subgroup supported on the quadratic coordinates and zero
on all helper coordinates. Then

$$
                            \delta S_{\mathrm{seed}}\subset R.
$$

For the proof, an integer polynomial supported at quadratic component
$i$ is divisible by

$$
               H_i(Y)=\prod_{i'\ne i}k_{i'}(Y)B_m(Y).
$$

Its value there is
$D_i y_i^{s-1}B_m(y_i)$. The factor $y_i^{s-1}$ is an integral
unit, while $B_m(y_i)$ has nonzero norm $N_i$. Its conjugate is
integral and satisfies $B_m(y_i)\overline{B_m(y_i)}=N_i$.
Therefore $J_iO_i$ is contained in
$D_i y_i^{s-1}B_m(y_i)O_i$. A linear integer representative in
$O_i$, multiplied by $H_i$, realizes each such supported vector.
Summing over coordinates proves the containment for $\delta$.

Supply a numerical smoothness bound $B\ge2$. Sieve the primes up
to $B$ and divide them out of $\delta$. If a residual greater than
one remains, this sufficient construction does not apply; the
general support detector of Section 4 is still available. If the
test succeeds, it acquires the complete factorization

$$
                           \delta=\prod_{\ell}\ell^{b_\ell},
                           \qquad \ell\le B.
$$

Every unit of a quadratic order modulo $\ell^{b_\ell}$ is killed
by

$$
                              \ell^{b_\ell}(\ell^2-1).
$$

Indeed, modulo $\ell$ the monic quadratic is irreducible, splits
with distinct roots, or has a repeated root. The corresponding unit
groups are those of $\mathbb F_{\ell^2}$, of two copies of
$\mathbb F_\ell$, or of the dual-number algebra. Their exponents
divide respectively $\ell^2-1$, $\ell-1$, or
$\ell(\ell-1)$. In every case $\ell(\ell^2-1)$ kills the
residue unit. The principal filtration then contributes at most
$\ell^{b_\ell-1}$. This proof includes $\ell=2$.

Consequently the explicitly factored integer

$$
                       M_0=\prod_{\ell\mid\delta}
                                  \ell^{b_\ell}(\ell^2-1)
$$

kills each $y_i^2$ modulo $\delta$. Hence
$g_i^{M_0}-1\in\delta S_{\mathrm{seed}}\subset R$, proving every
full coordinate period. The empty product for $\delta=1$ gives
$M_0=1$, in which case every coordinate is already integral.

Each factor $\ell^2-1=(\ell-1)(\ell+1)$ has all prime factors
at most $B+1$. Trial division by the sieved primes through $B+1$
acquires the factorization of $M_0$ in polynomial work in $B$ and
the input bit lengths. Its binary length is

$$
                        O(\log(2\delta)+B\log(B+1)).
$$

One can directly remove unnecessary prime factors from this verified
$M_0$ to obtain the least full period; no larger universal exponent
is needed for this branch. The resulting full integral lattice and
uniform exponent law are therefore acquired in polynomial compact
work for every input passing this explicit $\delta$-smoothness test.
There is no additional period-existence rejection on this subfamily.

This does not acquire square-image lifts whose $\delta$ is smooth
at a useful rate, or bound the resulting numerical period. Those
remain arithmetic source questions. The test deliberately excludes
helper-helper differences. In the special case of a single helper
at $a_1=0$, every $k_i(a_1)=-1$, so $\delta$ is unchanged from
the quadratic-only construction. More strongly, $H_{\rm quad}(0)=\pm1$
gives an integral CRT isomorphism
$\mathbb Z[Y]/(YH_{\rm quad})\simeq
 (\mathbb Z[Y]/H_{\rm quad})\times\mathbb Z$.
Appending that value-one helper imposes no new coordinate-period
or integral-exponent constraint.

## 6. Expanded outputs and the source law

The compact algorithm outputs the full integer basis, exact quotient
count, and binary exponent representatives. For $0\le e_i<M$,
writing the positive remainders $Y^{2e_i}$ and their unique integral
interpolant of degree below $n_S$ still costs
$\mathrm{poly}(n_S,M,L)$. Negative anchor remainders have the same
integrality condition, by the common scalar $-1$ when all components
are negated. For the helper-value-one completion, the sampled
positive remainders and positive helper values are used directly.

More generally, an actually acquired signed tuple $e\in\Lambda$
can be expanded with cost polynomial in $n_S,L$ and
$1+\max_i|e_i|$, using $y_i^{-1}=y_i+C_i$. There is no requirement
to reduce it to a possibly much larger period representative. This
is an output-size statement, not an acquisition of a short tuple
or a uniform short-box law.

All period tests, prime choices, lattice operations and samples use
public data and independent public coins. Thus they preserve the
stipulated full conditional private-root fibers of the underlying
seed source. The [monic completion](integral-period-monic-completion.md)
can then acquire a modular root from the expanded helper interpolant.
The present construction does not acquire independent helper rank,
an eligible component, or a favorable history-conditional admission
rate. It gives additional exact source operations, not a new whole
factoring bound.

The local presentations, smooth-support detector, annihilator
construction, lattice algorithms and costs here are ordinary proofs.
The [principal-unit core](principal-unit-filtration-formalization.md)
checks only the finite carry, product, inverse and peeling identities
used within those proofs. The
[conductor-descent companion](conductor-unit-descent-formalization.md)
additionally derives the first subring power from actual conductor
containment and a residue match, then reconstructs the unit from its
two coprime powers using computed Bezout coefficients. It does not
acquire the orders, matching residue, period, full kernel, or any
algorithmic cost claimed here.
