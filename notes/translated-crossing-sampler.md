# A translated crossing sampler with an exact variance ledger

This construction replaces each crossing by a randomly translated row
factor. Its integer expectation is the original, unscaled value. Each
sampled rectangle factors through exactly the original string width;
consequently every row pair has the same width, and the sampled recursion
needs no grouping search. With the source's multiplication-network top,
one complete, exactly evaluated sample costs
$\exp(O(1+n/\log(n+2)))$ bit operations.

This is a cost bound for **one sample**, not a factoring-time bound.
The exact second moment below remains to be controlled on the actual
multiplication networks and the signed child tables they reach. Small
final counts do not supply that control. No experiment or implementation
is reported here.

The source inspected is `IsaacRudich/SubexponentialDeterministicFactoring`
at `c91cc3f4947caca8977e81a5d14244f73b5ae2b1`. The ordinary construction
uses its actual `Cross.lean`, `Pieces.lean`, `Level.lean`, `Net.lean`,
`Clique.lean`, `Grouping.lean`, and top-cost interfaces. It changes the
contraction rule and height schedule; it is not a new bound for the
unchanged `uniC` program.
The pinned primary definitions are the
[crossing](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Cross.lean),
[grid row network](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Level.lean),
[network-to-clique conversion](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Clique.lean),
and [top bounds](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineCostRate.lean).

[TranslatedCrossingSampler.lean](../formalization/Wimmelbilder/TranslatedCrossingSampler.lean)
checks the concrete permutation, three-bit Fourier and row-factor
identities, integer translation sum in an arbitrary finite weighted
environment, and the finite correction-product identity used below.
The [formalization scope](translated-crossing-sampler-formalization.md)
separates those seven checked statements from the ordinary padded-string,
network, variance, and cost arguments in this note.

## 1. Translate one diagonal, without a coefficient mode

Write addition of three-bit vectors in $\mathbb F_2^3$. The source sign
has the exact form
$$
 \sigma(p,q)=(-1)^{F(p)\cdot q},\qquad
 F(p)=\bigl(p_1+p_2p_3,\ p_1+p_2+p_1p_3,
                 \ p_1+p_2+p_3+p_1p_2\bigr).
$$
Here $F$ is a permutation. For example, its injectivity follows directly
from the source's eight-square identity: if $p\ne v$, set
$\delta=p+v$. Applying that identity to $(p,\delta,v,0)$ gives
$\sigma(p,\delta)=-\sigma(v,\delta)$, hence $F(p)\ne F(v)$.

Define the same functions as `Cross.lean`:
$$
 \psi_k(p,q)=[p+q=k]\sigma(p,q),\qquad
 R(x,y,u,v)=\sum_k\psi_k(x,y)\psi_k(v,u).
$$
Thus
$$
 R(x,y,u,v)=[x+y=v+u]\sigma(x,y)\sigma(v,u).
$$
For a uniform independent three-bit vector $h$, put
$R_h(x,y,u,v)=R(x,y+h,u+h,v)$. Then, **including the zero cases**,
$$
 R_h=R(x,y,u,v)(-1)^{(F(x)+F(v))\cdot h},\qquad
 \mathbb E_hR_h=[x=v][y=u].
$$
Indeed translation preserves the XOR equality. When it holds, character
orthogonality leaves precisely $F(x)=F(v)$, equivalently $x=v$,
which then forces $y=u$; the remaining sign is a square and equals one.
Equivalently, the integer sum of the eight translated factors is eight
times the crossing indicator. There is no even multiplier attached to
an individual sample and no division in its evaluation.

