# Checked scale-three carry paths

[RepeatedTripleCarry.lean](../formalization/Wimmelbilder/RepeatedTripleCarry.lean)
checks the modular arithmetic underlying the
[same-width correction algebra](repeated-triple-carry.md). It defines
the actual step $R_3x=3x\bmod K$ and the gate $K\le3x<2K$.
For $K>0$ and $0\le x<K$, the gate is proved equivalent to
$(\lfloor3x/K\rfloor\bmod2)=1$. On the gate the modular image is
proved to equal $3x-K$.

The recursive path predicate requires a canonical residue at depth zero;
each successor requires this gate and continues at the actual modular
image. It does not assume affine iteration. Induction proves
$$
 \mathrm{Path}_m(K,x)
 \quad\Longleftrightarrow\quad
       -K\le3^m(2x-K)<K
$$
and, on that path, the actual recursively computed endpoint satisfies
$$
              2\,\mathrm{End}_m(K,x)-K=3^m(2x-K).
$$
The endpoint remains canonical, and successive source supports are
nested. The proof that the final inequality forces earlier gates uses
an explicit ordered-integer scaling lemma, not an assumed path identity.

For $K=2H$, $H>0$ even, and odd $x$, Lean sharpens both endpoints:
$$
             \mathrm{Path}_m(2H,x)
                \quad\Longleftrightarrow\quad
                   -H<3^m(x-H)<H.
$$
It proves that some odd source survives exactly when $3^m<H$, using
the actual witnesses $H-1,H+1$ for sufficiency. An auxiliary statement
shows that when $3^m>H$, any surviving integer source must be the
center $H$; parity removes it from the odd domain. The modulus-two
exception is checked separately: its source one survives every depth.
Reflection preserves the odd path predicate and reflects the computed
endpoint to $2H-\mathrm{End}_m(2H,x)$.

Finally, the module defines the actual gated pullback
$$
       (C_Kf)(x)=[K\le3x<2K]\,f(3x\bmod K)
$$
for any zero-valued codomain, together with its recursively composed
powers. For canonical input it proves
$$
       C_K^mf(x)
       =[\mathrm{Path}_m(K,x)]\,f(\mathrm{End}_m(K,x)).
$$
This is the forward-residue **pullback**. On the finite canonical odd
domain it is the transpose of the pushforward carry operator
$E_3=T_3M_{\epsilon_3}$ used in the ordinary note. The module does not
silently identify the two orientations; the finite transpose
interpretation and resulting pushforward formula are ordinary.

The dyadic substitution $H=2^{h-1}$, explicit odd-index endpoint
division/counting, binary-depth acquisition cost, four-square-class
carry identities, finite operator-polynomial compiler, compact-mask
fingerprint composition and transformed-point probability law remain
ordinary proofs in the companion note. No Lean theorem claims that
arbitrary recursive corrections have this same-width operation trace.
No numerical experiment or Python producer call is part of these checks.

The target and registered 148-module umbrella passed in session 20311.
All eighteen main axiom reports contain only standard Lean axioms; the
endpoint-range induction uses none. The check reused the pinned compiled
dependencies without a fresh build.
