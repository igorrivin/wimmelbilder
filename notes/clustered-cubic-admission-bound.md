# Admission bound for the calibrated clustered cubic

The actual [prime-calibrated cubic source](clustered-cubic-unramified-source.md)
below has a small probability
of acquiring a nonzero global-square kernel. At its selected prime
scale the probability is at most $\mathrm{poly}(n)N^{-1/3}$. Allowing
any larger prime interval of polynomial bit length gives the uniform
bound $N^{-1/4+o(1)}$. Sections 1--5 bound this source's kernel
admission without assuming balanced factors. Section 6 separately
counts the earlier factor exits and obtains an expected-work lower
bound for repetition of this particular procedure on balanced inputs.
Neither statement bounds other correlated coefficient laws.

## 1. The actual conditional proposal law

Fix $N=pq$ with distinct odd primes and put
$n=\mathrm{bitlength}(N)$. Fix an admitted public environment before
choosing either coefficient. Its three distinct integer nodes are

$$
 \delta_0=0,\qquad 0\lt\delta_1,\delta_2\le H,
 \qquad L(X)=\prod_{i=0}^2(X-\delta_i),
$$

and it supplies a residue $g$ with $L(g)$ a unit modulo $N$. The
auxiliary prime $\ell$ and $H$ are polynomial in $n$. The source
chooses $b$ uniformly among the primes in $(B,2B)$, where

$$
 A=2\ell N,\qquad B\ge4\ell N(H+1)^3.
$$

Here $A$ is only a coefficient bound. Let $a_{\rm odd}(b)$ be the
unique odd integer in $[1,2N)$ satisfying
$a_{\rm odd}(b)L(g)=-b^2\pmod N$. Draw $j$ uniformly from
$\{0,\ldots,\ell-1\}$ and set

$$
 a=a_{\rm odd}(b)+2Nj,
 \qquad f(X)=aL(X)+b^2.
$$

Thus $a$ is odd, $0\lt a\lt A\lt b$, and $f(g)=0\pmod N$. The source's
auxiliary irreducibility count admits at least one quarter of the
$j$ choices for every fixed $b$. The resulting cubic is irreducible
over $\mathbb Q$. Write $\Pi_B$ for the number of primes in $(B,2B)$.
Whether the implementation retries $j$ with $b$ fixed or restarts
both proposals, every completed pair $(a,b)$ has probability at most

$$
                         \frac{4}{\ell\Pi_B}.
$$

For fixed-$b$ retries this follows from uniformity on at least
$\ell/4$ admissible lifts. For whole-pair retries it follows by
dividing the flat proposal mass by an acceptance probability at least
$1/4$. All bounds below hold for each fixed admitted environment;
the environment is not selected after seeing $b$.

The ordinary source proof supplies this irreducibility count and its
paid prime sampler. The proof here uses their actual point-mass
bound, not a uniformity assertion after an arbitrary additional
selection. The derivative-unit gate used for modular readout depends
only on this fixed environment: since $a$ is a unit modulo $N$,
$f'(g)$ is a unit exactly when $L'(g)$ is. It is not needed in the
upper counting argument.

## 2. An exact integral quartic for each square parity

Let $\alpha$ be a root of $f$, put $\theta=a\alpha$ and
$r_i=a\delta_i$. Then $\theta$ has the monic irreducible polynomial

$$
 G(T)=\prod_{i=0}^2(T-r_i)+(ab)^2.
$$

The three elements $\xi_i=r_i-\theta$ satisfy
$\xi_0\xi_1\xi_2=(ab)^2$. The two original ratios
$(\alpha-\delta_1)/\alpha$ and $(\alpha-\delta_2)/\alpha$
have the classes of $\xi_0\xi_1$ and $\xi_0\xi_2$, respectively:
multiplying a ratio by the square $a^2\alpha^2$ gives that product.
Consequently their
binary square kernel is nonzero exactly when at least one of the
three $\xi_i$ is a square in $\mathbb Q(\theta)$.

For a fixed $i$, let $j,k$ be the other indices and define

$$
 c_i=3\delta_i-(\delta_0+\delta_1+\delta_2),\quad
 e_i=|\delta_j-\delta_k|,\quad
 D_i=(\delta_i-\delta_j)(\delta_i-\delta_k).
$$

Here $|c_i|\le2H$, $1\le e_i\le H$, and
$c_i^2-4D_i=e_i^2$. The exact criterion is the existence of an
integer $s$ satisfying

$$
 s^4-2ac_i s^2-8ab s+a^2e_i^2=0.                 \qquad (1)
$$

Indeed, if $\beta^2=\xi_i$, then $\beta$ is integral. Choose its
sign so that its norm is $-ab$, and write $t$ and $z$ for its first
and second elementary symmetric coefficients. Comparing the
coefficients of the squares of its conjugates gives
$t^2-2z=ac_i$ and $z^2+2ab t=a^2D_i$.
Taking $s=-t$ proves (1), with $s,z$ integers.

