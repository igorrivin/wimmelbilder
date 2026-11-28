# One shared probe along the ideal prefix path

One field point can protect a lazily acquired adaptive prefix chain without
covering every unvisited prefix. The policy must be semantic: on a faithful
transcript, new descriptors and decisions depend on actual functional
relations, answers and independently fixed public randomness, rather than
on the field encoding. Point-dependent work caps may abort the trial, but
cannot silently choose a different continuation with the same point.

This is an ordinary theorem with an actual deterministic-run coupling
checked below. It changes no fixed numerical menu or driver.

## 1. Fix the ideal path before the point

Fix the input $N$, one common top modulus $2^k$, all valid supplied
premises, and the entire non-probe random tape $z$. That tape fixes the
descriptor sampler, menu order and tie breaking, independently of the
later uniform field point. Replace sampled decisions by their actual
functional meanings to define a hypothetical ideal path. Its future
states need not be known or computed by the public algorithm.

The ideal answer interface must match what the public procedure promises:
independence, a target relation and value when its acquired menu reads it,
or unresolved status. It cannot award a free inverse-kernel answer when
that menu leaves the target unresolved. A useful-path event requires
that all needed prefix targets are actually readable. Terminal states
may be padded by an absorbing no-op state to fix a finite horizon.

Let $\mathcal F_z$ contain every descriptor function queried on this
ideal path under the declared size guards: original targets, scale and
norm images, constants/singletons, premise features and later columns.
Let $K_z=|\mathcal F_z|$ and
$d_z=\dim_{\mathbb F_2}\mathrm{span}(\mathcal F_z)\le K_z$.
All functions use one odd-index polynomial convention, with
$P=2^{k-1}$:
$$
 F_f(T)=\sum_{j=0}^{P-1}f(2j+1)T^j.
$$
Mixed widths and lower-period functions need their exact full-domain
lifts first. Different polynomial conventions cannot be identified by
assertion. Every resulting polynomial has degree less than $P$.

The field degree is fixed from a public budget before drawing the point.
One may use a catalogue bound $K_z\le K$, or the sharper functional-rank
bound $d_z\le b$ on a specified good-profile event. The latter does not
make the acquisition of $K_z$ descriptors free. Nor does a small observed
sampled rank certify a small true rank.

## 2. Protect all binary dependencies at once

For uniform $t\in\mathbb F_{2^D}$, evaluation is a binary linear map.
There are exactly $2^{d_z}-1$ nonzero polynomials in the ideal feature
span. Each has at most $P-1$ roots. Consequently its injectivity event
$E_z$ satisfies
$$
 \Pr_t(E_z^c)
 \le\frac{(2^{d_z}-1)(P-1)}{2^D}
 \le 2^{d_z+k-D}
 \le 2^{K_z+k-D}.
$$
If $P=1$, nonzero polynomials are constants and the sharper numerator is
zero. No independence between zero tests is used. On a profile with
$d_z\le b$, choosing $D\ge b+k+\lambda$ gives the conditional error
$\zeta=2^{-\lambda}$; using $D\ge K+k+\lambda$ is the simpler safe rule.

A fixed insertion-order greedy basis then selects the same original
feature labels as the exact functional basis, since all independence
decisions agree. Coordinates in those selected functions are unique.
Field-bit pivot positions can vary between faithful probes without
changing the semantic labels or coordinates. Binary tensor coordinates
therefore preserve source and target relations.

This last step retains $d_z^2$ binary tensor coordinates. Multiplying
two field evaluations is not an injective tensor representation and is
not a substitute. Right-hand-side correctness still requires every
stated arithmetic premise and external-constant correction.

Thus dependency/readout decisions and fixed-order basis-label choices
can be semantic policy inputs. Choices based on field values, bit-pivot
positions, singular-arithmetic branches or observed timing are not
covered just because they are reproducible.

## 3. An actual first-disagreement argument

Write a deterministic oracle policy as
$$
 s_{j+1}=\mathrm{step}(s_j,\mathcal O(\mathrm{ask}(s_j))).
$$
If the exact and sampled runs first disagree at state $j+1$, their
state at $j$ is still equal. They ask the same query, on the ideal path.
A reply discrepancy there contradicts $E_z$. Induction therefore couples
every surviving sampled state to its corresponding ideal state.

Here the coupled state is semantic: feature labels, functional relations,
answers and policy history. Field encodings and point-dependent work
counters need not agree. The query can include the complete semantic
history, so repeated requests at different cumulative-budget stages are
distinct queries in the option-valued formal model.

