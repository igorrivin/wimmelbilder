# Random balanced carry contraction: implementation scope

[random_balanced_carry_tree.py](../code/random_balanced_carry_tree.py) implements the public middle-third cut law from [the planning note](random-balanced-cut-path.md). It leaves the audited midpoint compiler and all arithmetic helpers unchanged. The new choices are the seeded interval plan, its finite rejection limit, and a charged exact incidence ledger. No new growth law or general factoring rate is inferred from this implementation.

## 1. Interface and deterministic parts

```python
contract(nvars, records, *, factor_width, seed,
         order="ascending", source="disjoint", caps=None)
```

`seed` must be an integer; the production entry point creates `random.Random(seed)`. A public driver resets that same integer seed for each class contraction. Such repeated finite seeds are reproducibility controls, not independent samples of class behavior. The ideal probability calculations below concern fresh uniform random bits, not an empirical theorem about this PRNG.

The source validation, preprocessing, witness transport, four-piece sources, protected initial chart, affine product/projection, common-hull compression and moment boundary schema are inherited from the frozen modules. There is no subsequent global affine refresh. Source order remains increasing chosen original source index, or its reversal. Each node eliminates its assigned private IDs in increasing order.

The planner uses the actual normalized leaf scopes. It records each live variable's entire sorted occurrence list. Protected coordinates keep their place in the boundary domain even if absent from every coefficient. Private coordinates are owned once by their first/last-occurrence LCA; an unused private coordinate belongs to the root. The empty residual source has the same virtual identity root as the midpoint implementation.

Only the interval cut changes. For m≥2 leaves, the relative inclusive range is

