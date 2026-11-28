# Proposed exact scale-three correction normalizer

The new source is `code/ternary_carry_normalizer.py`. It has not been
executed on mathematical inputs. Its interface is
`normalize_ternary_chain(h,m,reflected=False,caps=None)` for $h\ge2$,
$K=2^h$ and $m\ge0$. It represents $S^eE_3^m$, where $S$ is reflection
$x\mapsto K-x$, by one partial affine permutation of odd residues.

Put $a=3^m$ and $B=K(a-1)/2$. Its source is exactly
$0<ax-B<K$, with odd $x=2u+1$. The source-index interval is
$$
 \left[\left\lceil\frac{B+1-a}{2a}\right\rceil,
       \left\lfloor\frac{B+K-1-a}{2a}\right\rfloor+1\right).
$$
Without reflection, the output index is $au+(a-1-B)/2$. Reflection
replaces it by $K/2-1-au-(a-1-B)/2$. The source is empty exactly when
$2a\ge K$. Since $m\ge h$ already implies this, the implementation
returns zero before constructing either $3^m$ or $2^h$ on that branch.
It reads and charges the binary encoding of $m$.
The width parameter itself must have at most 64 magnitude bits before
any diagnostic can retain its numeric value; larger encodings are invalid.

The source acquires $3^m$ by explicitly charged repeated squaring.
Integer products and divisions have pre-operation width/work guards;
fixed-count temporary and output storage has a logical reservation.
No source points or orbit steps are enumerated. Defaults bound $h$ by
8192, the exponent input by 16384 bits, intermediate widths by 32768
bits, logical payload by $2^{24}$ bits and selected work by $10^{12}$.
These charges are conservative schoolbook operation allowances, not
measurements of Python memory or CPU instructions. Resource exits and
invalid inputs retain work and diagnostics but no descriptor. Malformed
cap dictionaries raise before construction. Fixed-size diagnostics may
be returned even when a cap rejects the initial arithmetic envelope.

For a raw modular-interval seed, intersect its source range with this
one interval. At a nonzero field point, the resulting generating
function is the clipped seed evaluated at $z^{\pm a}$ times a known
monomial. The source does not perform that downstream field evaluation
or acquire functional coordinates. It is a correction-word normalizer;
arbitrary intervening translations, changed widths and full factor-prefix
readout are separate operations.

Numerical controls require a separate frozen recipe and declaration.
They should compare the descriptor against independently iterated
canonical modular carries on small domains, and against actual-width
paths and boundary points at $h=2048,4096$. Huge binary $m$ must be
tested through the proved early-zero condition, without attempting an
exponentially long reference loop. All invalid/capped outcomes and
their paid work must be retained. No prospective pass is asserted here.
