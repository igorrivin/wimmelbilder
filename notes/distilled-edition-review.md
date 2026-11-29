# Review of the selected historical edition

Original PR head: `e9aaafb380265fc754c8641a09f33aeae42ac32b`.
Pull request: [selected edition, PR 1](https://github.com/sashakolpakov/wimmelbilder/pull/1).
Reference baseline: `5e9fff8bb3aeb3f6d0d9afb3630805e640f143f7`.
The edition in `clean/` selects the historical snapshot `a4af522`,
through reference-manuscript Section 237. It is a selected publication
of those routes, not the current mathematical critical path.

The audit below records the state at integration. Subsequent results
include the [order-fiber reader](order-fiber-square-readout.md) and
the [exact recurrence threshold](closed-descent-ledger-constant.md).
They were developed after this PR and are not gains supplied by its
reorganization. The [current roadmap](crown-jewel-critical-path.md)
records their effect on acquisition and readout.

The follow-up GitHub check found PR 1 merged at
`7d05ab89a5c81e0e4023cd803867616eb1c8ed31`, contained in the current
main branch, and no open pull request. The retained Lean log still
matches the SHA-256 recorded below. The unchanged proof library was
not recompiled for this follow-up.

For the present critical path, the later
[commuting-square matrix reader](commuting-square-representation-readout.md)
already acquires the full weighted Fourier-span root basis in
deterministic polynomial work on its written input. A source must
produce verified matrices from the public seed squares, preserve
the conditional independent private signs, and reach positive
computed root rank at a proved rate. If complete conditional mean
work is at most $\mu$ and that event has conditional probability at
least $\rho$, uniformly over reached histories, the bound is
$\mathbb E T_N\le 2\mu/\rho$. Controlling this ratio is the current
arithmetic task. The PR shortens access to earlier proofs; these
later readout reductions are separate mathematical developments.

## Lean refactor: checked

The checker, toolchain, Lake configuration and manifest were read
before execution. The manifest matches the PR-root dependency pins;
the checker verifies Lean 4.35.0 and every dependency Git revision.

All 55 moved source bodies are byte-identical to both their PR-root
originals and current reference originals after removing only import
lines. Internal imports are exactly the thematic renames; external
imports are unchanged. The dependency graph is closed and the
checking order is topological. This preserves 350 public theorem
or lemma declarations, 510 declarations in total, and all 345
explicit axiom-report commands.

An actual check started with no compiled objects in the clean output
tree. Session 75532 exited zero after checking all 55 renamed core
modules and all six umbrellas. All 345 axiom reports use only subsets
of `propext`, `Classical.choice` and `Quot.sound`. There were no
warnings, errors or `sorryAx` reports.

The check used existing pinned packages and the reference derivative
overlay. It performed no dependency download or build, numerical
experiment, or rerun of the unchanged reference library. No proof
source was edited during this review.

Saved log:
`/private/tmp/wimmelbilder-pr1-clean-lean-check.log`.
SHA-256:
`7cf90745df02b4a402ffdb753d1e8929266aef6f016209a84d92c00a2299809e`.
Detailed source comparison:
`/private/tmp/wimmelbilder-pr1-clean-source-audit.json`, SHA-256
`d96880671fc36609e937ac771435d52ab11e5e3877dc731824733ccef604ecc4`.

This establishes the renamed Lean library and preserved declarations.
It does not certify every manuscript summary or turn finite Python
checks into asymptotic proofs.

## Python checks and amended scope

The root reviewer reports that all six supplied suites passed:
`collars`, `binomial_selector`, `gaussian_polygons`,
`parity_and_tensors`, `close_prime_search` and `obstructions`.
The root also compared the four amended files' executable ASTs with
the PR head: they are identical after removing docstrings and
normalizing the Gaussian diagnostic key and error wording. Thus the
existing suite run exercises the same computations. This independent
review did not rerun the suites or perform timing experiments.

The amendments were checked against the actual loops:

- Both selector evaluators have $O(\ell)$ ring work: sequential block
  construction costs $O(b^2)$ and separate Horner evaluations cost
  $O(\ell)$. The factorial-block routine costs $O(B)$ ring work.
  The theoretical square-root bounds require fast products and
  multipoint evaluation absent here. `ring_ops` is diagnostic.
- The close-prime search uses $\widetilde O(\sqrt W+1)$ group work
  per draw. At the first covering width,

  $$
  \sqrt W=O\left(1+\sqrt{p+q-2\sqrt{pq}}\right)
         =O\left(1+\frac{q-p}{\sqrt p+\sqrt q}\right)
         =O\left(1+\frac{q-p}{N^{1/4}}\right).
  $$

  The code caps draws at 32 per width and can report failure;
  it does not supply an uncapped expected-completion guarantee.
- The literal Ryser routine recomputes row sums for every subset,
  costing $O(m^2 2^m)$ ring work. The Gray-code updates that give
  $O(m2^m)$ are not implemented.
- Gaussian parameters are rational but evaluation is floating point.
  The quadrature degree and truncated checks do not certify a
  whole-lattice error bound or implement the theoretical theta
  evaluator. The triangular shortcut recomputes only the real part;
  the defect Gaussian inspects nearby integers and drops underflow.

These amendments correctly separate executable work, finite checks
and the separately proved mathematical algorithms. The collar
$O(N^{1/3}\mathrm{poly}(n))$ result was already present before the PR
in [the refinement proof](adaptive-collar-refinement.md) and reference
Section 231; publishing it is not a new current complexity exponent.

## Complexity statement at integration

This section preserves the integration snapshot. The current reader
and source target are described above and in the linked roadmap.

The current [controlled-source reader](canonical-global-square-readout.md)
has $k=(s-1)/2$ pair parities and actual global squareclass rank $c$.
Write $\delta=\gcd(F'(1),N)$. Its joint score is

$$
 \theta=
 \mathbb E\left[
   \mathbf1_{\delta=1}\frac{2^{k-c}-1}{2^k-1}
 \right],
$$

with integrand zero on an earlier factor exit where no field was
acquired. If complete trial work has uniform conditional mean at most
$\mu$ and the reached-history scores have a uniform positive lower
bound $\theta$, then

$$
                            \mathbb E T_N\le\frac{2\mu}{\theta}.
$$

The rank $c$ is an analysis parameter, not an assumed computed input.
The missing estimate concerns this joint score; local eligibility and
the derivative gate's marginal law do not supply it.

The historical edition neither establishes that estimate nor changes
this conditional bound. It also does not improve or replace the
separately reviewed complete
[$L_N[1/3,200000]$ bound](retuned-descent-parameters.md).
The unconditional polynomial expected-time objective remains open.

## Final mathematical and presentation review: passed

Corrected PR head: `4a96fdc560235d7f0436e4b9eb62ef986571ddf6`.
Merged into `main` as `7d05ab89a5c81e0e4023cd803867616eb1c8ed31`.
The mathematical reviewer, scope reviewer and root reviewer accepted
the corrected statements with no remaining finding. The manuscript now
includes the selector's odd-tail and denominator cases, the correct
close-prime gap identity, explicit oracle acquisition costs, and the
restricted scope of the fixed-chart obstruction. The polygon argument
uses a linear number of constant-facet pieces rather than assuming a
constant number for an arbitrary polygon. Analytic acquisition proofs
and external inputs have explicit references; finite Lean cores are
identified separately from ordinary runtime and probability arguments.

The Markdown and LaTeX both carry the requested date, **Thanksgiving,
2026**, and distinguish the selected snapshot from the current
development. Markdown math, relative links and whitespace checks passed.
The final PDF has 13 pages and was rebuilt twice with `pdflatex`, with
no warnings, overfull boxes or unresolved references. Both the authoring
reviewer and root visually inspected its title, comparison table and
selector recurrence pages.

Final source and artifact SHA-256 values:

| Artifact | SHA-256 |
|---|---|
| Markdown | `2eca2adcebe21239ca4183f8f8ead39da3f87e8a8a6b0ded86a0c066a1005781` |
| LaTeX | `4d8be763d8a875fa0a15c47be14500864243bf0007d0b822dd71c2bb4b378870` |
| PDF | `d61dbfd4d36e68946d940ec1aa5cef7ade9baebd0ff76fb1049a7089804d3179` |
