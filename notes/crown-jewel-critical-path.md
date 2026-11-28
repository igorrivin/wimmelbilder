# Critical path to unconditional classical semiprime factoring

The goal is one public classical algorithm that, for **every fixed semiprime**
$N$, returns a verified proper divisor almost surely with expected bit work
at most $C\,\mathrm{bitlength}(N)^k$, for constants $C,k$ independent of $N$.
Only internal randomness is averaged. This theorem has **not** been proved.
The open construction below is a proof obligation, not an assumption under
which we declare the goal achieved.

## 1. Proved reduction to a public scalar request

Parity and exact-square tests settle even semiprimes and prime squares.
For distinct odd primes $N=pq$, $p<q$, put $n=\mathrm{bitlength}(N)$ and
$S=\lfloor\sqrt N\rfloor$. The scalar and factor readout are

$$
C_N(B)=\binom{N-1}{B}\pmod N,\qquad A_N(B)=1-(-1)^B C_N(B).
$$

The alternating-prefix telescope and [checked thin band](semiprime-thin-binomial-band-formalization.md)
give $A_N(B)=q$ whenever $p\le B<\min(2p,q)$. Use the public even pool
$B_j=\min(2^j,2\lceil S/2\rceil)$ for $j\ge1$, stopping at its clipped
endpoint. That endpoint is below $q$; the $O(n)$ cutoffs include an even
thin-band member. On it, $B=2b$ also satisfies
$\gcd(\binom{(N-1)/2}{b},N)=p$. Since $b!$ is a unit, acquiring just the
child numerator product and taking its gcd suffices. **Stop at this factor
before acquiring any residual correction.** A public factor-or-value
procedure receives only $N,B$; the factors are not initialization data.
The child coefficient/product is an internal factor test; any scalar output
retains the declared original $C_N(B)$ contract.

A globally correct factor-or-value evaluator with polynomial joint mean
cost under the proved [quarter-endpoint law](binomial-public-cutoff-density.md)
is an alternative. That law does not give constant mass to the thin band
itself. The band-promised public pool is the main route here.

## 2. Exact tensorization and a useful first cancellation

The [shared-query interface](binomial-shared-query-interface.md) fixes the
gate semantics. Squaring uses two occurrences of the same coefficient
function on distinct indices $i,j$, constrained by $i+j=k$. Binary columns
use the carry equation

$$
i_t+j_t+c_t=k_t+2c_{t+1},\qquad c_t\in\{0,1\}.
$$

The boundary pins $k$; a prefix query also retains its comparison state.
Small local carries do not remove either child occurrence. Cache keys must
preserve exponents, index restrictions, carry endpoints and weights. The
object sought is the conditioned scalar contraction, not a full coefficient
tensor or a universal convolution sketch.

A concrete cancellation is $(1+T)^e(1-T)^e=(1-T^2)^e$. Define

$$
K_e^{rs}(b)=\sum_{u+v=b}\binom e{2u+r}\binom e{2v+s},
\qquad r,s\in\{0,1\},
$$

with zero value for $b<0$. For $N=2e+1$ it gives

$$
\begin{aligned}
C_N(2b)&=(-1)^b\binom eb+2K_e^{11}(b-1),\\
C_N(2b+1)&=2K_e^{01}(b).
\end{aligned}
$$

The signed square subtracts the odd-odd part that the unsigned square adds.
Thus an even cutoff leaves a child boundary and one odd-section square at
half the cutoff. These exact residuals provide a concrete test family for
acquired query closure; two is a unit, so the correction cannot be ignored.

The child separator follows because its numerator contains a multiple of
$p$ and no multiple of $q$, while $b<p$. The [signed-query derivation](binomial-signed-query-halving.md)
retains these values and the even-pool proof. Residual closure is an optional
mechanism for a chosen contraction route, not a mandatory detour. The child
shortcut itself supplies no faster acquisition bound: its numerator is
$(-1)^b2^{-b}(2b-1)!!\pmod N$, the existing odd-factorial workload.

## 3. The missing construction and its measurable cost

The next arithmetic obligation is a **public acquired factor-or-value
closure**, prioritizing the child numerator or child boundary. A residual-based attempt
must reduce the next parity/carry-restricted generation to already acquired
smaller queries with an acyclic descent. Replacing a residual by the original
parent coefficient is not progress. Child exponents are not generally
semiprimes, so the thin-band identity cannot be reused indiscriminately.

