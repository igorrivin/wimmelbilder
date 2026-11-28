# Exact intersection with globally transported prefix rows

This note specifies a finite acquisition and readout procedure for the
actual annular promise, its certified zero rows, a supplied readable
gate-prefix square, and zero-valued transport differences of atom
rectangles whose individual values may be unknown. It retains every
coefficient of every transported row. A public endpoint-exchange rule
supplies a polynomial list of
$N$-dependent transports. The resulting matrix test determines exactly
whether this **named menu** acquires the requested prefix; no theorem
asserts that the endpoint rule always succeeds or has a useful success
probability.

This is ordinary mathematics and an unimplemented acquisition recipe.
No numerical call is part of this note. The finite transport identity is
checked in [KnownRowTransport](known-row-transport-formalization.md), and
the symmetric-matrix root readout uses the checked finite weighted core
of [WeightedSymmetricReadout](weighted-symmetric-readout-formalization.md).
Feature acquisition, the intersections and the cost accounting below are
ordinary applications.

## 1. Actual rows, coordinates, and values

Fix odd $N$, $K=2^n>N$, and the odd unit domain $X$. Write

$$
 \kappa(Q)=\sum_{xy=N\bmod K}Q(x,y),\qquad
 T_af(x)=f(a^{-1}x),\qquad \rho_a=T_a\otimes T_{a^{-1}}
$$

over $\mathbb F_2$. The exact finite change of variables gives
$\kappa(\rho_aQ)=\kappa(Q)$.

Use the reached source cells $A_i$ and cofactor windows $B_i$ from the
[diagonal-prefix quotient](diagonal-prefix-quotient.md). Put
$D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}$. The target upper child is
$Q=\sum_{i\in I}D_i$ modulo already acquired range-zero rows. On the
distinct odd-semiprime promise the annular row

$$
                         P=\sum_iD_i
$$

has value one. Original interval rectangles are given value zero only
after their actual product-range test passes. A separately supplied
valued row retains its value and provenance. No parity value is assigned
to a broad wrapping rectangle from its endpoints alone.

For a selected finite unit set $\mathcal A$, include the **whole** rows
$\rho_aP$ and $\rho_aZ_j$ for $a\in\mathcal A$. Their original values
are respectively one and zero. Every term is transported, and no term is
cropped back to the old source or target support. Thus these rows need
not be constant on the old atom rectangles and need not be supported on
the old $A\times B$.

The enriched recipe also uses invariance before an individual rectangle's
value is known. Let $C_j$ range over the target atoms, retaining the
$B_i$ windows as additional target masks when convenient. For every
selected $a$ acquire the whole difference

$$
 E_{a,i,j}=\mathbf1_{A_i}\otimes\mathbf1_{C_j}
       +T_a\mathbf1_{A_i}\otimes T_{a^{-1}}\mathbf1_{C_j},
 \qquad \kappa(E_{a,i,j})=0.
$$

There is no premise that the individual rectangle is a product-range
zero, or that its value has been evaluated. Transport invariance proves
the zero value of its **two-term difference**. These rows have
$O(mt^2)$ term incidences for $m$ selected scales and use the same
$O(mt)$ transported atom legs.

Retain the original promise and range-zero rows. Their transported
versions are then already in the valued span: for example
$\rho_aP=P+\sum_i(D_i+\rho_aD_i)$, and the corresponding identity
holds for every original atom-zero row. Thus the enriched recipe
subsumes the transported-known-only recipe, while allowing cancellation
through rectangles whose values are unknown. Cropping either term of
$E_{a,i,j}$ would destroy this zero certificate.

## 2. Trim the readable square to the actual row-feature space

