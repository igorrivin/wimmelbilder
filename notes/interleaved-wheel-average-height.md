# A source-averaged height bound for the interleaved wheel

The actual independent conic source gives a smaller acquired height
bound for the active-prime wheel. The argument uses its elementary
point-mass bound, not uniform public squares or a uniform terminal
multiplier. A public height gate retains at least half of the batches
that pass the original cross-image gates. The resulting source has
coefficient bit lengths

$$
                  O\bigl(k^2n+k^6\log(n+k)\bigr)
$$

and complete expected cost polynomial in $n,k$. It preserves all
$2k$ independent conditional private-root fibers. This is a source
construction and height improvement, with no field-admission estimate.

The starting law and integral certificate are those of the
[interleaved repaired source](interleaved-gcd-repair-source.md).
The [prime-support budget](interleaved-prime-support-budget.md)
supplies the exact forbidden-residue interpretation of $\nu_q$.
The finite collision count in that interpretation is
[Lean-checked](prime-support-collisions-formalization.md); the source
averaging, rejection procedure and costs below remain ordinary proofs.

## 1. Fixed public budgets and the actual source law

Let $N=pq$ be a product of distinct odd primes, $n$ its binary
length, and $k\ge2$. Define the following integers before drawing
the source batch:

$$
 m=k(k-1),\qquad T=\binom m2,\qquad
 \ell=\mathrm{bitlength}(32Nk^3),\qquad
 \overline L=1+T\ell,\qquad
 \overline B=8\overline L,\qquad
 J=\mathrm{bitlength}(\overline B).
$$

Trial divide through $\max\{16k^2+5,\overline B\}$, returning
a proper factor if one is found. This costs polynomial work in
$n,k$. On the remaining branch both factors exceed $\overline B$,
so

$$
                             N>\overline B^2.
$$

Draw the independent accepted conic pairs and publish their square
values $r_i$ as in the repaired source. Before the cross-image
gates, each $r_i$ is uniform on the CRT product $S_p\times S_q$,
where

$$
 S_p=\{r:r,r+1\text{ are nonzero squares modulo }p\},
              \qquad |S_p|\ge(p-5)/4.
$$

The first cutoff gives $p,q>69$. In particular
$|S_p|>3p/16$ and $|S_q|>3q/16$, whence the set
$S_N$ of canonical public values has

$$
                         |S_N|>N/32.
$$

Thus every canonical integer value of one raw public coordinate has
probability at most $32/N$. The coordinates are independent at this
stage. The actual gates require $r_j-r_i+1$ to be a unit for
$i\ne j$; their joint acceptance probability is at least $1/2$.
Consequently any event on a raw batch has probability at most twice
its raw probability after conditioning on these gates. These facts
do not assert uniformity on all quadratic residues.

Use the unscaled compact ruler

$$
 w_i=\widetilde r_i+4N[i+(2k+1)i^2],\qquad
 h_{ij}=w_j-w_i\quad(i\ne j).
$$

Its $m$ ordered slopes are distinct, with $w_k<16Nk^3$.
Their positive difference product

