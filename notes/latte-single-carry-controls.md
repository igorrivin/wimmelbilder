# Native single-carry acquisition controls

The declared small phase passed all 14 calls and all 16 independent
finite-field value checks. All four large cases were then attempted once:
both 2048-bit acquisitions completed and their four values passed; both
4096-bit cases ended with retained native errors before parsing or
evaluation. Thus large acquisition succeeded in **two of four** cases.
The phase's `all_passed` flag records adherence to the declared outcome
and continuation policy; it does not mean four successful acquisitions.

The tested pipeline constructs an actual three-dimensional carry
polytope, invokes the separately pinned checked-output LattE build,
parses its signed unimodular terms, and specializes the acquired
expression at two fixed points of $\mathbf F_{16}$. The independent
checker uses literal small carry paths and, for the wide cases, a closed
geometric-sum oracle. This is a bound external-algorithm acquisition with
local term and finite-value checks, not a replayed global cone-splitting
certificate or a factor-prefix readout.

## Protocol and preparation

The [fixed plan](latte-single-carry-controls-plan.md) was reviewed by the
parent and two independent agents before metadata preparation. The
separate [checked-writer build](latte-checked-writer-build.md) adds only
stream-open/flush error checks to the successful writer path. Its native
installation, actual writer and patch are bound alongside the unchanged
original grammar writer. The earlier
[parser controls](latte-parser-controls.md) were not rerun or modified.

One metadata preparation performed two JSON round trips, rejected three
nonfinite floats and one byte-cap example, and captured 13 native-file
bindings. It made zero native-instance, parser, jet and arithmetic-reference
calls. Hashing 4,090,653 native bytes charged 348,132,544 wrapper bits;
its loading ledger charged 97,547,136 bits and its printed closing
packaging ledger was 1,117,295,584 bits. Declaration construction then
charged 2,857,309,088 packaging bits and 532,608 loading bits.

The [declaration](../code/results/latte-single-carry-declaration.json)
binds 11 code files, three plans/build records, the preparation record,
all 13 native files and platform metadata. It fixes 14 small runner
calls and four large calls, with at most 16 and eight jet calls
respectively. The exact inputs, effective caps and permitted continuing
statuses are included. Native or parser failures do not become zero
answers; integrity, retention and independent-audit failures stop the
remaining phase. There is no retry or outcome-dependent budget increase.

| Binding | SHA-256 |
| --- | --- |
| [Runner](../code/latte_single_carry.py) | `6d04e8b263ed1d84aa0c5f46018ff409f996e2e92c25919d775f49cf9347f89e` |
| [Independent checker](../code/check_latte_single_carry.py) | `07f1622afd3b1330ed561de4da13a1d84e1bebcc8b084726531a0f7fe7d6511b` |
| [Control plan](latte-single-carry-controls-plan.md) | `aff209da21185b5cb4c3d560368fb3f98433a57a12b196ba45da3f48ad51d568` |
| [Preparation](../code/results/latte-single-carry-preparation.json) | `10dfa5d30ce444e32cdd4dafbc283346e4bb976c4b14d2495002e36170b0b669` |
| [Declaration](../code/results/latte-single-carry-declaration.json) | `a7c94935495f5618153132b141972d9f226603d8d89bcb3f1d611d0a1240fbd2` |
| [Small summary](../code/results/latte-single-carry-small.json) | `119853cfd0e11ebcd1e69a0b64817c936e34bb2559586e3e2a20bfb135ab09f1` |
| [Large summary](../code/results/latte-single-carry-large.json) | `e8b8f5603fee0f285b0f60342eb6bdc52fcf414298a87ca7c0d5a536390f51b8` |

## Small outcomes

The single small phase completed with ten `complete` results, two
`invalid` results and the two prescribed `resource_limit` results.
Eight complete results involved actual native acquisition; two used the
direct-empty endpoint shortcut. Nine native processes and nine parser
calls occurred, because the final resource control acquires a nonempty
native expression and then stops its parser at `max_terms=0`. The zero
wall-budget control starts no child process. All 16 ordinary jet calls
completed and matched the independent oracle.

| Ordinary request | Parsed terms | Literal support size | Values at points 1, 2 |
| --- | ---: | ---: | --- |
| Quarter source, scale 3 | 24 | 1 | 1, 4 |
| Full source, scale 3 | 24 | 2 | 0, 5 |
| Periodic raw mask | 56 | 1 | 1, 15 |
| Negative raw offset | 64 | 2 | 0, 13 |
| Negative raw slope | 88 | 6 | 0, 7 |
| Nonunit raw slope | 64 | 6 | 0, 3 |
| Empty carry, scale 1 | 16 | 0 | 0, 0 |
| Singleton support | 64 | 1 | 1, 8 |

The checker enumerated 84 source occurrences, including the direct-empty
checks, using actual signed quotient/remainder arithmetic. It checked
the surviving lattice coordinates against all six submitted inequalities
and the output-index substitution. The 400 parsed terms received an
independent six-permutation determinant check. The empty carry instance
is useful: its 16 rational terms cancel to zero at both checked points,
unlike the direct-empty shortcut, which invokes no native process.

For each jet value, the reference formed degree-four monomial
perturbations from generalized integer binomial coefficients and used
polynomial extended Euclid plus a nilpotent geometric series for unit
inversion. It independently summed Laurent coefficients of degrees
$-3$ through zero. All three negative coefficients canceled, and the
constant matched the literal polynomial value. The controls do not
assert that two field points establish every coefficient of the global
GF identity.

## Large outcomes and retained native failures

