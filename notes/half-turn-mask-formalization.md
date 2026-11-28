# Checked half-turn mask contraction

[HalfTurnMaskSplit](../formalization/Wimmelbilder/HalfTurnMaskSplit.lean)
checks the finite algebra used by the
[dyadic cancellation decomposition](inverse-dyadic-cancellation.md).
Its input is a supplied two-sheet lift

$$
             F(x,b)=(f(x),b+e(x)),\qquad b,e(x)\in\mathbb F_2.
$$

The sum is a shared-assignment contraction: the same $x$ determines
both $f(x)$ and $e(x)$. For arbitrary mask values in $\mathbb F_2$,
`half_turn_mask_split` proves

$$
 \sum_{b\in\mathbb F_2} S_bT_{b+e}
 =S_0T_0+S_1T_1+e(S_0+S_1)(T_0+T_1).
$$

Here addition of bit indices is XOR. When $e=0$, the matching sheets
contribute. When $e=1$, the correction changes them to the two crossed
products. The theorem is checked for arbitrary two-entry tables, so
it applies to indicators, including masks overlapping between sheets.

`half_turn_lift_contraction` sums this identity over any supplied finite
set of base points. It separates the two diagonal sums and the exact
lift-bit correction. It does not remove that correction or assume the
high inverse bit is independent of the masks. Identifying the arithmetic
lift, acquiring interval slices, bounding decomposition nodes, and
evaluating the residual rectangles remain outside this Lean module.

## Transported involutions and their symmetries

For an explicit bijection $p:X\simeq Y$, define

$$
                         F=p\circ f\circ p^{-1}.
$$

`transported_involution` proves that $F$ is an involution whenever $f$
is. `transported_fixed_point_iff` identifies its fixed points through
the same change of coordinates. Masks must still be transported and
tested; these statements do not discard mask membership.

The separate `transported_commutation` theorem supplies the precise
symmetry interface. Given maps $h_X,h_Y$ with
$p\circ h_X=h_Y\circ p$ and $f\circ h_X=h_X\circ f$, it proves
$F\circ h_Y=h_Y\circ F$. In a half-turn application the maps $h_X,h_Y$
are the half-turns. No property of another symmetry follows from these
hypotheses.

In particular, for odd $N$ and even $v$, the translated inverse on odd residues

$$
                         f_v(x)=N(x+v)^{-1}-v
$$

is conjugation by translation by $-v$. Its half-turn symmetry may be
transported once the original inverse symmetry is established. It
generally does **not** commute with negation: modulo $16$, with $N=1$
and $v=2$, the ordinary computations give $f_v(1)=9$ and $f_v(15)=15$,
whereas $-f_v(1)=7$. The new module asserts no negation shortcut and
does not formalize this numerical illustration.

## Check scope

The module is registered with the pinned cached checker and umbrella.
Its finite identities use kernel-checked `decide`; the conjugation
lemmas use the supplied bijection and equalities. The printed axioms are
at most `propext`, `Classical.choice`, and `Quot.sound`. There is no
`sorry`, custom axiom, `native_decide`, fresh dependency build, numerical
experiment, probability law, or compiler-cost theorem in this stage.
