# Checked dyadic divisor and root capacities

The source is [DyadicRootCapacity.lean](../formalization/Wimmelbilder/DyadicRootCapacity.lean).
It checks two finite arithmetic bounds used in the nonunit-denominator
repair of [Thin-window sampling with factored Farey drawers](thin-window-factored-drawers.md).
It does not formalize the sampler or its cost.

The three reported statements are as follows.

1. Let $K$ be a commutative ring without zero divisors and $L$ a monoid.
   If $x,z\in K\times L$ satisfy $x^2=z^2=w$ and $x_2=z_2$, then
   $x=z$ or $x=(-z_1,z_2)$. The proof projects the actual square equality
   to its first coordinate and derives the two signs. A two-root bound
   is not supplied as a premise.
2. For finite $K,L$, the actual filtered set

$$
 \{x\in K\times L:x^2=w,\ x_2=y\}
$$

   has cardinality at most two. If nonempty, the proof chooses one root
   and includes the full fiber in its explicitly derived two-sign set.
   Empty fibers and coinciding signs are covered; no odd-characteristic
   hypothesis is required.
3. For natural $T>0$ and any natural $d$, the source defines the literal
   filtered block

$$
 S_{T,d}=\{t\in[T,2T):d\mid t\}
$$

   and proves the stronger bound

$$
                    d\,|S_{T,d}|\le2T.
$$

   It embeds that block in the positive multiples in $(0,2T]$, whose
   exact cardinality is $\lfloor2T/d\rfloor$, and multiplies the count
   back by $d$. Thus the ordinary capacity bound by $3T$ follows as
   well. The formal statement also allows $d=0$: zero is the only
   natural multiple of zero, and lies outside the positive block.

In the ordinary application, the two coordinates are the two prime-field
components of a root modulo the semiprime. Fixing the component at the
other prime leaves at most two possible roots. The CRT identification,
the derivation that a nonunit Farey denominator fixes that component,
and the prime-power root counts remain ordinary. The natural block
corresponds to a positive, full dyadic block of the signed line index;
the signed central block and its exclusion of zero also remain ordinary.

No theorem here supplies or assumes a root enumerator, a complete
proposal capacity, or a probability bound. Factored integer generation,
the raw ordered-pair correction, AP interval counting and unranking,
Farey coverage, the virtual nonunit-branch coupling, the lower bound on
the root population, all sampling laws and all bit costs are outside this
module. These finite sets serve as counting objects, not as claimed
polynomial-time enumerations.

## Validation

Source SHA-256:
`b73161d6efe1f64e1055de7d38b59b6943e41c2d84ca167cc18a7cfb54b5acbe`.
The pinned cached checker ran this target followed by the unchanged
registered 243-module umbrella; session `51169` completed with exit code
zero. The target produced three axiom reports, using only subsets of
`propext`, `Classical.choice`, and `Quot.sound`, with no warnings.
The durable log is `/private/tmp/wimmelbilder-dyadic-root-capacity-check.log`.
No fresh dependency was built and no numerical observation was executed.

After registration, the 244-module umbrella alone was checked in session
`94418`, with exit code zero. Its log is
`/private/tmp/wimmelbilder-dyadic-root-capacity-umbrella-check.log`.
Unchanged module targets were not rebuilt.
