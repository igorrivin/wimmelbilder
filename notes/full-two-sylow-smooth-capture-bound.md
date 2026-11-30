# A small-cutoff bound for the full two-Sylow source

The [full two-Sylow source](full-two-sylow-annihilator-capture.md) and its
[streamed probes](full-two-sylow-probe-cache.md) capture every local
smooth-order case. Under their actual sampling law, the probability of
that event satisfies the upper bound below. In particular, its proposed
inverse-polynomial rate at slowly growing cutoffs is false on balanced
semiprimes. This is an ordinary proof, not a new Lean theorem.

It bounds the smooth-order event only. It gives no upper bound on all
factor exits and no lower bound on the algorithm's complete runtime.
The capture theorem and the cache identities remain valid.

All logarithms in this note are natural. Write $U_L(a)$ for the largest
$L$-smooth divisor of $a$, and $V_L(a)=a/U_L(a)$.

## 1. An elementary interval estimate

Let $I$ be a real interval of length $H\ge1$, every positive integer in
which is at least $x>0$. Suppose $e^4\le L\le H$. Then

$$
\sum_{a\in I\cap\mathbb Z_{\ge1}}\frac1{V_L(a)}
\le \frac{(H+1)H}{Lx}
+2HL^5(H/L)^{-1/\log L}.
$$

Put $T=H/L$. Terms with $V_L(a)\ge x/T$ contribute at most
$(H+1)T/x$. Each remaining $a$ has $U_L(a)>T$. Multiplying its small
prime factors, with repetitions, until the product first reaches $T$
gives an $L$-smooth divisor $d$ with $T\le d\le LT=H$. For $T=1$,
take $d=1$. There are at most $H/d+1\le2H/d$ multiples of such a $d$
in $I$. Bound $1/V_L(a)$ by one on this second set and use a union bound.
With $P^+(1)=1$ and $\delta=1/\log L$, its contribution is at most

$$
2H\sum_{\substack{d\ge T\\P^+(d)\le L}}\frac1d
\le 2HT^{-\delta}
\prod_{r\le L,\ r\ {\rm prime}}(1-r^{-1+\delta})^{-1}.
$$

The product is at most $L^5$. Indeed, $1-\delta\ge3/4$, and its
logarithm is bounded by

$$
\begin{aligned}
\frac1{1-2^{-3/4}}\sum_{2\le m\le L}m^{-1+\delta}
&\le \frac1{1-2^{-3/4}}\int_1^L t^{-1+\delta}\,dt\\
&=\frac{e-1}{1-2^{-3/4}}\log L
\lt 5\log L.
\end{aligned}
$$

No estimate for the distribution of primes or of smooth numbers is used.
In particular, no invocation of Shiu's theorem is needed.

If also $\sqrt x\le H\le C\sqrt x$ and
$20(\log L)^2\le\log x$, the estimate implies

$$
\sum_{a\in I\cap\mathbb Z_{\ge1}}\frac1{V_L(a)}
\le (2C+2e)H
\exp\left(-\frac{\log x}{4\log L}\right).
$$

For the second term use
$5\log L+1-\log H/\log L\le1-\log x/(4\log L)$.
For the first use $H+1\le2H$ and
$1/(L\sqrt x)\le\exp(-\log x/(4\log L))$.
These assumptions imply $L\le H$. The proof uses no upper bound on
the integers in $I$.

## 2. Normalization for the actual source

Let $p\ge13$ be prime, and let $q_p(L)$ be the probability that
$P\in E(\mathbb F_p)$ has $L$-smooth order under a uniform accepted
local private triple of the source. Its accepted set $\mathcal V_p$
has size at least $(p-1)(p-5)(p-9)$, and every public tuple has exactly
32 preimages. Thus public tuples are uniform on their image; no uniform
law on isomorphism classes is assumed.

Use the weighted class-number convention

$$
H_K(t^2-4p)
=\sum_{\substack{E/\mathbb F_p\ {\rm up\ to\ isomorphism}\\
|E(\mathbb F_p)|=p+1-t}}\frac1{|\mathrm{Aut}(E)|}.
$$

