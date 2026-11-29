# Checked scope of paired-helper integer ranges

[`PairedHelperIntegerRange.lean`](../formalization/Wimmelbilder/PairedHelperIntegerRange.lean)
checks the literal quadratic and integer-divisor core of the
[paired-helper range restriction](paired-helper-integer-range.md).
It works with integer polynomials and actual finite products. The
desired product bounds and excluded polynomial values are derived,
not supplied as hypotheses.

## The five checked claims

1. `paired_helper_quadratic_margins` derives, for integers $a\ge2$,
   the strict inequality $a^2<a^2+Ca-1$ from $C\ge2$, and
   $a^2<|a^2-Ca-1|$ from $C\ge2a$.

2. `paired_helper_product_margins` multiplies these actual strict
   factor inequalities over a nonempty finite set $S$. For
   $H_S(x)=\prod_{i\in S}(x^2+C_ix-1)$ it proves
   $a^{2|S|}<H_S(a)$ under $C_i\ge2$, and
   $a^{2|S|}<|H_S(-a)|$ under $C_i\ge2a$.
   The coefficient values may repeat.

3. `paired_helper_product_nondivisibility` takes
   $1\le e\le|S|$ and derives that the corresponding actual
   products do not divide $1-a^{2e}$. The proof obtains the
   nonempty-set guard and exponent comparison, then uses the
   integer bound for a divisor of a positive nonzero integer.
   It does not assume the required nondivisibility.

4. `paired_helper_polynomial_divisor_eval` takes the actual
   polynomial divisibility

   $$
      \prod_{i\in S}(X^2+C_iX-1)\mid F(X)-X^{2e}
                        \quad\hbox{in }\mathbb Z[X]
   $$

   and evaluates its quotient witness to derive
   $H_S(a)\mid F(a)-a^{2e}$ for every integer $a$.

5. `paired_helper_integer_value_exclusion` combines the preceding
   claims. Under $a\ge2$, $1\le e\le|S|$ and the literal
   polynomial divisor, it proves $F(a)\ne1$ when all $C_i\ge2$,
   and $F(-a)\ne1$ when all $C_i\ge2a$.

The positive exponent guard is essential: the core makes no such
claim for $e=0$. The product margin theorem explicitly requires a
nonempty set; the later exponent hypotheses imply it. There is no
distinctness, irreducibility, monicity or number-field hypothesis.
The evaluated-divisor claim permits an empty product and arbitrary
integer arguments. The inequalities have precisely the displayed
coefficient and argument guards.

## Ordinary scope

The source's acquisition of the block polynomial divisor remains
ordinary. So do its coefficient size bound, modular-root condition,
the separate treatment of arguments zero and one, and the deduction
that paired shifts satisfy $j>\ell/2$. The three-root factorization
of $F_t-1$, its linear-coefficient divisor filter, discriminants,
parameter enumeration, and all source and bit-cost assertions are
not formalized here.

No helper independence, real-root count, number-field interpretation,
private-root probability, model-admission frequency or factoring
bound is asserted by this finite core.

## Validation record

Final source SHA-256:
`b5b093b68372b01fd68c6c0496b35516725948cb7cc4b1f277edf12b83a270fb`.

Initial cached session **11694** exited one because the absolute
product rewrite needed the qualified name `Finset.abs_prod`. Its
log is `/private/tmp/wimmelbilder-paired-helper-integer-range-check.log`,
SHA-256
`1acea0eceda3409900a66436b079ca29615f08ff2c4d57eac52f9dec06032792`.
The namespace correction changed no mathematical statement.

Final cached session **33324** exited zero after checking this target
and the unchanged registered **279-module umbrella**. It used the
pinned Lean 4.35.0 executable, existing package artifacts, the
derivative overlay, and a local `MODULES` override containing only
`PairedHelperIntegerRange`. Its log is
`/private/tmp/wimmelbilder-paired-helper-integer-range-final-check.log`,
SHA-256
`ede68fc25b8056b7e8b410be806b94e43a5c988a65af94babad73b00999d5b09`.

All five exported claims report exactly `propext`, `Classical.choice`
and `Quot.sound`. The successful log has no warnings or admissions.
No new local instances, registry edits, dependency fetches, fresh
dependency builds, numerical observations or experiments were used.
The target was not rerun after its successful check.

After registration, umbrella-only session **26623** exited zero with
the ordered registry at **280** modules. Its log is
`/private/tmp/wimmelbilder-paired-helper-range-registered-umbrella-final-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
An initial wrapper invocation stopped before Lean was launched; the
corrected invocation checked the umbrella only, without rerunning the
unchanged target.
