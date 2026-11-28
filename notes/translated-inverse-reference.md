# Per-origin conjugated decomposition reference

[translated_inverse_reference.py](../code/translated_inverse_reference.py)
implements the conjugated half-turn construction at one supplied even
origin. It transports the map and both masks, uses no early matched-mask
shortcut, and returns root/residual obligations with their exact geometric
score. It reports no complete inverse parity or factor. The separate
symbolic profile compiler represents that score for all origins.

At each width the source and target are canonical unions of intervals of
odd-residue indices. Empty and full-side nodes stop. The diagonal children
recurse; the half-turn fixed points are roots of $N+2^{k-1}$ modulo $2^k$,
translated back to the current coordinates for their membership test.
Residual intervals are translated to the original inverse coordinates
before the four affine catalogue distances are scored. No negation
shortcut is applied to the conjugated map.

The ordinary endpoint argument gives $O(m)$ nodes and obligations and
polynomial descriptor work. The implementation has word, input, node and
residual-record caps. A cap returns a partial record with no completed
constant or total score. Its descriptor and acquisition fields are
logical bit-work models, not physical allocation limits. Root and residual
evaluation counters remain zero.

The [declaration](../code/results/translated-inverse-reference-declaration.json)
was written before the first producer call. One completed
[checker](../code/check_translated_inverse_reference.py) execution produced
the [saved result](../code/results/translated-inverse-reference-checks.json).
It checked all interval pairs, odd numerators and even origins at widths
one through three, plus fixed-seed signed-input cases through width nine.

There were 33,912 complete decomposition/parity comparisons and 52 cap
controls, totalling 33,964 producer calls. Independent literal inverse
maps evaluated 49,153 rectangle queries; literal roots checked 23,475 root
obligations, and 15,241 residual scores were reconstructed from actual
finite sets. All checks passed, including 14 declared resource exits.
No large-input or factorization run belongs to this checker, and no
producer source changed during the declared pass.

The profile compiler's later comparisons call this per-origin reference
separately and account for those calls in their own records. This note's
counts do not include those additional uses.

Reproduce into a fresh local result:

```sh
python3 code/check_translated_inverse_reference.py \
  --declaration code/results/translated-inverse-reference-declaration.json \
  --output code/results/translated-inverse-reference-checks.local.json
```
