# A public random law for balanced source cuts

This note specifies the public random schedule subsequently implemented in [a separate compiler](random-balanced-carry-implementation.md), leaving the frozen [balanced compiler](../code/balanced_carry_tree.py) unchanged. The declared outcomes are kept in [their own record](random-balanced-carry-factor-runs.md). It preserves the acquired source order and randomizes only the cut inside each contiguous interval. The exact incidence expectation is elementary. A bound on the resulting message sizes is a separate arithmetic question.

## 1. The cut law and its cost

Freeze the initial preprocessed chart, transported source witnesses and normalized leaf lists. Order those leaves by original source index, or its declared reversal, exactly as in [the current tree](balanced-carry-tree-path.md). Let an interval have m≥2 leaves. Choose the relative cut uniformly from

$$
 \mathcal C_m=\{\lceil m/3\rceil,\ldots,\lfloor2m/3\rfloor\},
 \qquad K_m=\lfloor2m/3\rfloor-\lceil m/3\rceil+1.
$$

For m=2 the unique cut is one. Every child has at most floor(2m/3) leaves. Thus a tree with I≥1 leaves has height at most ceil(log_(3/2) I), I−1 internal nodes, and 2I−1 total nodes. A one-leaf interval needs no random choice; an empty residual source uses the existing identity-root convention.

For m=3q,3q+1,3q+2 the respective cut counts are q+1,q,q+1. In particular K_m≥m/4 for every m≥2; m=4 is the rounding-sensitive equality case. The unrounded replacement K_m≈m/3 must not be used as an exact denominator.

A public exact sampler draws ceil(log₂K_m) independent uniform bits, rejects integers at least K_m, and adds the lower cut endpoint. For K_m=1 it draws no bits. Otherwise it uses fewer than two proposals in expectation, so all cut choices have O(I log(I+1)) expected random-bit/elementary integer work. Tree construction, scope acquisition and contraction are additional costs.

A finite implementation can cap the number of proposals per cut at J. The probability of at least one sampler cap is at most (I−1)2^(−J), without independence between node sizes. A successful local rejection sampler is uniform conditional on the reached interval and local success. Conditioning on completion of the entire tree can bias its shape, so sampler caps must remain in the recorded trial law. Fixed seeds make controls reproducible; they do not establish the ideal uniform-random model.

## 2. Exact conditional incidence expectation

At a reached interval, restrict each variable's occurrence list to leaves **inside that interval**. If its first and last relative occurrences are f and l, it occurs in both children exactly when

$$
                             f<c\le l.
$$

Therefore, conditional on the interval, acquired leaves and history before its fresh cut,

$$
 p_v=
 \frac{\max\{0,\min(\lfloor2m/3\rfloor,l)
       -\max(\lceil m/3\rceil,f+1)+1\}}{K_m}.
$$

An absent variable or one with only one occurrence has p_v=0. The simple bound

$$
                       p_v\le\min\{1,4(l-f)/m\}
$$

follows from K_m≥m/4. If X counts shared leaf-incidence variables, linearity gives the exact law

$$
                         \mathbb E[X\mid\text{history}]=\sum_vp_v.
$$

No independence of the crossing events is needed or asserted. The same identity holds with public nonnegative variable weights. Since all denominators are K_m, the expected count can be stored as one integer numerator and denominator.

There are two different uses of extrema. Global first/last occurrences suffice to assign a variable's unique owner as their LCA in a completed interval tree. They do **not** suffice for the local crossing probability by clipping to a node interval: a variable can occur before and after an interval while having no occurrence inside it. Sorted occurrence lists provide the correct local first/last values through two binary searches.

If there are V variables and M occurrence records, a straightforward acquisition stores O(M) indices. Computing a node's entire expectation by binary searches costs O(V log(M+1) log(I+1)) bit work conservatively; repeat this only when the ledger pays for it. The numerator has O(log(V+1)+log(I+1)) bits. An implementation may use a more efficient sweep, but the expectation is not a free statistic.

The scopes here are unions of actual normalized affine-term scopes, including variables retained by a witness even when they cancel from the source polynomial. The resulting expectation is exact for this frozen leaf incidence. Later cancellation or projection can remove variables from a child message, so it is an upper bound for the actual shared coefficient-scope count. This is distinct from the planner's boundary domain, which also retains protected coordinates absent from all coefficients; bounding that padded domain requires adding those protected coordinates, at most α. It is not a law for term count, interface rank, or Φ.

## 3. What the raw carry source already bounds

Before global affine preprocessing, the public carry source has V=αβ variables, αβ carry rows in row-major order, and three appended pins. First-factor bits have IDs t<α. State-bit C_(j,t), for 1≤j<β, has ID αj+t. The exact raw witness-incidence spans are exposed by [carry_incidence_plan.py](../code/carry_incidence_plan.py):

