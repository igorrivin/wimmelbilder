# Exact character kernels and character-adapted subgroup images

Let $N=pq$ for distinct odd primes. Write the Jacobi character additively as
$\chi:G=(\mathbb Z/N\mathbb Z)^\times\to\mathbb F_2$, with $\chi(x)=0$
for Jacobi symbol $+1$. For units $a_1,\ldots,a_k,b_1,\ldots,b_k$, put

\[
K=\langle a_i,b_j\rangle,\quad
\alpha_i=\chi(a_i),\quad\beta_j=\chi(b_j).
\]

The matrix sampler assumes $\beta\ne0$, a public check proving that
$\chi|_K$ is nonzero. It chooses a binary matrix $A$ subject to

\[
                         \beta A=\alpha.                  \tag{1}
\]

The resulting arithmetic generators are

\[
c_i=a_i\prod_j b_j^{A_{ji}},\qquad d_j=b_j^2,
\qquad S_A=\langle c_i,d_j\rangle.                          \tag{2}
\]

## 1. Exact kernel with a linear number of multiplications

If the requested output is $K\cap\ker\chi$, no matrix sampling is needed.
Write $g_1,\ldots,g_m$ for the original generators, $m=2k$, and
$\varepsilon_i=\chi(g_i)\in\{0,1\}$. If every character is zero, the
kernel is $K$ and the original generators already suffice. Otherwise
choose a pivot $t=g_s$ with $\varepsilon_s=1$ and set

\[
             h_i=g_i t^{\varepsilon_i},\qquad h_s=t^2.
\]

**Exact kernel theorem.**

\[
                    \langle h_1,\ldots,h_m\rangle
                         =K\cap\ker\chi.                 \tag{K}
\]

Every $h_i$ is in the kernel. Conversely, a word
$g=\prod_i g_i^{n_i}$ in the kernel has $\sum_i n_i\varepsilon_i=2r$
for some integer $r$, and

\[
                    g=\prod_i h_i^{n_i}(t^2)^{-r}.
\]

This proves equality, including arbitrary signed exponents. The
[CharacterKernel](../formalization/Wimmelbilder/CharacterKernel.lean)
module checks the corresponding group-theoretic equality; the Jacobi
evaluation and implementation costs are separate.

If exactly $r_-$ input generators have character one, the positive
correction requires exactly $r_-$ multiplications: $r_--1$ nonpivot
corrections and the one pivot square. It needs **no inversion**. The public
`compile_kernel` checks $m$ input gcds and at most $2m$ Jacobi symbols,
retains $O(mn)$ bits of integer payload, and uses

\[
O\!\left(m(g(n)+j(n))+r_-\mu(n)+mn\right)
\]

bit work. Here $g,j,\mu$ are the costs of gcd, Jacobi evaluation and modular
multiplication; a conservative schoolbook bound is $O(kn^3)$. The pivot
may come from either original list, so this routine can succeed even when
the matrix sampler's row $\beta$ is zero.

There is an exact restricted optimality statement. In the free abelian
group on $m$ independent inputs, the nontrivial character kernel has
rational rank $m$. Only $m-r_-$ original input wires lie in that kernel.
A multiplication/inversion program with $T$ gates creates at most $T$
additional kernel wires, so an explicit generating-list output has rank
at most $m-r_-+T$. Therefore $T\ge r_-$. The positive compiler attains
this bound. The model permits only the identity as an extra initial group
constant. It does not give a lower bound for finite-modulus coincidences,
implicit subgroup descriptions, character computation, or factoring.

The output (K) differs from a prescribed random-$A$ image, which can sometimes
be smaller than the character kernel. The following sampler is retained
for that distinct output, not as the cheapest way to construct (K).

## 2. Exact matrix sampler and subgroup theorem

Fix a pivot $r$ with $\beta_r=1$. In each column of $A$, choose its other
$k-1$ bits freely and set

\[
A_{ri}=\alpha_i+\sum_{j\ne r}\beta_jA_{ji}\quad\text{in }\mathbb F_2.
\]

This is a bijection from $k(k-1)$ independent bits to the solution set of
(1). There are exactly $2^{k(k-1)}$ admissible matrices, and the sampler is
uniform on them. It does not enumerate the full $2^{k^2}$ family.

**Theorem.** Every such matrix satisfies

\[
                 K^2\subseteq S_A\subseteq K\cap\ker\chi
                 \quad\text{and}\quad S_A\ne K.            \tag{3}
\]

