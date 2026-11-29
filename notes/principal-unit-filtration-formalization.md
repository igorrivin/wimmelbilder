# Checked principal-unit carries and layer removal

[PrincipalUnitFiltration.lean](../formalization/Wimmelbilder/PrincipalUnitFiltration.lean)
checks the actual power, finite-product, inverse, and digit-removal identities
used in the [integral exponent-period kernel](integral-exponent-period-kernel.md).
It derives the next-layer remainders from literal generators. It does not
assume a desired unit-group presentation, normal form, or exponent kernel.

## Ten checked claims

The first eight statements hold in an arbitrary commutative ring. The
natural base need not be prime; the stronger statement includes the
prime two and the composite-base cases.

1. `principal_power_second_order` proves, by induction on the actual
   exponent, that there is a ring element $w$ with

   $$
      (1+qz)^n=1+nqz+q^2w.
   $$

2. `principal_product_powers_second_order` derives the finite-product
   counterpart, including multiplicities $n_i$:

   $$
      \prod_{i\in S}(1+qz_i)^{n_i}
          =1+q\sum_{i\in S}n_i z_i+q^2w.
   $$

3. `principal_level_square` proves the exact scalar factorization
   $(p^k)^2=p^{k+1}p^{k-1}$ for $k\ge1$. This supplies the next-level
   divisibility without cancellation or a domain assumption.

4. `principal_power_raises_level` derives an actual $w$ such that

   $$
       (1+p^kz)^p=1+p^{k+1}w\qquad(k\ge1).
   $$

5. `principal_iterated_power` iterates that identity and proves

   $$
       (1+pz)^{p^t}=1+p^{t+1}w.
   $$

   No order or nilpotence premise supplies this conclusion.

6. `principal_product_layer` combines the literal finite-product
   expansion with the scalar factorization to obtain

   $$
       \prod_{i\in S}(1+p^kz_i)^{n_i}
        =1+p^k\sum_{i\in S}n_i z_i+p^{k+1}w.
   $$

7. `principal_layer_peeling` takes an actual unit $v$ whose value is
   the displayed generator product, together with the acquired leading
   digits

   $$
       x=1+p^k\sum_{i\in S}n_i z_i+p^{k+1}t,
   $$

   and derives $xv^{-1}=1+p^{k+1}w$. Its premises verify the literal
   product and its intended leading digits; they do not assume that
   applying the inverse removes the layer. The proof subtracts the
   carry derived in claim 6 and uses the actual unit inverse.

8. `principal_geometric_inverse` proves that if $z^b=0$, then

   $$
       \left(\sum_{i=0}^{b-1}(-z)^i\right)(1+z)=1.
   $$

   The definition `principalGeometricUnit` uses this finite sum as an
   explicit two-sided inverse in the commutative ring.

9. `principalZModUnit` constructs the actual unit $1+pz$ in
   $\mathbb Z/(p^b)$ with the displayed geometric inverse. It proves
   $(pz)^b=0$ from the numerical modulus itself. No nilpotence premise,
   primality premise, or finite-ring group presentation is supplied.

10. `principal_zmod_power_killed` derives the concrete identity

    $$
       (1+pz)^{p^{b-1}}=1\quad\text{in }\mathbb Z/(p^b),
       \qquad b\ge1,
    $$

    from the iterated carry and the modulus.

The finite products allow empty index sets and zero multiplicities.
The ring statements allow zero divisors and trivial rings. The numerical
unit definition also handles $b=0$ and the natural base $p=0$ by the
actual `ZMod` conventions; only the final displayed annihilation theorem
requires $b\ge1$. These total algebraic cases carry no prime-power
algorithmic interpretation unless the ordinary application supplies it.

## Ordinary application and limits

For a known prime $p$, the ordinary construction uses claim 6 to read
the additive digits in successive layers $p^kS/p^{k+1}S$, and claim 7
to remove the selected generator product. Claims 4 and 5 justify the
triangular power relations and the prime-to-$p$ localization argument,
including the prime two. The geometric inverse supplies the elementary
inverse operation when working modulo a known power of $p$.

The finite source does not acquire an additive layer basis, choose its
digits, or prove uniqueness or completeness of the entire unit-group
normal form. The conductor bound, verified full coordinate period,
prime-to-$p$ local-global argument, residue-ring decomposition, Hermite
and Smith computations, subgroup generators, complete exponent lattice,
quotient cardinality, and sampling law remain ordinary proofs in the
linked note. In particular, these identities alone do not turn pairwise
compatibility into full integral interpolation. All preprocessing,
expected sampling work, integer-coefficient expansion, and later source
admission probabilities also remain outside the checked claims.

## Validation

Final source SHA-256:
`68784803e69be67fee4142e610fbf4fbe28661cd2f4a428176eb4490ad9d3793`.

The initial cached check, session **43871**, exited **0**, checking the
target and the unchanged registered **266-module umbrella**. A subsequent
comment-only repair removed a stray character from the opening comment;
no theorem, definition, or proof changed. Final cached check **61960**
then exited **0** for the final source and the same unchanged umbrella.

The ten saved `#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`. The second-order power induction
reports only `propext`; the scalar-level and two powering claims report
only `propext` and `Quot.sound`. There are no warnings or admissions.
No dependency was fetched or rebuilt, no local instance was introduced,
and no numerical observation was executed.

Final durable log:
`/private/tmp/wimmelbilder-principal-unit-filtration-final-check.log`,
SHA-256
`b0d7c73ec89f1826e0d3c1b68959bf82415192c1b0cdf5afb347d0c1cf5ddba4`.
The initial log, `/private/tmp/wimmelbilder-principal-unit-filtration-check.log`,
has the same hash because the comment-only repair leaves the check output
unchanged. These checks precede registration of the new module.

After registration as module **267**, cached session **5121** exited
**0** checking only the updated umbrella. The already checked target
and unchanged individual modules were not rerun. The ordered checker
registry and umbrella imports agree. The registration log is
`/private/tmp/wimmelbilder-integral-period-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
No numerical observation or fresh dependency build was performed.
