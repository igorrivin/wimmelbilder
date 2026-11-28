# Critical path to unconditional classical semiprime factoring

The goal is one public classical algorithm that, for **every fixed semiprime**
$N$, returns a verified proper divisor almost surely with expected bit work
at most $C\,\mathrm{bitlength}(N)^k$, for constants $C,k$ independent of $N$.
Only internal randomness is averaged. **This theorem has not been proved.**
The active route now has a proved finite descent and a specific unresolved
arithmetic acquisition step. That step must be proved, not left as a
standing assumption in the final theorem.

## 1. Public roots with one guaranteed separating product

Parity and exact-square tests settle even semiprimes and prime squares.
Otherwise write $N=pq$ with distinct odd primes $p<q$, put
$n=\mathrm{bitlength}(N)$ and $S=\lfloor\sqrt N\rfloor$, and use the public
pool $B_j=\min(2^j,2\lceil S/2\rceil)$ for $j\ge1$, stopping at its
clipped endpoint. There are $O(n)$ roots. The endpoint is below $q$, and
one even member satisfies $p\le B_j<\min(2p,q)$.

Set $b_j=B_j/2$ and $Q_L(a)=\prod_{i=0}^{L-1}(a+i)$ in
$R=\mathbb Z/N\mathbb Z$. Start the descent at every $(a,L)=(2^{-1},b_j)$.
For the guaranteed member, $b_j<p$ and

$$
\gcd(Q_{b_j}(2^{-1}),N)
=\gcd\left(\prod_{i<b_j}(2i+1),N\right)=p.
$$

The odd product contains exactly one multiple of $p$ and none of $q$.
The [even-pool derivation](binomial-signed-query-halving.md) and
[checked half-exponent readout](half-exponent-binomial-readout-formalization.md)
connect this directly to the binomial boundary route. No residual binomial
correction is needed after a verified factor. The primes and the successful
root index are used only in the proof, never supplied to the algorithm.

## 2. A proved descent with three shorter children

Call $(a,L)$ **separating** when $L<p$ and $Q_L(a)$ has a proper gcd with
$N$. Exactly one factor then vanishes modulo one prime, and none modulo
the other. At $L<16$, test the individual factors by gcd.

For $L\ge16$, choose the largest power of two $d\le\sqrt L$ and write
$L=dm+t$, $0\le t<d$. Since $N$ is odd, $d$ is a unit. Define

$$
\alpha_s=(a+s)d^{-1},\qquad v_s=Q_m(\alpha_s),\qquad
u=\sum_{s<d}\prod_{h\ne s}v_h,\qquad
w=\sum_{s<d}\alpha_s\prod_{h\ne s}v_h.
$$

These are requested residues, not already acquired values. **Queue the
actual tail $(a+dm,t)$ before starting their acquisition.** If $\gcd(u,N)$
is proper, stop. If $u$ is a unit, put $z=wu^{-1}$ and add the children

$$
(a-dz,d),\qquad (z,m).
$$

If $u=0$ or no usable pair returns, skip only those two children.
The tail and all other queued states remain.

The [cofactor proof](progression-cofactor-descent.md) gives the exact
transfer. If the unique zero is in the tail, the tail is separating. If it
is in the rectangle, just one $v_{s_*}$ vanishes in the dividing prime
field, so $u\ne0$ there and $w=\alpha_{s_*}u$. A unit $u$ makes both new
child products zero there. They cannot both be zero in the other field:
that would give indices $s<d,j<m$ with $a+s+dj=0$, contradicting the
nonzero parent product. Thus at least one child is separating.

Every child has length below $2\sqrt L$. The quantity $\log_2L-2$
halves along every nonleaf edge. Each root therefore has depth
$O(\log\log(L+2))$ and at most
$O((\log(L+2))^{\log_2 3})$ nodes. This counts the **whole generated tree**,
including unhelpful siblings. For the public pool of $K=O(n)$ roots take
$h=\lceil\log_2(n+1)\rceil+2$ and $M=K\sum_{j=0}^{h}3^j=O(n3^h)$.
All descriptors are $O(n)$ bits, and non-acquisition work per node is
polynomial in $n$.

