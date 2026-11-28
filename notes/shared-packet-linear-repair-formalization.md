# Constructed linear repair for a shared packet family

[`SharedPacketLinearRepair.lean`](../formalization/Wimmelbilder/SharedPacketLinearRepair.lean)
checks thirteen statements connecting actual repairs, finite edge columns,
and closed hub triangles. It derives equality of the original query images;
that equality is not a premise. Arithmetic placement of wrapped cells and
acquisition of the resulting certificates remain ordinary.

## 1. The actual correction

Let $Z$ be the homogeneous submodule of the named baseline in an ambient
module $V$. Let $Q:V\to Y$ record all original query signatures and let
$R:V\to W$ record the **joint** value vector of all added packet rows.
Suppose a supplied linear repair $J:V\to V$ satisfies, for every $z\in Z$,

$$
                 Jz\in Z,\qquad Q(Jz)=0,\qquad R(Jz)=Rz.
$$

The source constructs the correction $z-Jz$ and proves

$$
 z-Jz\in Z\cap\ker R,\qquad Q(z-Jz)=Qz.
$$

It then derives the exact submodule equality

$$
                 Q(Z\cap\ker R)=Q(Z).
$$

This holds over a commutative ring with the stated module structures; no
rank, finite-dimensionality, characteristic-two or idempotence assumption is
needed for this part.

## 2. Values use a common actual assignment

Let $x_0$ be a common actual affine assignment. The old feasible affine set
is $x_0+Z$, and the packet values are $R(x_0)$. For every old assignment $x$,
the source explicitly constructs

$$
                   y=x_0+(x-x_0)-J(x-x_0).
$$

It proves $y-x_0\in Z$, $Ry=Rx_0$, and $Qy=Qx$. Consequently the images
under $Q$ of the two actual affine sets are equal, including their values.
Consistency is supplied by $x_0$; the theorem does not invent consistent
constants for arbitrary packet rows. The resulting assignment is a formal
affine witness, not necessarily another inverse graph or factor pair.

## 3. The repair is built from finite columns

For a finite edge-coordinate type $E$, `finiteColumnRepair` constructs the
linear map

$$
                         Jz=\sum_{e\in E}z_e c_e.
$$

The source proves the actual coordinate expansion
$z=\sum_e z_e\mathbf e_e$. It derives the repair properties from finite
column conditions:

$$
 c_e\in Z,\qquad Qc_e=0,\qquad Rc_e=R\mathbf e_e.
$$

In particular, the packet-matching theorem concerns a single map $R$ into
its entire row-value space. Separate repairs chosen independently for each
packet do not satisfy this interface unless they provide one simultaneous
column certificate. The source does not assume a final row-space or query
image equality in this construction.

## 4. Actual optional hub-triangle columns

The characteristic-two instance reuses the genuine three-edge chains from
[`HubTriangleReadout`](hub-triangle-readout-formalization.md). An edge column
may be either an actual `HubTriangle` or `none`; the latter has the zero
chain. Thus a source edge with zero packet signature does not require an
unnecessary geometric triangle.

For a triangle chosen for edge $e$, the hypotheses are tests on its actual
three edges:

- each original query row vanishes on the crossing and both hub edges;
- every packet row has on the crossing edge the same coefficient as at $e$;
- every packet row vanishes on both hub edges.

For a `none` column, every packet row must vanish at the source edge $e$.
The existing chain-pairing theorem turns these edge tests into $Qc_e=0$ and
$Rc_e=R\mathbf e_e$. Its closed-walk theorem derives cancellation of every
incidence-cut row. `finite_triangle_repair_properties` then proves all these
properties for the actual finite sum $Jz$ simultaneously.

The packet index type is unrestricted: it may include all supplied
same-scale diagonals and cross polars together. The source does not derive
their crossing-edge tests from modular-mask labels; the ordinary shared-mask
argument must supply those exact tests for the entire family. No arbitrary
cross-scale polar is declared known.

The optional-triangle theorem is the single-triangle specialization. A
multi-denominator or overlapping-family repair may use a sum of two or more
triangles for one source edge; the generic `finiteColumnRepair` construction
allows those sums as its columns, with their joint properties proved before
applying the repair theorem.

## 5. Application boundary

The source also proves one actual endpoint-product lemma. For natural
endpoints with $x_{\min}\le x_{\max}$,
$y_{\min}+2\le y_{\max}$, and $K<2x_{\min}$, it derives

$$
 x_{\min}y_{\min}+K<x_{\max}y_{\max}.
$$

This uses the actual monotonicity of endpoint products. In the ordinary
odd-atom application, one atom is wholly above $K/2$ and the other is a
nonsingleton, so their product-range interval spans more than one modulus.
The elementary residue-containment bridge from this span to the failure of
a modular range-zero test remains ordinary; the lemma does not assert an
actual inverse pair inside that interval hull.

The arithmetic application must acquire the actual unknown-edge graph after
root diagonals, point-star corrections and range-zero entries have been
substituted. It must prove that each used triangle has genuine available
edges, lies outside the original query domains where required, and has the
stated joint packet-column signature. The closed triangles cancel margin
rows; zero original-query signature also cancels a promise expressed as
their stated linear combination. These facts identify the repair with the
named baseline homogeneous space $Z$.

The checked generic membership theorem accepts the precise $Z$ and its
column-membership proofs. It does not silently extend the baseline by other
alignment scales or arbitrary additional valued rows. Such rows can break
the repair and must be checked separately.

The source proves neither a universal absence of local gain nor a factoring
lower bound. It supplies an exact certificate format for a particular menu.
Acquisition, finite enumeration, coefficient/provenance sizes, numerical
work and expected progress remain separate obligations. No experiment or
frozen source is changed.

## 6. Validation

The final target and unchanged registered umbrella passed in session
`77664`, exit code 0. Twelve declarations report only the standard axioms
`propext`, `Classical.choice`, and `Quot.sound`; the endpoint-product lemma
uses no axioms. There were no warnings, numerical observations or fresh
dependency builds. The earlier twelve-statement algebraic core also passed
in session `28768`. Root owns all registry edits.

Root registered the module and checked the resulting umbrella in session
`36683`, exit code 0. This integration imported the checked target artifacts;
it did not recompile all 187 registered theorem modules or run observations.
