# Compiling robust one-hot progress while retaining one interval

For four balanced source pieces, there is a coefficient-only progress goal
broader than requiring the fixed median-prefix tensor to be linearly readable.
Partition the current safe
source interval into a fixed number of pieces. Compute the entire local
relation space, and group its labels by their relation-column signatures.
Require **every** resulting nonempty group to have a small physical interval
hull. The actual acquired values select one of these groups, so a successful
seed contracts the retained interval regardless of those values.

This robust condition can be compiled by the existing fixed-template
endpoint theorem. It retains full atom margins and bounded-size atom stars;
their seed-dependent values are acquired only after seed selection. It does
not require a polynomial compiler for arbitrary atom-count parity or
seed-dependent inverse-partner constraints. The existence of a useful
template remains an unproved arithmetic requirement.

## 1. The actual local relation partition

At one current interval, take a fixed number $q$ of consecutive safe source
pieces $A_i$, each with its own reciprocal window and original tensor $D_i$.
Keep the true-class count-one promise. The actual smaller factor then gives
one-hot values $z_i=\kappa_N(D_i)$ with $\sum_i z_i=1$. Parent-to-child count
transport uses the exact safe-box partition, iterated over the fixed cuts.

For one endpoint seed, let $A$ be the acquired known coefficient-row span in
the full atom tensor space. Define its complete original-local relation space

$$
 L=\left\{a\in\mathbb F_2^q:
                  \sum_i a_iD_i\in A\right\}.
$$

Choose a basis $a^{(1)},\ldots,a^{(s)}$ of $L$ and attach the column code

$$
                 \sigma_i=(a_i^{(1)},\ldots,a_i^{(s)}).
$$

Only equality of codes matters, so the partition is independent of the chosen
basis. The count-one row is in $L$. All requested original target tensors
remain outside the known menu unless they are actually derived from it.

After selecting a seed, acquire the truthful known-row values and the
combination certificate for each basis relation. Let $b_j$ be the resulting
value of $\sum_i a_i^{(j)}D_i$. The exact one-hot candidate labels are

$$
                         J=\{i:\sigma_i=b\}.
$$

This uses the original right-hand sides, including all point and diagonal
corrections. Under the true-class premise the actual factor label belongs
to $J$, so it is a nonempty code fiber. It does not require individual child
tensors to be linearly readable. The finite candidate semantics are those
of [OneHotPrefixReadout](onehot-prefix-readout-formalization.md).

## 2. A coefficient-only seed gate

Let $m_i$ be the public odd mass of $A_i$ and $M=\sum_i m_i$. For nonempty
labels $F$, define the hull mass

$$
 H(F)=\sum_{i=\min F}^{\max F}m_i.
$$

The source pieces are consecutive, so this is the odd mass of the physical
interval from the first piece in $F$ through the last. It includes any
intervening excluded pieces: replacing $H(F)$ by only $\sum_{i\in F}m_i$
would incorrectly claim that a disconnected candidate union is one interval.

For a fixed rational $\theta<1$, declare ROBUST-GOOD when

$$
                  H(F)\le\theta M
       \quad\text{for every nonempty code fiber }F.
$$

This test depends on the complete coefficient relation space and fixed source
masses, not on the value vector $b$. All quantities are finite at fixed $q$.
The same construction can instead use an explicitly rounded integer bound,
such as $H(F)\le M-\lfloor M/4\rfloor$ in the four-piece case below.

The [fixed-template compiler](fixed-template-endpoint-seed-compilation.md)
already determines the known coefficient matrix, original targets and hence
$L$ from its positive atom/overlap flags. The
[bounded-atom extension](bounded-atom-star-seed-compilation.md) adds the SMALL
flags that determine which whole-atom stars are known. A finite binary
elimination and code comparison decide ROBUST-GOOD for each flag pattern.
Thus its **entire robust seed pool** has the same exact fixed-template
counting and rank/unrank construction. Projection is still applied only to
the positive bounded-polytope witness sets; complements and Boolean gates
are applied afterward in the finite seed universe.

