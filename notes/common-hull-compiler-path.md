# Common-hull compression and exact partner indexing

The new compiler strengthens affine XOR normalization while preserving
its complete function. The useful next indexing result is parameterized:
canonical equation spaces of rank at most $r_0$ admit a complete exact
signature index with $2^{r_0}$ signatures per term and no false partner
matches. This is attractive when $r_0$ is small; it is not a polynomial
bound for unrestricted middle-rank spaces.

This note proves the current Gaussian test, its complete two-term scope,
and the prospective index. It reports no numerical experiment. The
protected boundary and its moment reader remain as in
[the protected-boundary protocol](protected-boundary-path.md).

## 1. Intersection by projected dependencies

Encode an affine equation as a vector in $\mathbb F_2^{V+1}$, including
its constant coordinate. For two consistent canonical support systems,
let $R_A,R_B$ be their row spaces. Consider the linear map from formal
left/right row coefficients to their sum. Its dependency kernel consists
of pairs whose left and right combinations agree. Projecting each
kernel vector to its left combination has image exactly $R_A\cap R_B$.

Consequently one can feed all left rows with tag equal to that row,
then all right rows with tag zero, into ordinary vector-space Gaussian
elimination. Every row XOR is also applied to its tag. A zero-reduced
row supplies a dependency and its tag is an intersection vector. The
usual dependent-input relations span the dependency kernel, so the
resulting tags span the entire intersection; normalize those tags to
obtain its canonical basis.

This generic linear elimination **must allow the constant vector one**.
A union row space may contain it even when each individual support is
consistent. Only interpreting a final system as affine equations turns
$1=0$ into inconsistency. The intersection of two consistent equation
spaces does not contain one.

[RowSpaceIntersectionCertificate](../formalization/Wimmelbilder/RowSpaceIntersectionCertificate.lean)
checks the projected-kernel image theorem for supplied additive maps.
Gaussian dependency acquisition and its work are ordinary proofs.

Put $r=\dim R_A$, $s=\dim R_B$, $u=\dim(R_A+R_B)$ and
$h=\dim(R_A\cap R_B)=r+s-u$. The merge condition is exactly
\[
 \max(r-h,s-h)\le1
 \quad\Longleftrightarrow\quad u\le\min(r,s)+1.
\]
First reject $|r-s|>1$. During union elimination, reject immediately if
its current rank exceeds $\min(r,s)+1$: later rows cannot reduce rank.
This filter can save work before acquiring all intersection generators.
A rejection certifies this pair's ineligibility, not a general failure
of compression or factor acquisition.

## 2. The common-hull identity

Let $R_H=R_A\cap R_B$. Its support $H$ is the affine hull of $A\cup B$.
If both relative ranks are at most one, acquire forms $u_A,u_B$ with
\[
 R_A=R_H+\langle u_A\rangle,\qquad
 R_B=R_H+\langle u_B\rangle,
\]
using the zero form when no extra dimension is needed. Then
\[
 [A]+[B]=[H]\bigl([u_A=0]+[u_B=0]\bigr)=[H][u_A+u_B=1]
                 \quad\text{in }\mathbb F_2.
\]
Normalize $R_H$ with the one additional equation $u_A+u_B+1=0$.
The result is one affine support or zero. The identity is pointwise,
so all future joins, pins and moments remain valid.

[AffineXorCompression](../formalization/Wimmelbilder/AffineXorCompression.lean)
checks supplied-value versions with an arbitrary common support/weight.
It does not acquire the common hull or prove the compiler's complexity.

This criterion is also **necessary** for the symmetric difference of
two distinct nonempty affine supports to be affine:

- If $A,B$ are disjoint and $C=A\cup B$ is affine, then
  $2^{\dim A}+2^{\dim B}=2^{\dim C}$ forces equal dimensions and
  codimension one in $C$. Their hull is $C$.
- If $B$ is properly contained in $A$, the affine complement would have
  size $2^{\dim A}-2^{\dim B}$. This is a power of two only when
  $B$ has codimension one in $A$. The other containment is symmetric.
