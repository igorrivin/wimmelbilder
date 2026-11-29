# Polynomial acquisition of rational Gaussian sums in dimension two

This note gives a deterministic, fully priced additive approximation to
an infinite two-dimensional Gaussian sum with a rational quadratic phase
and a fixed-degree polynomial weight. The imaginary quadratic form may
be exponentially ill-conditioned in the binary input length. A paid
genus-two reduction, followed by a short Gaussian truncation, handles
that case. Normalization is essential: the construction never separately
forms two exponentially large real factors that subsequently cancel.

## 1. Input and output

Fix a nonnegative integer $d$. The input consists of rational numbers
$\lambda_j>0$, rational vectors $a_j\in\mathbb Q^2$, rational numbers
$c_j$, a polynomial $P\in\mathbb Q(i)[X_1,X_2]$ of total degree at most
$d$, and a real rational polynomial $Q$ of degree at most two. Put

$$
 R(x)=\sum_j\lambda_j(a_j^Tx-c_j)^2,
 \qquad G=\sum_j\lambda_j a_ja_j^T.
$$

Assume $G$ is positive definite. This condition is checked by exact
rational arithmetic in dimension two. Let $\mathcal L$ be the total
binary encoding length, including the entire list of summands and all
coefficients. Given an integer $b\ge0$, the requested output is a dyadic
complex number within $2^{-b}$ of

$$
 \mathcal S(P,R,Q)
 =\sum_{x\in\mathbb Z^2}P(x)e^{-\pi R(x)}e^{2\pi iQ(x)}.
$$

**Theorem.** For each fixed $d$, this output can be constructed
deterministically in $\mathrm{poly}_d(\mathcal L+b)$ bit operations and
space. There is no supplied lower eigenvalue bound beyond the rational
input and positive definiteness. The degree is fixed; no assertion about
binary-encoded unbounded degree is needed here.

The proof below supplies the normalization, reduction, transformation
phases, truncation, precision and weight acquisition. It is an ordinary
mathematical algorithm and cost proof, not a claim that this evaluator
has been implemented or formalized in this repository.

## 2. Rational completion and the normalized theta function

Write

$$
 R(x)=x^TGx-2h^Tx+r_0,
 \quad h=\sum_j\lambda_jc_ja_j,
 \quad r_0=\sum_j\lambda_jc_j^2,
$$

and set

$$
 \mu=G^{-1}h,
 \qquad \eta=r_0-h^TG^{-1}h\ge0.
$$

The inequality follows by minimizing the original sum of squares over
$\mathbb R^2$. All these numbers are acquired exactly with polynomial
bit lengths. Write the phase as

$$
 Q(x)=\tfrac12x^TXx+\beta^Tx+q_0,
 \qquad X=X^T\in\mathrm{Mat}_2(\mathbb Q).
$$

For a symmetric $\tau=X+iY$ with $Y>0$, and $z=v+iy$, define

$$
 \theta(z,\tau)=\sum_{n\in\mathbb Z^2}
       e^{\pi i n^T\tau n+2\pi i n^Tz},
 \qquad
 \Theta(z,\tau)=e^{-\pi y^TY^{-1}y}\theta(z,\tau).
$$

The normalized series has the termwise expression

$$
 \Theta(z,\tau)=\sum_{n\in\mathbb Z^2}
 e^{-\pi(n+Y^{-1}y)^TY(n+Y^{-1}y)}
 e^{\pi i n^TXn+2\pi i n^Tv}.
$$

With $\tau=X+iG$ and $z=\beta-ih$ this gives the exact unweighted identity

$$
 \mathcal S(1,R,Q)=e^{-\pi\eta}e^{2\pi iq_0}\Theta(z,\tau).
$$

The extra real factor is at most one. In particular, the algorithm does
not compute $e^{-\pi r_0}$ and a potentially enormous unnormalized
$\theta(z,\tau)$ separately.

For rational $Y>0$ and rational $y$ of input length $L$, elementary
determinant bounds give

$$
 2^{-O(L)}\le\lambda_{\min}(Y),
 \qquad \|Y\|+\|Y^{-1}y\|\le2^{O(L)}.
$$

Allowing polynomially many rational operations only replaces $O(L)$ by
a polynomial. Comparison with one-dimensional Gaussian integrals, after
bounding $Y$ below by its least eigenvalue, therefore gives, for every
fixed $r$,

$$
 \sum_{n\in\mathbb Z^2}(1+\|n\|)^r
 e^{-\pi(n+Y^{-1}y)^TY(n+Y^{-1}y)}
 \le2^{\mathrm{poly}_r(L)}.
$$

This bounds output sizes and the derivatives used later. It does not
justify enumerating the unreduced lattice, which could have
exponentially many significant terms.

