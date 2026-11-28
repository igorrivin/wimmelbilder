# The checked integer kernel behind sparse boundary alignment

[IntegerMixedDifference.lean](../formalization/Wimmelbilder/IntegerMixedDifference.lean)
checks the finite kernel argument used in
[boundary-collision-alignment.md](boundary-collision-alignment.md). It proves
that a zero-sum integer function with the stated vanishing mixed difference
is identically zero. The permutations' transitivity is an explicit
hypothesis; cyclic arithmetic, sparse-boundary construction and collision
partition acquisition remain ordinary proofs.

Let $X$ be a finite nonempty type, let $s,t:X\to X$ be permutations, and
suppose each has one orbit: for every $x,y$ there is a natural $n$ such
that $s^n(x)=y$, and likewise for $t$. Let $f:X\to\mathbb Z$ satisfy

$$
 f(t(s(x)))-f(s(x))=f(t(x))-f(x)\qquad(x\in X).
$$

Put $d(x)=f(t(x))-f(x)$. The hypothesis says $d(s(x))=d(x)$, so
transitivity of $s$ makes $d$ constant. Because $t$ is a permutation,

$$
 \sum_x d(x)=\sum_x f(t(x))-\sum_x f(x)=0.
$$

The cardinality $|X|$ is positive. Hence its product with this integer
constant can vanish only when the constant is zero. Now $f(t(x))=f(x)$;
transitivity of $t$ makes $f$ constant. If additionally $\sum_x f(x)=0$,
the same integer cancellation gives $f(x)=0$ everywhere.

Commutation of $s$ and $t$ is not required for this supplied ordering of
the mixed-difference equation. The cyclic application does have commuting
shifts. For $X=\mathbb Z/P\mathbb Z$, shifts by one and by a unit $c$
both have one orbit. With the coefficient convention for multiplication by
$X$, the shifts may be written with negative steps instead; they are still
transitive permutations. Applying the theorem to the coefficient vector
of

$$
 D=B(X)-X^uA(X^c)
$$

proves the sufficiency of
$(1-X)(1-X^c)D=0$ together with equal mask cardinalities. Here the
coefficient sum of $D$ is zero because the affine index map is a
permutation and $|A|=|B|$. These identifications are the ordinary bridge
to the checked finite theorem, not additional Lean declarations.

The use of integers is essential. Over $\mathbb F_2$, on a four-cycle the
function $f(j)=j\bmod2$ has zero sum and constant first difference one.
Its second difference vanishes although $f$ does not. The new module does
not silently replace integer boundary cancellation by parity cancellation.

The four reported declarations are:

* `single_orbit_invariant_constant`, proved by induction along the
  explicitly supplied orbit;
* `finite_integer_constant_zero_of_sum`, using nonzero cardinality and
  multiplication cancellation in $\mathbb Z$;
* `integer_mixed_difference_kernel_constant`, combining orbit invariance
  with permutation-invariance of the finite sum;
* `integer_mixed_difference_zero_sum_kernel`, the final zero-function
  conclusion with the supplied zero sum.

Applicable ancestor and formalization `AGENTS.md` paths were checked; none
were present. The target and the registered umbrella, now 119 modules,
passed the pinned cached checker with exit zero on the first run. All four
axiom reports use only `propext`, `Classical.choice`, and `Quot.sound`; the
orbit-induction helper needs no choice. No numerical observation or fresh
dependency build was performed.

No sparse polynomial representation, modular collision equation, trie,
rank/unrank procedure, probability law or algorithmic cost is formalized
by this module. The full deterministic polynomial alignment acquisition
claim is the separate ordinary proof linked above. The theorem supplies
its integer-kernel step rather than assuming that step as an annotation.
