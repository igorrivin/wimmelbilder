# Acquiring signed unimodular terms for the carry parallelepiped

This note gives a concrete decomposition and certificate interface for
the actual [single-carry polytope](single-carry-lattice-generating-function.md).
It concerns acquisition of its signed multivariate generating function,
before the supplied-term jet evaluator is called. No lattice instance
or numerical producer was run to establish these statements.

## 1. An eight-vertex polytope, including singleton integer bands

Use the raw dyadic case $K=2^h$, $h\ge2$, $p\mid K/2$, odd $c$, and
integer slope $\alpha$. Write
$$
 z_1=u,\quad z_2=\alpha u+\beta-pt,\quad
 z_3=cu-Kv+\delta,\qquad \delta=(c-1-K)/2.
$$
All three forms are integer-valued on integer $(u,t,v)$. The intended
integer bands are
$$
 A\le z_1<B,\qquad L\le z_2<U,\qquad0\le z_3<K/2.
$$
An empty first or second interval is handled immediately. Otherwise
replace the bands, over real coordinates, by
$$
 A-\tfrac12\le z_1\le B-\tfrac12,\quad
 L-\tfrac12\le z_2\le U-\tfrac12,\quad
 -\tfrac12\le z_3\le K/2-\tfrac12.
$$
These padded bands have exactly the same lattice points. They all have
positive real width even when an original integer band contains only
one possible value. Their affine map has determinant $pK\ne0$, so
the resulting polytope is a full-dimensional rational parallelepiped
with exactly eight simple vertices. There is no degenerate-dimensional
case left to hide in a three-dimensional cone routine.

For the H-representation convention $b+a_1u+a_2t+a_3v\ge0$,
the exact six integral rows are
$$
\begin{pmatrix}
1-2A&2&0&0\\
2B-1&-2&0&0\\
2\beta-2L+1&2\alpha&-2p&0\\
2U-1-2\beta&-2\alpha&2p&0\\
c-K&2c&0&-2K\\
2K-c&-2c&0&2K
\end{pmatrix}.
$$
These rows encode the padded real polytope, not an enlargement of its
integer point set. All three variables are integer variables; no
nonnegativity assumption on $t$ or $v$ is added.

The vertices are acquired directly from the eight endpoint triples by
$$
 u=z_1,\qquad t=(\alpha z_1+\beta-z_2)/p,\qquad
 v=(cz_1+\delta-z_3)/K.
$$
Facet normals, vertices and their active endpoint choices can all be
checked by exact rational arithmetic. Every supporting tangent cone
has primitive edge directions, with appropriate signs,
$$
            (K,\alpha K/p,c),\quad e_2,\quad e_3.
$$
The first ray is primitive because $c$ is odd, and the ray determinant
has absolute value $K$. The outward normal matrix instead has columns
with signs chosen from
$$
               e_1,\quad(\alpha,-p,0),\quad(c,0,-K).
$$
Its determinant has absolute value $pK$ before any primitive
normalization. In the raw unit-slope case these columns are primitive.
The primal ray index and the normal-cone index must not be confused.

## 2. Use signed decomposition in the dual space

For each vertex $v$, let $N_v$ be its outward normal cone. With the
positive dual convention $C^*=\{x:\langle x,y\rangle\ge0\ \forall y\in C\}$,
the tangent cone is $v-N_v^*$. Decompose $N_v$ into full-dimensional
unimodular cones with signs, modulo lower-dimensional cones. Polarity
turns those discarded errors into cones containing a line; translation
by the same $v$ preserves that property. Their lattice generating
function valuation is zero. Brion's identity then sums the eight
vertex contributions.

