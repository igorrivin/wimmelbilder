# Bounded boundary projection and candidate readout

The [probe](../code/boundary_quadratic_probe.py) continues twelve already
certified partial quadratic spaces from the
[early-readout family](early-quadratic-family.md). It acquires their exact
quadratic preimages on the observed first-factor bits, eliminates boundary
affine equations, and saturates in at most seven remaining boundary
variables. It uses no factor fixture or supplied factor in this computation.
These are the original partial spaces, not the separately acquired
[geometric-refresh states](geometric-quadratic-family.md).

The [saved records](../code/results/boundary-quadratic-probe-checks.json)
retain six previously successful factor readouts and leave all six earlier
caps inconclusive. Canonical \(N=8509\) acquires a smaller affine candidate
cover, from dimension four to two. No final arithmetic boundary space in
this suite is flat, and no new previously capped input is factored. A
separate small algebraic suite exercises the implemented flat-operator
readout. No large contraction or factoring run is claimed.

## 1. Exactly what is acquired

Let \(R\subseteq F_2^x\) be a saved, independently certified low row
space in the fixed original inference chart. Its observed first-factor
bits have public affine expressions \(f_i(x)\). The procedure substitutes
those expressions into every boundary monomial of degree at most two,
then reduces the resulting ambient rows modulo \(R\). A dependency basis
of those normal-form columns is exactly
\[
                        R_B=F_2^y\cap\phi^{-1}(R),
             \qquad \phi(y_i)=f_i(x).                              \tag{1}
\]
It records both kernel and image ranks and checks their sum against the
number of columns. Every saved kernel vector is also checked by lifting
it and reducing its image to zero. Noninjective substitution, constants
and dependent observed bits require no exception: they contribute their
actual kernel relations.

All affine equations in \(R_B\) are eliminated with an exact chart.
Every remaining boundary equation is substituted into that chart. The
frozen independent `naive_saturation` routine then computes the repeated
\(L(T)=(T+\sum_i y_iT)\cap F_2\) closure, retaining all low rows.
This is a calculation on the reduced boundary variables, not a new
ambient cubic allocation.

The [boundary projection proof](boundary-quadratic-projection.md) shows
that every reached low boundary row lifts into the completed original
ambient \(L\)-closure. Its abstract lifting and same-assignment soundness
are checked in
[BoundaryProjection.lean](../formalization/Wimmelbilder/BoundaryProjection.lean).
That theorem supplies no runtime comparison under resource caps. This
continuation changes the inference schedule; it does not strengthen the
full completed ambient consequence space.

## 2. Public candidate acquisition precedes diagnostic enumeration

The readout uses the following bounded alternatives:

1. A contradiction gives an empty candidate list.
2. If the final affine cover has at most sixteen points, acquire that
   cover explicitly and test its reconstructed integers.
3. Otherwise, if the boundary space is flat, use flat quotient completion
   and joint eigenspace splitting to acquire its exact Boolean zeros.
   Accept that list only within the same sixteen-candidate cap.
4. If neither condition is available, return `inconclusive` with
   `candidate_cap`.

Every candidate divisor must satisfy \(1<d<N\), its prescribed first
length, \(d\mid N\), and the prescribed length of \(N/d\). Extra
boundary candidates need not extend to the original internal wires;
this direct divisor check is sufficient for the reported proper factors.
The routine does not report the size of an affine cover as an original
solution count.

The flat readout is implemented, rather than using a literal point list.
It reduces the coordinate operators by the invariant defect space from
[flat quotient completion](flat-quotient-completion.md). Starting with the
whole repaired quotient, for each operator it acquires the kernels of
\(T_i\) and \(T_i-I\) on every current joint component. Commutation and
idempotence preserve the direct-sum decomposition. Cyclicity makes every
final nonzero joint component one-dimensional; its eigenvalue labels
supply the Boolean point. The routine checks dimensions, distinctness and
all returned points against the completed equations. The alias repair
also covers sections whose representative of the unit is not the literal
constant.

Only **after** candidate acquisition and divisor tests does the probe
enumerate all \(2^v\) residual assignments, with \(v\le7\), to compare
initial and final zero sets. These point lists are diagnostics, never
inputs to a candidate decision. For example, canonical \(N=32881\) has
sixteen diagnostic boundary zeros, but its affine cover has dimension
six and its space is not flat. The declared readout therefore remains
capped; the diagnostic list is not substituted as a factor source.

