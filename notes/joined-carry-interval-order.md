# An ordered endpoint interface for anchored carry blocks

An anchored block has a useful exact acquisition regime: after fixing the
high multiplicand word, a sufficiently wide high word makes its endpoint
strictly increasing in the odd selector residue. An endpoint interval then
compiles to one selector interval by binary search, without enumerating
all selector histories. Retaining an additional factor prefix leaves an
exact inverse-rectangle query. The full suffix contributes a variable-
modulus remainder condition, which this interval compilation does not
eliminate.

This note concerns actual retained carry words. It proposes no experiment,
and gives neither a general tensor-contraction bound nor a factoring
complexity theorem.

## 1. Eliminate the internal row states exactly

Let $t\ge1$, $q=2^t$, and let $v=N\bmod q$ be odd, with $0<v<q$.
Starting at $C_0=0$, the first $t$ actual carry rows telescope to

$$
                         qC_t+v=ab,
                 \qquad 0\le b<q.
$$

Here $b$ is the binary selector word. For odd $a$, its unique value is
$b=va^{-1}\bmod q$, which is odd and nonzero. The original row rules
then reconstruct a unique trajectory, with every intermediate carry
in $[0,a)$. These are the actual anchored endpoint and selector
identities from [the guarded block interface](comparator-carry-embedding.md)
and [fixed-selector fibers](carry-mask-composition.md).

Write $a=qz+a_0$, $0<a_0<q$. Instead of enumerating $a_0$, parameterize
the odd residues by $b$ and define

$$
 a_0(b)=vb^{-1}\bmod q,\qquad
 d_b=\frac{a_0(b)b-v}{q}
     =\left\lfloor\frac{a_0(b)b}{q}\right\rfloor.
$$

Inversion followed by multiplication by $v$ permutes the odd residues,
so this is a bijective reparameterization of the retained low factor word.
The congruence and $v<q$ make $d_b$ a nonnegative integer. Since
$a_0(b)<q$, one has $0\le d_b<b$. The full endpoint is exactly

$$
                         C_z(b)=zb+d_b.
$$

Conversely, this construction satisfies the natural row equation, and
$C_z(b)<a$ because $b<q$. Thus it describes the same guarded block, with
one trajectory per retained assignment. It has not replaced the block
by its marginal over the multiplicand or endpoint.

The surviving arithmetic information is the inverse pair $(a_0,b)$ and
its product quotient $d_b$. A compact expression for these objects is
not by itself an acquired count over an arbitrary mask on them.

## 2. A new ordered regime

Fix $z$ and assume $q\le2z$. If $b<b'$ are odd canonical residues,
then $b'\ge b+2$. Therefore

$$
 C_z(b)=zb+d_b<zb+q\le z(b+2)\le zb'\le C_z(b').
$$

Thus the endpoint is strictly increasing in the selector residue, despite
the nonmonotone inverse permutation $b\mapsto a_0(b)$.

For an $m$-bit leading-one multiplicand, a fixed high word lies in
$2^{m-t-1}\le z<2^{m-t}$. Consequently $m\ge2t$ supplies the ordered
regime automatically. The theorem also applies to any other supplied
$z$ satisfying the displayed inequality; it is not limited to a leading
power-of-two high word.

Let $b_j=2j+1$, $0\le j<q/2$. For an endpoint interval $[L,U)$,
$L\le U$, let $j_L$ and $j_U$ be the respective lower-bound positions
of $L$ and $U$ in the strictly increasing list $C_z(b_j)$, using the
sentinel $q/2$ when no such position exists. Then

$$
           L\le C_z(b_j)<U\quad\Longleftrightarrow\quad j_L\le j<j_U.
$$

Each value evaluation acquires $a_0(b)$ by an odd inverse modulo $q$,
then its exact quotient and endpoint. Two binary searches use $O(t)$
evaluations. For declared $O(m)$-bit endpoints and $t\le m$, a coarse
schoolbook bound is $O(tm^2)$ bit work, including inverses and arithmetic;
there is no loop of length $q$. Thresholds outside the endpoint range
give the usual empty or full index interval.

The unrestricted low-factor count is exactly $j_U-j_L$. Unranking an
index in this range and applying $a=qz+a_0(b_j)$ gives a bijection onto
the admissible distinct multiplicands, with their complete trajectories
recoverable. This is selector-order unranking, not increasing physical
multiplicand order. It counts the anchored prefix relaxation with the
stated endpoint mask; it does not silently impose the remaining suffix.

## 3. Preserve the entire factor-prefix family

After $z$ is fixed, any additional leading factor prefix gives an interval
$I$ of the retained low word $a_0$, intersected with the odd residues.
Let $J$ be the odd selector interval compiled above. The exact count is

$$
 \#\{(a_0,b)\in I\times J:a_0b\equiv v\pmod q\}.
