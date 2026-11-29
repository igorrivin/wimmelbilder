# An interleaved block source with deterministic gcd repair

The multiplier in the
[interleaved conic source](interleaved-conic-block-source.md) can be
acquired without making it a multiple of every slope difference.
Start with the smallest allowed multiplier and repair only actual
failed cross-edge gcds. Every failure adds new prime support from
one fixed public integer, so this procedure terminates in polynomial
bit work without factoring that integer.

This also removes the slope-residue gates from the public sampler.
Only $k(k-1)$ cross-image gates remain, and trial division through
$16k^2+5$ gives a constant batch success bound. The final blocks still
satisfy $B_i=A_i+1$, have $O(k^6(n+\log k))$ coefficient bits,
and retain all $2k$ independent private root fibers conditional on
their complete public transcript. The integral block certificate and
signed common/block representatives remain acquired.

The worst-case height bound is unchanged. The improvement is that no
full slope-lcm divisibility is imposed, fewer public gates are needed,
and the absolute large-block exclusion based on that imposed lcm no
longer follows. A geometric necessary condition for nonnegative
completion still survives. Neither this source nor its repair supplies
a useful field-admission probability.

The later [integral-coefficient argument](interleaved-integral-height-exclusion.md)
excludes every natural complementary nonnegative completion even
for this repaired source. Together with
[endpoint irreducibility](interleaved-complementary-endpoints.md),
it closes that menu's one-helper field-signature test. The source
and its costs remain valid; an additional-helper search is now
the enlarged admission target.

The new divisor, fresh coprimality, product-divisor update and finite
repair-trace bound are [Lean-checked](gcd-repair-multiplier-formalization.md).
The complete algorithm, sampling law and bit costs remain ordinary
proofs. The earlier Lean CRT core, whose premise is full slope
divisibility, is not being applied to this different multiplier.

## 1. The smaller public source gate

Let $N=pq$ have distinct odd prime factors and let $k\ge2$.
Trial divide through $16k^2+5$, returning any proper factor. On
the remaining branch acquire $k$ independent conic pairs exactly as
in the earlier source:

$$
 u_i=(\lambda_i-\lambda_i^{-1})/2,
 \qquad v_i=(\lambda_i+\lambda_i^{-1})/2,
 \qquad r_i=u_i^2,\quad r_i+1=v_i^2.
$$

Each $\lambda_i$ is a fresh private uniform unit. Require $u_i,v_i$
to be units, retaining proper-gcd factor exits and retrying failed
draws. Publish only $r_i$. Conditional on it, all $4^2$ pairs
of unit roots are uniform; different accepted pairs have independent
private fibers.

At an odd prime $p$, the accepted public coordinate is uniform on
$S_p=\{r:r,r+1\text{ are nonzero squares}\}$, where

$$
                    |S_p|=(p-3-\nu_p)/4\ge(p-5)/4,
                    \qquad \nu_p\in\{0,2\}.
$$

This follows from the two excluded parameters with $\lambda^2=1$,
the $\nu_p$ excluded parameters with $\lambda^2=-1$, and the
four-to-one map $\lambda\mapsto r$. The inverse on root pairs
is $\lambda=v+u$. This elementary count and its CRT fiber law do
not change in the repair source.

Require only the actual off-diagonal cross-edge residues

$$
                         r_j-r_i+1\quad(i\ne j)
$$

to be units modulo $N$. There are $k(k-1)\le k^2$ tests;
diagonal edges are identically one. A proper gcd returns a factor;
a gcd-$N$ failure
discards the whole batch. Every tested expression involves two
different independent $S_p$ coordinates with coefficients $1,-1$,
so its failure probability at $p$ is at most $4/(p-5)$. A union
bound over both primes gives batch failure probability less than
$1/2$ after the stated cutoff. All failed unit draws, conic draws
and whole batches are charged. Neither slope-difference residues nor
same-side public image differences are gated.

Same-side public images may therefore coincide. This does not merge
their independently sampled private root choices. The integer ruler
still gives distinct coefficient nodes, and all coefficient images
are individually units. These are the conditions needed by the
integral compiler, the modular-root completion and the public
component/rank tests; they do not require same-side image differences
to be invertible. No extra private-root comparison is being used as
an acceptance gate.

Use the same compact integer ruler and canonical residues:

$$
 w_i=\widetilde r_i+4N\bigl[i+(2k+1)i^2\bigr],
                   \qquad 1\le i\le k.
$$

Its ordered off-diagonal integer slopes
$h_{ij}=w_j-w_i$ are distinct and have $O(n+\log k)$ bits.
The proof uses the unique difference and sum determined by the
quadratic ruler, followed by a canonical-lift error smaller than
$2N$; it does not require the slope residues to be distinct modulo
$N$. In particular every nonzero $|h_{ij}|$ is larger than two.

Let $\mathcal H$ be this list of $m=k(k-1)$ distinct slopes and
form the positive public integer

