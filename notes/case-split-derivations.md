# Case splits can reveal correlations missed at degree two

There is a simple quadratic family on which the existing degree-two affine
closure learns nothing, while one Boolean split learns arbitrarily many
independent affine relations. Both branches remain nonempty; ordinary
forward/backward propagation of pinned AND values does not explain the gain.
The construction also admits a shared-matrix implementation: retain the
original degree-two row basis and insert only the branch pin rows.

The [synthetic certificates](../code/case_split_examples.py) and
[shared inherited-degree matrix code](../code/shared_case_matrix.py) are
bounded implementations of these statements. They use the frozen
[Boolean linear closure](boolean-linear-closure.md) for explicit comparisons.
No factor is supplied to their inputs. The actual multiplication control
below gains internal affine information but does not yet shrink the
first-factor projected image.

## 1. A nonempty, acyclic quadratic family

For \(1\le j\le k\), take the variables
\[
 b,z_j,x_j,y_j
\]
with one shared \(b\), and equations in the Boolean quotient ring
\[
 g_{j,1}=x_j+bz_j=0,\qquad
 g_{j,2}=y_j+b(1+x_j)=0.                                    \tag{1}
\]
These are the two acyclic gates
\(x_j=b\mathbin{\mathrm{AND}}z_j\) and
\(y_j=b\mathbin{\mathrm{AND}}(\mathrm{NOT}\,x_j)\).
A separate NOT wire, if desired, is eliminated by its direct affine equation.
There are no assigned gate values from which a backward product-equals-one
rule could start.

Every generator in (1) has degree two. Under the frozen convention
\[
 M_D(F)=\operatorname{span}\{m g:
           \deg m+\deg g\le D\},                            \tag{2}
\]
with the budget imposed before Boolean reduction, \(M_2\) is just the span
of the displayed generators. Their quadratic monomials \(bz_j,bx_j\) are
all distinct. Thus no nonzero linear combination is affine. The baseline
degree-two closure stalls with all \(1+3k\) variables free.

Now split \(b\).

- For \(b=0\), the equations become \(x_j=y_j=0\), with all \(z_j\) free.
- For \(b=1\), they become \(x_j=z_j\) and \(y_j=1+x_j\), again with all
  \(z_j\) free.

Each branch has exactly \(2^k\) solutions and is an affine space. Combining
their affine consequences yields
\[
                         x_j+y_j+b=0\qquad(1\le j\le k).     \tag{3}
\]
The identities have explicit degree-three certificates:
\[
                  (1+b)g_{j,1}+g_{j,2}=x_j+y_j+b.           \tag{4}
\]
Here \(b^2=b\) is the Boolean-ring relation. The multiplier on the first
original quadratic generator has degree one, so (4) belongs to \(M_3\)
under the actual pre-reduction budget. No ambiguous reduced-degree shortcut
is being used.

The full affine hull of the solutions has dimension \(1+2k\), so (3) gives
exactly its \(k\) independent affine relations. One way to see the dimension
is to use the \(k\) directions changing \(z_j\) in the \(b=0\) branch, the
\(k\) directions changing \(z_j,x_j,y_j\) in the \(b=1\) branch, and one
direction joining the branches. These \(2k+1\) directions are independent.

Project onto the observed coordinates \((b,x_1,y_1,\ldots,x_k,y_k)\).
The actual image has \(2^k+1\) points, and its affine hull has dimension
\(k+1\), rather than the baseline \(2k+1\). Every individual observed bit
still takes both values. This is a correlation gain, not merely the discovery
of a fixed bit. It proves strict improvement over this baseline degree-two
presentation; it does not prove that case splitting dominates all inexpensive
circuit rewrites. Boolean absorption recognizes this particular family too.

## 2. How to combine sound branch information

An affine form \(\ell(x)\) over \(\mathbb F_2\) satisfies
\(\ell^2=\ell\) in the Boolean ring. Its branch selectors are
\[
 e_0=1+\ell,\qquad e_1=\ell,\qquad
 e_0+e_1=1,\qquad e_c(\ell+c)=0.                             \tag{5}
\]
Suppose branch \(c\) has a valid polynomial certificate
\[
 q_c=\sum_g h_{c,g}g+k_c(\ell+c).
\]
Then the exact lifting identity is
\[
 e_0q_0+e_1q_1
       =\sum_g(e_0h_{0,g}+e_1h_{1,g})g.                      \tag{6}
\]
In particular, if the same affine relation \(q\) is proved on both branches,
the left side is \(q\).

For nonempty affine covers \(H_0,H_1\), let \(E_c\) be the full vector space
of affine forms vanishing on \(H_c\), with constants included. Then
\[
 \operatorname{Ann}(\operatorname{aff}(H_0\cup H_1))
                         =E_0\cap E_1.                      \tag{7}
\]
The branch pins belong to \(E_c\). They must be retained: relations
\(y+z=0\) and \(y+z=1\) in the two branches, together with
\(\ell=0,1\), can imply \(y+z+\ell=0\).

