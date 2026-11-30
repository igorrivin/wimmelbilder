# A capped source of points with small pair determinants

A dense, testable set of parent-lattice points can be sampled in a
single narrow angular bin at the cost of a linear number of ordinary
point acquisitions. The bin width can be chosen so that every pair
determinant, after removing its known parent factor, is a numerically
small integer. No smooth-number estimate inside a thin strip is used.

The density input concerns ONE fixed eligible set. This operation
acquires rational points; it does not prescribe their values in a
number field or create independent private square roots. Its exact
output law is stated below rather than identified with an earlier
independent-point law.

## 1. Finite inputs and the actual proposal operations

Supply a finite geometric set $\Omega$, with $T=|\Omega|>0$, and
a deterministic eligible subset $E\subseteq\Omega$, with $A=|E|$.
Membership in $E$ is acquired by a test. Supply a rational lower bound
$0\lt\delta_0\le1$ for its density, and a requested size $m\ge1$:

$$
                           A\ge\delta_0 T.
$$

Supply a cell map $c:\Omega\to\{0,\ldots,J-1\}$, with
$J\ge1$, such that both of the following are actual algorithms:

* sample a uniform point of $\Omega$;
* given a cell of positive occupancy, sample a uniform point of that cell.

Section 5 constructs both algorithms for the lattice polygons used
here, without enumerating cells or points. Uniform sampling of public
geometric points is what is required. A private-parameter preimage set
does not acquire such an algorithm merely because its public images
have an easy geometric description.

Let $\mu$ bound the conditional expected work of each completed
proposal, including its geometric draw, eligibility test and comparison
with the already selected points. The bound must hold uniformly over
the public history and the cells actually sampled. Correct randomized
integer factorization tests may have variable running time; the cap
below counts completed proposals and does not truncate that time.
Charge all one-off geometric preparation, including the exact global
count and the choice of the cell count, to the first global proposal;
choose $\mu$ to cover that cost as well. Thus the work bounds below
include initialization.

Require the finite density-and-cell guard

$$
                         \delta_0 T\ge8mJ.             \qquad(1)
$$

All parameters in (1), except the actual count $A$, are supplied or
computed. The density assertion is a mathematical input, not an
executable test for membership in a good environment.

## 2. One complete capped epoch

Set

$$
 L_0=\left\lceil2/\delta_0\right\rceil,\qquad
 L_1=\left\lceil8m/\delta_0\right\rceil.
$$

First make at most $L_0$ independent uniform proposals from $\Omega$,
stopping at the first eligible selector. If none is found, return
FAIL. Compute its cell and discard the selector. Its cell is kept;
its point is not excluded from subsequent draws.

Now make at most $L_1$ independent uniform proposals from that cell.
Keep an eligible point only if it differs from all previously kept
points. Stop with the ordered batch upon keeping $m$ points; otherwise
return FAIL. A restart redraws the selector as well as the local points.
No unsuccessful cell is held indefinitely.

This is a finite number of completed predicate calls on every
environment, including one where the asserted density fails. The
success and repeated-work bounds proved next apply when the supplied
density and (1) hold.

## 3. Constant success and complete mean work

For each cell put

$$
 M_j=|c^{-1}(j)|,\qquad A_j=|E\cap c^{-1}(j)|.
$$

Call a cell good when

$$
             2A_jT\ge A M_j,\qquad A_j\ge2m.          \qquad(2)
$$

The eligible mass in cells failing the first inequality is at most
$A/2$: sum $2A_jT\lt A M_j$ over those cells and use
$\sum M_j=T$. The eligible mass in cells with $A_j\lt2m$ is at
most $2mJ\le A/4$, by (1). The two bad sets may overlap; their
union bound therefore proves

$$
                     \sum_{j\ \mathrm{good}}A_j\ge A/4.
                                                               \qquad(3)
$$

The first eligible selector is exactly uniform on $E$, conditional
on being found within the cap. Its cell consequently has weight
$A_j/A$. Thus a good cell is selected with probability at least
one quarter, conditional on selector success.

The unbounded first-eligible waiting time has mean $T/A\le1/\delta_0$.
Markov's inequality at $L_0$ gives selector success at least one half.
In a good cell, after fewer than $m$ distinct acceptances, at least
$A_j/2$ eligible points remain. The next proposal is a new eligible
point with conditional probability at least

$$
                \frac{A_j}{2M_j}\ge\frac{A}{4T}
                                          \ge\delta_0/4.
$$

The mean waiting time for $m$ distinct eligible points is at most
$4m/\delta_0$. Markov's inequality at $L_1$ therefore gives local
success at least one half in every good cell. Multiplying the three
conditional lower bounds, rather than assuming independence, gives

$$
                    \Pr(\text{batch in one epoch})\ge1/16.
                                                               \qquad(4)
$$

The mean epoch work is at most $\mu(L_0+L_1)$ by conditional
expectation. Hence, on every input satisfying the density promise,
fresh capped epochs acquire a batch in complete mean work at most

