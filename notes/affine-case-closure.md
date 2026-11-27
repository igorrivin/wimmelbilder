# Split-and-merge affine consequences of multiplication

The [implementation](../code/affine_case_closure.py) adds Boolean case
reasoning to the published fixed-degree linear closure. It preserves
the original quadratic equations, closes the two branches of a chosen
first-factor linear form, and retains only affine consequences valid
across their union. This is a change in the inference rule, not a
different pivot order or an invertible coordinate change.

The output remains a sound covering affine space. A stall is not an
exact count and a cap is not a contradiction. A separate projected
divisor check gives an exact count only when its candidate budget allows
it. No general low-rank or probabilistic completeness theorem is proved.

## 1. Sound covers and a case step

Let \(\mathcal S\subseteq\mathbb F_2^V\) be the solution set of the
immutable original quadratic equations, including all public pins. Let
\(\pi:\mathbb F_2^V\to\mathbb F_2^\alpha\) select the first-factor
bits, and suppose the current affine space U covers \(\pi(\mathcal S)\).
The initial U comes from the projected chart of the ordinary
[linear closure](boolean-linear-closure.md).

The routine also retains a basis of all global affine consequences
acquired for the V original variables. A chart
\(v_i=e_i(v)\), with its surviving parameters still indexed by original
variables, supplies the valid affine equations \(v_i+e_i(v)=0\).
These equations are never discarded when new projected consequences
are fed back. All subsequent calls include the original quadratics.

Choose a public ambient coefficient mask w and consider the two cases
\(w\cdot x=c\), \(c\in\{0,1\}\). The implementation accepts
arbitrary masks through its split_masks interface; repetitions and zero
are allowed. A form constant on U is skipped. The declared arithmetic
grid uses individual first-factor bits in increasing order.

In each case run the same degree-D closure on the original equations,
the retained root equations, the current projected affine equations,
and the case pin. Its projected covering chart is intersected with

\[
                  U_c=U\cap\{x:w\cdot x=c\}.              \tag{1}
\]

This intersection is mandatory even if the call caps before consuming
the pin. Missing charts fall back to the full space before this known
intersection. Only an actual verified empty solution set or a derived
contradiction supplies the empty branch cover. A completed closure
that has checked all of its at most two candidates can use the affine
hull of its verified solutions, which is also a sound cover.

Write the resulting branch covers as \(B_0,B_1\). Then update

\[
           U' = U\cap\operatorname{Aff}(B_0\cup B_1).      \tag{2}
\]

Every original solution lies in one Boolean case, and its projection
lies in that case's cover. Therefore

\[
        \pi(\mathcal S)\subseteq U'\subseteq U.             \tag{3}
\]

