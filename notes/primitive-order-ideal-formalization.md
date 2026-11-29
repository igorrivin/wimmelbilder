# Checked product identity for primitive quadratic-order ideals

The source is
[PrimitiveOrderIdeal.lean](../formalization/Wimmelbilder/PrimitiveOrderIdeal.lean).
It checks the finite algebraic identity underlying the extension to
[arbitrary integer inputs](quadratic-order-general-inputs.md). It does
not formalize a quadratic order, its class group, an ideal sampler, or
a complexity theorem.

Let $R$ be any commutative ring and suppose

$$
                       x^2+bx+ac=0.
$$

Represent an ideal as a submodule of the regular $R$-module. The source
defines its product literally by

$$
 I\mathbin{\star}J
   =\mathrm{span}_R\{uv:u\in I,\ v\in J\}.
$$

This is ideal multiplication for a commutative ring. Using this explicit
definition avoids a fresh ideal-theory dependency; no product-generator
formula is assumed. Put

$$
 I=\mathrm{span}_R\{a,x\},\qquad
 J=\mathrm{span}_R\{a,-b-x\}.
$$

The six reported statements check the following.

1. The actual quadratic relation gives $x(-b-x)=ac$.
2. Double span induction gives $I\star J\subseteq\mathrm{span}_R\{a\}$.
   Each of the four generator products lies in that principal ideal.
3. The product contains $a^2,ab,ac$. In particular, $ab$ is obtained by
   negating $a(-b-x)+xa$; it is not supplied as a membership premise.
4. If $ua+vb+wc=1$ in $R$, then

$$
                        I\star J=\mathrm{span}_R\{a\}.
$$

   The reverse inclusion follows from
   $u a^2+vab+wac=a$.
5. For integer $a,b,c$, the condition
   $\gcd(\gcd(a,b),c)=1$ supplies an actual three-term integer Bézout
   equation, by applying the extended-gcd identity twice.
6. Casting those integers into an arbitrary commutative ring yields the
   displayed ideal-product identity from the quadratic relation and
   integer gcd condition alone.

No integral-domain, characteristic, nonzero-$a$, maximal-order, or
invertibility assumption appears. The identity therefore also covers
zero divisors and degenerate coefficient cases. It does not assert
invertibility of $I$ in those general rings.

In the ordinary application, $R=\mathcal O_D$,
$x=(-b+\sqrt D)/2$, and $b^2-4ac=D$ for a primitive positive binary
quadratic form. Then $J=\overline I$ and $a>0$, so the identity gives
$I\overline I=a\mathcal O_D$; passing to fractional ideals gives
$I^{-1}=\overline I/a$. Constructing that order, identifying conjugation,
establishing fractional-ideal invertibility and properness, counting
ideal norms and classes, handling nonfundamental discriminants, and
proving all sampling, factor-readout and runtime claims remain ordinary.
The source does not formalize the reviewed multilevel-descent paper.

## Validation

Source SHA-256:
`4e23fb72484af02826cd798b66318814b1be7b6615a8be423a5766f043e53a22`.
The pinned cached checker ran the new target followed by the unchanged
registered 245-module umbrella. Session `5929` completed with exit code
zero. All six axiom reports contain only `propext` and `Quot.sound`,
with no warnings. The durable log is
`/private/tmp/wimmelbilder-primitive-order-ideal-check.log`.
No fresh dependency was built, no numerical observation was executed,
and this module was not registered by its author.

After registration, the 246-module umbrella alone was rechecked in
session `56782`, with exit code zero and no warnings. Its log is
`/private/tmp/wimmelbilder-primitive-order-ideal-umbrella-check.log`.
The module source was unchanged; dependencies and numerical observations
were not rebuilt or executed.
