# The gate-prefix route to a readable shared tensor block

The shortest current route is to acquire a finite **readable feature
space**, contract its whole tensor square, and retain the remaining
coefficients exactly. It does not require general coefficient extraction
from the implicit cyclic inverse. This note is an ordinary architectural
reduction, not an execution declaration or an expected-time factoring
theorem. No experiment or frozen implementation is changed.

## 1. The acquired interface

Fix the physical modulus $K=2^h$, $h\ge3$, and odd $N$. Use the actual
translated carry prefixes $T_aF_r$ from
[carry-orbit prefix contraction](carry-orbit-prefix-contraction.md), together
with the two coarse masks $C_j(x)=[x\equiv j\pmod4]$, $j=1,3$.
A descriptor retains the translation modulo $K$, the binary endpoint
word, and its reduction modulo twice the orbit length. Its three
operations are already justified by ordinary exact formulas:

* **Point membership:** the coherent carry cocycle gives a constant
  number of modular powers and carry tests, with the lift modulo $2K$
  retained.
* **Physical-index fingerprint:** a translated prefix is a guarded sum
  of two carries. Splitting its coset into its two residues modulo eight
  gives at most four existing raw compact-mask requests, all at $z^4$,
  plus an elementary guard polynomial. Frobenius is bijective, so a
  uniform $z$ remains uniform at this common transformed point. No native
  lattice acquisition is required for this interface.
* **Exact pair value:** each $K_N(T_aF_r,T_bF_s)$ uses three prefix
  membership sums over only the two root sets for scales $ab$ and $3ab$.
  Mixed pairs with $C_j$ use endpoint parity; coarse/coarse pairs are
  zero. Thus every pair is read in polynomial work, including acquisition
  of its roots and membership values.

The physical half-prefix and all its multiplicative translates belong
to this family. This does not include every physical threshold or
intersection. The direct pair theorem needs no random fingerprint;
fingerprints are needed when identifying feature dependencies or matching
an outside target to the acquired space.

For a catalogue of $s$ supplied descriptors, select a feature basis
$w_1,\ldots,w_t$ of its span $W$ as a subset of those descriptors.
Acquire the shared matrix

$$
             G_{ij}=K_N(w_i,w_j),\qquad 1\le i,j\le t.
$$

The whole $W\otimes W$ is now readable. The
[cached endpoint-lift refinement](cached-orbit-prefix-readout.md) acquires
one half-prefix lift per descriptor, then uses only quadratic-width
arithmetic per pair. For $R$ acquired descriptors and $P$ requested
entries the bound is $O(Rh^3+Ph^2)$, plus endpoint reading, cache access
and coefficient work. The current source uses cached lifts with eager
pair evaluation and has passed its [declared controls](gate-prefix-controls.md).
A lazy persistent cache remains a separate integration. First moments of the two actual visited counts
bound this arithmetic directly, without independence. A mean catalogue
size alone does not bound the mean pair count. This is stronger than
merely installing diagonal and polar equations for a restricted menu,
but still requires an acquired representation of every tensor being read.

## 2. Eliminate the whole readable block

Let $V$ be the acquired common function space containing $W$, every
target feature and every feature used by a supplied valued row. Extend
the basis of $W$ to $v_1,\ldots,v_d$ of $V$. For a coefficient tensor
$Q\in V\otimes V$, let $Q_{WW}$ be its first $t\times t$ coordinate
block and put $Q_\perp=Q-Q_{WW}$. This is a coordinate decomposition;
it is not a claim that an arbitrary projection preserves the inverse
kernel.

Its scalar contribution is acquired exactly:

$$
                   \kappa(Q_{WW})=\sum_{i,j\le t}Q_{ij}G_{ij}.
$$

Suppose the additional source rows have their correctly acquired values
$K_N(R_i)=\gamma_i$. Replace each by

$$
 R_{i,\perp}=R_i-(R_i)_{WW},\qquad
 \gamma_{i,\perp}=\gamma_i+\kappa((R_i)_{WW}).
$$

Then the exact formal-span equivalence is

$$
 Q\in W\otimes W+\mathrm{span}\{R_i\}
 \quad\Longleftrightarrow\quad
 Q_\perp\in\mathrm{span}\{R_{i,\perp}\}.
$$

Indeed the coordinate projection kills precisely $W\otimes W$.
If $Q_\perp=\sum_i\mu_iR_{i,\perp}$, the readout is

$$
             K_N(Q)=\kappa(Q_{WW})+\sum_i\mu_i\gamma_{i,\perp}.
$$

All right-hand sides and output vectors survive. Gaussian elimination
uses only the $d^2-t^2$ remaining coordinates: it need not materialize
$t^2$ separate Gram equations. An unresolved residual remains an
unresolved tensor; no averaging substitutes for its value.

Without other valued rows, a nonzero rank-one tensor $f\otimes g$ lies
in $W\otimes W$ exactly when both $f,g\in W$. Thus decomposing both
individual interval masks is a sufficient route, but it can be stronger
than necessary once promise, zero, root or other acquired rows are used.

## 3. Charge the finite construction and keep its types

One joint binary fingerprint supplies coordinates for the readable
catalogue and the outside features. On its simultaneous faithfulness
event, these are actual function coordinates and their tensor products
are independent. The
[shared-coordinate theorem](shared-width-mask-tensor-readout.md) applies;
the Gram constants themselves remain exact. A false fingerprint can
still create a false target identity, so its error budget and the
[ideal-path coupling](shared-probe-prefix-coupling.md) are not omitted.

