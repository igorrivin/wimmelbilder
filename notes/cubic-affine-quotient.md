# One cubic consequence pass after the affine case pool stalls

The [bounded implementation](../code/cubic_affine_quotient.py) computes the
complete affine part of the degree-three Macaulay space on two fixed
residual systems. These are the final, publicly acquired charts from the
[batched case experiment](batched-case-pool.md), for the two direct
presentations of \(N=10403\). It finds two new affine relations in the
canonical presentation and one in tree seed 0. Every affine output has a
separately expanded source-row certificate.

This is a stronger inference calculation than the completed 15-selector
degree-two pools on those charts. It uses an explicitly new degree-three
budget. It does not apply the resulting relations, perform another closure
round, enumerate factor candidates, or establish a general completeness
claim.

## 1. The exact space being computed

Let
\[
 \mathcal B_v=\mathbb F_2[z_1,\ldots,z_v]/(z_i^2-z_i)
\]
and let \(F_j\) be its squarefree degree-at-most-\(j\) subspace. In this
stage every nonzero supplied residual generator \(g\) has degree exactly
two. The implementation explicitly rejects nonzero constant or affine
generators; it does not silently omit their additional permitted Macaulay
multipliers.

For this input class,
\[
 R=M_2=\operatorname{span}\{g\},\qquad
 M_3=R+\sum_{i=1}^v z_iR
     =\operatorname{span}\{g,z_i g\}.                    \tag{1}
\]
All products in (1) are Boolean-reduced. Equation (1) is an exact identity,
not a selected subset of cubic rows. The outputs are
\[
                         M_3\cap F_1.                   \tag{2}
\]
The same elimination also records the rank and a basis of
\[
                         L(R)=M_3\cap F_2.               \tag{3}
\]
The recorded quadratic certificates are stored but not independently
expanded in this suite. Affine certificates are always independently
expanded before an affine row is marked verified.

The original Boolean multiplication system is immutable. Its final affine
chart is loaded from the frozen public acquisition record, whose source,
dependencies, full work, and artifact hash are retained. The driver actually
resubstitutes all original equations through that chart, checks all installed
affine relations, and checks equality with the saved final residual system.
Thus the stage does not acquire a convenient factor-dependent residual
system for free.

## 2. Quotienting by the already known quadratic space

Order monomials by degree, with cubic columns above quadratic columns and
quadratic columns above affine columns. First compute an echelon basis of
\(R\). Reduce each row \(z_i g\) by its quadratic pivots, then echelon the
resulting quotient rows. These normal forms contain no old pivot columns.

Let \(\pi:F_3\to F_3/R\) denote this normal-form map. The streamed rows
span \(\pi(M_3)\); adjoining the old basis therefore spans exactly \(M_3\).
Because every old basis row has degree at most two, normal-form reduction
does not alter cubic coefficients. The old and new bases have disjoint
pivots. In the final degree-ordered echelon basis, the rows with affine
pivots form a basis of (2), and the rows with degree-at-most-two pivots form
a basis of (3). A higher pivot cannot cancel in a linear combination of
distinct echelon rows without using a higher-pivot row of the same index.

Only monomials appearing in at least one normalized source row \(g\) or
\(z_i g\) receive explicit columns. Row addition cannot introduce a
previously absent monomial, so this support compression is exact. In the
two actual systems it reduces 7,176 and 13,288 possible degree-three
columns to 3,682 and 6,284 active columns.

Every source row has a fixed index
\[
  \operatorname{index}(g_j,z_i)=j(v+1)+i+1,
  \qquad \operatorname{index}(g_j,1)=j(v+1),              \tag{4}
\]
using zero-based generator and variable indices. Elimination carries a
bit-vector of source-row coefficients beside each polynomial row. A
reported affine row is checked independently by expanding its selected
original generator terms and Boolean monomial multipliers from (4), not by
reusing the encoded or reduced matrix rows.

## 3. Relation to the affine split space

For a nonconstant affine selector \(\ell\), put
\[
 Q_\ell=(R+\ell F_1)\cap(R+(\ell+1)F_1).                \tag{5}
\]
These are the common *quadratic* branch rows. The earlier affine-only
routine takes \(Q_\ell\cap F_1\), then pools those affine spaces across its
selected directions.

There is an exact description of (5):
\[
 Q_\ell=R+\{\ell r:r\in R,\ \deg(\ell r)\le2\}.       \tag{6}
\]
For the forward inclusion, write
\(q=r_0+\ell h_0=r_1+(\ell+1)h_1\). Boolean idempotence gives
\[
                         q=r_0+\ell(r_0+r_1).
\]
The displayed product has degree at most two since \(q,r_0\in F_2\).

For the reverse inclusion one needs filtered Boolean divisibility, not
ordinary division of formal polynomials. If \(f\in F_D\) vanishes on
\(\ell=0\), make an invertible affine change of Boolean coordinates with
first coordinate \(\ell\). Such a substitution preserves the degree
filtration. In those coordinates, the squarefree expansion of \(f\) has
no terms independent of the first coordinate, so
\(f=\ell h\) with \(h\in F_{D-1}\). Applying this to \(\ell r\) and
\((\ell+1)r\), both of degree at most two, proves (6).

In particular,
\[
 \sum_\ell(Q_\ell\cap F_1)
 \ \subseteq\ \left(\sum_\ell Q_\ell\right)\cap F_1
 \ \subseteq\ M_3\cap F_1.                             \tag{7}
\]
The sums may range over any finite family, or every affine selector. The
first inclusion can lose information when common quadratic rows from
different selectors are discarded before combining them. The final space
also permits collective cubic cancellation among different
multiplier-generator rows. No converse to (7), and no equality between
all affine splits and the complete cubic space, is asserted here.