A concrete compression mechanism is unit-pivot elimination after the known
binomial relations. At each reached query key $v$, an $a_v$-by-$b_v$ separator
matrix must first be acquired from children by exact local operations
$M(\alpha,\beta)=\sum_zL(\alpha,z)R(z,\beta)$ in its original environment.
Let $E_v$ count this entry-generation work, excluding child acquisitions
charged separately. No unacquired entry oracle is allowed.

For a nonzero canonical pivot $x$, a gcd either permits a unit inverse or
returns a proper factor. Exhausting the residual after $r_v$ unit pivots
gives an exact matrix factorization, costing $O(a_vb_v(r_v+1))$ ring/gcd
operations beyond $E_v$. Each unit pivot removes one rank in both prime
components; a bound on the **smaller** rank suffices for compression or a
factor. It does not supply the entries or bound the number of queries.

The open algorithm must specify its public bases, initial values and updates,
and preserve every future restriction generated by the actual query. Its
open cost proof must establish, on every fixed promised input,

$$
\mathbb E\!\left[H+n^2\sum_{v\ \mathrm{actually\ reached}}
\bigl(E_v+a_vb_v(r_v+1)\bigr)\right]\le C_0n^{k_0}.
$$

Here $H$ pays for keys, storage access, scheduling, retained proof data and
output. Repetitions and failed attempts count. Dimensions and operations
are acquired, not supplied by an unknown-rank oracle. Final output sparsity
alone does not bound this ledger. **Neither the required public closure nor
this polynomial bound has been proved.**

One part of acquisition now has an actual shared construction. All $v$
declared prefixes of one fixed progression through length $L$ cost
$\widetilde O(\sqrt L+v)$ ring operations, including every unequal tail;
see the [prefix compiler](odd-product-residue-batching.md#4-a-positive-shared-prefix-compiler-for-one-fixed-progression).
That replaces separate query charges but leaves the single-prefix scale.
Write $b=dm+t$ with $0\le t<d$. The tested all-residue state
still acquires a degree-$m$ polynomial and
$d$ values with $m+d\ge2\sqrt b-1$ for a completed batch. A linear
state for all translated values has exact order $m+1$ when $m<p$.
These facts restrict that candidate, not an early-factor exit or another
contraction. For a general progression of length $L=dm+t$ and unit step
$D$, put $U=Dd$. The next distinct
target is $U^{md}\,\mathrm{Res}(A_{r,D,d},Q_m)$, with the public
progression polynomials defined in the linked note, acquired without the
two full arrays. The original prefix also retains the shifted tail
$P_{r+Ddm,D}(t)$. Choosing $d$ near $\sqrt L$ leaves only one tail
below $\sqrt L$ at each level, so its bookkeeping is explicit. The
norm's short description is not yet an acquired value; initialization
and the cost of every reached shift remain the central proof obligation.

## 4. Completing the unconditional theorem

After that construction and its uniform mean bound are proved, fair charged
simulation of the $O(n)$ public jobs finishes the reduction: one fixed band
job has polynomial mean completion, even if others never finish. Outputs
must be bounded canonical residues or verified factors, with parsing paid.

Alternatively, once the proof supplies $C_0,k_0$, cap every public job at twice
the uniform proved thin-band mean bound and repeat the pool with fresh coins.
The fixed band job finishes within its cap with probability at least one half
by Markov's inequality. Every pass has polynomial work, including all aborted
jobs and gcd checks; the expected number of passes is at most two. Termination
is almost sure and every accepted divisor is verified. Scheduling and stored
state stay polynomial during each pass.

The final theorem must substitute a proved bound here, not conclude “if the
tensor contracts efficiently.” The [factorial-block construction](binomial-factorial-block-acquisition.md)
is a valid degree-dependent baseline, not the required polynomial bound.

## 5. Dependencies and completion test

The checked [thin-band core](semiprime-thin-binomial-band-formalization.md),
integer alternating telescope and public cutoff coverage support the main
reduction. The [density core](binomial-block-cutoff-density-formalization.md)
supports the alternative law. The [sparse-jet core](sparse-jet-evaluation-formalization.md)
checks an acquired unit-value factor readout; it does not acquire that value.

The remaining chain is exact residual identities → public conditioned-query
construction → faithful reduction or proper-gcd exit → proved total mean cost
and bounded complete passes → fixed-input factoring. Formalized identities do not close the
construction and cost edges. Only after every edge is proved is the
unconditional goal reached and the final bare-proof/reference rewrite due.
