# A short Gaussian expansion for an exact lattice window

A finite integer interval has a publicly constructed Gaussian expansion
whose **total absolute error on the whole integer line** is arbitrarily
small. The construction retains a coarse window term, so it preserves the
window's mass rather than approximating two unrelated sign tails. This
note proves that mask construction and its fixed-facet product extension.
Section 6 composes them with the separately proved
[rational Gaussian evaluator](rational-gaussian-theta-acquisition.md) to
acquire full complex quadratic character sums on bounded rational
polygons. The final target Fourier coefficient is a separate operation.

## 1. The precise one-dimensional statement

Let $l\le h$ be integers, $R=h-l+1$, and $b\ge0$ an integer precision.
There is a deterministic construction, polynomial in the binary input
length plus $b$, of a list

$$
 g(x)=\sum_{\nu=1}^{A}(u_\nu x+v_\nu)
          \exp\bigl(-\pi\gamma_\nu(x-\mu_\nu)^2\bigr),
 \qquad \gamma_\nu>0,
$$

with rational $u_\nu,v_\nu,\gamma_\nu,\mu_\nu$, such that

$$
 \sum_{x\in\mathbb Z}|g(x)-[l\le x\le h]|\le2^{-b}.
$$

Both the list length and the bit lengths of every rational are polynomial
in the input length plus $b$. In particular $|g(x)|\le1+2^{-b}$ everywhere
on the lattice. Constructing this list uses rational arithmetic; it does
not evaluate an interval-sized collection of Gaussian values. Empty
intervals have the empty expansion.

## 2. An initialized window and its scales

Put $L=l-1/2$, $H=h+1/2$, and

$$
 E(y)=\mathrm{erf}(\sqrt\pi\,y),\qquad
 W_s(x)=\frac{E((x-L)/s)-E((x-H)/s)}2
       =\frac1s\int_L^H e^{-\pi(x-u)^2/s^2}\,du.
$$

Thus $0\le W_s\le1$. Choose a positive dyadic rational
$s_0\le1/(4(b+2))$, within a factor two of that upper bound.
Every lattice point is at least $1/2$ from either endpoint. The Gaussian
tail inequality gives

$$
 \sum_{x\in\mathbb Z}|W_{s_0}(x)-[l\le x\le h]|
 \le 4\sum_{j\ge0}e^{-\pi(j+1/2)^2/s_0^2}
 \le \frac{4e^{-\pi/(4s_0^2)}}{1-e^{-\pi/s_0^2}}
 <2^{-b-2}.
$$

Let $s_j=2^js_0$, and take the first $J$ with $s_J\ge R$.
Then $R\le s_J<2R$ and $J=O(\log(R+1)+\log(b+2))$.
The exact telescoping identity is

$$
 W_{s_0}=W_{s_J}+\sum_{j<J}(W_{s_j}-W_{2s_j}).
$$

Writing $y_A=(x-A)/s$, an adjacent-scale difference is

$$
 W_s(x)-W_{2s}(x)
 =y_L\int_{1/2}^{1}e^{-\pi t^2y_L^2}\,dt
  -y_H\int_{1/2}^{1}e^{-\pi t^2y_H^2}\,dt.
$$

For the coarse term, set $c=(L+H)/2$, $y=(x-c)/s_J$ and
$\kappa=R/s_J\le1$. Then

$$
 W_{s_J}(x)=\kappa\int_{-1/2}^{1/2}
                         e^{-\pi(y-\kappa t)^2}\,dt.
$$

This last term is retained in the constructed list. Dropping it would
discard the broad, nonzero-mass part of the interval mask.

## 3. Rational quadrature with a summable error

Partition each integration interval into pieces of length $1/100$.
On each piece use degree-$d$ interpolation, $d\ge1$, at $d+1$ equally spaced
rational nodes, and integrate its Lagrange basis exactly. This gives
rational quadrature nodes and weights by polynomially many rational
operations. No algebraic-node or numerical quadrature oracle is used.

For a piece centered at $t_0\in[1/2,1]$, use the complex circle
$|z-t_0|=1/10$. On it $\Re(z^2)\ge3/20$. If
$f_y(t)=y e^{-\pi t^2y^2}$, the Cauchy interpolation remainder on the
real piece is bounded by

$$
 2(2/19)^{d+1}|y|e^{-3\pi y^2/20}.
$$

Indeed the interpolation-node product is at most $(1/100)^{d+1}$ on
the real piece and at least $(19/200)^{d+1}$ on that circle. The remaining
Cauchy factor is at most $20/19$. Integration over the fixed number of
pieces changes only the absolute constant.

For the coarse integrand, the same circles about real centers in
$[-1/2,1/2]$ give

$$
 |e^{-\pi(y-\kappa z)^2}|
 \le e^{37\pi/100}e^{-\pi y^2/2}.
