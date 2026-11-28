# Acquiring equations from an entire affine XOR list

Let the live space be F₂^V and let

$$
                  f(x)=\sum_{i=1}^{T}[x\in A_i]
$$

be an acquired XOR list with T≥1 of nonempty affine supports, with canonical
augmented equation spaces E_i. The product of all current factors is
zero wherever this factor is zero. Consequently any equation holding
on the support of f can be imposed globally, with all other factors and
boundary observables restricted by the same solved substitution.
Acquiring such equations must be charged; they are not free consequences
of knowing that the final factor boundary has at most two points.

The empty list is the exact zero function and needs no sampling.

## A deterministic common core

The space

$$
                            R=\bigcap_{i=1}^{T}E_i
$$

is acquired by successive row-space intersections. Every A_i is
contained in Z(R), so f=[Z(R)]f. The projected dependency construction
already used by the common-hull compressor computes R in
O(T(V+1)^3) elementary bit work, conservatively. It may stop when R=0.
The constant equation cannot belong to R because each A_i is nonempty.

Impose the common equations once on the whole product. Under the
injective solved chart θ:F₂^(V−h)→Z(R), h=dim R, each term becomes
$[A_i](\theta(y))$; its equation rank decreases by exactly h. There is at most
one restricted affine term per original term. The step creates no term
products and no factor of two. All observables compose with θ.
Nonzero h gives strict progress by removing h live coordinates.

This is stronger than consuming singleton factors. In F₂⁴, the three
supports {0,4}, {1,3}, {2,5} have no mergeable pair, but share the
fourth-coordinate equation x₃=0. The common core reduces the live
space to F₂³ while retaining the three terms. The rank of every term
falls from three to two. This algebraic example supplies a proof of
strictly broader applicability, not an arithmetic scaling result.

A full scan of all supplied lists costs O(T_total(V+1)^3). Repeating
only after a successful dimension decrease gives at most V successful
passes; scans triggered by other compiler operations must be charged
separately. The core is the space of equations common to the individual
supports. Cancellations can make the actual support of f smaller and
supply further equations which this intersection does not find.

## A randomized route governed by rank spread

There is a different parameter from absolute equation rank. Put

$$
 r_- = \min_i\dim E_i,\qquad r_+ = \max_i\dim E_i,
 \qquad \Delta=r_+-r_-.
$$

Choose an index uniformly from {1,…,T}, then choose a uniform point
of its affine support. The exact law of the resulting point X is

$$
 \Pr(X=x)=\frac1T\sum_{i:x\in A_i}2^{r_i-V}.
$$

If f(x)=1, at least one term contains x. Thus its sampling mass is at
least 1/(T 2^(V−r_-)). No independence between membership events is
assumed.

**Minimum weight.** A nonzero multilinear Boolean polynomial of degree
at most d≤V has at least 2^(V−d) nonzero values. One elementary induction
writes g=g₀+x_V g₁. If g₁=0, the weight doubles from V−1 variables.
Otherwise at every point where g₁=1, precisely one of g₀ and g₀+g₁ is
one; induction at degree d−1 gives the required weight. The degree-zero
case is the constant polynomial one.

An affine indicator with r equations is a product of r affine linear
polynomials, hence f has degree at most r_+. If f is nonzero,

$$
                       \Pr(f(X)=1)\ge\frac1{T2^\Delta}.
$$

The absolute ranks may be large. The bound depends on their spread.
It concerns the full acquired sum, not a single chosen summand.

Now let H be an affine space spanned by previously sampled points of
supp(f). If supp(f) is not contained in H, choose an affine linear form
ℓ which vanishes on H but not on all of supp(f). The polynomial fℓ is
nonzero and has degree at most min(V,r_++1). Its support lies in
supp(f) outside H. The same sampling law gives

$$
              \Pr(f(X)=1,\ X\notin H)\ge\frac1{2T2^\Delta}.
$$

The estimate also covers empty H by the stronger nonzero-f bound.
It holds for every fixed H and hence conditionally on the entire old
history, when the next draws are fresh.

For 0<δ<1, set

$$
 M=\left\lceil2T2^\Delta\log\frac{V+2}{\delta}\right\rceil.
$$

Start with H empty. Draw and evaluate f; each point of supp(f) outside
H enlarges H and resets a counter of consecutive failures. Stop after
M consecutive failures, or when H is the whole live space. At most
V+1 successful enlargements are possible. A union bound over at most
V+2 stages shows that the returned H equals aff(supp(f)) with
probability at least 1−δ. If f=0, the returned space is empty exactly.
The total number of draws is at most (V+2)M; this is a worst-case
stopping bound for the randomized procedure.

Using canonical equation rows, uniform support sampling and full f
evaluation cost O((T+1)(V+1)^2) bit work per draw, conservatively;
maintaining the sampled affine hull has the same polynomial overhead.
Uniform choice of an index uses rejection from random bits with fewer
than two proposals in expectation. A safe expected-bit-work bound is

$$
 \widetilde O\!\left(T(T+1)2^\Delta(V+1)^3
                       \log\frac{V+2}{\delta}\right).
$$

It is polynomial in the supplied T,V for Δ=O(log V), even when r_+
is proportional to V. The procedure and its complexity proof are a
new theoretical construction; no producer run or implementation is
claimed here. The minimum-weight and probabilistic arguments are
ordinary proofs, not yet Lean formalizations.

## Exact and probabilistic interfaces

Deterministic common-core equations preserve the exact boundary
invariant without a probability qualification. Equations acquired
from the sampling procedure preserve it on the stated high-probability
event. They must not be presented as individually certified equations.

One can nevertheless use the latter in a randomized factor trial:
choose a summable error budget for adaptively invoked acquisitions,
use fresh samples, and verify every returned divisor by integer
arithmetic. On the event that all sampled hulls are correct, the
corresponding exact contractions are preserved. A wrong sampled hull
can cause the trial to fail; it cannot create an accepted false divisor.
An overall expected-time theorem still needs a bound on total acquired
work and success for every fixed arithmetic input.

The two parameters address different operations. Bounded equation rank
makes exact self/hyperplane indexing cheap. Bounded rank spread makes
sampling the actual XOR support and its affine hull cheap. Neither
condition follows merely from the sparse carry source, and neither
bounds the size of a product of supplied lists without acquiring it.

## Finite probability controls

The [exact checker](../code/check_affine_rank_spread.py) tests the
minimum-weight inequality on every nonzero truth table through four
variables. It then enumerates all lists of one, two or three distinct
affine supports through three variables: 22,390 lists, including
175 exact-zero XORs. All 22,215 nonzero hit inequalities and 1,096,275
outside-hull inequalities hold using integer-scaled exact probabilities.
The three-line common-core example is also checked literally.

The [record](../code/results/affine-rank-spread-controls.json) binds the
checker and independent affine enumeration source. These are finite
controls for the proof, not sampled trial frequencies or large arithmetic
factorizations. The sharper support-volume parameter and its contraction
laws are developed in [the amalgamation route](tensor-amalgamation-route.md).
