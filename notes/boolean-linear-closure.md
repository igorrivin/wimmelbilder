# Exact bounded-degree linear closure on multiplication equations

This is an implemented, capped instance of the elimination target in
[arithmetic-parity-frontier](arithmetic-parity-frontier.md). It computes
all affine consequences in a specified Boolean Macaulay row space,
substitutes them, and repeats. A completed result is an exact count,
obtained either from a derived contradiction or by checking at most two
remaining assignments against the original circuit. A degree stall or
resource limit is inconclusive.

The source is [boolean_linear_closure.py](../code/boolean_linear_closure.py);
the bounded working checks are
[boolean-linear-closure-checks.json](../code/results/boolean-linear-closure-checks.json).
The checks do not establish a uniform degree bound or general factoring
probability.

## 1. The actual arithmetic input

For odd \(N\) of bit length \(n\), the public interface
\(\mathrm{solve\_length\_class}(N,\alpha,\beta,D,\ldots)\)
uses \(\alpha,\beta\ge2\) and \(\alpha+\beta\in\{n,n+1\}\).
The first and last bits of both factors are pinned to one. Thus both
factors have the prescribed lengths, are odd, and are proper whenever
their product is \(N\).

The builder creates every partial product by an AND gate, then reduces
each multiplication column by half and full adders. A full adder uses
\[
 h=a\oplus b,\quad s=h\oplus c,\quad
 t=(a\land b)\oplus(h\land c).

\]

Equation (1).
The two carry terms are disjoint; hence \(a+b+c=s+2t\) as integers.
Each carry is passed to the next column. Every resulting product bit,
including any overflow position, is pinned to the corresponding bit of
\(N\). Every internal output wire has its own variable and deterministic
gate equation.

An AND equation is \(z+xy=0\); an XOR equation is \(z+x+y=0\);
a NOT equation is \(z+x+1=0\), all over \(\mathbb F_2\).
Each input pair has exactly one extension to its gate wires. Accepted
assignments therefore count factor pairs without a multiplicity.

The interface also permits a high-bit prefix and arbitrary individual
first-factor pins through its x_pins argument. These are equations in
the circuit. An optional first-factor interval is encoded using
deterministic MSB-first equality/less-state comparators; oriented mode
intersects it with \(x\le\lfloor\sqrt N\rfloor\). The comparator states
are disjoint, so their OR can be implemented as XOR. Empty public
interval classes and conflicts with mandatory leading zeros can be
excluded before circuit construction. No unknown factor enters any
construction step. The candidate checker is not used to supply omitted
orientation or prefix constraints.

The program handles one length class at a time. The original ordered
count is the sum over its \(O(n)\) classes; it may be declared known
only when every required class completes. A completed nonempty class
already supplies directly checked proper factors.

## 2. The precise degree space

Use the Boolean quotient ring
\[
 \mathcal B_V=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i).
\]
Polynomials are stored in their unique squarefree, multilinear form.
For each current nonzero gate equation \(g\), include all rows
\[
                 x_Sg,\qquad |S|+\deg(g)\le D,

\]

Equation (2).
and reduce products in \(\mathcal B_V\).
The restriction in (2) is a degree budget *before* multiplying and
Boolean-reducing that row. It does not additionally include arbitrary
larger multipliers whose reduced product happens to have small degree.

All monomials of degree at most \(D\) are columns. Higher-degree
columns are eliminated first. The basis rows whose leading columns
have degree at most one span exactly the intersection of the full row
space with the affine polynomials. To see this, any nonzero combination
using a higher-pivot row has a highest such pivot that cannot cancel.
Conversely, all low-pivot rows are affine.

Direct affine gate equations are eliminated before constructing a
Macaulay matrix. This is a sound optimization: quotienting by an affine
consequence cannot increase a gate's degree, so it cannot remove any
previously allowed multiplier after substitution.

## 3. Substitution and exact completed results

The original gate equations are immutable. At every step the program
retains an affine expression for every original variable in currently
free original-index coordinates. Gaussian elimination solves a pivot
variable with coefficient one. Updating these expressions gives a
bijection between the free coordinates and the affine candidate space.
Each new gate system is obtained by substituting those expressions
into the original equations; its degree remains at most two.

If a row equals the constant one, every original solution has been
excluded by a valid consequence, so the exact count is zero. Otherwise,
each successful substitution removes at least one free coordinate.
There are at most \(V\) useful rounds.

The implemented stopping condition is residual affine dimension at most
one. The program enumerates its at most two reconstructions and checks
every original equation and pin. All genuine solutions were retained,
and distinct free assignments reconstruct distinct original assignments.
Thus the checked surviving candidates give the exact count, even if an
affine candidate was extraneous. Without that stopping condition or a
contradiction, a stalled computation returns an inconclusive status.

[BooleanConsequences.lean](../formalization/Wimmelbilder/BooleanConsequences.lean)
separately checks the general evaluation-homomorphism soundness of
polynomial combinations and the finite candidate-recheck counting
principle. The specific circuit builder, matrix algorithm, substitution
implementation and the cost analysis here are ordinary proofs and
bounded code checks. No degree-completeness theorem is attributed to
that Lean module.

## 4. Cost, counters and caps

