# Acquiring character sums on diamonds and symmetric triangles

The [general Gaussian-mask constructor](gaussian-mask-quadratic-acquisition.md)
now acquires full complex quadratic entries on arbitrary bounded rational
polygons in polynomial binary-input work. It covers translated and
weighted triangles and prefix intersections, superseding the numerical
$ab$ cost of the residue construction below. The elementary formulas
here remain exact; the final target coefficient is still unacquired.

Two sharp polygon families admit deterministic polynomial-bit character
acquisition. A rectangle in the coordinates $u=P+Q$, $v=P-Q$ has a
**full complex** quadratic character entry acquired from four one-dimensional
quadratic sums. The unshifted nonnegative triangle $P+Q\le C$ has its
**real part** acquired from two such sums. Differences give sharp diagonal
strips without enumerating their width.

These are specific polygon families, not a theorem for every polygon or
shear. The constructions preserve their exact lattice masks. They do not
acquire the subsequent frequency projection onto $PQ=N$ or prove a new
factoring bound. No implementation or numerical experiment is claimed.

The checked [QuadraticTriangleCharacter](../formalization/Wimmelbilder/QuadraticTriangleCharacter.lean)
core constructs the actual triangle-index equivalence, proves its
natural-coordinate phase formula, and derives the even/odd layer and
opposite-frequency triangle identities over an arbitrary commutative
ring. Its [scope note](quadratic-triangle-character-formalization.md)
separates those six finite statements from the ordinary complex
specialization, all polygon extensions, the external theta algorithm,
precision, and cost analysis below.

## 1. The acquired one-dimensional primitive

Write $\chi_M(t)=\exp(2\pi i t/M)$ for $M\ge1$. We use
[Hiary, *A Nearly-Optimal Method to Compute the Truncated Theta Function,
Its Derivatives, and Integrals*, Annals of Mathematics 174 (2011),
Theorem 1.1, p. 860](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p03-p.pdf).
For $K>0$, this theorem approximates

$$
 F(K,0;a,b)=\sum_{k=0}^{K}\exp(2\pi i(ak+bk^2))
$$

with arithmetic-operation count and working bit length polynomial in
$\log(K/\epsilon)$; its stated error is a fixed polynomial in that
quantity times $\epsilon$. Taking a polynomially smaller $\epsilon$
gives any supplied absolute error. The elementary operations, including
the logarithms and exponentials used in the algorithm, have polynomial
bit implementations at this precision. Rational $a,b$ are reduced modulo
one and supplied with their charged input precision. Empty sums and
$K=0$ are handled directly.

Consequently, for binary integers $l\le h$, a parity
$\varepsilon\in\{0,1\}$, and integer coefficients $A,B$, the finite sum

$$
 \sum_{l\le u\le h,\ u\equiv\varepsilon\ (2)}
                    \chi_M(Au^2+Bu)
$$

is acquired to absolute error $2^{-b}$ in time and storage polynomial in
the total input bit length plus $b$. Substitute $u=\varepsilon+2k$,
shift the resulting integer interval to start at zero, and use the stated
primitive. These steps also handle negative endpoints. Approximating a
quadratic phase coefficient in a length-$K$ sum has $O((K+1)^3)$ sensitivity;
its logarithm is part of the polynomial guard-bit budget.

## 2. Full complex entries on a diamond

Supply integer endpoints $U_0\le U_1$, $V_0\le V_1$ and define the
actual lattice set

$$
 \mathcal D=\{(P,Q)\in\mathbb Z^2:
 U_0\le P+Q\le U_1,\quad V_0\le P-Q\le V_1\}.
$$

For arbitrary integer $\alpha,\beta,\gamma,\delta$, its entry is

$$
 Z_{\mathcal D}=\sum_{(P,Q)\in\mathcal D}
       \chi_M(\alpha PQ+\beta P+\gamma Q+\delta).
$$

The inverse coordinate map is $P=(u+v)/2$, $Q=(u-v)/2$.
It gives a bijection between $\mathcal D$ and the supplied $u,v$
rectangle with the exact condition $u\equiv v\pmod2$. Therefore

$$
 Z_{\mathcal D}=\chi_M(\delta)
 \sum_{\varepsilon=0}^{1}
 \left(\sum_{\substack{U_0\le u\le U_1\\u\equiv\varepsilon\ (2)}}
 \chi_{4M}(\alpha u^2+2(\beta+\gamma)u)\right)
 \left(\sum_{\substack{V_0\le v\le V_1\\v\equiv\varepsilon\ (2)}}
 \chi_{4M}(-\alpha v^2+2(\beta-\gamma)v)\right).
$$

All four factors are actual one-dimensional quadratic sums. There is no
unpriced sum over a large residue lattice: the coordinate map has index
two, and the two parity classes above exhaust it. This proves a
deterministic $\mathrm{poly}(L+b)$ absolute-$2^{-b}$ algorithm, where
$L$ is the total binary input length. Each factor's magnitude is at
most its interval length, so only $O(L)$ additional accuracy bits are
needed before multiplication and addition. The common phase is acquired
to the same paid accuracy. For $M=1$ one may instead count the two parity
rectangles exactly.

