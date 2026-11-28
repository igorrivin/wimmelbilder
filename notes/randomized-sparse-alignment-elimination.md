# Exact randomized elimination for the shared alignment menu

This is an ordinary mathematical algorithm and cost proof. It is not yet
an implemented experiment. The first cell-union prototype retains its
deterministic elimination; this refinement requires a separate declaration
before numerical calls.

The exact kernel acceptance implication with a supplied spanning family
is now Lean-checked in
[CompressedKernelCertificate](../formalization/Wimmelbilder/CompressedKernelCertificate.lean).
Its [scope note](compressed-kernel-certificate-formalization.md) separates
that algebraic certificate from acquiring the family, row-space duality,
the random success law and the cost proof below.

## 1. Preserve the equations, randomize their presentation

Fix the acquired partition and its complete alignment menu from
[cell-union alignment closure](cell-union-alignment-closure.md).
Include the right-hand side as an additional column. Write the augmented
matrix as
$$
 A\in\mathbb F_2^{R\times v},\qquad v=E^2+1.
$$
The menu has $R=O(E^4)$ rows and $z=O(E^4)$ nonzero incidences,
including the right-hand sides. There are only $E^2$ cell incidences
per candidate scale; appending one constant to each row preserves this
bound. Empty rows are allowed. The complete matrix need only be stored
by its nonzero incidences.

Choose $t=v+2$ and draw a matrix $S\in\mathbb F_2^{t\times R}$
with independent uniform entries. Form
$$
                         B=SA.
$$
Reduce $B$ exactly, and acquire a basis $Z$ for its right kernel,
with the basis vectors as columns. Check the sparse product $AZ$.
Accept the reduced basis exactly when $AZ=0$; otherwise redraw $S$.

The certificate is exact. We always have
$$
 \ker A\subseteq\ker B.
$$
Since the columns of $Z$ span all of $\ker B$, the accepted check gives
the reverse inclusion. Thus
$$
 \ker A=\ker B,\qquad \text{rowspan}(A)=\text{rowspan}(B).
$$
The second equality follows because the row space of a finite matrix
over a field is the annihilator of its right kernel. Therefore every
requested output has precisely the same determination status and value
as in the complete original menu. An unresolved vector remains a formal
degree of freedom of these equations; it need not be a second arithmetic
inverse graph. Including the constant column ensures that affine
equations, not just their homogeneous coefficients, are preserved.

## 2. Success on each fixed matrix

Let $r$ be the rank of $A$. For any fixed nonzero
$y\in\text{image}(A)\subseteq\mathbb F_2^R$, the entries of $Sy$
are independent uniform bits. Indeed, one nonzero coordinate of $y$
lets each row's dot product toggle bijectively between zero and one.
Consequently
$$
 \Pr(Sy=0)=2^{-t}.
$$
Failure to preserve the kernel is equivalent to killing some nonzero
vector in this image. A union bound over its $2^r-1$ nonzero vectors gives
$$
 \Pr(\ker B\ne\ker A)
 \le(2^r-1)2^{-t}<\tfrac14,
$$
because $r\le v$ and $t=v+2$. This holds for every fixed input
matrix, independently of how its partition and equations were acquired.
Fresh independent sketches therefore require fewer than $4/3$ attempts
in expectation. If $A=0$, every attempt passes. No numerical rank
estimate or unverified probabilistic answer is used.

## 3. Sparse acquisition gives the improved exponent

Generate and retain the $R$ columns of $S$, each containing $t$ bits.
For every nonzero entry $A_{ij}$, XOR column $i$ of $S$ into column
$j$ of $B$. This constructs $B$ using $O(t(R+z))$ bit operations,
including the random bits. It must use sparse incidence accumulation:
repeated dense length-$v$ additions for every selected source row would
lose the claimed bound.

Exact reduction of the $t\times v$ matrix and construction of its
kernel basis cost $O(v^3)$. To check $AZ=0$, accumulate the relevant
rows of $Z$ for every sparse entry of $A$, at cost $O(zv)$.
Thus one attempt, including its exact acceptance test, costs
$$
                O\bigl(v(R+z)+v^3\bigr)=O(E^6).
$$
The same bound holds in expectation across all attempts. Acquiring the
original graphs and root constants is done once, not once per sketch.
Together with $q$ output span tests, the full bound is
$$
 O\bigl(E^4(k+1)^3+E^6+qE^4\bigr),
$$
plus the input, endpoint and index bookkeeping already charged by the
alignment construction. The first term is bit work for arithmetic;
the last two count binary field operations, which are bit operations.

Retain $S$ and elimination combinations over the $t$ sketch rows, or
an equivalent shared proof DAG. This needs $O(vR+v^2)=O(E^6)$
coefficient/provenance bits, in addition to sparse matrix indices and
input/output storage. Each sketch row refers to original acquired rows;
each eliminated row refers to sketch rows. Expanding every intermediate
combination into an $R$-bit provenance vector would reintroduce an
$O(E^8)$ cost and is not part of this construction. Output certificates
may likewise retain references to this shared representation.

## 4. Compatibility with a bounded outer attempt

A capped outer construction may require a bound on every attempt,
rather than only an expected subroutine cost. Limit each reduction to
$\ell$ sketches. Its failure probability, conditional on any reached
input matrix, is less than $4^{-\ell}$. If the outer construction
calls it at most $B_0$ times, a union bound gives total failure probability
at most $B_0 4^{-\ell}$. Taking
$$
 \ell=\left\lceil\log_4(4B_0)\right\rceil,\qquad B_0\ge1,
$$
keeps this loss at most one quarter with polynomial worst-case capped
work. Completed reductions can return canonical reduced row spaces,
so their mathematical outputs do not depend on successful sketch choices.

If the ideal outer path is determined independently of these fresh inner
coins and uses only those canonical mathematical outputs, the same bound
holds conditional on each ideal path. It then preserves at least three
quarters of any specified set of successful capped paths, rather than
subtracting an unconditional quarter from a possibly tiny success mass.
This is the coupling needed when the outer success probability is only
inverse polynomial.

The improvement concerns elimination in the acquired finite menu.
Polynomial expected factorization still requires sufficiently effective
partitions or updates and their complete expected acquisition/readout
bound. Averaging over sketches does not supply missing arithmetic rows.
