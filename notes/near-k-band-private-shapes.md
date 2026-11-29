# Near-k band products and a smaller private-shape loss

The central-band construction can use $k+o(k)$ factors per
coordinate, while retaining its full range of band assignments.
This lowers the proved logarithmic shape loss to

$$
                         (2+o(1))k\log k.
$$

The [broader rational-parent pool](broad-band-top-parent-pool.md)
supplies the required good-prime populations for the same field
slots. The finite count below remains separate from the complete
recursive cost calculation. No integer products or hidden square
classes are enumerated by the program.

## 1. Integer choices and guards

Let $N\ge3$ be odd, $n=\mathrm{bitlength}(N)$,
$k=\kappa d$ as in the retained source, and

$$
 e=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,\qquad Y=2^e.
$$

Define the following integers:

$$
 \ell=\mathrm{bitlength}(k),\qquad
 s=\left\lceil\frac k\ell\right\rceil,\qquad
 m=2\left\lceil\frac{k+s}{2}\right\rceil,
$$

$$
 t=\left\lfloor\frac{k(e+1)}m\right\rfloor-1,\qquad
 H=\left\lfloor\frac{e-t-1}{2}\right\rfloor,\qquad
 Q=2H+1.
$$

Require the explicit integer guards

$$
 e\ge12,\quad m\le2k,\quad H\ge1,\quad
 t-H\ge\lceil e/4\rceil,\quad t+H\le e-1,
 \quad e_1<\lceil e/4\rceil.
$$

If a guard fails, the existing total backup is used. Every
comparison is performed before writing any large prime lists;
none of those lists will be constructed.

In the retained asymptotic regime $k=\kappa d$ with fixed
$\kappa$ and $d\asymp(n/\log n)^{1/3}$, all guards eventually
hold. In fact $k\to\infty$, $e/\ell\to\infty$, and

$$
 m=k\left(1+\frac1\ell\right)+O(1),\qquad
 e-t-1\sim e/\ell,\qquad Q/e\sim1/\ell.
$$

For the middle estimate, the exact rounding gives
$e-t-1=e-\lfloor k(e+1)/m\rfloor
=e(m-k)/m-k/m+O(1)$.
Thus $t=e-O(e/\ell)$ and $H\sim e/(2\ell)$.
The guard involving $e_1$ follows from the actual cutoff
ratio $\log Y_1/\log Y\to1/4097$.

## 2. The actual finite family

Fix the public pool before drawing the private unit.
For every integer $a\in[t-H,t+H]$, let $\mathcal G_a$
be its good unit primes in $(2^a,2^{a+1}]$. Suppose

$$
 |\mathcal G_a|\ge\delta\,2^a/e,\qquad
 \min_a|\mathcal G_a|\ge2h_Nm^2,\qquad
 h_N=2^{\omega(N)},\quad 0<\delta\le1.
$$

The pool theorem supplies a fixed choice $\delta=1/100$
eventually. A fixed-ratio prime-counting lower bound, followed
by its three-quarters coverage, suffices for that conservative
constant. The second condition follows from preprocessing:
$\omega(N)+\log m+\log e=o(\log Y)$, while every band begins
above $Y^{1/4}$. The algorithm computes neither the good sets
nor $h_N$.

Consider ordered $m$-tuples of band indices with total $mt$.
Since $m$ is even, reflection of half the tuple gives at least

$$
                            \frac{Q^m}{mH+1}
$$

such tuples. This is the actual central-word count, obtained
from finite Cauchy--Schwarz on the possible half-tuple sums.
The [checked reflection theorem](balanced-band-words-formalization.md)
applies with word length $m/2$ and width $2H$.

For each band tuple, choose one prime in each indicated band.
Discard repeated primes. As in the
[general finite count](broad-band-private-shapes.md), this
retains at least half the choices. Every resulting product
has exactly $m!$ ordered representations. Let $\mathcal S$
be the set of these squarefree integer products and write
$S=|\mathcal S|$. The population bound gives

