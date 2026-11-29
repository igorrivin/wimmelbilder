# What the Fourier readout still has to acquire

[Bounded bilinear acquisition](bounded-bilinear-character-acquisition.md)
now supplies each requested character entry in polynomial bit work to
any supplied absolute precision. This note identifies an arithmetic
requirement on the remaining readout. For natural factor-prefix boxes,
even the best single-frequency importance distribution has
superpolynomial variance for the unmodified integrand, and this remains
true after removing all polynomially small factor rows. The proof uses
the actual product coefficients, not a generic second-moment example.
It does not give a factoring-time lower bound.

## 1. The actual box and exact importance normalization

Let $N=pq$ with distinct odd primes $p<q$, let $n$ be its bit length,
and set

$$
 T=2^n>N,\qquad M=T^2-1,\qquad
 U=\left\lfloor\frac{\sqrt N}{2}\right\rfloor.
$$

For a nonnegative integer cutoff $H<U$, retain the rectangle

$$
 \mathcal B_H=\{(P,Q):H<P\le U,\ H<Q<T\},\qquad
 K_H(\tau)=\sum_{(P,Q)\in\mathcal B_H}\chi_M(\tau PQ).
$$

The choice $H=0$ is the positive-input rectangle. Taking $H\ge1$
removes the two trivial-factor rows; larger $H$ also removes every row
or column with a factor at most $H$. These subtractions are concrete:
the retained set is still one rectangle, so its pointwise entry has the
same acquired constructor. Adding the zero-input rows to the original
rectangle does not affect the nonzero coefficients used below.

Write $a_s$ for the number of retained pairs with product $s$, extending
it by zero to all residues $0\le s<M$. There is no aliasing because
$PQ\le U(T-1)<M$. Thus

$$
 K_H(\tau)=\sum_{s=0}^{M-1}a_s\chi_M(s\tau),\qquad
 C_H=a_N=\frac1M\sum_{\tau\bmod M}\chi_M(-N\tau)K_H(\tau).
$$

Here $C_0\le2$, and $C_H\le1$ for $H\ge1$: the only possible
nontrivial first factor below $\sqrt N$ is $p$. Work with the real
integrand

$$
 X_\tau=\mathop{\mathrm{Re}}\bigl(\chi_M(-N\tau)K_H(\tau)\bigr),
 \qquad \frac1M\sum_\tau X_\tau=C_H.
$$

Let $q_\tau>0$ be any probability distribution on the $M$ frequencies.
Sampling $\tau$ from it gives the usual importance estimator
$Y=X_\tau/(Mq_\tau)$. Exactly,

$$
 \mathbb E_qY=C_H,\qquad
 \mathbb E_qY^2=\frac1{M^2}\sum_\tau\frac{X_\tau^2}{q_\tau}
 \ge\left(\frac1M\sum_\tau|X_\tau|\right)^2,
$$

and therefore

$$
 \mathrm{Var}_q(Y)\ge
 \left(\frac1M\sum_\tau|X_\tau|\right)^2-C_H^2.
$$

The inequality is Cauchy–Schwarz applied to
$|X_\tau|/\sqrt{q_\tau}$ and $\sqrt{q_\tau}$.
It is sharp: probabilities proportional to $|X_\tau|$ attain the
second-moment bound on its nonzero support. Zero-probability frequencies
may be omitted only where $X_\tau=0$. This mathematical optimum does
not assert that its normalization or sampling law has been acquired.

The actual normalized sample, its first and second moments, finite
Cauchy inequality and centered variance identity are checked in
[`FourierImportance.lean`](../formalization/Wimmelbilder/FourierImportance.lean).
Its [scope note](fourier-importance-formalization.md) separates that
finite ordered-field core from the Fourier and arithmetic arguments below.

## 2. A non-target coefficient that survives small-row removal

Fix any integer-valued cutoff $H=H(n)$ bounded by a fixed polynomial
in $n$. For every sufficiently large $n$, there is a squarefree
$m\le U$, different from $N$, whose prime factors all exceed $H$ and
whose number of prime factors is $k=\Omega(\sqrt n)$.

Here is an explicit existence proof using Bertrand's postulate. Put
$h=\max\{2,H+1\}$ and $k=\lfloor\sqrt n/4\rfloor$. For
$j=0,\ldots,k-1$, choose a prime

$$
                   2^jh<\ell_j<2^{j+1}h,
 \qquad m=\prod_{j=0}^{k-1}\ell_j.
$$

The intervals are disjoint, and all these primes are odd and exceed
$H$. Moreover

$$
 \log_2m<k\log_2h+\frac{k(k+1)}2.
$$

Since $\log h=O(\log n)$, the right side is less than $n/4$ for
all sufficiently large $n$. Meanwhile $\log_2U\ge n/2-3$ once
$n$ is large enough. Thus $m\le U$. This is a coefficient witness;
no prime-search procedure is being included in, or supplied to, the
entry algorithm.

