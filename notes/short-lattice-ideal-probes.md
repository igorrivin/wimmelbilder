# Low-degree lattice probes in a retained ideal

An ideal supplied by HNF admits a polynomial-time source of short
polynomials inside it. In the
[original-seed field](original-seed-square-anchor-source.md), this gives
the concrete transition

$$
\log_2\mathrm{Nm}I=n^{1/2+o(1)}
\quad\Longrightarrow\quad
\log_2|\mathrm{Nm}\beta|\le n^{3/4+o(1)}.
$$

The construction also accepts a product of the retained ideal and a
previously acquired ideal factor. This lets the factor output of one
probe impose divisibility on the next probe. The factorization call is
on an explicit residual integer after dividing out the known norms.

Unlike the [finite-quotient source](finite-quotient-ideal-probes.md),
this source does not require a factorization of the input ideal norm
to construct its elements. It supplies several linearly independent
field elements, with an exact public sampling law. It does not promise
first-layer generation, independent squareclasses, norm decrease, or
a useful-relation rate.

## 1. Acquire the coefficient lattice

Let $`f\in\mathbb Z[X]`$ be monic irreducible of degree $`D`$, let
$`K=\mathbb Q(\alpha)`$ with $`f(\alpha)=0`$, and use the written
order $`\mathcal O=\mathbb Z[\alpha]`$. Put
$`H_f=\max(2,\lVert f\rVert_1)`$. Supply a nonzero integral ideal
$`I`$ by HNF in the power basis and write $`S=[\mathcal O:I]`$.
Invertibility is needed only for the residual-ideal step below.

Choose an integer $`t\ge1`$ with $`r=2t\lt D`$. Define

$$
\Lambda_r=
\left\lbrace(c_0,\ldots,c_{r-1})\in\mathbb Z^r:
\sum_{j=0}^{r-1}c_j\alpha^j\in I\right\rbrace.
$$

This is the kernel of the map from $`\mathbb Z^r`$ to
$`\mathcal O/I`$. Consequently it has full rank and

$$
\Delta=[\mathbb Z^r:\Lambda_r]
=|\mathrm{im}(\mathbb Z^r\longrightarrow\mathcal O/I)|\le S.
$$

Indeed, $`S\mathbb Z^r\subseteq\Lambda_r`$. Let $`M`$ be the
inclusion of the first $`r`$ coordinates in $`\mathbb Z^D`$ and
$`A`$ the column HNF of $`I`$. Compute the integer kernel of
$`[M\mid-A]`$, project to the first $`r`$ coordinates, and put the
result in HNF. This acquires exactly $`\Lambda_r`$ by polynomial
integer-lattice operations. It uses neither a maximal order nor a
factorization of $`S`$ or the field discriminant.

The resulting HNF basis has entries bounded by $`\Delta\le S`$.
Its squared vector lengths are therefore at most $`rS^2`$.

## 2. An acquired short basis

Apply LLL with parameter $`3/4`$. The algorithm and its uniform bit
bound are [Lenstra--Lenstra--Lovasz, (1.4)--(1.5), algorithm (1.15)
and Proposition 1.26, pp. 516--524](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).
For squared input lengths at most $`B_0=\max(2,rS^2)`$, it uses
$`O(r^4\log B_0)`$ integer operations on
$`O(r\log B_0)`$-bit integers. Classical arithmetic gives
$`O(r^6(\log B_0)^3)`$ bit work. This is polynomial with a fixed
exponent as the dimension grows.

Let $`b_1,\ldots,b_r`$ be the acquired reduced basis, and let
$`\rho_i=\lVert b_i^*\rVert_2`$ be its Gram--Schmidt lengths.
The Gram determinant of any integer independent prefix is a positive
integer, so $`\prod_{i\lt k}\rho_i\ge1`$. The LLL inequalities give
$`\rho_{i+1}^2\ge\rho_i^2/2`$. Hence

$$
\Delta=\prod_i\rho_i
\ge2^{-(r-k)(r-k+1)/4}\rho_k^{r-k+1},
\qquad
\rho_k\le2^{(r-k)/4}S^{1/(r-k+1)}.
$$

