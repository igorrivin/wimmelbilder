# Public acquisition of the first boundary catalogue

`code/boundary_gate_catalogue.py` is a new, unexecuted source implementing
the first-source part of the [reviewed recipe](boundary-directed-gate-catalogue.md).
Its API is `initial_boundary_catalogue(N, caps=None)`. No factor,
field point, successful rank or later branch is an input. Importing it
performs no experiment. Source review, an independent checker and a
fresh finite declaration must precede its first arithmetic calls.

The operation reads the odd input, acquires $h,K,S$ and the actual first
upper child, then constructs its entire odd one-wrap pool. An empty odd
child is returned directly with no catalogue. Otherwise the source
includes the four base-three seed/coset baselines, two reflected
descriptors per pool scale, and the $T_{t_S}$ translate of each raw
descriptor, where $t_S=S$ for odd $S$ and $t_S=S-1$ otherwise. The
optional cofactor pool and later adaptive parents are outside this API.

For $S\ge25$ the source pool has at most thirteen scales. The
implementation also checks its declared count cap before enumeration at
every smaller width. Thus at most sixty raw descriptors are proposed
under default caps. Exact normalized triples are deduplicated in first
occurrence order; every raw proposal retains its index and provenance.
Zero and dependent functions are not removed by that syntactic step.

## The subgroup logarithm is acquired

For a scale $c$, choose $b=\pm c\bmod2K$ in the residues one or
three modulo eight. Let $p=0$ or one accordingly, and put
$u=b3^{-p}\bmod2K$. The inverse of three is obtained directly: for
$m=h+1$, choose $k=1$ when $m$ is odd and $k=2$ when it is even,
and use $(1+k2^m)/3$. Multiplication verifies the inverse.

Now $u\equiv1\pmod8$. To acquire $e$ with $9^e=u\pmod{2K}$,
maintain $v=9^{e_j}$ and $w_j=9^{2^j}$ modulo $2K$, initially
$v=1,w_0=9,e_0=0$. At digit $j=0,\ldots,h-3$, compare bit
$j+3$ of $v$ and $u$. If they differ, multiply $v$ by $w_j$ and
add $2^j$ to $e_j$; then square $w_j$ for the next digit.

The exact invariant is $v\equiv u\pmod{2^{j+3}}$ before a digit
and congruence modulo $2^{j+4}$ afterward. The fact
$w_j\equiv1+2^{j+3}\pmod{2^{j+4}}$ makes the selected multiplication
toggle precisely the next bit. Induction proves it: squaring
$1+2^{j+3}q$ for odd $q$ leaves an odd coefficient after factoring
$2^{j+4}$. The completed endpoint is $\lambda=p+2e$, with
$0\le\lambda<K/2$; an independent direct modular power verifies
$3^\lambda=b\pmod{2K}$ before it is used. This takes $O(h)$
bounded-width modular products, hence $O(h^3)$ schoolbook bit work,
without scanning the cyclic group.

Only the current lift state, completed digit count and selected-bit
prefix are retained. They determine a full independent replay. The
certificate does not store $h$ entire intermediate integers per digit.
All invariant checks, current-state writes and final modular verification
remain charged. A cap preserves the last committed state and entered
versus completed digit counts.

## Derived coefficient maps and bounds

Set $r=(1-\lambda)\bmod(K/2)$. The emitted $F_r$ and its reflection,
together with the baseline seed and optional coset phase, give the
two guarded carries. Their coefficient vectors are retained in the
deduplicated original feature labels. The large-translation index map
also transports those vectors by XOR; it does not assert that the
translated carries still share the original local prefix pattern.

The source has no field, root, Gram or tensor-intersection calls. It
returns no supported-space rank, prefix parity or semiprime value.
The initial catalogue and its large translation still require the
separately reviewed coordinate filter and the full valued intersection.

| Cap | Default |
|---|---:|
| Input width / supplied integer bits | 8,192 / 16,384 |
| Pool scales | 13 |
| Raw / distinct descriptors | 64 / 64 |
| Total entered logarithm digits | 131,072 |
| Selected bit work | $10^{18}$ |
| Logical payload bits | 64,000,000 |

The actual recipe has $8+4q\le60$ raw emissions when $q\le13$.
Its total endpoint arithmetic is $O(qh^3)$; descriptor normalization
and explicit coefficient maps add polynomial work in $h$ and the
acquired catalogue size. Logical certificate storage is $O(qh)$ up to
bounded metadata factors; snapshots are overwritten after charged
updates. Selected-work proxies and logical storage are distinguished
from loading, serialization, independent audit and actual process memory.

Resource and validation exits omit the completed catalogue answer and
retain geometry, pool, current logs and emitted descriptor prefixes.
Unexpected internal exceptions also return a diagnostic outcome with
that retained state; a checker must treat it as fatal. Caps are applied
before pool expansion, descriptor allocation and each lift step.

No numerical observation accompanies this source. The next independent
controls must check subgroup logs, every derived function map, normalized
deduplication and partial records, then use this exact public catalogue
in a separately declared support/intersection experiment.

Independent source review passed after bounding the cap-dictionary length
before constructing its key set. Syntax compilation also passed without
importing or invoking the module. Its byte hash at this checkpoint is
`caa182ff7809d4ec201240d385a786d462e18c22c5127a822995663e58f4de22`.
The underlying next-bit arithmetic is checked in `DyadicLogBitLift`;
the Python loop and complete catalogue remain unexecuted.
