# An acquired Eisenstein field with normalized seed and helper units

A fixed constant two and a repeated linear reference factor give an
actual irreducible field, integral seed units, and integral helper
units in polynomial expected work. Every original independently sampled square
image is retained. The unit inverses are explicit polynomial
identities; no ideal factorization, maximal-order computation, or
localization convention is needed.

This changes the preceding constant-one interpolation interface.
It does not assert a useful relation rank or an improved factoring
bound. The relevant output is an acquired field and a supplied unit
list on which the exact relation algorithm can be run.

The subsequent [complete rank proof](normalized-seed-relation-rank.md)
shows that this original list has $g=s+h$ and zero seed-relation
rank for every canonical seed vector. The field and unit compiler
remain valid. The [complete quadratic catalogue](complete-normalized-quadratic-atoms.md)
acquires possible additional atoms in this same field; their useful
rank is a separate question.

The [completion-ratio extension](completion-ratio-rank.md) also proves
independence after adjoining $G(\alpha)/L_0(\alpha)$ when $t\ne N$.
At $t=N$ that ratio is the literal unit one with zero helper incidence.

## 1. A literal shared-factor unit compiler

Let $L_0,L_1,A,D\in\mathbb Z[Y]$ and let $c$ be a nonzero integer.
Assume

$$
 L_1-L_0=cD,\qquad F=c+L_0L_1A.
$$

Define the actual polynomials

$$
 U=1-DL_1A,\qquad V=1+DL_0A.
$$

Direct multiplication gives

$$
 UV=1-D^2AF,\qquad
 UL_0=L_1-DF,\qquad
 VL_1=L_0+DF.
$$

Consequently, at every algebraic root $\alpha$ of $F$,
$U(\alpha)V(\alpha)=1$. Both elements belong to $\mathbb Z[\alpha]$,
so $U(\alpha)$ is an actual order unit with its displayed inverse.
Also $L_0(\alpha)\ne0$, since otherwise $F(\alpha)=c\ne0$, and

$$
                         U(\alpha)=\frac{L_1(\alpha)}{L_0(\alpha)}.
$$

These are identities in the supplied polynomial data. The ratio is
not declared to be a unit merely because its rational norm is one.
The same identities work in each irreducible component if $F$ is
reducible.

The [finite companion](normalized-ratio-units-formalization.md)
checks the literal compiler, its evaluated inverse and its modular
specialization. The field construction, irreducibility, source law,
rank and costs below are ordinary mathematics.

## 2. Public construction retaining every seed image

Let $N=pq$ for distinct odd primes, and let $n$ be its bit length.
Supply numerical integers $s\ge1$ and $h\ge0$. If $N\le4h$,
trial division through $\lfloor\sqrt N\rfloor$ returns a proper
factor in polynomial work in the explicit helper count. Otherwise
retain the guard $N>4h$. For $h=0$ this guard is automatic.
Acquire independent
uniform unit seeds $x_1,\ldots,x_s$ by the existing finite-bit
sampling and gcd procedure, exposing only

$$
                              R_i=x_i^2\pmod N.
$$

A proper gcd is an immediate factor exit. Conditional on continuing,
and on all exposed squares, the saved roots are independent uniform
members of their four-element fibers.

Choose the unique even representative $c_i$ in $[0,2N)$ of $R_i$
modulo $N$, and put

$$
 C_i=c_i+2N(i-1),\qquad
 k_i(Y)=Y^2+C_iY-1,\qquad H=\prod_{i=1}^s k_i.
$$

Each $C_i$ is positive and even, the $C_i$ are distinct, and
$C_i<2Ns$. Their residues remain the original $R_i$.

Choose the odd helper centers

$$
 a_0=N,\qquad a_j=N(2j+1)\quad(1\le j\le h),
 \qquad L_j(Y)=Y+a_j,\qquad J=\prod_{j=1}^h L_j.
$$

