# An acquired carry pool for the next source split

The [fixed-width factor-prefix schedule](fixed-width-factor-prefix-rows.md)
provides a public next source boundary. This note gives a nonempty,
explicitly counted pool of odd carry scales whose values agree with that
child indicator throughout the current source interval. Sampling this
pool changes the features outside the interval while preserving their
exact local pattern. It does not assert localization, a useful tensor
relation, or a positive probability of gaining one. No numerical call or
existing implementation is changed.

## 1. The pool and its canonical member

Let $N>1$ be odd, $n=\mathrm{bitlength}(N)$, $K=2^n>N$, and
$S=\lfloor\sqrt N\rfloor$. Take a current source interval
$[\ell,r]\subseteq[2,S]$. Put $m=\lfloor(\ell+r)/2\rfloor$,
and let $a$ be the first odd integer in its upper child $[m+1,r]$.
If there is no such integer, that child is empty and no carry is needed.
Otherwise

$$
 3\le a\le r,\qquad a\text{ odd},\qquad r+2\le2a,
 \qquad r^2<K.
$$

Define the odd-scale pool by ordinary integer endpoints

$$
 L=\left\lceil\frac Ka\right\rceil,\qquad
 U=\min\left(K-1,
       \left\lfloor\frac{K-1}{a-2}\right\rfloor,
       \left\lfloor\frac{2K-1}{r}\right\rfloor\right),
 \qquad\mathcal C(a,r)=\{c\in[L,U]:c\text{ odd}\}.
$$

Equivalently its canonical scales satisfy all three exact bands

$$
 c(a-2)<K\le ca,\qquad cr<2K,\qquad0<c<K.
$$

One acquired member is

$$
 c_0=2\left\lfloor\frac{K+a-1}{2a}\right\rfloor+1.
$$

It is exactly the least odd integer with $ac_0\ge K$, including when
$a$ divides $K$ or the ordinary ceiling $\lceil K/a\rceil$ has either
parity. Euclidean division gives

$$
                    K\le ac_0<K+2a.
$$

Since $a^2\le r^2<K$, this implies $c_0>a$ and then
$c_0(a-2)<K$. In particular $c_0<K$, because $a-2\ge1$.
For the last pool condition, multiply the strict upper bound by $r$:

$$
 ac_0r<(K+2a)r=Kr+2ar<2Ka.
$$

The final inequality uses $Kr+2K\le2Ka$ and $ar\le r^2<K$.
Cancel the positive $a$ to get $c_0r<2K$. Thus the pool is nonempty.
These statements also hold for any supplied natural parameters satisfying
the displayed geometric inequalities; factoring or a semiprime promise
is not used in their proof.

## 2. Every sample has the same exact local child pattern

For $c\in\mathcal C(a,r)$ and any odd $x\le r$, the integer quotient
itself is

$$
 \left\lfloor\frac{cx}{K}\right\rfloor=[x\ge a].
$$

Indeed an odd $x<a$ satisfies $x\le a-2$ and hence $cx<K$.
For $a\le x\le r$, the product lies in $[K,2K)$. Consequently the
carry $\epsilon_c(x)$ is exactly the upper-child indicator on the
current parent. There is no wrap to a second carry inside that parent,
and no approximation or endpoint rounding is used.

This is a local function equality. It does **not** assert that the carry
vanishes outside the parent. If $Q_{\rm parent}$ is a safe parent
rectangle, then multiplying its source mask by $\epsilon_c$ gives the
child source rectangle, and ordinary zero-strip tightening gives the
desired child cofactor window. The value of that masked tensor is the
unknown query. A known value for $Q_{\rm parent}$ cannot be multiplied
by a nonconstant carry to manufacture this value.

Instead install the corresponding readable descriptors and run the full
coefficient intersection of the
[diagonal quotient](diagonal-prefix-quotient.md). Every outside-support
coordinate must cancel in that certificate. For a purely supported local
menu, its support-localization prefilter can reject an unhelpful catalogue
before any Gram values are paid. A coefficient vector in the full
zero-function kernel is not a nonzero localized function: compute the
localization kernel modulo that full kernel.

For this pool there is a smaller exact localization test. Fix one of the
two modulo-four guards $H$ or $-H$, and let $I=[\ell,r]$ be the chosen
support interval. Every candidate $f_c=\mathbf1_H\epsilon_c$ has the
same restriction

