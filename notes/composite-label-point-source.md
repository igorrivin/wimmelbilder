# Three point classes with two-prime labels

The [square-cofactor point source](square-rational-cofactor-point-source.md)
extends to a label that is the product of at most two known primes,
including a repeated prime. The required change is to include the
label's prime divisors in the denominator set before taking the
character second moment. Their deletion afterward would give an
insufficient bound at the enlarged label size.

Three separated numerator intervals and all three nonzero parity
classes then acquire three primitive points with pairwise odd
determinants. At setup scale $M=N^2$, this source has polynomial
expected work for the three shared-anchor labels associated with two
complete prime-coordinate seeds. It does not construct a common
field or solve a three-value coefficient interpolation problem.
The final corollary applies the same three point classes to the larger
prime coordinates of a simultaneous three-dimensional seed source.

## 1. Labels, rectangles and exact point proposals

Let $N$ be odd and composite, and set

$$
 H=\lfloor\sqrt N/4\rfloor,\qquad M=N^2,\qquad
 V=\lfloor M/8\rfloor.
$$

The asymptotic statements below hold for all sufficiently large $N$;
every finite guard is explicit or can be tested with integer upper
bounds on logarithms. Smaller inputs may use a separately charged
fixed-range fallback. Supply a label $A$ with its complete list of
at most two prime factors, each in $(H/2,H]$ and a verified unit
modulo $N$. Repeated factors are allowed. The empty product $A=1$
may also be admitted. In every case $1\le A\le H^2$ once $H\ge2$.
Write $\mathcal P(A)$ for its set of distinct prime divisors.

Acquire a known prime $Q\in(3M/4,M]$ and draw an independent uniform
integer $r\in(M/2,3M/4]$. Exact primality testing and integer
rejection give polynomial expected work to acquire $Q$; its prime
interval population follows from the same elementary prime-counting
bounds used below. For these parameters $Q>N$ and $A<Q$, so both
are units in the needed residue rings. Put $G(X,Y)=QX-rY$.

Use the common denominator interval

$$
                 5V/8<b\le21V/32.
$$

For an assigned parity $\epsilon\in\{0,1\}$ define the actual set

$$
 \mathcal B_{A,\epsilon}
  =\{b:5V/8<b\le21V/32,\ b\equiv\epsilon\pmod2,
                                      \gcd(b,A)=1\}.
$$

The three numerator intervals are

$$
 I_0=(8MV/128,9MV/128],\quad
 I_1=(11MV/128,12MV/128],\quad
 I_2=(15MV/128,16MV/128].
$$

Before drawing $r$, the prime-root sets for each interval and
$\lambda\in\{1,2\}$ are defined by

$$
 \mathcal L_{A,j,\lambda}
     =\{l\text{ odd prime}:A\lambda^2l^2\in I_j\}.
$$

The program acquires their integer interval endpoints by exact square
comparisons; it does not enumerate these sets. Given a candidate $l$,
put $z=\lambda l$ and compute

$$
 b=\text{the least residue of }r^{-1}A\lambda^2l^2\pmod Q,
 \qquad a=(rb-A\lambda^2l^2)/Q.
$$

For point classes $j=0,1$ use odd $b$. Choose $\lambda\equiv r$
modulo two for class zero and $\lambda\not\equiv r$ for class one.
For class two use even $b$ and $\lambda=1$. Thus the required
classes $(a,b)\bmod2$ are respectively

$$
                           (0,1),\quad(1,1),\quad(1,0).
$$

Accept exactly when $b\in\mathcal B_{A,\epsilon_j}$ and
$l\nmid b$. The factor 2 causes no remaining obstruction:
$b$ is odd when $\lambda=2$, and $\lambda=1$ in the even-denominator
class. Hence $\gcd(b,A\lambda l)=1$. Since $b<Q$ and

$$
                         rb-Qa=A z^2,
$$

the actual point is primitive. Its acquired value is $G(P)=-Az^2$.
Testing $\gcd(z,N)$ supplies either a proper factor or a verified
unit. A nonunit gcd is proper because $z$ is an odd prime or twice
one and $N$ is odd composite. In this particular $M=N^2$ application,
the prime-root lower bound below already makes $l>N$ for $N>36$,
so all returned values are units modulo $N$.

## 2. Geometry and all three odd determinants

All three numerator intervals lie between $MV/16$ and $MV/8$.
The original rectangle inequalities therefore give

