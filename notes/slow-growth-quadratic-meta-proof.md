# Meta-proof for a slowly growing exponent

Let $N=pq$ with distinct odd primes. Fix $n=\mathrm{bitlength}(N)$
and $g(n)=1+\log_2^*n$. The target
throughout is $\mathbb E T_N\le n^{O(g(n))}$. A polynomial exponent
is not required.

The complete two-pass calculation now gives an exact rank diagnostic.
If the first norm matrix has rank $r_1$ and the second augmented
matrix has rank $r_2$, the global-square kernel has dimension
$k-r_1+1-r_2$. With $w$ row coordinates and a known-root helper
matrix $D$, the row projection has dimension
$w+\mathrm{rank}(D)-\mathrm{rank}[\kappa,D]$.
The [Lean rank statements](../formalization/Wimmelbilder/TwoPassKernelRank.lean)
make those linear-algebra hypotheses explicit.
Any further incidence map to the actually retained root directions
must also be applied; formal rows are not automatically independent
retained directions.

A sufficient arithmetic route to such a deficit has the dimension budget
$$
                  k>v+\omega(|D_K|)+1.
$$
Here $k$ is the number of acquired rows in one quadratic field,
$v$ is their valuation-parity rank at **all** finite prime ideals,
and $D_K$ is its fundamental discriminant. The dimension and
extraction deductions below are proved. The assertion that an actual
row source satisfies this inequality at the required rate remains
an explicit construction obligation.

## 1. Mathematical data

An acquired family consists of a nonsquare integer $\Delta$, a residue
$\delta^2=\Delta\pmod N$, and $k$ nonzero elements
$x_i=a_i+b_i\sqrt\Delta$ of $K=\mathbb Q(\sqrt\Delta)$.
Require $\gcd(2\Delta,N)=1$ and unit denominators for all written
coordinates. Put $R_i=a_i+b_i\delta\pmod N$, a unit.

Retain roots $h_i^2=R_i$. Conditional on the entire exposed family
and every choice used to acquire it, they must be independent and
uniform on their $4^k$ choices. Acquisition work, rejected families,
and the written coordinate lengths are all charged.

Define the linear map
$$
 \nu:\mathbb F_2^k\longrightarrow\bigoplus_{\mathfrak p}\mathbb F_2,
 \qquad \nu(e)_{\mathfrak p}
       =\sum_i e_i v_{\mathfrak p}(x_i)\pmod2,
 \qquad v=\dim\mathrm{im}(\nu).
$$
The sum ranges over every finite prime ideal, including those above
two. This is a proof statistic; the eventual algorithm need not
factor ideals to compute it.

## 2. The square-class dimension deduction

Let
$$
 S_2(K)=\{x\in K^\times:(x)=\mathfrak a^2\}/K^{\times2}.
$$
There is an exact sequence
$$
 1\longrightarrow\mathcal O_K^\times/\mathcal O_K^{\times2}
 \longrightarrow S_2(K)
 \longrightarrow\mathrm{Cl}(K)[2]\longrightarrow1.
$$
The last map sends $x$ to the class of the unique ideal whose square
is $(x)$. Surjectivity follows from the definition of two-torsion.
If that ideal is $(y)$, then $x/y^2$ is a unit, proving exactness.

The unit square-class dimension is two in the real quadratic case
and one in the imaginary case. If $t=\omega(|D_K|)$, genus theory
gives narrow class-group two-rank $t-1$; the ordinary group is a
quotient. Consequently
$$
                      \dim S_2(K)\le t+1.
