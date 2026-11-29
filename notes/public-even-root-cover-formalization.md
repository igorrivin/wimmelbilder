# Checked public even numerator-root cover

[PublicEvenRootCover.lean](../formalization/Wimmelbilder/PublicEvenRootCover.lean)
checks the public cutoff construction used by the
[binary selector descent](binary-digit-selector-descent.md). Its definitions
take only the input integer $N$; the unknown factors occur in correctness
proofs, not in the pool construction.

The actual finite definitions are

$$
C(N)=2\left\lfloor\frac{\lfloor\sqrt N\rfloor+1}{2}\right\rfloor,
\qquad
\mathcal B(N)=
\left\{\min(2^{j+1},C(N)):0\le j<\lfloor\log_2N\rfloor+1\right\}.
$$

Lean uses `Nat.sqrt` and `Nat.log2`, with their total natural-number
definitions at zero. The semiprime conclusions below concern positive
inputs. The finite image removes repeated clipped endpoints.

Five checked statements establish:

1. The pool has at most `N.log2 + 1` members.
2. Every member is even.
3. If $0<p<q$, $q$ is odd, and $pq=N$, then $p\le C(N)<q$.
   In particular, rounding the integer square root up to the next even
   integer stays below $q$, even when the factors are close: the integer
   square root is below $q$, and $q-1$ is already even.
4. If also $p\ge2$, some actual member satisfies

   $$
   p\le B<\min(2p,q).
   $$

   The witness proof uses $j=\lfloor\log_2(p-1)\rfloor$ to locate a
   suitable public member. The pool itself does not use that witness or
   any factor-dependent stopping rule.
5. If $p<q$ are primes, $p$ is odd, and $pq=N$, then some $b$ satisfies
   $2b\in\mathcal B(N)$, $0<b<p$, and

   $$
   \gcd\!\left(
   H_{N,b},N\right)=p,
   \qquad
   H_{N,b}=\prod_{j=0}^{b-1}\left(\frac{N-1}{2}-j\right).
   $$

   This is the actual natural descending factorial
   `halfExponentNumerator N b`. The proof reuses
   [HalfExponentBinomialReadout.lean](../formalization/Wimmelbilder/HalfExponentBinomialReadout.lean)
   and its [checked scope](half-exponent-binomial-readout-formalization.md).

The result closes the finite public-cover obligation: a list computed
without $p$ or $q$ contains a factor-bearing numerator request. It does
not acquire that numerator, implement the composite-ring selector job,
or formalize the one-child execution, whole-chain cap, restart law, or
expected bit complexity. In particular, the existential theorem is not
a procedure that identifies the successful member without evaluating
its request. Even-factor and square preprocessing are outside this
module's distinct odd semiprime conclusion.

The public initialization has a separate ordinary polynomial bit-cost
bound. For an $n$-bit input, integer square root by binary search uses
$O(n)$ squarings and comparisons of $O(n)$-bit integers, hence
$O(n^3)$ schoolbook bit work. Repeated doubling, clipping at $C(N)$,
and optional duplicate removal generate at most $n$ values with
$O(n^2)$ total output bits. This costs no unknown-factor information
and is not a Lean runtime theorem.

The pinned target and unchanged registered 222-module umbrella passed
in session `40989`, with five standard axiom reports and no warnings.
No numerical observation or fresh dependency build was performed.
The source has also passed independent static review.

After registration, the 223-import umbrella passed in session `28040`,
exit 0, using the same pinned dependencies and checked source object.
This integration check ran no numerical observations.
