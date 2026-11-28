# Direct adders, compression trees, and projected factor readout

This stage changes the actual polynomial presentation of multiplication,
while using the published bounded-degree closure unchanged. It also
adds a multiplication-specific readout: enumerate the affine projection
onto the first factor, rather than every remaining internal wire.
Both operations preserve exact counts. No uniform success or expected
polynomial-work theorem for this source is claimed.

Source: [adder_presentations.py](../code/adder_presentations.py).
The working controls are
[adder-presentation-checks.json](../code/results/adder-presentation-checks.json).
The imported [Boolean closure](boolean-linear-closure.md) and its caps
are unchanged.

## 1. Two exact presentations of the same adder

For Boolean inputs \(a,b,c\), the direct equations are
\[
 s+a+b+c=0,\qquad t+ab+ac+bc=0
       \quad\text{in }\mathbb F_2.

\]

Equation (1).
They uniquely determine \(s,t\), and
\[
                         a+b+c=s+2t

\]

Equation (2).
as natural numbers. The parity of \(ab+ac+bc\) is the majority bit:
it is zero for input weight zero or one, and one for weight two or
three. A half adder similarly uses \(s+a+b=0,\ t+ab=0\).

[DirectAdder.lean](../formalization/Wimmelbilder/DirectAdder.lean)
checks the Boolean equations, integer sum identity, equivalence and
unique outputs for both adders. It does not formalize the complete
multiplier, a closure-completeness theorem, or a sampling rate.

The expanded full adder instead uses three helper wires:
\[
 h=a+b,\quad s=h+c,\quad u=ab,\quad v=hc,\quad t=u+v.

\]

Equation (3).
Replacing (3) by (1) preserves each input/output relation and deletes
three uniquely determined internal wires. This is not an invertible
affine change of the whole ambient variable space. The previous
affine-coordinate invariance result therefore does not identify the
two finite matrices or their costs.

There is nevertheless an exact containment that limits what this
change alone establishes. Denote the expanded equations by
\(f_h,f_s,f_u,f_v,f_t\), with the left-minus-right convention over
\(\mathbb F_2\). Then
\[
 \begin{aligned}
 s+a+b+c&=f_h+f_s,\\
 t+ab+ac+bc&=f_t+f_u+f_v+c f_h.
 \end{aligned}

\]

Equation (4).
Thus the direct equations already have degree-two derivations from
the expanded presentation. At the initial common-wire presentation,
each allowed degree-\(D\) multiple of a direct equation is in the
expanded degree-\(D\) row space for \(D\ge2\). Equation (4), by itself,
is not a claim comparing every later substituted closure or every cap.
Reducing matrix dimensions can be useful without supplying a new
completeness theorem.

## 2. Shared plans and genuinely different trees

All \(\alpha\beta\) partial products are initially placed in their
ordinary multiplication columns. A compression operation consumes
three current wires when at least three remain, or two when exactly
two remain. Its sum returns to that column and its carry goes to the
next column. Each column finishes with at most one output, which is
pinned to the corresponding bit of \(N\).

The program first constructs one abstract token plan, independently
of either adder presentation. Both encodings use that identical plan.
A validation pass checks the column order, consumption of each input
token, freshness of sum/carry tokens, and complete output coverage.
Integer value is preserved by (2), so the resulting circuit is still
parsimonious: an input pair has one internal extension, and it passes
the pins exactly when its product is \(N\).

The canonical last-in-first-out plan matches the published expanded
circuit exactly on the declared unpinned models. Additional fixed
seeds zero through three choose different ordered wire groups within
each column. This changes the arithmetic auxiliary-wire layout, not
just a Gaussian pivot seed.

The uncapped ideal sampling law is explicit. If an operation has
\(\ell\) available wires and consumes \(k\in\{2,3\}\), it selects an
ordered sample without replacement with probability
\(1/(\ell)_k\). The sequence of available-wire counts is determined
by the operand lengths, independently of the particular choices.
Thus the ideal sampler is uniform on its ordered plan descriptions,
whose number is
\[
                          K=\prod_{\text{operations}}(\ell)_k.

\]

