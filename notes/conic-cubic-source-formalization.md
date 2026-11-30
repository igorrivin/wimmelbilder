# Finite arithmetic for the conic joint cubic

[ConicCubicSource.lean](../formalization/Wimmelbilder/ConicCubicSource.lean)
checks six literal arithmetic claims used by the
[two-seed conic construction](conic-joint-cubic-source.md).
All statements are over an arbitrary commutative ring. They do not
assume a field, a sampling law, or a desired unit-rank conclusion.

Write

$$
 J_b(X)=X^3+(25-5b)X^2+bX-1.
$$

1. `conic_cubic_parameter_point` starts with an actual inverse
   certificate $(1+5t^2)z=1$. It proves that the displayed
   coordinates $u=2tz$ and $v=(1-5t^2)z$ satisfy
   $5u^2+v^2=1$.
2. `conic_cubic_parameter_reconstruction` starts with
   $5u^2+v^2=1$, an acquired inverse $(1+v)j=1$, and an
   acquired inverse $2i=1$. For the actual parameter $t=uj$,
   it derives the denominator inverse
   $(1+5t^2)((1+v)i)=1$ and reconstructs both $u$ and $v$.
   The denominator inverse and reconstruction are conclusions,
   not supplied hypotheses.
3. `conic_cubic_public_root` starts with the public coefficient
   equation

   $$
       br(1-5r)=1-r^3-25r^2.
   $$

   It derives $J_b(r)=0$ for the actual polynomial. No desired
   cubic root is assumed in this statement.
4. `conic_cubic_units` starts at an actual root $J_b(x)=0$.
   It proves the two explicit inverse equations

   $$
   x\bigl(x^2+(25-5b)x+b\bigr)=1,
   $$

   $$
   (1-5x)\bigl(25x^2+(630-125b)x+126\bigr)=1,
   $$

   and constructs `IsUnit x` and `IsUnit (1-5*x)` in that
   same ring.
5. `conic_cubic_third_unit` derives

   $$
        (1-5x)(1-(b-5)x)=x^3
   $$

   from $J_b(x)=0$. It also constructs an inverse for the third
   atom using the already displayed inverse of $x$:
   $\bigl(x^2+(25-5b)x+b\bigr)^3(1-5x)$.
   Thus the third atom is an actual unit; no new independent
   seed or relation direction is asserted.
6. `conic_cubic_square_certificate` uses the actual coefficient
   identities

   $$
     \varepsilon^2=1,\qquad 25-5b=2c-a^2,\qquad
                          b=c^2-2a\varepsilon.
   $$

   It derives both

   $$
       (5c+1)^2-5(a+5\varepsilon)^2=1
   $$

   and the literal square certificate

   $$
             J_b(x)=x(x+c)^2-(ax+\varepsilon)^2.
   $$

   Neither conclusion is supplied as a premise. Deriving the
   coefficient identities from the minimal polynomial of a global
   square root remains ordinary mathematics. The finite theorem
   does not assume or acquire a Pell solution or a global root.

The modular inverse acquisition, conic parameter counts, exact
sixteen-root conditional law, accepted public distribution and
raw acceptance bound remain ordinary arguments. So do
irreducibility, field norms, signature classification, the
one-real-branch upper bound, private incidence, Pell-solution counts,
all bit costs and any useful relation acquisition. The finite
reconstruction uses its explicit inverse hypotheses; it does not
itself show that every modular conic point satisfies those hypotheses.
No probability or complete factoring bound is attributed to Lean.

## Validation

The final source SHA-256 is:

```text
a586343466f80fb085ed9f4a1d16926485c7a79e5f8b42e820bba80a23c5eece
```

Pinned cached check **38739** exited **0**, checking only the changed
target and the unchanged **313-module umbrella**. The runner
asserted the registered module count before selecting the target;
it retained all checker toolchain and dependency-revision checks.
It used Lean 4.35.0, the pinned package artifacts and the existing
derivative overlay. No registry edit, dependency build or numerical
observation was performed.

The only imported source module is the already cached
`CubicUnitSpecialization`. The final warning-free log contains
exactly six reports:

```text
conic_cubic_parameter_point : [propext, Quot.sound]
conic_cubic_parameter_reconstruction : [propext, Quot.sound]
conic_cubic_public_root : [propext, Classical.choice, Quot.sound]
conic_cubic_units : [propext, Classical.choice, Quot.sound]
conic_cubic_third_unit : [propext, Classical.choice, Quot.sound]
conic_cubic_square_certificate : [propext, Quot.sound]
```

Saved successful six-export log:

```text
/private/tmp/wimmelbilder-conic-cubic-pell-check.log
SHA-256 4f71bd9da4238b87c2a76631bdd97e568cf010b76923066e0717747b4e646c7e
```

The first five-export check, **54622**, also exited **0**, but
two tactic-sequencing linter warnings referred to the same `<;>`
occurrence. Replacing that occurrence by `;` removed the warnings
without changing a theorem statement or import. The revised
five-export check **21954** exited **0** with five clean reports.
Both logs are retained:

```text
/private/tmp/wimmelbilder-conic-cubic-source-check.log
SHA-256 8b1e3edaf6d21e175c672ff3acdaeadf916cf381029e9e2817802d5d6836e9ef

/private/tmp/wimmelbilder-conic-cubic-source-final-check.log
SHA-256 db91ba72de847dd0a8f2bec8f613b7cb4f507a2a4fe67dcc70d24f86e1659887
```

The sixth square-certificate statement was then a substantive,
independently reviewed addition. Its first authorized check is the
successful **38739** record above. No unchanged target was rerun
merely for integration. Registration is separate from this validation.

After registration as module 314, umbrella-only check **80857**
exited **0**. It imported the existing checked artifacts without
rechecking the new target or building dependencies. The saved log is
`/private/tmp/wimmelbilder-conic-cubic-umbrella-check.log`.
