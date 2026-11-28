# Prefix amalgamation: the acquired intersection and its joint cost

Tensor amalgamation can improve the actual retained representation without
making every prefix or every seed small. The precise new opportunity here
is cancellation between the **outside images of different catalogues**.
This is stronger than testing each catalogue for support separately. It
still needs an acquisition law on the actual fixed input; neither a small
output quotient nor averaging by itself supplies that law.

This is an ordinary mathematical interface, with no new execution or
measured gain. It uses the existing [diagonal prefix
quotient](diagonal-prefix-quotient.md), [whole readable
block](gate-prefix-critical-path.md), and [finite support
reduction](low-slope-source-localization.md).

## 1. What must be averaged

Fix one promised input $N$ and its bit length $n$. All expectations below
are over a specified public policy's randomness, with $N$ fixed. At an
acquired nonempty affine list, write

$$
 T=\#\{\text{retained terms}\},\qquad
 R=\max_i r_i,\qquad \Delta=R-\min_i r_i,\qquad
 \Phi=\sum_i2^{R-r_i}.
$$

Then $T\le\Phi$ and $2^\Delta\le\Phi$. For the support-weighted affine
hull routine, the relevant supplied-list cost includes
$(T+1)\Phi$ times the declared polynomial in ambient dimension and error
precision. It is not $T\Delta$, and separate bounds on
$\mathbb E T$ and $\mathbb E\Delta$ do not control it. Joins, failed
normalizations and repeated reductions have their additional actual
charges. A compact tensor descriptor need not be expanded into an affine
list merely to assign it this score.

For an adaptive policy, the exact nonnegative bookkeeping is

$$
 \mathbb E\sum_{j<\tau} C_j
 =\sum_j \Pr(j<\tau)\,
      \mathbb E[C_j\mid j<\tau],
$$

where $C_j$ is the entire charged occurrence and $\tau$ is its stopping
index. Both visitation and cost can depend on the same history. Failed
proposals, resource exits and re-acquisition remain occurrences. The
[existing capped-profile theorem](success-weighted-shared-work.md) can
use a successful-path first moment only together with a real all-outcome
work cap and preservation of the bounded successful paths. It does not
make failed attempts free. No new generic cap lemma is needed here.

## 2. The exact outside-image amalgamation identity

Let $V$ be a binary function space on a finite domain and let $O$ restrict
a function to the complement of a desired support $A$. Suppose $W_1,W_2$
are acquired subspaces of $V$. Set

$$
 K_i=W_i\cap\ker O,\qquad W=W_1+W_2,\qquad K=W\cap\ker O.
$$

There is an exact sequence of binary vector spaces

$$
 0\longrightarrow K_1+K_2\longrightarrow K
 \longrightarrow
 \frac{OW_1\cap OW_2}{O(W_1\cap W_2)}
 \longrightarrow0.
$$

To construct its last map, write $f=w_1+w_2\in K$. Then
$Ow_1=Ow_2=u$. Send $f$ to the class of $u$. A different decomposition
changes both summands by the same member of $W_1\cap W_2$, so this class
is well defined. Every common outside value has two preimages and hence
gives such an $f$. Finally its class is zero exactly when the common
outside value is $Ov$ for some $v\in W_1\cap W_2$; replacing both
summands by their sum with $v$ puts them in $K_1,K_2$. This proves both
surjectivity and the asserted kernel.

[OutsideKernelAmalgamation](outside-kernel-amalgamation-formalization.md)
checks the actual matched-lift characterization, its old-kernel criterion,
and the dimension-free equality criterion over a general field (using
subtraction there). The quotient isomorphism and dimension deductions
here remain ordinary linear algebra; no probability or acquisition bound
is attributed to that checked module.

Consequently the genuinely new supported dimension is

$$
 \beta_A
 :=\dim K-\dim(K_1+K_2)
 =\dim(OW_1\cap OW_2)-\dim O(W_1\cap W_2).
$$

The subtraction is essential: a shared outside image coming from an
already shared full function creates no new direction. These are spaces
of actual functions. A coefficient implementation must quotient full
feature dependencies or use faithful common coordinates; arbitrary
dependencies of a sampled scalar map do not establish this exact sequence.

