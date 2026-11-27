# Reverse differentiation after acquiring a residue contraction circuit

The [reference implementation](../code/reverse_moment_contraction.py) acquires
one formal arithmetic circuit from the fixed shared-residue elimination
schedule. Two forward/reverse evaluations then give all first moments and a
selected row of second moments. They recover a checked factor of \(15\) on the
actual complete proper-factor network.

The distinction between acquiring and evaluating the circuit is essential.
Writing \(A\) for its acquisition work and \(W\) for the final number of
arithmetic gates, the readout uses \(A+O(W+n)\) operations in the model that
counts acquisition separately and treats the subsequent one- or two-bit
coefficient operations as constant cost. Integer indexing and graph metadata
have their own bit-length costs. A small final \(W\) does not imply small \(A\).
In the saved \(N=15\) control, the final circuit has only seven arithmetic gates,
but its acquisition traverses 44,086 joined assignments and makes 91,844
symbolic arithmetic requests.

## 1. The polynomial being acquired

For a shared-digit network with admitted assignments \(S\), attach the formal
unary weight \(1+t_i\) when first-factor bit \(i\) is one, and weight \(1\)
otherwise. Each bit's weight is attached once to its existing digit variable.
The circuit computes the polynomial

\[
 F(t_0,\ldots,t_{n-1})
 =\sum_{s\in S}\prod_{i:x_i(s)=1}(1+t_i)
 \quad\text{in }\mathbb F_2[t_0,\ldots,t_{n-1}].                 \tag{1}
\]

The unique accumulator and interval-state extension of each digit assignment
is the same one used by the
[published shared-residue construction](shared-residue-network.md). Moduli
that do not meet the integer no-aliasing bound still give a valid polynomial
for their modular conjunction; they are not silently interpreted as
integer-factor constraints.

Finite variable elimination is an identity in any commutative ring. Therefore
the same fixed elimination order gives (1) when table entries are wire IDs
rather than evaluated scalars. Each expanded assignment contributes every
original weight once, so (1) is multilinear. This is a property of the
constructed network polynomial, not an assumed Boolean identity imposed on
arbitrary intermediate circuits.

The implementation uses only these formal simplifications:

- multiplication by the constant wires zero or one;
- addition of the constant zero;
- addition of two identical wires, which is zero in characteristic two.

It never evaluates a wire at \(t=0\) during acquisition. In particular, a
product of a wire with itself is retained. The polynomial \(t^2\) has zero
formal derivative in characteristic two, whereas replacing it by \(t\) would
give derivative one. This distinction is included as an explicit check.
Exact constant-zero intermediate tables may be discarded because they are
zero polynomials. Scalar-zero values of nonconstant wires may not be.

## 2. Two reverse evaluations

At zero,

\[
 F(0)=|S|\pmod2,\qquad
 \partial_i F(0)=a_i=\sum_{s\in S}x_i(s)\pmod2.                \tag{2}
\]

One ordinary forward sweep evaluates every node in \(\mathbb F_2\). Set the
adjoint of the output to one and all others to zero. In reverse topological
order the rules are

\[
\begin{array}{lll}
v=a+b:&\overline a\mathrel{+}=\overline v,&
       \overline b\mathrel{+}=\overline v,\\
v=ab:&\overline a\mathrel{+}=\overline v\,b,&
       \overline b\mathrel{+}=\overline v\,a.
\end{array}                                                 \tag{3}
\]

Both contributions are applied even when the two children are the same wire.
Addition in (3) is XOR. The input adjoints give every \(a_i\) simultaneously.

Choose \(i\) with \(a_i=1\). Reuse the same circuit for a forward/reverse
evaluation over the dual-number ring

\[
 Q=\mathbb F_2[u]/(u^2),
 \qquad t_i=u,\quad t_j=0\ (j\ne i).                          \tag{4}
\]

A dual coefficient \(c_0+c_1u\) occupies two bits, and multiplication is

\[
 (a_0+a_1u)(b_0+b_1u)
 =a_0b_0+(a_0b_1+a_1b_0)u.                                  \tag{5}
\]

The \(j\)-th input adjoint is exactly

\[
 \partial_jF(ue_i)
 =a_j+u\,\partial_i\partial_jF(0).                            \tag{6}
\]

For \(j\ne i\), the coefficient of \(u\) is
\(b_{ij}=\sum_s x_i(s)x_j(s)\). The formal Hessian diagonal is zero; the
desired moment diagonal is instead \(b_{ii}=a_i\), since \(x_i\) is a bit.
The implementation replaces that diagonal entry explicitly.

On the distinct-semiprime promise, the complete proper-factor network has
the two assignments \((p,q)\) and \((q,p)\). Some \(a_i=p_i+q_i\) is one, and
the moment row

\[
 (b_{ij})_j=(p_i p_j+q_i q_j)_j
\]

is the bit vector of exactly one factor. The public recovery routine verifies
the resulting proper divisor. It does not certify the semiprime promise, and
it does not infer a count from a resource exit. An absent isolating moment is
reported separately.

## 3. Arithmetic work, acquisition, and storage

Let \(G=W+n+2\) be the total node count, including the input nodes and the two
constant nodes; unused nodes may be present. If the circuit has \(W_+\)
addition gates and \(W_\times\) product gates, one forward/reverse evaluation
uses exactly

\[
 3W_\times\text{ coefficient multiplications},\qquad
 3W_+ +2W_\times\text{ coefficient additions}.                 \tag{7}
\]

There are also \(O(G+n)\) initialization and output-bit operations. Each
coefficient has at most two bits. Thus both evaluations together add
\(O(W+n)\) coefficient bit operations after acquisition. This improves the
post-acquisition coefficient cost over carrying \(n\)-bit moment coefficients
through every gate; it does not supply the circuit for free.

