# Checked paired-triangle kernel readout

[PairedTriangleKernelReadout.lean](../formalization/Wimmelbilder/PairedTriangleKernelReadout.lean)
checks the finite two-sheet cancellation used in
[the patched half-turn obstruction](patched-half-turn-low-return-obstruction.md).
It constructs an actual row-linear functional; annihilation of the row
families is derived, rather than supplied as a hypothesis.

For a binary coefficient row $Q$, let

$$
 T_{a,b,c}(Q)=Q(a,b)+Q(b,a)+Q(b,c)+Q(c,b)+Q(c,a)+Q(a,c),
$$

and define

$$
 P(Q)=T_{a,b,c}(Q)+T_{\tau a,\tau b,\tau c}(Q).
$$

These are actual linear maps on coefficient rows. There is no need to
enumerate an ambient point domain. Repeated vertices or edges are counted
with their actual binary multiplicities; the ordinary application separately
establishes that its six unknown unordered edges are distinct.

Writing $f\otimes g$ for the actual row $Q(x,y)=f(x)g(y)$, the source
proves that a triangle kills ordinary diagonals, ordinary symmetric
polars and all margins $f\otimes1$. If $\tau^2=1$, the paired triangle
also kills, for every pair of functions $f,g$,

$$
 f\otimes(f\circ\tau),
 \qquad f\otimes(g\circ\tau)+g\otimes(f\circ\tau).
$$

For actual periodic functions $w,h$ and an actual complemented binary
selector $F$, the premises are

$$
 w\circ\tau=w,\qquad h\circ\tau=h,\qquad F\circ\tau=F+1.
$$

The source derives $P(w\otimes h)=P(w\otimes F)=0$ and, more generally,

$$
 P\bigl((w+\alpha F)\otimes(h+\beta F)\bigr)=0
                  \quad(\alpha,\beta\in\mathbb F_2).
$$

Thus it checks the full square of $W+\langle F\rangle$, including the
mixed periodic/selector terms. Those mixed terms cancel using the closed
triangle; no periodicity of $F$ is assumed. An explicit set of all the
ordinary, margin, half-turn and periodic-selector generators is defined,
and the functional is proved to vanish on its entire linear span.

The final theorem derives an original rectangle's signature from finite
set memberships. If $A,B$ are disjoint, $a\in A$, $b\in B$, the hub $c$
is outside $A\cup B$, and all three copied vertices are outside that
union, then

$$
                         P(1_A\otimes1_B)=1.
$$

The pairing is not assumed to be one. It follows by evaluating the actual
twelve oriented row entries. In the arithmetic application, other safe
obligations have zero signature, and adding two such paired triangles
cancels the count-one promise while preserving the two corresponding
query coefficients. That application uses the actual membership and
edge geometry established in the ordinary note.

The ten reported claims check the three ordinary triangle cancellations,
the half-turn diagonal and polar cancellations, the periodic and mixed
selector cancellations, the complete kernel-square cancellation, its
extension to the actual named generator span, and the rectangle signature.

This module does not prove the interval low-return rigidity, the
two-sheet overlap-component classification, the reduction of every scale
to the named span modulo small-atom stars, the existence of the arithmetic
triangle vertices, avoidance of refined range-zero/small-star rows, or a
general impossibility of factorization. The original-query conclusion
remains scoped to the named arithmetic template and baseline; additional
valued rows require their own annihilation proof.

Validation: final target-only cached session **96561** and the unchanged
registered umbrella exited successfully. All ten reported declarations
use only subsets of `propext`, `Classical.choice` and `Quot.sound`; there
were no warnings. No numerical observation, fresh dependency build,
registry edit or umbrella-source edit was part of this target check.

Integration: module 201 is registered. The updated umbrella passed cached
session **9205**, exit zero. That integration checked the imports against
the existing checked targets; it did not rerun numerical observations or
freshly elaborate every library source.
