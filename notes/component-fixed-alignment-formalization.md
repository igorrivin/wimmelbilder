# Fixed component labels and redundant alignment rows

[ComponentFixedAlignment.lean](../formalization/Wimmelbilder/ComponentFixedAlignment.lean)
checks the coefficient-level prefilter for complete alignment components.
Target check session **31463** passed the module and the existing
registered umbrella with pinned Lean 4.35.0 and cached dependencies.
All eight axiom reports contain only standard axioms (`propext`,
`Classical.choice`, `Quot.sound`, or a subset), with no `sorryAx`.
No fresh dependency build was needed. Registered umbrella integration
passed session **16509**, importing all 172 proof modules. There are no
numerical producer or reference calls.

For an index set $I$ and component-label set $C$, the source uses actual
maps $L,R:I\to C$. A component coefficient vector $a:C\to\mathbb F_2$
defines the two actual functions

$$
 f_a(i)=a(L(i)),\qquad g_a(i)=a(R(i)).
$$

The alignment diagonal is the coefficient row $f_a\otimes g_a$; the
alignment polar for $a,b$ is $f_a\otimes g_b+f_b\otimes g_a$.
These are defined as the actual two-variable functions, with their
ordinary pointwise vector-space operations. No equality between their
source and target functions is supplied as a premise.

Given a finite public set $P\subseteq I$, suppose the acquired labels
satisfy $L(i)=R(i)$ at every $i\notin P$. The module first derives
$\pi_Pg_a=\pi_Pf_a$ for every coefficient vector. It proves that
projection of the diagonal is the ordinary diagonal
$\pi_Pf_a\otimes\pi_Pf_a$, and that projection of the aligned polar
is the ordinary symmetric polar of $\pi_Pf_a,\pi_Pf_b$.
Actual span induction then shows that the entire projected alignment
row span lies in the span of ordinary diagonals and symmetric polars.

The public-point correction from
[PublicPointKernelProjection](public-point-kernel-projection-formalization.md)
must still be retained for each whole row. The coefficient-span theorem
does not assign zero to a projected diagonal or to a projected row with
a formerly zero right-hand side. In the arithmetic application, equality
of the projected coefficient tensors gives equality of their actual
kernel values. Thus ordinary symmetric readout and the acquired point
corrections suffice; an extra scaled-root constant need not be acquired
merely to discard a scale passing this prefilter.

The remaining statements localize the possible new alternating
coefficients. If both endpoints $i,j$ are individually fixed by the
labels, each alignment diagonal and polar has alternating coefficient
$Q(i,j)+Q(j,i)=0$. The module constructs the linear functional

$$
 Q\longmapsto\sum_{e\in E}z_e
       \bigl(Q(s(e),t(e))+Q(t(e),s(e))\bigr)
$$

and proves that it annihilates the entire alignment row span whenever
both endpoint labels agree on every supplied edge. This holds for any
edge weighting, so in particular for a cycle-chain dual from
[GraphCutPromiseReadout](graph-cut-promise-readout-formalization.md).
For several scales, the edge endpoints must be fixed at **every** scale
being rejected; being fixed at one scale does not suffice.

The arithmetic component interpretation remains an ordinary acquisition
obligation: a complete overlap certificate supplies the common component
labels, and every partial-domain function is constant on those components.
Forced vertices can share an OUT label with coefficient zero. For an
atom-index application, public singleton atoms must be explicitly refined
and their physical point values acquired; deleting a broad atom is not a
free point-star operation. The theorem also applies directly with $I$
equal to physical points, but its finite notation is not a wide-domain
enumeration procedure.

The eight checked theorems do not prove that the public-point condition
holds on the actual prefix family, construct the labels, or establish a
success probability. Their role is an exact acquired no-gain certificate
and a support test for larger-menu duals. Other valued rows must still
annihilate a proposed dual independently.
