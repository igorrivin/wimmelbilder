# An exact smooth-shell source without enumerating its prime base

Let $X,B\ge2$ be integers, let $k=\mathrm{bitlength}(X)$ and
$h=\mathrm{bitlength}(k)$, and suppose

$$
                 k^4\le B,\qquad B^h\le X.
$$

There is an exact sampler for the $B$-smooth integers in $(X,2X]$,
with their complete prime factorizations, whose expected bit work is
polynomial in $k$. It does not enumerate the primes below $B$, compute
a smooth-number count, or compute an Euler product. The bounds cover
the rational-value ranges in the reviewed multilevel construction for
all sufficiently large inputs. They concern a marginal smooth value;
the fixed-environment modular interval still has to be imposed.

The construction below is an ordinary proof. The analytic input is
[Hildebrand–Tenenbaum, Theorems 1 and 3, pp.267–269](https://tenenb.perso.math.cnrs.fr/PPP/Psi%2B.pdf).
Their estimates are unconditional. We do not use the heuristic fast
unranking algorithm in [Bach–Sorenson, version 2](https://arxiv.org/abs/2006.07445v2).

## 1. A tilted prime-product law

For $1/2\le\alpha\le1$, write

$$
 Z_B(\alpha)=\prod_{p\le B}(1-p^{-\alpha})^{-1}.
$$

Independent geometric exponents with
$\Pr(V_p=e)=(1-p^{-\alpha})p^{-\alpha e}$ produce a smooth integer
$M=\prod p^{V_p}$ with exact law

$$
               \Pr(M=m)=\frac{m^{-\alpha}}{Z_B(\alpha)}.
$$

For $X<m\le2X$, retain $m$ with probability $(m/(2X))^\alpha$.
Every retained smooth integer then has the same raw mass
$(2X)^{-\alpha}/Z_B(\alpha)$. Neither $Z_B$ nor the number of eligible
integers is needed by this test. Mixing different tilts before a trial
preserves equal retained masses.

## 2. Generating the law by thinning integer marks

Put

$$
 I_\alpha=\int_1^B t^{-\alpha}\,dt,\qquad
 w_a=\int_{a-1}^{a}t^{-\alpha}\,dt\quad(2\le a\le B).
$$

Generate a Poisson number of marks with mean $4I_\alpha$. Each mark
chooses the integer $a$ with probability $w_a/I_\alpha$. Reject
composite $a$. For prime $p=a$, put $q=p^{-\alpha}$, draw
$J\ge1$ with probability $(1-q)q^{J-1}$, and retain the mark with
probability

$$
                       \frac{q}{4w_pJ(1-q)}.
$$

This probability is at most one: $w_p\ge p^{-\alpha}=q$ and
$q\le2^{-1/2}$, so $4J(1-q)>1$.
The retained count of each pair $(p,j)$ is an independent Poisson
variable of mean

$$
 4I_\alpha\frac{w_p}{I_\alpha}(1-q)q^{j-1}
               \frac{q}{4w_pj(1-q)}=\frac{q^j}{j}.
$$

The probability generating function of its total exponent is therefore

$$
 \exp\left(\sum_{j\ge1}\frac{q^j}{j}(z^j-1)\right)
                     =\frac{1-q}{1-qz}.
$$

This is exactly the geometric law from Section 1. Independent Poisson
thinning gives independence across primes. Only the sampled integer
marks undergo primality tests. No list indexed by the prime base is
constructed.

## 3. A finite public grid of tilts

Use the grid

$$
 \alpha_j=1-j/k^2,\qquad
 0\le j\le\lfloor k^2/2\rfloor,\qquad
                         B^j\le k^{4k^2}.
$$

Its indices form an initial interval, found by integer comparisons.
Choose one index uniformly for each new trial. Every allowed tilt has
$B^{1-\alpha_j}\le k^4$, and

$$
 I_{\alpha_j}\le B^{1-\alpha_j}\log B\le k^5.
$$

The number of integer marks has polynomial mean, uniformly over the
whole grid. A bad tilt can lower acceptance, but cannot make a trial
expensive beyond this polynomial bound.

For the analysis only, let $\alpha_*$ solve

$$
 \sum_{p\le B}\frac{\log p}{p^{\alpha_*}-1}=\log X.
$$

Eventually $1/2<\alpha_*<1$. Indeed the mean at $1/2$ is at least
$c\sqrt B\gg\log X$, by a fixed-ratio prime interval, whereas the
mean at one is $\log B+O(1)<\log X$. The same interval gives
$B^{1-\alpha_*}\le C\log X$. Thus the grid contains an
$\alpha_j\le\alpha_*$ within $1/k^2$ eventually. Its endpoint
constraints have slack: $C\log X\,B^{1/k^2}<k^4$ and the mean at
$1/2+1/k^2$ still exceeds $\log X$.

No saddle point or prime sum is evaluated by the algorithm.

## 4. Inverse-polynomial shell probability

Write $u=\log X/\log B$. Our integer guards give $u\ge h\to\infty$
and $B\ge k^4\to\infty$. The primary saddle-point formula is

$$
 \Psi(X,B)=\frac{X^{\alpha_*}Z_B(\alpha_*)}
 {\alpha_*\sqrt{2\pi\phi_2(\alpha_*,B)}}
 \left(1+O\left(\frac1u+\frac{\log B}{B}\right)\right),
$$

and the dilation formula gives

$$
 \frac{\Psi(2X,B)}{\Psi(X,B)}
     =2^{\alpha_*}\left(1+O\left(\frac1u+
                                         \frac{\log B}{B}\right)\right).
$$

Since $\alpha_*>1/2$, the shell count is at least a fixed positive
multiple of $\Psi(X,B)$ eventually. Also, directly from the saddle
equation,

$$
 \phi_2(\alpha_*,B)
 =\sum_{p\le B}\frac{(\log p)^2p^{-\alpha_*}}
                         {(1-p^{-\alpha_*})^2}
 \le\frac{\log B\log X}{1-2^{-1/2}}=O(k^2).
$$

The tilted probability of the shell is consequently at least $c/k$.
The final correction has acceptance at least $1/2$ on the shell.

Moving the tilt by at most $1/k^2$ changes this lower bound only by
a constant factor. To see this without evaluating $Z_B$, its logarithmic
derivative is the negative mean above. Throughout that short interval,
each summand of the mean is at most a fixed constant times its value
at $\alpha_*$. Hence $|\log Z_B(\alpha_j)-\log Z_B(\alpha_*)|=O(1/k)$.
The factor $m^{\alpha_*-\alpha_j}$ is also $\exp(O(1/k))$ on the shell.
Choosing this grid point, of which there are at most $k^2+1$, gives
whole-trial success at least $c'/k^3$.

All retained masses are equal for every grid point, so restarts produce
the exact uniform shell law, rather than an approximation to it.

## 5. Exact bits and complete trial work

The grid is rational with denominator $k^2$. Its membership tests
compare integers of polynomial bit length. Primality tests on marks
use the deterministic polynomial AKS algorithm.

For a fully explicit Poisson implementation, generate a Poisson variable
of integer mean $H=16k^6$ as a sum of $H$ independent Poisson variables
of mean one. Thin each event with probability $4I_\alpha/H$.
The mean-one probabilities are $e^{-1}/j!$; interval bounds from the
exponential series permit exact inverse sampling from fair bits.
This has constant expected work per mean-one draw, and avoids treating
a real-valued Poisson parameter as a unit-cost oracle.

Integer marks can be selected by binary search on the cumulative
integral $(\int_1^a t^{-\alpha}dt)/I_\alpha$. These quantities use
rational powers of positive integers, or logarithms when $\alpha=1$.
Certified rational intervals are computable to $s$ bits in work
polynomial in $k+s$: the root degree is at most $k^2$, and elementary
integer-root and logarithm algorithms suffice. Possible cancellation
in $w_a$ requires only $O(k)$ additional bits, since $w_a\ge B^{-1}$.

Compare these bounds against a lazy uniform binary fraction. The
probability it is within $2^{-s}$ of any of the at most $B$ mark
boundaries is at most $2B2^{-s}$. Thus the expected necessary precision
and every fixed moment of it are polynomial in $k$. Bernoulli comparisons
against a single computed probability have the same estimate with one
boundary. The geometric jumps have uniformly bounded moments because
$q\le2^{-1/2}$. All precision, random-bit, primality and index work
therefore has polynomial mean per trial.

Multiply retained prime powers as the marks arrive. Once a mark is
retained, $J>k+1$ forces immediate rejection; otherwise use repeated
squaring with a cap at $2X$. If the running product exceeds that cap,
abort the trial: later marks cannot restore eligibility. A large jump
is not rejected before its mark-acceptance test, which would change
the law. This keeps the running product to $O(k)$ bits and the retained
factor list to $O(k)$ prime occurrences. The event count is independent of
the marks; its polynomial moments bound the total work even when a
trial ends early. Combining this with Section 4 gives polynomial
expected work per exact output. More explicitly, fresh trials give
$\mathbb E T=\mu/p$, where $\mu$ includes the full work of a trial
and $p$ its success probability. No independence between duration and
success within that trial is assumed. Termination here is almost sure
with finite mean; termination on every infinite fair-bit tape is not
claimed for this exact sampler.

For the finitely many sizes below the analytic threshold, the same
procedure has finite positive acceptance: a power of two always lies
in $(X,2X]$. Their finite costs are absorbed into a universal polynomial
bound. The program never needs the threshold or an analytic constant.

## 6. What this changes in the factoring route

This acquires the smooth marginal without paying its ambient density.
It does not yet acquire a relation point for a fixed rational environment.
There the smooth value $t=rb-Qa$ must also give a denominator in a short
specified residue interval modulo $Q\ell$, with a roughness restriction.
Rejection of that mask can be more expensive than the original source.
The next joint construction must retain these conditions during sampling;
freshly rebuilding the environment for each value would change the
shared-polynomial descent law. The complete factoring bound is unchanged
by the marginal sampler alone.
