# Order sources: a portable experiment and its exact scope

The experiment separates two questions: how cheaply a public integer
source can be applied to a modular group, and whether that source covers
the group-order primes needed for a useful probability of finding a
factor. The first question has a concrete implementation here. The second
has conditional theorems and exact bounds for the supplied inputs, not a
general positive answer.

## Run it

From the repository root:

```sh
python3 code/order_stream.py smoke
python3 code/order_stream.py check-fixtures
```

The smoke checks use only the Python standard library. They test 1,544
unit sources, 3,000 intermediate power identities, 704 raw-gcd exits,
three source recipes and cap/early-stop cases. The fixture checker
verifies eight short primality certificates with twelve modular powers.

For actual large runs, install the optional native backend in your Python
environment and run:

```sh
python3 -m pip install python-flint
python3 code/order_stream.py large --bits 4096 --recipe geometric61 \
  --draws 1 --compare-final --output code/results/orders-rerun.json
```

Omit the selection flags to run both sizes, all three recipes and two
stored sources per recipe. `--compare-final` additionally constructs the
large final exponent and pays for a separate native modular power.
`--steps 128` requests an incomplete prefix; it is labeled an iteration
cap, not a completed failure. The time limit is checked between native
powers, not an interrupt inside one power. Large mode refuses a silent
fallback to Python integer modular exponentiation.

The implementation is [one self-contained module](../code/order_stream.py).
It has no imports from the research archive. `compile_source(N, recipe)`
and `order_stream(N, u, S)` receive no factorization. Constructed factors
appear only in fixture verification and the separately named
`diagnostic_probability` function.

## Sources and their cost

For public integers $b\ge2$, $m\ge2$, all nonzero differences in

$$
                         1,b,b^2,\ldots,b^m
$$

have exactly the combined prime support of

$$
                  b,\quad b^1-1,\ldots,b^m-1.                \tag{1}
$$

Indeed $b^j-b^i=b^i(b^{j-i}-1)$; conversely each displayed support
source occurs in a table difference. The proof is formalized in
[GeometricSupport.lean](../formalization/Wimmelbilder/GeometricSupport.lean).
There are $O(m)$ represented sources and chain multiplications, rather
than $O(m^2)$ explicit pair differences.

The positive support accumulator starts at $S=1$. For each positive
source $Z$, it computes

$$
 L=\operatorname{bitlength}Z,\quad
 D=\gcd(Z,S^L\bmod Z),\quad S\leftarrow S(Z/D).               \tag{2}
$$

Every prime power in $Z$ whose prime is already in $S$ is removed by
$D$. Thus the update preserves the union of prime supports, without
factoring the sources. The accumulator divides their product. For (1),

$$
 \log_2 S\le\left(1+\frac{m(m+1)}2\right)\log_2 b.          \tag{3}
$$

The $O(m)$ claim counts sources, gcds, modular powers and support
updates. It is not $O(m)$ bit operations: source values have
$O(m\log b)$ bits, and the accumulated state can have
$O(m^2\log b)$ bits. Their generation and arithmetic are charged.

The declared recipes are base-two geometric cutoffs 15 and 61, and a
translated recipe: construct $q_k=2^k-1$, $k\le3$, then include
$q_k^j-1$, $j\le5$, for $q_k\ge2$. The translated bases are 3 and
7. The base one is skipped because its differences are integer zero.
This is a concrete additional order promise, not a general source-density
theorem: a target prime can be captured when a translated base has small
order even if base two does not. Translation does not dominate a longer
ordinary table on every input.

## Exact streaming and early stopping

Set $n=\operatorname{bitlength}N$, $F_j=(N-1)S^j$, and

$$
 x_0=u^{N-1}\pmod N,\qquad x_{j+1}=x_j^S\pmod N.
$$

Then $x_j=u^{F_j}\pmod N$, with no unit or primality assumption.
[StreamPowers.lean](../formalization/Wimmelbilder/StreamPowers.lean)
proves the monoid, residue-ring and executable modular-power forms.
The connection from covered residual prime support to an annihilator is
proved in [ResidualAnnihilator.lean](../formalization/Wimmelbilder/ResidualAnnihilator.lean).

