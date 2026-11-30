# Four acquired prime-anchor points and their remaining admission test

Four supplied odd unit-prime labels at most $N$ admit four primitive
points in one public linear environment in polynomial expected bit
work. Three of the points cover the three nonzero projective classes
modulo two; all four slopes are separated. The point law, conditional
on the returned environment, is the product of four explicit uniform
eligible-point laws. It preserves three complete private seed fibers.

This closes the point-acquisition input of the
[three-seed cubic interface](three-seed-cubic-interface.md). It does
not give frequent integral cubic interpolation. In fact, Section 7
proves that this particular independent four-point law passes that
interface with probability at most $\mathrm{poly}(\log N)/N$.
Thus the paid point source and the still-needed correlated admission
source are distinct statements.

## 1. Fixed labels, environment and four rectangles

Let $N=pq$ be a distinct-odd-prime semiprime and write
$n=\mathrm{bitlength}(N)$. Supply four distinct verified unit
odd primes $A_0,A_1,A_2,A_3\le N$, fixed before the new environment
is drawn. Put

$$
 M=N^2,\qquad m=\mathrm{bitlength}(M),\qquad
 V=\lfloor M/8\rfloor.
$$

Acquire a known prime $Q\in(3M/4,M]$ by exact primality testing
and uniform integer rejection. Draw an independent uniform integer
$r\in(M/2,3M/4]$ and set $G(X,Y)=QX-rY$. Prime acquisition
has polynomial expected bit work by the interval prime bounds used
in the [existing point source](composite-label-point-source.md).
In the guarded range below $Q>N$ and $0<r<Q$.

Use four numerator intervals and one denominator interval:

$$
 \alpha_j=8+2j\quad(0\le j\le3),\qquad
 I_j=(\alpha_j MV/128,(\alpha_j+1)MV/128],
 \qquad 5V/8<b\le21V/32.
$$

The assigned classes $(a,b)\bmod2$ are, in order,

$$
                    (0,1),\quad(1,1),\quad(1,0),\quad(0,1).
$$

Let $\epsilon_j$ be the assigned denominator parity. For each
label and assigned class define

$$
 \mathcal B_j=\{b:5V/8<b\le21V/32,\ b\equiv\epsilon_j\pmod2,
                                           \ \gcd(b,A_j)=1\}.
$$

Before drawing $r$, define both prime-root sets

$$
 \mathcal L_{j,\lambda}
   =\{l\text{ odd prime}:A_j\lambda^2l^2\in I_j\},
                  \qquad \lambda\in\{1,2\}.
$$

Only seven of the eight choices are needed, but counting all eight
makes a uniform environment event convenient. The exact integer
endpoints of these intervals are acquired by integer square roots
and comparisons, without enumerating their primes.

For $j=0,3$ choose $\lambda\equiv r\pmod2$, and for $j=1$
choose the opposite parity. For $j=2$ set $\lambda=1$. Given a
prime proposal $l$ in the selected interval, compute

$$
 z_j=\lambda l,\qquad
 b=\text{the least residue of }r^{-1}A_j\lambda^2l^2\pmod Q,
 \qquad a=(rb-A_j\lambda^2l^2)/Q.
$$

Accept precisely when $b\in\mathcal B_j$ and $l\nmid b$.
The resulting integer identity is

$$
                         rb-Qa=A_jz_j^2.
$$

All parity rules above follow by reducing this identity modulo two.
If $\lambda=2$, the denominator is odd; in the even-denominator
class $\lambda=1$. Hence the gates imply
$\gcd(b,A_j\lambda l)=1$. Because $b<Q$, they imply
$\gcd(a,b)=1$. The label is a unit modulo $N$, and the finite
endpoint guard below gives $l>N$, so $z_j$ and $G(P_j)=-A_jz_j^2$
are units modulo $N$ as well. These claims require neither factoring
a coordinate nor extracting a new modular square root.

## 2. Deterministic geometry and parity

Write $t=A_jz_j^2=rb-Qa$. Every accepted point satisfies

$$
 \frac{\alpha_j M}{84}<\frac{t}{b}
                 \le\frac{(\alpha_j+1)M}{80}.
$$

For successive intervals the gap is strictly greater than

$$
 M\left(\frac{\alpha_j+2}{84}-\frac{\alpha_j+1}{80}\right)
       =\frac{(19-\alpha_j)M}{1680}\ge\frac{M}{240}
                      \qquad(j=0,1,2).
