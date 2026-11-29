# Checked smooth-part extraction by residue squaring

[`BatchedSmoothPart.lean`](../formalization/Wimmelbilder/BatchedSmoothPart.lean)
checks the integer arithmetic underlying the
[batched square-relation test](batched-square-relation-acquisition.md).
The actual gcd and repeated-squaring recurrence are defined in the
source; neither a factorization of the candidate nor its smooth part
is supplied as a premise.

Write $\mathrm{Supp}_Y(w)$ for the assertion that every prime dividing
$w$ divides $Y$. Eight reported theorems prove the following statements.

1. For $0<w<2^K$,

   $$
   w\mid Y^K\quad\Longleftrightarrow\quad\mathrm{Supp}_Y(w).
   $$

   The forward implication uses prime divisibility of a power. For the
   converse, the proof inducts on $K$, chooses an actual prime divisor
   $p$ of $w>1$, writes $w=pv$, and derives $v<2^{K-1}$ from $p\ge2$.
   No valuation formula or assumed multiplicity bound is needed.
2. Define $g=\gcd(w,Y^K)$. Under the same bound, $g>0$, $g\mid w$,
   $\mathrm{Supp}_Y(g)$, and every $Y$-supported divisor of $w$ divides
   $g$. Thus $g$ is the largest such divisor in the divisibility order,
   and consequently also in the ordinary numerical order.
3. The actual quotient $w/g$ is coprime to $Y$. If a prime divided both,
   then multiplying $g$ by that prime would give a larger supported
   divisor of $w$, contradicting the preceding divisibility property.
4. The gcd equals $w$ exactly when $\mathrm{Supp}_Y(w)$.
5. If $\mathcal F$ is a finite set of primes and
   $Y=\prod_{p\in\mathcal F}p$, then for every prime $p$,

   $$
   p\mid Y\quad\Longleftrightarrow\quad p\in\mathcal F.
   $$

   The finite set enforces distinct base primes; the empty base is
   included.
6. The source defines the actual residue recurrence

   $$
   R_0=Y\bmod M,\qquad R_{k+1}=R_k^2\bmod M
   $$

   and derives $R_k=Y^{2^k}\bmod M$.
7. If $w\mid M$, reduction through the common modulus preserves the
   leaf gcd:

   $$
   \gcd(w,R_k)=\gcd(w,Y^{2^k}).
   $$

   No coprimality or inverse assumption is used. In particular,
   repeated candidates in a batch do not invalidate this identity.
8. Combining these facts, suppose $0<w<2^n$, $n\le2^k$, and $w\mid M$.
   For the actual base product and residue recurrence, every natural
   integer $d$ satisfies

   $$
   d\mid\gcd(w,R_k)
   \quad\Longleftrightarrow\quad
   d\mid w\ \text{and every prime dividing }d\text{ belongs to }\mathcal F.
   $$

This last equivalence identifies the complete smooth part, including all
prime powers that occur in the candidate. The candidate $w=1$ and an
empty factor base are covered by the statements. The abstract arithmetic
also permits $Y=0$ and totalized natural remainders modulo zero where
they are defined; the ordinary batch construction uses a positive prime
product and positive candidates, hence a positive batch modulus.

The ordinary algorithm first propagates $Y$ through a product/remainder
tree to obtain each $Y\bmod w_i$, then performs the repeated squarings
at the leaves. The checked recurrence applies directly with $M=w_i$.
The common-modulus identity additionally certifies the equivalent
arrangement of squaring modulo a common multiple before reducing to a
leaf. It does not assert that the ordinary implementation uses that
arrangement or establish its cost.

The product/remainder-tree construction, fast integer-arithmetic bounds,
factor-base preparation, accepted exponent-vector acquisition, relation
selection, conditional square-root distribution, smoothness density,
and the complete expected factoring bound remain ordinary proofs. The
source proves no new sampling or runtime theorem and does not execute a
numerical observation.

Validation: pinned cached target plus unchanged registered 240-module
umbrella session `64277` completed with exit 0 and no warnings. All eight
axiom reports use only subsets of `propext`, `Classical.choice` and
`Quot.sound`. No fresh dependency build or numerical experiment was
performed. The durable log is
`/private/tmp/wimmelbilder-batched-smooth-part-final-check.log`.

After registration, the 241-module umbrella alone was checked in session
`81960`, again with exit 0. The log is
`/private/tmp/wimmelbilder-batched-smooth-part-umbrella-check.log`.
Unchanged module targets were not rebuilt.
