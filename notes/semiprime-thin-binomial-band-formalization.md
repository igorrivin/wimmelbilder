# Checked single-coefficient binomial prefix

[SemiprimeThinBinomialBand.lean](../formalization/Wimmelbilder/SemiprimeThinBinomialBand.lean)
derives the actual thin prefix of $(1+X)^{pq}-1$ over
$\mathbb Z/(pq)\mathbb Z$. The assumptions are distinct primes $p<q$
and odd $p$. No factor or coefficient is supplied as an acquired answer.

The seven checked statements establish:

1. If a prime divides $N$ but not the positive index $k$, it divides
   $\binom Nk$. This uses the actual binomial recurrence.
2. If $p\mid N$, $N>0$ and $k<p$, then
   $\binom{N-1}{k}=(-1)^k\pmod p$. Pascal's identity and the already
   checked low-coefficient divisibility prove this inductively.
3. For positive $p,q$, the natural-number equality
   $\binom{pq}{p}=q\binom{pq-1}{p-1}$ holds.
4. Combining those facts gives
   $\binom{pq}{p}=q\pmod{pq}$. The congruence modulo $p$ is multiplied
   by $q$; no division by a nonunit modulo $pq$ is performed.
5. Every other positive index $k<\min(2p,q)$ has zero coefficient
   modulo $pq$.
6. The actual finite defect jet, with coefficient zero at index zero,
   is exactly the function $k\mapsto q[k=p]$ whenever its length is at
   most $\min(2p,q)$. This includes truncations before the first nonzero
   coefficient and the empty jet.
7. Consequently, if $p\le B<\min(2p,q)$, every supplied finite weight
   function satisfies

   $$
   \sum_{k=0}^{B}w(k)\,[X^k]\big((1+X)^{pq}-1\big)=q\,w(p)
   \quad\text{in }\mathbb Z/(pq)\mathbb Z.
   $$

The proof uses the existing
[low-binomial module](semiprime-binomial-threshold-formalization.md),
ordinary binomial recurrences and cancellation over the natural numbers.
It does not import Lucas's theorem or build new dependencies.

This is an exact coefficient and contraction theorem. The binary-index
delta has a product representation once its index is known, but locating
that index or acquiring the separating contraction from the public
compressed power circuit is not proved. The module also does not check
the public cutoff search, a tensor-network rank bound, a gcd runtime
bound, or a polynomial factoring algorithm. The generic alternating
prefix telescope is already available in the imported Mathlib theorem
`Int.alternating_sum_range_choose_eq_choose`; its application to a public
cutoff family remains a separate result.

The pinned target check and the unchanged registered umbrella completed
successfully in session `30644`, with seven standard axiom reports and
no warnings. No numerical observation or fresh dependency build was run.
The first target attempt stopped on proof syntax and successor
normalization; those were corrected without weakening a statement.

After registration of all four new modules, the umbrella with 205
registered imports also passed in session `25364`. This integration check
reused the separately checked targets and performed no numerical work.
