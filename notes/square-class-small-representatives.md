# Counting small representatives of a square-class space

Let $X\ge1$ and let $A$ be a finite-dimensional subgroup of
$\mathbb Q^\times/\mathbb Q^{\times2}$, with binary dimension $r$.
Write $C_X(A)$ for the number of positive integers at most $X$
whose square class belongs to $A$.

The dimension does not by itself make uniformly sampled small
integers frequent in $A$. The following bound holds uniformly over
every such space, including ones chosen adaptively:

$$
 C_X(A)\le
 X^s\zeta(2s)\prod_{j=1}^{r}(1+(j+1)^{-s}),
 \qquad \tfrac12<s<1.
$$

No distributional assertion about the generators is used.

## 1. Pivot coordinates control the weights

Choose a finite prime-coordinate set containing the support of a
basis of $A$, and include the sign coordinate. The subgroup $A_+$
of positive classes has dimension at most $r$ and is determined by
its prime coordinates. Binary elimination gives a set of at most
$r$ prime coordinates on which projection is injective.

Every positive rational class has a unique positive squarefree
integer representative $d$. For any fixed $s>0$, omitting
nonpivot prime factors can only increase $d^{-s}$. Therefore

$$
 \sum_{[d]\in A_+}d^{-s}
 \le\prod_{p\text{ a pivot}}(1+p^{-s})
 \le\prod_{j=1}^{r}(1+(j+1)^{-s}).
$$

The final inequality sorts the pivot primes and uses
$p_j\ge j+1$; padding with more factors only enlarges the bound.

The finite weighted projection inequality is proved in
[SquareClassPivotWeight.lean](../formalization/Wimmelbilder/SquareClassPivotWeight.lean).
It assumes an actual injective projection, not a prescribed
probability law.

## 2. Count the square multiples

The integers in the class of positive squarefree $d$ are precisely
$d m^2$, with $m$ a positive integer. For $d m^2\le X$,

$$
                         1\le X^s d^{-s}m^{-2s}.
$$

Sum this inequality and then enlarge the range of $m$. This gives

$$
 C_X(A)
 \le X^s\left(\sum_{m\ge1}m^{-2s}\right)
             \left(\sum_{[d]\in A_+}d^{-s}\right),
$$

proving the assertion. The finite counting step is formulated in
[SquareClassCountBound.lean](../formalization/Wimmelbilder/SquareClassCountBound.lean).
The real-power specialization, infinite-series estimate, and
asymptotic interpretation here are ordinary analytic arguments.

For an explicit elementary bound, take an integer $L\ge4$ with
$r\le2^L$ and put $s=1-1/L$. The decreasing-function integral
bound gives

$$
 \sum_{j=1}^{r}(j+1)^{-s}
 \le 1+\int_1^{\max(1,r)}x^{-s}\,dx
 \le L+1.
$$

Also $\log(1+x)\le x$ for $x\ge0$, while

$$
 \zeta(2s)\le1+\int_1^\infty x^{-2s}\,dx\le3.
$$

Consequently

$$
             \frac{C_X(A)}X\le3e^{L+1}X^{-1/L}.
$$

## 3. The actual uniform square-value law

Let $N=pq$ with distinct odd primes. Draw $z$ uniformly among
units modulo $N$ and expose the least positive residue of $z^2$,
together with its known root $z$. This is an auxiliary value. The old
pool is fixed by the past history before this fresh draw.
Every nonzero square has exactly four preimages.

Suppose all old rational classes are represented by units modulo
$N$ which are squares there. Let $D\subseteq A$ denote the span
of the already acquired auxiliary classes. A new value can enlarge
the useful relation space only if its rational class belongs to
$A\setminus D$. Its conditional probability is at most

$$
 \frac{4 C_N(A)}{\varphi(N)}
 \le 9\,\frac{C_N(A)}N
 \le 27 e^{L+1}N^{-1/L}.
$$

Here $\varphi(N)/N\ge4/9$; allowing every positive representative,
including nonunits and old classes, only enlarged the count.
Proper gcds while sampling a unit are separate terminal events.

The statement is about this particular uniform square-value
proposal. It is not a bound for an arbitrary arithmetic construction.

## 4. Consequence for the requested exponent scale

Let $n=\mathrm{bitlength}(N)$ and let $g(n)\ge1$ be a fixed
computable slowly growing function. Suppose every reached pool has
rank at most $n^{C g(n)}$, for a fixed constant $C$. Choose
$L=O(g(n)\log n)$. The preceding actual proposal probability is at
most

$$
 \exp\left(
  O(g(n)\log n)-\Omega\left(\frac{n}{g(n)\log n}\right)
 \right).
$$

The estimate is uniform over all reached pools, so a union bound
also covers adaptive choices among at most $n^{B g(n)}$ fresh
uniform proposals, for any fixed $B$.

If $(g(n)\log n)^2=o(n)$, this is smaller than
$n^{-E g(n)}$ for every fixed $E$. In particular this applies to
$g(n)=1+\log_2^*n$. Thus increasing the rank to the affordable
slowly growing budget does not make this uniform auxiliary source
sufficient. A faster complete proof needs an arithmetically biased
source with its own proved law, or a different acquisition step.

This result concerns the frequency of a specific class-alignment
event. It does not replace the complete acquisition theorem sought
elsewhere or rule out other factor exits.
