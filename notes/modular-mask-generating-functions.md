# Compact modular masks: exact evaluation and randomized identity tests

A modular-affine interval mask can be evaluated as a generating polynomial
in polynomial work without expanding its possibly exponential number of
ordinary interval bands. A Euclidean recurrence supplies a short rational
expression. A two-variable perturbation handles every removable
denominator zero using only a polynomial number of series coefficients.
The evaluations are exact; the later zero/dependency tests are randomized.

This is an ordinary derivation and proposed algorithm. No implementation
or numerical run is reported here. It does not evaluate an arbitrary
inverse-kernel rectangle.

## 1. A weighted Euclidean recurrence

For nonnegative integer parameters, with $m>0$, define

$$
 G(n,m,a,b;X,Y)=\sum_{i=0}^{n-1}X^iY^{\lfloor(ai+b)/m\rfloor}.
$$

It is a polynomial in two independent weights. First write
$a=qm+a_0$ and $b=rm+b_0$, where $0\le a_0,b_0<m$. Then

$$
 G(n,m,a,b;X,Y)
 =Y^rG(n,m,a_0,b_0;XY^q,Y).
$$

The case $n=0$ is zero. If $a_0=0$, the remaining sum is the geometric
polynomial $1+X+\cdots+X^{n-1}$. Now assume $0<a<m$ and $0\le b<m$,
and set

$$
 H=\left\lfloor\frac{a(n-1)+b}{m}\right\rfloor.
$$

For $0\le j<H$, the first index with
$\lfloor(ai+b)/m\rfloor\ge j+1$ is

$$
 i_j=\left\lceil\frac{m(j+1)-b}{a}\right\rceil
     =\left\lfloor\frac{mj+m-b+a-1}{a}\right\rfloor.
$$

Using $Y^h=1+(Y-1)\sum_{j<h}Y^j$ and summing each suffix
$\sum_{i=i_j}^{n-1}X^i$ gives the exact polynomial identity

$$
 (1-X)G(n,m,a,b;X,Y)
 =1-X^nY^H+(Y-1)G(H,a,m,m-b+a-1;Y,X).
$$

Thus the next modulus is $a$, followed by the usual quotient extraction.
The modulus sequence is Euclidean. For $O(k)$-bit initial parameters
bounded by a constant multiple of $2^k$, it has $O(k)$ calls. Lengths
decrease: $H<n$ in the normalized case. Every integer parameter and
quotient retains $O(k)$ bits. There is one recursive child, not a
branching expansion.

Use the geometric rational form $(1-X^n)/(1-X)$ at a nonempty base.
Together with the displayed recurrence this constructs an explicit pair
$\mathcal A(X,Y),\mathcal B(X,Y)$ satisfying
$G=\mathcal A/\mathcal B$ as a rational-function identity. Its denominator
is a product of $O(k)$ factors. Neither this construction nor its evaluation
needs the expanded numerator or denominator polynomials.

## 2. Exact evaluation at denominator zeros

Every denominator factor has the form $1-X^pY^q$, where $(p,q)$ is a
row of the accumulated weight-change matrix. Quotient extraction changes
weights by $(X,Y)\mapsto(XY^j,Y)$ and reciprocity swaps them. Both
integer matrices are unimodular. Hence each row $(p,q)$ is primitive;
in particular its coordinates are not both even.

These exponent vectors need not be expanded by the evaluator. If retained
for a certificate, a coarse bound suffices: there are $O(k)$ matrices,
each with $O(k)$-bit entries, so the product entries have $O(k^2)$ bits.
The recursively used quotients themselves still have $O(k)$ bits.