For example, let $g$ be a nonzero function supported on $A$, and let $e$
be nonzero and supported outside $A$. Each of
$W_1=\langle e\rangle$ and $W_2=\langle e+g\rangle$ has zero supported
subspace. Their sum contains $g$, and the rank formula gives $\beta_A=1$. Thus a union
of containers proved separately for $K_1,K_2$ need not contain the
support of the pooled kernel $K$.

For an incremental pool $W+U$, the exact sequence gives the rank increment

$$
 \dim\ker(O|_{W+U})-\dim\ker(O|_W)
 =\dim\ker(O|_U)-\dim\ker(O|_{W\cap U})+\beta_A.
$$

It is nonnegative and at most $\dim(W+U)-\dim W$. All intersections,
preimages and witnesses in these formulas are obtained by ordinary linear
algebra once common full and outside coordinates have actually been
acquired. Their acquisition and every failed reduction are paid.

## 3. From supported directions to a valued prefix relation

Apply the exact sequence separately to the source and cofactor supports $A,B$, retaining
the **same** pooled feature coordinates. If the whole space $W$ has an
acquired all-pair kernel readout, then

$$
 (W\otimes W)\cap\mathcal F(A\times B)=W_A\otimes W_B.
$$

Arbitrary translated base-three gate-prefix descriptors have such an
all-pair rule. Pooling them before localization is therefore a legitimate
next acquisition experiment. A mixture of families whose cross Gram
entries have not been acquired does not acquire this full square: its
available rows remain the sum of the separately readable spaces.

Neither $\beta_A>0$, $\beta_B>0$ nor their product alone certifies a
useful prefix answer. With the actual diagonal map $d$, zero space $Z$
and valued premise space $P$, the required observable remains

$$
 \mathcal L_W=d^{-1}(W_A\otimes W_B+Z+P),\qquad
 G=\dim\mathcal L_{\rm after}-\dim\mathcal L_{\rm before}.
$$

This intersection retains every outside tensor coordinate. It may be
computed before paying for scalar Gram entries; then acquire the entries
used by the actual coefficient certificate. The cached gate-prefix rule
prices $R$ distinct descriptor preparations and $P_{\rm pair}$ distinct
completed pair entries by
$O(Rn^3+P_{\rm pair}n^2)$, in addition to input, cache, coefficient,
fingerprint and reduction work. A dense localized basis can use many
such entries. These counts are jointly distributed with gain.

For globally transported rows, replace the local menu by its **full**
acquired span. The exact transport $\rho_a=T_a\otimes T_{a^{-1}}$
preserves a row's kernel value, including every term and external
correction. In particular $Q+\rho_aQ$ has value zero even when the
individual value of $Q$ is unknown. These two-term atom relations
subsume transports of the original valued promise and zero rows. Such
rows may cancel outside components
between catalogues, but neither the single-square support filter nor a
local container may discard them. Their new feature legs, row
coefficients, provenance and intersection work enter the same ledger.

The [global-row compiler](global-transported-prefix-intersection.md)
makes this branch explicit. Let $U$ span the actual target and known-row
legs, trim the readable square to $(W\cap U)^{\otimes2}$, and adjoin the
globally readable symmetric tensors on $U$. In a basis whose first $w$
members span $W\cap U$, retain every coefficient $q_{ij}+q_{ji}$ with
$i<j$ and $j>w$. Its kernel is precisely the removed readable space.
Known rows acquire their root/Gram corrections before a value is used;
target membership is an ordinary full column-span test. A first
transport-only baseline can set $W=0$: it still uses symmetry/root rows,
the original valued rows and whole atom transport differences, while needing no gate Gram
entries. This isolates actual transport gain before paying for a larger
readable catalogue. The proposed endpoint-exchange scales $y/x$ are
public and polynomially many; their usefulness is not yet proved.

## 4. A fixed-input paid-progress theorem with an arithmetic premise

Preserve the actual prefix partition and every certified relation.
Initially there are $t_0=O(n)$ diagonal obligations. Each reached source
split injects at most one defect; at most $q_{\max}=O(n)$ splits occur.
The existing exact refinement gives, on every finite retained trace,

