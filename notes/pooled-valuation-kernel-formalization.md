# Checked compression of pooled valuation equations

The source is
[PooledValuationKernel.lean](../formalization/Wimmelbilder/PooledValuationKernel.lean).
It proves exact integer-kernel preservation for the explicit valuation
matrices used in the [pooled construction](pooled-ideal-valuation-kernel.md).
It does not construct prime ideals or acquire an integer-kernel basis.

Let $A$ be a finite column set, $L$ an arbitrary label type, and
$V:L\times A\to\mathbb Z$ an actual array. The source defines its
action by the finite sum

$$
                      (Vu)_\ell=\sum_{a\in A}V_{\ell a}u_a.
$$

A private label for column $a$ has $V_{\ell a}\ne0$ and
$V_{\ell b}=0$ for every $b\ne a$. The first two statements derive
$(Vu)_\ell=V_{\ell a}u_a$ and its vanishing equivalence with $u_a=0$.
Cancellation uses the integers' absence of zero divisors; no division
by an unknown valuation is performed.

For finite retained labels $K$ and opaque columns $O$, the explicit
hypotheses are:

* Each $a\in O$ has a private label outside $K$.
* Every label outside $K$ has zero entries on columns outside $O$.

The source derives, for every integer coefficient vector,

$$
 Vu=0
 \quad\Longleftrightarrow\quad
 \bigl((Vu)_\ell=0\text{ for every }\ell\in K\bigr)
 \ \text{and}\ \bigl(u_a=0\text{ for every }a\in O\bigr).
$$

It then defines the compressed matrix literally: its row type is the
disjoint union of retained labels and opaque columns; retained rows
equal $V_\ell$, while the row for $a\in O$ is the unit-coordinate
row at $a$. Two statements establish its equations and exact kernel
equality. The opaque row is not asserted to equal an unidentified
prime valuation.

For a saved exponent matrix $C$, the next two statements expand the
actual finite sums and show that multiplying both valuation matrices
by $C$ preserves the same integer kernel. This includes repeated
physical occurrences through their recorded combined exponents.

The eighth statement gives the direct form needed for a coprime ideal
basis. Let $W_{\ell b}$ be the actual valuation array of finitely many
bases, each having a private nonzero label, and let $E_{ba}$ be their
recorded integer exponent matrix. Then the source proves

$$
 \left(\forall\ell,\quad
   \sum_a\left(\sum_bW_{\ell b}E_{ba}\right)u_a=0\right)
 \quad\Longleftrightarrow\quad
 \left(\forall b,\quad\sum_aE_{ba}u_a=0\right).
$$

Thus $\ker_{\mathbb Z}(WE)=\ker_{\mathbb Z}(E)$ follows from the
private-label properties and actual matrix multiplication; it is not
a supplied hypothesis. For pairwise coprime nonunit ideals, disjoint
prime-ideal supports provide these private labels. Establishing that
arithmetic application remains ordinary. The statement also follows
conceptually from the earlier compression with no retained labels and
every basis column opaque.

There are eight reported statements: private-label evaluation, its
zero equivalence, the retained/opaque characterization, the explicit
compressed equations, compressed-kernel equality, row expansion,
compressed row-kernel equality, and private-basis kernel equality.
The label type need not be finite; no sum over all prime ideals occurs.

The determinant-divisibility argument, support saturation, existence
of proof-only prime labels, coprime ideal refinement, colon and lattice
computations, integer-kernel acquisition, rank and parity consequences,
fresh-root law, and bit complexity are not Lean claims here. In
particular, the source proves neither a positive rank drift nor a
factoring-time improvement.

## Validation

Source SHA-256:
`f46e025c499e3a7ba15d6903e2048e6acf998fd3697f0817ef65aa05d893d1e9`.
The pinned cached checker ran this target followed by the unchanged
registered 247-module umbrella. Session `34597` completed with exit
code zero. All eight axiom reports contain only `propext`,
`Classical.choice`, and `Quot.sound`, with no warnings. The durable log
is `/private/tmp/wimmelbilder-pooled-valuation-kernel-final-check.log`.
No fresh dependency was built or numerical observation executed.
The author did not change the registry or umbrella.

The integration check subsequently imported this exact source in the
registered 248-module umbrella. Session `20372` completed with exit
code zero; its log is
`/private/tmp/wimmelbilder-pooled-valuation-kernel-umbrella-check.log`.
It used the already checked module artifacts and reran only the changed
umbrella. No numerical observation or fresh dependency build ran.
