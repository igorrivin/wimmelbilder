# Exact compilation of complete and clipped root packets

The source [root_lift_packets.py](../code/root_lift_packets.py) implements
one acquired class of diagonal root certificates. It does not evaluate
an arbitrary inverse tensor or search for a factor. Importing it makes
no numerical call. The coefficient identities are developed in
[the completion note](halfturn-root-certificate-completion.md).

## Packet and public inputs

Let $M=2^k$, $H=2^h$, $1\le h\le k$, and let $N$ be an odd canonical
residue modulo $M$. A lower feature has the descriptor
$$
 a(2u+1)=[L\le(\alpha u+\beta)\bmod p<U],\qquad
 p\mid2^{h-1},
$$
with canonical endpoints, offset and unit slope. For $p=1$, slope zero
is the canonical unit class. Let $s a$ be its zero extension from
canonical odd residues below $H$ to modulus $M$.

The supplied lower scale $c$ is odd and lies in $[0,H)$. The packet is
$$
       \sum_{c'\in C}(s a)\otimes T_{c'}(s a),
 \qquad C=\{c'\pmod M:c'\equiv c\pmod H\},
$$
optionally intersecting $C$ with a supplied interval $[v,w)\subseteq[0,M)$.
The complete fiber has $2^{k-h}$ scales. Its exponent $k-h$ is retained;
neither the scale list nor an array of that length is constructed.

For the complete fiber, the sum is exactly
$(s a)\otimes\iota(T_ca)$, where $\iota$ repeats the lower function.
At a fixed upper argument $y$, exactly one fiber scale maps the canonical
representative of $c^{-1}y\pmod H$ into $y$. This proves the second-leg
identity without an enumeration.

## Exact readout, including clipping

Root readout gives the formula
$$
 \sum_{\substack{0<x<H\\x^2\equiv c^{-1}N\pmod H}}
           a(x)[Nx^{-2}\bmod M\in C]\pmod2.
$$
The congruence defining the fiber is automatic for these roots; with
clipping, the remaining test is $v\le Nx^{-2}\bmod M<w$. There are
at most four candidates, with the smaller unit groups handled by the
same helper's explicit cases. In a complete packet the membership test
is always true, and no upper-width inverse is computed.

The producer first invokes the unchanged
[inverse/root helper](../code/inverse_involution_parity.py) at width $h$.
It first acquires $N\bmod H$ by an explicit bit mask, so the helper's
arithmetic operands have the lower width.
It evaluates the raw feature at each returned root. For a clipped packet,
only the seed-selected roots need an upper-width inverse and scale test.
The returned result retains the lower root certificate, each completed
helper's counters, all retained scale candidates and the selected roots.
A completed value is their parity. A resource exit has no complete value.

This uses actual roots and exact predicate arithmetic, not a sampled
fingerprint. It gives no probability statement and uses no prime factors
of $N$. Evaluating a packet that has already been supplied is separate
from acquiring a packet expression for a requested factor prefix.

## Work and representation

With schoolbook integer arithmetic the full packet takes $O(k+h^2)$ bit
work for this feature language. A clipped packet takes $O(k^2+h^2)$,
including at most four upper inversions and scale tests. The descriptor,
input and returned arithmetic certificate use $O(k+h)$ bits up to fixed
record overhead. No cost term depends on the numerical fiber size
$2^{k-h}$. A more general scale subset could use the same formula, but
would have to supply and pay for its own membership algorithm; this
implementation accepts only one canonical interval.

The producer's ledger uses conservative precharged helper allowances.
The frozen inverse helper's named work proxies are bounded by $24k^2$;
the lower scaled-root helper's arithmetic proxies are bounded by
$41h^2+3h+k+2$. The producer therefore reserves respectively
$64(k+1)^2$ and $512((h+1)^2+k+1)$ before entering them. Predicate
membership and later upper-scale arithmetic are charged separately.
The observed helper counters remain diagnostic subsets of those
allowances and must not be added to the selected total a second time.

There are four explicit caps: word width, input-integer width, selected
bit work and logical payload. Input dictionary sizes are checked before
key-set construction. Payload is reserved before materializing modulus
integers. Entered helper work and completed candidate prefixes survive
a cap; `value_mod2` remains null. The helper's bounded arithmetic is
entered only after its allowance has been paid. Logical reservations
and selected work proxies are not measured Python memory or CPU counts.

The source and the independent fixed control plan are frozen before any
numerical invocation. Controls, cap outcomes and their costs belong in
working notes and data, outside the manuscript. Existing feature and
mask-evaluator sources and their declarations are unchanged.
