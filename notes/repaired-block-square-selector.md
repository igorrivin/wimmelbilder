# Complete square-product selection after multiplier repair

For the [gcd-repaired interleaved source](interleaved-gcd-repair-source.md)
with $k\ge4$, fix any acquired positive multiplier $a$ and the
public ruler values $w_i$. Among **all positive CRT translations**,
only the least positive representative can have a square total
coefficient product. Testing that representative by one exact integer
square root is therefore a complete polynomial-work selector.

The conclusion uses the actual pairwise-coprime edges and the source's
small-prime preprocessing, and holds for every positive returned $a$.
It does not require the full slope-difference lcm. It does not force
the canonical product to be square, or establish a useful probability
for that event. Changing the multiplier remains a separate public
source choice; this theorem concerns the entire translation progression
for each fixed multiplier.

## 1. The actual progression and the existing analytic bound

Write

$$
 E_{ij}=a(w_j-w_i)+1,\qquad
 K=\prod_{i\ne j}|E_{ij}|,\qquad \Lambda=NK.
$$

The completed repair makes all distinct off-diagonal edge absolute
values pairwise coprime. Each is a unit modulo $N$, so the actual
row/column congruences together with $M\equiv0\pmod N$ have
least modulus exactly $\Lambda$. The source already acquires its
least positive representative $0<M_0\le\Lambda$.

For any positive member $M$ of this progression, put

$$
 A_i=M+aw_i,\quad B_i=A_i+1,\quad X=M+aw_1,
 \qquad D=a(w_k-w_1)+1.
$$

The total coefficient product is the literal squarefree polynomial

$$
 P(X)=\prod_{i=1}^k
    \bigl(X+a(w_i-w_1)\bigr)
    \bigl(X+a(w_i-w_1)+1\bigr).
$$

Its $2k$ distinct integer offsets lie in $[0,D]$. Apply Sections
2--3 of the [general square-product selector](block-square-product-selector.md):
with $Q$ the degree-$k$ rational polynomial part of $\sqrt P$
at infinity and $B=4^k$, the nonzero integer residual

$$
              S=B^2(P-Q^2)=B^2P-(BQ)^2
$$

has degree at most $k-1$ and coefficients of absolute value at most

$$
                       C_*=(k+2)256^kD^{2k}.
$$

For $X\ge T:=2^{4k+2}D^{k+1}$, every integer square value of
$P(X)$ is a zero of $S$. All roots of $S$ have absolute value
at most $1+C_*$ by Cauchy's bound, and $T\le C_*$ for the
present $k,D$. Thus every positive integer square-product point,
including those below the analytic threshold, satisfies

$$
                              X\le1+C_*.
$$

These statements apply to the paired offsets without a new tail
estimate. The [checked finite selector core](square-product-selector-formalization.md)
covers the denominator-gap, residual-evaluation and progression
arithmetic; the series, coefficient and root bounds remain ordinary.

## 2. The repaired source period exceeds every possible square point

The actual compact ruler gives

$$
 w_j-w_i>24Nk\quad(i<j),\qquad w_k<16Nk^3.
$$

For every positive integer $a$, therefore,

$$
 K=\prod_{i<j}\bigl(a^2(w_j-w_i)^2-1\bigr)
       >(12aNk)^{k(k-1)},\qquad D<16aNk^3.
$$

The repaired source trial-divides through $16k^2+5$. On its
remaining branch both primes exceed that cutoff, so

$$
                         N>256k^4>16k^4.
$$

Combining the actual period and span bounds gives

$$
 \frac{\Lambda}{C_*}
 >\frac{N}{k+2}
   \left[
     \frac{12^{k-1}(aN)^{k-3}k^{k-7}}{2^{16}}
   \right]^k.
$$

For $k\ge4$, the bracket is exactly

$$
       \frac{27}{1024}\frac{aN}{k^3}
                          (12aNk)^{k-4}
       >\frac{27k}{64}\ge\frac{27}{16}.
$$

Here $a\ge1$ and $N>16k^4$ give the strict inequality; the
remaining integer-power factor is at least one. Since $N/(k+2)>1$
and $(27/16)^4>3$, it follows that

$$
                         \Lambda>3C_*>1+C_*.
$$

Every square-product point therefore satisfies $X<\Lambda$.
The original positivity requirement now gives

$$
                         0<M=X-aw_1<\Lambda.
$$

There is at most one member of the fixed CRT progression in this
interval: its least positive representative $M_0$. If
$M_0=\Lambda$, no positive translation can pass. Otherwise the
exact square test on $\prod_i(M_0+aw_i)(M_0+aw_i+1)$ determines
the entire square-product subfamily. In particular, arbitrarily large
positive lifts cannot add a square point for this fixed repaired
multiplier. No assertion about $k=2,3$ is needed here.

## 3. Paid test, private roots, and the remaining event

The implementation uses the already acquired $M_0$, integer products
and an exact integer square root. The analytic residual and its root
bound certify completeness; the implementation does not need to
enumerate residual roots. The source gives polynomial bit lengths
for $M_0,a,w_i$, so the complete test is polynomial bit work in
$n=\mathrm{bitlength}(N)$ and $k$.
For the repair source's optional public reseeding range $0\le t\le H$,
the complete bound is polynomial in $n,k,\log(H+1)$; in general the
test is charged in the actual acquired multiplier and coefficient bit lengths.

If the product is the public integer square $Z^2$, the product of
the saved $2k$ private roots is uniform on all four modular roots
of that product, conditional on the entire public source and test
transcript. The known paired differences of the public squares do
not constrain these private signs. Comparing the private product
with $Z$ by gcd returns a proper factor with conditional probability
$1/2$. This is one readout using the acquired fresh private roots.

More precisely, let a complete fresh proposal, including source
retries, repair, CRT, all failed tests and readout, have conditional
expected cost at most $\mu$ at every surviving history. If its
probability of either a proper-factor exit or a passing canonical
square test is uniformly at least $\pi>0$, then its factor
probability is at least $\pi/2$ and complete expected work is at
most $2\mu/\pi$. Summing survival probabilities proves this bound
without assuming that a proposal's cost is independent of success.

The source and this selector supply polynomial $\mu$ when $k$ and,
if used, the reseeding bit cap $\log(H+1)$ are polynomial in $n$.
They do not supply a useful lower bound on $\pi$, or a paid
choice of another multiplier that forces a passing canonical product.
In particular the requested $n^{O(\log^* n)}$ target still requires
an appropriate uniform usable-event bound or an acquired arithmetic
recursion. The result here exhausts the translation choice exactly;
it is not a factoring lower bound or a new complete factoring rate.

All period-comparison, analytic and cost statements in this note are
ordinary proofs. No new Lean module or numerical experiment is used.
