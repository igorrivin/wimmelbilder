# The modular window after smooth-value acquisition

The [tilted smooth-shell source](tilted-smooth-shell-source.md) acquires
an exactly uniform smooth integer together with its factorization in
expected polynomial bit work in its stated range. For a fixed rational
environment in the reviewed multilevel descent, this does not yet
acquire a rational-eligible point. The remaining condition is an
explicit short modular interval, with multiplicity zero or one.
This note derives that condition and prices two particular ways of
trying to impose it. It gives no lower bound for other samplers.

The source conventions and simultaneous count used below are
[the multilevel manuscript, Appendix A.3 and Proposition B.1](https://crypto.sjtu.edu.cn/factoring.pdf).
All statements here are ordinary mathematics; no new Lean claim or
improvement to the complete factoring bound is made.

## 1. Exact fixed-environment fiber

Fix the source environment and an admissible internal parent:

$$
 3M/4<Q\le M,\quad M/2<r\le3M/4,\quad
 B<\ell<Q,\quad r-Qs\not\equiv0\pmod\ell,
$$

where $Q,\ell$ are primes. Let $V<M/4$, and put

$$
 I_t=[MV/16,MV/8]\cap\mathbb Z,\qquad
 I_b=(V/2,3V/4]\cap\mathbb Z,
 \qquad C=Q\ell.
$$

The integer $r-Qs$ is a unit modulo $C$. Compute its inverse
$\lambda$ by the extended Euclidean algorithm. For an integer $t$,
the simultaneous equations

$$
 t=rb-Qa,\qquad a\equiv sb\pmod\ell
$$

are equivalent to

$$
 b\equiv\lambda t\pmod C,
 \qquad a=(rb-t)/Q.
$$

Indeed, the first pair says exactly that
$t-(r-Qs)b=-Q(a-sb)$ is divisible by $Q\ell$; the converse first
gives divisibility by $Q$ and then the parent congruence.

Since $I_b\subset(0,C)$, there is at most one compatible denominator:

$$
 b(t)=[\lambda t]_C.
$$

Here $[\cdot]_C$ is the canonical residue in $\{0,\ldots,C-1\}$.
For $t\in I_t$ and $b(t)\in I_b$, the source inequalities imply
$V/8\le a\le2V/3$ and $0<a<b$. If $t$ is $B$-smooth and
$b(t)$ is $B$-rough, then $\gcd(t,b(t))=1$. Since $b(t)<Q$,
this is equivalent to $\gcd(a,b(t))=1$. Moreover $\ell\nmid t$
and hence $\ell\nmid b(t)$.

Consequently the exact remaining indicator on smooth numerators is

$$
 m(t)=
 \mathbf1_{\{b(t)\in I_b\}}
 \mathbf1_{\{P^-(b(t))>B\}}.
$$

There is a bijection between smooth $t\in I_t$ with $m(t)=1$ and
the actual rational-eligible points $\mathcal P_{\ell,s}$ of
Proposition B.1. There are no suppressed denominator or congruence
multiplicities.

The smooth-shell sampler also handles these precise rounded endpoints.
For $X_0=\lfloor MV/16\rfloor$, $I_t$ contains $(X_0,2X_0]\cap
\mathbb Z$ and has upper endpoint at most $2X_0+1$. Use its same
tilted trial with acceptance on $I_t$ and final correction
$(t/U)^\alpha$, where $U=\lfloor MV/8\rfloor$; its early-abort
threshold is also $U$. The retained mass
is again constant in $t$, while the contained shell gives the same
inverse-polynomial success bound. The source parameters satisfy the
smooth-shell guards for all sufficiently large inputs.

## 2. What smooth-first rejection costs

Write $x=MV/8$, $\mathcal A=I_t\cap\mathcal S_B$, and
$\rho=|\mathcal A|/x$. On the simultaneous good-environment event,
Proposition B.1 gives

$$
 |\mathcal P_{\ell,s}|\asymp
 \frac{V^2\rho}{\ell\log B}.
$$

Therefore a uniform draw from the now-acquired smooth marginal passes
the complete modular-window test with probability

$$
 \frac{|\mathcal P_{\ell,s}|}{|\mathcal A|}
 \asymp\frac{V}{M\ell\log B}.
$$

Even if smooth generation and the roughness test were free, this
particular rejection procedure would use
$\Omega(M\ell\log B/V)$ trials on average. In the actual source,
$V\le Y_0^6$ and
$\log Y_0=(1/(2\kappa)+o(1))\log M$, with fixed $\kappa=10^7$.
Thus its trial count is at least

$$
 \exp\bigl((1-3/\kappa+o(1))\log M\bigr),
$$

where $\log M/\Lambda\to\infty$. This is worse than the original
uniform geometric proposal: its rational acceptance is
$\asymp\rho/\log B$, and the reviewed source supplies
$\rho\ge\exp(-O(\Lambda))$.

The roughness test must also be charged. The inverse and residue above
are polynomial-time integer operations, but they do not factor the
resulting $b(t)$. One can use a paid complete factorization of that
integer, or the already-acquired small-prime base and its batch
smooth-part machinery. Neither is an additional polynomial-time
factoring assertion. Conversely,
[Kalai's exact factored-integer source](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf)
can generate an independent factored denominator in $I_b$; rough
rejection costs $O(\log B)$ in the source's sieve range. This does
not generate the particular denominator forced by a chosen $t$.

## 3. Small multiplicative refreshes cannot move inside this support

Let two eligible points have numerators $t_1,t_2$. Write

$$
 t_1=g v,\qquad t_2=g u,\qquad \gcd(u,v)=1.
$$

All primes of $g,u,v$ are at most $B$, whereas both primes of $C$
exceed $B$. Cancelling $g$ in the two modular identities gives

$$
                  u b_1\equiv v b_2\pmod C.
$$

If $\max(u,v)<4C/(3V)$, both positive products are below $C$,
so $u b_1=v b_2$ over the integers. Coprimality gives
$u\mid b_2$ and $v\mid b_1$. The roughness of the denominators
then forces $u=v=1$. Thus $t_1=t_2$, and the exact fiber formula
forces the entire points to agree.

Every distinct eligible move must consequently replace a reduced
smooth multiplier of size at least $4C/(3V)$. Since $BV\ll C$
in the reviewed parameters, changing one prime exponent by one, or
exchanging one prime factor for another, cannot move between distinct
eligible points. A block update is not ruled out: large integer size
alone is not a bit-complexity lower bound. The point is that local
prime updates do not provide a conditioning step for the smooth
product source.

## 4. The acquisition still needed

The actual target is the factored multiplicative source conditioned on
$m(t)=1$, or another publicly acquired law with the required comparison
to those same points. Fixed-dimensional polygon counting can handle
the linear congruence and interval when $t$ is an unrestricted integer.
It does not by itself impose the smooth-factor support in this sum.

Changing the order of sampling is also a change of experiment unless
the shared data are preserved. For example, choosing smooth $t$ and
rough $b$ first and setting $r=t b^{-1}\bmod Q$ can seed a fresh
environment. Its environment law is weighted by its incidence count;
it neither supplies a second point at that fixed environment nor
enforces a previously selected internal root. Appendix A explicitly
keeps the same environment throughout the epoch and the same field
along an internal descent. A new joint sampler must respect or replace
that dependency with a paid proof.