Conversely, a rational root of the monic polynomial (1) is integral.
Set $z=(s^2-ac_i)/2$. Equation (1) implies that $z$ is integral and
$z^2-a^2D_i=2ab s$. The literal identity

$$
 G(r_i+X)-(sX-ab)^2=X(X-z)^2
$$

then gives the square root
$(s(\theta-r_i)-ab)/(\theta-r_i-z)$ of $\xi_i$.
The denominator is nonzero because $\theta$ has degree three.
This is also the tangent-line criterion for halving the marked
point $(r_i,ab)$ on $Y^2=G(X)$. The argument needs no elliptic-curve
order computation. Since $a e_i\ne0$, every root $s$ of (1) is
nonzero.

## 3. An acquired cube decomposition

First, every root of (1) satisfies

$$
                            |s|^3\le16ab.       \qquad (2)
$$

Writing $w=|s|$, (1) gives
$w^4\le2a|c_i|w^2+8ab w$. If
$w\ge2\sqrt{a|c_i|}$, absorb the quadratic term into $w^4/2$.
Otherwise $w^3\lt8(a|c_i|)^{3/2}\le16ab$.
The last inequality uses $b^2\ge a|c_i|^3/4$, which follows from
$b>2a(H+1)^3$ and $|c_i|\le2H$.

The next step does not require factoring $a$. Compute
$h=\gcd(a,|s|)$ and write $a=hv$, $s=hw$, with
$\gcd(v,w)=1$. Dividing (1) by $h^2$ gives

$$
 h^2w^4=vD,\qquad D=2hc_iw^2+8bw-ve_i^2.
$$

Thus $v\mid h^2$. Every prime dividing $v$ is odd, divides $h$,
and divides neither $b$ nor $w$, because $b$ is prime and $b>a$.
Modulo that prime, $D\equiv8bw\ne0$. Hence $\gcd(v,D)=1$.
As $vD=h^2w^4$ is a positive square, $v$ itself is a square.
Acquire its exact integer square root $r$; then $r\mid h$.
For the positive integer $u=h/r$ this proves

$$
                a=ur^3,\qquad ur\mid s,
                \qquad u^2\le16b.              \qquad (3)
$$

The final inequality follows by cubing $ur\le|s|$ and using (2).
All the displayed witnesses are obtained by gcd, exact division and
integer square root, in polynomial bit work when a root $s$ is
supplied. The proof's reference to primes justifies coprimality; it
does not introduce a prime-factorization operation.

For any $b\lt2B$, (3) restricts the number of possible positive
coefficients $a\lt A$ to at most

$$
 \sum_{1\le u\le\sqrt{32B}}(A/u)^{1/3}
       \le U:=\frac32(32AB)^{1/3}.             \qquad (4)
$$

The inequality uses
$\sum_{u=1}^{\lfloor x\rfloor}u^{-1/3}\le\int_0^x t^{-1/3}dt$.
Repeated representations of the same $a$ only enlarge this upper
bound. It applies separately to each marked point.

## 4. The selected source's admission probability

For each fixed $a$, the actual calibration
$b^2=-aL(g)\pmod N$ has at most four residue solutions modulo $N$.
This follows directly over each of the two prime fields and CRT;
balanced primes are unnecessary. Therefore at most
$4(B/N+1)$ integers in $(B,2B)$ can accompany that $a$.
Counting all integers only enlarges the count of primes.

Let $\tau$ be the probability, under the completed coefficient law
of Section 1, that the two-row square kernel is nonzero. Union over
the three marked points, followed by (4) and the point-mass bound,
gives the explicit estimate

$$
 \boxed{\displaystyle
       \tau\le\frac{48U(B/N+1)}{\ell\Pi_B},\qquad
       U=\frac32(32AB)^{1/3}.}                 \qquad (5)
$$