$$
The exact-sequence formulation is described in
[Dummit–Voight, Section 3](https://arxiv.org/html/1702.00092v2#S3).
The narrow quadratic rank formula is
[Sasaki, Section 2, Proposition 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EAF813B65F77C3B6671B1DA1403F86FA/S0027763018000168a.pdf/distribution_of_galois_groups_of_maximal_unramified_2extensions_over_imaginary_quadratic_fields.pdf).

Now $\ker\nu$ has dimension $k-v$, and its image in
$K^\times/K^{\times2}$ lies in $S_2(K)$. Thus
$$
 k>v+t+1
 \quad\Longrightarrow\quad
 \exists e\in\{0,1\}^k\setminus\{0\},\quad
                 \prod_i x_i^{e_i}=y^2\text{ for some }y\in K.
$$
This is the linear deduction being formulated in
[QuadraticSquareClassDeficit.lean](../formalization/Wimmelbilder/QuadraticSquareClassDeficit.lean).
The arithmetic identification with ideal valuations and the genus
bound are explicit hypotheses of that formal deduction; they are
not concealed as completed Lean number-field theorems.

For an arbitrary radicand, $t\le\omega(2\Delta)$. For the actual
monodromy discriminant $\Delta=\tau^2-4T^2$, one has $D_K\mid\Delta$
and may use $t\le\omega(|\Delta|)$.

## 3. Compute the whole kernel by two rational calculations

Finite enumeration is unnecessary. First compute the rational
square-class kernel of the norms $\mathrm N(x_i)$. Let the binary
columns of $B$ be a basis for that kernel and put
$\gamma_j=\prod_i x_i^{B_{ij}}$. Acquire a rational square root
$s_j$ of $\mathrm N(\gamma_j)$.

For a nonrational $\gamma_j$, set
$$
\kappa_j=\mathrm{Tr}(\gamma_j)+2s_j,\qquad
\rho_j=\gamma_j+s_j.
$$
Then $\kappa_j\ne0$ and
$\gamma_j\kappa_j=\rho_j^2$. For a rational $\gamma_j$, take
$\kappa_j=\rho_j=\gamma_j$, giving the same identity.

The second rational square-class calculation uses the $\kappa_j$
together with $\Delta$. An element of $\mathbb Q^\times$ is a
square in $K$ exactly when it or its quotient by $\Delta$ is a
rational square. Thus
$$
\prod_j\kappa_j^{c_j}\Delta^f=q^2
\quad\Longrightarrow\quad
\prod_j\gamma_j^{c_j}
 =\left(\frac{\prod_j\rho_j^{c_j}(\sqrt\Delta)^f}{q}\right)^2.
$$
Conversely every square product of the $\gamma_j$ supplies one of
these rational relations. This is an equivalence, not only a
sufficient source of relations.

There is one exact correction when returning to the original rows.
For $z_i=\sum_j B_{ij}c_j$ and $e_i=z_i\bmod2$,
$$
\prod_j\gamma_j^{c_j}
 =\left(\prod_i x_i^{e_i}\right)
  \left(\prod_i x_i^{\lfloor z_i/2\rfloor}\right)^2.
$$
Divide the acquired root by the final displayed factor. The
equivalence and literal corrected root are proved in
[KernelParityLift.lean](../formalization/Wimmelbilder/KernelParityLift.lean).
The quadratic norm descent and complete finite-product criterion
are formulated in
[QuadraticSquareClassKernel.lean](../formalization/Wimmelbilder/QuadraticSquareClassKernel.lean).

Rational square-class calculations use a pairwise-coprime basis of
positive integers, a sign row, and parity of the represented
exponents. Perfect-square bases can be removed with their exact
roots. A nonsquare basis element has a prime with odd exponent;
coprimality makes that witness unique to its column, proving
independence. This algebra is formulated in
[GcdFreeSquareClasses.lean](../formalization/Wimmelbilder/GcdFreeSquareClasses.lean).

The basis can be acquired without factoring integers. Split any
overlap of two bases using their gcd, update the exact exponent
representations, and merge duplicate bases. Each nontrivial split
decreases the product of distinct bases by at least a factor of two,
so there are at most the initial total bit length many refinements.
All basis integers divide initial inputs; the representation
exponents and every intermediate rational have polynomial bit
length. Binary elimination and reconstruction are polynomial too.
The complete written-family kernel consequently has polynomial
work in $k,L$.

## 4. An independent exact square test

Enumerate the $2^k-1$ nonempty subsets. To test whether
$A+B\sqrt\Delta$ is a square, first handle $B=0$ by testing whether
$A$ or $A/\Delta$ is a rational square.

For $B\ne0$, test whether
$A^2-\Delta B^2=q^2$ rationally. For both signs of $q$, test
$u^2=(A+q)/2$. A nonzero candidate determines $w=B/(2u)$;
verify $(u+w\sqrt\Delta)^2=A+B\sqrt\Delta$ exactly.
Reduced rational square tests use integer square roots.

If the radicand and coordinate bit lengths are at most $L$, this
costs $2^k\mathrm{poly}(k,L)$ bit work. Neither an ideal
factorization nor a class-group computation is an input.
The coordinate identities are formulated in
[QuadraticSquareExtraction.lean](../formalization/Wimmelbilder/QuadraticSquareExtraction.lean).

This is a second, independently checked way to test a supplied
candidate. It is no longer the primary whole-kernel algorithm.

## 5. Specialize without an unverified denominator

Every acquired square root $y=u+w\sqrt\Delta$ has denominators
prime to $N$. To prove this, fix $\ell\mid N$. If $u$ or $w$ has
negative $\ell$-valuation, multiply both by $\ell^m$ for their
largest denominator exponent. The resulting $U,W$ are integral
and not both zero modulo $\ell$.

The equations $u^2+\Delta w^2=A$ and $2uw=B$ then imply
$U^2+\Delta W^2=UW=0\pmod\ell$. Since $2\Delta$ is a unit,
either zero forces the other, a contradiction.

Therefore $d=u+w\delta$ is actually computed with unit
denominators and satisfies $d^2=\prod_i R_i^{e_i}$.
The retained product $H=\prod_i h_i^{e_i}$ ranges uniformly over
the four roots of this same unit value, so $\gcd(H-d,N)$ is proper
with probability exactly one half.

## 6. Close the requested exponent once acquisition is proved

The polynomial whole-kernel calculation permits
$k,L\le n^{C g(n)}$; there is no $2^k$ extraction restriction.
Include that calculation and all rejected proposals in the attempt cost.
If its conditional mean is at most $n^{A g(n)}$, and its actual
conditional probability of the dimension inequality is at least
$n^{-B g(n)}$, fresh attempts give
$$
 \mathbb E T_N
 \le\mathrm{poly}(n)+2n^{(A+B)g(n)}
 =n^{O(g(n))}.
$$
Attempt duration may depend on its outcome. The bounds must hold
uniformly after every reached history, and a failed root comparison
is followed by a fresh retained family.

## 7. The construction obligation, with no suppressed rank term

It remains to acquire the stated family at those written heights
and complete costs, with
$$
 \Pr\{k-v-\omega(|D_K|)-1>0\}\ge n^{-O(g(n))}.
$$
The [cycle conic source](cycle-conic-known-root-source.md) proves its
root law and sampling work; its transfer matrices give a common
quadratic algebra. Its conic identities and fiber reconstruction
are formulated in
[CycleConicSource.lean](../formalization/Wimmelbilder/CycleConicSource.lean).

For cyclic monodromy based at $i$ with lower-left entry $C_i$, the
actual norm formula is
$$
                  \mathrm N(r_i)=t_i^2 C_{i+1}/C_i.
$$
Thus the continuants can contribute independent valuation
directions. Low ramification alone does not establish the dimension
inequality.

There is no generic algebraic identity that fills this step.
The independent sign changes
$h_i\mapsto\varepsilon_i h_i$,
$a_i\mapsto\varepsilon_{i-1}a_i$
fix all exposed $R_i,t_i$. They make the private circle function
field have degree $2^k$ over the exposed field, so the $k$ row
square classes are independent before arithmetic specialization.

The next arithmetic proof must bound this actual valuation deficit,
or change the source to share its valuation directions while
retaining the root directions. Field degree, norm one, or a count
of formal rows cannot replace that estimate.

For the exact matrix route, the corresponding target is instead a
nonzero useful projection with the same complete cost and probability
bounds. The [uniform auxiliary proposal](square-class-small-representatives.md)
cannot supply that rate at affordable rank; an arithmetically biased
source needs its own acquisition proof.
