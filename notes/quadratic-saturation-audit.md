# Independent audit of the retained-quadratic worklist

This audit checks the actual arithmetic certificates in
[quadratic_saturation.py](../code/quadratic_saturation.py), rather than
identifying a capped or unchanged-looking row set with a fixed point.
The independent program is
[check_quadratic_saturation.py](../code/check_quadratic_saturation.py), with
[saved audit results](../code/results/quadratic-saturation-audit.json).
It imports no producer or earlier row-reduction module; its Boolean
polynomials, Gaussian elimination, chart substitution, and finite reference
iteration use separate standard-library code.

The mathematical operator is
\[
 L(R)=\left(R+\sum_{i=1}^{V}x_iR\right)\cap F_2
\]
in the squarefree Boolean algebra, with \(F_d\) the degree-at-most-\(d\)
subspace. The ordinary worklist proof and its precise filtered inference
rule are in
[incremental-quadratic-saturation.md](incremental-quadratic-saturation.md).
The present checks establish the recorded finite certificates, not a general
useful-projection or factoring theorem.

## 1. Certifying the arithmetic input, before using factors

Both arithmetic controls have public input \(N=10403\), ordered bit lengths
\((7,7)\), and direct full-adder equations. The compression trees are the
previously declared canonical tree and seed zero. Their starting charts are
the retained output of
[batched_case_pool.py](../code/batched_case_pool.py), not freshly supplied
equations asserted to be sound.

The audit reconstructs each direct multiplier from its saved public token
schedule. Each partial product is an AND equation. Each full adder has
\(s+a+b+c=0\) and \(t+ab+ac+bc=0\); half adders use the corresponding
two-input formulas. The audit checks column transport, single use of consumed
tokens, output pins, oddness pins, and exact bit-length pins. It then:

* replays all 16 initial affine-closure rounds across the two circuits,
  checking every acquired affine row in the actual degree-budget row space;
* recomputes all 150 retained case-branch spaces and 75 common intersections;
* replays the 11 subsequent affine-refresh rounds, lifts every installed
  equation through the original-coordinate anchors, and checks composition;
* reconstructs the final residual equations from the immutable original
  equations and verifies all installed equations still vanish identically
  in the retained chart.

The resulting chart dimensions are 35 and 43. No factor or satisfying
assignment is used to establish any of these consequences. Source hashes,
the retained prior artifact hash, and frozen dependency hashes are checked.

## 2. Acyclic row certificates and independent termination checks

Every successful worklist insertion has an origin: an initial generator,
or a variable multiple of a strictly earlier retained quadratic row. Its
certificate also lists, as a bitset, the strictly earlier basis rows XORed
during elimination. The auditor reconstructs the origin polynomial,
Boolean-reduces it, replays elimination, and checks the exact pivot, degree,
prior-ID bitset, and SHA-256 hash of the full-width coefficient vector.
Old rows are never modified.

All successful rows are consequently sound by induction: initial rows are
certified by the previous section; multiplication by a variable and addition
of already sound rows preserve vanishing on genuine assignments. This
argument certifies retained rows even when the queue later hits a resource
cap. It does not require expanding the certificate in the original circuit
generators.

The attempt sequence is checked against the declared FIFO queue, including
zero remainders. The audit checks that every newly inserted degree-at-most-two
row is queued exactly once, that queue IDs match the final low-row list, and
that the reported affine rows are exactly its degree-at-most-one members.
Distinct leading pivots prove independence. Higher-degree columns precede
lower-degree elimination pivots, so these rows span exactly \(S\cap F_2\),
where \(S\) is the reconstructed persistent cubic space.

For a producer result marked complete, the auditor additionally constructs
every \(x_i r\), for every final low basis row \(r\), and independently
reduces it into \(S\). Then
\[
 x_iR\subseteq S\quad\Longrightarrow\quad
 L(R)\subseteq S\cap F_2=R.
\]
Since \(R\subseteq L(R)\), this is an exact fixed-point certificate. A
stalled rank observation alone would not establish it.

The canonical arithmetic trace passes all 22,015 such terminal product
checks. The seed-zero trace hits the fixed limit of 20,000,000 total
coefficient/proof XOR operations after processing 783 of 945 queued rows.
Its unfinished attempt and performed counters remain recorded. It is not
reported as queue-exhausted or upgraded to producer completion.

Across the two arithmetic traces, the audit verifies 20,381 successful row
certificates and 18,293,517 elimination edges. Four small generic systems
also agree with a separate implementation that repeatedly rebuilds the full
matrix for \(L\), until exact row-space equality holds. Their genuine finite
solution sets verify every returned quadratic. Seven resource controls
retain an inconclusive status.

## 3. A separate semantic certificate for the capped case

