# Cubic boundary equations from the full retained source space

This continuation extracts cubic relations that a quadratic-only boundary
projection loses. On two of the four declared capped states, it obtains
respectively one and two nontrivial cubic equations in the internal factor
bits. For the first state, a short Boolean identity turns the acquired
cubic into a new quadratic equation. The fixed degree-three boundary
closures nevertheless remain nonflat in all four cases, so this stage
finds no further factor.

The producer is [higher_boundary_completion.py](../code/higher_boundary_completion.py),
with [all declarations, certificates and outcomes](../code/results/higher-boundary-completion-checks.json).
It uses the frozen
[geometric family](geometric-quadratic-family.md) and the separately checked
[degree-dependent flat-quotient helper](degree-flat-completion.md).
No old source, proof tape, cap status or numerical result is changed.

## 1. Which source space is used

For each selected final phase, let
\[
 B_V=\mathbb F_2[z_0,\ldots,z_{V-1}]/(z_i^2-z_i),
 \qquad S\subseteq B_{V,\le3}
\]
be its entire persistent cubic row space. This includes cubic pivots that
were never eligible for multiplication in the earlier low-quadratic
worklist. It is not replaced by \(S\cap B_{V,\le2}\).

Each retained row is reconstructed from its saved initial-generator or
parent-times-variable origin and the exact bitset of earlier row IDs used
in reduction. Its resulting pivot, degree and minimal-width byte hash are
checked. The previous independent audit binds the initial circuit,
coordinate transitions and every preceding acquisition phase. The new
computation charges its own reconstruction and I/O in addition to the
saved acquisition ledger.

The uniform source rule also inserts every unprocessed initial quadratic
of the final phase, with new charged echelon certificates. Denote the
resulting space by \(U\). In these four archived states all phase inputs
had already been processed, so \(U=S\). A separate small control exercises
the pending-input branch.

The observed factor forms are exactly the entries of the **final phase's
source chart** at the first-factor wire positions. They are not replaced
by the last readout's affine-reduced chart. At a capped source space,
these maps agree on actual solutions, but products of their differences
need not already belong to \(S\); changing them could change the exact
kernel being measured.

## 2. An exact cubic preimage, including missing coordinates

Let \(y_0,\ldots,y_{\alpha-1}\) be the first factor's bit variables and
let \(\phi(y_i)=f_i(z)\) be those observed affine forms. Substitution
induces the linear map
\[
 T:B_{\alpha,\le3}\longrightarrow B_{V,\le3}/U,
 \qquad q\longmapsto \phi(q)+U.                         \tag{1}
\]
The acquired boundary space is exactly \(R=\ker T\).

The producer enumerates the squarefree boundary monomials in increasing
degree and then numerical mask order. There are 93 for \(\alpha=8\)
and 130 for \(\alpha=9\). Every substituted polynomial is represented
exactly. If its cubic support contains an ambient monomial absent from
the old active-column list, that coordinate is appended; old source rows
have coefficient zero there. No missing term is discarded or interpreted
as an equation.

Normal-form reduction processes the highest pending coordinate. At an
old pivot it reduces by the corresponding immutable source row. At a
nonpivot it moves the coefficient to the remainder and continues below
it. Thus an absent high cubic cannot block reduction of an old lower
pivot. For each boundary monomial \(m_j\), the saved certificate gives
\[
 \phi(m_j)=r_j+\sum_i w_{ij}s_i.                         \tag{2}
\]
The \(s_i\) are the reconstructed source basis, including any newly
inserted pending input. A second elimination finds the complete kernel
of the columns \(r_j\), tracking both boundary coefficients and source
coefficients. Every returned row has an explicit identity
\[
 \phi\!\left(\sum_j a_jm_j\right)=\sum_i b_i s_i.        \tag{3}
\]
Independence of the kernel basis and rank-nullity certify completeness;
(3) alone would certify only soundness. All genuine source solutions
therefore satisfy every acquired boundary equation, without factor data
or an assumption that the old worklist had completed.

## 3. The fixed stronger closure and readout

On the boundary, the new algorithm applies the fixed operator
\[
 L_3(R)=\left(R+\sum_i y_iR\right)\cap B_{\alpha,\le3}.  \tag{4}
\]
The persistent elimination table uses degree-at-most-four columns and
multiplies only retained rows of degree at most three. The four runs use
degree three throughout; there is no adaptive degree increase. The largest
boundary table has 130 low columns and 256 high columns.

