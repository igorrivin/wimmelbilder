# Independent audit of the quadratic-phase compiler

The [auditor](../code/check_quadratic_phase_compiler.py) checks the
[compiler](../code/quadratic_phase_compiler.py) as a tested subject.
Its [saved audit](../code/results/quadratic-phase-compiler-audit.json)
binds the compiler, the predetermined driver and declaration, the frozen
multiplier builder, and the saved 46-run result. Expected term values
come from a separate literal evaluator. Expected arithmetic counts come
from integer operand enumeration, not from the compiler or its readout.

The audit passes. It verifies bounded identities and the declared
complete-circuit controls; it does not prove a polynomial bound on the
number of phase terms generated for general multiplication inputs.

## Independent term semantics

A term denotes
\[
                 w[\text{all rows vanish}](-1)^{q(x)}.
\]
The weight is an exact `Fraction`. Affine-row bit zero is its constant;
bit \(i+1\) is the coefficient of \(x_i\). Polynomial masks encode
squarefree monomials, with mask zero denoting the constant monomial.
The reference evaluator tests each affine row directly, evaluates each
monomial by Boolean conjunction, and takes the phase parity. It performs
no symbolic normalization, substitution or elimination.

The tested compiler may return `None` for the zero function. For a
nonzero output the auditor checks the declared canonical form: distinct
decreasing affine pivots, zero entries in all other rows' pivot columns,
a sorted constant-free quadratic phase, and no affine-pivot variables in
that phase. It also verifies normalization idempotence and invariance
under reversing the row/monomial lists and inserting two cancelling
constant monomials.

The exhaustive operation grid uses \(V=0,1,2\), every quadratic phase
including its constant, every subset of at most two affine rows, and
weights \(-3/2,0,1\). These generic non-dyadic controls test the standalone
rational API; coefficients created by the Boolean counting compiler are
dyadic. All 1,932 raw terms pass, with 7,392 complete-assignment checks of
normalization.

For every variable of every raw term, the auditor normalizes the subject
input and checks the returned elimination term against the literal sum
of the **original raw term** at the variable values zero and one. It
also checks that the eliminated variable is absent while the original
indices of other variables are retained. This covers 3,684 elimination
cases and 7,236 surviving-boundary assignments.

Products are checked on every boundary assignment for all \(44^2=1,936\)
ordered pairs of one-variable support/phase combinations, using weights
\(-3/2\) and \(2/3\). The 3,872 assignment checks compare the returned
term with the product of the two independently evaluated inputs.
Additional predetermined two- and three-variable controls test crossing
quadratic terms, Boolean-square reduction under affine substitution,
forced nonpivot elimination, contradictory support, signed cancellation,
and exact list merging. These add 48 normalization, 72 elimination,
544 product and 32 merge assignment checks.

The reason the two elimination branches are different is exact. If a
support row contains \(z\), solving it gives at most one compatible
\(z\) for each remaining assignment and contributes no factor two. If
the support does not involve \(z\), write
\(q(y,z)=z\ell(y)+q_0(y)\), with \(\ell\) affine. Then
\[
 \sum_{z\in\{0,1\}}w[Ay=b](-1)^{q(y,z)}
 =2w[Ay=b][\ell(y)=0](-1)^{q_0(y)}.
\]
The literal controls include \(\ell=0\), \(\ell=1\), and nonconstant
\(\ell\). This is an ordinary explanation of the checked operation;
the auditor does not replace its expectations by this symbolic rule.

## Complete small systems and cap semantics

Separately, the auditor constructs every system of at most two distinct
quadratic Boolean equations on \(V=0,1,2\). There are 152 systems,
including constants, empty systems and contradictions. Both elimination
orders complete and agree with literal assignment counting: 304 runs
and 574 independently enumerated assignments, with the literal count
reused between the two orders.

Seven resource regressions exercise variable, equation, step, list,
coefficient and join-product limits, including a step exit after paid
work. Every exit contains neither `count` nor `value_mod2`. A zero list
cap specifically verifies that the first proposed key is rejected before
insertion: the retained list maximum is zero and the requested rejected
size is one. Seven malformed-input controls are also rejected.

