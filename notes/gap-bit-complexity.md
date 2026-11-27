# Gap size, sum uncertainty and the actual search exponent

Let $N=pq$ with distinct odd primes $p<q$, and put
$b=\operatorname{bitlength}N$, $D=q-p$ and $S=p+q$.
A gap of $g$ bits means $D<2^g$. This is different from an interval
containing $2^g$ possible values of $S$ or $p$.

## 1. Why a 500-bit gap can force one sum candidate

Set $L=\lceil2\sqrt N\rceil$ and $Y=S-L\ge0$. Then

\[
 S^2-4N=D^2,\qquad
 0\le Y\le S-2\sqrt N
       =\frac{D^2}{S+2\sqrt N}
       \le\frac{D^2}{4\sqrt N}.                         \tag{1}
\]

If $b=2048$ and $D<2^{500}$, the final fraction is less than
$2^{1000}/2^{1025.5}<1$. Since $Y$ is an integer, $Y=0$.
The implication also holds at $b=4096$. Compute $S=L$, then test the
square root of $S^2-4N$ and the two candidate factors. This is already
the one-candidate case of the classical difference-of-squares method.
It does not enumerate the possible gaps.

There is a useful exact integer version, with no floating-point roots:

\[
 (S-L)(S+L)=D^2-(L^2-4N),\qquad
 0\le Y\le\left\lfloor\frac{D^2}{2L}\right\rfloor.       \tag{2}
\]

Here $S\ge L>0$ and $L^2\ge4N$. The first identity and the integer
bound are checked in [GapCost.lean](../formalization/Wimmelbilder/GapCost.lean).
It also checks that $D^2<2S-1$ implies
$(S-1)^2<4N\le S^2$, the exact consecutive-square certificate for
$S=\lceil2\sqrt N\rceil$. Interpreting the square-root bracket and
deriving bit-cost bounds are separate ordinary arguments.

## 2. The exponent reduced by sharing the table

A completed sum interval of width $W$ uses $m$ babies and
$\lceil W/m\rceil$ giants. Its charged list work is
$\widetilde O(m+W/m)$, minimized at $m\asymp\sqrt W$.
The [adaptive search theorem](weighted-sum-search.md) obtains the
appropriate width by doubling; no actual gap or correct sum is an input.
Its short-window cost is

\[
 \widetilde O(1+D/N^{1/4})
 \subseteq\widetilde O\!\left(2^{\max(0,g-b/4)}\right).   \tag{3}
\]

The inclusion suppresses a fixed factor from
$2^{b-1}\le N<2^b$. Tildes suppress polynomial factors in $b$.
The complete theoretical hybrid with the known fifth-root fallback has
the upper bound

\[
 \widetilde O\!\left(
  2^{\min\{b/5,\,\max(0,g-b/4)\}}\right).                \tag{4}
\]

These are proved upper bounds for this specified construction. They are
not lower bounds on factoring, or claims that every run attains this
cost. Raw gcd exits or other arithmetic structure may finish earlier.

For Blake, the parameter in this bound is the excess $g-b/4$:

| Input bits $b$ | Gap upper bound | Short-window work bound, suppressing polynomial bit factors |
|---:|---:|---:|
| 2048 | $D<2^{500}$ | One sum candidate |
| 2048 | $D<2^{700}$ | $O(2^{188})$ |
| 2048 | $D<2^{1000}$ | $O(2^{488})$; the hybrid uses its fifth-root bound |
| 4096 | $D<2^{500}$ | One sum candidate |
| 4096 | $D<2^{1100}$ | $O(2^{76})$ |
| 4096 | $D<2^{1400}$ | $O(2^{376})$ |

For example, a 500-bit **sum interval** instead has $W=2^{500}$ and
a square-root table scale $2^{250}$. A gap with 500 bits **beyond**
$b/4$ gives an uncapped short-window scale $2^{500}$ in (3); the
hybrid still takes the minimum in (4). Uncertainty about a factor needs
its interval location as well as its width to translate it into a sum
interval. These three parameters must not be conflated.

The displayed guarantee is polynomial in $b$ when
$g-b/4=O(\log b)$, equivalently $D\le N^{1/4}b^{O(1)}$.
An excess proportional to $b$ leaves an exponential upper bound.
This identifies the proved promise and the unresolved general case;
it does not rule out a better algorithm beyond that promise.

## 3. Exact diagnostics at the actual input sizes

[gap_cost.py](../code/gap_cost.py) computes integer bounds without
allocating any search table. For bounds known only in bits, it uses
$L_{\min}=\lceil\sqrt{4\cdot2^{b-1}}\rceil$ and
$Y\le\lfloor(2^g-1)^2/(2L_{\min})\rfloor$.
The [saved checks](../code/results/gap-cost.json) compare 3,160 integer
product identities and 12,640 gap-bound windows. All pass.

The fixture calculations use the already certified factors only to
diagnose the actual gap and required table size. They execute no new
large search and infer no success frequency.

| Fixture | Input bits | Actual gap bits | Balanced baby size for the minimal covering width |
|---|---:|---:|---:|
| Constructed close pair | 2048 | 518 | 37 |
| Constructed close pair | 4096 | 1033 | 151 |
| Earlier pair | 2048 | 683 | Between $2^{169}$ and $2^{170}$ |
| Earlier pair | 4096 | 1366 | Between $2^{340}$ and $2^{341}$ |

The actual doubled searches on the close pairs stopped at baby sizes
46 and 182. Their earlier successful runs do not demonstrate that the
much larger tables in the last two rows can be evaluated efficiently.
Here “balanced” chooses $m=\lceil\sqrt{Y+1}\rceil$; a smaller baby
list is possible by paying for more giants.
Those last rows are encoded size calculations, not completed searches.
All fixture observations remain outside the manuscript.

