# Formal scope of the balanced prime-coordinate source

The [source theorem](balanced-prime-coordinate-source.md) acquires a
correlated batch of distinct prime coordinates with an exact balanced
integer sum. For each requested $`h\ge2`$, its complete source-or-factor
mean is $`n^{O(h)}`$, where $`n=\mathrm{bitlength}(N)`$. On the source
branch, all $`4^{2h-1}`$ private root tuples remain equally likely
conditional on the declared public transcript.

[SplitSphereSource.lean](../formalization/Wimmelbilder/SplitSphereSource.lean)
proves **ten public theorems** used by that construction.

- `split_sphere_quadratic_scale` proves homogeneity of the actual finite
  weighted quadratic sum.
- `split_sphere_parameter_equation` proves the stereographic equation
  over every commutative ring from an actual inverse of its denominator.
- `split_sphere_square_gate_inverse` constructs an inverse of $`1+x`$
  from $`x^2=r`$ and an inverse of $`r-1`$. The gate therefore works for
  every saved root of the public square, rather than choosing one sign.
- `split_sphere_point_reconstruction` reconstructs the chart denominator
  and every coordinate of a weighted sphere point, using supplied actual
  inverses of $`1+x_0`$ and two.
- `split_sphere_parameter_recovery` recovers every original parameter
  and derives the inverse needed by the reverse map.
- `split_sphere_root_square_compatibility` proves that replacing the
  coordinates by arbitrary roots of the same public squares preserves
  the weighted quadric equation.
- `split_sphere_label_compatibility` transports an actual balanced label
  equation through an actual inverse of its denominator.
- `split_sphere_zero_carry` turns a congruence into an integer equality
  under an explicit strict absolute-value bound. That bound is not
  inferred for general long balanced sums.
- `split_sphere_finite_energy` proves finite Cauchy–Schwarz for the
  actual equal-color pair count of a map between finite types.
- `split_sphere_additive_energy` specializes it to words in a finite
  integer set and their actual integer sums:

$$
\lvert A\rvert^{2h}
\le \lvert\{\text{attained }h\text{-fold sums}\}\rvert E_h(A).
$$

The chart identities require actual unit certificates and hold with
zero divisors. They do not silently cancel two or a chart denominator.
The energy counts words with repetitions; the ordinary proof separately
deletes repeated prime coordinates and the bad chart classes.

Prime supply, the bound on the number of integer sums, deleted-tuple
counts, the CRT count of four roots, the sampling interpretation and
the complete bit-cost proof remain ordinary mathematics. In particular,
the Lean file neither computes quadratic characters nor finds the
largest prime-character class. That class is only a counting device
in the source proof. Exact random sampling is charged by conditional
mean cost; private chart intermediates are not public transcript data.

The source's exact additive relation gives one explicit rational
isotropic vector. Neither the source theorem nor these ten statements
acquire a maximal isotropic plane or a useful squareclass relation.
They therefore do not lower the complete factoring exponent. Taking
$`h=O(\log^{\ast}n)`$ places this acquired source within the intended
$`n^{O(\log^{\ast}n)}`$ component budget.

## Verification

The frozen Lean source and ordinary source note have SHA-256 values

```text
f8e312da6aca940d4bb0ff770ab45b423c3c507cceb46fdb17aa090b64a9f3cd  SplitSphereSource.lean
62ed9744ce664524720eefc4cddeee0cfd0120f39912bc19820d8faa36744e93  balanced-prime-coordinate-source.md
```

The new target, all ten public theorem axiom reports, and the registered
342-module umbrella are checked with Lean 4.35.0 and the pinned local
dependencies. Other completed module artifacts are reused; this is not
a fresh compilation of every library module or a dependency rebuild.
No numerical experiment or observation executable is run.

All ten axiom reports contain only subsets of `propext`,
`Classical.choice` and `Quot.sound`. The final checks passed without
warnings, placeholders, custom axioms or native-decision proofs.

The target and all-ten-axiom log is
`/private/tmp/wimmelbilder-split-sphere-final-check.log`, SHA-256
`8d2472f4a2a1a595fde029dd8a4a7e92b25e46e526b3e673ebebf5b8a99b2c8f`.
The 342-module umbrella and dependency-pin log is
`/private/tmp/wimmelbilder-split-sphere-umbrella-check.log`, SHA-256
`31a942524d22665064c751f0e2329d33e25a554ce4a2278b231ac57b38dd88b9`.