All $2^k$ divisors of $m$ and their complementary divisors are at most
$m\le U<T$. When $H\ge1$, exactly the two pairs involving a factor
one are removed: every other factor exceeds $H$. Consequently

$$
             a_m=2^k-2\quad(H\ge1),\qquad a_m=2^k\quad(H=0).
$$

This witness is not the queried semiprime coefficient. Its large
multiplicity is compatible with $C_H\in\{0,1\}$ for $H\ge1$;
the unmodified case has $C_0\le2$.

For a real frequency function define
$\widehat X(d)=M^{-1}\sum_\tau X_\tau\chi_M(-d\tau)$.
At $d=m-N$, character orthogonality gives the actual coefficient

$$
 \widehat X(m-N)=\frac{a_m+a_{2N-m}}2\ge\frac{a_m}2.
$$

Both indices are ordinary indices here: $m<N$ and $0<2N-m<M$.
The coefficients are nonnegative, so the reflected term cannot cancel
the witness. The triangle inequality now yields

$$
 \frac1M\sum_\tau|X_\tau|\ge|\widehat X(m-N)|\ge\frac{a_m}2.
$$

In particular, for every importance distribution and $H\ge1$,

$$
 \mathbb E_qY^2\ge\frac{(2^k-2)^2}{4},\qquad
 \mathrm{Var}_q(Y)\ge\frac{(2^k-2)^2}{4}-1.
$$

For $H=0$, use $a_m=2^k$ and subtract at most four in the variance
bound. These quantities grow as $2^{\Omega(\sqrt n)}$, faster than
every polynomial in $n$. The conclusion applies to the real integrand,
not merely to irrelevant imaginary fluctuations.

The conclusion survives the acquired finite precision. If
$\sup_\tau|\widetilde X_\tau-X_\tau|\le\varepsilon\le1$, each
Fourier coefficient changes by at most $\varepsilon$, and the uniform
mean changes by at most $\varepsilon$. The importance estimator for
$\widetilde X$ therefore has variance at least

$$
 \max\{a_m/2-\varepsilon,0\}^2-(C_H+\varepsilon)^2.
$$

It is unbiased for the approximate mean, not necessarily for $C_H$.
This uniform-error observation makes no assertion about arbitrary
adaptive bias.

## 3. The witness also fits broad odd factor boxes

The prefix proof alone does not cover a different retained rectangle.
In particular, entire rectangular strips, even of exponential width,
can now be subtracted with the acquired entry constructor. The following
separate construction treats a remaining broad factor box directly.

Let $A,B\ge1$ be integers and choose a modulus $M>\max\{4AB,N\}$. Retain only
odd integers $P\in[A,2A)$ and $Q\in[B,2B)$; this is still an
acquired affine bilinear rectangle after writing each odd coordinate
as twice an integer plus one. Define $K,X,C$ for this rectangle as in
Section 1; its raw semiprime coefficient satisfies $C\le4$.
Choose an odd squarefree integer
$m_0\le\min(A,B)/64$ with $k\ge3$ distinct prime factors. Partition
its $2^k$ divisors into multiplicative bins with ratio $9/8$.
One bin $[a,9a/8)$ contains at least $2^k/J$ of them, where
$J=O(1+\log m_0)$ and $1\le a\le m_0$.

Let $L$ and $K$ be the least odd integers at least
$5A/(4a)$ and $5Ba/(4m_0)$, respectively. Their rounding increments
are less than two. For each divisor $d$ in that bin put

$$
                    P=Ld,\qquad Q=K m_0/d.
$$

All pairs are odd, have distinct first coordinates, and have the same
product $m=LKm_0$. The actual bounds are

$$
 \frac{5A}{4}\le P<\frac{45A}{32}+\frac{9a}{4}
       \le\frac{369A}{256}<2A,
 \qquad
 \frac{10B}{9}<Q<\frac{5B}{4}+\frac{2m_0}{a}
       \le\frac{41B}{32}<2B.
$$

Thus $a_m\ge2^k/J$ in this box. The product has at least $k$ distinct
prime factors, so $m\ne N$. All products are below $M$, and the real
Fourier coefficient at $m-N$ is again
$(a_m+a_{[2N-m]_M})/2\ge a_m/2$.

For ordinary factor-bitlength boxes with $1\le A,B\le N$ and
$\min(A,B)\ge2^{\eta n}$ for a fixed $\eta>0$, the same Bertrand
construction supplies such $m_0$ with $k=\Omega(\sqrt n)$.
Consequently the L1 and importance-variance bounds remain
superpolynomial, even on these balanced odd boxes. This is not a
statement about arbitrarily short intervals, a separately imposed
coprimality filter, or every union or difference of rectangles.

