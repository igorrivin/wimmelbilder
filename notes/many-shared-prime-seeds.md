# Many saved seeds with one acquired prime denominator

For $k\ge2$, a lattice of dimension $k+1$ acquires $k$ saved square
roots whose public images are ratios of distinct known primes with
one common denominator. The complete source has expected bit work

$$
                      2^{O(k^2)}n^{2k+O(1)},
                      \qquad n=\mathrm{bitlength}(N).
$$

In particular $k=O(\log^* n)$ gives $n^{O(\log^* n)}$ work. The
conditional private law is the product of the $k$ full four-element
root fibers. The public images need not be independent. No coordinate
factorization, prime-list enumeration, useful field relation or
factoring-time improvement is assumed.

This extends the [two-seed shared-prime source](shared-prime-coordinate-source.md).
The constants below are deliberately uniform in the dimension; the
specialized two-seed source has better constants.

If smaller coordinates are unnecessary, the
[full-size source](full-size-prime-seed-source.md) instead acquires
any polynomial-size seed batch in polynomial expected work.
It uses primes in $(N/2,N)$; the theorem below retains its
different, smaller-coordinate guarantee.

## 1. Integer parameters, floor bounds and the actual algorithm

After exact preprocessing, let $N=pq$ for distinct odd primes; the
algorithm does not know $p,q$. Let $k\ge2$, put $d=k+1$, and define

$$
 A_k=48d(5d)^k64^d,\qquad
 J=\left\lfloor\frac{N^k}{A_kn^k}\right\rfloor,
 \qquad H=\left\lfloor J^{1/d}\right\rfloor.
$$

The quotient and integer root are acquired by integer arithmetic.
Their bit lengths and acquisition costs are polynomial in $n,k$.
Retain the executable guards

$$
 H\ge2^{200},\qquad H\ge64dn,\qquad H^2\ge2^n,
 \qquad 3dH<N.
$$

Here and below logarithms without a subscript are natural. No
logarithm or real root must be evaluated to test these guards.

For the exact floor bounds, set $X=(N^k/(A_kn^k))^{1/d}$ only in
the proof. Since $H^d\le J<(H+1)^d$ and the latter endpoint is
an integer, $H\le X<H+1$. Thus the nested integer definition is
exactly $H=\lfloor X\rfloor$. Under $H\ge1$, $X<2H$, giving

$$
             A_kH^dn^k\le N^k\le2^dA_kH^dn^k.
$$

Draw $h_1,\ldots,h_k$ independently and uniformly from
$\{1,\ldots,N-1\}$. A proper gcd with $N$ returns a factor.
Otherwise keep the roots private and release $R_i=h_i^2\bmod N$.
Acquire the lattice

$$
 \Lambda_R=\{(x_1,\ldots,x_k,z)\in\mathbb Z^d:
                   x_i\equiv R_i z\pmod N\text{ for all }i\}.
$$

Its explicit basis consists of the $k$ vectors $N e_i$ and the
vector $(R_1,\ldots,R_k,1)$; its determinant is $N^k$.
Acquire an exact shortest nonzero vector with a fixed tie rule.
Orient its last coordinate positively if possible. Accept only
when the resulting vector

$$
                         (u_1,\ldots,u_k,v)
$$

has $d$ distinct prime coordinates in $(H/2,H]$, all units modulo
$N$. A proper coordinate gcd may instead return a factor.
Every other outcome restarts the entire $k$-root proposal.
Primality is checked by an exact polynomial-time algorithm; a
composite coordinate is rejected, not factored.

## 2. Exact shortest vectors with a paid growing-dimension search

Use exact LLL reduction with parameter $3/4$. The polynomial bit
bound and size/Gram--Schmidt inequalities are those of the
[original Lenstra--Lenstra--Lovasz algorithm, Section 1 and
Proposition 1.26](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).
For the resulting basis $b_1,\ldots,b_d$,

$$
 |\mu_{ji}|\le1/2,\qquad
                 \|b_i^*\|\ge2^{-(i-1)/2}\|b_1\|.
$$

Every shortest vector has norm at most $\|b_1\|$. For any
$x=\sum_i z_i b_i$ in that ball, orthogonal projection gives

$$
 \left|z_i+\sum_{j>i}\mu_{ji}z_j\right|
      \le2^{(i-1)/2}\le2^d,
 \qquad
 |z_i|\le2^d+\frac12\sum_{j>i}|z_j|.
$$

Backward induction, summing the finite geometric series, yields

$$
                 |z_i|\le2^d(3/2)^{d-i}<2^{2d}.
$$

Enumerate all integer coefficient vectors with
$|z_i|\le2^{2d}$, omit zero, and compare their exact squared
lengths. This is a complete exact shortest-vector search with at
most

$$
                    (2^{2d+1}+1)^d\le2^{2d^2+2d}
$$

