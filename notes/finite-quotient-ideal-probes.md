# Short first-layer probes from finite quotients

This supplies an actual probe for a small-norm ideal given by HNF. It
does not require a linear presentation of that ideal or an expanded
generator of its square. The construction uses polynomial expected
bit work, given the complete factorization of the ideal norm.

The application is the retained state of the
[original-seed source](original-seed-square-anchor-source.md). Its
small-norm ideal can be reused after an accepted recombination. A probe
may introduce a larger residual ideal; no decrease or useful-hit rate
is asserted here.

For larger retained ideals, the
[low-degree lattice source](short-lattice-ideal-probes.md) gives a
different acquired probe: an ideal of $`n^{1/2+o(1)}`$ norm bits has
$`n^{3/4+o(1)}`$-bit probe norms in the original-seed field. That
source also forces a previously acquired ideal factor, but does not
claim the first-layer property proved below.

## 1. Written-order input and output

Let $`f\in\mathbb Z[X]`$ be monic irreducible of degree $`D`$, let
$`K=\mathbb Q(\alpha)`$ with $`f(\alpha)=0`$, and use the written
monogenic order $`\mathcal O=\mathbb Z[\alpha]`$. Put
$`H_f=\max(2,\|f\|_1)`$. Supply an integral nonzero invertible ideal
$`I`$ by its HNF in the power basis, together with

$$
S=[\mathcal O:I],\qquad S=\prod_p p^{a_p}.
$$

The factor list is part of the input. Its acquisition remains charged
to the operation producing the state. No factorization of the field
discriminant or maximal-order computation is used.

Also supply the order map $`\alpha\mapsto g\pmod N`$, with
$`\gcd(S,N)=1`$. The algorithm returns a proper factor of $`N`$ or an
explicit integer polynomial $`b`$ representing a nonzero element
$`\beta=b(\alpha)`$ such that

$$
(\beta)+I^2=I,\qquad \beta(g)\in(\mathbb Z/N)^*.
$$

For $`S>1`$, its degree is below $`2\lceil\log_2 S\rceil`$ and its
coefficients lie in $`[0,2S^2)`$. For $`S=1`$, take $`\beta=1`$.
Invertibility is essential; maximality of the order is unnecessary.

## 2. A monic annihilator of the finite quotient

The case $`S=1`$ is already settled; assume $`S>1`$ below.

Invertibility gives

$$
|\mathcal O/I^2|=S^2,\qquad |I/I^2|=S.
$$

Indeed, an invertible ideal is locally principal over the semilocal
rings $`\mathcal O\otimes\mathbb Z_p`$. Multiplication determinants
therefore give multiplicativity of the index, including for this
nonmaximal order. Since the additive quotient has order $`C=S^2`$,
$`C\mathcal O\subseteq I^2`$.

Compute $`I^2`$ by multiplication and HNF, and let
$`A=\mathcal O/I^2`$. For $`p^{a_p}\parallel S`$, multiplication by
$`\alpha`$ acts on each finite vector space

$$
V_{p,k}=\frac{p^k\mathcal O+I^2}{p^{k+1}\mathcal O+I^2},
\qquad 0\le k\lt2a_p.
$$

Their dimensions sum to $`2a_p`$. Form the characteristic polynomial
of each action matrix. Lift **each factor** to a monic polynomial in
$`\mathbb Z[X]`$, then multiply these integer lifts. Each factor sends
one layer into the next; the product annihilates the $`p`$-primary
part of $`A`$.

Multiplication must occur after lifting. On $`\mathbb Z/4`$ with
$`\alpha=3`$, the two layer factors are $`X+1`$ over $`\mathbb F_2`$.
The integer product $`(X+1)^2`$ annihilates $`\alpha`$; lifting the
product $`X^2+1`$ from $`\mathbb F_2[X]`$ does not.

Let $`T=\max_{p\mid S}2a_p\le2\log_2S`$. Pad each product by a power
of $`X`$ to degree $`T`$, and CRT its nonleading coefficients modulo
$`p^{2a_p}`$. Retain leading coefficient one. This acquires a literal
monic integer polynomial $`P`$ with

