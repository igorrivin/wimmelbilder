# Critical path to unconditional classical semiprime factoring

The main target is polynomial expected bit work, or
$`n^{O(\log^{\ast}n)}`$, for a complete factoring algorithm.
Recursive probes can call the new algorithm itself on strictly smaller
integers. The complete bound must charge preparation, unsuccessful
probes, useful-relation acquisition and final readout.

The [integral-trace transition](quadratic-algebra-state-compression.md)
now constructs a cubic model from a supplied reciprocal label without
factoring that label. On accepted branches it preserves the full private
root fiber and returns an integral trace coordinate, an actual order and
an invertible square ideal. No mod-4 unit-order search is needed.
The first optional recursive call factors the computed output ideal norm
after gcd and size guards. That norm need not decrease. Normalization
leaves unit index at most two, so repetition supplies no fresh large index.

The [compact reader](compact-square-kernel-readout.md) handles supplied
polynomial-bit multiplicative cochains without expanding their powers.
[Full-pool recombination](full-pool-unit-recombination.md) computes the
integer kernel of the acquired certified factor presentation, with no
block-support cutoff. Noninvertible refinement can leave actual ideal
relations outside that kernel. Original-tag and rational probe-part
filters give a public root when their joint certificate exists.

[Asymmetric-prefix probes](asymmetric-prefix-lattice-probes.md) lower
the norm envelope under their dimension and block guards. Compact
readout can keep the original simple monogenic model: a written integral
atom from the rebuilt order has an integer trace numerator divided by
the old unit derivative. The new power-basis derivative is not inverted.
All conversion work stays charged in the old written input. The missing
step remains a productive move and a complete cost for the adaptive run.

For $`m=O(\log n)`$, the
[original-seed square anchor](original-seed-square-anchor-source.md)
has polynomial expected preparation, with no preceding factorer calls.
It places the supplied original root fiber and the helper records in one
field. Original-helper carries and box probes have
$`O(\sqrt n\log n)`$-bit recursive operands. A relation containing
the original row transports its saved root to an explicit signed integer
of $`O(\sqrt n\log n)`$ bits, without requiring the helper rational
columns to cancel at that stage. The construction and transition are
proved; a useful original-row hit and a complete stopping bound remain
to be acquired.

For $`m=O(\log n)`$, the earlier [subpower record schedule](subpower-record-probe-source.md)
uses $`A_j`$ only on $`O(n^{1/3})`$-bit source records. Its
linear box probes and original-record carry probes have
$`O(n^{2/3}\log n)`$-bit norm operands, charged to the new stage
$`A_{j+1}`$. The AP targets arrive fully factored; all rejected source
attempts are included. Thus preparation has exponent $`\alpha_j/3`$
when $`A_j`$ has exponent $`\alpha_j`$. Completing the stage still
requires a useful-relation and stopping bound, with the actual probe
budget charged.

The [separated record compiler](short-residue-record-refinement.md)
retains $`m=\lfloor d_0/100\rfloor=\Theta(\sqrt{n/\log n})`$
exact square-norm records in one final field. The preceding factorer
$`A_j`$ handles only square-root-size source and determinant operands.
Selected target roots have at most $`\lfloor n/16384\rfloor`$ bits;
every later box norm has at most $`\lfloor n/512\rfloor`$ bits.
These calls can use the new complete stage $`A_{j+1}`$ itself.
Short residue searches and separated slopes give the explicit height
bounds; three new Lean claims check the finite derivative search.

For the fixed-polylogarithmic-width variant, a
[carry probe](carry-ideal-support-removal.md) constructs a new ideal
representative coprime to the old ideal and transports its retained root.
Its residual norm is another $`n/512`$-bit recursive operand; two new
Lean claims check the actual ideal-generator equality. That probe's
cost bound is not transferred to the growing-width variant. The
construction and probe still need a complete useful-relation and
stopping argument before they imply a lower factoring exponent.


The [full two-Sylow probe](full-two-sylow-annihilator-capture.md)
and [cached update](full-two-sylow-probe-cache.md) remain one possible
component: they handle even local orders and retain public work across
probes. Their unresolved contraction rate is specific to that route,
not a restriction on the staged construction being sought.

The [supplied-field square kernel](polynomial-number-field-square-kernel.md)
has deterministic polynomial cost in the total written input, including
growing field degree, using Cureton–Thorner's universal zero-free theorem.
The [analytic derivation](smoothed-prime-ideal-estimate.md) supplies an
explicit constant and cutoff; the external verification and five finite
local claims have a separate [scope](polynomial-kernel-formalization.md).
Acquiring a useful dependency under an actual factoring source remains
the next arithmetic task.

The [public shear](random-shear-coefficient-source.md) now supplies
equivalent forms with fewer than $`3n/4`$ bits per coefficient and
uniform mean $`O(\log n)`$ distinct coefficient primes. Its public
cap has constant admission, with rejected factorizations fully charged.
The same note gives a precise sufficient class-root reader hypothesis
and a conditional $`n^{O(1+\log\log\log n)}`$ complete-cost proof.
That reader must work on the supplied nonreduced representation and
its records under the stated cost bound. The reader has not been
acquired, so this calculation does not change the complete bound below.

The strongest [complete cost bound](joint-parameter-complete-descent.md)
is now $`L_N[1/3,72935/852]`$, with leading constant between 85 and 86.
This joint parameter change retains all source work, rejected attempts,
recursive calls and the original reconstruction. It improves the
leading constant; lowering the growth exponent remains the active
arithmetic target below.

The [class source on arbitrary inputs](all-order-class-source.md)
now has polynomial expected preparation work, without factoring the
input or its conductor. In its unpreempted experiment, each public
square retains the full class-half fiber with probability ratio at
most two. A public guard makes every displayed coefficient
$`n/2+O(n/\log n)`$ bits. Optional complete coefficient records need
only three calls at that size after source completion. The
[semiprime source](two-discriminant-class-source.md) retains its sharper
$`n/2+O(\log n)`$ cap and exact uniform fibers.
The next operation is an independently acquired class half, with its
complete cost charged. The inspected conic constructions still need
original-discriminant data; the source and its coefficient factorizations
do not yet acquire that operation.

The [rationally calibrated square-unit family](endpoint-rational-square-calibration.md)
now supplies an explicit global square, rather than only eligible unit
classes. Its calibration is $`x=tB(t),\ c=B(t)^{-2}`$ with
$`B(t)=2t^2+2t+1`$. After trial division through eleven, at
least $`1/16`$ of input squares admit a good parameter.
The next operation on this branch is to find $`t`$ for a
**supplied** $`R=B(t)^2`$, using only public data. A complete
inverter on admitted images would give expected factoring work at most
$`32\mu_N`$, provided its complete mean cost $`\mu_N`$
is charged on all inputs. Choosing $`t`$ first already gives its
root and does not preserve an independent original-root comparison.
The quartic still contains an $`n`$-bit coefficient; a smaller
recursive operand has not been acquired.

A [square-coefficient source](endpoint-square-coefficient-source.md)
is now acquired with polynomial mean work. Sign and unit-value arguments
prove irreducibility for every integer coefficient of the selected sign,
so the coefficient can be chosen as an actual square. Public square
corrections return a factor, a modular square certificate or the field
within at most two epochs in expectation. Lifts equal to one modulo
eight retain dyadic splitting for this wider coefficient family.
The explicitly acquired square coordinate has zero new original
incidence; its normalized class is the old product class.
The next target is a useful global relation under this actual changed
law, rather than an additional readout assumption. Twelve finite and
algebraic claims are Lean-checked; the returned-field rate is not supplied.

For the earlier coefficient law $`C\equiv2\pmod4`$, the
[exact dyadic calculation](endpoint-dyadic-squareclasses.md)
removes a local obstruction. Publicly choosing
$`w_i\equiv R_i\pmod N`$ and $`w_i\equiv1\pmod4`$ preserves
the original images and private fibers in polynomial work. All supplied
units are then locally square at two and positive at the real place;
their global squareclasses are everywhere unramified.
If the constructed field's class-group two-rank is below $`k`$, a
useful parity follows. No such bound for this actual family is known.
The [fresh uniform lift bound](endpoint-random-lift-square-bound.md)
shows why broad random scalar lifts do not supply it: for fixed weights,
their useful probability is at most
$`c\,2^{591k+472}(\Lambda+1)^{10}/\sqrt T`$, with the explicit
coefficient-height bound $`\Lambda`$ in that note.
For $`T=N`$ and $`k=O(\log n\,\log^{\ast}n)`$, this is too
small for the desired slow-growth expected-work bound.
This statement does not estimate the canonical scalar choice.
The next arithmetic construction must choose useful global relations
with a paid rate while retaining the original root law.

A [common field for an arbitrary list](common-field-endpoint-source.md)
is now acquired in deterministic polynomial work. For $`k\ge1`$
distinct unit residues different from one, the construction returns
a proper factor or a one-real field of degree $`2k+1`$ with
$`k`$ norm-one units having exactly those images. It acquires a
simple modular map and preserves the supplied original root fibers.
The ambient unit rank is $`k`$, so the next arithmetic target is
a useful square parity under this actual source, or additional useful
directions without a matching rank increase. For
$`k=O(g(n)\log n)`$, testing the $`2^k`$ products individually
costs $`n^{O(g(n))}`$. An inverse-$`n^{O(g(n))}`$ useful rate
would therefore close that expected-work target.
The five finite polynomial certificates are Lean-checked. Five further
[field-algebra theorems](endpoint-field-algebra-formalization.md) now
derive actual integer/rational irreducibility and actual global units
in the integral closure. They verify the acquired algebraic structure;
the useful-relation rate remains the arithmetic target.

The [known-square point construction](known-square-parent-lifts.md)
now raises supplied short parent values to at least
$`L=\lceil N^{1/d}\rceil`$ using distinct small auxiliary primes.
It acquires primitive points and all square corrections with
$`O(n/d+\log(m+2))`$-bit operands and polynomial expected work.
The weights are pairwise coprime, so the points and the prescribed root
span the entire integer lattice. This distinction matters: a common
auxiliary base can be removed by a lattice normalization, restoring the
old short-value bound. The endpoint construction acquires compatible
values and signature at rank equality; a relation forced by rank
requires a stronger completion. The five finite point claims are Lean-checked;
this operation alone changes no complete factoring exponent.

The [universal cubic unit source](principal-anchor-unit-compiler.md)
now acquires one nontrivial norm-one global unit for **every** supplied
unit residue in deterministic polynomial bit work. Its field has one real
embedding, its coefficients have $O(n)$ bits, and its public evaluation
map has a unit derivative. A saved square-root fiber is preserved exactly.
Thus acquiring a single unit needs no admission estimate. The next source
must acquire a useful square relation, for example through sufficiently
many independently retained units in the same field. One unit in a
rank-one group does not supply that relation.

The [canonical-source admission audit](universal-cubic-square-admission.md)
now bounds its actual global-square fraction by $7560/\sqrt N$.
The specified fresh repetition, including its initial gcd exits, requires
$\Omega(\sqrt N)$ trials on balanced inputs. Thus the next construction
must change the joint relation or source law; repeating this one-unit
test does not improve the complete bound.

The [deterministic parent-point compiler](deterministic-parent-point-source.md)
now gives primitive points with $`Qa_i-rb_i=-p_i`$, rational cofactor
one and $`0\lt |D_{ij}|\lt5P_{\max}`$ in polynomial work.
The [calibrated common-field test](calibrated-prime-target-bound.md)
also uses the required root $`F(r,Q)=0\bmod N`$: a primitive
one-real degree-$`d`$ completion with at least $`(d+3)/2`$ equal-value
points and actual global-unit ratios must satisfy
$`N\le(2P_{\max})^d`$. The old short-parent schedule violates
this condition, even for an arbitrary common target.
The next construction therefore needs larger rational values, a changed
degree or a different atom law. Full-size prime labels carrying
independently retained original seed rows, together with genuinely
variable point offsets, remain a concrete route.
The [growing-degree unit reader](growing-degree-unit-interpolation.md)
is polynomial in its expanded input; acquiring the common field,
signature and original useful incidences is the arithmetic task.
The [nine finite Lean claims](deterministic-parent-formalization.md)
separate the compiler and inequalities from the ordinary global-unit
divisibility argument.

The [angular batch](angular-cluster-point-source.md) now acquires many
distinct points in one narrow cell at $`O(m/\delta_0)`$ geometric
proposals under the fixed eligible set's actual density promise.
The computed cell count gives $`|D_{ij}|/\ell\le C m/\delta_0`$,
so all quotient factor records are polynomial when $`m,\delta_0^{-1}`$
are polynomial. This changes the acquired point geometry without a
thin-strip smoothness estimate. The next compiler still needs compatible
common values and independent original seed incidences; this batch
does not supply either by changing the eligibility predicate. The
[thirteen finite Lean claims](angular-cluster-formalization.md) check
the occupancy and actual point-fiber estimates.

The next joint source must control both point geometry and original
seed incidence. The [real-center bound](real-center-point-bound.md)
requires $`M\ge(V\delta/2)^d`$ for $`(d+3)/2`$ common bounded
values with denominators at least $`V`$ and slopes separated by
$`\delta`$ in a field with one real embedding. Narrow angular
clusters or unequal denominators remain available. The
[explicit cubic compiler](prime-target-cubic-compiler.md) acquires
three primitive prime targets and the required signature in polynomial
work, but its two units are $`\eta,\eta^3`$ from one saved square.
Their kernel has zero incidence on that original seed. Thus a
bootstrap needs a paid joint construction preserving independent
seed choices, not only a count of equal-value points. The
[eight finite proofs](prime-target-geometry-formalization.md)
check the geometric inequalities and actual cubic algebra.

The [odd-field tensor calculation](odd-field-norm-pooling.md) now
computes the full square kernel at the sum of the separate reader
costs. It also fixes the next source choice: the actual square-norm
ratios from independently acquired fields have a direct-sum kernel.
They do not acquire new cross-field relations through the full tensor.
To obtain new cross-field directions from these square-norm ratios, the construction
must acquire additional shared structure, such as a controlled common
field, subfield or compatible component, with its actual costs and
original seed incidences. Other atom laws may have nontrivial rational
norm pooling. The [four checked statements](odd-field-norm-pooling-formalization.md)
derive this criterion from the actual determinant norm.

The [clustered cubic](clustered-cubic-unramified-source.md) now supplies
two original saved-seed incidences in a field with one real embedding,
at polynomial construction and readout cost. Its
[actual admission calculation](clustered-cubic-admission-bound.md)
proves $`\tau_N\le\mathrm{poly}(n)N^{-1/3}`$ for its specified
prime-calibrated law. On large balanced inputs, counting its earlier
gcd exits also gives the lower bound $`N^{1/3}/\mathrm{poly}(n)`$
for the expected work of fresh repetition of that procedure. The next source must change
the coefficient law or the arithmetic operation. The acquired cube
core $`a=ur^3`$ makes that next constraint explicit; it does not
supply a favorable rate. The [ten checked claims](clustered-cubic-formalization.md)
cover the finite source algebra and actual gcd decomposition.

The [short prime cluster](short-prime-cluster-source.md) now acquires
three prime coordinates in a polynomial window with both complete
saved-root fibers, at polynomial expected work. It supplies
[two unramified classes in one degree-seven field](clustered-square-ideal-source.md),
with independent original seed incidences and an actual polynomial
construction of their square ideals. Three polynomial square tests
find the useful kernel. For its raw nonzero probability $`\tau_N`$,
the complete repetition bound, when $`\tau_N>0`$, is $`2\mu_N/\tau_N`$ with
$`\mu_N=\mathrm{poly}(n)`$. The next arithmetic estimate must bound
that probability or acquire a source bias that improves it; local
conditions and short determinants alone supply no such bound.
The [twenty Lean statements](clustered-source-formalization.md) check
the conic chart and actual ideal algebra.

