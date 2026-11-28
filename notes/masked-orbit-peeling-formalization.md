# Exact finite peeling of masked involution orbits

[MaskedOrbitPeeling](../formalization/Wimmelbilder/MaskedOrbitPeeling.lean)
reuses the checked involution cancellation in
[InverseInvolutionParity](../formalization/Wimmelbilder/InverseInvolutionParity.lean).
It gives an exact residual set, one representative per boundary orbit,
and a quantitative bound for two different masks. All sets below are
supplied finite sets. Their representation and acquisition are separate
from the finite identities.

## 1. A single mask

Let g be an involution and let S be a finite support. A Boolean mask w
on a finite domain is included by taking S={a:w(a)=1}. Put

$$
 U=\{a\in S:g(a)\notin S\}.
$$

Partition S into its matched and unmatched parts. On the matched part,
nonfixed involution orbits cancel in parity. The checked identity is

$$
 |S|\equiv |\{a\in S:g(a)=a\}|+|U|\pmod2.
$$

Thus the matched contribution is exactly its retained fixed points,
while U carries every unmatched contribution. Neither S nor the Boolean
mask needs to be invariant.

The module also checks

$$
                    S\mathbin\triangle gS=U\mathbin{\dot\cup}gU,
               \qquad |S\mathbin\triangle gS|=2|U|.
$$

Every orbit meeting that symmetric-difference boundary has exactly one
representative in U; its partner is not another representative. This is
formalized by `orbit_boundary_unique_representative`, not merely a
cardinality assertion.

The comparison is with the symmetric-difference boundary, not with the
original support. If S and gS are disjoint, U=S and peeling has removed
nothing. If they coincide, U is empty and only fixed points remain.
These finite identities alone do not provide a favorable size or cost
law for choosing an involution.

## 2. Two different endpoint masks

For finite I,J, let

$$
 A=\{a\in I:g(a)\in J\},\qquad S=I\cap J.
$$

The matched part of A consists exactly of the points a for which both
a and g(a) lie in S. The fixed points of A are therefore the fixed
points retained in S. Its unmatched remainder is

$$
 U_{I,J}=\{a\in I:g(a)\in J,\quad g(a)\notin I\ \text{or}\ a\notin J\}.
$$

`involution_rectangle_peeling_parity` proves

$$
 |A|\equiv |\{a\in I\cap J:g(a)=a\}|+|U_{I,J}|\pmod2.
$$

There is a useful size bound stronger than merely identifying the
residual. Define, on U_(I,J),

$$
 p(a)=\begin{cases}a,&a\notin J,\\g(a),&a\in J.\end{cases}
$$

The first case lands in I\J. In the second case, the unmatched condition
forces g(a)∈J\I. Within either case the map is injective; across the two
cases its images are disjoint. The checked injection bound is

$$
                           |U_{I,J}|\le |I\mathbin\triangle J|.
$$

This is `involution_rectangle_unmatched_card_le`. It gives a concrete
near-alignment parameter for the two masks. It does not make the
symmetric difference cheap to acquire or enumerate, and does not say
that arbitrary mask pairs are nearly aligned.

For an ordinary evaluator, the unmatched count may be split into two
pieces and the second reoriented through g:

$$
 |U_{I,J}|=
 |\{a\in I\setminus J:g(a)\in J\}|+
 |\{b\in J\setminus I:g(b)\in I\cap J\}|.
$$

This last displayed evaluation formula is an ordinary consequence:
partition by a∈J and use the involution bijection on the second piece.
The new Lean module checks the residual and its injection bound; it does
not assert a specific enumerator or compressed representation for these
two sets.

## 3. Scaled inverse rectangles

In a commutative unit group, let f_N(a)=Na^(-1), fix a unit u, and put

$$
             g_u(a)=u^{-1}Na^{-1},\qquad J'=u^{-1}J.
$$

Then f_N(a)∈J if and only if g_u(a)∈J'. The preceding rectangle formula
applies to I and J'. Its matched source mask is S=I∩J', with target uS
in the original coordinates. Its fixed points satisfy

$$
                              a^2=u^{-1}N
$$

and must still lie in S. The unmatched cardinality is bounded by
|I triangle J'|. In particular the matched mask cannot be replaced by
all square roots while forgetting membership in S.

The group involution, square-fixed-point equivalence and scaled-target
membership were already checked in `InverseInvolutionParity`. Applying
the new generic rectangle identities to that group is an ordinary
specialization. The new module makes no additional dyadic root theorem,
interval acquisition claim, random-scale success bound, or general
factorization assertion.

## 4. Check scope

The module uses the cached finite-set symmetric-difference library and
the existing finite involution proof. It is registered in the pinned
checker and umbrella. The printed axioms are at most `propext`,
`Classical.choice`, and `Quot.sound`, with no custom axioms, `sorry`, or
`native_decide`. No arithmetic experiment or dependency build belongs to
this formalization stage.