There is a stronger certificate available for these particular outputs.
Let \(a\ne b\in\mathbb F_2^V\) be two reconstructed assignments, and suppose
an independently certified space \(R\subseteq F_2\) has
\[
 \dim R=C_2-2,\qquad
 C_2=1+V+\binom V2,
\]
with every row vanishing at both assignments. The evaluation map
\[
 E:F_2\longrightarrow\mathbb F_2^2,
 \qquad f\longmapsto(f(a),f(b))
\]
is surjective: the constant polynomial one has evaluation \((1,1)\), and
any coordinate on which \(a,b\) differ supplies an independent vector.
Thus \(\dim\ker E=C_2-2\), and
\[
                         R=\ker E.                       \tag{1}
\]
Every variable multiple of a row of \(R\) still vanishes at the two points.
Taking linear combinations and intersecting with \(F_2\) therefore gives
\(L(R)\subseteq\ker E=R\), proving \(L(R)=R\).

This argument does **not** require every product to be in the particular
unfinished cubic space \(S\). Product containment in \(S\) is sufficient
for the queue certificate, but is not necessary for the semantic statement.

The two points in this audit come from the public affine projection and
divisor readout. The final charts each have one free parameter. Both
parameter values reconstruct full assignments satisfying every immutable
original multiplier equation; the first-factor candidates are checked by
integer division. The auditor then maps these assignments back to the
source-chart parameters, verifies all retained quadratic rows, and records
an explicit differing-coordinate evaluation witness. Literal factor
enumeration is used afterward only as a bounded diagnostic comparison.

| Tree | Source-chart \(V\) | \(C_2\) | Independent low rank | Affine rank | Producer queue status |
|---|---:|---:|---:|---:|---|
| Canonical | 35 | 631 | 629 | 34 | Complete, 629/629 processed |
| Seed zero | 43 | 947 | 945 | 42 | XOR cap, 783/945 processed |

Both satisfy (1), so both retained low spaces have a semantic fixed-point
certificate. The seed-zero producer status remains `resource_limit` with
reason `xors`. Its checked partial consequences suffice for the separate
two-candidate readout, which returns the ordered pairs \((101,103)\) and
\((103,101)\). This is a finite verified outcome, not a rate estimate or a
claim about other semiprimes, charts, or budgets.

## 4. Realistic input sizes: descriptors, not matrix executions

The large records use the actual F2 schoolbook/direct-adder construction.
They do not replace it with carry-window predicates modulo a larger power
of two. For the public balanced length class \(\alpha=\beta=m\), the
count-only column recurrence gives
\[
 \#\mathrm{partial}=m^2,\quad
 \#\mathrm{full}=m^2-2m,\quad
 \#\mathrm{half}=m,\quad
 V=3m^2.
\]
There are \(2m\) output pins and at most \(V+4\) original equations before
additional unary pins. The independent counter uses only \(O(m)\) scalar
steps; it allocates no wires, monomial columns, or matrix rows.

For \(n=2m\), the recorded dimensions are:

| Input bits \(n\) | Direct variables \(V\) | Quadratic columns \(C_2\) | Cubic columns \(C_3\) |
|---|---:|---:|---:|
| 2048 | 3,145,728 | 4,947,803,897,857 | 5,188,146,770,733,432,833 |
| 4096 | 12,582,912 | 79,164,843,491,329 | 332,041,393,326,782,414,849 |

These classes exceed the current producer's 43-variable and 13,288-column
caps before allocation. No large saturation or factoring attempt is made.
The JSON records exact symbolic upper bounds on dense basis bits \(C_3^2\),
retained quadratic bits \(C_2^2\), insertion attempts \(I+VC_2\), and
elementary coefficient-bit work \((I+VC_2)C_3^2\), with a separate
conservative index-width multiplier. These are representation-dependent
upper bounds, not memory lower bounds for every possible algorithm.

With this schoolbook tensorization, \(V=O(n^2)\); the fixed-chart inference
bound \(\widetilde O(V^9)\) is therefore polynomial in input bit length,
although enormous as an elementary dense estimate. It still does not bound
the dimension of the final first-factor projection. Polynomial inference
cost and useful arithmetic completeness are separate assertions.

## 5. Formal and reproducibility scope

[QuadraticWorklist.lean](../formalization/Wimmelbilder/QuadraticWorklist.lean)
checks the abstract reachable-space invariant, terminal fixed point,
leastness, and finite injective queue bound under explicit linear-operator
and terminal-image hypotheses. It does not verify the Python Gaussian
implementation or the actual trace. The two-point evaluation-kernel
argument above is an ordinary linear-algebra proof with independently
checked finite witnesses. No new general arithmetic completeness theorem
is inferred from either.

The auditor binds its own source, the producer source/results, the compressed
proof sidecar, the prior acquisition artifact, and dependency hashes. It
limits the accepted proof file to 32 MiB compressed and 128 MiB uncompressed.
Reproduction is:

```sh
python3 code/check_quadratic_saturation.py
```

The whole finite trace is rechecked. Completed insertion arithmetic and
reported cap bounds are verified; an unfinished attempt contributes no
additional installed row, and its retained counters are checked for
monotone preservation. No proof of a universal CPU or resident-memory cap
is inferred from this saved-artifact audit.
