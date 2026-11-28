# Acquired dyadic charts for the inverse-interval count

The new [counter](../code/inverse_affine_charts.py) computes the full integer
count

$$
 K(N,2^m;I,J)=\#\{a\in I:a\text{ odd},\ (Na^{-1}\bmod2^m)\in J\}
$$

for supplied half-open intervals $I,J\subseteq[0,2^m)$ and odd $N$.
It constructs its charts, pays for every constructed chart, and returns
no count or parity on a resource limit. It is an exact capped evaluator
of the [remaining inverse-interval interface](inverse-interval-parity-path.md),
with an exponential worst-case chart count. No factor fixtures are read.

## 1. The affine chart and its acquired parameters

Write $M=2^m$. A node is the odd low-bit residue class

$$
 a=r+qt,\qquad q=2^s,\quad 0<r<q,\quad r\text{ odd},
 \quad 0\le t<M/q.
$$

If $2s\ge m$, the square of $qt$ vanishes modulo $M$. Therefore

$$
 (r+qt)^{-1}=r^{-1}-qt r^{-2}\pmod M,
 \qquad Na^{-1}=b_0-Nqr^{-2}t\pmod M,
 \quad b_0=Nr^{-1}\bmod M.
$$

This is exact, including every point of the chart. The algebraic identity
is checked in [SquareZeroInverse](../formalization/Wimmelbilder/SquareZeroInverse.lean);
the integer chart partition, representative acquisition, masks, and cost
below are ordinary proofs and checked Python.

The counter starts at $(s,r,r^{-1}\bmod2^s)=(1,1,1)$. For a split,
let $e=((rr^{-1})\mathbin{\mathrm{div}}2^s)\bmod2$. The inverse for
the child $r$ is $r^{-1}+e2^s$ modulo $2^{s+1}$; the child $r+2^s$
has the other lift, differing by $2^s$. Thus the two children partition
the parent and their inverse residues are acquired without a search.
When a full inverse is needed, the implementation doubles its known
precision with $x\leftarrow x(2-rx)$, reducing after each step.

Put $Q=M/q$, $d=b_0\bmod q$, and $e_0=\lfloor b_0/q\rfloor$.
The incoming interval gives one integer interval of chart indices $t$.
The target interval gives one interval of indices $z$ in $b=d+qz$.
The remaining chart count is exactly

$$
 \#\{t\in[t_0,t_1):
       (e_0-Nr^{-2}t)\bmod Q\in[z_0,z_1)\}.
$$

It is acquired by one call to the frozen
[modular progression counter](../code/carry_interval_counts.py), hence by
two signed Euclidean floor sums. The variable inverse has become a
constant only **inside this explicitly acquired chart**.

## 2. Whole-chart aggregation and necessary product bounds

Inversion followed by multiplication by odd $N$ bijects the whole
incoming residue chart with the whole outgoing residue chart

$$
 b\equiv Nr^{-1}\pmod q.
$$

This gives exact reductions before any further split. If either interval
contains no chart point, the answer is zero. If either interval contains
every point of its chart, the answer is the number of points of the
other chart lying in its interval. These rules can count exponentially
many points and descendant charts at once. If either masked chart has
one point, one fully acquired inverse decides it.

For two nonempty, partially covered charts, acquire their smallest and
largest positive odd values $a_-,a_+,b_-,b_+$. Every admissible pair has

$$
 a_-b_-\le ab\le a_+b_+,
 \qquad ab=N\bmod M.
$$

If this interval contains no integer congruent to $N$ modulo $M$, the
whole chart contributes zero. This does not assert that intermediate
products are attainable. If there is exactly one such integer $P$, a
necessary condition is

$$
 \left\lceil P/b_+\right\rceil\le a\le\lfloor P/b_-\rfloor,
 \qquad
 \left\lceil P/a_+\right\rceil\le b\le\lfloor P/a_-\rfloor.
$$

The producer intersects both intervals with these bounds simultaneously,
once, then reacquires their chart-index intervals. This loses no actual
pair. It does not run an uncharged convergence loop. Children inherit
the resulting intervals, so the necessary conditions are retained.

The declared policy is: full/empty image reduction; product exclusion
and one possible tightening; singleton test; affine count when $2s\ge m$;
otherwise split the next low bit. A depth-first traversal visits the
lower residue first. There is no adaptive benchmark tuning of this order.

## 3. Full cost and a sharp limitation of this policy

Let $h=\lceil m/2\rceil$. There are at most $2^{h-1}$ terminal residue
charts and $2^h-1$ nodes in the complete binary tree. Moreover a split
occurs only when each masked chart contains at least two points. Its
consecutive index interval then contains both parities, so both children
inherit at least one source point and one target point. Distinct terminal
nodes have disjoint source residue classes and disjoint target residue
classes. Consequently, apart from a possible empty root, the number of
leaves is at most