The [Rosser--Schoenfeld prime bounds, Theorem 1 and Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
give $\Pi_B\gg B/\log B$ in this guarded range. For the actual
choice $B=4\ell N(H+1)^3$, (5) becomes

$$
       \tau\ll\frac{(H+1)\log B}{(\ell N)^{1/3}}
                =\mathrm{poly}(n)N^{-1/3}.     \qquad (6)
$$

This bound is uniform in every admitted environment, including its
seed images. Averaging over their actual law preserves it. No
conditioning on a small-work event or on private root signs occurs.

## 5. Enlarging the prime interval does not remove the bound

Equation (1) also implies $s\mid a^2e_i^2$. For fixed $a$ and $i$,
each nonzero signed divisor determines at most one $b$. Put

$$
 D(A,H)=\max_{1\le a\le A,\ 1\le e\le H}
                       \mathrm d(a^2e^2),
$$

where $\mathrm d$ is the positive-divisor count. Counting all three
indices and both signs gives at most $6A D(A,H)$ pairs, and hence

$$
              \tau\le\frac{24A D(A,H)}{\ell\Pi_B}. \qquad (7)
$$

This is a count, not an instruction to enumerate divisors. For
every fixed $\varepsilon>0$ the elementary bound
$\mathrm d(m)\le C_\varepsilon m^\varepsilon$ follows by treating
the finitely many primes below $2^{1/\varepsilon}$ separately and
using $e+1\le2^e\le p^{\varepsilon e}$ for every other prime.
Consequently $D(A,H)=N^{o(1)}$ when $A=2\ell N$ and
$\ell,H=\mathrm{poly}(n)$.

For any $B$ above the stated guard, (5) and (7) give

$$
 \tau\ll\min\left\{
  \frac{A^{1/3}B^{1/3}\log B}{\ell N},
  \frac{A D(A,H)\log B}{\ell B}\right\}.
$$

Taking the geometric mean with weights $3/4$ and $1/4$ yields

$$
 \tau\ll
 \frac{A^{1/2}D(A,H)^{1/4}\log B}{\ell N^{3/4}}
       =N^{-1/4+o(1)}                           \qquad (8)
$$

whenever $\log B=\mathrm{poly}(n)$. Thus raising the prime scale
cannot supply an inverse-polynomial admission rate for this law.

The bounds in Sections 1--5 do not say that halves never occur. They concern this
actual calibrated distribution, not every integer cubic with large
prime constant parameter. They also do not bound proper-factor
exits during the seed, point or environment preparation. The source's
complete private fibers remain valid; its public square comparisons
still have their stated conditional factor probabilities once a
nonzero kernel is acquired. Neither that conditional readout nor
these admission bounds alone establish a lower bound on complete
factoring work. A different joint source or a different use of the
same curve is not excluded.

## 6. The earlier factor exits in the literal procedure

For completeness, those exits can also be counted for the stated
procedure. This section concerns its exact gcd tests and fresh
repetition; it allows no additional factor-search routine.
Assume the continuing range of the cluster source, so $p,q>H>3$.

Fix its two offsets. Its uniform private parameter $t\bmod N$ has
denominator
$D_t=\delta_1t^2-\delta_2$ and numerator
$A_t=\delta_1t^2-2\delta_1t+\delta_2$ for the first retained root.
The two conic gcd tests involve $D_t$ and $h_1^2-1$. On the unit
denominator branch, the latter has numerator

$$
 A_t^2-D_t^2
   =4\delta_1t(t-1)(\delta_2-\delta_1t).
$$

These are nonzero polynomials of degrees two and three over each
unknown prime field. For the derivative test write

$$
 T_t=4t(t-1)(\delta_2-\delta_1t),\qquad
 v=D_t^2/T_t.
$$

The numerator of $L'(-v)$ is

$$
 3D_t^4+2(\delta_1+\delta_2)D_t^2T_t
                 +\delta_1\delta_2 T_t^2.
$$

It has degree eight and leading coefficient $3\delta_1^4$,
nonzero at both primes. Dropping every other acceptance test only
increases the probability of a proper gcd. Thus a raw proposal
has such a factor exit with probability at most

$$
                13(1/p+1/q).
$$

The source proof supplies raw *terminal source-or-factor* probability
at least $1/(98304n^3)$ after the whole-modulus derivative failures
are removed. This is a terminal probability, not a lower bound for
pure field output. Summing over retries therefore bounds the chance
of a factor during the conic and derivative acquisition by

$$
              1277952\,n^3(1/p+1/q).
$$

Now restrict to sufficiently large balanced inputs
$p,q\ge c\sqrt N$, for a fixed $c>0$. Trial division through $H$
and the polynomial-size auxiliary-prime gcd cannot find these
factors. The chosen $b>N$ is prime; the calibrated $a$, the
specialization denominators and the derivative are units modulo
$N$. The exact field tests perform no separate search for factors.
The later root comparisons occur only upon a nonzero kernel. Let
$\tau_{\mathrm{ep}}$ be the probability that a full epoch reaches
such a kernel: this averages the conditional $\tau$ from Section 4
over the returned environments, weighted by the probability of
surviving the earlier gates. The uniform bounds (6) and (8) apply
to $\tau_{\mathrm{ep}}$ unchanged. Consequently one complete epoch
has factor probability at most

$$
                 \tau_{\mathrm{ep}}+1277952\,n^3(1/p+1/q).
$$

At the selected scale, independent fresh repetition of this literal
epoch therefore requires at least
$N^{1/3}/\mathrm{poly}(n)$ expected trials and work. At any allowed
polynomial-bit prime scale the corresponding bound is
$N^{1/4-o(1)}$. If its success probability vanishes, the repeated
work is infinite and the lower bounds still hold.

These are lower bounds for this reference procedure, including its
listed early gcd exits. They are not lower bounds for semiprime
factoring in general. In particular, changing the coefficient source
to impose the acquired cube shape changes the law counted here.
