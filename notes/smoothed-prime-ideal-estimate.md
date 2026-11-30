# An explicit smoothed prime-ideal estimate

Let $`F`$ be a number field of degree $`r\ge1`$, absolute discriminant
$`\Delta\ge1`$, and signature $`(r_1,r_2)`$. Assume explicitly that
every nontrivial zero $`\rho`$ of $`\zeta_F`$ satisfies
$`\Re\rho\le31/32`$. Under this hypothesis, the weighted prime-ideal
sum below satisfies

$$
\left|W_F(x)-\frac{x}{6}\right|
\le20x^{31/32}(\log\Delta+r),\qquad x\ge2.
$$

The constant is absolute and effective, including when $`F=\mathbb Q`$
and $`\Delta=1`$. This appendix proves the analytic implication from
the stated zero-free hypothesis. It does not prove that hypothesis.
All logarithms are natural unless a base is displayed.

Define

$$
W_F(x)=\sum_{\mathfrak p}\sum_{j\ge1}
 \log N\mathfrak p w(N\mathfrak p^j/x),
\qquad
w(u)=
\begin{cases}
u(1-u),&0\le u\le1,\\
0,&u\gt 1.
\end{cases}
$$

## 1. Completed zeta function and the zero sum

Put

$$
G(s)=\Gamma_{\mathbb R}(s)^{r_1}
      \Gamma_{\mathbb C}(s)^{r_2},
\qquad
\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2),
\qquad
\Gamma_{\mathbb C}(s)=2(2\pi)^{-s}\Gamma(s).
$$

The completed function

$$
\xi_F(s)=s(s-1)\Delta^{s/2}G(s)\zeta_F(s)
$$

is entire of order one, is nonzero at zero and one, and satisfies
$`\xi_F(s)=\xi_F(1-s)`$. Its zeros, counted with multiplicity, are
precisely the nontrivial zeros $`0\lt \Re\rho\lt 1`$.
The real Hadamard identity at two gives

$$
\sum_\rho\Re\frac1{2-\rho}
=\frac12\log\Delta+\frac32
 +\frac{G'}G(2)+\frac{\zeta_F'}{\zeta_F}(2).
$$

The required identity eliminating the real part of the Hadamard-product
constant is [Lagarias–Odlyzko, Lemma 5.1, equations (5.9)–(5.11)](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf).
Their completion agrees with the one above up to a constant, which
does not change its logarithmic derivative.

Both final terms are negative. The Euler product gives
$`\zeta_F'(2)/\zeta_F(2)\lt 0`$, while