For polynomially bounded catalogue size, encoded parameters, attempted
row count and tensor terms, this is a polynomial finite construction.
Charge feature acquisition, all helper calls, Gram entries, coordinate
reduction, coefficient formation, every attempted row reduction,
provenance, output vectors and retained prefixes. Expected helper costs
may be summed for the fixed ideal family at its common random point;
independence between individual evaluations is unnecessary. Choosing new
features from sampled dependencies requires the stated coupling or a
separately justified fresh-probe policy.

Across prefixes, preserve stable feature identities and paid reusable
objects. Reordering a basis, changing its coordinates, refreshing a point
or rewriting old rows incurs its actual cost. The
[persistent-cell telescope](persistent-prefix-tensor-cost.md) counts
distinct possible cells, not repeated elimination or writes.

The [two-block compiler](two-block-carry-amalgamation.md) is a separate
enrichment branch: a raw seed acted on by $E_3^nT_sE_3^m$ has one
intervening quotient, and output-prefix clipping adds none. Its generic
three-band native interface remains a separately reviewed implementation.
Do not feed arbitrary previously composed masks back as raw seeds or
assume their quotient dimension remains three. Nor does an acquired
two-block fingerprint automatically acquire all its pairwise kernel
values. Such features may enlarge $V$ and ordinary root/polar menus;
only a proved pair-readout family enlarges the fully readable block $W$.

## 4. The actual fixed-input acquisition law still needed

The [diagonal quotient refinement](diagonal-prefix-quotient.md) now
provides a concrete local output state for this step. It has $O(n)$
total defect injections and, after a positive upper branch, at most two
unresolved directions before the next answer. The acquired intersection
gain is therefore a precise progress observable. A conditional paid-cost
bound by $B(n)$ times expected gain would give $O(nB(n))$ acquisition
work. This counts the cost of every rejected or dependent proposal; it
does not follow from the state dimension alone. Under the untransported
common-support premise, acquire outside-support kernels before paying
for Gram entries; otherwise retain the full global-row intersection.

Use the [fixed-width upper-child schedule](fixed-width-factor-prefix-rows.md)
on each fixed distinct odd semiprime $N$. It supplies at most $O(h)$
queried branches, one cofactor-tightened rectangle per upper child at
the fixed modulus, and the explicitly valued annular promise and
product-zero rows. Every transported row keeps all its terms and its
value. The old broad wrapping rectangle is not silently declared to
have value one.

The next algorithmic input must be a **public catalogue-acquisition
law** depending on $N$ and the actual certified history. It proposes
translated gate prefixes, possibly additional typed features, and pays
for all proposals, failed dependencies and abandoned attempts. For the
current upper-child target $Q$, the observable success condition is the
displayed residual span membership. For a block of outputs, record its
whole quotient rank and all newly known combinations, not just selected
individual bits.

What is missing is a bound on this law's useful acquired catalogue and
actual joint work along visited prefixes. The existing
[local-retry criterion](prefix-retry-composition.md) or
[successful joint-profile cap](persistent-prefix-tensor-cost.md) can then
allow occasional large profiles. Neither criterion supplies the law or
its arithmetic bound. In particular, products of marginal mean sizes do
not bound joint elimination work, and changing only the fingerprint seed
does not change ideal target readability. Final factor verification and
all unsuccessful-attempt costs remain part of a complete search.

There is now a concrete amortized component to average. At the fixed
modulus, retain each descriptor's coherent half-prefix lift and each
completed Gram entry, reusing them across reached prefixes and outputs.
Let $R_N,P_N$ count their actual first acquisitions during these cache
lifetimes. If cached data are discarded and reacquired, count them again
or charge the recomputation separately. The complete path ledger has
the form

$$
 C_N\le A_N+O(h^3R_N+h^2P_N),
$$

where $A_N$ includes input reading, fingerprints, cache access,
coefficient incidences, coordinate construction/rewriting, residual
reduction, provenance and all remaining failed-attempt and verification
work. These are acquired descriptor/pair bounds, not an assumed
contraction oracle. Their expectation is
$O(h^3\mathbb E R_N+h^2\mathbb E P_N)$ even when the reached prefixes
and pairs are strongly correlated. With $h\le n$ and mean degrees
$a,r,p$ for $A_N,R_N,P_N$, the whole-path work has degree
$\max(a,r+3,p+2)$, without another query-count factor.
The remaining work requires its actual joint bound; replacing repeated
elimination by a distinct-cell count, or replacing a joint moment by
products of marginal means, is invalid. This permits occasional large
profiles while preserving every requested prefix. It does not prove
that the present arithmetic acquisition policy has the required means
or useful-completion probability.

There is a precise representation target behind the cyclic inverse.
On one coset, write a physical mask as $y=e_hz$. A translated $F_r$
decomposition is an interval-XOR description of $z$; its boundary is
$b=(1+X)z=g_h(1+X)y$. A decomposition into $j$ proper intervals has
$|\mathrm{supp}\,b|\le2j$. Conversely a certified exact sparse boundary
can be integrated into cyclic intervals, with its constant ambiguity
resolved by one physical membership check. That one check does not
certify an arbitrary claimed boundary. Acquiring and certifying the
boundary is still an obligation. Multiplicative translation shifts it
without changing its support size, so merely relabeling the same mask cannot
improve that intrinsic interval-piece bound. This is a restriction on
that representation policy, not a lower bound on shared tensor readout.

The immediate checkpoint is therefore the descriptor/Gram/block-reduction
interface, followed by a declared comparison on the same actual prefix
targets. The mathematical checkpoint is an acquired decomposition or
paid target-specific progress law for those targets. General cyclic
inverse coefficient extraction and full operator closure are not
prerequisites for this route.