$$
                   f_c|_I=g=\mathbf1_{H\cap[a,r]}.
$$

For a coefficient vector $\lambda$ their inside sum is
$(\sum_c\lambda_c)g$. If $g\ne0$, a nonzero $I$-supported function
exists in this pool's span exactly when its outside-restriction map has
a null vector with odd coefficient sum. The function so acquired is
exactly $g$. Every full zero-function dependency has even coefficient
sum, so this test does not mistake one for a localized direction. With
both guards, retain the two parity coordinates corresponding to the
nonempty $g$ masks; there are at most two local directions.

The outside fingerprint is the full candidate fingerprint plus the
explicit interval-coset fingerprint of $g$. The latter is a geometric
progression, so no additional clipped carry call is needed. This is a
finite coefficient test; sampled coordinates must still be simultaneously
faithful. It can be applied to a support-local submenu, including the
first query's untransported menu. It cannot discard other valued rows
whose outside components might participate in a larger certificate.

## 3. Rank sampling and readable feature acquisition

The pool cardinality and first member are acquired directly:

$$
 q=\left\lfloor\frac{U+1}{2}\right\rfloor-
       \left\lfloor\frac L2\right\rfloor>0,
 \qquad c_{\min}=2\left\lfloor\frac L2\right\rfloor+1.
$$

Its rank-$j$ member is $c_{\min}+2j$, $0\le j<q$; for a member $c$,
its rank is $(c-c_{\min})/2$. Thus a uniform integer rank gives an exact
uniform scale, with probability $1/q$ for each member. Integer rank
sampling by rejection from $\lceil\log_2q\rceil$ fair bits has expected
fewer than two draws when $q>1$; $q=1$ is deterministic. Every draw and
rejected rank remains paid work, and a capped implementation preserves
its failure rather than assuming termination within a fixed allowance.

All construction integers have $O(n)$ bits. Division, pool preparation
and a sampled rank require polynomial bit work without listing the pool.
A bounded public proposal schedule can choose the canonical member,
pool endpoints, and a declared number of uniform ranks, retaining exact
descriptor identities to avoid charging cache hits as first acquisitions.
This is a specified sampling law. No claim about the outside patterns
being independent, uniform functions, or favorable for the target is made.

For the [base-five readable family](base-five-quarter-prefix.md), choose
$c_*=c$ if $c\equiv1\pmod4$, and $c_*=K-c$ otherwise. Both scales
have the same carry on canonical odd arguments, and $c_*\equiv1\pmod4$.
Acquire $\lambda\in[0,K/2)$ with $5^\lambda\equiv c_*\pmod{2K}$.
The two separately retained guarded carries are

$$
 \mathbf1_H\epsilon_c=T_{5/c_*}F_\lambda,
 \qquad
 \mathbf1_{-H}\epsilon_c=T_{-5/c_*}F_\lambda.
$$

The lifted scale and the cached half-endpoint power are retained for
exact pair readout. Each guarded carry needs only **one** existing
raw-mask fingerprint call at $z^2$: in the general two-carry descriptor
formula the second scale is one and its carry vanishes. This is a
specified typed optimization for a future implementation; it does not
relabel the costs of any frozen source or control.

Keep the guarded features separately. Their full-carry sum is invariant
under negation, so two such full-carry sums have inverse-kernel value
zero by simultaneous negation pairing. Discarding the guarded components
would discard potentially useful coefficient directions. The pair theorem
and its cached cost remain those of the base-five family. Across visited
queries, an actual $R$ descriptors and $P$ paid distinct pairs cost
$O(Rn^3+Pn^2)$ for this arithmetic, with fingerprints, kernel tests,
intersection/elimination, coefficients, unsuccessful proposals and
provenance charged separately.

## 4. The first pool has only bounded entropy

For the first parent $[2,S]$, the exact rounding above gives
$3\le2a-S\le6$. The upper bound $cS<2K$ and lower bound $ca\ge K$
therefore imply

$$
 U-L\le\frac{K(2a-S)}{aS}\le\frac{12K}{S^2},
 \qquad q\le\frac{6K}{S^2}+1.
$$