The empty product $J=1$ is allowed. Acquire the odd representative
$t$ in $[0,2N)$ satisfying

$$
                t\equiv-1-2H(1)^{-1}\pmod N.
$$

The inverse exists because $H(1)=\prod_i C_i$ is a unit modulo $N$.
Set

$$
          G(Y)=Y+t,\qquad
          F(Y)=2+L_0(Y)^2J(Y)H(Y)G(Y).
$$

Its degree is

$$
                              d=2s+h+3.
$$

It is monic. Since every $L_j(1)\equiv1\pmod N$,

$$
                       F(1)\equiv2+H(1)(1+t)\equiv0\pmod N.
$$

All choices so far are public functions of the exposed squares.

There is no irreducibility admission test. Under $Y=X-a_0$,
all $L_j$ and $G$ reduce to $X$ modulo two, and each $k_i$ reduces
to $X^2$: the $C_i$ are even and $a_0$ is odd. Therefore

$$
                         F(X-a_0)\equiv X^d\pmod2.
$$

Its constant coefficient is exactly $F(-a_0)=2$, because the
reference factor occurs squared. Thus $F(X-a_0)$ is Eisenstein
at two. It follows that $F$ is irreducible over $\mathbb Q$.

Let $K=\mathbb Q(\alpha)$ with $F(\alpha)=0$. The map
$\alpha\mapsto1$ gives an actual unital ring homomorphism

$$
                         \mathbb Z[\alpha]\longrightarrow\mathbb Z/N\mathbb Z.
$$

No discriminant inversion is required.

## 3. Explicit seed and helper units in the integral order

For a seed index $i$, the coefficientwise quotient

$$
 D_i(Y)=\frac{k_i(Y)-L_0(Y)^2}{2}
       =\frac{C_i-2a_0}{2}Y-\frac{a_0^2+1}{2}
$$

is integral. Apply Section 1 with reference factor $L_0^2$,
other factor $k_i$, and

$$
                           A_i=J(H/k_i)G.
$$

This acquires the two integral polynomials

$$
 U_i=1-D_i k_iA_i,\qquad
 V_i=1+D_i L_0^2A_i,
$$

whose evaluated values are mutual inverses. In particular

$$
              U_i(\alpha)=\frac{k_i(\alpha)}{L_0(\alpha)^2},
              \qquad U_i(\alpha)\longmapsto C_i\equiv R_i\pmod N.
$$

Thus the saved root for this seed unit is the original $x_i$.
No reference seed is removed, no product root is manufactured, and
no hidden square-root direction is used by the construction.

For each $1\le j\le h$, put

$$
 d_j=\frac{a_j-a_0}{2}=Nj,\qquad
 A_j^{\rm lin}=L_0(J/L_j)HG.
$$

The compiler with factors $L_0,L_j$ gives integral mutually inverse
polynomial values representing

$$
                     W_j=\frac{L_j(\alpha)}{L_0(\alpha)},
                     \qquad W_j\longmapsto1\pmod N.
$$

These are supplied kernel helpers. Their independence is not
assumed.

For comparison, the raw norms are also exactly prescribed:

$$
 |\mathrm N_{K/\mathbb Q}(L_j(\alpha))|=2,\qquad
 \mathrm N_{K/\mathbb Q}(k_i(\alpha))=4.
$$

Indeed $F(-a_j)=2$ and $F\bmod k_i=2$. All the normalized
seed and helper units above have norm one. Their unit property,
however, already follows from the literal polynomial inverse
identities and does not depend on a norm-only inference.

The extra factor $G$ can also be divided by $L_0$ using the same
compiler, because $t-a_0$ is even. Its modular image is
$1+t\equiv-2H(1)^{-1}$, not generally one. It is not counted as
an additional kernel helper or as an independent private seed.

## 4. Full source law and charged costs

