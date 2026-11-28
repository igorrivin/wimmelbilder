# Actual carry arithmetic for the low-slope pullback

`formalization/Wimmelbilder/LowSlopePullback.lean` proves six natural-number
statements supporting the ordinary low-slope localization argument.

`carry_product_quotient` derives the quotient decomposition directly from
Euclidean division. `odd_carry_composition` then proves, for positive $K$
and odd $c$,

$$
 \epsilon_c((ty)\bmod K)
   =\epsilon_{ct}(y)+\epsilon_t(y)\quad\text{in }\mathbb F_2,
 \qquad \epsilon_c(y)=\left\lfloor cy/K\right\rfloor\bmod2.
$$

The product $ct$ is not reduced modulo $K$: its lift phase is retained.
`low_slope_complementary_scale_carry` proves that an even positive modulus and odd
$c,y$, with $c\le2K$, give
$\epsilon_{2K-c}(y)=1+\epsilon_c(y)$ in the binary field. The proof derives
the nonzero remainder from parity, rather than assuming a supplied carry
identity. `reflected_scale_pullback` combines these results into

$$
 \epsilon_c((ty)\bmod K)
   =1+\epsilon_{2K-ct}(y)+\epsilon_t(y)
$$

when $c,t,y$ are odd and $ct<2K$. These identities hold for every odd
natural $y$; the application uses canonical odd representatives.

`modular_step_not_both_in_interval` proves that a modular step $d<K$
cannot have both endpoints in $[L,S]$ when both $d$ and $K-d$ exceed
$S-L$. `no_adjacent_mod_eight_preimages` applies it to the actual products
$ty$ and $t(y+8)$, with $L=2$ and $d=8t$. The forward and wrapped
inequalities are explicit hypotheses.

The application-specific bounds on $c,t,2K-ct$, the carry breakpoint
arrangement, its acquired finite support container, and the reduction of
atom-constant diagonal relations to directly tested source points remain
ordinary proofs. No runtime, probability, numerical observation, or
general tensor-completeness statement is part of this module.

The final pinned target and current umbrella check completed in session
`65752` with exit zero. All six main declarations report only standard
Lean axioms, with no placeholders or warnings. Two earlier target attempts
exposed tactic elaboration issues; the fixes changed no theorem statement.
No numerical observation or fresh dependency build was performed.

The first registered umbrella check (`58843`) exposed a name collision
with the existing integer theorem `complementary_scale_carry` from
`CanonicalTripleCarry.lean` in the shared namespace. The new natural-number helper was renamed to
`low_slope_complementary_scale_carry`, without changing its statement or
proof. The renamed target and registered 164-module umbrella then passed
in session `51803`, exit zero, with standard axioms only and no warnings.