Size reduction gives, for every $`k`$,

$$
\lVert b_k\rVert_2^2
\le\left(1+\frac14\sum_{j\lt k}2^{k-j}\right)\rho_k^2
=\left(2^{k-2}+\frac12\right)\rho_k^2
\le2^{k-1}\rho_k^2.
$$

Combining these inequalities with $`r=2t`$ yields

$$
\lVert b_i\rVert_2\le2^t S^{1/(t+1)}
\qquad(1\le i\le t).
$$

Thus the short elements are actually acquired by the cited algorithm;
no shortest-vector oracle or uncomputed lattice-existence bound is used.

## 3. Public sampling and the norm bound

Interpret the first $`t`$ vectors as polynomials $`h_i`$ of degree
below $`2t`$. For an integer $`B\ge1`$, draw uniformly from

$$
a\in\lbrace-B,\ldots,B\rbrace^t\setminus\lbrace0\rbrace,
\qquad h_a=\sum_i a_i h_i,\qquad\beta_a=h_a(\alpha).
$$

All $`(2B+1)^t-1`$ choices give distinct nonzero field elements:
the vectors are independent, and $`\deg h_a\lt D`$. Every element
lies in $`I`$, and

$$
\lVert h_a\rVert_1
\le\sqrt{2t}\cdot tB\cdot2^t S^{1/(t+1)}.
$$

For each root $`z`$ of $`f`$,
$`|h_a(z)|\le\lVert h_a\rVert_1\max(1,|z|)^{2t-1}`$.
The product of these maxima is the Mahler measure of $`f`$, at most
$`\lVert f\rVert_2\le H_f`$. Therefore, with $`L=\log_2 S`$,

$$
0\lt|\mathrm{Nm}\beta_a|,
\qquad
\log_2|\mathrm{Nm}\beta_a|
\le D\left(t+\frac{L}{t+1}+\log_2(tB)
+\frac12\log_2(2t)\right)+(2t-1)\log_2H_f.
$$

Uniform coordinate draws followed by rejection of the all-zero vector
give the stated law, with at most $`3/2`$ expected box draws. Exact
bounded-integer sampling from fair bits has constant expected overhead
per coordinate. Acquiring a sample has polynomial written cost;
enumerating the whole box costs its stated cardinality.

The HNF, basis and sampling coins are public. All rejected draws are
charged. A proper-factor exit preempts this reference experiment;
it is not used to assert an unchanged posterior after conditioning on
no factor. Linear independence of the $`h_i`$ does not imply
independence of their squareclasses or saved roots.

## 4. The recursive call and its retained certificate

Supply the order map $`\alpha\mapsto g\pmod N`$ and assume
$`\gcd(S,N)=1`$, checking this gcd first. Compute the actual nonzero
norm by a resultant. The smaller-input guard includes

$$
0\lt|\mathrm{Nm}\beta_a|\lt N.
$$

If $`\beta_a(g)=0\pmod N`$, the integral resultant identity would
give $`N\mid\mathrm{Nm}\beta_a`$, contradicting this guard.
Thus $`\gcd(\beta_a(g),N)`$ returns a proper factor or one. On the
unit branch, Euclid acquires the inverse. This argument works for
arbitrary positive $`N`$ and requires no squarefreeness.

If $`I`$ is invertible, acquire by HNF and colon arithmetic

$$
K_a=(\beta_a)I^{-1}\subseteq\mathcal O,
\qquad R_a=\mathrm{Nm}K_a=|\mathrm{Nm}\beta_a|/S.
$$

Integrality follows from $`\beta_a\in I`$; invertibility and the
norm identity follow from multiplicativity in the same order.
These ideal operations have polynomial written cost; see
[Buchmann--Lenstra, Proposition 5.8, pp. 245--246](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.113.pdf).
No assertion $`K_a+I=\mathcal O`$ is needed.