## 3. The precise missing arithmetic lemma

Construct one public job on input $(N,a,L)$, with the split above.
A **rectangle-hit** input is a separating state whose unique zero lies
among its first $dm$ factors. The required theorem is:

> On every fixed rectangle-hit input, the job returns the exact pair
> $(u,w)$ or a verified proper divisor, with conditional mean total bit work
> at most $T(n)=C_0n^{k_0}$. The same bound holds after every reached history,
> with fresh internal randomness. Neither the hidden prime nor its zero
> index is an input.

Initialization, entry acquisition, intermediate sizes, memory access,
randomness, retries and bounded output handling all belong to this cost.
**No such polynomial bound or job has been proved.** Correctness and finite
completion mean are unnecessary on other inputs: a bounded canonical pair
there may be arbitrary. It can generate only the same two shorter children;
all alleged factors must still pass a public proper-divisor test.

The actual shared update is concrete. A leaf is $(v_s,1,\alpha_s)$, and
processed sets merge by

$$
(P,u,w)=(P_1P_2,\ u_1P_2+P_1u_2,\ w_1P_2+P_1w_2).
$$

This provides a specific algebraic target for shared contraction. It does
not acquire the $v_s$ or subtree products $P_i$. Acquiring all of them by
monic batching costs $\widetilde O(m+d)$ ring operations; on a successful
rectangle an acquired full product already factors $N$. A three-coordinate
state alone therefore gives no new bound. The next proof must acquire the
two cofactor sums, or a factor, without silently paying for that full state.
Ordinary progression-parameter derivatives are not this block perturbation.
The [fixed-progression prefix compiler](odd-product-residue-batching.md#4-a-positive-shared-prefix-compiler-for-one-fixed-progression)
is a proved sharing baseline; norm and unit-pivot routes remain alternatives,
not additional prerequisites for this elementary descent.

## 4. Why the weaker promise suffices for unconditional expected time

Once the missing theorem supplies $T$, cap **every** moment job at the same
$\lceil2hT(n)\rceil$ charged bit steps. Parse only bounded canonical residue pairs or
bounded factor candidates; malformed output, failure and timeout discard
only the rectangle children. Preserve the tail first. No off-promise job
may abort the pass, emit uncharged data or block the remaining queue.

Fix a separating root for the proof and follow a separating child after
each successful transfer. Tail steps need no successful moment job. At most
$h$ rectangle-hit calls are required. Conditional Markov bounds each required
timeout by $1/(2h)$; the union bound gives success probability at least
$1/2$ for the complete pass. No independence of job costs is required.
Arbitrary off-promise pairs cannot invalidate this proof path.

Each pass costs $O(MhT(n)+M\,\mathrm{poly}(n))$, including every failed
call, sibling, leaf, gcd and queue operation. Fresh complete-pass restarts
have expected at most two passes, and almost-sure termination. Every accepted
factor is verified. This yields the stated unconditional theorem **only when
the public construction and the polynomial promise-mean bound are proved**.

## 5. Proof dependencies and next acceptance test

The [progression block core](progression-prefix-blocks-formalization.md)
checks actual residue partition and tail identities. The
[cofactor-child core](progression-cofactor-children-formalization.md) checks
finite cofactor selection, scaled grid evaluation and nonzero-parent
transfer in a domain. Short-progression uniqueness, the CRT argument,
public pool, tree bound and capped-pass reduction are ordinary proofs.
Neither checked identities nor a short symbolic description acquire the
requested residues.

The next acceptance test is a concrete public acquisition construction for
the two sums above, with its proved rectangle-hit mean ledger. Its proof may
return a proper factor before either sum is completed. The final dependency
chain is **public roots → cofactor transfer → acquired pair or factor →
proved promise-mean bound → bounded complete passes → unconditional factoring**.
The acquisition and mean-bound edges remain open. No further general roadmap
or conditional endpoint substitutes for closing them.
