# Top points with acquired square rational cofactors

Enlarging the point box to a fixed fraction of a supplied setup
scale gives a polynomial-cost source of top points whose rational
cofactor is an explicit square. The environment is still the actual
independent source draw: a known prime $Q\in(3M/4,M]$ and a uniform
integer $r\in(M/2,3M/4]$. Only the point proposal law changes.
A multiplicative-character second moment proves a common good event
for every top parent in the retained range. No character-sum estimate
over primes, factorization oracle, or enumeration of those parents
is used.

Paired points then supply the
[common-value global units](common-value-global-unit-source.md).
Their rational corrections have acquired square roots, so this
representation has no rational small-prime parity base. The source
still does not acquire enough rows in a shared field or transfer
the old raw-field pool theorem.
The [finite companion](broad-square-cofactor-formalization.md)
checks the primitive certificate, the two bad-pair counts, and the
literal square correction. The character estimates, sampling law,
field interpretation and costs remain ordinary mathematics.

## 1. Environment and enlarged rectangles

Let $M$ be a supplied positive integer and acquire the public
environment above, with $Q\nmid N$. Put

$$
                         V=\lfloor M/8\rfloor.
$$

Assume the usual preprocessing has left an odd composite $N$.

The supplied parent is a verified unit prime in
$P_{\min}<p\le P_{\max}$, where $P_{\min}>2$.
The finite guards below ensure enough prime-root candidates and
small primitive losses. The useful asymptotic range is

$$
 \frac{P_{\max}^{3/2}(\log M)^3}{M}=o(1),\qquad
 \frac{\log M}{\sqrt{P_{\min}}}=o(1).
$$

The proof is uniform in each fixed setup prime $Q$.
Early proper gcds with $N$ are factor exits; the component's
parent input already carries its unit check.
The retained application is $M=\lfloor N^{1/d}\rfloor$,
$U=Y_0$, $P_{\min}=B$ and $P_{\max}=2U$, restricted to
the aligned broad bands. There
$\log M=(2\kappa+o(1))\log U$, with $\kappa=4504$.
The point theorem itself does not impose this relation between
$M$ and $N$.

Use the denominator set

$$
 \mathcal B=\{b\in\mathbb Z:5V/8<b\le21V/32,\ b\text{ odd}\}
$$

and numerator intervals

$$
 I_1=(MV/16,5MV/64],\qquad I_2=(7MV/64,MV/8].
$$

For $j\in\{1,2\}$ and $\lambda\in\{1,2\}$, define

$$
 \mathcal L_{p,j,\lambda}
   =\{l\text{ odd prime}:p\lambda^2l^2\in I_j\}.
$$

These four prime sets are defined before $r$ is selected. Their
integer interval endpoints are acquired by integer square roots and
exact comparisons with the displayed rational endpoints. Thus no
rounding convention changes an open or closed endpoint.

For a prime $l$ in the selected set put $z=\lambda l$ and compute

$$
 b=\text{the least nonnegative residue of }r^{-1}p\lambda^2l^2
                    \pmod Q,\qquad
 a=(rb-p\lambda^2l^2)/Q.
$$

Accept only if $b\in\mathcal B$ and $\gcd(b,p\lambda l)=1$.
Also test $\gcd(z,N)$ before returning a point: a nonunit gcd is
a proper factor, since $N$ is odd composite and $z$ is an odd prime
or twice one. Every returned point therefore has $G=-pz^2$ a unit
modulo $N$. Counting factor exits as successes preserves the
acceptance lower bounds below.
The quotient $a$ is then integral and the actual identity is

$$
                         rb-Qa=pz^2.
$$

The old requirement that $b$ be $B$-rough is deliberately replaced
by this explicit primitivity test. Likewise $z^2$ need not be
$B$-smooth: its square root is already supplied, which is what the
new rational correction uses.

