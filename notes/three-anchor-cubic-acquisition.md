# Exact cubic acquisition from three supplied anchors

Three anchors can carry two complete saved seeds in one cubic field:
both ratios use the same denominator anchor. For supplied primitive
points, this note gives a polynomial-bit decision and acquisition
procedure for the equal-value construction. It includes the integral
evaluation lattice, irreducible parity, the modular source root, and
the one-real-embedding signature. It does not enumerate divisors,
scan a large parameter interval, or assume separated critical roots.

The [three-class point source](composite-label-point-source.md)
now acquires both the direct-prime and composite-label inputs below
in polynomial expected work. The present procedure can still reject its supplied points
on integral common-value or signature compatibility. For the preferred
direct-prime attempt's independent uniform eligible-point law, the
[admission bound](independent-anchor-admission-bound.md) proves that
this joint event has probability at most $\mathrm{poly}(n)/N$.
Thus the acquired components do not supply an inverse-polynomial
common-cubic admission rate.

## 1. Three anchors retain two saved-root fibers

The [shared-prime coordinate source](shared-prime-coordinate-source.md)
acquires three distinct unit primes and two saved seeds with

$$
                R_1=u_1/v,\qquad R_2=u_2/v\pmod N.
$$

Use the direct labels $A_0=v$, $A_1=u_1$, $A_2=u_2$.
The accepted public images have a correlated joint law.
Conditional on the complete public transcript, their two private
roots nevertheless have the independent full $4\times4$ fiber law.
The larger-prime corollary of the three-class point source applies
to these labels at $M=N^2$.

A second valid input uses two separately acquired prime-coordinate
seeds with released squares

$$
 R_1=u_1/v_1,\qquad R_2=u_2/v_2\pmod N,
$$

where the four displayed prime coordinates are verified units.
They may be acquired by the
[prime-coordinate source](prime-coordinate-private-source.md).
Define the known composite labels

$$
 A_0=v_1v_2,\qquad A_1=u_1v_2,\qquad A_2=u_2v_1.
$$

Supply the public environment with a known odd prime $Q$,
$0<r<Q$, and $\gcd(Q,N)=1$.
Supply primitive positive points $P_i=(a_i,b_i)$, with $b_i>0$
and pairwise distinct projective slopes, satisfying

$$
 G_i=Qa_i-rb_i=-A_i z_i^2,\qquad i=0,1,2,
$$

with every $z_i$, $G_i$ and $Q$ a verified unit modulo odd $N$.
All gcd checks and point acquisition are charged. Proper gcds
are factor exits. The applicable three-class source acquires these points
with the three respective parity classes
$(0,1),(1,1),(1,0)$ and separated slopes. Its complete conditional
law and failed work are those proved in its own note.

If a common field supplies the ratios

$$
 \eta_i=\frac{a_i-b_i\alpha}{a_0-b_0\alpha},
 \qquad i=1,2,
$$

through one modular map, their images are

$$
 \psi(\eta_i)=G_i/G_0=R_i(z_i/z_0)^2.
$$

Thus the corrected saved roots are $h_i'=h_i z_i/z_0$.
Conditional on the public transcript, this is a product of two
bijections of the original full root fibers. The shared public
factor $z_0$ consumes no private sign and creates no new one.
Two independent original fibers remain independent.

The following construction starts with these supplied points and
unit checks. It also applies to other supplied points with the
same actual incidence, using the explicit parity test below if
their projective classes modulo two are not all distinct.
In that extension require the determinant gcd below to be odd.

## 2. Integral equal values and the primitive cubic kernel

Put

$$
 D_{ij}=a_i b_j-a_j b_i,\qquad
 L_i(X,Y)=b_iX-a_iY,\qquad K=L_0L_1L_2.
$$

Every $D_{ij}$ is nonzero. Let $\mathcal H_3$ be the integer
homogeneous cubics, represented by their four coefficients.
The evaluation matrix

$$
 \mathcal E:\mathbb Z^4\longrightarrow\mathbb Z^3,\qquad
 F\longmapsto(F(P_0),F(P_1),F(P_2))
$$

has rank three over $\mathbb Q$. To see this directly, choose an
integer linear form $U_i$ with $U_i(P_i)=1$. The cubic
$U_i\prod_{j\ne i}L_j$ vanishes at the other two points and is
nonzero at $P_i$. These three evaluation vectors are independent.

