# A small-cutoff bound for the full two-Sylow source

The [full two-Sylow source](full-two-sylow-annihilator-capture.md) and its
[streamed probes](full-two-sylow-probe-cache.md) capture every local
smooth-order case. Under their actual sampling law, the probability of
that event satisfies the upper bound in Sections 1–3. In particular,
its proposed inverse-polynomial rate at slowly growing cutoffs is false
on balanced semiprimes. Sections 4–5 also bound every factor exit of
the specified fixed reference schedule, including its early gcds.
These are ordinary proofs, not new Lean theorems.

The fixed-schedule result does not apply to an arbitrary multiplier
generator depending on the fresh curve, or to general adaptive
operations. The capture theorem and the cache identities remain valid.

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

Early gcd exits and the auxiliary half-scalar states $H_m$ are outside
the estimate in Sections 1–3. The next sections treat them for a fixed
schedule without assuming that the relevant scalars are smooth. They
still do not bound general adaptive methods or other source laws.

## 4. Any predetermined scalar or menu

For every subset $S$ of the Hasse interval, the counting argument in
Section 2, now allowing all $M/4$ points of $2E$, gives

$$
\Pr_{\mathcal V_p}(|E(\mathbb F_p)|\in S)
\le\frac{507 A_p^3}{\pi\sqrt p}|S|,
\qquad A_p=1+\tfrac12\log(4p).
$$

Fix a positive integer $B$ and $0<k<2^B$ independently of the fresh local source. For $Y>1$,
if $\mathrm{ord}(P)\mid k$ but its order is not $Y$-smooth, some prime
$r>Y$ divides both $k$ and $|E(\mathbb F_p)|$. There are fewer than
$B\log2/\log Y$ such distinct primes, and at most $4\sqrt p/r+1$
Hasse orders divisible by each one. Consequently

$$
\Pr_{\mathcal V_p}(\mathrm{ord}(P)\mid k)
\le q_p(Y)+\frac{507 A_p^3}{\pi}
\frac{B\log2}{\log Y}\left(\frac4Y+\frac1{\sqrt p}\right).
$$

This counts possible prime divisors; no algorithm factors $k$.
Put $t=\sqrt{\log p}$ and $Y=e^{t/8}$. For $t\ge32$, the hypotheses
of Section 2 hold, so its first term is at most
$2^{14}A_p^3e^{-2t+2\log2/t}$. Substitution and
$\pi>3$, $\log2<1$ give

$$
\boxed{
\Pr_{\mathcal V_p}(\mathrm{ord}(P)\mid k)
\le2^{15}B A_p^3e^{-t/8}
\le2^{15}B t^6e^{-t/8}.
}
$$

For example, after bounding both exponentials by $e^{-t/8}$, the
coefficient to absorb is at most $2^{14}+4056B\cdot5/(3\cdot32)$,
which is less than $2^{15}B$. A predetermined menu of $J$ positive
scalars below $2^B$ adds a factor $J$ by a union bound. Independently
randomized menus satisfy the same bound after conditioning on the
menu, with deterministic bounds $B,J$.

Thus $\log B,\log J=o(\sqrt{\log p})$ make all such scalar events
collectively have probability $\exp(-\Omega(\sqrt{\log p}))$.
This includes predetermined shifted scalars such as $(m+1)/2$,
regardless of their prime factorization. If $2T=O$, then
$[k](P+T)=O$ implies $[2k]P=O$, so a torsion translation costs only
one extra bit in the scalar bound.

The independence from the fresh source is essential. A choice
$k=k(E,P)$ cannot be treated as fixed by conditioning on its output.

## 5. Every factor exit of the specified fixed schedule

Consider `run_two_sylow_trial` in the
[reference checker](../code/check_full_two_sylow_capture.py), with a
fixed positive odd argument $m$, the default ladder length
$n=\mathrm{bitlength}(N)$, and an exactly uniform raw private triple.
The audited code SHA-256 is

```text
277d71936e277daece3a3852e5b939511e233e6f4da320fdf4a8009e1e28fb9f
```

This is a mathematical source law; the seeded finite checks do not
establish it experimentally. The multiplier is fixed independently
of that fresh triple. This restriction includes the displayed
deterministic smooth schedule, but not the full theorem's arbitrary
public generator $\mathcal G$.

**Source gates.** A factor here requires a local triple outside at
least one accepted set. Since

$$
\frac{|\mathcal V_\ell|}{\ell^3}
\ge(1-1/\ell)(1-5/\ell)(1-9/\ell)
\ge1-15/\ell,
$$

