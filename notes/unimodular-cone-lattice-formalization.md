# Rational-apex unimodular cone lattice points

[UnimodularConeLattice.lean](../formalization/Wimmelbilder/UnimodularConeLattice.lean)
checks the actual lattice-point description needed for a unimodular leaf
of the [single-carry cone compiler](single-carry-cone-acquisition.md).
The generating-function identity is not a hypothesis of the theorem.

## 1. Supplied coordinate maps

The module takes actual linear equivalences
$$
 V_{\mathbb Q}:\mathbb Q^\iota\longrightarrow\mathbb Q^\iota,
 \qquad
 V_{\mathbb Z}:\mathbb Z^\iota\longrightarrow\mathbb Z^\iota
$$
and the compatibility certificate
$$
 V_{\mathbb Q}(\mathrm{cast}(z))
       =\mathrm{cast}(V_{\mathbb Z}z).
$$
Both maps already have genuine two-sided inverses. Lean derives the
corresponding inverse compatibility; it is not a second assumption.
For a three-dimensional integer unimodular ray matrix, these maps are
the rational matrix action and its integer-lattice action, with
$\iota=\mathrm{Fin}\,3$. The theorem is valid for any index type.

Acquiring the integer matrix and its inverse certificate, or constructing
these equivalences from a determinant-$\pm1$ certificate, is outside this
module. The supplied maps are more than an assumed lattice-set identity:
their linearity, inverse laws and cast compatibility are the only
coordinate hypotheses.

## 2. Actual cone membership and its unique integer offsets

For a rational apex $v$, the cone predicate is defined by
$$
 x\in C(v,V)
 \quad\Longleftrightarrow\quad
 \exists t\in\mathbb Q^\iota,
        \ (\forall i,\ t_i\ge0)\ \text{and}\ x=v+V_{\mathbb Q}t.
$$
Lean proves this is equivalent to
$V_{\mathbb Q}^{-1}x\ge V_{\mathbb Q}^{-1}v$ coordinatewise. For a rational
number $a$ and integer $z$, it checks
$$
 a\le z\quad\Longleftrightarrow\quad
             \exists n\in\mathbb N,\ z=\lceil a\rceil+n.
$$
The forward witness is the natural value of the nonnegative integer
$z-\lceil a\rceil$; the proof does not choose or enumerate lattice points.

Write
$$
 b(v)=V_{\mathbb Z}\left\lceil V_{\mathbb Q}^{-1}v\right\rceil.
$$
Combining the inverse maps and the ceiling identity gives the checked
set equality
$$
 \{z\in\mathbb Z^\iota:\mathrm{cast}(z)\in C(v,V)\}
       =\{b(v)+V_{\mathbb Z}n:n\in\mathbb N^\iota\}.
$$
The natural vector $n$ is unique. Thus the statement supplies both
directions of the lattice parametrization, including uniqueness needed
to interpret coefficients of a formal generating series. A separate
lemma checks that the rational embedding of $b(v)$ is exactly
$V_{\mathbb Q}\lceil V_{\mathbb Q}^{-1}v\rceil$.

## 3. One leaf basis, arbitrary prefix apices

No apex restrictions appear in the theorem. For two rational apices
$v,w$, the module also proves
$$
 \mathrm{cast}(z)\in C(v,V)
 \quad\Longleftrightarrow\quad
 \mathrm{cast}\bigl(z+b(w)-b(v)\bigr)\in C(w,V).
$$
The same natural offset labels the paired lattice points. Consequently,
once the leaf basis is acquired, changing interval endpoints can change
only its numerator $b(v)$; the ray denominators remain the same. The
ordinary application to the eight fixed signed normal cones of varying
prefix boxes uses the separate
[affine-box geometry](single-carry-box-geometry-formalization.md).
The present module does not construct or enumerate prefix families.

The finite-dimensional formal-series product and its rational valuation,
polarity, signed cone decomposition, Brion's identity, primitive-ray
acquisition, specialization and all computational costs remain ordinary
or separate checked obligations. No numerical producer or arithmetic
reference is run by this formalization.

The target and registered 147-module umbrella passed in session 50254.
All eleven main axiom reports contain only standard Lean axioms. The
check reused the pinned compiled dependencies without a fresh build.