$$
 A_m=(m+2)\mathbin{//}3,\qquad B_m=(2m)\mathbin{//}3,
 \qquad K_m=B_m-A_m+1.
$$

The implementation chooses uniformly among those K_m labels by bit rejection. Its fixed per-cut proposal limit is

$$
 J=\left\lceil\log_2\bigl(4\max(1,I-1)\bigr)\right\rceil,
$$

computed as `(4*max(1,I-1)-1).bit_length()` once the residual leaf count I is known. For K_m=1 there is no proposal and no random bit. Otherwise a proposal uses `(K_m-1).bit_length()` bits; values at least K_m are rejected, and an accepted value is added to the lower endpoint.

With ideal bits, one cut's rejection-cap probability is at most 2^(−J). There are at most I−1 cuts, so a single class tree has rejection-cap probability at most one quarter. This excludes the ordinary arithmetic/work caps. It is not automatically a one-quarter bound for a full factor-driver run traversing several public classes; that theorem would need a forest-wide error allocation or a complete cost/success analysis. Conditioning on completion of the entire sampler can also bias tree shape. Every cap remains an outcome of the declared policy.

## 2. Local statistics and reproducible partial plans

For every internal interval [l,r), two charged binary searches restrict each occurrence list to that interval. If the local first/last occurrences are f,g, the variable crosses a cut c precisely when f<c≤g. The planner counts admissible boundaries in this range and stores the exact numerator/denominator. Separate totals count private and protected coefficient occurrences. The actual selected-cut crossing indicators are recorded afterward.

Global extrema are used only for final LCA ownership. They are not clipped to obtain the local incidence statistic. A variable with occurrences before and after an interval but none inside contributes zero there.

The result contains a `random_ledger` from the input stage onward. Before preprocessing determines I, its leaf count and J are explicitly unknown. Once acquired, they remain fixed even if source-list acquisition or planning later caps. Each created cut records:

- Its node/interval, absolute and relative admissible range, K, bit width and J.
- The acquired local occurrence data and exact crossing totals, with a completeness flag.
- Every actual proposal value, acceptance/rejection and requested width.
- The accepted cut, or the proposal-limit/unfinished stage.

Charges precede a random draw. After a draw occurs, its record is installed before another charge can fail. Consequently the work counter may include an attempted proposal that did not reach the RNG, while the ledger's `actual_proposals` and `actual_random_bits` describe exactly the calls that happened. A `pending_attempt` identifies the interrupted pre-draw stage.

`tree_plan` is likewise exposed before charged planning begins. It preserves incomplete nodes, partial child links, active interval, ownership/domain phase and the exact reason for a resource exit. `complete=True` is set only after the plan's ownership and boundary construction finish. The ledger's `plan_complete` status concerns planning alone; contraction may subsequently reach a different cap.

During contraction, `active_event` retains the currently unfinished node's child profiles, stage, completed-product counters and JSON-safe partial rank/overlap histograms. Completed nodes go into the ordinary trace only after their output snapshots and completion charge succeed. Partial events are evidence of paid work, not a completed boundary. Every overall resource result omits the boundary answer.

The helper `build_plan` accepts a test-only `getrandbits` injection, and `sample_cut` is separately callable. The production `contract` never supplies an injected source. These interfaces allow forced rejection and cap tests without monkey-patching production randomness.

## 3. Arithmetic, profiles and work

The fixed-chart correctness proof in [the midpoint note](balanced-carry-tree-path.md) applies to any of these interval trees: all occurrences of an owned private variable lie below its owner, child summation domains are disjoint, and each private coordinate is summed exactly once. Zero subtrees may stop the computation exactly. Pins have already been consumed before private summation.

Every completed node records both

$$
        \frac{T_{\rm out}}{T_A+T_B}
        \quad\text{and}\quad
        \frac{\Phi_{\rm out}}{\Phi_A+\Phi_B}
$$

as integer numerators and denominators. It retains the frozen interface/core calculation, raw consistent-pair histograms, intermediate private projections and exact affine rows. There is no Φ cap and no assumption that a large Φ forces costly counting.

Seed initialization, cut ranges, proposal records, occurrence extraction/search, crossing totals, LCA tests, domain masks and term-ratio bookkeeping all receive additional work charges under the existing step budget. The new rejection limit is derived, not tuned from an outcome. All previous cap values and names are unchanged.

These are declared logical arithmetic/index/bit proxies. They are not total physical-memory measurements, CPU-cycle counts, or a guarantee of worst-case Python dictionary access. As in the frozen helper, aggregate charges can cross the step limit before the exception, and Fraction bounds are checked after the small operation. Exact node work remains polynomial in the supplied child list lengths and variable count; a theorem bounding those acquired lengths is still needed.

A possible later sparse optimization is to acquire only variables occurring in an interval, using a proved occurrence-union structure, instead of searching every live variable. Another is to aggregate crossing numerators by an endpoint sweep. Either must reproduce the same local statistic and charge its acquisition and retained indices. Neither optimization is silently included in this module. The current ledger permits a later comparison to show whether incidence statistics themselves consume significant work.

Randomizing cuts is not by itself a mean-growth proof. Conditional on already acquired child lists, the deterministic merge is fixed. The correct averaging target conditions before the fresh cut and recursive child computations, as explained in [the random-cut note](random-balanced-cut-path.md). Uniform node acquisition bounds, public class selection, sampling failures and verified-divisor readout all belong in a full expected-work theorem.

## 4. Predeclaration controls

[The saved development checker](../code/check_random_balanced_development.py) and [result](../code/results/random-balanced-development.json) bind the new source and frozen dependencies. Reproduction:

```sh
python3 -m py_compile code/random_balanced_carry_tree.py code/check_random_balanced_development.py
python3 code/check_random_balanced_development.py --output code/results/random-balanced-development.local.json
```

The final development pass checks 592 complete synthetic contractions and 2,048 literal boundary values; 208 random plans and 1,056 exact local crossing laws; 293 finite sampler streams covering eight cut-set sizes; a forced all-reject sampler cap; the missing-occurrence gap regression; 926 consecutive planner step-cap prefixes; and four contraction resource controls. It verifies that K=1 uses no random bits and that cap results contain no boundary.

There were two full development passes with the same cases. Between them, partial histogram keys were made explicitly JSON-safe and their small key-work charge was added; outcomes and check counts were unchanged. Before those passes there was one identity-boundary smoke call and one six-leaf plan smoke. These are producer development controls, not the independent audit. No public factor fixtures were called by this development checker.

The integrating task owns the separately predeclared public driver, measured outcomes and independent replay. Those records may assess this particular seeded policy under its fixed budgets. They cannot establish the ideal conditional size recurrence or a uniform semiprime success probability.
