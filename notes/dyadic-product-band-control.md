# An acquired zero-target control for the product Fourier sampler

The [quadratic polygon constructor](gaussian-mask-quadratic-acquisition.md)
can remove large rectangular regions whose target coefficient is known
to be zero. The following explicit control improves the variance bound
for the broad-prefix Fourier sampler. Its resulting $O(N\,\mathrm{poly}(n))$
factoring procedure is still slower than existing factoring algorithms;
this is not a new best global bound or a polynomial-in-$n$ endpoint.

## 1. A public list of safe product bands

After elementary even-input and perfect-square preprocessing, let
$N=pq$ with distinct odd primes $p<q$, let $n$ be its bit length, and
put $T=2^n>N$. Supply an integer interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$. The desired coefficient is
$C_N(I)=[p\in I]\in\{0,1\}$.

For each power of two $A$ whose band meets $I$, retain the rectangle

$$
 \mathcal R_A=
 \left\{(P,Q):
 \begin{array}{l}
 P\in I\cap[A,2A-1],\quad P\text{ odd},\\
 \max\{1,\lceil N/(2A)\rceil\}\le Q
 \le\min\{T-1,\lfloor N/A\rfloor\}
 \end{array}\right\}.
$$

Empty pieces are discarded. There are $O(n)$ pieces, their $P$ ranges
are disjoint, and every endpoint is computed by integer division in
polynomial bit work. Odd $P$ is handled by the affine substitution
$P=2u+1$, so each piece is an actual rectangle query to the acquired
quadratic constructor. Put $\mathcal R=\bigcup_A\mathcal R_A$.

If $PQ=N$ in the original box, then $P=p$, $Q=q$, and the unique band
containing $P$ satisfies

$$
 \frac N{2A}<Q\le\frac NA.
$$

Thus every target pair is retained. Conversely every retained pair obeys

$$
                    N/2\le PQ<2N.
$$

For $e(t)=\exp(2\pi it)$ define the original and retained integrands

$$
 F(t)=\sum_{\substack{P\in I\text{ odd}\\0\le Q<T}}e(t(PQ-N)),
 \qquad
 F_{\mathcal R}(t)=\sum_{(P,Q)\in\mathcal R}e(t(PQ-N)).
$$

The removed control $F-F_{\mathcal R}$ has exactly zero constant Fourier
coefficient: its region contains no pair with $PQ=N$. Both integrands
therefore have mean $C_N(I)$ on $[0,1]$. Equivalently this is an exact
zero-mean control on any original discrete grid whose modulus exceeds
both $N$ and every original product.

**The modulus may be reduced only after this control.** For the retained
region, $M=2T>2N$ is a public dyadic no-alias modulus. The original
removed region can contain products congruent to $N$ modulo this smaller
$M$, so its discrete mean on that smaller grid need not be zero. The
algorithm evaluates the retained integrand directly on the new grid.
Clipping the $Q$ interval also removes the complete-period premise used
to prove the original first $n$ zero odd-grid packets. Those packet
identities do not automatically hold for $F_{\mathcal R}$. Reusing them
would require separately acquired control packets; this construction is
a sampler improvement, not an acquired butterfly closure.

## 2. An actual collision bound

Let $r_m$ count retained pairs of product $m$. Then $r_N=C_N(I)$ and
$r_m=0$ outside $N/2\le m<2N$. If $\tau$ is uniform modulo $M=2T$,

$$
 Y(\tau)=F_{\mathcal R}(\tau/M),\qquad
 \mathbb E Y=C_N(I),\qquad
 \mathbb E|Y|^2=\sum_m r_m^2.
$$

Here the last sum counts actual ordered collisions. For one such
collision write $PQ=RS=m$ and set

$$
 g=\gcd(P,R),\qquad b=P/g,\qquad c=R/g.
$$

Then $\gcd(b,c)=1$ and $bQ=cS$. Coprimality gives $c\mid Q$ and
$b\mid S$. There is a unique positive integer $d$ with

$$
 P=gb,\qquad Q=cd,\qquad R=gc,\qquad S=bd,
 \qquad m=gbcd.
$$

This is an injection from the ordered collision pairs into positive
ordered quadruples of product $m$. It retains all repeated products
and requires no factorization oracle. Dropping the coprimality and box
restrictions gives, with $X=2N$,

