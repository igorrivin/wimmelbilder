# Lean scope for the joint parameter ledger

[JointParameterLedger.lean](../formalization/Wimmelbilder/JointParameterLedger.lean)
checks six public statements supporting the
[complete joint-parameter cost proof](joint-parameter-complete-descent.md).
It imports the existing `DegreeScaledLedger` module.

| Theorem | Checked conclusion |
| --- | --- |
| `joint_parameter_exact_values` | The selected degree scale, search exponent and three work coefficients satisfy their literal defining equations. |
| `joint_parameter_finite_margins` | Exact rational arithmetic verifies the coefficient, value-law, rational-density, incoming-mean, environment, cutoff and proposal-cap margins, together with the retained child-size comparison. |
| `joint_parameter_direct_work` | Each of the five direct-work coefficients lies strictly below $`72935/3`$, including the actual base exponent $`2000`$ and the reconstruction term. |
| `joint_parameter_child_comparisons` | The actual equations $`2\theta^3=1`$ and $`1471\lambda^3=1`$ imply that both recursive thresholds lie below the direct threshold. No ledger comparison is a premise. |
| `joint_parameter_ledger_threshold_iff` | At degree scale $`1/284`$, all three strict ledger comparisons hold exactly when $`C>72935/852`$. |
| `joint_parameter_ledger_integer_iff` | A natural comparison constant satisfies those comparisons exactly when it is at least $`86`$. |

The source law, smooth-number estimates, incoming moments, eventual
integer guards, recursive-call accounting and complete expected-work
bound are ordinary mathematical proofs in the linked note. Lean does
not infer these analytic statements from positive numerical margins.
The finite module also does not assert that the one-third growth
exponent has decreased.

The six statements passed the isolated pinned Lean 4.35.0 target check
without warnings. An independent literal mathematical review also
passed. Every axiom report contains only `propext`, `Classical.choice`
and `Quot.sound`. Existing dependency artifacts were reused; no
dependency was built or modified for this module.

| Artifact | SHA-256 |
| --- | --- |
| `JointParameterLedger.lean` | `4d4e02927e517ffc087d15080ad3072ff8b7559d9706203e8b1c60d14288ee41` |
| Pinned target log | `4e72df3573bd77bf3113461914cb802ee8f578ed55a0ec55a0a2be6bfd5a64e7` |

The local target log is
`/private/tmp/wimmelbilder-joint-parameter-ledger-pinned-check.log`.
With the repository's pinned toolchain and dependencies, the module
can be rebuilt by running:

```sh
lake build Wimmelbilder.JointParameterLedger
```

The 375-module registry and umbrella imports agree. A final umbrella-only
check passed with all nine dependency revisions verified and all checked
module artifacts present. It reused those artifacts and did not
recompile 375 modules or build new dependencies. The umbrella log is
`/private/tmp/wimmelbilder-joint-parameter-375-umbrella.log`, with SHA-256
`f5512e39a56f180038c4a253861a85809d37af21c7f7d5757e974fa50342da22`.