- Otherwise let $J=A\cap B$ be nonempty and proper in both. If
  $C=A\mathbin{\triangle}B$ is affine, then $A\cap C=A\setminus B$
  and $B\cap C=B\setminus A$ are nonempty affine intersections.
  The differences $2^{\dim A}-2^{\dim J}$ and
  $2^{\dim B}-2^{\dim J}$ must each be powers of two. Hence
  $\dim A=\dim B=\dim J+1$; their common hull has dimension
  $\dim J+2$, so both have codimension one in it.

Identical supports cancel to zero and are handled separately. Cardinality
of $C$ alone is not sufficient in the third case: its intersection with
each original affine space is essential to this argument.

## 3. Current streaming policy and its cost

The [pair tester and normalizer](../code/common_hull_xor.py) first handle
identical supports and parallel-direction lookups. They then test only
rank buckets differing by at most one, using the union-rank cutoff above.
A successful parent is reinserted and may merge again. The
[global refresh](../code/common_hull_refresh.py) uses the broader normalizer
on every restricted factor; otherwise a new merge exposed by substitution
would be missed. The
[protected compiler](../code/common_hull_carry_compiler.py) uses it at source
normalization, private joins/eliminations and final boundary joins.

For $T_0$ canonical input terms, a greedy insert/scan/restart policy
creates $O(T_0)$ input/parent objects: every parent replaces two terms
by at most one. Each new object can scan at most $T_0$ retained objects,
so $O(T_0^2)$ pair tests suffice for an exhausted pass. Gaussian tests
and canonical support acquisition cost conservatively
$\widetilde O((V+1)^3)$ each. Thus the ordinary bound is
\[
       \widetilde O((T_0+1)^2(V+1)^3).
\]
All failed tests, rank filters, dictionary keys, merge certificates and
final sorting must be charged. This is additional work relative to a
parallel-only normalizer, even if fewer terms survive.

A worst-case bit bound can use deterministic comparison dictionaries;
canonical keys occupy $O(V^2)$ bits. The current Python implementation
uses dictionaries and selected work counters. Those counters do not
assert constant-time hashing or measure every physical allocation.
The theorem concerns an explicitly charged implementation, not an
identification of its bound with an observed meter total.

Completeness of the two-term test does not imply globally minimal or
confluent normalization. In $\mathbb F_2^3$, the six points labelled
$0,1,2,3,4,5$ admit the plane $\{0,1,2,3\}$ plus the line $\{4,5\}$.
They also admit the three disjoint lines
$\{0,4\},\{1,3\},\{2,5\}$, whose respective directions are $4,2,7$.
No two of those lines merge: they are disjoint and nonparallel. Both
representations are pairwise exhausted, but the second has three terms
rather than the minimum two. Six points cannot themselves be one affine
space. There is no factor-oracle or arithmetic obstruction claim here.

## 4. A complete exact index for bounded equation rank

Let a consistent canonical equation space $R$ have rank $r$ and rows
$r_1,\ldots,r_r$ ordered by decreasing leading pivot. Give it the
following signatures:

1. its own row space $R$, with extra form zero;
2. every hyperplane $H<R$, with an extra form $u$ satisfying
   $R=H+\langle u\rangle$.

Over $\mathbb F_2$ there are $2^r-1$ hyperplanes, one for each nonzero
functional $\lambda$ on the row-basis coefficient space. Including self,
there are exactly $2^r$ signatures. They need not be guessed or obtained
from an exponential truth table of assignments.

Their acquisition is particularly simple. Choose $k$ with the smallest
leading pivot among $\lambda_k=1$. A canonical basis for the hyperplane is
\[
             r_i+\lambda_i r_k\quad(i\ne k),
\]
with extra form $u=r_k$. These rows are already RREF: the only altered
rows have larger leading pivots than $r_k$, and all retained pivot columns
are unchanged. Generation costs at most $r$ row XORs, or $O(rV)$ bit
work per key, plus encoding/comparison. No fresh full Gaussian reduction
is needed for every signature.

