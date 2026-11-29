# Checked scope of growing-block cross-coprimality

[`GrowingBlockCrossCoprimality.lean`](../formalization/Wimmelbilder/GrowingBlockCrossCoprimality.lean)
checks five concrete algebraic and incidence statements used by the
[growing block square source](growing-block-square-source.md). It derives
the actual cross-edge coprimality and the single-row-or-column shape of
each nonunit-divisor support. It does not assume either conclusion as
an input.

## The five checked claims

Write

$$
 m=q_l d_i-q_j d_h,\qquad E_1=Gq_j-d_i,\qquad E_2=Gq_l-d_h.
$$

1. `growing_block_cross_bezout` works in any commutative ring. From
   literal witnesses $sd_i+td_h=1$ and $G=mz$, it derives

   $$
   \bigl[-s-zq_l(sq_j+tq_l)\bigr]E_1+
   \bigl[-t+zq_j(sq_j+tq_l)\bigr]E_2=1.
   $$

   The proof expands the left side as
   $sd_i+td_h+(mz-G)(sq_j+tq_l)$ before applying the two premises.

2. `growing_block_cross_coprime` extracts the witnesses from
   $\exists s,t,\ sd_i+td_h=1$ and $m\mid G$, and constructs
   actual coefficients $a,b$ satisfying $aE_1+bE_2=1$.
   This is the defining Bézout existential for ring coprimality.
   The standard `IsCoprime` module was not cached, so the source
   uses that literal existential instead of fetching or building
   the module or introducing a second named coprimality predicate.

3. `growing_block_cross_gcd` specializes to the integers. From
   $\gcd(d_i,d_h)=1$ and $m\mid G$, it derives
   $\gcd(E_1,E_2)=1$. The computed `Int.gcdA` and `Int.gcdB`
   coefficients supply the base Bézout witnesses. The edge witnesses
   from claim 2 then prove that every common edge divisor divides one.

4. `growing_block_edge_star` proves a pure incidence fact. If a
   nonempty relation $R\subset I\times J$ satisfies

   $$
   R(i,j),R(h,l)\quad\Longrightarrow\quad i=h\ \text{or}\ j=l,
   $$

   then all its edges lie in one row or all lie in one column.
   Starting from an actual edge, the proof either obtains its row
   immediately or chooses an edge in a different row and forces
   every edge into their common column. No finite-type, cardinality
   or supplied-star conclusion is a premise.

5. `growing_block_divisor_star` applies these arguments to the literal
   integer array $E_{ij}=Gq_j-d_i$. Its hypotheses are
   $\gcd(d_i,d_h)=1$ for distinct rows and
   $q_l d_i-q_jd_h\mid G$ for pairs with distinct rows and columns.
   For any integer $v$ with $v\nmid1$, if at least one edge is
   divisible by $v$, the entire actual support

   $$
                    \{(i,j):v\mid E_{ij}\}
   $$

   lies in a single row or column. Claim 3 excludes two disjoint
   edges, and claim 4 supplies the star. In particular this applies
   to every prime support; no prime factorization is supplied or
   computed by the theorem.

The ring claims allow zero divisors. None of the five claims requires
positive coefficients, nonzero $m$, nonzero $G$, or finite index types.
Signed and zero integer edge cases are covered by the displayed
premises. A single edge can be classified as either a row star or a
column star. The support theorem uses $v\nmid1$ rather than a prime
assumption and requires an actual nonempty support; it makes no claim
that every nonunit occurs. No new local instances are declared.

## Ordinary scope

The finite core does not acquire the row parameters, construct their
common multiple, or prove positivity and distinctness of the final
integer coefficients. The prime-adic valuation argument that turns
star support into compatibility of row-product and column-product
congruences, generalized CRT, the ideal/resultant criterion, integral
polynomial certificate acquisition, source gates, conditional private
root law, coefficient heights and expected bit costs remain ordinary
proofs in the linked source note. No source-admission probability or
factoring bound is formalized here.

## Validation record

The source SHA-256 is
`bd877903c9c17819ca835c22e78fe46b23e71c21aaac4fea485cf0dc19f9171a`.
The first cached-check session **68859** exited zero, checking this
target and the unchanged registered **273-module umbrella**. It used
the pinned Lean 4.35.0 executable, existing package artifacts and the
existing derivative overlay, with a local `MODULES` override containing
only `GrowingBlockCrossCoprimality`. No registry was edited.

The durable log is
`/private/tmp/wimmelbilder-growing-block-cross-coprimality-check.log`,
SHA-256
`67d9a4a1e9df0963db7aa15ff013619ec2a1745c0e5fc6d8a6443aa97e9e2773`.
Its five reports are:

- `growing_block_cross_bezout`, `growing_block_cross_coprime`, and
  `growing_block_cross_gcd`: `propext`, `Quot.sound`.
- `growing_block_edge_star` and `growing_block_divisor_star`:
  `propext`, `Classical.choice`, `Quot.sound`.

The successful check had no warnings or admissions. No fresh dependency
build, dependency fetch, numerical observation or experiment was
performed.

Root then registered this source as module 274 and checked only the
updated umbrella in cached session **60574**, which exited zero.
The log is
`/private/tmp/wimmelbilder-growing-block-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The unchanged target was not rerun.
