# One extra helper gives a complete selector for a supplied interpolant

**Source status.** The subsequent
[component target-count theorem](component-unit-seed-count.md) proves
that every completion satisfying this note's input conditions is
irreducible. This includes all nonconstant interpolants. The factor-linked
selector and rank implications below are retained as conditional algebra;
their reducible input is empty here, so no useful candidate rate is sought
for this family.

A changed, nonconstant seed interpolant can be handled without searching
an unbounded completion parameter. For even $s\ge2$, use
$h=3s/2+1$ separated linear helper constraints. Every supplied integral
interpolant satisfying those constraints and the actual seed-unit
conditions has a complete reducible-parameter test with at most one
rational candidate. A nonzero slope is guaranteed, independently of
the interpolant's coefficients.

Every selected modular-root component of a retained reducible candidate
supplies at least three independent seed directions when $s\ge4$,
or two when $s=2$. The shared-batch readout therefore succeeds with
probability at least $3/4$, respectively $1/2$. These are conditional
readout probabilities, not source-admission estimates. The later
target count excludes every such candidate for these inputs; the
selector's conditional algebra remains available for other applications.

The [extended Lean core](prime-helper-selector-formalization.md)
checks the actual offset factorization, affine remainder and
forced rational candidate. The nonzero-slope theorem, input
construction, component rank and expected-work bounds remain
ordinary proofs.

## 1. Actual inputs and the changed completion

Fix $N=pq\ge5$ for distinct odd primes. Supply even $s\ge2$,
distinct integers $C_i\ge2$ that are units modulo $N$, and saved roots
of the public images $R_i=C_i\pmod N$. Conditional on the complete
preceding history and the current public data, these roots are
independent uniform members of their four-element fibers. All source
and interpolation choices use public images and independent public
coins.

Set

$$
 h=3s/2+1,\qquad b=h+1,\qquad d=2s-h=s/2-1,
 \qquad k_i(Y)=Y^2+C_iY-1,\qquad H=\prod_i k_i.
$$

Choose distinct positive integer labels $\ell_j$, let $a_j=N\ell_j$,
and put

$$
                         B(Y)=Y\prod_{j=1}^h(Y+a_j).
$$

The choice $\ell_j=j$ is allowed and needs no prime search.
The helper nodes $0,-a_1,\ldots,-a_h$ are separated by at least five.

The source must actually acquire an integral polynomial $S$ with

$$
 \deg S\le2s+h,\qquad S(0)=S(-a_j)=1,
 \qquad \mathrm{Res}(S,k_i)\in\{1,-1\}\quad(1\le i\le s).
$$

These are exact verified conditions. One existing interface supplies
$S\bmod k_i=Y^{2e_i}$ for an acquired signed exponent tuple; since
the quadratic coordinate has norm $-1$, those remainders have norm
one. More general supplied unit remainders also suffice. This note
does not replace the acquisition of $S$ by an oracle.

For every integer $t$, form

$$
                    F_t=S+BH(Y+t),\qquad
                    D=\deg F_t=2s+h+2.
$$

It is monic, has constant one, preserves every supplied seed
remainder, and takes value one at every helper node. Its modular
root condition is acquired exactly:

$$
                    t\equiv t_0:=-1-S(1)H(1)^{-1}\pmod N,
$$

because $B(1)\equiv1\pmod N$ and $H(1)=\prod_iC_i$ is a unit.
The actual candidate below must satisfy this congruence; it is not
treated as a uniform integer lift.

## 2. The coefficient equation comes from actual factors

All the helper values of a monic irreducible factor of $F_t$ are
integer signs. Input differences exceed two, so the signs agree.
As in the [helper component selector](prime-helper-component-selector.md),
every such factor has the form

$$
                         f=\epsilon+B U,
                         \qquad\epsilon\in\{1,-1\},
$$

with $U$ monic integral and $\deg f\ge b$.
Since $D<3b$, a reducible completion has exactly two irreducible
factors, counted with multiplicity. Their constant signs agree, and