Equation (5).
Different descriptions can represent the same symmetric direct-adder
equations. Equation (5) does not assert independence of events at
different arithmetic primes or a useful-plan density.

Exact random indices can be obtained by rejection from a binary
word of \(\lceil\log_2\ell\rceil\) bits, taking fewer than two words
in expectation. There are \(O(\alpha\beta)\) choices. The executable
uses fixed pseudorandom seeds for reproducible controls and caps the
number of sampled words. Its completed capped distribution is not
silently identified with the ideal uncapped law.

## 3. Construction and closure costs

If there are \(F\) full adders and \(H\) half adders, the numbers of
variables are exactly
\[
 V_{\rm expanded}=\alpha+\beta+\alpha\beta+5F+2H,\qquad
 V_{\rm direct}=\alpha+\beta+\alpha\beta+2F+2H.

\]

Equation (6).
The counts \(F,H\) depend only on column populations, not the random
groups. They are computed before circuit allocation. The construction
charges shape arithmetic, random words/bits, token reads/list-shift
bounds, plan validation, allocated variables, equations and monomial
entries. The abstract-plan size and numerical length caps are checked
before its tables are built.

Each circuit is passed to the unchanged exact closure at degree two
or three, with all of its row, column, polynomial, XOR-bit and state
caps retained. Complete counts, degree stalls and resource limits
remain distinct. Shared plan/circuit construction in the comparison
suite is explicit; a standalone trial must charge its own plan,
construction, full closure and eventual readout.

For fixed degree \(D\), uncapped closure has the previously proved
\(V^{O(D)}\) cost whether or not it reaches a small affine space.
No overall runtime monotonicity is inferred just from the smaller
variable count in (6).

## 4. Exact readout from the first-factor projection

Suppose the closure has retained an affine candidate space
\[
                    z=z_0+T\lambda

\]

Equation (7).
in all original variables, with every genuine solution still present.
The closure may have completed, stalled, or reached a cap after this
sound partial simplification. Project (7) onto the first-factor wires:
\[
                     x=x_0+A\lambda.
\]
Gaussian elimination on the columns of \(A\) gives an independent
image basis \(b_1,\ldots,b_r\). Its distinct possible first factors are
\[
                  x_0+\sum_{i=1}^r\epsilon_i b_i,
                  \qquad \epsilon_i\in\mathbb F_2.

\]

Equation (8).
There are exactly \(2^r\) of them, regardless of the dimension of
the kernel of this projection.

For each integer \(d\) encoded by (8), check properness and division
of \(N\). A divisor has a unique possible partner \(e=N/d\).
Check its declared length, then simulate and verify every original
equation and pin on \((d,e)\). The deterministic circuit gives unique
internal wires. Every true factor pair appears once, and every
accepted pair is checked, so this returns the exact original
length-class count. The affine projection need not itself satisfy
the nonlinear equations.

The new readout has its own explicit candidate cap, checked before
enumeration. It never overwrites the saved closure status or claims
that internal linear closure completed. Its projection Gaussian work,
image XORs, divisions, circuit simulation and original-equation checks
are charged separately. The cost is
\[
             \mathrm{poly}(n,V)+
                     2^r\mathrm{poly}(n,V),

\]

Equation (9).
and its retained image list uses \(O(2^r\alpha)\) logical bits.
This is an ordinary multiplication-specific consequence of unique
partners and unique internal extensions, rather than a generic
readout theorem for arbitrary quadratic systems.

This gives a weaker sufficient expected-time target. For each actual
input and required unary-pinned query, choose a public random
presentation, run a fixed-degree sound closure, and let \(r\) be its
first-factor projection dimension. A uniform theorem
\[
                 \mathbb E[2^r]\le n^{O(1)}

\]

