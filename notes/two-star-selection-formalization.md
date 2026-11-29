# Checked finite two-star selection bound

[TwoStarSelection.lean](../formalization/Wimmelbilder/TwoStarSelection.lean)
proves the finite graph step used by the
[two-star arithmetic selector](two-star-global-selection.md).
It derives the selected-cardinality bound from literal
neighbor sets and cross-compatibility; it does not take the desired
clique-cardinality bound as an assumption.

Let `edge : L → R → Prop` be an arbitrary relation and let the two
candidate pools be finite sets. The source defines the actual filtered
left neighbors of a right vertex and right neighbors of a left vertex:

$$
 N_L(y)=\{x\in L_0:\mathrm{edge}(x,y)\},\qquad
 N_R(x)=\{y\in R_0:\mathrm{edge}(x,y)\}.
$$

The selected sets satisfy $L_1\subseteq L_0$, $R_1\subseteq R_0$ and
the literal cross-edge condition

$$
 \forall x\in L_1\ \forall y\in R_1,\quad \mathrm{edge}(x,y).
$$

The five reported theorems prove:

1. `two_star_left_subset_neighbors`: any selected right vertex $y$
   supplies $L_1\subseteq N_L(y)$.
2. `two_star_right_subset_neighbors`: any selected left vertex $x$
   supplies $R_1\subseteq N_R(x)$.
3. `two_star_nonempty_card_bounds`: if every vertex in either pool has
   at most $D$ neighbors in the opposite pool and both selected sets are
   nonempty, then $|L_1|\le D$ and $|R_1|\le D$.
4. `two_star_tagged_card_bound`: under those hypotheses, the actual
   disjoint tagged union `left.disjSum right` has cardinality at most
   $2D$. Its cardinality is derived as $|L_1|+|R_1|$.
5. `two_star_large_selection_one_side`: with the same cross-edge and
   degree hypotheses, a tagged selection larger than $2D$ has an empty
   left or right side.

The ambient label types need not be finite, and the two types may be
the same. Tags keep their occurrences separate. Empty pools and $D=0$
are covered without additional assumptions. No symmetry, within-side
edge condition, local instance, or arithmetic structure is introduced.

In the intended arithmetic application, distinct-image indices inject
into distinct unordered quadratics. The regular candidates belong to
exactly one of two stars. Establishing those facts, proving the actual
opposite-neighbor bound $D=21$, and checking the removal of base,
degenerate, and exceptional candidates remain ordinary mathematics.
The finite theorem does not establish those arithmetic premises by
itself. In particular, duplicated physical candidates cannot silently be
counted as distinct vertices while reusing a degree bound proved only
for distinct quadratics.

After that arithmetic identification, the theorem with $D=21$ supplies
the threshold $42$. The complete selector, treatment of exceptional
indices, orientation choices, simultaneous integer interpolation,
monicity, real signature, source laws and all work bounds remain
outside this finite core. There is no asserted enumeration algorithm
or polynomial factoring theorem in the module.

## Validation

Source SHA-256:
`b9f9aa86dec3ff83ea16c7e308684769f0a74ae6e8d97a6650a66dab4a461af3`.
Cached check session **39399** exited **0**, checking the changed target
and then the unchanged registered **259-module umbrella**. All five
saved `#print axioms` reports use only `propext`, `Classical.choice`,
and `Quot.sound`; there were no warnings or admissions. No dependency
was built or fetched, and no numerical observation was executed.

The durable log is
`/private/tmp/wimmelbilder-two-star-selection-check.log`, SHA-256
`5f52ac9f8d1893b6c51f8f26d34b227096f36237e901b7d0c4689ed15f9f1242`.
This validation predates registration of the new module in the shared
umbrella. Earlier draft checks stopped at an unnecessary unavailable
tactic import and an unqualified arithmetic lemma name; both were
removed or corrected before the successful check.

After registration, the updated 260-module umbrella passed in session
**85528**, exit **0**, using this unchanged cached target and the existing
dependencies. The integration log is
`/private/tmp/wimmelbilder-two-star-registered-umbrella-check.log`.
