# Formal scope of the original-seed square anchor

The [ordinary construction](original-seed-square-anchor-source.md)
acquires a totally complex field, an integral original-seed atom and
explicit square-ideal helper records in polynomial expected work.
Its helper probes have square-root-size recursive operands. An acquired
original-row relation transports the retained root to a short signed
integer. No useful-hit or stopping rate is proved.

## The two finite claims

[DividedDifferenceSeed.lean](../formalization/Wimmelbilder/DividedDifferenceSeed.lean)
proves two statements over any commutative ring, so they apply to
composite residue rings as well as fields.

`divided_difference_seed_derivative` starts from the literal polynomial
identity

$$
S^2-Q^df(T)=(r-QT)W(T),
$$

an acquired inverse of $`Q`$, $`r=Qg`$ and $`d\ge1`$. It differentiates
that identity and derives

$$
W(g)=Q^{d-1}f'(g).
$$

The selected value of $`W`$ is a conclusion, not an assumption.
The integer construction of the divided difference and the prescribed
derivative are supplied by the ordinary algorithm.

`divided_difference_seed_root_readout` starts from $`y^2=w`$ and
$`Rw=1`$. It derives both inverse identities and the original root:

$$
y(Ry)=(Ry)y=1,\qquad (Ry)^2=R.
$$

The proof therefore constructs the inverse explicitly. It does not
assume that an arbitrary square root has already been inverted.

## Ordinary scope

The following parts are proved in the linked ordinary note and reused
source proofs, rather than asserted by these two finite lemmas:

- deterministic point construction and its small determinant factors;
- the prime samplers, all rejected proposals and their expected costs;
- square-root CRT on the unfactored large anchor values;
- exact carries, degree and coefficient-height bounds, and positivity;
- the written-order ideal certificates and integral trace-dual evaluation;
- preservation of the supplied private-root law and the short-square transition;
- the callback-size guards and the complete component invoice.

The [polynomial supplied-field reader](polynomial-number-field-square-kernel.md)
has its own proof and [verification scope](polynomial-kernel-formalization.md).
It reads supplied elements; it does not ensure that their kernel contains
the original row. The optional finite-image comparison retains its
distinct-semiprime and fresh full-fiber hypotheses. No source hit rate,
general ideal-presentation transfer, or complete factoring bound is
formalized or assumed here.

## Pinned verification

The canonical module passed Lean 4.35.0 with all nine repository
dependency revisions checked. Both actual axiom reports contain only
standard axioms: the derivative lemma uses `propext`, `Classical.choice`
and `Quot.sound`; the root-readout lemma uses only `propext`.
There were no warnings, placeholders, source patches or new dependency
builds. The source received independent literal mathematical reviews.

Source SHA-256 values at the module-396 publication:
The later common-interval sampler sharpens the ordinary height bound;
the Lean source and these verification artifacts are unchanged.

```text
326b455970130de31e9f09e645f982e17cd754fe3832bdbb32eda0225cd5c8d8  DividedDifferenceSeed.lean
ab5cd5b0bd38ca07a5acd1106f1a6e2e290c4330669e5b3b1a38a244672f2186  original-seed-square-anchor-source.md
```

Canonical target log:
`/private/tmp/wimmelbilder-divided-difference-seed-canonical-check.log`,
SHA-256
`728ed230f5b6afc5370e7e7e15a64967a84608dcdf107dfee76977c800f23f01`.
The canonical artifact
`.lake/build/lib/lean/Wimmelbilder/DividedDifferenceSeed.olean`
has SHA-256
`38196c6be5937702effa22774b38dd677feac69faa9dbe17dfbc5afd86ddd4fc`.

The 396-module umbrella passed with all nine pins from an isolated
snapshot containing exactly the registered sources. It reused the
checked targets and dependencies; no external project was imported.
Its log is `/private/tmp/wimmelbilder-original-seed-396-umbrella.log`,
SHA-256
`9270c5d306cf37506f727d496b5f0066731641961e95f604e40aa517faf3699b`.
The checked umbrella source and registry have SHA-256 values
`5da3dcb63bad8a068b8ffe1bc602d6e25d8a6d499936644624f927681bff2e4d`
and
`7223ccc44efddbc79da2f1f712cba20b0c9a1b9f62758becc6333820853c4c0e`.
