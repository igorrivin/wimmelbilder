# Source sprint: from translated polynomials to verified relations

The most useful new direction is a conditional reduction from finding
**any positive verified relation for a random group element** to finding
a group-wide annihilator. Small-prime completion absorbs the primary
components that a random element can easily miss. Its probability
analysis permits adversarial selection of the elements for which a
relation is returned.

This does not supply a cheap relation finder. It identifies a more
flexible acquisition target than requiring a fixed public source to
cover every unknown order prime. The arguments below are mathematical
proofs; the existing formal files certify the support/annihilator and
streaming bridges, without claiming to certify every probability lemma
in this note.

## 1. The translated-polynomial calculation remains exact

For outer cutoff $A\ge2$ and secondary cutoff $B\ge2$, the generated
sources are represented by the monic polynomial

$$
 P_{A,B}(X)=X\prod_{k=1}^A(X^k-1)
          \prod_{k=1}^A\prod_{j=1}^B((X^k-1)^j-1).
$$

Its degree is

$$
 D=1+\left(1+\frac{B(B+1)}2\right)\frac{A(A+1)}2.
$$

For uniform $x\in\mathbb F_r$, the exact capture probability is

$$
 \frac{\deg\gcd(P_{A,B},X^r-X)}r\le\min(1,D/r).             \tag{1}
$$

Monicity rules out the identically-zero-polynomial exception at every
prime. Diagnostic integer representatives can be chosen above $2r$ so
that no integer source value is zero; this does not make knowledge of
$r$ part of a public algorithm. A public interval of length $Q$ instead
has the bound $D\lceil Q/r\rceil/Q$. The small-alphabet term must be
retained, and a power-image or adaptive seed law need not be uniform
modulo $r$.

Complete bounded checks for $(A,B)=(3,5)$, degree 97, give:

| Target prime | Ordinary cutoff 3 | Translated 3×5 | Ordinary cutoff 15 |
|---:|---:|---:|---:|
| 113 | 3 | 15 | 21 |
| 509 | 3 | 11 | 5 |
| 2801 | 3 | 26 | 29 |
| 10007 | 3 | 7 | 3 |

Entries count captured residues out of the target prime. Both gains and
losses against cutoff 15 occur. The fixed base-two success at 2801 does
not imply superiority for a random base.

Nested monic maps $Q\mapsto Q^k-c(N)$ stay monic, even when their
translations depend on public $N$. They do not acquire a coefficient-
content exception. Cancellation can introduce content, but it must be
examined rather than assumed useful. For example

$$
 (X+N)^k-(X+1)^k
$$

has all coefficients divisible by $N-1$ and leading coefficient
$k(N-1)$. Its content lies between $N-1$ and $k(N-1)$ in divisibility.
For $r>k$, it is identically zero modulo $r$ exactly when $r\mid N-1$.
That support is already supplied by the explicit integer $N-1$;
saturating it needs no coefficient search. Checks at $(N,k)=(65,3)$,
$(77,5)$ and $(143,4)$ give contents 64, 76 and 568.

This is a scoped simplification of these candidates, not a general
restriction on public $N$-dependent or adaptively generated sources.
Modular reduction, branching and a verified group relation can leave
the fixed-polynomial model. The relation route has a useful exact
probability theorem, as follows.

## 2. One random relation plus small-prime completion

Let $G=C_a\times C_b$, with $a,b<2^n$, and draw $u$ uniformly from
$G$. An acquisition procedure may inspect $u$, use internal randomness,
and either fail or return a positive integer $M$ satisfying $u^M=1$.
Let $A$ be the acquisition event and $\Pr(A)=\tau$. No independence
between $A$ and the element's order is assumed.

For a prime $r\mid a$, the $r$-primary part of a uniform cyclic
element has full order $r^{v_r(a)}$ except with probability exactly
$1/r$. In generator coordinates, deficiency is simply that the
uniform exponent is divisible by $r$; it is not $1/r^{v_r(a)}$.
The same holds for the other component.

Fix an integer cutoff $B\ge1$. A union bound over the large primes in
both components gives an event $\mathcal B$ with

$$
 \Pr(\mathcal B)
 \le\sum_{r>B,\ r\mid a}\frac1r+
       \sum_{r>B,\ r\mid b}\frac1r
 \le\frac{2n}{B}.                                         \tag{2}
$$

Outside $\mathcal B$, every returned relation contains each required
large primary power. Multiplication by $(B!)^n$ supplies all remaining
small primary powers. Therefore

$$
 \Pr\bigl(A\text{ and }a,b\mid M(B!)^n\bigr)
                         \ge\tau-2n/B.                    \tag{3}
$$

The right side may be negative; the probability is then only bounded
below by zero. The subtraction in (3) is essential. For $N=145=5\cdot29$,
select exactly the units satisfying $u^4=1$ and return $M=4$.
The selection probability is $1/7$, and every selected element is
deficient in the 7-primary component. Completion with cutoff 3 supplies
no factor 7. Multiplying acquisition probability by an unconditional
good-element probability would give an invalid positive bound.

For distinct odd semiprimes, a fresh uniform-unit halving readout of a
group annihilator succeeds with probability at least one half. Always
check the resulting gcd; on the exceptional event, no unchecked factor
is returned. Thus this protocol has success at least

$$
                         \tfrac12(\tau-2n/B).               \tag{4}
$$

For example $B\ge4n/\tau$ gives at least $\tau/4$. The relation must
be positive, actually verified and charged for its construction and
output bits. A filtered observation is allowed: a checked
$(u^E)^k=1$ supplies $M=Ek$ for the original fresh uniform $u$.
It does not require the filtered output or selected element to be
uniform in its kernel.

