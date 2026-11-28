# One product pass after endpoint subdivision

[post_grid_product_pass.py](../code/post_grid_product_pass.py) applies the frozen restricted product normalizer to consecutive batches of an acquired endpoint-grid expression. It then performs two fixed exact mask-recompression passes. This is a finite composition, not an alternating grid/product fixed point. All terminal inverse queries remain unevaluated.

The [grid controls](shared-endpoint-grid-controls.md) show why this is worth a separate test: subdivision exposed many smaller rectangles, but its separate terminal-work scale increased. A product exclusion or a unique-product span can become visible on a smaller rectangle even when it was unavailable on the earlier larger mask. Whether those gains pay for acquisition and fragmentation is left to the newly declared paired controls.

## 1. Fixed batching and exact outputs

The API is

```python
post_grid_product_pass(records, output_count, archive_dir, caps=None)
```

Records retain the five fields `bits`, `N`, `incoming_indices`, `target_indices`, and `outputs`. Masks are canonical odd-index interval unions. The source list is read without mutation. `archive_dir` must not exist.

`BATCH_SIZE = 128` is fixed. Batch $j$ receives records with indices

$$
 [128j,\min(128(j+1),R)),
$$

in their supplied order. Each batch calls [shared_inverse_residuals.normalize_residuals](../code/shared_inverse_residuals.py) exactly once, with a common output-coordinate space and the declared per-batch caps. The wrapper checks the frozen normalizer source binding before any such call.

If every batch completes, concatenate their retained records and XOR their `constant_outputs` vectors. This gives the exact original output expression by linearity. No complementary-numerator fusion across batch boundaries is claimed for this normalization stage. The subsequent mask stages do perform the explicitly stated global grouping operation.

Any helper resource exit makes the whole family's post-pass answer unavailable. Later batches still run once for the declared diagnostic, with all paid work summed. No failed batch is retried. A fatal **outer** cap may prevent further calls; the result reports the unattempted half-open batch range. Neither kind of incomplete result supplies top-level `records` or `constant_outputs`.

Original grid constants, older normalization/source constants and root obligations are not arguments to this API. The caller must retain and combine them. Only the supplied residual family is transformed.

## 2. Two fixed mask passes

For a fixed width, numerator and output vector, parity is linear in either mask. Thus, with all additions over $\mathbb F_2$,

$$
 \sum_i K_k(n;A,B_i)
       =K_k\!\left(n;A,\mathop{\triangle}_i B_i\right).
$$

The horizontal pass groups records by
`(bits, N, outputs, incoming_mask)` and computes the symmetric difference of their target masks. It acquires that mask by a sorted endpoint-parity sweep. A zero mask drops the group. The vertical pass applies the same operation once with the roles reversed, grouping by `(bits, N, outputs, target_mask)`.

The key includes the **entire** output vector. Overlapping but unequal vectors do not authorize cancellation between different requested outputs. These passes preserve the full supplied weighted rectangle expression, so they preserve every scalar query derived from it. Keys are sorted deterministically, input IDs within a group follow source order, and emitted nonempty groups receive sequential output IDs.

Each group emits at most one record. Its varied-mask interval count is at most the total number of varied intervals in the group: a parity sweep of $2s$ endpoints produces at most $s$ intervals. Its fixed mask is retained once instead of once per input record. Consequently neither pass increases record count or total interval-piece count.

That fact does **not** make a separate-query chart proxy monotone. For example, at width eight, let the fixed source have at least eight odd words and let the target masks be $[0,100)$ and $[49,50)$ in odd indices. With chart cap eight, their separate setup-plus-leaf score is $9+2=11$. Their XOR has two long pieces, whose score is $9+9=18$. Both representations have the same exact parity. All measured stage scores must therefore be retained rather than assuming that fewer records mean less evaluation work.

There is exactly one horizontal and one vertical pass. No product normalizer is called on their output, and no search for a minimum rectangle cover is performed.

## 3. Streamed certificates

The archive is one canonical JSONL byte stream split into consecutive **32 MiB uncompressed chunks**, each independently gzip-compressed. A JSONL record may cross a chunk boundary. A reader must decompress chunks in manifest order, concatenate their bytes, then parse lines. Each manifest entry records its raw offset, raw byte count/hash, compressed byte count/hash and file name. Chunking is fixed, not chosen from observed arithmetic outcomes.

The stream contains:

* a `header` with the whole-input digest, fixed batch policy, caps and normalizer binding;
* one `batch` line per archived attempt, with its input range/digest and complete frozen-helper result, including a resource-exit certificate when applicable;
* `stage_end` records for complete post, horizontal and recompressed lists;
* `recompression_group` records with pass/group numbers, exact input IDs, output ID or `None`, and the resulting record or `None`;
* a final `footer` indicating complete acquisition or the completed diagnostic with helper caps.

