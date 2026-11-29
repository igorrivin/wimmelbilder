# Exact field sampling with one planted smooth value

At one supplied rational point, the original coefficient-window law
can be conditioned on a central smooth value in polynomial expected
bit work. The output includes the complete factorization of that
value. The sampler below gives every admissible original coefficient
tuple exactly the same mass; it does not approximate the conditioned
law or assume uniformity of an altered field source.

The rational environment and point are fixed. This acquires one
planted relation in a newly sampled field. It does not acquire another
smooth point in that same field or replace the complete shared-field
descent algorithm.

The marginal smooth-value sampler is already acquired in
[the exact tilted smooth-shell source](tilted-smooth-shell-source.md).
The earlier [modular-window calculation](smooth-value-modular-window.md)
concerns finding a point at a fixed environment; the
[algebraic-value analysis](algebraic-value-acquisition-scale.md)
also fixes the field. Here the field coefficients, rather than the
point, are sampled subject to one value constraint.

The [finite coefficient-fiber companion](padded-coefficient-fiber-formalization.md)
checks the actual padded-window bijection, integer tail
certificate, value reconstruction and unique index path.
The probability, smooth-value acquisition, source law,
cost and one-field transfer arguments remain ordinary.

## 1. The actual source and finite guards

Fix the source's odd degree $d\ge3$, rational environment
$g=(r,Q)$ and its integral
homogeneous forms

$$
 G(X,Y)=QX-rY,\qquad
 \widehat F(r,Q)=N,\qquad
 F_0=\widehat F+G R_{c^{(0)}}.
$$

The coefficient vector $c^{(0)}$ is binary and $F_0$ reduces
modulo two to the prescribed irreducible degree-$d$ form.
Write $D=d-1$. The unconditioned source is exactly

$$
 F=F_0+2w\widehat F+2G R_c,\qquad
 R_c=\sum_{j=0}^{D}c_jX^{D-j}Y^j,
$$

with independent uniform

$$
 w\in(W,2W]\cap\mathbb Z,\qquad
 c\in[-H,H]^{D+1}\cap\mathbb Z^{D+1}.
$$