The domain itself may contain negative $P$ or $Q$. The sufficient guard
$U_0>\max(|V_0|,|V_1|)$ ensures both are positive. Intersecting an
arbitrary diamond with additional prefix or quadrant inequalities is
not included in this four-factor formula. A union of a supplied list of
disjoint diamonds, or a supplied signed decomposition with integer
coefficients $c_j$, is paid in the list size and coefficient input bit
lengths. A common error budget for its entries needs only
$O(\log(1+\sum_j|c_j|))$ additional accuracy bits; numerical
$\sum_j|c_j|$ work is not required.

## 3. The real part on an unshifted triangle

For an integer $C\ge0$, let

$$
 T_C(\tau)=\sum_{\substack{P,Q\ge0\\P+Q\le C}}\chi_M(\tau PQ),
 \qquad
 A_C=\sum_{k=0}^{\lfloor C/2\rfloor}\chi_M(\tau k^2),
 \qquad
 B_C=\sum_{k=0}^{\lfloor(C-1)/2\rfloor}
                         \chi_{4M}(\tau(2k+1)^2).
$$

The last sum is empty when $C=0$. Then the exact identity is

$$
             \Re T_C=|A_C|^2+|B_C|^2-\Re A_C+C+1.
$$

To prove it, use $u=P+Q$, $v=P-Q$. The new domain is
$0\le u\le C$, $-u\le v\le u$, with equal parity, and the phase is
$\chi_{4M}(\tau(u^2-v^2))$. Put $a_u=\chi_{4M}(\tau u^2)$.
For either parity set $E$, Hermitian symmetry gives

$$
 2\Re\sum_{\substack{u,v\in E\\v\le u}}a_u\overline{a_v}
       =\left|\sum_{u\in E}a_u\right|^2+|E|.
$$

For odd $v$, its positive and negative values have the same phase and
are distinct, so this is exactly the odd slice. For even $v$, doubling
the nonnegative slice counts $v=0$ twice, so subtract $\Re A_C$.
The two parity-set cardinalities sum to $C+1$. This also proves the
$C=0$ case without a nonempty-odd-set assumption.

For the positive triangle, put

$$
 T_C^+(\tau)=\sum_{\substack{P,Q\ge1\\P+Q\le C}}\chi_M(\tau PQ).
$$

There are exactly $2C+1$ points on the two nonnegative coordinate axes,
all with phase one. Hence

$$
                    \Re T_C^+=|A_C|^2+|B_C|^2-\Re A_C-C.
$$

It is zero for $C=0,1$. At $\tau\equiv0\pmod M$, the two formulas
give $(C+1)(C+2)/2$ and $C(C-1)/2$, respectively, as required.
For negative $C$ both triangles are empty by definition.

The sums $A_C,B_C$ are acquired by Section 1; explicitly $B_C$ is the
constant phase $\chi_{4M}(\tau)$ times a quadratic sum with linear and
quadratic coefficients both $\tau/M$. Their magnitudes are at most
$C+1$. Acquiring each to error
$2^{-b}/(32(C+2))$ makes the displayed real readout accurate to less
than $2^{-b}$. Squaring uses
$||z+e|^2-|z|^2|\le2|z||e|+|e|^2$.
The working precision is therefore $b+O(\log(C+2))$ beyond the
primitive's own polynomial guards. Subtracting two such triangle
values acquires the sharp strip $C_0<P+Q\le C_1$, $P,Q\ge1$, with
two extra error bits. Its width need not be small.

## 4. What the acquired real entry supplies to the target count

Let $a_s$ be the number of positive-triangle pairs with $PQ=s$.
Their support is $1\le s\le U$, where $U=\lfloor C^2/4\rfloor$.
For $N\ge1$ choose an integer modulus $M>N+U$. Finite character
orthogonality gives the exact identity

$$
 \frac2M\sum_{\tau=0}^{M-1}
 \cos(2\pi\tau N/M)\,\Re T_C^+(\tau)=a_N.
$$

Indeed, each pair contributes
$M^{-1}\sum_\tau 2\cos(2\pi\tau N/M)
\cos(2\pi\tau s/M)$, equal to the sum of the congruence indicators
$s\equiv N\pmod M$ and $s\equiv-N\pmod M$.
The support and modulus guard leave only $s=N$. The factor two is
essential. The same argument applies to a difference of triangles,
using the larger support bound. Per-entry uniform error $\eta$ changes
this normalized average by at most $2\eta$.

For distinct odd primes $N=pq$, the positive triangle includes the
two ordered nontrivial factor pairs precisely when $p+q\le C$.
If $C\ge N+1$, it also includes the two public trivial pairs; their
contribution is subtracted explicitly. This gives a sharp threshold
interface for $p+q$, with polynomial acquisition of each supplied real
frequency entry. It does not acquire the average over all frequencies.

The positive diagonal strip has exactly

$$
 \sum_{s=\max(2,C_0+1)}^{C_1}(s-1)
$$

lattice points. Thus a narrow supplied sum window can have much less
area than its containing square. Locating a useful window or acquiring
its target Fourier coefficient still needs a paid argument; a small
list of such windows covering the unknown factor sum is not supplied
by the present theorem.

