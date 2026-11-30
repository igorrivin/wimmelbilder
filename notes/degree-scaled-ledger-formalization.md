# Lean scope for the smaller-degree ledger

[DegreeScaledLedger.lean](../formalization/Wimmelbilder/DegreeScaledLedger.lean)
checks the finite algebra in the
[degree-retuning proof](smaller-degree-complete-descent.md).
It imports the existing BroadBandLedger module.

For a positive scale $a$, the literal three scaled comparisons at
$C$ are equivalent to the previous comparisons at $C/a$.
Under the actual equations for the two child-size parameters,
$2\theta^3=1$ and $1471\lambda^3=1$, the coordinate threshold
$a(9344/3)/(1-\theta)$ dominates the other two. The scaled
comparisons hold exactly above that threshold.

At $a=1/10$, the module derives $1509<C<1510$ for the threshold,
and proves that a natural-number comparison constant works exactly
when it is at least 1510. A final theorem checks the exact rational
margins used for coefficient height, rational density, incoming means,
value-law transfer, cutoff decrease and the retained search cap,
together with $(1/10)^3=1/1000$.

These are six checked theorem declarations. They do not assume the
ledger comparisons as premises. The source distributions, smooth-number
estimates, propagation, eventual passage of the integer guards and
complete expected-work recurrence are proved in ordinary mathematics
in the linked note and its pinned references.

The target-only check used the repository's pinned Lean 4.35.0 and
existing dependency cache. It exited successfully on the first run,
without warnings. Every printed axiom report lists only
`propext`, `Classical.choice` and `Quot.sound`.

- Source SHA-256:
  `a2ce160bb9cc59fe412313160888faea946345e57cf0aa08b9824e20dc285601`.
- Check log: `/private/tmp/wimmelbilder-degree-scaled-ledger-check.log`.
- Log SHA-256:
  `4568f6a32d13d8c1e908cc7b09a725c82e697f0e29a28c40ead87f80015fcfbf`.