$$
 S\ge\frac{Q^m}{2(mH+1)m!}
                     \left(\frac\delta e\right)^m2^{mt}.
$$

Their maximum height is

$$
                 \prod_i p_i\le2^{m(t+1)}
                          \le2^{k(e+1)}=(2Y)^k.
$$

Moreover integer division gives
$mt\ge k(e+1)-2m+1$, hence
$2^{mt}>(2Y)^k2^{-2m}$. Put

$$
                         \gamma=\frac{\delta Q}{4e}.
$$

Then

$$
                   S>
            \frac{(2Y)^k\gamma^m}{2(mH+1)m!}.
$$

No distribution of primes within a good band is assumed.
Permuting its primes preserves the defined family, so any
one of them divides at most the fraction $m/|\mathcal G_a|$
of its members. Consequently at most $S^2/(2h_N)$ ordered
pairs share a prime. At least $S^2/h_N$ pairs have the same
square class, leaving $S^2/(2h_N)$ coprime such pairs.

The height bound makes their modular quotients distinct and
their pairs unique shortest vectors up to sign. A uniform
private unit has $h_N$ preimages for every released square,
so its counted-shape probability exceeds $S^2/(2N)$.
The same argument covers every odd recursive operand, not
only semiprimes.

## 3. A rational probability bound that the program can use

The exact source floor inequality gives

$$
                       \frac{(2Y)^{2k}}N>
                                    \frac1{16\cdot4^k}.
$$

Thus the counted-shape probability is strictly greater than

$$
                    \frac{\gamma^{2m}}
                 {128\,4^k(mH+1)^2(m!)^2}.
$$

Use the conservative rational bound

$$
 p_{\rm broad}=
                    \frac{\gamma^{2m}}
                 {256\,4^k(mH+1)^2(m!)^2},
 \qquad \delta=\frac1{100}.
$$

This expression is computed with integers and rational arithmetic.
Its numerator and denominator have polynomial bit length in $n$.
Computing $m!$, the powers and any resulting attempt cap takes
polynomial bit work; there is no evaluation of an unknown
population, analytic saddle or success probability.

Since $m/k\to1$, $Q/e\sim1/\ell$ and
$\ell\asymp\log k$, the literal bound satisfies

$$
 \begin{aligned}
 \log p_{\rm broad}^{-1}
 &=2\log(m!)+2m\log(1/\gamma)
                  +k\log4+2\log(mH+1)+\log256\\
 &=2k\log k+O(k\log\log k+\log n)\\
 &=\left(\frac{2\kappa}{3}+o(1)\right)\Lambda_b.
 \end{aligned}
$$

The last equality uses the actual degree rule and
$\Lambda_b=(\log2)d\,\mathrm{bitlength}(n)$.
This improves the former coefficient $2\kappa$ in the
private-shape loss to $2\kappa/3$. It is a source-density
improvement, not yet a conclusion about the maximum of
all recursive cost terms.

## 4. Acceptance and private roots

Keep the uniform private-unit proposal and the same canonical
short-vector computation and two coordinate factorizations.
Accept squarefree absolute coordinates with at most $2k$
prime factors in the aligned range
$(2^{\lceil e/4\rceil},2Y]$. Every counted product above is
included. The program need not recognize its central-band
condition or know which primes belong to the good sets.

There are at most $4k$ top requests. The pool theorem gives
their good-parent property for the counted subset; the existing
search error pays their joint failure. All other attempts
and recursive calls remain charged. The public image and
acceptance depend on the private root only through its square.
Its complete conditional root fiber is therefore unchanged.

The good-pool event, the conditional shape probability and
the later search-success estimate are separate steps. The
ordinary proofs now supply the first two for the stated
source and preserve the existing bound for the third.
Converting the smaller attempt count into a complete expected
bound still requires repricing all direct and recursive terms.
