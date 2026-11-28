# Checked cached half-prefix lift identities

[CachedPrefixLift.lean](../formalization/Wimmelbilder/CachedPrefixLift.lean)
contains seven statements supporting the
[cached pair-readout algorithm](cached-orbit-prefix-readout.md).

The arithmetic theorem proves, for natural endpoints $r,s$,
$$
 \left\lfloor\frac{r+s}{2}\right\rfloor
 =\left\lfloor\frac r2\right\rfloor+\left\lfloor\frac s2\right\rfloor
   +(r\bmod2)(s\bmod2).
$$
All quotients and remainders in this statement are actual natural
operations. Their casts into integer exponents are explicit.

For any supplied group element $g$, the module defines
$L_r=g^{1-\lfloor r/2\rfloor}$. It proves the actual group identities
$$
 L_{r+s}=L_rL_sg^{-1-(r\bmod2)(s\bmod2)}
$$
and its two correction cases: use $g^{-2}$ when both endpoints are odd,
and $g^{-1}$ otherwise. It also proves
$$
                         g^{1-r}=L_rL_rg^{-1-(r\bmod2)}.
$$
The full-prefix lift therefore follows algebraically from the one
cached half-prefix lift; no inverse to squaring or unknown branch choice
is assumed.

The final three statements track endpoint shifts exactly:
$$
 L_{r+2m}=L_rg^{-m},\qquad
 g^m=\gamma\ \Longrightarrow\ L_{r+2m}=L_r\gamma^{-1},
$$
and a supplied relation $g^{2m}=1$ gives $L_{r+4m}=L_r$.
They do not assert a period $2m$ when the intervening phase is nontrivial.

The target and then-current umbrella passed in final session 19546,
exit zero. All seven axiom reports contain only propext and Quot.sound.
There are no custom axioms, sorry, native_decide or warnings, and no
dependency build or numerical observation occurred. The module is now
registered; the 156-module umbrella passed in session 69194, exit zero.

Instantiating the group with units modulo $2K$ is exact algebra. The
particular arithmetic identity $3^M=1+K$, the compiler's canonical endpoint
policy, cache acquisition, helper complexity and total expected-work
bounds are ordinary statements in the companion note. The checked group
identities do not retroactively assign a quadratic pair cost to a source
version that still recomputes powers per pair.
