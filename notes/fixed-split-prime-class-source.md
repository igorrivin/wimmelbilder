# A paid class source with a fixed split prime

The [all-order class source](all-order-class-source.md) can select two
public multipliers so that the rational prime three splits in every
returned order. The resulting explicit proper ideal has norm three
and a class outside the subgroup of squares. No search for a small
split prime, conductor factorization or class-group computation is
needed.

The source still has polynomial expected preparation cost, guarded raw
admission at least $1/(163840n^4)$, and public coefficient bit length
$n/2+O(n/\log n)$. Its saved-class law retains probability ratio at most
two on each full public square-root fiber. These are source results;
no class-halving algorithm or canonical-residual hit rate is asserted.

The [mixed-power decoder](mixed-class-norm-relations.md) can use the
norms of all supplied classes $Y^eP_3^f$, including odd $f$. A
square-product relation with odd total $e$ constructs a public half
without factoring the norms; its useful-relation frequency remains
unproved.

## 1. The selected orders

Use the existing prelude: handle fewer than eight bits by trial
division, then primality, evenness, perfect powers and a gcd with three.
On the remaining branch, $n=\mathrm{bitlength}(N)\ge8$,
$\gcd(N,6)=1$, and $N$ is composite and not a perfect power. Put

$$
\nu_0=(5N)\bmod12,\qquad \nu_1=\nu_0+12.
$$

The actual possibilities are

| $N\bmod12$ | $\nu_0$ | $\nu_1$ |
|---:|---:|---:|
| $1$ | $5$ | $17$ |
| $5$ | $1$ | $13$ |
| $7$ | $11$ | $23$ |
| $11$ | $7$ | $19$ |

Each multiplier is one or a known prime, and at most 23. Test the two
individual gcds with $N$. A nontrivial gcd is a proper factor, since
these primes are smaller than $N$. On the hard branch both gcds are one.
There is no need to strip all primes up to 23.

For $i=0,1$ define

$$
M_i=\nu_iN,\qquad D_i=-4M_i,\qquad \Delta_i=4M_i.
$$

Both $M_i\equiv5\pmod{12}$, so $D_i$ is a valid negative order
discriminant and

$$
4N\le\Delta_i\le92N\lt2^{n+7}\le2^{2n}.
$$

The orders are $\mathcal O_i=\mathbb Z[\theta_i]$ with
$\theta_i^2=-M_i$. They need not be maximal.

## 2. The effective class-number bound survives unchanged

For the proof only, write $N=f^2N_0$ with $N_0$ squarefree. As
$\nu_i$ is squarefree and coprime to $N$, the fundamental discriminants
and conductors are

$$
d_i=-4\nu_iN_0,\qquad D_i=f^2d_i.
$$

Indeed $\nu_iN_0\equiv1\pmod4$, and $f$ is odd. The two fields and
their primitive quadratic characters are distinct, since
$\nu_0/\nu_1$ is not a rational square. None of these proof objects is
computed by the sampler.