The current priority is an actual bootstrap lowering $\alpha$,
rather than another optimization of the leading constant.
The intended slowly growing bound is written directly as
$n^{O(\log^{\ast}n)}$. Its [existing recursive criterion](log-star-shared-bootstrap.md)
requires a shrinking arithmetic parameter and uniform conditional
costs; fixed-round improvements with uncontrolled constants do not
instantiate that criterion.

The [conic unit-source audit](conic-unit-source-parity.md) closes one
specific unit-first candidate. It acquires a one-real cubic and a
norm-one unit with a complete four-root modular fiber at polynomial
mean work, but its supplied unit is never a field square. The exact
integer trace equations force an even parameter, whereas this source
uses an odd parameter. Five finite Lean statements check the identities
and parity argument. The active joint-source task must supply another
independent useful direction; this candidate's inverses or powers do
not add one.

The [complete number-field reader](number-field-square-kernel.md)
is now complemented by a
[degree-flexible one-point source](degree-flexible-planted-point.md).
For a fixed polynomial-time computable odd schedule $`d\to\infty`$
with $`d^2\mathrm{bitlength}(n)=o(n)`$, the latter costs
$`P_d(n)(1+\overline T_A(8\lfloor n/d\rfloor))`$ in complete mean.
The larger rational cutoff and adaptive algebraic shell are acquired
operations. Each point still receives a newly sampled field. The next
operation must acquire useful points together in one field, or reduce
their terminal squareclass support; the retained sufficient row budget
still contains $`\exp(\Theta(n/d))`$. Optional factor records alone
do not change that source probability.

The [polynomial number-field reader](polynomial-number-field-square-kernel.md)
acquires the entire square-product kernel and exact basis roots in
deterministic polynomial work in the total written input, including
the field degree, using the external universal zero-free theorem.
The [analytic appendix](smoothed-prime-ideal-estimate.md) proves the
smoothed error with constant 20 and the common cutoff
$`X=(64\Lambda)^{64}`$ for all binary products. Integer traces and the
original trace Gram matrix bound every extracted root's coordinates
directly. The earlier factorial-degree construction remains independent
of this new analytic input. The reader does not provide the required
useful-parity probability.
The [formal scope](polynomial-kernel-formalization.md) distinguishes
five finite local claims—two exhaustive-loop and three weight, sum and
cutoff claims—from the ordinary analytic and bit-cost proof and the
external theorem's verification.

The [exact norm-bootstrap audit](balanced-norm-bootstrap-audit.md)
now gives a concrete check on the proposed next operation. The complete
conic square criterion has polynomial written certificates, but its
simple modular root already acquires a square root on the original
$`N`$. Using an original-size factorer there is not a smaller child;
planting the saved root fixes that row's relative sign. These conclusions
concern the stated construction, not all possible source laws.
A complete uniform recurrence at the existing
$`O(\sqrt{n\log n})`$ child size would already close polynomially.
The [four checked finite statements](norm-simple-root-formalization.md)
make the denominator and common-sign steps explicit.

For $`N=pq`$ with distinct odd primes, the new
[two-block trial](balanced-two-block-unramified-source.md)
acquires two unramified classes in one monic degree-thirteen field,
or returns a factor, at polynomial complete mean work. Balanced prime
anchors make the two prescriptions compatible. Three polynomial square
tests find their complete two-generator kernel. If $`r`$ is the class
rank, the retained independent incidences give factor probability
$`1-2^{-(2-r)}`$. Thus the next estimate is a rank-drop rate, rather
than a requirement that both individual classes vanish.

For raw probabilities $`\pi_0,\pi_1`$ of rank zero and one, complete
mean $`\mu=\mathrm{poly}(n)`$ gives the repeated-work bound
$`\mu/(3\pi_0/4+\pi_1/2)`$ when $`\pi_0+\pi_1>0`$.
The polynomial-size auxiliary menu can
also be exhausted, replacing the random-member event by coverage of
the actual anchor batch. Neither rate is supplied by shared field
membership alone. The [five Lean statements](balanced-block-formalization.md)
check the actual common form and its ideal and sign consequences.

The single-class alternative is the
[source with an everywhere-unramified square class](shared-determinant-unramified-source.md).
For $`N=pq`$ with distinct odd primes and even $`m\ge2`$, its
polynomial expected construction returns a proper factor or a monic
degree-$`2m+1`$ field and a totally positive aggregate $`\gamma`$ with an explicit
invertible square ideal. Its quadratic algebra is unramified at all
finite places and split at real and dyadic places. The degree-five
case $`m=2`$ is included. The modulo-eight source and even lifts
are acquired operations, with every failed proposal charged.

The next estimate is the vanishing rate of the resulting quadratic
character of the ordinary ideal class group under this specific law.
The element-square test is already polynomial, and a positive test
gives factor probability one half through the original nonzero seed
parity. With complete mean $`\mu_{N,m}=\mathrm{poly}(n,m)`$ and
raw vanishing probability $`\sigma_{N,m}`$, the bound is
$`2\mu_{N,m}/\sigma_{N,m}`$ for positive $`\sigma_{N,m}`$.
A polynomial $`m(n)`$ and an inverse-polynomial rate would finish
this route. Odd class number is sufficient, but no frequency or
uniform class-group distribution is supplied by the construction.
The [Lean companion](determinant-local-square-formalization.md)
checks the finite identities and local estimates; the class-field
conclusion is an ordinary theorem.

The first smaller-input component is now proved:
[one planted field value](planted-point-exponent-transfer.md) costs
$P(n)(1+\overline T_A(8192\lceil\sqrt{n\,\mathrm{bitlength}(n)}\rceil))$.
Its fixed-exponent consequence is $\alpha\mapsto\alpha/2$.
The determinant source now acquires a compatible family of as many
as $d-1$ factored values at that same component exponent. Its
alternative full-size-prime trial omits norm factor records and
has polynomial mean work. The old private-shape and explicit-base
costs are not inserted into this new source. Its own global-square
frequency is the remaining arithmetic estimate.

An acquired ingredient is now
[history-uniform prime-column refresh](repeated-shared-prime-columns.md).
Public square corrections allow every reached vector of $k$ unit
squares to enter the proved repeated-column source at
$n^{O(k)}\mathrm{poly}(m)$ expected work. All original seed
directions survive with explicit certificate pullback; a verified
factor is an allowed alternative output outside the column guards. The next
composition must make these choices reduce an arithmetic parameter,
or supply enough relations in a common structure at the improved cost.

An actual [balanced prime-coordinate source](balanced-prime-coordinate-source.md)
now acquires a different correlation. For every requested $`h\ge2`$,
it returns a factor or $`2h`$ distinct full-size unit primes with an
exact balanced integer sum, in $`n^{O(h)}`$ expected bit work. All
$`4^{2h-1}`$ private root choices survive the public law. The chart
and finite additive energy are [Lean-checked](balanced-prime-coordinate-formalization.md);
prime supply, exclusions and the complete source cost are ordinary proofs.
Thus $`h=O(\log^{\ast}n)`$ fits the intended source budget. The acquired
all-ones isotropic vector does not supply a maximal isotropic plane or
a useful squareclass kernel; that arithmetic composition remains open.

The [degree-and-cutoff retuning](smaller-degree-complete-descent.md)
lowers the strongest complete bound here to
$L_N[1/3,(9344/30)/(1-2^{-1/3})]$, with constant between 1509 and 1510.
All acquisition, recursion and reconstruction work is retained.
This settles a complete-cost improvement while leaving the exponent
question on the arithmetic source. Further degree changes must be
balanced against rational density, coefficient width and cutoff costs;
the scaled ledger alone supplies none of those estimates.

The [planted linear source](planted-linear-source.md) gives a concrete
likelihood bound: $r$ public coefficient rows cost a factor $N^r$,
so acquired rank $u$ gives comparison loss at most $N^r2^{-u}$.
It also separates compact presentations from acquired operations.
One planted row gives unequal local quotient dimensions at constant
rate, and a Boolean presentation does so deterministically; expanding
either quotient still has exponential cost. A compressed dimension
algorithm must be supplied and priced.

For a biased construction, [relative-sign mass](relative-sign-mass.md)
replaces the sufficient full-root uniformity requirement by a precise
weaker condition. A deficit of at most $c$ relative bits is compatible
with one-half extraction when the useful relation rank is at least
$c+1$. Starting from uniform relative signs, the joint-label version
retains raw admission explicitly.
The next construction must prove its own sign/disclosure law and produce
more useful relations than that law can absorb; copied helper directions
are included in the accounting.

The next shared operation is [pooling independent quadratic blocks](pooled-quadratic-blocks.md).
Integral norm descent supplies an integer unit twist and its public
twisted root for each row. One rational matrix then combines all blocks,
with no need to construct a common number field. Its useful dimension
is exactly $w+\dim D-\dim A$ for independent original seeds, where
$D$ is the helper span and $A$ the span of all columns. A unit helper
discriminant with an acquired public root and class in $A\setminus D$
increases that dimension by one. This gives a concrete arithmetic acquisition
target whose complete proposal cost and occurrence probability must be
bounded together. The [Lean proofs](pooled-quadratic-formalization.md)
check the actual rank and root identities.

The [complete quadratic square-class kernel](quadratic-squareclass-kernel.md)
is now obtained by two rational kernel calculations with polynomial
written-input cost. Its [Lean formulation](quadratic-squareclass-kernel-formalization.md)
checks norm descent, the discriminant column, signed rational parity,
and exact correction to the original rows. Consequently a growing
number of acquired rows incurs no exponential subset-enumeration cost.
The arithmetic task is their useful kernel frequency under the actual
source, with every acquired row and failed attempt charged.

The [tower extension](quadratic-tower-square-kernel.md) now computes
the entire supplied kernel, with exact binary-product roots, in any
proper quadratic tower over $`\mathbb Q`$. For depth $`t`$, degree
$`D=2^t`$, input lengths $`A,B`$ and $`K_{\ast}=k+t+2`$, its work is
$`\mathrm{poly}(D,A,B,K_{\ast})[CK_{\ast}]^{O(t)}`$.
No $`2^k`$ subset scan or integer factorization occurs. Polynomial
input bounds and $`t=O(\log^{\ast}n)`$ fit the slowly growing budget.
The [formal scope](quadratic-tower-kernel-formalization.md) separates
twenty norm and finite-budget statements from the ordinary reader and
height proof. This requires an acquired quadratic tower, not the
separate odd-degree source field; useful source rank and legal modular
specialization remain to be proved for a factoring application.

The active acquisition target is now
[one-prime capture at a paid rate](slow-growth-one-sided-annihilator.md).
A public square-root proposal at either prime suffices through
a gcd and the existing saved-root comparison. The elliptic
implementation likewise needs an odd annihilator at only one
prime, with raw union probability $\pi_N$ and complete trial
mean $\mu_N$. The bound is $P(n)+2\mu_N/\pi_N$; the nearer
$n^{O(g(n))}$ target allows the sum of its two logarithmic
charges to be $O(g(n)\log n)$.

The [odd-order count](odd-order-curve-frequency.md) closes
eligibility for a constant fraction of the existing curve draws.
It supplies short existence, not the annihilator. The concrete
odd smooth-order schedule fits $L=n^{O(g(n))}$ work allowances,
but has no proved one-prime rate of the required size.
This is the next positive acquisition estimate to improve or
replace; no new complete factoring bound is claimed.

The joint square-root interface remains available for an
odd-incidence product of saved squares, with their full conditional
private fibers retained. The [focused roadmap](polynomial-critical-step.md)
states this interface directly; it permits exponents of polynomial
bit length and does not require a cubic field.

The [one-seed odd-annihilator construction](odd-annihilator-square-certificate.md)
provides a concrete sufficient target. Its coefficient feedback
acquires a curve and a known point in polynomial expected work.
A verified odd point annihilator gives a public square root by
doubling, then factor probability $1/2$. The next acquisition
estimate must pay every attempted annihilator and bound the rate
at which one annihilates the point at both primes; earlier gcd
exits are additional successes.

The new [joint-feedback theorem](joint-feedback-degree-bound.md)
excludes fixed polynomial-degree rational square corrections, or
a polynomial-size menu fixed before the input tuple, from the
independent or capped-prime input law as a frequent source of
polynomially bounded odd relations. It allows joint dependence
on every input coordinate. Short circuits of large degree and
genuinely different acquired source laws remain outside its scope.
The explicit elliptic iteration has such a short circuit, but its
exact group law reduces the next question to a paid order-frequency
estimate. Repeated tripling alone only saturates one primary subgroup.
No complete factoring bound changes at this stage.

The current cubic target uses
[three complete seeds and four anchors](three-seed-cubic-interface.md).
Three norm-one units give an exact odd relation in polynomial
work in either cubic signature. Four distinct anchor directions
determine one rational common-value cubic; integer and parity tests and
$qF(r,Q)=0\pmod N$ decide the normalized common map.
Thus the source need not force one real embedding.

The [four-point source](four-prime-anchor-points.md) pays for
the individual anchors and all three private fibers. Its independent
conditional law nevertheless has admission at most
$\mathrm{poly}(n)/N$: the acquired relation has polynomially
bounded exponents, and an active point coordinate must satisfy
a bounded-degree power equation modulo both prime factors.
The next constructor must correlate the actual unit images while
passing the integral and modular tests. Repeating independent
points, or merely removing the signature test, does not supply
that probability.

The [variable interval source](variable-size-prime-seed-source.md)
also gives a precise size-cost tradeoff. With primes at scale
$H=N/n^C$, its expected cost is polynomial and its coordinate
bit reduction is $C\log_2n+O(1)$. This does not replace the much
smaller top-parent range in the existing complete descent.

The [full-size prime source](full-size-prime-seed-source.md) now
pays polynomial expected work in $(n,k)$ for $k$ saved seeds,
their known prime coordinates and a shared prime denominator.
It retains all $4^k$ conditional private choices. The primes
are in $(N/2,N)$, so this is available for standalone relation
construction but supplies no recursive reduction in parent size.
The source side of a polynomial-size batch therefore needs no
growing-dimensional shortest-vector search.

The [focused roadmap](polynomial-critical-step.md) distinguishes
acquired common-field compatibility from useful relation admission.
The new [conic source](conic-joint-cubic-source.md) pays the former
in polynomial expected work with two full saved-root fibers.
The [Pell calculation](conic-cubic-square-admission.md) bounds all
useful original square parities for this fixed law by
$O(\log N/N)$; changing a reader for the same original square
parities does not remove this loss.

The parallel [growing prime-anchor source](many-shared-prime-seeds.md)
pays $2^{O(k^2)}n^{2k+O(1)}$ for $k$ complete seed rows.
At $k=O(\log^{\ast}n)$ its source cost is $n^{O(\log^{\ast}n)}$.
The next positive estimate must pay useful relations under a changed
joint law, not infer them from the number of seeds or units.
No complete factoring exponent is changed by these two components.

The earlier independent-point admission rate also has an upper
bound, not a pending inverse-polynomial estimate:

1. [Shared-prime seeds](shared-prime-coordinate-source.md) are acquired
   in polynomial expected work, with raw probability at least
   $2^{-41}n^{-5}$ after fixed range guards and two independent
   conditional private-root fibers.
2. [Three-class points](composite-label-point-source.md) have a
   polynomial source with explicit square corrections. Its independent
   eligible-point law is fully specified, but the
   [admission theorem](independent-anchor-admission-bound.md) bounds
   its one-real-cubic admission by $\mathrm{poly}(n)/N$ for bounded
   polynomial output height. Polynomial mean-work selectors with
   rare large outputs still have rate at most
   $\mathrm{poly}(n)N^{-1/5}$ under that point law.
3. [Cubic decision](three-anchor-cubic-acquisition.md) is polynomial
   on supplied points, including failed proposals. The maximal target
   needs no divisor search; parity is automatic; the
   [monic order](three-anchor-determinant-normalization.md) needs no
   content or determinant inverse. An exact quartic test acquires a
   one-real member whenever the full progression contains one.
4. The [elementary reader](elementary-cubic-unit-readout.md) acquires
   a primitive relation and gives conditional factor probability
   $1/2$ under the retained two complete private fibers.

