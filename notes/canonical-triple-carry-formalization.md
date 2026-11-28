# Checked canonical lifts for the scale-three alphabet

[CanonicalTripleCarry.lean](../formalization/Wimmelbilder/CanonicalTripleCarry.lean)
checks the actual integer quotient and remainder formulas used by the
[finite correction algebra](repeated-triple-carry.md). It imports the
checked modular scale-three path module.

For a positive modulus $K$ and a nonzero remainder of $cx$, Lean proves
$$
 \left\lfloor\frac{(K-c)x}{K}\right\rfloor
 =x-\left\lfloor\frac{cx}{K}\right\rfloor-1,
 \qquad
 (K-c)x\bmod K=K-(cx\bmod K).
$$
On odd $x$ the quotient parities are equal. The necessary nonzero
remainder follows independently whenever $K$ is positive and even and
$cx$ is odd; it is not assumed from a unit computation.

Specializing gives the canonical $K-3$ scale exactly the scale-three
carry gate and the reflected modular image. The $K-1$ quotient is
proved to be $x-1$ on $0<x<K$, hence its carry is zero for odd $x$.
The identity-scale carry is zero as well. These are statements about
the indicated integer lifts, not arbitrary representatives modulo $K$.

The module also defines the actual quotient-gated pullback
$$
 C_cf(x)=[\lfloor cx/K\rfloor\bmod2=1]f(cx\bmod K)
$$
and proves, on canonical odd inputs,
$$
                    C_{K-1}f=0,\qquad C_{K-3}f=C_3(Sf),
 \qquad Sf(y)=f(K-y).
$$
This checks the function action in the pullback orientation. Transposing
on the finite odd-residue domain gives the pushforward identities used
in the ordinary note. The finite operator-polynomial compiler, its
dimension/cost bounds, square-class generation and compatibility of
recursive width changes are separate ordinary statements.

The twelve reported declarations use only standard Lean axioms. The
registered target and umbrella are checked with the pinned dependency
cache; no numerical input or Python experiment is executed by this module.
