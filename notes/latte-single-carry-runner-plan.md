# Proposed bounded native acquisition of a single carry

This is the unexecuted contract for
[latte_single_carry.py](../code/latte_single_carry.py). It constructs the
actual public three-dimensional carry polytope, invokes the isolated
[checked-writer LattE installation](latte-checked-writer-build.md), and passes only a completed
native output to the separately frozen
[bounded term parser](latte-unimodular-parser-contract.md).
No native, parser, field or arithmetic-reference call has been made in
preparing this source. Syntax compilation and read-only binary linkage
inspection are preparation only. Numerical fixtures and invocation counts
will be fixed in a separate reviewed declaration.

## 1. Input and exact integer geometry

The API is
`acquire_single_carry(request, case_directory, expected_bindings, caps=None, parser_caps=None)`.
The request has exactly the nine integer fields
`h,p,c,alpha,beta,A,B,L,U`, with
$$
 K=2^h,\quad h\ge2,\quad p>0,\quad p\mid K/2,\quad
 0<c<K,\ c\text{ odd},\quad
 0\le A\le B\le K/2,\quad0\le L\le U\le p.
$$
The integers $\alpha,\beta$ may have either sign. No unit assumption on
$\alpha$ is needed for the unique raw quotient. The intended lattice set is
$$
 A\le u<B,\quad L\le\alpha u+\beta-pt<U,\quad
 0\le cu-Kv+(c-1-K)/2<K/2.
$$
The final band is exactly the odd-quotient carry condition. Its integer
output index is $w=cu-Kv+(c-1-K)/2$. Thus the multivariate output is
specialized with linear form $(c,0,-K)$ and external exponent
$(c-1-K)/2$; the runner returns these descriptors but performs no field
evaluation.

If $A=B$ or $L=U$, the result is directly empty and the native invocation
count is zero. Otherwise the runner writes the lattice-equivalent padded
H-representation in **LattE format**, beginning with `6 4`. With row
convention $b+a_1u+a_2t+a_3v\ge0$, the six integral rows are
$$
\begin{pmatrix}
1-2A&2&0&0\\2B-1&-2&0&0\\
2\beta-2L+1&2\alpha&-2p&0\\
2U-1-2\beta&-2\alpha&2p&0\\
c-K&2c&0&-2K\\2K-c&-2c&0&2K
\end{pmatrix}.
$$
No `NONNEGATIVE` line or dilation is added. In particular $t,v$ are
unrestricted integers. Half-unit padding gives a full-dimensional real
box even for singleton integer bands. Its exact geometry and assurance
boundaries are in the [acquisition note](single-carry-cone-acquisition.md).

## 2. Native and dependency binding

`capture_bindings(caps=None)` is a distinct metadata-only preparation
interface: it hashes files and records paths, but constructs no polytope
and launches no process. Success returns `bindings` and `work`. A hash,
file, cap or interruption failure instead returns an explicit status,
bounded reason, `bindings_prefix`, active file label and the paid work
ledger; no complete `bindings` key is present. A future declaration must
bind its exact successful result.
The execution API requires exact matching bindings before a native call
and again after a successful native exit. The count executable, liblatte,
build configuration, original grammar writer, actual instrumented writer,
patch and parser must also match their already pinned hashes.

The bound file set contains:

* installed `count` and `liblatte.0.dylib`;
* `/opt/homebrew/bin/scdd_gmp`;
* NTL, cddgmp, gmpxx and gmp dynamic libraries, with resolved paths;
* the generated LattE build configuration, original grammar writer,
  instrumented writer and exact patch;
* this runner and the frozen parser source.

The `scdd_gmp` executable is necessary: the inspected default LattE input
path invokes it for `CheckEmpty`, using the configured absolute path.
The installed library also loads GMP through both an `opt` path and its
6.3.0 Cellar path; the runner checks that these resolve to the same file.
The same check covers `scdd_gmp`'s direct cddlib 0.94n Cellar dependency.
Read-only `otool -L` inspection found no other non-system transitive
libraries in these native dependencies. The system shell, `rm`, libSystem
and libc++ are platform dependencies. Their OS/runtime identity is
recorded, rather than claiming to hash libraries supplied by the macOS
shared cache. The platform record omits the hostname. The external
algorithm remains trusted at this boundary.

The original writer did not explicitly test stream failure after output.
The separate installed variant checks opening the `.rat` file and checks
the stream after every existing `endl` flush, exiting nonzero on failure.
Its exact patch changes neither term grammar nor cone arithmetic. This
prevents a reported stream-open/write/flush failure from being accepted
as a completed run merely because a truncated file ends at a term
boundary. It is not a claim of durable `fsync`, a verified operating
system, or a replay of the generating-function identity. The original
writer bytes remain the parser's unchanged grammar reference.

The only native command is the fixed argument vector

```text
<pinned-count> --dual --maxdet=1 --multivariate-generating-function carry.in
```

