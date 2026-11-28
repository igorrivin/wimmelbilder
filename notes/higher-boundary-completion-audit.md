# Independent audit of cubic boundary completion

The [independent checker](../code/check_higher_boundary_completion.py) verifies
the four fixed continuations in
[higher-boundary-completion-checks.json](../code/results/higher-boundary-completion-checks.json).
Its [audit record](../code/results/higher-boundary-completion-audit.json) binds
the producer, result, general-degree helper, inherited geometric archive,
previous independent audit, and four source proof files by SHA-256.
It imports only earlier independent checking modules, not the new producer
or its degree-completion helper.

All four projections and boundary closures complete, but all four quotient
spaces remain nonflat and exceed the affine candidate limit. There is no
new factor readout in this stage. The old geometric caps remain caps; these
are separately charged continuations with a different inference rule.

## What is independently checked

For each final frozen phase, the checker reconstructs every retained row of
the full cubic space \(S\) from its original generator or an earlier
quadratic row multiplied by one variable. It applies the recorded earlier-row
XOR mask, checks the unique pivot and degree, and checks the minimal-byte row
hash. The earlier independent geometric audit supplies the checked public
multiplier, original-to-phase chart and refresh history; its exact result
and source digests are bound again. The new audit does not replay all 54
earlier phases.

The replay certifies 98,856 source rows and 6,951,143 source reduction edges.
Every unprocessed initial generator would be inserted before projection;
the four actual phases have none. A separate tiny control has a pending
generator and verifies that its relation is retained.

The observed forms are exactly the first-factor entries of the final
**phase source chart**. They are not replaced by the last readout chart.
Every boundary monomial of degree at most three is substituted literally.
Missing ambient cubic coordinates are appended and preserved. Reduction
scans all old pivots, including lower pivots underneath an absent high
coordinate. The 483 independently reconstructed images append four cubic
coordinates altogether.

For each image the checker verifies
\[
 \phi(m)=\operatorname{NF}_S(\phi(m))+\sum_j w_j S_j.
\]
It independently computes the linear dependencies of the normal-form
columns. The saved 252 kernel vectors have independent domain witnesses,
the correct rank and nullity, and source witnesses for their substituted
images. Thus the result is the exact degree-three preimage of the supplied
source space, rather than merely a collection of sound relations.

The boundary worklist is checked separately. Every successful row has an
acyclic generator/product/XOR certificate; its final low space agrees with
an independent repeated application of
\[
 L_3(R)=\left(R+\sum_i x_iR\right)\cap F_3.
\]
All coordinate multiples of the final low basis reduce in the final
degree-four table. This certifies completed fixed points for the four new
boundary computations, not for the old capped source queues. There are 609
certified new boundary rows in total.

The general-degree completion checker reconstructs quotient normal forms,
sections, multiplication operators, alias/idempotence/commutator defects and
the invariant defect closure whenever a completed flat certificate is
present. It compares the resulting space with independent repeated
\(L_D\), checks the commuting idempotents, and verifies spectral candidate
lists against the finite zero set. Five tiny cases exercise that completed
path; a sixth is nonflat. The actual four cases take the nonflat path.

## Exact remaining boundary information

Here “alias rank” counts relations already forced by the raw affine
substitution, before using \(S\). In these four cases those aliases are
exactly the endpoint pins \(x_0=x_{\alpha-1}=1\) and their degree-three
consequences. Their spaces are checked by independent substitution kernels.

| Source trial | Public input and tree | Raw image rank | Exact preimage rank | Genuine non-alias rank | Completed \(L_3\) rank | Flatness defect | Remaining boundary zeros |
|---:|---|---:|---:|---:|---:|---:|---:|
| 11 | 32881, seed 0 | 42 | 52 | 1 | 58 | 14 | 40 |
| 13 | 67591, seed 0 | 64 | 66 | 0 | 66 | 35 | 128 |
| 14 | 130813, canonical | 64 | 68 | 2 | 69 | 32 | 84 |
| 15 | 130813, seed 0 | 64 | 66 | 0 | 66 | 35 | 128 |

The affine covers have dimensions 6, 7, 7 and 7, hence contain 64, 128, 128
and 128 candidate words. The exact zero counts in the last column are
auditor-only exhaustive checks on 8 or 9 boundary variables. They are not
used by the public inference or readout. The completed \(L_3\) spaces have
the same zero sets as their input preimages, as required by soundness.

After removing endpoint pins, the projected preimages have no nonzero
relation of degree at most two. This statement concerns the initial
preimage; completed boundary \(L_3\) can obtain quadratic consequences.
For trial 11, write \(x,y,z,w\) for first-factor bits 1, 2, 3, 4. Its sole
non-alias projected relation is
\[
 g=xy+xz+yz+xyz+xw+yw.
\]
Boolean multiplication gives the exact identity
\[
 (x+y)g=xz+yz+xw+yw=(x+y)(z+w).
\]
The checker verifies this identity, the nonzero source normal-form
remainder of the quadratic, and its membership in completed boundary
\(L_3\). Consequently it was absent even from the old full cubic source
preimage, and therefore from its degree-two part. This is a concrete
additional consequence of making the acquired cubic relation eligible for
multiplication. It does not identify a factor or prove a general progress
rate.

## Budgets, provenance and scale

The audit binds the fixed four inputs, final-phase indices and degree before
comparing outcomes. It checks the unchanged source caps, separate boundary
caps, source replay counters and source hashes. The old construction,
prefix, refresh and readout ledgers are copied exactly. Shared archive
acquisition is charged separately, including the already disclosed earlier
baseline-only driver repeat. No old cap is relabeled as a completed source
queue or free acquisition.

Source limits are 128 variables, 200,000 ambient coordinates, 60,000 basis
rows, 200,000 source insertions, 20 million term visits, 50 million combined
coefficient/witness XORs, \(2\cdot10^{12}\) selected bits and four billion
logical payload bits. Boundary limits are 9 variables, degree at most four,
1,024 coordinates, one million generated rows, ten million term visits and
XORs, \(10^{10}\) selected bits and 100 million logical payload bits.
The audit checks saved counters and certificate arithmetic; it does not
identify these logical payload bounds with Python resident memory or claim
that testing proves a universal runtime bound.

The affine readout limit remains 16. A completed flat quotient would instead
permit at most \(\dim F_2=37\) or 46 spectral candidates, under the separate
absolute limit 64. That contract was fixed before the four runs. No actual
candidate verification occurred here because neither readout condition was
met. Known fixture factors are checked only after the public result, as
diagnostics of soundness.

The five kernel controls include absent cubic coordinates, pending inputs,
retained cubic source rows, nontrivial affine substitution and constant
observations. Ten source/projection cap exits and four bounded-reader
controls are retained. The general flat helper's broader independent suite
is a separate artifact; this audit checks the specific certificates supplied
here.

No 2048- or 4096-bit multiplier is instantiated by this audit. For a fixed
degree-three boundary on \(\alpha\) bits, the domain has
\(1+\alpha+\binom\alpha2+\binom\alpha3\) coordinates and the worklist uses
degree-four coordinates. These are polynomial dimension formulas, not a
claim that acquiring the source space or reaching useful flatness has
polynomial expected cost. The source-DAG replay, all images and all
subsequent elimination remain charged.

```sh
python3 code/check_higher_boundary_completion.py --small-only
python3 -u code/check_higher_boundary_completion.py \
  --output code/results/higher-boundary-completion-audit.local.json
```

The algebraic certificates and finite comparisons above are independently
checked Python arithmetic. This note makes no additional Lean-formalization
claim beyond the separately scoped modules cited by the general theory.
