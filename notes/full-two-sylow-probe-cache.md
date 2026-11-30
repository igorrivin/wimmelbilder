# Reusing the full two-Sylow probe state

The [full two-Sylow source and readout](full-two-sylow-annihilator-capture.md)
permit an odd annihilator to be extended without recomputing either its
point multiple or the terminal half-scalar. The product of all the
prime powers need not be written. This is an actual improvement to the
probe algorithm; no smooth-order frequency is inferred from it.

## 1. One scalar multiplication per extension

Keep the original public curve, its public point $`P`$, and the public
states

$$
C_m=[m]P,\qquad H_m=[(m+1)/2]P,\qquad \bar m=m\bmod4,
$$

where $`m`$ is odd. Initially $`m=1`$ and $`C_1=H_1=P`$.
Only $`\bar m`$ is stored as an integer; $`m`$ denotes the product
of the processed multipliers in the invariant.

For the next positive odd multiplier $`u`$, put $`b=(u-1)/2`$.
Compute a single scalar multiple

$$
D=[b]C_m.
$$

Then update

$$
C_{mu}=C_m+[2]D,\qquad H_{mu}=H_m+D,
\qquad \overline{mu}=\bar m\,(u\bmod4)\bmod4.
$$

The identities follow from

$$
m+2bm=mu,\qquad (m+1)/2+bm=(mu+1)/2.
$$

They hold in every abelian group. In the composite-modulus algorithm,
every addition and scalar multiplication uses the existing gcd-checked
law. It therefore either returns a proper factor or preserves both
identities at both prime factors. No saved private root, private
pre-halving point, integer factorization or local order is used.
The states are always represented by $`O`$ or pairs of residues modulo
$`N`$, so their bit length stays $`O(n)`$ independently of $`m`$.

The identity $`[2]H_m=C_m+P`$ also permits recovery of $`C_m`$
from $`H_m`$. Storing both avoids unnecessary group operations.

## 2. Every terminal readout uses the cached state

At a checkpoint, run the at-most-$`n`$ doubling ladder on a temporary
copy of $`C_m`$. Keep the original $`C_m,H_m`$ if the ladder has
no terminal return, so the next odd multiplier can extend the same
probe. Retain the last two ladder states for the positive-depth branches.

When $`C_m=O`$, the full-capture reader needs
$`[(m+1)/2]P`$, which is exactly $`H_m`$. There is no second
large scalar multiplication.

The remaining half-scalar branch arises when $`[m]P=T=(0,0)`$.
It uses $`P'=P+T`$. Since $`[2]T=O`$,

$$
[(m+1)/2]P'=H_m+[\tau]T,
\qquad
\tau=((m+1)/2)\bmod2
=\begin{cases}1,&\bar m=1,\\0,&\bar m=3.\end{cases}
$$

This costs at most one gcd-checked addition. The other branches use
only the retained ladder predecessors and their abscissae, as in the
full-capture proof. Its unit-denominator arguments continue to apply.
The public cache therefore supplies all terminal data required by that
proof, including the formerly expensive $`P'`$ branch.

## 3. A streamed smoothness schedule

Fix $`L\ge3`$. It suffices to take $`L\le N`$, since the odd
local point orders in this source are less than the corresponding
prime factor divided by four. Enumerate the odd primes $`r\le L`$.
For each one compute the short integer

$$
u_r=r^{\lfloor\log_r N\rfloor}\le N.
$$

Pass $`u_r`$ to the update in Section 1, then discard it. The invariant
at the end is exactly the state associated with
$`M_{L,N}=\prod_{3\le r\le L}u_r`$, without constructing that product.
Primes in an earlier prefix are never processed again.

Each $`u_r`$ has at most $`n`$ bits. Even repeated multiplication
up to $`N`$ constructs it in $`O(n^3)`$ schoolbook bit work. The
single scalar multiplication and the constant number of additions
also cost $`O(n^3)`$. A ladder checkpoint costs $`O(n^3)`$.
With $`J`$ checkpoints, the complete public work is bounded by

$$
O\left(n^3(\pi(L)+J+1)
       +L\log(L+2)\log\log(L+3)\right),
$$

including a conservative bit cost for the sieve. In particular it is
$`O(n^3L)`$ when there is at most one checkpoint per processed prime,
using $`L\le N`$. This replaces the sequential expanded-product
construction bound $`O(L^2n^2+Ln^3)`$ from the original presentation.
The prime sieve and its short prime-power list can be prepared once for
all independent epochs, charging that preparation once outside the
expected-work quotient. One may use geometrically increasing checkpoints
$`L_j=2^j`$. The prefix is still processed only once, and
$`J=O(\log L)`$; no sum of recomputed earlier prefixes occurs.

All rejected curve-source work and group-law factor exits remain charged.
No call to a smaller integer-factorization algorithm has been introduced.

## 4. Public retries and the retained root law

