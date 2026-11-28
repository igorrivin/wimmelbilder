# A sparse dependency test for global atom transports

This is a proposed $W=0$ implementation of the exact menu in
[the global transported-prefix compiler](global-transported-prefix-intersection.md).
It uses the original valued rows, whole atom-rectangle transport
differences, and global symmetry/root rows. It acquires no gate Gram
table. The new structure is an exact labelled Gram presentation, a
no-new-gain theorem for independent translated copies, and a deterministic
method to acquire all pairwise copy intersections.

No numerical experiment, implementation, or useful-gain probability is
asserted. A complete small-domain oracle can be unsampled. At wide widths,
certified pairwise dependencies give an unconditional partial-menu test;
a joint fingerprint can supply the complete dependency space on its
declared faithfulness event. These are distinct guarantees.

The actual bilinear descent and finite dependency-generator criterion are
checked in [LabelledGramDescent](labelled-gram-descent-formalization.md).
The prescribed arithmetic values, independent-copy extension, graph
acquisition, elimination and cost statements below remain ordinary.

## 1. Labels and the actual original atoms

Fix a distinct odd semiprime $N$, $K=2^n>N$, and the actual reached
source/target atom partitions of the fixed-width prefix schedule. Retain
all target cuts, including those induced by empty cofactor windows.
Discard empty odd atoms after preserving their zero provenance. The
nonempty source atoms lie below the target atoms, so their indicators
and the target-atom indicators form a disjoint-support basis
$f_1,\ldots,f_r$ of an original space $U_0$.

The diagonal obligations $D_i$, the count-one annular promise $P$, and
the certified range-zero rows have actual coefficient matrices in this
basis. A cofactor window is represented by its exact union of target
atoms. Every current upper-child target is its diagonal sum modulo the
already certified zero rows. Keep the original values and every term.

Let $\mathcal A$ be the distinct canonical unit scales, including one and
closed under inversion. The endpoint-exchange recipe supplies such a
set with $m=O(t^2)$ labels; it does not supply a gain theorem. Set

$$
 g_{a,i}=T_af_i,\qquad
 E=\mathbb F_2^{\mathcal A\times\{1,\ldots,r\}},\qquad
 \phi(e_{a,i})=g_{a,i},\qquad U=\mathrm{im}\,\phi.
$$

There are $J=mr$ labels. Keep them even when actual functions coincide;
the dependency space $\mathcal K=\ker\phi$ records those coincidences
and all other functional relations. Labels with $a=1$ are the original
base copy. Distinct scale labels do not imply independent copies.

## 2. The exact free Gram presentation

Use a symmetric matrix $B$ on the $J$ labels as the unknown bilinear
functional. Acquire the actual root diagonals

$$
 r_{a,i}=\sum_{x^2=N\bmod K}g_{a,i}(x),\qquad
                         B_{(a,i),(a,i)}=r_{a,i}.
$$

There are at most four root points, shared by all labels. No new root
problem is required for every label.

For a basis $k$ of $\mathcal K$ and every label $e_\ell$, impose

$$
                              B(k,e_\ell)=0.
$$

These equations are necessary and sufficient for $B$ to descend to a
bilinear form on the actual function space $U$: bilinearity extends
annihilation to all of $\mathcal K\times E$, symmetry supplies the
other slot, and changing either preimage changes the value by zero.
The descended form is unique. Conversely every symmetric bilinear form
on $U$ pulls back this way.

After eliminating the known diagonal variables, a dependency equation
has right-hand side $k_\ell r_\ell$. Its complete tensor still has value
zero. This diagonal correction must not be lost by calling all reduced
dependency equations homogeneous.

For every declared original atom pair $(i,j)$ and scale $a$, impose

$$
              B_{(1,i),(1,j)}+B_{(a,i),(a^{-1},j)}=0.
$$

This is the whole difference $f_i\otimes f_j+\rho_a(f_i\otimes f_j)$;
neither individual value needs to be known. The named recipe needs all
source/target atom pairs. One may explicitly enlarge it to all base
pairs, but must record that enrichment. Add the original promise and
range-zero equations with their correct values.

This free presentation is equivalent to the dense actual-coordinate
test for the same menu when the **full** $\mathcal K$ is used. Feature
dependencies impose exactly zero function tensors, symmetry and root
diagonals impose exactly the adjoined symmetric-row menu, and the
remaining equations are the declared valued rows. Formal bilinear
solutions need not themselves be inverse kernels or arithmetically
realizable: they are the dual witnesses for this finite linear menu.

The initial transport equations have at most two matrix entries, and an
original promise uses its actual short atom expansion. A dependency
equation uses at most $J$ entries. This avoids first expanding every
rank-one row in a new dense function basis.

## 3. Eliminate nuisance blocks before the actual target test