candidates. LLL's basis entries have polynomial bit length in
$n,d$; the enumeration coefficients have $O(d)$ bits. All vector
arithmetic and length comparisons therefore have polynomial bit
cost per candidate. This gives $2^{O(k^2)}\mathrm{poly}(n,k)$ work
per proposal, including primality and gcd tests. The constant
expected padding cost of exact uniform integer draws is also paid.
No fixed-dimension shortest-vector oracle is used.

## 3. Enough distinct prime tuples lie in one square class

Let $\mathcal P$ be the unit primes in $(H/2,H]$, and set
$S=|\mathcal P|$. This set is used for counting, not enumerated.
The [Rosser--Schoenfeld bounds, Theorem 1 and Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
give, under $H\ge2^{200}$,

$$
             \pi(H)-\pi(H/2)>\frac{H}{4\log H}.
$$

For example $\log(H/2)\ge(99/100)\log H$, the upper bound at
$H/2$ is at most $(103/198)H/\log H$, and the lower bound at
$H$ is $H/\log H$. Removing the at most two primes dividing
$N$ leaves

$$
                   S\ge\frac{H}{8\log H}
                     \ge\frac{H}{8n}\ge8d.
$$

The middle inequality uses $H<N$ and $\log N<n$.
The unit group modulo $N$ has four square classes. One class
contains at least $S/4\ge2d$ of these primes. The number $T$ of
ordered $d$-tuples of distinct primes lying in a common class is
therefore at least

$$
                  T\ge(S/8)^d\ge\left(\frac{H}{64n}\right)^d.
$$

Indeed all $d$ successive factors in the falling factorial of
that largest class are at least half its population. No assertion
about equidistribution of primes among the four classes is needed.

For each counted tuple $w=(u_1,\ldots,u_k,v)$, the ratios
$u_i/v$ are square units, and $w$ belongs to their lattice.
The vector is primitive because its coordinates are distinct
primes. We next remove tuples with short independent competitors;
we do not initially assume that their ratio vectors are distinct.

## 4. An injective code for every independent short competitor

Call a tuple bad if its lattice contains a vector
$w'=(u'_1,\ldots,u'_k,v')$ linearly independent of $w$ with
$\|w'\|\le\|w\|$. Its coordinates have absolute value at most
$\sqrt d H\le dH$. The lattice congruences give actual integers
$k_i$ satisfying

$$
                u_i v'-u'_i v=Nk_i,
                \qquad |k_i|\le\frac{2dH^2}{N}.
$$

If $v\mid v'$, write $v'=cv$. Since $v>H/2$ and $|v'|\le dH$,
$|c|<2d$, hence $|c|\le2d-1$. The original lattice congruences
then give $N\mid u'_i-cu_i$. But

$$
                   |u'_i-cu_i|\le(3d-1)H<N,
$$

so every difference is zero. This would give $w'=cw$, a
contradiction. In particular an independent competitor has
$v'\ne0$ and $v\nmid v'$.

