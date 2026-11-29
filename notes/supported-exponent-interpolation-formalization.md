# Checked supported-exponent interpolation

[SupportedExponentInterpolation.lean](../formalization/Wimmelbilder/SupportedExponentInterpolation.lean)
checks the literal finite-product polynomial underlying the
[adaptive supported-exponent source](adaptive-supported-exponent-source.md).
Its values at the actual base and shifted quadratic roots are derived
from their equations and the initialized coefficient product. Neither
an interpolation certificate nor the desired values are supplied as
premises.

## Literal polynomial and six checked claims

Work in any commutative ring $R$. For a finite index set $S$, coefficients
$a_j\in R$, and $c,t\in R$, the source defines

$$
 \begin{split}
 k_c(X)&=X^2+cX-1,\\
 H_S(X)&=\prod_{j\in S}k_{c+a_j}(X),\\
 P_S(X)&=1-tH_S(X)(X+c)^{|S|-1}.
 \end{split}
$$

The exponent $|S|-1$ uses natural subtraction, hence is zero when
$S$ is empty. These are actual `Polynomial R` expressions. Finite sets index the
factors; distinct labels may carry equal coefficients, so their
multiplicities are retained.

1. `supported_root_inverse` starts with the actual equation
   $y^2+cy-1=0$ and proves $y(y+c)=1$. No field inverse or unit
   oracle is supplied.
2. `supported_shifted_quadratic_eval` derives
   $k_{c+a}(y)=ay$ at that base root by evaluating the literal
   polynomial and using the root equation.
3. `supported_other_product_eval` combines every factor and proves

   $$
                         H_S(y)=\left(\prod_{j\in S}a_j\right)y^{|S|}.
   $$

   This is the evaluation of the actual finite product, including
   the empty-product case.
4. `supported_inverse_power` proves, for $r\ge1$,

   $$
                         y^r(y+c)^{r-1}=y.
   $$

   It uses the inverse identity derived in claim 1 and literal
   natural powers, not cancellation of an unverified denominator.
5. `supported_exponent_base_eval` assumes $|S|\ge1$ and the
   initialized relation

   $$
                              c=t\prod_{j\in S}a_j.
   $$

   Claims 3 and 4 then derive the actual base value

   $$
                              P_S(y)=y^2.
   $$

6. `supported_exponent_other_eval` takes $j\in S$ and a root
   $z^2+(c+a_j)z-1=0$. That literal factor makes the finite product
   zero, and the proof derives $P_S(z)=1$. This statement does not
   need the initialized coefficient relation or a separate
   nonemptiness assumption beyond $j\in S$.

All six statements allow zero divisors and trivial rings. The
initialization does not require $t$ or any $a_j$ to be a unit, and
no distinctness, positivity, or characteristic restriction is needed
for these identities. The nonempty-set guard belongs to the base
interpolation claim, where it is needed for the specified power
cancellation. The finite source does not identify different roots or
discard repeated coefficient labels.

## Ordinary source application and limits

In the ordinary construction, $S$ contains the other $s-1$ slots,
$c=C_1$, $a_j=C_j-C_1$, and $t$ is the acquired integer quotient
$C_1/\prod_{j>1}a_j$. Applying the finite statements in a ring
containing the relevant quadratic root gives the supported values
$(y_1^2,1,\ldots,1)$. Integer coefficient lifting and the usual
compatibility of coefficient maps with evaluation establish that
application; the core itself is stated directly over an arbitrary
commutative coefficient ring.

The literal polynomial is unreduced. Its ordinary degree bound is
at most $3s-4$ when $s\ge2$. Monic reduction of the inverse-power
factor modulo the base quadratic gives the smaller polynomial used
in the source note; alternatively reduction modulo the full product
keeps every root value and gives degree below $2s$. These division
and degree claims remain ordinary. The cached polynomial-division
dependency was unavailable, so no dependency was fetched or rebuilt
to add a remainder theorem.

The finite source does not acquire the square images, the private
roots, positive distinct lifts, CRT coefficients, or any modular
inverse. It also does not prove the raw source law, expected work,
signed common-shift algorithm, zero-helper correction, full
period-one classification, signature restrictions, or field admission.
Those are ordinary arguments. No unit rank, uniform distribution,
or complete factoring bound is asserted by the six checked claims.

## Validation

Source SHA-256:
`2eb83236a1ab3174fdea3b84f238733d11f2008ceeefcc31d309caee413d396e`.

The first cached check, session **70436**, exited **0**, checking this
target followed by the unchanged registered **268-module umbrella**.
All six saved `#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`. The root-derived inverse and
specific power cancellation use only `propext`.

There are no warnings or admissions. No local instance was introduced,
no dependency was fetched or rebuilt, no numerical observation was
executed, and no shared registry was edited for this check.

Durable log:
`/private/tmp/wimmelbilder-supported-exponent-interpolation-check.log`,
SHA-256
`abc42442a89649ef9b65e5be771492a55a09046202a1de44f7debdfbdc8bc149`.
This check precedes registration of the new module.

After registration as module **269**, session **83801** checked the
updated umbrella and exited **0**. The unchanged target was not rerun.
The registered-umbrella log is
`/private/tmp/wimmelbilder-supported-exponent-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
This final check also fetched no dependency and ran no numerical observation.
