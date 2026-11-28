# Exact active endpoint-grid fusion

[shared_endpoint_grid.py](../code/shared_endpoint_grid.py) implements the overlap-fusion construction proposed in the [residual controls note](shared-inverse-residual-controls.md). It accepts an explicitly supplied finite family, preserves each requested output parity, and returns another exact expression. Terminal inverse queries remain unevaluated. This note describes the implementation and ordinary proof; numerical controls are declared and recorded separately.

## 1. Interface and certificate

The API is `fuse_endpoint_grid(N, records, output_count, caps=None)`. The fixed `N` must be odd. Each record has exactly the frozen normalizer's five fields: `bits`, `N`, `incoming_indices`, `target_indices`, `outputs`. At width $k$, its reduced numerator must be either $N\bmod2^k$ or that value XOR $2^{k-1}$. At width one only the odd base phase is allowed. Arbitrary unrelated numerators are rejected; the two-phase restriction is a premise of this compiler.

Masks are canonical unions of half-open odd-index intervals: $[l,h)$ denotes words $2j+1$ with $l\le j<h$. Output vectors are nonempty bit masks on the supplied output coordinates. Empty operand masks and an empty input family are allowed. The input records are never mutated.

A complete result contains `constant_outputs`, `records`, and `certificate.levels`. Levels occur in decreasing width order, including intervening widths with no input query. Each level records:

* input record indices and references to nonempty incoming transfers from the preceding level;
* sorted active `source_cuts` and `target_cuts`;
* both coefficient tables **before fusion**, flattened in source-major order, with position $i\cdot\text{target_cells}+j$;
* transfers containing the source cell, output vector, destination width, phase zero, and both explicit parity-projected masks;
* terminal cells with their full five-field records, and a width-one constant delta.

Transfers with an empty projected mask remain in the certificate as zero terms, but are not overlaid at the next width. Complete top-level `records` flatten the embedded terminals in level, source-cell, target-cell, phase order. Root obligations, pre-existing constants and original integer-lift information remain caller-owned.

Each completed level is published atomically after its charged work passes. A later resource exit retains those completed certificates, including their terminal records, and reports the current stage/level/operation and acquisition counters. It omits the top-level expression and constant answer. Partial-stage counters can exceed the counts reconstructed from completed levels, because they include paid unfinished work. This is not a completed partial answer.

## 2. Active endpoint closure

At width $k$, the odd-index domain has length $D_k=2^{k-1}$. The source grid contains $0,D_k$, all source endpoints of input records at that width, and every source cut of the preceding higher grid reduced modulo $D_k$. The target grid follows the same rule. Lower-width inputs do not introduce cuts into higher grids.

Every acquired cut is therefore a truncation of an endpoint from a current- or higher-width original query, or a domain boundary. Intersections select existing cuts. Truncating through several widths equals direct truncation, so this property persists throughout the descending pass. No quotient tightening, new arithmetic cut, half-turn reorientation, or dyadic expansion is performed here.

If $E_A,E_B$ are the numbers of distinct endpoints in the entire supplied source and target families and $m$ is the largest input width, the total number $G$ of acquired rectangular cells satisfies

$$
 G\le m(E_A+1)(E_B+1).
$$

This global bound deliberately permits inactive endpoints; the implementation uses only the smaller active closure. The stored cut count $P$ is at most $m(E_A+E_B+4)$. An empty input family has no levels and returns zero on every requested output.

## 3. Exact cell algebra

For each phase, the producer overlays every input rectangle and incoming transfer by four-corner XOR updates. A two-dimensional prefix XOR gives the exact output vector on each grid cell. Endpoint lookup is a charged deterministic binary search. Input union masks contribute their Cartesian interval pairs, so their construction is not treated as one free rectangle update.

At a cell let $\alpha,\beta$ be the two phase coefficient vectors and put $\gamma=\alpha\mathbin{\&}\beta$. The unmatched vectors $\alpha\mathbin{\oplus}\gamma$ and $\beta\mathbin{\oplus}\gamma$ remain terminal at this width. For the common coordinates, the two congruence classes partition one class at the next width:

$$
 [ab\equiv n\pmod{2^k}]
 +[ab\equiv n+2^{k-1}\pmod{2^k}]
 =[ab\equiv n\pmod{2^{k-1}}]
 \quad\text{in }\mathbb F_2.
$$

Both operand masks must be pushed forward with **fiber parity**. A single index interval in $[0,2D)$ splits across the two sheets into at most two intervals in $[0,D)$. XOR of those intervals, acquired from at most four endpoints, has at most two canonical pieces. Hence one transferred cell contributes at most four lower-width rectangle updates. Ordinary set projection would be wrong when two lifts coincide.

