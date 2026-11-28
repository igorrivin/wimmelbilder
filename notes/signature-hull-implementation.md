# Exact low-rank signature indexing

[signature_hull_xor.py](../code/signature_hull_xor.py) implements the
bounded-rank index derived in
[the common-hull compiler path](common-hull-compiler-path.md). It changes
how exact merge partners are acquired, not the function represented by
the affine XOR list. Gaussian fallback retains completeness outside the
indexed ranks. No factor experiment is reported in this note.

## 1. Declared interface and policy

The public interface is `Meter(caps=None)` and `coalesce(terms, meter)`,
compatible with the earlier common-hull compiler. Existing generic
`linear_rref`, `intersection`, `extra_form` and `merge_pair` helpers are
re-exported without modifying their frozen source. Primitive tests can
also call `iter_signatures(rows, meter)` and
`insert_affine_row(common, newrow, meter)`.

`MAX_SIGNATURE_RANK = 6` is fixed before any integrated arithmetic run.
It bounds each indexed term to at most 64 keys. This is a representation
budget, not a threshold selected from factor outcomes. The constructor
option `max_signature_rank` permits only values from zero through six,
so bounded controls can disable or narrow indexing. Integrated callers
use the declared default. Existing arithmetic caps are unchanged.

Inputs are canonical consistent, phase-free affine `Term` objects of
unit parity weight. Their row tuples use bit zero for the constant and
bit $i+1$ for variable $i$, with decreasing distinct leading pivots and
zeros in other pivot columns. Input row count, row bit length and reduced
pivot conditions are checked before indexing. A constant row one is
invalid as a consistent support; it remains valid vector data in the
re-exported generic row-space intersection helper.

The deterministic policy for each incoming term or new parent is:

1. cancel an identical retained support;
2. use the existing parallel-direction fast lookup;
3. for an indexed term, use the first shared signature, with self first
   and then coefficient masks in increasing numerical order;
4. scan remaining candidate rank buckets in increasing rank and their
   insertion order, using the old Gaussian pair tester.

The fourth step skips every low-rank/low-rank pair. It still tests all
eligible high-rank and cross-threshold possibilities; rank differences
greater than one cannot be eligible. A new parent starts the policy again.
Output rows are sorted canonically after the complete stream is consumed.
The resulting policy need not reproduce the old normalizer's chosen
representation, and it need not minimize list size.

## 2. Keys, extras and the fast parent

For rank-$r$ rows $r_0,\ldots,r_{r-1}$, the self-key is the full row
space with extra form zero. For each nonzero coefficient word $\lambda$,
let $k$ be its largest set index, which corresponds to its smallest
active leading pivot. The key has rows
$$
                    r_i+\lambda_i r_k\quad(i\ne k),
$$
and extra form $r_k$. The rows are already canonical: only rows with
larger leading pivots are altered, and every retained pivot column is
unchanged. There are exactly $2^r$ distinct keys including self.

Every key $H$ has an associated extra $u$ with
$R=H+\langle u\rangle$, and $u$ is reduced against $H$. Two distinct
eligible row spaces share exactly their intersection key. Identical
rank-$r$ spaces share all $2^r$ keys, but the duplicate fast path handles
them first. Completed retained low-rank lists are irreducible, so a key
has at most one live owner. No failed low-rank pair scan is needed.

A hit supplies $H,u,v$ directly. The new support is
$$
                         H+(u+v+1=0).
$$
`insert_affine_row` reduces this one new equation against $H$, detects
zero/redundancy or the contradiction one, and clears its new pivot from
old rows. It inserts the row at its proper pivot position without a
fresh full Gaussian reduction. The cost is $O(rV)$ elementary coefficient
work for $r$ rows of width at most $V+1$, with its actual tests and XOR
work metered.

[HyperplaneSignature](../formalization/Wimmelbilder/HyperplaneSignature.lean)
and [HyperplaneSignatureCoverage](../formalization/Wimmelbilder/HyperplaneSignatureCoverage.lean)
check the supplied coefficient-space kernel, adjusted-generator and
independence identities. Pivot-order canonicality, index acquisition and
its implementation remain ordinary proofs. The pointwise merge identity
is checked in
[AffineXorCompression](../formalization/Wimmelbilder/AffineXorCompression.lean).

## 3. Exhaustion, removal and resource exits

The old retained list is irreducible inductively. A low incoming term
queries every signature unless it finds a hit; key completeness excludes
all low partners after a miss. Gaussian fallback covers its high partners.
A high incoming term uses fallback against both high and low adjacent
rank buckets. Fast duplicate/parallel paths are exact. Removing an old
term cannot change eligibility between two unaffected terms, and a parent
is searched afresh. Therefore every **completed** result is pairwise
irreducible under the full common-hull criterion.

