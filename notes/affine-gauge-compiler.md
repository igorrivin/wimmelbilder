# An exact affine-parity gauge compiler

This note gives a constructive class of tensor networks whose contraction
modulo four reduces to affine linear algebra. It also identifies the exact
local failure of the most direct attempt to put a standard binary multiplier
in that class. The failure concerns a specified tensorization and invertible
two-dimensional changes of basis. It does not exclude a different
tensorization, larger fused tensors, elimination, auxiliary variables, or
another tractable parity class.

The implementation is
[`code/affine_gauge_search.py`](../code/affine_gauge_search.py), with bounded
checks in
[`code/results/affine-gauge-search-checks.json`](../code/results/affine-gauge-search-checks.json).
The linear-time library compiler and the separately capped general search
have different interfaces and complexity claims.

## 1. The sufficient contraction class

Let a closed binary-edge network have tensors over \(\mathbb Z/4\mathbb Z\).
Suppose that each tensor's reduction modulo two is the indicator of an
affine subset of its incident Boolean variables, with the empty set allowed.
Choose its canonical zero-one lift \(A_v\). The local table has the unique
decomposition

\[
T_v=A_v+2B_v,\qquad B_v\in\{0,1\}^{\text{local assignments}}.
\]

The division by two here is an explicit four-entry lookup on the local
coefficient, not inversion of two in the coefficient ring. Expanding the
product gives

\[
Z=\sum_x\prod_v A_v(x)
 +2\sum_v\sum_x B_v(x)\prod_{u\ne v}A_u(x)\pmod4.                 \tag{1}
\]

The first sum counts the solutions to one affine Boolean system. If it is
consistent with nullity \(d\), its contribution is \(2^d\bmod4\).
For an insertion at \(v\), enumerate its local assignments on which
\(B_v=1\), pin the corresponding edge variables, and solve the affine
system from all other vertices. Only its parity is needed: it is one
exactly when the pinned system has a unique solution. Repeated occurrences
of one edge at a vertex must be pinned consistently.

For constant maximum arity this uses \(O(V)\) Gaussian eliminations on
\(O(V+E)\) variables and constraints, plus local table work. For example,
a straightforward dense implementation takes
\(O(V(V+E)^3)\) Boolean operations. There is no growing precision or
division by an even number. Arity \(O(\log(V+E))\) also suffices when the
explicit local tables and their total size remain polynomial.

The finite expansion (1) is separately formalized as
`zmod_four_contraction_expansion` in
[`SquareZeroContraction.lean`](../formalization/Wimmelbilder/SquareZeroContraction.lean).
That theorem leaves the contractions unevaluated. The affine recognition,
Gaussian algorithm and gauge classification below are ordinary proofs;
the companion [shared Gaussian evaluator](affine-mod4-contraction.md)
now implements these counts, reusing outside equations across all
insertions. The gauge compiler's output is accepted by that evaluator.

## 2. The six binary bases

Write

\[
I=\begin{pmatrix}1&0\\0&1\end{pmatrix},\quad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
L=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
U=L^T.
\]

The six elements of \(\operatorname{GL}_2(\mathbb F_2)\) partition into

\[
\mathcal C_0=\{I,X\},\qquad
\mathcal C_L=\{L,XL\},\qquad
\mathcal C_U=\{U,XU\}.                                      \tag{2}
\]

For a contracted edge choose a matrix \(M\) on one endpoint and
\(M^{-T}\) on the other. This preserves the contraction. In particular,

\[
\mathcal C_0^{-T}=\mathcal C_0,\qquad
\mathcal C_L^{-T}=\mathcal C_U.                              \tag{3}
\]

The matrices displayed above have determinant \(1\) or \(-1\) as integer
matrices. They are therefore invertible modulo four. To implement the
gauge over the actual coefficient ring, use the displayed zero-one matrix
at the first endpoint and its **modulo-four inverse transpose** at the
second. Merely lifting both endpoint matrices from their binary entries
need not preserve a modulo-four contraction. The implementation uses the
actual inverse transpose, which can have entries three.

Conversely, every invertible two-by-two matrix modulo four reduces to
one of these six binary matrices. Thus an impossible binary-parity gauge
also excludes every invertible modulo-four gauge on the same edge layout.

## 3. Complete local classification

Use the leg order \((x,y,z)\) and the zero-one tensors

\[
C(x,y,z)=[x=y=z],\qquad
Q(x,y,z)=[z=x+y\pmod2],\qquad
A(x,y,z)=[z=xy].
\]

For independently chosen invertible binary matrices on their three legs,
the complete affine-support classifications are

\[
\begin{array}{c|ccc}
\text{tensor}&\text{first leg}&\text{second leg}&\text{third leg}\\ \hline
C&\mathcal C_0&\mathcal C_0&\mathcal C_0\\
Q&\mathcal C_0&\mathcal C_0&\mathcal C_0\\
A&\mathcal C_L&\mathcal C_L&\mathcal C_U.
\end{array}                                                   \tag{4}
\]

Each row denotes a Cartesian product, with exactly eight valid triples.
Every scalar or unary binary tensor already has affine support after any
invertible basis change, including the zero tensor.

Here is a proof of completeness, independent of the finite checks. All
three flattenings of \(C\) have rank two, as do those of \(Q\). An affine
three-bit relation with rank two on every one-versus-two cut must be
either a complementary pair of points or an even/odd parity plane.
Indeed, an affine line must vary in all three coordinates; a plane whose
defining equation omits a coordinate has a free tensor leg and hence a
rank-one flattening. Singleton and full supports likewise cannot occur.

