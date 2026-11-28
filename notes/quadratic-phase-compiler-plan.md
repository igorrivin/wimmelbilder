# An exact quadratic-phase compiler: invariants and a bounded first suite

This plan turns [quadratic-phase closure](quadratic-phase-path.md) into an
explicit elimination algorithm on the existing public multiplication
presentations. It proves the representation and accounting invariants;
it does not assert a polynomial bound on the number of generated phase
terms. The suite below has been declared before arithmetic execution. This
planning note reports no new numerical outcome.

## 1. Canonical terms, including their affine support

A term on the current Boolean variables is
\[
                 w[A x=b](-1)^{q(x)},
\]
where $w$ is a signed dyadic rational and $q$ has Boolean degree at most
two. Store the variable order, affine rows with their right-hand sides,
and the squarefree quadratic coefficients. A constant monomial and
linear monomials must remain distinguishable. Boolean reduction uses
$x_i^2=x_i$; it is valid here because the variables are Boolean, not
formal nilpotent moment weights.

Use a fixed global coordinate order for reduced row echelon form. An
inconsistent affine support is zero. Otherwise its pivot equations give
one canonical parametrization
\[
                         x=p+T u
\]
by its ordered free coordinates. Substitute this into $q$, collect the
squarefree quadratic and linear terms, and absorb its constant bit into
the sign of $w$. The key is the canonical support together with this
constant-free polynomial in the canonical free coordinates. Two terms
with the same key are exactly the same function up to their stored
coefficient, so their coefficients may be added. A zero coefficient
removes the term.

This is a sufficient exact merge criterion, not a claim that all linear
relations between different phase functions have been found. Canonical
support must be retained even when the restricted phase is constant.
Two different supports cannot be merged merely because their current
scalar sums agree.

The substitution is constructive without enumerating a support. Write
$q=x^TQx+l^Tx+c$ with strictly upper-triangular $Q$. Dense binary matrix
products give $T^TQT$ and the transformed linear coefficients; diagonal
entries become linear terms, and opposite off-diagonal entries combine.
Together with Gaussian elimination this uses $O(V^3)$ binary scalar
operations and $O(V^2)$ working bits on at most $V$ coordinates, apart
from indexing and coefficient arithmetic. Simpler polynomial expansion
is also sound, but its larger actual work must be counted.

## 2. One-variable elimination has two genuinely different cases

Fix a variable $z$ to be eliminated and write the others as $y$.

**A support equation contains $z$.** Choose one such equation and solve
it as $z=l(y)$, with $l$ affine. Substitute into the other support rows
and into $q$, then remove $z$ and the solving equation. For every fixed
$y$ there is at most one permitted $z$, so there is no factor two.
Recanonicalize the result.

The test is whether the entire support column of $z$ is nonzero. It is
not whether $z$ happens to be the pivot in the stored canonical basis.
For example, a basis with pivot $x$ for $x+z=0$ still fixes $z$ once $x$
is held fixed. Summing $[x=z]$ over $z$ gives one, not two.

**The support column of $z$ is zero.** The affine support is independent
of $z$. Split the squarefree phase as
\[
                     q(y,z)=zL(y)+R(y),
\]
where $L$ is affine and $R$ is quadratic. Then
\[
 \sum_z w[A y=b](-1)^{q(y,z)}
       =2w[A y=b][L(y)=0](-1)^{R(y)}.                 \tag{1}
\]
Append the affine equation $L=0$, multiply the coefficient by two and
recanonicalize. A constant $L=1$ gives zero; $L=0$ gives no restriction.
This covers variables absent from the phase as well: a genuinely free
summed bit contributes its factor two.

These two cases return at most one term from one input term and implement
private-variable summation exactly. Repetition eliminates a block.
[QuadraticPhaseStep](../formalization/Wimmelbilder/QuadraticPhaseStep.lean)
checks the supplied scalar and pinned identities underlying these cases.
It does not acquire the affine pivot, verify this compiler, or prove its
work bound. The older pair-elimination identity offers another backend;
it is not required for correctness of the scalar procedure.

## 3. List and schedule invariants

