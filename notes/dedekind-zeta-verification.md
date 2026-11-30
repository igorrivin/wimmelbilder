# Verification of the external Dedekind-zeta input

The supplied-field kernel uses only the universal Dedekind-zeta
nonvanishing theorem of [Cureton–Thorner, Theorem 1.1](https://hexagonmath.org/pdf/2610.00200v2).
This record separates its mathematical meaning, fresh compilation,
and compiled axiom dependencies from our ordinary analytic transfer.

**Verified:** the semantic review, fresh 5,500-module build, closed
canonical statement assignment and all three compiled axiom checks
passed. The original build process and the strict receipt validator
both exited successfully. Each reported axiom set is exactly
`propext`, `Classical.choice`, and `Quot.sound`.

## Pinned inputs

The external source is
[AxiomMath/DedekindZetaZeroFree at 09afbb4](https://github.com/AxiomMath/DedekindZetaZeroFree/tree/09afbb4ce6570c1615d58509dc197fc9f0956b7d).
Its exact revision is `09afbb4ce6570c1615d58509dc197fc9f0956b7d`.
The compiler is the official Lean **4.35.0-rc3**, commit
`470d5ce1400764999581fd26d5d72b00d990b0f4`, distinct from this
repository's Lean 4.35.0 compiler.

The official Darwin ARM64 release archive has SHA-256
`967fb9ca8d0c0441c4a72e5d8140208260d0ab6ccf7e7dcf0cc63c54ffbff95c`.
The extracted compiler executable has SHA-256
`d1d9c26a539f54fe839d2aa7760bf1ac1dd76a30b26e2c9684bebf2900038fcf`.

The [pinned manifest](https://github.com/AxiomMath/DedekindZetaZeroFree/blob/09afbb4ce6570c1615d58509dc197fc9f0956b7d/lake-manifest.json)
specifies Mathlib `0493595ecd5da8ef14742febab99728f98e948e8` and
all auxiliary package revisions. The adapted class-field development
is a path dependency inside that same pinned repository. TauCeti is
listed in the manifest but has no imported module in the used closure.

Independent file checks compared 5,544 external project/vendor files
and 9,317 Mathlib files against their pinned Git trees, with zero
mismatches. The eight auxiliary package revisions and clean tracked
sources were checked separately. Official pinned Mathlib and auxiliary
cache artifacts are inputs; we do not claim to rebuild those packages.

## Meaning of the checked declaration

`DedekindZetaZeroFree.dedekindZeta_ne_zero` quantifies over every field
with `NumberField K`. It supplies a function holomorphic on
$`\mathbb C\setminus\{1\}`$, agreeing with Mathlib's
`NumberField.dedekindZeta K` for $`\Re s\gt1`$, and nonzero for
$`\Re s\gt31/32`$ away from one. These fractions are real divisions.
There is no RH, GRH, degree bound, discriminant bound, normality
condition, or unproved analytic estimate in the theorem's hypotheses.

Mathlib's series counts actual integral ideals of each norm. Agreement
in its convergence half-plane therefore refers to the usual Dedekind
zeta function. The project proves uniqueness of the holomorphic
continuation on the punctured plane by the identity theorem. The
existential function cannot choose unrelated values in the strip.
The cyclotomic extension and abelian descent are internal constructions;
they do not restrict the supplied number field.

The target proposition was separately compiled with only
`Mathlib.NumberTheory.NumberField.DedekindZeta` imported. This freezes
the entire universal statement, including its instances, notation and
zeta definition, before any external project module is imported. A
later wrapper imports `DedekindZetaZeroFree.Main`, copies the literal
solution declaration, and assigns it to that closed target proposition.
Project-local notation or instances cannot weaken the precompiled target.
The solution statement was also compared with the pinned challenge.
The unused Hecke corollary and challenge placeholders are outside this
check.

## Source-trust review and fresh build

The corrected import inventory contains **3,842 project modules and
1,658 vendored modules**. All 5,500 passed fresh compilation.
Every import resolves. Project and vendor modules are interleaved in
dependency order, using their actual source roots and compiler options.

A source review found no project/vendor custom axiom, admitted proof,
unsafe proof declaration, native decision proof, external implementation,
or kernel-check bypass. Seven opaque declarations have explicit proof
bodies. Six command blocks generate standard equation or congruence
lemmas; their Lean APIs replay the generated declarations through the
kernel. Three local reducibility settings unfold actual adele
definitions. These observations support, but do not replace, the final
compiled transitive axiom reports.

The fresh build uses the exact release candidate and six workers.
Project options are `autoImplicit=false` and
`relaxedAutoImplicit=false`. Vendor options are their recorded
elaboration/printing/linter options. No source or compiler patch is
used. The runner hashes all selected source files and does not skip
existing project outputs.

After the core build, the wrapper successfully assigned the theorem to
the independently compiled closed target and printed the declaration
and all three reports:

```lean
#print DedekindZetaZeroFree.main
#print axioms DedekindZetaZeroFree.main
#print axioms DedekindZetaZeroFree.dedekindZeta_ne_zero
#print axioms DedekindZetaZeroFree.Quantitative.dedekindZeta_ne_zero
```

Each actual axiom set was exactly `propext`, `Classical.choice`, and
`Quot.sound`. A separate validator required exactly one report for each
declaration, rejected every other axiom, checked the complete-build and
successful-probe markers, and rechecked the frozen audit sources. It
returned `PASS` with no errors. A successful process exit alone would
not suffice: `#print axioms` reports other axioms rather than rejecting
them.

## Reproduction

A portable fresh-checkout replay uses the pinned manifest and toolchain:

```sh
git clone https://github.com/AxiomMath/DedekindZetaZeroFree.git zeta-replay
cd zeta-replay
git checkout --detach 09afbb4ce6570c1615d58509dc197fc9f0956b7d
elan toolchain install leanprover/lean4:v4.35.0-rc3
lake exe cache get
lake build +DedekindZetaZeroFree.Main
```

First save `ZetaCanonicalTarget.lean` and compile it with
`lake env lean -o .lake/build/lib/lean/ZetaCanonicalTarget.olean ZetaCanonicalTarget.lean`:

```lean
import Mathlib.NumberTheory.NumberField.DedekindZeta

namespace PinnedZetaAudit

def Statement (K : Type) [Field K] [NumberField K] : Prop :=
    ∃ f : ℂ → ℂ, DifferentiableOn ℂ f ({1}ᶜ : Set ℂ) ∧
      (∀ s, 1 < s.re → f s = NumberField.dedekindZeta K s) ∧
      ∀ s, 31 / 32 < s.re → s ≠ 1 → f s ≠ 0

def UniversalStatement : Prop :=
  ∀ (K : Type) [Field K] [NumberField K], Statement K

end PinnedZetaAudit
```

Save this wrapper as `CoreAudit.lean` and run
`lake env lean CoreAudit.lean`:

```lean
import ZetaCanonicalTarget
import DedekindZetaZeroFree.Main

namespace DedekindZetaZeroFree

theorem main (K : Type) [Field K] [NumberField K] :
    ∃ f : ℂ → ℂ, DifferentiableOn ℂ f ({1}ᶜ : Set ℂ) ∧
      (∀ s, 1 < s.re → f s = NumberField.dedekindZeta K s) ∧
      ∀ s, 31 / 32 < s.re → s ≠ 1 → f s ≠ 0 := by
  exact DedekindZetaZeroFree.dedekindZeta_ne_zero K

end DedekindZetaZeroFree

example : _root_.PinnedZetaAudit.UniversalStatement :=
  @_root_.DedekindZetaZeroFree.main

set_option pp.universes true in
#print DedekindZetaZeroFree.main
#print axioms DedekindZetaZeroFree.main
#print axioms DedekindZetaZeroFree.dedekindZeta_ne_zero
#print axioms DedekindZetaZeroFree.Quantitative.dedekindZeta_ne_zero
```

The actual local run uses a dependency scheduler with the same pinned
source roots and per-package options. Its frozen inputs are:

```text
e97f65aa7dd583f9d874e4956c3c43455e381e384297280c67cf0dc47747a5aa  zeta-build-pinned-core.py
27a189508458b8c0ae2cc57ac3cebd66869de0c862db2d4d93e9b3427aec1c0e  zeta-core-import-closure-corrected.json
1e1cedaef163b5eb1f5e5c1bcb037b93914a631746e60549a13eb0e1aa4ab1b0  ZetaCanonicalTarget.lean
8d8828f25c49e8e4214df805aa53a136fc1f90da6b435bcfe7936bcdd42b5adc  ZetaPinnedCoreAudit.lean
6040494320ac1de3fa285868c46b53ff5323455d60c6f164bad7b50c5f5c4ce6  zeta-upstream-statement-equality.json
```

These files are recorded under `/private/tmp/`. The completed source
build took 14,374.86 seconds. The original process, canonical assignment,
axiom probe and strict validator all exited with status zero. The frozen
final receipts are:

```text
db267e5d361ecd191c670eb3663b8d8e0c1572e3df1e4b16cc0e626a817dbe06  zeta-core-build.log
7bee18e0413343353315f3d95b714bf8ed4edc945a224ba43cdd7709c39e7446  zeta-pinned-core-axioms.log
7ab080ab050545bff5f6ecee75b49a4677d8d1a0eb24f975c27389462eeeac52  zeta-pinned-core-axioms-receipt.json
b991eb0815e0aa07a8ca43dc010d4abb372632b30856c34a16bd052af949cba9  zeta-core-build-terminal-result.json
```

The three literal reports in the raw log are:

```text
'DedekindZetaZeroFree.main' depends on axioms: [propext, Classical.choice, Quot.sound]
'DedekindZetaZeroFree.dedekindZeta_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'DedekindZetaZeroFree.Quantitative.dedekindZeta_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The standalone canonical target compiled successfully, with no output.
Its command, search path, exit status and artifact hash are recorded in
`/private/tmp/zeta-canonical-target-command-receipt.json`. The search
path includes the project output directory, but that directory contains
no `Mathlib` modules and the target imports no project/vendor module.
The canonical artifact SHA-256 is
`91f41a585d5c0f863242a92982bd3e8c3e8af8fd2bb4753b406ade1773bf00d8`.
The later assignment of the external theorem to this same closed target
also passed, as did its compiled axiom reports. Independent final
readback checked the raw reports and their hashes against the structured
receipt and the actual terminal result.

## What incorporation establishes

The [smoothed estimate](smoothed-prime-ideal-estimate.md) independently
proves the implication from the zero-free hypothesis with constant
20 and cutoff $`(64\Lambda)^{64}`$. Its contour, zero-sum and
prime-ideal arguments remain ordinary mathematics. The
[local formal scope](polynomial-kernel-formalization.md) identifies
five finite Lean claims and their separate compiler checks.

Verification of the external theorem supplies the hypothesis of that
analytic argument. It does not formalize the entire supplied-field
algorithm, acquire useful factoring relations, or lower the complete
factoring exponent.
