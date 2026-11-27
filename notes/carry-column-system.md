# A streamed quadratic system with one binary carry per column

The public compiler
[carry_column_system.py](../code/carry_column_system.py) replaces the
expanded adder circuit by bounded column equations. It acquires an exact
Boolean solution description with \(O(n\log n)\) variables and
\(O(n^2)\) nonzero terms. Its coefficient modulus has \(O(\log n)\)
bits. This is a representation algorithm, not an evaluator of its
solution count.

## 1. Exact equations and bounds

For a factor-length class \(\alpha,\beta\ge2\), put
\[
 L=\alpha+\beta,\qquad m=\min(\alpha,\beta),\qquad
 b=\lceil\log_2 m\rceil,\quad C=2^b-1,\quad M=2^{b+1}.
\]
Assume \(L\in\{n,n+1\}\), where \(n\) is the bit length of the odd
input \(N\). Let \(x_i,y_j\) be the factor bits, and write
\[
 S_k=\sum_{i+j=k}x_i y_j,\qquad
 c_k=\sum_{t=0}^{b-1}2^t z_{k,t}\quad(1\le k<L),
 \qquad c_0=c_L=0.
\]
Every \(x_i,y_j,z_{k,t}\) is Boolean. Pin the leading and low bits of
both factors to one. For each column \(0\le k<L\), impose
\[
               S_k+c_k\equiv N_k+2c_{k+1}\pmod M.           \tag{1}
\]
These are quadratic polynomials in the Boolean variables, with the
carry bits appearing linearly.

The equation is exact as an integer equality. Indeed,
\[
 0\le S_k+c_k\le m+C\le2C+1<M,
 \qquad0\le N_k+2c_{k+1}\le2C+1<M.
\]
Thus the residue comparison has no aliases. The bounded congruence
principle is already checked in
[ModularConjunction](../formalization/Wimmelbilder/ModularConjunction.lean).
The domain restriction to Boolean variables is essential; the compiler
does not ask for every solution over \(\mathbb Z/M\mathbb Z\).

Multiplying the exact column equations by \(2^k\) and summing cancels
all internal carries. The endpoints are zero, so
\[
 \sum_{k<L}2^k S_k=\sum_{k<L}2^kN_k=N.
\]
The left side is \(xy\), by the product expansion. The general weighted
carry telescope is Lean-checked in
[CarryColumns](../formalization/Wimmelbilder/CarryColumns.lean).
Its specialization to the binary product expansion is an ordinary proof.

Conversely, multiplying two bit strings gives the unique recurrence
\(c_{k+1}=\lfloor(S_k+c_k)/2\rfloor\). Since \(S_k\le m\), induction
gives \(c_k<m\); hence every genuine carry fits in the declared
\(b\) bits. The elementary carry bound is also Lean-checked in
`CarryColumns`. When \(xy=N\), the output bits match and all equations
hold. For fixed operands, each next carry is forced by the exact column
equality, and its binary encoding is unique. Thus accepted assignments
and ordered factor pairs in the length class are in bijection. No even
auxiliary multiplicity can erase a count parity.

## 2. Acquisition cost and what the encoding changes

There are exactly
\[
 V=L+(L-1)b
\]
Boolean variables and \(L\) quadratic column equations, together with
the four leading/oddness pins. The coefficient stream has
\[
 \alpha\beta+2(L-1)b+\operatorname{popcount}(N)                \tag{2}
\]
terms: all partial products, two occurrences of each internal carry bit,
and the nonzero constants. One column has at most \(m+2b+1\) terms.
All coefficients and variable labels have \(O(\log n)\) bits. Explicit
stream acquisition therefore has \(O(n^2\log n)\) description-bit cost,
with only one column retained at a time. Diagnostic assignments and
serialization storage are additional and are reported separately in
the executable scope.

These are sparse polynomial descriptions, not explicit truth tables.
A column may involve \(O(n)\) operand bits. Materializing its Boolean
indicator table can be exponential. The acquired small variable count
and quadratic degree therefore do not imply a polynomial tensor
contraction. The existing affine-parity backend does not directly
accept these nonlinear modular column predicates.

There are also two distinct notions of precision. The desired factor
readout needs a solution count modulo two. Equation (1) uses modulus
\(M\) to preserve the integer arithmetic. Reducing its coefficients
modulo two removes the outgoing carry term and changes its solution
set. Such a reduction is not a parity-preserving transformation of
the original counting problem.

## 3. A carry-free window description

The bounded carries can alternatively be eliminated in the coefficient
ring before counting. Extend \(N_k,S_k\) by zero beyond the last column.
Define the public quadratic residue functions
\[
 R_k(x,y)=\left[\sum_{j=0}^{b}2^j(N_{k+j}-S_{k+j})\right]_M.
                                                                    \tag{3}
\]
Backward substitution in (1) gives this formula because \(2^{b+1}=0\)
in \(\mathbb Z/M\mathbb Z\). Conversely these functions satisfy
\[
 R_k\equiv N_k-S_k+2R_{k+1}\pmod M,
 \qquad R_L=0.
\]
It follows that the factor relation is equivalently
\[
                 R_0=0,\qquad R_k\le C\quad(1\le k<L),      \tag{4}
\]
alongside the input bit pins. The bounds in Section 1 turn these
congruences back into the exact column equalities. This gives an
ordinary, exact count-preserving description on just the operand bits.
Each quadratic function uses at most \(b+1\) consecutive multiplication
columns; explicitly listing every such window uses \(O(n^2\log n)\)
terms, or the column lists can be shared.

Equations (3)–(4) are not yet a counting algorithm. They replace carry
bits by interval tests on structured quadratic residues. Efficiently
evaluating their joint parity is a concrete next question. The current
producer streams (1), not this optional window expansion, and no
numerical window-evaluation claim is made here.

## 4. Bounded and actual-size checks

The [small checks](../code/results/carry-column-checks.json) enumerate
36,928 candidate carry assignments across four declared small length
classes. Exactly the correct factor pairs survive, each with its unique
ordinary carry assignment. Input-size and term caps are checked before
streaming.

The [large streams](../code/results/carry-column-large.json) use the
existing certified inputs in `code/fixtures/orders-inputs.json`.
The compiler receives only \(N\) and the public balanced length class.
The known factors are used solely to check the acquired equations, and
a second diagnostic flips bit one of the first factor. These are actual
coefficient streams, not dimension-only estimates and not factoring runs.

| Input bits | Factor lengths | Carry bits | Coefficient modulus | Variables | Acquired terms | Largest streamed column |
|---:|---:|---:|---:|---:|---:|---:|
| 2048 | 1024, 1024 | 10 | 2048 | 22518 | 1090516 | 1044 |
| 4096 | 2048, 2048 | 11 | 4096 | 49141 | 4286450 | 2070 |

The factor diagnostics satisfy every equation. The altered assignments
violate respectively 512 and 1044 columns. Recorded stream times were
approximately 0.44 and 1.84 seconds; these include hashing and both
diagnostic evaluations and are observations, not complexity guarantees.
No solution search, parity evaluation or new factor acquisition occurs
in these runs. All numerical records remain outside the manuscript.

```sh
python3 code/carry_column_system.py checks
python3 code/carry_column_system.py large
```