A proved-empty branch has annihilator equal to the entire affine-form
space. An inconclusive or capped branch is not empty. It may contribute
only a previously established sound cover. Across several splits one
intersects the resulting sound covers, equivalently spans their relation
spaces. One must not intersect the two branch covers themselves: their
incompatible pin values make that intersection empty even when the original
system has solutions.

Affine projection commutes with taking an affine hull. Nevertheless,
projecting out internal variables before reinserting relations can lose
useful equations. An internal relation may simplify an original quadratic
generator and lead to additional consequences only after a refresh.
The actual control in §5 illustrates this distinction without claiming
that its observed image shrinks.

## 3. Affine-functional splits and degree accounting

The split need not be one coordinate. For example, replace \(b\) in the
one-pair construction by \(\ell=a+c\):
\[
 g_1=x+(a+c)z,\qquad g_2=y+(a+c)(1+x).                        \tag{8}
\]
The baseline degree-two affine space is still trivial. Splitting either
\(a\) alone or \(c\) alone leaves both branch closures with only that pin;
their merged cover supplies no new affine relation. Splitting \(a+c\)
instead yields
\[
 x+y+a+c=0,\qquad (1+a+c)g_1+g_2=x+y+a+c.                    \tag{9}
\]
This comparison concerns the declared splits \(a,c,a+c\), not every other
coordinate. In particular, it makes no assertion that another internal bit
could not provide the same information.

Degree statements must respect (2). A restricted generator \(g|_{\ell=c}\)
can have smaller degree than the original \(g\). If a restricted degree-\(D\)
row uses a multiplier of degree \(D-\deg(g|_{\ell=c})\), then lifting that
row by (6) uses the original generator with the safe budget
\[
            \deg g+\deg h_{c,g}+1.                          \tag{10}
\]
For original quadratics this is at most \(D+3\), or \(D+2\) if the relevant
nonzero restrictions never become constants. These are safe one-step bounds,
not an assertion that they are sharp. A solver that repeatedly substitutes
new affine consequences can build more complicated original-variable
certificates; its nominal restricted degree does not automatically bound
their degree by a fixed constant.

There is a clean \(D+1\) statement for the inherited-budget variant below.
It must not be transferred without proof to the stronger iterative
restriction procedure.

## 4. A shared inherited-degree matrix

Let \(R=M_D(F)\), with all monomials of degree at most \(D\) as columns.
For a fixed affine split \(\ell=c\), use exactly
\[
 R_c=R+(\ell+c)F_{D-1},\qquad
 E_c=R_c\cap F_1,                                           \tag{11}
\]
where \(F_j\) is the Boolean polynomial space of degree at most \(j\).
The original generators retain their original multiplier budgets.
There is no extra allowance when restriction would lower their degrees.

For every \(q\in E_0\cap E_1\), identity (6) now proves
\[
                         q\in M_{D+1}(F).                  \tag{12}
\]
Indeed, each original generator's multiplier in \(R_c\) had total budget
at most \(D\); multiplication by the affine selector raises that budget
by at most one. This inherited variant already proves every relation
in (3) and (9).

There is one distinction between (7) and (11): \(E_c\) in (11) is the
raw affine intersection of a row space. If it contains the constant one,
the branch is proved inconsistent, but that row space need not contain
every affine form at the same degree. The shared code keeps the raw
intersection for the precise claim (12). Replacing it by all affine forms
is a valid semantic empty-cover operation, but an arbitrary resulting
relation has the safe selector-times-affine-times-refutation bound \(D+2\),
not the unqualified certificate argument in (12).
All branches in the declared gain controls are affine-consistent.

Write
\[
 C=\sum_{j\le D}\binom Vj,\qquad
 P=\sum_{j\le D-1}\binom Vj,\qquad
 R_0=\sum_g\sum_{j\le D-\deg g}\binom Vj.                     \tag{13}
\]
The implementation builds the \(R_0\)-row base echelon form once. Each
branch inserts its \(P\) pin-multiple rows. Existing pivot rows are immutable:
new rows are reduced against them, and only newly created pivots are stored.
After extracting the branch affine intersection, deleting those new pivots
restores exactly the base matrix.

For \(s\) declared splits, this generates
\[
       R_0+2sP
       \quad\text{rows instead of}\quad
       2s(R_0+P).                                          \tag{14}
\]
Dense bitset insertion has the conservative bit bound
\(O((R_0+sP)C^2)\). Affine-space intersections and pooling add
\(O(s(V+1)^3)\) bit work. Row construction, variable masks, hashes and other
metadata are additional explicit-size work. One evolving matrix needs
\(O(C^2)\) row bits; monomial/index metadata, saved rollback IDs, and
affine outputs are included separately in the implementation's preflight.
No full copy of the base rows is made for each branch.

For fixed \(D\), a prescribed polynomial-size family of affine functionals
therefore has a polynomial explicit bound. Trying all coordinate splits is
one such family. There are \(2^r-1\) nonzero directions on an \(r\)-dimensional
affine cover, however. This implementation does not claim to inspect all
those directions in polynomial time when \(r\) grows. If a successful refresh
removes at least one independent variable, at most \(V\) such rank-improving
rounds are possible; this bounds the number of improvements, not the work
or probability needed to find the next one.