The reduced numerator of either phase is $N\bmod2^{k-1}$, so every transfer enters phase zero. Other input queries at that lower width may enter either phase. At width one the only odd residue is one; the sole cell's base-phase coefficient is its exact constant parity. No larger terminal query is evaluated.

Induction on the processed widths proves that committed constants, committed terminal cells and the remaining input/transfer obligations have the same scalar answer in every output coordinate as the original supplied family. It does not assert that different requested outputs can cancel each other. The checked [PartialMaskFusion.lean](../formalization/Wimmelbilder/PartialMaskFusion.lean) and [ComplementaryLiftFusion.lean](../formalization/Wimmelbilder/ComplementaryLiftFusion.lean) supply finite overlap/coefficient and congruence/fiber identities. Grid acquisition, ordering, Python correctness and cost are outside those Lean statements.

## 4. Charged acquisition and caps

Let

$$
 J=\sum_i \#A_i\,\#B_i,
$$

where $\#A_i,\#B_i$ count interval pieces of input record $i$. Thus $J$ is the actual number of original rectangle updates before any empty masks are omitted. The number of transferred cells is at most $G$, and each has at most four projected rectangles. The complete pass uses at most $J+4G$ rectangle updates, at most $2G$ terminal records, and two coefficient tables per grid. These are bounds on supplied-representation acquisition, not on terminal inverse-query evaluation.

Write $H$ for the number of input records plus their endpoint/scalar entries, and let $B$ bound input integer widths, modulus widths, output-vector width and index widths. Validation, endpoint generation and sorting, binary endpoint lookup, coefficient operations, projection, terminal construction and immutable certificates all have polynomial cost. With a comparison-based width index, a conservative ordinary bit bound is

$$
 \widetilde O\bigl((1+H+P+J+G+m)B^2\bigr),
 \qquad
 O\bigl((1+H+P+G+m)B\bigr)
 \text{ stored bits}.
$$

The square arithmetic factor permits numerator reductions and ordinary integer operations; this is not a claim that every operation is optimally implemented. Even using linear scans for all auxiliary width-key lookups gives a coarse polynomial bound $O((1+H+P+J+G+m)^2B^2)$. The prototype uses a Python integer dictionary for width grouping and charges its logical key work; its counters do not certify adversarial hash-table timing. Endpoint lookup itself uses no hash table.

All prospective dense grids are checked against per-level and cumulative cell limits before corner/table allocation. Input-width scratch is reserved before materializing powers of two or reducing wide numerators. Cut candidates, permanent cuts/tables, projected masks, terminals, diagnostic scratch and certificates are charged. The two temporary corner arrays are deleted before their scratch reservation is released. Input memory already owned by the caller, JSON serialization and physical Python memory are not equated to the logical payload counter.

The default caps are exported as `DEFAULT_CAPS`:

| Limit | Value |
|---|---:|
| Modulus bits / input-integer bits / output coordinates | 8,192 / 16,384 / 4,096 |
| Input records / input intervals | 100,000 / 500,000 |
| Cut candidates per axis acquisition / stored cuts | 1,000,000 / 2,000,000 |
| Cells per level / cumulative cells | 262,144 / 2,000,000 |
| Transfers / terminal records | 200,000 / 200,000 |
| Logical payload bits | 268,435,456 |
| Charged bit-work proxy | 2,000,000,000 |

The payload unit is **bits**, not bytes. All cap values must be nonnegative integers. A charged operation can cross the work cap before the associated arithmetic is performed; the attempted charge is retained. No cap exit supplies a complete answer. Allocation and step caps are resource controls, not mathematical claims that an uncompleted expression is nonzero or difficult for every representation.

## 5. Interpretation and frozen source

The immediate target is the pair of overlapping opposite-phase rectangles identified in each saved large family. A projected common part may meet a complementary phase at the next width, creating a cascade. This compiler can acquire that cascade without recursively growing five-rectangle partitions. Whether the cascade lowers useful terminal work is an experimental question; neither the cell bound nor exactness implies an expected factoring rate.

Source SHA-256:

```text
1e67fcbeac0bda7a32c02cf20ce6c8989219f1a8d52d087b61c081156587f38f
```

Before the checker declaration, this source received syntax compilation and independent read-only algebra/resource reviews only. No numerical producer call was made during implementation. The six frozen source families, declared controls, full replay and their eventual outcomes belong to the separately recorded checker stage.
