# Cached pin templates for a fixed Boolean row space

This stage implements exactly the inherited-degree branch matrices from
[case-split-derivations.md](case-split-derivations.md), with a different sharing
strategy. It changes neither their affine consequences nor their refutation
probability. The cache replaces repeated multiplication and reduction of sparse
pin rows by XORs of precomputed normal forms. Its setup is charged; in the
declared small arithmetic controls it saves polynomial construction work but
increases XOR work.

The implementation is [cached_case_matrix.py](../code/cached_case_matrix.py),
with [bounded checks](../code/results/cached-case-matrix-checks.json).
All earlier implementations are imported read-only.

## 1. The fixed spaces and the normal form

Work in the Boolean algebra

\[
 \mathcal B=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i).
\]

Let \(F_D\) be its squarefree monomial degree filtration. For the supplied
generators \(g\), retain exactly the pre-reduction multiplier budget

\[
 R=M_D(g)=\operatorname{span}\{m g_j:
       \deg m\le D-\deg g_j\}\subseteq F_D.                 \tag{1}
\]

Products in (1) are Boolean-reduced. The multiplier budget is determined
before that reduction. Generators are not replaced by branch restrictions and
then granted a different degree budget.

Order columns by degree, placing higher-degree columns at higher bit positions.
Fix a descending-pivot echelon basis of \(R\). To reduce a row, visit **every**
base pivot in descending order and clear its coordinate. In particular,
encountering a leading nonpivot coordinate must not stop this scan.
The resulting map \(\pi:F_D\to F_D\) is linear and satisfies

\[
 \pi^2=\pi,\qquad \ker\pi=R,\qquad f+\pi(f)\in R.        \tag{2}
\]

Indeed, each clearing operation is linear, uses a row of \(R\), and cannot
reintroduce an already visited higher pivot. The output has every base-pivot
coordinate zero. The only row of \(R\) with that property is zero, proving
the kernel assertion and uniqueness of the normal form. Reducing a row whose
base-pivot coordinates already vanish does nothing, proving idempotence.

The map is not asserted to be multiplicative. In general one cannot replace
\(\pi(\ell m)\) by \(\pi(\ell)\pi(m)\).

## 2. Cached sparse pins

Supply affine forms \(\ell_1,\ldots,\ell_r\) with independent linear parts;
their constant terms are retained. Set \(\ell_0=0\). A selector is an unordered
pair of distinct labels \(i,j\in\{0,\ldots,r\}\), giving the nonconstant
form \(\ell_i+\ell_j\). Repeated selectors in a supplied list are permitted
and charged. No random selection law is inferred by this API.

For every squarefree \(m\) of degree at most \(D-1\), precompute

\[
 T_{0,m}=\pi(m),\qquad T_{i,m}=\pi(\ell_i m)\quad(1\le i\le r).
                                                                    \tag{3}
\]

The zero selector label and the constant-one template are distinct: label
zero contributes no \(T_{i,m}\), while a branch constant contributes
\(T_{0,m}\). For branch \(c\in\{0,1\}\), linearity gives

\[
 \pi((\ell_i+\ell_j+c)m)
 =\mathbf1_{i\ne0}T_{i,m}+\mathbf1_{j\ne0}T_{j,m}+cT_{0,m}. \tag{4}
\]

Every product in (3) is formed and Boolean-reduced before applying \(\pi\).
Thus (4) needs at most three cached rows and at most three row XOR operations
per generated pin row, including XOR into the initially zero accumulator.

Let \(P_c\) be the span of the rows (4). The exact branch row space is

\[
 R_c=R+(\ell_i+\ell_j+c)F_{D-1}=R\oplus P_c.             \tag{5}
\]

The equality follows from \(f+\pi(f)\in R\); directness follows because
\(P_c\) has zero base-pivot coordinates. New residual rows may therefore be
eliminated in a separate basis without revisiting any base pivot. The union
of the fixed base basis and this residual basis has distinct leading pivots.
Consequently its rows with affine leading columns span exactly
\(R_c\cap F_1\). Extraction appends the unchanged base affine rows to the
affine rows of the residual basis.

The routine intersects the two **raw** affine row spaces and pools those
intersections exactly as the reference does. It does not replace a
contradictory branch by all affine equations. Such semantic saturation is a
different operation and must not be silently attributed the same
inherited-degree row space.

This cache is valid only while the base generators, degree, chart, and supplied
forms remain fixed. Installing a new root consequence or changing coordinates
requires reacquisition; this implementation does not reuse stale templates.

## 3. Public interface and charged work

`cached_pool(V, equations, independent_forms, pairs, degree=2, caps=...)`
returns either a complete pool with both branch spaces for every requested
pair, or `resource_limit` without a complete pooled-row result. An interrupted
call retains performed counters and the reserved merge charge. It is never
interpreted as an inconsistent system or a completed refutation.

Put

\[
 C=\sum_{j=0}^{D}\binom Vj,\quad
 P=\sum_{j=0}^{D-1}\binom Vj,\quad r_0=\dim R,
\]

with binomial terms beyond \(V\) omitted. If \(R_0\) is the number of generated
base rows and \(s\) the number of requested pairs, the preflight charges

\[
 R_0+(r+1)P+2sP                                             \tag{6}
\]

