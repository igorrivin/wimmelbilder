# Shared exact contraction modulo four

We now have an evaluator for explicit local tensors whose odd support is
affine over the Boolean variables. This is a proved tractable class, not a
representation theorem for the multiplication circuit. The implementation
is [affine_mod4_contraction.py](../code/affine_mod4_contraction.py), preceded
when applicable by the [local gauge compiler](affine-gauge-compiler.md).

## The algebra and the affine counts

Let there be \(w\) declared Boolean variables and \(V\) explicit tables
\(T_v\), of arities \(h_v\). Suppose each odd support is affine, allowing
the empty set. Reduce coefficients modulo four and write
\[
 T_v=A_v+2B_v,
\]
where \(A_v\) is the zero-one indicator of that support and \(B_v\) is a
zero-one local table. This decomposition uses a four-entry lookup, not
division by two in a ring. Then
\[
 Z(T)=Z(A)+2\sum_v\sum_x B_v(x)\prod_{u\ne v}A_u(x)\pmod4.       \tag{1}
\]
Products with two corrections vanish. Equation (1) is Lean-checked in
[SquareZeroContraction](../formalization/Wimmelbilder/SquareZeroContraction.lean).

Write the support constraints of each table as affine Boolean equations.
The base count is zero if inconsistent and otherwise \(2^{w-r}\bmod4\),
where \(r\) is the rank. For insertion \(v\), retain all other equations.
For each local assignment with \(B_v=1\), pin those \(h_v\) variables.
The pinned fiber contributes odd parity exactly when it has a unique
solution. The fibers are disjoint, so adding their parities gives the
insertion count needed in (1).

The fiber-parity statement is Lean-checked in
[AffineFiberParity](../formalization/Wimmelbilder/AffineFiberParity.lean).
The Gaussian evaluator and its costs are ordinary algorithmic proofs.
All declared variables remain in the rank/nullity computation, including
variables freed by removing a table. An inconsistent base must not cause
an early zero answer: deleting one contradictory table can leave a
nonzero even correction. If the outside system has nullity greater than
\(h_v\), every pinned fiber is even, so that insertion may be skipped.

## Sharing all the outside systems

Store a triangular Gaussian basis with rollback. Recursively split the
list of tables into two nearly equal intervals. At the node for interval
\(I\), the maintained basis contains exactly the equations outside
\(I\). To visit one child, insert the sibling's equations; restore the
saved basis afterward. At leaf \(v\), this is precisely the system with
table \(v\) removed. Local pins are inserted and rolled back similarly.

If \(R\) is the total number of support equations, the entire outside
traversal inserts at most
\[
                 R\lceil\log_2\max(1,V)\rceil
\]
rows. Each row is inserted once per ancestor of its table, rather than
once for every other table. Including the base count and all local pins,
the insertion bound is
\[
 R\bigl(1+\lceil\log_2\max(1,V)\rceil\bigr)
       +\sum_v h_v\lvert\operatorname{supp}B_v\rvert.           \tag{2}
\]
One insertion uses at most \(w\) XORs on \(w+1\) bits. Thus a conservative
bit bound, apart from input normalization, affine recognition and index
bookkeeping, is
\[
 O\!\left((w+1)^2
   \left[R(1+\log(V+1))+\sum_v h_v2^{h_v}\right]\right).        \tag{3}
\]
Recognition is polynomial in each explicit table size: subtract one
support point, row-reduce the resulting vectors, and test whether support
cardinality equals the size of their span. Equation construction is also
polynomial. The algorithm is therefore polynomial in the declared
variable count, table description length and coefficient bit length.
Constant arity is sufficient; logarithmic arity is also allowed when the
total explicit table size is polynomial. No global assignment cube is
enumerated by the evaluator.

The basis occupies \(O((w+1)^2)\) bits, with \(O(R(w+1))\) cached equation
bits and polynomial local-table and rollback storage. The implementation
records row insertions, bitset XORs and their bit lengths separately.
Its logical storage bound is not a measurement of Python object memory.
Resource exits and unsupported parity are distinct from a computed zero.

## Boundary queries and the remaining arithmetic construction

Unary Boolean pins have affine support. Consequently a supplied
representation in this class can support prefix queries by adding unary
pins, provided it preserves the original open boundary and uses the
corresponding transformed boundary vectors when gauges are present.
A representation for the closed scalar alone does not supply this
interface.

What remains is to construct such a boundary-preserving representation
for multiplication, or another class with a polynomial evaluator. The
fixed-layout AND/COPY gauge obstruction does not exclude elimination
using the known product. The [reciprocal interval formulation](arithmetic-parity-frontier.md)
is a concrete next construction: it eliminates one factor but leaves a
carry-dependent interval count.

## Reproducible controls, outside the manuscript

The saved [small checks](../code/results/affine-mod4-checks.json) include
662 literal cases: 598 completed affine-supported cases and 64
unsupported cases. They cover all four residues, 88 nonzero repairs of
inconsistent bases, four gauge integrations, nine resource exits and
four malformed inputs. The self-loop adapter first identifies repeated
incidences; the core accepts distinct local variable indices.

The [large controls](../code/results/affine-mod4-large.json) are connected
systems with 2048 and 4096 **Boolean variables**. They are not semiprime
factorization runs. Upper-triangular chains return 3, and contradictory
base systems repaired by an even insertion return 2; an independent
two-state transfer calculation checks each answer. The 4096-variable
chain inserts 49,152 outside rows and 8,190 pin rows, with 8,415,219
bitset XORs. Its recorded run took approximately 6.23 seconds. Those
observations test the evaluator and accounting, not the missing
multiplication representation.

```sh
python3 code/affine_mod4_contraction.py checks
python3 code/affine_mod4_contraction.py large
```
