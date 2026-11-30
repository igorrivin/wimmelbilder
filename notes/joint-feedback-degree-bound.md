# Joint square feedback: a degree bound and an elliptic iteration

Public square corrections can depend jointly on three saved images
without changing their complete private root fibers. The independent
output-coordinate argument for the
[four-point source](four-prime-anchor-points.md) does not automatically
apply to such feedback. There is, however, a direct bound on the
original input variables: a fixed rational feedback map of polynomial
degree still produces a bounded odd relation with probability at most
$\mathrm{poly}(\log N)/N$. This also holds for the actual capped
prime-batch source, with its selection cost included.

The degree condition matters. An explicit elliptic-tripling update
below is a joint square correction with a short arithmetic circuit.
Its iterations have an exact finite-group law for fresh uniform
square inputs after conditioning on the invariant differences. They
remove precisely the corresponding primary part of a point order;
no useful frequency for that event is proved here.

## 1. The source, corrections and successful gates

Let $N=pq$ for distinct odd primes and let $\mathrm{QR}_N$ denote
the squares of units. First take three independent uniform inputs
$X_1,X_2,X_3\in\mathrm{QR}_N$, each with an independent saved
root uniform on its complete four-element fiber. They can be
acquired by uniform unit sampling and squaring, with raw nonunit
gcd exits charged separately.

Fix integer polynomials $P_i,Q_i$ in these three variables, with
total degrees at most $D\ge0$. Their coefficients may depend on
$N$, public history preceding this input tuple, and independent
public coins fixed before the tuple. They may not be chosen by an
unbounded input-dependent menu and then called one fixed map.
On the branch where all evaluated $P_i,Q_i$ are units, form

$$
 z_i(X)=P_i(X)Q_i(X)^{-1},\qquad
 Y_i=X_i z_i(X)^2,\qquad w_i=h_i z_i(X).
$$

All three corrections may use all three input coordinates. The
unit gates are acquired by actual gcds and inverses. Further public
acceptance tests may reject any subset of this branch. They cannot
increase its unconditioned admission probability; conditioning on
such a rejection event would require its own paid normalization.

For every fixed successful public transcript, multiplication by the
three unit corrections is a product of bijections on the three
root fibers. Thus the $w_i$ retain all $4^3$ choices with equal
mass, despite the dependence among the public $Y_i$. This private
statement also holds for arbitrary public feedback or selection;
the degree restriction below concerns its acquisition probability.

## 2. The relation polynomial is actually nonzero

Fix an integer vector $e\ne0$ with $|e_i|\le E$, where $E\ge1$,
and with at least one odd coordinate. Put
$a_i=\max(e_i,0)$ and $b_i=\max(-e_i,0)$. On the unit branch,
the relation $\prod_iY_i^{e_i}=1$ is exactly the vanishing of

$$
 F_e(X)=
 \prod_{i=1}^3 X_i^{a_i}P_i(X)^{2a_i}Q_i(X)^{2b_i}
 -\prod_{i=1}^3 X_i^{b_i}Q_i(X)^{2a_i}P_i(X)^{2b_i}.
$$

Its total degree satisfies

$$
                  \deg F_e\le(2D+1)\sum_i|e_i|
                                  \le\delta=3E(2D+1).
$$

This polynomial is nonzero over each of $\mathbb F_p$ and
$\mathbb F_q$ whenever the unit branch is nonempty. Indeed a
nonempty unit branch implies that none of the reduced $P_i,Q_i$
is the zero polynomial. If $F_e$ were identically zero, their
rational functions would give

$$
                \prod_i X_i^{e_i}(P_i/Q_i)^{2e_i}=1.
$$

Choose an odd $e_j$ and take the valuation at the prime polynomial
$X_j$ in the rational-function field. The valuation of the left
side is $e_j$ plus an even integer, hence is odd. The valuation
of one is zero, a contradiction. No relation or nonzero-polynomial
conclusion has been supplied as a premise.

If a reduced numerator or denominator is identically zero at one
prime, the required unit evaluations cannot occur there, so this
map has no successful branch. This handles exceptional coefficient
reductions without silently discarding a prime factor of $N$.

## 3. A bound for joint maps on the actual input grid