This inference can exceed the old global low-quadratic worklist. Its
soundness and its containment in the full global degree-three closure
follow directly from substitution: \(\phi(y_i)\) is affine, so a boundary
multiple maps into a linear combination of a source row and its variable
multiples; a boundary row of degree at most three maps to a source
polynomial of degree at most three. This is a statement about the final
phase's coordinates and available equations. It is not an equivalence
with the old global \(L_2\) process or a bound of three on expanded
certificates in all original circuit variables.

After completing (4), the helper tests whether
\(B_{\alpha,\le3}/R\) is represented by degree-at-most-two polynomials.
Its defect is
\[
 \delta=\dim(B_{\alpha,\le3}/R)
       -\dim\operatorname{image}(B_{\alpha,\le2}).        \tag{5}
\]
When \(\delta=0\), the quotient-operator completion and joint Boolean
eigenspace splitting give a polynomial list of points. The bound is
\(1+\alpha+\binom\alpha2\), namely 37 or 46 here, with an absolute
implementation ceiling of 64. Every proposed factor is checked by
integer division and the original multiplier circuit.

This is an explicitly changed readout contract: an affine cover still has
the old sixteen-candidate ceiling, but a completed flat quotient may use
its proved 37/46-point bound. No assignment cube is enumerated by the
public readout. The changed bound was declared before these four runs;
none of them reached a flat quotient, so it did not alter their outcomes.

## 4. Declared cases and actual new relations

The selected archived states were fixed before reconstruction:

| N | Tree | Final phase | V | Retained cubic rank | Old active columns | Old stop |
|---:|---|---:|---:|---:|---:|---|
| 32881 | seed zero | 1 | 63 | 22,860 | 37,131 | XOR cap |
| 67591 | seed zero | 0 | 100 | 9,865 | 100,000 | column cap |
| 130813 | canonical | 2 | 74 | 27,682 | 62,606 | XOR cap |
| 130813 | seed zero | 1 | 86 | 38,449 | 87,799 | payload cap |

All four source replays, exact preimages and boundary closures completed
within the new budgets. Their outcomes are:

| N / tree | Kernel rank | Missing coordinates appended | Closed boundary rank | Quotient / lower-image dimensions | Defect | Affine-cover dimension |
|---|---:|---:|---:|---:|---:|---:|
| 32881 / zero | 52 | 0 | 58 | 35 / 21 | 14 | 6 |
| 67591 / zero | 66 | 4 | 66 | 64 / 29 | 35 | 7 |
| 130813 / canonical | 68 | 0 | 69 | 61 / 29 | 32 | 7 |
| 130813 / zero | 66 | 0 | 66 | 64 / 29 | 35 | 7 |

Every observed form in these states is either the constant one or one of
the distinct free middle bits. Removing the two endpoint pins therefore
identifies the unquotiented substitution image with all degree-at-most-three
polynomials in \(r=\alpha-2\) variables. Its dimensions are 42,64,64,64.
Comparing with the measured image ranks 41,64,62,64 gives respectively
**one, zero, two, zero** genuinely new boundary equations beyond the
endpoint identities.

For N=32881, write the six middle bits as \(x_0,\ldots,x_5\), with
\(x_0\) the bit at position one in the factor. The new one-dimensional
space is generated by
\[
 g=x_0x_1+x_0x_2+x_1x_2+x_0x_3+x_1x_3+x_0x_1x_2.         \tag{6}
\]
It has no nonzero quadratic member. In the Boolean ring,
\[
 (x_0+x_1)g=(x_0+x_1)(x_2+x_3).                          \tag{7}
\]
Thus this actual source cubic yields a new quadratic consequence that
was absent from the old quadratic boundary preimage. Each of \(x_0g\)
and \(x_1g\) already has degree at most three, since the only cubic in
\(g\) contains both variables. In particular, the separately discussed
rule that multiplies eligible cubic rows while staying cubic can derive
(7) without a fourth-degree term. This is an algebraic deduction from the
saved boundary witness, not an extra run of that stronger global rule.
The declared boundary \(L_3\) closure increases the non-endpoint relation
rank from one to seven, while leaving the affine-cover dimension six.

