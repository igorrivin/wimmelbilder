# Lean scope for the generic square obstruction

[GenericSquareObstruction.lean](../formalization/Wimmelbilder/GenericSquareObstruction.lean)
checks four finite arithmetic claims supporting the
[generic pair-squareclass argument](generic-pair-squareclasses.md).

1. `generic_prime_square_descent` works in a commutative integral
   domain. Given a prime $p$, $p\nmid Q$, and the actual equality
   $u^2=pQv^2$, it derives $u=pu'$, $v=pv'$, and
   $u'^2=pQv'^2$. Both divisions and the remaining equation are
   conclusions, not valuation premises.
2. `generic_polynomial_prime_square_obstruction` applies that step
   to polynomials over a field. A nonconstant prime $p$ and
   $p\nmid Q$ exclude $u^2=pQv^2$ for every nonzero polynomial
   $v$. Strong induction on the actual degree of $v$ proves the
   contradiction; no coprimality of $u$ and $v$ is assumed.
3. `generic_selected_product_square_obstruction` starts with a
   finite selected product and an actual selected index $j$.
   The factor $q_j$ is prime and nonconstant and divides none of
   the other selected factors. A finite product induction derives
   that it does not divide their product. The preceding obstruction
   then excludes

   $$
      u^2=\left(\prod_{i\in I}q_i\right)v^2,
      \qquad v\ne0.
   $$

4. `generic_selected_fraction_square_obstruction` uses an injective
   ring homomorphism $\psi$ from that polynomial ring into a field.
   For actual polynomials $u,v,l$ with $v,l\ne0$, it excludes

   $$
       \left(\frac{\psi(u)}{\psi(v)}\right)^2
         =\frac{\psi(\prod_{i\in I}q_i)}{\psi(l)^2}.
   $$

   The proof derives the cleared polynomial equation
   $(ul)^2=(\prod q_i)v^2$ and applies the selected-product theorem.
   Neither the numerator nor denominator is assumed relatively prime.

The selected-index premise makes the selected product nonempty. The
other selected factors need not themselves be prime: only the stated
nondivisibility by the chosen prime is required. Primality and positive
degree are algebraic properties of a supplied polynomial, not an
assumed squareclass-independence conclusion.

For a nonempty set $J$ of adjacent pairs in the ordinary construction,
select their individual quadratic factors and take
$l=(Y+N)^{2|J|}$. Its square is the actual normalization denominator
$(Y+N)^{4|J|}$. The ordinary proof verifies the needed primality,
positive degree and distinctness of these quadratics over $\mathbb Q$.

The module does not construct a rational-function field or prove that
every element of one has a fraction representation. It proves the
obstruction for every displayed fraction under the actual injective
embedding. Identification of the generic root field with $\mathbb Q(Y)$,
the resulting full generic squareclass rank, polynomial square-root
acquisition after specialization, and all specialization frequencies
or expected costs remain ordinary. No conclusion about an individual
integer specialization follows merely from this generic obstruction.

The first cached check, session 58398, passed the new target and the
unchanged 292-module umbrella with exit zero, without warnings or
admissions. The first exported theorem reports only `propext`;
the other three each report `propext`, `Classical.choice`, and
`Quot.sound`.

Source SHA-256:
`a1d497f1037bd6db27eecb4d1dbf64f9d90a7f1a88c232eb14ca6f0e2b777dc2`.
The saved log is
`/private/tmp/wimmelbilder-generic-square-obstruction-check.log`,
SHA-256
`342a5fd87f45cc081332cd25453bfa9dde92bd7455fbd3bf8323fef07e0751a4`.

The check used pinned Lean 4.35.0, the existing pinned package
artifacts and the existing derivative overlay. No numerical
experiment, dependency download or fresh dependency build was
performed. The source was checked once before registration.

After registration, the 293-module umbrella passed the umbrella-only
cached check with exit zero. The four unchanged new proofs were not
rerun. Its log is
`/private/tmp/wimmelbilder-stage341-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