Conditional on the public vector $(R_1,\ldots,R_s)$, the operations
in Sections 2--3 never examine the saved $x_i$. All resulting
coefficients, field data, unit polynomials, modular images and
choices are public functions of that vector. The original product
of four-element root fibers is therefore unchanged, conditional
on the complete output and every preceding public history.

Every required polynomial quotient above is an explicit product
with one named factor omitted; no rational polynomial CRT or
unpaid integrality test occurs. The linear factors have
$O(n+\log(h+1))$-bit coefficients, the quadratic factors have
$O(n+\log(s+1))$-bit coefficients, and $t<2N$. Product bounds give
coefficient bit lengths

$$
                           O\bigl(d(n+\log(d+1))\bigr)
$$

for $F$, its shifted polynomial, and all displayed unit and inverse
polynomials. The latter have degree at most $d-1$. The complete
construction uses polynomial expected bit work in $n,s,h$, including
all intermediate expansions, the CRT parity choices, gcds,
inverses and seed sampling. Numerical $N$ is not enumerated.

The field, units and inverses are thus actual expanded inputs
for the existing exact relation algorithm. No maximal-order
basis, prime ideal factorization or unknown finite-group order
has been supplied implicitly.

## 5. The actual next rank question

Let $h_0$ be the free rank generated by the supplied helpers
$W_j$, and let $g$ be the free rank of the group generated by
all $s$ seed units and these helpers. The rational rank of the
exact relation lattice after projection to the seed coordinates is

$$
                                r=s+h_0-g.
$$

This is an equality for the actual supplied lists, including
dependencies and torsion. Both the exact relation lattice and its
seed projection are acquired in polynomial work in the expanded
input. Saturating that projection preserves witnesses and gives
the [shared-batch readout](saturated-seed-relation-basis.md).

The construction does not prove $r>0$. If the field has $r_{\mathbb R}$
real embeddings, its unit rank is

$$
                  \frac{d+r_{\mathbb R}}2-1
                    =s+\frac{h+1+r_{\mathbb R}}2.
$$

For example, sufficient conditions from this ambient bound alone
are

$$
 \begin{aligned}
 r_{\mathbb R}&\le2h_0-h-3 &&\text{for }r\ge1,\\
 r_{\mathbb R}&\le2h_0-h-5 &&\text{for }r\ge2.
 \end{aligned}
$$

For this actual construction, the ambient-signature conditions
cannot hold. At the interval
$[-a_j-1/2,-a_j+1/2]$ for $1\le j\le h$, every even integer
$C_i$ differs from the odd center $a_j$ by at least one. Hence
throughout the interval

$$
 |k_i(x)|\ge |x|\,|x+C_i|-1
       \ge\frac{3N-1/2}{2}-1>1.
$$

The reference factor has magnitude at least $2N-1/2$, as do
the other helper factors. Since the canonical odd $t<2N$
differs from every $a_j\ge3N$, the factor $G$ is nonzero on
each interval and has magnitude at least $3/2$. At the endpoints,
the magnitude of $L_0^2JHG$ is therefore at least

$$
 \frac34(2N-1/2)^{h+1}
       \left(\frac{3N-1/2}{2}-1\right)^s>2.
$$

Only $L_j$ changes sign on the interval. Adding two preserves
the opposite endpoint signs, so each interval contains a real
root of $F$. The intervals are disjoint. Thus
$r_{\mathbb R}\ge h$; the degree parity $d\equiv h+1\pmod2$
improves this to

$$
                         r_{\mathbb R}\ge h+1.
$$

For $h=0$, the same conclusion follows from odd degree.
Consequently the full field unit rank is at least $s+h+1$,
whereas only $s+h$ seed and helper units have been supplied.
Even changing $t$ to an arbitrary odd lift cannot obtain an
ambient surplus by this method: at most one helper interval
is lost, giving $r_{\mathbb R}\ge h-1$ and field unit rank at
least $s+h$.