This is [Lenstra (1987), Sections 1.4–1.7, pages 653–656](https://pages.cs.wisc.edu/~cs812-1/Lenstra1987.pdf).
His convention has $H_K(-3)=1/6$ and $H_K(-4)=1/4$; the count includes
trace zero and all conductors.

For a fixed isomorphism class there are at most
$3(p-1)/|\mathrm{Aut}(E)|$ models
$y^2=x^3+Ax^2+Bx$: choose the nonzero two-torsion point placed at
$(0,0)$ and then the coordinate scaling. If $M=|E(\mathbb F_p)|$,
the source uses points of $2E$ outside $E[2]$. Because its curves have
full rational two-torsion, the number of $L$-smooth points in $2E$ is
exactly $M/(4V_L(M))$ for $L\ge2$. The smooth subgroup contains
$E[2]$, and doubling is invertible on its complementary primary factors.

Let $I_p=\{M\in\mathbb Z:|M-(p+1)|\lt2\sqrt p\}$. Counting models
and points therefore gives

$$
q_p(L)\le\frac{24(p-1)}{|\mathcal V_p|}
\sum_{\substack{M\in I_p\\8\mid M}}
\frac{M H_K((p+1-M)^2-4p)}{V_L(M)}.
$$

An effective bound sufficient here is

$$
H_K(D)\le\frac{\sqrt{|D|}}{\pi}
\left(1+\tfrac12\log|D|\right)^3.
$$

To check the conductor dependence, use the weighted order formula
$h_w(d)=\sqrt{|d|}L(1,\chi_d)/(2\pi)$ and the content decomposition
$H_K(D)=\sum_{f^2\mid D}h_w(D/f^2)$ over valid discriminants.
The nonprincipal periodic character obeys
$L(1,\chi_d)\le2+\log|d|$: sum one complete period and bound the
remaining tail by one using partial summation. Also
$\sum_{f\le\sqrt{|D|}}1/f\le1+\tfrac12\log|D|$.
These inequalities give even the square of the displayed parenthesis;
the weaker cubic bound is convenient here.

Now $M\lt2p$, $|D|\le4p$, and
$p^2/((p-5)(p-9))\le169/32$. Hence

$$
q_p(L)\le\frac{507}{\pi\sqrt p}
\left(1+\tfrac12\log(4p)\right)^3
\sum_{\substack{M\in I_p\\8\mid M}}\frac1{V_L(M)}.
$$

Every integer in $I_p$ exceeds $p/2$. Apply Section 1 with
$x=p/2$, $H=4\sqrt p$ and $C=4\sqrt2\lt6$. Since
$2C+2e\lt18$ and $72\cdot507/\pi\lt2^{14}$, this proves

$$
\boxed{
q_p(L)\le2^{14}\left(1+\tfrac12\log(4p)\right)^3
\exp\left(-\frac{\log(p/2)}{4\log L}\right)
}
$$

whenever $L\ge e^4$ and $20(\log L)^2\le\log(p/2)$.

## 3. Consequence for probes and the remaining question

For $N=pq$, conditioning on the global source gate gives independent
uniform local laws on $\mathcal V_p$ and $\mathcal V_q$. Thus the
raw probability $\Pi_N(L)$ of passing the source gate and having an
$L$-smooth point order at at least one prime factor is at most
$q_p(L)+q_q(L)$, exactly as defined in the cache note.

Suppose $n=\lceil\log_2N\rceil$, both $\log p$ and $\log q$ are
$\Theta(n)$, $L=n^{g(n)}$ with $g(n)\ge1$, and
$(g(n)\log n)^2=o(n)$. Then

$$
\Pi_N(n^{g(n)})
\le\exp\left(-\Omega\left(\frac{n}{g(n)\log n}\right)\right).
$$

In fact $\Pi_N(n^{g(n)})=o(n^{-Cg(n)})$ for every fixed $C>0$,
since $n/(g(n)\log n)^2\to\infty$. In particular, this probability
cannot be inverse polynomial for $g(n)=O(\log^{\ast}n)$. The sufficient upper bound
$\mathbb E T\le P_{\rm pre}+2\mu_N/\Pi_N$ remains correct; it
cannot yield the desired almost-polynomial bound by inserting the
opposite, inverse-polynomial estimate for this source and cutoff.

More generally, if every odd multiplier in a retained scalar schedule
has all prime factors at most a fixed cap $L$, an equality
$[2^e\prod_j u_j]P=O$ at any main prefix implies that the original
local point order was $L$-smooth.
This implication holds even when the multipliers depend on earlier
public probes. It does not require substituting a fresh-source law
after adaptive conditioning.

The next arithmetic target is therefore progress using multipliers
with prime factors beyond this cap, a different source law, or a
successful factor path not covered by point annihilation. The cache
still avoids repeated prefixes and preserves the saved-root law.
Early gcd exits, the auxiliary half-scalar states $H_m$, and other
non-annihilation paths are outside this estimate; no complete-runtime
lower bound follows.