$$
\frac{G'}G(2)
=\frac{r_1}{2}(-\gamma_E-\log\pi)
 +r_2(1-\gamma_E-\log(2\pi))\lt 0,
$$

where $`\gamma_E`$ is Euler's constant. Consequently

$$
\sum_\rho\Re\frac1{2-\rho}
\le\frac12\log\Delta+\frac32.
$$

This is an absolutely convergent nonnegative sum. For
$`\rho=\beta+i\gamma`$, put $`a=2-\beta\in(1,2)`$. Then

$$
|\rho+2|\ge|2-\rho|,
\qquad
|\rho+1|^2=(1+\beta)^2+\gamma^2
\ge1+\gamma^2/a^2=|2-\rho|^2/a^2.
$$

Multiplying the inequalities proves the useful factor-one comparison

$$
\frac1{|(\rho+1)(\rho+2)|}
\le\frac{a}{|2-\rho|^2}
=\Re\frac1{2-\rho}.
$$

It follows that

$$
\sum_\rho\frac1{|(\rho+1)(\rho+2)|}
\le\frac12\log\Delta+\frac32,
$$

and the assumed zero-free half-plane gives

$$
\left|\sum_\rho\frac{x^\rho}{(\rho+1)(\rho+2)}\right|
\le x^{31/32}\left(\frac12\log\Delta+\frac32\right).
$$

Thus no degree-dependent zero-density constant enters the final bound.

## 2. Mellin inversion and the contour shift

The Mellin transform of $`w`$ is

$$
\int_0^1u(1-u)u^{s-1} du
=\frac1{(s+1)(s+2)},\qquad \Re s\gt -1.
$$

Mellin inversion on $`\Re s=2`$ and absolute convergence of the
Euler logarithmic derivative give

$$
W_F(x)=\frac1{2\pi i}\int_{(2)}
 -\frac{\zeta_F'}{\zeta_F}(s)
 \frac{x^s}{(s+1)(s+2)} ds.
$$

There is no endpoint ambiguity when a prime power equals $`x`$,
because $`w(1)=0`$. Shift the contour to $`\Re s=-1/2`$.
The crossed residues are exactly:

- $`x/6`$ at one, from the simple pole of $`\zeta_F`$;
- $`-x^\rho/((\rho+1)(\rho+2))`$ for each nontrivial zero,
  counted with its multiplicity;
- $`-(r_1+r_2-1)/2`$ at zero.

For the last claim, the functional equation gives the exact zero
order $`r_1+r_2-1`$ of $`\zeta_F`$ at zero. The smoothing
denominator is regular there and has value $`1/2`$. No
Euler–Kronecker constant enters. For $`F=\mathbb Q`$ this zero
order is zero, so the residue vanishes. No other trivial zero is
crossed: the next possible one is at $`-1`$, and the kernel poles
at $`-1,-2`$ also lie to the left of the new line.

Here is a precise limiting argument for the horizontal edges.
For fixed $`F`$, set

$$
L_T=1+\log\Delta+r\log(T+3).
$$

[Lagarias–Odlyzko, Lemmas 5.4 and 5.6](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf)
bound the number of zero ordinates in each unit interval by
$`O(L_T)`$ and express the logarithmic derivative as the sum over
nearby zeros with an $`O(L_T)`$ remainder. Their constants are
absolute. For each sufficiently large integer $`j`$, choose
$`T_j\in[j,j+1]`$ at distance at least $`c/L_j`$ from all
zero ordinates in $`[j-1,j+2]`$, with a sufficiently small
absolute $`c\gt 0`$. This is possible by excluding intervals
whose total length is less than one. Conjugation gives the same
separation at $`-T_j`$.

The logarithmic derivative on each horizontal segment
$`-1/2\le\Re s\le2`$ is then $`O(L_j^2)`$. The smoothing
kernel is $`O(T_j^{-2})`$, and $`x`$ is fixed in this limiting
argument. Both horizontal integrals tend to zero. The original
vertical integral converges absolutely; the new one does so by
the estimate in the next section. The zero sum converges
absolutely by Section 1. Hence the exact identity is

$$
W_F(x)=\frac{x}{6}
 -\sum_\rho\frac{x^\rho}{(\rho+1)(\rho+2)}
 -\frac{r_1+r_2-1}{2}+I_F(x),
$$

where $`I_F(x)`$ is the logarithmic-derivative integral on
$`\Re s=-1/2`$. The constants used only to justify this identity
do not enter the explicit numerical estimate.

## 3. The left-line integral and the constant 20

For $`\Re z\gt 0`$, [DLMF 5.9.13](https://dlmf.nist.gov/5.9.E13)
states

$$
\psi(z)=\log z-\int_0^\infty
 \left(\frac1{1-e^{-u}}-\frac1u\right)e^{-zu} du.
$$

The bracket lies between zero and one: use
$`1-e^{-u}\lt u`$ and $`e^u-1\gt u`$. Therefore

$$
|\psi(z)-\log z|\le\frac1{\Re z}.
$$

At $`s=-1/2+it`$, logarithmically differentiating the functional
equation gives

$$
\frac{\zeta_F'}{\zeta_F}(s)
=-\log\Delta-\frac{G'}G(s)-\frac{G'}G(1-s)
 -\frac{\zeta_F'}{\zeta_F}(1-s).
$$

This is also [Lagarias–Odlyzko, equation (6.7)](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf).
The Euler coefficients satisfy $`\Lambda_F(m)\le r\Lambda(m)`$,
so

$$
\left|\frac{\zeta_F'}{\zeta_F}(3/2-it)\right|
\le r\sum_{m\ge2}\frac{\log m}{m^{3/2}}\lt 5r.
$$

Indeed the sum is bounded above by

$$
\frac{\log2}{2\sqrt2}+
 \int_2^\infty\frac{\log u}{u^{3/2}} du
=\frac{\log2}{2\sqrt2}+\frac{2\log2+4}{\sqrt2}\lt 5.
$$

Put $`L(t)=\log(|t|+2)`$. The digamma integral, the principal
logarithm, and $`\psi(z+1)=\psi(z)+1/z`$ give

$$
|\psi(3/4+it/2)|\le L(t)+3,
\qquad
|\psi(1/2+it)|\le L(t)+4.
$$

A real place contributes

$$
-\log\pi+\frac12
 \bigl(\psi(-1/4+it/2)+\psi(3/4-it/2)\bigr)
$$

to $`G'(s)/G(s)+G'(1-s)/G(1-s)`$. Its modulus is at most
$`L(t)+7`$: moving the first digamma argument up by one costs
at most two after its factor $`1/2`$. A complex place contributes

$$
-2\log(2\pi)+\psi(-1/2+it)+\psi(3/2-it),
$$

whose modulus is at most $`2L(t)+16`$. The two recurrences
give $`2\Re\psi(1/2+it)+2/(1/2-it)`$ for the digamma sum.
Since $`r=r_1+2r_2`$, these estimates imply

$$
\left|\frac{G'}G(s)+\frac{G'}G(1-s)\right|
\le r(L(t)+8),
$$

and therefore

$$
\left|\frac{\zeta_F'}{\zeta_F}(-1/2+it)\right|
\le\log\Delta+r(L(t)+13).
$$

On this line the kernel denominator has modulus at least
$`t^2+1/4`$. The needed integrals satisfy

$$
\frac1{2\pi}\int_{\mathbb R}\frac{dt}{t^2+1/4}=1,
\qquad
\frac1{2\pi}\int_{\mathbb R}
 \frac{\log(|t|+2)}{t^2+1/4} dt\lt 2.
$$

For the second inequality, split the positive half at one.
After normalization, the pieces are at most $`\log3`$ and
$`(\log3+1)/\pi`$; for the tail use
$`\log(t+2)\le\log3+\log t`$ and
$`t^2+1/4\ge t^2`$. Thus

$$
|I_F(x)|\le x^{-1/2}(\log\Delta+15r).
$$

The preceding exact identity now gives

$$
\begin{aligned}
\left|W_F(x)-\frac{x}{6}\right|
&\le x^{31/32}\left(\frac12\log\Delta+\frac32\right)
     +\frac r2+x^{-1/2}(\log\Delta+15r)\\
&\le20x^{31/32}(\log\Delta+r),\qquad x\ge2.
\end{aligned}
$$

This is the promised effective estimate. It does not contain an
uncomputed constant or an exceptional-zero term.

## 4. An explicit degree-one inert-prime cutoff

Let $`E/K`$ be a quadratic extension, with $`[K:\mathbb Q]=d`$.
Assume the same zero-free hypothesis for both fields. Supply integers
$`M\ge1`$ and $`Q\ge2`$ such that
$`|\Delta_K|,|\Delta_E|\le M`$, $`2\mid Q`$, and every
rational prime below a prime ramified in $`E/K`$ divides $`Q`$.
Additional primes may divide $`Q`$. Put

$$
\Lambda=2d+\lceil\log_2M\rceil+\lceil\log_2Q\rceil+2,
\qquad B=64\Lambda,
\qquad x=B^{64}.
$$

Then there is a degree-one prime ideal of $`K`$, inert in $`E/K`$,
above an odd rational prime $`p\le x`$ with $`p\nmid Q`$.
Here the bound concerns the numerical value of $`p`$, not just
its bit length.

To prove it, consider $`W_K(x)-W_E(x)/2`$. A split prime ideal
contributes zero. An unramified inert prime ideal contributes exactly
its odd powers. A ramified prime ideal contributes half its
$`W_K`$ terms. These identities follow by using the relative
residue degrees one, two, and one, respectively, in the two sums.
In particular, all remaining local terms are nonnegative and
bounded by the corresponding terms of $`W_K`$.

The main term is $`x/12`$. The error from Section 3 is at most

$$
20x^{31/32}\left(\frac32\log M+2d\right)
\le40\Lambda x^{31/32}.
$$

Delete all terms above rational primes dividing $`Q`$, and all
terms above rational primes $`p\le\sqrt x`$. For one prime
ideal $`\mathfrak p`$, its entire weighted contribution is at most

$$
\frac14\log N\mathfrak p
 \left\lfloor\frac{\log x}{\log N\mathfrak p}\right\rfloor
\le\frac14\log x.
$$

There are at most $`d`$ prime ideals over any rational prime,
at most $`\log_2Q`$ distinct rational prime divisors of $`Q`$,
and at most $`\sqrt x`$ rational primes below $`\sqrt x`$.
Consequently the total deleted weight is at most

$$
\frac d4\log_2Q\log x+\frac d4\sqrt x\log x
\le\Lambda^2\log x+\Lambda\sqrt x\log x.
$$

This overcounts any overlap, harmlessly. A surviving term has
$`p\gt\sqrt x`$, so both its rational residue degree and its
prime-power exponent must be one. It also lies above a prime
not dividing $`Q`$, so it cannot be ramified.

It remains to show that the surviving weight is positive.
Since $`x=B^{64}`$ and $`\log x=64\log B\le64B`$, the
total error and deleted weight are bounded by

$$
40\Lambda B^{62}+64\Lambda^2B+64\Lambda B^{33}.
$$

Each term is at most $`B^{64}/64`$. Indeed, using
$`\Lambda=B/64`$ and $`B\ge64`$, the three terms are

$$
\frac58B^{63},\qquad \frac1{64}B^3,\qquad B^{34}.
$$

The first bound uses $`B\ge40`$, the second uses
$`B^3\le B^{64}`$, and the third uses $`B^{30}\ge64`$.
Therefore their sum is at most

$$
\frac3{64}B^{64}\lt\frac1{12}B^{64}=\frac{x}{12}.
$$

A surviving degree-one inert prime exists. Neither factoring $`Q`$
nor constructing an extension is part of this numerical cutoff
calculation once the stated common bounds are proved. The
[supplied-field kernel algorithm](polynomial-number-field-square-kernel.md)
constructs such common bounds for all its binary products.

## 5. Finite formal scope

The companion [SmoothedZetaWeight.lean](../formalization/Wimmelbilder/SmoothedZetaWeight.lean)
contains three finite claims: the actual complex weight comparison
on the closed critical strip, its finite indexed-sum version, and
the explicit polynomial inequality for $`B=64\Lambda`$.
Their names are
$`\mathrm{smoothed\_zeta\_weight\_le\_resolvent}`$,
$`\mathrm{smoothed\_zeta\_finite\_weight\_sum}`$, and
$`\mathrm{smoothed\_zeta\_explicit\_cutoff}`$.

The zero-free hypothesis, analytic continuation, Hadamard identity,
infinite zero sums, contour shift, gamma estimates, prime-ideal
splitting identities, deletion bound, and resulting prime supply
are ordinary mathematics proved or explicitly cited above. They
are not asserted as Lean theorems by that finite companion.