$$
 F_t=(\epsilon+BU)(\epsilon+BV),\qquad
                         \deg U+\deg V=d.
$$

The polynomial $S-1$ vanishes at all the helper nodes. Monic division
therefore acquires

$$
                        A=(S-1)/B\in\mathbb Z[Y],
                        \qquad \deg A\le2s-1.
$$

Expanding the actual factorization and canceling $B$ gives

$$
                         A+H(Y+t)=\epsilon(U+V)+BUV.
$$

Acquire the two monic remainders

$$
                     R=\mathrm{rem}_B H,\qquad
                     W=\mathrm{rem}_B(A+YH).
$$

Every reducible parameter must satisfy the literal affine equations

$$
                         W_j+tR_j=0\qquad(d<j<b),
                         \quad R_j=[Y^j]R,
                         \quad W_j=[Y^j]W.
$$

The factor argument includes repeated factors and does not assume
that a generic member of the pencil is irreducible.

## 3. At least one slope is nonzero

Suppose every displayed slope vanished, so $\deg R\le d$.
If $d=0$, then $s=2$ and $\deg H=4<\deg B=5$, whence
$R=H$ has degree four, a contradiction.

If $d\ge1$, monic division gives

$$
                    H=BQ+R,\qquad
                    \deg Q=d-1,\quad\deg R\le d.
$$

Multiplication by $Y$ or by a positive linear factor $Y+a_j$
does not increase coefficient sign variations. For the latter
claim, if the input coefficients are $q_i$, each nonzero output
coefficient $a_jq_i+q_{i-1}$ has the sign of one of its two input
coefficients. Choosing such indices in $\{i-1,i\}$ gives a
nondecreasing index sequence, with opposite signs requiring distinct
indices. The output cannot have more variations than the input.

Thus $BQ$ has at most $d-1$ variations. Changing its lowest
$d+1$ coefficients by adding $R$ gives at most

$$
                          (d-1)+(d+1)=2d=s-2
$$

variations in $H$. But $H$ has $s$ distinct positive roots, one
in $(0,1)$ from each quadratic. Descartes' rule gives a
contradiction. At least one $R_j$ with $d<j<b$ is consequently
nonzero for every supplied $S$.

Choose one such index and acquire

$$
                              t_*=-W_j/R_j\in\mathbb Q.
$$

Check all remaining equations, integer membership, the original
modular root congruence, and the actual rational factorization of
$F_{t_*}$. If any required test fails, the reducible modular-root
family is empty. If all pass, it is the complete family, containing
this single parameter. No integer-height scan or extra parameter
search remains.

The proof differs from the $S=1$ specialization: the added
polynomial $A$ changes the constant terms of the affine system.
The positive-root argument guarantees a nonzero slope for the new
helper count; it does not assert that its candidate is successful.

## 4. Every retained component has a constant batch readout probability

The [certified helper-rank theorem](prime-helper-relation-acquisition.md)
applies to each irreducible factor $f=\epsilon+BU$.
Writing $u=\deg U$, it gives helper free rank at least $b-u$
for $u>0$, and $b-1$ for $u=0$. Actual real embeddings and
strict logarithm-matrix dominance prove these bounds; they are not
an independence assumption on the supplied list.

Since each component has degree $b+u$, its generated seed-and-helper
group has free rank at most $b+u-1$. The exact relation lattice
projected to the seed coordinates therefore has rank at least

$$
                     s+1-2u\quad(u>0),\qquad s\quad(u=0).
$$

Both quotient degrees lie between zero and $d=s/2-1$. For
$s\ge4$, each component thus has projected rank at least three.
For $s=2$, both quotient degrees are zero and the rank is two.

The seed units are actual global units in every component: the full
resultants $\mathrm{Res}(F_t,k_i)=\mathrm{Res}(S,k_i)$ are integer
units, so each component resultant is an integer unit as well.
The helper values and constant term give the other unit inverses.
Factoring the retained completion and taking gcds of its component
values at one returns either a proper factor of $N$ or a component
with the full modular root. All its helpers specialize to one and
its seed units to the original $R_i$.