For a nonzero polynomial of total degree at most $\delta$ on a
threefold product $S^3$ in a field, the number of zeros is at most
$\delta|S|^2$. The standard induction proof writes it as a
polynomial in the last variable, bounds the zeros of the nonzero
leading coefficient in the other variables, and uses the univariate
degree bound on all remaining fibers. It does not require uniform
outputs of the feedback map.

Here the local input set is $S=\mathrm{QR}_\ell$, of cardinality
$(\ell-1)/2$. Chinese remaindering makes the original input tuples
at $p$ and $q$ independent. Thus one fixed relation has probability
at most

$$
              \frac{2\delta}{p-1}\frac{2\delta}{q-1}
                        =\frac{4\delta^2}{\varphi(N)}.
$$

This is an upper bound on its joint occurrence with every required
unit or acceptance gate. A displayed local bound exceeding one
remains a valid upper bound. There are at most $(2E+1)^3\le27E^3$
vectors in the exponent box. Since $\varphi(N)>N/2$ for distinct
odd primes, a union bound gives

$$
 \Pr\left(\begin{array}{c}
       \text{successful feedback and some relation}\\
       \prod_iY_i^{e_i}=1,\quad |e_i|\le E,
                          \quad\text{some }e_i\text{ odd}
          \end{array}\right)
       \le \min\left(1,\frac{2^{11}E^5(2D+1)^2}{N}\right).
$$

The relation may be selected after seeing the complete input and
output. The finite union already includes all such choices.
For a menu of $M_0$ maps fixed before the input, any public
input-dependent choice among them is covered by multiplying the
right side by $M_0$. This includes a computation with a proved
bound of $M_0$ on its distinct rational branches. A polynomial
number of control steps alone does not prove such a branch bound.

In particular, a three-unit cubic construction with a uniform
polynomial height bound supplies a polynomial $E$ through the
[elementary reader](three-seed-cubic-interface.md). If its three
actual modular images are obtained by a polynomial-size menu of
polynomial-degree rational square corrections, the admission event
above is still $\mathrm{poly}(\log N)/N$. This conclusion applies
to joint feedback; it makes no independence assertion about the
corrected outputs.

## 4. Transfer to the capped three-row prime source

The original images of the
[prime-interval batch](variable-size-prime-seed-source.md) are not
independent uniform squares after its prime tests. There is an
explicit domination bound which pays for that selection.

Use its reference implementation, which rejects nonunit prime
candidates rather than preempting the source with a factor. Work
in its guarded range, take three rows, and write

$$
 K=\lceil N/H\rceil,\qquad
 L=32Kn\,\mathrm{bitlength}(6)=96Kn.
$$

A complete reference epoch succeeds with probability at least
$1/8$. For analysis, before performing any row tests draw three
independent arrays of $L$ raw roots, each uniform in
$\{1,\ldots,N-1\}$. The stopped program uses prefixes of these
arrays. Every completed batch chooses one index from each array,
so its selected triple is among at most $L^3$ index triples.

Fix the acquired prime denominator $v$. For any fixed triple of
indices, the probability that all three raw roots are units is
$[\varphi(N)/(N-1)]^3\le1$. Conditional on that event their
squares are independent uniform elements of $\mathrm{QR}_N$.
Consequently, if an event on these three squared images has
uniform-square probability at most $\epsilon$ for every $v$,
then

$$
 \Pr(\text{epoch completes and selected images satisfy the event})
                                  \le L^3\epsilon.
$$

The event may include a fixed rational map whose coefficients depend
on $v$; the bound must be uniform in that dependence. Average over
the unconditioned denominator law before dividing by the epoch
completion probability. This gives

$$
 \Pr(\text{event for a returned reference batch})
                                      \le8L^3\epsilon.
$$

There is no claim of this domination conditional on an arbitrary
completed denominator: some denominator classes can be small.
Fresh whole-epoch retries have exactly the one-epoch law conditioned
on completion, so the bound describes the actual returned batch.
It uses neither a uniform completed denominator nor independent
accepted prime coordinates.

Apply this to Section 3, including any predetermined menu of
$M_0$ feedback maps. The actual returned prime-batch admission is
bounded by