## 3. The paid reduction input

The external algorithmic input is
[Kieffer, *Evaluating modular equations for abelian surfaces*,
§4.1, Theorem 4.3 and Lemmas 4.4–4.6](https://arxiv.org/pdf/2010.10094).
For $\tau\in\mathcal H_2$, define
$\Lambda=\log\max(2,|\tau|,\det(\Im\tau)^{-1})$ and
$\Xi=\log\max(2,\nu_1^{-1},\nu_2)$, where
$\nu_1\le\nu_2$ are the successive minima of $\Im\tau$.
Then $\Xi=O(\Lambda)$. Algorithm 4.1, at sufficiently large absolute
precision $p\ge2K\Lambda$, returns an exact integer symplectic matrix
$\gamma$ with $\gamma\tau\in\mathcal F_2^\epsilon$,
$\epsilon=2^{-p+K\Lambda}$, in
$O(\Xi\,\mathrm M(p)\log p)$ bit work. Lemmas 4.4–4.6 bound the
number of iterations by $O(\Xi)$ and the logarithmic sizes of all
intermediate periods, accumulated matrices and relevant cocycles by
$O(\Lambda)$. These logarithmic bounds, rather than a bound on the
numerical size of $\gamma$, are used below.

For our rational period, $\Lambda=\mathrm{poly}(\mathcal L)$ with an
explicit elementary upper bound from its entries and determinant. Feed
the reduction algorithm a rational ball approximation at polynomial
precision sufficient for $\epsilon\le1/32$. Record its exact integer
operations. Apply those operations to the **original exact rational
period**, recomputing each period from the accumulated $\gamma$.
Thus the stated reduction guarantee applies to the exact transformed
period, not merely to a nearby floating-point matrix.

The final membership conditions at the looser tolerance $1/16$ can also
be checked with rational comparisons: compare squares for the absolute
values of the fixed boundary determinants. This does not require
deciding on which side of an exact fundamental-domain boundary the
original input lies. The source theorem supplies a polynomial precision
at which all these looser checks succeed.

Here is the constant lower eigenvalue bound needed for enumeration.
Write the final imaginary part as
$Y'=\left(\begin{smallmatrix}y_1&y_3\\y_3&y_2\end{smallmatrix}\right)$.
The relaxed-domain conditions, including the partial-inversion boundary
test $|\tau'_{11}|\ge1-\epsilon$, imply

$$
 y_1\le(1+\epsilon)y_2,
 \quad -\epsilon y_1\le2y_3\le(1+\epsilon)y_1,
 \quad |\Re\tau'_{11}|\le\tfrac12+\epsilon.
$$

For $\epsilon\le1/16$,

$$
 y_1\ge\sqrt{(1-\epsilon)^2-(1/2+\epsilon)^2}\ge\tfrac34,
 \quad y_2\ge\tfrac{16}{17}y_1,
 \quad |y_3|\le\tfrac{17}{32}y_1.
$$

The two Gershgorin lower bounds then give

$$
 \lambda_{\min}(Y')\ge
 \min\left(\tfrac{15}{32},\tfrac{223}{544}\right)y_1
 \ge\tfrac{669}{2176}>\tfrac14.
$$

The least eigenvalue can be certified without computing an algebraic
eigenvalue: check positive definiteness of $Y'-\tfrac14I$ by its two
principal minors.

## 4. Exact transformations and their phases

Every step is handled by the following formulas. They avoid an
unspecified multiplier or an untracked square-root branch.

**Integer basis change.** For $U\in\mathrm{GL}_2(\mathbb Z)$, put
$\tau'=U\tau U^T$, $z'=Uz$. Reindexing the integer lattice gives

$$
 \Theta(z,\tau)=\Theta(z',\tau').
$$

**Integer symmetric translation.** For $S=S^T$ integral, put
$\tau'=\tau+S$, $z'=z-\tfrac12\mathrm{diag}(S)$. Since
$n^TSn-\mathrm{diag}(S)^Tn$ is even,

$$
 \Theta(z,\tau)=\Theta(z',\tau').
$$

The half-integer shift of $z$ is retained. Dropping it would change the
theta characteristic.

**Partial inversion.** Write

$$
 \tau=\begin{pmatrix}t&w\\w&v\end{pmatrix},
 \quad z=\begin{pmatrix}z_1\\z_2\end{pmatrix},
 \quad
 \tau'=\begin{pmatrix}-1/t&w/t\\w/t&v-w^2/t\end{pmatrix},
 \quad
 z'=\begin{pmatrix}z_1/t\\z_2-wz_1/t\end{pmatrix}.
$$

One-dimensional Gaussian Poisson summation in the first coordinate gives

$$
 \theta(z,\tau)=(-it)^{-1/2}
       e^{-\pi iz_1^2/t}\theta(z',\tau').
$$

The square root is the principal square root on the right half-plane:
$\Re(-it)=\Im t>0$. Direct substitution in the imaginary quadratic
forms gives

$$
 (\Im z')^T(\Im\tau')^{-1}\Im z'
   =y^TY^{-1}y-\Im(z_1^2/t).
$$

Consequently the normalized formula is

$$
 \Theta(z,\tau)=(-it)^{-1/2}
       e^{-\pi i\Re(z_1^2/t)}\Theta(z',\tau').
$$

The second factor has modulus one. Its rational phase can be reduced
modulo two exactly before evaluating an exponential. The formula for
inverting the second coordinate follows by swapping coordinates.

For completeness, the fixed reduction matrices require no unpriced
factorization into generators. Let $T_S$ denote a symmetric translation,
$R_U=\mathrm{diag}(U,U^{-T})$ a basis change, and $J_i$ the partial
inversion in coordinate $i$. The four matrix families displayed in
[Streng, *Computing Igusa class polynomials*, §6.2](https://pub.math.leidenuniv.nl/~strengtc/icp.pdf)
form a fixed 38-element superset of the 19 boundary matrices. In the
conventions just used, they are

$$
 J_1T_{eE_{11}},\quad J_2T_{eE_{22}},\quad
 J_1R_UT_{fE_{11}},\quad J_1J_2T_S,
 \qquad U=\begin{pmatrix}1&-1\\0&1\end{pmatrix},
$$

where $e\in\{0,\pm1\}$, $f\in\{0,\pm1,\pm2\}$ and $S$ is symmetric
with entries in $\{0,\pm1\}$. These identities follow by multiplying the
four-by-four integer matrices; the third has rows
$(0,0,-1,0),(0,1,0,0),(1,-1,f,0),(0,0,1,1)$.
Thus each boundary step uses at most three of the displayed elementary
operations. Products act rightmost first. There is only a fixed finite
table here, independent of the input size.

There are polynomially many recorded operations. Exact rational periods
at their boundaries have polynomial height by the reduction bounds and
$\tau'=(A\tau+B)(C\tau+D)^{-1}$. The constant number of elementary
substeps preserves that property. Their $z$ updates are affine-linear
with coefficients of polynomial height. Store the real and imaginary
coordinates of $z$ over one common integer denominator. At one step,
multiply this denominator by a common denominator of the step's
coefficients (and by two for a half-translation if needed). Its bit
length, and that of the new numerators, increase by only a polynomial
in the original input length. After polynomially many steps $z$ thus
still has polynomial height. This argument controls exact fraction
denominators, not only numerical magnitudes; a linear height claim is
unnecessary.

At a partial inversion, $|t|$ and $|t|^{-1}$ are at most
$2^{\mathrm{poly}(\mathcal L)}$. The square-root factors and their
inverses therefore have logarithmic sizes bounded polynomially; their
polynomial-length product has the same property. We obtain an exact
identity

$$
 \Theta(z,\tau)=\mathcal A\,\Theta(z_*,\tau_*),
 \qquad |\mathcal A|+|\mathcal A|^{-1}
       \le2^{\mathrm{poly}(\mathcal L)},
$$

with a polynomial-length expression for $\mathcal A$ in square roots
and unit phases. This expression is evaluated to certified precision,
not expanded into an algebraic number field. Every right-half-plane
square root stays a distance at least $2^{-\mathrm{poly}(\mathcal L)}$
from its singularity, so polynomial guard bits suffice. No general
complex-period translation is asserted to preserve the value; such
translations would introduce additional phases.

## 5. Final enumeration and absolute precision

Let $Y_* =\Im\tau_*$, $y_*=\Im z_*$, and let
$c_*=Y_*^{-1}y_*$. These are still exact rational data of polynomial bit
length. Choose an integer vector nearest to $-c_*$, and enumerate
integer vectors in a square of radius $R$ about that vector. This is a
choice of enumeration center, not an untracked theta transformation.
The terms are evaluated in their original normalized form

$$
 e^{-\pi(n+c_*)^TY_*(n+c_*)}
 e^{\pi i n^T\Re(\tau_*)n+2\pi i n^T\Re(z_*)}.
$$

Because $Y_*>\tfrac14I$, elementary Gaussian tail estimates give

$$
 \sum_{\|n+c_*\|_\infty>R}
    e^{-\pi(n+c_*)^TY_*(n+c_*)}
 \le C e^{-cR^2}\qquad(R\ge2)
$$

for absolute positive constants $C,c$. Enlarging the enumeration square
by two absorbs the nearest-integer rounding at its boundary. Choose
$R^2=O(b+H+1)$, where $H=\mathrm{poly}(\mathcal L)$ bounds all
logarithmic multiplier sizes. Then the omitted tail, after multiplication
by $\mathcal A$, is at most a prescribed fraction of $2^{-b}$.
There are $O(b+H+1)$ retained lattice points.

Each retained integer vector has polynomial bit length even if its
center is numerically enormous. Both its Gaussian exponent and phase
are computed by exact rational arithmetic. Reduce the phase modulo two.
An exponent larger than the precision-dependent cutoff can simply be
discarded with its certified positive upper bound. Otherwise its
magnitude is polynomial in the working precision, so ordinary series
or range-reduced elementary-function algorithms compute its exponential
in polynomial bit work. The same observation applies to $e^{-\pi\eta}$:
if it would make the entire answer smaller than the error budget, return
zero; otherwise evaluate it with polynomially many bits.

Allocate an error of $2^{-b-H-O(\log(b+H+2))}$ to each retained term and
each elementary multiplier. Standard product and sum error bounds,
using the displayed magnitude estimates, leave total error below
$2^{-b}$. Square roots, sine, cosine and $\pi$ at this polynomial
precision can be acquired by elementary convergent series and rational
arithmetic. Thus neither a cyclotomic field expansion nor an assumed
constant-cost special-function oracle is present.

This proves the unweighted case. In particular, it proves a polynomial
algorithm for $\Theta(z,\tau)$ for arbitrary rational $z,\tau$ in the
stated domain. It does not promise a polynomial-size ordinary binary
output for an unnormalized theta value of astronomically large size.

## 6. Fixed-degree weights by real finite differences

Keep $R,Q$ fixed, and define for real $s\in\mathbb R^2$

$$
 F(s)=\sum_{n\in\mathbb Z^2}
       e^{-\pi R(n)}e^{2\pi i(Q(n)+s^Tn)}.
$$

The preceding algorithm evaluates $F(s)$ at rational $s$. Only the real
part of $z$ changes, so the initial normalization
$y^TY^{-1}y$ is unchanged. Absolute convergence and the moment bound in
§2 justify differentiation, giving for a multi-index $\nu$

$$
 \partial^\nu F(0)=(2\pi i)^{|\nu|}
       \mathcal S(X^\nu,R,Q).
$$

All real derivatives of order at most $d+1$ are bounded, uniformly in
$s$, by an acquired upper bound $B_d=2^{\mathrm{poly}_d(\mathcal L)}$.
For a positive dyadic step $h$, the product forward difference satisfies

$$
 h^{-|\nu|}\Delta_{h,1}^{\nu_1}\Delta_{h,2}^{\nu_2}F(0)
 =\partial^\nu F(0)+E_\nu,
 \qquad |E_\nu|\le d h B_d.
$$

For $\nu=0$ the formula is exact. For positive order it follows by
writing each finite difference as an integral of a derivative over
$[0,h]$, then applying the mean-value bound to the resulting derivative
at a point at $\ell^1$ distance at most $dh$ from zero.

Choose $h=2^{-\mathrm{poly}_d(\mathcal L+b)}$ small enough that this
error, after division by $(2\pi i)^{|\nu|}$ and multiplication by all
coefficients of $P$, is below $2^{-b-2}$. There are only
$(\nu_1+1)(\nu_2+1)$ sample values for this monomial, and a fixed number
of monomials. The total absolute finite-difference coefficient is
$2^{|\nu|}h^{-|\nu|}$. Consequently each $F(s)$ needs only

$$
 b+d\log_2(1/h)+\mathrm{poly}_d(\mathcal L)
$$

bits of absolute accuracy. Both that precision and the bit length of
each rational sample point remain polynomial in $\mathcal L+b$.
Approximating the powers of $2\pi i$ to the same guarded precision and
adding the monomials proves the theorem. The reduction word depends
only on $\tau$, so it can be reused for these finitely many sample points.

## 7. Interface with sharp lattice masks

The theorem applies directly to each term of the rational expansion in
[the Gaussian lattice-window note](gaussian-mask-quadratic-acquisition.md).
For a fixed number of facets, a product term has fixed polynomial
degree. Including a positive coordinate Gaussian in each coordinate
makes its quadratic form positive definite, regardless of the other
facet slopes. All input bit lengths, signed coefficient sizes and
requested guard precisions are supplied by that expansion.

For a list of $A$ such terms with total binary size $L$, approximate each
term to $2^{-b}/(2A)$, after incorporating its rational coefficient into
$P$. Summation then costs polynomially in $L+b$, and its error combines
with the separately proved whole-lattice mask error. This is an actual
Gaussian-sum acquisition step. It does not itself sum an additional
unknown Fourier frequency, turn a cubic phase into a quadratic one, or
establish a factoring algorithm.
