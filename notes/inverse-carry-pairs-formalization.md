# Exact identities for inverse gated permutations

[InverseCarryPairs.lean](../formalization/Wimmelbilder/InverseCarryPairs.lean)
checks the operator core of an inverse carry pair. It uses actual
functions, a supplied equivalence and a Boolean predicate. The codomain
needs only a zero element; no field, characteristic, bilinear form or
invariant feature space is assumed.

Let $\rho:X\simeq X$ and $p:X\to\{0,1\}$. Define
$$
 (Af)(x)=[p(x)]f(\rho x),\qquad
 (Bf)(x)=[p(\rho^{-1}x)]f(\rho^{-1}x),
$$
where the bracket means a conditional choice of the value or zero,
not an assumed scalar action. Let $M_p$ be pointwise masking by $p$.
The checked identities are
$$
                 AB=M_p,\qquad BA=M_{p\circ\rho^{-1}},
                 \qquad ABA=A,\quad BAB=B.
$$
They hold on every input function, including functions outside any
working space. The proofs evaluate the actual conditionals and cancel
$\rho$ with its actual inverse.

Replacing the backward gate by its complement gives
$$
 (\overline Bf)(x)=[\neg p(\rho^{-1}x)]f(\rho^{-1}x),
                 \qquad A\overline B=\overline BA=0.
$$
Both product orders are proved; the unchanged forward gate and
complemented backward gate cannot both accept the relevant point.

With the explicitly declared pullback convention
$$
                       (T_\rho f)(x)=f(\rho x),
$$
the transport identities have the exact orientation
$$
              B T_\rho=T_{\rho^{-1}}A=M_{p\circ\rho^{-1}}.
$$
The module checks each equality to the mask separately, then their
equality to each other. This convention should be matched explicitly
when a multiplicative scale is represented by a pullback or pushforward.

For the ordinary carry application, one must identify the actual inverse
lifted permutations with $\rho,\rho^{-1}$ and verify that their gates
match $p,p\circ\rho^{-1}$, or the indicated complement. Identifying a
transposed root coefficient with this transported mask is also an
additional arithmetic or tensor argument. The module does not assume
those identities and does not prove them by naming the operators.

These local reductions do not bound acquisition of the predicate, the
number of unrelated alternating words, a feature-space closure, or the
cost of an entire prefix readout. No numerical producer or arithmetic
reference is run; the source checks exact function identities only.

The target and registered 145-module umbrella passed in session 93368.
All nine declarations report only standard Lean axioms (`propext` and
`Quot.sound`). The check used the pinned compiled dependencies without
a fresh dependency build or numerical observation.