$$
       16\mu(L_0+L_1)\le192\mu m/\delta_0.             \qquad(5)
$$

No independence of work and outcome is used. The work of unsuccessful
selectors, unsuccessful cells, duplicate points and negative tests is
included. If the density is known only on an unrecognized environment
event, use this finite epoch inside the existing outer proposal budget.
Equation (5) does not authorize indefinite repetition at a possibly
bad fixed environment or automatically transfer its old mixture law.

## 4. Exact successful-batch law

Write

$$
 p_0=1-(1-A/T)^{L_0},
$$

and let $p_j$ be the probability that $L_1$ uniform proposals from
cell $j$ contain $m$ distinct eligible points. It depends only on
$M_j,A_j,m,L_1$; define it to be zero when $A_j\lt m$.
For any ordered tuple $x$ of $m$ distinct eligible points in cell $j$,
one epoch has the exact raw output mass

$$
       \Pr(j,x)=p_0\frac{A_j}{A}\frac{p_j}{(A_j)_m},
 \qquad (A_j)_m=A_j(A_j-1)\cdots(A_j-m+1).            \qquad(6)
$$

Indeed the selector's identity is discarded. Permuting eligible
labels inside its cell leaves the local capped experiment unchanged,
so all ordered distinct tuples have equal probability there. This
also proves that the conditional tuple is uniform without replacement
within its cell. Upon successful repetition the cell weights are
proportional to $A_jp_j$. They are not asserted to be uniform across
cells or to give the old independent-point law.

The algorithm does not need to acquire $A,A_j$ or the weights $p_j$.
For interpretation, $p_j$ is also the absorption probability of the
finite chain whose state is the number $r$ of retained points and whose
next-success probability is $(A_j-r)/M_j$. Its cap has $L_1$ steps.

If an application additionally returns a factor early, its
source-or-factor probability is at least the reference batch probability:
a factor may preempt a reference successful batch. The actual batch
subdistribution is (6) restricted to paths with no earlier factor.
It must not silently be replaced by (6) after that extra conditioning.
For predicates using only public data and independent randomness,
the construction also preserves any previously established private-root
law conditional on that public data. It supplies no new private roots.

## 5. Exact geometric draws by Euclidean floor sums

Take a fixed positive rational-coordinate polygon $\mathcal R$ with
a constant number of facets, and a parent lattice

$$
 \Lambda_{\ell,s}=\{(a,b)\in\mathbb Z^2:a\equiv sb\pmod\ell\},
 \qquad \ell\ge1,
$$

and set $\Omega=\mathcal R\cap\Lambda_{\ell,s}$. Assume all its
points have $b>0$ and $0\le a/b\lt1$. For an integer $J\ge1$ use

$$
                        c(a,b)=\lfloor Ja/b\rfloor.
$$

There are at most $J$ possible cells. The substitution
$a=sb+\ell z$ turns the rectangle and the cell inequalities

$$
                         jb\le Ja\lt(j+1)b
$$

into a bounded rational polygon in the two integer coordinates
$(b,z)$, still with a constant number of facets. Coefficients and
vertices have polynomial bit length in the supplied data and $\log J$.

Its exact count has a direct integer algorithm. In a vertical row,
write the lower $z$ bound as a maximum of rational affine functions
and the upper bound as a minimum. Split the integer $b$ range at all
their pairwise crossings, with consistent half-open endpoints. There
are constantly many resulting intervals. Where the active real lower
bound exceeds the upper, discard that interval. Else each row count is

$$
                    \lfloor U(b)\rfloor+\lfloor-L(b)\rfloor+1.
$$

This is nonnegative even when there is no integer in the row. Summing
two signed affine floor sums gives the exact polygon count. Strict
inequalities are handled as integer inequalities after clearing their
positive denominators.

For completeness put

$$
 S(n,q,A,B)=\sum_{i=0}^{n-1}\left\lfloor\frac{Ai+B}{q}\right\rfloor,
 \qquad q>0.
$$

Euclidean division of $A,B$ by $q$ extracts the ordinary quadratic
and linear sums. For $0\le A,B\lt q$, put $y=An+B$.
If $y\lt q$ the remaining sum is zero. Otherwise $A>0$;
write $y=qk+t$, $0\le t\lt q$. Counting integer levels gives

$$
                          S(n,q,A,B)=S(k,A,q,t).
$$