Its complete integer kernel is

$$
                         \ker\mathcal E=\mathbb Z K.
$$

Indeed a cubic vanishing at $P_i$ is divisible over $\mathbb Q$
by its primitive linear factor $L_i$. The three factors are
distinct. Their product is primitive by Gauss' lemma, so an
integer cubic divisible by $K$ is an integer scalar multiple
of $K$, not just a rational multiple.

For a proposed common value $v$, integer normal form tests

$$
                         \mathcal E(F)=v(1,1,1)
$$

and acquires a particular solution when one exists. Every solution
then has the exact form $F_v+tK$, $t\in\mathbb Z$.
The normal-form algorithms acquire the required multiplier
matrices with polynomial intermediate and output bit lengths;
this is the constructive guarantee in
[Kannan--Bachem's original result](https://epubs.siam.org/doi/abs/10.1137/0208040).
Here all matrices have fixed dimensions.

One can also acquire the minimum positive integral common value.
Compute the integer kernel of the augmented matrix
$[\mathcal E\mid-(1,1,1)^{\mathsf T}]$ and project its basis to
the last coordinate. Its image is

$$
                         v_{\min}\mathbb Z,\qquad v_{\min}>0.
$$

The image is nonzero because rational interpolation realizes
$(1,1,1)$ and clearing denominators realizes a positive integer
multiple. An extended gcd of the projected basis coordinates
acquires $v_{\min}$ and an actual form $F_{\min}$ with that value.
Consequently all integral equal-value forms are exactly

$$
               F=jF_{\min}+tK,\qquad v=jv_{\min},
               \qquad j,t\in\mathbb Z.
$$

Choosing $v=1$ is therefore not automatically possible.

## 3. One maximal target replaces all admissible divisors

For the two ratios relative to $P_0$, the
[common-value unit theorem](common-value-global-unit-source.md)
applies when

$$
                       v\mid D_{01}^2,\qquad v\mid D_{02}^2.
$$

These conditions accompany integral evaluation compatibility;
they do not replace it. Define

$$
                  q=\gcd(|D_{01}|,|D_{02}|)>0,\qquad g=q^2.
$$

The acquired three parity classes make $q$ odd. Taking this gcd
requires no factorization. A proper $\gcd(q,N)$ can be returned
as a factor. The outcome $\gcd(q,N)=N$ does not reject the
target, and no factors are stripped from it.

Supply the irreducible homogeneous cubic
$E=X^3+XY^2+Y^3$ over $\mathbb F_2$, or another specified
irreducible cubic with leading coefficient one.
For every primitive integer point its value modulo two is one.
Thus a cubic reducing to $E$ has odd common value.
Every positive admissible value divides $g$, whether or not
it is a unit modulo $N$.

It suffices to search only the target $g$. Suppose an admissible
form $F$ has common value $v>0$, $v\mid g$, and the required
parity, modular root criterion and signature. The integer
$c=g/v$ is odd. Then $cF$ has common value $g$ and:

- the same primitive irreducible polynomial, hence the same field
  and signature;
- the same reduction $E$ modulo two;
- the same zero congruence for $F(r,Q)$, or for $qF(r,Q)$
  in the expanded criterion below.

This proves completeness of the maximal target among all these
divisors. No divisor search or factorization of $g$ is needed.
If positive source multiplier $w$ is additionally required,
$F(r,Q)=N(1+2w)$ scales to
$w'=cw+(c-1)/2>0$ as well. A fixed old coefficient window need
not survive scaling and is not part of this completeness claim.

The multiplier need not be invertible modulo $N$. The
[monic determinant normalization](three-anchor-determinant-normalization.md)
and Section 6 acquire a common modular map without dividing by
$q$ or by the content of $F$. Thus there is no target-unit or
content-unit gate in this construction.

The minimum-value test supplies a useful exact diagnostic.
Integral common-target and parity compatibility can exist only
if $v_{\min}\mid g$ and $v_{\min}$ is odd. For odd $j$,
$jF_{\min}+tK$ has the same parity possibilities as
$F_{\min}+tK$. Thus checking the two choices $t=0,1$ modulo two
at $v_{\min}$ is sufficient for this part. If it passes, scaling
to $g$ preserves it. For the three parity classes acquired by
the point source, the parity test is automatic whenever the
odd common target is integrally feasible, as shown next.
These tests say nothing yet about signature.

## 4. The complete monic-root progression

Solve $\mathcal E(F_g)=g(1,1,1)$ by integer normal form, or use
$(g/v_{\min})F_{\min}$ after the preceding tests.
Every target-$g$ solution is $F_g+tK$.

Because all $L_i$ are primitive, their reductions modulo two
are nonzero, and so is their product. Test the two residues of
$t$ modulo two for

$$
                         F_g+tK\equiv E\pmod2.
$$

There is at most one passing residue. For general supplied
points neither need pass. For the acquired three distinct
nonzero classes modulo two, exactly one passes. Indeed an odd
equal-value cubic has values one at $(1,0),(0,1),(1,1)$.
Its $X^3,Y^3$ coefficients are therefore one, and exactly one
of its $X^2Y,XY^2$ coefficients is one. These are precisely
the two irreducible binary cubics over $\mathbb F_2$.
Moreover $K\bmod2=XY(X+Y)$ exchanges them.
Thus parity introduces no rejection for the acquired point source.

The monic normalization in Section 6 needs the sufficient
congruence $qF(r,Q)\equiv0\pmod N$. Acquire

$$
                    \delta=\gcd(q,N),\qquad N_0=N/\delta.
$$

A proper $\delta$ is an optional immediate factor exit.
The cases $\delta=1$ and $\delta=N$ both continue legitimately.
Since $\gcd(q/\delta,N/\delta)=1$, the exact equivalence is

$$
             qF(r,Q)\equiv0\pmod N
                 \quad\Longleftrightarrow\quad
             F(r,Q)\equiv0\pmod{N_0}.
$$

The parameter condition is therefore

$$
                         (F_g+tK)(r,Q)\equiv0\pmod{N_0}.
$$

Since

$$
                  K(r,Q)=(-G_0)(-G_1)(-G_2)
                         =-G_0G_1G_2
$$

is a verified unit modulo $N_0$, this determines exactly one
residue of $t$ modulo $N_0$, with no condition if $N_0=1$.
Combining it with the passing parity by the Chinese remainder
theorem gives $t_0$ modulo $2N_0$.
The complete admitted progression before the signature test is

$$
                   F_j=F_*+2N_0jK,\qquad
                   F_*=F_g+t_0K,\quad j\in\mathbb Z.
$$

Every member has the common value $g$, reduction $E$, and
$qF_j(r,Q)=0$ modulo $N$, giving the common monic residue root
in Section 6. Its primitive part is an irreducible cubic:
its content is odd and reduction modulo two is irreducible.

This expanded family does not require $F_j(r,Q)=0$ modulo $N$.
If an application retains that stronger old source condition,
use the same construction with modulus $N$ instead of $N_0$.
Only then does its odd source value have the literal form
$N(1+2w_j)$. Positive $w_j$ or explicit coefficient windows
are additional linear inequalities in $j$ and may be intersected
with the signature search below. No previous coefficient-window
distribution is attributed to the newly selected form.

## 5. A complete polynomial-bit integer signature test

Acquire the integer quartic

$$
                      \Delta(j)=\mathrm{Disc}(F_j(X,1)).
$$

The leading coefficient is

$$
                  (2N_0)^4\mathrm{Disc}(K(X,1))
                    =(2N_0)^4\prod_{i<l}D_{il}^2>0.
$$

The equality for $K$ follows by using its leading coefficient
$b_0b_1b_2$ and roots $a_i/b_i$. The discriminant is homogeneous
of degree four in the cubic coefficients, which gives the first
equality. Thus $\Delta$ has degree exactly four.

This differs from the two-anchor perturbation $L_1^2L_2$:
large absolute $j$ now gives positive discriminant. One cannot
inherit the earlier guaranteed one-real completion by increasing
the parameter.

Nevertheless the existence of an integer with $\Delta(j)<0$ is
decidable, with an actual witness, in polynomial bit work.
The following fixed-degree procedure does not isolate very close
critical roots from one another.

Compute the squarefree part $S$ of the cubic $\Delta'$ over
$\mathbb Q$ and its negative-remainder Sturm sequence.
Sturm sign variations count the distinct roots in any rational
interval. The elementary proof and treatment of multiple roots
are given in [Coste, Section 1.1, Theorems 1.1--1.2](https://users.fmf.uni-lj.si/cimpric/courses04/seminar/SAG.pdf):
at a root of the first polynomial the variation drops by one;
at an intermediate zero its two neighbors have opposite signs,
so the variation does not change.

Acquire a strict Cauchy bound $R$ for the roots of $\Delta'$,
for example an integer larger than
$1+\max_{i<3}|[\Delta']_i/[\Delta']_3|$.
Starting from $(-R,R)$, bisect only intervals containing at least
one real root of $S$. Record a root at a rational splitting
point separately. Endpoint sign limits can be computed from the
first nonzero derivative there, so all open-interval root counts
are exact. Stop each occupied interval when its width is at most
$1/4$. At most three occupied intervals or recorded singleton
roots are needed at each level. A terminal interval may contain
several close roots; this causes no problem.

For each final interval or singleton, list the integers at
distance at most one from it, and evaluate $\Delta$ exactly
at those integers. This is a constant-size list.
It is complete: $\Delta$ tends to positive infinity in both
directions, so it attains a minimum on the integers. If an
integer minimizer $j$ were farther than one from every critical
root, $\Delta'$ would have a constant nonzero sign on
$[j-1,j+1]$, making one adjacent integer strictly smaller.
Thus some integer minimizer appears in the list. There is a
negative integer value if and only if one of the tested values
is negative.

If linear constraints on $j$ were imposed in Section 4, they
give an integer interval, possibly empty or unbounded. Retain
the critical-point candidates lying in it and add its finite
endpoint integers. The same minimum argument is complete:
an interior integer minimizer has both neighbors available,
while a boundary minimizer is explicitly tested.

For completeness, let $L$ be the bit length of the supplied
quartic coefficients. The bound $R$ has $O(L)$ bits, so only
$O(L)$ bisection levels are needed to reach width $1/4$.
At each level there are at most three occupied cells.
The Euclidean sequences have degree at most three and hence
use a fixed number of rational arithmetic operations on
polynomial-bit coefficients. Their evaluations at the dyadic
endpoints likewise have polynomial bit length. The candidate
integers have $O(L)$ bits and are tested by exact integer
arithmetic. This proves the bit bound directly, without a
root-separation assumption or enumeration up to $R$.

For a passing $j$, negative discriminant gives exactly one
real embedding of the primitive cubic field. If $e$ is its
positive content, then $\mathrm{Disc}(F_j)=e^4\mathrm{Disc}(f_*)$,
so removing content leaves the sign unchanged.
If no candidate passes, no member
of the acquired progression has the required signature.

## 6. The two units, common map and complete scope

Let $\alpha$ be a root of a passing primitive cubic.
For $i=1,2$ form

$$
               \Phi_i(Z)=F_j(P_i-ZP_0)/g.
$$

Because $g$ divides $D_{0i}^2$, the common-value theorem makes
$\Phi_i$ integral, with constant coefficient one and leading
coefficient $-1$. The ratio $\eta_i$ from Section 1 is a root.
The inverse Mobius formula shows that it generates the cubic
field, since $D_{0i}\ne0$. Consequently $-\Phi_i$ is its monic
minimal polynomial, and $\eta_i$ is an acquired global unit
of norm one with an explicit integer-polynomial inverse.

There is a common monic order without any content inverse.
Acquire $Q_0$ with $\det(P_0,Q_0)=1$, and write

$$
 P_i=U_iP_0+q d_iQ_0,\qquad
 (r,Q)=R P_0+S Q_0.
$$

Here $\gcd(d_1,d_2)=1$ and $S=G_0$ is a verified unit.
The exact determinant normalization gives

$$
 H(X,Y)=F_j(XP_0+YQ_0)
       =q^2X^3+qBX^2Y+CXY^2+E_0Y^3,
$$

$$
 J(X,Y)=X^3+BX^2Y+CXY^2+qE_0Y^3,\qquad
 H(X,qY)=q^2J(X,Y),\qquad J(U_i,d_i)=1.
$$

The acquired divisibility $q\mid[X^2Y]H$ follows from
$q\mid d_i[X^2Y]H$ for both $i$ and their Bezout relation.
Let $\beta$ be a root of the irreducible monic $J(T,1)$.
Then the same field and ratios are represented by
$\eta_i=U_i-d_i\beta$ in $\mathbb Z[\beta]$.
Their multiplication matrices have determinant
$J(U_i,d_i)=1$, so integer adjugates acquire both inverses
in this one order.

Finally the literal identities are

$$
             J(qR,S)=qF_j(r,Q),\qquad
             G_i=U_iS-qd_iR.
$$

The acquired congruence from Section 4 and the inverse of $S$
give one map

$$
 \mathbb Z[\beta]\longrightarrow\mathbb Z/N\mathbb Z,\qquad
 \beta\longmapsto qR/S,\qquad
 \eta_i\longmapsto G_i/G_0.
$$

This map needs no inverse of $q$, content, determinant or
leading coefficient. It contains both actual units and their
inverses, rather than two separately chosen pairwise maps.
The signatures agree under the invertible rational coordinate
change; explicitly $\mathrm{Disc}(H)=q^2\mathrm{Disc}(J)$.

All matrix, polynomial, gcd, CRT and signature operations above
have polynomial bit cost in the written input. If desired, the
[elementary cubic reader](elementary-cubic-unit-readout.md)
then acquires a primitive odd-coefficient relation between the
two actual units in polynomial bit work. Under the independent
saved-root premise from Section 1 its private comparison gives
a proper semiprime factor with conditional probability $1/2$.
All choices before that comparison are public.

This is a complete decision and acquisition operation for the
supplied anchors, maximal admissible target and specified
parity/monic-root requirements. A failed lattice or signature test is
a charged failed proposal, not evidence about its frequency.
For other point laws the explicit parity test can also fail.
Both point inputs are now acquired; the unresolved
source estimate concerns integral target compatibility and the
existence of a negative quartic member for those actual points.

## 7. The literal whole-attempt admission event

For a fixed semiprime with two distinct odd prime factors, one
complete attempt first uses the shared-prime source to acquire
two seeds with one prime denominator, then acquires the three
direct-prime points with their charged environment restarts.
Alternatively the separate-seed and composite-label source is
valid, with its own literal attempt law.
The attempt acquires the maximal target and runs
the complete cubic decision procedure, followed, on admission,
by the elementary relation reader and one private comparison.
Any early proper factor terminates successfully. A failed
common-target or signature test restarts the whole attempt
with fresh saved seeds and public randomness.

Let $n$ be the bit length of $N$. The seed acquisition has
polynomial expected work. The point source has a uniform
polynomial conditional cost for every acquired label, including
its failed environments. All coordinates, normal forms,
quartic coefficients, candidate integers and reader inputs
have polynomial bit length. The remaining operations above
are polynomial in that length. Consequently a proved
polynomial $C_N=\mathrm{poly}(n)$ bounds the mean complete-attempt
work, including attempts that fail either remaining gate.
This bound does not depend on their success probability.

Define $\sigma_N$ to be the probability, under this exact whole
attempt law, of reaching a common cubic with the acquired maximal
target, integral equal-value interpolation and a negative
quartic member, without an earlier factor exit. This is one
joint event. It includes the actual seed and point laws and
their completion, rather than multiplying independent gate
probabilities. Target selection and parity have no rejection
on a completed nonfactor point input; the two arithmetic
admission tests are the unresolved ones.

Conditional on this public event, the two corrected private
fibers remain independent and complete, including for the
correlated public images of the shared-prime source. The reader succeeds
with probability $1/2$. Hence, if $\sigma_N>0$, fresh attempts
give the exact conditional-cost consequence

$$
                         \mathbb E T\le\frac{2C_N}{\sigma_N}.
$$

No independence between one attempt's work and outcome is
needed: summing its unconditional mean work over the geometric
sequence of fresh attempts gives this bound. Earlier factor
exits can only improve it.

For the preferred direct-prime attempt's independent point law, the separate
[bounded-relation count](independent-anchor-admission-bound.md)
proves $\sigma_N\le\mathrm{poly}(n)/N$, including when the
polynomial-height cubic is selected after all three points.
Consequently this law cannot provide an inverse-polynomial
admission lower bound. The conditional cost inequality above
remains valid; it gives no improved complete factoring rate.
The admission upper bound does not count early proper-factor
exits and is not a lower bound on total factoring work.
A construction using correlated or adaptively chosen points
would require its own acquired joint law and analysis.
No new Lean complexity theorem is asserted.