The primality of $v$ now gives $\gcd(v,v')=1$. For fixed
$v,v',k_i$, the determinant equation determines $u_i$ modulo
$v$. The interval $(H/2,H]$ has length less than $v$, so it
contains at most one such $u_i$. The integer equation then
determines $u'_i$ uniquely. Consequently the actual code

$$
                         (v,v',k_1,\ldots,k_k)
$$

is injective on all admitted tuple/competitor records. This is
coordinate recovery from the equations, not an assumed witness
count or probabilistic independence of the coordinates.

The guard $H^2\ge2^n$ gives $\log H\ge n/4$ using
$\log2\ge1/2$. Thus the same prime upper bound gives at most
$\pi(H)\le2H/\log H\le8H/n$ choices of $v$.
There are at most $2dH+1\le3dH$ integer choices of $v'$.
Each $k_i$ has at most $4dH^2/N+1\le5dH^2/N$ choices, since
$H^2\ge2^n>N$. Hence the number of bad tuples is at most the
number of their witness records, bounded by

$$
        \frac{8H}{n}(3dH)
             \left(\frac{5dH^2}{N}\right)^k
       =\frac{24d(5d)^kH^{2d}}{nN^k}.
$$

Our definition of $A_k$ and the upper floor bound imply

$$
 \frac{24d(5d)^kH^{2d}}{nN^k}
      \le\frac{H^d}{2\cdot64^d n^d}.
$$

Subtracting leaves at least $H^d/(2\cdot64^d n^d)$ good tuples.
A good primitive tuple is its lattice's unique shortest vector up
to sign: no independent vector is as short, and a primitive integer
vector has no shorter nonzero integer vector on its line.
Different good positive tuples cannot have the same ratio vector,
since their common lattice would then have two different such
shortest vectors, or the longer one would have a short independent
competitor. Thus the count gives that many distinct accepted
public image vectors.

The existing [finite witness core](prime-anchor-witness-formalization.md)
checks the short-coordinate and Bezout recovery steps and the
two-row cardinality case. The general $k$-coordinate count here
is an ordinary argument, not an additional Lean theorem.

## 5. Raw probability, complete work and conditional private law

Each good image vector has exactly $4^k$ preimages among the
actual $(N-1)^k$ equally likely private proposals. Therefore

$$
 \begin{aligned}
 \Pr(\text{accepted prime-anchor batch})
 &\ge\frac{4^kH^d}{2\cdot64^d n^d(N-1)^k}\\
 &\ge\frac{4^k}{2\cdot128^d A_k n^{2k+1}}\\
 &=\frac1{256\cdot32^k A_k n^{2k+1}}.
 \end{aligned}
$$

The second line uses the lower floor bound from Section 1.
Early proper-factor exits only increase the probability of a useful
terminal outcome. All rejected lattice vectors, coordinate tests
and proposals are charged. Since $\log A_k=O(k\log(k+1))$,
fresh complete attempts give expected bit work

$$
 2^{O(k^2+k\log(k+1))}n^{2k+O(1)}
                    =2^{O(k^2)}n^{2k+O(1)}.
$$

The constants in these bounds are absolute. No independence between
an attempt's cost and its outcome is used: fresh attempts have the
same unconditional mean cost, and their previous survival events
are independent of the next attempt's randomness.

On a continuing branch all decisions use each private $h_i$ only
through its square $R_i$. Conditional on the complete public output,
the saved roots are consequently uniform on the product of the $k$
four-element fibers. Further public-only selection or construction
preserves this statement. The accepted public images themselves
have a correlated joint law; an independent-uniform public-image
claim after acceptance would be false in general. The source
returns the actual incidence $R_i=u_i/v$ without acquiring new
private roots or factoring any coordinate.

## 6. Uniform validity for iterated-logarithmic seed counts

Define $\log_2^* n$ as the number of successive base-two logarithms
needed to reach a value at most one. It is integer-valued. Fix a
constant $C>0$ and consider any integer choice
$2\le k\le C\log_2^*n$ whenever this interval is nonempty.
All the guards hold for every such $k$ once $n$ is sufficiently
large, uniformly in that interval.

Here is an explicit comparison proving that claim. For $d\ge3$,
$48d\le8^d$, and hence

$$
              A_k^{1/d}\le2560d,\qquad
       \frac{N^{2/3}}{2560dn}\le X\le N^{1-1/d}.
$$

The first elementary inequality follows by induction starting at
$d=3$. The lower bound uses $k/d\ge2/3$ and $n^{k/d}\le n$.
For all sufficiently large $n$, uniformly over the specified $k$,
$X\ge2$, so

$$
                 H\ge\frac{N^{2/3}}{5120dn}.
$$

Now $d\le C\log_2^*n+1=O(\log n)$, while
$N\ge2^{n-1}$. The last display eventually exceeds both
$2^{200}$ and $64dn$. It also gives

$$
             \frac{H^2}{2^n}
                \ge\frac{2^{n/3-4/3}}{5120^2d^2n^2}
                   \longrightarrow\infty
$$

uniformly. Finally, writing $D_n=C\log_2^*n+1$,

$$
        \frac{3dH}{N}
           \le3D_n\exp\left(-\frac{\log N}{D_n}\right)
                   \longrightarrow0.
$$

This proves the remaining guard uniformly as well. The floor bound
was already exact whenever $H\ge1$.

In particular the choice $k=\max(2,\lfloor\log_2^*n\rfloor)$
is allowed eventually. For any fixed $C$, guard failures along
these parameter choices lie in a fixed finite range of inputs;
a charged total fallback handles that range. Under the guards
the explicit probability and work bounds hold for arbitrary $k$,
without an eventual-validity claim outside the specified growth
range.

Since $k=O(\log^*n)$, the factor $2^{O(k^2)}$ is absorbed by
$n^{O(\log^*n)}$. Thus the full seed-or-factor acquisition costs
$n^{O(\log^*n)}$ in expectation. This is a source theorem: the
returned batch still needs an acquired useful relation mechanism.

## 7. A limited consequence for correlated incidence

The distinct rational primes imply that the squareclasses
$[u_i/v]$ are independent over $\mathbb F_2$. An exact rational
identity $\prod_i(u_i/v)^{e_i}=t^2$ therefore forces every $e_i$
even, by the valuations at the $u_i$. The saved-root quotient is
then the predetermined sign of the chosen rational square root
$t$, not a new private parity. Adding edges $u_i/u_j$ with roots
$h_i/h_j$ does not change this: every rational cycle cancels its
vertex incidence and its saved-root product identically.

Likewise a fixed nonzero integer linear constraint on the $d$
prime coordinates, imposed by rejecting these uniform private
proposals, has at most $H^{d-1}=H^k$ coordinate tuples. Its raw
acceptance is therefore at most

$$
                    \frac{4^kH^k}{(N-1)^k}
                       \le8^kN^{-k/(k+1)}.
$$

This applies to a constraint fixed before the current proposals,
not to an arbitrary adaptively chosen condition. It shows why such
a rejection step cannot inherit the positive source rate above.
It is not a lower bound for a new directly acquired correlated law.
No useful field relations or complete factoring bound follow merely
from increasing the number of available saved seeds.
