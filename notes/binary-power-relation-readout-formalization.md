# Checked scope of binary-power relation readout

[`BinaryPowerRelationReadout.lean`](../formalization/Wimmelbilder/BinaryPowerRelationReadout.lean)
checks the actual finite group operations behind the
[cyclic two-power readout](two-primary-relation-readout.md).
Its binary recovery is a defined recursive computation, with a
correctness theorem for its literal returned value. Cyclic membership
or a desired discrete logarithm is not supplied as a premise.

## The five checked claims

All claims work in an arbitrary commutative group $G$. In particular,
they do not assume a field or classify finite groups.

1. `binary_power_relation_reduction` derives

   $$
           (w^{2j+1})^{2^r}=1
                 \quad\hbox{from}\quad w^{2^r(2j+1)}=1.
   $$

   The input is the literal power relation. Acquisition of the
   integer relation and decomposition of its coefficient gcd remain
   ordinary.

2. `binaryPowerOddSquareFiberEquiv` constructs the full equivalence

   $$
       \{x:x^2=w\}\ \simeq\ \{y:y^2=w^{2j+1}\}.
   $$

   Its forward map is $x\mapsto x^{2j+1}$ and its inverse is
   $y\mapsto y/w^j$. Both square equations and both inverse
   identities are proved. Neither a chosen initial root nor a
   nonempty fiber is assumed; empty fibers are handled as well.

3. `binary_power_recover_correct` verifies the actual function
   `binaryPowerRecover τ m g x`. Given

   $$
                      g^{2^m}=\tau,\qquad x^{2^{m+1}}=1,
   $$

   the returned value has one of two types of certified meaning:

   - a nonnegative integer $d<2^{m+1}$ with $x=g^d$; or
   - an actual element $u$ with $u^2=1$, $u\ne1$ and
     $u\ne\tau$.

   The function uses decidable equality. At level $m+1$, it tests
   the actual residual power $x^{2^{m+1}}$. A value different
   from both one and $\tau$ is returned immediately. Otherwise
   it recursively processes $x$ or $x/g$ with generator $g^2$,
   and reconstructs the exponent as $2d$ or $2d+1$. The base
   case tests $x$ itself. Thus every returned obstruction comes
   from an actual residual power along this recursion.

   Induction derives the order-halving equations, exponent bound
   and final equality. The theorem even permits an arbitrary
   marker $\tau$; separate assumptions $\tau^2=1$ and
   $\tau\ne1$ are unnecessary for its stated conclusion.
   The ordinary application uses $\tau=-1$.

4. `binary_power_square_root_upgrade` takes the actual equations
   $z^2=x$, $x^{2^a}=\tau$ and $\tau^2=1$, and derives

   $$
                      z^{2^{a+1}}=\tau,\qquad
                      z^{2^{a+2}}=1.
   $$

   These are literal power identities. Exact component orders and
   their balance are not formal conclusions of this claim.

5. `binary_power_known_root_comparison` takes the acquired equality
   $x=(g^2)^d$ and a literal root equation $z^2=x$. It derives
   $(g^d)^2=x$ and $(z/g^d)^2=1$. It does not assert that the
   last involution is nontrivial.

## Ordinary scope and application indices

For a retained generator $\gamma$ of balanced order $2^b$ with
$b\ge2$, claim 3 applies to $g=\gamma^2$ and $m=b-2$.
The application case $b=1$ has target one and known root one; it
is handled separately in the ordinary algorithm. The finite
theorem's own base $m=0$ is proved, not omitted.

The following remain ordinary: recognizing the actual two-power
order, interpreting the marker $-1$ in both prime fields, obtaining
a proper gcd from a nontrivial involution, the bound on the number
of generator upgrades, and modular implementation costs. The
recursive function is not a claim of a general discrete-logarithm
algorithm.

The complete conditional private-root law, primitive monomial
pushforward, one-half comparison probability, adaptive stopping
bound of $n+2$ calls, and all expected bit-cost statements also
remain ordinary. Claim 2 provides a concrete fiber bijection used
in that argument, without supplying a probability formalization.
The module does not acquire algebraic models, relation lattices,
specialization maps, helpers or a useful source-admission rate.

## Validation record

Final source SHA-256:
`c279879b7dfd1286c01e649e754f09dd5e440715a5efbf07dc7e1d36fdb76fac`.

Initial cached session **14504** exited one. The proof needed the
cached group lemma name `div_self'` and targeted power rewrites;
the cached conditional rewrite names also required updating to
avoid deprecation warnings. Its log is
`/private/tmp/wimmelbilder-binary-power-relation-readout-check.log`,
SHA-256
`9c8f7e274d642642dfabe40e1ad3156943039d737928fdf404443d5736387081`.
These repairs changed no mathematical statement.

Session **87215** then exited zero after checking the target and
unchanged registered **280-module umbrella**, but reported two
unused hypotheses in the recovery theorem. Its source was
`53b3a8f9b730f75a51de39bd5b17da6cc126d2e6f334f12a9990a9247c037798`;
its log is
`/private/tmp/wimmelbilder-binary-power-relation-readout-final-check.log`,
SHA-256
`0bd42d2351bd16a485e641211acd51b82ab04a82c12e6914944eda33a2c475c0`.

Removing the unnecessary marker assumptions strengthened that
theorem. Final cached session **64892** exited zero after checking
the changed target and the same unchanged registered **280-module
umbrella**. It used the pinned Lean 4.35.0 executable, existing
package artifacts, the derivative overlay, and a local `MODULES`
override containing only `BinaryPowerRelationReadout`. Its log is
`/private/tmp/wimmelbilder-binary-power-relation-readout-sealed-check.log`,
SHA-256
`83954f01e7f4c95594eb14599d36729e5f713ab2613d99deb09ab9a474c1261c`.

The relation reduction, fiber equivalence and known-root comparison
report `propext` only. The recursive correctness and upgrade claims
report `propext` and `Quot.sound`. The final log has no warnings
or admissions. No new local instances, registry edits, dependency
fetches, fresh dependency builds, numerical observations or
experiments were used. The unchanged successful target was not rerun.

After registration, umbrella-only session **21306** exited zero with
the ordered registry at **281** modules. Its log is
`/private/tmp/wimmelbilder-binary-power-relation-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The unchanged target was not rerun.