The compiler's step counter records charged work, including the charge
which triggers a limit. A charge can be a block of proxy bit work, so
the final counter can exceed the numerical step limit by that last
attempted charge. This is not an assertion that every charged operation
completed. The audit verifies the actual saved convention and preserves
the resulting inconclusive status.

## Declared multiplication controls

The producer declaration fixes the direct-adder LIFO presentation,
increasing and decreasing original variable-ID orders, and every
consistent zero/one assignment to at most two interior first-factor
bits. Endpoint oddness and length pins are already part of each source.

| \(N\) | Operand lengths | Pin queries per order | Unpinned integer count |
|---:|---:|---:|---:|
| 35 | 3, 3 | 3 | 2 |
| 65 | 3, 4 | 3 | 1 |
| 77 | 3, 4 | 3 | 1 |
| 143 | 4, 4 | 9 | 2 |
| 31 | 2, 3 | 1 | 0 |
| 49 | 3, 3 | 3 | 1 |

These are 44 declared runs. The prime input 31 and square input 49 are
semantic controls outside the distinct-semiprime promise. The asymmetric
length classes contain only one of the two ordered factorizations.

For every public circuit, the auditor independently reconstructs the
expected equation of each AND, XOR, three-input XOR and majority gate,
and every supplied unary pin. The equation multiset must match exactly.
Every gate output is new and its inputs already assigned. Thus fixing
the input operands fixes all internal wires uniquely.

The integer reference visits the entire bounded public operand ranges,
including even values. Its acceptance test is the ordinary product
\(xy=N\), the prescribed lengths and oddness, and the supplied first-factor
pins. For each pair it independently simulates the deterministic gates
and evaluates every original polynomial equation, verifying that this
agrees with the integer criterion. No internal-wire solution search or
known factor is used to build the circuit or compute its phase count.

All 44 small runs complete and match that reference. The two orders'
counts yield ten checked factor readouts, each verified against the
integer solution set and by direct multiplication/division. This
includes the square's valid divisor readout, without labeling it a
distinct-semiprime example.

Most unpinned small cases are already affine or inconsistent after the
compiler's affine preprocessing. The unpinned 143 case retains three
free variables and two quadratic equations. The successful table is
therefore not evidence that large multiplication phase expansions remain
small.

The separately declared unpinned stress class \((2491,6,6)\) is retained
in both orders under the unchanged numerical caps. Both runs stop at
the step limit and return **no count or parity**. The independent
integer reference has two solutions, but this audit-only information is
not substituted for the missing compiler result. No stress readout or
cap rescue is performed.

Across the 23 distinct public source/pin cases, the independent reference
tests 1,896 operand pairs, performs 128,832 deterministic gate evaluations
and 156,232 original-equation evaluations. These are additional audit
costs, separate from the producer's work.

## Replay, costs and formalization boundary

The auditor rebuilds every declared source with the frozen builder and
checks its digest, dimensions, emitted-equation count and construction
ledger. It reruns all 46 compiler calls with exactly the saved caps and
order, comparing the **entire** result, including preprocessing metadata,
trace and work counters. This reproduces 44 completions, two resource
exits, 5,455 charged term products, a maximum retained list of 1,024
terms, and 6,268,960 charged steps. The replay itself is recorded as
additional audit work, not omitted from an end-to-end cost claim.

The default limits are 512 variables, 4,096 equations, 20,000 term-pair
products, 2,048 terms per retained list, 3,000,000 charged steps and
16,384 coefficient bits. They are unchanged between orders and outcomes.
These are explicit controls on the recorded implementation; neither
their counters nor this audit claim a full physical-memory or machine
bit-operation bound for Python `Fraction`, dictionaries or serialization.

The [compiler plan](quadratic-phase-compiler-plan.md) gives the ordinary
factor-consuming schedule invariant and coefficient-mass proof. The
checked [QuadraticPhaseStep](../formalization/Wimmelbilder/QuadraticPhaseStep.lean)
provides the supplied scalar/pinned elimination identities; it does not
formalize this Python implementation, acquire its canonical forms or
prove that its term lists stay polynomial. The present audit supplies
independent bounded arithmetic checks, with the unresolved global
term-growth and acquisition questions left explicit.