After substituting all labelled diagonals, let $x$ denote the
$\binom r2$ off-diagonal variables of the original base Gram block.
Let $y$ contain all remaining unordered labelled pairs. Write the
additional transport/dependency equations as

$$
                             A x+B y=b.
$$

The original valued equations have form $C_0x=d_0$ and remain separate.
The necessary and sufficient condition for a base assignment $x$ to
extend is

$$
 \lambda^{\mathsf T}A x=\lambda^{\mathsf T}b
                     \qquad(\lambda\in\ker B^{\mathsf T}).
$$

Indeed $b-Ax$ lies in the column space of $B$ exactly when every left
annihilator vanishes on it. Thus a basis of the left kernel gives all
effective base constraints $C_1x=d_1$. This is an exact finite elimination,
not a dimension estimate or a presumed independence argument.

For an actual target $Q$, reduce its known basis-diagonal contribution
as in the dense compiler, and let $q$ be its remaining base row. With
$C$ the row stack of $C_0,C_1$, the target is acquired exactly when

$$
                         \mathrm{rank}\begin{bmatrix}C\\q\end{bmatrix}
                            =\mathrm{rank}C.
$$

The elimination certificate gives its scalar value, including all
diagonal corrections. For $t$ local obligations with residual row matrix
$D$, the acquired relation dimension is

$$
                t-\mathrm{rank}\begin{bmatrix}C\\D\end{bmatrix}
                     +\mathrm{rank}C.
$$

An increase in the rank of an unrelated global block is not a target
gain. A nonzero dependency space is not sufficient either: its effective
base rows may already follow from $C_0$.

## 4. Independent copies cannot add a base-query value

Here is a complete negative preflight for this particular menu. Suppose
the $J$ actual functions $g_{a,i}$ are linearly independent. Then the
expanded menu has exactly the same acquired values on $U_0\otimes U_0$
as the original valued rows together with the original symmetric/root
rows. This remains true even if all base-pair transport differences are
included, not merely the source/target pairs.

To prove it, take **any** symmetric base Gram matrix $B_0$ satisfying
the original root diagonals and original valued equations. Extend it
blockwise to the independent labelled copies:

* the block between $a$ and $a^{-1}$ is $B_0$;
* if $a\ne a^{-1}$, the block on copy $a$ itself is the diagonal matrix
  with entries $r_{a,i}$;
* if $a=a^{-1}$, the block on copy $a$ is $B_0$;
* all other cross-copy blocks are zero, with transposed blocks matched.

There is no conflict in these assignments. For an involutive scale,
including $a=1$, actual transport gives

$$
 r_{a,i}=\kappa(T_af_i,T_af_i)
         =\kappa(f_i,T_{a^2}f_i)=\kappa(f_i,f_i)=r_{1,i}.
$$

Thus its prescribed diagonal agrees with that of $B_0$. The construction
is symmetric, has every required root diagonal, and identifies every
base pair with its reciprocal-copy pair. Since the labelled functions
are independent, there is no further descent relation to impose.
Every old admissible base form therefore extends. Any base target not
determined before the extension remains undetermined afterwards.

This theorem concerns the stated $W=0$ menu. Additional valued mixed
rows, extra fixed-scale root menus, or a nonzero readable square must be
included in the presentation before invoking a conclusion about them.
Shared constants or other actual intersections also invalidate the
independent-copies premise; they are not silently discarded.

A useful implementation consequence is one-sided: if the evaluated
feature columns have full column rank $J$, then the actual function
columns are independent, because linear evaluation cannot create
independence. The no-new-gain skip is therefore sound even at a probe
which is not faithful on some larger unrelated family. A rank loss, in
contrast, requires certification before it is used as a functional
dependency.

## 5. Acquire pairwise copy overlaps without a fingerprint

All pairwise intersections $T_aU_0\cap T_bU_0$ can be acquired exactly
with the existing modular-progression interval counter. For fixed $a,b$,
make a bipartite graph whose ordinary vertices are the disjoint sets
$aF_i$ and $bF_j$, where $F_i$ are the original atom supports. Join them
when their intersection is nonempty. Add a forced-zero outside vertex
on each side for the complement of that side's atom union.

The interior edge test is the count

$$
                    |aF_i\cap bF_j|
                      =|F_i\cap a^{-1}bF_j|.
$$

It is one bounded-source modular-interval count. An edge from an atom
to the opposite outside vertex is present precisely when its size
exceeds the sum of its interior intersection counts. Both outside
vertices are fixed to zero, so their mutual edge need not be acquired.