$$

Consequently its quadrature error is bounded by a constant times
$\kappa4^{-d}e^{-\pi y^2/2}$. The elementary lattice estimates

$$
 \sum_{x\in\mathbb Z}e^{-c((x-\mu)/s)^2}\le C_c(s+1),\qquad
 \sum_{x\in\mathbb Z}\frac{|x-\mu|}{s}
             e^{-c((x-\mu)/s)^2}\le C_c(s+1)
$$

hold uniformly in the real center $\mu$ and $s>0$; compare each unimodal
half with its integral and its maximum. Summing all quadrature errors
therefore costs at most

$$
 C\left(R+J+1\right)4^{-d},
$$

for a fixed absolute constant (for example $C=1000$ suffices with the
displayed circles and integral bounds). Here
$\sum_{j<J}s_j<s_J<2R$, and
$\kappa(s_J+1)\le R+1$. Taking
$d=O(b+\log(R+J+2))$ makes this error at most $2^{-b-2}$.
Together with the initial smoothing error this proves the asserted
whole-lattice bound, with room for final scalar rounding if needed.

## 4. Size, precision and actual construction cost

For an interpolation piece of width $w$, its equally spaced Lagrange
basis satisfies

$$
 \sum_{i=0}^{d}|L_i(t)|\le
       \sum_{i=0}^{d}\frac{d^d}{i!(d-i)!}
       =\frac{(2d)^d}{d!}\le(2e)^d.
$$

Thus the total absolute quadrature weight is at most $w(2e)^d$.
The signed weights need not be numerically small, but their logarithmic
sizes are $O(d)$. Their exact rational descriptions have polynomial
bit length: the nodes have $O(\log(d+2))$ bits, and forming and integrating
degree-$d$ rational polynomials uses polynomially many such operations.

There are $O((J+1)(d+1))$ atoms, with an absolute constant accounting for
the integration pieces. All their parameters are rational: edge atoms
have center $L$ or $H$ and exponent coefficient $t_i^2/s_j^2$; coarse
atoms have center $c+Rt_i$ and exponent coefficient $1/s_J^2$.
The linear prefactor is just an exact rational multiple of
$(x-L)/s_j$ or $(x-H)/s_j$. The normalization using $\pi$ in the exponent
removes any irrational prefactor or approximate period-matrix input.

The sum of the absolute lattice norms of the separate atoms is at most
$2^{\mathrm{poly}(\mathcal L+b)}$, where $\mathcal L$ is the binary input
length. This follows from the preceding quadrature-weight bound and the
Gaussian lattice estimates. It supplies polynomial guard bits for later
signed addition. If parameters are later converted to floating point,
their conversion error must be charged by that later evaluator; this
construction supplies exact rational parameters and does not assume
that conversion is free.

## 5. A fixed number of lattice facets

Let an integer lattice set in dimension two be specified inside a supplied
finite integer box of side cardinalities $R_x,R_y$, together with $q$
integer affine inequalities. Restrict each affine form to its exact finite
integer range on the box, and express the inequality by an interval mask
of that form. A vacuous or impossible constraint is handled directly.

Approximate every coordinate and facet mask as above with one-dimensional
error $\delta\le1$. The coordinate approximants have lattice norms at most
$R_x+\delta,R_y+\delta$; every facet approximant has global lattice
supremum at most $1+\delta$. A telescoping product bound gives the actual
two-dimensional total error at most

$$
 \delta(R_x+R_y+\delta)
 +q\delta(1+\delta)^{q-1}(R_x+\delta)(R_y+\delta).
$$

For example, choose
$\delta=2^{-b}/[2^{q+3}(q+1)(R_x+1)(R_y+1)]$.
The resulting error is at most $2^{-b}$, including all points outside
the bounding box. Only polynomially many additional precision bits are
required.

For fixed $q$, expanding the product produces polynomially many terms

$$
 p_\nu(x,y)e^{-\pi Q_\nu(x,y)},
$$

where $p_\nu$ has degree at most $q+2$ and rational coefficients, and
$Q_\nu$ is a sum of positive rational multiples of squared affine forms.
Every term includes one Gaussian from each coordinate mask. Its quadratic
matrix is therefore positive definite, regardless of the angles between
the other facets. All matrices, shifts, coefficients, and their
logarithmic size bounds are constructed and paid. If $q$ grows, the direct
expansion has a corresponding list-size cost; fixed dimension alone does
not remove it.

Multiplication by a quadratic character of modulus one preserves this
whole-lattice error. Thus the mask supplies an explicit reduction of a
sharp fixed-facet character sum to polynomially many Gaussian-weighted
quadratic sums with fixed-degree polynomial prefactors. The following
composition pays for those infinite sums rather than treating their
descriptions as acquired values.