[HyperplaneSignature](../formalization/Wimmelbilder/HyperplaneSignature.lean)
checks the coefficient-space decomposition into these adjusted generators
when $\lambda_k=1$. Pivot-order canonicality, key acquisition and cost
remain ordinary proofs.

A shared signature between two distinct live supports certifies an
eligible pair immediately. Both equation spaces extend the key space
by at most one, and the stored extras directly construct the parent.
Conversely every eligible pair shares a key: use their intersection,
which is a hyperplane of each or the full smaller space in the nested
case. Identical spaces share their self-key. Thus this index has neither
false partner matches nor missed eligible pairs.

On a hit, remove both terms' index incidences, insert the one additional
parent row into the already canonical common space, and reindex the
parent if nonzero. One-row reduction plus backward pivot clearing costs
$O(r_0V)$ bit work when all ranks are at most $r_0$; calling a general
$O(V^3)$ normalizer here would require charging that larger cost instead.
A parent's rank never exceeds the larger input rank, so the initial
bound $r_0$ is preserved throughout this coalescing pass.

There are $O(T_0)$ input/parent objects. With deterministic dictionaries,
full key lengths, index deletion/insertion and successful certificates
charged, canonical inputs therefore give
\[
 \widetilde O((T_0+1)2^{r_0}(V+1)^2)
\]
bit work and a conservative bound of the same order on stored key and
coefficient bits. Initial canonicalization, if not already supplied,
is additional. Hence $r_0=O(\log V)$ gives a polynomial exact index,
and bounded $r_0$ avoids the quadratic dependence on $T_0$ up to key and
index factors. This index is a next implementation target, not a feature
of the current pair-scanning producer.

Here logarithmic factors include the generated index size. More
explicitly, put $S=(T_0+1)2^{r_0}$, $B=(r_0+1)(V+1)$ and
$L=1+\lceil\log_2(S(B+1))\rceil$. Balanced comparison dictionaries,
including their index manipulations, give the safe bound
$O(S(B+L)L)$ for key acquisition/maintenance and $O(S(B+L))$ stored
bits. In the intended $r_0=O(\log V)$ regime these logarithms are
polylogarithmic in $T_0,V$; for unrestricted $r_0$ they must not be read
as only logarithms of $V$.

A public preflight can compare the signature budget with a pair-scan
budget before expanding any keys. In particular, $2^{r_0}\lesssim T_0$
is the useful comparison for these conservative bounds. A failed
signature preflight does not assert that no merge exists.

## 5. The dual index and the unresolved middle ranks

A sharper dual index uses a supplied common ambient row space $W$
containing every input equation space and the constant vector one.
Let $\rho=\dim W$. Every common-hull parent stays in $W$: its common
rows and extras do, and its new equation adds only the constant one.
Index each $R$ by itself and every one-dimensional extension $U$ inside
$W$. There are exactly $2^{\rho-r}-1$ extensions, acquired from the
nonzero vectors of $W/R$. A shared key certifies eligibility because
each term is the key itself or a hyperplane in it. Conversely every
eligible pair shares its union row space, which lies in $W$.

Thus the signature count is $2^{\rho-r}$ rather than
$2^{V+1-r}$. Canonical quotient representatives, key construction and
coordinate coding in $W$ must be acquired and charged. These generic
vector-space keys may contain one: parallel supports can have an
inconsistent union equation space, which is still a valid index key.

For a join of two already supplied factor lists, $W$ can be the span
of their equation rows together with one, acquired **before** generating
all pair products. Product supports and every later merge in that call
then stay inside $W$. An arbitrary unknown incoming stream needs a
supplied ambient-containment certificate or separately charged acquisition;
it cannot assume this smaller ambient space for free.

The dual construction is useful for small relative corank $\rho-r$.
Its whole-pass cost must use the **largest intermediate** relative
corank: a merge can decrease equation rank, so an initial small-corank
bound alone does not persist. A rank-block policy or an explicit fallback
can retain this scope. After affine substitution, the ambient space must
also be transported or reacquired with its cost. Mixing incomplete
primal and dual indexes requires checking that every required rank pair
is covered; a silent mixed policy is not a completeness theorem.

