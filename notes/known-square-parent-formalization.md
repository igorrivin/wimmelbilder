# Lean scope for known square factors at parent points

[KnownSquareParentPoints.lean](../formalization/Wimmelbilder/KnownSquareParentPoints.lean)
checks the actual point construction from
[known square factors](known-square-parent-lifts.md).
It imports the previously checked deterministic point module.
All declarations below belong to `SemiprimeDiscussion`.

| Theorem | Checked conclusion |
| --- | --- |
| `known_square_parent_shift` | An inverse certificate supplies the least residue; the literal first acceptable one of three shifts avoids both prime factors, preserves parity and has the required divisibility and bounds. |
| `coprime_target_quotient` | Exact division by the common prime produces the primitive point with positive coordinates and the stated bounds for an arbitrary positive coprime target. |
| `known_square_parent_point` | Composition of those operations gives the actual point for the supplied parent, auxiliary prime and exponent. |
| `known_square_parent_pair` | Four checked cross-base coprimalities imply coprime whole targets. The actual point equations give the determinant identity, its nonzero size bound and gcd one with the product of both targets. |
| `known_square_parent_parity` | Odd auxiliary squares preserve parent values modulo eight; odd point values and the common prime give the determinant parity identity. |

The selector explicitly assumes the auxiliary prime does not divide
the common prime. This is needed even when the exponent is zero; the
ordinary scaled construction acquires a common prime larger than every
auxiliary prime. The three-candidate selector proves existence of an
acceptable candidate by its actual tests. It does not assume an
already-coprime denominator.

Prime acquisition, the least scaling exponents, complete expected bit
work, the private-root bijections and the lattice-index interpretation
are ordinary proofs. So is the normalized common-field inequality,
which uses primitive content, field units and the previously established
weighted center bound. No module here asserts a common-field admission
rate or a new complete factoring bound.

All five public claims passed the pinned Lean 4.35.0 target check without
warnings. Each reports only `propext`, `Classical.choice` and `Quot.sound`.
The first check found a modulo-power API mismatch in the final proof;
the corrected proof uses `Int.ModEq.pow`. No theorem statement changed,
and the final check passed the whole module.

| Artifact | SHA-256 |
| --- | --- |
| `KnownSquareParentPoints.lean` | `e5971eae1cf32031205ac1c8185440c9ae99c5f79059ca2efd0df5b8a19433dd` |
| Final target log | `2ed045cfaba422e633eebad55ba44f561248e55b7b0d05dae7520e3a74bef03d` |

The target check reused the existing pinned dependencies. No numerical
observations or fresh dependency build were run.

The 364-module registry agrees with the umbrella imports. After the
target check, the umbrella passed using those compiled artifacts; the
cached checker also verified all nine dependency revisions. The umbrella
log has SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
Its fresh-module count is zero because this final pass checked the
umbrella, rather than rebuilding all 364 modules.
