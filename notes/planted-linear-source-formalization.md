# Lean scope for planted linear coefficients

The ordinary argument is in
[planted-linear-source.md](planted-linear-source.md).
Three modules formalize its exact finite source and counting steps.

[PlantedLinearSource.lean](../formalization/Wimmelbilder/PlantedLinearSource.lean)
works over a commutative ring with a supplied unit coordinate.
It defines the computed last coefficient, proves its equation and
uniqueness, and gives an explicit equivalence between free coefficients
and the coefficient hyperplane. It proves the full and constrained
cardinalities, counts every output's actual preimages, and derives
the exact rational pushforward mass. Over a finite ring of size $q$
the likelihood ratio is $q$ on the hyperplane and zero off it.
The row extension gives the fiber cardinality and on-support
likelihood ratio $q^r$ for independently sampled rows.

[RelativeSignLikelihood.lean](../formalization/Wimmelbilder/RelativeSignLikelihood.lean)
uses an actual normalized rational baseline label law $\pi$ and a
joint cap $w(a,x)\le K\pi(a)2^{-k}$. Surjective binary linear maps
give the failure fibers. The module derives $u\le k$, proves total
failure mass at most $K2^{-u}$, and proves success mass at least
admitted mass minus $K2^{-u}$. It supplies neither a fiber-cardinality
hypothesis nor a label-cardinality hypothesis. The cap connecting a
particular source to this theorem must still be established; the
ordinary argument performs that finite summation for the planted
source and $K=N^r$.

[PlantedSubsetFiber.lean](../formalization/Wimmelbilder/PlantedSubsetFiber.lean)
proves surjectivity of the actual subset-sum map for a nonempty subset,
and of the paired map for distinct nonempty subsets. These statements
hold over any additive commutative group. For a finite group of size
$q$, the module derives literal zero-fiber cardinalities and exact
rational masses $1/q$ and $1/q^2$. Joint uniformity is a conclusion,
not a supplied independence assumption.

There are 23 exported theorems and one private helper theorem across
these three modules, together with the explicit definitions and
equivalences they use.
The pinned Lean 4.35.0 checks report only standard Lean axioms.
No custom axiom, placeholder or numerical observation is part of
these proofs.

The modular source interpretation, CRT product law, first and second
moment summation, Chebyshev bound, split-algebra dimension formulas,
minimal-polynomial comparison, deterministic Boolean example and
bit-operation accounting remain ordinary proofs. In particular these
modules do not prove a compressed quotient-rank algorithm or a new
complete complexity bound for factorization.
