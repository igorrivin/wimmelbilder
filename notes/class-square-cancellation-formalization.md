# Checked cancellation for the actual squaring map

The source is [ClassSquareCancellation.lean](../formalization/Wimmelbilder/ClassSquareCancellation.lean).
It checks the finite abelian-group counting step used by
[the raw ideal-class source](raw-ideal-class-source.md) and
[the split-bin density argument](split-bin-multiplier-density.md).
It does not formalize an ideal-class algorithm or a runtime theorem.

Let $G$ be a finite commutative group, let $s(x)=x^2$ be the actual
squaring homomorphism, and put $K=\ker s$. The six reported statements
are as follows.

1. If $r^2=y$, the literal fiber $\{x:x^2=y\}$ has cardinality
   $|K|$. The proof constructs the equivalence $x\mapsto x/r$, with
   inverse $k\mapsto kr$; a constant-fiber premise is not supplied.
2. For any finite set $S$ of actual squares,

$$
                         |s^{-1}(S)|=|K|\,|S|.
$$

   This follows by summing the actual disjoint fibers.
3. The literal quotient by the image of squaring satisfies

$$
                         |G/s(G)|=|K|.
$$

   The proof uses the first isomorphism theorem and finite subgroup
   cardinal identities. Neither side is an algorithmic input.
4. For any finite label type $W$ and map $v:W\to G$, define the actual
   retained pair set

$$
 P=\{(u,w)\in W^2:[v(u)]=[v(w)]\text{ in }G/s(G)\}.
$$

   Finite Cauchy counting over the quotient proves $|W|^2\le|K|\,|P|$.
   Labels may repeat; their multiplicities are retained.
5. Every product in the actual image

$$
                       S=\{v(u)v(w):(u,w)\in P\}
$$

   is a square. This is derived from equality in the square quotient,
   whose elements have square one.
6. If each literal product fiber in $P$ has cardinality at most a
   supplied natural bound $B$, then

$$
                          |W|^2\le B\,|s^{-1}(S)|.
$$

   The proof combines the preceding identities with $|P|\le B|S|$.
   The factor $|K|$ cancels without division, so empty label sets and
   zero bounds require no exceptional branches.

In the ordinary application, $G$ is an imaginary quadratic ideal-class
group and $B=2^J$ comes from separated prime bins together with the
small-norm ideal-to-class injection. That literal product-fiber bound
remains an explicit premise here. This module does not identify an
arithmetic class group, construct or count ideals, prove the small-norm
injection, acquire split primes or multipliers, or bound an ideal-source
probability. Its finite sets and quotient are counting objects, not
claimed efficient enumerations. The signed exponent correction, the
ambiguous-class factor readout, conditional sampling law, relation
collection, linear algebra and all bit costs remain ordinary.

## Validation

Source SHA-256:
`18a433275eb4a33bf308d952bc94f996b6d73a4852e0d1836defaa549d52af74`.
The pinned cached checker ran this target followed by the unchanged
registered 244-module umbrella; session `56790` completed with exit code
zero. All six axiom reports contain only `propext`, `Classical.choice`,
and `Quot.sound`, with no warnings. The durable log is
`/private/tmp/wimmelbilder-class-square-cancellation-check.log`.
No fresh dependency was built and no numerical observation was executed.

After registration, the 245-module umbrella alone was checked in session
`28497`, with exit code zero. The log is
`/private/tmp/wimmelbilder-class-square-cancellation-umbrella-check.log`.
Unchanged module targets were not rebuilt.
