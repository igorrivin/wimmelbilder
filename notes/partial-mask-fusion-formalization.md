# Checked partial-mask fusion and finite overlap charges

[PartialMaskFusion.lean](../formalization/Wimmelbilder/PartialMaskFusion.lean)
extends the checked complementary numerator rule to different parent masks.
It also checks a finite weighted overlap-charge identity. It does not
formalize the endpoint-grid compiler, an arithmetic distribution of overlaps,
or the cost of evaluating its terminal queries.

## 1. Disjoint rectangle partition

For a supplied kernel $K$ and finite masks, write

$$
                 R_K(A,B)=\sum_{a\in A}\sum_{b\in B}K(a,b).
$$

The checked `rectangle_overlap_partition` proves, over any additive
commutative monoid,

$$
 R_K(A,B)=R_K(A\setminus C,B)
       +R_K(A\cap C,B\setminus D)
       +R_K(A\cap C,B\cap D).
$$

These are three disjoint portions of the same original rectangle. The
left and right coordinates remain shared within every kernel evaluation.
Applying this partition to both parent rectangles yields
`partial_mask_kernel_fusion`: any checked replacement for the sum of the
two common-rectangle kernels leaves exactly four same-kernel remainders.
No subtraction or probabilistic assumption is needed.

## 2. Actual complementary congruence counts

Put $E=A\cap C$ and $F=B\cap D$. For $Q>0$ and $0\le n<Q$,
`partial_mask_congruence_fusion` proves in $\mathbf F_2$

$$
\begin{aligned}
 K_{2Q}(n;A,B)+K_{2Q}(n+Q;C,D)
 ={}&K_Q(n;\pi_*E,\pi_*F)\\
 &+K_{2Q}(n;A\setminus C,B)+K_{2Q}(n;E,B\setminus D)\\
 &+K_{2Q}(n+Q;C\setminus A,D)+K_{2Q}(n+Q;E,D\setminus B).
\end{aligned}
$$

Here the subscript denotes the modulus, not its bit length. The lower
term is a weighted sum on `Fin Q`, with both masks pushed forward by
fiber parity. It uses the actual natural-remainder partition and modular
product identity already checked in
[ComplementaryLiftFusion.lean](../formalization/Wimmelbilder/ComplementaryLiftFusion.lean).
It does not assume the two original masks coincide. The finite masks may
contain arbitrary natural operands; oddness is only needed for an inverse
interpretation, not for the congruence identity.

For output coefficient functions $\alpha,\beta$, the theorem
`partial_mask_output_vectors` applies the five-piece expression only to
$\gamma=\alpha\beta$ and retains the original parent queries with
coefficients $\alpha+\gamma$ and $\beta+\gamma$. This is a function
equality on the output index type. Separate requested prefixes are never
summed together or silently cancelled.

These are semantic equalities. The old $2P+R$ potential for identical-mask
fusion does not automatically bound repeated partial-mask splitting.

## 3. A finite expected-charge identity without independence

Define $b(\mathrm{false})=0$ and $b(\mathrm{true})=1$ in the rationals.
For Boolean occupancy variables $X,Y$ on the same seed, arbitrary rational
weights $w$, and fixed rational charges $C,D$, the new theorem
`finite_weighted_overlap_charge` proves

$$
\begin{aligned}
 \sum_\omega w_\omega\bigl(Cb(X\mathbin\oplus Y)
                   +Db(X\mathbin\&Y)\bigr)
 ={}&C\left(\sum_\omega w_\omega b(X)
                   +\sum_\omega w_\omega b(Y)\right)\\
 &+(D-2C)\sum_\omega w_\omega b(X\mathbin\&Y).
\end{aligned}
$$

The sums use a supplied finite seed set. The proof first checks the
pointwise Boolean identity, then distributes the finite weighted sum.
It requires neither independence, normalized weights nor nonnegative
weights for equality. Nonnegative weights and charges are separate
premises when interpreting this as a cost bound or expectation.

Here $C$ is the same charge for either unmatched upper cell; $D$ must
charge the **entire** lower projected contribution, not one arbitrarily
selected child. If $D<2C$, more overlap lowers this particular supplied
charge. The equality alone does not prove such a charge comparison,
frequent overlap, or a small arithmetic mean. Projection, grid acquisition,
output-vector operations, and later terminal evaluation must all be
included in an actual work theorem. Conditioning on an acquired history
can be represented by another supplied finite weight function; no adaptive
execution or infinite expectation is formalized here.

## 4. Active endpoint closure: ordinary scope review

The active-grid refinement of the proposed compiler is sound. At width
$k$, put $H_k=2^{k-1}$. Include $0,H_k$ and each endpoint $e\bmod H_k$
whose supplied input descriptor has width at least $k$. Use separate
families for the two axes. Inputs at smaller widths need not subdivide
an earlier, larger-width grid.

Every inherited cut from width $k+1$ has provenance in an input of width
at least $k+1$. Its projection is

$$
                    (e\bmod H_{k+1})\bmod H_k=e\bmod H_k,
$$

which belongs to the active grid at width $k$. Domain-end cuts project
to zero. Thus including projected inherited cuts introduces no endpoint
outside the active truncation family. Intersections only select existing
cuts. A single interval's fiber-parity projection has at most two linear
pieces, so one projected rectangular cell has at most four pieces.

For the fixed-numerator family with two coherent numerator phases at each
width, the geometric grid bound remains
$O(m(E_A+1)(E_B+1))$. All rectangle placements, lower-grid redistribution,
$q$-bit output updates and certificates must be charged. New quotient-derived
cuts or arbitrary new numerators are outside this closure statement unless
their acquisition and growth are separately controlled.

This is an ordinary acquisition argument, not a Lean theorem in this
module. A polynomial number of terminal cells does not supply their parity
values. Expected total visited work must include their evaluation and all
failed acquisition work; the finite overlap-charge identity cannot replace
that requirement.

## 5. Verification scope

The pinned checker verifies this module and the registered umbrella. The
new imports are the existing checked fusion module and cached rational and
ring-normalization dependencies. The eight theorem axiom reports use only
`propext`, `Classical.choice`, and `Quot.sound`; there are no custom axioms,
`sorry`, or `native_decide`. No numerical producer calls or dependency
builds are part of this formalization stage.
