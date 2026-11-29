# Global square tests with an acquired modular readout

The [two-reference extension](reference-power-gate.md) now removes
derivative rejection for the controlled odd-seed source: it chooses
reference power two or four and produces a proper factor or a field
with unit public derivative. The reader and original fixed-power
analysis below supply its square test and specialization theorem.

The subsequent [local-character filter](local-square-character-filter.md)
acquires linear equations preserving the whole global-square kernel.
Its exact sampled success law depends on residual rank after those
rows, with all prime and matrix work charged.

The normalized field permits a complete global-square test for every
supplied polynomial-size menu of seed and helper parity products.
An actual derivative gate makes any returned square root safe to
specialize modulo the input. For the fresh independent-square source,
this gate has a proved constant factor-or-continuation probability.

The number-field factorization and integral derivative multiplier
are already proved in
[the mixed-unit square reader](mixed-unit-square-readout.md).
This note applies those operations in growing degree, derives the
actual gate law for the normalized source, and gives a changed lift
rule with a linear-size menu satisfying the real and dyadic necessary
conditions. It does not prove that any menu entry is a global square.

## 1. Source and finite square queries

Let $N=pq$ for distinct odd primes. Trial division by three is a
separate factor exit; hence assume $p,q\ge5$. Acquire independent
uniform unit seeds $x_i$ and expose only $R_i=x_i^2\pmod N$.
Their full conditional private-root fibers are retained.
Take $s\ge1$ and $h\ge0$.

The [normalized source](normalized-helper-ratio-source.md) has

$$
 \begin{gathered}
 L_0=Y+N,\qquad J=\prod_{j=1}^h(Y+N(2j+1)),\\
 H=\prod_{i=1}^s(Y^2+C_iY-1),\qquad G=Y+t,\\
 F=2+L_0^2JHG,\qquad d=2s+h+3.
 \end{gathered}
$$

Each $C_i$ is a positive even lift of $R_i$, and $t$ is the
odd representative in $(0,2N)$ of
$-1-2(\prod_iR_i)^{-1}$. Both the original canonical lifts and
the alternative in Section 4 satisfy these conditions.
Translation by $-N$ makes $F$ Eisenstein at two, so
$K=\mathbb Q(\alpha)$, $F(\alpha)=0$, is an acquired field.
The power order has the actual specialization $\alpha\mapsto1$.
The original source's unit compiler gives integral units and inverses

$$
 U_i=\frac{\alpha^2+C_i\alpha-1}{(\alpha+N)^2}
       \longmapsto R_i,\qquad
 W_j=\frac{\alpha+N(2j+1)}{\alpha+N}\longmapsto1.
$$

Supply a polynomial-size menu of pairs

$$
       (e,w)\in\{0,1\}^s\times\{0,1\}^h,\qquad e\ne0.
$$

The menu may be selected from the public data. Its size and
construction work must be charged. Form the actual power-order unit
$V_{e,w}=U^eW^w$ by multiplication and monic reduction.
Factor

$$
                              Z^2-V_{e,w}\quad\text{over }K.
$$

A linear factor exists exactly when $V_{e,w}$ is a square in $K$.
If it exists, acquire one root $\beta$ by a public deterministic
choice. This is number-field polynomial factorization, not
factorization or square-root extraction modulo the composite $N$.

