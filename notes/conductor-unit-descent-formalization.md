# Checked conductor descent from two coprime powers

[ConductorUnitDescent.lean](../formalization/Wimmelbilder/ConductorUnitDescent.lean)
checks the algebraic step that removes primes outside a verified period's
support in the [integral exponent kernel](integral-exponent-period-kernel.md).
It derives a power lying in the subring from a literal residue match and
conductor containment, then reconstructs the original unit using the
computed integer extended-gcd coefficients. It does not assume membership
of the original unit in the target subring.

## Literal objects and six checked claims

Let $A$ be any commutative ring and $S\subset A$ an actual subring.
The source defines the subgroup

$$
   U_S=\{u\in A^\times:u\in S\text{ and }u^{-1}\in S\}
$$

of ambient units, checking its identity, multiplication and inverse
closure. Values and inverse values both appear explicitly: a unit of
the ambient ring need not automatically be a unit of the subring.

1. `conductor_principal_inverse` starts from an actual unit and the
   equality $u=1+qz$, and proves

   $$
                    u^{-1}=1-q(zu^{-1}).
   $$

   This is a literal inverse correction, with no inverse-closure
   premise for $S$.

2. `conductor_deep_unit_mem` assumes the actual conductor inclusion

   $$
                         p^h A\subset S.
   $$

   For an ambient unit $u=1+p^hz$, it proves $u\in U_S$. The
   inclusion gives $u\in S$, and claim 1 gives $u^{-1}\in S$.

3. `conductor_matched_power_mem` assumes $h\ge1$, the same conductor
   inclusion, a verified $r\in U_S$, and the actual residue-match
   equality

   $$
                          ur^{-1}=1+pz.
   $$

   It derives

   $$
                         u^{p^{h-1}}\in U_S.
   $$

   The proof imports the actual iterated carry from
   [PrincipalUnitFiltration](principal-unit-filtration-formalization.md),
   which raises $1+pz$ into $1+p^hA$. Claim 2 supplies both unit
   directions there, and multiplication by the verified power of $r$
   proves the displayed conclusion. The desired power membership is
   not supplied as a premise.

4. `conductor_coprime_power_reconstruction` works in any group,
   without a commutativity assumption. For coprime natural $m,n$, it
   proves the explicit reconstruction

   $$
       (u^m)^{\mathrm{gcdA}(m,n)}
       (u^n)^{\mathrm{gcdB}(m,n)}=u.
   $$

   The two integer exponents are Lean's actual extended-gcd
   coefficients. Their Bezout identity is derived from the gcd
   theorem; a desired reconstruction identity is not assumed.

5. `conductor_coprime_powers_mem` applies that reconstruction to an
   actual subgroup. If $u^m$ and $u^n$ belong and $m,n$ are coprime,
   then $u$ belongs, by closure under the displayed integer powers
   and multiplication.

6. `conductor_unit_descent` combines the preceding claims. Its
   hypotheses are $h\ge1$, $\gcd(p,M)=1$, $p^hA\subset S$, the
   verified unit $r\in U_S$, the literal residue match above, and
   the second acquired power $u^M\in U_S$. It concludes

   $$
                            u\in S,
                            \qquad u^{-1}\in S.
   $$

   Coprimality of $p^{h-1}$ and $M$ is derived. The first power is
   supplied by claim 3, while the second power is the explicit
   verified-period input.

These statements allow zero divisors and trivial rings. The base $p$
is a natural number and need not be prime: the conductor and coprimality
hypotheses are sufficient. The matched-power and final statements retain
$h\ge1$, including the $h=1$ case where the derived exponent is $1$.
No local instance or probabilistic object is introduced.

## Ordinary application and limits

For the ordinary order computation, at a prime $\ell$ outside the
verified period support, use the ambient localized product order for
$A$ and the localized interpolation order for $S$. Pair compatibility
first acquires a matching $r$ modulo $\ell$; its invertibility in the
smaller order follows from its multiplication determinant. A conductor
bound supplies $\ell^hA\subset S$, and the verified period supplies
the second power. The checked theorem then removes the remaining
obstruction at that prime. If the conductor exponent is zero, the
orders already agree locally; that separate ordinary case does not
invoke the $h\ge1$ theorem.

The source does not construct either order or its localization, prove
the conductor bound, acquire the matching element, or convert a norm
condition into subring invertibility. Pair compatibility, the finite
quotient's supported orders, local-to-global lattice membership, residue
and principal-layer presentations, normal forms, Hermite/Smith kernels,
and least supported-period acquisition all remain ordinary proofs.
So do finite quotient counts, uniform sampling, signed short exponent
selection, expanded polynomial construction, and every bit-cost or
admission-probability statement. The finite theorem applies equally to
one-prime and several-prime period support; it does not acquire either
support or period.

## Validation

Final source SHA-256:
`fb10e8d9263388148d4adf1876c4ea69611d10156453c8973e4ade969b30ee9a`.

Initial cached check **93465** exited **0**, checking the target and the
unchanged registered **267-module umbrella**. It emitted one deprecation
warning for `Set.mem_setOf_eq`. Replacing that name with
`Set.mem_ofPred_eq` changed no definition or theorem statement.
Final cached check **11619** then exited **0** for the changed target
and the same unchanged umbrella, with no warnings.

All six saved axiom reports use only `propext` and `Quot.sound`.
The explicit inverse and deep conductor-membership claims use only
`propext`. There are no admissions. No dependency was fetched or
rebuilt, no numerical observation was executed, and no shared registry
was edited for these checks.

Final durable log:
`/private/tmp/wimmelbilder-conductor-unit-descent-final-check.log`, SHA-256
`1c9aac7f6b29e679b56b01b9f57c39681842b7be32f5d1b273354ce431919d8e`.
The initial warning-bearing log is
`/private/tmp/wimmelbilder-conductor-unit-descent-check.log`, SHA-256
`cc1870cc0929a604139fb66c70bac972e98230288017c7abeedfb4845433f718`.
Both checks precede registration of the new module.

After registration as module **268**, cached session **88673** exited
**0**, checking only the updated umbrella. The previously checked
target and unchanged individual modules were not rerun. The ordered
checker registry and umbrella imports agree. The registration log is
`/private/tmp/wimmelbilder-smooth-period-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
No numerical observation or fresh dependency build was performed.
