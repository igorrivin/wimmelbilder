# Shared cancellation for candidates with one local prefix pattern

The [boundary carry pool](boundary-directed-carry-pool.md) provides
functions with the same exact pattern on a requested parent interval.
Their values outside it can differ. Those outside values can be pooled
in one linear system; searching for a rare randomly cancelling subset
is unnecessary once its coefficient kernel has been acquired.

## 1. An exact criterion in the shared coordinates

Let $A$ be the retained region, let $g:A\to\mathbb F_2$ be nonzero,
and suppose the acquired functions $f_1,\ldots,f_m$ all restrict to
$g$ on $A$. Define the actual outside map and coefficient sum by

$$
 O\lambda=\left.\sum_i\lambda_i f_i\right|_{A^c},
 \qquad s(\lambda)=\sum_i\lambda_i.
$$

The entire function $\sum_i\lambda_i f_i$ is $g$ on $A$ and zero
outside it precisely when

$$
                         O\lambda=0,\qquad s(\lambda)=1.
$$

Indeed its restriction to $A$ is $s(\lambda)g$; nonzero $g$ makes
the coefficient condition necessary. Thus a localized target exists
in this catalogue exactly when $s$ is nonzero on $\ker O$. In finite
coordinates this is equivalently

$$
                   \mathrm{rank}(O,s)=\mathrm{rank}(O)+1.
$$

After acquiring a complete kernel basis, evaluate $s$ on its basis
vectors. A value one directly supplies a witness. If all these values
are zero, no combination in this catalogue localizes $g$. This costs
polynomial work in the acquired coordinate and catalogue dimensions;
it supplies no bound on the dimensions needed by a successful catalogue.
Duplicate columns and zero functions remain coefficient relations, not
new nonzero directions. Sampled coordinates require simultaneous
faithfulness for the actual functions and their restrictions.

The common pattern also saves fingerprint work. Write $F_i$ for the
full-function fingerprint and $G$ for the fingerprint of $g$ extended
by zero. The outside column is exactly $F_i+G$. An interval restricted
to a fixed odd residue class has an elementary geometric generating
sum, so $G$ is acquired once and reused. For this typed catalogue there
is no need to evaluate a separately clipped mask for every outside
column. Costs of full fingerprints, the shared geometric sum and all
coefficient operations are still included.

There is also an exact conditional probability statement. If one useful
kernel vector $u$ exists, translation $\lambda\mapsto\lambda+u$
interchanges the two fibers of $s$ inside $\ker O$. Hence exactly
half of the kernel vectors have $s=1$. The kernel must first be acquired;
this does not justify conditioning a sampler on an unknown event for
free. The deterministic basis test already avoids that extra sampling.

For the carry application retain the two coset-guarded candidates
separately, and apply the criterion to each nonempty local pattern.
Each candidate is a known linear combination of readable orbit-prefix
features; its coefficient map to those features is retained. Full carry
sums are invariant under reflection, so combining only those sums cannot
produce a nonzero function supported in a set disjoint from its
reflection. The individual guarded features preserve the required
directions. A source-localized function alone does not supply the
cofactor mask or a valued tensor certificate: those remain part of the
full diagonal-query intersection.

## 2. What can average out

Fix $N$ and the whole public acquisition law. For an affine-list node
write

$$
 \Phi_v=\sum_i2^{R_v-r_{v,i}},\qquad
 T_v\le\Phi_v,\qquad 2^{\Delta_v}\le\Phi_v.
$$

For the current support-weighted hull routine the relevant joint cost
contains $(T_v+1)\Phi_v$, besides dimension and error factors. Separate
means of $T_v$ and $\Delta_v$ do not control this quantity. The correct
direct target is its expectation summed over the actual acquired nodes,
with all other work included.

A weaker size condition is sufficient when acquisition has polynomial
work guards. Put $S_N=\sum_{v\text{ acquired}}(1+\Phi_v)$, or use
the charged size of a richer prefix representation at nodes that retain
one. If successful ideal runs have probability at least $\sigma(n)$
and $\mathbb E[S_N\mid\text{success}]\le P(n)$, a size cap
$B\ge2P(n)$ preserves at least $\sigma(n)/2$ success. If every real
capped attempt costs at most $Q(n,B)$ and preserves these bounded
successful runs, fresh attempts have expected total work at most

$$
                         \frac{2Q(n,B)}{\sigma(n)}.
$$

This permits rare large profiles, dependence between node sizes,
adaptive prefix choices, and even no profile moment on failing ideal
seeds. Every real failed attempt still pays its bounded cost. These
are the already checked finite cap/retry implications in
`SuccessWeightedProfileCap`; the arithmetic moment, success probability
and execution guards must be proved for the actual construction.

There is one relevant distinction. The fixed comparator family has
minimum affine profile at least $2^k$ under every affine XOR
representation. Randomizing only its affine representation therefore
cannot lower that mean. If an execution reaches that family with
probability $p_k$, its contribution to the mean profile is at least
$p_k2^k$. Its short prefix tensor instead has size $O(k)$ and should
be retained as such. Averaging over acquisitions and preserving compact
prefix families are compatible ways to lower the total expected work.

The new boundary pool and its shared kernel test make a particular
acquisition step explicit. The remaining probability question concerns
how often acquired catalogues yield useful localized directions and
full target relations at their paid cost, rather than how often a blind
random subset happens to cancel.

The initial one-wrap pool illustrates a limit that can be proved without
numerical probing. For sufficiently large first parent $[2,S]$, all its
carry columns reproduce both of their local bit patterns on two outside
intervals, with the same odd residue classes and seed values. Consequently
every inside evaluation row occurs outside as well. Any coefficient
combination vanishing outside therefore also vanishes inside. The
[boundary-pool derivation](boundary-directed-carry-pool.md) gives the
explicit quotient-two and quotient-three intervals. This rules out
localization by that entire specified unshifted catalogue, including
random resampling from it. Extra translations or global valued rows
change the tested space and remain separate acquisition candidates.

## 3. Lean scope

`AlignedPrefixKernel.lean` checks the actual finite combination on the
retained region, the necessary and sufficient global localization
criterion, the explicit kernel-fiber equivalence and equal cardinality,
vanishing on every supplied kernel-basis combination when the functional
vanishes on its generators, and the outside-row reproduction criterion.
Rank interpretation, complete
basis acquisition, arithmetic catalogue success and expected work remain
ordinary arguments. This note reports no numerical experiment.

The final target and then-current umbrella passed the pinned cached
check in session 32800, exit zero, with no warnings. The five printed
axiom lists use only propext, Classical.choice and Quot.sound. There are
no custom axioms, sorry or native_decide. No dependency was rebuilt.
After registering this module and `BoundaryCarryPool`, the 160-module
umbrella passed session 14660 with exit zero; only the umbrella was
re-elaborated against the checked cached proof objects.
