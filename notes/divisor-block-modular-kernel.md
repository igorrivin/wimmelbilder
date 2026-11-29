# A paid divisor-block kernel for the rational modular window

The [exact modular-window description](smooth-value-modular-window.md)
allows a concrete transition that conditions on the geometric window
before testing smoothness. Its geometric counts and proposed factor
lists are acquired. The transition is reversible for the uniform law
on the actual rational-eligible points. This is not yet a faster
sampler: no improved mixing bound or cheap initialization is proved,
and the fixed algebraic-field predicate is not part of this rational
chain.

This is an ordinary construction. It uses the fixed-input factorer
established in the [recursive bootstrap](recursive-factorization-bootstrap.md)
on smaller numerical operands. No new numerical experiment, Lean
claim, or improvement to the complete factoring exponent is asserted.

## 1. Why mixing scalar tilts alone does not condition the window

Let $\mathcal A$ be a $B$-smooth shell with endpoint ratio at most
two, and let $E\subseteq\mathcal A$ be its eligible modular window.
Write $\pi_0=|E|/|\mathcal A|$. Conditional on the shell, the tilted
prime-product law at $\alpha\in[1/2,1]$ has weights $t^{-\alpha}$.
Their ratio on the shell is at most two. Therefore

$$
 \tfrac12\pi_0\le
 \Pr_\alpha(t\in E\mid t\in\mathcal A)
 \le2\pi_0.
$$