## 5. Declared controls and one actual arithmetic refresh

Run the two bounded suites from the repository root:

    python3 code/case_split_examples.py \
      --output code/results/case-split-examples.json
    python3 code/shared_case_matrix.py \
      --output code/results/shared-case-matrix-checks.json

The [synthetic results](../code/results/case-split-examples.json) cover
\(k=1,2,3,4\), the affine-functional example (8), and small exact hyperplane
counts. They enumerate 9,392 assignments, retain all 68 satisfying points,
and check 11 explicit degree-three identities. Both nonempty branch covers,
their merged relations, and their projected correlations are checked
against complete literal sets.

The two branch degree-two computations are compared with the actual
unsplit degree-three closure on the same generators. For \(k=4\), the
branch solvers generate no Macaulay rows after their direct affine
substitutions, whereas the degree-three run generates 192 rows with a
maximum 378 columns. Both obtain the same four affine relations. The
reported closure work excludes the separate hull-merging diagnostic;
these examples do not establish universal runtime dominance.

The [shared-matrix results](../code/results/shared-case-matrix-checks.json)
use \(k=1,2,4\) and one fixed public multiplication input:
\(N=2491\), factor lengths \(6,6\), degree two. The public baseline
preprocessing is actually rerun and charged; no stored solution supplies
the affine coordinates. Its 180-variable circuit stalls at 38 free
coordinates after 11 rounds, 25,977 term operations, and 420,840 charged
XOR operand bits. These costs are separate from the shared matrix below.

The predeclared splits are the first three nonconstant first-factor bit
functionals in that retained parametrization, namely bits \(1,2,3\).
The substituted system gives \(C=742\) columns and 41 base rows of rank 40.
For every branch, the saved basis digest and affine row space match an
independent fresh construction using the frozen Macaulay routine with
exactly the same generators and multiplier budgets.

| Matrix-phase quantity | Shared basis | Six fresh matrices |
|---|---:|---:|
| Generated rows | 275 | 480 |
| Bitset XORs | 877 | 2,322 |
| Charged XOR operand bits | 106,035 | 477,760 |

The differences equal exactly five repeated base constructions. Hashing,
source preprocessing and affine merging are not concealed in these
matrix-phase counters.

The pool gives three independent global affine relations. One is an internal
wire equal to zero; another is \(x_1+x_3+x_4+y_4+1=0\); the third is a parity
of four partial-product wires. One predeclared refresh reinserts all three
into the same degree-two closure under unchanged caps. It stalls at full
residual dimension \(31\), down from \(38\), while the first-factor projected
rank stays \(4\). Thus this is a genuine internal simplification and an
exact sharing benefit, not a demonstrated projected-rank drop or a completed
count. No selectors are changed and no further refresh is run.

All source/dependency hashes and capped outcomes are retained. The shared
suite checks nine resource exits. Matrix row/column/storage limits are
preflighted, bitset work is capped, and the small affine merge has a separate
preflighted bit bound. An unfinished pool returns no pooled relation list.
No degree or resource cap is raised to rescue a control.

## 6. A precise conditional random-split target

Suppose a sound first-factor affine cover is \(A=a+U\subseteq\mathbb F_2^\alpha\),
with \(\dim U=r\ge2\), and the genuine projected factor set is exactly
the two distinct vectors \(p,q\) contained in that cover.
Sample \(w\) uniformly in the ambient \(\mathbb F_2^\alpha\) and reject it
exactly when its dot product with every basis vector of \(U\) is zero.
The restriction map \(w\mapsto(u\mapsto w\cdot u)\) is onto \(U^*\), with
equal fibers of size \(2^{\alpha-r}\). Accepted restrictions are therefore
uniform nonzero functionals. Acceptance is \(1-2^{-r}\ge3/4\), so uncapped
sampling needs at most \(4/3\) ambient draws in expectation. A cap of \(T\)
draws has unresolved mass \(2^{-rT}\), not a completed split.

Exactly
\[
 \frac{2^{r-1}-1}{2^r-1}\ge\frac13                         \tag{15}
\]
of accepted directions annihilate the nonzero difference \(p+q\). For
those directions the two genuine points lie in one half, so the other half
is empty. This is a dependence-safe geometric statement: it assumes neither
independent branch outcomes nor random hidden factors.

If an explicitly bounded refuter recognizes that empty half and retains
the refutation in a completed update with conditional probability at least
\(\eta\), uniformly over the reached histories and the directions in (15),
trying both branches yields a rank improvement with
probability at least \(\eta/3\). Sampling costs \(\alpha\) random bits and
\(r\) charged dot products per ambient draw, and both branch computations
must be charged. The geometric fraction is proved; the required uniform
refutation guarantee on the actual arithmetic family is still an additional
premise. Neither the synthetic identities nor the single internal-rank
improvement above establishes it.