Dynamic atom margins need no seed-parity flags for this robust test. Their
coefficient rows are always known, and their parities can be acquired from
exact atom counts after choosing a seed. Likewise, bounded-size atom stars
have coefficients fixed by SMALL flags; their values use the acquired
points and numerical inverses only after selection. No multiplication of
two seed/witness variables or inverse-variable constraint is inserted into
the seed polytopes. The primary projection and finite-Boolean scopes remain
Barvinok--Woods Theorem 1.7 and Corollary 3.7, as stated in the linked compiler.

This compiles a sufficient **robust** progress set, not necessarily all seeds
whose particular actual value fiber happens to be small. A seed can fail the
robust test because of an unrealized large fiber while its actual fiber is
small. That more value-sensitive seed set needs an additional RHS encoding.

## 3. Four pieces give a concrete stronger target

Suppose $M\ge4$. Split the odd ranks at

$$
       j_1=\lfloor M/4\rfloor,\qquad
       j_2=\lfloor M/2\rfloor,\qquad
       j_3=\lfloor3M/4\rfloor.
$$

All four pieces have positive odd mass. Consider the local relation space
generated by the count-one row and the alternating coefficient row

$$
              (1,1,1,1),\qquad (1,0,1,0).
$$

Its two code fibers are $\{1,3\}$ and $\{2,4\}$. Their hull masses are
$j_3$ and $M-j_1$, respectively, so every actual value gives

$$
                  M'\le M-\lfloor M/4\rfloor
                        =\lceil3M/4\rceil.
$$

No coordinate unit lies in this two-dimensional relation space. Thus no
individual child tensor is linearly readable in this example. For alternating
value zero, the one-hot candidates are $\{2,4\}$; the formal non-one-hot
vector $(1,1,1,0)$ satisfies the same two valued equations and shows why the
first coordinate is not linearly fixed. One-hot semantics nevertheless
exclude labels 1 and 3, allowing the hull from piece 2 through piece 4.

This is an exact algebraic comparison of readout criteria, not an assertion
that a particular arithmetic overlay acquires precisely those relations.
Finding a useful template remains necessary. Additional known relations
only split the code fibers, so they cannot increase the worst hull mass.

In fact, this four-piece gate has a simpler exact characterization. The first
piece has mass $m_1=\lfloor M/4\rfloor$, and the last has mass
$m_4=M-\lfloor3M/4\rfloor\ge m_1$. If their codes differ, every code fiber
omits at least one outer piece, so its hull mass is at most $M-m_1$. If their
codes agree, their common fiber contains both endpoints and its hull has
the full mass $M>M-m_1$. Consequently

$$
 \text{ROBUST-GOOD at threshold }M-\lfloor M/4\rfloor
 \quad\Longleftrightarrow\quad \sigma_1\ne\sigma_4
 \quad\Longleftrightarrow\quad \exists a\in L:\ a_1\ne a_4.
$$

The last equivalence is basis-independent: unequal codes have an unequal
basis entry, whereas equal evaluations on all basis rows agree on their
span. Because the count-one coefficient $(1,1,1,1)$ belongs to $L$, add it
when necessary to normalize $a_1=1$ and $a_4=0$. The only possibilities are

$$
                         1000,\quad1100,\quad1010,\quad1110.
$$

Thus the entire four-piece robust seed pool is exactly the union of the
four fixed readability pools for these original safe-tensor sums. Its
compiler can test those four target rows directly, without constructing
a basis of the whole local relation space. The acquired value of any one
such row selects a label set omitting an outer piece, and therefore a
contracting hull. The rows represent, respectively, an end-quarter cut,
the median cut, the alternating sum, and the other end-quarter cut.

This also makes the comparison precise. The alternating row gives a case
beyond fixed median-prefix readability, since $1100$ is not in the span of
$1111$ and $1010$. The robust gate does **not** subsume arbitrary individual
quarter readability: the span of $1111$ and $0100$ reads the second quarter,
but its other fiber $\{1,3,4\}$ has full hull. The new progress goal is a
small enlarged target menu, not a claim that every nontrivial local relation
contracts the retained interval.

For $q=2$ the boundary is different. Under the valid count-one promise, every
binary vector satisfying $z_1+z_2=1$ is already one-hot. A proper nonempty
candidate reduction therefore fixes both individual child values on the
whole affine solution set, and finite binary duality makes the corresponding
target coefficient linearly readable. Robust one-hot hull progress gives no
new two-child case. Four pieces exhibit a strict difference.