There is a cheaper ordinary evaluation path when the encountered nonbase
denominators are nonzero: substitute field weights directly into the
recurrence, retaining numerator/denominator pairs rather than performing
a field inversion at each frame. Its $O(k)$ frames and $O(k)$-bit binary
powers use $O(k^2)$ field operations and one final inversion. A geometric
base at $X=1$ is evaluated directly
as the field image of $n$, rather than divided by zero. For a full modular
pullback, the transformed first-weight exponents are signed Euclidean
remainders until that base. For the $G$ call used in Section 4, initial
weights $(1,t)$ are first changed by quotient extraction to $(t^q,t)$
with $q\ge1$; subsequent nonbase exponents are positive. Thus these uses
do not force a nonbase zero denominator as a rational function of $t$.
Special field points can still make a nonbase denominator vanish. The
following fallback handles those points exactly, and its cost includes
any abandoned ordinary evaluation. No nonsingularity probability is
needed for the worst-case polynomial bound or the sampling laws below.

Let $\mathbb F$ be a characteristic-two field with at least four elements.
Fix $\lambda\notin\{0,1\}$. To evaluate at any nonzero weights $X_0,Y_0$,
make the formal substitution

$$
 X=X_0(1+z),\qquad Y=Y_0(1+\lambda z).
$$

If a denominator factor vanishes at $z=0$, its linear coefficient is
$p+\lambda q$, with $p,q$ reduced modulo two. It is one of
$1,\lambda,1+\lambda$, hence nonzero. Every vanishing denominator factor
therefore has order exactly one. If there are $L$ denominator factors,
the complete denominator has order $h\le L=O(k)$.

Compute the rational pair recursively in the truncated polynomial ring
$\mathbb F[z]/(z^{L+1})$, using multiplication, addition and binary
powering. No division by a series with zero constant coefficient occurs.
If

$$
 \mathcal B(z)=b_hz^h+\cdots,\qquad b_h\ne0,
$$

the exact answer is

$$
                         G(X_0,Y_0)=a_h/b_h.
$$

Here $a_h$ is the numerator's coefficient **at the denominator's order**,
and may be zero. It is not necessarily the numerator's first nonzero
coefficient. The lower numerator coefficients vanish because the original
$G$ is a polynomial, so its substituted series is regular. This proves
exact evaluation even when many denominators vanish, including $X_0=1$
or $Y_0=1$.

Acquire the integer recursion chain first to know $L$. Each binary
power uses $O(k)$ truncated multiplications; each naive multiplication
uses $O(k^2)$ field operations; and there are $O(k)$ frames. A conservative
bound is $O(k^4)$ field operations, with $O(k^2)$ retained field elements
for the frames and truncated pairs. This is a proposed straight-line
evaluation algorithm, not an uncharged rational-function oracle.

## 3. Full modular interval masks

For an odd unit $c$ modulo $M=2^k$, a target interval $[L,U)$ and
$d=c^{-1}\pmod M$, put $b=dL\pmod M$ and $n=U-L$. The generating
polynomial of its inverse image is exactly

$$
 \sum_{j=L}^{U-1}t^{dj\bmod M}
 =t^bG(n,M,d,b;t^d,t^{-M}).
$$

For an odd-only target interval, take its first odd point, its number
of odd points, and use slope $2d$ instead. An affine offset is handled
by subtracting it before multiplying the initial target point by $d$.
For $t\ne0$ all weights are nonzero, so Section 2 applies. At $t=0$
the value is just membership of residue zero, obtained directly.

An ordinary interval union can be evaluated piece by piece with all
piece work charged. More importantly, a single compact descriptor such
as $[3^h x\bmod M\in I]$ stays a single descriptor, even if its ordinary
interval expansion has $3^h$ bands. Acquiring the modular multiplier
and any canonical input pieces remains part of the work.

## 4. Restricted source domains without band expansion

Restrictions needed by half-domain and reflection formulas also admit
exact polynomial evaluation. Define the weighted integer-floor sum

$$
 W(n,m,a,b;t)=\sum_{i<n}t^i\left\lfloor\frac{ai+b}{m}\right\rfloor,
$$

where integer coefficients are mapped into the field. Quotient extraction
gives

