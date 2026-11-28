# Public-point kernel projection: checked scope

The new module
[PublicPointKernelProjection.lean](../formalization/Wimmelbilder/PublicPointKernelProjection.lean)
formalizes the point-star correction in Section 3 of
[the transport and point-quotient note](transport-convolution-and-point-quotient.md).
It proves identities for actual finite sums, rather than assuming an
invariance or a corrected row value. Target check session **66989** passed
the new module and the existing registered umbrella using the pinned
Lean 4.35.0 binary and cached dependencies. All fourteen axiom reports
contain only `propext`, `Classical.choice`, and `Quot.sound`; none contains
`sorryAx`. No dependency build was needed. The module is registered as
the 167th theorem-bearing module; the registered umbrella check passed
in session **57273**, using the target object from the preceding check.
No numerical observation was executed.

Let $X$ be finite, let $\tau:X\to X$ be an involution, and let
$Q:X\times X\to A$. Define

$$
 \kappa_\tau(Q)=\sum_x Q(x,\tau x),\qquad
 Q^\circ(x,y)=
 \begin{cases}0&x\in P\text{ or }y\in P,\\Q(x,y)&\text{otherwise}.
 \end{cases}
$$

The actual correction is

$$
 C_P(Q)=\sum_{a\in P}Q(a,\tau a)
   +\sum_{b\in P,\,\tau b\notin P}Q(\tau b,b).
$$

The main theorem proves
$\kappa_\tau(Q)=\kappa_\tau(Q^\circ)+C_P(Q)$ over any additive
commutative monoid. A pointwise three-way partition and an explicit
reindexing by the involution prove the identity. No symmetry of $Q$,
stability of $P$, or cancellation assumption is needed. Over an additive
commutative group a separate theorem expresses $C_P$ as the sum of the
two full stars minus their overlap.

The fourteen checked statements comprise:

- The exact support condition for $Q^\circ=0$, the separable two-leg
  projection identity, the three-way partition, and involution reindexing.
- The finite kernel decomposition, inclusion-exclusion correction, and
  additivity of the correction in the whole row.
- Known-value correction over an additive commutative group, its
  characteristic-two form, and the two single-point star evaluations.
- Specialization to $\tau_N(x)=Nx^{-1}$ in a finite commutative group,
  the actual zero-valued reciprocal transport difference, and its
  corrected projected value.

In the last result, let
$\rho_aQ(x,y)=Q(a^{-1}x,ay)$ and take coefficients in $\mathbb F_2$.
The existing finite change-of-variables theorem proves
$\kappa_N(Q+\rho_aQ)=0$. The new theorem then proves

$$
 \kappa_N\bigl((Q+\rho_aQ)^\circ\bigr)
       =C_P(Q)+C_P(\rho_aQ).
$$

The right-hand side is retained explicitly; it is not asserted to be
zero. No assumption that $P$ is invariant under $a$ is introduced. More
generally, a valued row with value $\gamma$ has projected value
$\gamma+C_P(Q)$ over $\mathbb F_2$. Both stars include mixed entries
with the other coordinate outside $P$; this is not only a point-by-point
diagonal readout.

The finite-sum assertions do not require a public rule for selecting
$P$. That rule and its independence from acquisition outcomes are
requirements of the intended algorithm, not consequences of the
algebra. The module does not acquire inverses, compact mask evaluations,
the point set, coordinate maps, or tensor bases. It does not prove the
abstract tensor-kernel identification, quotient dimensions, target-span
gain, arithmetic divisor interpretation, or an expected-cost bound.
These remain separate ordinary arguments and paid operations. In
particular, the finite sum notation is not an instruction to enumerate
the modular domain in a wide implementation.

No numerical producer or reference calls accompany this formalization.