It runs in a fresh per-case directory. The runner never interpolates input
integers into a shell command. LattE's own known shell subprocess inherits
the process group, resource limits and restricted environment. `PATH` is
`/usr/bin:/bin`; locale is C; `TMPDIR` is the fresh case directory.
`HOME` is omitted, and no `DYLD_*` overrides are inherited. Reusing an existing case
directory is rejected; no earlier outcome is overwritten or deleted.

## 3. Limits and retained process outcomes

Proposed defaults, still subject to a fixed declaration, are:

| Limit | Default |
|---|---:|
| Input integer magnitude | 16,384 bits |
| $h$ | 8,192 |
| Wrapper intermediate integer | 65,536 bits |
| Padded H-representation | 1 MiB |
| Native wall interval | 60,000 ms |
| CPU soft limit per process | 60 s |
| Monitor interval | 50 ms |
| Open file descriptors per process | 128 |
| Hard size per native regular file | 16 MiB |
| Observed size per stdout/stderr log | 2 MiB |
| `.rat` size | 16 MiB |
| Observed case file count / total bytes | 64 / 64 MiB |
| Total retained-artifact hashing budget | 64 MiB |
| Outcome metadata bytes | 32 MiB |
| Wrapper selected bit-work charge | $10^{12}$ |

File binding has additional fixed per-file and total-byte limits. Parser
limits are independently supplied and recorded; the parser source stays
at its frozen hash. The wrapper does not increase them after an outcome.

Before `exec`, the child sets `RLIMIT_CPU` (hard limit one second after
the soft limit), `RLIMIT_FSIZE`, `RLIMIT_NOFILE`, and disables core dumps.
These limits are inherited by subprocesses. The CPU limit is per process,
not a claimed hard aggregate limit over a process tree. Wall time, log
size, file count and total retained bytes are monitored. Polling can
observe an overshoot; it is recorded as a cap, not treated as within the
budget. There is no claim of a filesystem quota or a hard native memory
bound. The per-file hard limit is a separate protection against a fast
single-file writer between polls.

A cap or interrupt kills the entire native process group, reaps the main
child, retains its exit/signal, elapsed time and OS-reported resource
usage, and leaves all files in place. No retry or alternate native option
is attempted. A nominally completed main process with a surviving
descendant is rejected. `wait4` statistics are OS process accounting;
they are not native integer-bit-operation counts. The wrapper reports
its own hashing, serialization and monitoring ledger separately and
never infers internal LattE/LLL operation counts from elapsed time.

## 4. Acceptance and failure prefixes

Only a zero native exit with no triggered guard, unchanged dependencies,
a regular bounded `carry.in.rat`, and the expected completed-writer log
marker permits parsing. The parser is called once. A parser cap or invalid
term makes native acquisition incomplete; no relaxed parse follows.
Empty native bytes are acceptable only after these same successful
process checks, and still have external-algorithm assurance.

The runner retains request/caps/bindings, exact input rows and bytes
(including a separate original-input copy), stdout/stderr, remaining
native intermediates, raw `.rat`, parser result or prefix,
and an artifact hash manifest. Direct empty results have no native call.
The output directory is preserved for every status. Native scratch files
deleted by the external program are not reconstructed; neither polling
nor retained file sizes measure cumulative native disk I/O. If artifact hashing
or final metadata serialization caps, completion is withdrawn and a
bounded retention diagnostic is written from a separately reserved
64 KiB diagnostic allowance with an independent prepaid $10^8$ selected
bit-work charge. This entire charge is recorded on entering the fallback,
even if fallback retention fails; its two-pass conversion, byte and write
checks use their own bounded ledger. The record stores the prepaid charge
and the caller also receives the measured closing diagnostic ledger.
An incomplete manifest is not advertised
as a complete binding of all files. Physical I/O failure or process
termination remains a surrounding driver obligation.

The JSON policy permits at most 20,000 decimal digits during this
single-threaded API call and restores the previous Python policy on all
exits. Integer conversion is precharged quadratically in bit width;
measurement and emission are separate passes. The final returned
`outcome_binding` and `closing_work` describe the persisted outcome and
the subsequent serialization charge; the outcome file cannot contain
its own hash. If a caller later archives the returned object, that is
another separately charged packaging operation.

Consumers must require top-level `status == "complete"`. A parsed term
certificate retained under a later wrapper failure is diagnostic data,
not an accepted full acquisition. No value, parity, factor test or random
identity assertion is computed by this runner.

## 5. What the later controls must establish

The runner remains unexecuted. A later plan must fix all requests, empty
and resource cases, native caps, bindings and fresh destinations before
the first native call. Small controls should independently enumerate the
actual $(u,t,v)$ set or its unique quotient representatives and compare
the acquired signed expression through independent exact evaluations.
Large controls require bounded analytic families, not enumeration of the
source domain. For example, $c=3$ on a literal source interval gives a
single carry interval and geometric progression; this can validate an
actual wide carry acquisition without supplying unknown factor values.

Successful local parsing and numerical controls do not manufacture a
full split/apex proof certificate. The present assurance is a bound
external algorithm plus local signed unimodular term checks. Rooting the
whole GF identity in independently replayed cone splits is a separate
stronger integration. Neither route by itself supplies arbitrary
recursive carry closure or general inverse-prefix readout.
