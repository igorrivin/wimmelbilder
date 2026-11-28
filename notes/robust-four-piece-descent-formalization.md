# Checked alternating fibers and rounded four-piece descent

[`RobustFourPieceDescent.lean`](../formalization/Wimmelbilder/RobustFourPieceDescent.lean)
checks twelve statements supporting
[robust fiber-hull template descent](robust-fiber-hull-template-descent.md).
They concern actual one-hot candidate definitions, physical odd-rank cuts
and finite integer contraction. No useful arithmetic template is assumed
to have been acquired by the formal source.

## 1. Actual four-label candidate fibers

Using zero-based labels `Fin 4`, the source defines two concrete rows:
the all-ones row, of claimed value one, and the alternating row
$(1,0,1,0)$, of value $b\in\mathbb F_2$. It unfolds the existing
`oneHotCandidates` definition and derives

$$
 i\in J\quad\Longleftrightarrow\quad(1,0,1,0)_i=b.
$$

The actual fibers are $\{0,2\}$ for value one and $\{1,3\}$ for value
zero. The source does not assume their candidate sets as a hypothesis.
For the four actual rank cells

$$
 \left[\left\lfloor\frac{iM}{4}\right\rfloor,
       \left\lfloor\frac{(i+1)M}{4}\right\rfloor\right),
 \qquad i=0,1,2,3,
$$

it proves that every candidate rank is in $[0,\lfloor3M/4\rfloor)$ for
value one, or $[\lfloor M/4\rfloor,M)$ for value zero. These are interval
hulls, not sums of disconnected candidate-piece masses.

## 2. Physical odd cuts and exact rounding

The source reuses the actual odd-interval mass
$M=(r+1)/2-\ell/2$ from `ConstantGeometryDescent`. For $M\ge4$, it
defines physical cuts

$$
 c_j=2\left(\ell/2+\left\lfloor\frac{jM}{4}\right\rfloor\right),
 \qquad j=1,2,3.
$$

It derives $\ell<c_1<c_2<c_3\le r$ and computes all four closed-interval
odd masses from those actual endpoints. Their values are

$$
 \lfloor M/4\rfloor,\quad
 \lfloor M/2\rfloor-\lfloor M/4\rfloor,\quad
 \lfloor3M/4\rfloor-\lfloor M/2\rfloor,\quad
 M-\lfloor3M/4\rfloor.
$$

The two physical hulls $[\ell,c_3-1]$ and $[c_1,r]$ have respective odd
masses $\lfloor3M/4\rfloor$ and $M-\lfloor M/4\rfloor$. The source proves
the exact bound and rounded identity

$$
 M'\le M-\lfloor M/4\rfloor=(3M+3)/4,
$$

where the last division is a natural floor, hence equals $\lceil3M/4\rceil$.
It also proves the uniform integer inequality
$7(M-\lfloor M/4\rfloor)\le6M$ for every active $M\ge4$.

## 3. The final step and finite stopping bound

The actual stopped next-mass bound is $M$ for $M\le3$ and
$M-\lfloor M/4\rfloor$ otherwise. Under this bound the source derives

$$
                  4(M'-3)_+\le3(M-3)_+.
$$

For a supplied sequence obeying the bound at each accepted step, it proves
the actual path telescope

$$
                   4^t(M_t-3)_+\le3^t(M_0-3)_+.
$$

Three successive contractions also imply the integral halving inequality
$2W_{t+3}\le W_t$ for $W_t=(M_t-3)_+$. Induction gives
$2^sW_{3s}\le W_0$. From $M_0\le2^n$, the source consequently derives
$M_{3n}\le3$, including the already-terminal case $n=0$. It uses no
logarithm, real exponential or probabilistic limit.

The recurrence concerns accepted contractions. It may be extended with a
constant terminal mass after stopping. The number and cost of failed trials
are not bounded by this statement.

## 4. Scope and validation

The general local-relation code partition, its refinement under adding
rows, the entire robust seed-pool compiler and the claim that no coordinate
unit belongs to the two-row example's span remain ordinary arguments in
the linked note. This source checks the concrete four-label candidate
calculation and its exact arithmetic hull consequence.

The actual application still needs a true class/unique-factor premise,
truthful acquired relation values, safe child-count transport, and the
certificate that the chosen physical hull contains the smaller factor.
It must price template compilation, retained proof history, point checks,
failures and false classes. Neither useful-template existence nor its
probability follows from the finite arithmetic.

The first target and unchanged registered umbrella check passed in session
`2182`, exit code 0. All twelve declarations report only standard axioms from
`propext`, `Classical.choice`, and `Quot.sound`; there were no warnings,
numerical observations or fresh dependency builds. Root owns registration.

Root registered the module and checked the resulting 191-module umbrella
in session `66440`, exit code 0. This integration imported checked target
artifacts; it did not recompile every registered module or run observations.