The new modulus is $A\lt q$, and subsequent reductions follow the
Euclidean algorithm. Thus there are polynomially many bit operations,
not a loop over rows or denominators. The same acquired procedure is
proved in [the interval-count note](carry-interval-counts.md#2-euclidean-acquisition-and-its-proof)
and [the polygon-count note](collar-candidate-readout.md#1-the-acquired-list-and-its-physical-candidates).

To draw uniformly, choose a uniform integer rank in the exact count.
Bisect a coordinate interval, count its intersection with the polygon,
and choose the side containing that rank, adjusting it by the first
side's count. Repeat until the point is determined. Each bisection
keeps the number of facets constant, and the depth is bounded by the
coordinate bit lengths. This gives exact uniform draws in polynomial
bit work, including their ordinary random-bit cost.

Only the selected cell is counted. There is no enumeration or storage
of its potentially exponential-size cell family. Primitivity, roughness,
smoothness and other arithmetic tests belong to eligibility, not to
an unacquired geometric sampling oracle.

## 6. Choosing the width to make the determinants small

Assume all geometric denominators obey $b\le c_bV$, and suppose
the actual geometric count satisfies

$$
                T\ge c_T V^2/\ell,
$$

for positive fixed constants $c_b,c_T$. The usual fixed-width parent
rectangles satisfy this inequality once $V/\ell$ passes its finite
guard; alternatively the computed exact count checks it directly.
Assume $\delta_0T\ge16m$ and choose the actual integer

$$
                     J=\left\lfloor\frac{\delta_0T}{8m}\right\rfloor.
                                                               \qquad(7)
$$

Then $J\ge2$, (1) holds, and $J\ge\delta_0T/(16m)$.
For distinct returned points in the same half-open cell,

$$
 |a_i b_j-a_j b_i|
   =b_i b_j\left|\frac{a_i}{b_i}-\frac{a_j}{b_j}\right|
   \le\frac{c_b^2V^2}{J}
   \le\frac{16c_b^2}{c_T}\,\frac{m\ell}{\delta_0}.
                                                               \qquad(8)
$$

Every such determinant is a multiple of the known parent $\ell$.
If eligible points are primitive and have positive denominators,
distinct points have distinct slopes, so the determinant is nonzero.
Consequently the actually acquired positive integers

$$
 q_{ij}=|a_i b_j-a_j b_i|/\ell
        \le\frac{16c_b^2}{c_T}\,\frac m{\delta_0}      \qquad(i\ne j)
                                                               \qquad(9)
$$

have only $O(\log(m+1)+\log(\delta_0^{-1}+1))$ bits. Complete
trial division acquires all their prime-power records in
$\mathrm{poly}(m,\delta_0^{-1})$ additional work. If the parent is
a known prime, multiplying its record gives every full determinant
factorization. This is an arithmetic output of the sampler.

## 7. The retained rational-point source and its actual scope

For example, use ONE of the fixed rational rectangles in the
[point-pair source](square-target-point-pair-source.md#1-fixed-rational-rectangles-and-parities),
with one fixed admissible parent and environment. Its geometric set
is a constant-facet rational polygon in the parent lattice. Its eligible
set retains the stated rational smoothness, denominator roughness and
coordinate-parity tests. The published common good-environment estimate
has the form

$$
 T\asymp V^2/\ell,\qquad
 |E|\ge c\,\rho V^2/(\ell\log B).
$$

Thus $\delta_0=c'\rho/\log B$ is a valid supplied lower bound,
after decreasing its fixed constant. The binning proof uses this
whole-polygon count only. It makes no assertion about eligible density
in every thin strip.

Every proposal remains inside the old coordinate box. Its factorer
operands therefore retain their old uniform bit cap, including failed
proposals. Wherever the degree-flexible source supplies the same
whole-polygon density and the bound
$8\lfloor n/d\rfloor$, the batch cost is

$$
 \mathrm{poly}(n,m,\delta_0^{-1})
       \left(1+\overline T_A(8\lfloor n/d\rfloor)\right).
$$

When $\delta_0^{-1}$ is polynomial in $n$, the quotient determinants
in (9) are numerically polynomial and require no auxiliary factorer.
This conditional specialization does not import a density estimate
from a different point law; the actual fixed eligible set and every
finite guard must satisfy the displayed hypotheses.

The batch uses one fixed eligible subset throughout. For different
seed-dependent subsets $E_i$, a common good cell requires its own
joint density proof. Binning also supplies neither the original
opposite-parity, separated-slope pair law nor constant algebraic values
$F(P_i)$. In a fixed field, replacing smooth-value eligibility by the
exact equation $F(a,b)=\ell$ changes the set and its density. With
$O(V)$ possible denominators a degree-$d$ form with nonzero $X^d$ coefficient has at most
$O(dV)$ such solutions, so the old smooth-value density cannot be
silently reused for that equation.

The remaining source composition must acquire compatible values and
enough independent original saved-seed incidences in one controlled
field. The [finite Lean companion](../formalization/Wimmelbilder/AngularClusterSampling.lean)
checks the actual occupancy and fiber bounds used in Section 3.
The capped random process, exact floor-sum sampling, determinant
geometry and complete expected work in this note are ordinary proofs.
No new complete factoring bound is asserted. The
[formal scope](angular-cluster-formalization.md) records the thirteen
checked finite statements and the ordinary source and cost arguments.
