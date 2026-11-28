# Independent audit of the positive rank-two affine compiler

The [auditor](../code/check_rank_two_affine_compiler.py) and
[saved audit](../code/results/rank-two-affine-compiler-audit.json) check the
[new source compiler](../code/rank_two_affine_compiler.py) independently
of its extraction and normalization routines. The original phase compiler
and earlier audits are unchanged.

All declared checks pass. On the identical 46-row arithmetic suite,
45 positive-affine counts complete and one reaches its step cap. In
particular, the ascending-order unpinned 2491 case now completes with
count two; its descending-order counterpart remains inconclusive.
This is a bounded representation improvement, not a factoring-rate or
general polynomial-work theorem.

## Independent source identities and all three cuts

The reference evaluates a Boolean polynomial directly from its
squarefree monomial masks. It independently constructs the alternating
polar matrix and computes its rank by full matrix row elimination.
Affine-row constants and polynomial constants use their distinct
encodings correctly: affine bit zero is the constant, while polynomial
mask zero denotes the constant monomial.

For every quadratic on \(V=0,1,2,3\), including all constants and linear
terms, the checker verifies the supplied extraction
\[
                         q=uv+\ell
\]
on every assignment and coefficientwise. There are 150 quadratics: 30
affine and 120 with polar rank two. All three exposed cuts are checked:
\[
\begin{aligned}
 [q=0]&=[u=0,\ell=0]+[u=1,v+\ell=0],\\
      &=[v=0,\ell=0]+[v=1,u+\ell=0],\\
      &=[u+v=0,u+\ell=0]+[u+v=1,\ell=0].
\end{aligned}
\]
For the third identity, \(uv=u(u+v)+u\). The auditor verifies the
specific branch supports for each requested cut, not merely their total
count. Every retained piece is nonempty, has positive integral weight,
and has no phase polynomial. The two branch indicators are disjoint and
sum exactly to \([q=0]\). Independently normalized affine row spaces
match the saved pieces.

This gives 450 cut/source controls, 3,294 complete assignment checks of
the source indicators, and 2,784 assignment checks of the non-affine
extraction. For every source and cut, both elimination orders also count
the single-equation system correctly: 900 completed count controls.
The zero-variable empty-assignment cases are included.

The fixed four-variable polynomial \(ab+cd\) independently has polar
rank four. Its extractor rejects all three cuts. All six corresponding
cut/order calls return `unsupported_source`, with no count or parity.
Unsupported input is therefore kept distinct from an empty solution set.

## Source certificates at the actual circuit widths

Literal enumeration at three variables is not used as a substitute for
checking the actual source certificates. For every arithmetic row, the
auditor first reconstructs the original frozen direct-adder circuit.
It independently checks the gate/pin equation multiset and deterministic
unique-extension semantics using the earlier frozen literal reference.

It then **reimplements affine preprocessing independently**: full-matrix
Gaussian elimination, explicit Boolean polynomial substitution, and
iteration when a substituted quadratic becomes affine. The resulting
affine rank, free variable IDs, pass count, remaining quadratic list and
digest must all match the producer. This path does not call the shared
phase preprocessing or normalization helpers to obtain its expected
rows.

Every saved extraction is checked by exact polynomial coefficient
arithmetic in the actual original variable coordinates. This verifies
both the base decomposition and the requested change of cut. Each pair
of raw branch rows is then normalized by the auditor's own full-matrix
elimination, and the result must match the producer's normalized pieces.
Thus a large-width certificate is not accepted merely because its final
count happens to agree with a reference count.

Across the 46 recorded rows this independently checks 76 source
quadratics and 152 positive affine pieces. The preprocessing comparisons
cover 2,082 original equation occurrences, 108 completed consistent
preprocessing passes and 1,362 final affine-row occurrences. Repeated
sources in different elimination orders remain counted as separate
record checks. No enumeration of their internal-wire cubes is performed.

## Identical arithmetic suite and independent integer counts

The new declaration is compared directly with the frozen
[phase baseline](../code/results/quadratic-phase-compiler-runs.json).
The public models, length classes, two elimination orders, unary/two-bit
pin sets, original circuit digests and numerical caps must be identical.
The new run uses cut zero throughout; the local three-cut audit is not
an arithmetic orientation search.

