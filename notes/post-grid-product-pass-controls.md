# Declared controls for the post-grid product pass

All six frozen grid families completed one batchwise normalization pass and two exact mask-recompression passes. Independent replay preserved every output coefficient. The resulting representation reduced the scalar separate-evaluator score below its pre-grid value, while the individual factor-output scores remained slightly above their pre-grid values. Terminal inverse parities and external root obligations remain unevaluated.

The [producer](../code/post_grid_product_pass.py), [independent checker](../code/check_post_grid_product_pass.py), and [implementation proof](post-grid-product-pass.md) have separate scopes. The [declaration](../code/results/post-grid-product-pass-declaration.json) froze sources, policy, caps and all six inputs before the first call. One small pass and one large pass ran; there were no source changes, outcome-based budget changes or retries.

## 1. Fixed operation and audit

The producer calls the frozen restricted normalizer once on each consecutive batch of at most 128 records. It then groups records by width, numerator, output vector and incoming mask, XORing the target masks. A second grouping fixes the target mask and XORs the incoming masks. It does not rerun product tightening after these two passes.

The checker uses the independently developed frozen normalizer verifier for every completed batch, separately replays capped certificate prefixes, and reconstructs both recompression passes with an interval-coverage sweep. It checks exact batch slices, coefficient vectors, sorted group membership, complete input coverage, stage digests, constants and all archive references. Small outputs also undergo literal modular-inverse comparison.

A helper cap suppresses the whole-family answer but does not prevent the remaining fixed batches from being called. A fatal outer cap may stop the family; its unattempted range and any acquired but unarchived helper result remain explicit. Such exits expose no final expression or constant answer. Committed input events can exceed the processed-input counter by one when the subsequent enqueue charge caps; the audit checks the actual atomic prefix rather than assuming equality.

## 2. Small controls

The [small record](../code/results/post-grid-product-pass-small.json) reports **631 regular calls and 42 cap controls**, all checked successfully in **7.31 seconds**. The regular families comprise 520 interval/numerator controls at widths 1–3, 96 fixed-seed union/vector batches at widths 3–8, eight batch-boundary cases, five two-axis grouping cases, one empty family and one wide-integer archive control.

Every regular call completed; every cap control returned a resource exit. Across all 673 wrapper calls, 692 helper calls were acquired: 645 completed and 47 capped. Three acquired but unarchived helper outcomes were preserved and checked. Independent ledgers record 227,196 frozen-verifier literal inverse values, another 228,980 wrapper-checker values, 73,528 literal recompression memberships and 12,367 certificate events, including capped prefixes.

The width-8192 singleton control produced a 16,382-bit intermediate integer. It exercised the bounded 20,000-decimal-digit archive policy beyond Python's usual 4,300-digit setting and checked restoration of the caller's setting. Its separately declared outer work budget was $10^{14}$. This control used singleton arithmetic, not enumeration of an 8192-bit domain.

Successful small archives were checked and removed under the declared policy; the ordered outcome hash and aggregate ledgers remain. Every cap-control archive and full result is retained. No failure or wall-budget stop occurred.

## 3. Six large families

The [large summary](../code/results/post-grid-product-pass-large-summary.json) uses all six previously frozen families: a saved four-output family and the same two previously declared origins at each actual 2048- and 4096-bit input size. It chooses no new origins and regenerates no source decomposition. All **3,008 batches completed**, with no helper, outer or diagnostic cap.

| Family | Pre-grid records | Grid records | After product pass | After both mask passes | Final scalar score / pre-grid |
|---|---:|---:|---:|---:|---:|
| Saved 2048 | 4,108 | 78,972 | 75,757 | 8,288 | 0.674795 |
| Origin 2048–0 | 4,096 | 24,607 | 22,542 | 5,133 | 0.669107 |
| Origin 2048–1 | 4,097 | 24,604 | 22,540 | 5,137 | 0.669238 |
| Saved 4096 | 8,204 | 157,829 | 151,541 | 16,475 | 0.670799 |
| Origin 4096–0 | 8,194 | 49,284 | 45,172 | 10,260 | 0.667974 |
| Origin 4096–1 | 8,191 | 49,210 | 45,097 | 10,252 | 0.667917 |

The total is **384,506 grid records → 362,649 post-pass records → 126,109 after the first mask pass → 55,545 final records**. Helper certificates contain 21,775 product exclusions and 172 strict modulus drops; they contain no complementary-lift fusion. Both saved families acquire the constant output vector `8`, affecting only the skew output. This is an additional expression constant, not a completed output evaluation.

The diagnostic score is