$$

Consequently

$$
 \frac{a_0}{b_0}>\frac{a_1}{b_1}>\frac{a_2}{b_2}>
 \frac{a_3}{b_3},\qquad
 \left|\frac{a_i}{b_i}-\frac{a_j}{b_j}\right|>
                   \frac1{240}\quad(i\ne j).
$$

Here $a/b=(r-t/b)/Q$ and $M/Q\ge1$. Since all four intervals
lie inside $(MV/16,MV/8]$, the earlier rectangle calculation also
gives $0<a/b<55/63<11/12$ and $0<a,b<V$.

All determinants $D_{ij}=a_i b_j-a_j b_i$ for $i<j$ are positive.
The first three classes are the three nonzero classes over
$\mathbb F_2$, so $D_{01}$ and $D_{02}$ are odd. Although
$D_{03}$ is even, the integer

$$
                    q=\gcd(D_{01},D_{02},D_{03})
$$

is positive and odd. Thus it is already the odd determinant gcd
used by the four-anchor normalization. No determinant selection
or assertion that $q$ is a unit modulo $N$ is made.

## 3. Prime supply and the fixed-label good environment

Write $(L,L']$ for any of the eight real prime-root intervals.
Its endpoint ratio is $\sqrt{(\alpha_j+1)/\alpha_j}$, and

$$
              33/32<\sqrt{15/14}\le L'/L<2.
$$

For $M\ge72$ the same endpoint bounds as in the
[composite-label proof](composite-label-point-source.md) give

$$
           L\ge\frac{M}{24\sqrt{A_j}},\qquad
           L'\le\frac{M}{8\sqrt{A_j}}<Q/2.
$$

Retain the exact finite guards $L\ge2^{200}$ and $L>N$ for the
smallest of the eight endpoints. The prime-count argument in that
proof applies unchanged, since its smallest permitted endpoint
ratio was also greater than $33/32$. It yields

$$
 |\mathcal L_{j,\lambda}|>
       \frac{L}{200\log L}\ge\frac{L}{200m}
       \ge\frac{M}{4800\sqrt{A_j}\,m}.
$$

Only one odd prime is deleted from either denominator parity
interval. Its population is at least

$$
 \frac{V}{64}\left(1-\frac1{A_j}\right)-2
                       \ge\frac{V}{128}
$$

when $V\ge1920$, since $A_j\ge3$. Thus
$|\mathcal B_j|/(Q-1)\ge1/4096$. Inclusion--exclusion has just
two arithmetic-progression terms. For a nonprincipal character
modulo $Q$, the elementary Gauss-sum bound from the earlier proof
gives

$$
               \left|\sum_{b\in\mathcal B_j}\chi(b)\right|
                      \le2\sqrt Q(1+\log Q).
$$

No character estimate over primes is used. The map
$l\mapsto A_j\lambda^2l^2\pmod Q$ has multiplicity at most two.
For uniform nonzero $r$ modulo $Q$, let $X_r$ count the proposals
whose computed denominator belongs to $\mathcal B_j$. The literal
convolution and Parseval calculation therefore gives the safe bounds

$$
 \mu=\frac{|\mathcal L_{j,\lambda}|\,|\mathcal B_j|}{Q-1},
 \qquad
 \mathbb E|X_r-\mu|^2
             \le64|\mathcal L_{j,\lambda}|(1+\log Q)^2.
$$

Chebyshev bounds $\Pr(X_r<\mu/2)$ by
$2^{32}(1+\log Q)^2/|\mathcal L_{j,\lambda}|$.
The actual interval for $r$ has at least $M/5$ elements when
$M\ge20$, so restriction to it costs at most a factor five.
Using $1+\log Q\le2m$, the prime lower bound and a union over
the eight choices gives the uniform estimate

$$
 \Pr(\text{some required count fails}\mid Q)
       \le\varepsilon_N,
 \qquad
 \varepsilon_N=\frac{2^{52}\sqrt N\,m^3}{M}
                  =O\left(\frac{(\log N)^3}{N^{3/2}}\right).
$$

Indeed the numerical factor before $\sqrt N\,m^3/M$ is at most
$8\cdot5\cdot4800\cdot2^{34}<2^{52}$.
The four labels were fixed before drawing $Q,r$; there is no
union over all numerical labels up to $N$. This estimate is uniform
in the fixed label values, so conditioning on any earlier public
seed transcript is legitimate.

On the good event, $X_r\ge|\mathcal L_{j,\lambda}|/8192$.
For the remaining loss $l\mid b$, write $b=lj$. The endpoint
bounds give $1\le j\le3\sqrt{A_j}$ and

$$
                        rj\equiv A_j\lambda^2l\pmod Q.
$$

Each integer $j$ allows at most one $l$ in its interval. Thus the
loss is at most $3\sqrt{A_j}$, or at most
$14400A_jm/M$ relative to its prime population. Retain the
executable sufficient guards

$$
 \frac{14400Nm}{M}\le\frac1{16384},\qquad
       \frac{2^{52}\lceil\sqrt N\rceil m^3}{M}\le\frac18.
$$

Every selected eligible set then has at least
$|\mathcal L_{j,\lambda}|/16384$ members. All these guards,
including the endpoint and denominator guards, hold for all
sufficiently large $N$ at $M=N^2$. Failed guards may be handled
by trial division on that fixed finite initial range; its bound
is an absolute constant. The guards themselves use only integer
arithmetic and squared endpoint comparisons.

## 4. Explicit caps, exact product law and total cost

Let $J$ be the number of integers in a selected interval $(L,L']$.
Draw $\lceil\log_2J\rceil$ uniform bits indexing its next
power-of-two padded set; an out-of-range index is a raw failure.
Otherwise test primality and apply the exact point gates from
Section 1. Every eligible prime has the same raw mass. Since
$J\le L+1\le2L$, the padding population is at most $4L$.
On a good environment the success probability is at least

$$
 \frac{1}{4L}\frac{L}{200\cdot16384\,m}
                             \ge\frac1{2^{24}m}.
$$

Cap each point search at the actual integer number

$$
                              R=2^{27}m
$$

of raw padded proposals. Each timeout has probability at most
$e^{-8}<1/256$ on a good environment. Four independent searches
therefore all complete with probability greater than $63/64$
there. Since the good event has probability at least $7/8$,
each entire environment epoch returns all four points with
probability greater than $3/4$.

If any search times out, redraw $Q,r$ and all four points, keeping
only the original labels. The point coordinates, prime roots,
primality tests, gcds and modular arithmetic all have $O(n)$-bit
inputs. Prime-environment acquisition has polynomial mean cost;
the four capped searches have polynomial work on every environment.
Fresh complete epochs thus have polynomial expected total cost,
including every failed proposal and timeout. This argument does
not assume cost and outcome are independent inside an epoch.
No good-environment membership oracle is used.

For each fixed returned $(Q,r)$ and the fixed labels, each point
is uniform on its own eligible set. The finite count cap preserves
this law, and $l\mapsto P$ is injective because the positive value
$rb-Qa=A_j\lambda^2l^2$ recovers $l$. Conditional on completion
the four points have the product of these four uniform laws.
Whole-environment retries bias the environment marginal, but not
this conditional product law. No later cubic-admission conditioning
is included in that statement.

## 5. Three saved seed fibers and one paid point interface

The [full-size](full-size-prime-seed-source.md) or
[variable-size](variable-size-prime-seed-source.md) prime source
can supply the four labels

$$
                  A_0=v,\qquad A_i=u_i\quad(1\le i\le3),
             \qquad h_i^2=A_i/A_0\pmod N.
$$

All three saved roots are private. Conditional on the public seed
transcript, their four-element fibers are independent. The point
source uses only those labels and fresh public randomness, and
the cost bound above is uniform in the supplied labels. Its values
satisfy

$$
             \frac{G_i}{G_0}=\frac{A_i}{A_0}
                                  \left(\frac{z_i}{z_0}\right)^2.
$$

Thus the corrected saved roots $w_i=h_i z_i/z_0$ retain the full
conditional $4^3$ product law. They remain so after any further
public-only interpolation, modular-root, or relation test. A shared
public correction does not create or consume independent private
signs.

Together with either paid seed source, this is an actual
polynomial expected-work acquisition of the four-point input for
three seeds. A source-or-factor exit from seed acquisition is still
a successful terminal exit. The claim neither uses the old external
top-parent range nor transfers its pool theorem: labels near
$N/\mathrm{poly}(n)$ need not satisfy its former $|G|<\sqrt N$
restriction.

## 6. A uniform height bound for any admitted cubic

The four-anchor test takes the unique rational cubic with values
$q^2$ at the four points, tests integrality, and then tests
$qF(r,Q)=0\pmod N$. Its modulo-two irreducibility is automatic
on the integral branch because the first three points cover all
three nonzero projective classes. There is no signature test.

The coefficients of an admitted cubic and its three normalized
units have a uniform bit bound depending only on $n$. Here are
explicit coarse bounds, to avoid conditioning on a height statistic.
All point coordinates are below $N^2$, every determinant is below
$N^4$, and $q^2<N^8$. The four evaluation-matrix entries have
absolute value at most $N^6$. Cramer's rule has integer nonzero
denominator of absolute value at least one, so every coefficient
of the integral $F$ has absolute value at most $24N^{26}$.

Choose a unimodular companion of $P_0$ with coordinates of absolute
value at most $N^2$. Expansion of the cubic coordinate change bounds
every coefficient of $H$ by $32\cdot24N^{32}=768N^{32}$.
The normalized monic cubic

$$
                J(T)=T^3+B_0T^2+C_0T+qE_0
$$

therefore has coefficients at most $768N^{36}$ in absolute value.
In $P_i=c_iP_0+qd_iQ_0$, both $|c_i|$ and $|d_i|$ are at most
$2N^4$. The characteristic polynomial of $\eta_i=c_i-d_i\beta$
has coefficients

$$
 1,\quad -(3c_i+d_iB_0),\quad
 3c_i^2+2c_i d_iB_0+d_i^2C_0,\quad -1.
$$

Their absolute values are at most $2^{16}N^{44}$. Consequently the
height parameter $B$ of the elementary cubic reader obeys

$$
                B\le B_*(n)=128(n+1),\qquad
                E_*(n)=8192B_*(n)^2.
$$

These bounds hold uniformly for every admitted point tuple, not just
for a typical field. By that reader, admission therefore forces a
nonzero relation $e\in\mathbb Z^3$ with $|e_i|\le E_*(n)$ in
the actual common modular images $G_i/G_0$.

## 7. This independent point law has thin cubic admission

Fix the supplied labels and a good environment. For each fixed
nonzero vector $e\in[-E_*,E_*]^3$, select one index $i$ with
$e_i\ne0$. Condition on $P_0$ and the other two nonanchor points,
but not on $P_i$. The exact product law from Section 4 still makes
its prime $l_i$ uniform on its eligible set. The modular relation

$$
                         \prod_{j=1}^3(G_j/G_0)^{e_j}=1
$$

then requires $l_i^{2|e_i|}=c\pmod N$ for a determined unit $c$.
For negative $e_i$ invert the unit constant first. Over each of the
two prime fields the nonzero polynomial has degree $2|e_i|$;
the equation therefore has at most $4E_*^2$ CRT residue classes.

The prime-root interval $(L,L']$ is shorter than $L$ and has
$L>N$. Each residue class modulo $N$ has at most $2L/N$
integer representatives in that interval. Its eligible population
is at least $L/(200\cdot16384\,m)$. Hence the probability of
this one relation is at most

$$
           8\cdot200\cdot16384\,
                         \frac{E_*^2m}{N}.
$$

There are at most $(2E_*+1)^3\le27E_*^3$ nonzero vectors in
the box. A union bound, without any independence among relation
events, gives admission probability at most
$2^{30}E_*^5m/N$ on each good environment. The relation itself
may be chosen after the entire point tuple and field are known;
the finite union already includes every such choice.

One complete epoch finishes with probability greater than $3/4$.
Its bad-environment mass is at most $\varepsilon_N$. Therefore
the environment law of a returned quadruple has bad mass at most
$4\varepsilon_N$. If $\sigma_N$ denotes the probability that
the specified four-anchor cubic test accepts a returned quadruple,

$$
 \sigma_N\le\frac{2^{30}E_*(n)^5m}{N}+4\varepsilon_N
                         =\frac{\mathrm{poly}(n)}{N}.
$$

The bound is uniform in the four fixed labels and hence also holds
after averaging their acquired public law. It concerns this
independent point source and this common-cubic admission procedure.
It does not bound proper gcd exits, other factoring readouts, or a
different correlated point law. In particular no lower bound for
arbitrary algorithms follows from it.

The point population is now acquired and its full law is paid.
Three seeds remove the cubic signature requirement, but a useful
rate still needs correlation of the actual unit images compatible
with integral interpolation and the common modular map. No such
rate, complete factoring bound, or new Lean source theorem is
asserted here.
