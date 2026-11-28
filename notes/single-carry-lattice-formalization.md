# Integer coordinates for a single carry

[SingleCarryLattice.lean](../formalization/Wimmelbilder/SingleCarryLattice.lean)
checks eight statements supporting the
[single-carry generating-function construction](single-carry-lattice-generating-function.md).
The variables are integers; write the odd scale as $c=2a+1$ and the
even modulus as $K=2P$.

The exact output formulas are
$$
 y=(2a+1)(2u+1)-2P(2v+1),\qquad
 w=(2a+1)u+a-2Pv-P.
$$
Lean checks $y=2w+1$ and
$1\le y\le2P-1\iff0\le w<P$.

For a positive period $p$, a half-open band of width at most $p$ has
at most one quotient for a fixed numerator. This gives uniqueness of
the modular-mask quotient $t$ and the odd-carry quotient $v$, and then
uniqueness of the pair $(t,v)$ for a supplied source coordinate $u$.

The two exact existence equivalences checked are
$$
 L\le x\bmod p<U
 \iff \exists t\in\mathbb Z:\ L\le x-pt<U
 \qquad(0\le L,\ U\le p),
$$
and, for $K>0$,
$$
 \exists v\in\mathbb Z:\ 1\le x-K(2v+1)\le K-1
 \iff K+1\le x\bmod2K\le2K-1.
$$
The latter is the open upper half. For the intended odd product and
even modulus, the excluded midpoint cannot occur; that elementary
identification with the carry predicate is an ordinary argument here.

These results rule out hidden multiplicity in the two auxiliary
quotients. The global injectivity of output indices also uses that the
odd scale permutes residues modulo a power of two. That permutation,
the complete lattice-point bijection, the signed unimodular generating
function, its encoding complexity, and the characteristic-two series
evaluation have not been formalized in this module.

All eight declarations passed with the pinned existing Lean dependencies
and use only standard Lean axioms. No numerical observation or fresh
dependency build was used.
