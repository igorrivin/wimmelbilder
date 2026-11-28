# Checked scalar access to a sparse binomial jet

[SparseJetEvaluation.lean](../formalization/Wimmelbilder/SparseJetEvaluation.lean)
checks the scalar identities behind the
[truncated-binomial access distinction](truncated-binomial-sparse-oracle.md).
It imports the checked actual thin-band coefficient identity rather than
assuming a supplied one-sparse polynomial.

For distinct primes $p<q$, put $N=pq$. The actual retained evaluation is

$$
E_{N,B}(u)=\sum_{i=0}^{B}u^i G_i,
\qquad
G_0=0,\quad G_i=\binom Ni\pmod N\quad(i>0).
$$

Seven checked statements establish:

1. If $u\in\mathbb Z/N\mathbb Z$ satisfies $u^d=0$ for any natural
   $d$, then $u=0$. The proof uses the actual canonical representative,
   prime divisibility of a power, and the distinct-prime product; it
   does not assume reducedness as a separate premise.
2. If $p$ is odd and $p\le B<\min(2p,q)$, the actual finite sum is
   $E_{N,B}(u)=qu^p$.
3. Under those hypotheses, every nilpotent scalar evaluation of the
   retained sum is zero.
4. For a natural $U$ coprime to $pq$, the explicit natural residue
   satisfies

   $$
   \gcd\bigl((qU^p)\bmod pq,pq\bigr)=q.
   $$

   This arithmetic lemma itself does not need prime hypotheses.
5. Applied to the actual acquired value $E_{N,B}(U)$, its canonical
   representative therefore has gcd exactly $q$ with $N$.
6. In any ring, the untruncated expression $(1+(-1))^N-1$ equals
   $-1$ whenever $N>0$.
7. In the thin band, the actual retained evaluation at $-1$ instead
   equals $-q$.

The finite sums retain the coefficient at every index through $B$;
there is no substitution of the untruncated power expression for
that sum. The nilpotent result supports the ordinary observation that
a scalar algebra homomorphism from the truncated polynomial quotient
must send its variable to zero. The module does not construct that
quotient or prove a matrix analogue.

These are correctness statements about specific access contracts.
They do not acquire a masked evaluation, a sparse-output straight-line
program, a hidden exponent, or a factor in polynomial time. In
particular, evaluating the original short power circuit at a unit
does not by itself evaluate the retained sum. No interpolation,
exact-division, acquisition-cost or general complexity lower bound
is attributed to this module.

The final pinned target and unchanged registered umbrella passed in
session `86210`, with seven standard or subset axiom reports and no
warnings. The first draft needed a positive-modulus instance for the
canonical-representative casts; the resulting proof passed before
the final instance-style cleanup. No numerical observation or fresh
dependency build was involved.

After registration as the 210th proof module, the updated umbrella
also passed in session `2602`. The final source and scope received
independent review; no mathematical change followed the target check.