Encode an affine equation as one affine-support term. A quadratic
constraint has the exact expansion
\[
                    [q=0]=\tfrac12+\tfrac12(-1)^q.
\]
Attach the actual output/length/oddness/query pins as affine factors.
An optional initial pass may solve all affine equations, substitute their
unique pivot expressions into the original quadratics, and repeat when
a substituted equation becomes affine. Each removed pivot then has
exactly one extension; it contributes no free-variable factor two.
Duplicate Boolean predicates may be discarded because their indicator
square equals the same indicator over the integers. This preprocessing
is separately charged and does not apply a stronger nonlinear solver.
The direct full-adder equations in the frozen
[public builder](../code/adder_presentations.py) are quadratic and have
unique internal extensions; no known factor is needed to construct them.

Each active message represents the exact sum of the product of its
consumed original factor occurrences over its already eliminated
variables. Different active messages have disjoint factor provenance.
A join consumes its input messages, enumerates every pair of terms,
intersects supports, adds phases, multiplies coefficients and normalizes.
A variable may be eliminated only after every remaining factor that
mentions it is in that message. The identity (1) is applied termwise;
linearity and distributivity prove the invariant by induction.

Keep a separate variable-elimination ledger. A variable that disappears
from a normalized expression still has its original summation
multiplicity until it has been summed once. Dropping it merely because
its name is absent can lose a factor two. Disconnected constant factors
are multiplied into the final answer. An exactly zero active factor can
terminate the whole count at zero; a resource exit cannot.

At termination the scalar is the exact original count. Dyadic
coefficients are an internal representation: the complete factor count
is a nonnegative integer, which should be checked before reducing it
modulo two or four. No inverse of two is taken in those residue rings.

## 4. Coefficient precision is bounded independently of list growth

There is a useful unconditional bound for this particular compiler.
Let a message have consumed $t$ constraints expanded into half-weight
phase pairs and eliminated $e$ Boolean variables. Then

1. every coefficient denominator divides $2^t$;
2. the sum of the absolute values of its coefficients is at most $2^e$.

Initially a quadratic pair has coefficient mass $1/2+1/2=1$, and an
affine factor has mass one. Products multiply these bounds. One summed
Boolean bit multiplies a surviving term's coefficient by either one or
two, or deletes it. Canonical sign changes preserve absolute values;
merging and cancellation cannot increase their sum. Factor-consuming
joins and once-only summation therefore prove both claims inductively.

Consequently every coefficient written over denominator $2^t$ has an
integer numerator of magnitude at most $2^{t+e}$. With $I$ original
quadratic constraints and $V$ variables, $I+V+1$ magnitude bits suffice.
This remains true even if the number of terms is exponential. The real
uncontrolled quantity is the number of constructed terms/products, not
unbounded coefficient precision.

A dyadic implementation must still preflight the actual shift used when
aligning denominators. A short binary encoding of a huge denominator
exponent is not a cheap large shift. Here the structural bound $t\le I$
provides a numerical exponent cap. Standalone generic term APIs need
an explicit equivalent cap.

## 5. Cost, storage, and resource outcomes

Let $P$ count every term pair actually processed at joins, $E$ every
term-variable elimination, and $K$ every canonicalization/merge lookup.
These include products later found inconsistent or canceled. If $B$
bounds coefficient magnitude and denominator precision, a straightforward
implementation has a bound of the form
\[
 \widetilde O\bigl((P+E+K)(V^3+M(B)+B)\bigr),           \tag{2}
\]
with construction, scheduling and saved proof/trace work additional.
Here $M(B)$ is integer multiplication cost. Deterministic ordered keys
or fully charged comparisons avoid assuming constant-time hashing.
An implementation using a different substitution algorithm must charge
its own operation count rather than inherit the dense-matrix bound.

A streaming join avoids storing all $R_1R_2$ candidates simultaneously,
but still pays for all of them. Resident input/output lists and scratch
space require their own cap; one key has $O(V^2+B)$ coefficient bits
plus indices. A strict new-key storage cap is checked before inserting the new key.
A strict arithmetic allocation cap would likewise require a growth
preflight before a large shift or multiplication. The current prototype
checks the coefficient limit after the Fraction operation; that limit
is not a strict intermediate-allocation cap. Its complete counting path
has the structural $I+V+1$ coefficient bound proved above. Its standalone
generic term API is not advertised as a handler for hostile, arbitrarily
large preconstructed values. Completed work is not erased when a later
operation hits a cap.

