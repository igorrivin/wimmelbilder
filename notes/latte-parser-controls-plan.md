# Fixed bounded controls for the LattE term parser

This is a source-only plan for `code/check_latte_unimodular_parser.py`.
No parser, native lattice or field-evaluator invocation has been made in
preparing it. The [parser contract](latte-unimodular-parser-contract.md)
remains the interface under test. Native carry acquisition will have a
separate declaration and independent geometric oracle.

## Fixed calls

The suite contains exactly 57 public parser-entry calls:

| Category | Calls |
| --- | ---: |
| Small valid writer forms, including empty/whitespace sums | 14 |
| Wide signed exponent forms, at 2048 and 4096 bits | 2 |
| Invalid grammar or non-unimodular terms | 24 |
| Active resource caps and retained prefixes | 10 |
| Invalid Python input/cap types, rejected before parsing | 7 |

Valid cases use identity, signed and sheared unimodular bases, zero or
signed numerator exponents, an explicit positive coefficient, multiple
terms and ASCII whitespace between terms. The two wide cases use a
triangular unimodular basis with two large off-diagonal entries and
signed large numerator exponents. Their expected vectors are constructed
directly. These are exponent-width/parser controls, not large lattice
counts or factorization inputs.

The 24 invalid byte strings cover assignment/semicolon/comment/injection
syntax, leading/trailing/doubled separators, unsupported coefficients,
numerator sums/parentheses, variable indices/order/duplication,
noncanonical exponents, wrong denominator count, a primitive but
non-unimodular triple, a zero ray and a non-ASCII suffix. Malformed suffixes
after a valid term must retain that term only as a validated prefix.

Ten caps exercise input bytes, terms, integer/intermediate bits, payload
and work. A two-term input with `max_terms=1` must retain exactly one term.
A statically chosen 40,000-bit payload cap with eight-bit integers lets
the simple term validate but prevents its commit. A fixed work cap on a
64-bit explicit exponent stops decimal acquisition. These thresholds are
chosen from the source bounds before any outcome. Seven API controls
cover string/bytearray inputs and malformed/unknown/negative/Boolean/
over-wide cap values. Their raised exceptions count as public entry calls
but perform no parser arithmetic.

## Independent checks

The expected vectors and signs are fixed by the recipe, not obtained from
a second parser or the subject's helpers. A separate writer constructs
the input bytes from those vectors. An independent six-permutation
determinant expansion checks each retained term. The checker also checks
the exact byte spans against the recipe's valid term segments, committed
prefix length, source-writer binding, input SHA, consumed/scanned offsets,
status-specific answer fields and bounded work/payload counters. It does
not infer a global generating-function identity from local term parsing.

The auditor charges recipe acquisition, integer determinants, byte scans,
hashing and comparisons in one cumulative ledger, capped at $10^{13}$
selected bit work, two million counted operations and 64 million reserved
bits. Summed parser work is capped separately at $10^{14}$. The individual
parser caps are frozen defaults except each declared cap override.

The frozen bounded JSON/chunk helper from `check_root_lift_packets.py`
supplies its own separate packaging budget, 32 MiB raw chunks, guarded
integer serialization and separate failure-writing ledger. Input bytes
are archived as hexadecimal, never executed or evaluated. Every result,
including caps and raised API rejections, is retained. Any unexpected
result, audit cap or packaging failure stops the remaining suite and
preserves the current acquired result and unattempted suffix. No retry
or automatic budget increase occurs.

## Preparation and declaration

Only after static review, a metadata-only preparation command will make
two bounded JSON round trips and reject three nonfinite floats and one
byte-cap example. Its actual ledgers and sources are retained. A distinct
declaration binds that preparation, all used source/plan files, the pinned
external writer bytes, exact counts and caps. The one numerical `run`
command requires later authorization and fresh output paths. No native
process or field arithmetic is called by this suite.

Successful local parser controls are not evidence that a native process
has produced the correct cone decomposition. Empty bytes remain a
syntactic empty sum. Native exit status, output completeness, padded
H-representation, dependency bindings, literal carry oracles and any
split/apex certificate belong to the next independently declared stage.