Acquisition work \(A\) includes validation, all joined assignments, factor
index construction, symbolic arithmetic requests (including requests that
fold to existing wires), incidence and scope processing, intermediate tables,
and the recorded hashes. The saved counters separate joined assignments,
mixed-radix index updates, symbolic requests, incidence-factor visits,
scope-membership upper counts, projection entries, and hashed output entries.
Scope unions and ordering, source/graph hashing, and trace metadata are
ordinary additional index work, not one- or two-bit coefficient operations.
Mixed-radix multiplication and comparison must be charged at the bit lengths
of their indices. Graph traversal likewise addresses wires with
\(O(\log(G+1))\)-bit IDs. The \(A+O(W+n)\) coefficient/node-operation statement
is not an assertion of a unit-cost integer bit model.

Each node has a constant-size opcode and at most two earlier wire IDs, so
the canonical graph metadata uses \(O(G\log(G+n+1))\) bits. The forward-value
and adjoint tapes use \(O(G)\) coefficient bits, and output vectors use
\(O(n)\). This full tape is retained; reverse differentiation is not a
constant-storage procedure. The implementation's preflight also charges the
input-validation map and temporary coefficient slots.

During acquisition, all immutable source entries, live intermediate wire
tables, a pending output table, 128 temporary wire slots, and the growing
graph are included in a logical payload bound. A reserved wire-ID width from
the node cap is used before allocations. The reported canonical graph size
uses its actual node count. These are fixed-width payload bounds, not Python
object overhead or process RSS. Retained source/trace diagnostics and their
JSON serialization are separate from the post-acquisition evaluation tape.

Explicit caps cover width, source size, variable domains, joined assignments,
output entries, index updates, elimination steps, arithmetic requests, nodes,
edges, graph/tape bits, and live acquisition bits. Pin and weight table sizes
are preflighted before allocation. An unfinished acquisition returns no
circuit; an unfinished reverse evaluation returns no gradient. Recovery
propagates either kind of failure as inconclusive, including a cap reached
only on the second evaluation.

This gives a genuine readout improvement for a supplied or already acquired
small circuit. The general factoring problem still requires a bound on
\(A\), on the intermediate tables, and on the circuit acquired from the
arithmetic network. Nothing here proves those bounds polynomial.

## 4. Actual bounded controls

Run from the repository root:

    python3 code/reverse_moment_contraction.py checks \
      --output code/results/reverse-moment-checks.json

The [saved results](../code/results/reverse-moment-checks.json) bind the new
source and the frozen residue, packed-moment, and parity-protocol dependencies
by SHA-256. The declared suite contains eight residue-network controls
covering 861 literal candidate pairs, the same small cases used by the
[packed-moment implementation](residue-moment-contraction.md).

For each control, the final circuit is independently expanded using ordinary
integer exponent tuples. Its entire polynomial is compared with the literal
assignment polynomial (1). First derivatives and the selected mixed row are
also compared with literal moments and actual packed-moment contractions.
The suite includes oriented unsatisfiable intervals, restricted bit pins,
and an insufficient-modulus model.

Six additional formal-polynomial controls cover a square, a mixed product,
identical-wire cancellation, constants plus mixed terms, repeated-child
reverse contributions, and a disconnected constant-zero component. All
16 dual products are compared with the published packed algebra. Twelve
acquisition caps, four evaluation caps, and three recovery-level cap routes
are retained.

For the complete \(N=15\) network, the polynomial is

\[
 F=(1+t_0)(1+t_1)+(1+t_0)(1+t_2)
  =t_1+t_2+t_0t_1+t_0t_2.                                   \tag{8}
\]

The first gradient is \((0,1,1,0)\). Selecting \(i=1\), the dual gradient is
\((u,1,1,0)\), so its mixed moment row, with the corrected diagonal, is
\((1,1,0,0)\). This yields the checked divisor \(3\).

| Quantity | Recorded \(N=15\) value |
|---|---:|
| Circuit acquisitions | 1 |
| Acquisition joined assignments | 44,086 |
| Acquisition index updates | 151,654 |
| Acquisition symbolic arithmetic requests | 91,844 |
| Final nodes / arithmetic gates / directed edges | 13 / 7 / 14 |
| Two forward/reverse evaluations: coefficient bit-work bound | 381 |
| Peak logical acquisition payload | 168,780 bits |
| Peak post-acquisition graph/evaluation tape | 375 bits |

The earlier two packed contractions traverse 88,172 joined assignments.
The new method traverses the elimination schedule once, retains its circuit,
and then differentiates it. The 13-node output must not be confused with the
cost of discovering it through those 44,086 joins. Timings are scoped in each
record and are not an asymptotic benchmark. The largest integer in the suite
is \(77\); no large factorization or large contraction is attempted.

## 5. What Lean checks

[ReverseDifferentiation.lean](../formalization/Wimmelbilder/ReverseDifferentiation.lean)
checks three identities for fixed addition/multiplication expressions over a
commutative ring: the exact square-zero expansion, the pairing between
input-adjoint pullback and forward directional derivative, and its
output-adjoint-one specialization. The theorem names are
arithmetic_square_zero_expansion, arithmetic_pullback_pairing, and
arithmetic_gradient_directional.

[MomentReadout.lean](../formalization/Wimmelbilder/MomentReadout.lean) checks
the selected mixed-row readout for supplied two-point bit vectors. These
formal identities support the algebraic argument. They do not verify this
Python DAG implementation, its shared-wire tape, its acquisition counters,
or a polynomial-time factoring algorithm. Those implementation comparisons
are the explicit bounded checks above.
