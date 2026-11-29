# Checked scope of the gcd-repair multiplier

[`GcdRepairMultiplier.lean`](../formalization/Wimmelbilder/GcdRepairMultiplier.lean)
checks five finite integer statements used by the
[deterministic repair source](interleaved-gcd-repair-source.md).
They derive the actual new divisor, its coprimality with the accumulated
multiplier, preservation of the fixed divisor bound, and growth along
a finite repair trace. No full slope-lcm divisibility is assumed.

## The five checked claims

1. `gcd_repair_slope_divisor` takes literal integer divisibilities
   $d\mid ah+1$ and $d\mid ah'+1$. It derives
   $d\mid h-h'$ using

   $$
                h(ah'+1)-h'(ah+1)=h-h'.
   $$

   The proof extracts both divisibility witnesses and constructs the
   resulting witness explicitly. It needs no positivity, nonzero,
   coprimality, or cancellation premise.

2. `gcd_repair_fresh_gcd` takes $C\mid a$ and $d\mid ah+1$
   and derives $\gcd(d,C)=1$. For any common divisor of $d$ and
   $C$, the extracted witnesses make it divide
   $(ah+1)-ah=1$. The fresh-support conclusion is not an input.

3. `gcd_repair_update_divisor` takes the same actual edge premises,
   together with $C\mid\Delta$ and $d\mid\Delta$. It derives

   $$
                              Cd\mid\Delta.
   $$

   Claim 2 supplies coprimality. The integer `gcdA` and `gcdB`
   coefficients then give an explicit product-divisibility witness
   from the two supplied divisibilities into $\Delta$. No
   factorization of $\Delta$, prime support, or product-divisibility
   conclusion is supplied as a premise.

4. `gcd_repair_doubles` proves $2C\le Cd$ from the actual integer
   inequalities $C>0$ and $d>1$. Integer discreteness supplies
   $d\ge2$; multiplying by the positive accumulator gives the result.

5. `gcd_repair_trace_bound` takes an actual finite sequence
   $C:\mathbb N\to\mathbb Z$, $C_0=1$, and, at every index
   $i<t$, an integer $d_i>1$ with
   $C_{i+1}=C_i d_i$. If $C_t\mid\Delta$ and $\Delta>0$,
   it derives

   $$
                            2^t\le C_t\le\Delta.
   $$

   Induction proves the power lower bound and positivity from the
   literal multiplication steps. The upper bound is the integer
   divisor bound. The empty trace $t=0$ is included. The terminal
   divisor hypothesis is exactly the invariant preserved by claim 3;
   it is not a claimed executable termination oracle.

The first three claims permit signed and zero integers whenever their
literal premises hold. Positivity is introduced only in the doubling
and trace bounds. All five claims concern actual arithmetic objects;
there is no separately assumed repair-success predicate, prime-factor
bound, or probability law. No new local instances are declared.

## Ordinary scope

The fixed product $\Delta$ of nonzero slope differences, its bit
length, and the observation that claim 1 makes each repair factor
divide that product remain ordinary parts of the source proof.
The finite trace theorem gives the power inequality; logarithmic
iteration counts, acquisition of the modular inverse, the adaptive
loop, its deterministic bit cost, optional public multiplier choices,
and their output heights remain ordinary algorithms and arguments.

So do the compact ruler, public conic and cross-image gates, the
complete conditional private-root law, final edgewise CRT, integral
block certificate and any subsequent polynomial or field work. The
file does not prove a source-admission probability, signature result,
or factoring bound. In particular it does not import the full
slope-divisibility premise of the earlier interleaved CRT core into
the different repair algorithm.

## Validation record

The final source SHA-256 is
`cf01ecbb7aace64393f2575ff8cc8caacb4cfcb7427c05df255d0c20cf37edd0`.
The first cached-check session **89612** exited zero after checking
this target and the unchanged registered **276-module umbrella**.
It used the pinned Lean 4.35.0 executable, existing package artifacts
and the existing derivative overlay, with a local `MODULES` override
containing only `GcdRepairMultiplier`. No registry was edited.

The durable log is
`/private/tmp/wimmelbilder-gcd-repair-multiplier-check.log`, SHA-256
`c94e06c53e2c0fe05d06887d17b9e0f7d9417d523c19fe1e6636d3cbb3019137`.
Its five reports are:

- `gcd_repair_slope_divisor`, `gcd_repair_fresh_gcd`, and
  `gcd_repair_update_divisor`: `propext`, `Quot.sound`.
- `gcd_repair_doubles` and `gcd_repair_trace_bound`:
  `propext`, `Classical.choice`, `Quot.sound`.

There were no warnings or admissions. No fresh dependency build,
dependency fetch, numerical observation or experiment was performed.

After registration, umbrella-only session **57045** exited zero with
the ordered registry at **277** modules. Its log is
`/private/tmp/wimmelbilder-gcd-repair-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The unchanged target was not rerun.
