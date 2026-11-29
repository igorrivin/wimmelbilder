# Checked scope of the square-product selector

[`SquareProductSelector.lean`](../formalization/Wimmelbilder/SquareProductSelector.lean)
checks five finite arithmetic statements used by the
[complete square-product selector](block-square-product-selector.md).
The source derives denominator rigidity, the actual residual equation,
and progression candidate coverage. It does not assume a candidate
coverage conclusion or a square-root oracle.

Let $P,\overline Q\in\mathbb Z[X]$ and let $B$ be a positive
integer. The literal residual defined in the file is

$$
                   S=B^2P-\overline Q^{\,2}\in\mathbb Z[X].
$$

In the ordinary construction, $B=4^k$ and
$\overline Q=BQ$ for the rational polynomial part $Q$ of
$\sqrt P$ at infinity. Those particular choices and their analytic
properties are not premises smuggled in as a computed constructor.
The finite statements work for arbitrary integer polynomials when
their displayed exact assumptions hold.

## The five checked claims

1. `square_selector_denominator_gap` works in any linearly ordered
   field, with its compatible strict ordered-ring structure. For
   integers $B,z,q$ with $B>0$, it proves

   $$
   \left|z-\frac qB\right|<\frac1B
                       \quad\Longrightarrow\quad Bz=q.
   $$

   All integers are explicitly cast into that field. The proof
   multiplies the gap by the positive denominator and uses the
   actual integer inequality $|Bz-q|\ge1$ when $Bz-q\ne0$.
   The statement therefore applies directly to the ordinary real
   approximation bound without importing a real square-root function.

2. `square_selector_residual_eval` takes an actual integer square
   equation $P(x)=z^2$ and the strict gap

   $$
   \left|z-\frac{\overline Q(x)}B\right|<\frac1B.
   $$

   It derives both $S(x)=0$ and $B\mid\overline Q(x)$. Polynomial
   evaluation of the literal residual is expanded, and claim 1
   supplies $Bz=\overline Q(x)$; the residual conclusion is not
   supplied as an input. This claim does not require $z\ge0$.

3. `square_selector_progression_window_unique` proves that a
   progression of integer step $m>T$ contains at most one integer
   in $0<x<T$. Concretely, from
   $m\mid x-r$, $m\mid y-r$, $0<x,y<T$ and $T<m$, it derives
   $x=y$. The proof forms the actual divisible difference $x-y$
   and uses its strict bounds between $-m$ and $m$.

4. `square_selector_low_candidate` identifies that possible point.
   If $0<r\le m$, $0<x<T<m$ and $m\mid x-r$, then $x=r$.
   The endpoint $r=m$, representing the zero residue class, is
   included. In that case the strict low window has no candidate.

5. `square_selector_candidate_coverage` combines the previous
   claims. Assume $0<r\le m$, $T<m$, $B>0$, and that every actual
   nonnegative square witness $z$ with $x\ge T$ and $P(x)=z^2$
   satisfies the strict gap in claim 2. For every $x>0$ in the
   progression that has such an integer square witness, it derives

   $$
   x=r\quad\text{or}\quad
       \bigl(S(x)=0\ \text{and}\ B\mid\overline Q(x)\bigr).
   $$

   The strict low case is $x<T$, and the high case includes
   $x=T$. The analytic premise concerns only a value approximation
   at genuine square witnesses; it does not supply the derived
   candidate coverage. The existential witness in the square-point
   definition is a mathematical condition, not an assumed executable
   square-root extraction procedure.

The low-window assertions remain valid when their premises make the
window empty. No monicity, degree, nonzero-residual or polynomial-root
count assumption is needed by these finite arithmetic proofs. The
coverage statement is a necessary candidate condition, not a claim
that every residual root or the representative $r$ passes all filters.
There are no new local instances.

## Ordinary scope

The rational truncated series, denominator bound $B=4^k$, explicit
tail estimate and threshold, nonzero residual, residual degree and
coefficient bounds, Cauchy root bound, polynomial factorization,
integer square tests and their bit costs remain ordinary arguments.
So do acquisition of the actual CRT progression, its exact modulus,
the source-specific spacing bound that reduces the complete search to
the least positive original translation, and the relation between the
centered coordinate and that translation. The private-root law,
conditional factor probability and expected-work interpretation are
not formalized here. No lower bound for a nonempty selector event or
complete factoring improvement is claimed.

## Validation record

The final source SHA-256 is
`4fcad239656dc1c3762144ca7e239c472e5ceae68b25ac2184ba0e79a0341c74`.
Cached-check session **57006** exited zero after checking this target
and the unchanged registered **274-module umbrella**. It used the
pinned Lean 4.35.0 executable, existing package artifacts and the
existing derivative overlay, with a local `MODULES` override containing
only `SquareProductSelector`. No registry was edited.

The durable successful log is
`/private/tmp/wimmelbilder-square-product-selector-final-check.log`,
SHA-256
`2f7bb5e167cff4b10f47a9efba14bbf5d941926d0a1e300bf552ee7439af9af5`.
Each of the five named reports uses only `propext`, `Classical.choice`
and `Quot.sound`. There were no warnings or admissions in the
successful check. No fresh dependency build, dependency fetch,
numerical observation or experiment was performed.

Initial session **12891** failed because `abs_div` needed an explicit
import of the already cached ordered-field library and the evaluation
casts needed explicit integer types; it also reported a redundant
tactic-sequencing warning. Those elaboration repairs changed no
mathematical statement. The failed log is retained at
`/private/tmp/wimmelbilder-square-product-selector-check.log`, SHA-256
`e44ed0b856975b793e491f18829573100218a5d72e11e6bb79a5a1e3974ff512`.
Only the final successful session is a validation claim.

Root registered this source as module 275 and checked the updated
umbrella alone in cached session **69408**, which exited zero.
The log is
`/private/tmp/wimmelbilder-square-selector-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The already checked target was not rerun.
