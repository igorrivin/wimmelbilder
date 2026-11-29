# Checked square-zero marking and first-moment readout

[`SquareZeroMarkedMoment.lean`](../formalization/Wimmelbilder/SquareZeroMarkedMoment.lean)
proves the finite algebra used by the
[one-contraction factor-moment adapter](one-contraction-factor-moment.md).
It imports the existing `SquareZeroContraction` product expansion rather
than assuming a marked contraction formula.

Eight statements cover the following actual identities. All index sets
are finite. Assignment labels preserve multiplicity, and all local
entries and marks may depend on the same complete assignment.

1. In a commutative ring, if $\epsilon^2=0$, then

   $$
   \prod_{i\in s}(1+\epsilon d_i)
   =1+\epsilon\sum_{i\in s}d_i.
   $$

2. For arbitrary ring-valued assignment weights $w_\omega$, the
   weighted contraction is

   $$
   \sum_\omega w_\omega\prod_{i\in s}(1+\epsilon d_{i,\omega})
   =\sum_\omega w_\omega
   +\epsilon\sum_\omega w_\omega\sum_{i\in s}d_{i,\omega}.
   $$

3. The same identity is derived when each actual local factor is
   replaced by $a_{i,\omega}(1+\epsilon d_{i,\omega})$, with
   $w_\omega=\prod_{i\in s}a_{i,\omega}$. No division, positivity,
   independence or unit-entry condition is used.

4. For the numerical ring $\mathbb Z/(R^2)\mathbb Z$, the source
   proves $(Rb)(Rc)=0$ from the modulus, for every natural $R$.
   The formal $R=0$ case also holds because its correction scalar is
   zero; it is not used for digit decoding.
5. Substitution into the actual local-factor contraction gives its
   base value plus $R$ times its weighted marked moment modulo $R^2$,
   without a supplied square-zero hypothesis.
6. If $R>0$ and $c<R$, then $(c+Rm)/R=m$ in natural-number division.
7. If $c<R$ and $m<R$, then $c+Rm<R^2$ and consequently
   $(c+Rm)\bmod R^2=c+Rm$. The strict bound is derived inside the proof.
8. With $R>0$, $c<R$ and $m<R$, the canonical representative of
   $c+Rm$ in `ZMod (R ^ 2)`,
   divided by $R$, is exactly $m$.

Empty factor and assignment sets retain their literal finite-product
and finite-sum meanings. Repeated values are not deduplicated when
they have different labels. The first five statements are ring
identities; they make no probability or approximation assertion.

The intended ordinary specialization has $c=4$,
$m=\sigma_1(N)=1+N+p+q$ and $R=2^{n+3}$. The source does not import
the external multiplication network, prove its four-solution theorem,
assign ownership of input digits, construct the marked tables, or
prove the bounds on this particular $m$. Those are ordinary adapter
steps. Nor does it prove that an exact integer evaluator is
ring-generic: the adapter uses the existing integer evaluator on
written canonical-residue tables and reduces its integer output.
Source compatibility, table acquisition, output-bit costs, the
half-rate bound and factor recovery from $p+q$ remain ordinary.

Validation: pinned cached target plus unchanged registered umbrella
session `28842` completed with exit 0 and no warnings. All eight axiom
reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.
No numerical experiment or fresh dependency build was performed. The
local log is
`/private/tmp/wimmelbilder-square-zero-marked-moment-final-check.log`.

After registration, the updated umbrella importing all 237 proof modules
passed the pinned cached check in session `22737`, exit 0. Both final
source/scope pairs also passed independent mathematical review. No
numerical observation or fresh dependency build was involved.