Let $U$ be the span of all actual one-variable legs appearing in the
targets and selected known rows. Let $W$ be a **single fully readable
space**: all requested $\kappa(w,w')$ for $w,w'\in W$ have the proved
pair-readout interface. Acquire

$$
                             W_U=W\cap U.
$$

The elementary tensor intersection identity is

$$
          (W\otimes W)\cap(U\otimes U)=W_U\otimes W_U.
$$

For example, extend a basis of $W\cap U$ first to bases of $W$ and $U$,
then to their sum; the tensor basis proves the identity. Since every
target and known row lies in $U\otimes U$, replacing the readable square
by $W_U\otimes W_U$ loses no certificate for this menu.

This is an actual feature-space intersection, not physical clipping or
projection. Its acquisition uses joint feature coordinates and retains
representations in both the original row legs and the readable
descriptors. If sampled coordinates are used, every claimed identity is
conditional on the declared simultaneous faithfulness event, with the
usual fixed-family or ideal-path coupling. Exact pair and root constants
do not remove that coordinate obligation.

Write $d=\dim U$, $w=\dim W_U$, and choose a basis
$u_1,\ldots,u_d$ whose first $w$ members span $W_U$. The tensor coordinate
dimension is now $d^2$, regardless of the original dimension of $W$.
This does not make acquiring $W_U$ or evaluating dense combinations free.

The identity is stated for one fully readable square. A sum of separately
readable squares with unknown cross pairs must remain a sum; one cannot
replace it by the square of their combined span or intersect each summand
with $U\otimes U$ separately and discard possible outside cancellations.

## 3. Eliminate every global symmetric row exactly

All symmetric tensors on $U$ are cheaply readable. Their off-diagonal
polar generators
$u_i\otimes u_j+u_j\otimes u_i$ have value zero, and

$$
 r_i=\kappa(u_i,u_i)
       =\sum_{x^2=N\bmod K}u_i(x)
$$

uses at most four roots. Acquire the roots once and evaluate the retained
basis representations at them. This global root/polar menu is explicitly
adjoined; it is not being mistaken for part of the original readable
square.

For an actual tensor matrix $q=(q_{ij})$ in the selected basis, put

$$
 a_{ij}(Q)=q_{ij}+q_{ji}\quad(i<j),\qquad
 d_0(Q)=\sum_iq_{ii}r_i.
$$

Symmetry of the inverse kernel gives the exact equality

$$
 \kappa(Q)=d_0(Q)+\sum_{i<j}a_{ij}(Q)\kappa(u_i,u_j).
$$

The diagonal correction is the **basis coefficient diagonal**. For a
nonsymmetric tensor, $\sum_{x^2=N}Q(x,x)$ is generally a different
quantity and must not replace $d_0(Q)$.

Delete the entries $i<j\le w$ only after retaining their known values.
Define the residual vector and correction

$$
 v(Q)=\bigl(a_{ij}(Q)\bigr)_{i<j,\ j>w},\qquad
 c(Q)=d_0(Q)+\sum_{i<j\le w}a_{ij}(Q)G_{ij},
 \quad G_{ij}=\kappa(u_i,u_j).
$$

There are exactly

$$
                          L=\binom d2-\binom w2
$$

residual coordinates. The mixed entries $i\le w<j$ remain present.
Passing only to the alternating square of $U/W_U$ would incorrectly
delete them.

Equivalently, $v$ is a concrete linear map with kernel

$$
                \ker v=(W_U\otimes W_U)+\mathrm{Sym}(U),
$$

where $\mathrm{Sym}(U)$ means the tensors fixed by factor transposition,
including their diagonal generators. Indeed a matrix is in the kernel
precisely when its alternating entries outside the first $w$ basis
directions vanish. Its remaining upper entries can be subtracted inside
$W_U\otimes W_U$, leaving a symmetric matrix.

## 4. Exact target and gain tests

Suppose the selected known rows are $R_1,\ldots,R_s$ with their actual
values $\gamma_j$. Form the matrix $M$ whose columns are $v(R_j)$ and
retain

$$
                         b_j=\gamma_j+c(R_j).
$$

Then the target belongs to the acquired enriched menu exactly when

$$
 \boxed{\quad
  \mathrm{rank}[M\mid v(Q)]=\mathrm{rank}M.
 \quad}
$$

If $M\lambda=v(Q)$, its exact value is

$$
                         \kappa(Q)=c(Q)+\lambda^{\mathsf T}b.
$$

The proof is the kernel identity above, followed by linearity of the
actual kernel. Dependence among known columns cannot produce inconsistent
values when the supplied premises and feature coordinates are correct.
The original $\gamma_j$ and every correction remain separately retained
in the certificate. In particular a transported promise starts with
$\gamma_j=1$, but its reduced constant $b_j$ need not equal one. The
symmetrized tensor $R_j+R_j^{\mathsf T}$ itself is not assigned value one.

For a transported annular promise the alternating matrix is acquired
directly as

$$
 \sum_i\bigl(p_{a,i}q_{a,i}^{\mathsf T}
              +q_{a,i}p_{a,i}^{\mathsf T}\bigr),
$$

where $p_{a,i},q_{a,i}$ are the actual coordinates of
$T_a\mathbf1_{A_i}$ and $T_{a^{-1}}\mathbf1_{B_i}$. Its matrix rank is
at most $2t$, but this rank bound alone is not a target acquisition test.

For all $t$ local diagonal obligations, let $D$ have columns $v(D_i)$.
The dimension of the acquired local relation space is exactly

$$
          t-\mathrm{rank}[M\mid D]+\mathrm{rank}M.
$$

This formula includes empty or dependent diagonal masks. Comparing it
before and after adding transported rows gives the actual nonnegative
local gain. In contrast, merely increasing $\mathrm{rank}M$ can add only
global directions and leave every local output unresolved.

## 5. A public N-dependent endpoint-exchange catalogue

Use the actual odd endpoints of every nonempty source atom and every
nonempty target atom. For each ordered source/target endpoint pair
$(x,y)$ acquire

$$
                        a=yx^{-1}\bmod K
$$

and its inverse, and include the identity. This uses $O(t^2)$ raw scale
labels, with inverses, comparisons and deduplication charged. Its exact
geometric property is

$$
                          (ax,a^{-1}y)=(y,x)\pmod K.
$$

Thus each proposal exchanges a public source/cofactor corner. The
cofactor endpoints depend on the fixed input $N$ and the actual reached
prefixes. Matching one corner does not imply that two rectangles align,
that an outside block vanishes, or that the rank test succeeds. Those
claims are replaced by the full acquired matrix test.

Acquire the original known rows and all atom-rectangle transport
differences from Section 1 for this catalogue. Their span includes all
selected transports of the original promise and zero rows. A transported
interval mask is still one modular-affine interval predicate on the odd
index domain: for canonical odd $a^{-1}$, its index action is
$u\mapsto a^{-1}u+(a^{-1}-1)/2\bmod(K/2)$. Hence the existing compact-mask
interface acquires its exact evaluation at a supplied field point.
There is no enumeration of the exponentially many mask elements.

A further exact sharing identity is

$$
                 \kappa(T_af,T_bg)=\kappa(f,T_{ab}g).
$$

It follows by applying $\rho_{a^{-1}}$ to the first tensor. Hence
translated instances of one ordered seed pair with the same product
scale share a scalar value. This identifies **kernel values**, not
function tensors. Any use as an elimination relation retains the full
transport-difference certificate. Acquiring product-scale labels,
feature dependencies and any additional representation remains charged;
the identity alone does not evaluate an unknown seed-pair value.

The same coefficient test has a useful smaller proposed baseline: set
$W=0$. It then uses only the original valued rows, whole transport
differences, and global symmetry/root rows. A target or local-rank gain
in this baseline isolates the transport mechanism and pays no gate-pair
Gram costs. It still pays for the actual row-feature coordinates, roots,
elimination and provenance. No execution or favorable gain is asserted
for either version.

With $m$ selected scales, the original $O(t)$ atom masks produce
$O(mt)$ leg descriptors. The original promise and range-zero rows,
together with the $O(mt^2)$ two-term transport-difference rows, have
$O(mt^2)$ total tensor terms (take $m\ge1$ by retaining the identity).
Thus $d=O(mt)$, $s=O(mt^2)$, and every finite matrix above has polynomial
size. For example coefficient formation costs $O(Jd^2)$ binary
operations for $J$ term incidences, and a conservative elimination/readout
bound for $q$ targets is $O((s+q)d^4)$, in addition to index and provenance
work. Zero-dimensional cases use a constant-size empty representation.

Pay separately for the original $R$ readable descriptors, acquisition of
$W\cap U$, exact root and feature evaluation, all dense basis changes,
and requested Gram constants. A basis vector of $W_U$ may use all $R$
original readable descriptors. Its Gram entry is then a dense combination
of their pairs; $w\le d$ does not bound the number of underlying pairs by
$w^2$. A persistent implementation may pay only the distinct pairs used,
with the earlier $O(Rh^3+Ph^2)$ arithmetic ledger, but $P$ can be as large
as $R^2$ and all combination incidences remain charged. Coefficient
intersection can precede Gram acquisition; scalar readout waits until
every constant used by its final certificate is acquired.

This proves a polynomial finite compiler for a polynomially supplied
catalogue, not a favorable mean acquisition law. Adding whole global
rows is precisely what removes the hypothesis of the earlier local
atom-constant domination theorem; whether this particular endpoint rule
uses that freedom effectively remains an arithmetic question.

## 6. A scoped semantic overlap observation

On the exact count-one semiprime promise, $P$ restricts to one inverse
graph point. For $a\ne1$, the pointwise product $P\cdot\rho_aP$ therefore
has value zero. Its expansion has $O(t^2)$ terms with legs such as
$A_i\cap aA_j$, each an interval intersected with one modular-interval
predicate. This is a stronger semantic premise than a parity-one row and
is not inferred from parity alone.

For the currently proposed odd $t_S=S$ when $S$ is odd, and $S-1$
otherwise, this particular overlap is
already the zero coefficient tensor: $3t_S>S$ and
$t_SS\le S^2<K$ imply $A\cap t_SA=\varnothing$. More generally the
existing no-wrap ray theorem constrains $A\cap aA$ when $S^2<K$.
Consequently this overlap rule is not offered as the gain mechanism of
the endpoint-exchange compiler. Its principal objects remain the full
linear transport-difference rows, original valued premises, and their
exact outside cancellation.