$$
                  0<a/b<55/63<11/12,
                  \qquad 0<a,b<V.
$$

Let $t=Az^2=rb-Qa$. In the three classes the possible intervals
for $t/b$ lie respectively in

$$
 M(2/21,9/80],\qquad
 M(11/84,3/20],\qquad
 M(5/28,1/5].
$$

The successive gaps are at least $31M/1680$ and $M/35$, both
larger than $M/64$. Thus every returned triple satisfies

$$
 \frac{a_0}{b_0}>\frac{a_1}{b_1}>\frac{a_2}{b_2},\qquad
 \left|\frac{a_i}{b_i}-\frac{a_j}{b_j}\right|>\frac1{64}
                                      \quad(i\ne j),
$$

using $M/Q\ge1$. Every ordered determinant
$D_{ij}=a_i b_j-a_j b_i$ with $i<j$ is positive. The three
nonzero parity classes are pairwise independent over $\mathbb F_2$,
so all three determinants are odd. This is a deterministic property
of every accepted triple, not a further rejection event.

No assertion $\gcd(D_{ij},A_iA_j)=1$ is made. In fact, a prime
dividing both labels divides $D_{ij}$ by the literal identity
$QD_{ij}=G_i b_j-G_j b_i$. Nor is a determinant-unit condition
modulo $N$ imposed or assigned an unproved probability.

## 3. Prime-root populations and denominator characters

