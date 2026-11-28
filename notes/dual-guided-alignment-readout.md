# Deterministic complete alignment readout by dual separation

The complete alignment menu need not be materialized before testing the
prefix family. Its component structure gives a separation oracle: one
homogeneous dual tests all rows of a scale by accumulating shared bins.
Every nonzero bin supplies a new independent row. Exhausting the scales
supplies a dual for the complete menu.

This is an ordinary algorithm and proof for the named complete alignment
family. It preserves the whole target relation space, not only the
individual target values. It does not prove that this family determines
every factor-prefix query. Its source implementation and numerical controls
are separate checkpoints under the new prefix-interface declaration.

## 1. Fixed coefficient and value conventions

Use the original full $E$-cell partition. Acquire its public singleton
point corrections, ordinary symmetry/root rows, margins, range zeros and
the correctly assembled annular promise. Let $B$ denote the currently
acquired valued row space, starting with this baseline. Known-row
certificates retain both coefficients and right-hand sides.

The ambient coefficient dimension is $V=O(E^2)$, after any explicitly
acquired point projection and symmetry reduction. A homogeneous dual $z$
annihilates every coefficient row of $B$. In full ordered-cell coordinates
it extends to a symmetric matrix with zero diagonal, and with zero entries
on point-removed coordinates. Known-zero entries also vanish because
their unit rows belong to $B$. The entries $z_{ij}$ for $i<j$ therefore
encode the entire dual. It is a functional on coefficient rows, not an
alternative arithmetic inverse permutation.

For a target coefficient vector $w\notin B$, ordinary exact elimination
constructs such a dual with $w\cdot z=1$. For example, reduce $w$ by
the acquired echelon basis, choose a nonzero free coordinate of the
remainder, and solve the pivot coordinates of $z$ in ascending pivot
order. This costs $O(V^2)$ binary operations; it does not assume a
separation oracle for arbitrary row families.

## 2. One bin pass tests every row of one scale

For a scale $\beta$, acquire its complete components on the original
full partition. Let $L(i),R(i)$ be the component labels of source and
target cell $i$. Component $c$ has aligned unions $\beta A_c=B_c$.
The complete generating rows are the diagonals
$A_c\otimes B_c$ and the polars
$A_c\otimes B_d+A_d\otimes B_c$ for $c\ne d$.

Start unordered component bins at zero. For every $i<j$ with $z_{ij}=1$,
toggle the two bins

$$
                  \{L(i),R(j)\},\qquad \{L(j),R(i)\}.
$$

Equal labels give a diagonal bin, counted once per toggle. The final
diagonal bin $\{c,c\}$ is exactly the pairing with
$A_c\otimes B_c$. For $c\ne d$, bin $\{c,d\}$ is exactly the
pairing with its polar row. This follows by expanding the ordered-cell
coefficient sum and grouping $(i,j)$ and $(j,i)$; symmetry and zero
diagonal of $z$ justify precisely these two toggles.

The labels come from the full original components, even after public
point projection. Extending $z$ by zero on the removed coordinates makes
the bin computation equal to pairing with each whole projected row.
Neither cropping the components nor assuming transport invariance of the
public point set is valid.

Thus zero bins mean that $z$ annihilates the entire scale's row span.
A nonzero bin selects one row $r$ with $r\cdot z=1$. Since $z$
annihilates $B$, this row is independent of $B$.

A fresh dense mutable bin array costs $O(E^2)$ initialization and
$O(|\mathrm{supp}(z)|)$ toggles. A shared timestamp/touched-bin arena
can instead make repeated initialization proportional to the touched
bins; that refinement must be implemented before claiming it. Repeated
updates of a single $E^2$-bit integer are not constant-cost bin writes.
With either appropriate array implementation, the conservative bound is
$O(E^2)$ small-index operations per scale, with index/address work paid.

## 3. Complete readout of one target

Use the complete boundary-anchor scale catalogue and the already supplied
constant-mask information. For a requested whole target:

1. Reduce its corrected coefficient row against $B$. If the remainder
   is zero, return the acquired value and coefficient proof.
2. Otherwise construct $z$ with $Bz=0$ and $w\cdot z=1$.
3. Scan the scale components through the bin test. A nonzero bin gives
   an independent source row. Acquire its value, add it to $B$, and
   repeat the target reduction.
4. If every scale has zero bins, return $z$ as a complete-menu dual.

Component templates are acquired once and reused. They can be acquired
lazily during the scan. A missing or capped template does not count as
a zero test and cannot complete the rejection certificate.

