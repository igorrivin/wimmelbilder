# From a sparse two-point description to acquired arithmetic relations

The exact two-point affine hull has a sparse description. What remains is
to learn enough of its equations from multiplication. This note connects
the checked structure to the actual inference variants and records the
complete fixed-state tests, including unsuccessful and capped variants.

## 1. The unknown hull needs only signed coordinate relations

Let \(p\ne q\in\mathbb F_2^r\), and choose a differing coordinate h.
If \(p_i=q_i\), fix \(z_i=p_i\). Otherwise, for \(i\ne h\), impose
\(z_i+z_h=p_i+p_h\). These r−1 equations have exactly the solutions
p and q. Once the anchor value is given, every other bit is determined.
Arbitrary right-hand sides have a unique extension after fixing the
anchor, which also certifies independence of the displayed rows.

[SparseAffineSplit](../formalization/Wimmelbilder/SparseAffineSplit.lean)
checks these facts and identifies the solution set with the complete
finite affine hull. The vectors, differing anchor and signs appear as
proof witnesses. They are not inputs to an algorithm that starts from N.

A public rank-r affine cover admits r independent observed coordinate
restrictions. Its RREF free coordinates are one choice. The singleton
and pair-XOR catalogue on them has
\(K_r=\binom{r+1}{2}\) forms, all nonconstant. Uniformly sampling that
catalogue puts both genuine factors in one half with probability at least
one third. The [dynamic sampler note](sparse-case-closure.md) gives the
sharp count, exact source law and full costs.

## 2. A weaker sufficient acquisition statement

The polynomial catalogue changes the quantitative target. It suffices
that every reached nonsolved arithmetic chart has at least one catalogue
member on which a polynomial-cost procedure obtains and installs a
sound new affine relation. A deterministic effective member can be found
by exhaustive catalogue evaluation. If its refuter has conditional
success probability at least \(\sigma\), a uniform sample succeeds with
probability at least \(\sigma/K_r\). This is weaker than requiring a
constant fraction of all directions to be effectively refutable.

Retain full internal affine information, not just its first-factor
projection. Any genuinely new affine equation on the independent chart
parameters removes at least one parameter on a factor-containing class.
There are at most \(V_0\) such improving stages. If the conditional mean
trial cost is at most M, a sufficient expected bound is

\[
             V_0\binom{\alpha+1}{2}M/\sigma,
\]

plus preparation and checking. The conditional guarantee must cover every
reached history; a favorable geometry count alone does not provide it.
If the first-factor image is already small, its direct divisor readout
can stop before all internal freedom is removed.

An empty-half proof is retained even by the raw inherited matrix rule.
When \(1\in E_c\) and the case pin \(\ell+c\in E_c\), their sum
\(1+\ell+c\) is both an element of \(E_c\) and the opposite branch's
pin. It therefore lies in \(E_0\cap E_1\), forcing the surviving half.
This uses the degree-D+1 lifting rule without saturating the inconsistent
row space to every affine form.

## 3. Exact fixed-cover laws for the existing refuter

The [complete catalogue probe](../code/sparse_case_catalog.py) fixes
N=10403, lengths7,7, the direct multiplier, and the canonical and seed-0
compression trees. It publicly acquires each rank-5 cover, then tests all
15 singleton/pair forms independently from that same cover. Each trial
uses the unchanged degree-two backend, one split, at most four closure
calls, and the same term/matrix/affine limits. No preceding trial changes
the next one's equations. Circuit construction and the shared prefix are
recorded; every trial's repeated baseline is charged.

Both catalogues finish, with 45 trial closure calls each plus their
prefix call. Their reclosed baselines equal their original covers.
Exactly10 of15 directions put the two factors in the same half, but no
direction produces an empty-half proof or rank decrease. Thus

\[
 \Pr(\text{geometrically favorable})=2/3,\qquad
 \Pr(\text{progress by this fixed trial})=0.
\]

This is an exact finite catalogue result, not an estimate from a few
seeds. It excludes progress by repeatedly resampling this unchanged
refuter at these two fixed states. It does not concern other
presentations, deeper inference, retained internal relations, or later
charts. The [complete records](../code/results/sparse-case-catalog-checks.json)
include every trial, cost and post-run factor diagnostic.

## 4. Full-variable hulls and inherited matrix refreshes

The [full-hull probe](../code/full_affine_case_probe.py) uses the same two
direct presentations and the same fixed 15-form schedule. One variant
merges only first-factor projections; the other merges covers of all
original variables, then feeds the resulting global equations back.
Both variants keep the existing budgets and one-sweep cap.

The projected variants complete their sweep with rank5 unchanged.
The full-variable variants decrease full chart dimension48→31 and48→36,
but reach the affine-operation cap after12 closure calls. Their retained
first-factor rank remains5, so the unchanged16-candidate readout does
not complete. These are valid partial charts, not proofs that a longer
full-variable computation could not progress. All outcomes are retained
in [the full-hull records](../code/results/full-affine-case-checks.json).

The [iterated inherited matrix method](iterated-case-pool.md) works
instead in the independent residual coordinates, keeping all common
internal rows. On its predeclared N=2491 control, the full sparse pool
changes dimensions38→29→26→1; projected rank is4→4→4→1. The last closure
checks its two candidates against the original equations and returns
the two ordered factors. This shows how internal changes can enable a
later projected gain. The fixed-three-selector policy stops at full
dimension29 with projected rank4.

The [direct iterative probe](../code/iterated_case_direct_probe.py)
applies that same three-round policy and the same per-call/aggregate
limits to the two N=10403 direct presentations. Both stop before the
first matrix pool: its affine-merge preflight is15,059,072 bit operations,
above the unchanged10,000,000 per-call work allowance. The matrix allocation bound
itself is2,047,457 bits. This is a resource exit, with no implication
about the relation space the unexecuted pool would obtain. The
[records](../code/results/iterated-case-direct-checks.json) retain public
building, preprocessing and sound chart validation separately.

These outcomes motivate batching the catalogue into smaller matrix calls
while preserving one aggregate budget and charging every repeated base.
The mathematical identity is exact: for a fixed residual system, the
span of split-common rows is unchanged by grouping the splits into
batches. Refresh only after pooling those rows; changing the base between
batches would be a different computation.

The [batched implementation](batched-case-pool.md) now executes this
regrouping with at most eight selectors per call and the same aggregate
limits. Both previously capped direct presentations finish their matrix
calls. The LIFO chart has full dimensions48→42→35 and then no common
gain; the seed-0 chart has dimensions48→43 and then no common gain.
Both retain projected rank5. These are actual inference stalls after
internal reductions, distinct from the earlier preflight exits. The
records preserve both implementations and all their work. Batching
changes the work distribution without changing a fixed round's pooled
row space.

## 5. Reproduction and proof status

```sh
python3 code/sparse_case_catalog.py --output code/results/sparse-case-catalog-replay.local.json
python3 code/full_affine_case_probe.py --output code/results/full-affine-case-replay.local.json
python3 code/iterated_case_direct_probe.py --output code/results/iterated-case-direct-replay.local.json
python3 code/batched_case_pool.py --output code/results/batched-case-pool-replay.local.json
```

The checked finite signed-equation/count identities are separate from
the ordinary inference and cost proofs, and from these numerical runs.
No current result proves the useful-member premise at every arithmetic
chart. The architecture now makes that premise concrete and gives actual
public methods whose acquired relations can be examined and strengthened.