For actual $a=p-1,b=q-1$ and $n=\operatorname{bitlength}(pq)$,
$(p-1)(q-1)<2^n$ improves the large-prime count from $2n$ to $n$.
For $B>1$ it further gives $n/(B\log_2B)$ in (2). The simpler
$2n/B$ bound is retained below to keep the abstract group statement.

## 3. A smaller canonical completion and the exact obstruction

The factorial completion can be replaced by

$$
 C_{n,B}=\prod_{r\le B\atop r\text{ prime}}
                  r^{\lfloor\log_r(2^n-1)\rfloor}.         \tag{5}
$$

This is constructed by enumerating primes only up to public $B$ and
forming bounded powers, without factoring $N$. It has at most
$n\pi(B)$ bits. Sieve work is polynomial in numerical $B$, and every
integer output/multiplication is charged; a binary-encoded exponential
cutoff is not a polynomial-cost parameter.

There is also a sharper exact bad-event description. Let
$\lambda=\operatorname{lcm}(a,b)$ and let $c_r\in\{1,2\}$ count
the components attaining the largest $r$-adic valuation in $\lambda$.
The sample order lacks that full primary part with probability
$r^{-c_r}$. Different primes have independent primary coordinates, so

$$
 \rho_B=1-\prod_{r>B,\ r\mid\lambda}(1-r^{-c_r})             \tag{6}
$$

is the exact obstruction probability for the least relation
$M=\operatorname{ord}(u)$. Arbitrary verified multiples can only
improve completion. Equation (3) can use $\rho_B$ in place of $2n/B$,
but the public algorithm need not know these local factors or counts.

## 4. Accept several relations: constant cutoff can suffice conditionally

Assume a stronger *conditional* acquisition premise: at every old
history, a fresh uniform element produces a positive verified relation
with probability at least $\tau>0$, in bounded bit work, and every
returned relation has at most $L$ bits. Choose

$$
 B=\lceil2/\tau\rceil,\qquad
 t=\lceil\log_2(4n)\rceil.                                \tag{7}
$$

Collect $t$ accepted relations and maintain their lcm $R$ using gcds.
For a missing prime $r>B$, before any new attempt the probability of
primary deficiency is at most $1/r$. Conditional on this attempt
being accepted, it is at most

$$
                \frac{1}{\tau r}\le\frac12.               \tag{8}
$$

This remains true for the first accepted attempt after any waiting
period: it is a mixture of histories, each satisfying the same bound.
It also remains true when the acquisition rule changes with the old
history. No independence between accepted relations is needed.

Once a primary component enters $R$, lcm accumulation retains it.
Iterating (8) and taking a union bound yields

$$
 \Pr\bigl(\lambda\nmid R C_{n,B}\bigr)
                       \le2n\,2^{-t}\le\tfrac12.           \tag{9}
$$

Fresh unit halving then gives a checked factor with probability at
least $1/4$ on a distinct odd semiprime. Expected acquisition attempts
are at most $t/\tau$. The represented exponent has the bound

$$
          \operatorname{bitlength}(R C_{n,B})
                          \le tL+n\pi(B)+1.                \tag{10}
$$

When $\tau$ is a positive constant and $L=O(n)$, (10) is
$O(n\log n)$ bits. Applying it and constructing the small-prime
completion are polynomial bit work. Obtaining the accepted relations
still must meet the stated cost/probability premise. Checking a claimed
relation is easy at these bit sizes; finding one has not been made easy
by the theorem.

If fixed caps are desired, use $t'=\lceil\log_2(8n)\rceil$ and
give each acceptance stage $Q=\lceil4t'/\tau\rceil$ fresh attempts.
The probability any stage exhausts its allowance is at most $1/4$.
The unconditional probability of completing all stages while still
missing a large primary component is at most $2n2^{-t'}\le1/4$.
Thus complete good output has probability at least $1/2$, followed by
the same halving bound. This proof does not condition the coverage law
on completion: it bounds the joint event directly. All attempts and
their caps are part of the polynomial cost.

## 5. Reproducible finite checks

Run the self-contained diagnostic script
[orders-completion-checks.py](../code/fixtures/orders-completion-checks.py).
It writes [orders-completion-checks.json](../code/results/orders-completion-checks.json).
It supplies cyclic-group orders to the diagnostic adversary; it is not
a public relation-acquisition algorithm.

Nine complete single-shot models check 33,081 coordinate pairs and
every prefix of a worst-goodness acquisition ordering. In particular:

| $a,b,B$ | Coordinate-union bad probability | Exact least-relation completion failure |
|---|---:|---:|
| $49,25,5$ | $1/7$ | $1/7$ |
| $343,25,5$ | $1/7$ | $1/7$ |
| $35,77,5$ | $179/539$ | $59/539$ |
| $83,113,61$ | $195/9379$ | $195/9379$ |

The first two rows check higher prime powers. The third verifies the
gain when either of two equal-depth components can supply a primary
part. The optimized completion (5) and factorial completion agree on
every checked coordinate.

Five accepted-batch models use actual distinct small semiprimes. At
each reached lcm state, the diagnostic acquisition set is deliberately
biased toward elements deficient in the still-missing primary parts.
It always has density at least the promised $\tau$. All 48 adaptive
states, 38,368 inspected coordinates, per-prime conditional bounds and
exact rational state distributions satisfy (8)–(9). The construction
does not assume independence of the accepted outputs.

These checks support the stated finite laws and catch selection errors;
the proofs provide the general conditional statements. No large run is
proposed for this completion protocol until there is an actual public
relation finder with a justified acquisition rate.