The small suite consists of \((35,3,3),(65,3,4),(77,3,4),(143,4,4),
(31,2,3),(49,3,3)\), with every permitted assignment to at most two
interior first-factor bits. These are 44 order/query rows. The prime 31
and square 49 remain semantic controls outside the distinct-semiprime
promise. The two additional rows are the previously declared unpinned
\((2491,6,6)\) stress class.

Independent expected counts come from the public integer operand ranges,
the equality \(xy=N\), oddness, lengths and pins. A separate deterministic
gate simulation evaluates every original circuit equation on each input
pair and verifies agreement with that integer test. Across the 23
distinct source/pin cases this costs 1,896 operand-pair checks, 128,832
gate evaluations and 156,232 original-equation evaluations. These
diagnostics occur after the public producer runs and supply no factors
to source construction or counting.

All 45 completed counts agree with these integer counts. The ten saved
small-suite factor readouts are checked by direct arithmetic and against
the independently obtained integer solution sets. The new unpinned
2491 count is **not** counted as a new factor readout: its recorded
readout remains `not_attempted_unpinned_stress`.

| Unpinned 2491 order | Frozen phase outcome | Positive-affine outcome | New term products | New charged steps | New peak list |
|---|---|---|---:|---:|---:|
| ascending | step cap | exact count 2 | 1,254 | 1,460,848 | 56 |
| descending | step cap | step cap | 2,020 | 3,000,001 | 882 |

The saved positive attempt totals 3,282 term products, 4,729,487 charged
steps and a maximum list of 882 terms. These are the implementation's
declared counters, not timings or a claim that positive representations
always outperform signed phases. Both incomplete status and its performed
work remain in the comparison.

## Caps, repeated work and replay

Seven tiny resource regressions check the inherited variable, equation,
step, source-list, coefficient and join-product controls, including a
step exit after paid work. Resource exits have neither a count nor a
parity. The zero-list-cap control retains no key and records the rejected
requested size. Six malformed-input controls are also rejected.

The declaration retains the original limits: 512 variables, 4,096
equations, 20,000 term-pair products, 2,048 retained terms, 3,000,000
charged steps and 16,384 coefficient bits. The source conversion has its
own charged operations inside those same counters. No cap is increased
to recover a missed result. A step counter includes the final attempted
charge which triggers an exception, so it can exceed the limit by that
charge while still returning no count.

The public execution history explicitly reports an initial 46-call
attempt which completed its numerical work, then failed a final baseline
comparison because Python tuple pins and JSON list pins were compared
literally. Only saved-pin normalization was corrected. The unchanged
core, public parameters and caps were rerun for the same 46 calls.
There are therefore **92 reported public compiler calls**, not 46.

The auditor verifies the exact reverse patch and reconstructed initial
driver hash. It also checks that the retained additional initial-attempt
ledger equals the deterministic final ledger: another 4,729,487 charged
steps and 3,282 term products. The audit saves the corresponding
per-attempt source-building and seven-plan acquisition ledgers as well.
This is a reconstruction from the disclosed identical calls, not an
independent timing or memory measurement of the first attempt.

The saved independent audit additionally repeats all 46 calls and checks
the entire result, including every source certificate, preprocessing
record, trace and work counter. That repeated work is separate from both
public attempts. One full development replay preceded the final addition
of the execution-history binding; the saved audit work fields describe
one complete audit execution, not all interactive development work.

## Mathematical and formalization boundary

The ordinary proof of the positive representation is in
[rank-two affine source](rank-two-affine-source.md). Products intersect
supports; eliminating an affine fiber multiplies by its exact
power-of-two size. Formerly disjoint supports may overlap after
projection, so their positive multiplicities must be added rather than
replaced by an unweighted union. With \(e\) eliminated Boolean variables,
each nonempty positive piece has coefficient at most \(2^e\). This
bounds coefficient precision, not the number of pieces or joins.

[RankTwoAffineSplit](../formalization/Wimmelbilder/RankTwoAffineSplit.lean)
checks the first supplied-value indicator identity, zero-set equivalence
and branch disjointness. The full polar-rank extraction, independent
auditor, Python Gaussian routines, scheduling and general complexity
claims are not thereby formalized. The bounded source and arithmetic
checks here do not supply a polynomial expected-cost or completion-rate
theorem for arbitrary multiplication inputs.