Equation (10).
together with polynomial expected construction/closure cost would
make full projected readout an expected-polynomial exact counter.
No independence between \(r\), cost and the selected presentation is
needed. For a capped restart implementation, analyze the mean cost
and completion probability of the same complete trial. The
[expected-work argument](expected-weighted-search.md) applies,
including conditional history requirements when queries are adaptive.
No bound such as (10) is established by the finite controls below.

The two-pin parity reduction in
[boolean-linear-closure](boolean-linear-closure.md) then identifies
the corresponding family of queries; internal affine dimension need
not be logarithmic when the projected dimension is.

There is a weaker direct-factor target that needs no parity reduction.
Sample one of the \(O(n)\) public ordered length classes with
\(\alpha,\beta\ge2\) and \(\alpha+\beta\in\{n,n+1\}\), then sample
a presentation for its unpinned multiplication circuit. Stop the trial
if the projected dimension exceeds a declared budget; otherwise
enumerate its projected candidates and return any checked proper
divisor. On a factor-containing length class, every sound retained
chart contains that factor, so completing this readout necessarily
succeeds. A sufficient theorem is an inverse-polynomial probability
of selecting a factor-containing class with a usable projected chart
of dimension at most \(C\log_2 n\), together with polynomial trial
work. Uniform length sampling loses only an \(O(n)\) factor in that
probability. More generally, the same trial's conditional expected
cost divided by its conditional success probability must be bounded
polynomially at every restart history. This asks for useful
presentations on an actual factor-containing class, rather than exact
counting on every pinned query. It is an unproved source-law target;
neither the probability nor the cost/success independence is assumed.

The checked
[ProjectionReadout module](../formalization/Wimmelbilder/ProjectionReadout.lean)
proves that projection followed by rechecking preserves the solution
image and its cardinality under explicit coverage and injectivity
hypotheses. Acquiring the affine chart, its Gaussian image basis,
the multiplication-specific uniqueness argument and the expected-work
bounds above remain ordinary proofs.

## 5. Declared bounded controls and their limits

The grid was fixed before running: \(N=2491,10403,21593,60491\);
equal operand lengths \(6,7,8,8\); the canonical plan and seeds
zero through three; and both degrees two and three. Four additional
controls use one or two first-factor pins on the same declared
inputs. No closure cap was raised after an unsuccessful run.

The integer \(21593=11\cdot13\cdot151\) is deliberately labeled an
arbitrary odd-composite semantic control. Its eight-bit length class
has the pairs \((143,151),(151,143)\), but it is not a
distinct-semiprime promise fixture.

Across 96 closure runs, 19 complete, 46 stall, and 31 hit a resource
cap. The same-tree direct/expanded outcome tuples differ in 35 of 40
main comparisons. Actual tree-dependent internal residual dimensions
also occur. These quantities include auxiliary variables and are not
automatically measures of new factor information.

In fact, in every unpinned degree-two control the first-factor
projection still has dimension \(\alpha-2\): the whole odd,
fixed-length first-factor space. Thus those smaller internal
dimensions have not reduced the number of candidate first factors.
The separate 64-candidate projected readout completes all 96 records,
including 77 incomplete closures, using 3,484 candidate divisions.
On these small controls much of that readout is simply bounded trial
enumeration; its completion is not evidence for (10).

There are also exact capped contrasts with unary pins. For one
two-pin \(N=60491\) control the direct degree-three computation
finishes with count zero, while the expanded computation reaches its
column cap. This establishes that the implemented costs differ; it
does not establish that the uncapped expanded closure would fail.

The checks retain all of these outcomes and exact literal factor
counts. They also check 640 complete small-circuit input assignments,
61,654 actual-solution consequence/reconstruction identities, and
four exact matches to the published canonical expanded circuit.
Six cap controls include a pre-enumeration projected-readout cap.
The result binds both producer and imported closure source hashes.

Reproduce the bounded suite with:

    python3 code/adder_presentations.py

All numerical outcomes in this section are working diagnostics.
The mathematical progress is the exact presentation change and
projected readout with their charged costs; the missing uniform
source/contraction theorem remains explicit.