$$
 L=\min\bigl(2^{h-1},\ \#(I\cap\{\text{odd}\}),
                         \ \#(J\cap\{\text{odd}\})\bigr).
$$

Each node costs $O(m^3)$ elementary bit work: interval arithmetic,
boundedly many product tests, inverse lifting, or Euclidean floor sums.
If the supplied $N$ has $B$ bits, its initial reduction is paid separately;
a conservative total bound is $O(B^2+(L+1)m^3)$. Retaining the full trace
uses $O((L+1)m)$ integer-payload bits; Python objects, labels and allocator
overhead are additional. A trace-free depth-first realization would use
polynomial stack space, but this prototype deliberately retains its
acquisition evidence.

The chart bound is actually attained by this policy. For $m\ge4$, take
$N=1$ and $I=J=[0,M/2)$. Every chart through depth $h$ has exactly half
its points in each interval and at least two masked points. The product
test cannot prune or tighten: for $m\ge5$, put $w=M/2-q\ge M/4$; its
product range has length

$$
 (r+w)(d+w)-rd=w(r+d)+w^2\ge M/2+M^2/16\ge2M,
$$

so it contains at least two integers of every residue modulo $M$.
The $m=4$ root and its two leaves satisfy the same conclusion directly.
Thus every one of the $2^{h-1}$ affine leaves is acquired. This is a
limitation of this full-count chart algorithm, not a lower bound for the
counting problem. In particular the identical-mask parity has a different
involution reduction to masked square roots, as explained in
[the formalization note](inverse-aggregation-formalization.md). That
parity identity does not supply the full integer count returned here.

For a nonwrapping proper-factor box one may take an incoming interval
below $\sqrt N$ and a modulus with $O(n)$ bits, where $n$ is the input
bit length. The smaller-interval bound then gives at best
$O(2^{n/2}\,\mathrm{poly}(n))$ in general. A parity-guided bisection makes
$O(n)$ exact queries; its incoming lengths decrease geometrically, so
the same exponential scale, with polynomial factors, bounds the whole
search. No polynomial factoring claim follows from cheap individual
charts or from the full-image large controls below.

## 4. API, caps and reproducible controls

`count_inverse_intervals(N,m,incoming,target,caps=...)` accepts signed odd
$N$, normalizes it modulo $2^m$, and validates all supplied interval and
word bounds. The defaults permit at most 4096 modulus bits, 8192 supplied
integer bits, 100,000 chart nodes/trace records, and 2,000,000,000 selected
bit-work units. These are finite execution caps, not time guarantees.

On `complete` it returns the integer count and its parity. On
`resource_limit` it returns neither, including when some subtrees have
completed. The trace retains decisions, interval tightening, residue
inverses, product bounds, and affine leaf parameters. The active event,
pending-node count and arithmetic work are retained on a cap. The frozen
floor-sum helper is interrupted at its existing arithmetic charges through
a metered dictionary adapter. The substantial multiplication, division,
inverse-lifting and floor-sum operations use precharges; bounded scalar
index and trace updates also occur inside the chart-level charges. This
is not a strict allocation guard for every Python expression. The counter
may include the attempted charge that crossed a cap.

These meters are selected operand/index bit-work proxies, not a full
physical-memory or CPU measurement. All chart construction is included;
there is no free list of inverse charts in the API.

The [declared checker](../code/check_inverse_affine_charts.py) and
[saved result](../code/results/inverse-affine-chart-checks.json) record one
completed bounded pass:

| Control | Count |
| --- | ---: |
| All interval pairs, all odd residues, $m=1,2,3$ | 8,586 |
| Fixed endpoint grid, all odd residues, $m=4$ | 10,368 |
| Seeded signed-$N$ arbitrary intervals, $m=5,\ldots,10$ | 384 |
| Exact worst-case tree sizes, $m=4,\ldots,16$ | 13 |
| Literal odd input words checked | 95,651 |
| Bit-work/node/trace resource controls | 487 |
| Invalid input controls | 4 |

There are also four full-image aggregation controls at actual modulus
widths 2048 and 4096, with public $N=2^m-159$ and fixed full/middle-half
intervals. Each completes in one chart and counts $2^{m-2}$ words.
They are modular representation controls, with no primality or factoring
interpretation. A separate 2048-bit half/half case is stopped by its
declared 31-node cap with no count. Four small smoke calls before the
declaration are disclosed in the declaration; no arithmetic fixture
search or old producer rerun belongs to this stage.

Reproduce into fresh local files:

```sh
python3 code/check_inverse_affine_charts.py \
  --declaration code/results/inverse-affine-chart-declaration.local.json \
  --output code/results/inverse-affine-chart-checks.local.json
```

## 5. The next acquisition question

The new operation aggregates a whole residue class when a mask permits
it, and counts every square-zero chart without enumerating its points.
The unresolved operation is to combine many **partially** intersected
charts before acquiring all their separate slopes and offsets. A useful
next theorem must identify an acquired relation between those offsets,
the two interval boundaries, and their combined counts or parities. The
product exclusions supply necessary conditions, not such a closure law.

For each fixed public input, any randomized choice of chart aggregation
would also need its complete cost and verified-success/progress law.
The present algorithm is deterministic; neither its fixed controls nor
an easy single chart supplies that law.
