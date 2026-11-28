# Exact interval counts on guarded carry permutations

For a supplied positive odd multiplicand $a$, one or two interval masks
on a guarded carry block can be counted exactly in polynomial bit work.
The count uses two Euclidean floor sums and does not enumerate the $a$
states. Masks at arbitrary row positions reduce to the same calculation
because each intervening carry block is a permutation.

The implementation is [carry_interval_counts.py](../code/carry_interval_counts.py).
It returns natural-number counts, from which parity is obtained by
reduction modulo two. The modulus is supplied; it is never factored.
The [independent checker](../code/check_carry_interval_counts.py) compares
the routines with literal finite sums and a separate Euclidean recurrence.

## 1. A modular interval intersection is two floor sums

For integers $z$ and $0\le U\le V\le a$, Euclidean remainders satisfy

$$
 [U\le z\bmod a<V]
 =\left\lfloor\frac{z+a-U}{a}\right\rfloor
  -\left\lfloor\frac{z+a-V}{a}\right\rfloor.
$$

Indeed write $z=qa+t$, $0\le t<a$. The two quotients have the common
integer part $q$; their difference is one exactly when $U\le t<V$.
The identity includes empty/full targets and negative $z$.

Define

$$
 F(n,m,A,B)=\sum_{i=0}^{n-1}\left\lfloor\frac{Ai+B}{m}\right\rfloor,
 \qquad n\ge0,\quad m>0.
$$

For a domain $[L,R)$, put $n=R-L$. The exact intersection count is

$$
 \boxed{
 \#\{x\in[L,R):(Ax+B)\bmod a\in[U,V)\}
 =F(n,a,A,AL+B+a-U)-F(n,a,A,AL+B+a-V).
 }
$$

No coprimality assumption is needed for this formula. For a supplied
arithmetic progression $x_j=s+dj$, $0\le j<n$, replace the multiplier
by $Ad$ and the offset by $As+B$. This counts progression indices:
equal residues arising at different indices retain their multiplicity.
The producer reduces coefficients modulo $a$ before calling the floor
sums; the common discarded integer parts cancel in the difference.

## 2. Euclidean acquisition and its proof

Signed $A,B$ are first reduced by Euclidean division:

$$
 A=q_A m+A_0,\quad B=q_Bm+B_0,\qquad0\le A_0,B_0<m,
$$

so that

$$
 F(n,m,A,B)=q_A\frac{n(n-1)}2+q_Bn+F(n,m,A_0,B_0).
$$

For reduced $A,B$, let $y=An+B$. If $y<m$, the remaining floor sum is
zero. Otherwise $A>0$; write $y=qm+t$ with $0\le t<m$. Counting the
integer levels below the line gives

$$
 \begin{aligned}
 F(n,m,A,B)
 &=\sum_{k=1}^{q}\left(n-\left\lceil\frac{mk-B}{A}\right\rceil\right)\\
 &=\sum_{k=1}^{q}\left\lfloor\frac{y-mk}{A}\right\rfloor
 =F(q,A,m,t).
 \end{aligned}
$$

The level $q$ may contribute zero; this is why $An+B$, rather than the
last sampled height alone, is convenient. Successive modulus/multiplier
pairs follow the Euclidean remainder algorithm. Thus there are
$O(\log m)$ reciprocity steps, not a loop over $n$ or over residues.

For the bounded modular intervals above, $n\le a$ and the reduced inputs
have $O(\log(a+1))$ bits. Intermediate integers have the same order of bit
length. With elementary quadratic-cost multiplication and division, an
$O((\log(a+1))^3)$ bit-work bound is sufficient. For arbitrary binary
inputs to `floor_sum`, a coarse cubic bound in their total bit length
likewise suffices. These are ordinary arithmetic proofs; this note makes
no new Lean verification claim for the Euclidean routine.

The optional work dictionary records integer operations, reciprocity
steps, peak integer bit length, and classical bit-work proxies. These
are not CPU-cycle or physical-memory measurements. The input table is
never expanded into individual states.

## 3. Carry blocks and masks at two positions

The guarded block from the existing carry construction is

$$
 B_{r,v}(a;C,D)=[0\le C,D<a][2^rD+v\equiv C\pmod a],
 \qquad0\le v<2^r.