## 3. Complete saved arithmetic outcomes

The four earlier baseline-only successes have no worklist space to
continue and are outside this twelve-record suite. Every old record with
a worklist is included, regardless of its success or resource status.
A dash denotes the canonical presentation; seed zero is the other fixed
presentation.

| \(N\) | Tree seed | Affine dimension before → after | Final flatness defect | Diagnostic zeros | Readout |
|---:|:---:|:---:|---:|---:|:---|
| 4757 | — | 4 → 4 | 6 | 16 | Same verified factors |
| 4757 | 0 | 4 → 4 | 6 | 16 | Same verified factors |
| 8509 | — | 4 → 2 | 1 | 4 | Same verified factors |
| 8509 | 0 | 4 → 4 | 1 | 6 | Same verified factors |
| 17947 | — | 4 → 4 | 6 | 16 | Same verified factors |
| 17947 | 0 | 4 → 4 | 6 | 16 | Same verified factors |
| 32881 | — | 6 → 6 | 7 | 16 | Candidate cap |
| 32881 | 0 | 6 → 6 | 14 | 48 | Candidate cap |
| 67591 | — | 5 → 5 | 10 | 32 | Candidate cap |
| 67591 | 0 | 7 → 7 | 21 | 128 | Candidate cap |
| 130813 | — | 7 → 7 | 21 | 128 | Candidate cap |
| 130813 | 0 | 7 → 7 | 21 | 128 | Candidate cap |

The successful public readouts verify both orders of \((67,71)\),
\((67,127)\), and \((131,137)\). All use the affine-cover branch.
Their success was already present in the inherited records. The new
boundary calculation performs 84 candidate divisor checks across these
six records; the other six supply no candidates under the stated rule.
No earlier worklist cap is reclassified as a completed ambient saturation.

## 4. Exact small checks and resource scope

For each \(v=0,\ldots,6\), the small suite uses all pair-product
relations \(y_i y_j=0\). Their affine rank is \(v\), while the exact
zero set is \(0,e_1,\ldots,e_v\). The implemented operator splitting
returns those \(v+1\) points without enumerating assignments. Separate
empty and essential-alias cases return zero and one point, respectively.
These demonstrate the alternative flat readout; they are not arithmetic
factor models or a flatness-frequency estimate.

The declared guards are 128 ambient source variables, nine observed bits,
seven residual boundary variables, sixteen candidates, and a 64-MiB
inherited-result-file limit. They bound this saved continuation, whose
inputs are checked against the existing successful audit and file digests.
The saved data include exact ranks, generated rows, all old construction,
prefix, worklist and readout ledgers, and source/dependency hashes.
The repeated boundary closure records 223 generated rows in total.

Those counts are **not a complete new bit-operation or physical-memory
measurement**. The new kernel calculation, normal forms, chart work,
operator construction, diagnostics and file processing have not been
combined into such a numerical ledger. The separate ordinary polynomial
construction bounds remain in the theory note. Earlier acquisition and
capped work remain paid; this probe does not rerun or refund them.

A focused [independent replay](../code/check_boundary_quadratic_probe.py),
with [hash-bound results](../code/results/boundary-quadratic-probe-audit.json),
reconstructed all 216 saved kernel
relations and their exact ranks, checked the affine charts on 3,584 boundary
assignments, and independently obtained the final low spaces by eliminating
high-part dependencies. It checked 640 residual assignments and all 84
candidate divisor checks. Another sixty small operator-readout comparisons,
including thirteen nonliteral-unit sections, agreed with literal zero sets.
Source, dependency and inherited-audit hashes matched. This audit found no
substantive defect; it supplies bounded correctness evidence, not a new
arithmetic acquisition law.

The twelve arithmetic traces are reconstructed without calling the
producer. The separate sixty tiny flat-readout tests call the implemented
routine and compare it against independent literal evaluations. Reproduce
the saved audit with:

```sh
python3 code/check_boundary_quadratic_probe.py --output code/results/boundary-quadratic-probe-audit-replay.local.json
```

The next mathematical target is useful boundary relations on each fixed
input at an adequately bounded mean cost/success ratio. Boundary flatness
and small affine rank are alternative sufficient conditions; neither is
established uniformly by these records. Running a small residual algebra
exactly does not prove that the needed residual algebra is cheaply acquired.