$$
                       \Delta=\prod_{\{h,h'\}\subset\mathcal H}
                                                   |h-h'|.
$$

It has $O(k^4(n+\log k))$ bits. Unlike in the lcm source,
$\Delta$ need not be a unit modulo $N$. Its factorization is
neither acquired nor needed.

## 2. The actual repair algorithm

Maintain a positive integer $C$, initially one, with
$\gcd(C,N)=1$. At each iteration:

1. Compute the least positive integer $a$ with
   $a\equiv0\pmod C$ and $a\equiv1\pmod N$.
   Concretely $a=Cz$, where $1\le z<N$ is the inverse of $C$
   modulo $N$. Thus $0<a<CN$. For $C=1$ this gives $a=1$.
2. Form every actual off-diagonal edge $E_h=ah+1$ and compute
   gcds of distinct edges. If they are all one, return $a$.
3. Otherwise select the first failed pair in a fixed public ordering,
   put $d=\gcd(E_h,E_{h'})>1$, replace $C$ by $Cd$, and repeat.

Absolute values are implicit in integer gcds. Every edge is nonzero:
$a\ge1$ and $|h|>2$ exclude $ah+1=0$. The algorithm never
requires a bound on the number of prime factors as input.

Here are the exact invariants. First $\gcd(d,a)=1$, since every
edge is one modulo $a$. Subtracting the two edge equations gives
$d\mid a(h-h')$, hence

$$
                        d\mid h-h',\qquad \gcd(d,C)=1.
$$

Every new repair factor therefore has prime support disjoint from
all earlier repair factors. It also remains a unit modulo $N$.
Indeed $a\equiv1\pmod N$ gives

$$
                   E_{ij}\equiv r_j-r_i+1\pmod N,
$$

and each of these images is a unit by the retained cross-image
gates. A divisor of such an edge is coprime to $N$. Thus every
inverse in step 1 exists even when $\Delta$ shares factors with
$N$.

The product of all repair factors divides $\Delta$. To prove this,
fix a prime only for the argument. It occurs in at most one repair
factor, because the repair factors are pairwise coprime. Its exponent
there is at most its exponent in the particular difference $h-h'$
divided by that repair factor, and hence at most its exponent in
$\Delta$. Thus at every iteration

$$
                                C\mid\Delta.
$$

This is a proof of an integer invariant, not an instruction to factor
$\Delta$. Since a failed iteration multiplies $C$ by at least
two, there are at most $\lfloor\log_2\Delta\rfloor$ failures.
The loop therefore returns a multiplier with all actual edge gcds
equal to one. It has

$$
                  a<N\Delta,
                  \qquad \mathrm{bitlength}(a)
                           =O(k^4(n+\log k)).
$$

Each iteration uses only polynomially many gcds and one extended
inverse on polynomial-bit integers. The complete repair is
deterministic polynomial work, not a randomized coprimality
assumption. It neither rejects a valid public batch nor needs to
resample one when an edge gcd fails. Proper-gcd exits belong to the
earlier public sampler; valid repair inputs guarantee that the
internal repair divisors are units modulo $N$.

There is also a paid family of multiplier choices. Given an integer
bound $H\ge0$, replace the least-positive choice in each iteration
by

$$
             a=C(z+Nt),\qquad 0\le t\le H,
$$

where $z$ is the same least positive inverse of $C$ modulo $N$.
The value $t$ may be selected by a public rule or fresh public
random coins. Every invariant and the bound on the number of repairs
hold for every such sequence of choices, while
$a<CN(H+1)$. Exact uniform sampling of an individual $t$ uses
polynomial expected work in $\log(H+1)$ by ordinary bounded-integer
sampling. This does not assert a uniform law for the terminal
multiplier, whose repair history may differ, or supply fresh private
roots when an existing public batch is reused.

## 3. CRT completion, certificate and costs

For the returned $a$, put

$$
 E_{ij}=a(w_j-w_i)+1,\quad E_{ii}=1,\quad
 R_i=\prod_j|E_{ij}|,\quad S_j=\prod_i|E_{ij}|,\quad
                       K=\prod_{i\ne j}|E_{ij}|.
$$

All distinct off-diagonal edge moduli are pairwise coprime by the
actual completed gcd tests. They are also coprime to $N$. Acquire
the least positive solution $M$ of the ordinary edgewise CRT:

$$
          M\equiv-aw_i\pmod{|E_{ij}|}\quad(i\ne j),
                   \qquad M\equiv0\pmod N.
$$

Its least modulus is $NK$. The row and column residues agree on
their shared edge because

$$
                  (-aw_i)-[-(aw_j+1)]=E_{ij}.
$$

Consequently $R_i\mid M+aw_i$ and $S_j\mid M+aw_j+1$.
Set

$$
                       A_i=M+aw_i,\qquad B_i=A_i+1.
$$

These are positive, strictly interleaved in the same order as before,
and have images $r_i,r_i+1$. Their cross-product divisibilities
give the exact scalar ideal certificate
$X\in(P_A,P_B)$ and hence $Y^2-1\in(H_A,H_B)$, by the
general block criterion. The nonsingular integral Sylvester solve
acquires $W$ with remainder $Y^2$ on block $A$ and one on
block $B$. Its determinant-one multiplication matrix acquires its
integral inverse. Thus the same common/block exponent lattice
$b\mathbf1+\tau\mathbf1_A$ is actually supplied, including
signed powers at their numerical expansion cost.

There are $O(k^2)$ edges of $O(k^4(n+\log k))$ bits. Hence
$K$, $M\le NK$, and every final coefficient have
$O(k^6(n+\log k))$ bits. All certificate operations have
polynomial dimensions and coefficient heights. Combined with the
constant expected number of public batches and the deterministic
repair bound, this gives complete polynomial expected source work
in $n,k$. It does not promise smaller worst-case bit height than
the lcm source, nor assert that the returned numerical multiplier
is small.

For the optional bound-$H$ choices, the edge bit lengths increase
by $O(\log(H+1))$ and the final coefficient bound becomes

$$
                O\bigl(k^6(n+\log k)+k^2\log(H+1)\bigr).
$$

The complete source work is then polynomial in
$n,k,\log(H+1)$. This separately charges large numerical reseeding
ranges; it does not retain the smaller deterministic height bound
when $\log(H+1)$ is larger.

All repair choices and all CRT choices are public functions of the
published squares. The independent $4^{2k}$ private-root fiber is
therefore preserved, including conditional on repair history and
all previous public failures. The changed acceptance law is explicitly
the conic-pair law conditioned only on the cross-image gates.

## 4. The geometric conditions that remain

The compulsory divisibility
$\mathrm{lcm}(1,\ldots,k(k-1)-1)\mid a$ was deduced for the
old source from its imposed full slope lcm. The repair algorithm
does not impose that condition. Thus the absolute $k\ge64$
nonnegative exclusion based on that lcm cannot be transferred merely
from the earlier construction. The repair does not prove that this
divisibility never occurs in an output; it removes it as a mandatory
source premise.

Other exact geometry survives. For complementary traces, the
interleaved nodes make every Lagrange weight at a $B_i$ positive.
The integral leading coefficient at trace one is a positive integer,
so for odd $r\ge3$ the leading coefficient at trace $r$ is at
least $(\min_i A_i)^{r-1}>1$. The same norm-degree comparison
therefore excludes reducibility for every odd
$1\le r\le2k-3$, $k\ge3$, independently of the multiplier's
height. This uses the acquired integral certificate, not the old
full-lcm rule.

The weaker necessary span bound in the
[interleaved nonnegative analysis](interleaved-complementary-nonnegative-bound.md)
also persists. Define

$$
 \ell=A_1,\quad D=B_k-A_1,\qquad T_k=96k^4(45k^4)^k.
$$

That proof's bound $D<T_k$ uses paired unit gaps, cross-product
divisibility and the compact ruler. Its geometric guard can be
checked anew even when the repair returns $a=1$:

$$
 D=a(w_k-w_1)+1>24Nk>16k^3=2(2k)^3,
                         \qquad D>N.
$$

Here the actual smaller cutoff still implies $N>k^2$. Also
$D<aw_k<16aNk^3$ and

$$
 K=\prod_{i<j}(a^2h_{ij}^2-1)
        >(12aNk)^{k(k-1)}
        >\left(\frac{3D}{4k^2}\right)^{k(k-1)}.
$$

The proof of $D<T_k$ is therefore unchanged for every odd
$3\le r\le2k+1$, $k\ge3$. The adjacent $r=1$
nonnegative exclusion also uses only the paired spacing and remains
valid. In particular the repair does not help a complementary
nonnegative trial whenever $N\ge T_k$.

This supplies a concrete constraint on the next source choices:
nonnegative admission within these labels requires

$$
                              n=O(k\log(k+1)).
$$

Thus $k$ must be at least of order $n/\log(n+1)$; growing
degree is permitted by the existing exact relation readout, so that
necessary size alone is not an exponential-cost obstruction. The
actual returned span can be tested against $T_k$ immediately. An
output with $D\ge T_k$ fails this whole nonnegative route before
any field search. A span below that threshold is only a necessary
condition, not an acquired signature or success guarantee.

## 5. The next admission statement is still arithmetic

The acquired improvement is a broader correlated public source with
complete private fibers and a deterministic polynomial repair of
every accepted batch. It supplies no lower bound on the probability
that its actual multiplier and CRT output have $D<T_k$, much less
that any bounded exponent label and completion passes an eligible
signature or actual generated-rank test. No uniform distribution of
the repaired multiplier or completion parameter is asserted.

For polynomial choices of $k$ and numerical exponent cap, the source
and the existing exact selectors can be charged within a polynomial
whole proposal. To obtain the requested expected
$n^{O(\log^* n)}$ factorer through this route, one would still need
a uniform fixed-input, history-conditional usable-event bound of at
least $n^{-O(\log^* n)}$, with every failed proposal included, or
an actual arithmetic reduction satisfying the established shared
recursion budget. The repair proves neither of these. Its direct
contribution is to remove an unnecessarily strong multiplier rule
while preserving the paid certificate and root law, leaving a
specific span-and-admission question to solve.
