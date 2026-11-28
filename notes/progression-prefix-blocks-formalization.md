# Checked progression-prefix block dataflow

[ProgressionPrefixBlocks.lean](../formalization/Wimmelbilder/ProgressionPrefixBlocks.lean)
checks finite-product identities used by the
[shared-prefix compiler for one fixed progression](odd-product-residue-batching.md).
For a commutative semiring and arbitrary $r,D$, it defines the actual product

$$
P_{r,D}(k)=\prod_{j=0}^{k-1}(r+Dj).
$$

Eight statements establish:

1. The empty prefix equals one.
2. Splitting at an actual length $k$ gives

   $$
   P_{r,D}(k+s)=P_{r,D}(k)P_{r+Dk,D}(s).
   $$

3. For a block width $\ell$ and block count $q$,

   $$
   P_{r,D}(\ell q)=\prod_{t=0}^{q-1}P_{r+D\ell t,D}(\ell).
   $$

4. Writing the canonical natural quotient and remainder as
   $q=k/\ell$ and $s=k\bmod\ell$, the original prefix is exactly

   $$
   P_{r,D}(k)=
   \left(\prod_{t=0}^{q-1}P_{r+D\ell t,D}(\ell)\right)
   P_{r+D\ell q,D}(s).
   $$

   The ordinary construction uses positive block widths. The finite identity
   also covers $\ell=0$ with Lean's natural division conventions,
   where $q=0$ and $s=k$.
5. Grouping by the actual residue classes of the progression index gives

   $$
   P_{r,D}(dm)=\prod_{s=0}^{d-1}P_{r+Ds,Dd}(m).
   $$

   The proof starts with the proved contiguous-block identity,
   exchanges the two finite products, and proves equality of their
   actual linear factors. No resultant or assumed aggregate value is used.
6. For $m=L/d$ and $t=L\bmod d$, the residue-class blocks and the
   final contiguous tail satisfy

   $$
   P_{r,D}(L)=
   \left(\prod_{s=0}^{d-1}P_{r+Ds,Dd}(m)\right)
   P_{r+Ddm,D}(t).
   $$

   This finite identity also includes $d=0$ with $m=0$ and $t=L$.
7. The two split orders give the division-free overlap identity

   $$
   P_{r+Ds,D}(k)P_{r,D}(s)
   =P_{r,D}(k)P_{r+Dk,D}(s).
   $$

8. If $P_{r,D}(k)=0$ and $k\le s$, then $P_{r,D}(s)=0$.

No step or factor is assumed invertible or nonzero. The proofs expand
actual finite products and their shifted factors, rather than assume
that a supplied block table already has the desired values. The
zero-prefix statement is a product identity, not a proper-factor
readout or permission to divide by zero.

The canonical tail-node cover, polynomial product and monic remainder
trees, joint evaluation at assigned points, and the
$\widetilde O(\sqrt L+v)$ ring-operation bound remain ordinary in the
linked note. The module does not implement that compiler, charge its
storage, or share different progressions without additional work.

The first pinned target and unchanged registered umbrella passed in
session `93250`, with six standard axiom reports and no warnings.
Only cached dependencies were used; no numerical observation or fresh
dependency build was performed.

The source and mathematical scope passed independent review. After
registration, the umbrella importing all 212 proof modules passed in
session `84083`; this used the already checked target artifact.

After adding the two residue-class identities, the changed target and
the registered 212-module umbrella passed in session `8129`, with eight standard
axiom reports and no warnings. The first extension check only required
replacing an unavailable product-exchange lemma by a direct finite-product
induction. No imports, dependencies or other proof modules were changed.