A stopped list is not a completed approximate count. It should return
an explicit resource status, the charged-work ledger, and any
certified completed messages. It supplies neither a zero answer nor a
factor rejection. Reaching the same final list after expensive
cancellation does not erase the cost that produced it.

Pins are installed before their variables are removed. The fact that a
pin preserves a single phase term gives no bound relative to a previous
unpinned optimized run. For arbitrary Boolean $h(s)$, the two slices
$F(s,0)=h(s)$ and $F(s,1)=1-h(s)$ sum to one, while pinning the private
bit to zero restores $h$. A small scalar cancellation cannot be reused
as if it retained that channel. Each required query must have its own
charged run, or use a shared circuit valid in formal marked weights.

## 6. The predetermined arithmetic suite

Use the frozen direct-adder builder with its canonical LIFO compression
plan, changing no original equations. The following public length
classes already occur in the earlier bounded builder controls:

| $N$ | $(\alpha,\beta)$ | Role of the control |
|---:|---:|---|
| 35 | (3,3) | distinct-semiprime arithmetic class |
| 65 | (3,4) | asymmetric length class |
| 77 | (3,4) | asymmetric length class |
| 143 | (4,4) | two interior first-factor coordinates |
| 31 | (2,3) | prime/empty class, outside the semiprime promise |
| 49 | (3,3) | square/count-one class, outside the distinct promise |

Fix two elimination orders: increasing and decreasing original variable
ID. For each class, query all consistent assignments of at most two
pins on the otherwise unforced interior first-factor bits. There are
three queries when $\alpha=3$, nine when $\alpha=4$, and one when
$\alpha=2$, including the unpinned query. This gives 44 declared runs.
Leading/oddness pins are already in the circuit. Separate regressions
should impose a contradictory endpoint pin rather than silently omit it.

The reference enumerates only the bounded public operand ranges and
uses deterministic gate simulation; it does not enumerate all internal
wires and never supplies factors to the compiler. Every completed count
must match it exactly. Retain all cap outcomes. A separately
declared stress control is the unpinned $(2491,6,6)$ class in both
orders, giving 46 arithmetic runs in total. Its caps do not increase
in response to its result.

The producer fixed its initial defaults before these arithmetic runs:
512 variables, 4,096 source equations, 20,000 cumulative term products,
2,048 terms per list, 3,000,000 charged work steps and 16,384 coefficient
bits. The work steps are the producer's explicit operation/proxy ledger,
not a measured count of all machine bit operations. The per-list cap is
not a bound on the total physical Python memory of all active factors,
scratch and output records. The step cap is applied after adding a charged operation/proxy amount;
its recorded total may exceed the threshold by that one aggregate
charge. It is not an exact clock or a count of only completed machine
operations. Retain the precise cap reason, charged ledger and completed
trace on every resource exit. A later setting is a separately declared
experiment, not a revision that erases a current capped outcome.

Small algebra controls should additionally cover: redundant/reordered
support rows; $x+z=0$ with a nonpivot eliminated $z$; $\sum_z(-1)^{zx}$;
$\sum_z[x=z](-1)^{zx}=(-1)^x$; a free absent variable; inconsistent
support; opposite coefficients; and a cap after some completed work.

## 7. What the first data should decide

Record source acquisition, phase products before normalization,
inconsistent terms, duplicate keys, coefficient cancellations, maximum
live lists, actual coefficient bits, normalization/elimination work and
the final exact or resource status for each order and pin pattern.

If the first arithmetic counts complete with small lists, the next
question is which repeated multiplication-block identity keeps them
small as lengths grow. If cross-products dominate despite short output
lists, improve the join representation or prove a batched coefficient
aggregation; do not count only the survivors. If private pins undo the
merges, retain the necessary query channels before elimination. These
outcomes distinguish the next algebraic task concretely.

A polynomial bound on those charged quantities for the full required
pinned arithmetic family would combine with the parity-isolation
readout. A public capped randomized compiler instead needs a verified
fixed-input cost/success theorem, such as polynomial $\mu_N/s_N$.
The local phase identities and this first bounded suite do not establish
either global theorem.
