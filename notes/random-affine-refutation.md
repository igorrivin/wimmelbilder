# Random affine splits and the cost of proving an empty half

The [case-closure implementation](affine-case-closure.md) can branch on
any affine linear form of the first-factor bits. This gives a specific
probability calculation and a specific remaining theorem. Sampling useful
geometric splits is easy; recognizing their empty halves is unresolved.

## 1. Exact geometry over the two-element field

Let the current sound candidate cover be
\(A=a+U\subseteq\mathbb F_2^\alpha\), with \(\dim U=r\ge2\).
Assume it contains exactly two genuine factor vectors \(p\ne q\).
The cover itself may contain many other candidates. Put \(d=p+q\in U\),
which is nonzero.

Among the \(2^r-1\) nonzero linear functionals on \(U\), exactly
\(2^{r-1}-1\) annihilate \(d\). Thus a uniform nonconstant affine split
\(\ell(x)=0\) or \(1\) puts both genuine factors in the same half with
probability

\[
 \theta_r=\frac{2^{r-1}-1}{2^r-1}\ge\frac13.                 \tag{1}
\]

The other half contains no genuine factor. It is nevertheless a nonempty
affine subset of the candidate cover, of dimension \(r-1\); finding its
emptiness relative to multiplication requires additional reasoning.
If the class contains only one genuine first factor, every nonconstant
split has one empty half. If it contains none, cheap completion of that
class is not a factor-acquisition event.

The finite cardinality and one-third inequality are **Lean-checked** in
[AffineCaseSplit](../formalization/Wimmelbilder/AffineCaseSplit.lean).
The same module checks
\(\operatorname{aff}_{\mathbb F_2}\{p,q\}=\{p,q\}\), using arbitrary
finite affine combinations, and soundness of combining branch covers
by their affine hull and intersecting with a previous cover. Merely being
closed under binary affine combinations would be vacuous over this field;
it is not the hull definition used by the proof.

## 2. A public sampler with charged work

The [sampler](../code/affine_direction_sampler.py) receives only an affine
offset and an independent basis of \(U\). Draw an ambient word
\(w\in\mathbb F_2^\alpha\) uniformly and test its dot products with the
basis. Reject exactly when all are zero. The restriction map

\[
 \mathbb F_2^\alpha\longrightarrow U^*,\qquad
 w\longmapsto(u\mapsto w\mathbin\cdot u)
\]

is surjective and every fiber has size \(2^{\alpha-r}\). Rejection
therefore produces the uniform nonzero functional in (1), without knowing
\(p\), \(q\), or \(d\). Its acceptance probability is
\(1-2^{-r}\ge3/4\), so unrestricted sampling needs at most \(4/3\)
ambient words in expectation. Each word uses \(\alpha\) random bits and
\(r\) dot products, plus offset evaluation and validated-basis work.

With a fixed cap of \(R\) independent raw words, failure has exact
probability \(2^{-rR}\). Conditional on returning a direction, the
functional is still uniform nonzero: each position in the stopping sum
weights every such functional equally. No direction is reported on a
resource exit.

An even simpler fixed-cost trial uses one ambient word and treats a
constant restriction as failure. Its favorable geometric probability is

\[
 (1-2^{-r})\theta_r=\frac12-2^{-r}\ge\frac14.               \tag{2}
\]

Repeated directions are allowed; filtering previously tried directions
would change this law. The actual large and small seed records use
deterministic PRNG streams for reproduction. Equations (1)–(2) concern
fresh ideal uniform words, not a claim that a fixed seed is random.

## 3. A sufficient expected rank-reduction theorem

For every reached history \(\mathcal H\) with a sound cover of rank at
least two, suppose the complete trial has conditional mean bit cost at
most \(M\). Include sampling, both branch procedures, affine merging,
retained equations, and any refresh in that cost. Assume also that,
conditional on the favorable geometric event in (1), the procedure
obtains and retains a sound refutation of the empty half with probability
at least \(\eta>0\). This may be an average over the favorable directions;
it need not hold for each individual direction. It must hold conditional
on every reached history. The actual branch order, caps, and completion
of the update are part of the event.

Such a retained refutation restricts the candidate cover to its other
half and decreases rank by at least one. Hence a nonconstant-direction
trial has conditional progress probability at least \(\eta/3\).
With the one-raw-word convention, the corresponding bound is
\(\eta/4\).