There is also a limited batch extension. Take a power-of-two modulus
$M>\max\{4AB,N\}$ and a power of two $S\ge2$ dividing $M$, with
$S$ bounded by a fixed polynomial in $n$. Choose instead
$m_0\le\min(A,B)/(100S)$ and keep the same odd $K$. Choose $L$
to be the least integer at least $5A/(4a)$ in the residue class

$$
                    L\equiv N(Km_0)^{-1}\pmod S.
$$

The class is odd, the rounding increment is less than $S$, and
$Sa\le A/100$ preserves the displayed box bounds. Now $m=LKm_0$
also satisfies $m\equiv N\pmod S$. The exact batch

$$
             \overline X(\tau)=\frac1S\sum_{r=0}^{S-1}
                              X(\tau+rM/S)
$$

retains precisely the Fourier coefficients whose displacement from
$N$ is divisible by $S$. The constructed witness survives. On the
remaining frequency group of size $M/S$, its real coefficient is still
at least $a_m/2$. Writing $R=M/S$, the importance sample on that
group is $\overline X(\tau)/(Rq_\tau)$, so the same lower bound applies. Every
batch is approximated to supplied absolute precision using $S$ paid
entries; this extension concerns only
these polynomial-size dyadic coset batches, not arbitrary correlations.

## 4. What a useful control variate must change

This rules out a polynomial variance bound for the stated unbiased
single-frequency importance estimator, including the best distribution.
It does not lower-bound all estimators' runtime or their probability of
success. Large variance alone does not control rare tails, and the
argument does not cover arbitrary biased or nonlinear statistics,
correlated collections of frequencies, or stronger arithmetic controls.

There is a precise condition on such a control. Suppose an acquired
real function $V_\tau$ has an acquired uniform mean $\mu$. The
controlled estimator is $\mu+(X_\tau-V_\tau)/(Mq_\tau)$.
For every frequency $d$ its variance satisfies

$$
 \mathrm{Var}\ge
       |\widehat X(d)-\widehat V(d)|^2-(C_H-\mu)^2.
$$

Thus, if both the residual mean and the desired variance are bounded
by polynomials, the control must match
$\widehat X(m-N)=(a_m+a_{2N-m})/2$ to polynomial additive error.
In particular this applies to a zero-mean control. Removing just the
zero-input term and all polynomially small rows does not do that.
For an unrestricted, very large control mean the displayed inequality
must be used as written; no exclusion of that case is inferred.

The useful next construction therefore needs an arithmetically
integrable control: its pointwise values, its mean, and any sampling
normalization must all be acquired with the original prefix retained.
Replacing the integrand by its newly acquired pointwise approximation
does not acquire that approximation's mean.

## 5. Exact reciprocal tracing identifies the remaining count

For any $M\ge2$, define the periodic function

$$
 F_M(s)=\frac1M\sum_{t=1}^{M-1}
          \frac{\chi_M(-st)}{1-\chi_M(t)}.
$$

Pairing $t$ with $-t$ gives $F_M(0)=(M-1)/(2M)$; for even $M$
the unpaired midpoint contributes $1/2$ before normalization.
For $1\le s<M$, subtraction cancels the denominator and gives

$$
 F_M(s)-F_M(s-1)=\frac1M\sum_{t=1}^{M-1}\chi_M(-st)=-\frac1M.
$$

Hence, with $[s]_M$ the representative in $[0,M)$,

$$
                    F_M(s)=\frac{M-1-2[s]_M}{2M}.
$$

If $P$ is a unit modulo $M$, $0<T<M$, and
$s=[NP^{-1}]_M$, reindexing the nonzero frequencies in the actual
geometric sum gives

$$
 \frac1M\sum_{\tau\bmod M}\chi_M(-N\tau)
       \sum_{Q=0}^{T-1}\chi_M(PQ\tau)
 =\frac TM+F_M(s)-F_M(s-T)=[s<T].
$$

The $T/M$ term is the zero frequency and cannot be dropped. The exact
trace removes the reciprocal denominator, but its sum over an interval
of $P$ is a sharp modular-inverse interval count, not a completed
counting algorithm.

There is a direct dyadic version. Keep $T=2^n>N$ but choose
$M=T^2=2^{2n}$. For odd $N$, even $P$ contribute zero and every odd
$P$ is a unit. Since $P,Q<T$ implies $PQ<M$, for any
$I\subseteq[1,T)$ the exact raw all-divisor count is

$$
 C_N(I)=\#\{P\in I:P\text{ odd},\ [NP^{-1}]_{2^{2n}}<T\}.
$$

This is the existing [no-wrap inverse-interval
problem](inverse-interval-parity-path.md#1-no-wrap-identifies-the-arithmetic-boundary),
with both box bounds equal to $T$. The upper $n$ inverse bits must all
vanish. Pointwise inversion is paid polynomial work; summing that
membership condition over the original prefix remains unacquired.
Thus neither exact reciprocal tracing nor the new pointwise entry
algorithm has yet supplied the integrable control or final coefficient.
