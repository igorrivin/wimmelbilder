# Checked complementary-lift fusion and output sharing

[ComplementaryLiftFusion.lean](../formalization/Wimmelbilder/ComplementaryLiftFusion.lean)
checks the numerator-lift fusion and coefficient-vector rule proposed in
[shared residual normalization](shared-residual-normalization.md). This is
an exact finite contraction result. It does not acquire a compact residual
family or bound how many descriptors an evaluator encounters.

## 1. Both operand fibers retain their weights

For finite supplied operand sets, maps $L:A\to X$, $P:B\to Y$, weights
$a_i,b_j$ in a commutative semiring, and a kernel on the quotient labels,
`bilinear_fiber_pushforward` proves

$$
 \sum_i\sum_j a_i b_j K(Li,Pj)
 =\sum_x\sum_y
       \left(\sum_{i:Li=x}a_i\right)
       \left(\sum_{j:Pj=y}b_j\right)K(x,y).
$$

The two inner sums use the retained finite operand sets. No invariant-weight
assumption, uniform fiber cardinality, or division is used. The proof applies
the existing checked `shared_pushforward_contraction` twice.

`complementary_kernel_fusion` additionally assumes a pointwise identity

$$
                  K_0(i,j)+K_1(i,j)=K(Li,Pj)
$$

on those same retained operands. It then proves that the sum of the two
weighted original contractions equals the fiber-weighted quotient
contraction. This theorem is generic; the next section verifies the actual
arithmetic partition rather than assuming it.

## 2. The arithmetic lift partition is checked

For natural numbers $Q>0$, $n<Q$, and arbitrary $t$,
`complementary_remainder_classes` proves

$$
 t\bmod Q=n
 \quad\Longleftrightarrow\quad
 t\bmod(2Q)=n\ \text{or}\ t\bmod(2Q)=n+Q.
$$

The right-hand classes are disjoint. The separate natural-number theorem
`complementary_remainder_indicator` proves the corresponding indicator
sum. Its proof reduces the canonical remainder modulo $2Q$, splitting at
$Q$; it does not enumerate a residue domain.

`complementary_congruence_parity` combines this partition with the two-sided
pushforward. It accepts arbitrary finite sets of natural operands and
arbitrary weights in $\mathbf F_2$. For indicator weights it specializes to

$$
 K_{2Q}(n;A,B)+K_{2Q}(n+Q;A,B)
       =K_Q(n;\bar A,\bar B),
$$

where $K_M$ here denotes the parity of the congruence count modulo $M$, and

$$
 \bar A(x)=\sum_{i\in A,\ i\bmod Q=x}1,
 \qquad
 \bar B(y)=\sum_{j\in B,\ j\bmod Q=y}1
 \quad\text{in }\mathbf F_2.
$$

The formal quotient labels have type `Fin Q`. The modular product identity
$(ij)\bmod Q=((i\bmod Q)(j\bmod Q))\bmod Q$ supplies the quotient kernel.
Thus neither missing operand fibers nor ordinary set-image multiplicities
are silently discarded. Two occurrences in a fiber cancel in parity.

Taking $Q=2^{m-1}$ gives the proposed dyadic identity for $m\ge2$.
The checked theorem is stronger in this respect: it works for every
positive $Q$, and oddness is unnecessary for fusion. Odd operands and a unit
numerator are needed only when interpreting the congruence as an inverse
relation. For a general numerator $N$, use $n=N\bmod Q$; its two lifts are
the residues of $N$ and $N+Q$ modulo $2Q$, possibly in reversed order.
This last canonical-target identification is ordinary arithmetic, not a
separate named theorem in the module.

The theorem retains the same operand assignments in the two high-modulus
counts. It is different from the earlier half-turn identity, which splits
one supplied lifted map using its high-bit defect. Here two complementary
numerator classes fuse and both operands are pushed to a lower modulus.

## 3. Sharing preserves each requested answer

Suppose the acquired scalar values satisfy $K=K_0+K_1$ in $\mathbf F_2$.
For output coefficients $\alpha,\beta$, put $\gamma=\alpha\beta$.
The checked scalar and function-valued identities are

$$
 \alpha K_0+\beta K_1
  =\gamma K+(\alpha+\gamma)K_0+(\beta+\gamma)K_1.
$$

`complementary_output_vectors` proves this pointwise for any output index
type. It does not sum or cancel different requested prefixes together.
`complementary_output_supports` proves that the two residual coefficient
supports are disjoint and each is disjoint from the common support.

The scalar identity itself permits any $\gamma$; selecting
$\gamma=\alpha\beta$ is what isolates exactly the common outputs. The
function-valued theorem makes that selection explicitly. An implementation
should skip a purported common-part fusion when the whole common vector is
zero and charge all vector operations. Those implementation decisions, the
multiset termination measure on output incidences, and bounds on descriptor
or interval-piece growth remain ordinary obligations.

## 4. Verification and limits

The new module imports only the existing checked `SharedPushforward` and
cached `Mathlib.Data.ZMod.Basic` and `Mathlib.Data.Nat.ModEq` dependencies.
The small scalar coefficient identities use kernel-evaluated finite
`decide`, not `native_decide`. All eight theorem axiom reports use only
`propext`, `Classical.choice`, and `Quot.sound` (the arithmetic class theorem
does not require `Classical.choice`). There are no custom axioms or `sorry`.

The pinned Lean checker verifies the new module and registered umbrella.
No numerical observations or fresh dependency builds are part of this
stage. The checked identities do not prove the cross-half numerator shift,
the product-span modulus reduction, interval-fiber acquisition costs,
favorable fusion frequency, or a polynomial bound on the full shared
computation. Those distinctions are maintained in the ordinary source note.
