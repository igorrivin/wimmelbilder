# Exact support acquisition for a bit-reversed boundary

This construction acquires a complete one-sided boundary count and sampler for the actual multiplication network. A public change of MID colors makes its remaining inverse-transform block invertible. Compatible carry runs then have a polynomial-time integer counter. The final intersection of the two sides remains a separate, unpaid contraction.

The source is [MulNet at c91cc3f](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/MulNet.lean); the gate transforms are in [Transform at the same commit](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Transform.lean). The already acquired raw row decoder and its actual boundary conventions are proved in [interpolated top rows](interpolated-top-row-acquisition.md). All complexity claims below concern bit operations, with numerical loop lengths explicitly bounded. This is an ordinary construction proof; no executable constructor or complete Lean complexity proof is claimed.

## 1. A public coloring with an invertible final block

Retain the source parameters

$$
A=2^{s+1},\quad h=A/2,\quad L=A^2/2,\quad
B=2^L,\quad M=B^4+1,\quad w=4L+1,\quad W=L^2.
$$

For the source choice of $s$, $n\le W\le\max(4,16n)$. Let $\rho(k)$ reverse the $\log_2A$ binary digits of $k\in[0,A)$. For a power of two $P\mid A$, $P\ge2$, use these colors:

| Gate | Color |
|---|---|
| FA-P, FA-Q and IB with index $i$ | $i\bmod P$ |
| MID with index $k$ | $\rho(k)\bmod P$ |
| CARRY with index $j=j_1+Aj_2$ | $j_2\bmod P$ |

Each of the four transform layers still contributes $A/P$ gates to each color; the carry layer contributes $A^2/P$. The complete-bipartite edge counts and the carry-block edge counts are unchanged, so the earlier width $\lambda=10(A/P)^2w$ still suffices. The maps coarsen compatibly when colors $\gamma$ and $\gamma+P/2$ merge. Any $h$ exposed FA coordinates determine its $h$ digits by the previously proved unit-separated interpolation over $\mathbb Z/M\mathbb Z$. Thus every raw merged row remains acquired in polynomial work down to $P=2$.

At two groups, color $\gamma\in\{0,1\}$ owns the contiguous MID indices $[\gamma h,(\gamma+1)h)$. Its IB indices have parity $\gamma$, and its carry blocks have block-index parity $\gamma$. This difference between the MID and carry partitions is essential: using parity for both gives a rank-$A/4$ minor when $A\ge4$.

