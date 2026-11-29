# Checked scope of the interleaved block CRT core

[`InterleavedBlockCRT.lean`](../formalization/Wimmelbilder/InterleavedBlockCRT.lean)
checks five finite algebraic statements for the
[interleaved conic block source](interleaved-conic-block-source.md).
The actual slope-divisibility condition gives explicit Bézout
coefficients, then exact gcds of the literal absolute-product moduli,
then all pairwise residue compatibility conditions. No desired edge
gcd or CRT compatibility conclusion is supplied as a premise.

## The five checked claims

1. `interleaved_affine_bezout` works in any commutative ring.
   Given the literal witness $a=(h-h')z$, it derives

   $$
   (1+zhh')(ah+1)-zh^2(ah'+1)=1.
   $$

   This uses only ring arithmetic; no nonzero or positivity guard
   is needed.

2. `interleaved_affine_gcd` specializes to integers and extracts
   the witness from $h-h'\mid a$. The actual Bézout coefficients
   in claim 1 show that every common divisor divides one, yielding
   $\gcd(ah+1,ah'+1)=1$.

3. `interleaved_offdiagonal_gcd` uses the literal array

   $$
                         E_{ij}=a(w_j-w_i)+1.
   $$

   The defined `InterleavedSlopeDivisibility` condition says that
   for every two distinct ordered off-diagonal positions,

   $$
               (w_j-w_i)-(w_l-w_h)\mid a.
   $$

   Claim 2 derives $\gcd(E_{ij},E_{hl})=1$ at those positions.
   This input condition is actual integer divisibility, not a
   coprimality oracle. It does not require distinct numerical
   slope values: if they coincide, the premise forces $a=0$,
   and all corresponding edges are one.

4. `interleaved_product_gcds` works on a finite index type with
   decidable equality. Its moduli are actual natural-number products

   $$
                   R_i=\prod_j|E_{ij}|,\qquad
                   S_j=\prod_i|E_{ij}|,
   $$

   where each absolute value is implemented by `Int.natAbs`.
   From the same slope-divisibility premise it derives all three
   families

   $$
   \gcd(R_i,R_h)=1\ (i\ne h),\qquad
   \gcd(S_j,S_l)=1\ (j\ne l),\qquad
   \gcd(R_i,S_j)=|E_{ij}|.
   $$

   Diagonal edges are proved to be one from their definition.
   The proof derives coprimality for every pair of distinct edge
   positions, including diagonals; finite-product induction then
   gives same-side coprimality. For the cross gcd it extracts the
   common edge from the row and column using the actual erased
   finite products, proves that the remaining products are coprime,
   and applies the literal common-factor gcd identity. The exact
   shared-edge answer is a conclusion, not an input bound.

5. `interleaved_crt_compatibility` derives the complete three
   pairwise compatibility families for the actual residues

   $$
                       \rho_i=-aw_i,\qquad
                       \sigma_j=-(aw_j+1).
   $$

   Namely, the integer casts of $\gcd(R_i,R_h)$,
   $\gcd(S_j,S_l)$ and $\gcd(R_i,S_j)$ divide respectively
   $\rho_i-\rho_h$, $\sigma_j-\sigma_l$ and
   $\rho_i-\sigma_j$. Equal-index same-side cases have zero
   difference; distinct cases use the derived gcd one. For cross
   cases the proof expands the actual identity

   $$
                        \rho_i-\sigma_j=E_{ij}
   $$

   and uses the derived gcd $|E_{ij}|$.

Signed $a,w_i$ and zero edges are allowed by the displayed finite
statements. If a modulus is zero, the divisibility conclusions still
have their literal integer meaning; no CRT solution with zero moduli
is asserted. Empty index types and single-index arrays are included.
No new local instances are declared.

## Ordinary scope

The file does not construct the compact integer ruler, acquire the
least common multiple or the CRT multiplier, prove positivity and
distinctness of source coefficients, or solve the resulting congruence
system. In the ordinary source these steps ensure positive moduli and
the needed common-multiple condition. The least full modulus, source
gates, conic sampling, full conditional private-root law, integral
block certificate, signed exponent expansion, heights and expected
bit costs remain ordinary arguments. The existing conic formalization
was not changed or rerun. This core supplies no field-admission
probability, signature conclusion or complete factoring bound.

## Validation record

The source SHA-256 is
`32b3cf97be5df410107f289e59d4bc33763b450485fcc97b5c7b11033d2924df`.
The first cached-check session **17874** exited zero after checking
this target and the unchanged registered **275-module umbrella**.
The check used the pinned Lean 4.35.0 executable, existing package
artifacts and the existing derivative overlay, with a local `MODULES`
override containing only `InterleavedBlockCRT`. No registry was edited.

The durable log is
`/private/tmp/wimmelbilder-interleaved-block-crt-check.log`, SHA-256
`da2efa3113c8d75f50d31c9194db7acf892d2ba6e1c6c9bc90492eed77698649`.
Its five reports are:

- `interleaved_affine_bezout`, `interleaved_affine_gcd`, and
  `interleaved_offdiagonal_gcd`: `propext`, `Quot.sound`.
- `interleaved_product_gcds` and `interleaved_crt_compatibility`:
  `propext`, `Classical.choice`, `Quot.sound`.

There were no warnings or admissions. No fresh dependency build,
dependency fetch, numerical observation or experiment was performed.

After registration, umbrella-only session **96738** exited zero with
the ordered registry at **276** modules. Its log is
`/private/tmp/wimmelbilder-interleaved-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The unchanged target was not rerun.