## 5. Weighted triangles with the residue cost retained

There is a further acquired family when its numerical residue count is
paid. Let $a,b>0$ be coprime integers, set $L_0=2ab$, and compute

$$
 \rho\equiv-1\pmod{2a},\qquad \rho\equiv1\pmod{2b}
$$

by extended gcd. These compatible congruences give a unique residue
modulo $L_0$, with $\rho^2\equiv1\pmod{L_0}$.
For $C\ge0$ define

$$
 z_u=\chi_{4abM}(\tau u^2),\qquad
 S_r=\sum_{\substack{0\le u\le C\\u\equiv r\ (L_0)}}z_u,\qquad
 F_\sigma=\sum_{r=0}^{L_0-1}S_r\overline{S_{\sigma r}},
 \quad \sigma\in\{\rho,-\rho\},
 \qquad
 Z=\sum_{k=0}^{\lfloor C/L_0\rfloor}\chi_M(\tau abk^2).
$$

The subscripts on $S$ are reduced modulo $L_0$. Both $F_\sigma$ are
real: each involution $r\mapsto\sigma r$ exchanges conjugate terms.
The exact weighted-triangle identities are

$$
 \Re\sum_{\substack{P,Q\ge0\\aP+bQ\le C}}\chi_M(\tau PQ)
 =\frac{F_\rho+F_{-\rho}+\lfloor C/a\rfloor+\lfloor C/b\rfloor+2}{2}
   -\Re Z,
$$

$$
 \Re\sum_{\substack{P,Q\ge1\\aP+bQ\le C}}\chi_M(\tau PQ)
 =\frac{F_\rho+F_{-\rho}-\lfloor C/a\rfloor-\lfloor C/b\rfloor}{2}
   -\Re Z.
$$

For the proof, set $u=aP+bQ$, $v=aP-bQ$. The exact lattice condition
is $v\equiv\rho u\pmod{L_0}$ and the phase is $z_u\overline{z_v}$.
For $v\ge0$ and $v\le0$, respectively, the two nonnegative triangular
domains have relations $v\equiv\rho u$ and $-v\equiv-\rho u$.
Their Hermitian completions give $(F_\sigma+D_\sigma)/2$, where
$D_\rho=\lfloor C/a\rfloor+1$ and
$D_{-\rho}=\lfloor C/b\rfloor+1$.
Indeed,
$\gcd(L_0,1-\rho)=2b$ and $\gcd(L_0,1+\rho)=2a$.
The common $v=0$ boundary has $u=L_0k$ and contributes $Z$, which
must be subtracted once. Removing the two coordinate axes gives the
positive formula. When $a=b=1$ these formulas reduce to Section 3.

Acquire all $L_0$ progression sums $S_r$ and the one sum $Z$ by
Section 1, now substituting $u=r+L_0k$. Then perform the displayed
finite pairings. This costs
$O(ab)\,\mathrm{poly}(L+b_{\rm prec})$ bit work, with $L$ the total
binary input length and $b_{\rm prec}$ the requested accuracy.
The additional guard bits are
$O(\log(ab+1)+\log(C+2))$. Thus fixed or polynomially bounded $ab$
gives a polynomial algorithm; a binary description of a large $ab$
alone does not. Noncoprime positive weights first divide by their
known gcd and replace $C$ by the corresponding floor.

The product support is bounded by $\lfloor C^2/(4ab)\rfloor$.
Section 4's cosine projection is valid with
$M>N+\lfloor C^2/(4ab)\rfloor$.
For $N=pq$ with distinct primes, subtract the known trivial indicators
$[a+bN\le C]+[aN+b\le C]$ from that coefficient.
The resulting threshold detects the two proper ordered pairs.
If these threshold coefficients were acquired, binary search up to
$(a+b)N$ would find $\min(ap+bq,aq+bp)$ in
$O(\log N+\log a+\log b)$ queries. At that value $C$, the discriminant
$C^2-4abN$ is a square; the roots of
$aX^2-CX+bN=0$ include the associated proper factor. Testing both
rational-root candidates by exact division handles orientation and
integrality. The present construction prices the entries, not these
threshold coefficients.

## 6. Scope of translation and further polygon masks

The diamond formula already permits arbitrary affine phases. The
triangle identity uses its unshifted symmetric domain and its pure
product phase. Translating the triangle by $(A,B)$ changes that phase
to $\tau ij+\tau B i+\tau A j+\tau AB$. The Hermitian completion
above does not generally survive these extra terms, even when $A=B$.
One can compensate them if the requested phase itself allows that
compensation, but this changes the original multiplication query.

Likewise, a general integer shear gives a quadratic phase over a
rectangle, whose mixed term need not separate under the same sharp
mask. Neither Hiary's one-dimensional theorem nor the existing
[bilinear rectangle constructor](bounded-bilinear-character-acquisition.md)
alone proves a polynomial algorithm for that joint problem. The
positive results here are the full complex diamond, the real
unshifted triangle/strip, and the weighted triangle with its numerical
residue cost retained, all under their explicit precision and domain
conditions.
