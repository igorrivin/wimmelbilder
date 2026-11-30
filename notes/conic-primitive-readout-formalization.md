# Lean readout from a primitive conic point

[ConicPrimitiveReadout.lean](../formalization/Wimmelbilder/ConicPrimitiveReadout.lean)
proves two statements for the
[all-input denominator check](smaller-input-transfer-audit.md#2-class-halving-the-short-coefficient-is-not-the-missing-certificate).
They belong to namespace `SemiprimeDiscussion`.

The first theorem, `conic_primitive_gcd_trichotomy`, assumes an actual
integral point satisfying

$$
u=Ax+By,\qquad u^2+mNy^2=Cz^2,\qquad N>1,
$$

with $`A,m`$ coprime to $`N`$ and $`x,y`$ coprime.
It derives

$$
\gcd(z,N)=1
\quad\text{or}\quad 1\lt\gcd(z,N)\lt N
\quad\text{or}\quad 1\lt\gcd(u,N)\lt N.
$$

No squarefreeness, factorization of $`N`$ or proper-factor conclusion
is assumed. A prime divisor is used only as a proof witness to rule out
both full-modulus gcds; the algorithm evaluates two gcds.

The second theorem, `conic_primitive_inverse_root`, specializes the
literal conic equation in $`\mathbb Z/N\mathbb Z`$. From an actual
inverse witness $`zz'=1`$, it proves $`(uz')^2=C`$. It requires
no field or prime-modulus assumption. Extended Euclid acquires the
inverse when the first theorem returns gcd one; that algorithmic
interpretation and its cost are ordinary arithmetic.

The module does not acquire a conic point, bound the cost of acquiring
one, construct a class half, or establish a new factoring bound. Its
cost interpretation is polynomial in the written point and equation.

With the repository's pinned toolchain:

```sh
lake build Wimmelbilder.ConicPrimitiveReadout
```

The first isolated target check passed without warnings, with all nine
dependency revisions verified and no dependency build. The first theorem
uses only `propext`, `Classical.choice` and `Quot.sound`; the second
uses only `propext` and `Quot.sound`. Independent source and saved-log
reviews passed without a rerun.

| Artifact | SHA-256 |
| --- | --- |
| `ConicPrimitiveReadout.lean` | `7abcd3ccc9030b4919b95108ff9f923049ca5706ced8574095d5258f66e1bb5c` |
| Pinned target log | `2021c70a07eebb3c14d273d79b686634f665ab9e8b15c72d47dfeeeeb2b91883` |

The local log is
`/private/tmp/wimmelbilder-conic-primitive-readout-first-check.log`.

The 379-module registry and umbrella imports agree. The final
umbrella-only check passed with all nine dependency pins verified and
all previously checked artifacts present; it reused those targets.
Its log is `/private/tmp/wimmelbilder-conic-primitive-379-umbrella.log`,
SHA-256 `ea8754e2c73e8be4c457e4d23e82059cc9f6ce2abeec77bb3e537fcd89ae3b61`.