Concretely, the existing
[`count_modular_progression`](../code/carry_interval_counts.py#L100)
can use odd-index intervals $F_i=[L_i,U_i)$ and $F_j=[L_j,U_j)$,
$P=K/2$ and $\beta=b^{-1}a\bmod K$:

```python
count_modular_progression(P, beta, (beta - 1) // 2,
                          L_i, 1, U_i - L_i, [L_j, U_j], work=ledger)
```

The orientation is important: a point of $F_i$ is tested after applying
$b^{-1}a$, so the count is $|aF_i\cap bF_j|$. This is the same incidence
primitive used by the earlier cell-union component acquisition. Calling
it here would require the new enclosing resource policy and declaration;
the note makes no such call.

A function belongs to both spaces exactly when its atom coefficients
agree along every edge and vanish on any component touching an outside
vertex. Every remaining connected component gives one common function:
the union of its left atoms equals the union of its right atoms. Their
indicators form a disjoint-support basis of the intersection, and their
two labelled descriptions give an exact dependency in $E$.

This acquires the full dependency space of each **pair** of copies in
$O(r^2\,\mathrm{poly}(n))$ bit work, with counts, graph traversal and
coefficient storage charged. All copy pairs cost
$O(m^2r^2\,\mathrm{poly}(n))$. The argument reuses the finite component
method of [cell-union alignment](cell-union-alignment-closure.md); it
does not enumerate domain elements or unions of atoms.

Let $\mathcal K_{\rm pair}$ be the span of these certified pairwise
dependencies. It need not equal the full $\mathcal K$: a relation among
three or more subspaces can exist even when every pairwise intersection
is zero. Substituting only $\mathcal K_{\rm pair}$ in the Gram system
therefore gives a **sound partial-menu readout**, not a complete rejection
test for the dense actual-coordinate menu. If it determines a target,
its certificate is exact without a fingerprint. If it fails, joint
dependencies may still help.

If $\mathcal K_{\rm pair}=0$, the same free-block extension from Section 4
shows that this restricted pairwise Gram test cannot add a base-query
value. It can stop before tensor elimination. This rejects only the
partial certificate policy; it does not assert independence of all
actual copies or rule out a useful higher-order dependency.

There is also an elementary arithmetic sufficient event for gain. If
both legs of a transported target have acquired base coordinates and
the transported tensor is in the old valued span, its value follows
immediately. For an individual atom image, membership in $U_0$ is
decidable by the same counts: each atom intersection must have size zero
or the whole atom, and their sizes must sum to the image's size. Thus
the exact union coefficients are acquired, not guessed from endpoints.
A target-to-transpose exchange alone adds nothing beyond symmetry.

Another sufficient event is
$T_a\mathbf1_I=T_{a^{-1}}\mathbf1_J=h$ for a selected scale and target
$\mathbf1_I\otimes\mathbf1_J$. Its transport is $h\otimes h$, so the
target value is the root sum $\sum_{x^2=N}h(x)$. Equality is certified by
actual mask counts. These are concrete checkable events, not claims that
the initial cofactor boxes satisfy them; the general joint dependency
test can detect gains beyond these special events.

## 6. Small exact oracle and wide acquisition scope

For a separately declared small domain, build every labelled column by
literal membership on **every** odd residue. Binary elimination gives
the exact joint dependency space $\mathcal K$, with no sampling. Scan
the literal square-root set for the diagonals, and form the sparse system
above. An independent reference can instead form the actual tensor
truth tables, adjoin the symmetric rows on an acquired function basis,
and compare target span and local gain directly. Literal inverse-kernel
counts check every supplied row and every acquired answer.

An unresolved result should retain a homogeneous Gram witness: zero
diagonal, annihilation of $\mathcal K$, annihilation of all source rows,
and target contraction one. This witnesses failure of the named linear
menu, not failure of factorization or a second arithmetic inverse kernel.
Global rank, target readability and local diagonal gain are separate
outputs. Transported-known positive controls must not be reported as
successful acquisition of an actual unknown prefix.

At wide widths, every labelled atom image is one compact modular-affine
interval predicate. A joint binary fingerprint with field degree
$D\ge J+n+\lambda$ (rounded to the supported power of two) preserves
the span except with the standard bound below $2^{J+n-D}$. The family
must be fixed independently of that probe, or governed by the already
proved ideal-path coupling. A capped or failed acquisition is not a
negative span result. All returned dependencies and resulting answers
are conditional on that faithfulness event unless separately certified.

Feature acquisition and binary coordinate work are separate from the
sparse Gram stage. With a full dependency basis there are at most $J^2$
dependency equations and $O(J^3)$ raw dependency incidences; the declared
transport equations use $O(mr^2)$ incidences. A deliberately conservative
dense fallback costs $O((J^2+q)(J+1)^4)$ binary operations for $q$ targets,
plus all provenance, root membership and index work. The sparse form is
not a claim that this worst-case elimination has become linear.

No wide truth-table expansion is part of the plan. The deterministic
pairwise-overlap stage may be tried first; its costs and failed target
tests remain paid. The remaining arithmetic question is whether these
acquired overlaps or the additional joint dependencies actually place
the reached prefix target in the valued span. Neither mean feature rank
nor the existence of some dependency substitutes for that target test.
