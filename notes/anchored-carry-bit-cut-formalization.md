# Checked arithmetic at an interleaved anchored-carry cut

[AnchoredCarryBitCut.lean](../formalization/Wimmelbilder/AnchoredCarryBitCut.lean)
checks the crossed-assignment arithmetic behind
[the joined-carry horizontal identity minor](joined-carry-horizontal-cut.md).
It imports the earlier actual anchored endpoint calculation. It does not
assume the desired matrix identity or the value of the hidden selector.

The input includes an actual low product congruence
$a_0b\equiv v\pmod q$, with $v<q$ and canonical $b<q$. The quotient
is the natural product quotient $d=a_0b/q$, not an independent carry
parameter. For $q\le z$, the crossed retained words are

$$
                       a=qz+a_0,\qquad C=zb'+d.
$$

The eight reported declarations prove:

1. Any hidden selector $s<q$ satisfying $qC+v=(qz+a_0)s$ equals $b$,
   using actual modular reduction and coprimality of $a_0$ with $q$.
2. If $a_0<q$ and $0<b<q$, every crossed endpoint with $b'<q$ satisfies
   $C<a$. The off-diagonal assignments are not rejected merely by guards.
3. The actual existential anchored endpoint equation for a crossed
   assignment is equivalent to $b'=b$.
4. The low and high natural words of $qz+a_0$ at modulus $z$ are $a_0,q$.
5. The low and high natural words of $zb'+d$ are $d,b'$ under the stated
   quotient bounds.
6. For $q=2^t$, oddness of $a_0$ derives the required coprimality before
   applying the crossed endpoint iff.
7. If $m\ge2t+1$, then $j=m-t-1\ge t$, $2^t\le2^j$, and
   $2^t2^j=2^{m-1}$.
8. A canonical $a_0<2^t$ gives an actual leading-one $m$-bit
   multiplicand $2^t2^j+a_0$.

The source proves natural equality and actual quotient/remainder
identities, so no binary-word truncation or unchecked modular equality
is substituted for the full endpoint equation. The first theorem is
valid for arbitrary coprime moduli; the dyadic specialization obtains
that premise from oddness.

The ordinary application chooses $a_0(b)=vb^{-1}\bmod q$ for all odd
$b$. The earlier checked inverse-residue equivalence supplies the
bijection; its concrete use to index all $q/2$ rows, the interpretation
as an interleaved bit flattening, the rank of its identity submatrix,
and the matrix-product bond lower bound remain ordinary mathematics.
The present module does not formalize a tensor-network contraction,
an arbitrary-network lower bound, or the cost of a fully constrained
factoring instance. The retained endpoint and the particular bit cut
are essential to the application.

Validation: target-only cached session **33778** and the unchanged
registered umbrella exited successfully. All eight reported declarations
use only subsets of `propext`, `Classical.choice` and `Quot.sound`;
there were no warnings, fresh dependency builds or numerical observations.
No registry or umbrella source was edited.

Integration: module 202 is registered. The updated 203-module umbrella
passed cached session **64207**, exit zero, against the checked targets.
This integration did not rerun numerical observations or elaborate every
library source again.