row instances. In particular, templates are not free, and (6) is larger than
the reference's \(R_0+2sP\) row count. The coefficient cache occupies at most
\((r+1)PC\) bits. The logical matrix payload adds this and explicit cache
index storage to the inherited basis, branch, and affine-row bound.

A conservative elementary coefficient-bit bound, before index and trace
handling, is polynomial in

\[
 R_0C^2+(r+1)P(V+r_0+1)C+sP(P+3)C+sC^2+(s+1)(V+1)^3.       \tag{7}
\]

Here the \(V\) term permits dense affine forms in template construction; the
\(r_0\) term pays the full normal-form pivot scan. New residual elimination
uses at most \(P\) pivots per branch. The last terms cover extraction and
affine intersections/pooling. No fast-matrix-multiplication assumption is
needed.

Saved counters distinguish polynomial term operations, XOR count and XOR bit
work, full normal-form pivot tests, residual pivot tests, cache reads, row
visits, copied affine rows, and encoding index lookups. Pivot tests, shifts,
dictionary operations, list copies, and serialization are not included in the
XOR bit-work number. Their counts and operand widths give additional
polynomial work; even a conservative quadratic lookup model preserves the
fixed-\(D\) polynomial bound. The logical payload cap is not a bound on Python
object overhead or the serialized diagnostic file.

The entire conservative affine merge budget is reserved once after all
preflights pass, including on later interrupted runs. Completed merge calls
are also counted separately. A late toy regression stops after one completed
split, retains this charge and every performed counter, and returns no
complete pool.

The unchanged per-call caps are \(V\le48\), \(D\le2\), 2,000 columns,
5,000 total row instances, 5,000,000 logical matrix bits, 1,000,000 term
operations, 1,000,000 XORs, 1,000,000,000 XOR bit work, and 10,000,000 reserved
affine-merge bit work. At most 16 forms or pair entries are accepted. Prefix
acquisition has its separately recorded fixed caps. Every batch reacquires
its base and templates; these repeats remain in the results.

## 4. Declared exact checks and retained costs

The exhaustive algebra suite uses every ordered pair of the 16 Boolean
polynomials in two variables: 256 systems. The independent forms are
\(1+x\) and \(y\), so affine constants are exercised. All three label pairs
are tested. The cache agrees with the frozen reference on 1,536 branch
spaces and 768 common spaces, as exact row spans rather than merely ranks.
For each base, all 16 column vectors check (2), including zero base-pivot
coordinates and kernel membership. All 65,536 ordered vector pairs check
linearity. These finite checks supplement the ordinary proof; they do not
prove an arbitrary-size elimination implementation correct by testing.

The arithmetic grid was fixed before execution:

* \(N=2491\), lengths \((6,6)\), expanded canonical circuit, first three
  independent first-factor forms after the public degree-two prefix;
* \(N=10403\), lengths \((7,7)\), direct canonical circuit;
* the same \(N=10403\) class with the previously declared tree seed zero.

The latter two use all five independent first-factor forms after their public
prefix. All singleton/pair selectors are partitioned into batches of at most
eight. All five batches complete and match the reference's 72 branch spaces
and all their common/pool spans. Prefix generation, closure, substitution,
relabeling, and form acquisition are saved separately; the following table
compares only the subsequent fixed-matrix computations.
All three prefix closures report `inconclusive: degree_stalled`; their sound
affine charts and remaining original equations are retained. Completion of a
subsequent matrix pool is not a claim that the multiplication instance is solved.

| Public model | Batches / selectors | Reference term operations | Cached term operations | Reference XOR bit work | Cached XOR bit work |
|---|---:|---:|---:|---:|---:|
| 2491, expanded | 1 / 6 | 1,218 | 438 | 158,562 | 168,625 |
| 10403, direct canonical | 2 / 15 | 3,863 | 1,266 | 741,971 | 863,867 |
| 10403, direct seed 0 | 2 / 15 | 3,923 | 1,326 | 807,889 | 929,876 |
| Total | 5 / 36 | 9,004 | 3,030 | 1,708,422 | 1,962,368 |

The cache additionally performs 65,040 full normal-form pivot tests across
these batches. These results demonstrate exact reuse and reduced template
construction, not a net running-time improvement. No caps were raised to
obtain these completions. Ten resource controls and three malformed-input
controls are retained; the late-cap threshold is explicitly selected from
the already completed two-variable toy, not from an arithmetic success.

The source hash and hashes of the four frozen dependencies are stored in the
result. Reproduction uses:

```sh
python3 code/cached_case_matrix.py
```

## 5. Checked identities and the remaining question

[PinTemplate.lean](../formalization/Wimmelbilder/PinTemplate.lean) checks
additive normal forms commuting with finite Boolean row sums, equality of
base-augmented row spaces after normal-form replacement under idempotence,
preservation after intersection with a fixed predicate, and the three-term
pin-template identity. It assumes an additive idempotent map with the stated
base kernel. It does not construct or verify this Python echelon reduction,
establish degree completeness, or prove a useful-refutation probability.

This is an exact implementation of the same matrix operation with an explicit
sharing tradeoff. A polynomial probability of discovering and installing a
useful consequence on the actual multiplication family remains a separate
unproved acquisition statement. Caching cannot by itself repair a sparse
selector pool in which the chosen inherited-degree backend derives no useful
consequence.