**Proof.** The upper containment follows from
$\chi(c_i)=\alpha_i+\sum_j\beta_jA_{ji}=0$ and $\chi(b_j^2)=0$.
The pivot $b_r\in K$ has character one, so it is not in $S_A$.
For the lower containment, $b_j^2\in S_A$ by definition, and

\[
a_i^2=c_i^2\prod_j(b_j^2)^{-A_{ji}}\in S_A.
\]

Commutativity now gives the square of every element of $K$ in $S_A$.

The kernel-checked [SubgroupPowerImage](../formalization/Wimmelbilder/SubgroupPowerImage.lean)
proves the lower and original-group upper containments for arbitrary signed
integer exponents and a general power $\ell$. The companion
[CharacterFilteredImage](../formalization/Wimmelbilder/CharacterFilteredImage.lean)
states the character-kernel and strict-containment implication, with its
character equations explicit. Binary affine-fiber counts, Jacobi evaluation,
and the bit-cost analysis below are ordinary proofs.

The result is a proper subgroup of the represented group $K$. It is not a
positive annihilator for an arbitrary element of $K$, a factor of $N$, or a
proof that a random element of $S_A$ has been sampled uniformly.

## 3. Conditional distribution of the arithmetic image

Let $V=K/K^2$, and let $U,W$ record the classes of $a_i,b_j$. These are
diagnostic coordinates: they are not inputs to the public sampler. Since
$K$ is a subgroup of the product of two cyclic groups, $\dim V\le2$.
The Jacobi character induces a nonzero functional $\lambda:V\to\mathbb F_2$.

The image of (2) in $V$ is the column span of $U+WA$. Its columns are
independent under the affine sampling rule. If $W$ is onto and $\dim V=2$,
each column is uniform in the one-dimensional space $\ker\lambda$.
Consequently

\[
\Pr(S_A=K^2)=2^{-k},\qquad
\Pr(S_A=K\cap\ker\chi)=1-2^{-k}.                         \tag{4}
\]

If $\dim V=2$ but $\operatorname{rank}W=1$, then $\lambda$ is nonzero on
$\operatorname{im}W$. The constraints uniquely determine each output column,
and the combined span condition $\operatorname{span}(U,W)=V$ makes
$S_A=K\cap\ker\chi$ for every allowed $A$. If $\dim V=1$, then
$S_A=K^2=K\cap\ker\chi$ for every allowed $A$.

These are laws of the subgroup **image**, not of one sampled group element.
They differ from the [uniform-matrix law](subgroup-image-distribution.md):
the matrix is now selected using an arithmetic character. Also, intrinsic
classes in $K/K^2$ must not be replaced by ambient classes in $G/G^2$ unless
the relevant map is justified; a square in $G$ can be a nonsquare in $K$.

## 4. Cost of the prescribed matrix output

The [implementation](../code/jacobi_subgroup_sampler.py) takes only $N$,
the two generator lists, and sampling controls. It retains proper raw gcds,
computes their Jacobi symbols, and returns `no_character_pivot` if
$\beta=0$. Otherwise it constructs (1) and (2), and checks every output
generator's Jacobi symbol. Its properness witness is the input $b_r$ of
Jacobi symbol $-1$. It performs no group-order or square-class computation.

The arithmetic bounds are:

- $2k$ raw gcds and at most $4k$ Jacobi evaluations;
- exactly $k(k-1)$ random bits for the matrix;
- $O(k^2/\log(k+1))$ modular multiplications, using the shared tables below;
- $O(k^2+kn)$ bits of integer payload, where $n=\operatorname{bitlength}N$.

Split the $b_j$ into blocks of width at most $h$. For a block of size $r$,
cache every subset product. The identity and its $r$ singleton products
are already available; the remaining $2^r-r-1$ products each require one
multiplication, using the least set bit recurrence. Each $c_i$ then uses
at most one cached product per block. The $k$ squares are charged separately:

\[
T(k,h)\le\sum_{\text{blocks }B}(2^{|B|}-|B|-1)
              +k\lceil k/h\rceil+k.
\]

The implementation chooses $h$ minimizing this bound among
$1\le h\le\max(1,\lfloor\log_2 k\rfloor)$. This gives
$T=O(k^2/\log(k+1))$. It constructs one block table at a time and updates
all $c_i$, so live tables use only $O(kn)$ bits. Binary columns are encoded
once as bytes and accessed in short slices; it does not repeatedly shift
a $k$-bit integer for each of its $k$ individual bits. Matrix sampling and
access take $O(k^2)$ bit work. The storage cap covers both saved matrix
coordinates, their encoded bytes, the active table, and integer payload;
ordinary Python container overhead is additional.

