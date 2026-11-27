# Dynamic sparse affine splits with a shared refutation budget

The [sparse probe](../code/sparse_case_closure.py) samples a singleton
or a two-coordinate XOR from the current first-factor affine cover.
It recomputes the available free coordinates after every installed
update, and runs the existing sound
[case-closure backend](affine-case-closure.md). Every baseline,
branch, refresh and outer affine operation is charged to the same
trial budget. This is an actual dynamic sampler and refuter; the
geometric sampling guarantee below does not assert that the refuter
can certify the sampled empty half.

## 1. Public coordinates and the exact sampling law

Suppose the current nonempty affine cover is
\(A\subseteq\mathbb F_2^\alpha\), of dimension \(r\ge2\).
Its equations are in reduced row-echelon form. Choose the r observed
coordinate positions not used as pivots. Restriction to these actual
factor-bit positions is an affine bijection

\[
                    A\longrightarrow\mathbb F_2^r.        \tag{1}
\]

They are not arbitrary parameter expressions substituted for factor
bits. If two true first factors lie in A, their difference has a
nonzero image \(\delta\in\mathbb F_2^r\) under (1).

Label the zero functional by 0 and the r chosen coordinate functionals
by 1 through r. Draw an ordered distinct pair uniformly, then forget
its order. Concretely, choose i uniformly in \(\{0,\ldots,r\}\),
choose j' uniformly in \(\{0,\ldots,r-1\}\), and set
\(j=j'+[j'\ge i]\). Every unordered pair has exactly two ordered
preimages. Hence the resulting form is uniform among the

\[
             K_r=r+\binom r2=\binom{r+1}{2}               \tag{2}
\]

singleton and pair-XOR forms. This is not the law obtained by first
choosing the two weights with equal probability. Every sampled form
is nonconstant on A, because the r coordinate restrictions are
linearly independent. Repeated forms remain in the sample; used forms
are never rejected or resampled.

Let t be the Hamming weight of \(\delta\), so \(1\le t\le r\).
A form puts both true factors in the same half precisely when it
selects a zero-difference singleton, two zero-difference coordinates,
or two one-difference coordinates. The good count is

\[
 G_{r,t}=(r-t)+\binom{r-t}{2}+\binom t2
        =\binom{r+1-t}{2}+\binom t2.                       \tag{3}
\]

It is the number of same-class pairs after partitioning the r+1
labels into classes of sizes t and r+1-t. Its sharp minimum is

\[
 \min_{1\le t\le r}\frac{G_{r,t}}{K_r}
       =\frac{\lfloor r/2\rfloor}{2\lfloor r/2\rfloor+1}
       \ge\frac13.                                       \tag{4}
\]

On that event one of the two affine halves contains neither true
factor. Both halves of A are nevertheless nonempty affine spaces
of dimension r-1. Refuting the empty *arithmetic* half, rather than
checking its affine consistency, is the unresolved operation.

The checked
[SparseAffineSplit module](../formalization/Wimmelbilder/SparseAffineSplit.lean)
formalizes the finite one-third count, its sharp lower bound and
attainment, and nonconstancy of the zero/coordinate pair forms.
It also shows that suitable signed singleton/pair equations can
describe a supplied two-point set exactly. These are structural
statements, not an algorithm for learning the unknown signs or an
empty-half refutation-rate theorem.

## 2. Dynamic implementation and atomic updates

The routine first acquires a root cover using the frozen degree-two
case backend with no split. For each attempted direction it then:

1. Reads the RREF free coordinates of the currently installed cover.
2. Generates the exact pair law above, retaining the raw random-word
   trace and rejection costs.
3. Calls the frozen backend with one split on that sparse form. Its
   inputs include every immutable original equation, all retained
   global root affine rows, and the current projected equations.
4. Intersects the returned cover with the previous one and unions old
   and new global root equations by exact Gaussian elimination.
5. Installs both objects only after every operation and budget check
   in that update has completed.

The one-split backend reacquires a baseline before its two branch
calls. This wrapper does not pretend that work was reused. Initial
baseline, repeated baselines and any root refreshes all consume the
same 32-call budget. Retained rows are never replaced by branch-local
facts. A failed inner call or a failed outer merge leaves the previous
installed cover and root equations unchanged, while its spent work
remains charged. A failed initial acquisition can leave no explicit
cover; it is not interpreted as an empty solution set.

The direction chart is recomputed before every draw, including after
a rank gain. If the cover has rank at most one, at most two projected
candidates remain and the probe stops. Otherwise it attempts at most
eight forms. Baseline and final divisor readouts are recorded
separately, both with the same 16-candidate threshold. At a baseline
rank of four it continues the declared inference experiment and charges
all subsequent work.

The shared caps are the original 4,000,000 term operations,
150,000 generated rows, 2,000,000 bitset XORs,
300,000,000 XOR-bit work, 384 completed closure rounds, and 32 total
closure calls. Inner and outer affine work together share the original
1,000,000-operation and 200,000,000-bit-work helper caps. All remaining
per-call construction and matrix caps are unchanged. Input shapes,
term totals and variable widths are checked before copying or
expanding the input representation.

The result records each inner batch, every inherited row list, every
installed cover, cumulative closure counters, outer affine costs,
sampling costs, and the failed partial records when applicable.
Returning a capped consequence probe says nothing about an exact
count. A separately completed projected divisor readout remains an
exact check of the original multiplication equations.

## 3. Random bits, completion, and arithmetic work

