# FFT sharing and the retained product coefficient

Theta reduction uses Fourier identities, and FFT sharing is a legitimate
construction to investigate. The exact formulas below identify what the
butterflies must retain. They do not establish a new factoring cost bound.

The [checked finite core](fourier-alias-refinement-formalization.md)
derives the integer alias partition and the actual weighted odd-frequency
packet. Normalization, random-shift variance and acquisition costs below
remain ordinary proofs.

## 1. Theta charts and the actual finite transform

A theta chart is an integral symplectic change of period matrix and
argument. Its generators include lattice basis changes, phase changes,
and Poisson summation, which is a Fourier transformation of a Gaussian.
The [acquired theta evaluator](rational-gaussian-theta-acquisition.md)
pays these transformations for each supplied rational quadratic query.
This is different from acquiring every frequency in the finite transform
that extracts a multiplication coefficient. A chart can use Fourier
duality without computing that finite transform.

Let $N=pq$ be a distinct odd semiprime, $n$ its bit length, and
$T=2^n>N$. Supply an integer interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$. Empty $I$ has count zero; otherwise
put $U=\max I$, $h=\lceil\log_2 U\rceil$, $J=n+h$, and
$M=T2^h=2^J$. Let $I_o=\{P\in I:P\text{ odd}\}$ and $a=|I_o|$.
Define $e(t)=\exp(2\pi it)$ and

$$
 K(t)=\sum_{P\in I_o}\sum_{0\le Q<T}e(tPQ),\qquad
 F(t)=e(-Nt)K(t)=\sum_{0\le m<M}a_m e((m-N)t).
$$

Here $a_m$ is the actual number of pairs with product $m$. Since
$M>\max\{N,U(T-1)\}$, there is no product alias, and
$C=a_N=[p\in I]\in\{0,1\}$. Adding $Q=0$ preserves
this coefficient; it does not preserve a positive squared-defect sum
pointwise. Each supplied rational-frequency $K(t)$ is acquired to
absolute error $2^{-b}$ in polynomial bit work by the
[quadratic polygon constructor](gaussian-mask-quadratic-acquisition.md).

The exact finite Fourier readout is

$$
 C=\frac1M\sum_{r=0}^{M-1}F(r/M).
$$

An ordinary dense FFT would share arithmetic across this grid, but the
grid still has $M=T2^h$ entries. Pointwise acquisition alone does not
acquire this sum in polynomial work.

## 2. The exact radix-two recursion and its first unknown packet

For $0\le j\le J$, define the actual shifted grid average

$$
 U_j(t)=2^{-j}\sum_{r=0}^{2^j-1}F(t+r/2^j)
       =\sum_{2^j\mid m-N}a_m e((m-N)t).
$$

Splitting the finer grid into its even and odd points gives

$$
 U_{j+1}(t)=\frac{U_j(t)+U_j(t+2^{-(j+1)})}{2},
 \qquad U_0(t)=F(t),\qquad U_J(t)=C.
$$

The target phase is retained in both children. At the distinguished
origin, put $C_j=U_j(0)$ and $D_j=U_j(2^{-(j+1)})$. Thus

$$
 C_{j+1}=\frac{C_j+D_j}{2},\qquad D_j=2C_{j+1}-C_j.
$$

For $j\le n$, every odd $P$ is a unit modulo $2^j$, and the $Q$ interval
contains $T/2^j$ complete residue systems. Consequently

$$
 C_j=aT/2^j,\qquad D_j=0\quad(0\le j<n).
$$

These are acquired packet values. They do not say that the shifted
functions $U_j(t)$ are known, constant, or zero for arbitrary $t$.

The first remaining packet has a concrete arithmetic form. For each
$P\in I_o$, let

$$
 q_0(P)=[NP^{-1}]_T,\qquad b(P)=\frac{Pq_0(P)-N}{T}.
$$

Both are public integer functions, with $0\le b(P)<P$. The complete
$Q$-sum at level $n$ leaves exactly this representative, so