$$
U=\sum_{\text{mask rectangles}}\left(1+\min\{2^{\lceil k/2\rceil-1},\#A,\#B\}\right)k^3.
$$

Cardinalities count odd residues and $k$ is the query width. This is a conservative separate-evaluator work scale up to fixed constants, not measured terminal work or a lower bound. The summary retains exact integers and per-output scores for all five representations, including the intermediate first grouping. Relative to pre-grid, grid scores are 2.330–2.345 and post-product scores are 1.993–2.007; recompression accounts for the scalar reduction shown above.

The scalar score charges a shared descriptor once. Per-output scores charge it in every output in which its coefficient is nonzero:

| Family | Initial factor output | Left-half factor output | Skew output |
|---|---:|---:|---:|
| Saved 2048 | 1.007345 | 1.004544 | 1.749786 |
| Origin 2048–0 | 1.003265 | 1.001468 | — |
| Origin 2048–1 | 1.003053 | 1.002286 | — |
| Saved 4096 | 1.003771 | 1.002530 | 1.752885 |
| Origin 4096–0 | 1.001601 | 1.001078 | — |
| Origin 4096–1 | 1.001385 | 1.001343 | — |

These are final/pre-grid ratios. The saved matched-quarter score is zero at both ends, so its ratio is undefined. Largest unresolved widths remain **3071 and 6143 bits**. Thus the scalar sharing improvement does not establish a decreasing score for each prefix query. These six paired diagnostics also do not estimate a fixed-input expectation or success probability.

## 4. Budgets, storage and replay costs

Large calls declared an outer work cap of $10^{16}$ and an outer logical payload cap of **8,000,000,000 bits** per family. Each fixed normalizer batch had work cap $10^{13}$ and logical payload cap 268,435,456 bits; its node/event caps stayed at 100,000. The archive cap was 8,000,000,000 raw bytes per family. All remaining limits, the small controls and the separate 8,000,000-rectangle diagnostic cap are recorded in the declaration. Per-batch budgets are summed in the family ledger, not presented as a single reset-free cap.

The six families used **16,119,940,070,597 helper units** and **170,619,036,492,808 outer units**, totaling **186,738,976,563,405 charged producer units**. Outer work includes input acquisition, grouping, squared-width integer-to-JSON conversion preflight, hashing and archival. Separate diagnostic arithmetic used 11,142,954,982,175 recorded proxy units. Peak recorded outer payload was 5,079,419,296 bits and peak helper payload was 16,264,824 bits; these are distinct logical ledgers, not measured physical memory.

The full large phase took **860.83 seconds**: producer calls totaled 624.88 seconds, independent replay 159.03 seconds, input binding/loading 52.66 seconds and score diagnostics 2.84 seconds. Remaining time includes checker archival and housekeeping. Inputs were loaded one family at a time with standard JSON, then the duplicate grid certificate was released before product calls. Grid and pre-grid inputs total 332,005,070 compressed bytes and 4,203,597,333 raw bytes; each had one streamed binding pass and one JSON-loading decompression pass.

Producer archives contain **6,903,202,368 raw bytes**, compressed to **666,972,060 bytes in 210 chunks**. Each chunk has at most 32 MiB uncompressed bytes. JSONL records may span chunks; 187 batch records do so. The checker concatenates decompressed chunks in manifest order and checks every byte digest, offset and record locator. Six small return-metadata archives add 829,252 raw and 258,547 compressed bytes, charged separately from the producer.

Large independent replay checked **782,069 helper certificate events and 181,654 recompression groups**. It proves equality of the retained expressions using the verified local arithmetic rules; it does not evaluate the large terminal inverse parities. No large inverse evaluator, root evaluator or factor readout was called. Prior constants, output names and external root-obligation references remain bound to their frozen input artifacts. Physical resident memory was not measured; logical payload, serialized bytes, work proxies and elapsed time are separate quantities.

## 5. Reproduction and bindings

Use a fresh destination **inside this repository**, since artifact bindings use repository-relative paths. The frozen declaration already exists; do not overwrite it. Run the large phase only after the small phase passes:

```sh
python3 code/check_post_grid_product_pass.py small --execute --output-dir code/results/post-grid-product-pass.local
python3 code/check_post_grid_product_pass.py large --execute --output-dir code/results/post-grid-product-pass.local
```

These are reproduction commands, not additional reported runs. Each phase verifies frozen bindings and refuses existing destination artifacts. The declaration, small record and large summary bind source hashes. The large summary additionally seals every ordered archive manifest, compressed and uncompressed chunk digest, frozen input artifact and external-obligation locator. The progress file is a checkpoint, not a second experiment.
