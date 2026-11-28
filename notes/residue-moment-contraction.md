# Two moment contractions of a shared residue network

The [reference implementation](../code/residue_moment_contraction.py) contracts
the published [shared-digit residue network](shared-residue-network.md) over two
small coefficient algebras. It obtains all first moments in one pass and a
selected row of second moments in another. On the complete proper-factor
network for \(N=15\), these two actual contractions recover \(3\). They replace
five scalar parity contractions on the same network and variable order.

This shares loops and intermediate index structure. The coefficient arithmetic
is larger, and the elimination width remains an explicit, capped cost. There is
no claim that the contraction has polynomial width, that two passes are always
faster in elapsed time, or that these bounded controls factor large integers.

## 1. The two coefficient algebras

Let \(S\) be the assignments admitted by a Boolean constraint network, and let
\(x_j(s)\) be bit \(j\) of the first factor. In the supplied residue network,
each valid factor-digit assignment has exactly one extension to the accumulator
and interval states. Thus contracting its Boolean indicator tensors counts
these assignments without extra multiplicities. Additional unary bit pins
retain their ordinary shared-variable meaning.

For \(n\) observed bits, put

\[
D=\mathbb F_2[\epsilon_0,\ldots,\epsilon_{n-1}]
  /(\epsilon_i\epsilon_j:0\le i,j<n).
\]

Attach the unary weight \(1+x_j\epsilon_j\) to the existing digit containing bit
\(j\). No new factor-digit variable is created. The contraction is

\[
Z_D=\sum_{s\in S}\prod_j(1+x_j(s)\epsilon_j)
   =|S|+\sum_j a_j\epsilon_j,\qquad
a_j=\sum_{s\in S}x_j(s)\pmod2.
\]

Equation (1).

The implementation packs these \(n+1\) coefficients into one nonnegative
integer: bit zero is the scalar, and bit \(j+1\) is the coefficient of
\(\epsilon_j\). Addition is XOR. Writing a coefficient as \(a+v\), with scalar
\(a\in\mathbb F_2\) and nilpotent vector \(v\), multiplication is

\[
(a+v)(b+w)=ab+aw+bv.
\]

Equation (2).

Choose an index \(i\) for which \(a_i=1\). For the second pass use

\[
D_i=\mathbb F_2[\epsilon_j:j\ne i]/(\epsilon_j\epsilon_k),
\qquad E_i=D_i[u]/(u^2).
\]

Give bit \(i\) the weight \(1+x_i u\), and other bits the weights
\(1+x_j\epsilon_j\). This yields

\[
Z_{E_i}=|S|+a_i u+\sum_{j\ne i}a_j\epsilon_j
       +\sum_{j\ne i}b_{ij}u\epsilon_j,
\qquad b_{ij}=\sum_{s\in S}x_i(s)x_j(s)\pmod2.
\]

Equation (3).

The diagonal is \(b_{ii}=a_i\). Each \(D_i\) block has dimension \(n\), so the
packed second coefficient has exactly \(2n\) bits. With low block \(A\) and high
block \(B\), it represents \(A+uB\), and

\[
(A+uB)(C+uD)=AC+u(AD+BC).
\]

Equation (4).

This uses three applications of (2), with no quadratic list of mixed
coefficients. Both multiplication algorithms use \(O(n)\) bit operations;
XOR addition also has that bound. A bit above the represented factor digits
is identically zero and therefore receives the scalar weight \(1\).

## 2. Recovery and the formal boundary

On the promise \(N=pq\) with distinct primes, the exact proper-factor network
on \([2,N-1]^2\) admits exactly \((p,q)\) and \((q,p)\). Hence
\(a_j=p_j+q_j\). Some \(a_i\) is one. Exactly one of \(p_i,q_i\) is one, and

\[
(b_{ij})_j=(p_i p_j+q_i q_j)_j
\]

is precisely the bit vector of that factor. This is the moment form of the
[two-pin parity recovery](parity-isolation.md). The checked Lean module
[MomentReadout.lean](../formalization/Wimmelbilder/MomentReadout.lean) supplies
`moment_anchor_bits`, `moment_row_readout`, `moment_row_is_one_vector`, and
`moment_diagonal` for supplied vectors over `ZMod 2`. It does not formalize
the packed Python representation, this elimination implementation, or a
polynomial-time acquisition claim.

`recover_moments` requires the complete proper-factor interval interface and
the builder's sufficient no-aliasing condition. It actually performs the two
contractions, checks that their shared first coefficients agree, reconstructs
the integer represented by the mixed row, and verifies a proper divisor before
returning it. The code does not certify the semiprime promise. An all-zero
first-moment vector is reported as `no_isolating_moment`; a resource exit is
`oracle_inconclusive`, with no count inferred from it. A separate check forces
the first pass to finish and the second to exhaust its coefficient-work cap.