$$
 \begin{aligned}
 f(C_{j,t})&=(j-1)\alpha+t,\\
 l(C_{j,t})&=j\alpha+t\quad(t>0),\\
 l(C_{j,0})&=j\alpha+\alpha-1,
 \end{aligned}
$$

except that the last state's low bit also occurs in the leading-b pin, giving l(C_(β−1,0))=αβ+2. Thus a positive-index state bit has span width α; an ordinary low state bit has width 2α−1; the final low state bit has width 2α+2. These are public structural formulas, independent of unknown factors. Optional extra first-factor pins do not extend a state-bit span.

There is a sharper simultaneous bound than summing these widths. At a cut c=jα+s inside an interior row block, with 1≤s<α, only two state words can cross. C_j contributes α−s+1 bits and C_(j+1) contributes s, for a total of α+1. At s=0 only C_j's α bits cross. Initial/final row regions are smaller; after the carry rows the leading-b pin retains only the final state's low bit. Hence at every contiguous raw cut

$$
 \#\{\text{shared private state bits}\}\le\alpha+1.
$$

For β=2 the bound improves to α. At most α protected first-factor bits are added, so the total raw shared incidence is at most 2α+1. At word level this means at most two private state words plus the protected operand word. A word still has α bits and 2^α possible values; a constant number of words is not a constant-size truth table.

The same bounds hold for a restricted raw interval and either source-order orientation. They imply an O(α) expected incidence under the stated random cut law, but do not imply logarithmic bit width. For balanced length classes α grows proportionally to the input bit length. Moreover global affine preprocessing may spread surviving variables across distant source rows. The raw bounds must therefore not be silently assigned to the actual preprocessed tree; its acquired leaf scopes are the authoritative data.

## 4. What averaging would have to prove

The cut law supplies a genuine fixed-input random policy. It does not make the later merge random after its children are known: with a deterministic normalizer, T_out conditional on those acquired children is already determined. Conditioning at the wrong time would remove precisely the randomness intended to average.

A possible sufficient target conditions **before the fresh cut and recursive child contractions**. Let H_S be the public history at the start of interval S and require uniformly over reached histories

$$
 \mathbb E[T_S\mid H_S]
       \le C\,\mathbb E[T_{S_L}+T_{S_R}\mid H_S]
$$

for a constant C≥1, together with bounded leaf sizes and exact node work polynomial in the supplied child lists and V. This includes all costs of finding the representation; it is not a statement about the best possible affine decomposition.

To see the precise consequence, put h(m)=ceil(log_(3/2)m), with h(1)=0, and bound leaf size by L. Children satisfy h(m_child)≤h(m)−1. Uniform recursive bounds at their start histories and the tower property give

$$
                    \mathbb E[T_S\mid H_S]
                              \le LmC^{h(m)}.
$$

The two child leaf counts sum to m, regardless of the selected cut. Expose cuts in preorder, or use the equivalent partial-exposure coupling for a predetermined public sampler. At most 2I−1 node starts occur. Each start has conditional expected eventual output size at most M_0=LIC^{h(I)}. A union of conditional Markov bounds at these start indices shows that B=ceil(2(2I−1)M_0) bounds every node output with probability at least one half. Neither sibling independence nor an enumeration of possible tree shapes is needed.

As in the earlier [capped-trial argument](balanced-carry-tree-path.md), bounded child lists produce at most B² raw pairs; the specified exact node procedure must pay polynomial work even for the first completed node whose output exceeds B. Source/preprocessing, public length-class coverage, sampling caps and final verified-divisor readout remain in the full work/success ledger. A finite expected cost-to-success ratio for every fixed N is the objective; no input-average statement substitutes for it.

The incidence formula does not prove this size recurrence. Even a small expected separator size does not control the expected exponential of that size. Conversely the carry-prefix example shows that a large Φ need not mean expensive exact counting. The useful next statistic is acquired term growth and charged node work under the explicit cut law, alongside the incidence certificate that explains which public wires met there.

## 5. Predetermined comparison and subsequent execution

The pre-execution proposal was to keep the frozen public input family, both source policies, both source-order orientations, initial preprocessing and all existing contraction caps. Use cut seeds 0,1,2,3, chosen before any outcome, without retrying a failed seed or changing its cap. Declare the exact PRNG/bit-rejection interface and finite proposal budget before launching; bind source hashes as usual. That proposal has now been executed under the [frozen declaration](../code/results/random-balanced-carry-factor-declaration.json); all outcomes and independent replay are separate from this theoretical derivation.

Record the chosen cut and admissible range, local occurrence numerator/denominator, child/output T and Φ, raw pair counts, interface ranks, stage-specific work and exact resource status. Compare to the deterministic midpoint policy on the same inputs. Keep sampler failures, source/preprocessing failures and unfinished contraction nodes visible. A completed small sample can identify a useful public schedule or a repeated source of growth; it cannot establish the uniform conditional size law above.
