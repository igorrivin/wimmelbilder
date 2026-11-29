# Checked odd-power quadratic norm arithmetic

[OddPowerQuadraticNorm.lean](../formalization/Wimmelbilder/OddPowerQuadraticNorm.lean)
checks the actual generator identities and denominator-clearing
arithmetic used by the ordinary
[odd-power norm search](odd-power-quadratic-norm-search.md).
It does not formalize the unit-generator algorithm or its costs.

The source defines the literal norm expression

$$
                  N_{p,t}(a,b)=a^2+ptab-pb^2.
$$

The seven reported statements have the following scope.

1. `ramified_norm_model` identifies this expression with the existing
   two-coordinate norm for the relation $\beta^2-pt\beta-p=0$.
2. `ramified_generator_norms` computes the actual norms of the two
   initialized coordinate vectors: $N_{p,t}(0,1)=-p$ and
   $N_{p,t}(1,t)=1$.
3. `odd_power_initialized_generator` takes the literal equation
   $\beta^2=p^{j+1}\beta+p$, defines $\alpha=1+p^j\beta$, and
   derives all three identities

   $$
   \alpha^2-(p^{2j+1}+2)\alpha+1=0,
   $$

   $$
   \alpha(1+p^{2j+1}-p^j\beta)=1,
   \qquad (\alpha-1)^2=p^{2j+1}\alpha.
   $$

   The inverse is an explicit ring expression, rather than a supplied
   invertibility premise.
4. `ramified_norm_scale` proves the actual homogeneity identity
   $N_{p,t}(za,zb)=z^2N_{p,t}(a,b)$.
5. `ramified_norm_square_dvd_coordinates` proves, for a natural prime
   $p$ and integers $t,a,b$,

   $$
                p^2\mid N_{p,t}(a,b)
                \quad\Longrightarrow\quad p\mid a\text{ and }p\mid b.
   $$

   Reduction of the displayed norm first gives $p\mid a^2$ and
   hence $p\mid a$. After writing $a=pa_0$, exact cancellation of
   one factor of $p$ yields $p\mid b^2$ and hence $p\mid b$.
   No valuation bound or coordinate-divisibility conclusion is assumed.
6. `ramified_norm_power_dvd_coordinates` iterates that operation using
   the proved homogeneity identity. For every natural $r$ it derives

   $$
               p^{2r}\mid N_{p,t}(a,b)
               \quad\Longrightarrow\quad p^r\mid a\text{ and }p^r\mid b.
   $$

7. `ramified_norm_denominator_coordinates` applies the induction to
   an actual numerator equation
   $N_{p,t}(a,b)=u p^{2r}$ and returns integers $a_0,b_0$ with
   $a=p^ra_0$, $b=p^rb_0$. The integer $u$ is arbitrary; the norm-one
   application uses $u=1$ or $-1$.

The four ring statements hold in arbitrary commutative rings, including
rings with zero divisors. The divisibility statements use a natural
prime and integer coordinates, and include $r=0$, negative coordinates,
and the zero coordinate vector. Their arithmetic does not require the
prime to be odd; the ordinary algorithm has its own odd-prime and
positive-exponent hypotheses. No local instances are introduced.

The passage from these integer numerator statements to localization
of a quadratic order remains ordinary mathematics, as do
irreducibility, field embeddings, the exact positive unit generator,
characteristic-zero polynomial factorization, sign tests, height
bounds, norm-direction enumeration, scaled interpolation and all
modular target recovery. No maximal-order, unit-basis, sampling,
probability, signature, global-family existence or runtime theorem is
asserted by this module.

## Validation

Source SHA-256:
`9fdee994fdcbbc9552d5f1ba1acc83fe83efff43852c9b05781ff25a711150c6`.
Cached check session **88618** exited **0**, checking the changed target
and then the unchanged registered **260-module umbrella**. The seven
saved `#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`; there were no warnings or
admissions. No dependencies were built or fetched and no numerical
observation was executed. An earlier draft check exposed explicit
natural-to-integer cast omissions, corrected before this successful
check.

The durable log is
`/private/tmp/wimmelbilder-odd-power-quadratic-norm-check.log`, SHA-256
`c0051219a1f8fffe1e5274fc4ca7eb876357d7774f33a549047c99e46bb8df6a`.
This validation predates registration of the new module in the shared
umbrella.

After registration as module **261**, the updated umbrella alone was
checked in session **73510**, exit **0**. The already checked target
source was unchanged. Its log is
`/private/tmp/wimmelbilder-odd-power-registered-umbrella-check.log`,
SHA-256 `cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
