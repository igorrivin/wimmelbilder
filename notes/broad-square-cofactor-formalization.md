# Finite arithmetic for square rational cofactors

[BroadSquareCofactor.lean](../formalization/Wimmelbilder/BroadSquareCofactor.lean)
checks four arithmetic steps used by the
[broad-box point source](square-rational-cofactor-point-source.md).
It derives the finite bad-pair counts; neither those counts nor a
probability bound is supplied as a premise.

1. `broad_square_primitive_certificate` works over any commutative ring.
   From the literal value equation
   $Qa-rb=-p(\lambda l)^2$ and an acquired certificate
   $bs+(p\lambda l)t=1$, it proves

   $$
   a(-pQt^2)+b\bigl(bs^2+2s(p\lambda l)t+prt^2\bigr)=1.
   $$

   Over the integers this is an explicit certificate that $(a,b)$ is
   primitive. The source's argument names `l,z` stand for the displayed
   multiplier $\lambda$ and prime root $l$, respectively. No primality
   assumption is needed for this ring identity.
2. `broad_divisor_pairs_card` uses arbitrary finite field-residue sets
   $S,J$ and $c\ne0$. It defines the actual pairs
   $(l,j)\in S\times J$ with $l\ne0$ and $r(jl)=cl^2$, derives
   $cl=rj$, and proves projection to $j$ injective. Therefore their
   cardinality is at most $|J|$.
3. `broad_square_pairs_card` defines the actual pairs
   $(l,b)\in S\times B$ satisfying $cl^2=rb$, again with $c\ne0$.
   It proves their cardinality at most $2|B|$. Each fiber's two-root
   bound is derived by factoring $l^2-l_0^2$, then the fiber counts
   are summed. These two statements work over any field, including
   characteristic two, and allow empty finite sets.
4. `broad_square_signed_correction` works in any commutative group.
   For arbitrary integer exponents with $2e=c_1+c_2$, it proves the
   literal identity

   $$
   p_1^{c_1}p_2^{c_2}
    =\bigl(p_2^e(z_2/z_1)^{c_1}\bigr)^2
       \left(\frac{p_1z_1^2}{p_2z_2^2}\right)^{c_1}.
   $$

   In the residue unit group every displayed inverse is already legal.
   The ordinary application has $c_1,c_2\in\{1,-1\}$, but the proved
   statement is not restricted to these two values.

Passing from integer intervals shorter than the setup prime to distinct
field residues, acquiring the quotient ranges and their integer bounds,
and specializing $c=p\lambda^2$ remain ordinary steps in the source note.
The character-sum variance, prime interval populations, finite-bit
sampling law, common good-environment probability, private-root fibers,
field construction, global-unit interpretation, rank consequences and
all bit costs are not formalized in this module. The previously checked
common-value quotient is reused separately for global units.

## Validation

Final source SHA-256:

```text
6927babfa0b07eb06c4ca66116aa5862d532a60180a0fe2112aad7f7a37b31e1
```

The pinned cached checker session **98486** exited **0** after checking
the changed target and the unchanged **309-module umbrella**. Lean was
4.35.0; the pinned package and derivative-overlay artifacts were reused.
No dependency build or numerical observation was executed. The log is
warning-free and has exactly these reports:

```text
broad_square_primitive_certificate : [propext, Quot.sound]
broad_divisor_pairs_card : [propext, Classical.choice, Quot.sound]
broad_square_pairs_card : [propext, Classical.choice, Quot.sound]
broad_square_signed_correction : [propext, Quot.sound]
```

Saved successful log:

```text
/private/tmp/wimmelbilder-broad-square-cofactor-final-check.log
SHA-256 ccdf57a780631e78657f77fd694d2b0594d33366b1047243467882b024962c6b
```

Initial target checks **30970** and **10943** failed on finite-sum
elaboration, missing access to an already cached sum-order lemma, and
group exponent notation. Their logs remain at the matching `check.log`
and `revised-check.log` paths. Repairs added the cached sum-order import
and changed only proof plumbing; the four theorem statements are
unchanged. Those failed checks did not reach the umbrella. Registry
integration is separate from this target validation.

The module was then registered as number **310** in the reference
umbrella and cached checker. Umbrella-only session **47009** exited
**0**; the unchanged target was not rechecked. Its saved log is:

```text
/private/tmp/wimmelbilder-broad-square-cofactor-umbrella-check.log
SHA-256 cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef
```
