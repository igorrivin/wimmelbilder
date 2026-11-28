# Actual binary dual witnesses and sampled-scale unreadability

[`FiniteBinaryDualHitting.lean`](../formalization/Wimmelbilder/FiniteBinaryDualHitting.lean)
checks seven statements connecting actual finite-coordinate subspaces,
finite scale-row families and weighted unreadability. It supports
[target-directed scaling-chain coverage](scaling-chain-template-coverage.md).
The finite duality criterion is derived, rather than supplied as a hypothesis.

## 1. Coordinate elimination constructs a separator

For any field $R$, actual submodule $S\subseteq R^d$ and $t\notin S$, the
source constructs existentially a linear functional $f:R^d\to R$ with

$$
                     f(S)=0,\qquad f(t)=1.
$$

The proof inducts on $d$. If every vector of $S$ has first coordinate zero,
either the normalized first-coordinate map separates $t$, or the problem
reduces to the actual tail-coordinate image of $S$. Otherwise, choose
$p\in S$ with $p(0)\ne0$ and apply the linear elimination map

$$
                   x\longmapsto x-\frac{x(0)}{p(0)}p.
$$

Its first coordinate vanishes. The source proves that the eliminated target
cannot belong to the corresponding image of $S$: such membership would
recover the original target by adding a multiple of $p$. The recursively
constructed functional is composed with the actual elimination and tail
maps. No basis, abstract dimension theorem or final separator is assumed.

The cached basic module for $\mathbb Z/2\mathbb Z$ supplies ring and inverse
operations but not its separate field-instance module. The source constructs
a compatible local field instance by the actual zero-or-one case split and
the existing inverse-of-one identity. No fresh dependency is built, and no
global instance is changed.

## 2. The separator is an actual binary dot product

The finite coordinate expansion into the original units gives

$$
 f(x)=\sum_i x_i f(\mathbf e_i).
$$

Thus every scalar linear functional on $\mathbb F_2^d$ has the actual
coefficient vector $z_i=f(\mathbf e_i)$. Using the existing `binaryDot`
definition, the source derives

$$
 t\notin S
 \quad\Longleftrightarrow\quad
 \exists z:\ \langle S,z\rangle=0,\quad\langle t,z\rangle=1.
$$

For a supplied baseline $B$, `binaryTargetWitnesses` is the actual finite
filter of all $d$-coordinate binary vectors satisfying those two tests with
$S=B$. Its cardinality is proved at most $2^d$ using the cardinality of the
coordinate-function type. Empty witness sets and $d=0$ are covered.

## 3. Exact scale-family criterion

Let $R_a$ be a finite set of actual coefficient rows supplied by scale $a$,
and let $A$ be the finite set of selected scales. The source proves

$$
 t\in B+\mathrm{span}\!\left(\bigcup_{a\in A}R_a\right)
 \quad\Longleftrightarrow\quad
 \forall z\in\mathcal Z_t\ \exists a\in A\ \exists r\in R_a:
                          \langle r,z\rangle=1.
$$

For the forward direction, a surviving witness would annihilate the actual
sum of the baseline and generated row span, contradicting its target value
one. The reverse direction constructs a separator of that actual full span
if the target is absent. This separator is a member of the fixed baseline
witness set and cannot have been hit.

The accompanying theorem produces an actual surviving witness for every
unreadable selected menu, with zero pairing against every selected row.
Repeated scales and repeated row vectors do not change the statement.
The theorem concerns linear coefficient readability, not all semantic
one-hot consequences or an arithmetic law about the chosen scale family.

## 4. Finite weighted failure bound

Let a finite sample pool $\Omega$ have nonnegative rational weights $w$,
and let $A(\omega)$ be its selected scale set. Suppose each fixed baseline
target witness has survival mass at most $\delta\ge0$:

$$
 \sum_{\omega\in\Omega}w_\omega
 [\ \langle r,z\rangle=0\text{ for every }a\in A(\omega),r\in R_a\ ]
 \le\delta.
$$

The actual surviving-witness theorem supplies the failure-event cover.
Reusing the already checked finite union bound in
[`CappedMeanDrift`](capped-mean-drift-formalization.md), the source derives

$$
 \sum_{\omega\in\Omega}w_\omega
 [\ t\notin B+\mathrm{span}(\bigcup_{a\in A(\omega)}R_a)\ ]
 \le 2^d\delta.
$$

Neither normalization nor independence between witnesses is assumed.
For normalized weights this is a probability bound. The ordinary iid
scale application proves the individual survival estimate
$\delta=(1-\varepsilon)^m$ from a fresh-draw hit probability at least
$\varepsilon$ for each fixed witness. That product-law step, its exponential
relaxation, the sequential rank estimate and infinite-horizon expectations
are not formalized here.

## 5. Application boundary and validation

In the endpoint-seed application, the baseline, target and all scale-row
families in this theorem are taken at one common fixed seed. The seed may
be existential and unknown to the algorithm, but it cannot vary from one
witness or draw to another within this sufficient condition. Acquiring the
scale list and then compiling endpoint seeds is an ordinary algorithmic
application; the checked source neither finds that seed nor proves the
arithmetic hit-probability premise.

Actual right-hand sides, full component-family acquisition, quotient
coordinates, template size, finite-bit sampling and all running costs
remain separate obligations. The formal target criterion does not insert
the requested target into the known baseline or validate a false class
promise. No experiment or frozen source is changed.

The final target and unchanged registered umbrella passed in session
`98420`, exit code 0. All seven reported statements use only the standard
axioms `propext`, `Classical.choice`, and `Quot.sound`. There were no warnings,
fresh dependency builds or numerical observations. Root owns registration.

Root registered the module and checked the resulting 189-module umbrella
in session `24761`, exit code 0. This integration imported checked target
artifacts; it did not recompile every registered module or run observations.