Because $Q,p,l,b$ are odd, $a\equiv r-\lambda\pmod2$.
For rectangle one choose the unique $\lambda\in\{1,2\}$ with
$\lambda\equiv r\pmod2$, and for rectangle two choose the
opposite parity. This gives $a_1$ even and $a_2$ odd.
Both possible choices are covered by the common event proved below.

All successful points are primitive: $b<Q$, and
$\gcd(b,pz^2)=1$ implies $\gcd(a,b)=1$.
They satisfy the top congruence $a\equiv rQ^{-1}b\pmod p$.
The rectangle bounds give

$$
 0<a/b<55/63<11/12,\qquad a<V,\qquad b<V.
$$

For example $t/b\ge2M/21$, where $t=pz^2$,
and $r/Q$ has the original bounds. For a pair from the respective
rectangles,

$$
 \frac{a_1}{b_1}-\frac{a_2}{b_2}>
            \frac{M}{24Q}\ge\frac1{24}.
$$

Its determinant $D=a_1b_2-a_2b_1$ is positive and odd, with
$D\le V^2/2$. This is the same proved rectangle arithmetic;
no random separation test is needed.

## 2. Prime supply and character estimates

Write $(A,A']$ for the real interval defining one $\mathcal L$.
Its endpoint ratio is either $\sqrt{5/4}$ or $\sqrt{8/7}$,
so

$$
 16/15<A'/A<2,\qquad
 A\ge M/(24\sqrt p),\qquad A'\le M/(8\sqrt p)
$$

once $M\ge72$, using $M/9\le V\le M/8$.
We impose the finite guards $A\ge2^{200}$ and $A>P_{\max}$
for the smallest such endpoint, and $P_{\max}<Q$. They hold
eventually in the stated asymptotic range. They are integer
comparisons after squaring, not tests requiring prime enumeration.

The primary [Rosser--Schoenfeld bounds, Theorem 1 and Corollary 1,
page 69](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
give $\pi(x)>x/\log x$ for $x\ge17$ and
$\pi(x)<(x/\log x)(1+3/(2\log x))$ for $x>1$.
For $\log A\ge100$, they imply

$$
 |\mathcal L|=\pi(A')-\pi(A)
 \ge\frac{A}{\log A}
       \left(\frac{320}{303}-\frac{203}{200}\right)
 >\frac{A}{25\log A}.
$$

Here $\log A'\le\log A+1$ and $A'/A>16/15$ were used.
The matching upper bound is $O(A/\log A)$. Consequently

$$
 |\mathcal L|\asymp \frac{M}{\sqrt p\log M},
 \qquad
 |\mathcal L|\ge\frac{M}{600\sqrt p\log M}.
$$

All these primes exceed $P_{\max}$ and are less than $Q/2$.
Uniform integer rejection with an exact polynomial-time primality
test therefore samples a uniform prime in $\mathcal L$ in expected
$O(\log M)$ proposals. The final capped implementation below instead
counts the raw integer proposals, so its work is bounded even at a
bad environment. An unconditional exact test is supplied by
[Agrawal--Kayal--Saxena, Theorem 4.1 and Section 5](https://www.cse.iitk.ac.in/users/manindra/algebra/primality_v6.pdf).

For a nontrivial multiplicative character $\chi$ modulo the prime
$Q$, the odd interval has

$$
                \left|\sum_{b\in\mathcal B}\chi(b)\right|
                   \le C\sqrt Q(1+\log Q).
$$

Indeed, write $b=2j+1$. After multiplication by $2^{-1}$ this
is a cyclic interval, times the unit factor $\chi(2)$.
Expanding its indicator by additive characters and using the
Gauss-sum magnitude $\sqrt Q$ bounds the character sum by

$$
 \frac1{\sqrt Q}\sum_{h=1}^{Q-1}
       \frac1{|\sin(\pi h/Q)|}
 \le \sqrt Q\sum_{h=1}^{(Q-1)/2}\frac1h
 \le\sqrt Q(1+\log Q).
$$

This also proves the needed Pólya--Vinogradov bound directly for
these sets. A primary explicit version for arbitrary intervals is
[Pomerance, Theorem 1](https://math.dartmouth.edu/~carlp/pv.pdf).
There is no estimate of a character sum over $\mathcal L$ here.

## 3. A common good environment for all parents

Fix $Q,p,j,\lambda$, and initially let $r$ be uniform on
$\mathbb F_Q^\times$. Define

$$
 X_r=\#\{l\in\mathcal L:r^{-1}p\lambda^2l^2\in\mathcal B\}.
$$

Let $f(x)$ count the preimages of $x$ under
$l\mapsto p\lambda^2l^2$ on $\mathcal L$, and let
$g=1_{\mathcal B}$. Then $\sum f=|\mathcal L|$ and
$\sum f^2\le2|\mathcal L|$, since a nonzero square has at
most two roots. Multiplicative Fourier orthogonality gives

$$
 \mu=\mathbb E_r X_r
       =\frac{|\mathcal L||\mathcal B|}{Q-1},
 \qquad
 \mathbb E_r|X_r-\mu|^2
  =\frac1{(Q-1)^2}\sum_{\chi\ne1}
                  |\widehat f(\chi)|^2|\widehat g(\chi)|^2.
$$

Parseval and the preceding interval bound therefore imply

$$
                   \mathbb E_r|X_r-\mu|^2
                    \le C|\mathcal L|(1+\log Q)^2.
$$

The exact odd-interval cardinality is acquired by floors.
Retain the tested guard $|\mathcal B|/(Q-1)\ge1/2048$,
which holds for all sufficiently large $M$.
Chebyshev's inequality now bounds the probability of $X_r<\mu/2$
by

$$
 \frac{C(1+\log Q)^2}{|\mathcal L|}
       \le C\frac{\sqrt p\,(\log M)^3}{M}.
$$

The actual source restricts $r$ to $(M/2,3M/4]$.
This contains a fixed positive fraction of the nonzero residues
modulo every allowed $Q$, so conditioning on that interval changes
the bound by only a fixed factor. Summing over both rectangles,
both parity choices and all numerical primes $p\le P_{\max}$ gives

$$
 \Pr_r(\text{some required count fails}\mid Q)
          \le C\frac{P_{\max}^{3/2}(\log M)^3}{M}=o(1).
$$

This estimate is uniform in $Q$. The same common event therefore
holds under its original independent prime draw. In particular it
covers parent labels chosen later, adaptively from public data,
without assuming independent arithmetic outcomes for those labels.
The union is part of the proof; the algorithm never enumerates
the primes up to $P_{\max}$ or the elements of $\mathcal L$.

## 4. Primitivity costs negligible mass

The two remaining odd prime divisors that can obstruct
$\gcd(b,p\lambda l)=1$ are $p$ and $l$. Their losses are
bounded for every fixed $r$, without a new environment event.

If $l\mid b$, write $b=lt$. The interval bounds give
$1\le t\le3\sqrt p$. Dividing the defining congruence by $l$
gives $rt\equiv p\lambda^2l\pmod Q$. Each integer $t$ permits
at most one $l$ in its interval, which is shorter than $Q$.
There are therefore at most $3\sqrt p$ such primes.

If $p\mid b$, write $b=pt$. Then $1\le t\le M/(8p)$ and
$rt\equiv\lambda^2l^2\pmod Q$. Each $t$ permits at most two
$l$ values, so this loss is at most $M/(4p)$.
Odd $b$ already removes the factor 2 when $\lambda=2$.

Relative to $|\mathcal L|$, the two losses sum to at most

$$
             1800\frac{p\log M}{M}
                     +150\frac{\log M}{\sqrt p}=o(1)
$$

uniformly for $P_{\min}<p\le P_{\max}$ in the stated range.
For example, retain the finite uniform guard making
$1800P_{\max}\log M/M+150\log M/\sqrt{P_{\min}}\le1/8192$.
Integer upper bounds on the logarithm and a lower integer square
root of $P_{\min}$ make this an executable sufficient test.
On the common good event at least $|\mathcal L|/8192$ primes
then survive both interval selection and primitivity.

Thus a uniform prime proposal has a fixed positive acceptance
probability. A uniform integer proposal in the defining interval
has acceptance at least $c/\log M$.

## 5. Exact capped algorithm and pair law

For each requested parent and rectangle let $J$ be the number of
integers in the acquired interval $(A,A']\cap\mathbb Z$.
Draw $\lceil\log_2 J\rceil$ uniform bits. An index outside
$\{0,\ldots,J-1\}$ is a rejected raw attempt; otherwise use its
corresponding integer $l$. Apply an exact primality test, compute
$b$ as above, and test the odd interval and both gcd conditions.
Choose $\lambda$ from $r$ and the desired coordinate parity before
starting this rejection sampler. Padding loses at most a factor two
in the successful-proposal probability.
All work in each attempt is polynomial in the binary input.
No factoring of $Q-1$, discrete logarithm, square-root algorithm
modulo $Q$, or large prime table is needed.

Cap the number of raw bit-index attempts, including out-of-range
indices, at $L_{\rm in}^3$, where
$L_{\rm in}$ is the full written input bit length, in particular
at least $\mathrm{bitlength}(N)+\mathrm{bitlength}(M)$.
This gives polynomial work on every
environment, including those outside the common event. On that event
the probability of neither a point nor a factor before timeout is
at most $\exp(-c L_{\rm in}^2)$.
A timeout reports failure; any caller backup
has its own charged cost. Finite guards are tested, and no
good-environment membership oracle is used.

For each fixed $(Q,r,p,j)$, conditional on returning, $l$ is
exactly uniform among the eligible primes with $\gcd(z,N)=1$.
Every such prime has
the same raw proposal mass, including under the fixed count cap.
The map from $l$ to the point is injective, since the point's
positive numerator determines $\lambda l$. The returned point
law is consequently exactly uniform on this new eligible set.
This is not the old smooth--rough point law.

For supplied distinct parents $p_1,p_2$, acquire the two points
independently in the two rectangles, keeping the environment fixed.
The returned pair has their product law, conditional on both
completed searches. The source does not claim a uniform environment
marginal after successful completion.

Write $G_i=Qa_i-rb_i=-p_i z_i^2$. Since the odd prime factor $l_i$
of $z_i$ exceeds $P_{\max}$, neither other parent divides $z_i$.
Together with the primitive gcd tests,

$$
                         QD=G_1b_2-G_2b_1
$$

implies $\gcd(D,p_1p_2)=1$. Thus the positive odd determinant
has the same top-admission property as in the earlier distinct-parent
construction.

## 6. The retained coefficient application needs no larger windows

For this section specialize to the retained
$M=\lfloor N^{1/d}\rfloor$ and odd $d\ge3$. Keep the executed windows

$$
 E=2^{d^2m_b},\quad W=M^2V_0^2E^4,\quad
 H=2^{d+20}d^{10}WE^4,
$$

where $V_0=Y_0^6$ remains the old parameter in this formula.
The actual degree choice has $d^3m_b\ge n$, so $M\le E$.
Consequently $W\ge M^6$ and $H\ge2^{d+20}d^{10}M^{10}$.
The new point sizes give

$$
 |G_1G_2|\le(MV/8)^2\le M^4/4096,\qquad
 b_1b_2\le V^2\le M^2/64.
$$

They therefore satisfy the multiplier-period and padding size
guards of the [two-point coefficient sampler](planted-two-smooth-values.md),
without enlarging $W$ or $H$. The remaining finite guards, including
$K<N$, are still checked.

The normalized offset estimates use the ratio bounds
$0<a_i/b_i\le11/12$, $|G_i|\ge MV/16$ and $b_i>V/2$;
their proofs are independent of the previous choice $V=Y_0^6$.
In particular the same estimate
$|F_0(P_i)|+4W|\widehat F(P_i)|
 \le H|G_i|b_i^{d-1}/E^4$
holds. One can also test this exact sufficient guard directly.

Choose the already reviewed singleton targets

$$
                          F(P_1)=F(P_2)=D^2.
$$

They are odd multiples of $D$, so the full evaluation-lattice
compatibility applies. Since $D^2\le V^4/4$, $d\ge3$ and
$M>4V$, the central cap satisfies

$$
 \frac{H|G_i|b_i^{d-1}}{2048}
   \ge\frac{HMV^d}{2^{d+14}}
   \ge64MV^d>256V^4>D^2.
$$

Hence the exact coefficient sampler retains its fixed acceptance
$p_{\rm acc}=67584^{-128}/4$ and polynomial expanded-input work.
Test $\gcd(z_i,N)$, $\gcd(b_i,N)$ and $\gcd(D,N)$ first.
Their positive representatives are smaller than $N$; any nonunit
gives a proper factor. On the continuing branch the modular leading
and derivative increments $2Qb_1b_2$ and $2G_1G_2/Q$ are units.
Retain the actual primitive/leading/derivative gates and raw rejection
bounds of the [distinct-top source](planted-top-square-unit-source.md).
Under its tested content and $2/K$ guards they leave acceptance
at least $p_{\rm acc}/2$ for a field or factor.
All rejected coefficient work is paid and the pair is kept fixed.

The new field law is the original coefficient law conditioned on
these two singleton values and the actual admission gates.
Primitivity and the retained irreducible reduction modulo two give
the intended field. The point law and the conditioning are new:
none of the old shared-pool success theorems is inherited.
An arbitrary independent choice of $M$ still has the point theorem
above, but requires its own acquired field polynomial, coefficient
windows and legal modular map before this field conclusion is used.

## 7. No rational parity columns for the positive paired rows

The common-value theorem acquires the global unit

$$
 \eta=\frac{a_1-b_1\alpha}{a_2-b_2\alpha},
 \qquad \psi(\eta)=\frac{G_1}{G_2}
       =\frac{p_1z_1^2}{p_2z_2^2},
 \qquad \mathrm{Norm}(\eta)=1.
$$

For occurrence signs $c_1,c_2\in\{1,-1\}$ and
$e=(c_1+c_2)/2$, the actual correction is

$$
 p_1^{c_1}p_2^{c_2}
       =t_{\rm pair}^2\psi(\eta)^{c_1},\qquad
 t_{\rm pair}=p_2^e(z_2/z_1)^{c_1}
       =\frac{(-G_2)^e}{z_1^{c_1}z_2^{c_2}}.
$$

Every factor is public and a verified unit modulo $N$.
Thus no rational factorization or parity relation is required for
the cofactor. Multiply the corrections over the actual pairs in
a row and transform its released square and saved root by
$R_i\mapsto R_i/t_i^2$, $h_i\mapsto h_i/t_i$.
This is an exact bijection on the complete conditional root fiber.
It does not manufacture independence when an old private root
is reused.

For rows from the counted positive-coordinate shapes, the original
coordinate sign is positive. Their corrected rows lie entirely in
the product of the acquired norm-one global-unit groups. At the
retained odd degrees these groups are torsion free, with total free
rank at most

$$
                         R=\sum_j(r_{1,j}+r_{2,j}-1).
$$

More than $R$ rows carrying independent saved-root fibers in this actual system
therefore force an exact relation with an odd coefficient. For
arbitrary signed coordinates retain the one rational sign column
and the sufficient threshold $R+1$ instead. Pairing within each
coordinate is available for the counted even-occurrence shapes.
Actual atom, row and correction acquisition remains charged.

This is a polynomial point source for supplied public parents,
on a common environment event of probability $1-o(1)$ in the
stated parameter range, and a polynomial two-atom source in the
retained coefficient application.
It is not a polynomial sampler for the private factored coordinate
shapes themselves. A fresh field for each pair need not give any
relation surplus; shared-field compatibility and the cost of its
larger target family remain separate. No improved complete
factoring recurrence follows from this source alone.