These are the windows of (B.4)--(B.6) in the pinned
[multilevel source](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
Denote this original raw law by $\nu_g$.

Supply a primitive positive point $P=(a,b)$ satisfying

$$
 \gcd(a,b)=1,\qquad 0<a<b,\qquad 12a\le11b.
$$

Put

$$
 A=\widehat F(P),\quad f_0=F_0(P),\quad
 g_P=|G(P)|,\quad h=2H+1,\quad
 K=\left\lceil\frac hb\right\rceil,\quad
 K_w=\left\lceil\frac W{g_P}\right\rceil.
$$

Require $g_P>0$, $\gcd(A,g_P)=1$, $f_0$ odd, and the
following explicit finite inequalities:

$$
 W\ge2g_P,\qquad H\ge44(b+1),\qquad K\ge2D,
$$

$$
              |f_0|+4W|A|\le\frac{Hg_Pb^D}{4}.
$$

Let $\mathcal V$ be any finite set of odd integers with an
acquired exact uniform sampler, and require

$$
                 |v|\le\frac{Hg_Pb^D}{4}
                       \qquad(v\in\mathcal V).
$$

The algorithm does not enumerate $\mathcal V$. Section 4
supplies the required smooth-value instance.

## 2. An exact sampler for the original conditional law

One trial proceeds as follows.

1. Draw $v$ uniformly from $\mathcal V$.
2. Solve
   $wA\equiv(v-f_0)/2\pmod{g_P}$ by extended Euclid.
   For $g_P=1$ this is the unrestricted residue class.
   Let $w_{\min}$ be its first representative greater
   than $W$. Draw $j_w$ uniformly from
   $\{0,\ldots,K_w-1\}$ and put
   $w=w_{\min}+g_Pj_w$. Reject if $w>2W$.
3. Compute the integer

   $$
                     z_0=\frac{v-f_0-2wA}{2G(P)}.
   $$

   The signed denominator is used here. Divisibility follows
   from the preceding residue condition regardless of the
   sign of $G(P)$.
4. For $j=0,\ldots,D-1$, solve

   $$
                    c_j a^{D-j}\equiv z_j\pmod b.
   $$

   The inverse exists since $\gcd(a,b)=1$. Let $c_{j,\min}$
   be the first representative at least $-H$. Draw $t_j$
   uniformly from $\{0,\ldots,K-1\}$ and put
   $c_j=c_{j,\min}+bt_j$. Reject if $c_j>H$. Otherwise set

   $$
                     z_{j+1}=\frac{z_j-c_ja^{D-j}}b.
   $$

5. Set $c_D=z_D$. Reject if $|c_D|>H$; otherwise return
   $(w,c,F,v)$.

Repeated substitution proves the literal identity

$$
                   z_0=\sum_{j=0}^{D}c_ja^{D-j}b^j.
$$

Thus every returned tuple satisfies $F(P)=v$. Conversely,
every original source tuple with $F(P)\in\mathcal V$
occurs in exactly one accepted path: its value determines
$v$, and the digit equations determine all the residue
classes used along that path.

Every such path has the same probability

$$
                       \frac1{|\mathcal V|K_wK^D}.
$$

The padded lengths are essential. Sampling uniformly from
the actual feasible residue interval at each step would
give prefix-dependent denominators and would not prove this
equal-mass assertion.

Consequently restarts return exactly

$$
                 \nu_g\bigm| \{F(P)\in\mathcal V\},
$$

together with the selected value. The source parametrization
itself is injective: evaluating the difference of two forms
at $(r,Q)$ first gives $N(w-w')=0$, and then division by
the nonzero polynomial $G$ gives $c=c'$.
The accepted value need not be uniform on $\mathcal V$:
its mass is proportional to its original coefficient-fiber
cardinality, exactly as this conditional law requires.

## 3. A degree-independent acceptance bound

The two central-height inequalities imply, for every admitted
$w$ and $v$,

$$
                         |z_0|\le Hb^D/4.
$$

The padded $w$ interval contains all of its admissible
representatives and at most one extra representative.
Since $K_w\ge2$, it passes with probability at least $1/2$.

At each coefficient step the full interval $[-H,H]$
contains at least $K-1$ representatives of the required
residue class. For the unrestricted steps, the total
padding loss is at most

$$
                         D/K\le1/2.
$$

For the last $\min(D,48)$ selected coefficients, restrict
attention to paths satisfying $|c_j|\le H/44$.
Every residue class modulo $b$ has at least $H/(44b)$
representatives in that smaller interval: its integer
length is at least $H/22-1$, and
$H\ge44(b+1)$ absorbs the possible end loss.
Also $K\le3H/b$. The conditional probability of the
smaller choice is therefore at least $1/132$, at every
prefix.

Let $\rho=a/b\le11/12$. The determined final coefficient is

$$
                  c_D=\frac{z_0}{b^D}
                             -\sum_{j<D}c_j\rho^{D-j}.
$$

The restricted tail contributes at most

$$
                  \frac H{44}\frac{\rho}{1-\rho}\le H/4.
$$

If earlier unrestricted coefficients exist, their contribution
is at most $11H\rho^{48}<H/4$.
For the last strict inequality,
$2\cdot11^8<12^8$ gives $\rho^{48}<1/64$.
The first term is at most $H/4$. Thus all these paths
have $|c_D|<3H/4$ and pass the final test.

One complete trial therefore succeeds with probability at least

$$
                           p_0=\frac14\,132^{-48}.
$$

This is a fixed constant, independent of $d$, all numerical
window sizes, the chosen value, and its density among
unrestricted integers. It is a conservative proof bound,
not a practical runtime estimate.

Residue inverses, powers, divisions and interval draws have
polynomial bit cost in the expanded input. Every intermediate
integer has bit length polynomial in
$d,\log H,\log W,\log b,\log g_P$ and the coefficient heights.
No integer factorization is used in this conditioning step.
If one value draw has expected cost $\mu$, a complete
trial has expected cost $\mu+\mathrm{poly}(\text{input})$.
The renewal identity, charging failed trials, bounds the
total expected cost by that quantity divided by $p_0$.
No independence between the duration and success of a
single trial is assumed.
As with the smooth-shell subroutine, termination is almost
sure with finite mean. This is not a claim of termination
on every infinite random tape or a substitution of an
uncapped routine into the existing total factoring program.

## 4. Factored odd smooth shells and the source windows

Supply an odd integer $\ell\ge1$ with its factorization
($\ell=1$ for a top value, or a supplied prime for an
internal root). Set

$$
                   X=\left\lfloor
                              \frac{Hg_Pb^D}{8\ell}\right\rfloor,
 \qquad
 \mathcal V=\{\ell z:X<z\le2X,\ z\text{ odd and }y\text{-smooth}\}.
$$

Then every value has the required central bound.
The factored smooth-shell sampler applies when, writing
$k_X=\mathrm{bitlength}(X)$ and
$h_X=\mathrm{bitlength}(k_X)$,

$$
                        X\ge2,\qquad k_X^4\le y,\qquad y^{h_X}\le X.
$$

Reject its even outputs. This preserves exact uniformity
on the odd shell and has constant expected repetition
eventually. Indeed its odd population is exactly

$$
                  \Psi(2X,y)-2\Psi(X,y)+\Psi(X/2,y).
$$

The same unconditional saddle and dilation estimates used
in the shell proof give, with $1/2<\alpha<1$, its ratio
to $\Psi(X,y)$ as
$2^\alpha-2+2^{-\alpha}+o(1)$, uniformly.
This is bounded below by a positive constant; divided by
the full shell population the limiting factor is
$1-2^{-\alpha}\ge1-2^{-1/2}$.

There is no empty-shell problem at the finitely many
smaller guarded inputs. The guard gives $y\ge5$.
For $X\ge3$, choose $3^a\le X<3^{a+1}$. If
$X\ge3^{a+1}/2$, use $3^{a+1}$; otherwise use
$5\cdot3^{a-1}$. Either is an odd $\{3,5\}$-smooth
integer in $(X,2X]$. For $X=2$, use 3.
The finitely many small costs are absorbed in the
polynomial expected bound, as in the original shell
construction. Neither sampler needs the analytic
threshold.

The original source windows satisfy the finite coefficient
guards. In its point box,

$$
 \frac V2<b\le\frac{3V}4,\qquad
 \frac{MV}{16}\le rb-Qa\le\frac{MV}8,\qquad
 \frac{3M}4<Q\le M,\qquad r\le\frac{3M}4.
$$

Hence
$a/b=r/Q-(rb-Qa)/(Qb)<11/12$.
The source's unit check gives $\gcd(N,G(P))=1$.
Primitivity and $\widehat F(r,Q)=N$ then give
$\gcd(A,g_P)=1$, exactly as in Lemma B.3.

For completeness,

$$
 \frac{|A|}{g_Pb^D}\le12d(d+1)2^d,\qquad
 \frac{|R_{c^{(0)}}(P)|}{b^D}\le12.
$$

Together with

$$
 E=2^{d^2m_b},\qquad W=M^2V_0^2E^4,\qquad
 H=2^{d+20}d^{10}WE^4,
$$

these bounds imply the central-height guard, $W\ge2g_P$,
$H\ge44(b+1)$ and $K\ge2D$. They can also be tested
directly before a trial. The chosen $X$ differs from the
source's comparable one-point value scales by a factor
$\exp(O(d+\log d))$. The already checked ranges have
$\log X/\log y\asymp d$ and $\log y\gg d\log\log N$.
Thus the smooth-shell integer guards eventually hold.
All expanded input and output bit lengths are polynomial
in the current input length.

Every returned form still has
$F(r,Q)=N(1+2w)$ and the same irreducible reduction modulo
two. Its primitive part is irreducible over $\mathbb Q$.
When $a\equiv sb\pmod\ell$ and $\ell\nmid b$,
$\ell\mid F(P)$ also gives the literal raw root congruence
$F(s,1)\equiv0\pmod\ell$.
The original checks on content, leading coefficient,
denominators and admitted parent ideals are still made;
the raw congruence alone does not replace those checks.

## 5. Initial field rejection and private fibers

The original size guards exclude a content or leading
coefficient equal to a nonzero multiple of $N$; proper
gcds are factor exits. The derivative gate can also be
controlled under this newly conditioned law, without
dividing its old rejection estimate by a rare smoothness
probability.

Assume the source guard $2H+1<N$ and
$\gcd(G(P),N)=1$. Fix a trial prefix through the
penultimate selected coefficient. Incrementing the last
selection index by one changes the two last coefficients
by $(b,-a)$, preserving the specified value. The form
changes by

$$
                   2G(X,Y)(bX-aY)Y^{d-2}.
$$

At $m_N=rQ^{-1}\pmod N$, its $X$-derivative changes by
$-2G(P)$, a unit modulo odd $N$.
There are $K<N$ possible selection indices, so at most
one can make that derivative zero modulo $N$.
Ignoring all other rejection tests, a trial has that
bad outcome with probability at most $1/K$.
After conditioning on successful coefficient sampling,
the bad-gate probability is at most $1/(Kp_0)$.
This tends to zero uniformly in the source ranges.
The statement concerns rejection with gcd equal to $N$;
proper derivative gcds are successes.

All construction, conditioning and initialization choices
use the public environment, public point and public
randomness. If the point was itself chosen using public
square images and public factor lists, the entire
construction still depends on a private root only through
its square. Thus complete conditional private-root fibers
are preserved. This does not make a reused root fresh or
create a new independent private direction.

The exact raw output law is the one in Section 2.
After any additional acceptance checks, it is that law
conditioned on those checks, with all failed work charged.

## 6. Mixing points: an exact transfer statement

Let $\mathcal A$ be a finite set of actual rationally
eligible points for one fixed label and environment.
Fix a reference field law $\nu$ and the central-shell
events $E_P$ for $P\in\mathcal A$. Write

$$
 p_P=\nu(E_P)>0,\qquad Z(F)=\sum_{P\in\mathcal A}\mathbf1_{E_P}(F),
 \qquad \tau=\mathbb E_\nu Z.
$$

If a paid uniform draw from $\mathcal A$ is followed by
the exact conditional field sampler, the resulting raw
field law $\mu$ satisfies

$$
 \frac{d\mu}{d\nu}(F)
       =\frac1{|\mathcal A|}
                     \sum_{P\in\mathcal A}\frac{\mathbf1_{E_P}(F)}{p_P}.
$$

Draw $P$ once and keep it fixed through every coefficient
restart. Redrawing $P$ after a failed coefficient trial
would instead weight points by their trial-success
probabilities and would not give this mixture formula.

In particular, if $p_P\ge\tau/(C|\mathcal A|)$ for every
point, then

$$
 \mu(\mathcal B)
       \le C\left(\mathbb E_\nu[(Z/\tau)^2]\,
                                      \nu(\mathcal B)\right)^{1/2}
$$

for every bad-field event $\mathcal B$. This is
Cauchy--Schwarz applied to the literal density. It does
not divide a bad-field probability by the exponentially
small probability of one prescribed smooth value.

The required pointwise comparison is available in one
actual source box. The exact trial count gives

$$
 p_0\frac{|\mathcal V_P|}{g_Ph b^D}
 \ \le\ \nu_g(E_P)
 \le 5\frac{|\mathcal V_P|}{g_Ph b^D}.
$$

Indeed, the number of accepted original tuples equals
the trial success probability times
$|\mathcal V_P|K_wK^D$.
Dividing by $Wh^{D+1}$ proves the lower bound.
For the upper bound,
$K_w/(W/g_P)\le3/2$ and
$(K/(h/b))^D\le e<3$, using $K\ge2D$.
The constant 5 is therefore sufficient.

The odd smooth-shell count then gives
$\nu_g(E_P)\asymp c_P/\ell$, with $\ell=1$ at the top.
For one internal root event the reference law is
$\nu_g$ conditioned on that root, whose probability is
comparable to $1/\ell$; hence the corresponding $p_P$
is comparable to $c_P$. Pointwise scale ratios in a box
are $\exp(O(d))$, and the already proved saddle comparison
$\gamma d=O(1)$ makes these densities comparable by fixed
constants. The same reasoning compares the central-shell
mean with the source's full smooth-value mean.

At the top, fix $g$ in the existing common good-environment
event and an admitted parent in the domain of the
[actual second-moment bound](top-pool-second-moment.md)
or its [proved broad-band extension](broad-band-top-parent-pool.md).
That bound for the full relation count also bounds the
central count's normalized second moment by a fixed
power of $D_{\rm src}=\log N/\log\log N$.
Thus polynomial-loss transfer is proved for a single
mixed planted field. No claim that its law equals
$\nu_g$ has been made.

The point draw is not free. One exact method uses the
source's geometric proposal, tests rational smoothness
and denominator roughness with the paid small-prime
base, and restarts until eligible. All legal points have
the same proposal mass, so the result is uniform.
The expected cost is the complete mean trial cost
divided by its actual eligibility probability. On the
good environment event the latter is comparable to
$\rho_r/\log B$, up to the fixed geometric factor.
This retains the old rational-eligibility cost and its
base acquisition; the new coefficient sampler removes
only the one-point algebraic smoothness rejection.

## 7. Several values and the remaining shared-field problem

For several prescribed points and values, the exact
coefficient equations are

$$
 w\widehat F(P_i)
       +G(P_i)\sum_{j=0}^{D}c_j a_i^{D-j}b_i^j
                    =\frac{v_i-F_0(P_i)}2.
$$

Integer Hermite or Smith normal form acquires the
unbounded affine integer solution set, or proves it
empty, in polynomial bit work. This is a compatibility
test, not a sampler for its intersection with the
original box. For two points the source's exact
evaluation lattice already imposes a congruence
$v_1\equiv\eta v_2\pmod{2|\det(P_1,P_2)|}$ on odd
values. Independently sampled smooth marginals need
not pass that condition cheaply.

The coefficient space has dimension $d+1$: the form
$\widehat F$ together with the $d$ forms $G R_c$ spans
all degree-$d$ forms over $\mathbb Q$, since evaluation
at $(r,Q)$ separates the first direction.
At $d+1$ distinct projective points, values therefore
determine at most one rational coefficient tuple.
Its integrality and all box bounds can be tested.
Additional prescribed values impose further exact
constraints. None of these observations prices
simultaneous smooth-value selection.

Likewise the one-field transfer bound does not imply
that a pool of planted fields has the old common-pool
law. It cannot be multiplied over a growing number
of fields at no cost. A planted relation supplies its
own point, not a positive density of useful relations
for every other parent. The retained descent also
keeps a field fixed along its internal requests.

The acquired operation is an exact, polynomial-expected
one-point conditioned source at fixed rational
environment, with a known smooth value and unchanged
private fibers. A complete improved factoring theorem
still needs a paid shared-field construction or a new
joint count and transfer argument for the required
several relations.
