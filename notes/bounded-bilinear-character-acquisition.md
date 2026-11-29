# Polynomial acquisition of a bounded bilinear character entry

A sharp two-variable bilinear character sum over a supplied rectangle can be
approximated deterministically to absolute error $2^{-b}$ in polynomial bit
work. The polynomial depends on the binary input length and on $b$, rather
than on the number of lattice points in the rectangle. The construction
uses short generating functions for two-dimensional lattice polygons and
a uniformly convergent geometric expansion. It does not require a prime
modulus or a factorization of the modulus.

This is an ordinary algorithmic proof, with no novelty, implementation or
numerical claim. It acquires an individual bounded entry. The final
frequency contraction for an exact multiplication count is a separate
operation, which this theorem does not acquire.

The checked [CharacterBandKernel](../formalization/Wimmelbilder/CharacterBandKernel.lean)
core constructs the finite geometric kernel and its Horner polynomial,
and proves the telescope, exact residual, degree bound and retained
weighted power-sum expansion. Its [scope note](character-band-kernel-formalization.md)
distinguishes those seven algebraic statements from the ordinary analytic
band bounds, generating-function algorithm, Laurent evaluation and bit
complexity proved here.

## 1. Exact input and output contract

Let $M\ge1$, let $a\le b_0$ and $c\le d$ be integer endpoints, and let
$\alpha,\beta,\gamma,\delta$ be integers. Write
$\chi_M(t)=\exp(2\pi i t/M)$. The requested entry is

$$
 Z=\sum_{a\le P<b_0}\sum_{c\le Q<d}
       \chi_M(\alpha PQ+\beta P+\gamma Q+\delta).
$$

Let $L$ be the total binary input length, and supply a nonnegative integer
precision parameter $b$. There is a deterministic algorithm returning two
dyadic rationals whose complex combination $\widetilde Z$ satisfies
$|\widetilde Z-Z|\le2^{-b}$, with bit work and storage polynomial in
$L+b$. The bound includes construction of all generating functions,
their specialization, all transcendental approximations, and output.

Empty intervals return zero. For $M=1$ the answer is exactly
$(b_0-a)(d-c)$. Henceforth assume $M\ge2$ and both lengths are positive.
Normalize all phase coefficients modulo $M$, paying for the supplied raw
integers. Put $V=d-c$, $R=b_0-a$, $\beta'=\beta+\alpha c$ and
$\delta'=\delta+\gamma c$, again reducing phase coefficients modulo $M$.
Summing the second coordinate gives

$$
 Z=\chi_M(\delta')\sum_{a\le P<b_0}\chi_M(\beta'P)
       G_V(\alpha P+\gamma),\qquad
 G_V(t)=\sum_{j=0}^{V-1}\chi_M(tj).
$$

At residue $r=0$, $G_V(r)=V$. Otherwise

$$
 G_V(r)=\frac{1-\chi_M(Vr)}{1-\chi_M(r)}.
$$

All subsequent approximations concern the reciprocal denominator. The
numerator remains an exact linear character of $P$.

## 2. The one external algorithmic ingredient

For fixed dimension, a rational polytope given by binary linear
inequalities has a polynomial-time short generating-function construction.
In dimension two it returns a polynomial-size signed sum

$$
 \sum_{(P,k)\in\mathcal P\cap\mathbb Z^2}X^P Y^k
 =\sum_{i=1}^{s}\epsilon_i
   \frac{X^{u_{i1}}Y^{u_{i2}}}
   {(1-X^{v_{i11}}Y^{v_{i12}})
    (1-X^{v_{i21}}Y^{v_{i22}})},\qquad \epsilon_i\in\{1,-1\},
$$