For a three-leg tensor with matrix slices \(T_0,T_1\), consider the
determinant pencil
\(\det(sT_0+tT_1)\). Basis changes in the two matrix legs multiply it by
a nonzero scalar, and a change in the remaining leg makes an invertible
linear substitution in \((s,t)\). For a complementary pair the pencil is
\(st\); for a parity plane it is \((s+t)^2\). They have respectively two
and one singular projective directions over \(\mathbb F_2\), so they
cannot be interchanged.

Consequently a basis taking \(C\) to affine support must preserve the
two coordinate root lines of this pencil at each leg. Over
\(\mathbb F_2\) these are precisely the permutation matrices \(I,X\).
For \(Q\), the basis must preserve the unique direction \((1,1)\),
whose stabilizer in \(\operatorname{GL}_2(\mathbb F_2)\) is again
\(\{I,X\}\). This proves the first two rows of (4).

Finally, direct tensor multiplication over \(\mathbb F_2\) gives

\[
A=(L\otimes L\otimes U)C.                                  \tag{5}
\]

Since \(L^2=U^2=I\), the first row of (4) applied to (5) gives exactly
its third row.

## 4. A linear-time compatibility algorithm

Consider any network whose tensors, after reduction modulo two, belong
to the library in (4), together with scalar and unary tensors. Tensor
entries modulo four may otherwise be arbitrary.

Assign the allowed basis set in (4) to each incident leg. On an edge
whose endpoint sets are \(S,T\), test

\[
S\cap T^{-T}\ne\varnothing.                                \tag{6}
\]

The network admits an affine-parity gauge **if and only if** every edge
passes (6). Necessity follows from (4). For sufficiency, independently
choose an element of each intersection. There is no further condition at
a vertex because every allowed tuple in (4) is a Cartesian product.

This is \(O(V+E)\) scalar operations, including the constant-size
modulo-four transforms. Input normalization additionally costs the time
to read and reduce the supplied coefficients; for already represented
modulo-four tables it is linear in their size. The API
`library_gauges` implements this algorithm and returns either a complete
gauge, an impossible-edge certificate, an explicit unsupported local
parity, or a resource limit. An unsupported parity is not declared
impossible.

A positive class is an AND network in which every internal AND-to-AND
edge joins an output to an input. Arbitrary unary boundaries and directed
cycles are permitted. Such networks admit (1), including arbitrary even
perturbations of all their entries. Independent COPY/XOR components also
pass. An AND input-to-input or output-to-output edge fails; an edge from
any AND leg to any COPY or XOR leg also fails.

Thus the standard two-bit schoolbook multiplier, expanded into AND,
XOR and explicit three-way fanout tensors, fails before any search. Its
partial-product AND gates meet COPY fanouts. Fixing its output bits by
unary pins does not change that local incompatibility in the uneliminated
network. This is a statement about that expansion. Absorbing pins or
eliminating vertices changes the object to which the test applies.

For general supplied local tables of arity at most four,
`solve_gauges` instead lists all \(6^h\) local possibilities, enforces
arc consistency, and performs capped backtracking when necessary. Its
worst-case complexity is exponential. A search cap returns
`resource_limit`, never an impossibility conclusion. Equality wires,
which are outside the linear-time library API, are covered by this
bounded general interface.

## 5. One natural fusion still has a certificate of failure

Fuse an AND output with a COPY tensor, leaving the four-leg tensor

\[
F(a,b,z_1,z_2)=[z_1=z_2=ab].                                \tag{7}
\]

Across the cut \((a,z_1)\mid(b,z_2)\), with rows and columns in
lexicographic binary order, its matrix is

\[
\begin{pmatrix}
1&0&1&0\\
0&0&0&0\\
1&0&0&0\\
0&0&0&1
\end{pmatrix},
\]

of rank three over \(\mathbb F_2\).

Every nonempty affine-support indicator has a power-of-two rank across
every cut. To see this, fix the left variables. Each nonempty row fiber
is a coset of the same right-hand kernel. Two such fibers are identical
or disjoint. The distinct fibers themselves form an affine quotient,
so their number is a power of two. Their disjoint nonzero indicator
rows are linearly independent over \(\mathbb F_2\), giving that rank.
The empty relation has rank zero.

Invertible leg changes preserve each cut rank. Therefore (7) cannot have
affine parity support under **any** invertible binary leg gauges. This
rules out this specific one-step fusion repair, not arbitrary larger
fusions or elimination schemes.

## 6. Bounded checks and remaining construction problem

Run the self-contained checks with

```sh
python3 code/affine_gauge_search.py \
  --output code/results/affine-gauge-search-checks.json
```

The saved output includes all 1,998 gauge tuples across the listed local
tensors. A second affine test uses closure under
\(x\mathbin\oplus y\mathbin\oplus b\), independently of the rank/cardinality
test used by the solver. All 307 nonempty affine four-bit relations are
checked across three two-versus-two cuts, giving 921 rank checks. The
linear-time compiler agrees with the general solver on all 81 ways to
join two COPY/XOR/AND gates: 40 compatible and 41 incompatible.

Nine network controls include compatible AND chains and cycles, a
modulo-four perturbed chain, the forbidden gate connections, the fused
tensor (7), and open-output and fixed-output two-bit multipliers. The
three compatible controls preserve their literal modulo-four
contractions under the computed gauges. Sixteen input pairs independently
check the multiplier's gate-level product semantics. Seven cap controls
return resource limits. Logical local-tuple coverage is recorded
separately from actual CSP row tests, because identical local tensor
classifications may be cached.

These checks acquire no factor-counting oracle. They supply a complete
compiler for the stated tractable class and an exact reason that the
unmodified standard multiplier is outside it. A useful next construction
must change the tensorization, eliminate or regroup the obstructing
patches, or supply another parity class for which both the base and
single-insertion contractions in (1) are polynomially evaluable.
