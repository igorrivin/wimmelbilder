# Two acquired unramified classes in one real cubic field

For every distinct-odd-prime semiprime $N$, there is a source-or-factor
algorithm with complete expected bit work polynomial in
$n=\mathrm{bitlength}(N)$. Its source branch acquires one irreducible
cubic field with exactly one real embedding, two explicit norm-one,
totally positive elements whose quadratic extensions are everywhere
unramified, and a legal common public specialization of those elements
to the two original saved square images.

The construction retains all sixteen private root choices from the
[short prime cluster](short-prime-cluster-source.md). Three exact
global square tests compute its entire useful binary kernel.
Conditional on a returned kernel of dimension $r$, its basis
readouts factor $N$ with probability exactly $1-2^{-r}$.

The polynomial source acquisition and complete reader are proved
below. A positive lower bound for the source-specific probability
of a nonzero global kernel is NOT proved. The elements have even
finite valuations but need not be global units; the cubic unit
rank therefore does not force the missing kernel.

## 1. The actual clustered input and a simple-root gate

Use the same-modulo-eight mode of the frozen cluster source, with

$$
 H=512n^2,\qquad
 v,u_1=v+\delta_1,u_2=v+\delta_2\in(N/2,N)
$$

three distinct known primes, and

$$
 0\lt\delta_1,\delta_2\le H,\qquad
 \delta_1\ne\delta_2,\qquad
                      \delta_1\equiv\delta_2\equiv0\pmod8.
$$

It supplies private roots
$h_i^2=R_i=u_i/v\bmod N$ which, conditional on the full public
source transcript, are uniform on their complete Cartesian product
of sixteen choices. Its finite fallback and polynomial trial division
already handle small inputs and factors, and ensure $N\ge2^{200}$
and $p,q>H$ on the continuing branch. Hence all nonzero node
differences are known $N$-units.

Put

$$
 g=-v,\qquad L(X)=X(X-\delta_1)(X-\delta_2)
              =X^3-s_1X^2+s_2X,
$$

$$
                  s_1=\delta_1+\delta_2,\qquad
                  s_2=\delta_1\delta_2.
$$