An abort is absorbing. Its decision may depend on the point and the
complete charged-work ledger. It cannot create a wrong answer.
Rerouting after a cap with the same point can instead enter descriptors
outside $\mathcal F_z$; such a policy needs a separate coverage argument
or a fresh independent probe. A continuation schedule fixed on the
non-probe tape may be included in the ideal policy and its union bound.

This is why ideal visited descriptors suffice. The proof does not require
a uniform law over all prefixes or advance computation of their answers.
It also does not permit arbitrary adaptive polynomial selection after
revealing a point.

## 4. Preserve useful, low-work mass

Suppose a preceding successful-size truncation supplies non-probe tapes
$G$ with mass at least $\rho/2$. On each such tape the ideal path reads
all required targets and has valid profile bounds $d_z\le b(B)$ and
$K_z\le K(B)$, with every other descriptor/source size bounded or capped.
Choose
$$
 D\ge b(B)+k+\lambda
$$
before the one uniform point; the catalogue-bound version is also valid.

Let $W_z(t)$ dominate the charged public work on that ideal path. It may
evaluate the entire fixed ideal union even when the public trial aborts
earlier. It must include descriptor acquisition, every actual field
rebuild, root memberships, shared matrix/provenance updates and required
validation. The exact semantic oracle defining the path is not an
uncharged implementation of those operations.

Assume uniformly on $G$ a supplied bound
$\mathbb E_t W_z(t)\le M(n,B)$. The
[exact mask expectation theorem](compact-mask-expected-evaluation.md)
bounds its fixed-union arithmetic by summing individual mask bounds at
the shared point. All other acquisition and contraction costs remain
charged; their mixed moments cannot be replaced by products of marginal
means. In particular a rank bound can reduce $D$ without eliminating
the $K(B)$ descriptor-evaluation factor.

With a pre-operation work cap $4M(n,B)$, Markov and the fingerprint bound
give, conditionally on each such tape,
$$
 \Pr_t(E_z\ \text{and}\ W_z(t)\le4M(n,B))
 \ge1-\zeta-\tfrac14.
$$
For $\zeta\le1/4$, at least half of each good tape's mass survives, hence
the whole experiment retains correct completed mass at least $\rho/4$.
Faithfulness and low work need not be independent. More generally,
$\Pr(A\cap E)\ge\Pr(A)-\Pr(E^c)$ for any joint useful/low-work event $A$,
including events whose work component depends on the point.
If $M=0$, nonnegative work is zero almost surely and no positive-cutoff
Markov argument is needed.

If the entire capped factor trial has a supplied all-outcome bound
$Q(n,B)$, including acquisition failures, rejected-operation cleanup and
final divisor verification, independent full-trial retries cost at most
$4Q(n,B)/\rho$ in expectation. A sampled local parity is not itself a
recognizable certificate of faithfulness. Only the required final
verification supports the full-trial success/restart rule.

The truncation inequality is already established in the earlier cap
notes. The new part is the single-probe protection of a lazy ideal path,
including its persistent binary coordinates. It enables charged reuse
without covering unvisited prefixes. It supplies neither an arithmetic
useful-seed law nor a polynomial joint profile or least-radius bound.
Bad profiles remain subject to the public caps and final verification;
a falsely small sampled dimension cannot be substituted for the
analytical good-profile condition.

## 5. Checked deterministic core and scope

[SharedProbePrefixCoupling.lean](../formalization/Wimmelbilder/SharedProbePrefixCoupling.lean)
defines the actual deterministic oracle run. Its agreement theorem
requires reply agreement only on the exact trajectory. Its first
disagreement theorem constructs a preceding reply discrepancy at a
state shared by both runs. The option-valued run makes aborts absorbing
and proves that every completed state is exactly the ideal state.
Final state agreement is a conclusion, not a supplied premise.

The pinned target and registered 137-module umbrella passed in session
98242. All four declarations use only standard Lean axioms; there is no
new axiom or admitted proof. This was a target/umbrella check against the
existing pinned dependency cache, not a fresh dependency build.

Polynomial root counts, binary-coordinate faithfulness, semantic-policy
compliance, expectation and full-trial retry bounds remain ordinary
arguments. The prototype's fixed random-seed output is a reproducible
control, whereas the theorem assumes an ideal uniform field point
independent of the non-probe tape. No new numerical calls accompany this
theorem, and no frozen producer or experiment policy is changed.