Acquire its full exact relation lattice and project to the original
seed exponents. The [saturated shared-batch readout](saturated-seed-relation-basis.md)
then gives success probability at least $3/4$ when $s\ge4$,
or $1/2$ when $s=2$. Every selection before this readout is public,
so its required conditional private-root law is preserved.

## 5. The elementary one-step block does not supply this input

The constant specialization $S=1$ cannot pass this selector: its
helper count exceeds $3s/2$, where the
[constant-interpolant family](prime-helper-component-selector.md)
is irreducible for every parameter. The
[sharper boundary exclusion](boundary-helper-factor-geometry.md)
also closes the preceding helper count. The later component count
closes all compatible nonconstant interpolants as well. The following
one-step calculation remains a separate explicit compatibility lemma.

The existing integral block direction has literal remainders $Y^2$
on one nonempty seed block and $1$ on its complement. It does not
automatically provide the many new helper values.

Fix $a\ge2$ and $C\ge2$. If an integral polynomial has remainder
$Y^2$ modulo $k_C=Y^2+CY-1$ and has value one at $-a$, then

$$
                         a^2-aC-1\mid a^2-1.
$$

The divisor is nonzero and coprime to $a$. Subtracting it from
$a^2-1$ consequently shows that its absolute value divides $C$.
For $C\le a-2$ it is at least $2a-1>C$; for $C\ge a+2$
its absolute value exceeds $C$ by at least $a-1$. Hence the
necessary and sufficient integer condition is

$$
                              C\in\{a-1,a,a+1\}.
$$

Sufficiency for this compatibility statement follows directly by
substitution, or by choosing the integer quotient at $-a$.
For actual helper centers $a=N\ell$, the source's unit condition
also excludes $C=a$. Two distinct helper centers are at least
five apart, so their three-element sets do not intersect. Thus
no seed with this literal remainder $Y^2$ can meet value one at
both centers.

This excludes only the unshifted zero/one exponent pattern. It does
not exclude higher block powers, other common shifts, other unit
remainders, or a different simultaneous interpolation source.
It identifies why the already acquired one-step block certificate
alone is not an input constructor for Sections 1--4.

## 6. Charged acquisition and scope of the conditional transfer

For supplied explicit $S,H,B$, every remainder, affine coefficient,
candidate, congruence, rational factorization, relation and readout
operation above has polynomial bit cost in the expanded input.
The numerator and denominator of $t_*$ are acquired coefficients
of polynomial bit length. No hidden order, unit-basis or integer
factorization oracle is used.

The existing [simultaneous integer interpolation](several-kernel-unit-readout.md#6-a-literal-helper-block-for-the-current-interpolation-source)
decides an explicit prescribed-degree coefficient system by HNF.
The [integral period kernel](integral-exponent-period-kernel.md#8-appending-exact-linear-helper-values)
acquires compatible exponent families only after its actual full
period tests, and its expanded numerical exponent cost remains
charged. The [short-exponent method](short-integral-exponents.md)
can use appended linear helper components within its proved scope.
These are valid input mechanisms when their stated tests and costs
are met; none establishes a useful nonconstant $S$ or candidate
frequency for the present family.

In particular, an unsuccessful interpolant search, failed period
test, excessive exponent, failed unit condition, or rejected scalar
candidate is part of a complete proposal, not free preprocessing.
Suppose every reached complete proposal has conditional expected
work at most $\mu$, and with conditional probability at least
$\rho>0$ it returns a proper factor or a retained candidate with
the stated fresh seed law. Then the whole expected work is at most
$4\mu/(3\rho)$ for $s\ge4$, or $2\mu/\rho$ for $s=2$.
This follows from the actual batch success probability and charges
all failures without assuming independence between work and success.

The later component count proves that the retained-candidate event
is empty here. Any positive $\rho$ in this conditional transfer
would therefore have to come from independently proved early factor
exits; this selector supplies no such estimate. It remains a complete
acquired operation on the supplied data, with no successful reducible
candidate under the stated source conditions.
