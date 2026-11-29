# Finite translation counts for the support reader

[SupportTranslationFibers.lean](../formalization/Wimmelbilder/SupportTranslationFibers.lean)
checks the finite group counts behind the
[occupied support tree](order-fiber-support-trie.md).
It works in any group, written multiplicatively. For a subset $S$,
it constructs the actual subgroup

$$
 H_S=\{g:\ \forall x,\ xg\in S\ \Longleftrightarrow\ x\in S\}.
$$

A matching translation from $S$ to $T$ means
$xg\in T\Longleftrightarrow x\in S$ for every $x$.
These are definitions in the source, not assumptions that desired
cardinalities already hold.

Five exported statements are checked:

1. Given one actual matching translation $b$, the complete matching
   fiber is equivalent to $H_S$, by $g\mapsto gb^{-1}$ and
   $h\mapsto hb$. Thus its cardinality equals $|H_S|$.
2. The cardinality $|H_S|$ divides $|S|$. The proof establishes
   $S H_S=S$ and applies the exact coset-cardinality formula.
3. If $S$ is nonempty and proper, then $H_S$ is a proper subgroup.
   Otherwise translation of one point of $S$ would reach every point.
4. In a finite group, such a stabilizer satisfies $2|H_S|\le|G|$.
   Subgroup divisibility and properness give this bound.
5. Given a matching translation, the same half-bound holds for the
   complete matching fiber.

If no matching translation exists, that fiber is empty; this branch
is handled in the ordinary application. In the application
$G=\mathbb F_2^k$, a stabilizer has size a power of two. Combining
the checked divisibility with this fact gives the ordinary
$2^{v_2(a_0)-k}$ bound. The binary-dimension identification, the
uniform relative private-sign law, and its interpretation as a
probability are not formalized by this module.

The generated-order construction, split residue algebras, HNF index
algorithm, occupied prefix count, equality-of-supports failure
criterion, determinant reader, source frequency and expected bit
cost also remain ordinary. The module does not supply roots,
enumerate their sign cube, or assume a source success rate.

The final cached target check, session 48760, passed the new module
and unchanged 297-module umbrella. It followed local elaboration
annotation fixes; no dependency was downloaded or built, and no
numerical observation was executed. Four axiom reports contain
`propext`, `Classical.choice` and `Quot.sound`; the proper-subgroup
report contains only `propext` and `Quot.sound`. There are no
warnings, admissions or custom axioms in the checked result.

Source SHA-256:
`a8038d5a994b4358122604b20cca2dd6c53e5c8be70273753c65ec0514fcce70`.

Saved log:
`/private/tmp/wimmelbilder-support-translation-fibers-final-check.log`,
SHA-256
`13084ec43ce5e303e8a473663f29e168ef019a301e7523c35e2293d427a39d6f`.
