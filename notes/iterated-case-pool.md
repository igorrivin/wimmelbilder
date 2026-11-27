# Iterating full affine case information on the original equations

The [bounded implementation](../code/iterated_case_pool.py) keeps all common
affine consequences of the inherited degree-two case matrices, including
relations on internal wires. It lifts them to the original variables,
refreshes the affine parametrization, and rebuilds the next residual system
from the immutable original quadratics.

On the one predeclared arithmetic input \(N=2491\), the full singleton/pair
pool completes in three rounds and returns the directly checked pairs
\((53,47)\), \((47,53)\). The comparison policy, which keeps the original
three bit splits, stops without completing. Both paths share one charged
public preprocessing run and one aggregate experiment budget. This is a
bounded successful computation, not a completeness or progress-rate theorem
for arbitrary multiplication systems.

## 1. The retained state and why lifting is sound

Let \(X\in\mathbb F_2^{V_0}\) be the original variable vector and let
\(F(X)=0\) be the original quadratic system. A state consists of an affine
chart
\[
                         X=c+Hz,\qquad z\in\mathbb F_2^v,   \tag{1}
\]
and distinct original-variable anchors \(a_1,\ldots,a_v\) such that
\[
                       (c+Hz)_{a_j}=z_j.                  \tag{2}
\]
Thus the chart is injective and has an explicit left inverse. All original
solutions are retained. The residual system is obtained by actually
substituting (1) into every original equation. Its solutions correspond
bijectively to the original solutions, even when the chart contains many
extraneous points.

The shared case matrix derives an affine relation
\[
                    q(z)=q_0+\sum_j q_j z_j=0
\]
that holds on every residual solution. Its global lift is
\[
                    \widetilde q(X)=q_0+\sum_j q_jX_{a_j}. \tag{3}
\]
Equations (1)–(2) give
\(\widetilde q(c+Hz)=q(z)\), so every original solution satisfies (3).
No unknown factor or solution vector is used in this lift.

The refresh applies the same frozen degree-two closure to the residual
quadratics and the new local affine rows. If it retains
\[
                              z=d+Kw,
\]
the new original chart is
\[
                       X=(c+Hd)+(HK)w.                    \tag{4}
\]
The free original-index coordinates retained by Gaussian substitution
identify a subset of the old anchors as new anchors. This preserves (2).

Every installed global relation is saved. Subsequent rounds substitute the
original quadratics again and check that the retained chart enforces all
installed relations. They do not replace the original equations by a
possibly weaker list of linear consequences. The literal controls verify
(3) on all points of their old candidate charts, as well as (4) and retention
of every actual solution.

An iteration proceeds only after a strict decrease in the full chart
dimension \(v\). The projected first-factor rank is measured independently.
A decrease in internal dimension need not decrease that projected rank.
A capped composition does not replace the previous chart. All capped
outcomes remain inconclusive.

## 2. The two fixed selector rules

The actual input is built by the published expanded LIFO multiplier with
public parameters \(N=2491\), factor bit lengths \(6,6\), and degree two.
The initial closure is actually run, rather than loaded from a saved
factor-dependent state. It stalls at \(v=38\), with projected first-factor
rank \(r=4\).

Two policies were fixed before execution, in the following order:

1. **Fixed three.** At every round use original first-factor bits
   \(x_1,x_2,x_3\), expressed in the current chart. A bit is skipped only if
   it has become constant.
2. **Sparse observed.** Greedily select the first lexicographically independent
   nonconstant first-factor bit restrictions. If these \(r\) affine forms are
   \(y_1,\ldots,y_r\), use all \(y_i\) and all \(y_i+y_j\), in singleton-first,
   lexicographic-pair order. Retain at most the first 16 selectors.

The sparse policy has
\[
                             K=\binom{r+1}{2}               \tag{5}
\]
selectors when it is untruncated. In this experiment \(r=4\) before every
executed sparse round, so all ten selectors are used. No truncation occurs.
The rule depends only on the current public affine chart. It does not choose
a split after inspecting hidden factors or a later outcome.

Each policy is allowed at most three rounds. Every round uses the
[inherited-budget shared matrix](case-split-derivations.md): one retained
base \(M_2\) row space, both pin-multiple extensions per selector, and raw
affine-row-space intersections. All common full-variable rows are passed
to the refresh. The method does not discard internal rows just because
their immediate projection to factor bits is trivial.

## 3. Costs and aggregate caps

The old per-call bounds are not increased. In particular, the shared matrix
has at most 48 variables, 2,000 columns, 5,000 generated rows, and 16
selectors. The public preprocessing/refresh uses the same frozen closure
bounds, including the original-variable cap of 256. Only the built-in
at-most-two residual candidates are checked on completion; no 16-candidate
search or new enumeration threshold is introduced.

The two paths share these aggregate limits:

| Charged quantity | Experiment cap |
|---|---:|
| Phase calls, including common preprocessing | 20 |
| Generated matrix rows | 20,000 |
| Polynomial term operations | 1,000,000 |
| Bitset XORs | 1,000,000 |
| XOR operand bits, affine-merge bound, and final verification bit charge | \(10^9\) |

Every call receives the remaining applicable allowances. The pool reserves
its affine-merge bound before allocating/processing a branch matrix. A
refresh and its chart composition debit the same phase ledger. The
recorded phase increments sum exactly to the aggregate totals.

The last ledger field retains the code name
max_xor_and_merge_bit_work; it also includes a conservative original-candidate
verification charge. On completion, 1,008 original-equation/installed-row
term checks and 725,760 bit-operation charges are reserved and counted
before rechecking the two candidates. Matrix merging and polynomial term
operations have their separate explicit-size costs. These selected counters
are not a count of every Python instruction, hash-table lookup, or
serialization operation.

