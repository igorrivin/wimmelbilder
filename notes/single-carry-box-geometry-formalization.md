# Exact padded-band and normal-cone geometry

[SingleCarryBoxGeometry.lean](../formalization/Wimmelbilder/SingleCarryBoxGeometry.lean)
checks concrete rational geometry for the
[single-carry lattice construction](single-carry-lattice-generating-function.md).
It does not assume a signed generating-function identity or implement a
cone decomposition.

## 1. Lattice-equivalent padding, including singleton bands

For integers $z,L,U$, the checked equivalence is
$$
 L-\tfrac12\le z\le U-\tfrac12
                    \quad\Longleftrightarrow\quad L\le z<U.
$$
If $U\le L$, no integer satisfies this band. If $L<U$, its rational
width is strictly positive, even when the original integer interval
contains just one point. Thus empty intervals are handled directly;
singleton intervals do not require a lower-dimensional polytope compiler.

Apply the equivalence separately to the three integer affine forms
$$
 u,\qquad \alpha u+\beta-pt,\qquad
 w=cu-Kv+\frac{c-1-K}{2}.
$$
For odd $c=2a+1$ and even $K=2P$, the last expression is the actual
integer `oddCarryIndex` from [SingleCarryLattice](single-carry-lattice-formalization.md).
The module explicitly composes the padding equivalence with its checked
carry-band theorem. The original intervals are $[A,B)$, $[L,U)$ and
$[0,P)$. Hence the padded box has positive widths whenever
$A<B$, $L<U$ and $P>0$.

Writing the third band instead in the unshifted form $cu-Kv$ gives
endpoints $(K-c)/2$ and $(2K-c)/2$. These are the padded endpoints;
they differ from the unpadded continuous polytope but contain exactly
the same lattice points.

## 2. An actual affine inverse and exposed corners

For rational parameters with $pK\ne0$, the module defines
$$
 F(u,t,v)=(u,\alpha u+\beta-pt,cu+\delta-Kv)
$$
and proves both inverse identities for
$$
 F^{-1}(y_0,y_1,y_2)=
 \left(y_0,\frac{\alpha y_0+\beta-y_1}{p},
                 \frac{cy_0+\delta-y_2}{K}\right).
$$
For arbitrary strict rational box bounds $\ell_i<h_i$, each of the
eight Boolean choices of lower or upper endpoints is in the box, and
different choices give different points. Its sign covector, with
coordinate $-1$ at a lower endpoint and $+1$ at an upper endpoint,
has that corner as its unique maximizer. The proof checks the inequality
on every box point and the equality case, not merely the three boundary
equations. The exact affine inverse transports this unique exposure to
the explicit polytope vertex $F^{-1}(y)$.

The module does not import a general polyhedron or extreme-point API.
Its checked statements are the actual corner membership, distinctness,
unique-maximizer property and their affine transport. The conventional
identification of these as the eight vertices of an affine box is the
ordinary geometric interpretation.

## 3. A complete supporting-normal characterization

For an arbitrary covector $g=(g_u,g_t,g_v)$ define
$$
 \mu=\left(g_u+\frac{\alpha g_t}{p}+\frac{cg_v}{K},
                   -\frac{g_t}{p},-\frac{g_v}{K}\right).
$$
Lean proves the affine dot-product identity, including its constants,
$$
                   g\mathbin{\cdot}x
            =\mu\mathbin{\cdot}F(x)-\beta\mu_1-\delta\mu_2.
$$
It then proves an iff: $g\cdot x$ is at most its value at a specified
vertex for every point in the polytope exactly when each $\mu_i$ is
nonnegative at an upper endpoint and nonpositive at a lower endpoint.
Necessity tests the three independent coordinate intervals; sufficiency
adds the three one-dimensional inequalities.

The reconstruction identity is also checked:
$$
 g=\mu_0(1,0,0)+\mu_1(\alpha,-p,0)+\mu_2(c,0,-K).
$$
Consequently the iff is the actual normal-cone description by the
three appropriately signed facet directions. Nonnegative conic
coefficients are the signed $\mu_i$. No normal-cone formula is a
hypothesis of the theorem.

## 4. Determinants and remaining compiler obligations

Using the explicit three-dimensional determinant polynomial, Lean proves
that the signed normal-row determinant is
$$
                         s_0s_1s_2\,pK.
$$
For $K=pq$ it separately checks the primal candidates
$$
                  (K,\alpha q,c),\quad(0,1,0),\quad(0,0,1),
$$
their determinant $K$ and the two cross-orthogonality equations.
The normal determinant and the primal determinant are different.

For the raw-mask application, unit $\alpha$ modulo $p$ and odd $c$
against power-of-two $K$ make the corresponding facet normals primitive;
$\gcd(c,K)=1$ makes the first displayed primal direction primitive.
Those gcd and lattice-index interpretations are ordinary statements,
not proved by the determinant polynomial alone. Signs must follow the
selected corner when constructing inward primal rays.

Cone subdivision, determinant-decreasing steps, primitive normalization,
unimodular leaf numerators, signed identity verification and their full
bit costs remain additional acquisition obligations. No numerical
producer or arithmetic reference was run for this formalization.

The target and registered 146-module umbrella passed in session 97393.
All eighteen main axiom reports contain only standard Lean axioms. The
check reused the pinned compiled dependencies without a fresh build or
numerical observation.
