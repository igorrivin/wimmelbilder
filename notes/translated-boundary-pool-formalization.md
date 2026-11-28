# Checked quotient transport for translated boundary pools

`formalization/Wimmelbilder/TranslatedBoundaryPool.lean` proves five
natural-number statements supporting the ordinary
[translation-period argument](boundary-pool-translation-period.md).
It leaves the earlier checked `BoundaryCarryPool` source unchanged.

The first statement is the actual quotient identity

$$
 \left\lfloor\frac{c\,((x+jK)/d)}K\right\rfloor
   =\left\lfloor\frac{\lfloor cx/K\rfloor+cj}{d}\right\rfloor,
$$

under $K>0$ and the explicit divisibility $d\mid x+jK$. The inner
integer division is therefore exact. `divisible_lift_canonical` further
proves that, for $d>0$, $x<K$ and $j<d$, this quotient is below $K$
and multiplying it by $d$ gives $x$ modulo $K$. Acquiring $j$ and
identifying it with the inverse action for odd $d$ at a dyadic modulus
are ordinary operations, not additional claims of this theorem.

The shift theorem retains a common supplied $j$ for $x$ and $y$. If
$d\mid L$ and $\lfloor cy/K\rfloor=\lfloor cx/K\rfloor+2L$,
then their translated quotients differ by exactly $2(L/d)$. The next
theorem concludes equality of their parity. Positivity of $d$ and both
divisibility conditions are explicit; a translation is not silently
replaced by an incoherent canonical quotient.

Finally `boundary_pool_quotient_band` proves the actual quotient $q$
for an admissible boundary scale whenever
$qa\le x$ and $2x\le(q+1)r$. This generalizes the earlier checked
quotient-two/three bands and applies at $q=2L$ and $q=2L+1$.

The existence of suitable outside points, the residue match modulo
$8L$, the least-common-multiple catalogue, coherent inverse phases,
seed stability, function-span obstruction and resulting algorithmic
policy scope remain ordinary proofs. No random sample, numerical
control, localization algorithm or acquisition-cost law is formalized
by this module. Registration is managed separately by the parent.

The final pinned target and then-current umbrella check passed in session
73894 with exit status zero. All five declarations reported only standard
axioms (`propext`, `Classical.choice`, `Quot.sound` as needed), with no
warnings. The earlier check in session 68511 also passed; its single
unused simplifier argument was removed before the final check, without
changing a statement. No fresh dependency build or numerical observation
was executed. After registration, the 161-module umbrella passed session
72588 with exit zero; only the umbrella was re-elaborated against the
already checked cached proof objects.