Here an interval of real width $w$ contains at most $w/2+1$ odd integers.
Since $K<2(S+1)^2$, when $S\ge25$ the last bound is strictly less
than fourteen, hence $q\le13$. The initial pool therefore does not
provide arbitrarily many distinct seeds merely by repeating its sampling.
Later narrow intervals may have larger pools. This cardinality fact is
neither a failure theorem nor evidence of useful acquisition; it fixes
the actual diversity available to this particular one-wrap policy.

## 5. The entire initial source pool fails the supported-menu test

For this particular initial catalogue there is a further exact answer,
before acquiring any wide field fingerprints. Suppose $S\ge32$, and
use the first parent $A=[2,S]$ and its upper-child boundary $a$ above.
Every scale in the full pool has quotient two on

$$
                  Z_0=[2a,\lfloor3S/2\rfloor]
$$

and quotient three on

$$
                  Z_1=[3a,2S].
$$

For $Z_0$, the lower bound follows from $ca\ge K$, and
$2x\le3S$ implies $2cx\le3cS<6K$. For $Z_1$, use
$cx\ge3ca\ge3K$ and $cx\le2cS<4K$. The endpoints are inclusive;
the strict inequality $cS<2K$ keeps the upper endpoints below the next
carry. Thus all pool carries have the common bit zero on $Z_0$ and one
on $Z_1$.

Both intervals lie above $S$. Since $2a\le S+6$,

$$
 |Z_0|\ge\lfloor S/2\rfloor-5,\qquad
 |Z_1|=2S-3a+1\ge8\quad(S\ge32).
$$

In particular each contains eight consecutive integers and hence a
representative of every odd residue class modulo eight. All its points
are canonical residues below $K$. Moreover $x\le2S$ implies
$5x\le10S<S^2<K$, so both $\epsilon_3$ and $\epsilon_5$ vanish
there. They also vanish throughout $A$.

Consider a catalogue whose function span is generated by coset-guarded
pool carries, the corresponding guarded base seed $\epsilon_3$ or
$\epsilon_5$, and coarse modulo-eight masks. For a base $g\in\{3,5\}$,
choose $c_*\in\{c,K-c\}$ in its lifted subgroup and set
$r(c)=1-\log_g(c_*)$ modulo twice the orbit length. Then
$F_{r(c)}=\mathbf1_{\langle g\rangle}(\epsilon_g+\epsilon_c)$.
This includes these parameterized unshifted prefixes, their reflections,
the seed prefixes and the full-orbit guards; alternative coherent
constant phases are absorbed by the guards. It also includes the pure
guarded-carry descriptors of Section 3. The statement is about these
specified functions, not arbitrary orbit endpoints or extra translations.

Fix any odd $x\in A$. Its entire pool carry vector is either all zero
or all one, according as $x<a$ or $x\ge a$. Choose $y$ in the matching
$Z_0$ or $Z_1$ with $y\equiv x\pmod8$. Every catalogue generator
has exactly the same value at $x$ and $y$: all guards match, the base
seed carries vanish at both, and all pool carries have the chosen common
bit. Thus every linear combination $f$ of the catalogue obeys
$f(x)=f(y)$. If $f$ vanishes outside $A$, then $f(y)=0$ and hence
$f(x)=0$. Since this holds at every $x\in A$,

$$
                         W\cap\mathcal F(A)=0.
$$

This rules out a nonzero source localization for the **entire** initial
one-wrap pool and these baselines, independent of which scales were
sampled or how many times they were revisited. In a menu whose other
rows are all supported on $A\times B$, the support-localization theorem
then shows that this readable square adds no diagonal-query relation.
It is therefore an analytic negative baseline for the proposed policy,
not an expensive experiment that must be rediscovered by fingerprints.

The result does not cover arbitrary extra translations, multiple-wrap
policies, unrelated orbit endpoints, finer periodic features, or global
and transported valued rows whose outside components can cancel with the
readable tensor. Those require their own full coefficient test. Nor is
this a general obstruction to prefix acquisition or to expected work
averaging. It identifies why merely reseeding this exact first pool is
insufficient, and directs the next policy to add a specified new source
of outside patterns while retaining all its costs.

[`BoundaryCarryPool`](boundary-carry-pool-formalization.md) formalizes the actual odd-ceiling construction,
its admissibility, the exact local quotient/carry equality and the two
common outside quotient bands. The
interval count, uniform rank sampler, descriptor compiler and work/gain
discussion are ordinary algorithms and proofs, not a formal probability
or execution theorem. No numerical observation accompanies this note.