If $\mu(n),g(n),j(n)$ bound modular multiplication, gcd, and Jacobi bit
costs, the resulting upper bound is

\[
O\!\left(\frac{k^2}{\log(k+1)}\mu(n)
              +k\bigl(g(n)+j(n)\bigr)+k^2+kn\right).
\]

With schoolbook modular multiplication and a conservative cubic Euclidean
bound for gcd/Jacobi operations, a sufficient specialization is

\[
                 O\!\left(\frac{k^2n^2}{\log(k+1)}+kn^3\right). \tag{5}
\]

The [compilation note](monomial-compilation-complexity.md) proves a matching
worst-case and typical $\Omega(k^2/\log k)$ gate bound in a formal
multiplication/inversion model. That model does not imply a lower bound
for computations exploiting finite-modulus arithmetic, or for factoring.
Equation (5) remains an upper bound on bit work, not an optimal bit-cost claim.
Uniform input-unit generation by rejection adds expected polynomial work.
For independent uniform unit inputs, $\Pr(\beta=0)=2^{-k}$, because the
Jacobi character is nontrivial for distinct odd semiprimes. Thus the
conditional proper-subgroup construction succeeds with probability
$1-2^{-k}$. For a complete list of $2k$ raw draws with unit fraction
$w=(p-1)(q-1)/(N-1)$, the probability of a proper raw factor **or** the
certified subgroup output is $1-w^{2k}2^{-k}$. This combined event is not a
factoring-success event: its usual output is the subgroup certificate.

All arithmetic and storage caps are checked before modular work. A capped
exit is not included in a completed probability law. Fixed seeded runs are
reproducibility controls, while the sampling theorem assumes fair bits.

## 5. Properness is not yet the required arithmetic progress

Every odd-order element of $K$ is already a square in $K$. Equation (3)
therefore preserves the entire odd-order part. The construction has learned
and imposed a public character; it has not acquired the missing odd-order
annihilator factors.

There is a pointwise readout distinction on $p\equiv q\equiv3\pmod4$.
For a unit of Jacobi symbol $+1$, its two Legendre symbols agree. Each local
group has two-depth at most one, and its depth is one precisely for a local
nonsquare. Hence both intrinsic two-depths agree. Even if a global
annihilator is supplied separately, halving-only on any such unit yields
no proper factor. This applies to every element of $S_A$ on these inputs,
without any assumption of uniform sampling in $S_A$.

This statement concerns that particular known-annihilator readout. It does
not exclude additional gcds, different exponent sources, nonnormal
subgroups, or arithmetic representations not inherited from the specified
generator map. A useful extension needs a progress quantity stronger than
the mere strict inclusion $S_A<K$.

## 6. Reproducible checks, outside the manuscript

```sh
python3 code/jacobi_subgroup_sampler.py check
python3 code/jacobi_subgroup_sampler.py large
```

The [small checks](../code/results/jacobi-subgroup-checks.json) exhaust all
22 nonzero-row affine fibers for $k=1,2,3$, compare Jacobi symbols with
local Legendre products on five models, and retain all 16 declared
arithmetic records. Twelve records produce proper subgroup certificates;
four have no character pivot. Literal subgroup generation checks
$K^2\subseteq S_A<K$ on every completed subgroup record. Raw-factor,
resource, and pointwise Blum halving controls are retained separately.
Twelve additional dimensions, through $k=256$, compare the blocked compiler
with direct products, including byte boundaries and final short blocks;
both multiplication counts are retained.
Four additional generator models check equality (K) by literal finite
subgroup enumeration, including the case where only the first list has
a negative character. The all-positive, raw-factor and capped branches
are retained too.

The [size checks](../code/results/jacobi-subgroup-large.json) use one
predeclared raw list at each existing certified input size, with no factors
passed to the public routine. At 2048 bits, $k=11$, the construction used
110 supplied matrix bits and 59 modular multiplications; at 4096 bits,
$k=12$, it used 132 supplied matrix bits and 71 modular multiplications.
Both returned the stated proper-subgroup certificate. Measured times were
saved separately in the JSON record: matrix timing includes raw input and
free-bit generation, whereas kernel timing starts with the input list
already available. On these same inputs the exact-kernel
compiler used respectively **10 and 12 multiplications, with no inversions**,
and returned the generators in (K). These are measurements of the two
subgroup constructions, not a factorization success or an asymptotic
probability estimate.