This is the precise duality justification in
[Barvinok–Pommersheim, Remark 4.3 and the proof of Theorem 4.4](https://library.slmath.org/books/Book38/files/barvinok.pdf).
It is not permission to discard lower-dimensional cones in a primal
decomposition: those can contain indispensable lattice points.
The rational apex is retained throughout. No irrational perturbation
of each recursively generated primal face is needed for this route.

## 3. An exact three-dimensional split and its signs

Let the current normal cone have nonsingular integer ray matrix $U$
(columns are rays), and put $\Delta=|\det U|$. Acquire a nonzero
integer $w=U\lambda$. Negate $w,\lambda$ together if necessary so
that at least one $\lambda_i>0$. For each nonzero $\lambda_i$, form
$U_i$ by replacing column $i$ by $w$. Then
$$
 [\mathrm{cone}U]
 =\sum_{\lambda_i\ne0}\mathrm{sign}(\lambda_i)
          [\mathrm{cone}U_i]
 \quad\hbox{modulo lower-dimensional cones}.
$$
The sign of a child is its parent's sign times
$\mathrm{sign}(\lambda_i)$, not simply its determinant sign.
Determinants satisfy $\det U_i=\lambda_i\det U$.

One direct check of the indicator identity works in coordinates of
$U$. Away from finitely many boundary hyperplanes, set
$$
 q_+=\min_{\lambda_i>0}x_i/\lambda_i,\qquad
 q_-=\max_{\lambda_i<0}x_i/\lambda_i.
$$
The positive child, if present, is the unique minimum positive index
and contributes when $q_+\ge\max(0,q_-)$. The negative child, if
present, is the unique maximum negative index and contributes with
a minus sign when $0\le q_-\le q_+$. Their difference is exactly
the indicator of all $x_i\ge0$, also imposing $x_i\ge0$ on zero
coordinates of $\lambda$. If there are no negative coordinates,
only the positive contribution is present. The exceptional equalities
lie in lower-dimensional polyhedral cones. Requiring a positive
coordinate matters; an all-negative choice is first reversed.

Positive primitive normalization of a new ray changes no cone or
child sign. Record any such division explicitly, and use the actual
normalized child matrix in subsequent determinant calculations.

## 4. Acquiring a short split with exact LLL

Apply LLL with parameter $3/4$ to the integer lattice basis
$\Delta U^{-1}$, which is an integer signed adjugate. Its lattice
determinant is $\Delta^2$. Dividing its first reduced vector by
$\Delta$ gives a nonzero
$\lambda\in U^{-1}\mathbb Z^3$ satisfying
$$
               \|\lambda\|_2\le\sqrt2\,\Delta^{-1/3}.
$$
This is the standard determinant bound obtained from the LLL
size-reduction and Lovász inequalities in dimension three. In
particular $w=U\lambda$ is integral, and
$$
          |\det U_i|\le\sqrt2\,\Delta^{2/3}.
$$
For $\Delta\ge8$ this is at most $\Delta^{5/6}$. Hence the
large-index branch depth is $O(\log\log(\Delta+2))$, and each node
has at most three children. The number of leaves is polynomial in
$\log(\Delta+2)$ for this fixed dimension. LLL is applied to exact
integers/rationals; a floating approximation alone is not the short
vector or determinant certificate.

A sharper leaf count follows directly from the displayed determinant
recurrence. In base-two logarithms, put $L=\log_2\Delta$ and
$H=L-3/2$. Then $H'\le(2/3)H$. While $\Delta\ge8$ one has
$H\ge3/2$. Thus at most
$$
 1+\left\lceil\log_{3/2}\max\{1,H/(3/2)\}\right\rceil
$$
large-index splits occur on a branch. The extra one handles equality
at the threshold. At most six strictly decreasing small-index splits
then remain. With branching at most three, the leaf count is
$$
 O\!\left((1+\log\Delta)^{\log_{3/2}3}\right),
 \qquad \log_{3/2}3<2.71.
$$
This counts leaves; the exact reduction and encoded-integer work at
every node still have to be charged separately.

The implementation literature uses lattice reduction for this split;
the author's [barvinok manual, signed-decomposition section](https://barvinok.sourceforge.io/barvinok.pdf)
and its [decomposer source](https://github.com/inducer/barvinok/blob/master/decomposer.cc)
give concrete implementations of the short-vector/child-cone interface.
The mathematical reduction here fixes the exact norm guarantee to be
verified, rather than inheriting an unspecified heuristic.

For the remaining constant indices $2\le\Delta\le7$, no point
enumeration is necessary. Some standard basis vector $e_j$ has
$U^{-1}e_j$ nonintegral, since otherwise $U^{-1}$ would be integral
and $U$ unimodular. Set
$$
 \lambda=U^{-1}e_j-\lfloor U^{-1}e_j\rfloor,\qquad
 w=e_j-U\lfloor U^{-1}e_j\rfloor.
$$
Then $w$ is integral, $\lambda\in[0,1)^3$ is nonzero, and every
nonzero child determinant is strictly smaller than $\Delta$.
Checking the three columns and taking exact rational floors acquires
this split in polynomial bit work. Index one terminates.

The encoded-coordinate bound must accompany the determinant bound.
For large-index steps the coordinate magnitudes of $\lambda$ are
less than one; the fallback has the same property. Thus
$\|w\|_\infty\le3\max_{ij}|U_{ij}|$. Matrix entry widths increase
by only a constant per level. Exact adjugates, LLL transformations and
rational floors have polynomial encoding and work in the current
width. With fixed dimension, constant initial vertex count and the
depth bound, this proves polynomial total encoded acquisition, not
just a small determinant at the final leaves. Actual capped attempts
still retain all entered work and unfinished branches.

## 5. The rational-apex numerator rule

At a unimodular outward-normal leaf $U$, the primal tangent rays are
the columns of
$$
                        V=-U^{-\mathsf T}.
$$
This is an integer unimodular matrix. For the original rational vertex
$v$, define
$$
                 n=V\lceil V^{-1}v\rceil.
$$
The ceiling is componentwise in the **unimodular coordinates**, not
in the original coordinates of $v$. Since $V^{-1}x$ is integral for
every integer $x$, one has exactly
$$
 (v+\mathrm{cone}V)\cap\mathbb Z^3
          =n+V\mathbb Z_{\ge0}^3.
$$
The leaf's signed rational term is therefore
$$
                   \sigma\frac{X^n}{\prod_{i=1}^3(1-X^{V_i})}.
$$
All exponents are signed integers, every denominator basis is
unimodular, and the coefficient is $\sigma\in\{\pm1\}$. The eight
signed vertex sums give the original padded polytope's integer
generating function, hence the same single-carry mask. The affine
output substitution and scalar prefactor are applied only afterward.

## 6. One shared decomposition for changing prefix endpoints

Fix $\alpha,p,c,K$ and let $\beta,A,B,L,U$ vary from query to query,
always handling empty bands directly. The strict padded widths leave the
same eight corner orientations. Their outward-normal cones depend only
on $\alpha,p,c,K$ and those orientations; neither endpoints nor $\beta$
enter them. Acquire the eight signed dual decompositions once, retaining
each leaf's corner label, sign and unimodular primal basis $V$.

For each later query only its eight rational vertices $v$ and the leaf
numerators
$$
                         n=V\lceil V^{-1}v\rceil
$$
change. If the shared decomposition has $H$ leaves and $b$ bounds both
the acquired leaf encoding and the current input encoding, $q$ supplied
queries require $O(qH\,\mathrm{poly}(b))$ exact numerator-update bit
work, in addition to the once-acquired decomposition. Queries may arrive
adaptively; no enumeration of possible prefixes is required. Changing
$\alpha,p,c,K$ calls for a separately acquired decomposition.

At a fixed nonzero field point and fixed output linear form, every leaf's
denominator jets and inverses are also unchanged. Retain those once and
index them directly by the retained leaf incidences. Compute changing
numerator powers directly, without a growing linear-search cache, and
apply the external prefactor. With field
degree $D\ge3$, a conservative schoolbook per-query bound after this
acquisition is
$$
                       O\bigl(H[(b+D)^2+D^3]\bigr).
$$
In fixed dimension the rational vertex, ceiling and numerator operations
use $O(b)$-bit numbers and quadratic arithmetic. Reducing a signed scalar
exponent modulo $2^D-1$ costs $O((b+D)^2)$; exponentiation uses $O(D)$
field multiplications of quadratic bit cost, while the perturbation jets
have fixed degree. Reading and retaining the actual queries and answers
is charged separately. This is an ordinary shared algorithm; the current
frozen supplied-term jet producer caches only inside a single call.

This theorem concerns exact evaluations of the acquired polynomials.
Reusing a field point for adaptive polynomial-identity decisions requires
its own probability argument. It neither supplies an unknown-factor
inverse-kernel count nor makes a growing-dimensional recursive carry
family a fixed-normal family.

## 7. A replayable certificate and an external-library boundary

A certificate can retain the following shared records:

* the original integer bands, half-unit padding and eight rational
  vertices with active normal signs;
* each split's parent matrix, integral $w$, exact rational $\lambda$,
  sign choice, nonzero children and any primitive normalization;
* determinant decrease and the short-vector bound for large nodes;
* each unimodular leaf, its original vertex reference, inverse matrix,
  coordinate ceilings, numerator and accumulated sign.

The checker needs no oracle for whether an LLL run was successful:
it checks the actual integer relation $U\lambda=w$ and the promised
norm/decrease inequalities. The producer's exact LLL algorithm is
what establishes an a priori polynomial acquisition guarantee.
The indicator split, polarity and vertex-sum theorems supply the
global rational identity. Bounded leaf validation by itself does not.

The official [LattE integrale repository](https://github.com/latte-int/latte)
is a concrete integration target. Its
[count driver](https://github.com/latte-int/latte/blob/master/code/latte/count.cpp)
supports `--multivariate-generating-function`, selecting no scalar
substitution and writing a `.rat` output through the cone-consumer
pipeline. The intended integration should request dual decomposition
down to determinant one and preserve the original three coordinates.
At that leaf threshold each fundamental parallelepiped has one lattice
point, so there is no large numerator-point enumeration to accept as
an uncharged shortcut.

Parsing is a bounded data operation, not execution of a Maple/Python
expression. Preserve signs, variable order, negative integer exponents,
and every denominator ray. Require the declared term grammar and
integer coefficient type, three primitive rays with determinant
$\pm1$, and the single numerator monomial expected at index one.
Unexpected dimensions, a larger-index leaf or a sum of numerator
monomials must be rejected or handled by a separately declared
generalized interface. Do not silently coerce rational coefficients
into characteristic two.

There are two different assurance levels. Binding a pinned external
binary, its exact H-representation, options, output bytes and local
term checks is an external-algorithm acquisition route. Independently
replaying the full split/apex certificate above is a stronger route.
An unmodified final `.rat` file does not itself contain that complete
derivation. Small comparisons or vanishing negative Laurent terms do
not fill the missing global certificate. The declared implementation
must say which route it uses, and charge construction, output parsing,
certificates, field specialization and any capped failure separately.

This acquisition is for one fixed-dimensional polytope. It does not
establish cheap arbitrary repeated intersections, a growing-dimensional
cone algorithm, or general factor-prefix readout. The supplied-GF jet
specializer becomes applicable once this actual integer identity has
been acquired with the stated assurance and costs.
