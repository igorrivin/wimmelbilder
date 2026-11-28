# Checked binomial block recurrence and cutoff density

[BinomialBlockCutoffDensity.lean](../formalization/Wimmelbilder/BinomialBlockCutoffDensity.lean)
checks the finite arithmetic and counting core of the
[public cutoff law](binomial-public-cutoff-density.md). It uses the actual
binomial values

$$
a_j=1-(-1)^j\binom{q-1}{j}
$$

in a commutative ring $R$, assuming $q>0$ and $(q:R)\ne0$. The width
$p$ is a positive natural number. The finite core does not need $p$ to
be prime; the semiprime application later takes $R=\mathbb F_p$.

Nine checked statements derive the following facts.

* The actual initial values are $a_0=0$ and $a_1=q$.
* Pascal's identity and the natural-number binomial recurrence give

  $$
  q(1-a_j)=(j+1)(a_{j+1}-a_j).
  $$

  Hence adjacent $a_j,a_{j+1}$ cannot both vanish. No inverse of
  $j+1$ is used, including when it is zero in $R$.
* Define the actual good-cutoff set
  $G=\{b\in[1,S]:a_{\lfloor b/p\rfloor}\ne0\}$. Every bad
  cutoff $b\in[p,S]$ maps to a good cutoff $b-p$. The proof derives
  the floor-division identity and shows the image is positive; it does
  not assume either the preceding block or the image cutoff is good.
* Subtraction by $p$ is injective on those bad cutoffs. Partitioning
  $[p,S]$ into its good and bad parts gives
  $(S+1-p)_+\le2|G|$.
* If $S\ge2p$, the complete interval $[p,2p-1]$ belongs to $G$, so
  $|G|\ge p$. Together the two derived counts give $S\le3|G|$.
* For every $S\ge p$, either the endpoint $S$ is good or the same
  one-third density bound holds. The short-prefix branch uses the
  proved equality $\lfloor S/p\rfloor=1$.

All sets and injections are finite, and all coefficient identities use
the actual natural binomial coefficients. The statements also cover
empty eligible intervals in the general cardinal bound. They make no
monotonicity claim about the zero set.

The ordinary application still proves the Frobenius identification
between the semiprime alternating prefix and these floor-indexed block
values. It also supplies $q\ne0$ modulo the distinct smaller prime,
the square-root cutoff, gcd correctness and the public mixture. The
endpoint probability $1/4$, uniform probability $3/4$, success bound
$1/4$ (or $1/8$ with a failed padding slot), and expected acquisition
cost are ordinary consequences rather than additional checked claims.
No scalar coefficient evaluator or polynomial runtime is asserted.

The pinned target and the unchanged registered umbrella passed in
session `63731`: nine standard or subset axiom reports, no warnings and
no fresh dependency build. The first attempt stopped on cast, division
API and lambda-normalization details; the corrected proofs retain the
same statements. No numerical observation was executed.

After registration, the umbrella with 205 imports passed in session
`25364`, reusing the separately checked proof modules. This confirms
integration of the new target without a fresh dependency build.