$$
          \min\left(1,
              \frac{2^{14}L^3M_0E^5(2D+1)^2}{N}\right).
$$

For fixed $C$ and $H=\lfloor N/n^C\rfloor$, or for the full-size
source, $L$ is polynomial in $n$. Polynomial $D,E,M_0$ therefore
still give a polynomial-over-$N$ admission bound. Earlier proper
factor exits are outside this upper bound. Coupling an implementation
that stops on such exits to the reference implementation makes its
event of returning an admitted batch a subset of the reference
event; the statement is not a bound on its total factoring success
or on admission conditional on its returning a batch.

## 5. Scope: degree, acceptance and short circuits

This excludes one concrete collection of feedback constructors,
not arbitrary public square correction. The polynomial degrees
must be proved for the actual rational formulas. Polynomial bit
cost does not imply polynomial degree: repeated squaring and
binary powering have short circuits for very large degrees.
Likewise a program can have exponentially many rational branches
despite polynomial execution time.

An adaptive public choice among a controlled finite menu is covered
by the stated union. An arbitrary adaptively produced map is not.
Public gates and early stopping do preserve private fibers, but
postselecting a rare success does not eliminate its charged
acquisition probability. The bounds above are on unconditioned
admission under a specified acquired input law.

The existing [quadratic full-power feedback](sprint-feedback.md)
is already conjugate to powering in Cayley coordinates. Its repeated
updates only saturate the prime support of the chosen exponent;
that exact calculation supplies no general inverse-polynomial
order-collapse rate. The following elliptic map is another explicit
short-circuit family whose iteration is not restricted to polynomial
expanded degree.

## 6. A simultaneous elliptic-tripling square correction

For three unit images define their elementary symmetric polynomials

$$
 s_1=R_1+R_2+R_3,\quad
 s_2=R_1R_2+R_1R_3+R_2R_3,\quad s_3=R_1R_2R_3,
 \qquad C=4s_1s_3-s_2^2.
$$

For $\{i,j,k\}=\{1,2,3\}$ put

$$
 P_i=R_i^2(R_j-R_k)^2
       +2R_iR_jR_k(R_j+R_k)-3R_j^2R_k^2,
 \qquad F=s_2^3-4s_1s_2s_3+8s_3^2.
$$

These are literal public polynomials. Over every commutative ring
they satisfy

$$
                   R_i(P_i^2-C^2)=8s_3F\quad(i=1,2,3).
$$

For example set $a=R_i$, $u=R_j+R_k$, $v=R_jR_k$.
Direct expansion gives

$$
 P_i+C=4v(au-v),\qquad
 P_i-C=2\bigl[a^2(u^2-4v)-v^2\bigr],
$$

$$
                  F=(au-v)\bigl[a^2(u^2-4v)-v^2\bigr].
$$

Since $s_3=av$, multiplying these equalities proves the displayed
identity. On the actual unit gates for $C,P_1,P_2,P_3$, acquire
one inverse and update

$$
        R_i'=R_i(P_i/C)^2=R_i+T,\qquad
                    T=\frac{8s_3F}{C^2}.
$$

Every pairwise difference is invariant. Each saved root is multiplied
by the public unit $P_i/C$, so the full three-fiber law survives.
The algorithm tests all four gcds with $N$; a proper gcd returns a
factor, and a full-modulus zero is not inverted. No successful-gate
probability is assumed by this arithmetic identity.
The [finite companion](joint-square-feedback-formalization.md)
checks the three translations and invariant differences from their
literal polynomials and an acquired denominator inverse. Unit gates,
private fibers, elliptic interpretation and all probability and cost
statements remain ordinary arguments.

For its geometric interpretation, also require the three differences
to be units. Over either odd prime field the curve

$$
                  E:\ y^2=(x+R_1)(x+R_2)(x+R_3)
$$

is then nonsingular. At $P=(0,y)$, $y^2=s_3$, tangent and chord
formulas give

$$
              x(2P)=-\frac{C}{4s_3},\qquad x(3P)=T.
$$