$$
 \sum_m r_m^2
 \le\#\{(g,b,c,d)\in\mathbb Z_{>0}^4:gbcd\le X\}
 \le X\left(\sum_{j=1}^{X}\frac1j\right)^3
 \le X(1+\ln X)^3.
$$

The middle inequality sums $g,b,c$ and bounds the number of $d$ by
$X/(gbc)$; extending the three remaining ranges to $[1,X]$ only increases
the sum. This also proves the usual $d(m)^2\le d_4(m)$ comparison
directly from the actual collision map, rather than importing it as a
black-box divisor estimate.

Consequently

$$
 \mathbb E|Y-C_N(I)|^2\le2N(1+\ln(2N))^3,
 \qquad
 \mathrm{Var}(\Re Y)\le2N(1+\ln(2N))^3.
$$

The public integer $V_N=2N(n+2)^3$ is a convenient upper bound for both.
No average over inputs, primes or intervals is used.

The [actual gcd parameter construction, reconstruction and finite
cardinality injection](product-collision-parameters-formalization.md)
are Lean-checked. The rectangle construction, harmonic bound, Fourier
specialization, variance and work accounting remain ordinary proofs.

## 3. Precision, samples and verified readout are paid

If there are no nonempty pieces, return count zero immediately.
Otherwise, for each sampled $\tau$, evaluate the phase
$\tau(PQ-N)/M$ on every nonempty rectangle. Its constant target phase
is included in the quadratic query. Acquire each entry to absolute
error at most $1/(32B)$, where $B\le O(n)$ is the number of pieces.
Adding their real parts gives a real value $\widetilde Y$ with

$$
                   |\widetilde Y-\Re Y|\le1/32.
$$

All endpoints and rational phases have $O(n)$ bits. The requested guard
precision, signed summation and output bit lengths are polynomial in
$n$. Thus one complete sample costs $\mathrm{poly}(n)$ bit operations,
including the construction/evaluation of all $B$ entries. Uniform
$\tau\bmod M$ uses exactly $n+1$ random bits.

For a requested failure probability $0<\delta<1$, take

$$
                  s=\left\lceil64V_N/\delta\right\rceil
$$

independent samples. Chebyshev's inequality bounds the probability that
the exact real sample average differs from $C_N(I)$ by more than $1/8$
by $\delta$. On the complementary event the computed average is within
$5/32$ of that integer, so nearest-integer rounding recovers $C_N(I)$.
The approximation error is a pathwise bound; no independence between
numerical errors and samples is assumed. A rounded value outside
$\{0,1\}$ is treated as a failed pass. Counters, retained dyadic
approximations and the running sum have polynomial bit length, and every
sample and failed pass is charged. For general supplied $\delta$, the
counter and accumulator lengths also include $O(\log(1/\delta))$ bits.
One query costs $O(N\,\mathrm{poly}(n+\log(1/\delta))/\delta)$ bit operations.

For the semiprime promise the full interval is known to contain $p$.
Bisect it using at most $n$ of these counts, with $\delta=1/(4n)$ at
each call. The variance and error bounds hold conditionally for every
interval reached, so a union bound gives probability at least $3/4$
that the complete pass reaches $p$. Verify the final integer by exact
division. If verification or an earlier count check fails, restart from
the original interval with fresh coins. Each pass has a deterministic
$O(N\,\mathrm{poly}(n))$ work bound and success probability at least
$3/4$ for this fixed $N$. The resulting algorithm always returns a
verified factor, terminates almost surely, and has expected
$O(N\,\mathrm{poly}(n))$ bit work.

## 4. What improved, and what remains

For an original prefix of width $\Theta(\sqrt N)$, the
[uncontrolled sampler's real variance](fft-shared-product-readout.md)
is $\Omega(N^{3/2})$. The acquired $O(n)$-rectangle control replaces it
by the proved $O(N\log^3N)$ upper bound. This is an actual fixed-input
variance improvement with polynomial additional cost per sample.

It is essentially safe product-range screening expressed as an acquired
Fourier control. The resulting total work is not competitive with the
existing factoring bounds and is exponential in the input bit length.
A sharper control must improve the **joint** construction and residual
readout cost. Narrower regions, small symbolic descriptions, or an
independently known control mean do not suffice without that bound.