The cache, the choice of the next public multiplier, and every failed
ladder test depend only on the public curve, point, and public coins.
Conditioning on that history therefore leaves the exact $`32\times32`$
private source fiber unchanged. The first public terminal root can still
be compared with its corresponding saved root with conditional factor
probability $`1/2`$.

After performing that private comparison, end the epoch. If it fails,
start with a fresh independent source triple. Reusing the old private
triple after that comparison is not justified by the original fiber law.

For a deterministic final cutoff $`L`$, every source draw on which at
least one local point order is $`L`$-smooth reaches a factor or a
terminal public root by the final checkpoint. If it terminates sooner,
that earlier event already supplies the same factor-or-root alternative.
Thus intermediate checkpoints do not reduce the full-capture bound:

$$
s_N\ge\tfrac12\Pi_N(L),
$$

where $`\Pi_N(L)`$ is the raw probability of passing the source gate
and having an $`L`$-smooth point order at at least one prime factor.
No independence between the local smoothness events or between the
successive checkpoints is assumed. If $`\Pi_N(L)\gt0`$, independent epochs give

$$
\mathbb E T_N\le P_{\rm pre}(n,L)+\frac{2\mu_N(L)}{\Pi_N(L)},
$$

where $`P_{\rm pre}(n,L)`$ includes the once-only sieve and prime-power
list, and $`\mu_N(L)=O(n^3(\pi(L)+J+1))`$ includes each raw
epoch, including source rejections and failed group operations. Both
terms are bounded by the complete streamed cost above. An accepted-source probability may replace the raw one after including
the proved constant gate acceptance in the numerator.

## 5. What contracts, and what remains to be proved

For a fixed local group, if $`o_\ell(m)`$ is the odd part of the
order of $`C_m`$, then the update has the exact effect

$$
o_\ell(mu)=\frac{o_\ell(m)}{\gcd(o_\ell(m),u)}.
$$

Known odd prime-power factors of the residual point order are removed;
the public ladder handles its entire remaining two-primary part.
However, $`o_\ell(m)`$ is not an acquired integer, and the update
can leave it unchanged. Neither Hasse-interval support nor the universal
order-eight subgroup proves a quantitative decrease under the next
probe. The factor-four bound on the odd cofactor is a constant-bit
improvement, not an iterated exponent reduction.

To obtain a new factoring exponent, one still needs a paid selection
rule whose residual-order contraction or capture probability is proved
under the actual public history. The current streamed implementation
removes repeated work and the expanded annihilator integer. It does
not supply that probability bound or a smaller-input recurrence.

For the actual fresh source, the [small-cutoff estimate](full-two-sylow-smooth-capture-bound.md)
now bounds $`\Pi_N(n^{g(n)})`$ above by
$`\exp(-\Omega(n/(g(n)\log n)))`$ on balanced semiprimes when
$`(g(n)\log n)^2=o(n)`$. Thus an inverse-polynomial rate for this
smooth-order event is excluded at the intended slow cutoffs. Any main
prefix built only from odd multipliers supported on primes at most a
fixed $`L`$ can annihilate only an originally $`L`$-smooth local point.
Sections 4–5 of the same note further bound all factor exits of the
specified fixed schedules, including early gcds and cached helper
scalars, without assuming those scalars smooth. A new source or a
proved operation using fresh curve data is needed beyond that model;
general adaptive multiplier generators remain outside the bound.

## Finite formal scope

The companion [EllipticProbeCache.lean](../formalization/Wimmelbilder/EllipticProbeCache.lean) verifies the actual abelian-group
cache update, the half-scalar update with odd multipliers and literal
natural-number division, and the translation by a point killed by two.
Elliptic-curve acquisition, the composite-modulus gcd invariant, the
private-fiber law, residual-order identity and bit-cost analysis remain
the ordinary arguments stated here and in the full-capture note.

The three statements are `elliptic_probe_cache_update`,
`elliptic_probe_cache_half_update`, and
`elliptic_probe_cache_torsion_translate`. The pinned target check used
Lean 4.35.0 and all nine repository dependency revisions. All three
reports contain only standard Lean axioms; there were no warnings or
new dependency builds. Source SHA-256:

```text
85e53b201de1545b4ba9925afb4f6af982196d4fabf72e9c3d148acc4d602097
```

The target log is
`/private/tmp/wimmelbilder-elliptic-probe-cache-revised-check.log`,
SHA-256 `6226e828166a5e134a2f284ee0ad26307f3532d4c6fcd477a70286581fb25606`.

After copying to its canonical registered module path, the target was
checked again under `Wimmelbilder.EllipticProbeCache`; all three axiom
reports passed the same allowlist. The canonical-target log is
`/private/tmp/wimmelbilder-pr2-cache-canonical.log`, SHA-256
`92b29a9e208113991496d7651af2b68e847b92be3b98e6f45781817642946ffb`.