For instance the tangent slope is $s_2/(2y)$ and the slope from
$P$ to $2P$ is $-2y/x(2P)-s_2/(2y)$; substituting into the
chord formula gives the displayed $T$. Translating the new point
back to coordinate zero replaces the three $R_i$ by $R_i+T$.
Thus repeated successful updates are tripling on one fixed elliptic
curve, expressed in successive translated coordinates.

One update has constant many modular operations and gcds, all on
$O(n)$-bit values. A prescribed $t$ updates have polynomial work
in $(n,t)$, with every intermediate gate charged. The expanded
rational degree is exactly exponential. Fix distinct nonzero
differences and substitute $R=(x,x+d_2,x+d_3)$ over an odd
characteristic field. The numerator $xP_1(x)^2$ has degree nine,
and $C(x)^2$ has degree at most eight; $C$ has degree four except
possibly in characteristic three. At a zero of $C$, one has
$s_3\ne0$: otherwise one $R_i$ vanishes and the other two are
nonzero, giving $C=-s_2^2\ne0$. Moreover $F=8s_3^2$ at that
zero, so the literal identity gives
$xP_1^2=64s_3^3\ne0$. The numerator and denominator therefore
have no common zero, even over the algebraic closure. This rational
map has degree nine, and its $t$-fold composition has degree
$9^t$. All are formal rational-map degrees, not image cardinalities
over a finite field. Thus a short circuit need not meet the
polynomial-degree hypothesis of Sections 1--4. Escaping that
hypothesis is not a proof of a useful rate.

## 7. Exact fixed-difference law for fresh uniform squares

This section has the fresh independent uniform-square input law
of Section 1, not the accepted prime-batch law. Work first over an
odd prime field. Condition on two distinct nonzero public differences

$$
                  d_2=R_2-R_1,\qquad d_3=R_3-R_1,
                                      \qquad d_2\ne d_3.
$$

The fixed curve is
$E_d:y^2=x(x+d_2)(x+d_3)$. The initial $x=R_1$ is exactly
uniform over the values for which $x,x+d_2,x+d_3$ are nonzero
squares. The secret product $y=h_1h_2h_3$ is uniform over the
two square roots for each such $x$.

Write $H=2E_d(\mathbb F_\ell)$ and $J=H[2]$, including the
identity in $J$. The resulting point is exactly uniform on
$H\setminus J$. Here is an elementary justification of the
halving criterion being used. For a curve
$y^2=\prod_i(x-e_i)$ with distinct rational $e_i$, choose
$r_i^2=x-e_i$ with $r_1r_2r_3=-y$. Set

$$
 S_1=r_1+r_2+r_3,\qquad
 S_2=r_1r_2+r_1r_3+r_2r_3,
$$

$$
 x_Q=x+S_2,\qquad
 y_Q=-(r_1+r_2)(r_1+r_3)(r_2+r_3).
$$

Then $x_Q-e_i=(r_i+r_j)(r_i+r_k)$, so $Q$ lies on the curve.
No factor $r_i+r_j$ vanishes because the $e_i$ are distinct.
Its tangent slope is $-S_1$, and the doubling formulas give
$2Q=(x,y)$. Conversely, if $2Q=P$ is neither the identity nor
a point of order two, let $L(X)$ be the tangent line at $Q$.
The factorization
$L(X)^2-f(X)=-(X-x_Q)^2(X-x_P)$ gives

$$
                     x_P-e_i=\left(\frac{L(e_i)}{e_i-x_Q}\right)^2.
$$