Write $\xi=(\omega')^A$ and $\tau=(A^2)^{-1}$ in the source ring. An IB gate with input coordinates $x_k$ has output

$$
                    y_j=\tau\sum_{k<A}x_k\xi^{kj}.
$$

Fix an owned IB gate. Its inputs on the owned MID half are known from the preceding gates. Put $k_0=(1-\gamma)h$, and prescribe arbitrary desired owned outputs $C_s=y_{\gamma+2s}$ for $s<h$. Define

$$
K_s=\sum_{k\in[\gamma h,(\gamma+1)h)}x_k\xi^{k(\gamma+2s)},\qquad
v_s=\xi^{-k_0(\gamma+2s)}(\tau^{-1}C_s-K_s).
$$

The missing external-MID inputs are exactly

$$
x_{k_0+t}
 =h^{-1}\xi^{-t\gamma}\sum_{s<h}v_s(\xi^2)^{-ts},
 \qquad 0\le t<h.
$$

Indeed, the forward matrix is a principal $h$-point Fourier matrix with unit diagonal factors. The source root identities give its inverse; $h$ and all twiddles are units modulo the odd $M$. The $h=1$ case is literal. Every desired $C_s\in\mathbb Z/M\mathbb Z$ is therefore allowed and determines exactly one missing input vector. Computing these transforms and their canonical residues takes polynomial bit work.

## 2. The carry-run counter

A color owns $h$ separated runs, each of $A$ consecutive carry gates. In a run, let $d_i\in[0,B)$ be the prescribed digits of $N$, $c_i\in[0,B^4]$ the canonical coefficient residues, and $\kappa_i$ the integer carries. The conditions are

$$
\kappa_i+c_i=d_i+B\kappa_{i+1},\qquad
0\le\kappa_0<2B^4.
$$

The incoming carry is pinned to zero only for the first source run; the outgoing carry is pinned to zero only for the last. Every other run endpoint is free. Intermediate carries automatically remain below $2B^4$: the recurrence takes the nonnegative quotient of $\kappa_i+c_i<3B^4$, and $B\ge4$.

Let $C_{\mathrm{run}}$ count the compatible choices of $(\kappa_0,c_0,\ldots,c_{A-1})$. The [bounded carry-run construction](bounded-carry-run-counting.md) acquires this integer and an exact uniform compatible choice in polynomial bit work in $A,L$. Its count is positive, since $\kappa_0=0$, $c_i=d_i$ and all later carries zero are always allowed.

The numerical coefficient range is not enumerated. Encode $c_i<B^4$ by four independent base-$B$ digits, and encode the additional value $c_i=B^4$ by a flag contributing one at column $i+4$. The run identity is

$$
\kappa_0+\sum_{i<A}B^ic_i
 =\sum_{i<A}B^id_i+B^A\kappa_A.
$$

Columnwise counting retains at most four pending flags and an arithmetic carry in $\{0,\ldots,6\}$: at most $112$ states. At most five free base-$B$ digits enter a column. Their prescribed-sum multiplicity is acquired by the constant-size inclusion–exclusion formula

$$
\#\{x_1,\ldots,x_r<B:\ \sum x_i=S\}
 =\sum_{v=0}^r(-1)^v\binom rv
   \binom{S-vB+r-1}{r-1},\qquad 1\le r\le5,
$$

with infeasible binomial terms zero and the $r=0$ case handled directly. A cumulative version handles unrestricted output digits. There are only $A+5$ columns. Backward state sampling and bounded-composition unranking use exact integer counts and rejection from binary intervals, with all expected work charged. Counts have $O((A+1)L)$ bits. This construction also allows prescribed coefficient slots, a fact used in Section 6.

## 3. An actual bijection for one side

Use the unconditioned source query $k=W$, $y=0$. Let $\mathcal S_\gamma$ be the complete set of canonical boundary labels on which color $\gamma$ has row value one. Its labels are in bijection with the following independent parameters:

1. All owned FA-P and FA-Q digits: there are $L$ digits in $[0,B)$.
2. All messages from external FA gates into owned MID gates: there are $L$ arbitrary residues in $\mathbb Z/M\mathbb Z$.
3. One compatible coefficient/carry configuration for each owned carry run.

To construct the boundary, compute the owned FA outputs and all owned MID outputs from the first two parameters. The third parameter supplies every coefficient needed by an owned carry gate. For each owned IB gate, its $h$ coefficients at owned carry blocks are the $C_s$ in Section 1; invert that block to determine all external-MID inputs. This determines the owned IB outputs. The coefficients supplied by external IB gates to owned carries are simply the remaining boundary fields from parameter 3. Finally fill the carry-boundary fields from the run endpoints and set padding to zero.

Every residue field is represented by its integer in $[0,M)$; carry fields use $[0,2^w)$. All local source equalities, digit predicates and endpoint checks hold by construction. Conversely, the existing unique row decoder recovers the owned FA digits and the entire local state; the incoming external-FA fields are directly present. Hence two different parameter choices cannot give the same row. No unresolved test or rejection on another local gate is hidden in this bijection.

Consequently

$$
             |\mathcal S_\gamma|
                =B^L M^L\prod_{\mathrm{owned\ runs}}C_{\mathrm{run}}
                =2^W M^L\prod_{\mathrm{owned\ runs}}C_{\mathrm{run}}.
$$

The exact count, its binary encoding, a boundary-label generator, and an exact uniform support sampler all have polynomial bit cost; the sampler has polynomial expected bit cost. The number of fields and gates, all transforms, all stored integers, and the output boundary length are polynomial in $n$. This is an acquired normalization, not a supplied normalizer.

## 4. Marked sums and sampling

For $R=2^{n+3}$, a valid canonical marked row has weight

$$
                 w_\gamma=1+R(d_\gamma\bmod R).
$$

Let $J_\gamma$ be the owned first-input bit positions below $\log_2R$ and below $W$. The original digit ownership is disjoint, so $d_\gamma\bmod R=\sum_{j\in J_\gamma}2^jb_j$. These bits are independent unbiased bits under the support parameterization. Therefore

$$
\sum_{z\in\mathcal S_\gamma}w_\gamma(z)
 =|\mathcal S_\gamma|\left(1+\frac R2\sum_{j\in J_\gamma}2^j\right).
$$

This exact integer is acquired in polynomial work. More generally, a valid prescribed input prefix fixes some owned bits and leaves the others independent; the constant becomes $c=1+R\sum_{\mathrm{fixed}\ j}2^jb_j$ and the sum retains only free owned low bits. Use the restricted support cardinality in that normalization: its factor $2^W$ is replaced by $2^f$, where $f$ is the number of free owned FA-P/FA-Q bits.

For a weight $c+\sum_j a_jb_j$, sample a mixture of the uniform bit law with mass $2c$ and, for each $j$, the uniform law with bit $j$ forced to one with mass $a_j$. The mixture has precisely the required weighted distribution. All other parameters retain their independent uniform laws. Thus canonical marked-row sampling is also acquired without enumerating support. This concerns one row; reducing a final sum of row products modulo $R^2$ remains the marked-adapter operation.

In the unconditioned case, put $H_\gamma=\sum_{j\in J_\gamma}2^j$. The ratio between maximum and mean canonical mark is $(1+RH_\gamma)/(1+RH_\gamma/2)\le2$. Thus this particular bias increases the probability of any support event by at most a factor two.

## 5. A paid first join restriction

The same construction can impose the external FA digit constraints as well. Replace each arbitrary external-FA half-vector in parameter 2 by the actual image of its $h$ digits in $[0,B)$. Unit interpolation makes this map injective. Every upstream input remains allowed by the inverse IB block, so the carry configurations remain independent.

Call this subset $\mathcal S_\gamma^{\mathrm{FA}}$. It enforces the FA constraints of both groups and has an exact count and uniform sampler with

$$
|\mathcal S_\gamma^{\mathrm{FA}}|
        =B^{2L}\prod C_{\mathrm{run}}
        =2^{2W}\prod C_{\mathrm{run}}.
$$

All global solutions are retained. This removes a factor $(M/B)^L>2^{3W}$ of auxiliary one-sided freedom with polynomial construction and sampling cost. It does not assume that the two input integers multiply to $N$.

## 6. The next join still has to be acquired

The final two-sided common boundary has exactly four valid labels for a distinct odd semiprime. The sum of their decoded first inputs is $\sigma_1(N)$, as in the [one-contraction factor-moment adapter](one-contraction-factor-moment.md). Uniform sampling from the original acquired side hits that intersection with exactly $4/|\mathcal S_\gamma|\le2^{2-5W}$; sampling its FA-restricted version hits it with $4/|\mathcal S_\gamma^{\mathrm{FA}}|\le2^{2-2W}$. Exactly two common labels have a proper first factor, so that subset has mass $2/|\mathcal S|$ for either uniform sampler. The canonical marked sampler gives common-intersection mass at most $8/|\mathcal S|$ and mass at most $4/|\mathcal S|$ on its two proper-factor labels. These statements concern the common-boundary event; they do not bound extra factor exits obtained by testing sampled input values before checking the other row. Nor are they lower bounds for other contractions or factor algorithms.

The next consistency equations can be located exactly. Write $P=\sum_{u<L}p_uB^u$ and $Q=\sum_{v<L}q_vB^v$. The actual forward product coefficients are

$$
                 c_j(P,Q)=\sum_{\substack{u,v<L\\u+v=j}}p_uq_v,
                       \qquad 0\le j<A^2=2L.
$$

They are acquired from the input digits in polynomial work, and $c_j\le L(B-1)^2<M$ since $L\le B$, so there is no integer-lift ambiguity. Requiring the external MID-to-owned-IB messages to equal their actual forward values is equivalent, by the invertible block in Section 1, to fixing coefficient $j=j_1+Aj_2$ to $c_j(P,Q)$ whenever $j_1\equiv j_2\equiv\gamma\pmod2$. These are the owned-IB half of every owned carry run. The other half remains free. The carry counter still acquires each conditional count $C_{\mathrm{run}}(P,Q)$ in polynomial work, including zero, because fixed coefficient digits require no new DP state.

What is not acquired is the joint normalization

$$
                  \sum_{0\le P,Q<2^W}
                         \prod_{\mathrm{owned\ runs}}C_{\mathrm{run}}(P,Q),
$$

or a corresponding conditional sampler over the actual input pairs. The newly known entries do not justify replacing this sum by independent samples with a useful success probability. Later external-IB and carry-boundary agreement must also be retained. The concrete gain is exact elimination and sampling of the one-side states, followed by a paid removal of all external-FA digit freedom; the next contraction must combine the remaining input-dependent carry counts without restoring the numerical-size input loop.