For a selected polar row the original value is zero. For a selected
diagonal, acquire the roots of $\beta^{-1}N$ and locate them in its
source component. Cache that root set by scale. Apply the exact point
correction to the whole selected row before inserting its value.

Each hit increases the acquired coefficient rank, so there are at most
$V$ hits in total. A no-hit scan annihilates every generating row of
every scale, as well as the baseline. The catalogue's completeness
therefore makes it a dual for the complete alignment menu. This proves
exact agreement with full-menu target membership and values.

The complete arithmetic menu is consistent on the actual-kernel and
semiprime premise. Coefficient annihilation of unselected rows does not
independently check their uncomputed right-hand sides on arbitrary
nonpromised inputs. Only acquired values receive an executable
consistency check in this lazy procedure.

## 4. Preserve every relation in the prefix family

Let $D:\mathbb F_2^q\to\mathbb F_2^V$ map original obligation labels
to their corrected coefficient rows. Keep every label, including empty
odd masks, and retain each removed scalar correction $c_i$ separately.
A returned original relation includes $\sum_i\lambda_i c_i$ in its
value. We want the entire relation space

$$
                  \mathcal L=\{\lambda:D\lambda\in A\},
$$

where $A$ is the complete alignment-plus-baseline span. Testing only the
individual $D_i$ would miss readable combinations.

Maintain a known relation subspace $K$ and a candidate subspace $C$,
initially $K=0$ and $C=\mathbb F_2^q$. The invariant is
$K\subseteq\mathcal L\subseteq C$. Choose any
$\lambda\in C\setminus K$ and apply the preceding target procedure
to $D\lambda$, reusing the same acquired row basis $B$.
After a row hit, retain this active $\lambda$ and repeat only its test;
do not eliminate all target generators anew at every hit.

* A determined target gives an exact valued relation. Adjoin $\lambda$
  to $K$, retaining its scalar and proof.
* A complete-menu dual $z$ gives $h=D^{\mathsf T}z$. Since
  $h\cdot\lambda=1$, replacing $C$ by $C\cap\ker h$ strictly
  decreases its dimension and retains every true relation.

Every terminal target call decreases $\dim C-\dim K$ by one.
There are at most $q$ such calls, while all calls together add at most
$V$ independent source rows. At termination $K=C=\mathcal L$,
proving completeness of the original labelled relation family and its
values. The actual upper rectangle may be included as a further target;
its known zero-row relation to the diagonal obligations is retained.

## 5. Cost and retained certificates

There are $m=O(E^2)$ catalogue scales. Acquiring all component templates
costs $O(E^3(n+1)^2\log(E+2))$ schoolbook bit work by the sparse
compiler. Root values are acquired only when used and cost at most
$O(E^2(n+1)^2)$ across all scales.

One dual construction/reduction costs $O(V^2)$ binary operations. One
complete bin scan costs $O(mV)$ small-index operations. There are at
most $V+q$ such iterations, giving

$$
                     O\bigl((V+q)(V^2+mV)\bigr).
$$

Target-coefficient selection and relation-space bookkeeping are separately
bounded polynomial operations. For the actual prefix family $q=O(E)$,
they fit the displayed $O(E^6)$ bound; known target remainders may also
be maintained incrementally. Forming only the selected source rows and
their shared elimination proofs fits the same bound. In the existing
binary-field-operation convention, the combined bound is

$$
 O\bigl(E^3(n+1)^2\log(E+2)+E^6+qE^4\bigr),
                   \qquad q=O(E).
$$

Explicit small-index multiplication, addressing and deterministic
bookkeeping can add logarithmic factors. The bit-work statement is
therefore $\widetilde O(E^3(n+1)^2+E^6)$ in this regime. This method
is deterministic; it does not invoke the earlier randomized sketch
acceptance theorem or assume a favorable distribution of row ranks.

Only $O(V)$ independent added rows need coefficient/proof storage.
An unexpanded XOR proof DAG, stored duals and target bookkeeping require
$\widetilde O(E^4)$ coefficient/index bits, in addition to the
$O(E^3(n+\log(E+2)+1))$ retained component certificates. Store each
dual, its deterministic scan endpoint and selected bin; the verifier
can reconstruct the bins from retained labels. Retaining every bin
array for every scale and every iteration would lose this storage bound.

The result is an exact, cheaper way to acquire all relations of the
specified menu on the actually requested prefix family. Whether these
relations suffice for general factorization, and how an additional
readable family should be acquired when they do not, remains the
arithmetic target.