The same real embeddings do prove that the $h$ supplied helpers
are independent. For $h\ge1$, use one root $\alpha_j$ in each
helper interval as a row of the real logarithm matrix

$$
                    M_{jl}=\log|W_l(\alpha_j)|
                    \qquad(1\le j,l\le h).
$$

For $l\ne j$, the literal distances to the centers give

$$
 \frac1{2h}\le
       \left|\frac{\alpha_j+a_l}{\alpha_j+a_0}\right|
       \le2h,\qquad |M_{jl}|\le\log(2h).
$$

At this root $|L_0^2JHG|=2$. Dividing the resulting expression
for $|L_j|$ by $|L_0|$ gives

$$
 |W_j(\alpha_j)|
   =\frac{2}
      {|L_0(\alpha_j)|^3
       \prod_{l\ne j}|L_l(\alpha_j)|
       |H(\alpha_j)|\,|G(\alpha_j)|}
   <\frac{2}{(N-1/2)^{h+2}}.
$$

Thus the diagonal entry is negative and

$$
 |M_{jj}|>(h+2)\log(N-1/2)-\log2
                 >(h-1)\log(2h)
                 \ge\sum_{l\ne j}|M_{jl}|,
$$

using the paid guard $N>4h$. Strict diagonal dominance makes
the matrix nonsingular: in any putative nonzero kernel vector,
choose a coordinate of largest absolute value and use that row
to contradict the strict inequality.

Any product of the helpers that is torsion has absolute value
one at every real embedding. Its exponent vector is therefore
in this matrix kernel and must vanish. The helpers have exact
free rank $h_0=h$, including the empty-list case $h=0$.
This is a proof by actual embeddings, not an algorithm that
approximates their logarithms.

The acquired projected relation rank consequently simplifies to
$r=s+h-g$. The full supplied group can still have rank $s+h$;
helper independence does not establish a seed relation.
The later independence theorem proves $g=s+h$ for this original
list, strictly below the available full field unit rank but with
no surplus among the supplied units themselves.

This construction supplies an actual irreducible field and integral
normalized units with the original seed fibers. The later weighted
extremum argument proves that all the original seed and helper units
are independent, so their projected relation rank is zero pointwise.
No positive mean is sought for this original list. Additional atoms
or genuinely new representations require their own relation analysis.

## 6. Relation to earlier equal-norm constructions

The [earlier prescribed-norm linear family](prescribed-norm-seed-family.md)
already acquires common-ideal atom ratios. Its signature theorem
also rules out a growing-degree complex-pair gain for distinct
integer-linear atoms with one common fractional ideal. It is not
a new source merely to replace all quadratic factors here by
distinct same-parity linear factors.

The present specialization instead gives literal polynomial
inverses in the integral power order, keeps every original seed
image through the repeated reference factor, and acquires
irreducibility by an explicit elementary Eisenstein condition.
These are the acquired operations claimed here.

The initially tempting family $2+Y\prod_j(Y+2Nj)H(Y)(Y+t)$ also
admits explicit helper and seed ratios, but its quadratic ratios
discard a reference seed direction. More seriously, increasing
the helper count does not justify a reducible-model admission
claim. The [component target-count argument](component-unit-seed-count.md)
extends to its factor norms of absolute value at most four:
helper spacing at least $30$ gives good transformed roots within
$1/4$ of the centers; all but at most one of their distances
from an allowed integer target exceed $12$. Under $h\ge2u+2$,
the lower bound is

$$
                  \frac34\,12^{h-u-1}2^{-(2u+1)}
                        \ge\frac92\,3^u>4.
$$

As before, at most $2u+1$ integer seed targets can be supported.
Choosing the smaller component rules out that family's reducible
event for even $s$ and $h\ge s+1$. The anchored construction in
Sections 2--5 is an acquired irreducible-field source. Its original
projected rank is now settled by the independence theorem; the
complete quadratic catalogue tests a larger list in that field.
Neither construction establishes a complete factoring-time improvement.