For two quadruples $q,q'$, the complete local covariance calculation is
$$
 \mathbb E_h[R_h(q)R_h(q')]
 =R(q)R(q')\,[F(x)+F(v)=F(x')+F(v')].
$$
Either unbalanced quadruple makes both sides zero.

## 2. Exactly $\lambda$ latent bits, including padded blocks

For strings of width $\lambda$, use the source's
$t=\lceil\lambda/3\rceil$ blocks, padded by zero. Choose an independent
$h_s\in\mathbb F_2^3$ for each block and multiply the translation identity
over the blocks.
Translation is applied *after* padding; both copies receive the same
padding-coordinate translations.

The immediate factorization has $3t$ latent bits. In fact only
$\lambda$ are needed. For $k\in\{0,1\}^{\lambda}$, define
$$
 L_h(x,y;k)=\prod_{s<t}
   \psi_{\mathrm{blk}_s(k)+h_s}
        (\mathrm{blk}_s(x),\mathrm{blk}_s(y)+h_s),
$$
$$
 U_h(u,v;k)=\prod_{s<t}
   \psi_{\mathrm{blk}_s(k)+h_s}
        (\mathrm{blk}_s(v),\mathrm{blk}_s(u)+h_s).
$$
Their contraction is exactly the sampled string crossing:
$$
 \sum_{k\in\{0,1\}^{\lambda}}L_h(x,y;k)U_h(u,v;k)
   =\prod_{s<t}R_{h_s}(\mathrm{blk}_s(x),\mathrm{blk}_s(y),
                      \mathrm{blk}_s(u),\mathrm{blk}_s(v)).
$$
The left factor forces $\mathrm{blk}_s(k)=
\mathrm{blk}_s(x)+\mathrm{blk}_s(y)$; the right forces the
corresponding equality with $v,u$. In the padded positions both force
zero. Thus this factorization loses no latent assignment. Its factors take values in
$\{0,1,-1\}$ and are computable in $O(\lambda+1)$ elementary bit
operations. This is a factorization of width $\lambda$, not a claim
that its literal matrix has rank exactly $2^{\lambda}$.

## 3. The actual grid and equal row-pair widths

Take the source's clique on the $G\times G$ grid, of string width
$\lambda$. Its rectangle ordering is
$$
 x=\Theta_{(a,j),(a',j')},\quad y=\Theta_{(a,j'),(a',j)},\quad
 u=\Theta_{(a',j),(a,j')},\quad v=\Theta_{(a',j'),(a,j)}.
$$
This is exactly `Level.rx/ry/ru/rv`: the left row holds $(x,y)$, the
right holds $(u,v)$, and the right factor above uses $(v,u+h)$.
Keep all vertex weights, diagonal-zero conditions, and horizontal and
vertical straight-edge tests. Replace only each rectangle's two diagonal
equalities by the sampled factorization, independently across its blocks.

The row network then follows `Level.rowNet`: its node setting is
`LineS G lambda`, containing $G^3\lambda$ bits. For each distinct row
pair, `vertTest` contributes $G\lambda$ latent bits, and the
$\binom G2$ column pairs each contribute $\lambda$. Therefore its
width is exactly
$$
 c(G,\lambda)=\left(G+\binom G2\right)\lambda
            =\frac{G(G+1)}2\lambda.
$$
This does not depend on the translations or on the table entries.
The finite expansion proving `value_rowNet` applies verbatim to these
new pair factors. `Net.toClique` then gives a $(G,c)$-clique with
exactly the sampled integer value. No search for a good grouping is used.

More generally, if $K\mid G$, a fixed partition into groups of size
$G/K$ has pair width $(G/K)^2c$: `Net.coarsen.c` sums precisely
one copy of $c(G,\lambda)$ for each pair of rows in distinct groups. The value
identity is `Net.value_group`, with internal factors included in each
group weight. This grouping is public and deterministic. We use only
the simpler choice $K=G$, so there are no internal group sums.

## 4. Exact integer expectation and the full energy to bound

Fix any integer input tables; they may already be signed child tables.
For a complete grid setting $\Theta$, let $W(\Theta)$ be its vertex
and straight-edge weight. Discard settings for which any block fails
$x+y=v+u$. For the remaining settings define
$$
 \varepsilon(\Theta)=\prod_{r,s}\sigma(x_{rs},y_{rs})
                                  \sigma(v_{rs},u_{rs}),\qquad
 b(\Theta)=(F(x_{rs})+F(v_{rs}))_{r,s}.
$$
The index $b$ is an actual vector of three-bit syndromes. Define the
integer signed sums
$$
 A_b(T)=\sum_{\Theta:\,b(\Theta)=b}W(\Theta)\varepsilon(\Theta).
$$
These sums define the analysis; the sampler does not acquire them as an
oracle. If $Z_h$ is the exact sampled child value, the translation and
factorization identities give
$$
 Z_h=\sum_b A_b(T)(-1)^{h\cdot b},\qquad
 A_0(T)=Z(T),\qquad
 \mathbb EZ_h=Z(T),\qquad
 \mathrm{Var}(Z_h)=\sum_{b\ne0}A_b(T)^2.
$$
For two table collections on the same geometry, using the same random
translations gives covariance $\sum_{b\ne0}A_b(T)A_b(T')$.
These are equalities over the integers/rationals and reals. Reducing a
sample modulo four and then averaging canonical residues would not
preserve this expectation and variance identity.

At successive levels use fresh independent translations, conditionally
on the entire acquired history. Let $T_0,\ldots,T_\ell$ now denote
the tables in *execution order*, and $V_j=Z(T_j)$. Their exact values
form a martingale. The terminal value is acquired by exhaustive bottom
contraction. All sample spaces are finite for a fixed input, and
orthogonality of martingale increments gives the exact ledger
$$
 \mathrm{Var}(V_\ell)
 =\sum_{j<\ell}\mathbb E\!\left[
       \sum_{b\ne0}A_b(T_j)^2\right].
$$
The contributions are additive, not an assumed product of per-level
relative variances. Each energy is for the actual reached signed tables.

A small original value gives no general variance bound. In a single
$2\times2$ grid, pin $y=v=0$, leave $x,u$ free, and pin all
straight and self labels to zero. These are four local zero-one tables,
and exactly one assignment satisfies the original crossing. XOR balance
forces $u=x$; its unshifted sign is one and its syndrome is $F(x)$.
Thus the sampled local contraction is
$\sum_x(-1)^{F(x)\cdot h}=8[h=0]$, with mean one and second moment
eight. For $\lambda=3t$ independent blocks the value is
$2^\lambda[h=0]$, with mean one and variance $2^\lambda-1$.
This literal grid example is not claimed to be embedded in the
multiplication network. It rules out deducing small energy solely from
a count-one or local zero-one-table claim.

## 5. Every sampled table and the bottom contraction are paid

Put $K_0=48$, $K_{d+1}=K_d^2$, and process a clique of height
$K_{d+1}=G^2$ into height $K_d=G$. Let its width be
$\lambda_{d+1}$, and set
$$
 \lambda_d=\frac{K_d(K_d+1)}2\lambda_{d+1},\qquad
 X_d=K_d^2\lambda_d.
$$
These are integers. The exact contraction and its finite product are
$$
 X_d=\frac{K_d+1}{2K_d}X_{d+1},\qquad
 X_d=2^{-(\ell-d)}X_\ell
       \frac{1-1/K_\ell}{1-1/K_d}
 \le\frac{48}{47}2^{-(\ell-d)}X_\ell.
$$
The product telescopes because $K_{d+1}=K_d^2$.

Given the already written input tables, a direct implementation of
`Net.toClique` acquires all $G2^{Gc}$ child entries. Each entry sums
over at most $2^{G^3\lambda}$ row settings, with $G$ parent-table
lookups and polynomially many elementary sign/equality operations per
setting. Hence one level costs
$$
 \mathrm{poly}(G,\lambda,\text{integer bit length})\,
 2^{Gc+G^3\lambda}
 =\mathrm{poly}(\cdots)\exp(O(X_{d+1}/K_d)).
$$
This bound does not require constant-time random access. Even scanning
the entire parent table collection for each lookup adds at most
$G^2 2^{G^2\lambda}$ times a polynomial bit factor; its exponent
$X_{d+1}/G^2$ is absorbed in the displayed $O(X_{d+1}/G)$ bound.
Writing every entry, allocating its storage, generating every random
translation, and retaining enough input/output tables are included.
The terminal brute-force contraction costs
$\mathrm{poly}(\cdots)\exp(O(X_0))$. In particular, neither
a sampled descriptor nor an unevaluated local table is a returned sample.

For completeness, signed arithmetic does not hide exponential bit
length. If $b_d$ bounds the bit length of one entry, the same expansion
gives
$$
 b_d\le K_d b_{d+1}+K_d^3\lambda_{d+1}+O(1),\qquad
 K_db_d\le K_{d+1}b_{d+1}+X_{d+1}+O(K_d).
$$
Thus polynomial initial entry lengths and polynomial $X_\ell,K_\ell$
give polynomial entry and accumulator bit lengths throughout. Standard
integer addition and multiplication therefore add only polynomial
factors; sequential table access is charged separately above.

Here is one fully priced choice using the existing multiplication top.
For sufficiently large input bit length $n$, take the largest $\ell$
with $P^{40}\le n$, where $P=K_\ell$; then
$n<P^{80}$ and $2^\ell=\Theta(\log n)$. Construct the source's
top clique with parameters $K=P$, $g=3P^8$, and
$S=2^{\mathrm{sOf}(n)}$. This top still uses its paid grouping search;
only the subsequent sampled levels avoid grouping searches.
The generic `Ltop`, `Ntop_S`, `Wc`, `cluster_s_le`, and top-table
construction give
$$
 X_\ell\le720S^4+306gS^3=O(n+P^8n^{3/4})=O(n),
$$
and top construction cost
$$
 \exp O\left(n/P+P^8n^{3/4}+(P^8+1)\log(n+2)\right).
$$
This includes the $P^g$ grouping search and all top table entries.
The proofs of the top bounds use generic $K,g$; the new choice of
$P$ is not an invocation of the old `Kb` recursion. The top weights
and factors can be expanded over integers. Their absolute entry lengths
are polynomial, since the underlying gate-setting counts have polynomial
logarithms; the entry-length recurrence pays their subsequent signed growth.

The exact width formula gives
$X_{d+1}/K_d\le C2^{-\ell}X_\ell(2^{d+1}/K_d)$, and
$2^{d+1}/K_d$ is uniformly bounded. The displayed top terms are
$O(n^{79/80}+n^{19/20}+n^{1/5}\log(n+2))$, each
$o(n/\log n)$. Summing the level costs over $O(\log\log n)$ levels and
including the bottom therefore proves the announced one-sample bound
$\exp(O(1+n/\log(n+2)))$, on every outcome. The finitely many small
inputs can be handled directly. This is an ordinary uniform algorithm
bound; no implementation or compiled-machine theorem for the changed
sampler is asserted.

The multiplication top counts all divisors satisfying the requested
prefix. Subtracting the publicly known contributions of $1$ and $N$
gives the proper-factor count; this deterministic subtraction changes
neither variance nor the sample cost.

## 6. The remaining arithmetic question

For a fixed multiplication-prefix input, write $\mathcal V$ for the
sum of expected energies in the martingale ledger, and $\mathcal C$ for
the paid one-sample bound.
The average of $s$ independent complete samples has variance
$\mathcal V/s$. Thus, for example,
$s\ge\max(1,\lceil4\mathcal V/\delta\rceil)$ suffices to make the
absolute error less than $1/2$ with failure probability at most $\delta$,
at cost $O(s\mathcal C)$, plus the paid integer averaging. Counts
$0,1,2$ require this absolute accuracy, not a relative-error argument
that excludes zero. A theorem using this rule must supply a public bound
or a valid adaptive stopping certificate; the profile energy is not free
input data.

The new concrete targets are control of those actual signed energies,
together with the total cost of acquiring enough useful samples.
Even a polynomial variance bound would leave the displayed per-sample
cost subexponential. Conversely, a cheap unbiased sample with uncontrolled
variance does not solve the count. The present construction removes the
coefficient-mode sum and the per-level grouping search, preserves the
unscaled value, and identifies both remaining charges explicitly. It
does not establish a new factoring bound or polynomial expected time.