$$
 W=q\sum_{i<n}i t^i+r\sum_{i<n}t^i+W(n,m,a_0,b_0;t).
$$

For normalized $0<a<m$, the same suffix argument yields

$$
 (1-t)W(n,m,a,b;t)
 =G(H,a,m,m-b+a-1;1,t)-Ht^n.
$$

First handle $n=0$ as zero. For nonempty length and $t\ne0,1$, evaluate
this $G$ exactly by Section 2 and divide by $1-t$. At $t=0$, use the
constant coefficient $\lfloor b/m\rfloor$.
At $t=1$, use the integer Euclidean floor-sum recurrence: after quotient
extraction its normalized part is

$$
 nH-W(H,a,m,m-b+a-1;1).
$$

This computes the ordinary integer sum before mapping it into the field.
The two geometric sums in quotient extraction can be acquired by binary
concatenation of a block's length, power, ordinary sum and index-weighted
sum, including at zero and one. These are polynomial operations on the
supplied bit lengths.

For $0\le L_1\le U_1\le m$ and any integer $z$, the integer identity

$$
 [L_1\le z\bmod m<U_1]
 =\left\lfloor\frac{z+m-L_1}{m}\right\rfloor
  -\left\lfloor\frac{z+m-U_1}{m}\right\rfloor
$$

reduces a restricted modular mask to two such sums. In particular,

$$
 \sum_{x=L_0}^{U_0-1}t^x
       [L_1\le(ax+b)\bmod m<U_1]
$$

equals $t^{L_0}$ times two $W$ evaluations with length $U_0-L_0$,
slope $a$, and offsets $aL_0+b+m-L_1$ and $aL_0+b+m-U_1$.
Normalize the slope and shifted intercept modulo $m$ first if desired;
the indicator is unchanged. Zero-width intervals are handled directly.
This construction does not require $a$ to be a unit.

Reflection of the index domain $[0,P)$ sends $x$ to $P-1-x$.
It reflects the source interval and replaces the affine coefficients by
$(-a,a(P-1)+b)$, followed by modular normalization. Thus reflected and
half-restricted masks keep a constant-size descriptor. The domain size
and the modulus in a descriptor may differ; both bit lengths must be
included in the parameter bound.

## 5. Acquiring a shared mask basis with one random field point

Let $f_1,\ldots,f_R$ be a fixed, publicly acquired family on
$\{0,\ldots,M-1\}$, and set

$$
 F_i(T)=\sum_{x<M}f_i(x)T^x\in\mathbb F_2[T].
$$

Pointwise binary dependencies of the masks are exactly polynomial
dependencies of these $F_i$. Evaluate all of them exactly at one uniform
$t\in\mathbb F_{2^d}$ and expand the values into $d$ binary coordinates.
Every true dependency is preserved. Each nonzero binary combination is
a nonzero polynomial of degree at most $M-1$, so it vanishes at at most
$M-1$ field points. A union bound gives

$$
 \Pr(\text{any false dependency})
 \le\frac{(2^R-1)(M-1)}{2^d}<2^{R+k-d}.
$$

Thus $d\ge k+R+\lambda$ gives the advertised error bound
$2^{-\lambda}$. There is no denominator rejection or conditioning in
this law: the evaluator handles every field point exactly. Binary
elimination on the sampled columns acquires candidate shared-basis
coordinates in polynomial work. A zero sampled combination is still
probabilistic evidence, not an exact pointwise identity certificate.

The family must be fixed before this field point is drawn. For adaptive
families, use fresh independent evaluation points after each new family
has been acquired, with an explicit total error allocation. An earlier
sample may not be reused against a family selected using that sample's
answers without a separate argument.