| Width | Source interval | Acquisition | Parsed terms | Checked values at 1, 2 |
| --- | --- | --- | ---: | --- |
| 2048 | $[0,K/4)$ | complete | 24 | 1, 4 |
| 2048 | $[0,K/2)$ | complete | 24 | 0, 5 |
| 4096 | $[0,K/4)$ | native error | none | not evaluated |
| 4096 | $[0,K/2)$ | native error | none | not evaluated |

All four native processes were started. Only the two successful processes
reached the parser; all four resulting jet calls completed. The geometric
oracle enumerated no large source domain. All three negative Laurent
coefficients canceled in the completed cases. The two native failures
were retained and the next fixed case attempted, exactly as declared;
there was no repair, retry, cap increase or unattempted runner case.

Both failed cases report top-level `native_error`, reason
`native nonzero exit`, stage `native`, with count exit code one. Their
retained stderr identifies the same external emptiness-check command:

```text
Abort trap: 6  /opt/homebrew/bin/scdd_gmp Check_emp.lp > Check_emp.out
Command `/opt/homebrew/bin/scdd_gmp Check_emp.lp > Check_emp.out' returned with exit status 34304.
```

The process IDs preceding the command differ. Both `Check_emp.out`
files are empty; no `.rat`, parser result or jet answer was acquired.
The frozen LattE call site is `code/latte/CheckEmpty.cpp:155` in the
checked-writer worktree. Its `latte_system.cpp:35–42` maps a nonzero
shell result to count exit one. A read-only diagnostic also found
`dd_wordlenmax = 1024` in the installed cddlib header; the retained
4096-bit LPs contain decimal tokens with 1,234 digits (1,235 characters
with sign), versus 617/618 at width 2048. This is consistent with a
token-width issue, but these observations do **not** identify the exact
abort instruction or prove its cause. No additional binary invocation
was used to diagnose it.

The failed request, original/submitted H-representations, `Check_emp.lp`,
empty output, stdout/stderr, resource record and outcome remain bound in
[case 2](../code/results/latte-single-carry-large-cases/case-0002/outcome.json)
and [case 3](../code/results/latte-single-carry-large-cases/case-0003/outcome.json).
These errors are neither resource-limit certificates nor zero-GF
answers. A different native path would require a new source/version and
declaration; it is outside this record.

## Costs and retained evidence

| Selected bit-work ledger | Small | Large |
| --- | ---: | ---: |
| Native wrapper, including binding and outcome I/O | 8,343,627,928 | 58,989,107,760 |
| Bounded parser | 7,675,798 | 18,030,285,486 |
| Frozen jet producer | 3,180,472,422 | 547,533,465,796 |
| Independent audit | 29,018,971,729 | 1,000,566,803,006 |
| Packaging before final-summary write | 524,110,752 | 77,679,621,248 |

The audits counted 2,801,696 and 5,941,448 operations respectively.
Their charges include the declared
recipe reservation, metadata loading, determinants, literal paths,
Laurent arithmetic and comparisons. The printed closing packaging
ledgers were 538,267,200 and 77,686,491,808 bits. Each stored summary excludes its
own final write. These are conservative logical proxies; native
integer-operation counts and a physical memory cap are not inferred.
Per-process OS usage and native wall intervals remain in the case
records, separately from Python accounting.

The small and large phase times were 4.549294 and 5.340315 seconds,
including native acquisition, independent arithmetic and intermediate
retention but excluding the respective final summary write. The two
completed large native intervals were approximately 0.117641 and
0.117227 seconds; the failed ones were 0.053933 and 0.055556 seconds.
These finite local observations are not extrapolated to arbitrary carry
instances or full prefix acquisition.

| Retained data | Small | Large |
| --- | ---: | ---: |
| Native case files, bytes | 291,081 | 270,612 |
| Jet artifacts | 16 | 4 |
| Decoded jet bytes | 391,690 | 234,387 |
| Compressed jet bytes | 52,688 | 21,067 |
| Terminal summary bytes | 29,573 | 11,835 |

The summaries link the original native outcomes and every jet artifact;
they do not duplicate the full certificates. The native case files total
561,693 bytes across both phases, with 20 jet artifacts totaling 626,077
decoded and 73,755 compressed bytes.

A subsequent read-only integrity pass checked all 28 declared
source/specification/preparation/native file bindings, every retained
native artifact hash, all compressed and decoded jet hashes, and the
exact aggregate wrapper/parser/jet ledgers. The large pass also checked
the accepted small-summary binding. These inspections reran no native,
parser, jet or reference arithmetic. A separate integration review
verified the small summary and its 30 outcome/jet bindings before the
large phase, then the large summary and 44 artifact bindings afterward.
All original sources, plans, declaration and native files
remained unchanged.

## Large scope and reproduction

The four fixed wide requests have $h=2048,4096$, scale three, a full raw
predicate of period one, and source interval $[0,K/4)$ or $[0,K/2)$.
Their true carry supports are nonempty geometric progressions of sizes
$(K-4)/12$ and $(K-4)/6$ respectively. These actual large-modulus native
inputs differ from the earlier supplied-box jet controls. The finite
field dimension is four throughout this protocol; no faithful
large-function-space fingerprint or general runtime conclusion follows.
The 2048-bit successes validate the two selected values after actual
native acquisition; the 4096-bit acquisition failures remain unresolved
in this version.

The staged commands are `prepare`, `declare`, `small` and `large` for
`python3 code/check_latte_single_carry.py`. Each stage requires fresh
destinations; the declaration and preparation must match all frozen
sources. Reproduction requires a separately reviewed path/version
configuration and the exact bound native installation, never deletion
or overwriting of these outcomes. Successful progress snapshots are
intermediate and are excluded from the proposed terminal artifacts.
