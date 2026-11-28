# An identity minor at the actual interleaved carry cut

Stacking the three-state carry rows does not give a polynomial-state
horizontal chain for the unrestricted anchored endpoint tensor. Even when
the retained multiplicand and endpoint bits are interleaved, an actual
low-to-high cut has rank at least $2^{t-1}$. The construction below keeps
the same public digits, the hidden selector and every guard. It is stronger
than the earlier [separate low-word cut](joined-carry-interval-order.md),
but remains a limitation of this retained tensor and this contraction
order, not of a preprocessed complete factor network.

## 1. The actual anchored tensor

Let $t\ge1$, $q=2^t$, and let $0<v<q$ be the odd public prefix
$N\bmod q$. Let the multiplicand have $m$ bits, with $m\ge2t+1$.
The anchored block, with all internal row states and its selector private,
has retained indicator

$$
 \mathcal A(a,C)
   =\left[\exists b\in[0,q):qC+v=ab\right]
$$

on odd leading-one $m$-bit $a$ and $0\le C<a$. Oddness makes the
canonical selector unique, and the actual row recurrence then reconstructs
one guarded internal trajectory. Thus this is the original block tensor
over both the natural numbers and $\mathbb F_2$; no multiplicity or
cancelled selector has been omitted.

Put

$$
 j=m-t-1\ge t,\qquad z=2^j,\qquad qz=2^{m-1}.
$$

For each odd selector $b\in[1,q)$ define the actual inverse residue and
quotient

$$
 a_0(b)=vb^{-1}\bmod q,\qquad
 d_b=\frac{a_0(b)b-v}{q}
        =\left\lfloor\frac{a_0(b)b}{q}\right\rfloor.
$$

As established in the anchored endpoint calculation,
$0<a_0(b)<q$, $0\le d_b<b<q$, and $b\mapsto a_0(b)$ is a bijection
of the odd residues. These are acquired pointwise by ordinary modular
inversion; listing all of them is not claimed polynomial in $t$.

## 2. Cross the actual low and high bit assignments

At the cut after the lowest $j$ bits of **both** retained words, select
the following row and column labels:

$$
 L_b=(a\bmod z,\ C\bmod z)=(a_0(b),d_b),
$$

$$
 R_{b'}=(\lfloor a/z\rfloor,\ \lfloor C/z\rfloor)=(q,b').
$$

Crossing any row with any column produces the actual retained assignment

$$
                   a=qz+a_0(b),\qquad C=zb'+d_b.
$$

Because $a_0(b),d_b<q\le z$, no low-to-high carry changes these labels.
The multiplicand is odd and satisfies $2^{m-1}\le a<2^m$. Moreover,
**every crossed assignment is guarded**, not merely the diagonal ones:

$$
 C=zb'+d_b<z(b'+1)\le zq<a.
$$

In particular $C<2^{m-1}$, so all endpoint bits are also within their
declared width. Rows are distinct by inverse-residue injectivity, and
columns are distinct by their retained high endpoint word.

Suppose a hidden canonical selector $b''<q$ satisfies the actual block
equation for this crossed assignment. Reducing modulo $q$ gives

$$
 a_0(b)b''\equiv v\equiv a_0(b)b\pmod q.
$$

The odd residue $a_0(b)$ is invertible, so $b''=b$. The full equation
then becomes

$$
 q(zb'+d_b)+v=(qz+a_0(b))b.
$$

Using the actual identity $qd_b+v=a_0(b)b$ and cancelling the positive
factor $qz$ yields $b'=b$. Conversely $b'=b$ gives the actual endpoint
equation and its unique guarded trajectory. Therefore

$$
                         \mathcal A(L_b,R_{b'})=[b=b'].
$$

No bit pin, guard or off-diagonal constraint was relaxed to obtain this
identity submatrix.

## 3. Exact horizontal-state consequence

There are $q/2=2^{t-1}$ odd selectors. The selected flattening is their
identity matrix, so the full low/high flattening has rank at least
$2^{t-1}$ over every field. An exact matrix product representation
ordered as the low-to-high pairs $(a_i,C_i)$ factors this flattening
through its bond at this cut. Its bond dimension is therefore at least
$2^{t-1}$, even if the local tensors have arbitrary field coefficients
and exploit cancellation. The same bound holds if the two members of
each bit pair are read consecutively in either order.

For $m=2t+1$ the cut is simply after $t$ bit pairs. This strengthens the
older minor at $a_0\mid(z,C)$: moving low endpoint bits to the same
side as low multiplicand bits does not remove the independent rows.
It is uniform over every odd public prefix $v$, not an exceptional
choice of the public low digits.

This rules out compressing the full joined block to polynomially many
states along that horizontal bit chain when $t$ grows linearly with $m$.
The earlier $3^t$ count concerns carry-state tuples alone, not a proved
upper bound for this full horizontal separator. Intermediate word links
join output bit $i-1$ of one row to input bit $i-1$ of the next row,
which sit in adjacent multiplicand columns in the displayed row tensor.
Those binary links also cross the cut. Thus the lower bound is
$2^{t-1}$; the carry-tuple count by itself supplies no matching upper
bound or interval of possible full-chain dimensions.

## 4. The precise limitation and next closure question

A diagonal-column rearrangement can aggregate the numerical addition
carries: summing the local adder equations cancels the private intermediate
bits and produces the familiar multiplication-column carry. The existing
[carry-column bound](../formalization/Wimmelbilder/CarryColumns.lean)
keeps that integer below a fixed upper bound on the number of
partial-product bits in any column. This
does not bound the total separator. Selector bits and retained
multiplicand copies must still cross the column arrangement, and the
minor above forbids identifying all their effects in a small horizontal
state while preserving the full endpoint.

The complete factoring tensor may never construct this unrestricted
message. Joining suffix equations, additional legal constraints or
acquired valued rows can change its retained function. A genuinely
two-dimensional contraction need not have the displayed single-bond cut.
The result is therefore neither a lower bound for arbitrary tensor
networks nor for factorization, and it gives no bound on the cost of
finding the support of the fully constrained semiprime tensor.

The exact remaining arithmetic interface is still the weighted inverse
rectangle from the earlier joined-block note: after a public high word
is fixed, the suffix depends jointly on the inverse pair and its product
quotient. Any proposed closure must either acquire that shared weighted
join, avoid this retained boundary, or use a representation whose
relevant separators differ from the horizontal chain above. A small
numerical carry alphabet alone is insufficient.

## 5. Checked arithmetic scope

[AnchoredCarryBitCut.lean](../formalization/Wimmelbilder/AnchoredCarryBitCut.lean)
derives the hidden-selector uniqueness, every crossed guard, the actual
crossed endpoint iff, the natural remainder/quotient bit coordinates,
odd dyadic coprimality, and the leading-word/cut-width bounds. The
[scope note](anchored-carry-bit-cut-formalization.md) separates these
checked arithmetic identities from the ordinary identity-minor and
tensor-rank argument. No numerical experiment is involved.
