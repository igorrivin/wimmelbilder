# Proposed controls for actual single-carry acquisition

This is an unexecuted design for an independent checker of
[latte_single_carry.py](../code/latte_single_carry.py). The runner is still
bound to a separate checked-output native build. No native, parser,
jet or reference-arithmetic call is authorized by this document. The
final checker, exact budgets, installation bindings and recipes must pass
static review before metadata preparation and a numerical declaration.
The earlier [parser controls](latte-parser-controls.md) remain immutable.

## Fixed geometric families

Each request uses the runner's exact fields
`(h,p,c,alpha,beta,A,B,L,U)`. The eight small ordinary requests
are:

| Label | Request |
| --- | --- |
| quarter | `(4,1,3,0,0,0,4,0,1)` |
| full | `(4,1,3,0,0,0,8,0,1)` |
| periodic even source | `(4,2,5,1,0,0,8,0,1)` |
| negative raw offset | `(5,4,7,3,-5,0,16,1,3)` |
| negative raw slope | `(5,8,11,-3,17,2,14,2,7)` |
| nonunit raw slope | `(6,16,15,2,-33,1,24,5,12)` |
| empty carry | `(4,1,1,0,0,0,8,0,1)` |
| singleton support | `(3,4,5,1,0,1,2,1,2)` |

Two direct-empty requests set respectively `A=B` and `L=U` in the
quarter request. Two invalid requests alter its width to one or period to
three. Two resource controls target zero native wall budget and zero
parser terms. The last control can invoke native acquisition once but
cannot adopt a parsed GF; the first cannot start a native process.
Exact expected status/stage assertions will
be derived from the final source, including retention-only status after
an exhausted main serialization budget.

This gives 14 small runner calls, at most nine actual native processes
and at most 16 jet calls: two fixed points for each ordinary completed
result. Direct-empty, invalid and resource controls receive no jet call.
A nonempty real padded polytope with no lattice points is distinct
from the direct-empty endpoint shortcut.

The proposed large phase has four runner calls: widths `h=2048,4096`,
each with `p=1,c=3,alpha=beta=0,L=0,U=1,A=0`, and `B=K/4` or `B=K/2`.
There are at most eight jet calls. These are actual large carry instances,
not supplied cone decompositions or factorization inputs.

For even $h\ge4$, the full scale-three carry support is exactly
$$
 (K+2)/6\le u\le (K-4)/3,
 \qquad w=3u+1-K/2.
$$
Intersecting with $u<K/4$ gives $(K-4)/12$ points, an odd number.
The full source gives $(K-4)/6$ points, an even number. Thus the two
point-one expected values are respectively one and zero, on nonempty
exponentially large supports. Both generating polynomials are one
geometric progression, so the second fixed-point value also has an exact
bounded oracle. No source points are enumerated in this phase.

## Independent acceptance checks

For every small ordinary or direct-empty request, enumerate its at most
32 source odd indices. Compute the actual raw quotient/remainder with
`divmod(alpha*u+beta,p)`, and the actual output quotient/remainder with
`divmod(c*(2*u+1),K)`. Keep a point precisely when its raw residue is in
`[L,U)` and the second quotient is odd. Record the unique lattice
coordinates and output index, and check all six submitted integral
inequalities. This checks signed quotients and the original carry
condition independently of the padded matrix construction.

Every complete ordinary native expression is specialized at the fixed nonzero
points one and two in $\mathbf F_{16}$ by the frozen finite-jet producer.
A separately metered reference reconstructs the signed monomial
perturbations using generalized integer binomial coefficients, uses
polynomial extended Euclid for field inverses and truncated coefficient
multiplication, and sums Laurent coefficients of degrees $-3$ through
zero. It requires cancellation of the three negative coefficients and
agreement of the constant with the literal or geometric-sum oracle.
No outcome-dependent probe selection occurs. If a specialization caps,
its incomplete certificate is retained and no value is accepted.

The checker also independently checks each parsed ray determinant,
input/output byte bindings, original input preservation, process exit,
parser spans/status, native resource records and all summed wrapper,
parser, jet and reference ledgers. Native intermediates and complete
parsed expressions are bound in their original per-case directories;
they need not be copied into every numerical record.

These fixed-point comparisons are finite exact-value evidence under
the pinned external-algorithm boundary. They are not a replay of every
cone split, a proof of the entire acquired generating-function identity,
or a faithful fingerprint of a 2048/4096-bit function space. Field
dimension remains four in these controls. The separate earlier actual
large-field jet tests are not rerun or conflated with this acquisition.

## Budgets and retained outcomes

The source fixes the following budgets before any call. Each runner uses
the frozen native defaults (including a 60-second wall cap and 60-second
CPU soft cap per process), with wrapper selected bit-work raised to
$10^{15}$ in advance to cover wide-integer metadata conversion. The
individual parser uses at most 256 terms, 8,192-bit input integers,
24,580-bit intermediate bounds and $10^{14}$ selected bit work; other
parser defaults remain unchanged. This limits the accepted local term
representation rather than hiding a larger native decomposition.

Each jet call has field degree at most four, 256 terms, 8,192-bit inputs,
32,768-bit intermediates, jet degree four, one million field operations,
100,000 series products, one million live coefficients, 512 million
certificate bits, 1,024 million payload bits and $10^{15}$ selected bit
work. Other frozen jet defaults remain in force. The one cumulative
independent reference ledger per phase has 200 million counted
operations, $10^{18}$ selected bit work, 1,500 million logical payload
bits and at most 10,000 literal iterations. Exact per-call effective cap
dictionaries are stored in the declaration.

Each phase additionally caps summed wrapper work at $2\cdot10^{16}$,
parser work at $2\cdot10^{15}$, jet work at $3\cdot10^{16}$, retained
native-case files at 512 MiB, and decoded jet artifacts at 256 MiB. A
single jet artifact is bounded by 16 MiB decoded and written as a separate
gzip object; native outcomes stay in their original bounded case files.
The frozen bounded JSON helper has its separate unchanged preparation,
hashing and serialization ledger. A failure capsule has an independently
charged $10^{16}$ packaging allowance and 64 MiB decoded limit; there is
no attempt to emit an unbounded combined phase object. Fixed budgets allow
complete outcome retention even when an acquisition or specialization
caps. Native CPU/RSS/I/O statistics remain distinct from Python logical
bit-work counters; no physical native RAM bound or native bit-operation
count is inferred.

Sources and both the original grammar writer and the new checked-output
writer/install must be bound explicitly. One metadata-only preparation
captures native bindings and bounded serialization controls. A separate
declaration binds those exact bytes and fresh paths. The large phase must
verify a matching successful small summary before its first acquisition.

Every fixed case is attempted once under the declared policy. Small
ordinary requests and jets must complete; the two prescribed resource
controls must reach their named guards. Large runner results with status
`resource_limit`, `native_error` or `invalid_native_output`, and jet
`resource_limit` results, are retained before continuing through the
fixed schedule. Runner statuses `binding_error`, `runner_error`,
`retention_incomplete` and `interrupted` are fatal; they do not receive
the continuing-exit policy. Unexpected small outcomes, independent-audit
caps and global budget or packaging failures also stop the unattempted
suffix.
Separate emergency
packaging preserves acquired outcomes and partial locators. The final
record distinguishes requested runner calls, actual native starts,
parser calls, jet calls, verified values, incomplete outcomes and
unattempted work. Successful progress files are not terminal artifacts.