$$
                  \Delta=\prod_{\{h,h'\}}|h-h'|
$$

satisfies $|h-h'|<32Nk^3$ and hence
$L=\mathrm{bitlength}(\Delta)\le\overline L$. Also $L\ge2$:
already the pair of opposite nonzero slopes has difference greater
than two. There is no factorization of $\Delta$ in the algorithm.

## 2. The actual collision estimate

Fix an odd prime $\rho$. For two distinct ordered slope labels,
the congruence

$$
                        h_{ij}=h_{uv}\pmod\rho
$$

is a nonzero integer linear form in the canonical values
$\widetilde r_1,\ldots,\widetilde r_k$, plus a known constant.
Its nonzero coefficients are among $1,-1,2,-2$. The coefficient
vector could be zero only if the two ordered labels were equal.
Since $\rho$ is odd, at least one coefficient is invertible
modulo $\rho$.

Condition on all raw coordinates except one with such a coefficient.
Among the integers from $1$ to $N-1$, the resulting one-residue
condition has at most $N/\rho+1$ representatives. The point-mass
bound therefore gives raw probability at most
$32(1/\rho+1/N)$. Conditioning on the actual cross-image gates
gives

$$
 \Pr(h_{ij}=h_{uv}\pmod\rho\mid\text{cross gates})
                  \le64\left(\frac1\rho+\frac1N\right).
$$

Write $\nu_\rho$ for the number of unit slope residues that occur
at least twice. If $\nu_\rho>0$, at least one of the $T$
unordered pairs of slope labels collides. A union bound proves

$$
 \Pr(\nu_\rho>0\mid\text{cross gates})
       \le\min\left\{1,64T\left(\frac1\rho+\frac1N\right)\right\}.
$$

The estimate permits repeated public values $r_i$. It uses the
independence before the cross gates and the stated acceptance bound;
it does not treat the gated coordinates as independent. The prime
$2$ will be charged separately by at most one bit.

## 3. A fixed active-prime wheel returns on every batch

This is the actual [finite wheel sampler](interleaved-wheel-multiplier.md),
with its probability estimate recalled here to specify the complete source.

For the acquired batch, put

$$
 b=\lfloor\log_2L\rfloor,\qquad
 B=\left\lceil\frac{8L}{b}\right\rceil,\qquad H=8L,
 \qquad C_0=\prod_{\substack{\rho\le B\text{ prime}\\
                                      \nu_\rho>0}}\rho.
$$

Here $b\ge1$ and $B\le8L\le\overline B$. The prime
list and the actual residue histograms are acquired in polynomial
work in their numerical bounds. All primes in $C_0$ are coprime
to $N$ by the deterministic preprocessing. Let $z$ be the least
positive inverse of $C_0$ modulo $N$.

Keep $C_0$ fixed. Draw a fresh uniform integer $t\in[0,H]$,
form $a=C_0(z+Nt)$, and test every actual edge gcd. Repeat this
draw until the edges are pairwise coprime. No failed gcd is multiplied
into $C_0$. A prime at most $B$ cannot cause a failure: either
$\nu_\rho=0$, or it divides $C_0$ and every edge is one
modulo that prime.

For a remaining prime, the finite-interval residue count bounds its
failure probability by $\nu_\rho(1/\rho+1/(H+1))$. The
actual collision-pair charging identity gives

$$
                      \sum_\rho\nu_\rho\log_2\rho
                             \le\log_2\Delta<L.
$$

With $q=\lfloor\log_2(B+1)\rfloor$, the total failure
probability is therefore at most

$$
                  \frac{L}{(B+1)q}+\frac{L}{(H+1)q}<\frac38.
$$

For completeness, $q\ge b/2$: since $L\ge2^b$,
$B\ge8\cdot2^b/b\ge2^{\lceil b/2\rceil}$, using
$b\le8\cdot2^{\lfloor b/2\rfloor}$ for integers $b\ge1$.
The latter inequality follows from the cases $b=1,2$ and induction
in steps of two.
Thus the first term is at most $1/4$. For the second, use
$q\ge1$ and $H=8L$ to obtain a bound strictly below $1/8$.
These are conditional bounds for every supplied batch. No modulus
$\Delta$ is sampled, and none of its unknown prime factors is
computed.

The mean number of multiplier tests is at most $8/5$. Every batch
returns almost surely. In particular the retry operation does not
reweight the distribution of the supplied batch. Conditional on the
batch, the accepted $t$ is uniform on the actual successful subset
of $\{0,\ldots,H\}$. The resulting positive $a\equiv1\pmod N$
has the actual edge-coprimality certificate, so the existing CRT and
integral block construction apply.

## 4. Source-averaged wheel weight and a public height gate

Although $B$ depends on the batch, it is always at most the fixed
$\overline B$. The collision estimate gives

$$
 \mathbb E[\log_2 C_0\mid\text{cross gates}]
 \le1+64T\left[
       \sum_{\rho\le\overline B}\frac{\log_2\rho}{\rho}
          +\frac1N\sum_{\rho\le\overline B}\log_2\rho
                              \right].
$$

Without the extra preprocessing, this displayed bound remains valid
with its explicit $\overline B/N$ term; it must not simply be
discarded for arbitrary $k,N$. Here it can be absorbed by the
actual deterministic preprocessing in Section 1.

The elementary binomial-coefficient estimate gives
$\vartheta(x)=\sum_{\rho\le x}\log_2\rho\le4x$ for
$x\ge2$. Splitting the prime reciprocal sum into the intervals
$(2^{j-1},2^j]$, $1\le j\le J$, gives at most eight per
interval. Hence

$$
 \sum_{\rho\le\overline B}\frac{\log_2\rho}{\rho}\le8J,
       \qquad \vartheta(\overline B)\le4\overline B.
$$

Since $N>\overline B^2$, the acquired integer

$$
                            W=1+512T(J+1)
$$

is a valid upper bound for the preceding expectation. In particular
$W=O(k^4\log(n+k))$. Compute $C_0$ and retain the public batch
only when

$$
                               C_0\le2^{2W}.
$$

Markov's inequality gives acceptance at least $1/2$ among the
batches that passed the original cross gates. This is an exact
integer gate with a polynomial-size threshold. Rejecting a failed
batch and drawing a fresh one costs at most two gated batches in
expectation; including the original cross gates gives a constant
mean number of raw accepted-conic batches. Every rejected batch and
its histogram computations are charged.

The multiplier sampler of Section 3 now returns on every retained
batch, without further batch rejection. Its output satisfies

$$
 \log_2 a<2W+n+\log_2(8\overline L+1).
$$

The $O(k^2)$ edge factors in the CRT modulus then give

$$
 \mathrm{bitlength}(A_i),\ \mathrm{bitlength}(B_i)
  =O\bigl(k^2(n+W+\log\overline L+\log k)\bigr)
  =O\bigl(k^2n+k^6\log(n+k)\bigr).
$$

All prime enumeration, residue counts, gcd tests, bounded-integer
draws, CRT steps and integer certificate construction have complete
expected cost polynomial in $n,k$. The preliminary cutoff
$\overline B=O(k^4(n+\log k))$ is numerical and its full cost
is included. The improved output height does not assert a smaller
bound on all intermediate certificate work.

## 5. Private fibers and the remaining arithmetic target

The wheel, height gate, multiplier retries, and CRT choices depend
only on public squared data and independent public coins. Conditional
on their full transcript, the original $2k$ private roots remain
independent uniform members of their four-root fibers. If early gcds
already give a factor, the procedure returns it. Reusing an accepted
batch does not create fresh roots after a root-dependent readout.

The theorem provides an actual source with constant mean retries and
a uniformly smaller coefficient-height cap. It does not supply a
positive rate for the canonical square-product event, another useful
completion pattern, or a generated-unit-rank condition. In particular
it does not reopen the separately excluded complementary nonnegative
family or prove a new factoring exponent.
