# Checked two-sheet action and extraction

[TwoSheetCarryComposition.lean](../formalization/Wimmelbilder/TwoSheetCarryComposition.lean)
checks the actual coordinate operations used in the
[composition note](two-sheet-carry-composition.md).

For any binary-valued sheet label and values in a commutative ring of
characteristic two, the encoding is
$$
 f(x,0)=u(x)+v(x),\qquad f(x,1)=v(x).
$$
The module checks both coordinate recovery and reconstruction of every
function on the two sheets. It also checks a genuine pullback
$$
 f(x,b)\longmapsto f(\rho(x),b\mathbin{\mathrm{xor}}e(x))
$$
and its composition. In coordinates this pullback sends
$$
 (u,v)\longmapsto
 \bigl(u\circ\rho,\ [e](u\circ\rho)+v\circ\rho\bigr).
$$
For the arithmetic scale $c$, the supplied output-side bit is
$e(y)=\epsilon_c(R_c^{-1}y)$. This matches the ordinary operator
$E_c=T_cM_{\epsilon_c}$. The proof of that modular arithmetic
instantiation is not hidden in the generic Boolean-sheet theorem.

The linear-map part works over any commutative ring. It constructs
$$
 B(T,E)(u,v)=(Tu,Eu+Tv)
$$
and proves its actual composition and identity:
$$
 B(T,E)B(U,F)=B(TU,EU+TF),\qquad B(I,0)=I.
$$
The lower-sheet truncation is the actual idempotent map
$\Pi(u,v)=(u+v,0)$. Its product on a section seed is
$$
 \Pi B(T,E)\Pi B(U,F)(u,0)
 =\bigl(TUu+TFu+EUu+EFu,0\bigr).
$$
Thus the distinction between whole actions and extracted carry products
is checked algebraically, rather than asserted as a property of an
unspecified representation.

The ten main statements passed with the pinned existing dependencies,
using only standard Lean axioms. Two unused-section-variable linter
warnings do not affect the proofs. No numerical observation or new
dependency build was used.

The integer carry cocycle and its lift phase, whole scale-word
normalization cost, four-block tensor interpretation, opposite-leg
certificate transport and translated-packet root readout remain ordinary
proofs. This module does not infer that an arbitrary recursive certificate
has the whole-action form, nor establish its expected acquisition size.