$$

Its parity is the existing dyadic inverse-rectangle functional
$K_{q,v}(I,J)$. Each pair corresponds to exactly one multiplicand and
one complete prefix trajectory. The formula preserves every requested
prefix interval, rather than proving only the unrestricted count.
The remaining inverse-rectangle contraction is not free: an interval
in $a_0$ generally becomes a noninterval set of selector residues.
Arbitrary isolated intermediate-carry bits likewise need their actual
transported masks; the single-interval compilation does not cover them.

This gives a concrete connection between the two arithmetic routes. In
the regime $t\le m/2$, endpoint-interval readout at a fixed high factor
word reduces to inverse queries at modulus width $t$. It is not yet a
recursive factoring reduction: the high word may have many possible
values, and the actual suffix is not an arbitrary supplied endpoint
interval.

## 4. The exact suffix join and required weighted rectangle

Extend the carry chain through all public digits with terminal carry zero,
retaining any required upper selector-zero or factor-length conditions.
Write $N=v+qw$, where $w=\lfloor N/q\rfloor$. The remaining rows
telescope to

$$
                         w=C_t+ab_{\mathrm{tail}}.
$$

Since $0\le C_t<a$, this is equivalent to

$$
                  C_t=w\bmod a,\qquad
                  b_{\mathrm{tail}}=\lfloor w/a\rfloor.
$$

Joining the anchored prefix recovers
$N=a(b+qb_{\mathrm{tail}})$. The suffix therefore supplies a remainder
condition with modulus equal to the retained variable $a$, not merely a
fixed interval on $C_t$.

More generally, let $W(a,C)$ be the exact acquired suffix boundary,
including all its output coefficients or requested weights. At a fixed
high word, the required contraction is

$$
 \sum_{\substack{a_0\in I,\ b\in J\\a_0b\equiv v\pmod q}}
 W\!\left(qz+a_0,\ zb+\left\lfloor\frac{a_0b}{q}\right\rfloor\right).
$$

The sum can be interpreted over the natural numbers or over
$\mathbb F_2$, according to the original counting/readout task.
For the actual terminal suffix, its weight includes

$$
 \left[zb+\left\lfloor\frac{a_0b}{q}\right\rfloor
                     =w\bmod(qz+a_0)\right],
$$

and all remaining factor-length restrictions. Even if the unweighted
rectangle is readable, this correlated weight need not be. Separate
marginals of $a_0$, $b$ or $d_b$ cannot replace the joint contraction.
This full weighted inverse rectangle, or an exact shared representation
closed under it, is the specific next arithmetic target.

There is a simple tradeoff in trying to enumerate the suffix quotient.
For balanced $m$-bit factors, its candidate range can have size on the
order of $2^{m-t}$ over an $m$-bit multiplicand interval. It is not a
polynomial list in the ordered-head regime $t\le m/2$. Taking $t$ near
$m$ makes that quotient range small, but no longer supplies $q\le2z$.
This observation does not prove that every alternative join is expensive.

## 5. A precise rank obstruction for one separator

Keep the entire endpoint in the block function and split its retained
indices as

$$
                    a_0\quad\big|\quad(z,C_t).
$$

Assume $m\ge2t$, and fix $z=2^{m-t-1}$. All $q/2$ odd values of
$a_0$ give allowed leading-one $m$-bit multiplicands. They are in
bijection with the odd selectors. Section 2 gives $q/2$ distinct endpoint
values $C_z(b)$. Select the rows $a_0(b)$ and columns
$(z,C_z(b'))$ in this flattening. The selected matrix is exactly

$$
                              [b=b'].
$$

Its rank is $q/2=2^{t-1}$ over every field, including $\mathbb F_2$.
Therefore any exact factorization through a single separator at this
particular division of retained variables requires at least $2^{t-1}$
states. The construction exhibits the independent rows directly; it does
not infer rank from the number of selector histories alone.

This is a restriction on that cut. A tensor ordering which interleaves
endpoint and factor bits need not contain it. The result does not prove
an exponential lower bound for arbitrary tensor networks, arithmetic
circuits, the preprocessed contraction tree, or factorization. It does
show why eliminating internal selectors cannot simply merge all retained
inverse-residue labels at this separator while preserving the full
endpoint and every factor prefix.

## 6. Checked arithmetic scope

[AnchoredCarryIntervalOrder](../formalization/Wimmelbilder/AnchoredCarryIntervalOrder.lean)
checks the actual product-quotient decomposition, natural endpoint
equation and converse, guard, odd-selector monotonicity and leading-word
condition. It also checks the suffix quotient/remainder equivalence and
the inverse-residue map's actual bijection and finite image cardinality.
The [scope note](anchored-carry-interval-order-formalization.md) separates
these finite facts from binary-search complexity, the weighted readout
interface and the ordinary separator-rank proof.