$$
\deg P=T,\qquad 0\le P_j\lt C\quad(j\lt T),\qquad P(\alpha)\in I^2.
$$

Only now is coefficient reduction modulo $`p^{2a_p}`$ used. The layer
spaces, their action matrices, and the CRT use finite linear algebra
and integer lattice operations of polynomial bit complexity.

## 3. An acquired generator of the first layer

Put $`M=I/I^2`$ and $`B=\mathcal O/I`$. Invertibility makes $`M`$ a
projective $`B`$-module of rank one. A finite ring is semilocal, so
$`M`$ is free of rank one. The algorithm does not need a supplied
trivialization.

For each $`p\mid S`$, compute

$$
W_p=M/pM=I/(I^2+pI).
$$

This is free of rank one over the monogenic algebra
$`B/pB=\mathbb F_p[X]/(h_p)`$. Thus the actual multiplication matrix
$`U_p`$ of $`\alpha`$ on $`W_p`$ is cyclic. Write
$`r_p=\dim_{\mathbb F_p}W_p\ge1`$.

Draw a uniform vector $`v\in W_p`$ and test the rank of its Krylov
matrix

$$
[v,U_pv,\ldots,U_p^{r_p-1}v].
$$

Full rank certifies a module generator. The success probability is
the unit fraction

$$
\prod_{\phi\mid h_p\text{ distinct}}(1-p^{-\deg\phi})
\gt\frac1{32(r_p+1)}.
$$

For completeness, there are at most $`p^j/j`$ distinct degree-$`j`$
irreducibles. Consequently the negative logarithm of the product is
at most $`H_{r_p}+2\le\log r_p+3`$. This proves the displayed bound,
including repeated factors. Neither $`h_p`$ nor its irreducible factors
must be computed. All failed vector draws and rank tests are charged;
the local expected trial counts add across primes.

Lift a successful vector to $`\gamma_p\in I`$. Integer CRT gives
$`e_p=1\pmod{p^{a_p}}`$ and zero modulo the other prime powers in
$`S`$. Set $`\gamma=\sum_p e_p\gamma_p`$. Its class generates
$`M/pM`$ for every $`p\mid S`$. The finite cokernel

$$
I/(\mathcal O\gamma+I^2)
$$

has order dividing $`S`$ and has zero reduction modulo every such
$`p`$. It is zero. Therefore $`(\gamma)+I^2=I`$ has been acquired,
and HNF verifies it directly. No principal-ideal oracle was used.

## 4. Degree compression and the public unit gate

Represent $`\gamma`$ in the power basis. Compute its monic remainder
modulo $`P`$ in $`(\mathbb Z/C)[X]`$, then lift coefficients to
$`[0,C)`$. This is the concrete bounded-degree algorithm, not a
search over a box.

Because $`P(\alpha),C\in I^2`$, the output $`b_0`$ has

$$
\deg b_0\lt T,\qquad 0\le (b_0)_j\lt C,\qquad
(b_0(\alpha))+I^2=I.
$$

Coefficient reduction throughout the division prevents intermediate
coefficient growth. For $`S>1`$, this class is nonzero in $`I/I^2`$.
Thus $`b_0(\alpha)`$ and $`b_0(\alpha)+C`$ are both nonzero.

Test the public values $`b_0(g)`$ and $`b_0(g)+C`$ against $`N`$.
A proper gcd is a factor. If the first gcd equals $`N`$, the second
value is a unit because $`C`$ is a unit. At most two tests therefore
produce a factor or the stated $`\beta`$, with coefficients below
$`2C`$. This does not assert that its full field norm is coprime to
$`N`$; that is a separate integer gcd test when the residual norm is used.

## 5. Norm invoice and reusable retained state

Let $`L=\lceil\log_2S\rceil`$. The coefficient norm of the selected
polynomial is at most $`2TS^2`$. The elementary Mahler bound gives

