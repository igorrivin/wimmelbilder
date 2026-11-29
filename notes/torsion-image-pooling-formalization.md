# Checked torsion-label and dictionary budgets

[TorsionImagePooling.lean](../formalization/Wimmelbilder/TorsionImagePooling.lean)
checks the finite root-count and chronological dictionary arithmetic
used by [torsion-image pooling](torsion-image-pooling.md). It derives the
size of the actual label union rather than taking a label-budget
conclusion as a premise. It does not formalize the number-field or
probabilistic arguments.

The first three reported statements concern arbitrary fields $F,K$,
finite coordinate sets $L\subset F$, $R\subset K$, and a natural $T$.
Neither field is required to be finite.

1. `pooling_power_roots_card` proves that the literal filter
   $\{x\in L:x^t=1\}$ has at most $t$ elements when $t>0$.
   The proof applies the already checked polynomial-grid vanishing
   theorem to a constant outer polynomial, deriving the univariate
   root bound. It proves $X^t-1$ is nonzero by its leading coefficient;
   it does not require that the field characteristic be coprime to $t$.
2. `mem_torsionImagePool` characterizes membership in the actual finite
   union

   $$
   \mathcal P_T=
   \bigcup_{1\le t\le T}
   \bigl(\{x\in L:x^t=1\}\times\{y\in R:y^t=1\}\bigr).
   $$

   Both coordinates must have the same displayed annihilating exponent.
   Exact order and a supplied root-selection function are unnecessary.
3. `torsion_image_pool_card` derives

   $$
                    |\mathcal P_T|\le\sum_{t=1}^T t^2
   $$

   from the two proved root counts, product cardinality, and a finite
   union bound. Repeated labels across different exponents are counted
   only once in the union. For $T=0$ the pool is empty.

The next five statements use a literal sequence of labels $f(i)$ and
an initial finite dictionary-key set $S$. Only the prefix $i<n$ is
processed. The source defines the actual fresh indices by

$$
 \mathcal F_n=
 \{i<n:f(i)\notin S\cup\{f(j):j<i\}\},
 \qquad
 \mathcal R_n=\{0,\ldots,n-1\}\setminus\mathcal F_n.
$$

4. `pooling_fresh_labels_injective` proves that $f$ is injective on
   $\mathcal F_n$: two equal labels cannot both be first occurrences.
5. `pooling_fresh_image` proves the exact image identity

   $$
        f(\mathcal F_n)=\{f(i):i<n\}\setminus S.
   $$

   The reverse direction chooses the least actual occurrence of an
   observed label; it does not assume a precomputed dictionary history.
6. `pooling_fresh_card` derives the corresponding exact cardinality
   equality from that image identity and the proved injection.
7. `pooling_fresh_repeat_partition` proves
   $|\mathcal R_n|+|\mathcal F_n|=n$.
8. `pooling_repeat_budget` proves that, if every observed label belongs
   to a finite set $P$, then

   $$
                      n\le |P\setminus S|+|\mathcal R_n|.
   $$

   Thus preseeding is retained explicitly. Empty seeds, empty prefixes,
   repeated labels, and seed keys outside the observed pool are allowed.

Finally, `torsion_pooling_repeat_budget` combines the actual root union
and dictionary proofs. Coordinate memberships and the literal power
equations for every observed pair imply

$$
                    n\le\sum_{t=1}^T t^2+|\mathcal R_n|.
$$

The finite coordinate sets and label pool are counting objects. No
enumerator, cheap evaluation of these sets, or acquisition of their
elements is asserted. The source introduces no local instances.

The arithmetic specialization to the two prime fields of an unknown
semiprime remains ordinary mathematics. So do cyclotomic degrees,
$\varphi(t)^2\ge t/2$, the choice $T=2D^2$, number-field unit and
relation acquisition, primitive exponent construction, and valid
specialization of those units. In particular, the scalar condition
that $-1$ maps to the ordinary residue $-1$, and the odd-degree
two-label conclusion, are not asserted by this module. Primitive
monomial fibers have a separate checked core in
[PrimitiveMonomialFibers.lean](../formalization/Wimmelbilder/PrimitiveMonomialFibers.lean).

Conditional private-root uniformity, successful gcd probabilities,
stopping times, expected model or call counts, history-uniform
acquisition work, and every runtime or complete factoring conclusion
remain outside this finite core. The final theorem is a deterministic
prefix inequality, not an expected-cost theorem.

## Validation

Source SHA-256:
`b46ce945ce18dd6c383e9ab2d0f9dd3f6d48de5d44f6838469e9bb18787015f7`.
Cached check session **49909** exited **0**, checking this target and
then the unchanged registered **261-module umbrella**. All nine saved
`#print axioms` reports contain only `propext`, `Classical.choice`,
and `Quot.sound`. There were no warnings or admissions, no dependencies
built or fetched, and no numerical observations.

An earlier draft check exposed polynomial and product-set elaboration
issues. A subsequent check passed the target and umbrella with one
unnecessary-`simpa` warning; that warning was removed before the final
successful check. The statements were unchanged by those repairs.

The durable log is
`/private/tmp/wimmelbilder-torsion-image-pooling-check.log`, SHA-256
`2d35050966b2f4a9bf6f55a627191a70544352ab42d6de45f3d5076f7e6bc7c8`.
This validation precedes registration of this new module in the shared
umbrella.

After registration as module **262**, the updated umbrella alone was
checked in session **6345**, exit **0**, with the target source
unchanged. The log is
`/private/tmp/wimmelbilder-torsion-pooling-registered-umbrella-check.log`,
SHA-256 `cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
