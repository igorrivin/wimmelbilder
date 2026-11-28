# Exact inverse endpoint cuts in Lean

[SafeBatchEndpointCuts.lean](../formalization/Wimmelbilder/SafeBatchEndpointCuts.lean)
checks the endpoint arithmetic in Section 2 of the
[safe-batch construction](safe-batch-alignment-endpoints.md). It uses actual
natural division and the definition

$$
             C(N,d)=\left\lfloor\frac{N+d-1}{d}\right\rfloor.
$$

All uses of this ceiling have a proved positive denominator. The statements
allow $N=0$; the arithmetic does not need a semiprime premise.

## Checked statements

The first three statements derive $C(N,d)\le k$ exactly when $N\le kd$,
its strict complement, and the two product inequalities characterizing a
positive ceiling value. They are derived from natural quotient inequalities,
not supplied as floor or ceiling hypotheses.

The two endpoint inversions then prove, for $b>1$ and the stated positive
source-cut denominator,

$$
 \left\lfloor\frac Nc\right\rfloor+1=b
 \iff
 \left\lfloor\frac Nb\right\rfloor+1
       \le c\le\left\lfloor\frac N{b-1}\right\rfloor,
$$

$$
 C(N,c-1)=b
 \iff C(N,b)+1\le c\le C(N,b-1).
$$

The latter uses $c\ge3$. These preserve the strict lower product inequality
for a ceiling and the strict upper product inequality for a floor.

The bounded-cut lemma constructs the witness $c=\max(3,L)$ whenever
$\max(3,L)\le\min(S,U)$. Its two applications turn both inverse intervals
into exact existence tests within $[3,S]$.

`safeCutGenerates` is the actual disjunction of the three physical boundaries
contributed by a source cut: $c$, $\lfloor N/c\rfloor+1$, and $C(N,c-1)$.
`safe_endpoint_admissible_iff` proves that its bounded existential predicate
equals the explicit three-way arithmetic test. Finally,
$\lfloor b/2\rfloor=u$ is proved equivalent to $b=2u$ or $b=2u+1$.
For $u>0$, the final theorem combines this identity with the physical endpoint
test: testing both lifts is exactly equivalent to finding a source cut that
generates the requested odd-index boundary.

## Scope

These are eleven finite arithmetic statements. They do not assume an endpoint
inverse formula as an input, and the bounded witness is actually constructed.
They do not formalize the retained partition's geometry, the simultaneous
persistence of several cuts' endpoints, or the finite packet-to-partition
compiler. In the ordinary application, already present source/domain
boundaries, especially $u=0$, are handled by the base cut set before these
positive-boundary tests. The identification of these three boundaries with
the two child cofactor windows is also the ordinary construction.

The hub movement criterion, packet discovery and equality verification,
root constants, target readout, candidate-mass contraction, bit complexity,
field acquisition and conditional acceptance laws remain outside this module.
In particular, the whole-history bound is $E,q=O(n(k+1))$ for at most $k$
new cuts per accepted batch; no checked statement reduces it to $O(n)$.

## Validation

The target and the then-current registered umbrella passed together in
session 78133, exit 0, using the pinned Lean 4.35.0 binary, existing package
cache and derivative overlay. All eleven reported declarations use only the
standard axioms `propext`, `Classical.choice` and `Quot.sound` (the bounded-cut
lemma does not use choice); there were no warnings. The cached checker was
called with `MODULES=('SafeBatchEndpointCuts',)` and performed no fresh
dependency build. No registry or umbrella source was changed, and no
producer, arithmetic-reference or numerical experiment was called.

Root subsequently registered both new modules and checked the integrated
180-import umbrella in session 56416, exit 0. This integration check reused
the separately checked source objects; it did not recompile all 180 sources
or execute numerical observations.