The public residue $L(g)=-vu_1u_2$ is a unit.
Compute $\gcd(L'(g),N)$. A proper nontrivial gcd returns a factor.
A whole-modulus gcd rejects the cluster and restarts with a fresh
cluster proposal. A unit gcd passes.

This extra rejection is polynomially paid. Fix an ordered pair of
offsets in a raw conic proposal. A whole-modulus derivative failure
on an accepted cluster requires

$$
                       3v^2+2s_1v+s_2=0\pmod N.
                                                               \qquad(1)
$$

There are at most two roots modulo each unknown prime $p,q$,
since $p,q>H>3$. Thus there are at most four residues $v\bmod N$.
For a fixed eligible $v$ and offsets, at most sixteen private
conic parameters produce the root pairs, by the exact inverse
chart in the cluster theorem. The conditional raw bad mass is
therefore at most $64/N$, and so is its average over the offsets.

The unfiltered raw cluster probability is at least
$1/(49152n^3)$. Deleting the whole-modulus failures leaves raw
source-or-factor probability at least

$$
              \frac1{49152n^3}-\frac{64}{N}
                          \ge\frac1{98304n^3}.         \qquad(2)
$$

A proper derivative gcd can preempt a counted cluster, so (2)
is not asserted as a pure field-output probability after such
factor exits.
The last inequality holds in the existing $N\ge2^{200}$ range:
$N\ge2^{n-1}$ and $2^{n-1}/n^3$ is increasing for $n\ge201$,
with its initial value already larger than $2^{24}$.
Earlier proper gcd exits only improve the source-or-factor rate.
Equivalently, one may call the completed cluster source and
apply this outer gate; its conditional whole-modulus rejection
probability is at most $(64/N)\,49152n^3$.

The derivative gate uses only public data, so every surviving
cluster still has all sixteen equally weighted private roots.

## 2. Two public primes with fully paid acquisition

Choose $\ell$ to be the first prime strictly greater than

$$
                         A_0=\max(100,2H^2).
$$

Bertrand's theorem places it below $2A_0$. The entire search is
polynomial in $n$, since these candidates have numerical size
$O(H^2)=\mathrm{poly}(n)$; even trial-division primality tests
suffice. Compute $\gcd(\ell,N)$. A nontrivial result is a proper
factor because $\ell$ is prime and $N$ is composite.

On the continuing branch $\ell\nmid N$, and all finite-field
nondegeneracy gates below are automatic:

$$
 \ell\nmid6\delta_1\delta_2(\delta_1-\delta_2)
                      (\delta_1^2-\delta_1\delta_2+\delta_2^2).
                                                               \qquad(3)
$$

Indeed each nonconstant factor has absolute value at most $H^2$,
and the last factor is a positive integer.

Now set

$$
                         B_0=4\ell N(H+1)^3.
$$

Sample a known prime $b$ in $(B_0,2B_0)$ by independent uniform
integer proposals and exact primality tests. The explicit dyadic
prime-counting estimate used in the cluster source, from
[Rosser--Schoenfeld](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf),
gives $O(\log B_0)$ proposals in expectation. The returned prime
is exactly uniform in that interval. Its bit length is
$n+O(\log(n+1))$, so this is polynomial complete mean work.
No rejected composite is factored.

The acquired prime satisfies

$$
 b>2\ell N,\qquad b>N,\ell,H,\qquad
 b>\delta_1\delta_2|\delta_1-\delta_2|.                 \qquad(4)
$$

In particular it is coprime to $N$ and all node differences.
The prime $b$ is fixed BEFORE the following irreducibility trials.
Its known prime factorization is an actual output of the primality
sampler, not a factorization oracle call.

## 3. A constant-rate irreducible cubic shift

The following finite-field count supplies the actual admission rate.
Over $\mathbb F_\ell$, consider the monic cubic shifts $L+c$.
For distinct $x,y$,

$$
 L(x)=L(y)
 \quad\Longleftrightarrow\quad
 x^2+xy+y^2-s_1(x+y)+s_2=0.                           \qquad(5)
$$

Homogenize the quadratic on the right. Its symmetric matrix has
determinant $(3s_2-s_1^2)/4$, which is nonzero by (3).
It is a nonsingular projective conic with the rational point
$(0:\delta_1:1)$, so it has exactly $\ell+1$ projective points.
Projection from that point gives a direct proof: the $\ell+1$
rational lines correspond to their second intersections, with
the tangent representing the base point.

At most two conic points are at infinity. At most two affine
points are on the diagonal $x=y$, since the diagonal equation
is $3x^2-2s_1x+s_2=0$. Therefore the number $T$ of ordered
distinct collisions of $L$ is at least $\ell-3$.

Let $n_j$ count the values whose $L$-fiber has exactly $j$
distinct rational points, for $0\le j\le3$. Counting values,
points and ordered collisions gives

$$
 \sum_jn_j=\ell,\qquad
 \sum_jj n_j=\ell,\qquad T=2n_2+6n_3.
$$

The first two identities give $n_0=n_2+2n_3$, so

$$
                  n_0\ge T/3\ge(\ell-3)/3.            \qquad(6)
$$

A cubic has no rational root exactly when it is irreducible.
Thus at least $(\ell-3)/3$ shifts are irreducible. None is
the shift $c=0$, because $L$ itself has the three distinct
rational roots $0,\delta_1,\delta_2$.

Acquire the unique ODD representative $a_{\mathrm{odd}}\in[1,2N)$
of the unit residue

$$
                   -b^2L(g)^{-1}\pmod N.
$$

This representative exists because $N$ is odd. Draw
$j\in\{0,\ldots,\ell-1\}$ uniformly and put

$$
                       a=a_{\mathrm{odd}}+2Nj.
                                                               \qquad(7)
$$

Every candidate is positive and odd, is an $N$-unit, satisfies
$aL(g)=-b^2\bmod N$, and is smaller than $2\ell N$.
Since $\ell\nmid2N$, these candidates are EXACTLY uniform
modulo $\ell$. Reject if $\ell\mid a$; otherwise test

$$
                          F(X)=b^2+aL(X)
                                                               \qquad(8)
$$

for irreducibility modulo $\ell$. Dividing by $a$ gives the
monic shift $L+b^2/a$. For the fixed nonzero $b\bmod\ell$,
$a\mapsto b^2/a$ is a bijection of $\mathbb F_\ell^\times$.
Consequently the actual raw success probability per $j$ is
at least

$$
                     \frac{\ell-3}{3\ell}\ge\frac14.
                                                               \qquad(9)
$$

Every trial has polynomial work. In degree three the test can
even scan all $\ell$ possible roots, since $\ell$ has polynomial
numerical size. One may instead scan all $\ell$ values of $j$
deterministically; (6) guarantees that some candidate works.
The random version has at most four trials in expectation.

Because $b>a$ and $b$ is prime, $\gcd(a,b)=1$. Thus $F$ is
primitive, and its degree-three irreducible reduction proves its
irreducibility over $\mathbb Q$. No factorization of $a$, a
polynomial value or a discriminant occurs.

## 4. The real cubic and its two literal seed incidences

Let $K=\mathbb Q(\alpha)$, with $F(\alpha)=0$. The preceding
construction gives

$$
 F(g)=0\pmod N,\qquad F'(g)=aL'(g)\in(\mathbb Z/N)^\times.
                                                               \qquad(10)
$$

For every allowed $a$, (4) gives $b^2>aH^3$.
On $[0,H]$, $|L(x)|\le H^3$, so $F(x)>0$.
For $x>H$, $L(x)>0$ and $F(x)>0$.
For $x\lt 0$,

$$
                    L'(x)=3x^2-2s_1x+s_2>0.
$$

The polynomial $F$ increases there from minus infinity to
$F(0)=b^2>0$. It has exactly one real root, which is negative.
Thus $K$ has one real embedding and one complex pair.

Define the actual nonzero field elements

$$
          \gamma_i=\frac{\alpha-\delta_i}{\alpha},
                       \qquad i=1,2.                 \qquad(11)
$$

Every atom $\alpha,\alpha-\delta_1,\alpha-\delta_2$ has
rational norm $-b^2/a$, by evaluating the cubic at its three
nodes. Therefore

$$
                     N_{K/\mathbb Q}(\gamma_i)=1.
$$

The unique real root is negative, so both numerator and
denominator of (11) are negative there. Both $\gamma_i$
are totally positive. Their common modular images are exactly

$$
                 \frac{g-\delta_i}{g}
                   =\frac{v+\delta_i}{v}=R_i\pmod N.
                                                               \qquad(12)
$$

All public coefficients and every new random choice depend
only on the acquired public cluster, not on a private root
choice. The entire sixteen-element conditional private law is
therefore retained.

## 5. Even valuations at every finite prime

Let $\mathfrak p$ be any prime of the maximal order of $K$,
with valuation $v_{\mathfrak p}$, and let its underlying
rational prime be $r$. The maximal order is used only in this
proof; it is not computed.

If $r\mid a$, then $r\nmid b$.
The element $\alpha$ cannot be integral at $\mathfrak p$,
because the equation

$$
             a\alpha(\alpha-\delta_1)(\alpha-\delta_2)=-b^2
                                                               \qquad(13)
$$

would otherwise have left side in $\mathfrak p$ and unit
right side. Hence $v_{\mathfrak p}(\alpha)\lt 0$.
Subtracting an integer does not change that negative valuation,
so all three atoms have the SAME valuation,

$$
             v_{\mathfrak p}(\alpha-\delta_i)
                =v_{\mathfrak p}(\alpha)
                =-v_{\mathfrak p}(a)/3.
$$

Their ratios have valuation zero.

If $r\nmid a$, then $\alpha$ is locally integral, since $F/a$
is monic over the local rational valuation ring.
If also $r\ne b$, equation (13) is a unit product of three
integral factors, so all atoms, and both ratios, are units.

It remains to consider the known rational prime $b$.
Here $a$ and all node differences are units by (4).
All atoms are integral and at most one can lie in
$\mathfrak p$, since the difference between any two atoms
is a $b$-unit. Equation (13) shows that its valuation,
if nonzero, is $2v_{\mathfrak p}(b)$.
Thus the valuations of either ratio are zero or
$\pm2v_{\mathfrak p}(b)$, in particular EVEN.
The distinct-root reduction $aL\bmod b$ also shows that
these primes are unramified and the nonzero atom valuation
is exactly two, but this sharper fact is not needed.

This proves even valuation at EVERY finite prime, including
primes above a divisor of $a$ and every written-order index
prime. No integer factorization or ideal decomposition was
used by the algorithm.

## 6. Dyadic and infinite splitting

Both $a$ and $b$ are odd. At a prime above two, the preceding
unit-product argument makes every atom a unit.
The offsets are divisible by eight, so

$$
                      \gamma_i=1-\delta_i/\alpha
                                 \in1+8\mathcal O_{K,\mathfrak p}.
                                                               \qquad(14)
$$

Such a unit is a square in the dyadic completion.
For example, the error at the proposed root one has valuation
at least $3v_{\mathfrak p}(2)$, strictly larger than twice
the derivative valuation $v_{\mathfrak p}(2)$; Hensel's
square-root criterion applies.

At every finite place of odd residue characteristic, a
quadratic extension obtained from an element of even valuation
is unramified or split. At the real place, total positivity
makes it split; complex places impose no obstruction.
Consequently each $K(\sqrt{\gamma_i})/K$, when nontrivial,
is everywhere unramified. The same holds for their product
class. Nothing here declares these classes globally trivial.

The ratios need not be global units: at a prime over $b$ their
valuations can be two or minus two. Thus the rank-one unit
group of this real cubic supplies no automatic relation
between them.

## 7. An actual monic presentation and legal root readout

The nonmonic source polynomial introduces no illegal residue
denominators. Define

$$
                       w=b^2/\alpha.
$$

It is an integral primitive generator with monic irreducible
polynomial

$$
 G(W)=W^3+a s_2W^2-a s_1b^2W+ab^4.                 \qquad(15)
$$

Indeed

$$
                  G(b^2/X)=\frac{b^4}{X^3}F(X),
$$

and $K=\mathbb Q(w)$ because $\alpha=b^2/w$.
Put $w_0=b^2/g\bmod N$. It is a public unit and

$$
 G(w_0)=0,\qquad
                G'(w_0)=-w_0aL'(g)\pmod N.            \qquad(16)
$$

Every factor on the right is a known $N$-unit by the gates.
Thus $w\mapsto w_0$ is a legal common specialization of the
written monic order $\mathbb Z[w]$, with the required derivative
inverse actually acquired.

For a binary label $e=(e_1,e_2)\in\mathbb F_2^2$, let

$$
           m=e_1+e_2,\qquad
           \gamma_e=\gamma_1^{e_1}\gamma_2^{e_2}.
$$

The exact denominator-clearing identities are

$$
 b^2\gamma_i=b^2-\delta_iw\in\mathbb Z[w],\qquad
 b^{2m}\gamma_e=
                 \prod_i(b^2-\delta_iw)^{e_i}\in\mathbb Z[w].
                                                               \qquad(17)
$$

If the global square test acquires $\beta_e^2=\gamma_e$,
then $\eta_e=b^m\beta_e$ is an algebraic integer:
its square is the integral element on the right of (17).
The trace-dual formula for the monogenic order gives

$$
             A_e(w)=G'(w)b^m\beta_e\in\mathbb Z[w].
                                                               \qquad(18)
$$

This includes all maximal-order index primes. To justify the
inclusion, $\eta_e$ times every element of $\mathbb Z[w]$ is
integral, so its rational trace is an integer; the trace dual
of $\mathbb Z[w]$ is $G'(w)^{-1}\mathbb Z[w]$.
The algorithm computes (18) by exact cubic arithmetic and
checks its integer coefficients. It computes no maximal order.

The legal PUBLIC root is therefore

$$
                    d_e=
                  \frac{A_e(w_0)}{b^mG'(w_0)}\pmod N,
 \qquad
                    d_e^2=R_1^{e_1}R_2^{e_2}.
                                                               \qquad(19)
$$

The denominator is a certified unit. For an individual test,
$m=1$ and the integral scaling is $b\beta_e$.
For the product test $e=(1,1)$, $m=2$: it is
$b^2\beta_e$ that is certified integral, and the readout
denominator is $b^2G'(w_0)$. The weaker individual scaling
is not silently reused for the product test.

The chosen global root and all data in (18)--(19) are public
functions of the field construction. They do not use the saved
private roots.

## 8. Entire two-seed kernel and exact factoring probability

Test the three nonzero binary products

$$
                       \gamma_1,\quad\gamma_2,\quad
                                      \gamma_1\gamma_2
$$

for being global squares in the supplied cubic field.
Exact number-field polynomial factorization, applied to
$Y^2-\gamma$, supplies each root on a positive test in
polynomial bit work. This is also the fixed-degree instance
of the
[complete supplied-kernel reader](number-field-square-kernel.md).
No class-group or fundamental-unit calculation is required.

The positive labels form exactly the nonzero elements of

$$
 V=\{e\in\mathbb F_2^2:\gamma_e\in K^{\times2}\}.
$$

They determine its complete basis and dimension $r\in\{0,1,2\}$.
For every basis label use (19), and compare the public $d_e$
with the saved root

$$
                            H_e=h_1^{e_1}h_2^{e_2}.
$$

Return any proper factor from $\gcd(d_e-H_e,N)$.
Conditional on all public field and root-test data BEFORE
these private comparisons, the full sixteen-element fiber
law still holds.

For completeness, represent the two independent relative
CRT sign bits of the saved roots as a uniform vector
$s\in\mathbb F_2^2$. Failure of the comparison for a label
$e$ is one affine equation in $e\cdot s$: the quotient
$d_e/H_e$ has the same sign at $p$ and $q$.
The $r$ independent basis labels give $r$ independent affine
conditions. All comparisons fail with probability exactly
$2^{-r}$. Their joint success probability is therefore

$$
                              1-2^{-r}.               \qquad(20)
$$

For $r=1$ this is one half; for $r=2$ it is three quarters.
No private-fiber law is asserted after a failed private
comparison. An unsuccessful complete epoch discards its
private seeds before any fresh independent repetition.

## 9. Complete cost, the remaining rate and the degree gain

All prime coordinates, $a,b$, and coefficients of $F,G$ have
polynomial bit length in $n$; explicitly
$\log\ell=O(\log(n+1))$ and $\log b=n+O(\log(n+1))$.
The root, derivative and reciprocal-generator computations use
boundedly many exact modular or cubic operations. The source
acceptance rates (2) and (9), prime-sampling costs, derivative
rejections and every negative square test are included.
The complete source-or-factor and readout epoch has mean work
$\mu_N=\mathrm{poly}(n)$.

Let $\tau_N$ be the RAW probability that one complete fresh
epoch reaches a field with $r>0$, before the private comparisons.
Earlier factor exits only help. If $\tau_N>0$, (20) gives
per-epoch factor probability at least $\tau_N/2$, so fresh
complete repetitions have mean work at most

$$
                              2\mu_N/\tau_N.           \qquad(21)
$$

This accounts for work and success jointly; it does not assume
that a trial's cost is independent of its outcome.
No positive lower bound on $\tau_N$ is supplied. The separate
[admission audit](clustered-cubic-admission-bound.md) proves that this
actual prime-calibrated coefficient law has
$\tau_N\le\mathrm{poly}(n)N^{-1/3}$ at the selected prime scale.
That upper bound does not transfer to a different coefficient law.

Compared with the earlier
[degree-seven clustered construction](clustered-square-ideal-source.md),
this construction realizes the SAME two original relative-seed
incidences as everywhere-unramified classes in one cubic field
with a proved real signature. It also replaces an unfactored
calibration constant by the actually acquired known prime $b$.
The nonmonic leading coefficient is handled by the acquired
reciprocal monic presentation and explicit legal readout.

This is a source-degree improvement and a polynomial acquisition
theorem. It does not make the two ratios global units and does
not prove a rank-one-unit or odd-class-number admission law.
It makes no factorer-oracle call on $a$, a norm, a discriminant
or a calibration constant.

## 10. Algebraic formalization scope

The
[Lean companion](../formalization/Wimmelbilder/ClusteredCubicSource.lean)
proves the actual polynomial collision factorization, the
natural-number consequences of the two displayed fiber-count
balances, the reciprocal root identity, the formal derivative
identity and its literal inverse certificate, and the
$b^2$ denominator-clearing identity. These six finite algebra
claims use actual polynomial expressions and supplied inverses
over commutative rings.

The conic point count, source law, valuation and unramified
arguments, prime acquisition, trace-dual readout and complete
expected-work claims above are ordinary proofs. No
machine-checked analytic, valuation or runtime theorem is
asserted.

The [combined scope](clustered-cubic-formalization.md) records these
six target checks and the four checked gcd and cube-core statements
used in the admission audit.