The full batch history is released after its certificate has been archived and its retained descriptors copied by reference into the charged outer representation. Earlier certificates stay on disk. The outer result keeps compact batch locators, stage digests and the final complete records. It does not keep a combined history of every normalizer invocation in memory.

Serialization has two streamed passes: `JSONEncoder.iterencode` first acquires the exact byte count and value digest, then emits the same fragments after archive/work preflight. It never joins a complete batch-result byte string. Both integer-to-decimal conversions are conservatively charged by squared integer width; text, container, byte/hash and emission work are charged as well. JSONL output is written only after the whole line has passed these preflights. A cap before emission leaves the preceding line prefix intact.

If an outer cap occurs after a helper returns but before its result is archived, `pending_batch` preserves that one unarchived result. Once emission succeeds, it is cleared before any further charged operation. Thus independent replay can distinguish an archived batch from a pending batch without double-counting the call. A pending object is still only one batch certificate, never a whole-family answer.

The default word/input support is at most 8,192 bits. Helper product witnesses can approach 16,384 bits, exceeding Python's usual 4,300-decimal-digit conversion threshold. During this synchronous API call, the producer raises a lower enabled Python limit to the bounded `JSON_DIGIT_LIMIT = 20000` and restores the previous setting afterward. Its prewalk also enforces `max_json_integer_digits`; it does not disable the limit. Archive readers/checkers use the same bounded setting when parsing these certificates. This is an explicit process-setting change during the call, not a thread-local facility.

## 4. Cost, budgets and resource semantics

The default outer caps are exported separately from the helper caps. They include 500,000 input/retained records, 2,000,000 input intervals, 8,000,000 cumulative recompression endpoints, 268,435,456 logical payload bits, 2,000,000,000 outer work units, 8,000,000,000 raw archive bytes and 1,024 chunks. Input/word limits are 8,192 bits, outputs 4,096, and the JSON digit cap 20,000. Caps are supplied through the explicit nested dictionaries `outer` and `normalizer`.

Per-batch normalizer defaults are the frozen defaults except `max_input_records = 128` and `max_bit_work = 10^11`. They are **per-batch** limits. The wrapper does not describe resetting them as one shared family budget. `normalizer_summed_counters` records every attempted helper call, while `normalizer_peak_counters` separately reports maxima of peak/gauge fields. `total_charged_bit_work` adds all helper bit-work to the outer bit-work. An attempted charge may overshoot its work cap; the recorded charge is retained.

Outer storage and helper storage have separate caps. A simultaneous logical upper bound is their sum plus the caller-owned input, not the maximum of the two. During a recompression pass, both its source and its partially acquired output can be live. The outer ledger includes sorted keys, endpoint/ID scratch, retained records, archive manifests and fixed encoding/compression scratch. It is a logical proxy, not measured Python resident memory. Serialization sizes, timings and filesystem storage are separate quantities.

Polynomial composition follows without an arithmetic probability premise. The [restricted-normalizer proof](shared-residual-acquisition-bound.md) bounds each batch in its supplied dimensions. There are $\lceil R/128\rceil$ batches. Summing their polynomial bounds remains polynomial in the original explicit family, modulus/output widths and interval counts. The result lists may be larger than their inputs, but their acquisition already has that bound; caps can terminate earlier.

For the two mask passes, let $T$ and $S$ be the acquired post-pass record and interval counts, and let $B$ bound word/output/index widths. Sorting the explicit keys, sorting/sweeping group endpoints, and writing the exact input-ID certificates are polynomial in $T,S,B$. The two passes do not increase $T$ or $S$. Full certificate serialization is additionally bounded by its acquired logical data size and the stated integer-conversion costs. This proves a charged finite composition, not a cheap terminal evaluator.

Indefinitely alternating endpoint grids, quotient cuts and product normalization is a different algorithm. New quotient cuts invalidate the earlier fixed initial-endpoint closure unless their total acquisition is separately controlled. No such iteration is hidden here.

## 5. Evaluation criterion and source status

The paired comparison must retain pre-grid, grid, post-product and recompressed expressions or their bound references/digests, along with per-output terminal-work diagnostics and all acquisition costs. A useful reduction should be assessed against the full paid preparation plus remaining evaluation work. A resource exit or a completed expression with unknown terminal values is not a successful prefix-parity answer in a retry theorem.

No numerical call was made during implementation. The source received syntax compilation and independent static algebra/resource reviews before the checker declaration. Its SHA-256 is:

```text
a7494520c723ca5d61aea48dd2e74d5a18523b86d0763c37a73a8d345b61b163
```

The unchanged helper binding is `80723771a9d62943f2fec80c8da838f7e50b4b4da81803a46e4916ed2189c85a`. Numerical declarations, all six frozen input bindings, independent streamed replay and any outcomes are owned by the separate checker stage. No large factor or inverse value is claimed in this implementation note.
