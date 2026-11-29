# Checked interpolation uniqueness over a composite ring

[`UnitDifferenceInterpolation.lean`](../formalization/Wimmelbilder/UnitDifferenceInterpolation.lean)
proves the finite algebra supporting reconstruction from exposed
evaluation values. Its root-count and uniqueness statements use a
nontrivial commutative ring, not a field or an integral domain.

For a finite index set $s$ and actual nodes $v_i$, the hypothesis is

$$
 i,j\in s,\quad i\ne j\quad\Longrightarrow\quad
 v_i-v_j\text{ is a unit}.
$$

Five statements establish the following.

1. For every polynomial $f$ and element $a$ of a commutative ring,
   $X-a$ divides $f(X)-f(a)$. The source derives this by polynomial
   induction and a finite power-difference identity.
2. If $f\ne0$ vanishes at every $v_i$, then
   $|s|\le\deg(f)$. The proof removes one actual monic linear factor,
   cancels unit node differences to retain the remaining roots, and
   derives the degree increase from its nonzero leading coefficient.
   It never invokes a domain root bound for a composite ring.
3. If $\deg(f),\deg(g)<|s|$ and their evaluations agree at all the
   nodes, then $f=g$. In Lean the degree guards use `natDegree`; they
   imply that the node set is nonempty. The empty-set root bound in
   statement 2 remains valid.
4. If $y^k=-1$ and $2$ is a unit, then $y-1$ is a unit. The proof uses
   the actual geometric sum

   $$
   (y-1)\sum_{j<k}y^j=y^k-1=-2
   $$

   to construct an inverse; it does not assume that $y-1$ is nonzero
   and then apply field division.
5. If $v$ is additionally a unit, then $vy-v$ is a unit under the
   same power and scalar hypotheses.

The first, fourth and fifth statements allow a trivial ring. The
root-count and uniqueness statements explicitly require a nontrivial
ring. Their unit-difference condition excludes repeated node values
at distinct labels, as needed. No numerical search for roots, units
or evaluation data appears in the proofs.

For the proposed arithmetic row constructor, the modulus, node powers,
exposed evaluation coordinates and input-degree bound must still be
identified from the actual multiplication network. Proving the
concrete power identities and units in that modulus, acquiring an
interpolant or a discrete Fourier inverse, checking digit ranges,
propagating the other gate states, and charging the entire written
table are ordinary parts of the adapter. This module does not import
the external source network or assert a reconstruction algorithm,
tensor-width improvement, or factoring time bound.

Validation: pinned cached target plus unchanged registered umbrella
session `77550` completed with exit 0 and no warnings. All five axiom
reports contain exactly `propext`, `Classical.choice` and `Quot.sound`.
No fresh dependency build or numerical experiment was performed. The
local log is
`/private/tmp/wimmelbilder-unit-difference-interpolation-check.log`.

After registration, the umbrella importing all 238 proof modules passed
the pinned cached check in session `30118`, exit 0. The final source
and original scope also passed two independent mathematical reviews.
The actual row construction and its repeated raw merging were reviewed
separately; they are not additional kernel-checked theorems here.