If \(U'\) has smaller dimension, its equations are lifted back to the
original first-factor variables. A new root closure retains both these
equations and every prior root affine consequence. Branch-local
equations on internal wires are never installed as unconditional root
equations.

The hull and intersection computations are exact Gaussian elimination.
For two nonempty affine covers
\(a+A\) and \(b+B\), their union hull is

\[
       a+\operatorname{span}(A\cup B\cup\{a+b\}).          \tag{4}
\]

An empty cover contributes nothing to the hull. If both covers are
empty, the root system is empty. In particular, refuting one side of
a nonconstant form forces a rank decrease, provided the other side
still covers the actual solutions.

The checked
[AffineCaseSplit module](../formalization/Wimmelbilder/AffineCaseSplit.lean)
supplies Boolean branch partition, covering union/hull/intersection
identities, the affine line through two binary points, and gated
consequence identities. It does not formalize the Python elimination,
the degree-D inference algorithm, or a completeness theorem for
multiplication.

## 2. A genuine stronger inference rule

The following controls isolate the algebra from any factorization
promise. All variables are Boolean and every equation is over
\(\mathbb F_2\).

First consider

\[
       xa=0,\qquad b+xb=0,\qquad y+ab=0.                  \tag{5}
\]

With the stated pre-reduction degree budget, degree two permits only
constant multipliers on these three quadratic generators. Their
distinct quadratic monomials prevent a nonzero affine row, so the
baseline chart is all four variables. If x=0, the second equation
gives b=0 and then y=0. If x=1, the first gives a=0 and again y=0.
The merged cover therefore proves the new global affine fact y=0.
Both branches are nonempty; their union hull has dimension three.

The absorption example is

\[
                  x+bz=0,\qquad y+bx=0.                   \tag{6}
\]

It likewise has no baseline degree-two affine consequence. The case
b=0 gives x=y=0, while b=1 gives x=z and y=x. Both cases prove x+y=0,
and their affine union hull has dimension three. This does not depend
on treating a stalled branch as empty. The separate equation xy=1
checks the one-empty-branch route: x=0 is inconsistent, whereas x=1
forces y=1.

These are strict comparisons with the declared degree-two closure, not
claims that the consequences lie outside every larger fixed degree.
For example, the consequences in (5) and (6) also have degree-three
certificates. More generally, branching can change generator degrees
after substitution, and subsequent affine substitution changes later
multiplier spaces. The implementation makes no universal D+1 bound for
the iterated split-and-merge operation. A claim of that kind would need
its own theorem under the exact multiplier convention.

The finite controls enumerate all assignments of these small systems
and check both solution coverage and exact rechecking of the final
affine candidate set. An additional interface control uses repeated
and zero affine masks on the same first toy. It is not a random-mask
experiment or a new arithmetic model.

## 3. Exact readout and caps

For multiplication, a sound first-factor cover of dimension r has
\(2^r\) distinct projected candidates. Check each candidate d by
division of N, partner length, all original pins, and the deterministic
original circuit. Each actual first factor has a unique partner and
internal extension. Therefore the completed projected readout is exact,
even when the preceding affine procedure stalled or capped. This is
the same readout proved in [adder presentations](adder-presentations.md).
The present grid uses a fixed threshold r<=4, or at most 16 candidates,
for both baseline and final covers.

The stage has explicit cumulative budgets, rather than giving every
branch an unaccounted fresh budget. Each closure call receives at most
the remaining allowance for generated rows, term operations, XORs,
XOR-bit work and completed rounds, as well as all unchanged single-call
caps. The saved work sums every closure counter, including original
candidate rechecks; maxima such as column counts remain maxima.

The fixed stage limits are two sweeps, 32 closure calls, 512 explicitly
supplied masks, 4,000,000 term
operations, 150,000 generated rows, 2,000,000 bitset XORs,
300,000,000 XOR-bit work, and 384 completed rounds. Affine helper work
has separate limits of 1,000,000 operations and 200,000,000 bit work.
Helper shifts and row operations charge their ambient variable width,
including the generic case of a small observed list containing a
high-index wire. Input variable, observed-width, equation and term
preflights occur before expanded direction vectors are constructed.
Mask-list length is checked before its validation scan; that scan is
reported separately, and every direction test consumes affine work,
including tests of constant forms that make no closure call.

A preflight failure may return no explicit cover. A later failure
retains the last fully installed sound cover. New root equations and
new merged covers are committed only after their exact operations
finish. Intermediate branch results do not invalidate the previous
root cover. None of these exits supplies a count by itself. The
separate readout may still complete from a retained cover, with its own
candidate and verification work charged.

With a fixed degree D, polynomially many explicit variables and
generators, each uncapped closure call has polynomial work, with the
degree-dependent exponent retained. For a deterministic sweep through
alpha masks, there are at most alpha strict rank drops. Stopping after
a sweep with no gain therefore uses at most \(O(\alpha^2)\) branch
calls, plus root refreshes, if the sweep budget is removed. This shows
that the specified sound inference can be performed in polynomial
work for fixed D; it does not show that its final projected dimension
is small or that its exact divisor enumeration is polynomial.

For a randomized presentation or mask schedule, the sufficient
direct-factor target remains a useful actual length class with a
small projected rank, with the complete conditional cost/success
ratio charged. A stronger sufficient exact-count target is a uniform
bound on \(\mathbb E[2^r]\) with polynomial expected preparation.
Neither follows from the six bounded trials.

## 4. Declared arithmetic comparison

Before execution, the grid fixed three public length classes:
2491 with lengths6,6; 10403 with lengths7,7; and 60491 with lengths8,8.
Each uses the direct-adder presentation with the canonical compression
tree and with seed0. Degree two and all caps above remain unchanged.
The bit schedule is deterministic; the only sampled presentation
difference in this grid is the previously specified compression tree.
No cap was increased to rescue a run.

| N | Tree | Baseline projected rank | Final projected rank | Closure calls | Final 16-candidate readout |
|---:|:---|---:|---:|---:|:---|
| 2491 | Canonical | 4 | 4 | 9 | Exact count2 |
| 2491 | Seed0 | 4 | 4 | 9 | Exact count2 |
| 10403 | Canonical | 5 | 5 | 11 | Candidate cap |
| 10403 | Seed0 | 5 | 5 | 11 | Candidate cap |
| 60491 | Canonical | 6 | 5 | 24 | Candidate cap |
| 60491 | Seed0 | 6 | 4 | 23 | Exact count2 |

All six case procedures terminate by rank stall, not by declaring the
residual affine candidates to be the exact solution set. The two
60491 runs make three strict gains in total. In the canonical tree,
the x6=0 branch is refuted, giving x6=1. In the seed0 tree, successive
refutations give x5=1 and x6=1. Both actual factors 241 and 251 obey
these new first-factor facts. The second sweep makes no further gain.

This is useful projected factor information: the seed0 final cover
permits the unchanged 16-candidate divisor readout, whereas its
64-candidate baseline cover exceeds that cap. The canonical 60491
run and both 10403 runs still exceed the same cap. The gains and all
these retained unsuccessful outcomes belong to the stated finite
grid; there is no empirical uniform seed-rate or general rank claim.

The records contain all 87 closure calls, cumulative row/term/XOR
work, exact branch and merged covers, sweep boundaries, the three
synthetic controls, nine resource controls, and both baseline/final
projected readouts. Every true small factor assignment is checked
against every installed projected cover and the retained root
equations. Source and both imported producer hashes are bound in
[affine-case-checks.json](../code/results/affine-case-checks.json).

Reproduce the bounded suite with:

    python3 code/affine_case_closure.py

All numerical outcomes in this section are working diagnostics. The
new algebraic step is sound case-based affine inference; its missing
uniform arithmetic completeness or useful-rank law remains explicit.
