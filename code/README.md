# Numerical experiments

These are self-contained extractions of the mathematical experiments. They import no files from the original working archive. Use Python 3.10 or newer; native runs require the version of `python-flint` pinned in `requirements.txt`.

From the repository root:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r code/requirements.txt
```

## Small checks and input certificates

```sh
python code/order_stream.py smoke
python code/order_stream.py check-fixtures
python code/feedback.py smoke
python code/feedback.py sprint-checks
python code/power_collision_checks.py
python code/relation_graph.py check
python code/trace_power_selector.py check
python code/image_collision_pool.py check
python code/image_collision_forest.py check
python code/subgroup_image_distribution.py check
python code/jacobi_subgroup_sampler.py check
python code/projective_collision_pool.py check
python code/local_collision_mass.py
python code/torus_source.py check
python code/weighted_sum_search.py check
python code/gap_cost.py
python code/fixtures/orders-completion-checks.py
```

The order smoke checks and prime-certificate checker use only Python's standard library. Feedback computation uses FLINT. The completion checks enumerate finite cyclic models, including adversarial sample selection and history-dependent accepted-relation batches. Finite checks support diagnosis; the notes state the general proofs separately.

The standard-library [trace selector](trace_power_selector.py) implements a sample-dependent exponent and both scalar gcd exits. Its [saved exact checks](results/trace-selector-checks.json) retain all 51,720 unit sources from two declared models, including every miss, and verify the conditional-fiber counts against direct modular arithmetic. The [probability proof](../notes/adaptive-power-selection.md) is analytical; these small enumerations are not an estimate of its asymptotic success rate.

The standard-library [image collision pool](image_collision_pool.py) chooses one pair using only a complete table of power images. Its [saved checks](results/image-collision-pool-checks.json) verify exact unit and raw-sampling laws, all conditional kernel fibers in the declared small models, fixed seeds, and resource exits. A polynomial image-size bound remains a premise of the [expected-time conclusion](../notes/image-collision-pool.md).

The separate [image collision forest](image_collision_forest.py) fixes every shared-anchor ratio from the images before executing readouts. Its [saved checks](results/image-collision-forest-checks.json) verify the joint kernel law, nonnegative occupancy recurrence, exact raw law, and expected readout count. The [proof](../notes/image-collision-forest.md) charges the full pool and retains the same image-size premise.

The standard-library [subgroup image checks](subgroup_image_distribution.py) enumerate bounded finite linear spaces and literal modular subgroups. Their [saved results](results/subgroup-image-distribution-checks.json) verify the full subspace law, character-conditioned laws, relative power classes and guards. No factorization probability is inferred from those diagnostic enumerations.

[jacobi_subgroup_sampler.py](jacobi_subgroup_sampler.py) provides two different outputs: a uniformly sampled constrained matrix image, using shared block product tables, and an exact character kernel, using positive pivot corrections. Its [checks](results/jacobi-subgroup-checks.json) compare both with literal group generation and retain product counts, missing pivots, raw factors and caps. Neither subgroup output is advertised as a factor or an annihilator.

## Actual 2048- and 4096-bit runs

[projective_collision_pool.py](projective_collision_pool.py) checks exact local equality-partition laws, including a fixed chart anchor, and provides an affine derivative/product-tree readout with whole-modulus refinement. The [saved finite checks](results/projective-collision-checks.json) compare it with direct pair gcds. This reference uses sequential deduplication and schoolbook polynomial arithmetic; it does not implement the fast polynomial backend used in the theoretical bound.

```sh
python code/order_stream.py large --bits 4096 --recipe geometric61 --draws 1 --output code/results/orders-replay.local.json
python code/feedback.py verify-archive --all --output code/results/feedback-check.local.json
python code/feedback.py large --bits all --output code/results/feedback-replay.local.json
python code/jacobi_subgroup_sampler.py large --output code/results/jacobi-subgroup-replay.local.json
python code/projective_collision_pool.py large --output code/results/projective-collision-replay.local.json
python code/torus_source.py large --output code/results/torus-source-replay.local.json
```

Use `--help` on each command for the available parameters. Order-stream runs default to all saturation steps; `--steps` explicitly requests an incomplete prefix. `--compare-final` additionally materializes and charges the final exponent. Feedback `large` replays the declared trajectories and size sweep. Generated `*.local.json` files are ignored by Git so these examples do not overwrite the historical records.

The constructed semiprimes and their primality certificates are in `fixtures/`. Their factors are available for certification and explicitly named diagnostics. Public source compilation, modular streaming, and coefficient-feedback routines receive only the modulus and public parameters.

The [saved character-subgroup size checks](results/jacobi-subgroup-large.json) use the same public moduli and one predeclared raw generator list per size. They measure subgroup construction only. The exact-kernel routine uses no inversions and exactly one multiplication per Jacobi-negative input generator; its output is different from the sampled matrix image. These observations stay outside the theoretical manuscript.

## Saved results and scope

[local_collision_mass.py](local_collision_mass.py) enumerates finite weighted joint tables, rejection masks and sample pools to check the exact marginal-square identities and second moments. [torus_source.py](torus_source.py) implements public quadratic norm-one draws, fixed binary powers and coefficient gcd readouts. Its local-field enumerations are diagnostics and are not inputs to the public routines. Their probability interpretations are specified in the working notes.

The [torus size controls](results/torus-source-large.json) retain two fixed raw source draws at each input size, under both unfiltered and negative-character variants. They charge all eight executed powers, including repeated arithmetic on the same inputs. The deterministic discriminant scan is capped at 256 candidates and is a fixture choice; the theoretical polynomial-cost acquisition uses random rejection. Every recorded pair readout missed. These records remain outside the manuscript.

The [projective-pool size controls](results/projective-collision-large.json) contain 32 predeclared affine residues per large modulus. Both completed without a factor; every outcome is retained. They measure small explicit pool readouts and do not establish a factorization rate or a fast asymptotic bound. They remain outside the manuscript.

- `orders-historical.json` and `feedback-historical.json` retain historical measurements and all relevant outcomes.
- `orders-extraction-check.json`, `feedback-extraction-checks.json`, and `feedback-portable-rerun.json` record checks of the portable extraction separately from the earlier timings.
- `orders-completion-checks.json` and `feedback-sprint-checks.json` record bounded mechanism checks from the mathematical sprint.

The order extraction reproduced three selected large traces exactly. The feedback extraction reproduced all 42 archived large acquisitions, including coefficients, transport, character patterns, and tested minor values. The portable feedback reader directly enumerates the complete coefficient and within-block two-by-two-minor family; historical timings of the older optimized reader are not attributed to this implementation.

The archived order-source, feedback, projective and torus experiments found no factor. This does not establish a general impossibility. Exact probability bounds for the fixed order-source recipes, and the different scope of dependent feedback, are explained in [the notes](../notes/research-status.md).

## Adaptive prime-sum search

The standard-library [weighted_sum_search.py](weighted_sum_search.py)
implements first-hit order guards, sorted global baby/giant matches,
checked discriminants and doubled public windows. It takes no factors or
gap as input. `window_exhausted` means only the stated interval was
completed; table and raw-draw caps instead return `resource_limit`.
The theoretical fifth-root fallback is not implemented in this file.

```sh
python code/weighted_sum_search.py check
python code/weighted_sum_search.py large --output code/results/weighted-sum-close-replay.local.json
python code/weighted_sum_search.py large --fixture code/fixtures/orders-inputs.json --max-width 4096 --seeds 20261127 --output code/results/weighted-sum-original-replay.local.json
python code/build_weighted_close_fixtures.py --output code/fixtures/weighted-close-rebuilt.local.json
```

The final command needs FLINT for construction-only probable-prime
screening. Its selected inputs have explicit primality certificates;
those certificates, not the screen, prove primality. The search itself
uses Python integers. Fixed seeds give reproducible controls; the
probability theorem assumes independent uniform raw draws.

The [close-input results](results/weighted-sum-close-large.json) contain
two seeds at each actual size, 2048 and 4096 bits, with every run
returning checked factors. These inputs were deliberately constructed
with close primes. The [original-input controls](results/weighted-sum-original-large.json)
retain two bounded misses on the earlier inputs. All outcomes, operation
counts and interpretation are in the [working note](../notes/weighted-sum-search.md),
outside the theoretical manuscript. These controls verify the implemented
gap-dependent branch and make no claim of general polynomial complexity.

Numerical arithmetic, prime-certificate checks, and wall-clock measurements are distinct from the kernel-checked algebra in [formalization](../formalization/README.md).

## Affine-parity contraction and precision controls

The standard-library gauge compiler and shared rollback Gaussian evaluator
have separate interfaces. The former recognizes compatible local basis
choices; the latter computes an exact modulo-four contraction when every
local odd support is affine. An unsupported support or resource cap does
not mean the contraction is zero.

```sh
python3 code/affine_gauge_search.py
python3 code/affine_mod4_contraction.py checks
python3 code/affine_mod4_contraction.py large
python3 code/cauchy_precision_probe.py
```

Saved results are [gauge checks](results/affine-gauge-search-checks.json),
[literal contraction comparisons](results/affine-mod4-checks.json),
[connected size controls](results/affine-mod4-large.json), and
[fixed-precision checks](results/cauchy-precision-probe-checks.json).
The connected controls have 2048 or 4096 Boolean variables and independently
known counts. They are not runs on factoring inputs. The Cauchy probe is
a bounded exact-rational calculation for the specific recovery interface
in [the precision note](../notes/precision-preserving-recovery.md).

The [contraction proof and cost accounting](../notes/affine-mod4-contraction.md)
and [reciprocal arithmetic frontier](../notes/arithmetic-parity-frontier.md)
identify what remains before this evaluator could answer factor-prefix
queries. No such general arithmetic representation is currently supplied.

The [shared-modulus probe](modular_conjunction_probe.py) compares actual
intersection counts with products of separate counts, verifies the small
CRT permutation-rank identities, and computes symbolic state dimensions
at 2048/4096-bit range bounds. It does not allocate the large state spaces
or attempt factorization.

```sh
python3 code/modular_conjunction_probe.py --output code/results/modular-conjunction-replay.local.json
```

Its saved [exact controls](results/modular-conjunction-checks.json) accompany
the [tensorCSP review](../notes/tensorcsp-residue-review.md).

## Parity recovery and two arithmetic evaluators

[parity_factor_recovery.py](parity_factor_recovery.py) recovers a factor
from a supplied parity callback using at most `2*N.bit_length()-1` queries,
each with at most two unary first-factor pins. It checks the final divisor.
Its standalone tests use charged literal enumeration; they are not an
efficient general counter.

[shared_residue_network.py](shared_residue_network.py) constructs actual
shared-digit residue and interval constraints, then performs capped exact
variable elimination modulo two or four. It supplies the callback for a
small end-to-end factor-recovery control. All disconnected scalar factors
and declared unused variables are counted. Its 2048/4096-bit records are
architecture descriptors only, without large tensor allocations or
factorization attempts.

[boolean_linear_closure.py](boolean_linear_closure.py) builds a parsimonious
quadratic multiplication circuit for one factor-length class. It computes
all affine consequences in its stated degree space and substitutes them.
It gives an exact count on contradiction or after verifying at most two
remaining candidates. Stalls and resource caps give no count.

```sh
python3 code/parity_factor_recovery.py --output code/results/parity-factor-recovery-replay.local.json
python3 code/shared_residue_network.py --output code/results/shared-residue-network-replay.local.json
python3 code/boolean_linear_closure.py --output code/results/boolean-linear-closure-replay.local.json
```

The saved [protocol checks](results/parity-factor-recovery-checks.json),
[residue-network checks](results/shared-residue-network-checks.json), and
[closure checks](results/boolean-linear-closure-checks.json) retain all
declared outcomes. The [parity reduction](../notes/parity-isolation.md),
[residue representation](../notes/shared-residue-network.md), and
[closure derivation](../notes/boolean-linear-closure.md) state the respective
proofs and remaining complexity premises. Numerical observations remain
outside the theoretical manuscript.

## Shared moments, alternative adders and streamed column equations

[residue_moment_contraction.py](residue_moment_contraction.py) executes two
packed-coefficient contractions on the shared-residue network: first all
bit moments, then one selected mixed-moment row. It checks full algebra
elements for zero and charges coefficient bit work and storage. The saved
[moment checks](results/residue-moment-checks.json) include an actual
two-pass small-factor readout and scalar-query comparisons on the same
network order. The larger coefficients and unchanged width remain charged.

[adder_presentations.py](adder_presentations.py) compares expanded and
direct quadratic adders on declared compression trees, including four
fixed sampling seeds. It imports the existing closure producer unchanged.
A separate readout projects the acquired affine space onto first-factor
bits and checks distinct candidate divisors and their unique circuit
extensions. The [saved grid](results/adder-presentation-checks.json)
retains closure stalls/caps separately from completed projected counts.
Bounded enumeration success is not a general rank-distribution theorem.

[carry_column_system.py](carry_column_system.py) streams a sparse quadratic
column system with binary carry variables. The coefficient modulus is
large enough to enforce exact bounded integer columns; it is distinct
from the target count modulus. [Small checks](results/carry-column-checks.json)
verify unique carry extensions. The [large records](results/carry-column-large.json)
actually acquire all coefficients on the existing 2048/4096-bit inputs,
one column at a time. Existing factors are used only to check the equations.
These runs do not search for factors or evaluate counts.

```sh
python3 code/residue_moment_contraction.py checks --output code/results/residue-moment-replay.local.json
python3 code/adder_presentations.py --output code/results/adder-presentation-replay.local.json
python3 code/carry_column_system.py checks --output code/results/carry-column-replay.local.json
python3 code/carry_column_system.py large --output code/results/carry-column-large-replay.local.json
```

See the [moment](../notes/residue-moment-contraction.md),
[presentation](../notes/adder-presentations.md), and
[column-system](../notes/carry-column-system.md) notes for proof scopes,
costs and remaining construction targets.

## Carry-window states and reverse differentiation

[carry_window_counter.py](carry_window_counter.py) eliminates the carry
variables algebraically, then counts Boolean assignments by restricting
the resulting quadratic residue predicates. Exact binary-trie keys
preserve suffix counts and branch multiplicities. State, transition,
term, storage and depth caps return inconclusive. The
[saved controls](results/carry-window-checks.json) distinguish early
rejection from nonterminal sharing; they establish no sharing gain on
the declared models. The [window note](../notes/carry-window-counter.md)
gives the exact counter and its cost in terms of visited states.

[reverse_moment_contraction.py](reverse_moment_contraction.py) acquires a
formal arithmetic DAG for the shared-residue network with one polynomial
weight per observed bit. A forward/reverse evaluation over the field gives
all first moments; a second over two-bit dual coefficients gives the
selected mixed row. Acquisition work, wire tables, graph indices and
forward/reverse tapes are charged separately. The
[saved checks](results/reverse-moment-checks.json) compare full formal
polynomials, packed moments and literal counts, including a small checked
factor readout. The [reverse note](../notes/reverse-moment-contraction.md)
states the improvement in readout cost and the unresolved acquisition cost.

```sh
python3 code/carry_window_counter.py --output code/results/carry-window-replay.local.json
python3 code/reverse_moment_contraction.py checks --output code/results/reverse-moment-replay.local.json
```

Both suites are bounded small controls. They introduce no new large-input
factoring results. The theoretical low-interleaved residual-state bound
appears in Section 33 of the
[manuscript](../manuscript/conditional-annihilators-and-feedback.md).

## Affine case inference and sampled directions

[affine_case_closure.py](affine_case_closure.py) retains the original
quadratic system, computes sound projected covers for both Boolean cases,
and installs only affine consequences of their union. It accepts bit
splits or general affine masks and charges cumulative closure and Gaussian
work. The [case checks](results/affine-case-checks.json) compare baseline
and final candidate covers under the same divisor budget, retaining all
stalls and caps.

[affine_direction_sampler.py](affine_direction_sampler.py) samples a
nonconstant linear form on a supplied affine cover by ambient rejection.
Its [exact finite checks](results/affine-direction-checks.json) verify
equal fibers and stopped-source laws. Its
[large controls](results/affine-direction-large.json) actually sample
directions on public odd-word covers for the existing 2048/4096-bit inputs.
They perform no branch refutation or factor search.
[random_affine_case_probe.py](random_affine_case_probe.py) applies declared
fresh ambient masks to the small multiplier grid; its
[records](results/random-affine-case-checks.json) distinguish geometric
empty halves from empty halves that the algebra actually proves.

[shared_case_matrix.py](shared_case_matrix.py) retains one inherited-degree
matrix basis and rolls back only the pivots introduced by each affine pin.
The [matrix checks](results/shared-case-matrix-checks.json) compare every
branch space with an independent fresh matrix, charging public preprocessing
and one subsequent refresh separately. The
[algebraic controls](case_split_examples.py) and their
[records](results/case-split-examples.json) exhibit new correlations and
check explicit Boolean certificates. They do not establish arithmetic
completeness.

```sh
python3 code/affine_case_closure.py --output code/results/affine-case-replay.local.json
python3 code/affine_direction_sampler.py checks --output code/results/affine-direction-replay.local.json
python3 code/affine_direction_sampler.py large --output code/results/affine-direction-large-replay.local.json
python3 code/random_affine_case_probe.py --output code/results/random-affine-case-replay.local.json
python3 code/shared_case_matrix.py --output code/results/shared-case-matrix-replay.local.json
python3 code/case_split_examples.py --output code/results/case-split-examples-replay.local.json
```

The [case note](../notes/affine-case-closure.md),
[probability note](../notes/random-affine-refutation.md), and
[shared-matrix derivations](../notes/case-split-derivations.md) separate
proved inference and sampling laws from the unproved useful-refutation rate.

## Sparse selectors and retained internal affine relations

[sparse_case_closure.py](sparse_case_closure.py) recomputes independent
observed coordinates after each update and samples uniformly from their
singleton/pair-XOR catalogue. Its [saved checks](results/sparse-case-checks.json)
include exact finite sampling laws, all declared closure trials, atomic
resource exits, and 2048/4096-coordinate sampler controls. Those large
controls sample forms; they do not solve multiplication equations.

[sparse_case_catalog.py](sparse_case_catalog.py) evaluates every form on two
fixed covers, with each trial starting from the same publicly acquired
state. Its [records](results/sparse-case-catalog-checks.json) distinguish
geometrically empty halves from those actually refuted. The separate
[full-hull comparison](full_affine_case_probe.py) retains internal equations
as well as observed ones; its [records](results/full-affine-case-checks.json)
preserve sound partial charts when the declared operation cap is reached.

[iterated_case_pool.py](iterated_case_pool.py) pools common full-variable
rows, lifts them through an anchored affine chart, and refreshes the
immutable original equations. The [declared comparison](results/iterated-case-pool-checks.json)
contains both the fixed-three and sparse-catalogue paths. The same
per-call limits stop the [direct-input probe](iterated_case_direct_probe.py)
at a matrix-merge preflight; its [resource records](results/iterated-case-direct-checks.json)
are retained separately.

[batched_case_pool.py](batched_case_pool.py) groups the full catalogue into
batches of at most eight forms on the same residual system, then merges
all acquired rows before one refresh. Its
[checks](results/batched-case-pool-checks.json) compare batched and whole
row spaces and charge every repeated base, union and refresh. The
declared arithmetic runs complete their matrix calls under the existing
caps and eventually stall. No general progress theorem follows from
these bounded successes or stalls.

```sh
python3 code/sparse_case_closure.py --output code/results/sparse-case-replay.local.json
python3 code/sparse_case_catalog.py --output code/results/sparse-case-catalog-replay.local.json
python3 code/full_affine_case_probe.py --output code/results/full-affine-case-replay.local.json
python3 code/iterated_case_pool.py --output code/results/iterated-case-pool-replay.local.json
python3 code/iterated_case_direct_probe.py --output code/results/iterated-case-direct-replay.local.json
python3 code/batched_case_pool.py --output code/results/batched-case-pool-replay.local.json
```

The [sparse law](../notes/sparse-case-closure.md),
[acquisition target](../notes/sparse-acquisition-path.md),
[iterated chart identities](../notes/iterated-case-pool.md), and
[batching note](../notes/batched-case-pool.md) state the proofs and costs.
All numerical outcomes remain in working notes and saved records.

## Normal-form caching and a larger cubic consequence space

[cached_case_matrix.py](cached_case_matrix.py) computes the same inherited
branch spaces from a shared table of reduced pin templates. Its
[checks](results/cached-case-matrix-checks.json) compare exact row spans
on all256 two-generator systems in two variables and five declared
arithmetic batches. Template construction uses fewer term operations;
XOR work increases on this grid. The
[note](../notes/cached-case-matrix.md) records both costs and the unchanged
inference scope, including an interruption after a completed split.

[cubic_affine_quotient.py](cubic_affine_quotient.py) computes the full
affine part of M3 on two previously stalled residual charts. Its
explicit new degree-three caps include source-row witnesses and their
independent expansion. The [saved pass](results/cubic-affine-quotient-checks.json)
finds three new affine equations and records the larger quadratic spaces.
It rejects nonzero generators of degree below two, whose multiplier
budgets would require additional rows in this interface.

[cubic_affine_refresh.py](cubic_affine_refresh.py) separately installs
those certified affine equations and executes one old-budget degree-two
refresh. The [continuation records](results/cubic-affine-refresh-checks.json)
retain prior acquisition costs, fresh certificate replay, and the same
16-candidate readout before and after. Internal dimensions decrease;
factor-image ranks remain five. Neither continuation completes a readout.

```sh
python3 code/cached_case_matrix.py --output code/results/cached-case-matrix-replay.local.json
python3 code/cubic_affine_quotient.py --output code/results/cubic-affine-quotient-replay.local.json
python3 code/cubic_affine_refresh.py --output code/results/cubic-affine-refresh-replay.local.json
```

The [cubic-space proof](../notes/cubic-affine-quotient.md),
[continuation scope](../notes/cubic-affine-refresh.md), and
[quadratic saturation target](../notes/quadratic-case-saturation.md)
distinguish this implemented one-pass calculation from repeated retention
of every new quadratic. A polynomial number of strict row-space increases
is proved for the latter operator; its arithmetic completeness remains open.

## Persistent quadratic saturation and independent certificates

[quadratic_saturation.py](quadratic_saturation.py) retains one cubic
echelon table, queues every new quadratic pivot once, and inserts all its
variable multiples. Each successful insertion has an acyclic derivation
from earlier rows. The [results](results/quadratic-saturation-checks.json)
bind a compressed [proof trace](results/quadratic-saturation-proofs.json.gz).
Both declared arithmetic continuations produce rank-one factor images
and checked factor pairs. The canonical queue completes; seed zero
retains its unchanged XOR-cap exit.

[check_quadratic_saturation.py](check_quadratic_saturation.py) uses
independent polynomial and Gaussian code. Its
[audit](results/quadratic-saturation-audit.json) reconstructs the entire
public chart acquisition, replays every retained-row certificate and
checks completed queue products. It also verifies a separate two-point
evaluation-kernel certificate of quadratic stability for both outputs,
including the capped producer. The distinction is explained in the
[experiment](../notes/quadratic-saturation-experiment.md) and
[audit](../notes/quadratic-saturation-audit.md) notes.

The 2048/4096-bit controls in this audit compute exact circuit-size and
dense-matrix bounds only. They allocate no large matrices and perform no
large factorization or saturation attempt. These representation-dependent
bounds remain separate from the small completed arithmetic runs.

```sh
python3 code/quadratic_saturation.py --output code/results/quadratic-saturation-replay.local.json --proof-output code/results/quadratic-saturation-proofs.local.json.gz
python3 code/check_quadratic_saturation.py --input code/results/quadratic-saturation-replay.local.json --output code/results/quadratic-saturation-audit.local.json
```

The [incremental proof](../notes/incremental-quadratic-saturation.md)
gives a conservative fixed-chart bound of `Õ(V^9)` after initial basis
acquisition. Arithmetic completeness remains open. The
[stronger cubic rule](../notes/cubic-degree-drop.md) is a separate proved
construction target and is not implemented by this worklist.

## Fresh public family with active columns and early readout

[early_quadratic_family.py](early_quadratic_family.py) starts from each
public integer, factor-length class and tree seed, builds a fresh direct
multiplier and degree-two prefix, then runs a quadratic worklist with
append-only cubic columns. Each new nonconstant affine pivot triggers the
same projected readout with a 16-candidate cap. The
[declared results](results/early-quadratic-family-checks.json) retain all
sixteen trials: four baseline factors, six new early factors and six
inconclusive resource exits. None of these arithmetic worklists exhausts
its queue. All twelve worklist
[proof files](results/early-quadratic-family-proofs) are bound by digest
and size in the result file.

[check_early_quadratic_family.py](check_early_quadratic_family.py) imports
the earlier independent auditor as a primitive library, with its digest
bound, and imports no producer. The
[audit](results/early-quadratic-family-audit.json) independently reconstructs
the direct circuits and prefixes, replays dynamic columns and acyclic
row certificates, checks the exact readout schedule and verifies candidate
division and original equations. Four generic completed controls compare
the low space with full-universe saturation under two cubic orders.
The 2048/4096-bit controls remain exact size calculations only.

The [fixture builder](build_quadratic_family_inputs.py) records the fixed
first/next/largest-prime recipe and exact divisor certificates in
[the fixture](fixtures/quadratic-family-inputs.json). Its factors are
input certificates and after-result diagnostics, not public algorithm
arguments. Optional finite Lean prime/product certificates are described
in [the formalization instructions](../formalization/README.md).

Reproduce into separate local artifacts:

```sh
python3 code/build_quadratic_family_inputs.py --output code/fixtures/quadratic-family-inputs-replay.local.json
python3 code/early_quadratic_family.py --output code/results/early-quadratic-family-replay.local.json --proof-directory code/results/early-quadratic-family-proofs.local
python3 code/check_early_quadratic_family.py --input code/results/early-quadratic-family-replay.local.json --output code/results/early-quadratic-family-audit.local.json
```

To audit the committed artifacts without recomputing the producer, omit
`--input` from the last command. The
[family note](../notes/early-quadratic-family.md) records every cap and
outcome; the [audit note](../notes/early-quadratic-family-audit.md) states
verification scope. The [early-readout proof](../notes/early-quadratic-readout.md)
compares one continued trajectory and does not claim dominance between
different capped runs. Geometric affine refreshes and the flatness solver
in the new mathematical notes are not implemented by this program.

## Flat-quotient completion

[flat_quotient_completion.py](flat_quotient_completion.py) accepts an
already flat quadratic Boolean space, constructs coordinate operators on
its affine quotient, and closes their alias, idempotence and commutator
defects. It returns exactly the least quadratic fixed point, as proved
in [the completion note](../notes/flat-quotient-completion.md). This
bounded prototype is separate from the arithmetic worklists; it does not
acquire flatness or implement the general joint-eigenspace readout.

The [controls](results/flat-quotient-completion-checks.json) contain 4,405
comparisons with independent repeated saturation and literal Boolean
solution counts, including noncanonical affine sections, empty systems,
zero-variable cases and a nonempty example requiring alias defects.
Nonflat input is explicitly rejected.

```sh
python3 code/flat_quotient_completion.py --output code/results/flat-quotient-completion-replay.local.json
```

## Quadratic projection onto factor bits

[boundary_quadratic_probe.py](boundary_quadratic_probe.py) acquires the
exact kernel of the factor-bit quadratic substitution modulo a certified
partial source space. It retains all those boundary relations, eliminates
their affine equations, and completes quadratic saturation in at most
seven residual variables in this declared probe. A readout uses either
the existing sixteen-candidate affine cover or implemented joint-eigenspace
splitting of a flat quotient. Literal enumeration afterward is diagnostic
and does not supply readout candidates.

The [records](results/boundary-quadratic-probe-checks.json) retain six
previous successes and six inconclusive continuations. One successful
source has its affine projection reduced from rank four to two. None of
the arithmetic boundary spaces becomes flat. Generic full-affine-rank
models separately check that the operator readout produces only the
`V+1` zero/unit points, plus empty and alias-defect controls.

This is a separate continuation of paid source computations, including
their old capped work. Dimensions and generated-row counts are recorded;
complete new bit-operation or physical-memory measurements are not
claimed. The [probe note](../notes/boundary-quadratic-probe.md) and
[projection theorem](../notes/boundary-quadratic-projection.md) distinguish
the finite results from the unresolved acquisition probability.

```sh
python3 code/boundary_quadratic_probe.py --output code/results/boundary-quadratic-probe-replay.local.json
```

The separate [boundary auditor](check_boundary_quadratic_probe.py)
reconstructs the twelve committed traces without calling the producer.
Its [results](results/boundary-quadratic-probe-audit.json) also include
sixty small operator-readout checks against literal solution sets. Audit
the committed records with:

```sh
python3 code/check_boundary_quadratic_probe.py --output code/results/boundary-quadratic-probe-audit-replay.local.json
```

## Geometric refreshes with cumulative budgets

[geometric_quadratic_family.py](geometric_quadratic_family.py) runs the
same sixteen public inputs with a new fixed refresh rule. After a missed
readout, it eliminates all known affine equations when the remaining
dimension is at most seven eighths of the current one. Every low quadratic
and any not-yet-inserted initial generator is substituted into the next
phase. Phase work, transition work and retained history consume aggregate
budgets rather than receiving fresh allowances at each restart.

The [compressed results](results/geometric-quadratic-family-checks.json.gz) and bound
phase proof files are checked by
[check_geometric_quadratic_family.py](check_geometric_quadratic_family.py).
Its [audit](results/geometric-quadratic-family-audit.json) reconstructs
the source acquisition, each phase's row certificates, exact refresh
triggers, inherited quadratic space, chart composition and cumulative
ledger. The [family](../notes/geometric-quadratic-family.md) and
[audit](../notes/geometric-quadratic-family-audit.md) notes preserve all
old/new statuses, the separately charged repeated baseline driver call,
and the bounded temporary-allocation ordering limitation of the executed
source. Those details are part of this recorded implementation.

The [packaging manifest](results/geometric-quadratic-family-manifest.json)
binds both the unchanged JSON payload and its lossless gzip encoding.
[package_geometric_result.py](package_geometric_result.py) performs only
this packaging, with no numerical run. The auditor accepts raw JSON or
gzip and defaults to the committed compressed artifact. It verifies the
manifest for that default artifact; local fresh replays bind their own
payloads independently.

```sh
python3 code/geometric_quadratic_family.py --output code/results/geometric-quadratic-family-replay.local.json --proof-directory code/results/geometric-quadratic-family-proofs.local
python3 code/check_geometric_quadratic_family.py --input code/results/geometric-quadratic-family-replay.local.json --output code/results/geometric-quadratic-family-audit.local.json
```

## Fixed-degree flat completion

[degree_flat_completion.py](degree_flat_completion.py) implements bounded
degree-$D$ closure, exact flat-quotient repair, and joint-eigenspace point
readout. All three phases have separate resource ledgers and explicit
incomplete statuses. The [independent checker](check_degree_flat_completion.py)
compares them with repeated degree closure and literal Boolean zero sets.
Its [saved controls](results/degree-flat-completion-checks.json) contain
236 cases, including 234 flat inputs, 217 nontrivial repairs and 73
nonliteral unit sections, plus sixteen resource exits. Exact large-input
dimensions are recorded without allocating those matrices.

The [proof and scope](../notes/degree-flat-completion.md) distinguish
fixed-degree polynomial completion from acquiring useful arithmetic
relations. Selected bit-work and logical array bounds do not measure
all Python operations or allocator memory.

```sh
python3 code/check_degree_flat_completion.py --output code/results/degree-flat-completion-replay.local.json
```

## Divided-Frobenius column streams

[valuation_column_stream.py](valuation_column_stream.py) acquires one
public carry-column equation and streams its first divided-defect parity
polynomial. The [declared six runs](results/valuation-column-declaration.json)
use columns zero, middle and last on the existing 2048/4096-bit fixtures.
The [results](results/valuation-column-large.json) and
[experiment note](../notes/valuation-column-stream.md) record source
acquisition, emitted terms, hash bytes, logical payload, actual time, and
separate diagnostic evaluation. The middle streams emit 524,802 and
2,098,178 terms. No factor search or consequence closure is performed.

Small checks cover 31 columns and 11,312 assignments, with independent
integer expansion, source equality and five resource controls.

```sh
python3 code/valuation_column_stream.py checks --output code/results/valuation-column-checks.local.json
python3 code/valuation_column_stream.py declare --output code/results/valuation-column-declaration.local.json
python3 -u code/valuation_column_stream.py large --declaration code/results/valuation-column-declaration.local.json --output code/results/valuation-column-large.local.json
```

## Cubic projection from the full retained source

[higher_boundary_completion.py](higher_boundary_completion.py) reconstructs
the entire retained cubic space from each of four declared geometric caps,
uniformly adds any pending initial quadratics, and acquires the exact
degree-three preimage on the first-factor bits. Missing cubic coordinates
remain explicit residual coordinates. Every image and kernel vector has
a source witness. Degree-three boundary closure, flat repair and readout
use separate declared ledgers.

All four new boundary closures complete but remain nonflat, with no new
factor. Two source spaces give genuinely new cubic boundary information;
one yields a new quadratic after eligible multiplication. The
[producer note](../notes/higher-boundary-completion.md) records the exact
relations, changed spectral candidate bound and cumulative costs.

[check_higher_boundary_completion.py](check_higher_boundary_completion.py)
independently reconstructs the four source DAGs, exact kernels and
completed boundary spaces. Its
[audit](../notes/higher-boundary-completion-audit.md) includes literal
boundary zeros only as bounded diagnostics, never as public readout.
The old global cap statuses remain unchanged.

```sh
python3 code/higher_boundary_completion.py --small-only
python3 code/higher_boundary_completion.py --output code/results/higher-boundary-completion-replay.local.json
python3 code/check_higher_boundary_completion.py --output code/results/higher-boundary-completion-audit-replay.local.json
```

## Shared restricted-pivot updates

[check_restricted_pivot_update.py](check_restricted_pivot_update.py) checks
the two dynamic kernel updates in the
[improved eligible-cubic plan](../notes/eligible-cubic-implementation-plan.md).
It exhausts binary matrices up to three rows and three columns with all
admissible update choices, plus 128 fixed larger matrices. The
[record](results/restricted-pivot-update-checks.json) contains 817 matrices
and 46,900 updates. Each verifies the matrix identity, invertible coefficient
transformation, systematic pivots, exact fresh-elimination kernel, old
kernel transport and at most one new kernel direction.

This implements the bounded algebraic primitive; the full persistent
eligible-cubic arithmetic engine remains to be implemented. Row-operation
counts are distinct from full bit costs, which also charge the coefficient
transformations and source rows.

```sh
python3 code/check_restricted_pivot_update.py --output code/results/restricted-pivot-update-checks.local.json
```

## One shared-separator tensor contraction

[shared_boundary_tensor.py](shared_boundary_tensor.py) extracts the two
previously identified cubic equations from the frozen canonical source14
preimage. It contracts two eight-entry tables on their three common bits,
giving 84 from 64 local evaluations and eight products. The
[record](results/shared-boundary-tensor-checks.json) binds extraction,
local validity masks, costs and comparison with the earlier independent
count. It performs no new full seven-bit assignment enumeration.

The [note](../notes/shared-boundary-tensor.md) retains the shared-variable
semantics, separately charged source acquisition and the accidental
agreement with the product of marginal probabilities on this fixture.
This is an exact sharing example, not a factor readout or general width
bound. The generic contraction identity and supplied table contraction
are checked in Lean.

```sh
python3 code/shared_boundary_tensor.py --output code/results/shared-boundary-tensor-checks.local.json
```

## Reusing conditional moments for all small pin sets

[shared_boundary_moments.py](shared_boundary_moments.py) reuses the saved
local validity masks to obtain 29 moments and all 99 restrictions of at
most two observed bits. Its [record](results/shared-boundary-moments-checks.json)
charges 48 private-mask intersections/popcounts, 154 conditional products
and additions, and 21 additions/91 subtractions for query recovery.
It performs no new cubic or full-domain assignment evaluations.

The [independent auditor](check_shared_boundary_moments.py) reconstructs
the masks and moments, checks the conditional counts, and compares all
29 moments and 99 queries with a separately charged 128-word literal
audit. The [producer](../notes/shared-boundary-moments.md) and
[audit](../notes/shared-boundary-moments-audit.md) notes distinguish the
84-word boundary relaxation from the original factor solutions.

```sh
python3 code/shared_boundary_moments.py --output code/results/shared-boundary-moments-checks.local.json
python3 code/check_shared_boundary_moments.py --output code/results/shared-boundary-moments-audit.local.json
```

## Four-state quotient with exact fiber sums

[shared_boundary_syndrome.py](shared_boundary_syndrome.py) implements the
fixed two-form quotient of the three shared bits. Seven local messages
descend pointwise; the private mixed-message exception is pushed by an
exact fiber sum. All 29 moments and 99 queries are preserved. Its
[independent checker](check_shared_boundary_syndrome.py) verifies fiber
identities, pin multiplicities, all outputs and selected counters against
the previously certified eight-state result.

The [experiment note](../notes/shared-boundary-syndrome.md) records 110
conditional products instead of 154, with 40 doublings and additional
quotient acquisition charged. No total-runtime improvement is inferred.
Neither producer nor new auditor enumerates the full seven-bit domain.

```sh
python3 code/shared_boundary_syndrome.py --output code/results/shared-boundary-syndrome-checks.local.json
python3 code/check_shared_boundary_syndrome.py --output code/results/shared-boundary-syndrome-audit.local.json
```

## Prefix parity as a supplied-oracle reduction

[check_prefix_parity_reduction.py](check_prefix_parity_reduction.py)
checks the public dyadic-block and singleton-prefix recovery procedure.
The [record](results/prefix-parity-reduction-checks.json) covers 300
small distinct odd semiprimes and complete-prefix controls. Its
2048/4096-bit cases explicitly simulate the oracle with already supplied
fixture factors. They verify the reduction and query bound, not
acquisition of a polynomial-time oracle. See
[the audit](../notes/prefix-parity-reduction-audit.md).

    python3 code/check_prefix_parity_reduction.py --output code/results/prefix-parity-reduction-checks.local.json

## Exact pinned bilinear-column counts

[check_bilinear_column_counts.py](check_bilinear_column_counts.py)
checks the signed-product formula against literal small counts and an
independent two-state recurrence. The [record](results/bilinear-column-counts-checks.json)
covers every ternary pin pattern through four disjoint operand pairs,
plus fixed patterns on columns with 2048 and 4096 Boolean inputs.
Those large checks compute the column's exact counts without enumerating
its full domain. They are neither full multiplication counts nor
factorization runs. The
[audit](../notes/bilinear-column-counts-audit.md) separates output bit
lengths, arithmetic work and validation.

    python3 code/check_bilinear_column_counts.py --output code/results/bilinear-column-counts-checks.local.json

## Exact quadratic-phase compiler on complete circuits

[quadratic_phase_compiler.py](quadratic_phase_compiler.py) represents
messages as exact sums of affine-supported quadratic phases. Affine
preprocessing preserves unique pivot extensions; bucket joins consume
all factors using the eliminated variable. Caps return an inconclusive
status without a count. Fraction arithmetic, source acquisition and
actual substitution work retain their separate scope.

[run_quadratic_phase_compiler.py](run_quadratic_phase_compiler.py) uses a
saved declaration and fixed direct-adder sources, two fixed orders and
all at-most-two interior-bit pins. Its
[record](results/quadratic-phase-compiler-runs.json) contains 44 completed
small counts and two retained stress caps. The
[independent audit](check_quadratic_phase_compiler.py) checks every local
term operation against literal boundary values, complete small quadratic
systems, resource behavior and the full saved arithmetic replay.
See [the results note](../notes/quadratic-phase-compiler-runs.md) for what
affine preprocessing resolves before the phase operations begin.

    python3 code/run_quadratic_phase_compiler.py --output code/results/quadratic-phase-compiler-runs.local.json
    python3 code/check_quadratic_phase_compiler.py --output code/results/quadratic-phase-compiler-audit.local.json

The alternative [positive affine compiler](rank_two_affine_compiler.py)
certifies each rank-two source decomposition and preserves integer
multiplicities after projection. Its same-suite comparison and
[independent audit](../notes/rank-two-affine-compiler-audit.md) are recorded.
The original phase compiler and saved baseline remain unchanged.

    python3 code/run_rank_two_affine_compiler.py --output code/results/rank-two-affine-compiler-runs.local.json
    python3 code/check_rank_two_affine_compiler.py --output code/results/rank-two-affine-compiler-audit.local.json

The saved record also discloses an initial full run followed by a driver
serialization correction and rerun; the audit accounts for both attempts.

The [parallel-coset variant](parallel_coset_compiler.py) also merges
distinct equal-weight parallel supports. It checks the retained-list
cap after exact streaming reductions; incoming terms and normalization
scratch space are additional. Its fixed scaling declaration includes
source-building work, original caps and all outcomes. The separate
large-descriptor checks are affine linear-algebra controls, not large
semiprime factorization runs.

    python3 code/run_parallel_coset_compiler.py --declaration code/results/parallel-coset-declaration.json --output code/results/parallel-coset-runs.local.json
    python3 code/run_affine_descriptor_controls.py --declaration code/results/affine-descriptor-declaration.json --output code/results/affine-descriptor-runs.local.json
    python3 code/check_parallel_coset_compiler.py --output code/results/parallel-coset-audit.local.json

The [audit note](../notes/parallel-coset-audit.md) records literal local
checks, arithmetic replay, the planning-cap correction and the separate
descriptor cap increase. Neither failed attempt is removed from the
working record.

The [affine parity compiler](affine_parity_compiler.py) stores F2
coefficients, cancels duplicate supports and reports parity only. Its
two declared source identities are disjoint and overlapping affine
representations; overlaps cancel. The adaptive public readout constructs
length classes from N, obtains every needed parity query and verifies
the returned divisor. A separate symmetry variant omits the unpinned
equal-length query after proving its parity zero on nonsquare N.

    python3 code/run_affine_parity_factor.py --declaration code/results/affine-parity-factor-declaration.json --output code/results/affine-parity-factor-runs.local.json
    python3 code/run_symmetric_affine_parity_factor.py --declaration code/results/symmetric-affine-parity-factor-declaration.json --output code/results/symmetric-affine-parity-factor-runs.local.json
    python3 code/check_affine_parity_compiler.py --output code/results/affine-parity-audit.local.json
    python3 code/check_symmetric_affine_parity_factor.py --output code/results/symmetric-affine-parity-audit.local.json

The [parity audit](../notes/affine-parity-audit.md) checks local XOR
identities, source conversions, caps, and the independently reconstructed
adaptive trials. Counting-step proxies are reported separately from
source-building and planning work. The
[symmetry audit](../notes/symmetric-affine-parity-audit.md) separately
checks the omitted query certificate and every resulting adaptive query.
These drivers retain the frozen direct quadratic presentation.

The [carry-state builder](carry_state_source.py) now constructs sparse
cubic rows with explicit four-piece affine witnesses. The
[carry-state parity compiler](carry_state_parity_compiler.py) transports
and checks those witnesses through affine preprocessing. Its
[complete-readout comparison](../notes/carry-state-factor-runs.md) includes
two matched orders and one additional declared state-first order.

    python3 code/run_carry_state_factor.py --declaration code/results/carry-state-factor-declaration.json --output code/results/carry-state-factor-runs.local.json
    python3 code/check_carry_state_compiler.py --output code/results/carry-state-compiler-audit.local.json
    python3 code/run_carry_state_large_sources.py --declaration code/results/carry-state-large-declaration.json --output code/results/carry-state-large-sources.local.json
    python3 code/check_carry_state_large_sources.py --output code/results/carry-state-large-audit.local.json

The large-source command streams and hashes every row at the declared
2048/4096-bit inputs. It does not retain the whole source or evaluate a
factor count. Dense conversion is separately capped before allocation.
The [audit](../notes/carry-state-compiler-audit.md) distinguishes complete
arithmetic replay from the scope of independent large-source checks.

The [global refresh variant](refreshed_carry_compiler.py) substitutes
acquired singleton affine factors into the entire current product and
removes their forced pivots from the live domain. Its
[matched trials](../notes/refreshed-carry-factor-runs.md) preserve the
previous source, policies and caps, with all new work charged.

    python3 code/run_refreshed_carry_factor.py --declaration code/results/refreshed-carry-factor-declaration.json --output code/results/refreshed-carry-factor-runs.local.json
    python3 code/check_global_affine_refresh.py --output code/results/global-affine-refresh-audit.local.json

The checker covers literal restriction identities, tracked observables,
integrated parity counts and the saved adaptive replay. That scalar
driver acquires each requested pinned parity separately.

The [protected compiler](protected_carry_compiler.py) instead acquires one
factor-boundary message per public length class. The
[direct moment reader](affine_boundary_moments.py) uses its canonical
supports and tracked original bits in two passes. All final joins are
charged; a balanced zero scalar is never substituted for the message.

    python3 code/run_protected_carry_factor.py --declaration code/results/protected-carry-factor-declaration.json --output code/results/protected-carry-factor-runs.local.json
    python3 code/check_protected_carry_compiler.py --output code/results/protected-carry-compiler-audit.local.json
    python3 code/check_protected_public_controls.py --output code/results/protected-public-controls-audit.local.json

The [recorded comparison](../notes/protected-carry-factor-runs.md) discloses
that one class now shares the work allowance formerly applied to each
pinned query. Full boundary and moment checks are separate from the
conditional arithmetic growth theorem still sought.

The [common-hull normalizer](common_hull_xor.py) uses projected linear
relations to certify broader affine XOR merges. Generic row elimination
allows the constant vector; an early union-rank cutoff rejects ineligible
pairs. The new protected compiler applies this normalization at every
source, restriction and contraction step, preserving the whole boundary.

    python3 code/run_common_hull_factor.py --declaration code/results/common-hull-factor-declaration.json --output code/results/common-hull-factor-runs.local.json
    python3 code/check_common_hull_compiler.py --output code/results/common-hull-compiler-audit.local.json

The [comparison](../notes/common-hull-factor-runs.md) charges all pair
tests and certificates, including failures. Its independent audit checks
the pair criterion, exact intersections, complete boundary functions,
all saved trials and public branch controls. The bounded-rank signature
index is a separate construction, not used by these frozen records.

The [signature normalizer](signature_hull_xor.py) uses exact self/hyperplane
keys through its declared rank threshold, then the complete Gaussian
fallback. All key construction, maintenance and logical storage are
charged; these proxies are not complete Python machine-bit costs.

    python3 code/run_signature_hull_factor.py --declaration code/results/signature-hull-factor-declaration.json --output code/results/signature-hull-factor-runs.local.json
    python3 code/check_signature_hull.py --output code/results/signature-hull-audit.local.json
    python3 code/check_affine_rank_spread.py --output code/results/affine-rank-spread-controls.local.json

The rank-spread checker enumerates finite truth tables and exact sampling
probabilities. It does not implement the randomized affine-hull procedure
or run a factor search. Its [derivation](../notes/affine-core-acquisition-path.md)
separates the general proof from those finite controls.

    python3 code/check_affine_profile.py --output code/results/affine-profile-controls.local.json

The profile checker verifies literal support-size laws for merges,
private projections and joins, plus the exact weighted-sampling bounds.
The [signature comparison](../notes/signature-hull-factor-runs.md) retains
its measured regression; the [tensor route](../notes/tensor-amalgamation-route.md)
sets out the resulting structural proof target.

The [balanced tree](balanced_carry_tree.py) fixes its chart after global
preprocessing, acquires incidences from actual normalized leaf scopes,
and assigns each private variable once at its first/last-occurrence
ancestor. It records both term counts and profiles without a profile cap.
The declared order now means original source-index order, not private
elimination order. The [comparison](../notes/balanced-carry-factor-runs.md)
records that policy change and all costs.

    python3 code/run_balanced_carry_factor.py --declaration code/results/balanced-carry-factor-declaration.json --output code/results/balanced-carry-factor-runs.local.json
    python3 code/check_balanced_carry_tree.py --output code/results/balanced-carry-tree-audit.local.json

The [raw incidence planner](carry_incidence_plan.py) is a separate sparse
acquisition primitive with exact first/last formulas. Its large runs
acquire schedules only; they do not acquire normalized factor messages.

    python3 code/check_carry_incidence_plan.py --output code/results/carry-incidence-plan-audit.local.json
    python3 code/run_large_carry_incidence.py --declaration code/results/large-carry-incidence-declaration.json --output code/results/large-carry-incidence-runs.local.json
    python3 code/check_large_carry_incidence.py --output code/results/large-carry-incidence-audit.local.json
    python3 code/check_carry_prefix_families.py --output code/results/carry-prefix-family-controls.local.json

The last checker verifies finite exact comparator partitions, tensor
values, degree/profile bounds and support-sampling probabilities. It is
not a randomized factor experiment. The large ownership checker replays
the frozen large-plan record; outputting a new audit does not change which
producer record it checks.


The [comparator-chain descriptor](comparator_chain_tensor.py) preserves
an exact two-state boundary through repeated chain joins. The controls
compare literal F2 matrix powers and all small pairwise joins, then
exercise actual 2048- and 4096-bit retained words. These large descriptor
controls do not factor integers of those sizes.

    python3 code/check_comparator_chain_tensor.py --output code/results/comparator-chain-tensor-controls.local.json

The [series/parallel extension](comparator_network_tensor.py) applies the
same labels to a supplied decomposition tree. Its independent small
controls enumerate the entire graph boundary, including all shared
internal words. The large controls acquire declared 1024-edge graphs;
they do not recognize arbitrary arithmetic networks.

    python3 code/check_comparator_network_tensor.py --output code/results/comparator-network-tensor-controls.local.json


The [random balanced compiler](random_balanced_carry_tree.py) draws
middle-third interval cuts with a fixed, recorded rejection cap. Full
local occurrence lists give exact crossing statistics; failed plans and
unfinished contractions remain in the output. The declared four-seed
comparison uses all previous input/source/order labels.

    python3 code/run_random_balanced_carry_factor.py --declaration code/results/random-balanced-carry-factor-declaration.json --output code/results/random-balanced-carry-factor-runs.local.json
    python3 code/check_random_balanced_carry_tree.py --output code/results/random-balanced-carry-audit.local.json

See [the recorded comparison](../notes/random-balanced-carry-factor-runs.md)
for the complete costs and the distinction between the finite four-seed
law and an ideal uniform-bit schedule. The audit's work is additional to
the producer's declared trials.


The guarded carry-block controls verify the natural-count modular
composition law and its range assumptions. Their finite inputs have
supplied multiplicands; they do not count unknown factors.

    python3 code/check_comparator_carry_embedding.py --output code/results/comparator-carry-embedding-controls.local.json


The [Euclidean interval counter](carry_interval_counts.py) handles
supplied-modulus affine intervals and up to two carry-state interval
masks. Its checker uses literal small trajectories and an independent
complementary floor-sum recurrence at actual 2048/4096-bit moduli.

    python3 code/check_carry_interval_counts.py --declaration code/results/carry-interval-counts-declaration.local.json --output code/results/carry-interval-counts-controls.local.json

The [unknown-multiplicand pool](carry_prefix_pool.py) counts selector
intervals with free incoming state. Its separately implemented
[quantile unranker](carry_prefix_quantile.py) uses a proved short index
interval. Frozen baseline and improved runs use the same public inputs
and ranks; their full counts, costs and audit scope are in
[the experiment note](../notes/large-carry-prefix-pool-runs.md).

    python3 code/check_carry_prefix_pool.py --output code/results/carry-prefix-pool-controls.local.json
    python3 code/check_carry_prefix_quantile.py --output code/results/carry-prefix-quantile-controls.local.json
    python3 code/run_large_carry_prefix_quantile.py --declaration code/results/large-carry-prefix-quantile-declaration.json --output code/results/large-carry-prefix-quantile-runs.local.json
    python3 code/check_large_carry_prefix_quantile.py --output code/results/large-carry-prefix-quantile-audit.local.json

The [fixed-selector mask compiler](carry_fixed_prefix_masks.py) instead
imposes initial carry zero and a supplied low selector prefix. It keeps
state intervals, state low prefixes and factor bit pins on one acquired
progression/digit descriptor. Its complete factor endpoint is absent;
the separate candidate check tests only all saved unrank outputs.

    python3 code/check_carry_fixed_prefix_masks.py --run code/results/carry-fixed-prefix-mask-declaration.json --output code/results/carry-fixed-prefix-mask-checks.local.json
    python3 code/check_fixed_prefix_candidates.py --output code/results/fixed-prefix-candidate-checks.local.json

The [post-grid product pass](post_grid_product_pass.py) normalizes fixed
batches once, then combines equal-source and equal-target records by
mask XOR. Its [independent checker](check_post_grid_product_pass.py)
replays every batch and both mask passes, retaining all resource exits.
Certificates are JSONL streams split into fixed 32 MiB raw chunks; read
the decompressed chunks in manifest order before parsing lines. The
[controls note](../notes/post-grid-product-pass-controls.md) records the
frozen sources, declared budgets and full acquisition costs. These runs
do not evaluate the large terminal inverse queries.

For a separate reproduction, create a fresh declaration and output directory
inside the repository (artifact bindings use repository-relative paths):

```sh
python3 code/check_post_grid_product_pass.py declare --declaration code/results/post-grid-product-pass-declaration.local.json
python3 code/check_post_grid_product_pass.py small --declaration code/results/post-grid-product-pass-declaration.local.json --output-dir code/results/post-grid-replay.local --execute
python3 code/check_post_grid_product_pass.py large --declaration code/results/post-grid-product-pass-declaration.local.json --output-dir code/results/post-grid-replay.local --execute
```

The large phase retains every certificate and writes several gigabytes
before compression. Declaration and result paths must be new; do not
overwrite the committed experiment.

The [lift-orbit readout](lift_orbit_readout.py) compiles the specified
common-grid equations into constants and remaining actual inverse queries.
The [independent checker](check_lift_orbit_readout.py) compares small
instances with full equation matrices and replays large sparse
certificates. Caller roots and original constants are included before
reporting complete-query values. Acquisition can complete while requested
queries remain unresolved.

Its [controls note](../notes/lift-orbit-readout-controls.md) retains the
fixed declaration, both completed phases, all capped outcomes and their
costs. In a disposable checkout with this stage's destinations absent:

    python3 code/check_lift_orbit_readout.py small --execute
    python3 code/check_lift_orbit_readout.py large --execute

The large command requires the matching small result and bound prior
archives. It does not regenerate those inputs. Preserve the committed
results; a changed implementation requires a new declaration and output
paths.

The [boundary-anchor alignment algorithm](boundary_collision_alignment.py)
acquires every scale carrying one interval union of odd residues to
another. Canonical signed boundaries produce a linear-size candidate
pool, and exact integer cancellation verifies it. Completed results
support numerical rank/unrank; empty/full masks keep the all-unit pool
compact.

The [independent controls](check_boundary_collision_alignment.py) use
literal small maps, generic congruence replay and independently metered
affine floor sums at large word widths. The
[recorded outcomes](../notes/boundary-collision-alignment-controls.md)
include all resource controls and distinguish alignment from factor
readout. In a disposable checkout with this stage's generated
destinations absent:

    python3 code/check_boundary_collision_alignment.py declare
    python3 code/check_boundary_collision_alignment.py small --execute
    python3 code/check_boundary_collision_alignment.py large --execute

The declaration binds the producer, checker and independent interval
counter before either numerical phase. The large phase requires the
matching successful small record. Preserve the committed declaration
and outcomes when developing a changed algorithm.

The [negation-orbit readout](negation_orbit_readout.py) adds simultaneous
negation and reflected-root identities to the sparse lift compiler.
Its [checker](check_negation_orbit_readout.py) compares small cases with
the original augmented equation matrices and independently replays the
large certificates. The [controls note](../notes/negation-orbit-readout-controls.md)
records the declared budgets, retained inverse queries and separately
charged caller roots. A completed compiler run can leave requested
factor-prefix outputs unresolved.

In a disposable checkout retaining the bound inputs and declaration,
with this stage's result destinations absent:

    python3 code/check_negation_orbit_readout.py small --execute
    python3 code/check_negation_orbit_readout.py large --execute

The large phase requires the matching small result. It uses exactly the
two saved pregrid families and a geometric budget declared before the
run. Preserve all source bindings, capped outcomes and existing artifacts.

The [cell-union alignment compiler](cell_union_alignment.py) acquires the
whole-domain and all exact cell-union alignment equations on one supplied
partition. Its independent [V2 checker](check_cell_union_alignment_v2.py)
completed 179 regular small cases and verified 21 cap exits, followed by
all twelve declared 2048/4096-bit modular controls. The initial V1 driver
failed while serializing timing metadata after its first successful case;
V2 reused that bound result without another producer call and executed
only the remaining 199 small cases. All versions and the failure remain
preserved: 212 distinct producer calls overall.

The [small](results/cell-union-alignment-v2-small.json) and
[large](results/cell-union-alignment-v2-large.json) summaries bind every
certificate. On the nonuniform large grid, the full menu had rank 32 versus
30 for the four-scale menu and determined an XOR of five separate prefix
queries; each individual prefix remained unresolved. These are modular
representation controls, not factorization results. See the
[controls note](../notes/cell-union-alignment-controls.md) and
[repair accounting](../notes/cell-union-alignment-checker-repair.md).

The [compact-mask evaluator](compact_mask_evaluator.py) computes exact
generating values by weighted Euclidean recursion, including singular
points through truncated series. Its [independent checker](check_compact_mask_evaluator.py)
completed 129 regular small batches with 15,260 values and checked twenty
declared cap exits. The 2048-bit producer returned its twelve values, but
independent replay reached its fixed operation cap: zero large batches
were verified, and the 4096-bit batch was not attempted. The complete
producer result and replay failure are retained.
The subsequent output-only audit independently verified two of the twelve
retained 2048-bit analytic values before reaching its separate fixed
operation cap. Ten values remain unverified by that audit; no additional
producer calls were made, and 4096 bits remains unattempted. This checks
final analytic values, separately from the earlier full internal replay.
See the [controls note](../notes/compact-mask-evaluator-controls.md) for
bindings, separate acquisition/audit costs and the distinction from inverse
query readout.

In a disposable checkout retaining the frozen declaration and sources,
with this stage's result destinations absent:

    python3 code/check_compact_mask_evaluator.py small --execute
    python3 code/check_compact_mask_evaluator.py large --execute

The large phase requires its matching successful small record. Each phase
uses fresh paths and makes each declared call once, preserving resource
prefixes without a complete batch answer.

The [compact-feature readout prototype](compact_feature_readout.py)
shares one binary fingerprint across two partial root menus and preserves
explicit known-row premises and output combinations. Its fixed small
phase completed all 64 declared calls: 29 complete, three deliberately
inconsistent sampled systems and 32 resource-limit controls, each with
the expected independently checked outcome. The
[controls note](../notes/compact-feature-readout-controls.md) records
functional versus sampled defects, cost ledgers and retained artifacts.
These controls use the original fixed menus; the norm extension and
persistent adaptive-path construction are separate mathematical stages.

The [independent oracle](check_compact_feature_readout.py) compares
literal small functions, kernel rows, sampled coordinates and exact
functional menus. The [fixed driver](check_compact_feature_readout_small.py)
binds every source and case before execution. In a disposable checkout
with the declared output destinations absent:

    python3 code/check_compact_feature_readout_small.py small --execute

The retained declaration and sources must match. The original successful
run and its capped outcomes are preserved; this command is for a separate
reproduction, not an in-place overwrite.

The [root-packet compiler](root_lift_packets.py) evaluates complete or
interval-clipped scale fibers from one lower modular-interval seed. It
visits at most four lower roots and never lists the implicit upper scales.
The [implementation note](../notes/root-lift-packet-implementation.md)
states the exact interface, bounds and retained cap prefixes. Its
[declared controls](../notes/halfturn-root-lift-controls.md) passed 3,874
regular small calls and nine expected caps, followed by 222 complete
packets on the saved 2048- and 4096-bit inputs. These are packet root
values, not factor-prefix readouts.

For reproduction, use a separate copy with the generated
`results/halfturn-root-lift-*` paths absent, preserving the published
artifacts and the saved public-input file. From the repository root:

```sh
python3 code/check_root_lift_packets.py prepare
python3 code/check_root_lift_packets.py declare
python3 code/check_root_lift_packets.py small
python3 code/check_root_lift_packets.py large
```

The commands refuse to overwrite retained artifacts. Source bindings and
a matching successful small phase are required before the large phase.

The [ternary carry normalizer](ternary_carry_normalizer.py) acquires one
affine descriptor for any binary-encoded repeated scale-three correction,
optionally reflected. Its [controls](../notes/ternary-carry-controls.md)
passed the 138 declared small calls and 28 calls at widths 2048 and 4096.
The producer enumerates no source points or modular orbit steps; the
independent checker compares actual paths and exact support endpoints.
These are partial carry operators, not factor-prefix answers.

In a separate copy with this stage's generated destinations absent:

```sh
python3 code/check_ternary_carry_normalizer.py prepare
python3 code/check_ternary_carry_normalizer.py declare
python3 code/check_ternary_carry_normalizer.py small
python3 code/check_ternary_carry_normalizer.py large
```

The [carry-prefix module](gate_prefix.py) acquires translated actual masks
`T_a F_r`, checks point membership, compiles four raw modular masks and
evaluates their generating values. Its `gram_matrix` API directly acquires
exact inverse-kernel entries from cached coherent prefix lifts and two
root sets per pair. The [controls](../notes/gate-prefix-controls.md) passed
all 1,431 declared small outcomes and all 508 wide calls. Small controls
include 1,280 GF(16) feature values; four complete 18-by-18 Gram matrices
were checked at actual 2048/4096-bit odd numerators. There were no large
GF calls or factorization attempts. An outside target tensor still needs
an acquired representation in this family.

The [implementation note](../notes/gate-prefix-implementation.md) lists
the five public APIs and the retained resource-prefix contract. For
reproduction in a disposable checkout with fresh generated destinations:

```sh
python3 code/check_gate_prefix.py prepare
python3 code/check_gate_prefix.py declare
python3 code/check_gate_prefix.py small --execute
python3 code/check_gate_prefix.py large --execute
```

The large phase requires the source-bound successful small result and
archive. Preserve the published `results/gate-prefix-*` files.

The [LattE term parser](latte_unimodular_parser.py) accepts the specified
signed unimodular generating-function grammar under explicit byte, term
and integer limits. All 57 [parser controls](../notes/latte-parser-controls.md)
passed, including malformed data and resource exits. Parsing supplied
terms does not certify their global generating-function identity.

The [single-carry lattice runner](latte_single_carry.py) submits the
actual affine bands to a pinned LattE build, parses its signed terms and
retains every input, output and resource exit. Its
[controls](../notes/latte-single-carry-controls.md) passed all 14 small
requests and 16 independent field-value checks. Two 2048-bit acquisitions
completed with four verified values; both 4096-bit acquisitions stopped
when the external emptiness checker aborted. Those failures remain
unchanged in the archive. The field degree was four; these controls
evaluate carry generating functions, not factor-prefix answers.

Reproduction uses `prepare`, `declare`, `small` and `large` with
`python3 code/check_latte_single_carry.py`, fresh destinations and the
exact declared native installation. See the controls note for environment
bindings and the distinction between local term checks and the external
algorithm's full generating-function identity.

The [clipped gate evaluator](clipped_gate_prefix.py) and
[local support filter](local_gate_support_filter.py) have completed their
[declared controls](../notes/local-gate-support-filter-controls.md).
They evaluate exact physical interval restrictions and form one stacked
binary coordinate map for the full functions and their two outside
restrictions. Kernel quotients retain original coefficient provenance;
their interpretation as actual support spaces requires the stated joint
faithfulness event. No Gram entries or target values are acquired.

The [API and resource plan](../notes/local-gate-support-filter-plan.md)
records caps, partial-result retention and the sampling contract. All
151 small outcomes matched their declarations. At 2048/4096-bit widths,
eight GF16 restriction calls completed and four stopped at the declared
field-operation cap with audited prefixes. These wide calls do not invoke
the high-degree support filter or claim target gain. The frozen earlier
gate and compact-mask implementations remain the bound dependencies.

The [initial boundary catalogue](boundary_gate_catalogue.py) acquires the
public first pool, binary-lifted base-three endpoints, derived carry
coordinates and the translation near $\lfloor\sqrt N\rfloor$, preserving
cap prefixes. Its [independent controls](../notes/boundary-gate-catalogue-controls.md)
passed all 46 prescribed small outcomes and completed all four 2048/4096-bit
catalogues. The wide checks verify full function identities for 88 derived
maps, without field or Gram calls. They establish catalogue arithmetic;
localization and actual prefix gain remain separate tests. The bound
[implementation note](../notes/boundary-gate-catalogue-implementation.md)
preserves the earlier static-review checkpoint.

The [global transport prefix oracle](global_transport_prefix.py) acquires
literal function coordinates and complete first-query relation spaces for
three nested $W=0$ menus, retaining diagonal corrections and known-row
witnesses. Its [independent physical-pair controls](../notes/global-transport-prefix-controls.md)
passed all 39 prescribed outcomes. All twenty regular calls completed;
the declared transport menu added no diagonal relation on these inputs.
The bound [implementation note](../notes/global-transport-prefix-implementation.md)
preserves its earlier static-review checkpoint and eight-bit literal-domain
limit. Polynomial-width dependency acquisition remains separate.

The [sparse pair-copy compiler](sparse_copy_intersection.py) acquires the
complete intersection of two scaled disjoint-interval atom spaces using
integer boundary certificates. It has no domain enumeration or dense
overlap table. The [implementation contract](../notes/sparse-copy-intersection-implementation.md)
records its API, atomic resource prefixes and sharper
$O((n+1)^2(1+r\log(r+2)))$ schoolbook bound. Its independent
[certificate controls](../notes/sparse-copy-intersection-controls.md)
passed all 189 prescribed small outcomes and all twelve 2048/4096-bit
cases, including atom counts growing with the width. The wide reference
checks every overlap by floor counts and replays every sparse event.
These are complete two-copy intersections; no factor-prefix gain is
claimed. The bound implementation contract retains its earlier
source-review checkpoint.

The [complete prefix alignment solver](prefix_alignment_readout.py)
uses shared component bins and exact duals to acquire every local valued
relation supplied by its full alignment menu. It reports both linear
readout and one-hot candidate semantics, with original scalar corrections.
The [independent controls](../notes/prefix-alignment-readout-controls.md)
passed all 37 small outcomes and both declared wide geometry caps.
All twelve completed small first-prefix menus retained an unresolved
target; the actual 2048/4096-bit geometry checks stopped before tensor
allocation and supply no prefix answer. The version 2 checker preserves
the original zero-call metadata failure and uses a checked declaration
round trip. Its [fixed protocol](../notes/actual-prefix-alignment-checker-v2-plan.md)
records fresh destinations, all caps and the unchanged arithmetic inputs.

The [retained-prefix solver](retained_prefix_alignment_readout.py) extends
that frozen engine to retained cuts and previously certified exclusions.
Its [central-rank controls](../notes/retained-prefix-central-rank-controls.md)
completed all 16 fixed API controls and 47 declared acquisitions on six
10-bit inputs. Exhaustive rank distributions at ten histories have no
readable central cut or one-third mass reduction, but have positive mean
mass reductions already supplied by the baseline. The 37 leaf histories
stopped at the declared horizon. All certificates, failures, archive hashes
and closing ledgers are retained. These controls use the dense engine;
they do not measure the prospective fast-moment implementation or supply
a general drift law.

The [auxiliary-partition extension](auxiliary_prefix_alignment_readout.py)
preserves those original safe query labels while refining their full-cell
coordinates at additional public endpoints. It also accepts an explicitly
conditional dyadic source class, giving constant initial geometry at large
input widths. Its [source contract](../notes/auxiliary-prefix-alignment-readout-plan.md)
and geometry/algebra have passed source review. All 30 prescribed small
controls passed: eleven complete readouts, one false-class contradiction,
eight invalid inputs, two constructor rejections and eight retained resource
exits. The prescribed singleton refinements improve the point baseline on
N=143; none of the eleven complete cases gains a local relation from alignment
beyond that baseline. The six genuine-width class calls also passed their
declared checks: two complete baseline readouts have A=B=C and an unreadable
median query; all four packet cases retain `max_certificate_bits` exits
without final readouts. The independent complete reference checked all six
geometries. The [controls record](../notes/auxiliary-prefix-alignment-controls.md)
retains every outcome, archive binding and closing cost, with producer,
reference and packaging work separated.

The [one-overlay certificate producer](one_overlay_connectivity.py) counts
the actual Boolean atoms and retains a bounded point-edge search for the
complete selected-scale menu modulo small-atom stars. Its
[fixed controls](../notes/one-overlay-connectivity-controls.md) passed all
34 small and four genuine 2048/4096-bit outcomes. Six small calls produced
known-star no-local-gain certificates; all four wide calls completed their
prescribed searches but remained inconclusive because nonsmall connectivity
was not certified. No wide target answer or no-gain conclusion follows.
The independent checker uses full literal graphs on small inputs and exact
counts plus explicit-edge/forest replay at wide inputs. All raw outcomes,
named cap prefixes and separate closing work ledgers are retained.
