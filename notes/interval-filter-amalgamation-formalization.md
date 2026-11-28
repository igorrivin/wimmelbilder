# Boolean filter pooling and additive adjacent boundaries

[IntervalFilterAmalgamation.lean](../formalization/Wimmelbilder/IntervalFilterAmalgamation.lean)
checks the finite mask algebra behind the additive endpoint argument in
[the candidate-mass note](onehot-candidate-mass-progress.md). It uses
cached mathlib imports and the pinned Lean 4.35.0 toolchain. Registered
umbrella integration passed session **69419**, importing all 173 proof
modules.
Final target-only check session **6559** passed all eight declarations,
with only `propext`, `Classical.choice`, and `Quot.sound` in their axiom
reports and no warnings or `sorryAx`. The pinned dependency revisions
were verified; no dependency build or numerical producer/reference call
was performed. The earlier target pass 77666 differed only by an unused
`change` tactic, which was removed before the final check.

For a finite set of filter labels $F$, each mask is an actual Boolean
function $m_i:X\to\{\mathrm{false},\mathrm{true}\}$. The pooled mask is
the pointwise conjunction

$$
       m_F(x)=\left[\forall i\in F,\ m_i(x)=\mathrm{true}\right].
$$

The source implements this mathematical Boolean value by deciding the
finite proposition; it does not take a pooled-mask identity as a premise.
It proves the exact true-value characterization, preservation of any
point retained by every selected input, and containment in each input.
On a finite domain, its support is proved to be precisely the intersection
of the selected supports. The empty family gives the constant true mask.

For the ordered domain $X=\mathrm{Fin}(n+1)$, internal adjacent boundaries
are indexed by $\mathrm{Fin}(n)$:

$$
 \partial m=\{j:m(j)\ne m(j+1)\}.
$$

The code uses the actual adjacent embeddings `Fin.castSucc` and
`Fin.succ`. Equal component bits at two points imply equal pooled bits.
Consequently, if the pooled mask changes at an adjacent pair, at least
one selected component mask changes there. This proves, without a
supplied boundary-inclusion hypothesis,

$$
 \partial m_F\subseteq\bigcup_{i\in F}\partial m_i,
 \qquad |\partial m_F|\le\sum_{i\in F}|\partial m_i|.
$$

The cardinality inequality follows from the derived inclusion and the
finite union bound. Both conclusions include $n=0$, an empty filter
family, repeated coincident boundaries, and changes removed by pooling.
The common external domain endpoints are not included in these internal
boundary sets; an interval-list application keeps those two endpoints
once. There is no claim that every input boundary survives.

The module contains eight proved declarations: conjunction truth,
retained-point preservation, containment in each input, equality from
component equality, an actual changing-filter witness, boundary-set
inclusion, the additive cardinal bound, and exact support intersection.

The `Fin` and `Finset.univ` definitions describe actual masks and their
boundary support. They are not an implementation that enumerates an
exponentially long integer domain. In the arithmetic application the
masks are supplied by compact sorted interval lists on a common odd-index
coordinate. Acquiring those lists, taking their union of endpoint sets,
and performing a two-pointer intersection sweep in linear input/output
comparisons are ordinary algorithmic constructions. Their bit cost and
representation accounting are not Lean runtime claims.

Likewise, this source does not acquire the input filters, bound the
tensor/Gram machinery that produced them, prove a readable-cut
probability, or formalize the conditional drift and killed-process tail.
It establishes the exact algebraic boundary sharing and preservation of
a commonly retained point used by those separate arguments.
