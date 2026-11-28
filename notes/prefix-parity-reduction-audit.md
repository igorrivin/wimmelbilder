# Checks of the proper-divisor prefix-parity reduction

The [independent checker](../code/check_prefix_parity_reduction.py) tests a
precisely defined conditional reduction. For a distinct odd semiprime
\(N=pq\), \(p<q\), let \(n\) be its binary length and define
\[
 C_N(z)=\#\{d:2\le d<N,\ d\mid N,\
              \text{the padded }n\text{-bit expansion of }d
              \text{ starts with }z\}.
\]
The reduction receives \(N\) and an oracle returning only
\(C_N(z)\bmod2\). It receives neither factors nor integer counts.
The [saved checks](../code/results/prefix-parity-reduction-checks.json)
bind the checker source and the reused fixture.

This establishes a tested **oracle reduction**. It does not supply a
polynomial-time implementation of that counting oracle, and it does not
identify an undefined counting function from another formulation with
\(C_N\).

## Exact cover and query bound

Put \(m=\lfloor\sqrt N\rfloor\). The interval \([2,m]\) contains
exactly the smaller prime \(p\). Cover \([0,m]\) by the aligned dyadic
blocks specified by the binary expansion of \(m+1\), in decreasing size.
The two extra integers zero and one contribute nothing to a proper-divisor
count. Every block is one ordinary padded prefix; no interval-count
oracle or extra inequality constraint is needed.

Exactly one block has odd count. Query blocks until reaching it, then
query the zero child at each remaining bit. Select that child when its
parity is one and the other child otherwise. The selected parent always
contains exactly one proper divisor, so this recovers \(p\).

If the selected block is number \(j\), counting from one, and has size
\(2^k\), there are \(j\) block queries and \(k\) descent queries.
The block exponents are distinct decreasing integers, hence
\[
 j+k\le\lfloor\log_2(m+1)\rfloor+1
       \le\lfloor n/2\rfloor+1.
\]
The checker verifies this inequality for every possible block position,
not just the position chosen in a test. Exact integer square root, block
construction, prefix arithmetic and final division take polynomial bit
work outside the oracle calls. Therefore a **uniform** polynomial-time
algorithm for \((N,z)\mapsto C_N(z)\bmod2\) would give deterministic
polynomial-time factoring on this promise class.

These observations do not assume that factoring is hard. They also do
not extend the unique-divisor premise silently to general composites,
arbitrary bit-length restrictions, auxiliary-extension counts or weighted
prefix counts.

## Declared small grid and independent oracles

The fixed grid consists of all 300 unordered pairs of distinct odd primes
at most 101. Primality in this bounded set is checked by elementary trial
division. For each product \(N\), the oracle's proper-divisor list is
acquired independently by testing **every** integer from 2 through
\(N-1\); it is not populated from the two primes used to select the
test input.

All 300 recoveries pass. The checker performs 633,044 literal divisor
tests and the reduction makes 1,626 parity queries in total. The maximum
is seven queries; 258 models attain their individual sharp bound.

For every model, independent interval comparisons verify the cover,
its ordering, unique occupied block and every selected child partition.
On the small grid, the blocks are additionally expanded and compared
with the literal interval \([0,m]\). Every queried answer is checked
against the divisor list. The full query traces are retained.

For the fixed inputs 15, 21 and 35, the checker also visits **every**
padded prefix, including the empty prefix and full-length leaves:
221 prefixes altogether. Binary-string prefix counts independently match
the oracle's integer-shift test, and all nonleaf child partitions agree.
These checks supplement rather than replace the ordinary reduction proof.

## Large oracle simulations, explicitly not factor acquisition

The existing `code/fixtures/orders-inputs.json` supplied two natural
additional controls. Its 2048- and 4096-bit inputs and known diagnostic
factors are unchanged. The checker verifies the eight supplied
power-two/large-prime-divisor certificates using 12 modular power checks,
then uses the supplied factor pair to **simulate the prefix oracle**.

| Input bits | Dyadic blocks | Queried blocks | Descent queries | Total oracle queries | Sharp bound |
|---:|---:|---:|---:|---:|---:|
| 2048 | 515 | 170 | 682 | 852 | 1024 |
| 4096 | 1001 | 335 | 1365 | 1700 | 2048 |

Both simulations recover the supplied smaller factor. They demonstrate
the actual-size query arithmetic and bound only. They do **not** acquire
these factors, construct an efficient arithmetic counting oracle, or
measure the unknown cost of that oracle. Every large query is evaluated
and its exact answer stream is hashed; the long prefixes are not all
serialized. Public fixture hashes, factor product checks and certificate
checks are retained separately.

The certificate verification is elementary: the power-two witnesses
force every prime divisor above the square root; the other certificates
use an already certified prime divisor of \(r-1\) exceeding \(\sqrt r\)
to force the same conclusion. No primality heuristic or factor search is
used in this fixture-validation step.

## Reproduction and formal scope

```sh
python3 code/check_prefix_parity_reduction.py \
  --output code/results/prefix-parity-reduction-checks.local.json
```

The ordinary cover, unique-block and descent argument is stated above.
This checker verifies bounded integer instances and source bindings; it
does not claim that the entire reduction or its complexity theorem has
been formalized in Lean. A separately checked finite partition or branch
lemma would cover only its explicitly stated part of the argument.