An explicit suitable field can also be acquired without finding a
primitive element. Require dimension at least two for the nonbinary
perturbation element: round $\max(2,d)$ up to a power of two
$D<2\max(2,d)$. Start with
$\mathbb F_2$ and an element of absolute trace one. Given a trace-one
element $u$ in $\mathbb F_{2^e}$, adjoining
$\theta^2+\theta=u$ gives its quadratic field extension: the image of
$x^2+x$ is exactly the trace-zero subspace, by its two-element kernel
and the trace identity. The element $u\theta$ has absolute trace one
in the extension, so the construction repeats. This supplies a fixed
nonbinary $\lambda$ as well. The full construction, field arithmetic,
uniform random bits and binary basis work are charged.

For completeness, in one tower extension $\theta^2=\theta+u$,

$$
 (a+b\theta)(c+d\theta)
 =ac+u\,bd+\bigl((a+b)(c+d)+ac\bigr)\theta.
$$

The four base-field products are $ac$, $bd$, $(a+b)(c+d)$ and $u\,bd$.
Therefore the multiplication recurrence is
$T(D)=4T(D/2)+O(D)$, giving $O(D^2)$ bit work. Inversion by binary
powering to $2^D-2$ uses $O(D)$ such operations, giving the conservative
$O(D^3)$ bound. The ordinary path defers its inversion until completion;
an abandoned path has performed none. The series fallback also divides
only the final two leading coefficients. Initial nonzero weights and the
restricted-mask formula require only a constant number of additional
inversions per descriptor.

With naive field multiplication $O(D^2)$ and conservative inversion
$O(D^3)$, one descriptor has the safe bit-work bound
$O(k^4D^2+D^3)$, plus its integer acquisition. For $R$ constant-size
descriptors add these costs and $O(DR^2)$ binary elimination work.
These deliberately coarse bounds are polynomial in the supplied bit
lengths; no large numerical performance is asserted.

## 6. A cheaper direct weighted-reflection test

The whole-output shortcut in
[whole-mask-low-rank-readout.md](whole-mask-low-rank-readout.md) does not
always need a shared basis. For output $o$, let
$Q_o(x,y)=\sum_i\alpha_{o,i}1_{U_i}(x)1_{V_i}(y)$ on a common index
domain $[0,P)$, and let $\tau$ be its reflection. Its symmetrized
reflection defect has generating polynomial

$$
 H_o(T,S)=\sum_i\alpha_{o,i}\bigl(
 F_{U_i}(T)F_{V_i}(S)+F_{V_i}(T)F_{U_i}(S)
 +F_{\tau U_i}(T)F_{\tau V_i}(S)
 +F_{\tau V_i}(T)F_{\tau U_i}(S)\bigr).
$$

The exact weighted-reflection hypothesis is equivalent to $H_o=0$ as
a polynomial. Its degree in each variable is below $P$, hence its total
degree is at most $2(P-1)$. At two independent uniform field points
$t,s$, a nonzero $H_o$ vanishes with probability at most
$2(P-1)/|\mathbb F|$. This follows by viewing it as a polynomial in
$S$: the leading coefficient fails at at most its degree in $T$ points,
and otherwise the polynomial has at most its degree in $S$ roots.
For $q$ fixed outputs the false-zero probability is at most

$$
                         \frac{2q(P-1)}{|\mathbb F|}.
$$

There is no $2^R$ factor and no sampled mask basis is needed for this
sufficient test. All mask evaluations use the exact compact methods
above; output coefficients remain separate. A nonzero evaluation is an
exact certificate that the hypothesis fails. A zero evaluation is a
Monte Carlo acceptance of that hypothesis. On an actual zero defect the
root formula is exact, and the at-most-eight root memberships are directly
testable in the compact affine descriptors with polynomial bit work.

This route removes an interval-band acquisition obstacle. It neither
forces the reflection defect to vanish nor evaluates the lower-width
obligations created by half-domain splitting for free. Nor does random
zero testing supply the exact intermediate certificates required by the
existing deterministic compilers. A factorization wrapper can return only
a directly verified proper divisor, but an expected polynomial restart
bound still needs a separately proved probability of completing the
required visited-query path within its charged work cap.