$$
 \sum_j G_j\le t_0+q_{\max}.
$$

Use attempts only while the current target is unreadable. Let
$\mathcal H_j$ include all previously acquired state. Suppose the actual
policy satisfies, at every reached unreadable history,

$$
 \mathbb E[C_j\mid\mathcal H_j]
 \le B(n)\,\mathbb E[G_j\mid\mathcal H_j],\qquad C_j\ge1,
$$

where $C_j$ includes all outcomes, including rejected catalogues, false
collision tests, incomplete helpers, and unused acquired data. In the
gate-prefix implementation it must include the joint increments in
descriptor preparation, distinct pair readout and all remaining work;
in an affine-list implementation it includes the actual
$(T+1)\Phi$ and join/reduction charges.

For a finite stopped trace, condition each active attempt on its history,
sum the conditional cost inequality, and apply the finite gain budget.
Nonnegative limits yield

$$
 \mathbb E[C_{\rm acquisition}]
 \le B(n)(t_0+q_{\max}).
$$

No independence is used. Since each attempt costs at least one, an
infinite unreadable stall has probability zero. The policy must continue
or validly restart on an unreadable state; it cannot designate an
unresolved return as success. Discarded certified span creates additional
defect injections and loses this gain budget unless those losses are separately bounded.
Boundary processing, certified branching and final verification are
added to this acquisition bound. Sampled coordinates require the existing simultaneous
faithfulness/ideal-path coupling; an observed false rank gain is not $G_j$.

The new arithmetic task is concrete: bound the paid acquisition of common
outside images and their preimages, followed by **actual** tensor
intersection gain. A sufficient all-history law is whole mean cost
$\le\mu(n)$ and probability $\ge\eta(n)>0$ of gain at least one,
giving $B=\mu/\eta$. It is not enough to prove frequent outside
collisions, or to multiply separate mean source and cofactor ranks.

## 5. What the local container result does imply under random menus

Suppose instead that every actually used pooled local space has its own
acquired finite source container $C_j$, and that the atom-constant,
common-support and semantic diagonal-premise hypotheses of the
[covered-atom reduction](low-slope-source-localization.md) hold. Let
$E_{C_j}$ span the diagonal obligations whose entire source atoms lie in
$C_j$. That theorem gives the valued dominance

$$
 d^{-1}(W_j\otimes W_j+Z+P)
 \subseteq d^{-1}(E_{C_j}+Z+P).
$$

Acquire each right-hand-side diagonal value by testing its source points
for divisibility, retaining previously tested points. A divisor is a
verified answer immediately; otherwise all those diagonal values are
zero under the distinct-semiprime promise. Thus the readable local
relations can be replaced by these direct values. A coupled policy can
preserve the original certified prefix answers, or stop earlier with a
factor, without acquiring their Gram constants. If its proposal choices
use coefficient-rank metadata, acquiring that metadata is still paid;
the dominance inclusion does not make the original policy free to simulate.

This is pathwise and hence survives arbitrary correlations and adaptive
selection. It applies to a pooled space only when its **whole** supported
subspace has the stated container. It does not follow from containers
for each summand, as the two-line-space example shows. It also excludes global
transported rows lacking the support hypotheses.

For the direct candidate policy, let $p_j$ be the conditional probability
that its next acquired candidate set contains the actual smaller factor,
given the reached no-factor history. If whole mean attempt cost is
$\le\mu(n)$ and $p_j\ge\eta(n)>0$ on all such histories, the usual
conditional retry sum gives mean cost at most $\mu/\eta$, plus initial
work. More generally one can sum the actual survival-weighted costs.
This is an explicit **candidate coverage** law on the fixed $N$; the
container cardinality alone proves no such law. A policy may instead
use negative candidate tests and baseline rows to certify further
prefixes, whose cost belongs to the conditional paid-progress law. Neither route gains an averaging
theorem from the size bound by itself.

The next useful route is therefore to acquire and price pooled
outside-image innovation, or a full relation involving transported valued
rows, and test its exact diagonal intersection. Repeating a dominated
local menu without such a change tests a candidate-selection policy, not
a new tensor readout mechanism.