$$
 U_n(t)=\sum_{P\in I_o}e(Tb(P)t),\qquad
 D_n=\sum_{P\in I_o}(-1)^{b(P)},\qquad
 C_{n+r}=\#\{P\in I_o:2^r\mid b(P)\}.
$$

Only $h$ further refinements are needed: because $b(P)<P\le U\le2^h$,
the condition $2^h\mid b(P)$ is exactly $b(P)=0$. These refinements
retain correlated bits of an actual inverse quotient. The
[primitive packet derivation](shared-theta-packet-readout.md)
gives the equivalent inverse-window filtration. Its short list of
packet labels is not an acquired list of packet values.

## 3. A random shift: exact mean and alias variance

Let $S=2^s\mid M$ and $R=M/S$. Choose $\tau$ uniformly modulo $R$ and
evaluate the $S$-point shifted grid

$$
 Z_S(\tau)=U_s(\tau/M)
 =\frac1S\sum_{r=0}^{S-1}F\left(\frac{\tau}{M}+\frac rS\right).
$$

Set $b_r=a_{[N+Sr]_M}$ for $r\bmod R$. Then

$$
 Z_S(\tau)=\sum_{r\bmod R}b_r e(r\tau/R),\qquad
 \mathbb E Z_S=C,\qquad
 \mathbb E|Z_S-C|^2=\sum_{r\ne0}b_r^2.
$$

These identities follow from finite character orthogonality. In
particular, a random shift makes the grid unbiased; it does not remove
the other coefficients congruent to the target modulo $S$.
For the real estimator the exact variance is

$$
 \mathrm{Var}(\Re Z_S)=\frac14\sum_{r\ne0}(b_r+b_{-r})^2
 \ \ge\ \frac12\sum_{r\ne0}b_r^2.
$$

All $b_r$ are nonnegative integers. For this actual input box and
$S\le T$, the complete-period count is $\sum_r b_r=aT/S$. Hence

$$
 \mathbb E|Z_S-C|^2\ge aT/S-C,\qquad
 \mathrm{Var}(\Re Z_S)\ge\frac12(aT/S-C).
$$

With separately acquired entries, one sample costs $S\,\mathrm{poly}(n+b)$
bit operations, including phases and averaging. Thus its entry count
times complex variance is at least $aT-SC$. The real version loses only
the displayed factor two. This is an exact variance certificate for
this estimator, not a lower bound on every method's success probability,
sample count, or runtime. Correlated controls and a genuinely shared
grid algorithm are outside that assertion. The earlier
[importance analysis](fourier-readout-acquisition.md) additionally treats
specified importance laws and polynomial dyadic coset batches.

## 4. The next FFT construction to test

If $I_o$ is nonempty, even one fixed row $P$ supplies $T$ distinct product
indices, so this coefficient vector is not sparse in the input bit
length. Its target coefficient is at most one and need not be heavy
relative to the total Fourier energy. Sparse recovery guarantees that
require a sparse spectrum or a heavy target therefore do not apply from
the semiprime promise alone. This does not exclude a different sparse
representation after an acquired arithmetic control.

The useful next construction is a public representation of the reached
functions $U_j$, or of their target-conditioned evaluations, that is
closed under the displayed correlated average. Its construction must
bound the total acquired states, entry work, coefficient precision and
retained storage across all visited shifts. The recursion has depth
$J=n+h=O(n)$, but that fact alone supplies no bound on its width. At the first
unresolved merge it must acquire the signed quotient-bit sum $D_n$, or
avoid acquiring it by a proved cancellation that preserves the final
coefficient. An independently chosen small approximation to each child
does not by itself preserve their cancellation.

This makes shared butterflies a concrete candidate, rather than ruling
FFT ideas out. A new checkpoint must prove a smaller joint readout cost
or a useful paid progress law. Polynomial total expected work for every
fixed semiprime remains the required endpoint; no such closure or
progress theorem is established here.
