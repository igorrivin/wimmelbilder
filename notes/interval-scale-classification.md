# Exact scale alignment of cyclic intervals

Two cyclic intervals of odd residues admit a complete polynomial acquisition procedure for exact multiplicative alignment. Outside the singleton, co-singleton, empty and full cases, **only four scales need testing**. This proves completeness of the existing four-map `cheap_image` catalogue for its nondegenerate single-interval scope. It does not classify partial root blocks or interval unions.

This note is an ordinary proof. It adds no numerical calls, source changes or Lean registration.

## 1. Odd indices and the classification

Let $M=2^k$, $P=M/2$, and $k\ge1$. Odd residues are represented by $2j+1$ with $j\in\mathbb Z/P\mathbb Z$. An odd unit $c$ modulo $M$ acts on indices by

$$
 \phi_c(j)=cj+\frac{c-1}{2}\pmod P.
$$

The offset is well defined modulo $P$: changing the odd representative of $c$ by $M$ changes it by $P$. Since $c$ is odd, this is a permutation.

For a start $a\in\mathbb Z/P\mathbb Z$ and $0\le L\le P$, write

$$
 I(a,L)=\{a,a+1,\ldots,a+L-1\}\pmod P.
$$

**Theorem.** Suppose $A=I(a,L)$ and $B=I(b,L)$, with $2\le L\le P-2$. If $\phi_c(A)=B$, then $c\equiv1$ or $-1\pmod P$. Equivalently,

$$
 c\in\{1,-1,1+P,P-1\}\pmod M.
$$

The length assumptions force $P\ge4$, so these are four distinct odd units. Each is an involution modulo $M$ and maps every cyclic interval to a cyclic interval. This last property does not mean each aligns a specified pair $A,B$; the endpoint test below determines which ones do.

## 2. Proof by one-step overlap

A proper nonempty cyclic interval satisfies

$$
 |A\cap(A+1)|=L-1.
$$

Applying the permutation $\phi_c$ gives

$$
 |B\cap(B+c)|=L-1,
$$

because $\phi_c(A+1)=\phi_c(A)+c$.

If $L>P/2$, replace both intervals by their complements. These are cyclic intervals of length $P-L$, and the same affine permutation maps one complement to the other. Equivalently,

$$
 |B^{\mathrm c}\cap(B^{\mathrm c}+c)|
 =P-2L+|B\cap(B+c)|=P-L-1.
$$

Thus in either case there is a cyclic interval of length
$\ell=\min(L,P-L)$, where $2\le\ell\le P/2$, whose overlap with its shift by $c$ has size $\ell-1$.

Rotate its start to zero and let $s\in\{0,\ldots,P-1\}$ represent $c$ modulo $P$. The exact overlap is

$$
 |I(0,\ell)\cap(I(0,\ell)+s)|
 =\max(0,\ell-s)+\max(0,\ell-(P-s)).
$$

Since $s$ is a unit and $P\ge4$, it is nonzero. Since $2\ell\le P$, at most one displayed summand is positive. Their required sum $\ell-1$ is positive. The first summand therefore forces $s=1$, or the second forces $P-s=1$. This proves the theorem, including the midpoint case $2\ell=P$.

The four lifts of these two residues modulo $P$ are the displayed scales. Their squares are one modulo $2P$: for the two additional scales, use that $P$ is even and hence $P^2$ is divisible by $2P$.

## 3. Complete constructive procedure, including exceptions

First compare cardinalities. Unequal cardinalities cannot align under a permutation. For equal cardinality in the nondegenerate range, evaluate these four known affine maps:

| Scale modulo $M$ | Odd-index map modulo $P$ |
|---|---|
| $1$ | $j$ |
| $-1$ | $P-1-j$ |
| $1+P$ | $j+P/2$ |
| $P-1$ | $P/2-1-j$ |

For a map $j\mapsto j+t$, the image start is $a+t$. For a map $j\mapsto-j+t$, it is $t-a-(L-1)$. Reduce the start modulo $P$ and compare it with $b$; the length is already the same. A proper nonempty cyclic interval has a unique start, so this is an exact test even when the interval wraps. Four additions/subtractions, shifts and comparisons of $O(k)$-bit endpoints use $O(k)$ elementary bit work in total.

The remaining cases are also acquired polynomially:

* **Singletons:** if their physical odd points are $x$ and $y$, the unique matching scale is $c=yx^{-1}\pmod M$.
* **Co-singletons:** apply the same formula to the unique missing physical odd points. Multiplication maps the complements exactly when it maps the missing points.
* **Empty or full intervals:** every unit is an alignment. Return scale one when one witness suffices, or the compact description “all odd residues modulo $M$” when all alignments are requested. Explicitly listing them is not part of the polynomial claim.

An odd inverse modulo $2^k$ is obtained by precision-doubling Newton lifting. Schoolbook multiplication gives the coarse $O(k^2)$ bit bound for the singleton/co-singleton branch, including the final product with $y$.

For $P=1$ ($k=1$), all intervals are empty or full. For $P=2$ ($k=2$), the only proper nonempty intervals are simultaneously singletons and co-singletons; their unique scale is computed directly. The four-map list has duplicates at this width. There is no missing nondegenerate case. At $P=4$, the only nondegenerate length is two and the four scales are all units.

The existing [four-map helper](../code/inverse_dyadic_cancellation.py) implements the four displayed maps for its ordinary interval descriptors, with wrapped images represented by at most two pieces. The theorem certifies that this catalogue cannot miss an exact nondegenerate single-interval match. The explicit inverse branch for arbitrary singleton/co-singleton alignments is a separate constructive consequence here; it is not claimed as a new implementation in that frozen helper.

## 4. Scope for roots and interval unions

Once an alignment $B=cA$ is acquired, the inverse-rectangle parity is the parity of roots $x^2=c^{-1}N$ lying in $A$. Alignment acquisition, root acquisition and membership are all polynomial for these supplied intervals. This does not evaluate a general unmatched rectangle or bound the cost of finding useful partial subrectangles. In particular, the [uniform-scale capture calculation](uniform-scale-root-blocks.md) concerns partial blocks $D_c\times cD_c$, not exact alignment of the whole two intervals.

For unions of intervals, four scales are no longer asserted complete. Two rigorous general observations provide possible starting points:

1. Given one alignment $c_0A=B$, every alignment is in the coset $c_0H$, where $H=\{h:hA=A\}$ is the multiplicative stabilizer of $A$. The unit action on odd residues is free, so $|H|$ divides both $|A|$ and $P$. In particular, an odd-cardinality mask has at most one alignment. A small number of solutions is not an algorithm for finding that alignment.
2. When $0<L<P$, select one physical odd point of $A$ and test its possible images in $B$, or select one missing point and test images in the complement of $B$. This acquires every candidate in at most $\min(L,P-L)$ tests. For supplied disjoint interval unions, each candidate is verified by counting the intersection of its affine image with the target via [modular progression floor sums](carry-interval-counts.md), polynomial in the numbers of interval pieces and $k$. The candidate count itself can still be exponential in $k$.

No polynomial candidate-generation theorem for arbitrary succinct interval unions follows from these observations. Compact stabilizer descriptions, targeted partial blocks and shared relations need separate acquisition arguments.
