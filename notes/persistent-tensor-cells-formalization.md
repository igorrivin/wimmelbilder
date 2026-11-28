# Checked persistent tensor-cell ledger

[PersistentTensorCells.lean](../formalization/Wimmelbilder/PersistentTensorCells.lean)
contains seven finite combinatorial statements. They concern actual
address sets $E\times(B\times B)$, where $E$ labels retained rows and $B$
labels basis functions.

The checked results give their cardinality, monotonicity, the disjoint
old-row/new-column versus new-row/all-column decomposition, its exact
cardinality, and the one-step additive identity. Induction then proves
that new addresses over a nested finite trace telescope to the final
joint address count minus its initial count. A final theorem bounds
supplied per-stage costs by an explicit other-work sum plus a constant
charge per fresh address. It does not discard that other-work sum.

These statements certify the allocation part of
[the persistent-prefix cost argument](persistent-prefix-tensor-cost.md).
They do not certify a Gaussian-elimination implementation, a functional
basis acquisition, a bound on repeated writes, an arithmetic profile
moment or a fingerprint sampling law. Stable coordinate identifiers and
the separately charged reductions/provenance are ordinary implementation
requirements.

The pinned target and registered 136-module umbrella passed in session
93322. Earlier target attempts exposed two elaboration issues: explicit
product notation was needed for cardinality/membership rewrites, with an
ordered-sum import, and an explicit lambda was needed in one displayed
sum in the cost proof. Those were repaired without changing the theorem
statements. The successful check reports only `propext`,
`Classical.choice` and `Quot.sound` for all seven declarations.

No numerical observation, producer call, arithmetic-reference call or
fresh dependency build accompanied this formalization.