## 4. Constant geometry, rounded progress and retained certificates

Accept a selected seed only after its actual relation values and one-hot
fiber certificate have been acquired and checked. Retain the physical hull
of $J$, together with its derived count-one/containment certificate. Discard
the old global overlay rows and the exclusions inside the hull; the next
state uses the one retained interval. Keeping those exclusions or global
coordinates as useful information would require separately paid transport.

The hull stays inside the original dyadic class, so its endpoint ratio is
still less than two and its own reciprocal window is safe. With $q$ fixed,
the next trial needs at most $q+1$ source cuts and $2q$ window cuts, plus
$0,1,P$ in odd-index coordinates. Hence at most $3q+4$ cuts and $3q+3$ base
cells suffice; for $q=4$, this is at most 16 cuts and 15 cells. Coincident
and empty-window cuts do not increase the bound. The proof history is not
part of this geometric dimension and must still be stored or streamed,
verified and charged.

For four pieces stop and test all candidates once $M\le3$. Otherwise use
the exact rounded bound above. Setting $W=(M-3)_+$ gives

$$
                         4W'\le3W.
$$

Thus $4^tW_t\le3^tW_0$. If $M_0\le2^n$, then after $3n$ accepted steps
$W_{3n}=0$: a positive terminal integer would imply
$64^n\le27^nW_0<27^n2^n=54^n$, impossible. The $n=0$ case is already
terminal. This keeps the rounding and final step explicit. A coarser uniform
bound is $M'\le(6/7)M$ for every active $M\ge4$.

Empty $J$ is impossible in a true class. In a false conditional class, an
exhaustively verified empty one-hot candidate set is a separate semantic
refutation certificate relative to the original unique-factor promise.
An inconsistent status, exception or resource exit alone is not such a
certificate. Every terminal candidate is tested as a proper divisor before
an algorithm returns it, and all false-class work is paid.

## 5. Growing scale lists and the remaining arithmetic law

Adding coefficient rows enlarges $L$. Its column-code partition refines,
because equality on the larger space implies equality on the smaller one.
Every new fiber is contained in an old fiber, and hull mass is monotone under
containment. Consequently ROBUST-GOOD is monotone under adding declared
scale rows.

At a fixed seed, the
[bounded-scale span witness](bounded-scale-span-witness-formalization.md)
preserves the entire added coefficient span with at most $D=E_*^2$ supplying
scales, while retaining the same scale-independent baseline. The complete
local relation space and its code fibers are then unchanged. Therefore
enumerating all scale subsets of size at most $D$ finds a robust seed for
the full supplied menu if one exists: full success has such a witness,
and subset success persists when the rest of the scales are added.

This gives polynomial existence/search for a growing explicit scale list
at fixed $q,e,k,c$. It does not count or uniformly sample the union of the
subsets' successful seed sets. The smaller cycle-quotient exponent from the
bounded-atom note is also available here with its stated hypotheses: unlike
a menu restricted to fixed base margins, this robust construction retains
all atom margins and their postselection values.

If, at every actual retained true-class interval, a paid public template has
a nonempty robust pool with probability at least $\eta(n)>0$, and every full
trial costs at most $B(n)$, the same reached-history argument as in
[constant-geometry descent](constant-geometry-template-descent.md) gives
expected at most $3n/\eta(n)$ trials. With the public $O(n)$ class selector
and charged bounded passes, the expected order remains
$O(n^2B(n)/\eta(n))$. Its unknown-rate schedule applies with changed constant
cutoffs. All sampling, unsuccessful compilation, row values, semantic proof
steps, failures and retained certificates belong in the cost.

No arithmetic lower bound for $\eta$ is supplied by the code-fiber criterion,
and a success law for a different policy cannot be substituted. This is a
broader acquired progress goal for the interval-retaining policy, not a
factoring theorem, an implementation or a numerical observation.

## 6. Checked four-piece arithmetic

[`RobustFourPieceDescent`](robust-four-piece-descent-formalization.md) checks
the actual two-row one-hot candidate fibers, their rank-hull containment,
the physical odd cuts and exact hull masses, the rounded shifted-mass
contraction, and the terminal bound after $3n$ accepted steps. The general
relation-space partition, its refinement, the robust seed compiler and the
arithmetic template-existence law remain ordinary arguments as scoped above.
