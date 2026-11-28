# Checked affine singular-stride binomial sequence

[SemiprimeSingularStride.lean](../formalization/Wimmelbilder/SemiprimeSingularStride.lean)
checks the actual coefficient identity behind the
[singular-stride collapse](semiprime-singular-stride.md). For distinct
primes $p<q$, odd $p$, positive integer $t$, and
$p\le B<\min(2p,q)$, it derives

$$
(-1)^B\binom{pqt-1}{B}=1-qt
\quad\text{in }\mathbb Z/(pq)\mathbb Z.
$$

Seven checked statements establish the result and its finite recurrence.

1. The actual exceptional coefficient satisfies
   $\binom{pqt}{p}=qt\pmod{pq}$. The proof first applies the existing
   first-coefficient theorem modulo $p(qt)$ and then reduces its
   congruence along $pq\mid pqt$. It does not divide a nonunit in the
   smaller residue ring.
2. Every other positive coefficient with $k<\min(2p,q)$ is zero
   modulo $pq$, by prime cancellation in the actual binomial recurrence.
3. The cached integer alternating-binomial telescope is transported
   through the integer cast homomorphism to any commutative ring.
4. The actual finite alternating prefix through $B$ has only its
   zero and $p$ entries left, hence equals $1-qt$.
5. The telescope identifies that prefix with the stated normalized
   boundary coefficient, proving the affine identity.
6. The actual sequence
   $g_j=(-1)^B\binom{pq(j+1)-1}{B}$ has first difference $-q$.
7. Its second difference is zero.

The theorem at positive $t$ does not substitute a natural-number
binomial at upper index $-1$. The sequence recurrence starts at $t=1$.
The first-coefficient lemma needs only positive $q$; primality of $q$
enters the subsequent off-index vanishing and thin-band result.

The formal-series section interpretation, two-state realization, exact
prime-component pole orders and full shift-annihilator ideal remain
ordinary in the linked note. The checked affine law does not acquire
its hidden initial value or slope and does not assert a polynomial
section evaluator or factoring algorithm. It is a positive identity
for the actual singular stride, separate from the unit-stride
noncancellation theorem.

The pinned target and unchanged registered umbrella passed on the
first check in session `50735`: seven standard axiom reports, no
warnings and no fresh dependency build. No numerical observation was
executed.

The registered umbrella with 208 imports passed in session `32463`,
reusing the separately checked targets without numerical work or a
fresh dependency build.
