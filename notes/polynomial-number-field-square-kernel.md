# A polynomial algorithm for the supplied number-field square kernel

The entire square-product kernel of a supplied list in a supplied number
field can be computed in deterministic polynomial bit time, including
an exact square root for each basis product. The degree is part of the
input; the polynomial exponent does not depend on it.

The new analytic input is
[Cureton–Thorner, Theorem 1.1, printed page 3](https://hexagonmath.org/pdf/2610.00200v2):
for every number field $`E`$,

$$
\zeta_E(s)\ne0\qquad(\Re s>31/32,\ s\ne1).
$$

Only this Dedekind-zeta statement is needed. It removes the normal-closure
and tower costs of the [earlier complete reader](number-field-square-kernel.md).
It does not supply a useful relation when the input squareclasses
are independent.

## Explicit input and a common size bound

Supply a monic irreducible $`f\in\mathbb Z[X]`$ of degree $`d\ge1`$,
put $`K=\mathbb Q(\alpha)`$, and supply nonzero elements

$$
a_i=p_i(\alpha)/q_i,\qquad
p_i\in\mathbb Z[X],\quad \deg p_i<d,\quad q_i\in\mathbb Z_{>0},
\qquad 1\le i\le k.
$$

Let $`L`$ include their total written bit length and $`d+k+1`$.
The output is a binary basis of

$$
V=\left\lbrace e\in\mathbb F_2^k:
                 \prod_i a_i^{e_i}\in K^{\times2}\right\rbrace,
$$

with exact roots for its basis products, in $`\mathrm{poly}(L)`$
bit work. No integer factorization, maximal order, class group or
fundamental-unit basis is supplied.

How can one prime list test all $`2^k`$ products without writing them?
Compute by determinants the nonzero integers

$$
M=|\mathrm{disc}(f)|^2 4^d
      \prod_i |N_{K/\mathbb Q}(p_i(\alpha))|
      \prod_i q_i^d,
\qquad
Q=\left|2 \mathrm{disc}(f)
             \prod_i q_i\prod_iN_{K/\mathbb Q}(p_i(\alpha))\right|.
$$

Their bit lengths are polynomial in $`L`$; they are never factored.
For any binary product $`\gamma=\prod_i a_i^{e_i}`$, put

$$
q_e=\prod_{e_i=1}q_i,\qquad
\eta=q_e^2\gamma=\prod_{e_i=1}q_i p_i(\alpha)\in\mathbb Z[\alpha].
$$

If $`\gamma`$ is nonsquare, $`E=K(\sqrt\eta)`$ has degree $`2d`$.
The order $`\mathbb Z[\alpha,\sqrt\eta]`$ has discriminant

$$
\mathrm{disc}(f)^2N_{K/\mathbb Q}(4\eta).
$$

Every factor in $`M`$ is a positive integer. Thus
$`|\Delta_E|,|\Delta_K|\le M`$, uniformly over every binary product.
All rational primes ramified in $`E/K`$ divide $`Q`$.
A prime not dividing $`Q`$ also avoids the index of the written order,
the input denominators, and the norms of all input numerators.
No extension or subset has to be constructed to acquire these bounds.

## A degree-uniform separating prime

For a number field $`F`$ of degree $`r`$, define

$$
W_F(x)=\sum_{\mathfrak p}\sum_{j\ge1}
 \log N\mathfrak p w(N\mathfrak p^j/x),
\qquad
w(t)=
\begin{cases}
t(1-t),&0\le t\le1,\\
0,&t\gt1.
\end{cases}
$$

The [smoothed explicit-formula proof](smoothed-prime-ideal-estimate.md)
derives the following bound from the fixed zero-free half-plane:

$$
\left|W_F(x)-x/6\right|
 \le20x^{31/32}(\log|\Delta_F|+r),
\qquad x\ge2,                                      \qquad(1)
$$

The constant is absolute, including when the degree $`r`$ grows.
The main simplification is the factor-one comparison

$$
\frac1{|(\rho+1)(\rho+2)|}
 \le \Re\frac1{2-\rho},\qquad 0\le\Re\rho\le1.
$$

The real Hadamard identity at two bounds the sum on the right by
$`\tfrac12\log|\Delta_F|+\tfrac32`$. Consequently the full
zero contribution is bounded by this quantity times $`x^{31/32}`$.
The appendix proves the contour shift, the exact zero-at-zero residue,
and the remaining line bound $`x^{-1/2}(\log|\Delta_F|+15r)`$.
Together they give (1) without an implicit constant or a degree-dependent
zero-density estimate. The complex comparison and the numerical cutoff
inequality below are also checked in
[SmoothedZetaWeight](../formalization/Wimmelbilder/SmoothedZetaWeight.lean).

In $`W_K(x)-\tfrac12W_E(x)`$, split-prime contributions cancel.
An unramified inert prime contributes exactly its odd powers.
Ramified primes contribute nonnegative terms supported above $`Q`$.
Set

$$
\Lambda=2d+\lceil\log_2M\rceil+\lceil\log_2Q\rceil+2.
$$

The main term is $`x/12`$, with error at most
$`40\Lambda x^{31/32}`$. Delete all terms above primes dividing
$`Q`$, and all terms above rational primes $`p\le\sqrt x`$.
Each prime ideal contributes at most $`(\log x)/4`$ over all
powers, because $`w\le1/4`$. There are at most $`d`$ prime
ideals above each rational prime. The total deleted weight is therefore
at most

$$
\Lambda^2\log x+\Lambda\sqrt x\log x.
$$

Take the explicit integer cutoff

$$
B=64\Lambda,\qquad X=B^{64}.                         \qquad(2)
$$

Using $`\log X\le64B`$, the three error bounds at $`X`$ are

$$
40\Lambda B^{62},\qquad64\Lambda^2B,\qquad64\Lambda B^{33}.
$$

They equal $`(5/8)B^{63}`$, $`B^3/64`$ and $`B^{34}`$.
For $`B\ge64`$ each is at most $`X/64`$, so their sum is
$`3X/64\lt X/12`$. Positive weight remains. Every nonsquare binary
product thus has a degree-one inert prime above a rational prime
$`p\le X`$ with $`p\nmid Q`$. The same explicit numerical
prime cutoff works for all products.

## The finite matrix and exact roots

For every odd prime $`p\le X`$ not dividing $`Q`$, scan every
$`r\in\mathbb F_p`$ with $`f(r)=0`$. For each pair, evaluate
$`p_i(r)/q_i\in\mathbb F_p^\times`$ and let $`c_{p,r,i}`$ be
zero for a square and one for a nonsquare. Euler's criterion computes
these entries exactly. Let $`C_X`$ be the binary matrix of these rows.
Then

$$
\ker C_X=V.                                         \qquad(3)
$$

A global square has zero character in every row: its square root is
a unit in the local ring because its square is a unit there.
Conversely, the separating-prime argument applies to each nonsquare
product. Since its prime avoids the written discriminant, its
degree-one ideal is one enumerated linear root of $`f\bmod p`$.
Inertness gives a nonzero row character. This proves (3) for every
vector without a probabilistic union bound.

There are at most $`dX`$ rows. Even the simple scan through every
residue at every prime uses only $`\mathrm{poly}(L,X)`$ bit work;
finite-field factorization is unnecessary. All products are indexed
by binary vectors in the original list.

Compute a basis of $`\ker C_X`$. For each basis product, extract
an exact root by factoring $`Y^2-\gamma`$ over
the explicit field using
[A. K. Lenstra's deterministic polynomial algorithm](https://ir.cwi.nl/pub/2541/2541D.pdf).
At most $`k`$ original-list products are tested. Their
coordinates and all factorization inputs have polynomial length.
Here is also a direct bound on each returned root $`\beta^2=\gamma`$.
The element $`y=q_e\beta`$ is integral because
$`y^2=\eta\in\mathbb Z[\alpha]`$. The integer trace matrix

$$
G_{ij}=\mathrm{Tr}_{K/\mathbb Q}(\alpha^{i+j}),
\qquad 0\le i,j<d,\qquad \det G=\mathrm{disc}(f)\ne0
$$

and the integer vector $`t_j=\mathrm{Tr}(y\alpha^j)`$ give
the power-basis coordinate vector

$$
[\beta]=\frac{\mathrm{adj}(G) t}
                  {q_e \mathrm{disc}(f)}.
$$

The Cauchy bound on the conjugates of $`\alpha`$ and
$`|\sigma(y)|=\sqrt{|\sigma(\eta)|}`$ bound every numerator's
bit length by a polynomial in $`L`$. The denominator is an
explicit polynomial-bit integer; it is not factored. This proves the
output-size bound in the original field, without a tower or integral
basis computation. Empty lists and zero-dimensional kernels return
the empty basis.

The earlier doubling-cutoff stopping rule remains an optional implementation:
true squares are never removed, and a candidate kernel is exact as soon
as every basis product is globally square. That implication does not
depend on the analytic estimate. Bound (2) now gives an explicit
polynomial stopping range.

## Scope in the factoring discussion

Polynomially growing degree and polynomially many arbitrary nonzero
atoms are now permitted at polynomial cost. The procedure finds actual
square dependencies, including ones missed by searching only for
multiplicative relations equal to one.

The complete factoring exponent does not change from this alone.
The endpoint source has as many norm-one unit directions as its free
unit rank; the even-ideal sources have no proved useful square-dependency
rate. Small prime generators of a class group also do not acquire its
relation lattice or an expression of a target ideal. These are still
source questions after the supplied-element kernel has been computed.

## Formal scope and external theorem

The zero-free theorem is a published mathematical input. Its
[pinned Lean solution](https://github.com/AxiomMath/DedekindZetaZeroFree/blob/09afbb4ce6570c1615d58509dc197fc9f0956b7d/Solution/DedekindZetaSolution.lean)
states nonvanishing for every number field with no analytic premise.
Its continuation agrees with the usual Dedekind zeta series on
$`\Re s>1`$. The external project is checked separately with its
own pinned compiler and dependencies; it is not imported into this
repository. The [verification record](polynomial-kernel-formalization.md)
distinguishes source semantics from the fresh compiled theorem check.

The finite exhaustive-character argument is checked separately in
[ExhaustiveCharacterKernel](../formalization/Wimmelbilder/ExhaustiveCharacterKernel.lean).
[SmoothedZetaWeight](../formalization/Wimmelbilder/SmoothedZetaWeight.lean)
additionally proves the complex weight comparison, its finite sum,
and the explicit cutoff inequality;
the [verification scope](polynomial-kernel-formalization.md) records
the local and external checks. The explicit formula, discriminant bounds, prime supply,
arithmetic algorithms and bit complexity above are ordinary proofs;
they are not asserted to be Lean-checked here.