Keys are regenerated on removal, and every incidence belonging to the
removed term is deleted. Keys are also regenerated for final installation
after an unsuccessful query. These repeated constructions are charged;
they trade a small bounded recomputation for simpler ownership and
removal. No discarded key leaves a stale candidate in the live index.

All existing term-list and work caps remain in force. Additional storage
limits are derived from those same caps, rather than tuned independently:

- maximum logical live index records:
  `(max_terms + 1) * 2**max_signature_rank`;
- maximum logical stored payload bits: `max_steps`.

Payload construction/storage is charged before installing an incidence.
The payload proxy includes its key, owner-support description, extra form
and delimiters; repeated descriptions are deliberately counted even when
Python shares object references. A record's eventual disposal is charged
at insertion, including disposal after a cap. Peak live records, peak
logical payload and largest single generated key are saved separately.
These are not measurements of Python object memory or total transient
allocation. A temporary key is already bounded by the checked rank and
row width before its index-insertion preflight; Gaussian fallback also
has its own bounded row scratch.

An exception returns no partially normalized list. A `finally` block
releases this call's logical live gauges while retaining all work and
peak counters. This includes caps during key generation, partial index
removal, parent construction and final output work. The inherited step
meter checks after an aggregate charge, so its reported step count may
exceed the limit by that charge; it is not an exact instruction clock.

The meter exposes `signature_limits` for declaration metadata and keeps
the existing `hull_trace` schema. Signature certificates add
`acquisition="low_rank_signature"`; fallback certificates add
`acquisition="gaussian_fallback"`. Both contain the actual common rows,
extras and parent, and can be checked without trusting the search method.
A cap after acquiring a valid local certificate does not assert that its
parent was installed in a completed global state.

## 4. Cost and the scope of the implementation counters

Let $T_0$ be supplied input terms and $F$ the actual Gaussian fallback
pair tests in one call. There are $O(T_0)$ incoming/parent objects, because
each merge reduces the number of terms. The threshold $\kappa\le6$ bounds
signature construction by $O(T_0 2^\kappa)$ key records, including queries,
installation and removal up to fixed factors. A canonical key has
$O(\kappa V)$ coefficient bits.

With explicitly charged deterministic comparison dictionaries, a safe
mixed-rank bound is
$$
 \widetilde O\!\left(
 (T_0+1)2^\kappa(V+1)^2+(T_0+F+1)(V+1)^3
 \right),
$$
including existing generic high-rank parallel-parent normalization.
Since $F=O(T_0^2)$, this is polynomial in the supplied representation.
If every input rank is at most $r_0\le\kappa$, parents never exceed
$r_0$, fallback is absent, and the sharper signature bound is
$$
              \widetilde O((T_0+1)2^{r_0}(V+1)^2).
$$
Initial canonicalization, if not supplied, is additional. The generated
index size and all descriptor lengths determine the suppressed logarithms,
as made explicit in the theory note.

The prototype uses Python dictionaries. Its logical key-work proxies
charge construction, lookups, removals and coefficient payload, but do
not count every possible adversarial hash collision or machine allocation.
The deterministic comparison-dictionary bound is a possible realization
of the proved index, not a claim of measured constant-time hashing.
Individual counters distinguish verified signature hits from fallback
and cross-rank tests; a lower product count alone is not total work.

The theorem bounds work in supplied $T_0,V,2^{r_0}$. It does not bound
how many terms a multiplication contraction generates across all calls,
nor establish a uniform factor-success probability. Signature lookup
also changes which eligible pair is chosen, so finite-budget outcomes
need not dominate those of the old policy.

## 5. Disclosed local controls and reproduction

Before integration, the embedded primitive check used eleven fixed affine
stream controls, including duplicate cancellation, parallel merging,
nested and intersecting pairs, both cross-threshold insertion orders,
the plane/two-line cancellation, and the six-point nonconfluence control.
It repeated them at thresholds $0,1,2,3,4,6$.

All 66 streaming controls passed 528 literal assignment comparisons and
six output-pair irreducibility checks. Fifteen distinct supplied supports
gave 75 exact signature records. The one-row insertion primitive agreed
with the frozen generic normalizer on 240 controls, including zero and
one. Five early/late resource exits returned no list and restored live
index gauges to zero. These are local affine controls, not arithmetic
factor trials; the independent audit and integrated declarations are
separate artifacts.

```sh
python3 -m py_compile code/signature_hull_xor.py
python3 code/signature_hull_xor.py --self-check
```

The command prints its own source SHA256 with the exact check counts.
No fixture factors, source-selection hints or arithmetic outcome tuning
are used by this module or these controls.