## 4. Why the two fixture families have such different costs

Use the normalized gap $\delta=D/N^{1/4}$. In both fixture families
$D\ll\sqrt N$, so (1) gives

\[
 Y\approx\delta^2/4,\qquad
 m=\lceil\sqrt{Y+1}\rceil\approx\delta/2.                \tag{5}
\]

The approximations in (5) explain the scale; the integer bounds and
reported table sizes above are exact. The four cases are:

| Fixture | Input bits | $D/N^{1/4}$, approximately | Balanced baby size |
|---|---:|---:|---:|
| Constructed close pair | 2048 | $72.17$ | 37 |
| Constructed close pair | 4096 | $300.01$ | 151 |
| Earlier pair | 2048 | $2^{170.81}$ | About $2^{169.81}$ |
| Earlier pair | 4096 | $2^{341.34}$ | About $2^{340.34}$ |

A 518-bit gap is enormous as an integer, yet the corresponding factors
have 1024 bits. Here $D/\sqrt N\approx2^{-505.65}$. For the new
4096-bit pair, $D/\sqrt N\approx2^{-1015.60}$. Even the earlier
pairs are relatively close, with ratios approximately $2^{-341.01}$
and $2^{-682.48}$; their normalized gaps $\delta$ are nevertheless
enormous. Relative closeness alone does not make this search polynomial.

The new successful inputs are also easy for the ordinary Fermat search.
With $A=(p+q)/2$,
\[
 A^2-N=(D/2)^2,\qquad
 A-\sqrt N=\frac{D^2}{4(A+\sqrt N)}
            \approx\frac{D^2}{8\sqrt N}.
\]
Starting at $\lceil\sqrt N\rceil$, it reaches the new pairs in exactly
652 and 11,251 tested values of $A$. It is the **average** $A$ that is
close to $\sqrt N$; the individual factors can still be an enormous
number of integers away. The saved successes therefore demonstrate the
proved branch on an easy family, not a general factoring improvement.

For the comparison calculations, the code bounds the real fourth root
between $Q=\lfloor N^{1/4}\rfloor$ and $Q+1$. Thus
$D/(Q+1)<\delta\le D/Q$; the displayed decimal uses the latter ratio.
At these sizes the interval is much narrower than the displayed precision.
The Fermat candidate counts are integer calculations, not new search runs.

## 5. What the weighted route does about a large gap

The general weighted method seeks $a/b\approx p/q$, so that $aq$ and
$bp$ are close even when $p$ and $q$ are not. Its certificate is
\[
 (aq+bp)^2-4abN=(aq-bp)^2.                                \tag{6}
\]
An accurately approximating ratio gives a short interval around
$2\sqrt{abN}$. The factors are unknown, so the algorithm must generate
and search a public family of weights. The existing coverage proof and
shared-table accounting give the fifth-root bound within this route;
the number of weights and giant records remain charged. See
[the complete weighted argument](weighted-sum-search.md).

This is a genuine reduction to weighted short-sum searches. It uses
arithmetic modulo the original $N$: the weighted factors $ap,bq$ may
be composite, so $abN$ is not generally another semiprime input to the
same promised algorithm. For a retained unit $\alpha$,
\[
 \alpha^{a+bN}\equiv\alpha^{ap+bq}\pmod p,\qquad
 \alpha^{aN+b}\equiv\alpha^{ap+bq}\pmod q.                \tag{7}
\]
The candidate readout tests the discriminant in (6), both assignments
of its two roots to $ap,bq$, divisibility by the known weights, and the
final product $pq=N$. In general (7) gives local matches, which require
the gcd readout; unlike the $a=b=1$ branch, it need not give one common
global match. The certificate identity is already Lean-checked in
`WeightedSumCertificate.lean` after interchanging the two weight names.

The existing public family has $ab\le r$. After the small-divisor
prelude establishes $p\ge\sqrt{N/r}$, some pair in that family obeys
\[
 0\le ap+bq-2\sqrt{abN}
       <\frac{\sqrt N}{4r\sqrt{ab}}.                      \tag{8}
\]
Sharing $m$ babies across the complete family gives the principal
charged dimensions
\[
 \widetilde O\!\left(m+r+\frac{\sqrt N}{m\sqrt r}\right).
\]
Choosing $m,r\asymp N^{1/5}$ balances these terms, and the small-divisor
prelude has the same scale. Thus the reduction already handles general
gaps at a proved cost. To obtain polynomial expected work, a further
construction must either acquire useful weights with a proved sufficient
probability and low total cost, or evaluate the implicit weighted family
with a cheaper complete readout. Merely knowing that good weights exist
does not pay their acquisition cost. The displayed balancing argument
is specific to this catalogue and does not exclude other constructions.

If $D$ is comparable with $\sqrt N$, the unweighted branch has scale
$N^{1/4}$, while this theoretical weighted hybrid uses its
$\widetilde O(N^{1/5})$ fallback. Neither bound is polynomial in
$\log N$. No distribution of arbitrary primes is assumed to supply
the close-gap promise. Further progress requires reducing the total
weight-family/readout cost, or a different arithmetic construction.

Polynomial **expected** work suffices for that improvement. A randomized
source need not cheaply cover all weights in every run. The precise
target and treatment of rare expensive runs are in
[expected weighted search](expected-weighted-search.md): prove a
polynomial ratio of mean complete trial cost to checked success
probability, or an adaptive progress bound.