The same bounds hold for every positive mixture of these tilts. If
the [smooth-shell source's](tilted-smooth-shell-source.md) final uniform
correction is retained, the conditional window probability is exactly
$\pi_0$. Choosing a tilt from previous failed trials does not change
these conditional statements when its new product draw is fresh.
Consequently this particular adaptive mixture cannot remove the
$V/(M\ell)$ rejection factor. It does not constrain a proposal that
conditions its prime factors on the window during generation.

## 2. An acquired geometric fiber for every known divisor

Retain the fixed environment and internal parent from the modular
window note. Put

$$
 C=Q\ell,\qquad \kappa=r-Qs\pmod C,\qquad
 T_- =\lceil MV/16\rceil,\quad T_+=\lfloor MV/8\rfloor,
$$

$$
 b_- =\lfloor V/2\rfloor+1,\qquad
 b_+=\lfloor3V/4\rfloor.
$$

Thus $\kappa$ is a unit modulo $C$. The state set is

$$
 E=\{t\in[T_-,T_+]:t\in\mathcal S_B,
       b(t)=[\kappa^{-1}t]_C\in[b_-,b_+],
       P^-(b(t))>B\}.
$$

It is in bijection with the actual primitive rational-eligible points;
the point numerator is $(r b(t)-t)/Q$. Assume a current state $t\in E$
and retain its full prime factorization.

For any positive divisor $c\mid t$, define the unrestricted fiber

$$
 \Omega_c=\{(u,b)\in\mathbb Z^2:
 T_-\le cu\le T_+,\ b_-\le b\le b_+,
 cu\equiv\kappa b\pmod C\},\qquad K_c=|\Omega_c|.
$$

Every prime of $c$ is at most $B$, so $c$ is a unit modulo $C$.
Set $\sigma_c=[\kappa c^{-1}]_C$,
$u_- =\lceil T_-/c\rceil$, and $u_+=\lfloor T_+/c\rfloor$.
The current point belongs to $\Omega_c$, so $K_c\ge1$. Its exact
cardinality is

$$
 K_c=\sum_{b=b_-}^{b_+}
 \left(
 \left\lfloor\frac{u_+-\sigma_c b}{C}\right\rfloor-
 \left\lfloor\frac{u_- -1-\sigma_c b}{C}\right\rfloor
 \right).
$$

These are two ordinary linear floor sums, including signed offsets.
For completeness, let
$F(n,m,a,b)=\sum_{i=0}^{n-1}\lfloor(ai+b)/m\rfloor$, with $m>0$.
Euclidean division of $a,b$ by $m$ extracts the explicit terms
$\lfloor a/m\rfloor n(n-1)/2+\lfloor b/m\rfloor n$ and leaves
$0\le a,b<m$. If $a=0$ or $an+b<m$, the residual sum is zero.
Otherwise, putting $y=\lfloor(an+b)/m\rfloor$ and
$z=(an+b)\bmod m$, counting the integer levels under the same line gives

$$
                         F(n,m,a,b)=F(y,a,m,z).
$$

For example, the level-$j$ contribution on the left is
$n-\lceil(mj-b)/a\rceil$; reversing $j=1,\ldots,y$ gives the
right side. The positive modulus decreases by Euclidean remainders,
so this is a polynomial bit algorithm. All integers here have
$O(\log(MV C))$ bits. It does not enumerate $C$, $V$, or $K_c$.

The same formula counts every initial subinterval of the $b$ range.
Choose a uniform rank in $\{0,\ldots,K_c-1\}$, locate its denominator
by binary search on these prefix counts, and use the remaining rank
in the arithmetic progression $u=\sigma_c b+Cz$. This acquires an
exact uniform sample from $\Omega_c$ in expected polynomial bit work.
The only expected-time operation here is exact fair-bit rank sampling.

## 3. The transition and its exact law

Write $\tau(t)=\prod_{p^e\parallel t}(e+1)$. A uniform divisor of
the factored current state is acquired by choosing each exponent
uniformly from $\{0,\ldots,e\}$. Perform these steps:

1. Choose $c\mid t$ uniformly and sample $(u,b)$ uniformly from $\Omega_c$.
2. Put $t'=cu$. Acquire complete factorizations of $u$ and $b$.
   Merge the first with the already known factorization of $c$.
3. If $t'$ is not $B$-smooth or $b$ is not $B$-rough, stay at $t$.
   Otherwise accept $t'$ with probability
   $\min\{1,\tau(t)/\tau(t')\}$; on rejection stay at $t$.

All probabilities are explicit rationals, and all accepted factors
are known. No smooth-fiber cardinality is queried. For two eligible
states, a divisor $c$ proposes $t'$ precisely when $c\mid t'$:
there is then exactly one pair $(t'/c,b(t'))$ in its fiber. Hence
the proposal mass is

$$
 q(t,t')=\frac1{\tau(t)}
                \sum_{c\mid\gcd(t,t')}\frac1{K_c}.
$$

The sum is the same in the reverse direction. Therefore the actual
off-diagonal transition $P_{\rm div}$ is

$$
 P_{\rm div}(t,t')=
 \frac1{\max\{\tau(t),\tau(t')\}}
                \sum_{c\mid\gcd(t,t')}\frac1{K_c}.
$$

It is symmetric. With the rejected probability assigned to the
diagonal, the uniform probability on $E$ satisfies detailed balance.
The displayed sum describes the kernel; the algorithm never enumerates
all common divisors. It samples one divisor and uses the single
acceptance ratio above.

The known small-multiplier rigidity remains relevant. If two distinct
eligible states have reduced ratio $t'/t=u/v$, then
$\max(u,v)\ge4C/(3V)$. Thus many choices of a large shared divisor
cannot lead to another eligible state. This construction does not
infer rapid movement from the cheapness of one transition.

## 4. A lazy mixture preserves the existing baseline

Define $P_{\rm dir}$ by sampling uniformly from $\Omega_1$, accepting
exactly the state predicate $E$, and otherwise staying put. It is
also symmetric. The lazy kernel

$$
       P=\tfrac12 I+\tfrac14 P_{\rm div}+\tfrac14 P_{\rm dir}
$$

has the same uniform invariant law. In particular, for all $t,t'\in E$,

$$
 P(t,t')\ge\frac1{4K_1}
       =\frac{|E|}{4K_1}\,\frac1{|E|}.
$$

The direct component makes the chain irreducible even if the divisor
component moves poorly. In the original $(a,b)$ coordinates, each
denominator slice has an $a$-interval of length $MV/(16Q)=\Theta(V)$
and the progression $a\equiv sb\pmod\ell$; summing its count over
the $\Theta(V)$ denominators gives
$K_1=\Theta(V^2/\ell)+O(V)=\Theta(V^2/\ell)$, since $V\gg\ell$
in the source. In the reviewed good environment,
$K_1\asymp V^2/\ell$ and
$|E|\asymp V^2\rho/(\ell\log B)$, so this minorization has size
$\asymp\rho/\log B$. It retains the original rational rejection
scale, not a better one. The divisor component cannot weaken this
guarantee.

The exact extra flow supplied across a cut $S\subset E$ is

$$
 \sum_{t\in S,\ t'\notin S}
 \frac{\sum_{c\mid\gcd(t,t')}K_c^{-1}}
      {\max\{\tau(t),\tau(t')\}}.
$$

Improving the mixing estimate requires arithmetic control of these
divisor-correlated cuts. Proposition B.1 counts interval cells; it
does not supply such control. No faster mixing assertion is made.

## 5. Complete step cost and the missing initialization

The floor sums, modular inverses, divisor selection, divisor counts
and exact acceptance coin have polynomial bit cost. The proposed
integers to factor satisfy $u\le T_+$ and $b<V$. Write $L=\log N$
and $\Lambda=L^{1/3}(\log L)^{2/3}$. At the current source parameters,

$$
 \log(MV)=O(L/d)
      =O\bigl(L^{2/3}(\log L)^{1/3}\bigr).
$$

The established complete factorer on these smaller operands therefore
charges, uniformly conditional on the current state and public history,

$$
 \exp\!\left(O\bigl(L^{2/9}(\log L)^{7/9}\bigr)\right)
                        =\exp(o(\Lambda))
$$

expected bit work per transition. This includes unsuccessful smoothness
and roughness tests. Fresh factorer coins and its uniform fixed-input
bound justify the conditional expectation; no independence between
its duration and its returned factors is required.

A transition kernel is not an initialization algorithm. Uniform
geometric rejection supplies a first eligible state at the old cost,
but that cost has not disappeared. Starting at an exactly uniform
state makes each later unconditioned marginal uniform; it does not
make successive samples independent, or make their laws uniform after
conditioning on previous failures. A faster source would need both
an acquired initialization and a sufficiently strong conditional
mixing or regeneration argument. Neither is established here.

Finally the actual descent also requires
$0<|F((rb-t)/Q,b)|/\ell\in\mathcal S_y$ for its fixed field $F$.
The rational kernel has not imposed that condition. Adding its exact
test gives a symmetric restriction to the joint state set, but its
factorization cost must use the actual norm size. The source permits
auxiliary norm inputs as large as $\lceil N^{10^{-6}}\rceil$; the
proved factorer on that cap supplies an $\exp(O(\Lambda))$ upper
bound and does not justify an $\exp(o(\Lambda))$ claim. Nor does rapid mixing on the larger rational
state set imply rapid mixing on that joint set. Thus the concrete
transition above changes no complete factoring exponent by itself.