The unfinished positive construction lies between steps 1 and 3:
choose correlated point corrections with the actual seed incidences
and a proved useful admission rate. The bounded-relation argument
permits changing that joint law; it does not give a general lower
bound on factoring or count earlier proper-factor exits.
For full mean work $\mu_N$ and admission probability $s_N>0$,
the reader gives $2\mu_N/s_N$. A polynomial ratio is the endpoint;
a proved slower ratio could improve the current complete bound.

For this next source, the monic equations $J(u_i,d_i)=1$ and
local conditions $d_i\mid u_i^3-1$ give concrete compatibility
requirements. The retained independent point law, even followed
by adaptive field selection, cannot be assigned the desired rate.
All completed components remain reusable. The complete factoring
bound is still the [smoothness refinement](elementary-smoothness-density-retuning.md).

The [distilled-edition review](distilled-edition-review.md) verifies the
selected earlier routes and their reorganized Lean library. The shorter
exposition simplifies access to those proofs. The subsequent two-reference
construction below closes derivative rejection for the current source.

The [order-fiber extension](order-fiber-square-readout.md) accepts a
nonunit public derivative. Polynomial order and quotient computations
acquire a factor or the actual common dimension $a_0\le d$.
The [full sign-tree reader](order-fiber-support-trie.md) strengthens
this to failure at most $2^{v_2(a_0)-k}$ using at most $2ka_0$
quotient tests. The quantitative source target is now a nonfull
fiber $a_0<2^k$, with all global roots acquired and the independent
private-parity law preserved. Probability $\rho$ and complete mean
work $\mu$ give $2\mu/\rho$ expected work.
Odd $a_0$ also permits a
[public determinant readout](odd-fiber-determinant-readout.md).
Reusing parities after a failed full tree cannot change its equal
normalized supports; it supplies no fresh trial.

The [public trace construction](order-fiber-fourier-readout.md)
now acquires the entire Fourier-support span of public roots before any private
comparison. A shared list of at most $(k+1)a_0^2$ traces gives the
exact Fourier span, with computed rank $r\ge k-v_2(a_0)$.
The resulting independent public roots give failure $2^{-r}$.
A smaller deterministic list of at most $2a_0-1$ masks already
guarantees one root on a nonfull fiber. Thus there is no remaining
separator or private-retraction search inside this readout.
The arithmetic constructor still must acquire its global-root
package and a nonfull fiber with a proved complete expected cost.

A [broader verified input](commuting-square-representation-readout.md)
removes the need for a number field or integral roots: acquire
commuting matrices $M_i\in\mathrm{Mat}_a(\mathbb Z/N\mathbb Z)$
with $M_i^2=R_iI_a$, from the public square images.
The same deterministic trace list recovers the entire weighted
Fourier span. Its rank satisfies $r\ge k-v_2(a)$ and is positive
whenever $2^k\nmid a$. The critical source step is to construct
a polynomial-size representation with nonconstant sign
multiplicities, or satisfy that sufficient dimension test, at
a proved paid rate. Its matrix identities are verified directly.
The universal quadratic tensor has constant multiplicities and
zero acquired rank; writing it does not discharge this step.

The [conic source audit](conic-commuting-source-scope.md) now
tests a specific proposed compression. It preserves both private
directions, but its small matrices fail commutation. Generic
rational commuting formulas and monomial amalgamation do not
lower the represented dimension below the actual retained sign
rank threshold. Publishing the squared coordinate of a multiplied
conic parameter consumes the apparent new parity. A modulus-dependent rank drop
or a different arithmetic constructor remains to be acquired;
these restricted statements do not bound all modular algorithms.

The [simultaneous-cover theorem](simultaneous-square-cover-degree.md)
excludes a fixed-coefficient rational pencil in the degree-only
sufficient range, while leaving isolated points, changing coefficients
and small actual $a_0$ available. These are specific constructor
choices to investigate, not an acquired success probability.

The endpoint is one public classical algorithm that, for **every fixed
semiprime** $N$, returns a verified proper divisor almost surely with
expected bit work at most $C\,\mathrm{bitlength}(N)^k$. Only internal
randomness is averaged. A deterministic polynomial bound also suffices.

The current controlled source acquires $k$ independent seed parities
which are totally positive and dyadic squares. The remaining
[global-square query](canonical-global-square-readout.md) is polynomial
per sampled nonzero combination. The
[two-reference construction](reference-power-gate.md) selects reference
power two or four before constructing the field. Their public derivatives
differ by $-4$, so the first gcd supplies a factor or one selected
derivative is a unit. Every returned root can therefore be specialized.
The real/dyadic candidate span and original private fibers are preserved.
The [local-character filter](local-square-character-filter.md) now
acquires rank-$r$ equations satisfied by every global square. If $c_*$
is the actual squareclass rank, its nonzero remaining space has exact
square-hit probability $(2^{k-c_*}-1)/(2^{k-r}-1)$. Zero remaining
space certifies that this field has no nonzero relation.

The next arithmetic theorem must bound this probability under the actual
public field and filter law. Reaching a query with
$c_*-r\le C<k-r$ with probability at least $\rho$ gives total expected
work $2^{C+2}\mu/\rho$, including all row acquisition. With polynomial $\mu$, the target
$C+\log_2(1/\rho)\le g(n)\log_2n+O(\log n)$ gives
$n^{g(n)+O(1)}$. Neither $c_*$ nor a favorable bound on it is assumed
to be available to the algorithm. The row rank $r$ is acquired by binary
linear algebra. One actual product is drawn and tested; the $2^k$ span
is never enumerated.

An adaptive alternative maintains verified square vectors
$S\subseteq H\subseteq W$, where $H$ is the true square kernel and
$W$ the local-row kernel. Every new independent row or square certificate
decreases $\dim W-\dim S$. A uniform charged conditional cost of at
most $B$ per expected decrease gives complete phase work at most $kB$.
With source/filter/readout mean $\mu_0$ and probability of a nonzero global square kernel
$\rho$, this yields $2(\mu_0+kB)/\rho$. The two outstanding estimates
are actual new-character progress and nonzero global kernels; neither
follows from the finite query count. The linked proof also gives caps
when the progress law holds only on favorable initial public states.

The [generic-family proof](generic-pair-squareclasses.md) distinguishes
these two estimates. Its pair squareclasses have rank $k$ over
$\mathbb Q(Y)$, so generic identities do not force useful relations.
At an actual odd-degree specialization, the compiled
[ratio norm-resultant](ratio-square-specializations.md) has an
odd-degree rational factor exactly when the selected product is
square. Its degree in the completion parameter is at most $2|J|$,
halving the preceding description without changing its success event.
For a single pair that degree is exactly two, the ratio generates
the field, and ordinary rational reducibility is the exact test.
This is a concrete family for the source-frequency calculation, with
polynomial acquisition for one selected $J$. No rank or density
conclusion for the prescribed integer specialization follows from
generic independence. The next arithmetic priority is a useful
specialization estimate or a source construction that supplies it;
faster local-character acquisition alone cannot create that event.

The [prescribed-character construction](prescribed-character-source.md)
now supplies another actual source. It realizes any polynomial-size
matrix before constructing the field, using CRT and three explicit
derivative choices at each row prime. A prescribed kernel
$\langle b_*\rangle$ makes the global kernel either zero or this line,
decided by one square query. Its complete mean proposal cost is
polynomial, with all original root fibers retained. The remaining
quantity is the useful-square probability $\rho_N$ of these new lifts:
the square contribution to success is exactly $\rho_N/2$.
An estimate $\rho_N\ge n^{-g(n)}$ would yield $n^{g(n)+O(1)}$
expected work. Prescribing local rank does not prove that estimate,
and the changed coefficient distribution has no established success
comparison with the previous source.

There is now a complete
[bounded-cofactor description](bounded-norm-cofactor.md) of a successful
pair: $q_C A^2-q_D B^2=FH$, with both numerator degrees at most
$(d-1)/2$ and a nonzero cofactor of degree at most one. For an acquired root the
certificate is obtained by a polynomial rational linear system and
has a canonical cofactor under primitive pair normalization. This isolates a constructive
alternative to estimating the source rate: produce the identity with
the required source-shaped $F$, public residues and polynomial total
work. Its existence as a post-square witness does not give that
constructor. A fixed constant norm imposes additional conditions,
and direct residue readout retains the explicit cofactor-unit guard.

The catalogue path remains a second acquired route. First acquire all
normalized quadratic units and their exact relation lattice; this is
already polynomial in the expanded source. Next acquire the seed-parity
image of relations whose unmatched-unit exponents are even; this is
integer and binary linear algebra. Finally prove a uniform lower bound
on the mean of that rank. The
[square-correction theorem](catalogue-square-correction.md) then gives
$2s\mu/\eta$ expected work from $\mathbb E r\ge\eta$.
No monomial-image match or auxiliary private root is required.

The [fixed-monomial theorem](monomial-catalogue-density.md) now gives
an upper bound on the matching-only route, including proper gcds.
This is why the next arithmetic questions concern actual global squares
or the acquired relation lattice itself. Large binary exponents, adaptive pools and selected
common components have separate possible routes; their rates do not
follow from the count $k\asymp n/\log n$. The development below records
the preceding constructions and their individual limitations.

The current intermediate target is $n^{g(n)}$ expected work with
a proved very slowly growing $g$. The
[growing block source](growing-block-square-source.md) now constructs
$s=2k$ independent square-root directions and a dense integral
exponent pattern in polynomial expected work in $n,k$. Thus choosing
$s$ polynomial in $n$ is paid at this source stage; its growth is
not itself an extra superpolynomial exponent.
The [complete dense-block trial](growing-block-critical-path.md)
processes polynomially bounded exponent menus and acquires every
reducible completion candidate, alongside the nonnegative interval.
The next theorem must bound the useful rate $\rho_N$ of this actual
trial. For polynomial caps, $\rho_N\ge n^{-g(n)}$ gives
$n^{g(n)+O(1)}$ total expected work. A log-star rate would be useful,
but a different proved slowly growing rate also advances the target.
The source's constant batch-acceptance rate is a different event.

The newer [direct square-product branch](complementary-block-admission.md)
avoids the field readout whenever the total integer coefficient
product is square. Its conditional factor probability is exactly one
half. The [complete shift analysis](block-square-product-selector.md)
proves that only the canonical positive CRT shift can pass, so all
translation search is exhausted by one square test.
The current rate target is therefore $\pi_N$ for the source offsets
and scale, with expected work at most $2\mu_N/\pi_N$ and polynomial
mean trial cost $\mu_N$. A different block geometry is also available
as a construction target; changing the common shift alone cannot
increase this event.

The [interleaved repair source](interleaved-gcd-repair-source.md)
now changes the coefficient geometry and the multiplier acquisition.
It retains $2k$ independent private roots with $B_i=A_i+1$.
Each failed edge-gcd pass adds prime support disjoint from the
current multiplier modulus, giving polynomial deterministic repair
and polynomial expected source work. The full slope lcm is no longer
required. A stronger
[integral-coefficient bound](interleaved-integral-height-exclusion.md)
now excludes every natural complementary nonnegative completion,
for every positive repaired or prime-filtered multiplier.
The [endpoint proof](interleaved-complementary-endpoints.md)
also completes irreducibility of that entire menu. Its one-helper
field-signature event is therefore empty; a smaller actual generated
rank remains a separate possible condition.
The [square selector](repaired-block-square-selector.md) already
exhausts all positive shifts by the canonical test for $k\ge4$.
Neither the number of private directions nor repeated translations
can substitute for that useful-event estimate.

The [prime-support refinement](interleaved-prime-support-budget.md)
now gives an acquired score for this rate question. Structured lifts
remove primes up to a chosen cutoff, while a finite prime-power
histogram bounds the actual adaptive mean $\mathbb E\log_2C$.
The clipped public bound $U$ yields a guaranteed
$\log_2C\le\lceil2U\rceil$ in at most two repair runs in
expectation. A qualifying span budget means an integer $b\ge1$
with $16QN^2(H+1)k^3\,2^b\le T_k$ and $U\le b/2$.
This fixed slack gives a paid span sampler within two runs in
expectation.
That span theorem remains valid, but the complementary nonnegative
branch cannot use it to obtain admission: the integral coefficient
imposes an incompatible additional height condition.

The [fixed sieve](interleaved-wheel-multiplier.md) now replaces
adaptive repair with a complete finite successful family of density
at least $5/8$, an exact uniform sampler and multiplier bits
$O(n+L/\log(L+1))$. The
[source-averaged height gate](interleaved-wheel-average-height.md)
has proved acceptance at least one half and gives coefficient bits
$O(k^2n+k^6\log(n+k))$. These are acquired source operations.

The [real-root count](paired-helper-signature-profile.md) closes
the two-helper field criterion on these labels too. Every adjacent
completion has at least $2k$ real roots; every other natural
complementary completion has at least $2(k-1)$. The sufficient
field condition therefore requires helper rank at least $k+1$ or
$k$, respectively. A smaller actual generated rank remains separate.

The same [finite eliminant](translated-completion-helper.md)
acquires every full-norm-one pair of integer shifts exactly $N$
apart. Testing further shifts acquires complete stacks at polynomial
expanded cost. Measure their actual helper rank and signature; the
number of shifts is not a rank certificate. On interior labels the
[integer range](paired-helper-integer-range.md) forces $j>\ell/2$.
The [quotient discriminant](paired-helper-residue-condition.md)
also acquires every necessary completion class modulo $N^2$ using
two discriminants and gcd operations.

The [power-of-two relation readout](two-primary-relation-readout.md)
removes the previous helper-dependent exponent. From each acquired
relation it computes a key of power-of-two order and its fresh
private square root. One saved generator either acquires a comparison
root by binary digit recovery or strictly increases in order.
There are fewer than $n$ such increases and at most two comparison
calls in expectation.

The [shared-batch extension](saturated-seed-relation-basis.md) now
saturates the acquired relations after projecting them to the original
seed coordinates. Rational rank $r$ gives $r$ independent root fibers,
even if every original relation has even exponents. Reserve one
maximum-order root as a reference; the other comparisons fail together
with probability at most $2^{-(r-1)}$. Thus two independent acquired
relations suffice for a constant-probability readout in one batch.

This gives an expected-rank target as well as an event-probability
target. For $s\ge2$ original seeds, let $R\le s$ be the acquired
rational seed rank, assigning $R=s$ to an early proper-factor exit.
If every reached complete batch has conditional mean cost at most
$\mu$ and $\mathbb E[R\mid\text{past}]\ge1+\delta$, then

$$
              \mathbb E T\le \frac{2(s-1)\mu}{\delta}.
$$

The inequality follows from $R\le1+(s-1)1_{R\ge2}$ and the
batch readout. No independence between completions is required.
There is also a weaker source premise using the single-relation
procedure. If $\mathbb E[R\mid\text{past}]\ge\eta>0$, then
$\Pr(R\ge1\mid\text{past})\ge\eta/s$, giving
$(n+2)s\mu/\eta$ expected work when all processing is charged in
$\mu$. Thus a positive mean surplus is sufficient for the sharper
one-batch bound, but is not necessary for the expected-complexity
target. The arithmetic estimate concerns actual acquired rank.

The [component target count](component-unit-seed-count.md) now
closes the whole unit-resultant reducible interface with even $s$,
$h\ge s+1$ and degree at most $2s+h+2$. A component of quotient
degree $u$ supports at most $2u+1$ distinct integer quadratic-unit
targets when $h\ge2u+2$; a smallest hypothetical factor would
violate this bound. The conclusion includes every supplied
nonconstant interpolant, not merely the earlier constant family.
Its selector and rank implications remain correct, but their
reducible event is empty here.

The normalized source now has an [exact rank classification](normalized-seed-relation-rank.md):
its original $s+h$ units are independent modulo torsion. Hence
$r=0$ for every canonical seed vector, including under public retries.
The field construction and complete private-root law remain valid.

