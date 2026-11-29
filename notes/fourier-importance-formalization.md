# Single-frequency importance sampling: checked scope

[`FourierImportance.lean`](../formalization/Wimmelbilder/FourierImportance.lean)
checks the finite estimator inequality used in
[`fourier-readout-acquisition.md`](fourier-readout-acquisition.md).
It is formulated over a linearly ordered field, so it applies in
particular to real-valued readouts. No analytic Fourier or probability
library is imported, and no arithmetic lower bound is a premise.

Let $I$ be the actual finite index type, with $m=|I|>0$. Let
$q_i>0$ and $\sum_iq_i=1$, and let $X_i$ be arbitrary real values.
The source defines

$$
 Y_i=\frac{X_i}{m q_i},\qquad
 \mu=\frac1m\sum_iX_i.
$$

Its five checked statements derive:

1. `fourier_importance_mean`: $\sum_iq_iY_i=\mu$. The finite
   cancellation identity itself needs only positive $q_i$ and $m>0$;
   normalization makes this sum an expectation.
2. `fourier_importance_second_moment`:

   $$
   \sum_iq_iY_i^2=\frac1{m^2}\sum_i\frac{X_i^2}{q_i}.
   $$

3. `fourier_importance_second_moment_lower`:

   $$
   \sum_iq_iY_i^2\ge
        \left(\frac1m\sum_i|X_i|\right)^2.
   $$

   The proof applies the cached finite Engel form of Cauchy–Schwarz to
   the actual arrays $|X_i|$ and $q_i$, then uses their normalization.
   It does not assume a second-moment lower bound or introduce square
   roots as extra data.
4. `fourier_importance_variance_identity`:

   $$
   \sum_iq_i(Y_i-\mu)^2=\sum_iq_iY_i^2-\mu^2.
   $$

   This follows by expanding the actual squares and substituting the
   derived mean and $\sum_iq_i=1$.
5. `fourier_importance_variance_lower`:

   $$
   \sum_iq_i(Y_i-\mu)^2\ge
       \left(\frac1m\sum_i|X_i|\right)^2-\mu^2.
   $$

The proof covers every positive proposal array, without any assumption
that acquiring or sampling it is cheap. It is an inequality for the
specified single-index estimator. It is not a lower bound for arbitrary
statistics, exact block averages, joint-frequency contractions, control
variates, or factoring algorithms.

Strict positivity is a checked hypothesis at every original index. An
extension that assigns probability zero only where $X_i=0$ needs a
separate omission or limiting argument while retaining the original
normalization $m$; it is not asserted by this source. The finite real
formulation also does not claim a complex-norm theorem. The ordinary
application supplies $X_i$ as a real part of an actual Fourier readout.

The Fourier coefficient witness for a large uniform L1 norm, its
arithmetic construction, any use of Bertrand's theorem, and quantitative
sampling or work conclusions remain ordinary. So does the distinction
between the exact mathematical entry and a numerically acquired
approximation. This source proves only the displayed finite identities
and inequalities.

Validation: final cached target plus the existing registered umbrella,
session `44130`, exited zero. All five axiom reports contain only
`propext`, `Classical.choice`, and `Quot.sound`; there were no warnings.
The check used pinned Lean 4.35.0 and existing package and
derivative-overlay artifacts, with `check_cached.MODULES` set only to
`('FourierImportance',)`. No numerical observation or fresh dependency
build was executed. This is not a fresh rebuild of the whole proof
library or external source engine.

After registration, umbrella-only session `64120` exited zero, with
all 222 modules listed in both the registry and umbrella imports. It
reused their existing artifacts. The checked source has SHA-256
`855411395c5995216e5f09e03fe721ff940cacb1c259e1dce7cae2d27cc3fcbb`.