With \(v\) current free variables, the matrix has
\[
 C=\sum_{j=0}^{\min(D,v)}\binom vj,\qquad
 R=\sum_{\deg(g)\le D}\;
       \sum_{j=0}^{\min(D-\deg(g),v)}\binom vj

\]

Equation (3).
columns and generated rows, including rows that subsequently vanish.
The original variable labels are retained, so monomial-mask lengths
are bounded by the original \(V\), not just \(v\).

Dense bitset elimination has a conservative \(O(RC^2)\) bit bound;
row encoding, column enumeration, substituted polynomial terms,
affine-expression updates and serialization also cost polynomial work
in the explicit sizes. Substituting affine expressions into one
quadratic equation expands at most \(O(V^2)\) terms. With fixed \(D\),
polynomially many original gates, and at most \(V\) rank-improving
rounds, the total ordinary bit bound is \(V^{O(D)}\).
This fixed-degree bound says nothing about successful completion.

The code records generated rows and columns, polynomial term
operations, affine insertions/substitutions, matrix pivot tests,
bitset XOR counts and their operand-bit charges, plus candidate
verification work. The XOR counter includes row encoding as well as
elimination. These are selected arithmetic counters, not a claim to
count every Python instruction. Hashing and input/descriptor scanning
remain part of the polynomial explicit-size cost.

Caps cover input bit length, circuit variables/equations, degree,
rounds, column count, total generated rows, logical matrix bits,
polynomial terms, total term operations, bitset XORs/bit work and
candidate checks. Row/column/state bounds are computed before matrix
allocation. Polynomial-expansion work is checked before a product
loop, and the per-polynomial term cap is checked before inserting a
new term. The logical matrix bound is not a Python RSS bound.
Every exceeded cap returns a resource-limit status, with no count
assigned.

## 5. What changes when the seed changes?

For the complete, uncapped procedure, choosing a different row or
pivot order does not change the available affine-consequence space.
It can change runtime and whether a particular cap is reached.

There is a stronger exact invariance. Let \(\phi\) be an invertible
affine change of the current Boolean coordinates, and let \(F_d\)
denote polynomials of Boolean degree at most \(d\).
Substitution and its affine inverse give
\(\phi(F_d)=F_d\) and \(\deg\phi(g)=\deg g\).
Therefore
\[
 \phi\!\left(\sum_g gF_{D-\deg g}\right)
       =\sum_g\phi(g)F_{D-\deg\phi(g)},\qquad
 \phi(F_1)=F_1.

\]

Equation (4).
The full affine intersection and each later affine-restricted system
correspond under the same change of coordinates.

Thus merely randomizing pivot order or applying invertible affine
coordinates supplies no new uncapped completeness probability for
this fixed generator presentation. Genuine variation can instead
change the generator presentation, introduce a different auxiliary-wire
layout, or use a transformation whose costs and soundness are proved
separately. Even presentations of the same ideal may have different
bounded-degree row spaces. No improvement probability is assumed.

## 6. The remaining sufficient theorem

Residual dimension at most one is convenient, but stronger than needed
for polynomiality. A fixed \(C\) and residual dimension at most
\(C\log_2 n\) would leave only \(n^C\) reconstructions to verify.
The production interface currently uses the narrower two-candidate cap.

For distinct semiprimes, the ordered solutions are \((p,q),(q,p)\).
The parity of the count with first-factor bit \(i\) pinned to one is
\(p_i\oplus q_i\). Some bit separates the factors. Once such an
isolating bit is found, the factor's bit \(j\) is the parity with both
\(i\) and \(j\) pinned to one. Thus an exact parity evaluator on this
family with at most two arbitrary first-factor pins would suffice;
growing prefixes or an orientation comparator are unnecessary for
that reduction. Length classes are still summed exactly.

A deterministic sufficient target is a fixed \(D,C\) for which the
closure, on every such actual arithmetic query, derives a contradiction
or reaches dimension at most \(C\log_2 n\). No such theorem is proved.
A randomized extension must identify what presentation varies and
prove a sufficient work/success law uniformly over the actual queries.
For adaptive use, that law must hold under the reached histories.
Incomplete or capped runs cannot be interpreted as parity zero.

## 7. Bounded working checks

Run the self-contained suite with:

    python3 code/boolean_linear_closure.py

The initial eleven length-class models were fixed before their run.
After those small checks succeeded, one follow-up grid was declared:
\(N=323,899,2491,10403\), with respective equal factor lengths
\(5,5,6,7\), each at degrees two and three under unchanged caps.
Every outcome is retained; this is not a frequency experiment or
evidence of a uniform success rate.

Across 30 length-class runs and nine pin/interval controls, 36 complete,
two stall, and one reaches a resource cap. For example, the selected
\(N=2491\) model stalls at degree two and completes at degree three;
the selected \(N=10403\) model stalls at degree two, while degree three
exceeds the predeclared column cap. No cap was raised to rescue it.
These outcomes belong to the working checks, not a general
completeness argument.

The suite checks 24,848 literal input assignments against the circuit
semantics and 7,856 actual-solution consequence/reconstruction
identities. Completed counts agree with literal factor-pair enumeration.
Five algebra controls include a retained underdetermined degree stall,
a genuine Macaulay contradiction and final candidate rechecking.
Twelve cap controls and four malformed-input controls retain their
specified outcomes.
