# Two private seeds with one acquired prime denominator

Two independent private square proposals can be recognized jointly
as prime ratios with a common prime denominator, in polynomial
expected bit work for each fixed distinct-odd-prime semiprime.
The source returns

$$
                    R_1=u_1/v=h_1^2,\qquad
                    R_2=u_2/v=h_2^2\pmod N,
$$

where $u_1,u_2,v$ are three distinct known unit primes. A
three-dimensional lattice replaces the two separate lattices of
the [one-seed prime-coordinate source](prime-coordinate-private-source.md).
A count of short independent competitors proves that sufficiently
many prime triples are unique shortest vectors. No prime list is
enumerated and no composite coordinate is factored.

The accepted public images have a new joint law. Conditional on
all public output, however, the two private roots remain independent
and uniform on their full four-element fibers. This supplies three
prime anchors for two whole saved seeds; it does not acquire their
common cubic field or its compatible values.

## 1. Actual algorithm and finite range guards

After exact preprocessing of even numbers, primes and prime squares,
assume $N=pq$ for distinct odd primes. The algorithm does not know
$p,q$. Put

$$
 n=\mathrm{bitlength}(N),\qquad C_0=2^{27},\qquad
 H=\left\lfloor\sqrt[3]{\left\lfloor
                  \frac{N^2}{C_0n^2}\right\rfloor}\right\rfloor.
$$

Retain the following executable integer guards:

$$
 H\ge2^{200},\qquad H\ge768n,\qquad H^2\ge2^n,
 \qquad 5H<N,
$$

$$
                         8C_0H^3n^2\ge N^2.
$$

The definition also gives $C_0H^3n^2\le N^2$.
All the guards hold eventually because
$H\sim N^{2/3}/(512n^{2/3})$.
Their failure belongs to a fixed finite input range, handled by a
charged total fallback. No real-number root or logarithm is needed
to test them.

Draw $h_1,h_2$ independently and uniformly from
$\{1,\ldots,N-1\}$. A nontrivial gcd with $N$ returns a factor.
Otherwise save the roots privately, release $R_i=h_i^2\bmod N$,
and acquire the lattice

$$
 \Lambda_{R_1,R_2}
   =\{(x_1,x_2,z)\in\mathbb Z^3:
                  x_i-R_i z\equiv0\pmod N\ (i=1,2)\}.
$$

Its explicit basis is

$$
                  (N,0,0),\quad(0,N,0),\quad(R_1,R_2,1),
$$

and its determinant is $N^2$. Find an exact shortest nonzero
vector with a deterministic tie rule, and orient its last
coordinate positively when possible. Accept only if its coordinates
$(u_1,u_2,v)$ are three distinct primes in $(H/2,H]$ and
$\gcd(u_1u_2v,N)=1$. A proper coordinate gcd may instead return
a factor. Any other result restarts the entire two-root proposal.

## 2. Exact shortest-vector acquisition with 175 candidates

Use exact LLL reduction with parameter $3/4$ on the integer basis.
The [original Lenstra--Lenstra--Lovasz reduction, Section 1,
Proposition 1.26](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf)
has polynomial bit cost and returns the usual size and
Gram--Schmidt inequalities. In dimension three, write the reduced
basis as $b_1,b_2,b_3$. These inequalities give

$$
 |\mu_{ij}|\le1/2,\qquad
 \|b_2^*\|\ge\|b_1\|/\sqrt2,\qquad
 \|b_3^*\|\ge\|b_1\|/2.
$$

Every shortest vector has norm at most $\|b_1\|$.
For $x=z_1b_1+z_2b_2+z_3b_3$ in this ball, orthogonal projection
successively gives

$$
 |z_3|\le2,\qquad
 |z_2|\le\sqrt2+|z_3|/2<3,\qquad
 |z_1|\le1+(|z_2|+|z_3|)/2\le3.
$$

Thus enumerate the $7\cdot5\cdot5=175$ integer coefficient
vectors with $z_1\in[-3,3]$ and $z_2,z_3\in[-2,2]$, omit zero,
and compare their exact squared lengths. This acquires an actual
shortest vector, not just the LLL approximation. All intermediate
coordinates and rational Gram--Schmidt data have polynomial bit
length. Together with exact polynomial primality testing, each
complete proposal has polynomial bit work, apart from the constant
expected padding overhead of uniform bounded-integer draws.

## 3. Many prime triples have the required square images

Let $\mathcal S$ be the unit primes in $(H/2,H]$, used only in
the proof, and put $S=|\mathcal S|$. The
[Rosser--Schoenfeld bounds, Theorem 1 and Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
give, under the stated initial guard and after discarding at most
two divisors of $N$,

$$
                    S\ge\frac{H}{8\log H}\ge\frac{H}{8n}\ge96.
$$

The derivation is the same explicit dyadic-interval inequality as
in the one-seed source. Since the unit group modulo $N$ has four
square classes, write their populations in $\mathcal S$ as
$S_1,\ldots,S_4$. Convexity gives $\sum_j S_j^3\ge S^3/16$.
The number $T$ of ordered triples of distinct primes in one class
therefore satisfies

$$
 \begin{aligned}
 T&=\sum_{j=1}^4 S_j(S_j-1)(S_j-2)\\
  &\ge S^3/16-3S^2+2S\ge S^3/32
       \ge\frac{H^3}{16384n^3}.
 \end{aligned}
$$

For each such triple $w=(u_1,u_2,v)$, the two ratios $u_i/v$
are square units and $w$ lies in the corresponding lattice.
The vector is primitive because its three coordinates are distinct
primes. Unlike the two-dimensional source, we do not assume that
all these triples give distinct ratios or shortest vectors.
The next count removes every triple with a short independent
competitor.

## 4. Counting the competitors exactly

Call a prime triple bad if its lattice contains a vector
$w'=(u'_1,u'_2,v')$ independent of $w$ with
$\|w'\|\le\|w\|$. Then every coordinate of $w'$ has absolute
value at most $2H$, since $\|w\|\le\sqrt3H<2H$.
The lattice equations imply