This explains why the new calculation need not be a faster implementation
of the old output space. On the two actual charts the old specified
15-selector affine pool was empty, whereas (2) has dimensions two and one.
It does not show that every affine selector would have failed individually.

## 4. Explicit new bounds and certificates

This stage keeps the earlier degree-two outcomes unchanged and declares
the following new degree-three caps per residual system:

| Quantity | Cap |
|---|---:|
| Variables | 43 |
| Nonzero quadratic generators | 64 |
| Supplied source terms | 1,000 |
| Generated \(g,z_i g\) rows | 2,100 |
| Active columns | 6,500 |
| Raw product-term visits | 25,000 |
| Independent affine-certificate term visits | 25,000 |
| Coefficient and witness XORs combined | 1,000,000 |
| Charged coefficient/witness/construction bit work | \(10^9\) |
| Logical source/matrix/witness/index working bits | 25,000,000 |

The preflight has two stages. Before constructing sparse source rows, it
bounds their possible terms, descriptors and column labels. After their
exact active support is known, it checks the matrix, witness, index and
mandatory affine-output payload before allocating the corresponding
tables. The optional degree-at-most-two output payload is also counted and
checked before its polynomial lists are constructed. If it does not fit,
the complete low-degree rank remains recorded but that optional basis is
not serialized. In both actual runs it fits.

Witness XORs are charged alongside polynomial coefficient XORs. Source
normalization, product construction, column scans, index work, base
reduction tests, output extraction and certificate expansion also have
recorded visits and conservative operand-bit charges. These are explicit
selected work counters, not exact Python instruction counts or measured
physical memory. Logical bit bounds exclude interpreter object overhead
and JSON formatting; the prior acquisition record has its own separately
charged source and trace storage.

For a system with \(g\) quadratic generators, there are exactly
\((v+1)g\) source rows. With \(C\) active columns and \(R_s=(v+1)g\),
a basic dense implementation needs polynomial work, for example
\(O(R_s^2(C+R_s))\) coefficient-and-witness bit work, and
\(O(R_s(C+R_s))\) bits for working rows and witnesses, in addition to source
and index storage. The counters and dynamic work caps retain actual costs;
the polynomial expression is not a promise that every input finishes under
these numerical caps. A cap never reports a complete affine space. Already
verified affine rows may be retained, with incomplete status explicit.

## 5. The declared one-pass outcomes

The [saved results](../code/results/cubic-affine-quotient-checks.json) contain
both runs, their prior acquisition costs, residual rebuilds, complete new
matrices' ranks, all affine certificates and the optional quadratic bases.

| Quantity | Canonical LIFO | Tree seed 0 |
|---|---:|---:|
| Current variables | 35 | 43 |
| Quadratic generators | 46 | 46 |
| Original quadratic rank \(\dim R\) | 41 | 46 |
| Source rows | 1,656 | 2,024 |
| Active columns | 3,682 | 6,284 |
| Full cubic-space rank | 1,458 | 2,020 |
| Rank of \(M_3\cap F_2\) | 196 | 222 |
| New low-degree rank over \(R\) | 155 | 176 |
| Rank of \(M_3\cap F_1\) | 2 | 1 |
| Raw product-term visits | 11,520 | 14,388 |
| Affine-certificate term visits | 284 | 39 |
| Charged bit work | 334,463,952 | 877,776,153 |

Both base spaces have affine rank zero. Using zero-based current parameter
indices, the two canonical affine rows are
\[
 z_3+z_9+z_{10}+z_{11}+z_{12}+z_{22}+z_{23}+z_{24},
 \qquad z_2+z_3+z_9+z_{10}+z_{12}+z_{29},
\]
and the tree-0 row is
\[
                              1+z_1+z_2+z_4+z_5.
\]
Their certificates use 23, 32 and 9 source rows, respectively. They are
also lifted through the retained original-variable anchors. The prior
public acquisition costs remain 35,727,280 and 29,996,457 selected bits,
plus their other saved ledgers and builder work. The new residual rebuilds
take 2,107 and 2,128 polynomial term operations. None of these costs is
absorbed into a free input oracle.

The principal matrix/witness/source bounds are 10,328,782 and 19,155,558
logical bits. Storing the optional low-degree bases adds 406,476 and
509,743 bits, respectively. Those quadratic witnesses are explicitly
labeled stored but not independently replayed. The three affine
certificates are independently replayed without exception.

Only after the production calculations, literal small factor assignments
are used for diagnostics. They verify all 604 original-equation
evaluations, 16 installed-equation evaluations, four chart reconstructions,
and six evaluations of the new global affine rows. No factor is passed to
construction or inference. This stage does not refresh the affine charts,
so their recorded projected factor ranks remain the previously acquired
rank five; no further reduction or factor output is claimed.

Four fixed tiny systems compare the quotient implementation with an
independent full-column degree-three elimination and literal solutions.
They include one AND relation, three correlated product relations, and the
two earlier correlation families. Ten resource controls and three rejected
lower-degree input controls pass. Source, dependency and prior-artifact
hashes are saved.

Run the exact declared suite with:

    python3 code/cubic_affine_quotient.py \
      --output code/results/cubic-affine-quotient-checks.json

Equation (1), the quotient argument and certificate replay establish what
this one pass computes. They do not establish that degree three suffices
on every residual multiplication system, or that repeated low-degree
retention must acquire all required factor-bit relations. The degree bound
is relative to this retained chart; after earlier substitutions and learned
relations, it is not a uniform degree-three certificate bound in the
original multiplication variables.
