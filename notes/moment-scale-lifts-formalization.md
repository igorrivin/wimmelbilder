# Exact first-moment congruence lifts in Lean

[MomentScaleLifts.lean](../formalization/Wimmelbilder/MomentScaleLifts.lean)
checks the arithmetic solution list used by the bounded-valuation moment
catalogue. It supplies an actual finite set, not a bound on an unspecified
solver.

For positive $q,d$, a reduced representative $0\le r<q$, and a supplied
coprimality certificate $\gcd(q,a)=1$, assume $ra\equiv b\pmod q$.
For every $0\le g<qd$, the checked equivalence is

$$
 g(da)\equiv db\pmod{qd}
 \quad\Longleftrightarrow\quad
 g\in\{r+qj:0\le j<d\}.
$$

The module proves all ten of the following statements.

1. Each displayed lift lies below $qd$.
2. Its remainder modulo $q$ is $r$.
3. The actual image of the finite range has cardinality exactly $d$.
4. Membership is equivalent to the bound and remainder condition.
5. If $q$ is even and $r$ odd, every lift is odd.
6. Cancelling the positive common factor $d$ from the moments and modulus
   gives exactly the reduced moment congruence.
7. Coprimality makes that reduced congruence equivalent to $g\equiv r\pmod q$.
8. Combining these gives the displayed exact solution-set equivalence.
9. For $q=2^{n-t}$ and $d=2^t$, the list has exactly $2^t$ entries.
10. For $t\le n$, its product modulus is $2^n$.

The reduced representative, common factor and coprimality are explicit
hypotheses. The module does not extract a valuation from an acquired mask,
compute the inverse producing $r$, or prove the catalogue's coverage of
overlap components. Those are ordinary arguments in the
[bounded-valuation note](bounded-valuation-moment-scale-catalogue.md).
Actual finite-mask first-moment transport and the odd-cardinality inverse
construction are separately checked in
[OddMomentScaleCatalogue.lean](../formalization/Wimmelbilder/OddMomentScaleCatalogue.lean).
Counting algorithms, bit costs, probability laws and prefix progress are
not conclusions of these arithmetic lift lemmas.

The final target and unchanged registered umbrella passed the pinned
cached check in session 85170, exit zero. All ten printed axiom lists use
only propext, Classical.choice and Quot.sound; some use fewer.
There are no custom axioms, sorry or native_decide. No new dependency
was built and no numerical observation was run. An earlier draft failed
only at a distributivity proof; replacing the inappropriate linear
arithmetic tactic by the exact multiplication identity resolved it.

After the generic comment was restricted to odd residues (units in the
dyadic specialization), the final source and updated 196-module umbrella
passed session 30437, exit zero. This rechecked the target and umbrella
against existing checked proof objects; it did not rebuild all 196 modules.
