# Public low-return scales with large order

There is a cheap public scale proposal that defeats the displacement
hypothesis of the [small-order group obstruction](small-order-scale-overlay-obstruction.md).
Choose one point in an original safe source piece and one in its reciprocal
window, with prescribed small residue classes, and take their quotient
modulo $2^n$. The residue prescription can force large multiplicative order.
It can also make the resulting scale root-bearing for the actual public $N$.

This acquires a candidate scale, not a readable target. The forced return
is one incidence between two low cells; it need not create a nonconstant
aligned cell union or survive the joint query-zero repair space. There is
no arithmetic gain law or numerical call here.

## 1. A forced low return of maximum order

Fix $K=2^n$, $n\ge3$, and two supplied disjoint odd intervals $A,B$
inside the low query domain. Select odd $u\in A$, $v\in B$ satisfying

$$
                        v\equiv t u\pmod8,
                        \qquad t\in\{3,5\}.
$$

Set $\beta=vu^{-1}\bmod K$, in its canonical odd representative.
Then $\beta u=v\pmod K$, an actual source-to-window return, and
$\beta\equiv t\pmod8$.

For either residue, $v_2(\beta^2-1)=3$. Repeatedly squaring
$1+2^a w$ with $a\ge3$ and $w$ odd increases the valuation by exactly
one. Thus

$$
 v_2(\beta^{2^j}-1)=j+2\quad(j\ge1),
 \qquad \mathrm{ord}_K(\beta)=2^{n-2}.
$$

The case $n=3$ has order two directly. These are the largest possible
orders in the unit group. Since $u,v$ are distinct low points, this scale
violates the condition that every nonidentity group element sends the
entire low domain outside itself. The small-order displacement theorem
therefore does not apply to a menu containing this scale through that
hypothesis. This is an escape from its premise, not a proof of useful gain.

## 2. A root-bearing version for every odd public N

The maximum-order prescription alone has a limitation: when
$N\equiv7\pmod8$, neither a $3$-class nor a $5$-class cyclic chain has
scaled roots. One may instead prescribe a residue modulo sixteen. For
$n\ge4$, use the public table

| $N\bmod8$ | prescribed $t\bmod16$ | order of $\beta\equiv t\pmod{16}$ |
|---|---|---|
| 1 | 9 | $2^{n-3}$ |
| 3 | 3 | $2^{n-2}$ |
| 5 | 5 | $2^{n-2}$ |
| 7 | 7 | $2^{n-3}$ |

Choose $u\in A$, $v\in B$ with $v\equiv tu\pmod{16}$ and again
set $\beta=vu^{-1}\bmod K$. The two middle rows use the previous square
valuation. For $t=9$, $v_2(\beta-1)=3$ and repeated squaring gives order
$2^{n-3}$. For $t=7$, $v_2(\beta+1)=3$ and
$v_2(\beta^2-1)=4$, giving the same order, including $n=4$.

In every row $\beta\equiv N\pmod8$, so $N\beta^{-1}\equiv1\pmod8$.
An odd residue is a square modulo $2^n$ exactly when it is one modulo
eight, and then it has four roots. Hence this proposal always admits the
actual root set

$$
                         \{x:\beta x^2=N\pmod K\}.
$$

These roots can be acquired by the existing bit-lifting routine. They need
not lie in the intended source piece, and the sampled point $u$ need not
be one of them: $u$ is a root precisely when $uv\equiv N\pmod K$.
For the safe source/window rectangle, that congruence would imply the
actual factor product, but the sampler neither assumes nor tests it as a
template-selection requirement.

Thus every output both forces a low return and has order at least $K/8$.
The construction removes two limitations of earlier
proposals, while leaving the complete alignment geometry unresolved.

## 3. Exact bounded-bit sampling and its price

Here is an explicit bounded implementation of the proposal law, without a
rejection loop or an unacquired uniform-domain oracle. Use modulus
$d=8$ or $16$ as appropriate and fix one odd residue $r$ modulo $d$.
The relevant point sets are arithmetic progressions

$$
 A_r=\{u\in A:u\equiv r\pmod d\},\qquad
 B_{tr}=\{v\in B:v\equiv tr\pmod d\}.
$$

Their first points and cardinalities are obtained directly from the supplied
interval endpoints by division by the constant $d$. If both are nonempty,
take the first $2^{\lfloor\log_2|A_r|\rfloor}$ and
$2^{\lfloor\log_2|B_{tr}|\rfloor}$ points, respectively. Draw the two
ranks with exactly the required numbers of fair bits, independently, and
map ranks to points by adding multiples of $d$. The law is uniform on this
declared Cartesian subpool; it is not claimed uniform on all eligible pairs
or on all resulting scales. Different point pairs can yield the same scale.

Every odd interval of at least $d/2$ odd points contains every odd residue
class modulo $d$. Therefore four source/window points suffice for the
mod-eight proposal and eight for the mod-sixteen proposal, for any fixed
odd $r$. Shorter inputs can be handled by checking the constant list of
residue classes and declaring a bounded failure if no required pair exists;
such outcomes remain paid.

At most $2n$ random bits are needed for the pair. Computing the endpoints,
ranks and points uses $O(n)$-bit integers. One modular inverse and product
acquire $\beta$ in $O(n^2)$ schoolbook work using the existing doubled-
precision inverse routine. Root acquisition, if used, also has its existing
polynomial cost. Wider raw input normalization, output, membership queries
and certificates are additional paid work.

The proposed scale can be numerically large. A fixed number of modular
overlays still fits the [fixed-overlay counting interface](fixed-overlay-alignment-acquisition.md),
which charges its bit length rather than expanding all physical runs.
The sampled scale is fixed before any endpoint-pool compilation. No scale
variable is inserted into the linear seed polytopes.

## 4. The precise remaining test

One may use the returned scale with one preimage overlay, or use several
public returns to specify a fixed overlay template and a paid finite scale
list. The endpoint compiler can then test its actual coefficient-readability
or robust fiber-hull pool. The arithmetic task is to show that such a pool
is nonempty sufficiently often, or to derive a concrete additional joint
dual that prevents it.

A single forced incidence does not prove that the complete aligned domain
has a useful extra component. Even when a new packet exists, an outside
query-zero vector may reproduce its entire signature. Large order, matching
root residue and low return are therefore proposal guarantees only. This
note supplies none of the per-dual hit law, adaptive endpoint-coverage law,
robust hull contraction or expected factoring bound.