No independence between cost and success within a trial is required.
For one rank stage, if progress probability is at least \(\rho\) after
every preceding failure, the probability of reaching trial \(j\) is at
most \((1-\rho)^{j-1}\). Conditional mean trial cost at most \(M\)
therefore bounds expected work by

\[
 \sum_{j\ge1} M(1-\rho)^{j-1}=\frac M\rho.
\]

There are at most \(\alpha\) strict rank decreases. At rank at most one,
enumerate at most two first-factor candidates and verify division and
the original constraints. Thus sufficient total expected bounds are

\[
 \frac{3\alpha M}{\eta}+\operatorname{poly}(n)
 \quad\hbox{or}\quad
 \frac{4\alpha M}{\eta}+\operatorname{poly}(n),              \tag{3}
\]

respectively, together with charged initial preparation. Stopping at
rank \(c\log_2n\) instead permits polynomial candidate enumeration.
Rare costly trials are allowed by the conditional mean assumption.

The implementation can also gain common affine equations when both
branches contain genuine solutions. This only adds possible progress;
the sufficient bound above uses the simpler empty-half event. The present
data establish no uniform inverse-polynomial \(\eta\).

Only a factor-containing public length class needs this guarantee for
direct factoring. If its full expected completion cost is bounded by a
known polynomial \(C(n)\), a clock of \(2C(n)\) retains completion
probability at least one half. Sample uniformly among the \(2n-5\)
ordered length classes and impose that clock on every class. Even if only
one class is useful, its selection loses only this linear factor; other
classes cannot consume unlimited work. This is an ordinary conditional
reduction, not a proof of the missing refutation bound.

## 4. Bounded arithmetic controls

The [random-direction probe](../code/random_affine_case_probe.py) declares
three inputs, \(2491,10403,60491\), the direct LIFO multiplier, direction
seeds 0 and 1, and eight fresh ambient masks per trial. It uses one sweep,
unchanged degree-two cumulative caps, and the same 16-candidate threshold
before and after case closure. It draws all masks publicly and obtains
literal factors only afterward for diagnostic validation.

All six trials and 48 split pairs finish within their declared budgets,
using 103 closure calls. Of those splits, 27 put the two true factor
vectors in the same half; only one supplies a certified empty half and
a strict rank gain. The ranks are:

| Input | Direction seed 0 | Direction seed 1 |
|---:|:---|:---|
| 2491 | 4 → 4 | 4 → 4 |
| 10403 | 5 → 5 | 5 → 5 |
| 60491 | 6 → 6 | 6 → 5 |

The bounded final candidate readout completes on the same two trials as
its baseline. This retains one actual inferred constraint but supplies
no improved completion count or general refutation rate. The coordinate
splits in the separate case-closure grid do better on one presentation;
neither finite comparison establishes a preferred distribution generally.

The sampler itself has independent exhaustive checks: 92 ambient words,
47 nonzero difference vectors, and 584 stopped source streams verify equal
fibers and finite-cap probabilities. Resource and malformed-input controls
are also retained. The
[small sampler records](../code/results/affine-direction-checks.json) and
[random case records](../code/results/random-affine-case-checks.json)
bind their producers and dependencies by source hashes.

## 5. Actual input-size sampling controls

The [large sampler records](../code/results/affine-direction-large.json)
use the existing certified 2048- and 4096-bit inputs. For each input,
the public cover is the affine set of all odd words in its full input
width, allowing leading zeroes. This cover contains both factors and
many nonfactors. Its basis has \(n-1\) coordinate vectors; the algorithm
never lists its \(2^{n-1}\) members.

Two seeds and two paired raw draws per seed give eight actual public
sampling runs. Basis validation, raw random bits, dot products, encoded
restrictions, logical vector/draw storage and index storage are charged.
Only after sampling are known factors used to label which half they
occupy. These runs perform no algebraic refutation, case closure or
factorization. They test the scalable sampler needed by the proposed
probabilistic method, not the unresolved cost in (3).

Reproduce the fixed suites with:

```sh
python3 code/affine_direction_sampler.py checks --output code/results/affine-direction-replay.local.json
python3 code/affine_direction_sampler.py large --output code/results/affine-direction-large-replay.local.json
python3 code/random_affine_case_probe.py --output code/results/random-affine-case-replay.local.json
```