$$

Because $a$ is odd, each incoming state determines one outgoing state,
all intermediate states, and all selector bits. To count $C\in I$ and
$D\in J$, apply the boxed formula with variable $x=D$, domain $J$,
target $I$, multiplier $2^r\bmod a$, and offset $v\bmod a$.

An incoming progression can instead be parameterized by $C=s+dj$ and
pulled forward by

$$
 D=\bigl(2^{-r}(C-v)\bmod a\bigr).
$$

This gives the generic modular-progression interface. Guarded-state
bounds on that progression must still be supplied by its caller; a
periodic residue count does not impose them silently.

Now sum the initial state freely over $[0,a)$. With no mask there are
exactly $a$ trajectories. With one state interval there are exactly as
many trajectories as states in that interval. For two masks at positions
$j<k$, retain only the digit segment from $j$ through $k-1$. The states
at positions $j,k$ satisfy $B_{k-j,v_{j:k}}$. Every counted pair extends
uniquely both backward and forward, so the two-interval count is the full
trajectory count. Two masks at the same position are replaced by their
ordinary interval intersection.

A fixed leading binary prefix of a state is an interval, clipped to
$[0,a)$, so it is included. A low-bit prefix is a progression and fits
the mixed progression/interval query when its guard is explicit. These
statements do not identify arbitrary bit masks with one interval.

Consecutive block labels join by

$$
 (r,v),(s,w)\longmapsto(r+s,v+2^rw).
$$

Located masks are carried along with their shifted positions. This is
a compact, exactly countable class as long as there are at most two
distinct masked positions after merging masks at a shared position.
Internal states must have no unconsumed outside incidence. The code
deliberately rejects more than two masks rather than asserting closure
under arbitrarily many restrictions.

Binary modular powering acquires $2^r\bmod a$ without constructing a
state table. Together with reading/slicing the supplied digit block,
the work is polynomial in $r$ and $\log(a+1)$, including actual label
acquisition. With both endpoints fixed instead, the trajectory is already
determined for supplied $a$, so masks can also be checked directly.

## 4. What this counts, and the remaining parameter sum

The same actual $a$ is retained throughout a block; it is not replaced by
independent copies. The routines give an efficient exact sum over free
states for each supplied $a$. They do not by themselves sum these
variable-modulus counts over all unknown allowed $a$ while also imposing
the multiplication endpoints.

There are useful parameter sums with a separate derivation. For example,
with incoming state free and a selector interval $b\in[L,U)$, the
integer equation $2^rD+v=C+ab$ gives the outgoing interval

$$
 \left\lceil\frac{aL-v}{2^r}\right\rceil
 \le D<
 \left\lceil\frac{aU-v}{2^r}\right\rceil.
$$

When $0\le L\le U\le2^r$ and $0\le v<2^r$, its endpoints already lie
in $[0,a]$. Summing its length over a progression of $a$ is again a
difference of floor sums, now with fixed modulus $2^r$. The separately
implemented `carry_prefix_pool.py` uses this fact for a genuine unknown
multiplicand pool. Its incoming state remains free. Imposing $C_0=0$ and
the final arithmetic endpoint is a distinct counting problem.

## 5. Recorded checks and actual-width controls

The single completed full check records:

| Check | Cases |
| --- | ---: |
| Signed floor sums versus literal sums | 213,564 |
| Exhaustive modular interval intersections | 237,006 |
| Signed progression counts | 4,096 |
| Zero/one/two state-mask queries | 29,688 |
| Carry endpoint interval queries | 4,064 |
| Binary modular powering | 4,096 |

The carry reference reconstructs 8,128 trajectories using the original
integer row equation, checking 41,088 row steps. It does not use the
producer's modular block map to justify that map.

Six large cases were declared before execution: three recipes at each
supplied modulus width 2048 and 4096. They use a power minus 159, a high
bit plus one, and a consecutive-Fibonacci pair. Generic modular counts
allow an even Fibonacci modulus; its carry controls use the explicitly
recorded odd companion $m+1$ when necessary. Every modulus actually has
the stated width.

Large answers are compared with an independent complementary lattice
recurrence using the last sampled height, with alternating signs:

$$
 h=\left\lfloor\frac{A(n-1)+B}{m}\right\rfloor,
 \qquad F(n,m,A,B)=nh-F(h,A,m,m-B+A-1)
$$

after the same elementary signed-part identity. This reference is
implemented independently of the producer. Full-cycle permutation
identities, domain partitions, and target complements provide additional
checks. The full-cycle Fibonacci floor sums perform 2,949 and 5,899
producer reciprocity steps at the two widths. The whole Fibonacci case,
including its several queries and independent references, takes about
1.79 and 6.37 seconds respectively in this run; the other four cases each
take under 0.005 seconds. These are supplied-modulus interval counts, not
factorization trials or enumerated large state spaces.

Reproduce into a separate local record with:

```sh
python3 code/check_carry_interval_counts.py \
  --declaration code/results/carry-interval-counts-declaration.local.json \
  --output code/results/carry-interval-counts-controls.local.json
```

The frozen declaration/result are
`code/results/carry-interval-counts-declaration.json` and
`code/results/carry-interval-counts-controls.json`. A preliminary check
made 45,159 calls. One later fixture-construction preflight incorrectly
assumed that every exact bit width contains an odd Fibonacci number;
it stopped before declaration or any producer query. The explicit
generic-modulus/odd-companion construction corrected that fixture rule.
The producer source did not change. All calls and the preflight are
disclosed in `code/results/carry-interval-counts-development.json`.

The four saved large unknown-multiplicand pools were also checked without
calling their producer count or unrank functions. The separate
`code/check_large_carry_prefix_pool.py` verifies all four totals and exact
median-rank brackets using 24 complementary floor sums, then reconstructs
all 6,144 rows of the selected trajectories. Its result is
`code/results/large-carry-prefix-pool-audit.json`. This verifies the stated
free-incoming pools; it adds neither an initial-zero constraint nor a
factor readout.

## 6. Independent audit of the localized pool quantile

The separate `carry_prefix_quantile.py` changes the pool unranking search,
while keeping the counted set and the chosen rank identical. Its
localization has a direct error bound. Write the progression as
$a_i=A+di$, its length as $n$, the selector-window width as $w=U-L$, and
$M=2^r$. For the exact prefix count $C(j)$ define

$$
 G(j)=\frac{w}{M}\left(Aj+\frac{dj(j-1)}2\right).
$$

The difference of two ceiling errors is strictly between $-1$ and $1$.
Consequently $|C(j)-G(j)|<j$ for $j>0$, and both are zero at $j=0$.
Every increment of $G$ is at least $s=wA/M>0$.

Let $j_0$ be the largest integer in $[0,n]$ with $G(j_0)\le R$, where
$R$ is the requested rank, and put $H=\lceil n/s\rceil$. The true row
index $i$, characterized by $C(i)\le R<C(i+1)$, lies in

$$
 [\max(0,j_0-H),\ \min(n,j_0+H+1)).
$$

For an index below this interval, advancing to $j_0$ changes $G$ by at
least $Hs\ge n$, exceeding the possible prefix error and contradicting
$R<C(i+1)$. The analogous comparison with $j_0+1$ excludes indices above
the interval. If $j_0=n$, the latter case is excluded by $i<n$ itself.
The argument includes zero-count plateaus. The quadratic expression is
strictly increasing on nonnegative integer indices, even when its
continuous derivative near zero is negative; the positive-root formula
therefore also handles $d>2A$.

`code/check_large_carry_prefix_quantile.py` checks the four saved outputs
without calling either producer unranker. It certifies the center by the
exact inequalities for $G$, rather than reusing the discriminant formula;
certifies the minimal radius by its defining integer inequalities; and
checks the true rank brackets with 24 independent floor sums. Each whole
witness equals the previously certified baseline witness, so the earlier
6,144 path-row checks are reused by exact source/result bindings.

In these fixed records the leading-prefix queries have radius four and
bracket length nine; the digit-window queries have radius two and bracket
length five. For the 4096-bit public-input digit-window case, the recorded
unranking time changes from about 125.38 seconds to 0.247 seconds, while
floor-sum iterations fall from 4,859,904 to 9,492. The audit verifies the
same selected trajectory and the ledger identities; it does not rerun
either timing measurement. The result is
`code/results/large-carry-prefix-quantile-audit.json`.
