# The remaining readout as one squared product defect

The [quadratic polygon constructor](gaussian-mask-quadratic-acquisition.md)
now acquires each supplied quadratic character entry. The following
positive Gaussian sum isolates the exact extra operation needed for a
factor-prefix count. It is a precise acquisition checkpoint, not a new
cost bound or a polynomial-time factoring theorem.

## 1. A constant-accuracy target

Let $N=pq$ for distinct odd primes $p<q$, let $n$ be its bit length,
$T=2^n>N$, and $\kappa=n+4$. Supply an integer interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$ and define

$$
 H_N(I)=\sum_{P\in I}\sum_{Q=1}^{T-1}
                    e^{-\pi\kappa(PQ-N)^2}.
$$

There is at most one exact product in this box, namely $(p,q)$ if $p\in I$.
Write $C_N(I)=[p\in I]$. Every other squared defect is a positive integer,
and there are fewer than $T^2$ terms. Therefore

$$
 0\le H_N(I)-C_N(I)
 <T^2e^{-\pi(n+4)}<\frac1{16}.
$$

The last inequality follows from $2\log 2<\pi$. An approximation to
$H_N(I)$ with absolute error at most $1/8$ is consequently within
$3/16$ of $C_N(I)$; rounding to the nearest integer recovers the count.
There is no modular alias, complex cancellation, or exponentially fine
requested output accuracy in this interface.

Bisection of $[2,\lfloor\sqrt N\rfloor]$ uses $O(n)$ such interval counts
and ends at the smaller factor. Exact division verifies the result.
Even inputs and perfect squares have the usual elementary preprocessing.
Thus a uniform polynomial bound for these actual acquisitions would
complete this route. Polynomial mean work for the complete visited query
family is sufficient as well, with correctness or verified-success
probabilities and every failure charged. No such bound is proved here.

## 2. The exact family beyond the acquired Gaussian evaluator

Apply the rational interval-mask construction separately to $I$ and
$[1,T-1]$, with one-dimensional total absolute errors at most
$\delta=1/(256T)$. If their approximants are $g_I,g_Q$, the product-mask
error on all of $\mathbb Z^2$ is at most

$$
 \delta\bigl(|I|+T-1+\delta\bigr)<\frac1{128}.
$$

Multiplication by $e^{-\pi\kappa(PQ-N)^2}\le1$ preserves this error.
Expanding the two masks gives polynomially many explicitly constructed
terms of the form

$$
 \sum_{(P,Q)\in\mathbb Z^2}
 W_\nu(P,Q)
 \exp\left[-\pi\left(
    \gamma_\nu(P-\mu_\nu)^2+
    \eta_\nu(Q-\xi_\nu)^2+
    \kappa(PQ-N)^2\right)\right].
$$

Here $W_\nu$ is a rational polynomial of degree at most two;
$\gamma_\nu,\eta_\nu$ are positive rationals; and all coefficients,
shifts, widths, list lengths and their bit bounds are acquired in
$\mathrm{poly}(n)$ work. The separate coordinate quadratic form is
positive definite, and the additional squared defect is nonnegative,
so every term is absolutely summable. Signed coefficients from the mask
are retained in $W_\nu$.

If there are $A$ terms, acquiring each to absolute error $1/(64A)$ would
make the total error, including the mask, smaller than $1/8$. The
requested precision has only $O(\log(A+1))$ bits, but the coefficient
sizes must still be included in the evaluator's working precision.
Only this produced family is needed; a theorem for arbitrary quartic
phases or arbitrary dimension would be stronger than necessary.

Without the last square, the existing rational Gaussian theorem acquires
every term in polynomial bit work. With it, the real exponent has degree
four. Positive definiteness of its quadratic part proves convergence;
it does not turn the exponent into a quadratic theta sum.

One concrete construction that would close this remaining operation is
a public compression of the produced terms into polynomially many
acquired quadratic-Gaussian terms, with a proved total lattice error and
paid coefficient/list bounds. An exact shared contraction with a proved
total-work bound could serve instead. Neither construction is currently
established. Their cost bound may contain the entire remaining difficulty.

## 3. What Gaussian Fourier inversion does and does not acquire

For real $u$ the normalized Gaussian transform gives

$$
 e^{-\pi\kappa u^2}
 =\kappa^{-1/2}\int_{\mathbb R}
       e^{-\pi t^2/\kappa}e^{2\pi itu}\,dt.
$$

Consequently, with the actual bounded entry

$$
 K_I(t)=\sum_{P\in I}\sum_{Q=1}^{T-1}e^{2\pi itPQ},
$$

the positive target satisfies

$$
 H_N(I)=\kappa^{-1/2}\int_{\mathbb R}
       e^{-\pi t^2/\kappa}e^{-2\pi itN}K_I(t)\,dt.
$$

Every supplied rational-$t$ entry $K_I(t)$ is acquired by the quadratic
polygon theorem, with all rational input and requested precision paid.
The finite sum justifies the displayed exchange with the integral.

The factor $e^{-2\pi itN}K_I(t)$ is periodic with period one. Periodizing
the Gaussian gives the exact weight

$$
 w_\kappa(t)=\kappa^{-1/2}\sum_{j\in\mathbb Z}
                       e^{-\pi(t+j)^2/\kappa}
             =\sum_{r\in\mathbb Z}e^{-\pi\kappa r^2}e^{2\pi irt},
$$

and hence

$$
 H_N(I)=\int_0^1w_\kappa(t)e^{-2\pi itN}K_I(t)\,dt,
 \qquad
 \sup_t|w_\kappa(t)-1|
 \le\frac{2e^{-\pi\kappa}}{1-e^{-3\pi\kappa}}.
$$

Thus this integral is the original target Fourier projection with an
explicit, almost constant weight. A short integration interval and a
polynomial entry evaluator do not supply a polynomial quadrature size:
the retained frequencies are the integers $PQ-N$, whose numerical
magnitudes can be exponential in $n$.

The next proof must acquire this shared integral or the squared-defect
Gaussian contraction with its complete error and work bound. The new
polygon theorem prices its quadratic components; this note identifies
the additional operation and its exact rounding contract, without
treating that operation as an available oracle.
