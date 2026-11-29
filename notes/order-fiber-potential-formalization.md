# Lean scope for the order-fiber failure potential

[OrderFiberPotential.lean](../formalization/Wimmelbilder/OrderFiberPotential.lean)
checks the actual four-sign arithmetic in the
[order-fiber square reader](order-fiber-square-readout.md).
It uses natural-number dimensions and the literal rule

$$
 f_a(x,y)=
 \begin{cases}
 0,&x\ne y,\\
 a,&x=y=0,\\
 x,&x=y>0.
 \end{cases}
$$

Thus a factor-producing unequal pair contributes zero. A candidate
whose two dimensions are zero retains the old dimension $a$;
it is not incorrectly counted as either success or progress.

The module defines the four-outcome sum

$$
 S(a,b,c)=f_a(b,c)+f_a(b,a-c)
          +f_a(a-b,c)+f_a(a-b,a-c)
$$

and its rational normalization $S(a,b,c)/4$.
Three exported statements are checked:

1. `order_fiber_failure_bounds` derives $f_a(x,y)\le a$ when
   $a>0$ and $x\le a$, proves $f_a(x,y)=0$ exactly when $x\ne y$,
   and proves $f_a(x,y)\ge1$ on a matched branch.
2. `order_fiber_four_potential_bound` derives
   $S(a,b,c)\le2a$ from $b,c\le a$, by actual cases on the
   displayed rule. The natural subtractions therefore represent
   genuine complementary dimensions. The result also holds for
   $a=0$, although an active arithmetic state has $a>0$.
3. `order_fiber_failure_mean_bound` derives the rational inequality
   $S(a,b,c)/4\le a/2$ from that natural-number bound.

The finite claims do not supply the split counts, assume their desired
sum bound, or assign a probability law. The interpretation as a
conditional mean uses the ordinary proof that the next two unspent
private signs are independent fair bits. Acquisition of the generated
order, integer normal forms, quotient indices, factor exits, residue-ring
decomposition, conditioning on the past, finite or infinite iteration,
the $a_0/2^k$ failure bound and all bit costs remain ordinary.

The first cached check, session 41844, passed this new target and the
unchanged 295-module umbrella with exit zero, with no warnings or
admissions. The first and third exported reports contain
`propext`, `Classical.choice`, and `Quot.sound`. The second report
contains only `propext` and `Quot.sound`.

Source SHA-256:
`89f9ea88e68aeeab0961228e1dcecc44eec1f825fcc3e2d3981ecfee2f501c6c`.

The saved log is
`/private/tmp/wimmelbilder-order-fiber-potential-check.log`,
SHA-256
`fc17da0372e2f9200ca1a485039fe125382fdaaadc1351724a99a5be0721eebb`.

The check used pinned Lean 4.35.0, the existing pinned package artifacts
and the existing derivative overlay. The module imports only the
already checked finite rational-cost support and cached arithmetic
tactics. No numerical observation, dependency download or fresh
dependency build was performed. No registry or shared document was
edited by this task.