## 6. The complete quadratic-entry theorem

The actual finite coordinate-product and facet-error composition in §5
is checked in
[FiniteMaskProductError.lean](../formalization/Wimmelbilder/FiniteMaskProductError.lean).
Its [scope note](finite-mask-product-error-formalization.md) separates the
seven finite ordered-field statements from the ordinary infinite-lattice
passage, Gaussian analysis, rational construction, and acquisition costs.

Supply a bounded convex rational polytope $\mathcal P\subseteq\mathbb R^2$
by rational linear inequalities, a real rational polynomial $Q$ of total
degree at most two, and a precision integer $b\ge0$. Let $\mathcal L$
include the entire inequality list and all phase coefficients.

**Theorem.** A single deterministic algorithm constructs a dyadic complex
number within $2^{-b}$ of

$$
       \sum_{x\in\mathcal P\cap\mathbb Z^2} e^{2\pi iQ(x)}
$$

in $\mathrm{poly}(\mathcal L+b)$ bit operations and space. The domain may
be empty or have dimension zero or one. There is no numerical bound on
the facet slopes, modulus implicit in $Q$, or domain diameter beyond
their binary encoding length.

First suppose the number of facets is fixed. Clear each inequality's
rational denominators; on integer inputs round its scalar bound down.
An integer box containing the polytope is obtained from its rational
coordinate extrema. Construct the product mask of §5 with total error
at most $2^{-b-1}$. Multiplication by $e^{2\pi iQ}$ does not increase
that error. Expand the mask into its polynomially many terms and apply
the [rational Gaussian theorem](rational-gaussian-theta-acquisition.md)
to every term. Each term is an explicit rational sum of positive squares,
contains the two coordinate Gaussians, and has a fixed-degree polynomial
prefactor. These are precisely the evaluator's hypotheses.

If there are $A$ terms, incorporate each rational scalar coefficient into
its polynomial prefactor and approximate each resulting sum to error
$2^{-b-1}/A$. The extra precision is $O(\log(A+1))$; the evaluator also
pays for the coefficient bit lengths supplied by §4. Rational input
construction, Gaussian reduction, all term evaluations and final signed
addition therefore have polynomial total cost. Combining their errors
with the mask error proves the fixed-facet assertion.

To remove the facet-count restriction, compute the vertices exactly.
With $m$ inequalities, enumerate intersections of pairs of nonparallel
boundary lines and check each candidate against the complete list.
For a nonempty bounded polytope these include every vertex. All
two-by-two rational solves and comparisons have polynomial bit cost.
Coordinate extrema over these vertices give the required integer box;
absence of vertices means the bounded polytope is empty. Remove
collinear boundary vertices and order the remaining vertices cyclically.

If the result is a point or segment, describe it by a fixed number of
rational inequalities and apply the fixed-facet construction. Otherwise
write its vertices as $v_0,\ldots,v_{r-1}$ in boundary order. The exact
closed-set identity is

$$
 [\mathcal P]=
 \sum_{i=1}^{r-2}[\mathrm{conv}(v_0,v_i,v_{i+1})]
 -\sum_{i=2}^{r-2}[[v_0,v_i]].
$$

Here the second indicator is that of the closed line segment. At an
internal spoke, two triangle copies minus one segment copy give one;
at $v_0$, $(r-2)-(r-3)=1$; all other boundary and interior points
are likewise counted once. Thus no half-open-boundary oracle is needed.
Every triangle and segment has a constant-size rational inequality
description with polynomial bit length. Evaluate the $O(r)$ signed
pieces with error $2^{-b}/(2r)$ each. This proves the full theorem,
including its list, boundary and precision costs.

The Gaussian evaluator used here has its own explicit normalization,
paid genus-two period reduction, elementary transformation phases,
centered Gaussian truncation and fixed-degree weight construction.
Those analytic and bit-cost arguments are ordinary proofs. The theorem
does not rely on constant-cost theta access or a repository implementation.

## 7. What the new operation supplies

The theorem covers full complex entries on weighted or translated
triangles, their intersections with supplied rational prefixes or other
linear constraints, and finite signed polygon lists. In particular the
weights of $aP+bQ\le C$ are paid through their binary lengths; the earlier
explicit $2ab$-residue decomposition is not required by this constructor.
For a signed list, its complete encoding and the logarithm of the total
absolute coefficient norm are included in the work and error budget.

Zero-target tangent controls and their supplied polygonal intersections
are therefore acquired at a requested frequency. This does not produce
a polynomial-size control list or a useful residual moment bound by
itself. Nor does it acquire the target coefficient by summing all
frequencies: treating the frequency as another variable turns
$\tau PQ$ into a cubic phase, outside the two-dimensional quadratic
theorem just proved. The remaining aggregate readout and the
unconditional factoring endpoint are unchanged.