all such raw exits have total probability at most $15/p+15/q$.

**Group arithmetic.** Label each state by $[a]P+\varepsilon T$,
where $T=(0,0)$, $2T=O$, and $\varepsilon\in\{0,1\}$.
Before the first proper gcd, the checked adder represents valid
points at both primes. `None` means $O$ at both, not at just one.
Its identity shortcuts preserve the formal sum of labels even when
a nonzero scalar happens to evaluate to $O$.

For inputs $U=[a]P+\varepsilon T$ and $V=[b]P+\eta T$, a proper
gcd of $x(V)-x(U)$ gives $U=\pm V$ at a dividing prime. Thus
$[2(a-b)]P=O$ or $[2(a+b)]P=O$ there. In the global equal-abscissa
branch, a proper gcd of $y(U)+y(V)$ gives $[2(a+b)]P=O$.
A proper gcd of $2y(U)$ gives $[2a]P=O$.

A nonzero integer witness can always be selected. If $a=b$, equality
$U=V$ either requires $T=O$, impossible on the source gate, or holds
at both primes and makes the abscissa gcd $N$, not proper. The case
$a=-b$, $U=-V$, is identical. Likewise, $a+b=0$ makes the ordinate
sum either impossible to vanish or zero at both primes. If $a=0$,
an affine $U$ is $T$ and has ordinate zero at both primes. Normal
`gcd=N` sign and tangent branches are not counted as rare exits.

**All other returns.** The post-ladder coordinate gcds and all four
saved-root comparisons occur only after $[m]P=O$ or
$[2^em]P=O$, $1\le e\le n$. Their fixed terminal scalars are included
in the menu. The two half-point denominator tests, if proper, give
the witness $2h=m+1$, where $h=(m+1)/2$; they are in fact units on
their valid terminal branches. Translation by $T$ has chord
denominator $-R$, already a source-gated unit. This exhausts the
reference trial's factor returns.

The menu is predetermined. Binary scalar multiplication has fixed
bit decisions and formal partial sums. Identity, inverse and tangent
branches change formulas or stop execution, not these formal labels.
Include both possible helper multiplications by $h$, on $P$ and on
$P+T$, and all $n$ possible ladder positions before drawing the source.
For $b=\mathrm{bitlength}(m)$ there are at most $6b+n+1$ labelled
additions. Adding their nonzero witnesses and the terminal tests gives
the loose valid bounds

$$
J\le100(b+n+1),\qquad 0<k_j<2^B,\qquad B=b+n+4.
$$

Apply Section 4 to this entire menu on the fresh draw, without
conditioning on which branch is reached. With
$t_\ell=\sqrt{\log\ell}\ge32$, the actual raw probability $s_N$ of
returning a verified proper factor is at most

$$
\boxed{
s_N\le\frac{15}{p}+\frac{15}{q}
+2^{15}JB\left(t_p^6e^{-t_p/8}+t_q^6e^{-t_q/8}\right).
}
$$

For the specified **fixed streamed schedule**, separately from the
reference Python implementation, the same labels apply to each
cached update and each predetermined checkpoint. Starting at $m_0=1$
with odd multipliers $u_i$, the additional label for its one scalar
operation is $[(u_i-1)m_{i-1}/2]P$. The translated half is
$H_{m_i}+[\tau_i]T$, with $\tau_i$ fixed by $m_i\bmod4$.
For $c$ checkpoints, one may use

$$
J=O\left(\sum_i\mathrm{bitlength}(u_i)+s+(n+1)c\right),
\qquad B\le n+\sum_i\mathrm{bitlength}(u_i)+4,
$$

where $s$ is the number of multipliers. The same raw bound follows.
No exponentially branching label tree is introduced by the adder.

On balanced inputs, $\log B,\log J=o(\sqrt n)$ therefore give
$s_N\le\exp(-\Omega(\sqrt n))$ for these fixed programs. Independent
restarts require at least $\exp(\Omega(\sqrt n))$ expected raw trials
(or infinitely many if $s_N=0$). For the fixed smooth schedule and
at most one checkpoint per processed prime,
$\log B,\log J=O(\log n+\log(L+2))$, so this applies in particular
to $L=n^{g(n)}$ when $g(n)\log n=o(\sqrt n)$.

The next arithmetic target requires a different source, operations
outside this fixed scalar model, or multipliers selected using the
fresh curve data with a proved charged rate. The cache still saves
repeated work. This result is not a lower bound for arbitrary
adaptive multiplier generators or for integer factorization in
general; the strongest established complete bound is unchanged.
