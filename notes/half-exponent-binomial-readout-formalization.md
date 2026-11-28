# Checked half-exponent child factor readout

[HalfExponentBinomialReadout.lean](../formalization/Wimmelbilder/HalfExponentBinomialReadout.lean)
checks the actual numerator and gcd core of the even-child shortcut in
[signed binomial query halving](binomial-signed-query-halving.md).
It imports the existing short-factorial facts and proves the product
identities directly; no Lucas theorem or new dependency build is used.

Define the natural finite products

$$
O_b=\prod_{j=0}^{b-1}(2j+1),\qquad
H_{N,b}=\left(\frac{N-1}{2}\right)
\left(\frac{N-1}{2}-1\right)\cdots
\left(\frac{N-1}{2}-b+1\right).
$$

The second product is Lean's actual natural descending factorial;
the identity below requires $b\le (N-1)/2$, so its factors do not rely
on an unintended truncated-subtraction interpretation. Empty products
are one.

Seven checked statements establish:

1. For odd $N$ and $b\le (N-1)/2$,

   $$
   2^bH_{N,b}=(-1)^bO_b\pmod N.
   $$

   The proof inducts on the actual product. Each factor identity comes
   from $2((N-1)/2)+1=N$.
2. For every odd divisor $\ell$ of $N$ under the same range condition,
   $\ell\mid H_{N,b}$ if and only if $\ell\mid O_b$. The proof
   explicitly uses that two and minus one are units modulo $\ell$;
   it does not cancel a possibly nonunit factorial.
3. If $q$ is prime, $p$ is odd, and $p\le2b<q$, then
   $\gcd(O_b,pq)=p$. This intermediate statement does not require
   $p$ to be prime: its odd factor occurs in $O_b$, while no factor
   of $O_b$ is divisible by $q$.
4. For distinct primes $p<q$, odd $p$, and
   $p\le2b<\min(2p,q)$, the actual child numerator satisfies
   $\gcd(H_{pq,b},pq)=p$.
5. The same upper bounds make $b!$ a unit modulo $pq$.
6. Using the exact natural identity
   $H_{pq,b}=b!\binom{(pq-1)/2}{b}$ and the proved coprimality,

   $$
   \gcd\!\left(\binom{(pq-1)/2}{b},pq\right)=p.
   $$

7. Any acquired natural $D$ with
   $D\bmod pq=H_{pq,b}\bmod pq$ has $\gcd(D,pq)=p$ as well.
   Thus the numerator residue alone is sufficient; no modular division
   by $b!$ is needed by that readout.

The main hypotheses imply that $q$ is odd and the child product lies
in its valid descending-factorial range; those facts are derived in
the proof. A proper divisor follows from the distinct-prime promise.
This is an internal factor test. It does not change the original
$\binom{N-1}{B}$ contract for any scalar output of a larger evaluator.

The public even-cutoff pool, the signed residual identities, product
acquisition and its bit complexity remain ordinary in the linked note.
The module proves no fast product algorithm, recursive separator
closure or polynomial expected factoring bound. In particular, the
odd-product identity does not make a product of $b$ factors free.

The final pinned target and unchanged registered umbrella passed in
session `81077`, with seven standard axiom reports and no warnings.
The first draft required proof-syntax and induction-context fixes;
the corrected proof passed before removal of an unused hypothesis
from the more general odd-product lemma. No numerical observation or
fresh dependency build was performed.

The source and mathematical scope passed independent review. After
registration, the umbrella importing all 212 proof modules passed in
session `84083`; this used the already checked target artifact.