The public routine checks the raw gcd, then every
$\gcd(x_j-1,N)$. It returns a checked proper divisor immediately.
At a whole-modulus identity it runs ordinary halving of the known
annihilator and then stops this source. For an odd modulus, halving an
annihilating exponent fails exactly when the original local prime-power
orders all have the same 2-depth. Later multiples do not change those
depths. Hence an early global halving miss cannot hide a later success.
The completed adaptive stream contains the fixed final-filter success
event **pointwise**, without conditioning on completed or favorable seeds.

Normally the stream stores $N,u,S$ and one current residue rather than
the $O(n\operatorname{bitlength}S)$-bit final exponent. It still pays
$n$ modular powers with an $S$-sized exponent and $n+1$ stream
gcds. Its modular-arithmetic scale is comparable to one final power with
that many exponent bits. The optional halving branch materializes its
odd exponent, and diagnostic checkpoints use extra storage; both are
reported separately. A shorter representation is not an exponential
arithmetic speedup.

## Historical measurements versus new extraction checks

[orders-historical.json](../code/results/orders-historical.json) is a
compact extract of the earlier R114 run, retaining archive hashes,
original outcomes and original timings. It is **not** a run of the
extracted module. Personal paths and machine identifiers are omitted.
[orders-inputs.json](../code/fixtures/orders-inputs.json) contains the two
constructed certified inputs, their minimal certificates and explicit
raw sources. The inputs are not claimed to be uniformly sampled
semiprimes. Each stored source is reused across recipes, so those
comparison outcomes are correlated.

All twelve historical streams completed all $n$ updates and missed.
Six separately charged powers of the fully materialized final exponent
matched their endpoints. The following are historical timings from one
native-backend run, not portable speed guarantees:

| Modulus bits | Recipe | Support bits | Final-exponent bits | Two stream times, seconds |
|---:|---|---:|---:|---:|
| 2048 | Geometric 15 | 74 | 153,104 | 0.179, 0.192 |
| 2048 | Translated 3×5 | 35 | 71,748 | 0.110, 0.112 |
| 2048 | Geometric 61 | 1,158 | 2,371,967 | 2.105, 2.038 |
| 4096 | Geometric 15 | 74 | 306,209 | 1.159, 1.151 |
| 4096 | Translated 3×5 | 35 | 143,496 | 0.639, 0.634 |
| 4096 | Geometric 61 | 1,158 | 4,743,933 | 14.169, 14.574 |

[orders-extraction-check.json](../code/results/orders-extraction-check.json)
records **new** selected runs of the portable module: 2048-bit geometric
15 and 61, and 4096-bit translated 3×5. Every selected endpoint,
all-step transcript hash, iteration count and gcd count matches the
historical record. Their separately materialized final powers also agree.
New timings are saved under their own provenance, not substituted into
the historical table.

## What the misses do and do not show

For a fixed source $S$ and a certified distinct semiprime $N=pq$, put

$$
 H_\ell=\frac{\ell-1}{\gcd(\ell-1,(N-1)S^n)}.
$$

Any stream factor from a unit source requires at least one final local
identity: an earlier identity persists because $F_j\mid F_n$, and
halving is invoked only after both identities hold. Independent uniform
CRT unit components therefore give the exact acquisition upper bound

$$
 \Pr(\text{factor}\mid u\text{ unit})
 \le\eta=H_p^{-1}+H_q^{-1}-(H_pH_q)^{-1}.
$$

For raw draws in $1,\ldots,N-1$, add their proper-gcd probability
$\nu=(p+q-2)/(N-1)$: the upper bound is
$\nu+(1-\nu)\eta$. The source candidates themselves have gcd one
with these inputs, as checked; a source that already factors $N$
would need a separate exit term.

The saved exact rational certificates bound raw success by $2^{-1018}$
for all three 2048-bit recipes, $2^{-2040}$ for the two smaller
4096-bit recipes, and $2^{-2034}$ for cutoff 61 at 4096 bits. These are
mathematical bounds for these fixed inputs and recipes, not statistical
inferences from twelve misses. They leave open other public sources,
other control/readout mechanisms, and favorable input classes.
