# Actual-size streams of a divided-Frobenius carry constraint

This experiment constructs the first divided-Frobenius parity polynomial
of six public multiplication columns on the existing certified 2048- and
4096-bit inputs. It measures representation construction, hashing and
separate diagnostic evaluation. It performs no factor search, polynomial
closure, tensor contraction or success-rate experiment.

The source is [valuation_column_stream.py](../code/valuation_column_stream.py).
The [small checks](../code/results/valuation-column-checks.json),
[pre-execution declaration](../code/results/valuation-column-declaration.json)
and [actual streams](../code/results/valuation-column-large.json) bind its
SHA-256 digest and the inherited fixture/compiler digests. The two inputs
are unchanged from [the carry-column experiment](carry-column-system.md).

## 1. Public source and coefficient identity

For public input $N$, public operand lengths $\alpha,\beta$, and public
column $k$, put $L=\alpha+\beta$,
$b=\lceil\log_2\min(\alpha,\beta)\rceil$ and $M=2^{b+1}$.
The existing exact carry constraint is
\[
 q_k=S_k+c_k-2c_{k+1}-N_k=0\pmod M,
 \qquad S_k=\sum_{i+j=k}x_i y_j,
\]
with endpoint carries zero. Each internal carry has $b$ Boolean bits.
The compiler acquires just this selected source row, using canonical
coefficients in $\{0,\ldots,M-1\}$; it does not acquire the whole older
column stream. Since $M$ is divisible by four, replacing signed
coefficients by these representatives does not change either parity of
$q_k$ or parity of $F(q_k)$, where
\[
 F(q)=\frac{q(q-1)}2.
\]
For a Boolean polynomial $q=\sum_a c_a m_a$, the exact integer identity is
\[
 F(q)=\sum_a\binom{c_a}{2}m_a+
       \sum_{a<a'}c_a c_{a'}m_a m_{a'}.
\]
Reduce coefficients modulo two and multiply Boolean monomials by taking
the union of their variable supports. The stream emits a diagonal term
when $\binom{c_a}{2}$ is odd, followed by every pair of odd-coefficient
source terms. In particular,
\[
 q=0\pmod4\quad\Longleftrightarrow\quad
 q=0\pmod2\ \text{ and }\ F(q)=0\pmod2.
\]
The [theory note](valuation-frobenius.md) and
[ValuationFrobenius.lean](../formalization/Wimmelbilder/ValuationFrobenius.lean)
separate the checked integer certificates from the ordinary stream and
complexity arguments. This first parity constraint alone does not
restore the full original precision $M$.

## 2. Why the emitted count is the unique ANF count here

Let $m$ be the number of partial products in the selected column,
$i=\mathbf1_{k>0}$, $o=\mathbf1_{k+1<L}$, and $c=N_k$.
The odd-coefficient source terms are the $m$ products, the incoming
least-significant carry bit if present, and the constant if $c=1$.
The diagonal terms are the incoming second carry bit if $b\ge2$, the
outgoing least-significant carry bit, and the constant when present.
Thus the emitted count is exactly
\[
 \binom{m+i+c}{2}+i\mathbf1_{b\ge2}+o+c.
\]
The degree histogram, for degrees zero through four, is
\[
 \left(c,\ ic+i\mathbf1_{b\ge2}+o,\ mc,\ mi,\ \binom m2\right).
\]

For a fixed column, its partial products have disjoint two-variable
supports. Their pairwise unions are therefore distinct quartic terms.
A product with the incoming low carry bit gives a distinct cubic term;
a product with the constant gives its distinct quadratic term. The
remaining singletons are mutually different carry bits, and the
constant has degree zero. These facts prove that every emitted support
is distinct **before substituting operand pins**. The source checks the
disjointness and variable classes. No million-entry deduplication table
is allocated. The saved data nevertheless distinguish emitted terms
from unique ANF terms and label the structural justification. For an
arbitrary source row, the same emission routine can emit duplicates.

## 3. Declaration, caps and actual measurements

Before execution, the declaration fixed columns
$0,\alpha-1,L-1$ for each of the two inputs. The caps were: 8,192 input
bits, 131,072 variables, 5,000 source terms, 3,000,000 emitted terms,
and 2,000,000 bits of conservatively bounded logical live payload.
Preflight occurs before allocating a source row. Only that row, references
to its odd terms, one emitted support, and hash scratch are needed;
emitted terms are not retained.

The logical bound excludes Python object/allocator overhead and the
outer diagnostic arrays. It is not a resident-memory measurement or a
universal physical-memory cap. Every emitted support is encoded as one
degree byte followed by its sorted fixed-width little-endian variable
indices, and all those bytes are hashed.

| Input bits | Column | Source terms | Emitted = unique ANF terms | Bytes hashed from emitted supports | Measured column seconds |
|---:|---:|---:|---:|---:|---:|
| 2048 | 0 | 12 | 3 | 9 | 0.000102 |
| 2048 | 1023 | 1,044 | 524,802 | 4,721,158 | 1.202876 |
| 2048 | 2047 | 11 | 3 | 7 | 0.000063 |
| 4096 | 0 | 13 | 3 | 9 | 0.000044 |
| 4096 | 2047 | 2,070 | 2,098,178 | 18,879,494 | 4.836884 |
| 4096 | 4095 | 12 | 3 | 7 | 0.000075 |

The center rows contain respectively 523,776 and 2,096,128 quartic
terms. Their logical live-payload bounds are 490,848 and 1,002,080 bits.
Source-row acquisition itself took about 0.000368 and 0.000623 seconds;
the main measured time is term generation, encoding, hashing and the two
outer diagnostic evaluations. These are actual selected-column runs,
not estimates from numerical dimension formulas. They are single-run
measurements, not comparative benchmark claims.

The complete run took 6.764480 seconds, including diagnostic preparation.
Only after all six public plans were fixed did an outer consumer load
the known fixture factors. It constructed the genuine multiplication
assignment and one assignment with bit one of the first factor flipped,
using the altered operands' exact carries. That separate work visited
2,097,152 and 8,388,608 partial products, took 0.140489 and 0.582059
seconds, and retained respectively 45,036 and 98,282 bytes of diagnostic
assignments. These factors never enter source compilation or column
selection.

Both evaluations of every stream agree with the integer formula for
$F(q)$. The genuine assignments satisfy the source congruences. On the
two perturbed center assignments, $q\bmod M=1$ while $F(q)\bmod2=0$;
the first parity test detects the mismatch, and the new defect alone
does not. These outcomes are retained without selecting other columns.

## 4. Reproduction and scope

The small suite independently expands $q^2-q$ in the Boolean quotient,
checks source equality against the frozen carry compiler, and verifies
31 columns on 11,312 active-variable assignments. All 181 emitted small
terms are also literally deduplicated, and five distinct preflight caps
are exercised.

```sh
python3 code/valuation_column_stream.py checks --output code/results/valuation-column-checks.local.json
python3 code/valuation_column_stream.py declare --output code/results/valuation-column-declaration.local.json
python3 -u code/valuation_column_stream.py large --declaration code/results/valuation-column-declaration.local.json --output code/results/valuation-column-large.local.json
```

The construction shows that these declared first-defect representations
can actually be streamed at the requested input sizes. It does not show
that imposing them gives useful factor-projection rank, flatness,
contraction width, or inverse-polynomial progress. Repeated precision
recovery raises degree and support; its cost and arithmetic acquisition
remain separate questions.