The immediate extension is the [complete quadratic catalogue](complete-normalized-quadratic-atoms.md)
in this same field. It acquires every integer quadratic of norm
$4$ or $-4$, proves that each normalizes to an integral power-order
unit, and acquires its inverse. It then matches the actual images
against a supplied polynomial-size monomial pool on the original
seeds. Every match keeps its literal seed incidence; proper matching
gcds are factor exits. The complete catalogue and enlarged relation
lattice have polynomial expanded cost. No extra atom or useful
match is presumed.

The parallel tensor operation is also acquired: the
[two-model compiler](two-model-common-component.md) either rejects an
explicit discriminant guard, returns a proper factor, or constructs
a compatible common component in polynomial work with dimension
$d_1d_2$. The exact new seed quotient is the image of
$\chi(g)=B_1v_1-B_2v_2$ for actual common-unit representations,
modulo the already pooled seed lattice. Full unselected tensor
pooling adds no rational seed direction. Coprime model degrees
also exclude both a component mismatch and a new unit direction;
earlier gcd exits are separate.

The next arithmetic estimate concerns these complete operations:
a matching/component factor exit or actual new seed-image rank.
All discarded catalogue targets, guard failures and zero-rank
outputs remain charged. With polynomial complete-proposal cost
and conditional mean augmented rank $\eta\ge n^{-g(n)}$, the
existing transfer gives $n^{g(n)+O(1)}$ expected work. The
[direction-count calculation](direction-count-and-useful-rank.md)
explains why a count of source labels supplies no such mean.

The next theorem must give a useful factor or acquired seed-rank
rate for at least one of these complete operations. Its event is
tested publicly before private readout. With polynomial expanded
data and complete-proposal work,
a uniform reached-history useful rate $\rho_N\ge n^{-a(n)}$
now gives $n^{a(n)+O(1)}$ complete expected work. Polynomially
many helpers are allowed. The intermediate target needs
$a(n)=O(\log^{\ast}n)$; it no longer needs a logarithmic-star helper
cap. The source gates and finite menus still supply no such rate.

The starting constructive branch uses
[class squares](class-square-relation-acquisition.md). A raw ideal
source spreads controlled mass across all classes, without computing
or normalizing by the class number. Pairing oriented prime words within
$C/C^2$ and then counting square-map preimages cancels the index
$|C/C^2|=|C[2]|$. A public multiplier test supplies enough split primes.
With the existing shared smoothness test and sparse kernel, the complete
expected bound is
$\exp((1+o(1))\sqrt{\log N\log\log N})$.
The fresh dependency produces a factor with probability at least $1/3$.
These stages have ordinary proofs with all acquisition charged; the
finite group cancellation is separately formalized.

The [acquired recursive bootstrap](recursive-factorization-bootstrap.md)
now uses this factorer on arbitrary integer inputs inside the reviewed
external multilevel-descent construction. Its fully charged recurrence
closes at $L_N[1/3,10^{13}]$ for one fixed program; fixed rounds first
reduce the $L_N[1/2,c]$ coefficient by $1/\sqrt2$ each time. The external
arithmetic proof has the recorded local normalization repair. Lean
checks the finite ideal-product and group identities, not that analytic
theorem or the complete complexity bound.

The [top-count pair estimate](top-pool-second-moment.md) now improves
that complete construction. It gives a polynomial normalized second
moment at each top parent, so an explicit pool with
$\log J=o(\Lambda)$ retains the same coverage theorem. The
[repriced complete recurrence](reduced-pool-bootstrap-cost.md) closes
at $L_N[1/3,27\,000\,000\,000]$, with the original certificate and
readout retained. The whole pool and all dependent caps are included.
This removes its former positive leading pool exponent; the proposal
density and private-shape costs still have to be lowered to change
the one-third growth exponent.

The [retuned range proof](retuned-descent-parameters.md) further lowers
the complete bound to $L_N[1/3,200000]$. It uses $q_*=8192$,
$\kappa=16384$ and a larger analytic moment order, with all affected
character, density, proxy and propagation estimates reverified.
The actual raw-value cap becomes $N^{1/4096}$. All three complete
recurrence inequalities retain strict slack. The subsequent
[exact closure](closed-descent-ledger-constant.md) tightens this
same program to $L_N[1/3,C_*]$, where
$C_*=32880/(1-2^{-1/3})<159380$. The rational-coordinate
recursive term is binding. Reducing its charged private-shape
attempt count or child scale would improve this constant.
The one-third growth exponent still requires a paid acquisition
improvement; the new order reader alone does not supply it.

The [private-shape retuning](minimal-shape-parameter-retuning.md)
now reduces that charged coefficient: $\kappa=12004$ gives
$(a_0,a_1,a_2)=(73484,24120,73282)$, with raw child cap
$\lceil N^{1/3922}\rceil$. The complete bound becomes
$L_N[1/3,24120/(1-2^{-1/3})]$, with integer comparison $116918$.
The unchanged sufficient conductor inequality has its least
integer $\kappa$ here. A further relaxation would require a new
character-range argument; this is not an intrinsic restriction
on the primary estimate or on other algorithms.

The [new character-range proof](rational-character-range-retuning.md)
provides that relaxation. It uses moment $8/3$ on the rational
side, whose truncated weighted half-moment only has to be
polynomial, and retains moment $12/5$ on the algebraic side.
The resulting $\kappa=4504$, $q_*=4097$ program has complete
ledger $(33914,9120,33712)$ and raw child cap $N^{1/1471}$.
The binding threshold becomes $9120/(1-2^{-1/3})<44208$.
The rational-coordinate term remains binding, while all other
terms are below $40000$. The finite cutoff and full ledger
comparisons are [Lean-checked](separate-character-ledger-formalization.md);
the analytic ranges and complete expected-work proof are ordinary.
The exponent remains one third, so this completed improvement does
not replace the useful-matrix source target.

The next exponent step is sharpened by the
[acquisition-budget proof](acquisition-budget-balance.md).
The base, private-shape and smoothness estimates already give
the relaxed minimum
$\inf_{d,b>0}\max\{b,d\log n,v\log(2+v)\}
\sim(c/3)^{1/3}n^{1/3}(\log n)^{2/3}$, with $v=cn/(db)$.
Thus lowering degree or changing the descent ratio alone cannot
improve this retained cost proof. Shared tensor work must reduce
at least one of those three acquisition budgets, while preserving
the actual relation and private-root laws. The statement is a
restriction on this comparison argument, not a lower bound on
the actual algorithm or other factoring methods.

The [sharp private-shape count](private-shape-density-sharpness.md)
now identifies a genuine source restriction within that budget:
for distinct-odd-prime semiprimes in the retained regime,
uniform private units meet the original narrow-prime shapes at
rate $\exp(-2k\log n+O(k))$. Removing the product bucket improves
only a $k^2$ prefactor. Enlarging the accepted prime ranges is
therefore a concrete next construction. Its common public pool
must support the new rational parents, with every request charged.
The [square-part transport](private-shape-square-part-transport.md)
removes repeated even valuations at polynomial cost after the
existing coordinate factorizations and preserves the conditional
root law; it supplies no density or parent-pool estimate by itself.

The enlarged-family step is now complete. The
[near-$k$ band count](near-k-band-private-shapes.md) supplies
probability at least $\exp(-(2+o(1))k\log k)$, and the
[shared parent pool](broad-band-top-parent-pool.md) covers all
its bands under the original field law. Neither argument
enumerates the prime products. Their
[complete recursive ledger](broad-band-descent-ledger.md) is
$(83726/3,9344/3,83120/3)$ and closes at
$C_{\rm broad}=(83120/3)/(1-1471^{-1/3})<30378$.
The critical term is now the number and cost of raw-value
factorizations, rather than the coordinate-factorization term.
The next concrete comparison is a smaller proved proposal-density
cap or a shared arithmetic evaluation replacing those calls.
Any change must retain the conditional field and private-root laws.
This completed source improvement retains the one-third exponent;
the separate matrix-source target above remains an alternative
route to a smaller growth rate.

The next raw-search improvement is also complete. The
[refined Dickman bound](elementary-smoothness-density-retuning.md)
gives the executable density cap $2^{-8204dm_b}$, replacing
$2^{-24592dm_b}$ under the same distributions.
The new coefficients $(34562/3,9344/3,33956/3)$ close at
$C_{\rm smooth}=(9344/3)/(1-2^{-1/3})<15098$.
Coordinate recursion again binds. A lower growth exponent
requires a changed acquisition estimate, not a further
constant reduction in that now nonbinding raw-search term.
For the broader shapes, any new variable-degree analysis must
use their actual $d\log d$ and band-width losses; the earlier
$d\log n$ budget was for the original narrow family.

That degree analysis now has a completed improvement:
the [smaller-degree program](smaller-degree-complete-descent.md)
uses $1000d^3m_b\ge n$ and offset $512dm_b$, retaining the actual
broad-shape loss and the revised rational density. Its complete
constant is $C_{\rm smooth}/10<1510$. The growth exponent remains
one third.

The [implicit bottom-base recognizer](implicit-base-recognition.md)
now removes explicit prime enumeration from the $B$-smoothness
and roughness predicates. It returns verified factor lists in
$\exp(o(\Lambda))$ work per call and couples the capped epoch
to the exact predicates with error below $2^{-n}/128$.
This is an acquired component, not a smaller relation-rank
bound: the guaranteed columns and private-coordinate tests
remain charged. A useful next combination must reduce those
costs while using the new predicate implementation.

The [one-point source](planted-smooth-value-field-source.md) supplies
a second concrete component: exact conditioning of the original
coefficient window on a factored smooth value, in polynomial expected
work. Its padded residue choices have a degree-independent acceptance
bound. The actual point-mixture density and top second moment also
bound a single planted field's bad-event probability by a polynomial
factor times the square root of its raw probability.
The [two-point construction](planted-two-smooth-values.md) completes
this coefficient-sampling step for two supplied separated points.
It proves the full evaluation lattice, a unique multiplier class
modulo $|G(P_1)G(P_2)|$, and constant expected-restart cost for the
actual coefficient box. Smooth determinant multiples give compatible
targets. For points with a common internal parent $\ell$, the
permitted determinant is $\ell\delta$ with $\delta$ smooth, so the
required quotients retain their smoothness.

The [point-pair reduction](planted-point-pair-acquisition.md) identifies
the next arithmetic estimate: a useful rate for the exact second
numerator and determinant conditions, including all failed work.
After that comes a joint field-law and relation-rank estimate with
the full column cost. This is a sequence of distinct estimates.
The two-point sampler alone neither lowers that column count nor
supplies a bound for a growing number of values in one field.

The subsequent [square-target source](planted-parent-root-gate.md)
removes the smooth-determinant condition for its compatible pair.
The two-choice derivative test is acquired with a fixed success
fraction, and the [ideal certificate](planted-square-cofactor-ideals.md)
is computed without factoring the square cofactor. After explicit
primitive and leading gates, the total coefficient source still has
polynomial expected work. Its square-class support consists only
of the finite bad primes and the class/unit contribution, rather
than every prime up to $B$.

This changes the next rank question. Enough compatible ratios must
be acquired in one field, their global square relations must be
detected at a proved cost, and those relations must contain the
saved seed incidence needed by the reader. The dimension bound is
polynomial but can exceed the number of independent coefficient
constraints. Allowing a new field for every ratio enlarges the
ambient square-class group. The square-ideal certificate alone
therefore does not close this next step.

The [internal pair source](square-target-point-pair-source.md) now
closes its geometric input at the retained rational cost. The full
parity-restricted convolution and uniform parent-lift count are
proved on a common good environment. Independent eligible-point
draws followed by whole-pair rejection retain the exact conditional
pair law. Explicit count caps charge unrecognized bad environments,
giving component mean $\exp((1+o(1))\Lambda_b)$ with the retained
exact smaller-input factorer. The next improvement must concern
shared-field rows, their readout and their rational/private incidence;
the smooth-determinant count belongs only to the earlier smooth-target
variant.

The [dense affine-fiber sampler](affine-coefficient-fiber-sampling.md)
now removes an exponential degree loss from one conditional
coefficient operation. It acquires an approximately uniform integer
point under verified mesh and center guards in polynomial input
size and inverse error. The actual homogeneous kernel satisfies
the mesh guard for a growing number of points in sufficiently
small boxes, and a separated-slope interpolant supplies the center.
These are input-specific guarantees. The
[strong-center count theorem](strong-center-fiber-mixture.md)
now acquires approximate cardinality weights for a supplied uniform
compatible-target family. A complete source must still acquire
that family, meet the joint multiplier guards, and choose a total
error budget that preserves its useful event. No new shared-field
relation count follows from these geometric operations alone.

