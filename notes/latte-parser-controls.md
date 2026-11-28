# Bounded LattE parser controls

The single declared run passed all 57 fixed controls. It made no native
LattE or field-evaluator calls. These results check the bounded parser for
the pinned writer grammar; they do not certify a native cone decomposition
or its generating-function identity.

| Outcome | Calls |
| --- | ---: |
| Complete | 16 |
| Invalid grammar or term | 24 |
| Expected Python API rejection | 7 |
| Resource limit | 10 |

The complete cases include both declared 2048- and 4096-bit signed-exponent
inputs. These are parser-width controls, not large lattice instances. The
resource cases preserve the prescribed validated/committed prefixes;
in particular, a validated but uncommitted term is not an answer. The
[fixed plan](latte-parser-controls-plan.md) gives the exact recipes and
preselected cap thresholds. No case was retried and no budget changed.

The independent checker compared fixed expected signs and exponent
vectors, checked retained determinants with a separate six-permutation
expansion, and verified input hashes, byte spans, prefix lengths and
status-specific fields. It checked 23 retained terms across the complete
and interrupted cases. A subsequent read-only integrity pass verified all
source/specification bindings, all 57 archive indices and statuses, the
compressed and decoded hashes, and the summed parser ledger. It made no
additional parser or reference-arithmetic calls.

## Costs and retained artifacts

The parser charged 2,889,098,530 selected bit-work units. Its counters
include 9,506 supplied bytes, 8,706 scanned bytes, 7,466 acquired decimal
digits, 53 completed explicit integer tokens, 26 determinant checks and
23 committed terms. Attempted/validated work can exceed committed terms.

The independent audit charged 149,632,657,280 selected bit-work units and
40,686 counted operations, including the predeclared $10^{11}$ recipe
acquisition charge. Its peak logical reservation was 32,000,000 bits.
Packaging charged 10,805,635,360 bits before final-summary writing;
the printed closing ledger was 10,808,275,168. These conservative logical
charges are separate from native work (none), physical memory and elapsed
time. The stored summary cannot include the cost of its own final write.

The phase elapsed time was 0.026932 seconds, of which the sum of the 57
parser-entry intervals was 0.006804 seconds. These timings exclude the
earlier preparation/declaration and the subsequent read-only integrity
pass. They are finite local observations, not a complexity estimate.

Every outcome is retained in one gzip JSONL chunk: 113,991 decoded bytes
and 12,038 compressed bytes. The decoded stream SHA-256 is
`cf3d80aa6c8230b65192a33cc0cc2b090c9759888f77f920fd3c2d18d9af08ff`.
The [terminal summary](../code/results/latte-parser-controls.json) binds
the archive and has SHA-256
`4ea67f00fea78f6a6f2548251f11f87abab221f67badd22c06645e3dd70305ae`.

## Frozen protocol

The [declaration](../code/results/latte-parser-declaration.json), SHA-256
`620abea8d62427b821d18af580db06e44aa09aee41dc5825b1aa99dc3e9476c2`,
was written before the run. It binds the source, checker, both plans,
packaging dependencies, pinned writer and preparation record. The main
source seals are:

| File | SHA-256 |
| --- | --- |
| [Parser](../code/latte_unimodular_parser.py) | `d917850fe8d7c0503000565bf77cdd4e9db21d00cafb1aa86a11c574520df828` |
| [Checker](../code/check_latte_unimodular_parser.py) | `50e03009a14a766e4b2c1a8eff561621a14bb223e5b63bf70886f6fe865d6b60` |
| [Fixed plan](latte-parser-controls-plan.md) | `de369232bc8d08a29b59e79ba1972c04b2ee735a96e3a56a5802ad0916111a4d` |

The separately authorized [metadata preparation](../code/results/latte-parser-preparation.json)
performed two exact JSON round trips, rejected three nonfinite floats and
one byte-cap example, and made zero parser/native/field calls. Its SHA-256
is `85bcce6d355b14bfe79c4bb4fe25efc3ace9f6e19f8747d0c334ddcc76b6b3ab`.
The printed preparation closing charge was 1,087,156,768 packaging bits;
the declaration-writing charge was 16,648,416 bits.

The reviewed commands, in order, were
`python3 code/check_latte_unimodular_parser.py prepare`, `declare`, and
`run`. Each stage requires fresh destinations and checks the preceding
bindings. The existing immutable destinations cannot be overwritten;
another experiment requires a new reviewed protocol and paths. Successful
progress snapshots are not terminal evidence and are not part of this
stage's proposed publication artifacts.