The existing application uses
[A. K. Lenstra, Theorem 4.5](https://ir.cwi.nl/pub/2541/2541D.pdf).
Its polynomial bound includes the degree and coefficient sizes of
the supplied defining polynomial, not only fixed-degree fields.
Here a query multiplies at most $s+h$ expanded units; all resulting
coefficients and returned factor coordinates have polynomial bit
length in the complete source. No numerical exponent larger than
one is hidden in these products. A compact product with very large
binary exponents would need a separate expansion-cost argument.

## 2. Clear the returned denominator using the actual derivative

The root $\beta$ is a global integral unit because
$\beta^2=V_{e,w}$ and $V_{e,w}$ and its inverse are integral.
It need not belong to the power order.

The integral multiplier lemma in the linked square-reader note gives

$$
                     F'(\alpha)\beta=B(\alpha),
             \qquad B\in\mathbb Z[Y],\quad \deg B<d.
$$

Acquire $B$ by multiplying the returned rational coordinates of
$\beta$ by $F'(\alpha)$ and reducing modulo $F$. The lemma proves
that the resulting coefficients are integers; exact rational
arithmetic verifies this. No integral basis, maximal order,
discriminant factorization, or inverse of an unchecked returned
coordinate denominator is used.

Compute

$$
                         \delta_N=\gcd(F'(1),N)
$$

once for the field. A proper gcd is a factor exit. If
$\delta_N=N$, reject this field for the present global-square
reader. If $\delta_N=1$, use

$$
                          b=B(1)F'(1)^{-1}\pmod N.
$$

To verify the readout without assuming a homomorphism on the
whole field, represent $V_{e,w}$ by its acquired integer
polynomial $V(Y)$. The integral polynomial
$B^2-F'^2V$ vanishes at $\alpha$, and therefore is divisible
by the monic $F$ in $\mathbb Z[Y]$. Evaluation at one gives

$$
                               b^2=R^e\pmod N.
$$

The private monomial $X=x^e$ is another square root of $R^e$.
Since $e\ne0$ and its entries are binary, $X/b$ is conditionally
uniform on the four roots of one. A proper factor is obtained
with probability exactly $1/2$.
For several successful queries with independent seed parity rows,
the corrected values are jointly independent, giving success
$1-2^{-r}$ for their rank $r$. Helpers and returned root choices
are public and do not add private coordinates.

## 3. Exact probability of the derivative gate

Put $P=\prod_iR_i$ and $m=s+h+2$.
At $Y=1$, logarithmic differentiation of the actual product
$L_0^2JHG$ uses only the verified units $C_i$, $L_j(1)$ and
$1+t$. Since $1+t=-2/P\pmod N$,

$$
                  F'(1)\equiv P-2m-4\sum_iR_i^{-1}\pmod N.
$$

Fix all images except $R_i=X$. Put
$P_{-i}=\prod_{j\ne i}R_j$ and
$S_{-i}=\sum_{j\ne i}R_j^{-1}$. Multiplication by the unit $X$
shows that $F'(1)=0$ at either prime requires

$$
             P_{-i}X^2-2(m+2S_{-i})X-4=0.
$$

This is a nonzero polynomial of degree two with unit leading
coefficient. Conditional on the other images, $R_i$ is uniform
on the nonzero squares at each prime, and its two CRT coordinates
are independent. Consequently

$$
 \Pr(\delta_N=N)
       \le\frac{16}{(p-1)(q-1)}
       =\frac4{|\mathrm{QR}_N|}
       \le\frac23.
$$

The final inequality uses distinct $p,q\ge5$, for which
$|\mathrm{QR}_N|\ge6$.
Thus every fresh source passes this gate or returns a proper
factor with probability at least $1/3$.
Gate-only retries have expected count at most three and
polynomial complete source cost.

The inverse-clearing identity, exact quadratic degree and finite root
bound are [checked in Lean](normalized-square-candidates-formalization.md).
The number-field factorization, legal specialization, CRT law and
expected-work composition remain ordinary proofs.

This is the raw independent-square source law. Later public
selection, including local square tests or a favorable global
query, can change the gate's conditional probability. The
constant gate bound is not multiplied by an unrelated
square-existence probability. The useful joint event must
retain both conditions.

## 4. A changed lift rule giving locally compatible pair queries

Take $h=0$ and odd $s\ge3$.
For each original image $R_i$, acquire its unique multiple-of-four
representative $c_i$ in $[0,4N)$, and set

$$
                            C_i=c_i+4N(i-1).
$$

This uses only a CRT computation modulo $4$ and the odd $N$.
Since $R_i$ is a unit,

$$
 4\le c_i\le4N-4,\qquad
 C_{i+1}-C_i\ge8,\qquad C_2>t.
$$

The construction adds no rejection and keeps every prescribed
$R_i$ and its original conditional private-root fiber.
Its coefficient bit lengths remain polynomial in $n,s$.
The same Eisenstein argument, literal integral-unit inverses,
public root, derivative formula and gate law apply unchanged.

For each even index $i=2,4,\ldots,s-1$, query

$$
                                  U_iU_{i+1}.
$$

There are $(s-1)/2$ queries, with disjoint and hence independent
seed parity vectors. Each is totally positive.
Indeed, $k_i k_{i+1}$ is negative only in the interval between
their positive roots or between their negative roots.
In the positive interval, precisely $i$ factors of $H$ are
negative, so $H>0$. In the negative interval, precisely $s-i$
factors are negative; this number is odd, while $Y+t<0$
because $-Y>C_i\ge C_2>t$.
In both intervals $L_0^2H(Y)(Y+t)\ge0$, and hence $F(Y)>0$.
Neither interval contains a real embedding of $\alpha$.
Thus $U_iU_{i+1}>0$ at every real embedding.
The [adjacent-pair sign theorem](adjacent-seed-square-candidates.md)
also proves that their span is the complete kernel of the
seed real-sign map for this source.

Each query is also a square at the unique dyadic completion.
Writing $\pi=\alpha+N$, its normalized valuation has
$v_\pi(2)=d$. For every even integer $C$,

$$
       U_C=\frac{\alpha^2+C\alpha-1}{\pi^2}
                              =1+O(\pi^{d-2}).
$$

If $C'=C+4k$, compare $U_{C'}/U_C$ with the actual unit square
$(1+2k/\pi)^2$. Their difference is

$$
 \frac4{\pi^2}
       \left[k\left(\frac{\alpha}{U_C}-\pi-1\right)
                         +k-k^2\right].
$$

Since $N+1$ and $k-k^2$ are even, this difference has valuation
at least $3d-4>2d$. Hensel's criterion therefore makes the ratio
a local square. All the selected $C_i$ are congruent modulo four,
so each $U_iU_{i+1}$ is a local square as well.
This is a local statement only; it does not provide a square
root in $K$.
The [dyadic squareclass note](dyadic-quadratic-squareclasses.md)
gives the complete local proof and its precise valuation threshold.

The real argument and local congruence thus give a deterministic
linear-size menu meeting both necessary conditions for global
squareness. The global factorization tests in Section 1 decide
the remaining condition exactly. No claim that one succeeds
follows from the number of pairs.

## 5. Complete work and the remaining source theorem

Source generation has polynomial expected work in the explicit
parameters and $n$. After it, the derivative gcd, all stated
finite query products, number-field factorizations, integral
multipliers and modular readouts have deterministic polynomial
bit cost in the expanded input and menu size. The same costs
are charged on failed global queries and rejected derivative
gates. Public query selection preserves the original private
fibers; after a failed private readout, use fresh roots or the
existing spent-parity rule.

For the disjoint pair menu, let $r_{\rm glob}$ count actual
global-square queries on the unit-derivative branch, and set it
to zero on a rejected gate or earlier factor exit. Conditional
on that public output, the complete batch succeeds with
probability at least $1-2^{-r_{\rm glob}}$; earlier factor exits
only help. Put $k=(s-1)/2$.
If the full conditional expected proposal cost is at most $\mu$
and $\mathbb E[r_{\rm glob}\mid\text{past}]\ge\eta>0$
uniformly over surviving histories, then

$$
                         \mathbb E T_N\le\frac{2k\mu}{\eta}.
$$

Equivalently, a uniform joint probability at least $\rho$ of
a unit derivative and at least one successful global query
gives expected work at most $2\mu/\rho$.
The existing constant probability for the derivative gate is
not a lower bound for either $\eta$ or $\rho$.

This reader also reaches square roots outside the subgroup
generated by the catalogue. It is an additional acquired test,
not a claim to dominate every catalogue-parity event: its legal
map gate can reject, and a finite menu does not enumerate all
seed/helper parities. The next arithmetic theorem concerns the
actual global squares in the controlled, locally compatible
pair family, with all gate failures and source work included.

## 6. Sample the full pair span without enumerating it

The preceding individual-pair menu is not the only polynomial-work
query operation. Put $k=(s-1)/2$ and

$$
                         A_j=U_{2j}U_{2j+1},\qquad 1\le j\le k.
$$

For the acquired field, let $c$ be the rank of their images in
$K^\times/K^{\times2}$. This is a mathematical parameter of the
actual field, not a rank that the algorithm assumes it has computed.
The homomorphism

$$
 \mathbb F_2^k\longrightarrow K^\times/K^{\times2},\qquad
 b\longmapsto\left[\prod_j A_j^{b_j}\right]
$$

has kernel of size $2^{k-c}$. Draw a uniform nonzero
$b\in\mathbb F_2^k$ and apply the global-square test to
$A^b$. The exact conditional probability of a square is

$$
                    \frac{2^{k-c}-1}{2^k-1}.
$$

Sampling $k$ fair bits and rejecting the zero vector has expected
at most two draws. The product contains at most $s-1$ original
seed units, so its expanded coefficients, factorization and legal
readout still have polynomial bit cost. No enumeration of the
$2^k$ vectors or squareclass computation is required. Every queried
unit is totally positive and a dyadic square by Section 4. A nonzero
$b$ gives a nonzero original seed parity because the pairs are
disjoint. Thus, whenever the queried product is a global square
and the derivative gate is a unit, its public root gives the same
conditional factor probability $1/2$ as in Section 2.

If $c=k$, no nonzero query can succeed in that field. The complete
trial therefore acquires a fresh source and fresh original roots,
applies the derivative gate, and makes one such random query;
it does not retry indefinitely inside a possibly full-rank field.
For this trial define the actual joint score

$$
 \theta=
 \mathbb E\left[
   \mathbf 1_{\gcd(F'(1),N)=1}
       \frac{2^{k-c}-1}{2^k-1}
 \right].
$$

Define the integrand to be zero on an earlier preprocessing or
source factor exit, where the field and $c$ need not have been
acquired. Those exits already succeed. The expectation includes
the actual public source law. If, uniformly
over surviving histories, this score is at least $\theta_0>0$ and
the complete conditional expected trial cost is at most $\mu$, then

$$
                            \mathbb E T_N\le\frac{2\mu}{\theta_0}.
$$

Earlier proper-gcd exits only improve this bound. No independence
between cost, the derivative gate, $c$, and square existence is used.

For an integer $C$ with $0\le C<k$, the event
$\gcd(F'(1),N)=1$ and $c\le C$ implies

$$
 \frac{2^{k-c}-1}{2^k-1}\ge2^{-c-1}\ge2^{-C-1}.
$$

Consequently, a uniform conditional probability at least $\rho>0$
for that joint event gives the concrete expected bound

$$
                            \mathbb E T_N\le\frac{2^{C+2}\mu}{\rho}.
$$

In particular, polynomial complete trial cost and
$C+\log_2(1/\rho)\le g(n)\log_2 n+O(\log n)$ would give
$n^{g(n)+O(1)}$ expected work. Merely bounding
$C=O(g(n)\log n)$ without its constant or the probability toll
gives only the corresponding $n^{O(g(n))}$ expression. No such
global squareclass-rank or event-probability bound is proved here.
The operation acquires a polynomial-cost query over the whole
locally compatible span; its actual global kernel remains the
arithmetic question.
