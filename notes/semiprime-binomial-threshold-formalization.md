# Checked low binomial coefficients and nilpotent perturbations

[SemiprimeBinomialThreshold.lean](../formalization/Wimmelbilder/SemiprimeBinomialThreshold.lean)
checks the low-degree vanishing used in the
[nilpotent separator analysis](nilpotent-frobenius-separator-thresholds.md).
The coefficients are actual natural binomial coefficients.

For a prime $p\mid N$ and $0<k<p$, the source derives
$p\mid\binom Nk$. It uses

$$
                  N\binom{N-1}{k-1}=k\binom Nk
$$

and prime cancellation, including the zero upper-argument case. For
distinct primes $p<q$ it then combines the two divisibilities to obtain
$pq\mid\binom{pq}{k}$ whenever $0<k<p$.

The actual finite jet has coefficient zero at index zero and coefficient
$\binom Nj\bmod N$ at every positive index $j<d$. The source proves
that this whole function is zero when $N=pq$ and $d\le p$, including
the empty-jet case.

More generally, in any commutative semiring $R$ with $N=0$ in $R$, it
proves

$$
              z^d=0,\quad d\le p
              \quad\Longrightarrow\quad (x+z)^N=x^N.
$$

This is derived by the actual binomial expansion: positive indices below
$d$ have zero coefficients, and indices at least $d$ have zero powers
of $z$. No field structure, prime characteristic, or final perturbation
identity is supplied as a premise. The specialization $(1+z)^N=1$ is
also checked.

The exact first nonzero coefficient at degree $p$, the separate prime-field
rank formulas, the full residue-product formulas, their factor-separating
gcds, and every acquisition or complexity claim remain ordinary. The
finite jet is a mathematical object; its definition is not an algorithm
for listing exponentially many coefficients.

Validation: final target check **38521** and the unchanged registered
umbrella exited zero. All five reported declarations use only subsets
of `propext`, `Classical.choice` and `Quot.sound`. There were no warnings,
new dependency builds or numerical observations. An earlier three-claim
target **63093** passed; the first draft **45913** had two tactic/name
errors that were corrected before either successful check.

Integration: module 203 is registered. The updated umbrella passed cached
session **64207**, exit zero, against the checked targets. No numerical
observations or fresh dependency builds were involved.