[Tatuzawa's Theorem 1](https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf),
with the same $\epsilon=1/n$ for both characters, gives at least one
$L(1,\chi_{d_i})>1/(40n)$: only one character can be exceptional, and
$|d_i|^{1/n}\lt4$. The order class-number formula and the conductor
Euler product therefore give

$$
h(D_i)>
\frac{\sqrt{\Delta_i}}{160n^2}
$$

for at least one order. For completeness, if $r_f=\omega(f)$, then
$f\le\sqrt N$, so $r_f+1\le n$; listing its distinct primes increasingly
gives

$$
\prod_{\ell\mid f}\left(1-\frac{\chi_{d_i}(\ell)}{\ell}\right)
\ge\prod_{j=1}^{r_f}\frac j{j+1}
=\frac1{r_f+1}\ge\frac1n.
$$

The order and field have only the units $\{\pm1\}$. The algorithm never
identifies the good order or calls a factorer on $f$, $D_i$ or $N_0$.

## 3. The actual raw source and its normalizers

At every raw trial redraw $i$ fairly. For its chosen $\Delta$, take the
least power of two $Q=2^s\ge(100\Delta)^{20}$ and execute the
[proved arbitrary-order raw ideal proposal](quadratic-order-general-inputs.md#2-the-raw-class-source-is-unchanged).
It uses exact uniform factored integers, retains only primitive ideal
norms coprime to $D$, computes roots at their known primes, and reduces
the resulting proper class $I$. Every failed proposal is charged.
Numerical norms exceeding $N$ arrive already factored; they are not
integer-factorization calls.

The existing uniform lattice count gives raw class masses

$$
\mu_D(x)\ge
\frac1{2\sqrt\Delta(s+1)(1+\log\Delta)},\qquad
\frac{\max_x\mu_D(x)}{\min_x\mu_D(x)}\le2.
$$

The new bound $\Delta\lt2^{n+7}$ still gives
$s+1\le20n+282\le64n$ and $1+\log\Delta\le2n$ for $n\ge8$.
Thus the fair two-order mixture has unguarded raw success at least
$1/(81920n^4)$, exactly as before. Resampling the multiplier at every
raw trial is essential; repeated normalization in a fixed possibly
exceptional order is not used.

Retain the same computable public size guard. Write

$$
b_\Delta=\mathrm{bitlength}(\Delta),\qquad
k=\max\{1,\lfloor(\mathrm{bitlength}(b_\Delta)-1)/2\rfloor\},
\qquad K=2^k+\lfloor b_\Delta/k\rfloor,
$$

$$
H_n=160n^2,\qquad
J=64H_n(b_\Delta+1)12^K,\qquad S=\lceil\sqrt\Delta\rceil.
$$

Square and reduce the saved class, obtaining public
$F=(a_F,b_F,c_F)$. Retain it when $a_FJ\ge S$. The existing
arbitrary-order cusp count
$C_D(X)\le4X(1+\log X)6^{\omega(\Delta)}$ and
$|G_D[2]|\le2^{\omega(\Delta)+1}$ remove at most one quarter of the
good order's source mass. Consequently the complete guarded raw
admission is at least $1/(163840n^4)$.

Each raw trial has polynomial conditional mean work in $n$.
Summing over reached trials pays for all rejections and gives polynomial
mean preparation. Every returned public coefficient is bounded by
$\sqrt\Delta J$, with bit length $n/2+O(n/\log n)$. The earlier
actual child-size tests and finite fallback remain necessary if an
application recursively factors these coefficients.

## 4. An explicit proper ideal above three

For either returned order, $M\equiv2\pmod3$. Hence

$$
\mathfrak p_3=(3,1+\theta),\qquad
\overline{\mathfrak p}_3=(3,1-\theta)
$$

are the two distinct ideals of norm three: their quotient maps send
$\theta$ to $-1$ and $1$ respectively in $\mathbb F_3$.
Their product is $3\mathcal O_D$. Explicitly, dividing its generators
by three gives the ideal generated by
$3,1+\theta,1-\theta,(M+1)/3$, which contains both 3 and 2.
Thus these ideals are invertible and proper, without a maximal-order
assumption.

The normalized norm form of the basis $(3,1+\theta)$ is

$$
\frac{N(3X+(1+\theta)Y)}3
=3X^2+2XY+\frac{M+1}{3}Y^2.
$$

In this norm-form convention the chosen correction is represented by
$(3,2,(M+1)/3)$. A library using
$I(a,b)=(a,\theta-b/2)$ instead uses middle coefficient $-2$ for
this same ideal; the $+2$ form then represents its conjugate.
Fix either orientation consistently. All norm, order and nonsquare
statements below apply to both.

## 5. The nonsquare class, including nonmaximal orders

Here is a direct construction of the character $\chi_{-4}$ on the
proper class group. Write any primitive form of this discriminant as
$A X^2+2BXY+CY^2$, so $AC-B^2=M\equiv1\pmod4$.
At least one of $A,C$ is odd; swapping variables properly if needed
gives an odd leading coefficient $A$.

For any odd represented value $v=F(x,y)$,

$$
Av=(Ax+By)^2+My^2.
$$

The right side is odd, so its two coordinates have opposite parity,
and it is one modulo four. Thus $v\equiv A\pmod4$.
Every odd represented value has the same $(-1/v)$, so

$$
\psi([F])=(-1/A)
$$

is invariant under proper integral changes of variables. It is
multiplicative: composing odd-norm primitive invertible ideals gives
primitive norm $A_1A_2/g^2$ with $g$ odd, and an odd square is one
modulo four. This argument uses proper ideals and primitive forms,
not maximality. In particular $\psi$ is trivial on $G_D^2$.

The displayed norm-three form has $\psi=-1$, so
$P_3=[\mathfrak p_3]\notin G_D^2$. Equivalently,
$x^2+My^2=3z^2$ forces all three integers even by reduction modulo four.
Clearing denominators and dividing the common coordinate gcd therefore
excludes every nonzero rational point. A square ideal
class for $\mathfrak p_3$ would give an element of rational norm three,
contradicting this elementary norm obstruction.

## 6. Saved-root law and factor readout

Attaching $\mathfrak p_3$ is deterministic public work after the
discriminant is selected. It imposes no condition on the saved class.
The public size guard also depends only on $Y=I^2$. Thus the
unpreempted source retains its ratio-at-most-two law on every full
square-root fiber. Any verified half $R$ obtained using only public
data and independent coins leaves $IR^{-1}$ with that same ratio
bound on $G_D[2]$.

The arbitrary-order ambiguous-class partition theorem used by the
all-order source applies to $\nu N$. The extra known prime $\nu$ is
free to lie on either side and does not change
$\beta=2^{1-r}$, the uniform nonsplitting fraction for
$r=\omega(N)\ge2$. Hence

$$
\Pr(\text{proper factor of }N)\ge\frac{1-\beta}{1+\beta}\ge\frac13.
$$

The bad kernel classes include known multiplier and dyadic directions;
they must not all be counted as useful. For $\nu>1$ their four forms
are

$$
(1,0,\nu N),\quad
(2,2,(\nu N+1)/2),\quad
(\nu,0,N),\quad
(2\nu,2\nu,(N+\nu)/2).
$$

They are distinct canonical primitive forms for $n\ge8$ and generate
the nonsplitting subgroup. For $\nu=1$ the list duplicates, leaving
the identity and one nontrivial dyadic class. The equal-fiber partition theorem verifies
exhaustiveness; it also covers the unknown conductor prime powers.
Earlier proper-factor discoveries can preempt by coupling, rather
than deleting those paths and asserting an unchanged survival law.

## 7. What the fixed correction does and does not guarantee

The class order $h_3=\mathrm{ord}(P_3)$ is even and satisfies

$$
h_3>\log_3 M,\qquad
|\langle P_3^2\rangle|=h_3/2>\tfrac12\log_3M.
$$

Indeed $\mathfrak p_3^{h_3}=(\alpha)$ has norm $3^{h_3}$.
Its generator belongs to $\mathcal O_D$ and cannot be rational,
because three is unramified and the two prime ideals above it are
distinct. Write $\alpha=x+y\theta$ with $y\ne0$; then
$3^{h_3}=x^2+My^2\ge M$, with equality excluded by $3\nmid M$.
Evenness follows from $\psi(P_3)=-1$.

For a public square $Y=I^2$, the correction $YP_3^{-2k}$ has the known
saved half $IP_3^{-k}$ and keeps its original fiber law. This gives
a fixed, explicitly acquired correction prime and a long cyclic
orbit. It gives no upper bound on that orbit, no assertion that it
contains a prescribed class, and no separator-sign or useful-row
admission rate.

For an even exponent $e$ with $3^{2e}\le M$, the centered norm-$3^e$
representative of $P_3^e$ is already reduced and has square leading
coefficient. These are known squares of public corrections, not new
private root directions.

An already acquired unit root $d^2=a\pmod N$ also transports explicitly
to a represented value $R=au^2+buv+cv^2$, since the selected
discriminant $D=-4\nu N$ vanishes modulo $N$:

$$
r=\frac{2au+bv}{2d},\qquad r^2=R\pmod N.
$$

If $R$ has an acquired inverse, $rR^{-1}$ is the inverse of $r$.
These are polynomial unit-certified operations. The formula does not
acquire $d$, and the new norm-three correction supplies no additional
private square-root direction.

For a square of a publicly known reduced class $(A,B,C)$, ordinary
primitive Gauss duplication begins with leading coefficient
$(A/g)^2$, where $g=\gcd(A,B)$. Its root $A/g$ is therefore acquired.
First test $\gcd(A,N)$: since $0\lt A\le\sqrt{\Delta/3}\lt N$,
a nonunit gives a proper factor. On the unit branch both $g$ and
$A/g$ have acquired modular inverses.
Retaining the actual reduction matrix and using the displayed formula
acquires a root of the canonical leading norm. That norm is positive
and below $N$, so its gcd with $N$ either supplies an inverse or a
proper factor. Computing a public class power first, then duplicating
it, thus supplies an even-power helper in polynomial work in the bit
length of the exponent. It requires no expanded principal generator
and no factorization of the helper's trailing coefficient. These
helpers still need a useful relation; their mere acquisition supplies
no success-rate assertion.

## 8. Formal statements and verification

The [finite Lean companion](../formalization/Wimmelbilder/FixedSplitPrimeTwists.lean)
checks the actual multiplier menus, split-form discriminant identity
and modulo-four evenness implication.
[ClassRootTransport.lean](../formalization/Wimmelbilder/ClassRootTransport.lean)
checks the two literal root and inverse identities, with their unit
certificates explicit. These are five finite claims. The ideal,
character, source, analytic, private-law and orbit arguments above
remain ordinary proofs.

Both modules passed Lean 4.35.0 against all nine pinned dependencies,
without warnings or new dependency builds. The checked source and
target-log SHA-256 pairs are:

- `ClassRootTransport`: source
  `76d45cbd90d8165584f03bf73396973287f52abd8270ad5aa4acb435807e738c`,
  log `be4a39241b0df91f1146f0f813c67c92dfe3fb83154f71e754747aed58443239`.
- `FixedSplitPrimeTwists`: source
  `ecff0d39b0f532d9460f9a2cb94bf3736425a94ccbbc3c4baa369dd6aba55d54`,
  log `7566638ed3d4ad53882ffa8ecfce064f471af7e0adf3efe12268b22d444a71d8`.

The axiom reports contain only subsets of the standard `propext`,
`Classical.choice` and `Quot.sound`. The source sampler, class-power
algorithm and their costs are ordinary proofs above, not consequences
silently attributed to these five finite identities.

The 384-module registry and umbrella also passed with all nine pins
verified, reusing the checked targets. The umbrella log SHA-256 is
`e5d89ef1714ab675834b2933b7859ad456c78ce592ecaa20694f2531775f509c`.