with nonzero integer denominator vectors and polynomial total output bit
length. This is [Barvinok–Pommersheim, *An Algorithmic Theory of Lattice
Points in Polyhedra*, Theorem 4.4, printed p. 109](https://library.slmath.org/books/Book38/files/barvinok.pdf).
Their Algorithm 5.2, printed pp. 111–112, specializes at one by a generic
direction and a constant-order residue calculation. Below we give the
needed root-of-unity specialization explicitly; no polynomial-weighted or
variable-degree extension of their theorem is required.

## 3. Root-of-unity specialization with paid poles

Consider one such short generating function and an integer frequency $f$.
The desired value is its value at $(X,Y)=(\chi_M(f),1)$, even if individual
rational summands have poles there.

Choose an integer $h$ among $0,\ldots,2s$ so that
$\nu=(1,h)$ has nonzero dot product with every denominator vector.
Each vector with nonzero second coordinate forbids at most one integer;
a vector with zero second coordinate forbids none. Thus this finite
search always succeeds and costs polynomial bit work. Substitute

$$
       X=\chi_M(f)e^t,\qquad Y=e^{ht}.
$$

A summand, apart from its sign and numerator root of unity, becomes

$$
       \frac{e^{At}}{(1-\rho_1e^{B_1t})(1-\rho_2e^{B_2t})},
       \quad A=\nu\cdot u_i,\quad B_j=\nu\cdot v_{ij},
       \quad \rho_j=\chi_M(fv_{ij,1}).
$$

The integers $B_j$ are nonzero. Whether $\rho_j=1$ is decided by exact
modular arithmetic. The constant Laurent coefficient is as follows:

$$
\begin{array}{ll}
\rho_1\ne1,\ \rho_2\ne1:
 &\displaystyle\frac1{(1-\rho_1)(1-\rho_2)},\\
\rho_1=1,\ \rho_2\ne1:
 &\displaystyle\frac{1/2-A/B_1}{1-\rho_2}
       -\frac{\rho_2B_2}{B_1(1-\rho_2)^2},\\
\rho_1=\rho_2=1:
 &\displaystyle\frac{A^2}{2B_1B_2}
    -\frac A2\left(\frac1{B_1}+\frac1{B_2}\right)
    +\frac14+\frac1{12}\left(\frac{B_1}{B_2}+\frac{B_2}{B_1}\right).
\end{array}
$$

The remaining one-pole case exchanges indices. These formulas follow by
multiplying $e^{At}$ by

$$
 \frac1{1-e^{Bt}}=-\frac1{Bt}+\frac12-\frac{Bt}{12}+O(t^3)
$$

and, for $\rho\ne1$, the ordinary Taylor series whose first two
coefficients are $1/(1-\rho)$ and $\rho B/(1-\rho)^2$.
The finite lattice sum is analytic at $t=0$, so summing these constant
coefficients, with the numerator phases and signs restored, gives its
desired value. The negative Laurent coefficients cancel identically;
the algorithm neither approximates a singular limit nor tests their
cancellation numerically.

Every nontrivial $M$th root satisfies

$$
                 |1-\chi_M(j)|\ge 2\sin(\pi/M)\ge4/M.
$$

The exponents, $h$, $A$ and $B_j$ have polynomial bit length, and
$|B_j|\ge1$. Consequently every displayed constant coefficient and its
sensitivity to its root-of-unity inputs have size at most
$2^{\mathrm{poly}(L)}$. Polynomially many guard bits therefore suffice
for any requested absolute accuracy. All arguments of characters are
reduced modulo $M$ before approximation. Roots of unity themselves are
approximable in polynomial bit work: for example, a geometrically
convergent arctangent formula computes $\pi$, followed by a Taylor
expansion of the exponential on a bounded argument. This proves a paid
polynomial algorithm for each specialized finite lattice sum.

## 4. Narrow bands and a character polynomial

Partition the nonzero residues into bands. On the lower half, start at
$A=1$ and take the integer band

$$
     A\le r\le\min\{A+\lfloor A/8\rfloor,\lfloor M/2\rfloor\};
$$

then start the next band at one past the previous endpoint. On the upper
half apply the same rule to $M-r$, whose maximum is
$\lfloor(M-1)/2\rfloor$. Thus an even-modulus midpoint belongs only to
the lower half. There are $O(1+\log M)$ bands; the finitely many bands
with $A<8$ are singletons.

For a band with sign $\sigma\in\{1,-1\}$ put
$z_0=\chi_M(\sigma A)$ and $z=\chi_M(r)$. Then

$$
 \frac{|z-z_0|}{|1-z_0|}
 \le\frac{2\pi\lfloor A/8\rfloor/M}{4A/M}
 \le\frac\pi{16}<\frac14.
$$

The finite geometric expansion

$$
 H_J(z)=\sum_{j=0}^{J}\frac{(z-z_0)^j}{(1-z_0)^{j+1}}
       =\sum_{j=0}^{J}h_jz^j
$$

therefore satisfies, uniformly on the band,

$$
 \left|\frac1{1-z}-H_J(z)\right|\le M4^{-J},
 \qquad \sum_{j=0}^{J}|h_j|\le(J+1)M^{J+1}.
$$

The first inequality is the geometric-series remainder; the second
follows by expanding each $(z-z_0)^j$ and using
$|1-z_0|\ge4/M$. Both are deliberately loose bounds. Choose

$$
                  J=b+\left\lceil\log_2(8RM)\right\rceil.
$$

There are $R$ input points and the retained numerator has modulus at most
two. The total error from replacing all nonzero-residue reciprocals is
at most $2RM4^{-J}\le2^{-b}/4$.

## 5. Construct and evaluate the actual band polygons

For a residue band $\ell\le r\le u$ define

$$
 \mathcal P_{\ell,u}
 =\{(P,k):a\le P\le b_0-1,\quad
          \ell\le\alpha P+\gamma-Mk\le u\}.
$$

This is a bounded two-dimensional rational polygon of input bit length
$O(L)$. Its integer points have exactly one quotient $k$ for each admitted
$P$, because $0\le\ell\le u<M$. To avoid any dimensional convention in
the generating-function construction, each displayed lower bound may be
decreased by $1/4$ and each upper bound increased by $1/4$. This makes the
real polygon full-dimensional without changing any integer point.

Acquire its short generating function once. Write

$$
 S_{\ell,u}(f)=\sum_{(P,k)\in\mathcal P_{\ell,u}\cap\mathbb Z^2}
                         \chi_M(fP).
$$

Section 3 acquires this at any supplied frequency. Since
$\chi_M(r)=\chi_M(\alpha P+\gamma)$, the band's approximate contribution,
before the common factor $\chi_M(\delta')$, is exactly

$$
 \sum_{j=0}^{J}h_j\left[
   \chi_M(j\gamma)S_{\ell,u}(\beta'+j\alpha)
   -\chi_M((j+V)\gamma)
          S_{\ell,u}(\beta'+(j+V)\alpha)\right].
$$

Thus each band requires at most $2(J+1)$ plain character evaluations.
There are no polynomial weights, no high-order derivatives and no
independent copies of a coupled index.

The zero residue can be processed by the same polygon with
$\ell=u=0$: add the exact expression
$V S_{0,0}(\beta')$ before the common phase. Alternatively,
$\alpha P+\gamma\equiv0\pmod M$ is one progression or the empty set,
found by a gcd and a reduced modular inverse; its character sum is one
geometric series. In either method the zero residue is handled exactly
at the symbolic level and with its requested numerical precision. Cases
$\alpha=0$ and an identically zero phase require no inverse modulo one.

## 6. Complete bit accounting and application

There are $O(1+\log M)$ polygons, each with polynomial-size short output,
and $O((1+\log M)(J+1))$ specializations. Constructing the coefficients
$h_j$ from their displayed binomial expansion costs polynomial work in
$J$, $\log M$ and the working precision. Their magnitudes and their
sensitivity to $z_0$ have logarithms $O((J+1)\log M+\log(J+1))$.
The actual finite character sums have magnitude at most $R$; their
Laurent computations have the polynomial-bit bounds proved in Section 3.
More explicitly, absorb the unit phases into the coefficients of each
linear combination of character sums. Coefficient errors contribute at
most $R\sum_j|\Delta a_j|$, while errors of at most $\varepsilon$ in each
character sum contribute at most $\varepsilon\sum_j|a_j|$. For the two
arrays in a band, the exact coefficient norms total at most
$2(J+1)M^{J+1}$; choose the coefficient accuracy so the perturbed norm
increases by at most one. These are absolute error bounds even when the
final combination is zero.

For example, let $S$ bound the total output bit length of all acquired
short generating functions. A working precision polynomial in

$$
 b+S+(J+1)\log(M+1)+\log(R+1)+\log(V+1)+\log(J+2)
$$

suffices to make the total numerical error at most $2^{-b}/2$.
This follows by applying the explicit denominator lower bounds to each
fixed-order rational expression and then summing absolute error bounds;
no relative-accuracy assumption is made on a cancelling answer. All
displayed parameters are polynomial in $L+b$. Final dyadic rounding uses
the remaining error allowance. This proves the input/output contract.

In particular, taking $M=T^2-1$, $P\in I$, $0\le Q<T$,
$\alpha=\tau$ and the other phase coefficients zero acquires the entry

$$
 K_I(\tau)=\sum_{P\in I,\ 0\le Q<T}\chi_{T^2-1}(\tau PQ)
$$

to absolute error $2^{-b}$ in polynomial bit work. This removes the
individual-entry acquisition gap in the
[correlated $T-1,T+1$ construction](native-arithmetic-gate-compiler.md#7-correlated-modulus-families-and-their-exact-scope).
It does not acquire the average over all $T^2-1$ frequencies, an arbitrary
carry-weighted frequency contraction, or a factor-prefix decision. Nor
does it assert a polynomial algorithm for an arbitrary growing-dimensional
bounded quadratic form. The acquired object is the stated two-variable
bilinear rectangle, with all its sharp boundaries retained.