The [shared-atom S-unit construction](s-unit-relation-readout.md)
now replaces square certification and avoids expanding signed row
products. Literal cancellation gives a finite rank bound; the actual
atom relation lattice and its integer preimage produce an odd relation.
The remaining scale improvement must reduce joint relation acquisition,
with the base, field pool and all atom data charged. The
[algebraic-value balance](algebraic-value-acquisition-scale.md)
shows why the retained smoothness rejection still has the one-third
scale even after removing the old certificate.
The [focused recurrence](polynomial-critical-step.md#15-an-acquired-bootstrap-and-the-parent-cost)
states the paid child bounds.

The [uniform-bootstrap criterion](uniform-exponent-bootstrap.md)
specifies the next recurrence more sharply. Polynomial child
multiplicity together with bit sizes $m^2\le n$ closes polynomially;
more generally $m^{g(n)}\le n^{g(n)-1}$ closes with $n^{O(g(n))}$
for a nondecreasing positive integer rate $g$. These are sufficient
recurrence theorems. The arithmetic task is to acquire the actual
joint relation condition with such a smaller complete recurrence,
while preserving the original conditional root law. The present
children have bit sizes proportional to $n$ and do not satisfy the
bounded-$g$ condition.

The [shared-work budget](expected-shared-bootstrap-budget.md)
gives an alternative in expectation, without a worst-case child-size
bound. Conditional local work plus newly scheduled potential must
fit within the current state's potential. Exact reuse can remove
duplicate evaluations, but all lookups, failed attempts and continuations
remain charged. Its consequence is a total mean at most $P(n)V_0$;
constructing a tensor procedure with polynomial $P(n)V_0$ and the
correct output law would complete this alternative.

The fixed-degree field branch now has an acquired
[unit basis and bounded-height search](cubic-unit-saturation.md).
With the supplied full-rank short units, it enumerates all admissible
quadratic atoms in a prescribed coefficient-bit budget in polynomial
work in that budget and the field data. The
[field-adaptive admission bound](short-unit-relation-admission.md)
now shows that polynomial expanded height and independent uniform
images require rank $\Omega(\sqrt{n/\log n})$ for an
inverse-polynomial rate. Joint field choice does not remove this
restriction. The next [growing-degree interpolation](growing-degree-unit-interpolation.md)
forces the desired units by remainder identities. Its supplied-parameter
linear completion and exact relation readout are polynomial, including
variable degree. The [complete canonical-window selector](two-star-global-selection.md)
now acquires all local candidates and their joint selection in polynomial
work for distinct images and one shared endpoint window of at most $N$
integers. A two-star compatibility bound and real-root locations control
all choices. The independently sampled base source has field-admission
probability at most $(20(s-1)+1)/|\mathrm{QR}_N|$ for $s>43$.
The next construction must acquire the exceptional arithmetic relation
by joint base-and-target choice, or change the family, with a retained
useful private-root direction. The fixed-rank enumeration is not used
as a growing-degree algorithm.

The next scaled local operation is now acquired by the
[odd-power norm search](odd-power-quadratic-norm-search.md).
For $Q=\ell^k$ with $\ell$ an odd prime and $k$ odd, it costs polynomial work in
$k,\log\ell$ and the supplied coefficient-bit budget, including
the exact order generator. For a distinct target and $Q+2<N$,
the non-common-coordinate neighbor search and every interpolation
test are also paid. The global model is the next construction: the original
constant-$-\ell$ family cannot use $k>1$, and the proposed positive
constant-$-Q$ base fails its
[constant-term test](scaled-base-constant-term.md).
Checking those literal congruences precedes any rank or signature
argument. The complete one-third bound is unchanged.

[Torsion pooling](torsion-image-pooling.md) changes the next rank
target: supplied global units need only exceed their free rank.
A primitive quotient of an exact relation gives a root of unity,
whose modular image can be retained across fresh models. At degree
cap $D$, expected readout uses at most $O(D^6)$ admitted models;
odd degree with ordinary scalar specialization needs at most three.
Signed units are therefore allowed in the one-real construction,
and $s$ units in a totally imaginary degree-$2s$ field also suffice.
The next constructor must supply one of these models with a valid
specialization, fresh root fibers and a polynomial conditional mean
acquisition cost. The readout theorem does not supply that cost.

The [signed pair](signed-quadratic-unit-interface.md) supplies a
first acquired block: two opposite-sign quadratics, an exact
sixteen-root conic source and a public modular-root completion.
An irreducible completion has degree five, leaving two supplied units
in rank at least two. The immediate construction must obtain the
extra unit condition or assemble compatible blocks without consuming
the required rank surplus. This gives the signed route a concrete
arithmetic target rather than an assumed model sampler.

The [fixed quintic audit](signed-quintic-rank-audit.md) now counts
four explicit units, but its large-parameter irreducible members are
totally real of rank four. This does not furnish a growing guaranteed
surplus. The next source instead uses the
[growing Gram anchor](tridiagonal-gram-anchor.md): a degree-$g$
polynomial and its hidden constant-term root are acquired in polynomial
expected work, then split into $s$ images with full conditional root
fibers and the exact product constraint.

The remaining construction is monic quadratic atoms with these images,
unit resultants against the anchor, and a suitable real-root profile
for their product minus the anchor. The
[component extraction](factor-or-field-extraction.md) removes a gate:
irreducibility is not required of that completed polynomial. Rational
factorization and modular gcds acquire a usable component or a factor
of $N$. The component ranks, and the acquisition cost of obtaining the
unit resultants and root profile, still have to meet the stated bounds.

The [bounded quadratic catalogue](bounded-quadratic-unit-catalogue.md)
now completes the local atom search for every simple totally real
anchor, in polynomial work even in growing degree. Integer-hull
vertices replace enumeration of all coefficient lifts. For even
Gram degree, the real-root profile bounds all admissible real atoms
in a polynomial-bit box; the remaining nonreal atoms also have a
polynomial complete catalogue.

This moves the immediate target to the joint source. An anchor
fixed before fresh uniform product-split targets admits a prescribed
target with probability at most the polynomial catalogue size divided
by $|\mathrm{QR}_N|$. A useful construction must couple the anchor
and public images, retain the conditional private-root fibers and
acquire a compatible signature with a paid rate. The local search
and field extraction are available operations. A new recursive
improvement must now price this joint construction and its actual
smaller parameter; it cannot infer a lower complete exponent from
the local catalogue alone.

The next joint operation is now partly acquired. The
[compatible exponent sampler](adaptive-exponent-compatibility.md)
uses prime-power component digits to draw from an exactly counted
period family without a tuple scan. It acquires noncommon members
at constant additional expected cost whenever they exist there,
and reuses integral interpolation across all common shifts.
Its later completion and signature admission still need a bound.

The [full integral kernel](integral-exponent-period-kernel.md)
now acquires the entire integral tuple family at a verified full
coordinate period. For a fixed small prime $p$, compact preprocessing
acquires the least $p$-power period or certifies that none exists.
Pair congruences remove all prime-to-$p$ obstructions; explicit
residue-unit tables and principal digits acquire the remaining local
kernel. Smith form supplies exact counts and uniform draws, including
linear helper constraints. Compact acquisition is polynomial
in $p$ and $\log M$; expanded interpolation still charges $M$.

The [known-unit theorem](kernel-unit-rank-readout.md) relaxes that
signature target. One short non-torsion global unit with public
value one permits free rank at most $s$ with $s$ genuine seed
rows. The acquired relation now suffices for polynomial readout
without a helper-index order bound. For a supplied constant-term-unit
completion, degree $2s$ with at most two real roots or degree
$2s+1$ with one real root suffices for component extraction and
readout. Thus the next arithmetic source can target these larger
eligible families. The theorem does not acquire the models or
count the helper as another private root.

The [several-helper theorem](several-kernel-unit-readout.md)
supplies the enlarged rank allowance. Its acquired relation is now
processed in polynomial expected work by the
[power-of-two readout](two-primary-relation-readout.md), uniformly
in polynomially many explicit helpers.
The [monic completion](integral-period-monic-completion.md)
also removes the modular gate: with an integral $P_e$, choose
$t=-1-P_e(1)/\widetilde H(1)\pmod N$ and use
$F_t=(Y+t)\widetilde H+P_e$. It preserves all seed and helper
units. At full helper rank $m$, its degree $2s+m+1$ permits
at most $m-1$ real roots; selected components use their actual ranks.

The [smooth-period extension](smooth-integral-exponent-periods.md)
now permits several small primes and supplies a full period when
an explicit supported-coordinate annihilator is smooth. It excludes
irrelevant helper-helper differences. The
[short-exponent construction](short-integral-exponents.md) then
reduces the acquired lattice and expands its selected signed tuple,
paying its actual numerical size $E$ rather than the whole period.
An infinite family proves these sizes can differ exponentially.

For each expanded interpolant, the
[signature-conditioned selector](signature-conditioned-monic-completion.md)
counts and uniformly samples all congruent completion lifts with
the desired whole real-root bound. Its finite interval description
is acquired in polynomial work; component factorization and helper
rank are tested on the actual sampled parameter.

The next joint source theorem must therefore bound compact acquisition,
the selected short tuple, nonemptiness of the signature-eligible
lift family and measured component admission. For polynomial exponent
cap $E_*$, a uniform conditional rate $n^{-g(n)}$ and paid
polynomial complete proposals now give $n^{g(n)+O(1)}$
expected work, with polynomially many explicit helpers.
Numerically small periods and rejection sampling of completion lifts
are no longer required. The dimension/diagonal terms in the
short-vector bound remain charged. No smaller-child recurrence is
inferred from these operations.

The [joint supported source](adaptive-supported-exponent-source.md)
now acquires the private-root images and a short noncommon exponent
together, in polynomial expected work and without a period. Its one
coordinate helper is automatically non-torsion. However, the
[canonical-shift theorem](supported-source-central-obstruction.md)
excludes the whole no-real target for every $0\le b\le s+1$ when
$s\ge11$. Continuing this branch requires a changed lift or relative
pattern, a shift outside the range, or direct admission of a smaller
eligible component. It cannot rest on a positive probability for the
excluded family.

The selected [two-direction source](two-supported-exponent-source.md)
now makes that change concretely. Its simultaneous CRT acquires
$e_1,e_2$ and the common direction with polynomial heights. A
polynomial cap on $(b,\kappa_1,\kappa_2)$ gives a polynomial expected search
over their actual interpolants. The
[closed nonnegative interval](no-real-completion-interval.md) now
includes all boundary models, with every component eligible.
The [critical search](critical-component-completion.md) separately
tests every repeated-factor parameter and its components. Both
algorithms are polynomial in the expanded data, but the later
[component-degree theorem](two-supported-component-degree.md) proves
that every actual-source completion is squarefree for $s\ge6$.
Thus the critical family is empty and cannot supply the required rate.

The [clustered-source theorem](two-supported-nonnegative-obstruction.md)
now excludes the entire nonnegative branch in $[0,s+1]$ for
$s\ge12$, irrespective of the integer exceptional increments.
It uses the source's actual large common offset, sum-of-squares
interpolation and a reciprocal diagonal contradiction. Thus the rate
inside that range must come from proper factors or sign-changing
squarefree components. It does not settle nonnegative shifts outside
the range.

The component-degree proof also supplies the next actual selector.
For $M(Z)=\prod_i(Z-C_i)$, the remainder modulo $M$ of
$(\mathrm{Res}(F_t,Y^2+ZY-1)-1)/M$ is affine in $t$.
Reducibility forces its degree in $Z$ to be at most two.
Unless all high coefficient equations vanish identically, there is
at most one rational candidate, acquired and fully tested in polynomial
expanded work. For even $s$, the only two identically vanishing
slope patterns are irreducible for every parameter. Choosing even
$s\ge12$ therefore exhausts all reducible completions and, in the
natural shift range, every component meeting the current rank bound.
The next target is useful admission of these actual candidates outside
the excluded band below, at
rate $n^{-O(\log^{\ast} n)}$. A separate
[log-star queue theorem](log-star-shared-bootstrap.md) gives the same
scale from a paid shared recursion with a logarithmically decreasing
active parameter. Neither arithmetic conclusion follows from the
finite selector alone.

The [exact quartic criterion](quartic-norm-admission.md) now replaces
the candidate's polynomial factorization by a small polynomial-square
test and an explicit gcd. The
[free-offset construction](free-offset-reducibility-selector.md)
also acquires every potentially reducible positive CRT offset in
nonzero-equation branches. Identity branches remain separately
unresolved, and no offset changes the public necessary residue vector.

The next source theorem must respect the stronger
[sparse-pattern restriction](sparse-exponent-irreducibility.md):
even $s\ge7h+4d+11$ forces irreducibility, where $h$ counts
noncommon slots and $d=\max(0,-b,b-s-1)$.
Thus increasing only $O(\log^{\ast}n)$ isolated supports cannot give
natural-window admission for a faster-growing seed count. The
two-supported natural window is empty for even $s\ge26$.

For a displaced common shift, the same source also has no nonnegative
completion when $s\ge16+4d$, by alternating integer-node signs.
Together these statements exclude every component meeting the current
rank condition throughout even $s\ge25+4d$. This does not exclude
early proper-factor exits or stronger generated-rank criteria.

The constructive continuation now has a
[growing dense block certificate](growing-block-square-source.md).
The general condition $X\in(P_A,P_B)$ replaces the earlier
linear-difference identity and is forced by a compatible star CRT.
It supplies an integral direction changing an entire block, while
retaining all $2k$ independent private-root directions. Neither the
rectangle's product constraint nor its lost direction is imposed.
Complete source acquisition has polynomial expected work.

The [dense-block selector](growing-block-critical-path.md) further
acquires every reducible completion with at most one parameter per
exponent pair; repeated factors remain possible and useful.
Together with the exact nonnegative interval, this makes the next
trial explicit. Its useful fixed-input probability must now be
bounded, with a very slowly growing effective exponent as an
intermediate target. The same note gives a concrete low-degree
square-root interpolant whose successful acquisition would bypass
signature selection. Its construction rate is not yet proved.

For more helpers, the
[exact rank-exception catalogue](helper-rank-exception-catalogue.md)
removes deficient parameters from the acquired signature family in
$\mathcal L^{O(m^2+1)}$ work. This yields an exact retained-family
sampler; nonemptiness remains the source condition. It is polynomial
for fixed $m$ and is not needed for the automatic one-helper rank.

There is now a second way to finish the represented rows:
[pool their residual ideals](gcd-free-ideal-refinement.md). Saturation
and coprime ideal refinement acquire the exact valuation kernel in
polynomial work in the supplied data, without factoring any norm or
point determinant. With fixed fields and support, the acquired
$\nu=m-\mathrm{rank}_{\mathbb Q}(VC)$ increases by zero or one per
genuine new row; $\nu>r_*+J+1$ forces an odd exact relation. The
[next probability target](polynomial-critical-step.md#17-pool-unfinished-rows-and-measure-their-actual-progress)
is a paid fresh-row source with sufficiently fast growth of this
statistic. Manufacturing dependent products of old rows does not
supply independent private roots.

Shared roots are now included explicitly. The
[quotient-row construction](shared-root-quotient-readout.md) replaces
$\nu$ by $\eta=\mathrm{rank}_{\mathbb F_2}(BQ\bmod2)$, with
$Q$ a basis of the exact residual kernel and $B$ the seed-incidence
matrix. A surplus $\eta-(r_*+J+1)\ge r$ supplies $r$ independent
factor tests with failure at most $2^{-r}$. All quotients of acquired
vertex representations compress to a forest, preserving exactly the
attainable seed exponents. The next acquisition must therefore find
additional arithmetic representations, with an actual bound on cost
per increase of $\eta$; a dense list of reused quotients is insufficient.

The [joint field/point construction](prescribed-norm-seed-family.md)
has now made prescribed prime values cheap, but its exact unit rank
uses all the independent seed directions. A signature change within
that same common-ideal integer-linear family is ruled out for degree
at least five; its cubic exception has the explicit rare-pattern bound.
The [quadratic construction](mixed-signature-quadratic-seed-family.md)
now acquires signature $(1,m)$, prescribed positive norms and one ideal
direction in polynomial expected work. It reaches the rank ceiling
with $m+1$ seeded atoms. One additional compatible independent row
would force a relation. Its monic-quadratic norm equation has a checked
two-coordinate evaluator and a direct ideal certificate, but no paid
solution acquisition.

For semiprimes, [degree-seven unit coverage](mixed-unit-image-coverage.md)
settles existence and compressed size for unrestricted shared atoms:
with probability greater than $2/5$, every square has a compatible
description using three exponents below $N$. The constructor need not
know the group orders; the proof does not detect coverage or acquire
those coordinates. The [next acquisition](polynomial-critical-step.md#22-mixed-signature-coverage-and-the-remaining-relation-search)
must produce a useful relation at lower expected total cost. Finding
the full target coordinates is sufficient; a different compatible
atom with nonzero actual seed parity can also suffice.

The [seven square tests](mixed-unit-square-readout.md)
act on the three supplied units. Their characteristic-zero acquisition is
polynomial, and the identity $g'(\beta)v\in\mathbb Z[\beta]$ gives
a public modular readout when $\gcd(g'(m),N)=1$. A proper gcd already
factors $N$; the total-modulus rejection has probability at most $1/6$.
This replaces full target-coordinate acquisition by one nonempty square
product with a usable map. The [local repair](mixed-unit-square-classes.md)
sets $c_i\equiv0\pmod8$ without changing the modular images. Its
remaining global alternative is an unramified elementary abelian
extension of degree eight. The [actual density bound](mixed-unit-square-density.md)
now limits this source: any compatible parameters of numerical height
$O(N)$ have square-product probability $O(N^{-1/2}\log N)$ under
the uniform-square seed law. This includes the repaired family and
any search among all such lifts. The [next construction](polynomial-critical-step.md#23-seven-paid-square-tests-and-a-controlled-local-source)
must acquire exceptional parameters at larger controlled bit height,
or change the atom family or seed law. It must retain the simple
modular map and full conditional private-root fibers; those operations
are what make a constructed square useful.

There is now a [constructed exceptional cubic family](cubic-square-construction.md).
The two rational parameter equations $r^2=2as$ and $c=s^2-2r$
force a square in $\mathbb Q(\gamma)$, where
$\gamma^3+c\gamma=a$. The integer choice
$a=3/A$, $r=6T$, $s=6AT^2$ gives an Eisenstein cubic with
$c=36A^2T^4-12T$. Matching one fresh square requires the quartic
congruence in [the current acquisition target](polynomial-critical-step.md#24-an-explicit-exceptional-cubic-with-a-counted-solvability-law).
Its solvability together with a usable map has probability at least
$1/4$, with $O(n)$-bit parameters. This completes the existence
and description-size parts for this family. The next cost to reduce
is the public modular root search, including unsuccessful instances;
polynomial verification of a proposed root is already acquired.

The [tilted smooth source](tilted-smooth-shell-source.md) acquires the
smooth marginal exactly in polynomial expected work. Its next joint
condition is the [short modular window](smooth-value-modular-window.md)
and the same field's algebraic smoothness predicate. The required bound
must cover total acquisition and subsequent polynomial processing of
the actual atom data, not merely its expected length. Rare expensive
seeds remain allowed when their full work has polynomial expectation.

The [divisor-block transition](divisor-block-modular-kernel.md) acquires
the geometric conditional proposal and proves its uniform invariant
law. Its rational step costs $\exp(o(\Lambda))$ at current parameters.
The route still needs cheaper initialization and a joint cut-flow
bound, including the fixed field's predicate and norm-factor work.
These are an alternative to rank-defect growth, not extra prerequisites
for the pooled-row route.

A separate critical step is the
[restricted ideal-annulus contraction](polynomial-critical-step.md#14-class-squares-and-the-next-integer-contraction).
Its input is the canonical ideal pair $(q,b)$, and its predicate tests
smoothness of the reduced square. Exact integer prefix counts would
sample this restricted source without factoring $q$, while
preserving its full $C[2]$ fibers. The missing improvement is a bound
on the complete acquisition of those counts, including their shared
representation and all failures. With a polynomial base, polynomial
expected acquisition would complete this chain.

Within the class-square alternative, simply lowering the accepted norm
cutoff introduces a factor $\sqrt{|D|}/H$ in the present source.
Repeated form reduction preserves $D$. On the original squarefree
semiprime inputs, this $D$ is already fundamental, so removing a
conductor does not reduce it. This alternative must alter the
restricted acquisition.
The [earlier window-refinement ledger](polynomial-critical-step.md#12-what-a-repeatable-window-refinement-would-have-to-achieve)
remains a priced alternative. Its acquired factored-drawer proposal
improves thin-window sampling, but still optimizes at the two-thirds
scale. These are alternative routes, not additional mandatory stages.

The original collar count-and-sample construction remains an alternative.
Reusing the piece counts gives
$N^{1/3+o(1)}$ work. At public width $K=2^{\lceil n/2\rceil}$,
the full disjoint family contains exactly the factor pair, so its
prefix counts are the proper-divisor prefix counts. The reviewed
external tensor constructor acquires these jointly in
$2^{O(n/\sqrt{\log n})}$ work, without scanning the collar pieces.

The [focused critical step](polynomial-critical-step.md) states the
remaining construction and expected-work theorem for this same family.
The target is polynomial total acquisition of the separating prefix
queries, including shared work and failed attempts. Total count one
is already known and does not locate the point. Sections below retain
the earlier derivations and alternatives; they do not add mandatory
stages for the square-relation branch.

The external coupling now has a concrete
[positive layered interface](layered-positive-prefix-contraction.md).
A supplied polynomial-size word of nonnegative permanental transfers
has a polynomial-size fixed-boundary matching construction. For the
binary collar query, that support test is exact and deterministic.
What remains is to construct such a word from the arithmetic input,
or improve the existing signed evaluator with a proved complete
expected-work bound. The construction is not obtained by replacing
ordinary verifier gates one at a time with stable transfers.

The [single marked contraction](one-contraction-factor-moment.md)
already removes the adaptive prefix sequence from an ordinary adapter
to the exact external evaluator. It recovers $1+N+p+q$ modulo a
public square, with construction and bit work still within the same
half-rate. This gives one concrete shared contraction to compress;
it does not alter the polynomial endpoint or average away its cost.

The [direct row theorem](interpolated-top-row-acquisition.md) now
removes local-state enumeration and grouping search. Its explicit
coloring and modular Fourier inverse acquire every boundary row in
polynomial work, and the same representation survives raw merges down
to two groups. The final shared label still has $\Theta(n)$ bits.
The next task is its weighted common-label contraction; neither
writing its full table nor the existing unary-pad evaluator is a
polynomial implementation.

The [bit-reversed grouping](bit-reversed-boundary-support.md) now
acquires more than a row: its complete one-side support count and
first marked sum have polynomial bit cost. Exact uniform or canonically
marked sampling has polynomial expected bit cost. The carry counter
has at most 112 states and
handles prescribed coefficients too. A further direct restriction
enforces both sides' FA digit constraints, removing more than
$2^{3W}$ auxiliary choices without rejection.

The [transform join](alternating-carry-join-sampling.md) now sums the
next input-dependent carry fibers for both sides. Restricting free
coefficients to $[0,LB^2)$ and incoming carries to $[0,2LB)$ retains
all global solutions. Alternating residue constraints give exactly
the same fiber size for every input in an explicitly counted mask.
All FA-to-MID and MID-to-IB equalities are then imposed, with a
polynomial exact partial-join count and polynomial expected uniform
sampling. The auxiliary carry choices have
$O(n^{3/4}+\sqrt n\log n)$ bits. A separate exact sampler for the
original wider ranges accepts with probability at least $1/4$.

The next task is the agreement of the actual IB outputs with the
remaining carry inputs, together with carries crossing run boundaries.
These equalities have not been folded into the acquired partial-join
count. The input mask is still exponentially large, so the reduced
carry dimension does not itself improve the overall factoring bound.

The [total-cost audit](polynomial-critical-step.md#10-the-present-total-cost-gap)
is the current test for the next construction. The acquired uniform
law has exponentially small full-match probability, and direct gcd
tests on its sampled inputs still have exponentially small success
on balanced semiprimes. The existing evaluator's dominant cost also
remains unchanged. Thus the number of local lemmas completed is not
a measure of proximity to polynomial factoring. The next mathematical
result must improve the complete correlated readout or establish a
useful fixed-input factor/progress law; further local results are
developed when they discharge a specific step of that construction.

## 1. Public initialization

Parity and exact-square tests settle even semiprimes and prime squares.
Otherwise write $N=pq$ with distinct odd primes $p<q$, let
$n=\mathrm{bitlength}(N)$ and $S=\lfloor\sqrt N\rfloor$, and use

$$
 B_j=\min(2^j,2\lceil S/2\rceil),\qquad j\ge1,
$$

stopping at the clipped endpoint. This gives $K=O(n)$ public roots
$(a,L)=(2^{-1},B_j/2)$. One member satisfies
$p\le B_j<\min(2p,q)$, so its length is below $p$ and

$$
 \gcd\left(Q_L(a),N\right)=p,
 \qquad Q_L(a)=\prod_{i<L}(a+i).
$$

Call such a proper-gcd state of length below $p$ **separating**.
It has exactly one vanishing factor in one prime component and none
in the other. This is a proof property, never a supplied test or a
hidden parameter of the algorithm.

The actual $N$-only cutoff pool, its cardinal bound and thin-band
coverage are now [Lean-checked](public-even-root-cover-formalization.md),
including a factor-bearing numerator request. Binary-search square root
and repeated doubling construct the public list in $O(n^3)$ schoolbook
bit work. This initialization bound does not evaluate the requested
progression product or selector.

## 2. The exact scalar to acquire

At $L\ge2$, write $L=2m+t$ with $t\in\{0,1\}$ and $\ell=2m$.
Test the single tail factor first when $t=1$. On a separating state,
if that does not produce a factor, the unique zero has index
$i_*<\ell$. The actual public finite sum is

$$
 S_\ell(a)=\sum_{k<\ell}(-2)^k\binom{-a}{k}.
$$

Since $\ell<p$, every factorial denominator is a unit. Modulo the
prime containing the zero, $-a=i_*$ and hence

$$
                         S_\ell(a)=(-1)^{i_*}.
$$

A public job may return that exact sum, a verified proper divisor,
or any residue $\delta$ with the same componentwise sign. The last
condition is weaker than exact evaluation, but it must follow from
an actual construction. The job is not given $i_*$ or either prime.

This scalar comes from a normalized Lagrange polynomial, not an
assumed selector: for $\ell=dm$,

$$
 H_{\ell,d}(X)=
 -\sum_{i<\ell}\lfloor i/d\rfloor
 \frac{(-1)^i}{i!(\ell-1-i)!}
 \prod_{j\ne i}(X+j),
 \qquad H_{\ell,d}(-i)=-\lfloor i/d\rfloor.
$$

The corresponding constant-coordinate sum equals one. For $d=2$,
$H_{\ell,2}(a)=(1+2a-S_\ell(a))/4$.
See the [selector and chain proof](binary-digit-selector-descent.md).

## 3. A useful scalar gives one shorter state

Test both $\gcd(\delta-1,N)$ and $\gcd(\delta+1,N)$.
A proper gcd finishes. If the output is correct in the dividing
component and neither test finishes, then $\delta$ is globally $1$
or $-1$. Set $b=0$ or $1$, respectively, and continue with

$$
                           ((a+b)2^{-1},m).
$$

The bit $b$ is the parity of $i_*$. The new zero has index
$\lfloor i_*/2\rfloor$, and twice every child factor is an actual
parent factor. The other prime component therefore remains nonzero.
At length one a single gcd finishes. An off-promise output giving
neither a factor nor a global sign ends only that root's chain.

Every chain has at most $h=n+1$ states, with no parity branching.
All descriptors are $O(n)$ bits. Every accepted factor is checked.
More precisely, its offsets are $a_t=c_t/2^{t+1}$ with odd
$1\le c_t<2^{t+1}$ and $L_t=\lfloor B/2^{t+1}\rfloor$.
On a surviving guaranteed good chain, $c_t=p\bmod2^{t+1}$;
the actual integer factors remain below $B<\min(2p,q)$.
Only this reached dyadic family needs the acquisition theorem.
This is the active descent; the [square-root cofactor tree](progression-cofactor-descent.md)
remains a proved alternative if its two-moment acquisition is easier.

## 4. The unresolved acquisition theorem has explicit initial values

Put $s_j(a)=\sum_{k\le j}(-2)^k\binom{-a}{k}$ and
$y_j=j!s_j(a)$. The public recurrence is

$$
 y_{j+1}=(3j+2a+1)y_j-2j(j+a)y_{j-1},
 \qquad y_{-1}=0,\quad y_0=1.
$$

Track $j!$ as a third coordinate. Multiplication by

$$
 M_a(j)=
 \begin{pmatrix}
 3j+2a+1&-2j(j+a)&0\\
 1&0&0\\
 0&0&j+1
 \end{pmatrix}
$$

sends $(y_j,y_{j-1},j!)$ to $(y_{j+1},y_j,(j+1)!)$.
The product for $j=0,\ldots,\ell-2$ has completely known input
$(1,0,1)$ and yields the desired ratio
$y_{\ell-1}/(\ell-1)!$. A verified proper gcd during acquisition
may finish instead. The matrix entries have fixed degree, but its
length is the numerical parameter $\ell$.

Direct acquisition costs $O(\ell)$ ring operations. Polynomial
block matrices and monic multipoint evaluation give a paid
$\widetilde O(\sqrt\ell)$ ring-operation baseline. Neither is
polynomial in $n$. The next construction must acquire the selected
ratio or its useful sign/factor readout more cheaply. Constant
matrix dimension, geometric Newton coefficients, and a short
recurrence do not themselves establish that cost bound.

The [shared-tail identity](dyadic-selector-shared-tail.md) now retains
the cross terms under the actual binary covariance:

$$
 S_{2m}(a)=(-1)^bS_m((a+b)/2)^2
       +2f_m((a+b)/2)T_{m,b}((a+b)/2),
 \qquad f_m(y)=2^mQ_m(y)/m!.
$$

Every beyond-child contribution has the same boundary factor.
An [initialized four-coordinate recurrence](initialized-shared-tail-contraction.md)
now acquires both corrections in $\widetilde O(\sqrt m)$ ring
operations by monic matrix blocks. It improves their direct $O(m)$
prefix-sharing evaluation; the parent already had the square-root
bound. One combination for a common child parameter reduces to an
endpoint product. The other still contains a prefix contraction.
On the correct bit the boundary factor vanishes in the dividing
component, but computing it already factors $N$. This identity
specifies what a further shared contraction must handle; it does
not yet provide a polynomial acquisition bound or choose the bit.

The precise missing theorem is an almost-surely correct public job
with conditional mean charged bit work $T(n)=C_0n^{k_0}$ on every
reached separating rectangle. This includes initialization,
intermediate sizes, memory access, random draws, failures, retries
and bounded output handling. Correctness and finite completion
mean outside that promise are unnecessary.

## 5. From that theorem to the unconditional endpoint

Let $P(n)$ bound per-state work outside the job. The guaranteed good
root's chain remains separating until it returns a verified factor.
Conditional expectation bounds its complete mean by
$G(n)=h(T(n)+P(n))$. Cap each **whole root chain** at
$\lceil2G(n)\rceil$ charged bit steps. Markov's inequality gives
probability at least one half that the good chain finishes. A timeout
never prevents the other roots from running.

A complete pass costs $O(KG(n))$, including every off-promise chain.
Fresh passes have expected count at most two. Consequently

$$
 \mathbb E[\text{total bit work}]
 =O\!\left(n^2\bigl(T(n)+P(n)\bigr)\right).
$$

An actual shared construction can instead prove a mean $G(n)$ for
the entire correct good chain. The same cap gives expected $O(KG(n))$,
without requiring separate per-call bounds or charging shared work twice.

No independence between calls within a chain is required. A proved
polynomial $T$ closes this route. A deterministic promise-time bound
instead gives deterministic whole-chain caps: the good chain finishes
within its bound, and off-promise chains cannot delay the other roots.
This yields deterministic polynomial factoring.

## 6. Next decision and proof boundary

The next acceptance test is a **public acquisition construction** for
the initialized scalar above, with a proved polynomial mean on the
stated promise. A different output may replace the exact sum only
with a proof of the sign or factor guarantee. A new representation
must charge its construction and all intermediate work. A randomized
shortcut must bound the actual fixed-input success and work law;
random parity guesses alone do not preserve a chain with polynomial
success probability.

The parent and shared correction now both have proved constant-size
initialized recurrences. Their numerical-length matrix products remain
the cost to reduce. Another finite-state closure alone would not lower
that cost; the next improvement must bound actual product acquisition,
share work across the reached dyadic queries, or give a cheaper verified
sign or factor readout.

The dependency chain is now:

**public roots → normalized digit selector → acquired sign or factor →
proved conditional mean → one continuing child → capped whole chains →
unconditional factoring.**

The acquisition and mean-bound edges are open. The other arrows have
ordinary proofs. The finite progression/cofactor identities and
[normalized interpolation core](normalized-progression-selector-formalization.md)
are Lean-checked within their stated scopes. Neither checked algebra nor the classical
matrix-block baseline supplies the missing polynomial acquisition.

## 7. What the quantitative tensor route must change

The [existing uniform tensor algorithm](uniform-tensor-rate.md) has
the following explicit unconditional deterministic bound for its earlier
schedule. Section 18 records a stronger reviewed external construction.

$$
 2^{O(n/(\log n)^c)},\qquad c=\log_{16}(12/11)>0.
$$

This is a quantitative consequence of its actual recurrence and
paid machine implementation. Its group parameters obey
$K_0=48$, $K_{j+1}=9K_j^{16}$; with $P=K_\ell$ and
$P^{40}\le n<9^{40}P^{640}$, its full exponent is bounded by

$$
 O\left((11/12)^\ell n+n/P+P^8n^{3/4}+P^{38}\right).
$$

The contraction product, intermediate tables, selector paths,
modulus and compilation are all included. The result sharpens an
existing algorithm's stated rate; it is not a polynomial result or
a claim of the best available general bound.

For this route to reach the endpoint, a replacement must do both:

1. Reduce the residual contraction to logarithmic exponent. Driving
   the present geometric width upper bound to $O(\log n)$ takes
   $\Theta(\log n)$ levels, while its parameter growth supplies only
   $\Theta(\log\log n)$.
2. Bound the aggregate acquisition and history evaluation by
   $2^{O(\log n)}$. More levels, fixed-size gate descriptions or
   a smaller residual width do not alone pay those operations.

The displayed estimate cannot be made polynomial by tuning $P$:
making both $n/P$ and $P^{38}$ logarithmic is impossible. This
rules out that proposed use of the estimate, not an improved
algorithm or sharper analysis. Fixed-parameter zero padding also
fails to preserve the source's shrinking width: restoring $K$
output groups to $G^2$ groups multiplies the dense width metric by
$G^4/K^2=81K^{30}$. A representation with variable widths would
need its own bound on the local sums it absorbs.

The direct dyadic scalar remains the narrower target in Sections
2–6. A successful shared tensor construction can serve that target
without contracting an arbitrary network. Accept it only after it
acquires a useful sign or factor on the actual reached family and
proves the full fixed-input work bound. The next mathematical gain
must be in that acquisition, not another constant-state description.

## 8. A concrete randomized replacement and its remaining cost

The [translated-crossing construction](translated-crossing-sampler.md)
now replaces each crossing by one sampled row factor. Its exact
eight-word average is the original equality; every sample factors
through only the original word width. All row pairs consequently
have the same width $G(G+1)\lambda/2$, so the next clique uses the
rows directly, with no grouping search or coefficient-mode sum.

This gives an actual square-tower schedule, $K_{j+1}=K_j^2$, and
exact width shrinkage $(K_j+1)/(2K_j)$. Explicit table acquisition,
signed bit lengths, the original top initialization and bottom
enumeration give $C_s(n)=2^{O(n/\log n)}$ work per complete sample.
Its mean is the required prefix count. That is a sampled evaluator,
not yet a factoring bound.

Its unresolved statistical quantity is now explicit:

$$
 V_N(z)=\sum_j\mathbb E\left[
    \sum_{\omega\ne0}a_{j,\omega}^2\right].
$$

Here $a_{j,\omega}$ is the signed sum of actual balanced assignments
with the specified crossing Fourier label, in the network reached
at level $j$. The formula is an equality for the complete sample
variance. It includes correlations and all accumulated tensor weights.
Count zero, one or two at the original boundary does not itself
control this quantity.

A proved bound $V_N(z)\le V(n)$ on the needed queries would give
expected factoring work $\widetilde O(n(1+V(n))C_s(n))$ by independent
averaging, count descent and final factor verification. Polynomial
variance alone still leaves the subexponential sample acquisition.
The next acceptance test therefore concerns their joint price, or
a cheaper construction with a proved fixed-input progress law.
An unbiased identity or a short sampled description is insufficient.

## 9. The acquired arithmetic middle and the next bounded join

The [native-character compiler](native-arithmetic-gate-compiler.md)
now acquires the actual bilinear and inverse-transform middle block
in polynomial bit work. A complete-ring bilinear character sum is
zero or a known integer amplitude times one known phase, found by
gcds and linear transforms. Summing the internal inverse-transform
frequencies substitutes their unique allowed values; there is no
internal-frequency enumeration. Input-digit and carry spectra also
have paid polynomial-precision constructors.

This removes a real statistical cost: exact inverse-transform
elimination divides the independent-edge sampler's second moment
by $M^{A^2}$. But its remaining variance is still at least
$M^{2A^2}-16$ for valid semiprime prefix queries. Thus inexpensive
independent-frequency samples do not close the expected-time proof.
That calculation does not bound a different, correlated sampler.

The next concrete acquisition target is the bounded-digit join

$$
 \sum_{P_i\in I_i,\ Q_j<B}
 \chi_M\left(\sum_{i,j<L}\gamma_{i+j}P_iQ_j\right).
$$

Here $I_i$ are the actual prefix intervals and the coefficient matrix
is Hankel. One complete bounded-input family is acquired: geometric
frequencies $\gamma_j=tB^j$ reduce the entry to a count of multiples
in one interval, evaluated by two floor divisions. Averaging just
that family retains only $PQ=N\pmod M$, so it does not replace
the full carry constraints. The acquired Gauss-sum formula applies to full residue
ranges; it cannot replace these digit bounds. The next proof must
either acquire the bounded join with controlled total work or retain
its correlations in a sampler with a proved cost-to-progress bound.
Applying the native compiler inside a chirped crossing also needs
a closure proof for the additional coupled phases. Local gate
formulas alone do not provide that closure.

## 10. Which remaining theorem would actually close the route?

The endpoint remains unconditional expected-polynomial factoring for
every fixed semiprime. The native compiler has acquired gate entries
and the complete middle block; it has not acquired their final
contraction. The three current routes have different remaining tasks.

**Exact native contraction.** Write $K_I(\gamma)$ for the bounded
Hankel sum in Section 9. Even a polynomial algorithm for each requested
$K_I(\gamma)$ would leave its join with the carry tensors, including
their endpoint pins and coefficient ranges. Summing exponentially many
output frequencies is not paid by a per-entry bound. A complete result
must instead acquire the needed carry-weighted contraction, or an exact
representation whose construction and final join both have polynomial
total work. It must retain the original interval $I$. The acquired
geometric-frequency family keeps only a modular product test and cannot
replace that requirement.

The acquired modular composition gives a smaller next formulation.
Choose an even power of two $T>N$, with $\log T=O(n)$, and put
$M_-=T-1$, $M_+=T+1$, $D=T^2-1$. Intersect the requested prefix
interval with $[0,T)$ and call the result $I$; this retains every
possible positive divisor of $N$. Each separate character entry
has a polynomial complete-period constructor. Their joint congruences
retain the exact integer product for $P,Q<T$. Thus the actual
all-divisor prefix count is

$$
 C_N(I)=\frac1D\sum_{\tau\bmod D}\chi_D(-\tau N)K_I(\tau),
 \qquad
 K_I(\tau)=\sum_{P\in I,\ Q<T}\chi_D(\tau PQ).
$$

This replaces the growing-dimensional Hankel expression by one
bounded two-variable entry and one target Fourier coefficient. The
first operation now has a proved deterministic polynomial constructor:
[bounded bilinear acquisition](bounded-bilinear-character-acquisition.md)
returns every requested $K_I(\tau)$ to absolute error $2^{-b}$ in
$\mathrm{poly}(n+b)$ bit work, uniformly in $\tau$. It retains the
sharp input intervals, constructs every lattice generating function,
and pays for singular terms and cancellation precision. The finite
reciprocal kernel and its polynomial dataflow are Lean-checked; the
analytic and bit-cost theorem is ordinary.

The remaining native target is to acquire the displayed coefficient
with polynomial total work. An acquired representation stable under
that final operation, or a useful joint sampler with a proved total-work
bound, would suffice. The new entry constructor alone does not pay a
$D$-term frequency sum. Its band polygons have $\tau P$ in their
constraints: at supplied $\tau$ these are linear in the lattice variables,
but not when $\tau$ is another variable. Likewise, the reciprocal
approximation is proved at the requested root embedding; conjugating
one approximant does not preserve its band convergence. The next
construction must share the actual frequency dependence, or prove a
useful fixed-input sampling law. The
[correlated modulus calculation](native-arithmetic-gate-compiler.md)
supplies the exact product and prefix identities needed for that readout.

The [general polygon constructor](gaussian-mask-quadratic-acquisition.md)
now acquires the full complex quadratic entry on every bounded convex
rational polygon, including weighted or translated triangles and their
prefix intersections. A whole-lattice Gaussian mask expansion, paid
normalized genus-two reduction and exact signed triangulation give
polynomial work in the complete binary input and requested accuracy.
The earlier $2ab$-residue enumeration is no longer required. A proposed
shared cover still has to bound its complete list and coefficient costs;
the target coefficient requires joint evaluation or a proved useful
sampling law beyond this pointwise theorem.

Exact reciprocal tracing now identifies the remaining scalar condition.
With $T=2^n>N$ and $M=T^2$, intersect the requested prefix with
$[1,T)$ and call the result $I$. Oddness makes the relevant inputs
units, and the raw all-divisor count is precisely

$$
 \#\{P\in I:P\text{ odd},\ [NP^{-1}]_{2^{2n}}<2^n\}.
$$

This reconnects the native route to the existing dyadic inverse-window
problem. The trace itself is evaluated; the sum of those indicators is
still unacquired.

The [actual readout analysis](fourier-readout-acquisition.md) also shows
that ordinary importance weighting cannot supply a polynomial variance
bound on broad factor boxes. A non-target product has exponentially many
in $\sqrt n$ retained divisor pairs, forcing a large uniform absolute
mean, even on odd boxes and after polynomial-size dyadic coset batches.
This is a lower bound on the stated estimators' moments, not on arbitrary
readout time. An arithmetic control that achieves polynomial variance
and has polynomially bounded residual mean must match these large
non-target coefficients; its values, mean
and proposal normalization must all be acquired. The next native result
must price that additional arithmetic, another useful joint contraction,
or a different progress law.

**A useful randomized contraction.** The present native independent-edge
sampler has polynomial acquisition cost but exponentially large variance,
even after the exact inverse-transform elimination. The translated-crossing
sampler has a proved subexponential acquisition cost and an unresolved
energy sum. These are two separate deficits. A changed sampler must
prove its actual acquisition cost together with a useful fixed-input
success law; small mean count does not supply either bound. For a native
chirped construction, first check closure of the actual acquired entries:
a product of two bilinear `MID` messages generally introduces degree-four
phases, outside the present complete quadratic compiler. No such closure
or useful global statistical bound is established.

**The shorter remaining implication is the selector route.** Its public
initialization, one-child transfer and complete capped scheduling are
already proved. Only the reached family is required:

$$
 a=c/D\pmod N,\qquad D=2^{t+1},\qquad c\text{ odd},\quad 1\le c<D,
 \qquad L=\lfloor B/D\rfloor,
$$

with the short tail tested before the even rectangle $\ell=2\lfloor L/2\rfloor$.
On a surviving good chain, $c=p\bmod D$, the unique zero has index
$i_*<\ell<p$, and the needed output is a verified factor or a residue
$\delta=(-1)^{i_*}\pmod p$. Exact acquisition of
$S_\ell(c/D)$ is sufficient. A proved polynomial mean for the entire
good chain is also sufficient; it need not be decomposed into uniform
per-call costs. Sections 1–5 then give the endpoint, including all
off-promise chains and verification. That acquisition theorem is still
open, not a standing assumption in the desired final theorem.

There is a precise possible bridge from the new native compiler, but it
does not yet shorten numerical-length iteration. With
$\chi_N(x)=\exp(2\pi i x/N)$, the acquired complete sum is

$$
 G_N(c)=\sum_{x,y\bmod N}\chi_N(cxy)=N\gcd(c,N).
$$

At a separating even rectangle, let $p_*$ be its dividing prime.
All but the unique zero factor have gcd one, so

$$
 \frac1N\sum_{i<\ell}(-1)^iG_N(a+i)
   =(p_*-1)(-1)^{i_*}.
$$

Thus an acquired exact aggregate would reveal both the bit and the
factor. The current compiler acquires its individual summands only.
Exchanging the sums introduces the phase $(a+i)xy$, which is cubic in
the joint variables and has a bounded index $i$. The quadratic theorem
does not evaluate it, and direct acquisition still takes $\ell$ terms.
This identifies the missing transfer rather than asserting one.
The next advance must change one of these actual acquisition costs or
prove the required useful sampling law; another compact description
alone would leave the endpoint unchanged.

## 11. The complete route after quadratic polygon acquisition

The latest theorem closes the following construction with unconditional
polynomial bit bounds:

$$
 \text{rational polygon and quadratic phase}
 \longrightarrow \text{short whole-lattice Gaussian mask}
 \longrightarrow \text{normalized genus-two sums}
 \longrightarrow \text{the requested complex entry}.
$$

The mask's coordinate/facet error composition is Lean-checked. Its
analytic construction, period reduction, transformation phases, tails,
fixed-degree weights and signed triangulation have ordinary proofs.
Weighted or translated triangles and arbitrary supplied prefix
intersections no longer require a new domain theorem. Their full binary
input, coefficient and accuracy costs are included.

The next concrete extension can be stated without modular aliasing or
high output precision. Put $T=2^n>N$, $\kappa=n+4$, and for an integer
interval $I\subseteq[2,\lfloor\sqrt N\rfloor]$ define

$$
 H_N(I)=\sum_{P\in I}\sum_{Q=1}^{T-1}
                     e^{-\pi\kappa(PQ-N)^2}.
$$

For distinct primes $N=pq$, $p<q$,

$$
 0\le H_N(I)-[p\in I]<T^2e^{-\pi(n+4)}<1/16.
$$

Therefore an acquired value within $1/8$ gives the exact count by
rounding. The [complete reduction](squared-product-gaussian-target.md)
constructs its coordinate masks in polynomial work. The only additional
factor in each resulting Gaussian term is
$e^{-\pi\kappa(PQ-N)^2}$. Its real exponent has degree four; the
acquired theta theorem handles the degree-two part.

| Checkpoint | Required result | Present status |
|---|---|---|
| Public initialization | Construct $n,T,I,\kappa$ and the entire rational Gaussian mask list using only $N$ and the requested interval | Proved polynomial bit cost |
| Shared contraction | Evaluate this produced list, retaining its squared bilinear defect, to total error below $1/8$ | Open construction and cost theorem |
| Exact readout | Round to $[p\in I]$ | Proved by the displayed error bound |
| Factor reconstruction | Bisect the original interval and verify its final integer | $O(n)$ readouts and polynomial additional work |
| Unconditional complexity | Bound the complete visited computation by a fixed polynomial, deterministically or in expectation for each $N$ | Requires the shared-contraction theorem and its actual correctness/success law |

The most direct construction to seek is a polynomial-size, publicly
computed compression of the produced terms into the already acquired
quadratic-Gaussian family, with a proved total lattice error and
polynomial coefficient lengths. A shared integral identity could replace
that compression. Gaussian Fourier inversion does give an exact integral
of acquired quadratic entries, but its periodized weight is nearly
constant and the integral is still the target Fourier projection.
A short integration interval does not bound the number of evaluations.
Neither description is currently a polynomial algorithm.

There is a specific cost constraint on that integral approach. For the
actual broad coordinate Gaussian, an [explicit cover by fixed reduced
theta charts](shared-theta-chart-cost.md) requires $\Omega(\sqrt N)$
charts. This follows from the imaginary-part transformation and an
integer entry of the symplectic denominator. Thus the next construction
must share or sum many transformations at once, use another integral
representation, or evaluate the squared-product contraction directly.
This count concerns fixed-chart covers, not all integration algorithms
or all possible shared representations.

The sufficient selector route remains shorter as a formal implication:
public even roots, one correct dyadic selector chain, then a verified
factor. A proved uniform polynomial mean $G(n)$ for one proof-selected
good chain gives total expected $O(nG(n))$ through the existing caps.
No conversion from the new quadratic polygon operation to that modular
truncated-binomial selector has been established. Thus work should switch
to it when an actual identity reduces its acquired cost, not merely
because its recurrence has few coordinates.

For the Gaussian route, a deterministic per-query bound $C(n)$ gives
$O(nC(n)+\mathrm{poly}(n))$ total work. A polynomial expectation for the
complete correct visited family suffices instead. A fallible procedure
must prove a useful fixed-input verified-success law and charge failed
passes; factor verification alone does not make its attempts likely to
succeed. These bounds must follow from the constructed contraction.
They are not standing assumptions in the desired endpoint.

This is the current full route, with one substantive arithmetic stage
open on either branch. Its difficulty is not measured by the number of
boxes in the table. The next successful stage must reduce the actual
joint contraction cost or prove its complete expected cost-to-success
bound; extending the catalogue of separately evaluable polygons would
leave that stage unchanged.

The [FFT refinement](fft-shared-product-readout.md) now identifies a
specific shared operation to test. With the target phase retained,
the functions $U_j(t)=2^{-j}\sum_{r<2^j}F(t+r/2^j)$ obey
$2U_{j+1}(t)=U_j(t)+U_j(t+2^{-(j+1)})$. The first $n$ odd-grid packets
at the distinguished origin vanish. At the next level the exact
remaining value is $D_n=\sum_{P\in I_o}(-1)^{b(P)}$, where
$b(P)=(P[NP^{-1}]_T-N)/T$. This finite alias refinement and its actual
odd-frequency packet are Lean-checked. The full shifted functions
are not thereby acquired. A useful representation must evaluate the
correlated averages without expanding their numerical-width grids.
For the explicitly shifted-grid sampler, the exact variance is the
squared mass of the other coefficients in the target residue class;
its derived bound is specific to that sampler.

Two other tested transformations are recorded in working notes to
preserve the distinctions needed for the next construction.
[One-coordinate Poisson summation](squared-product-poisson-contraction.md)
gives a paid pointwise evaluator but leaves a reciprocal family in the
outer variable. [Packet and orbit grouping](shared-theta-packet-readout.md)
keeps an inverse-window count or an unacquired orbit multiplicity.
These identities do not supply new total acquisition bounds.

## 12. Acquired controls and the remaining joint work

The [product-band control](dyadic-product-band-control.md) is now an
actual public construction. It retains every factor pair through
$O(n)$ rectangles, each with $N/2\le PQ<2N$. Its removed complement
has zero target Fourier coefficient, and every supplied control or
residual entry has polynomial bit cost. A constructed gcd injection
from product collisions to positive four-factor tuples gives

$$
 \mathrm{Var}(\Re Y)\le\mathbb E|Y-C_N(I)|^2
                 \le2N(1+\ln(2N))^3.
$$

The finite injection is Lean-checked; the harmonic estimate, Fourier
specialization, precision and verified sampling proof are ordinary.
The resulting expected $O(N\,\mathrm{poly}(n))$ algorithm improves
this raw sampler's statistical bound but is slower than the existing
factoring algorithms. It does not change the best bound in the table.

The [tangent–secant construction](tangent-secant-fourier-collars.md)
makes a finer tradeoff explicit. A dyadic band with $K$ subdivisions
has rational endpoints $a,b$ and midpoint $c$; each piece retains

$$
 a\le P<b,\qquad
 N(2c-P)/c^2\le Q\le N(a+b-P)/(ab).
$$

All true target pairs remain, every retained defect satisfies
$|PQ-N|\le H=N/(4K^2)$, and the pieces are disjoint on integer inputs.
A Fourier modulus strictly greater than $H$ isolates the zero defect.
The fully evaluated list and grid cost
$O((K+N/K)\,\mathrm{poly}(n+\log K))$; their construction, scalar
approximation and rounding are all paid. This certificate optimizes
at the numerical $\sqrt N$ scale, not at a polynomial in $n$.

For this Fourier implementation, the sharing problem is the sum over this
particular polygon list and its Fourier grid, with their common target
phase and retained prefix. A binary description of $K$ does not acquire
the $K$ pieces, and fast evaluation of one piece does not acquire all
its frequency averages. A successful representation must construct and
sum those coupled contributions with a smaller proved total cost, or
supply a changed estimator with a useful fixed-input work/success law.
The whole-path expectation can include unequal seeds, but its bound
must come from that construction.

Clipping the cofactor ranges changes the original FFT messages.
The first-$n$ zero-packet theorem for complete $Q$ ranges cannot be
reused for these controls without acquiring the correction packets.
Likewise the discarded region's mean is zero on the original no-alias
grid, not necessarily on the smaller residual grid. These distinctions
must survive any shared implementation or formal composition.

## 13. Reusing exact collar counts

The next construction bypasses the Fourier grid. Each constant-facet
collar piece and each coordinate restriction has an exact integer count
acquired through rational floor sums and Euclidean reciprocity. Count
zero removes a branch; otherwise coordinate bisection enumerates its
points. With $M$ actual retained pairs, the complete sequential work is
$O((K+M)\,\mathrm{poly}(n+\log(K+1)))$. Pieces can be generated and
discarded in order, giving polynomial working space. This is an actual
acquisition algorithm, not a supplied count oracle.

The positive-pair encoding $(P,Q)\mapsto(PQ,P)$ gives

$$
 M\le\sum_{|d|\le\lfloor N/(4K^2)\rfloor}\tau(N+d)
   \le\left(1+\frac{N}{2K^2}\right)N^{o(1)}.
$$

The finite encoding and cardinality bound are Lean-checked. An elementary
prime-exponent argument proves the ordinary uniform divisor estimate;
the divisor sets themselves are never acquired. Choosing
$K=\lceil N^{1/3}\rceil$ gives $N^{1/3+o(1)}$ deterministic work. Stored
counts also support uniform candidate sampling with the same expected
bound; sorted rank batches pay for list access on a sequential machine.
See the [complete construction](collar-candidate-readout.md).

This reduces the collar route's bound from the square-root to the
cube-root scale. It does not change the stronger selector or global
factoring baseline. In particular, no polynomial expected-work theorem
has been obtained merely by allowing random seeds.

The next substantive target for this construction is to acquire or sample
the useful part of a thin collar without paying for every explicit piece
or every retained nuisance point. A theorem proving polynomial expected
total work and verified success for that public construction would finish
the endpoint. The current balance in $K$ does not establish it. Further
sharing must reduce that actual total; another per-piece speed estimate
would leave both numerical scales in place.

## 14. Adaptive widths and resolution of whole lines

The [adaptive construction](adaptive-collar-refinement.md) now refines
only pieces whose integer points remain noncollinear. Two acquired
points determine a line; an exact count of the intersection certifies
whether it contains the entire candidate set. A target on
$AP+BQ=C$ satisfies $AP^2-CP+BN=0$. Integer square roots, division and
verification resolve the whole set in polynomial bit work, however
many points it contains. Empty and singleton pieces are immediate cases.

Endpoint tangents make the masks nested. Their closed collar is a
triangle of area $N(b-a)^3/(2ab(a+b))$. Integer noncollinearity requires
area at least $1/2$, so dyadic refinement reaches resolvable pieces by
the cube-root scale. This proves
$O(N^{1/3}\,\mathrm{poly}(n))$ work with polynomial workspace and removes
the previous divisor-growth factor. The actual boundary, line and
vertex-area identities are Lean-checked; counting, lattice geometry and
complexity are ordinary. No new global best factoring bound is claimed.

There is also an actual [random local refinement](random-offset-collar-refinement.md),
using at most three shifted children per piece. For a retained point
$(P,Q)$, defect $d=PQ-N\ne0$, and grid width $w\le P/2$, put
$r=2\sqrt{N|d|}/(Qw)$. Its continuous-shift survival probability is
$\sqrt{\max\{0,1-r^2\}}$ for positive defect and
$\max\{0,1-r\}$ for negative defect. Zero defect always survives.
A public finite offset mesh makes the conditional expected-mass error
at most $1/16$ with only $O(n)$ random bits. All parent constraints,
list operations and unsuccessful refinements are paid. The same
cube-root work bound holds on every seed.

The desired improvement is now precise: bound the **expected total
number of visited pieces**, including discarded ones, by a polynomial
for every fixed $N$. Each piece has polynomial bit cost and target
retention is exact, so this would prove expected polynomial factoring.
The charged continuations are noncollinear pieces, not individual
nuisance points. The proved one-point law controls expected mass but
does not yet control this joint branching. In particular, slow survival
of small defects cannot simply be omitted from the expectation.

## 15. Coarse caps and a joint statistic

The [coarse-cap proof](coarse-collar-noncollinearity.md) changes the
trajectory of the adaptive branch. Every assigned interval in a full
band $[A,2A)$ retains the cap between $N/x$ and its own secant, even
after all earlier random masks. Width at least $16\sqrt A$ forces an
actual four-point odd-source integer rectangle inside that cap. The
candidate set cannot be an affine leaf. A completed band therefore
has more than $\sqrt A/16$ leaves on every offset sequence.

Two full bands with $A>\sqrt N/8$ are available, and at least one is
false. Under uniform random root order, that false root precedes the
target root with probability $1/2$. If roots are completed one at a time
and only a verified target pair stops the search, the expected visited
work is $\Omega(N^{1/4})$ for each sufficiently large fixed input.
Source-ascending order has the same completed false-band cost when
$p>\lfloor\sqrt N\rfloor/2$. These ordinary proofs do not bound
additional factor tests, other early-search laws or a collective
resolver for noncollinear regions.

Thus the next step cannot be merely a polynomial drift estimate for
that unchanged policy. It needs a new operation or a different proved
search law that avoids separately finishing these false regions.

One new acquired ingredient is the [Gram statistic](collar-gram-refinement.md)
$\Gamma(S)=\det\sum_{(P,Q)\in S}(1,P,Q)^{\mathsf T}(1,P,Q)$.
Six exact polygon moments compute it in polynomial bit work. The
ten mixed floor moments of total degree at most three close under
one Euclidean recurrence, so this construction pays for the whole
moment vector. The actual ordered-triple identity
$6\Gamma=\sum\Delta^2$, its nonnegativity and the common-line readout
are Lean-checked.

For one shared random offset, a triple remains in one child exactly
when its common offset lies in one explicitly derived interval. This
gives the exact conditional law for $\sum_c\Gamma(S_c)$, retaining all
correlations. A power-of-two offset mesh at least
$32\max(|S|,\Gamma(S))$ bounds both reference errors by $1/16$ with
$O(n)$ random bits. Parent and sampled-child statistics are acquired;
the weighted triple mean and a faster collective readout are not.
The larger finite mesh does not escape the coarse-cap invariant.

The concrete opening is to use these shared statistics in an operation
that resolves multiple noncollinear pieces or produces a verified
factor without completing a false root. Its construction and total
fixed-input work must be proved before it can replace the current
cube-root upper bound or yield polynomial expected complexity.

## 16. Acquire a slab family jointly, then connect its law to the target

For a fixed rational parent polygon, the
[common-index Gram construction](fixed-slab-gram-acquisition.md)
now acquires $A(l,r)=\sum_{l\le j<r}\Gamma(S_j)$ for equal-width
slabs in polynomial complete binary-input work. Its seven-variable
triple representation and degree-four weight lift use only a constant
number of unweighted lattice counts in dimension at most eleven.
The signed quotient and finite fiber/aggregate identities are
Lean-checked; the actual count acquisition is an ordinary proof.

This permits exact range skipping, enumeration of the $H$ positive
slabs in $O(1+H\log(K+1))$ acquired calls, and an exact sampler with
$\Pr(j)=\Gamma(S_j)/A(0,K)$, when $A(0,K)>0$, in polynomial expected
work. The binary slab count does not force a numerical-$K$ preparation loop. These are
completed collective operations, with their input and output bits paid.

The next arithmetic task is to connect a collective operation to factor
progress. Zero-Gram slabs may contain the factor, so the range-skipping
test cannot discard them from a factor search. A sampler supported only
on positive-Gram slabs may miss the target entirely. Separately, the
new tangent at $a+jw$ contains $j^2Q$; it is not a linear constraint
in the shared integer variables. Thus the present count does not yet
acquire the correlated mean for the changing collar family.

The two concrete options are a joint resolver for the retained affine
slabs, or an acquired extension that incorporates the indexed collar
geometry and proves a useful search law. Any randomized extension must
bound expected total charged work for each fixed $N$. Merely drawing
from the acquired geometric weight does not supply that bound.

A concrete candidate for the first option is recorded in the
[algebraic leaf working note](algebraic-collar-leaf-search.md).
Moments through degree $2D$ acquire a vanishing polynomial of degree
at most $D$ whenever one exists, with polynomial work in the numerical
$D$ and input bits. Stripping the known factor $PQ-N$, a weighted
target readout and univariate root isolation then resolve that whole
candidate set. When every singleton slab admits a degree-$D$ relation,
applying this operation to consecutive slab unions costs
$O(1+B_D\log(K+1))$ calls, where $B_D$ is the minimum number
of consecutive blocks admitting such relations. The algorithm does not
need that partition as input. This is an ordinary working proof;
the new algebraic resolver is not Lean-formalized.

For a public family that retains the target, polynomial degree and
description bounds together with polynomial expected preparation and
$\mathbb E B_D\le\mathrm{poly}(n)$ would suffice. The small-cover
estimate is not established. Merely adding polynomial-degree tests to
the old per-piece collar search still leaves the proved coarse-grid
obstruction. The useful next theorem must concern a shared
family and its actual relation-cover cost.

## 17. Replace complete low-degree covers by an acquired weighted draw

The [fixed-root cover argument](fixed-root-algebraic-cover-budget.md)
settles the old family's cover-size question. One unchanged balanced
root contains an explicit $m\times m$ integer grid with
$m>\sqrt N/2048$. Every complete cover by nonzero polynomial zero
sets pays total degree at least $m$, even with arbitrary grouping and
different invertible affine coordinates per piece. The finite grid
argument is Lean-checked. Random regrouping alone therefore cannot
make the degree-$D$ cover size polynomial when $D$ is polynomial.
The witness grid is target-free and has a public rectangle certificate;
deleting it changes the premise, but a small complete deletion scheme
has not been constructed.

A different acquired operation is the
[polynomial moment sampler](polynomial-moment-sampling.md). On a
supplied polygon family, its actual monomial Gram matrix yields the
integer weight $v(x)^{\mathsf T}\mathrm{adj}(G)v(x)$, normalized by
$r\det G$. All moments, coefficients and prefix weights have polynomial
acquisition cost in the input length and numerical degree. Its law is
$\ell(x)/r$, where $\ell(x)=v(x)^{\mathsf T}G^{-1}v(x)$.
For every degree-$D$ polynomial $g$, this is at least
$g(x)^2/(r\sum_Sg^2)$ simultaneously at every candidate. Thus a
concentration theorem can suffice without acquiring its witness.

The next constructive theorem should give a public random family and
bound its mean preparation plus the ratio $\eta/R$: on at least an
$\eta$ fraction of seeds, the family contains the target and admits a
degree-$D$ polynomial with target value one and squared mass at most
$R$. One draw per fresh family then has expected total factoring work
at most $\mu_N r_{\max}R/\eta$. The trial mean $\mu_N$ includes all
failed families, Gram work, sampling and verification. This permits
bad seeds and does not require every family to retain the factor.

The simplest candidate has already been tested mathematically. The
optimal polynomial in the single defect $PQ-N$ is acquired by a moment
matrix solve, but its squared mass is greater than $N/(2^{18}D^3)$
on sufficiently wide old balanced caps. Optimizing that weight alone
cannot supply the needed concentration. The full bivariate feature
space is larger; target-free controls or a different family may also
change the candidate set. A useful proof must establish concentration
or a newly priced readout in one of those actual constructions.

## 18. A stronger complete tensor bound and two inspected external sources

The [integer-factoring source review](integer-factoring-half-rate-review.md)
identifies a complete uniform deterministic finite-alphabet theorem with
time $2^{O(n/\sqrt{\log n})}$. Its actual tables, local states,
grouping search, signed arithmetic and unary padding are paid. The
source and checker are unchanged from the independently Lean- and
nanoda-verified proof commit. This is an external theorem, not a new
local kernel check. It replaces Section 7's earlier rate as the complete
tensor comparison point.

The gain comes from different proved crossing pieces and a schedule
with $\log K_\ell=\Theta(2^\ell)$ and padding coefficient
$O(2^{-\ell/2})$. With $r=2^{\lfloor\ell/2\rfloor}$, the full
constructor/evaluator exponent satisfies $E=O(n/r)$ and
$r=\Omega(\sqrt{\log n})$. This is a substantive change of acquired
operations and their cost proof, rather than extra levels in the old
recurrence. It does not make the table construction polynomial.

For the fine collar family, its prefix count is exactly a divisor
count on the clipped source interval. At most $2n$ binary-prefix
blocks reduce each interval to the external constructor's actual
queries, and $O(n)$ interval bisections locate the factor. All this
work retains the half-rate bound and avoids the numerical-$K$ loop.
Thus the source improves the active collar readout, not only a generic
comparison table. The next theorem must make this joint acquisition
polynomial in expected total work, or provide a cheaper separating
readout for the same family. See the focused note at the top.

The separate [solved-conjectures review](solved-conjectures-acquisition-review.md)
found a potentially useful way to avoid exponential transfer-state
enumeration: a positive stable transfer is approximated through a
polynomial-size cyclic permanent. Its actual hypotheses and output
are essential. The ordinary Boolean multiplication-gate polynomial is
not real stable, and the theorem returns a specified Perron root rather
than our separating coefficient. A usable new representation must
establish both the positivity/stability interface and the target
readout before this becomes a factoring operation. The other inspected
recurrence and finite-coin tools do not presently change the missing
acquisition or fixed-input concentration theorem.