Test $`\gcd(R_a,N)`$. The norm guard excludes the value $`N`$;
a proper gcd terminates with a factor. If the factor list of $`S`$
is already known, strip every power of every known prime from $`R_a`$.
Call the **new-stage recursive factorer** only on the remaining
cofactor, if it exceeds one. Its literal bit length is at most the
displayed probe-norm bound. Charge every call, including calls made
on candidates subsequently rejected. Without a supplied factor list,
the probe construction is still polynomial; factor acquisition remains
a separately charged operation on the residual.

For the square-ideal state $`I^2=(\eta)`$ with a retained private
unit root $`h_\eta^2=\eta(g)`$, the exact transport is

$$
K_a^2=(\beta_a^2/\eta),
\qquad h_{\eta'}=\beta_a(g)/h_\eta.
$$

This map is bijective on the supplied root fiber conditional on the
public history. Store the generator as the existing exact straight-line
expression and its modular value. The next lattice probe uses only
the HNF of $`K_a`$; it does not require expanding that expression.

## 5. Let an acquired factor guide the next probe

Supply another integral invertible ideal $`A`$ with known HNF and
factored norm $`a_0`$. Apply Sections 1--3 to $`IA`$, whose norm
is exactly $`Sa_0`$. The only change in the norm bound is
$`L\mapsto\log_2S+\log_2a_0`$. Every output satisfies

$$
\beta\in IA,\qquad
T=(\beta)(IA)^{-1}\subseteq\mathcal O,
\qquad K=(\beta)I^{-1}=AT,
\qquad\mathrm{Nm}T=\frac{|\mathrm{Nm}\beta|}{Sa_0}.
$$

Divide out both known norms before the next recursive call and strip
any remaining powers of known primes. Overlap between the supports
of $`I`$ and $`A`$ causes no double counting: their product norm
is $`Sa_0`$, with multiplicities.
Apply the same norm and gcd gates with $`Sa_0`$ in place of $`S`$.

The retained certificate belongs to the full ideal $`K=AT`$.
If $`I^2=(\eta)`$, it is $`K^2=(\beta^2/\eta)`$; the residual
$`T`$ alone does not inherit this tag. This forces a chosen ideal
factor of the next state but does not force its exact valuation or
any norm decrease. Both ideals must remain in the same written order.

## 6. Operand sizes in the original-seed field

Write $`h=\log_2H_f`$ and $`C=D+2h`$. For $`L\ge1`$, choose

$$
t=\left\lceil\sqrt{DL/C}\right\rceil,
\qquad 2t\lt D.
$$

Select this integer without numerical logarithms: it is the smallest
positive $`t`$ satisfying $`2^{Dt^2}H_f^{2t^2}\ge S^D`$.
The tested integers have polynomial bit length under $`2t\lt D`$.

The displayed norm bound then implies

$$
\log_2|\mathrm{Nm}\beta|
\le2\sqrt{DCL}+C+
D\left(\log_2B+\frac32\log_2D\right).
$$

The source has $`D\asymp\sqrt n`$ and
$`D+h=n^{1/2+o(1)}`$. With polynomial $`B`$ and
$`L=n^{\sigma+o(1)}`$, fixed $`0\lt\sigma\lt1`$, the choice
satisfies the degree guard eventually and yields

$$
\log_2|\mathrm{Nm}\beta|\le n^{(1+\sigma)/2+o(1)}.
$$

In particular a retained ideal of $`n^{1/2+o(1)}`$ norm bits,
even after multiplication by a chosen factor of the same bit size,
admits probes and residual calls of at most $`n^{3/4+o(1)}`$ bits.
For polylogarithmic $`L`$, the bound is $`n^{1/2+o(1)}`$.
All finite instances retain the literal degree and computed norm guards.

These probes can enter the
[certified block reduction](certified-block-ideal-reduction.md): its
requirements are invertible residual ideals, factored norms, and their
exact retained cochains. It does not need first-layer generation.
The new bound extends the available probe source to larger retained
states. It does not establish a complete factoring recurrence: the
cost and frequency of useful recombinations still have to be proved.

## Proof scope

This is an ordinary proof with the explicit primary LLL input above.
It adds no Lean claim. The finite-quotient module proves two different
finite algebra steps and is not presented as a formalization of this
lattice algorithm, its bit complexity, or its norm bound.
