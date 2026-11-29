# Character-band reciprocal kernel: checked scope

[`CharacterBandKernel.lean`](../formalization/Wimmelbilder/CharacterBandKernel.lean)
checks the exact finite algebra used in
[`bounded-bilinear-character-acquisition.md`](bounded-bilinear-character-acquisition.md).
It does not import or assume an analytic convergence estimate or a
lattice generating-function evaluator.

Over an arbitrary field, the source defines the actual quantities

$$
 w=\frac{z-z_0}{1-z_0},\qquad
 H_J(z)=(1-z_0)^{-1}\sum_{k=0}^{J}w^k.
$$

For $z_0\ne1$, this is the ordinary finite kernel
$\sum_{k=0}^{J}(z-z_0)^k/(1-z_0)^{k+1}$. The seven checked statements are:

1. `character_band_kernel_zero`: its initial value is $(1-z_0)^{-1}$.
2. `character_band_kernel_horner`: its actual finite sums satisfy

   $$
   H_{J+1}(z)=(1-z_0)^{-1}\bigl(1+(z-z_0)H_J(z)\bigr).
   $$

3. `character_band_kernel_telescope`: if $z_0\ne1$, then

   $$
   (1-z)H_J(z)=1-w^{J+1}.
   $$

   This follows from the actual finite geometric sum, not a supplied
   approximation or residual premise.
4. `character_band_kernel_residual`: if also $z\ne1$, then

   $$
   H_J(z)-(1-z)^{-1}=-\frac{w^{J+1}}{1-z}.
   $$

5. `character_band_polynomial_eval`: the source constructs an actual
   polynomial $P_J$ by the same Horner updates, starting with the
   constant polynomial $(1-z_0)^{-1}$, and proves $P_J(z)=H_J(z)$.
6. `character_band_polynomial_degree`: the constructed polynomial has
   natural degree at most $J$.
7. `character_band_weighted_power_sums`: for an arbitrary finite family
   of values $z_i$ and weights $v_i$, the retained weighted sum is
   exactly

   $$
   \sum_i v_i H_J(z_i)
   =\sum_{k\in\mathrm{supp}(P_J)}
        [X^k]P_J\;\sum_i v_i z_i^k.
   $$

   The source derives this from polynomial evaluation and finite-sum
   exchange. It does not assert independence of the original labels or
   replace correlated inputs with separate copies.

The field operations are totalized in Lean. The base, Horner and
polynomial statements remain algebraically valid at $z_0=1$ under that
convention; the reciprocal interpretation and the telescope/residual
theorems use the explicit nonzero-denominator guards above.

The ordinary application specializes to complex roots of unity on a
narrow residue band. Bounds on $|w|$, the number of bands, coefficient
sizes, the requested approximation error, and numerical guard bits are
not part of this source. Neither are the two-dimensional polygon,
Barvinok–Pommersheim construction, root-of-unity Laurent specialization,
bit complexity, or final multiplication-frequency contraction. The
checked Horner construction and degree bound supply their finite
polynomial dataflow; they do not by themselves prove those algorithms'
work bounds.

Validation: final cached target plus the existing registered umbrella,
session `42763`, exited zero. All seven axiom reports contain only
`propext`, `Classical.choice`, and `Quot.sound`; there were no warnings.
The check used pinned Lean 4.35.0 and existing package and
derivative-overlay artifacts, with `check_cached.MODULES` set only to
`('CharacterBandKernel',)`. No numerical observation or fresh dependency
build was executed. This does not claim a fresh rebuild of the whole
proof library or external source engine.

After registration, umbrella-only session `67908` exited zero, with
all 221 modules listed in both the registry and umbrella imports. It
reused their existing artifacts. The checked source has SHA-256
`e3bc0a40111dcdf3ac5090051dff39983113eafec1d207845dc21516ad46908c`.