Write $(L,L']$ for one real interval defining $\mathcal L$.
Its endpoint ratio is one of $\sqrt{9/8}$, $\sqrt{12/11}$ and
$\sqrt{16/15}$, each strictly between $33/32$ and 2. The same
size comparisons as before give, for $M\ge72$,

$$
       L\ge\frac{M}{24\sqrt A},\qquad
       L'\le\frac{M}{8\sqrt A}<Q/2.
$$

Retain the finite guards $L\ge2^{200}$ and $L>H^2$ for the
smallest endpoint. They hold eventually at $M=N^2$.
The [Rosser--Schoenfeld bounds, Theorem 1 and Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
used in the earlier source imply, when $\log L\ge100$,

$$
 |\mathcal L|
   >\frac{L}{\log L}
          \left(\frac{825}{808}-\frac{203}{200}\right)
   >\frac{L}{200\log L}
   \ge\frac{M}{4800\sqrt A\log M}.
$$

Here $\log L'\le\log L+1$ and $L'/L>33/32$ suffice.
Every such prime exceeds every permitted label and lies below $Q/2$.
Primality is tested by the same unconditional polynomial-time
algorithm as in the earlier source.

The denominator set already incorporates the label's prime divisors.
If $s_A=\prod_{p\in\mathcal P(A)}p$, inclusion--exclusion gives

$$
 \sum_{b\in\mathcal B_{A,\epsilon}}\chi(b)
  =\sum_{d\mid s_A}\mu(d)
     \sum_{\substack{5V/8<b\le21V/32\\
                b\equiv\epsilon\ (\mathrm{mod}\ 2),\ d\mid b}}
             \chi(b).
$$

There are at most four summands. Each inner set is an arithmetic
progression of step $2d$, where $d<Q$ is odd. Writing $b=d(2j+\epsilon)$
reduces its character sum to a character times a cyclic interval.
The elementary Gauss-sum argument from the
[original point proof](square-rational-cofactor-point-source.md)
therefore gives, for every nonprincipal character modulo $Q$,

$$
 \left|\sum_{b\in\mathcal B_{A,\epsilon}}\chi(b)\right|
                      \le4\sqrt Q(1+\log Q).
$$

This step uses no character estimate over primes. Repeated factors
of $A$ appear only once in $s_A$ and do not change the proof.

The cardinality of either parity interval is at least $V/64-1$.
For each odd prime $p$, its divisible subinterval contains at most
$V/(64p)+1$ points. For $H/2\ge5$ and $V\ge1920$ this proves

$$
 |\mathcal B_{A,\epsilon}|
   \ge\frac{V}{64}\left(1-\sum_{p\in\mathcal P(A)}\frac1p\right)-3
   \ge\frac{V}{128},\qquad
 \frac{|\mathcal B_{A,\epsilon}|}{Q-1}\ge\frac1{4096}.
$$

The last comparison uses $V\ge M/9$ and $Q\le M$.
These are uniform lower bounds for every permitted label, not
population estimates that require their enumeration.

## 4. A common environment and the remaining primitive loss

Fix $Q,A,j,\lambda$ and the assigned denominator parity. For
uniform $r\in\mathbb F_Q^\times$, let $X_r$ count the primes
$l\in\mathcal L$ whose computed denominator lies in
$\mathcal B_{A,\epsilon}$. The map $l\mapsto A\lambda^2l^2$
has multiplicity at most two. The same multiplicative convolution
and Parseval identity as in the prime-label proof give

$$
 \mu=\frac{|\mathcal L||\mathcal B_{A,\epsilon}|}{Q-1},\qquad
 \mathbb E|X_r-\mu|^2\le64|\mathcal L|(1+\log Q)^2.
$$

Chebyshev therefore gives

$$
 \Pr(X_r<\mu/2)
       \le C\frac{\sqrt A(\log M)^3}{M}.
$$

Restricting $r$ to its actual interval changes this by at most
a constant factor. Union over the six interval/multiplier choices
and all permitted numerical labels $A\le H^2$ yields the common
event

$$
 \Pr(\text{some required count fails}\mid Q)
        \le C\frac{H^3(\log M)^3}{M}
        =O\bigl(N^{-1/2}(\log N)^3\bigr)=o(1).
$$

The bound is uniform in $Q$. The numerical-label union is part
of the proof only. It covers labels chosen adaptively from the
public transcript and includes repeated-prime labels.

On this event $X_r\ge|\mathcal L|/8192$. Only $l\mid b$
can still obstruct primitivity. Write $b=lj$. The interval bounds
give $1\le j\le3\sqrt A$, and cancellation modulo $Q$ yields

$$
                         rj\equiv A\lambda^2l\pmod Q.
$$

Each integer $j$ permits at most one $l$ in the acquired interval,
which is shorter than $Q$. Thus at most $3\sqrt A$ primes are lost.
Relative to $|\mathcal L|$ this is at most

$$
                  14400\frac{A\log M}{M}
           \le14400\frac{H^2\log M}{M}=O(\log N/N).
$$

Retain the executable sufficient guard making the last bound at
most $1/16384$. At least $|\mathcal L|/16384$ candidates then
yield primitive points or a proper factor, on the common event.
There is no additional deletion estimate for primes dividing $A$:
those were incorporated into the denominator set before Parseval.

## 5. Exact capped laws and complete work

For each requested label and point class, draw fixed-length uniform
bit strings indexing a power-of-two interval covering all integers
in $(L,L']$. Reject indices outside the actual interval as raw
failures. Test primality, form $a,b$, and apply exactly the gates
above. Every eligible prime has equal raw mass. Padding costs at
most a factor two, so the probability of a point or factor per
raw attempt is at least $c/\log M$ on the common environment.

Cap each search at $L_{\rm in}^3$ raw attempts, where $L_{\rm in}$
is the full input bit length and includes the bit lengths of $N$
and $M$. Each raw attempt has polynomial bit work, including the
primality test and the gcds. Thus a capped search has polynomial
work even at a bad environment. On a good environment its timeout
probability is at most $\exp(-cL_{\rm in}^2)$.

For fixed $(Q,r,A,j)$, conditional on returning a point, its prime
$l$ is exactly uniform on the accepted set. The map $l\mapsto P$
is injective because the positive value $rb-Qa=A\lambda^2l^2$
recovers $l$. This law remains exact under the fixed count cap and
when factor exits preempt a later point return.

For three supplied labels acquire the points with independent
coins, keeping the environment fixed. Conditional on all three
searches returning points, the law is the product of their three
uniform eligible-point laws. All the geometric and parity properties
already hold on that product support; no whole-triple selection
based on an additional determinant predicate is used.

If a search times out, redraw the whole environment and triple,
keeping the supplied labels. The common-event probability tends
to one uniformly over those labels, and each good environment
completes all three searches with probability tending to one.
Hence complete epochs have success probability bounded below by
a positive constant for all sufficiently large inputs. Including
prime-environment acquisition, failed searches and environment
restarts, this gives polynomial expected work to return the triple
or a proper factor. The environment marginal after completion need
not be uniform. The preceding product-law statement is conditional
on its actual fixed public value.

## 6. Two complete seeds and a shared anchor

Acquire two independent rows from the
[prime-coordinate private source](prime-coordinate-private-source.md):

$$
 R_1=u_1/v_1=h_1^2,\qquad R_2=u_2/v_2=h_2^2\pmod N.
$$

Set

$$
                    A_0=v_1v_2,\qquad
                    A_1=u_1v_2,\qquad A_2=u_2v_1.
$$

These are exactly permitted labels, including any coincidences or
repeated prime factors. Apply the three-point source to obtain
$G_i=-A_i z_i^2$. Then the literal public ratios satisfy

$$
       G_1/G_0=R_1(z_1/z_0)^2,\qquad
       G_2/G_0=R_2(z_2/z_0)^2\pmod N.
$$

All denominators here are verified units. The corrected private
roots are $h_1z_1/z_0$ and $h_2z_2/z_0$. Conditional on the entire
public construction transcript, they remain independent and uniform
on their complete four-element fibers. A shared public correction
factor does not change that product law. All sampling and rejection
decisions use only the released seed images and fresh public coins.

The two seed proposals have polynomial expected cost, and the
three-point cost is uniformly polynomial for their supplied labels.
Thus this is a polynomial expected-work source for the complete
two-seed point interface, without coordinate factorization or a
new private square root. It does not assert that the three points
admit a required common value in one cubic form, that such a form
has an acquired suitable signature, or that the resulting unit
rows lie in an acquired common field. Those are separate algebraic
and source-acquisition requirements. No complete factoring bound
or new Lean probability/complexity claim is made here.

## 7. The larger simultaneous prime-anchor scale

The same proof also acquires three points for three prime labels at
the scale

$$
 n=\mathrm{bitlength}(N),\qquad
 H_3=\left\lfloor\sqrt[3]{\left\lfloor
             \frac{N^2}{2^{27}n^2}\right\rfloor}\right\rfloor,
 \qquad M=N^2.
$$

Supply verified unit primes $v,u_1,u_2\in(H_3/2,H_3]$, with
the simultaneous public seed incidence
$R_i=u_i/v\pmod N$. These labels are used directly:

$$
                        A_0=v,\qquad A_1=u_1,\qquad A_2=u_2.
$$

This application does not form two-prime products. It uses exactly
the point intervals, parity rules, padding, gcd checks and geometric
proof above. The denominator inclusion--exclusion now has only two
terms, so all the stated population and variance bounds remain valid.
The finite endpoint guards use $L>H_3$ and $L\ge2^{200}$; their
smallest lower bound is $M/(24\sqrt{H_3})$. These guards and
$H_3/2\ge5$ hold for all sufficiently large inputs.

Only prime labels $A\le H_3$ need enter the common-event union.
Bounding their number by $H_3$ gives

$$
 \Pr(\text{some required count fails}\mid Q)
   \le C\frac{H_3^{3/2}(\log M)^3}{M}
   =O\left(\frac{(\log N)^3}{Nn}\right)=o(1).
$$

The remaining $l\mid b$ loss is uniformly at most

$$
            14400\frac{H_3\log M}{M}
           =O\left(\frac{\log N}{N^{4/3}n^{2/3}}\right)=o(1)
$$

relative to its prime-root population. In particular the same
$1/16384$ finite guard eventually holds. The prime roots exceed
$N$ eventually, so they are units modulo $N$. The complete capped
three-point search and whole-environment retries therefore retain
polynomial expected work, uniformly over the three supplied labels.
Every returned triple again has the three nonzero parity classes,
pairwise odd determinants, and slope gaps greater than $1/64$.

For its acquired values $G_i=-A_i z_i^2$, the direct-anchor identity
is still

$$
                    G_i/G_0=R_i(z_i/z_0)^2,
                    \qquad i=1,2.
$$

The [simultaneous prime-anchor source](shared-prime-coordinate-source.md)
acquires these three primes and two private roots in polynomial
expected work. Its public seed images may be correlated; conditional
on the complete public transcript its private fibers are independently
uniform $4\times4$. They pass through this public point construction
unchanged, with corrected roots $h_i z_i/z_0$. The uniform conditional
point-cost bound makes the complete seed-and-point interface polynomial
in expected work as well.

This corollary proves the point acquisition and its law, using the
separate seed-source theorem for acquisition of the prime coordinates
and private fibers. It makes no common-cubic compatibility or signature
assertion. The earlier two-prime-label construction
remains a separate valid interface when the input instead consists
of two independently acquired prime-coordinate pairs.