Uniform bounded integer draws use rejection from binary words of
length \(\lceil\log_2 m\rceil\). Each word is recorded and charged.
The acceptance probability exceeds one half, so an uncapped sparse
pair takes fewer than four raw words in expectation and
\(O(\log(r+1))\) expected random bits. The implementation has an
explicit 128-word trial cap.

At a fixed reached chart, rejection waiting times are independent
of the accepted labels. The second bounded range is r regardless
of the first label. Consequently the unordered pair remains uniform
conditional on that draw completing with its available word budget.
The abort event is still part of the whole trial law and cost; it
cannot be omitted when claiming a success probability. Adaptive
changes of chart do not justify treating all completed trials as
unconditioned samples from one fixed distribution.

The implementation validates the explicit coordinate list and charges
its entries and bit lengths. It also materializes the ambient mask,
charging \(O(\alpha)\) bit work per selected coordinate. Thus compact
index-pair output and few random bits do not by themselves imply
\(O(\log\alpha)\) total implementation work. RREF chart acquisition,
validation, ambient mask construction and all closure operations
remain separately charged.
The standalone sampler preflights a declared width cap of 4096 before
forming any ambient mask; the arithmetic wrapper additionally inherits
the smaller frozen circuit-variable bound.

The mathematical progress target can be weaker than uniformly
refuting a constant fraction of the empty halves in (4). For example,
suppose that at every reached rank-r cover containing the two true
factors there exists at least one form in the K_r-element catalog
for which this specified backend certifies the empty half and installs
the rank-decreasing update within the declared budget and order.
An exact uniform catalog draw would then have
progress probability at least \(1/K_r\), before finite random-word
abort effects. This is inverse polynomial in the operand width.
Together with polynomial conditional work and a uniform version of
that existence promise at later states, it gives a sufficient
expected-rank-progress route. It is a hypothesis about the arithmetic
refuter, not a consequence of the nonempty geometric good set.

The present controls prove no such universal promise. Constant
geometric empty-half probability and a large family of sparse
directions do not force a useful refutation rate. A pair XOR is one
affine constraint on two actual bits; replacing it by individual
unary cases requires checking both compatible two-pin assignments.

## 4. Declared bounded arithmetic controls

The grid was fixed before execution: direct canonical/LIFO multiplier
presentations for N=2491 with lengths 6,6, N=10403 with lengths 7,7,
and N=60491 with lengths 8,8, each with sampler seeds 0 and 1. Each
probe has the eight-attempt ceiling and the unchanged budgets above.
Factors are acquired only afterward for diagnostic coverage and
empty-half labels; they do not enter chart choice or sampling.

| N | Seed | Baseline rank | Final rank | Total closure calls | Final 16-candidate readout |
|---:|---:|---:|---:|---:|:---|
| 2491 | 0 | 4 | 4 | 25 | Exact count2 |
| 2491 | 1 | 4 | 4 | 25 | Exact count2 |
| 10403 | 0 | 5 | 5 | 25 | Candidate cap |
| 10403 | 1 | 5 | 5 | 25 | Candidate cap |
| 60491 | 0 | 6 | 6 | 25 | Candidate cap |
| 60491 | 1 | 6 | 5 | 26 | Candidate cap |

All 48 attempts complete. They cost 151 closure calls, including
48 repeated baselines. Twenty-four sampled directions put the actual
factors in one half; one empty half is certified. The resulting 1/24
is only a descriptive fraction for these fixed trials, not an
estimate or lower bound valid at arbitrary inputs or histories.

The sole rank gain occurs on the second attempt of the seed 1 trial
for 60491: x6=0 is refuted and x6=1 retained. Subsequent draws use
free coordinates 1 through 5 rather than the old coordinates 1 through 6.
This verifies the dynamic chart transition on an actual arithmetic
run. Neither 60491 trial reaches the fixed candidate threshold.

The saved dense-mask probes, bound by their result hash, have the
same six final ranks on this comparison grid. They use 103 closure
calls versus 151 here. The additional 48 calls are the wrapper's
repeated baselines. Different mask laws and different acquisition
schedules therefore remain visible; this comparison is not a speed
or refutation-probability dominance claim.

The sampler laws are checked independently by enumerating all ordered
label pairs for ranks 2 through 8: every sparse form has exactly two
preimages. All 501 nonzero difference vectors match (3) and (4).
A separate nontrivial RREF chart verifies that its selected actual
coordinates are a bijection onto the parameter cube. Nine resource
controls retain either the previous sound cover or no explicit cover.
One disclosed late-install regression uses the existing xy=1 toy:
its inner split completes and finds a point, but a 491-bit helper budget
versus 492 bits for completion prevents the outer update. All five
closure calls remain paid, while the previous two-dimensional cover
and root-row list remain unchanged. This threshold was chosen for the
resource regression, not as a sampled arithmetic success experiment.

There are also four actual sampler-only records: observed widths
2048 and 4096, seeds 0 and 1, two draws each, on the public affine word
cover with low and high bit fixed to one. The two draws consume
44 and 48 random bits respectively in these records; two dense
ambient words would consume 4096 and 8192 random bits. Coordinate
validation and explicit mask construction are charged too. These
records contain no integer N, contraction, closure, or factoring
computation.

The complete source-bound records are in
[sparse-case-checks.json](../code/results/sparse-case-checks.json).
Reproduce them with:

    python3 code/sparse_case_closure.py

All numerical outcomes are working diagnostics. The exact sampler
and dynamic budgeted implementation are established; a uniform useful
arithmetic refutation or rank-progress law remains open.