For fixed degree and an explicit polynomial-size selector family, every
individual matrix/refresh computation has polynomial cost in the original
system size. Strict rank decrease permits at most \(V_0\) improving rounds.
Neither fact ensures that a fresh nontrivial consequence is available at
every reached chart. Without that acquisition statement, the polynomial
procedure can still return inconclusive.

## 4. Exact outcome of the declared experiment

The [saved results](../code/results/iterated-case-pool-checks.json) contain every
round, every full internal relation, its global lift, residual equations,
old/new charts, projections, and per-policy plus common-prefix work.

| Policy | Round | Selectors | New pooled rank | Full dimension | Factor-image rank |
|---|---:|---:|---:|---:|---:|
| Fixed three | 1 | 3 | 3 | \(38\to31\) | \(4\to4\) |
| Fixed three | 2 | 3 | 1 | \(31\to29\) | \(4\to4\) |
| Fixed three | 3 | 3 | 0 | \(29\to29\) | \(4\to4\) |
| Sparse observed | 1 | 10 | 4 | \(38\to29\) | \(4\to4\) |
| Sparse observed | 2 | 10 | 2 | \(29\to26\) | \(4\to4\) |
| Sparse observed | 3 | 10 | 6 | \(26\to1\) | \(4\to1\) |

The fixed-three policy stops at no common affine gain. The sparse policy's
last refresh reaches a one-dimensional full chart. The frozen closure checks
its two candidates; the driver then reconstructs their original variable
assignments, rechecks the original equations and installed relations, and
checks \(53\cdot47=2491\). Only the public integer and length class were
inputs to construction.

Combined work, including the once-shared preprocessing and final checks, is
18 phase calls, 3,291 generated rows, 77,143 term operations, 16,155 bitset
XORs, and 15,433,238 charged bits in the final ledger. The sparse and fixed
policies do not have equal work budgets per round: ten versus three
selectors are explicit. This is not a success-frequency comparison.

The small synthetic controls check 272 lift identities and 52 reconstruction
identities. Five outer-cap controls remain inconclusive and return no count.
The suite runs no additional arithmetic input and performs no cap rescue.
All new source/dependency hashes are saved.

Run the declared suite with:

    python3 code/iterated_case_pool.py \
      --output code/results/iterated-case-pool-checks.json

The public interface is public_run(N, alpha, beta, policies, max_rounds,
outer_caps). Its builder is specifically the frozen expanded LIFO circuit;
it reports a preprocessing resource exit instead of silently changing
presentation or caps. The lower-level iterate interface accepts an explicit
Boolean system and an already sound anchored affine chart; acquiring that
chart remains the caller's charged responsibility.

## 5. Why singleton and pair splits form a sufficient relation family

This is a structural theorem with an explicit acquisition premise. Suppose
the genuine projected solution set, in independent observed coordinates,
consists exactly of two distinct vectors \(p,q\in\mathbb F_2^r\). Choose an
index \(h\) with \(p_h\ne q_h\). For each \(i\ne h\), prescribe
\[
 \begin{cases}
 x_i=p_i,&p_i=q_i,\\
 x_i+x_h=p_i+p_h,&p_i\ne q_i.
 \end{cases}                                                \tag{6}
\]
These \(r-1\) equations have independent non-anchor leading coordinates.
Once \(x_h\) is set, every other coordinate is uniquely determined. The two
choices of \(x_h\) give exactly \(p\) and \(q\). Thus (6) is an affine
description of the full two-point set.

Every left side in (6) occurs in the full family (5). Both possible right
sides are tested by a two-branch case computation; their correct values are
not given to the algorithm. If the false half of each required equation
can be refuted within the actual budgets and its consequence retained, the
pool can acquire the complete \(r-1\)-row description. A resulting projected
line has only two possible first-factor values, which can be checked
directly. That last observation does not require all internal affine
freedom to disappear.

There is a useful point about the raw inherited row spaces. Write
\[
 E_c=(M_D+(\ell+c)F_{D-1})\cap F_1.
\]
The pin \(h_c=\ell+c\) belongs to \(E_c\). If the branch is refuted, then
\(1\in E_c\), hence
\[
 1+h_c=\ell+(1-c)\in E_c.
\]
That same form is the other branch's pin, so it belongs to both row spaces.
Their raw intersection therefore retains the equation selecting the
nonempty half. Semantic saturation of the contradictory branch is not
needed for this particular consequence. Its inherited certificate has
the one-step \(D+1\) bound.

Consequently, a weaker sufficient target than refuting every empty half is:
at each reached projected rank \(r\ge2\), at least one of the \(K\)
predeclared singleton/pair directions has a false half with a completed,
retained bounded refutation. A full deterministic sweep finds it. Sampling
one direction uniformly gives success at least \(1/K\), provided the
completed-update property holds uniformly at the reached histories and
under the actual cap/retention rule. The missing premise is still that
refutation/update guarantee, not the size of the direction catalogue.
The observed three-round success does not establish it in general.

The checked module
[SparseAffineSplit.lean](../formalization/Wimmelbilder/SparseAffineSplit.lean)
formalizes the exact two-point signed-equation description, its unique
extension/independence property, and finite sparse split counts. It does
not prove the required arithmetic acquisition theorem or verify this
Python iterative driver.

Finally, the one-round inherited \(D+1\) certificate bound is relative to
that round's residual generators. After lifting through earlier learned
charts, the original-variable proof degree need not remain \(D+1\).
The implementation's bounded-degree current matrices and polynomial
explicit-size cost must not be confused with a uniform fixed-degree
completeness theorem in the original variables.
