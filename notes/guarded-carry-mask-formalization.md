# Checked guarded-carry arithmetic and shared sampling

[GuardedCarryMask.lean](../formalization/Wimmelbilder/GuardedCarryMask.lean)
contains fourteen theorems for the actual arithmetic used by the
[carry-prefix compiler](carry-orbit-prefix-contraction.md).

Eight statements establish quotient splitting, the equivalence between
quotient parity and the upper half of a doubled residue interval, the
resulting zero-or-one mask value, the odd-index range and residue formulas,
and exact reduction of the slope and offset. In the module's variables,
the physical modulus is $8H$. In the compiler's variables it is $K$,
so substitute $H=K/8=M/2$. The offset is formed as $\lfloor cd/8\rfloor$
before modular reduction; reducing $c$ prematurely inside this floor is
not one of the checked transformations.

The half-prefix theorem uses a different explicit substitution, $K=4H$
and $x=2u+1<K$. It proves
$$
 [x<2H]=\bigl(\lfloor(1+2H)x/(4H)\rfloor\bmod2
                       +[x\bmod4=1]\bigr)\bmod2.
$$
The proof splits the actual quotient into $u$ and a zero-or-one carry.
It assumes neither the desired half-prefix decomposition nor an orbit
membership oracle. The next theorem checks the generating monomial
$z^{4v+\rho}=z^\rho(z^4)^v$ in any commutative monoid.

The remaining four statements prove fourth-power injectivity, finite
bijectivity, equality of finite sums of rational costs under that map,
and the corresponding equality for a finite family sharing one sample.
The field has characteristic two, and zero is included. The cost
functions need not be independent or nonnegative for these equalities.
Dividing by the positive field cardinality gives equality of uniform
means. A family chosen adaptively from the sample is not covered by
silently treating it as fixed.

The final target check and the then-registered 152-module umbrella passed
in session 46332, exit zero, with the repository's pinned Lean/mathlib
cache. Every axiom report contains only `propext`, `Classical.choice`
and `Quot.sound`, or fewer. There is no `sorry`, custom axiom or
`native_decide`. No numerical experiment or dependency build was run.

The full carry cocycle, coset identification, compiler implementation,
root application and running-time bounds remain separately stated
ordinary arguments. These fourteen lemmas do not claim to establish
general expected polynomial factorization or a distribution law for
acquiring arbitrary prefix representations.