For canonical N=130813 the two independent cubic equations, on its seven
middle bits, have squarefree monomial-mask supports
\[
 \{8,5,9,10,12,18,24,14,19,21\},\qquad
 \{64,66,68,72,96,70,74,76,98,100\}.                       \tag{8}
\]
Here mask \(m\) denotes \(\prod_{i:m_i=1}x_i\), and coefficients are
one in \(\mathbb F_2\). Their nonzero cubic supports are disjoint, so
no nonzero combination is quadratic. Boundary closure increases this
non-endpoint rank from two to three. The other two states have no
additional cubic boundary relation beyond the endpoint identities.

All four remain inconclusive: no new factor, no flatness, and no
polynomial-time factoring conclusion. The original four cap classifications
remain intact.

## 5. Charged work and storage

The new source/projection caps are per continuation, separately declared
from the earlier geometric budgets: source variables 128, ambient columns
200,000, retained basis rows 60,000, source insertions 200,000, term visits
20,000,000, coefficient/witness XORs50,000,000, selected bit work
\(2\cdot10^{12}\), and logical payload \(4\cdot10^9\) bits. Input
limits are 64 MiB compressed and 256 MiB decoded per proof; the inherited
family has a 128 MiB decoded limit. Decoding and compressed hashing use
bounded buffers. Basis, coordinate maps, polynomial buffers, image and
kernel certificates, and the residual-column pivot table are guarded
before allocation. Missing-coordinate growth is charged.

Source reconstruction and projection use the following selected counters:

| N / tree | Coefficient/witness XORs | Selected bit work | Peak logical bound |
|---|---:|---:|---:|
| 32881 / zero | 2,556,291 | 69,081,567,392 | 2,015,848,648 |
| 67591 / zero | 188,681 | 15,335,866,081 | 1,222,311,110 |
| 130813 / canonical | 9,117,955 | 429,618,927,080 | 2,787,803,464 |
| 130813 / zero | 663,183 | 41,381,315,037 | 2,802,842,383 |

The shared input decode/hash ledger is saved separately and paid once.
Each trial also retains its earlier public build, degree-two prefix,
residual rebuild, full geometric inference and readout work. Reconstructing
an archived table is an additional charge, not a replacement for acquiring
that table. Old metadata, including the earlier repeated baseline call,
is preserved.

Boundary saturation, flat completion, spectral splitting when applicable,
and candidate verification have separate helper ledgers. Each uses the
predeclared bounds of one million generated rows, ten million term visits,
ten million XORs, \(10^{10}\) selected bit work and 100 million logical
bits; \(\alpha\le9\), fixed degree three and at most 1,024 permitted
columns. The actual degree-three boundary closures use 516, 660, 689, 660
source insertions respectively. No helper cap is raised after an outcome.

These are selected arithmetic/index-width counters and logical scalar
payload bounds, not timings or measured resident memory. Python object
and allocator overhead is separate. The source limits apply to each
continuation plus the shared decoded input; archiving the four trial
outputs is an additional fixed-size outer collection. No claim that the
entire Python process has a 4-billion-bit resident-memory ceiling is made.
The preserved prior allocations and all newly performed work remain part
of the overall staged computation.

## 6. Checks and reproduction

Five small preimage controls compare every kernel vector with an
independent exhaustive linear-map check (at most eight boundary columns).
They include a missing high cubic with a reducible lower component, a
pending initial equation, a retained cubic that low-only projection would
omit, affine substitution of AND, and constant observations. Ten
projection resource controls, four bounded-reader controls, and six
closure/flatness controls are saved. A four-variable cubic control is
correctly nonflat. Literal assignments are used only in these small
independent controls, not to supply arithmetic candidates.

Every actual boundary image and kernel row has the source coefficient
witness (2) or (3). The generic closure has its own local multiplication
and reduction certificate. Known fixture factors are consulted only
**after** each public continuation returns, to evaluate retained equations
and verify any reported factors; they are never arguments to acquisition,
projection, closure or readout.

```sh
python3 code/higher_boundary_completion.py --small-only
python3 code/higher_boundary_completion.py \
  --output code/results/higher-boundary-completion-checks.json
```

No extra input, higher degree, conditional retry, full assignment search,
or cap rescue belongs to this declared experiment.