## 3. Elimination, zero tests, and accounting

The new backend follows the same fixed variable order as
[shared_residue_network.py](../code/shared_residue_network.py). It forms each
incident factor's joint index, multiplies its packed values, sums the eliminated
variable by XOR, and stores the output table. It preserves disconnected scalar
components and all declared unused variables. Summing a free variable of domain
size \(d\) multiplies by \(d\bmod2\). Duplicate variables within a local factor
scope are explicitly rejected rather than interpreted inconsistently.

Every pruning decision tests the **whole packed coefficient**. A zero scalar
coordinate is insufficient. For example, the first \(N=15\) contraction is

\[
0+\epsilon_1+\epsilon_2,
\]

packed as \(12\), even though the unweighted count is zero modulo two. With
anchor \(i=1\), the second result is packed as \(52\): its low \(D_i\) block is
\(4\), and its high block is \(3\). The selected row is \((1,1,0,0)\), giving
the factor \(3\). The checks also include a nonzero nilpotent disconnected
scalar, products that vanish only after nilpotent multiplication, and an even
unused-variable domain that correctly kills every coefficient.

Limits cover network size, input entries, per-step joined assignments, output
entries, total joined assignments, coefficient products, index updates,
elimination steps, coefficient dimension, coefficient bit work, and live
coefficient bits. A capped run has no `packed_value` field. The coefficient
bit-work meter uses the following conservative charges for dimension \(D\):

- \(8D\) for a first-algebra product, \(24D\) for a second-algebra product;
- \(D\) for an XOR addition, full-coefficient zero test, input validation, or
  an additional coefficient-wide diagnostic scan.

These are explicit upper charges for the implemented constant number of packed
shifts, masks, and XORs, not measured machine instructions. The wrapper's
Boolean-indicator checks and source hashing are separately reported or linear
metadata work. A full live bound includes all immutable supplied coefficient
tables, current intermediates, the new output before old intermediates are
released, and 32 temporary coefficient slots, multiplied by \(D\). This is a
logical coefficient-payload bound, not Python object overhead or process RSS.
Shape and index metadata, saved traces, and their JSON serialization are
separate. Mixed-radix `index_updates` count integer operations; their bit cost
also depends on the bit lengths of the recorded domain products and indices.

For a fixed valid arithmetic schedule with \(W\) operations and \(H\) live
coefficient slots, the algebra extension costs \(O(nW)\) coefficient bit work
and \(O(nH)\) coefficient bits. Full-coefficient pruning can retain terms that
the scalar contraction discards. Therefore the scalar backend's observed
pruned trace is not a reusable proof of the extended computation's work.
Both actual traces and all preflight shapes are retained in the results.

## 4. Bounded checks and the actual two-pass comparison

Run the complete declared suite from the repository root:

```sh
python3 code/residue_moment_contraction.py checks \
  --output code/results/residue-moment-checks.json
```

The [saved checks](../code/results/residue-moment-checks.json) bind the new
source and both frozen Python dependencies by SHA-256. They include:

- 5,476 ordered algebra products compared with independent explicit basis
  monomial multiplication, plus 4,096 associativity and 4,096 distributivity
  checks;
- eight residue-network models with 861 literal candidate pairs: symmetric
  small semiprimes, a block-digit encoding, an insufficient-modulus model,
  oriented satisfying and unsatisfiable intervals, and unary pin restrictions;
- 19 completed network moment controls, checking all 158 contracted
  coefficients against literal moments, including every possible anchor row
  for \(N=15\);
- seven tiny scalar/free-variable controls, ten direct resource exits, three
  malformed-input rejections, and recovery-level exits in either pass.

The literal controls also generate complete second-moment tables, but the
backend is only asked for each recorded selected row. The insufficient-modulus
model is compared with its actual modular conjunction assignments; it is not
misreported as an integer-factor count.

For the actual complete \(N=15\) network, the comparison is:

| Quantity | Two moment passes | Five scalar parity queries |
|---|---:|---:|
| Joined assignments | 88,172 | 220,112 |
| Coefficient products | 95,508 | 236,238 |
| Returned factor | 3 | 3 |

The packed passes have a charged coefficient bit-work bound of 12,465,170 and
a peak logical coefficient payload of 74,032 bits. Their products are not
single-bit scalar products, so the table is a loop-sharing comparison rather
than an equal-cost arithmetic comparison. Elapsed times are saved for the
new contraction cores, excluding wrapper validation, weight construction, and
source hashing; they are not used as an asymptotic claim. No large contraction
is performed; the largest integer in the declared network controls is \(77\).

The constructive step is an exact implementation of the shared-moment
readout on actual residue tensors. The remaining problem is still the size of
the intermediate contractions, or a different exact representation that keeps
those contractions small.