The denominators are nonzero because $Q$ is not a point of order
two. Thus these are precisely the non-2-torsion
points in $2E_d$. Each eligible $x$ supplies two points with
equal source mass, proving the claimed uniform law.
The same explicit criterion and half-point formulas appear in
[Bekker--Zarhin, Theorem 2.1 and formulas (3)--(8)](https://arxiv.org/pdf/1702.02255).

For an odd positive integer $a$, let

$$
 h=|H|,\qquad j=|J|,\qquad
 g_a=|\ker([a]:H\longrightarrow H)|.
$$

These are analytical parameters, not supplied group-order data.
Multiplication by $a$ is the identity on $J$, so $J\subseteq aH$.
Every point of $aH$ has $g_a$ preimages in $H$. Removing the
initial $J$ removes one preimage exactly for the target points
in $J$. Therefore the exact unconditioned output masses are

$$
 \Pr([a]P=Q)=
 \begin{cases}
  g_a/(h-j),&Q\in aH\setminus J,\\
  (g_a-1)/(h-j),&Q\in J,\\
  0,&Q\notin aH.
 \end{cases}
$$

The conditioning event has positive mass only when $h>j$.
On a nonempty retained branch $[a]P\notin J$, the output is
exactly uniform on $aH\setminus J$. Its local gate-hit probability
is

$$
                         \frac{j(g_a-1)}{h-j}.
$$

For the tripling circuit, $C=0$ means $3P$ is the identity and
one of the $P_i=0$ means $3P$ is a nonidentity point of order
two. Nonsingularity prevents an undefined common numerator and
denominator. Hence the four coefficient-unit gates are exactly
$3P\notin J$. Output signs do not change the count: the input
pair $P,-P$ gives the two output signs with equal mass, and the
coordinate correction is public.

Odd tripling fixes every point of $J$. Thus all first $t$ local
gates pass if and only if $3^tP\notin J$, and the retained law
is uniform on $3^tH\setminus J$. If
$H\simeq C_u\times C_v$, then

$$
       g_{3^t}=3^{\min(t,v_3(u))+\min(t,v_3(v))}.
$$

Iteration saturates the 3-primary subgroup and adds no other
prime support. More precisely, write $H=H_3\oplus K$ with
$|K|$ prime to three. Since $J\subseteq K$, the limiting local
hit probability satisfies

$$
 \frac{|J|(|H_3|-1)}{|H_3||K|-|J|}
                            \le\frac{|J|}{|K|}\le\frac4{|K|}.
$$

Under the original CRT input law, conditioning on
the fixed difference residues leaves the two local point laws
independent. If their depth-$t$ hit probabilities are $a_p,a_q$,
the probability that exactly one local component has hit is
$a_p(1-a_q)+a_q(1-a_p)$. This event guarantees a proper gcd at
its first local hit. Both components hitting can give additional
factors at different times or different coefficient positions;
the displayed expression is not asserted to be the full factor
probability. All intermediate gates and stopping work remain paid.

The curve distribution itself is not uniform. After trial division
by three and five, let $m_\ell=(\ell-1)/2\ge3$. The probability
that a fresh local QR triple has distinct coordinates is
$(m_\ell-1)(m_\ell-2)/m_\ell^2\ge2/9$. Both local conditions
therefore have probability at least $4/81$. Testing the three
differences supplies proper gcd exits or an acquired nonsingular
branch; whole-triple retries have charged polynomial expected work.
For the conditional distinct-triple law, let $d$ range over the
ordered distinct nonzero difference pairs with $h_d>j_d$. Counting
the eligible $x$ values gives exactly

$$
 Z_\ell=\sum_d(h_d-j_d)
                  =2m_\ell(m_\ell-1)(m_\ell-2),\qquad
                       \Pr(d)=\frac{h_d-j_d}{Z_\ell}.
$$

Thus the averaged depth-$t$ hit probability is

$$
                 A_{\ell,t}
                  =\frac{\sum_d j_d(g_{d,3^t}-1)}{Z_\ell}.
$$

This is an exact weighted sum, not a bound making it large. In the
CRT product law the probability that exactly one first local hit
occurs earlier than the other by time $T$ is

$$
 \sum_{t=1}^T\bigl[
 (A_{p,t}-A_{p,t-1})(1-A_{q,t})
 +(A_{q,t}-A_{q,t-1})(1-A_{p,t})\bigr],\qquad A_{\ell,0}=0.
$$

It gives a factor-success lower bound for the actual first-hit
protocol. Simultaneous first hits may also separate at different
coefficient positions, so they are not asserted to be failures.

The completed prime-batch input is tilted by its prime-selection
tests, so it does not inherit this exact conditional group law.
Its earlier domination bound remains available for upper bounds,
but does not produce a lower success rate. Even for the fresh
uniform source, no theorem here makes $g_{3^t}$ large often enough
for polynomial factoring work or supplies compatible cubic anchors.
The new identities, the exact stated group law, and a useful
source-frequency estimate are separate claims.