$$
                  u_i v'-u_i'v=N k_i,
                  \qquad |k_i|\le4H^2/N.
$$

First suppose $v\mid v'$, and write $v'=cv$.
As $v>H/2$, the bound on $v'$ gives $|c|\le3$.
The fact that $v$ is a unit modulo $N$ then gives
$u_i'\equiv c u_i\pmod N$.
But $|u_i'-cu_i|\le5H<N$, so $u_i'=cu_i$ as integers.
Thus $w'=cw$, contrary to independence. This also excludes
$v'=0$ for an independent competitor.

Otherwise, $v$ is prime and $\gcd(v,v')=1$.
For each fixed $v,v'$ and $k_i$, the equation above determines
$u_i$ modulo $v$:

$$
                         u_i v'\equiv Nk_i\pmod v.
$$

The interval $(H/2,H]$ has length less than $v$, so at most one
$u_i$ lies in it. Its partner $u_i'$ is then determined by the
integer equality. There are at most
$8H^2/N+1$ possible integers $k_i$. The two coordinates may be
counted separately for this upper bound.

The guard $H^2\ge2^n$ and $\log2\ge1/2$ give
$\log H\ge n/4$. The same Rosser--Schoenfeld upper bound gives
$\pi(H)\le2H/\log H\le8H/n$. There are consequently at most
$8H/n$ choices of the prime $v$ and at most
$4H+1\le5H$ choices of $v'$. The total number of
ordered prime-triple/independent-witness pairs is at most

$$
        \frac{40H^2}{n}(8H^2/N+1)^2
                        \le\frac{3240H^6}{nN^2}.
$$

The last inequality uses $H^2\ge2^n>N$.
Each bad triple has at least one witness, so this also bounds
the number of bad triples. It uses no distribution assertion
about prime residues and no enumeration algorithm for witnesses.

Now $C_0H^3n^2\le N^2$ and
$3240<4096=C_0/32768$ give

$$
        \frac{3240H^6}{nN^2}
                         \le\frac{H^3}{32768n^3}.
$$

Subtracting from the prime-triple lower bound leaves at least
$H^3/(32768n^3)$ good triples.
For a good triple no independent vector is as short, and a shorter
parallel integer vector is impossible by primitivity. It is
therefore the unique shortest vector up to sign. Two different
good positive triples cannot give the same ratio pair, since
their common lattice cannot have both as its unique shortest
vector. This proves precisely the injectivity needed by the
algorithm's acceptance count.

## 5. Probability, complete cost and private fibers

Every good ratio pair has exactly $4\cdot4=16$ private preimages
among the actual $(N-1)^2$ equally likely ordered proposals.
The shortest-vector algorithm accepts every such pair. Therefore

$$
 \begin{aligned}
 \Pr(\text{accepted shared-prime pair})
  &\ge\frac{16H^3}{32768n^3(N-1)^2}\\
  &\ge\frac{H^3}{2048n^3N^2}
   \ge\frac1{2^{41}n^5}.
 \end{aligned}
$$

The last inequality is the explicit floor guard
$8C_0H^3n^2\ge N^2$. Early factor exits only improve the
probability of a useful terminal outcome. All rejected shortest
vectors, primality tests, gcds and bounded-integer draws are paid.
Repeating fresh complete proposals gives polynomial expected bit
work for the fixed input; there is no recursion on coordinates
of size roughly $N^{2/3}$.

All continuing-branch decisions use $(h_1,h_2)$ only through
$(R_1,R_2)$. Thus, conditional on the entire public output and
any later public-only construction transcript, the private roots
are uniform on the product of their two four-element fibers.
They remain independent under this conditioning even though the
accepted public images themselves now have a correlated joint
law. No independent-uniform public-image law is claimed after
the shared-prime acceptance test.

The result supplies two complete saved seeds using only three
distinct prime labels $v,u_1,u_2$. These labels also lie within
the polynomial square-cofactor point range at $M=N^2$:
with $P_{\max}=H$ the common-environment error term is
$O(N^{-1}(\log N)^3/n)$, and the primitive-loss guard tends
to zero. Actual point-cell and parity choices must still be
those of the corresponding proved point source.

If three such points admit one common-field construction with
unit ratios $\eta_i=\xi_i/\xi_0$ and
$G_i=-u_i z_i^2$, $G_0=-v z_0^2$, their images are
$\psi(\eta_i)=R_i(z_i/z_0)^2$ and their corrected saved roots
are $h_i z_i/z_0$. This is the genuine two-seed incidence; the
shared public correction does not couple the private signs.
The present note does not acquire those common field values,
their integer compatibility, a one-real signature or a relation
rate. Its theorem is the polynomial shared-prime seed source.
