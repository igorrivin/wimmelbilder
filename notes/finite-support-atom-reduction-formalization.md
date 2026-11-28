# Checked finite atom-support reduction

[FiniteSupportAtomReduction.lean](../formalization/Wimmelbilder/FiniteSupportAtomReduction.lean)
checks the finite support consequence used by the ordinary
[low-slope source-localization argument](low-slope-source-localization.md).
The new source and the previously registered umbrella passed the pinned
Lean 4.35.0 check in session 34134, without a new dependency build or a
numerical observation. Registration of the new module is a separate
root-owned step. After registration, the 164-module umbrella passed in
session `51803`; the finite-atom proof object did not require recompilation.
All eleven printed theorem declarations use only
subsets of the standard `propext`, `Classical.choice` and `Quot.sound`
axioms; the concrete outside-witness theorem uses no axioms.

## Actual function identities

For a source label map $\sigma:X\to I$ and a candidate set $C$, the
definition `sourceAtomCovered` says that **every** point of the fiber
$\sigma^{-1}(i)$ lies in $C$. The row theorems assume an actual function
$Q:X\to Y\to V$ that is constant on source-label fibers and vanishes
whenever its first coordinate is outside $C$. Only a zero element of
$V$ is needed. They prove:

* an explicit outside point in the same fiber forces the whole target
  row to vanish;
* any nonzero value forces its entire source atom to be covered;
* an uncovered atom has identically zero row, and restricting $Q$ to
  covered atoms is an exact function equality;
* the concrete form $Q(x,y)=M(\sigma(x),\tau(y))$ satisfies the same
  conclusion for actual source and target label maps.

The exact covered-restriction statement takes a decidability instance
for coverage; classical decidability can supply it. Finiteness of the
target is not needed, and no sampled coordinate system appears.

For an additive commutative group, the module also treats the actual
remainder $D-Z-P$. If each of $D,Z,P$ is source-atom constant and this
remainder vanishes outside $C$, then on every uncovered atom

$$ D(x,y)=Z(x,y)+P(x,y). $$

The names do not assume that $Z$ has kernel value zero or that $P$ has
an acquired value. Those are the separate semantic premises in the
ordinary local-menu application. In particular the theorem does not
silently grant a value to an arbitrary pointwise restriction.

## Exact finite cardinality bounds

The counting statements prove both versions of the relevant no-duplicate
accounting. For finite source points and a finite list of covered labels,
the sum of the genuine label-fiber cardinalities is at most $|C|$.
For an explicitly supplied pairwise disjoint finite atom family whose
members are subsets of $C$, the sum of its atom cardinalities is at most
$|C|$ as well. The latter uses the actual cardinality of their disjoint
union, not a bound that could count a point repeatedly.

On a finite full source type, `coveredAtomPoints` is the union of all
covered fibers, represented by filtering the actual source points.
It is proved to be a subset of $C$, hence has cardinality at most
$|C|$. A supplied bound $|C|\le B$ therefore transfers to all covered
source points. Empty label fibers add no points or cardinality.

This transfers a separately established polynomial candidate-size bound;
it does not assert one or formalize running time. The construction of
the low-slope container, its breakpoint/extended-gcd enumeration, the
interval and modular arithmetic interpretation, and acquisition of all
coefficients remain ordinary. Turning covered atoms into modular
rectangle values or semantic diagonal divisor tests also remains
ordinary and pays the supplied atom count and arithmetic work.

No target-rank reduction, expected-gain law, tensor intersection compiler
or global-row claim is included. A transported or global valued row
cannot use this result unless it satisfies the same explicit source
atom-constancy and remainder-support hypotheses.