For a middle-rank row space, these particular exact indexes contain
exponentially many keys. Keeping only deletions of canonical basis rows
is not complete. For example,
\[
 R=\langle e_1,e_2\rangle,\qquad
 S=\langle e_1+e_2,e_3\rangle
\]
share the hyperplane $\langle e_1+e_2\rangle$, which is neither of the
basis-deletion keys for $R$. The common direction can be an arbitrary
linear combination of pivot rows. This explains a limitation of that
specific subset-signature proposal, not a lower bound on every possible
partner-search algorithm.

A useful narrower reduction is available when all row spaces in a bucket
have the same pivot columns. Write their canonical matrices as $[I\ M]$
in that common coordinate order. Then
\[
       \dim(R_M\cap R_N)=r-\mathrm{rank}(M+N).
\]
Distinct supports are eligible exactly when $M+N$ has rank one.
Thus this bucket is an exact rank-one matrix-neighbor problem, not a
comparison of only the pivot sets or row counts.

There is a rigorously bounded randomized **single-partner** search for
such a fixed bucket. Choose $h$ IID uniform row vectors in
$\mathbb F_2^r$, with no conditioning on linear independence, form
their matrix $P$, and key $M$ by $PM$.
If $M+N$ has rank $k$, the keys agree with probability exactly $2^{-hk}$.
Choose $h=\lceil(\log_2 T)/2\rceil$ for $T\ge2$ distinct matrices.
A rank-one partner hits with probability at least $1/(2\sqrt T)$;
a nonpartner hits with probability at most $1/T$.

For $0<\delta<1$, use $O(\sqrt T\log(2/\delta))$ independent tables, verifying candidate
collisions by exact rank and stopping at the first eligible pair. If a
partner exists, failure probability is at most $\delta$. The expected
number of nonpartner tests is $O(T^{3/2}\log(2/\delta))$; at most one
eligible pair is tested before stopping. Key acquisition, deterministic
sorting and exact verification give a conservative
$\widetilde O(T^{3/2}(V+1)^3\log(2/\delta))$ bit bound. Linearity of
expectation suffices; pair collisions need not be independent.

This does not certify absence of partners, does not cover different
pivot patterns, and is not implemented. Restarting the search after
every adaptive merge may lose the total-pass advantage. Reusing tables
for hash-dependent parents also requires a new adaptive analysis; the
fixed-bucket collision law cannot simply be conditioned on those parents.
The deterministic bounded-rank index above has no such sampling caveat.

## 6. Larger exact cancellations and the arithmetic target

If many terms share a supplied space $H$ and each has at most one extra
form $u_t$, their entire XOR can be combined at once:
\[
 \sum_t[H][u_t=0]
       =[H]\left[(|t|\bmod2)+\sum_tu_t=1\right].
\]
The identity follows from $[u=0]=1+u$ over $\mathbb F_2$. Acquiring a
common space and checking every relative rank is charged. Terms consumed
in this group cannot also be consumed in another group; index incidence
does not duplicate the underlying function. Batch grouping can save
search/reduction work but does not remove choices between competing
common spaces.

An implicit affine selector bundle is another exact extension. If a
publicly acquired block has the complete family
$[Ax=b+B\sigma]$, $\sigma\in\mathbb F_2^k$, with equal unit parity
weight, its sum is zero when $\ker B$ is nontrivial. When $B$ is injective,
it is the one affine consistency indicator
$[Ax-b\in\mathrm{im}B]$. General equal weights retain the kernel-fiber
multiplicity before reduction modulo two. Selector-dependent weights
or matrices require a different acquired pushforward; they cannot be
silently replaced by this bundle.

The arithmetic question is consequently quantitative and public: do
reached private buckets admit enough bounded-rank signatures, certified
common-space batches or implicit bundles that the **total** charged
acquisition and contraction work is polynomial, or has polynomial
expected work per verified factor success? All final boundary terms can
semantically reduce to a point or line under the promise, but this does
not bound the cost of acquiring that reduction. Current pair-test
completeness settles a local representation question, not that arithmetic
growth or fixed-input success law.
