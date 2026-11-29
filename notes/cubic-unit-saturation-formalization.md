# Cubic unit saturation: finite formalization scope

The source
[CubicUnitSaturation.lean](../formalization/Wimmelbilder/CubicUnitSaturation.lean)
checks the explicit real gap, finite root-index bound, and odd/even power
transport used in the ordinary
[unit-group acquisition proof](cubic-unit-saturation.md). It does not
formalize number fields, Dirichlet's unit theorem, polynomial
factorization, or the complete unit-group algorithm.

The first four claims hold in any linearly ordered field. From

$$
e>1,\qquad d<4,\qquad 1\le(e-1)d,
$$

the source derives $e>5/4$, then $e^4>2$. It next proves the actual
finite bound

$$
e^k=U<2^H,\qquad H\ge1
\quad\Longrightarrow\quad k<4H.
$$

Here $k,H$ are natural numbers, and the proof compares the literal powers
$(e^4)^H$ and $e^k$. The fourth claim combines these statements directly
from the product inequalities. No index bound is supplied as a premise.
The real-gap proof does not require a separate $d\ge0$ hypothesis;
the displayed hypotheses suffice.

In the ordinary cubic application, $e$ is the positive fundamental unit
and $d=|e'-1|^2$, where $e'$ is a complex conjugate. The facts that
$1\le|\mathrm N(e-1)|=(e-1)d$, that $d<4$, and that the supplied unit
is $e^k$ are number-field statements proved in the ordinary note. They
are not constructed by this module. Likewise, the public coefficient
bound that supplies $H$ and the cost of factoring all $X^j-U$ for
$j\le4H$ remain ordinary.

The final two claims are literal root-readout identities in an arbitrary
commutative ring, including rings with zero divisors. For an actual unit
$e\in R^\times$, they derive

$$
h^2=e^{2j+1}
\quad\Longrightarrow\quad
\bigl(h(e^{-1})^j\bigr)^2=e.
$$

The inverse here is the supplied unit's inverse; a nonzero element in a
composite residue ring is not silently treated as invertible. Separately,
$e^{2j}=U$ implies $(e^j)^2=U$ without any invertibility hypothesis.
These statements do not assume a root-transport answer, square-class
relation, or probability law.

The source therefore has six reported claims. It leaves characteristic-zero
root acquisition, integrality and coefficient heights, derivative-gated
modular evaluation, finite-fiber uniformity, factor probabilities, private
parity accounting, fixed-rank lattice packing and saturation, and all bit
costs to the ordinary proof. Bounded-height candidate enumeration also
belongs to that ordinary proof. The finite module does not acquire a
modular exponent for a
new prescribed image or assert any improvement to the complete factoring
bound.

The pinned cached checker passed the target and the unchanged registered
256-module umbrella in session `54893`, exit zero. The durable log is
`/private/tmp/wimmelbilder-cubic-unit-saturation-check.log`. The six axiom
reports use only subsets of `propext`, `Classical.choice`, and `Quot.sound`;
the even-power identity reports no axioms. There were no warnings,
admissions, fresh dependency builds, or numerical experiments. The source
SHA-256 is
`84ef12522cfe490e4cc849598f53ea1a268e5636b6fad719313c318702dd8e2d`.

After registration, the updated 257-module umbrella passed separately
against the existing compiled modules in session `90199`, exit zero.
Its log is
`/private/tmp/wimmelbilder-unit-saturation-registered-umbrella-check.log`.
The ordinary fixed-rank construction, bounded-height enumeration and
final finite source/scope pair received independent review. Registration
did not change the checked source.