$$
0\lt|\mathrm{Nm}(\beta)|
\le(2TS^2)^D H_f^{T-1},
\qquad
\log_2|\mathrm{Nm}(\beta)|
\le(4D+2\log_2H_f)L.
$$

Thus the bound is uniform in the HNF shape. Its small-operand
application requires the actual $`D+\log H_f`$ invoice, in addition
to small $`\log S`$.

Compute the fractional inverse $`I^{-1}`$ by rational lattice linear
algebra and form

$$
I'=(\beta)I^{-1},\qquad
I'+I=\mathcal O,\qquad
[\mathcal O:I']=|\mathrm{Nm}(\beta)|/S.
$$

For example, $`I^{-1}`$ is the intersection of the inverse images of
$`\mathbb Z^D`$ under multiplication by the basis elements of $`I`$.
The first-layer equality proves integrality and comaximality. It removes
old prime ideals; other prime ideals above the same rational primes may
remain. The actual residual index is gcd-tested against $`N`$ and its
literal smaller-input guard is checked before calling the new factorer.

If the retained certificate is $`I^2=(\eta)`$ with private
$`h_\eta^2=\eta(g)`$, the update is

$$
I'^2=(\beta^2/\eta),\qquad
h_{\eta'}=\beta(g)/h_\eta.
$$

All choices above use public data and fresh public coins. This map is a
bijection of the retained root fibers under that public conditioning.
Different probes of one retained root are correlated; they are not
silently treated as independent fresh roots in a collision argument.

Future probe construction uses the new HNF and factor records. It does
not need a new linear presentation or an expanded $`\eta'`$. For
fixed $`I_0^2=(\eta_0)`$, retain the exact cochain
$`I_t=(c_t)I_0`$. An update has
$`c_{t+1}=\beta/(c_t\eta_0)`$. Its evaluation modulo $`N`$ uses public
unit values and a straight-line expression; no expanded generator is
needed for that evaluation. This does not assert a polynomial bound on
every expanded cochain or every subsequent global-reader computation.

In the published original-seed field,
$`D+\log H_f=O(\sqrt n+\mathrm{polylog}(n))`$. Consequently any state
with $`\log S\le\mathrm{polylog}(n)`$ has an acquired probe of
$`n^{1/2+o(1)}`$ norm bits. For a sequence of accepted recombinations
whose indices stay below a fixed such $`S_0`$, the same envelope applies
uniformly at every step. All failed cyclic-vector draws are included.

This supplies the probe mechanism for those small-norm states. It does
not supply accepted recombinations, preserve small norm automatically,
or prove a useful relation or a complete stopping bound. The algorithm
is stated in the written monogenic order; a nonmonogenic overorder is
not silently substituted for it.

## Finite proof scope

[FiniteIdealProbe.lean](../formalization/Wimmelbilder/FiniteIdealProbe.lean)
checks two finite algebra steps. `layer_product_annihilator` derives
vanishing of the evaluated polynomial product by induction through the
actual ideal layers. `polynomial_remainder_preserves_generated_ideal`
derives equality of generated ideals modulo the auxiliary ideal from
the literal polynomial division identity. The latter equality holds
for every divisor; monicity supplies the degree bound in the algorithm.

The characteristic-polynomial acquisition, integer lifting and CRT,
cyclic-vector sampling and probability, coefficient bounds, ideal
inversion and norm invoice above are ordinary proofs. The two finite
claims do not assert the whole source algorithm or an iteration rate.

The frozen target passed Lean 4.35.0 with all nine repository dependency
pins, no warnings and only `propext`, `Classical.choice`, and `Quot.sound`
in both axiom reports. An independent literal review checked both
proofs, and a separate cached canonical import passed. No dependency
build was needed. The source SHA-256 is
`b73615fbf204bdb6157b77e26446a74b26a4aa62471b9c5c37bfc8f565dc6c5e`.
The target and canonical-import receipt is
`/private/tmp/wimmelbilder-finite-ideal-probe-pinned-check.log`, SHA-256
`e7fff1525564d96221013bee561d1a63901cb03d6d0f1c807111a15e21e8f4da`.
