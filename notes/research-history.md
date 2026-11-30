# Research history and detailed navigation

This note preserves the former front-page narrative at
[`258d224c`](https://github.com/sashakolpakov/wimmelbilder/commit/258d224c3d2f4892382a554ab454177cc0ceee80).
Words such as “current”, “now” and “next” in the archived text describe
that snapshot. Code examples retain their repository-root working directory.
The original narrative is preserved; math delimiters and commands are
normalized for GitHub rendering. The pinned snapshot retains the verbatim original.

The [front page](../README.md) summarizes the present result and target.
Use the [complexity table](complexity-for-blake.md) for complete cost
comparisons and the [critical path](crown-jewel-critical-path.md) for
the active construction and remaining theorem.

## Later complete-bound update

The [joint parameter choice](joint-parameter-complete-descent.md)
gives complete expected work $`L_N[1/3,72935/852]`$, with
$`85\lt72935/852\lt86`$. It replaces the earlier leading constant
between 1509 and 1510 on the front page. The old bound and its proof
remain valid and are preserved below and in the comparison table.
The growth exponent is still one third; the polynomial and
almost-polynomial targets remain open.

## Archived front-page narrative

Exact algebraic methods for semiprime factorization, developed through mathematical proofs, Lean formalization and reproducible computation.

The aim is an unconditional classical algorithm that recovers the factors of every semiprime $`N=pq`$ in polynomial expected bit work, measured in $`n=\lceil\log_2 N\rceil`$. A deterministic polynomial bound would also meet the aim; no unproved acquisition or progress assumption may remain in the final theorem.

The [latest complete descent bound](smaller-degree-complete-descent.md)
is $`L_N[1/3,C]`$ with $`1509\lt C\lt 1510`$. Reducing the field degree and
adjusting its cutoff recurrence lowers the preceding leading constant
by a factor of ten; the acquisition proof and expected-cost analysis
remain included.

The [planted linear source](planted-linear-source.md) has an exact
likelihood ratio $`N`$ per coefficient row, regardless of row length.
Its finite source and extraction bounds are Lean-checked. It also
clarifies why a short algebra presentation with unequal local dimensions
does not yet supply an efficient dimension computation.

A [shorter thematic edition](../clean/README.md) collects the earlier collar,
binomial and tensor constructions, with a separate checked Lean library.

A [controlled source](adjacent-seed-square-candidates.md)
acquires $`k=(s-1)/2`$ independent seed parities whose unit products are
positive at every real embedding and squares in the completion above two.
A public choice of coefficient lifts enforces these conditions without
rejecting any seed images. A
[global-square reader](canonical-global-square-readout.md)
tests any sampled combination in polynomial work. The
[two-reference construction](reference-power-gate.md) now makes
specialization available for every returned field: increasing the
reference power from two to four changes the public derivative by
$`-4`$. For odd $`N`$, one choice has unit derivative or the first gcd
already supplies a factor. The field degree increases by at most two.

The [local character filter](local-square-character-filter.md)
now acquires binary equations on the exponent vectors, using finite-field
powers of the degree-four pair numerators. All global squares satisfy
these equations. If $`r`$ independent rows are acquired and the global
squareclass rank is $`c`$, sampling the nonzero remaining vectors gives
exact square probability $`(2^{k-c}-1)/(2^{k-r}-1)`$.
Remaining dimension zero certifies that this field has no nonzero square
relation; otherwise one sampled product is tested without enumerating
the $`2^k`$ family. A square gives a factor with probability one half.
The next estimate concerns a nonzero global kernel and small residual
rank $`c-r`$ under the actual field and filter law. An adaptive version
can instead use a proved expected cost per new dimension; failed prime
searches remain charged. The catalogue relation reader and
common-component compiler remain alternative acquired operations.

The [specialization analysis](generic-pair-squareclasses.md)
now identifies the source question more precisely. With the completion
parameter left transcendental, all $`k`$ pair squareclasses are independent.
A useful relation must therefore arise at the actual integer
specialization. The [ratio certificate](ratio-square-specializations.md)
now lowers the resultant's parameter degree from $`4\vert J\vert`$ to $`2\vert J\vert`$
without changing that event. For one pair the degree is exactly two,
and ordinary rational reducibility detects the square. An odd-degree
factor supplies its root explicitly. This gives a polynomial-size
family to study; its useful-specialization probability under the
actual source law remains to be estimated.
Every successful single pair also has a
[canonical norm cofactor of degree at most one](bounded-norm-cofactor.md).
This gives a complete polynomial certificate for the event; constructing
the certificate with the required public source residues remains the
arithmetic task.

A [prescribed-character source](prescribed-character-source.md)
can now construct any supplied finite character matrix with polynomial
coefficient lengths and acquisition work. Choosing its kernel to be
$`\langle b_{\ast}\rangle`$ leaves one possible nonzero square parity, decided
by one query. These are new coefficient lifts: their useful-square
probability must be estimated under the changed distribution.

The [finite-order reader](order-fiber-square-readout.md) handles
acquired global roots even when the public derivative is not invertible.
Its generated quotient is a product of fields at each prime; its
dimension counts allowed sign assignments. The
[full occupied prefix tree](order-fiber-support-trie.md) uses at
most $`2ka_0`$ quotient tests, where $`a_0\le d`$ is the acquired common
dimension. Its failure bound is $`2^{v_2(a_0)-k}`$, so any nonfull
fiber $`a_0\lt 2^k`$ gives success probability at least one half.
For odd $`a_0`$, [determinants](odd-fiber-determinant-readout.md)
give public roots directly. The remaining source task is to acquire
the global roots and a nonfull fiber at a proved paid rate.

A [public trace reader](order-fiber-fourier-readout.md) now
acquires public roots for the Fourier-support span before using any
saved private signs. On a nonfull fiber, at most $`2a_0-1`$ masks
suffice for one root or a factor. A larger
shared list of at most $`(k+1)a_0^2`$ traces acquires the entire
Fourier-span root basis. Its rank $`r`$ gives comparison failure
$`2^{-r}`$, with $`r\ge k-v_2(a_0)`$. This is deterministic polynomial
readout of the acquired fiber; its source cost remains included.

The same [trace method](commuting-square-representation-readout.md)
also accepts public commuting matrices $`M_i^2=R_iI_a`$ directly.
It retains their actual eigenspace multiplicities; $`2^k\nmid a`$
guarantees a public parity root. The source can therefore target a
polynomial-size modular representation instead of a number field.
The universal quadratic tensor has uniform multiplicities and gives
no parity direction by this readout.

### The construction

The starting construction samples factored ideals, squares their classes,
and tests the reduced leading coefficients for smoothness. An elementary
annulus count gives every class a controlled raw probability. Pairing
prime words within square classes loses a factor that cancels exactly
against the number of preimages under squaring. Shared smoothness tests
and the sparse dependency computation then give expected
$`\exp((1+o(1))\sqrt{\log N\log\log N})`$ bit work for every fixed
semiprime. The [complete proof](class-square-relation-acquisition.md)
prices the multiplier, ideal source, rejected proposals and factor readout.
This improves our preceding coefficient $`2/\sqrt3`$ to $`1`$, matching
the established Lenstra–Pomerance comparison.

An actual [recursive bootstrap](recursive-factorization-bootstrap.md)
now composes that general-input factorer with the reviewed external
multilevel-descent construction. One round changes the square-root-scale
coefficient $`c`$ to $`c/\sqrt2`$. Uniform recursive closure gives the
external bound
$`\exp((10^{13}+o(1))(\log N)^{1/3}(\log\log N)^{2/3})`$.
Its effective degree is $`O((n/\log n)^{1/3})`$ instead of
$`O(\sqrt{n/\log n})`$. The ordinary proof includes the auxiliary calls,
retries and a corrected intermediate tail estimate; the Lean scope is
the finite algebraic components. This is an asymptotic bound, with no
finite-size efficiency claim.

The current [complete cost proof](smaller-degree-complete-descent.md)
gives $`L_N[1/3,C_{\rm degree}]`$, where
$`C_{\rm degree}=(9344/30)/(1-2^{-1/3})`$ and
$`1509\lt C_{\rm degree}\lt 1510`$.
One shared field pool supports broader prime ranges; a product-count
bound reduces the private attempts, and an elementary Dickman
inequality reduces the point-search cap. A smaller degree with a
larger cutoff offset then divides the complete leading constant by ten.
The original certificate,
failed searches and every recursive call remain charged.
The one-third exponent is unchanged. The coordinate-recursion term
now determines the largest comparison, while raw-value work remains
part of the complete bound. The
[complexity table](complexity-for-blake.md) records the preceding
bounds and the separate conditional targets.

An [exact one-point field sampler](planted-smooth-value-field-source.md)
now chooses a factored smooth value first and reconstructs the
coefficients in polynomial expected work, with a proved conditional
distribution. The [two-point extension](planted-two-smooth-values.md)
does the same for two compatible values in one field. A
[square-cofactor variant](planted-parent-root-gate.md) now avoids
factoring the determinant and enforces a simple incoming root.
Integer lattice operations then acquire its
[ideal-square certificate](planted-square-cofactor-ideals.md).
This removes the small-prime base from that algebraic parity support.
The [compatible internal point pairs](square-target-point-pair-source.md)
are now acquired at the retained rational-point rate, without factoring
their determinant.
The [distinct-top construction](planted-top-square-unit-source.md)
also retains the saved seeds' actual prime incidence. Its equal targets
now give [global units](common-value-global-unit-source.md):
$`F(P_1-ZP_2)/D^2`$ is an integral polynomial with unit constant and
leading coefficients. This removes discriminant support from the
paired field rank, leaving at most $`d-1`$ free directions per field.
The [enlarged point source](square-rational-cofactor-point-source.md)
now supplies explicit square rational cofactors in polynomial expected
work. The [shared-prime source](shared-prime-coordinate-source.md)
now acquires two complete saved seeds with one prime denominator.
Its three-dimensional lattice proof gives raw acceptance at least
$`2^{-41}n^{-5}`$ for distinct-odd-prime semiprimes after explicit
fixed-range guards. No recursive coordinate factorization is needed.
The [growing batch](many-shared-prime-seeds.md) acquires $`k`$
such seeds in $`2^{O(k^2)}n^{2k+O(1)}`$ expected work, preserving
all $`4^k`$ conditional private root choices. Thus $`k=O(\log^{\ast}n)`$
costs $`n^{O(\log^{\ast}n)}`$ at the source stage.
If smaller prime sizes are unnecessary, a
[full-size source](full-size-prime-seed-source.md) improves
this to polynomial expected work in $`n`$ and $`k`$. It samples a
prime denominator and uses capped square-and-primality searches.
All $`4^k`$ private choices remain; the primes are now in $`(N/2,N)`$,
so this version gives no size reduction for recursive descent.
The [interval extension](variable-size-prime-seed-source.md)
does retain a controlled reduction: primes below $`N/n^C`$ cost
polynomial expected work for fixed $`C`$, and lose
$`C\log_2n+O(1)`$ bits. All unfavorable denominators and row
timeouts are included in that cost.

The [three-anchor cubic decision](three-anchor-cubic-acquisition.md)
pays every integer interpolation and signature test in polynomial
work. It obtains a common cubic and both units whenever the acquired
progression admits one; the elementary reader then gives factor
probability $`1/2`$. A complete attempt has polynomial mean cost.
The [admission count](independent-anchor-admission-bound.md)
now shows that the preferred shared-prime point law admits such a field with
probability at most $`\mathrm{poly}(n)/N`$. A charged-work cutoff
also covers selectors with occasional large outputs.

A [correlated conic source](conic-joint-cubic-source.md)
now acquires two norm-one units in one cubic and both full saved-root
fibers in polynomial expected work. Joint compatibility is explicit.
The [square-admission calculation](conic-cubic-square-admission.md)
then identifies its remaining loss: real signs and a Pell equation
restrict useful square parities to $`O(\log N)`$ coefficient values,
giving probability at most $`O(\log N/N)`$ under this fixed conic law.
The next source must change that arithmetic distribution. These
component bounds do not lower the complete factoring bound above.

The current [three-seed cubic interface](three-seed-cubic-interface.md)
removes the signature requirement. Three norm-one units in any
cubic give an exact primitive relation through $`O(B^6)`$ products,
where $`B`$ bounds their coefficient bit lengths. Four supplied
anchors determine one rational cubic; integrality, parity and one modular
congruence decide this construction. The
[four-point sampler](four-prime-anchor-points.md) acquires
the individual points in polynomial expected work, but its independent
law still has admission at most $`\mathrm{poly}(n)/N`$.
A useful source must correlate their actual unit images.

A [dense-fiber sampler](affine-coefficient-fiber-sampling.md)
now handles a growing number of supplied coefficient constraints under
explicit mesh and center bounds. It approximates the uniform law with
polynomial work in input size and inverse error. Under stronger center
bounds, [fiber counting](strong-center-fiber-mixture.md) also
acquires the correct approximate mixture weights with constant expected
rejection overhead. Compatible target acquisition remains separate.

Square certification now has a [shared-atom replacement](s-unit-relation-readout.md).
Signed descent cancels all good large ideal valuations exactly. An acquired
integer relation lattice on the original atoms then gives relations
among the compressed rows, using binary exponent lengths throughout.
An odd relation supplies a public square root by modular powers. This
removes the factorial-size certificate primes and expansion of row
products. Its cost is polynomial in the full acquired atom data;
the previously stated complete bound remains available.

Unfinished rows can now be pooled as well. A
[coprime ideal refinement](gcd-free-ideal-refinement.md) acquires
their exact residual-valuation kernel in polynomial work in the supplied
data, without factoring their norms. The public rank defect
$`m-\mathrm{rank}_{\mathbb Q}(VC)`$ measures independent combinations
that cancel the remaining valuations. Its growth under genuine fresh
rows is the next probability estimate to establish.

For [rows sharing private roots](shared-root-quotient-readout.md),
the progress measure now follows the original seeds. Independent
seed parities give independent factor tests, so roots can be reused
without assuming that every quotient is a fresh sample. All quotients
of already acquired vertex representations have an exact forest
compression. A faster shared search must acquire additional arithmetic
representations and increase the visible parity rank.

A [quadratic-atom construction](mixed-signature-quadratic-seed-family.md)
now acquires a field with exactly one real embedding and prescribed
positive norms. In degree seven, its three supplied unit images
[cover every modular square](mixed-unit-image-coverage.md) with
probability greater than $`2/5`$, using the uniform-square source.
Every target then has a short binary-exponent description. Finding
that description is one possible continuation. A more direct
[square test](mixed-unit-square-readout.md) checks the seven
nonempty products of the supplied units in polynomial work. A simple
public derivative test makes any resulting algebraic root evaluable
modulo $`N`$, retaining factor probability $`1/2`$. Public CRT choices
can [remove the obstruction at two](mixed-unit-square-classes.md).
However, the [actual seed count](mixed-unit-square-density.md)
bounds square-product probability by $`O(N^{-1/2}\log N)`$ for every
compatible choice of parameters of numerical size $`O(N)`$. This limits
ordinary reseeding in that family.

An [explicit cubic construction](cubic-square-construction.md)
now forces a global square by setting $`c=36A^2T^4-12T`$. For each
fixed admitted semiprime, at least one quarter of fresh uniform unit squares
admit compatible parameters with a usable modular map and $`O(n)`$-bit
coefficients. Their acquisition is one explicit quartic congruence
modulo $`N`$; its polynomial expected solution cost remains to be proved.
The complete bound above is unchanged.

A [unit-basis algorithm](cubic-unit-saturation.md) now recovers the
full positive unit group from a supplied full-rank family of short units
in fixed degree. It also enumerates every quadratic atom with the
required common ideal and norm within a prescribed coefficient-bit
bound, in polynomial work in that bound and the field description.
This closes the bounded-height search in the fixed field.
A [short-relation bound](short-unit-relation-admission.md) now
also treats fields chosen after seeing all independent square seeds.
At polynomial expanded height, useful admission in this construction
requires rank at least of order $`\sqrt{n/\log n}`$. Growing degree
remains compatible with polynomial exact relation readout. The next
[interpolation problem](growing-degree-unit-interpolation.md)
forces the required units. Its
[local parameter search](quadratic-unit-neighbor-search.md)
is now acquired: a canonical base has polynomial expected acquisition,
and each prescribed image has at most sixteen compatible candidates
in endpoint windows of at most $`N`$ integers. The classification uses
four divisor families and finitely many exceptions; the target image
determines each possible divisor without factoring the base gap.
The [joint selector](two-star-global-selection.md) is also
polynomial for distinct target images in one shared endpoint window:
its two-star structure and real-root locations remove the exponential
choice search. The independently sampled base law still admits a field
with probability at most $`(20(s-1)+1)/\vert \mathrm{QR}_N\vert`$ for $`s>43`$.
The next construction must couple the base and targets or change the
interpolation family, preserving a useful private-root direction.

The [scaled local search](odd-power-quadratic-norm-search.md)
now replaces enumeration up to $`Q=\ell^k`$ by polynomial work in
$`k`$, $`\log\ell`$ and the supplied coefficient-bit bound when both $`\ell`$ and $`k`$ are odd and $`\ell`$
is prime. It acquires the actual quadratic-order generator and every
bounded norm direction. For a distinct target with $`Q+2\lt N`$, it
also acquires the complete non-common-coordinate neighbor list;
common-coordinate solutions remain progressions under unit endpoint
guards. Seven arithmetic identities and denominator-clearing statements
are Lean-checked. The next construction must place these local pairs
in a growing admissible field family.

[Torsion pooling](torsion-image-pooling.md) also removes an
extra relation requirement. Dividing an exact unit relation by its
coefficient gcd leaves a root of unity. Its modular image has only
$`O(D^6)`$ possibilities for fields of degree at most $`D`$; repeated
images permit comparison of fresh square roots. The expected number
of admitted models is $`O(D^6)`$, or at most three for odd-degree
fields under ordinary ring specialization. This permits signed units
and a totally imaginary alternative. The cost of acquiring the models
remains charged separately.

A [mixed-sign pair](signed-quadratic-unit-interface.md) now
has a polynomial expected-work square-image source preserving all sixteen private
root pairs, and a paid modular-root completion. An irreducible
completion has no unit-rank surplus. The next construction must preserve
that surplus while acquiring the remaining signed congruences.

A [Gram anchor](tridiagonal-gram-anchor.md) now supplies a
monic polynomial of any chosen positive degree and a saved root of its constant
term modulo $`N`$, with polynomial expected acquisition work. Splitting
that root makes the product of the atom images equal the anchor's
constant term while retaining all conditional private root choices.
The next equations are the unit resultants and a suitable real-root
count. [Component extraction](factor-or-field-extraction.md)
already handles a reducible completed polynomial: it returns a factor
of $`N`$ or a field component with the same unit images. Irreducibility
is no longer a separate admission requirement.

A [complete quadratic catalogue](bounded-quadratic-unit-catalogue.md)
now acquires all bounded-height monic quadratics whose resultant with
a supplied simple totally real anchor is $`1`$ or $`-1`$. Its work is
polynomial in the anchor degree, coefficient bits and the supplied
coefficient-bit bound $`L`$,
even when the degree grows. A shared Horner norm table supplies exact
tests; strict concavity reduces the search to vertices of rational
integer hulls in two dimensions. This removes the search through
coefficient lifts. The next construction must choose the anchor and
square images jointly: fixing the anchor before fresh uniform targets
leaves only polynomially many available images.

The [adaptive exponent source](adaptive-exponent-compatibility.md)
now acquires an exact uniform tuple from an explicitly restricted
compatible family in a publicly chosen period box. Prime-power
component digits replace enumeration of all
tuples; noncommon tuples, when present in this family, cost at most
two expected draws. Common shifts reuse one integral interpolation.
Full completion and its admission rate remain separate.

The [smooth-period kernel](smooth-integral-exponent-periods.md)
finds the least period on a supplied small-prime support or certifies
its absence. When a supported period exists, it acquires the full
integral exponent lattice, exact count and uniform period-box sampler.
A verified smooth supported-coordinate annihilator supplies one
explicitly, without imposing smoothness on helper-helper differences.
Compact work is polynomial in the numerical prime cutoff and period
bit length. Principal-unit identities and the actual conductor/Bezout
descent are Lean-checked.

[Short signed exponents](short-integral-exponents.md) separate
expansion cost from that period. Lattice reduction acquires nonzero
and noncommon tuples with explicit determinant and diagonal-step
bounds. An infinite quadratic family has exponential least period
but a constant-size exponent and polynomial-bit interpolant.

A [known unit with public value one](kernel-unit-rank-readout.md)
also raises the sufficient free-rank bound from $`s-1`$ to $`s`$ for
$`s`$ genuine private-root rows. The unit must be non-torsion.
Dividing only the seed part of an acquired relation gives an
explicit annihilator for its primitive public product.
This permits a degree $`2s`$ completion with at most two real roots,
provided its constant term is $`1`$ or $`-1`$ and the other source
conditions hold. The added unit supplies no additional private root.

The [several-unit extension](several-kernel-unit-readout.md)
permits $`h`$ independent helpers. The
[power-of-two readout](two-primary-relation-readout.md) now
uses at most $`n+2`$ admitted relations in expectation, with polynomial
processing in their full explicit size. It removes the earlier
$`n^{O(h+1)}`$ readout factor, even for polynomially many helpers.
Its
[monic completion](integral-period-monic-completion.md) acquires
the modular root directly from a simultaneous integral interpolant.
For each expanded interpolant, an
[exact signature selector](signature-conditioned-monic-completion.md)
counts and uniformly samples all congruent completion lifts meeting
the chosen whole real-root bound, or certifies that none exists.
The next source estimate concerns short tuples with nonempty eligible
lift families and sufficient actual component/helper rank.
Under polynomial expanded-data and complete-proposal work bounds,
a uniform useful rate $`\rho\ge n^{-a(n)}`$ gives
$`n^{a(n)+O(1)}`$ expected work. The helper count enters the
explicit input size, not a separate exponent in this readout.

An [explicit joint source](adaptive-supported-exponent-source.md)
now acquires the square images and an integral exponent
$`(1,0,\ldots,0)`$ with polynomial expected work, without a period
search. Its single coordinate helper is automatically non-torsion.
The literal interpolation identities are Lean-checked. The canonical
lift geometry also has a proved restriction: for $`s\ge11`$, its
common shifts $`0\le b\le s+1`$ cannot meet the whole no-real
signature target. Eligible smaller components and changed sources
remain separate possibilities.

A [simultaneous CRT construction](two-supported-exponent-source.md)
now supplies two supported directions and a common shift for arbitrary
seed count, with polynomial coefficient lengths. It permits a
polynomial expected search of all bounded triples $`(b,\kappa_1,\kappa_2)`$.
For each triple, the
[nonnegative completion family](no-real-completion-interval.md)
is one exactly acquired closed interval; its endpoints and singletons
also supply eligible components. For this source, however, the
[whole natural shift range is empty](two-supported-nonnegative-obstruction.md):
when $`s\ge12`$ and $`0\le b\le s+1`$, nonnegative interpolation forces
both exceptional increments to vanish, and a reciprocal sign argument
excludes the diagonal case. This holds for arbitrary exceptional
increments, not only those below the search cap.

For $`s\ge6`$, an
[integer norm-polynomial argument](two-supported-component-degree.md)
proves that every irreducible component has degree at least $`s`$.
All actual completions are squarefree for $`s\ge6`$, so the acquired
critical-parameter search is empty for this source. A reducible
completion has exactly two components, of degrees $`(s,s+2)`$ or
$`(s+1,s+1)`$.

The same norm identity gives an actual search for noncritical
reducibility. With even $`s`$, each exponent triple has at most one
rational completion parameter to test. The only two patterns where
the linear coefficient equations vanish are proved irreducible for
every parameter. Integrality, the prescribed congruence and actual
components are tested in polynomial expanded work. Thus the search
exhausts reducible completions without scanning their heights.
The next rate concerns useful admission of these computed candidates.

The candidate's reducibility now has an
[exact quartic test](quartic-norm-admission.md):
after the acquired norm division, $`A^2-4B`$ must be a nonzero
polynomial square, with $`\deg A\le2`$ and $`B`$ monic quadratic.
A polynomial gcd then extracts both factors. A
[free CRT offset](free-offset-reducibility-selector.md)
can also be searched over its entire positive progression when a
nonzero compatibility polynomial is present. Its integer roots are
acquired without a numerical cutoff. The necessary residue test
depends only on the public square images and stays fixed under that
offset; identity branches remain explicit.

The [sparse-pattern theorem](sparse-exponent-irreducibility.md)
now sharply restricts this event. With $`h`$ noncommon slots and
$`d=\max(0,-b,b-s-1)`$, even $`s\ge7h+4d+11`$ forces
irreducibility. Thus the two-supported source cannot admit a reducible
completion in its natural range for even $`s\ge26`$, at any CRT offset.
Useful admission must come from a sufficiently displaced common shift
or a denser relative pattern.

The [growing block source](growing-block-square-source.md)
now acquires a dense exponent direction on arbitrarily many atoms.
For $`2k`$ independently sampled square images, a compatible system
of integer congruences constructs positive coefficients and an integral
block unit. All $`2k`$ private-root directions survive. Coefficient
bit lengths are $`O(k^8(n+\log k))`$, and complete source acquisition,
including rejected batches, has polynomial expected work in $`n,k`$.
This uses a general integer ideal certificate; it no longer requires
the rectangle's equality of block products.

The [dense-block selector](growing-block-critical-path.md)
then acquires every reducible completion using at most one candidate
per pair of block exponents, alongside the exact nonnegative interval.
The next arithmetic target is the useful admission probability of
this fully paid trial. For polynomial parameter caps, a rate
$`n^{-g(n)}`$ gives $`n^{g(n)+O(1)}`$ expected total work through the
existing one-helper readout. A slowly growing proved $`g`$ is the
intermediate target; no particular iterated logarithm is assumed.

The separated source's
[complementary labels](complementary-block-admission.md)
now have a sharper analysis. Its interior complementary range gives
irreducible completions, and a quantitative sign bound excludes
nonnegative completions there. These patterns cannot supply the
required field signature.

There is also a direct square-product branch. If the total integer
coefficient product is a square, comparison with the saved private
product root gives a factor with probability $`1/2`$.
The [complete shift selector](block-square-product-selector.md)
proves that only the least positive CRT shift can satisfy this event;
one square test exhausts all positive shifts.
With polynomial mean trial cost $`\mu_N`$, a useful event rate
$`\pi_N\ge n^{-g(n)}`$ would give expected work
$`2\mu_N/\pi_N=n^{g(n)+O(1)}`$. The next probability theorem must
concern the source offsets and scale, or a changed block geometry;
repeatedly increasing the common shift cannot improve this branch.

The [interleaved source](interleaved-gcd-repair-source.md)
now keeps paired coefficients $`B_i=A_i+1`$ and all $`2k`$
independent private roots. A deterministic gcd-repair loop replaces
the full slope lcm: every failed pass adds fresh prime support,
so the complete source still costs polynomial expected work.
For $`k\ge4`$, its
[square-product selector](repaired-block-square-selector.md)
also reduces every positive translation to one canonical square test.

An [explicit prime-support budget](interleaved-prime-support-budget.md)
now bounds the complete repair's expected logarithmic weight from
finite residue counts. A public prime filter removes selected support,
and the acquired bound $`U`$ gives an output with
$`\log_2 C\le\lceil2U\rceil`$ in at most two repair runs in
expectation. This preserves the private roots.

The [fixed small-prime sieve](interleaved-wheel-multiplier.md)
now acquires a whole successful multiplier family of density at least
$`5/8`$, with its exact uniform law. The
[actual conic-source average](interleaved-wheel-average-height.md)
also acquires coefficient heights $`O(k^2n+k^6\log(n+k))`$
with constant mean retries.

The integral-coefficient bound and endpoint irreducibility together
exclude the entire natural complementary one-helper field-signature
branch, even after repair.
The [real-root count](paired-helper-signature-profile.md) now
shows that the natural complementary field criterion requires at
least $`k`$ independent helpers, and at least $`k+1`$ for adjacent labels.
Two helpers cannot pass that criterion when $`k\ge3`$.
The finite translated-unit search also acquires longer stacks of
shifts separated by $`N`$, with polynomial search cost and explicit
rank tests. Under polynomial data and complete-proposal work caps,
a uniform conditional useful-trial rate at least $`n^{-a(n)}`$
now gives complete expected work $`n^{a(n)+O(1)}`$.
The helper budget may grow polynomially. The next theorem must
supply enough helpers or another admitted relation at a useful rate;
the source sieve alone does not provide that rate.

For several helpers, an
[exact exceptional-parameter catalogue](helper-rank-exception-catalogue.md)
removes helper-rank failures from the signature selector in
$`\mathcal L^{O(m^2+1)}`$ work. This is polynomial for fixed helper
count $`m`$; a nonempty retained family is still required.

For a further tensor bootstrap, an
[adaptive work budget](expected-shared-bootstrap-budget.md)
allows expensive child states when their conditional total weight
is controlled. It charges every retry and lookup while counting
genuinely shared computations once. A polynomial initial budget
would prove polynomial expected work; the arithmetic construction
still has to satisfy that inequality. The
[log-star specialization](log-star-shared-bootstrap.md)
gives $`n^{O(\log^{\ast} n)}`$ when a polynomially bounded active parameter
shrinks by a logarithm at each level and conditional work and branching
stay polynomial in the original $`n`$. The same intermediate target
would follow from a useful candidate rate $`n^{-O(\log^{\ast} n)}`$.
These are the next arithmetic bounds to establish.

An [exact tilted source](tilted-smooth-shell-source.md) also samples
factored smooth integers in polynomial expected work in the stated
range, without enumerating the prime base. Using this marginal source
requires joint acquisition under the short modular window and
the fixed polynomial's smoothness condition. Merely rejecting the
window after generating a smooth value is expensive. The
[divisor-block transition](divisor-block-modular-kernel.md)
instead samples its geometric fiber exactly before testing smoothness;
its uniform invariant law is proved, while initialization and improved
mixing still require a bound. The
[restricted ideal-pair count](polynomial-critical-step.md#14-class-squares-and-the-next-integer-contraction)
remains an alternative that preserves full squaring fibers.
The thinner-window and tensor constructions below remain alternative
routes to the same polynomial expected-work endpoint.

The collar route reuses exact piece counts for candidate sampling.
Its original balance gives $`N^{1/3+o(1)}`$ work. At a finer public width,
the complete collar contains only the factor pair; locating that pair
requires joint prefix counts without scanning the exponentially many
pieces. An external tensor constructor supplies those counts in
$`2^{O(n/\sqrt{\log n})}`$ work. The
[focused critical step](polynomial-critical-step.md) states exactly
what must become polynomial in expected total work.

The exact external evaluator also admits a
[single marked contraction](one-contraction-factor-moment.md)
that recovers $`1+N+p+q`$ and hence both factors. This shares the entire
factor readout in one evaluation, with the same subexponential bound.
The construction and cost argument are ordinary proofs; its finite
square-zero identities are checked separately in Lean.

An explicit grouping and Fourier interpolation now reconstruct each
marked table row in polynomial work, eliminating its internal-state
enumeration and the grouping search. This representation survives
successive merges down to two groups. Their remaining common-label
sum is the [next contraction target](interpolated-top-row-acquisition.md).

A bit-reversed middle-layer grouping now counts each side's entire
support in polynomial bit work and samples it exactly in polynomial
expected bit work.
Its carry sum uses at most 112 states; the exponentially large digit
alphabet is handled by bounded-composition formulas. The
[transform join](alternating-carry-join-sampling.md) now enforces
both sides' forward and middle-layer equalities on shared inputs.
Smaller coefficient and carry ranges retain every global solution;
each permitted input has the same number of carry completions.
This gives a polynomial-time exact partial-join count and polynomial
expected uniform sampling. Its auxiliary carry choices use
$`O(n^{3/4}+\sqrt n\log n)`$ bits. The inverse-transform outputs and
crossing carries still have to agree; their joint contraction is
the next theorem to establish.

These recent partial joins do not improve the complete
$`2^{O(n/\sqrt{\log n})}`$ bound supplied by this route. The
[total-cost audit](polynomial-critical-step.md#10-the-present-total-cost-gap)
shows that repeated samples from the acquired partial law still
take exponential expected work to reach a full match. The next
advance must improve the actual factor-location query or prove
useful factor progress with all work charged.

A separate factor-only route has one continuing child at each step.
A normalized interpolation polynomial identifies the parity of the
unique vanishing factor in a separating progression; its normalization
and node readout are Lean-checked. Its scalar readout
either gives a factor by gcd or selects the corresponding half of that
progression. Each public root needs only $`O(n)`$ states. A selector with
proved conditional mean cost $`T(n)`$ would give expected factoring work
$`O(n^2(T(n)+\mathrm{poly}(n)))`$, with all other roots and failures
charged by capping whole chains. The scalar has an explicitly initialized
matrix recurrence; proving polynomial acquisition remains its
arithmetic task. The earlier cofactor descent and its checked finite
selection and child-transfer identities remain an alternative.

The tensor route now acquires every requested quadratic character sum
over a bounded rational polygon to absolute error $`2^{-b}`$ in
deterministic time polynomial in the complete binary input length and
$`b`$. This includes weighted or translated triangles and their prefix
intersections. A short Gaussian expansion preserves the integer mask
in total absolute error; normalized genus-two reduction evaluates its
terms with all precision and coefficient costs included. The finite
coordinate and facet error composition is Lean-checked; the analytic
construction and bit-cost proof are ordinary. The remaining task is
the aggregate that selects $`PQ=N`$: making the frequency a variable
introduces a cubic term, so the quadratic theorem alone does not
complete that contraction.

The Fourier readout now has a checked radix-two refinement with all
original product occurrences retained. Its first $`n`$ odd-grid packets
vanish exactly; the remaining packets test correlated inverse-quotient
bits. A random shifted grid has an exact alias-variance formula. The
next FFT construction must share those remaining averages with a proved
total-work bound; logarithmic transform depth alone does not bound their
number of states.

A public product-band control now retains every target pair using
$`O(n)`$ acquired rectangles and reduces the broad-prefix variance bound
to $`O(N\log^3N)`$. Its finite gcd collision injection is Lean-checked.
Finer tangent–secant polygons give deterministic readout work
$`O((K+N/K)\,\mathrm{poly}(n+\log K))`$, with all $`O(nK)`$ pieces and
Fourier frequencies charged. These improve the specified readout
constructions, while leaving the best factoring bound unchanged.

The shared square now retains its correction as one boundary factor
times a correlated prefix sum. This finite contraction and its actual
coefficient splitting are Lean-checked. An initialized four-coordinate
matrix algorithm now acquires both corrections in square-root work in
their numerical cutoff, improving their direct linear evaluation.
The parent selector already had that exponent; a polynomial bound
in the input bit length still requires a faster acquisition.

A binomial boundary formulation now reduces factoring to a public list
of $`O(n)`$ scalar coefficient queries modulo $`N`$. Pascal cancellation
contracts an entire alternating prefix to
$`1-(-1)^B\binom{N-1}{B}`$. One listed boundary is guaranteed to return
the larger factor. On its separating prefix, the actual coefficient
tensor is $`q\delta_p`$; this identity and its weighted contraction are
Lean-checked. Acquiring the boundary scalar from the short power circuit
with polynomial expected work is another sufficient tensor target. A public
mixture of cutoffs now gives a verified factor with probability at least
$`1/4`$ under exact scalar acquisition, so fresh retries cost at most four
times the mean charged trial work. Its binomial block recurrence and
finite density count are Lean-checked. The useful-cutoff probability is
proved; the required mean contraction bound remains open. Alternatively,
fairly interleaving the $`O(n)`$ public cutoff jobs suffices if just one
guaranteed-band job has polynomial mean completion cost, even when the
others never finish. Scheduling and verification remain charged.

The public stride $`N`$ now gives an exact two-state reduction on that
band: $`(-1)^B\binom{Nt-1}{B}=1-tq\pmod N`$ for $`t\ge1`$. The corresponding
generating-function denominator drops to degree two. Its public
second-difference recurrence is known; acquiring its unknown slope is
the remaining initialization problem. A first-order harmonic identity
and a shared factorial-block evaluator make two possible acquisition
routes explicit. The latter has the classical
$`\widetilde O(\sqrt p\,n+\mathrm{poly}(n))`$ bound, so it supplies a
priced baseline rather than the sought polynomial bound.

The block method now acquires all $`v`$ declared prefixes of one fixed
progression through length $`L`$ jointly in $`\widetilde O(\sqrt L+v)`$
ring operations, including unequal tails. Its finite-product dataflow
is Lean-checked; the shared acquisition and cost proof are ordinary.
The single-query square-root scale remains. An exact aggregate-norm
reduction also preserves one shifted tail per level; it supplies an
alternative acquisition target to the active cofactor descent.

The counting route uses quadratic gate systems and a sparse cubic carry-state system. Each local source constraint has a constant-size affine-piece representation; the quadratic route also supports phase representations. Products, elimination, global affine substitution and certified affine XOR compression preserve the required counts or parities. One- and two-bit parity moments recover a factor; the protected-boundary compiler acquires one message and shares it across the moment readout.

We have proved polynomial bounds for individual algebraic operations and for coefficient precision. For the phase compiler, coefficient numerators need at most $`I+V+1`$ magnitude bits and denominators divide $`2^I`$, for $`I`$ source constraints and $`V`$ variables. The repository also develops fixed-degree closure and flat-completion algorithms, structured order sources, and conditional expected-time reductions from verified relations.

Exact symbolic profiles now describe the current residual score for every dyadic origin in polynomial work. Budgeted seed pools support exact counting, ranking and unranking in time polynomial in the numerical budget. For the initial nested first-quarter factor masks, however, that score is exponentially large for every origin.

The shared inverse-residual normalizer applies product-span modulus reductions, complementary-lift fusion and duplicate cancellation. An active endpoint grid now extends fusion to overlapping masks with polynomial acquisition work. A fixed product pass and two mask-merging passes now preserve those outputs while recompressing the subdivided cells. The retained inverse queries still need evaluation.

A sparse compiler now identifies exactly which outputs follow from the specified grid equations, retaining an exact expression in unresolved inverse queries. Its two-lift algebra is Lean-checked. A second sparse compiler adds simultaneous negation and reflected-root equations, determining a previously free parameter in a scalable quarter-mask family without dense Gaussian elimination.

Exact multiplicative alignment of two interval unions now has an implemented deterministic polynomial algorithm. One boundary forces every possible alignment into a linear-size candidate list; sparse integer cancellation checks each candidate without enumerating either mask. The integer kernel and candidate-coverage lemmas are Lean-checked. An acquired alignment turns its matched inverse query into a modular root count. Useful decomposition of the remaining prefix queries is the next mathematical target.

The alignment construction covers every union of cells in a supplied interval partition. At most $`4E^2`$ candidate scales cover all nonconstant alignments among its $`2^E`$ masks. Shared dual bins now give a deterministic complete-family readout in $`\widetilde O(E^3(n+1)^2+E^6)`$ bit work when $`q=O(E)`$ outputs are requested. The sparse component core and integrated prefix solver are implemented and independently checked. Its complete valued relations give a stronger one-hot readout: exactly one source cell contains the smaller prime, so a prefix is determined whenever all surviving candidate cells lie on the same side of the cut. The finite bin and one-hot algebra are Lean-checked. A proposed shared-moment implementation reduces acquisition to $`\widetilde O(n^5)`$ for $`E,q=O(n)`$: every compressed relation is sound, and the entire family is preserved with proved constant probability. Its valued-row soundness is Lean-checked; the fast algorithm and probability argument are ordinary. Capped passes give conditional $`\widetilde O(n^6/\rho)`$ expected work from useful mass-reduction probability $`\rho`$. Retaining small gains instead gives conditional $`\widetilde O((n/\delta)^6)`$ expected work from mean fractional shrinkage $`\delta`$. Establishing an inverse-polynomial arithmetic rate is the next target.

A family with at most seven cells gives a new root-readable combination of five source-prefix counts, outside the four-scale alignment span at every width $`k\ge5`$. An explicit eight-point witness proves that separation even after refinement; its finite orbit algebra is Lean-checked.

Compact modular masks have an implemented exact generating-function evaluator, including singular points, with expected arithmetic cost $`O(k^2D^2+D^3)`$ under the stated uniform sampling law. One binary feature basis represents root equations in $`d^2`$ tensor coordinates. All pivot pairs within radius $`L`$ share $`O(R(L+1)^3)`$ compact features; principal-subgroup sums also compile directly to compact masks. An upper-child schedule represents every queried prefix at modulus $`2^n`$. Half-turn closure followed by certified descent cannot increase the shared feature dimension; additional acquisitions have an explicit square-potential bound. After singleton corrections, the full even-mask root space leaves one explicitly known parameter; acquiring a short root-row expression remains the target. Lean-checked transport, pooling, persistent allocation, dimension accounting and ideal-path coupling support sharing across prefixes. Under the stated semantic policy, one probe protects the visited feature union. A polynomial successful-size or useful-radius first moment would suffice with capped acquisition and restarts.

For a specified nested interval family, three public origins reduce every residual at one selected width to $`[N\equiv1\pmod8]`$. Three uniform origins expose a fixed root-readable block with probability at least $`21/256`$, independently of scale. The remaining widths and root obligations stay explicit.

**The next target is a stronger residual evaluator or joint contraction with [polynomial expected total work](expected-visited-contraction.md) for each fixed input, along its actually visited prefixes.** Rare expensive seeds are allowed; shared acquisition, rejected attempts and verification all remain charged. A Lean-checked harmonic potential now bounds finite total cost by $`A(n)n`$ plus explicit overhead when conditional mean acquisition cost is at most $`A(n)`$ times mean fractional candidate loss. Establishing that arithmetic cost-to-progress law permits averaging over unequal profiles. An exact rank-deficit histogram now gives another sufficient mean bound: at polynomial finite width, a critical $`2^{-d}`$ tail for visited term counts controls the whole profile. Its finite weighted and visited-family identities are Lean-checked. A fixed-template endpoint compiler now removes the rarity penalty for finding a readable endpoint seed whenever one exists. A four-piece relation-code test now permits progress without reading an individual child; it retains at most 15 base cells and reaches at most three candidates within $`3n`$ accepted contractions. Its conditional expected work is $`O(\Lambda nB/\eta)`$, where $`\Lambda=O(n)`$ counts public class slots, $`B`$ bounds complete trial cost and $`\eta`$ is the reached-history probability of a useful template. The general arithmetic bound on $`\eta`$ remains to be proved. Numerical results remain in the working notes.

Complete and interval-clipped root packets now have an exact compiler: exponentially many lifted scales are evaluated through at most four lower roots. Whole scale transports collapse to one endpoint, and inverse-lift correction pairs have exact reuse rules; their sheet and gated-pullback identities are Lean-checked. A single fixed-scale carry correction has a polynomial acquisition route through a three-dimensional lattice generating function, with bounded native acquisition and exact finite-field specialization implemented. Repeated corrections require a shared coefficient table and a total-work bound. A Lean-checked finite averaging criterion allows occasional dimension increases when their acquisition credits are outweighed in expectation by charged descent.

An exact three-state carry tensor preserves the whole multiplicand and both endpoint words; one comparator gives six states with range guards. Its actual transition and whole-word readout are Lean-checked. The same retained row requires an exponential affine XOR profile. For an anchored block of $`t`$ rows, the interleaved low/high bit cut now has an identity minor of size $`2^{t-1}`$; its crossed arithmetic is Lean-checked. A polynomial contraction must therefore use suffix constraints earlier, change the retained boundary, or use another contraction order.

First moments now give a constructive scale catalogue for fixed modular overlays. A moment of dyadic valuation $`t`$ leaves exactly $`2^t`$ candidates, with the finite decoding and lift arithmetic checked in Lean. With $`E`$ atoms and cutoff $`h`$, complete acquisition costs at most $`4^E2^h`$ times a polynomial for a fixed number of overlays. The next theorem must connect these acquired relations to useful prefix progress at polynomial expected cost.

The complete product over such a mask also has a polynomial acquisition proof, using a degree $`n`$ dyadic logarithm polynomial and weighted lattice counting. This handles zero first moments; the remaining power-equation roots must still be acquired or evaluated together.

A patched half-turn construction refines an $`E`$-cell interval partition into at most $`2E`$ atoms while preserving every original prefix mask. It acquires the complete alignment relation family in polynomial work from at most $`8E^2`$ phase-independent scales. The patch and its integer boundary identity are Lean-checked. For the specified top dyadic safe-split family, however, a paired-cycle argument proves that every outside patch leaves both children possible once the parent has at least twenty odd points. The next extension must change the low query cells or acquire additional relations; changing the outside phase alone cannot supply progress in this family.

At a fixed width, canonical scale-three corrections reduce to two polynomials of degree below the width; an implemented normalizer acquires their affine descriptors. Two correction blocks separated by one multiplication still admit a three-dimensional representation, including output prefixes. A translated carry-prefix family has exact pair readout and contains physical half-prefixes after adding two coarse masks. Cached endpoint lifts give $`O(Rh^3+Ph^2)`$ arithmetic for $`R`$ acquired descriptors and $`P`$ requested pairs. The implemented descriptor and eager pair readout have passed independent small and 2048/4096-bit controls; lazy shared caching remains a proposed integration. The next target is a public acquisition law with polynomial expected total work on the actual visited factor-prefix tensors, including all remaining coordinate, elimination and failed-attempt costs.

The actual prefix queries now have an explicit diagonal quotient. Each reached cut adds at most one unresolved direction; after a positive upper branch, at most two remain before the next answer. The next probability theorem must bound the paid cost of acquiring a useful relation in this state. A base-five extension also supplies exact quarter-prefix and periodic multiscale readouts.

The [manuscript](../manuscript/conditional-annihilators-and-feedback.md) contains the mathematical development. The [critical path](crown-jewel-critical-path.md) specifies the full route to the unconditional theorem and the remaining construction, and the [complexity table](complexity-for-blake.md) separates established bounds from their remaining hypotheses.

### Repository

| Directory | Contents |
|---|---|
| `manuscript/` | Theoretical exposition and proofs |
| `formalization/` | Lean statements with explicit hypotheses |
| `code/` | Algorithms, independent checks and recorded computations |
| `notes/` | Working derivations, experiments and research decisions |

### Reproduce

The Lean toolchain and dependencies are pinned. With Lean installed:

```sh
lake exe cache get
lake build
```

See [formalization/README.md](../formalization/README.md) for the exact checked scope and [code/README.md](../code/README.md) for experiment commands and dependencies. Numerical results remain separate from kernel-checked proofs.
