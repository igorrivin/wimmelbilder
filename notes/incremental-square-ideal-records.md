# Incremental square-norm records with explicit square ideals

This explicit variant of the [incremental field-record compiler](incremental-field-records.md)
acquires square-valued integer records and, in the final monic field,
an invertible square-root ideal for each record in the written order.
It uses a supplied complete integer factorer $`A`$ on explicitly bounded
operands, shorter than the input for fixed polylogarithmic batch sizes
at all sufficiently large guarded inputs.
The retained objects during extension are points, exact values and factor
lists; the polynomial changes, and ideal certificates are computed in the
final field. No local-square, unramified-at-two, useful-kernel-frequency
or complete factoring-exponent conclusion is asserted.

## 1. Acquire one mod-8 residue-cell batch

Use the rational source and finite guards of baseline Section 5. Let $`n`$
be the bit length of the odd composite input $`N`$, $`p`$ its known top parent,
and $`V`$ the coordinate bound. Keep one environment $`E=(r_0,Q)`$ throughout.
On the proved common good-environment event, the actual equal-mass padded
proposal universe $`\Omega`$ and its eligible subset $`\mathcal E`$ satisfy

$$
T=|\Omega|\ge V^2/(256p),\qquad A=|\mathcal E|\ge T/n^2.
$$

Padding failures are never eligible. The inherited rational predicate
includes primitivity and denominator roughness, hence odd denominators
once its cutoff is at least two. Impose the executable guards

$$
m\le n^2,\qquad V\ge32p,\qquad V\ge8,\qquad
V^2\ge65536pm n^2.
$$

Thus $`A\ge256m`$. Partition $`\mathcal E`$ by $`(a\bmod8,b\bmod8)`$ into
at most 64 cells of occupancies $`A_j`$. Cells with $`A_j\lt A/128`$ contain
fewer than $`A/2`$ eligible points. Make at most $`n^3`$ completed proposals
to obtain a first eligible selector; otherwise restart the environment.
Discard its identity and retain its cell. Conditional on obtaining it,
the selector is uniform on $`\mathcal E`$, so $`A_j\ge A/128`$ with
probability at least $`1/2`$.

Acquire $`m`$ distinct eligible points in this cell, allowing $`n^3`$
completed proposals at each stage. Reject other cells and duplicates.
In a good cell at least $`A/128-m\ge A/256`$ eligible points remain,
so each proposal has new-acceptance mass at least $`1/(256n^2)`$.
The selector cap fails with probability at most $`e^{-n}`$; conditional
on a good cell the batch caps fail with probability at most
$`m e^{-n/256}`$. Thus an entire epoch succeeds with probability bounded
below by a positive constant eventually. Bad environments and cells
still cost at most $`(m+1)n^3`$ complete predicate calls. The baseline's
independent finite-input fallback covers the finitely many exceptions;
$`m\le n^2`$ leaves only finitely many batch lengths at those sizes.
No good-environment or good-cell membership test is needed.

For a fixed environment, the selector gives cell $`j`$ weight $`A_j/A`$.
If $`a_j`$ is its capped batch-completion probability, final cell weights
are proportional to $`A_j a_j`$. Conditional on that cell and completion,
the ordered tuple is uniform without replacement in it. These laws
refer to the unpreempted experiment; actual factor exits are coupled
successes, without an asserted uniform nonfactor posterior.

The resulting primitive points $`P_i=(a_i,b_i)`$ have odd $`b_i`$, common
mod-8 coordinates and $`|a_i|,b_i\le V`$. Apply the baseline's strict
size and gcd gates to $`b_i`$, $`G(P_i)=Qa_i-r_0b_i`$ and every nonzero
$`D_{ij}=b_i a_j-a_i b_j`$. Distinct primitive points with positive
denominators have nonzero determinants. All tested absolute values
are below $`N`$, so a nonunit gcd is a proper factor. One may explicitly
test $`2V^2\lt N`$; it holds eventually at the endpoint scale. On the
continuing branch all these quantities are $`N`$-units.

## 2. Factor the short support and construct compatible square targets

Factor each $`b_i`$ and $`|D_{ij}|`$ with $`A`$. Their sizes are at most
$`V`$ and $`2V^2`$. Shared primes and multiplicities are retained exactly.
For the scalar repair below, sieve the primes at most $`m`$ and test
them against $`N`$, returning a proper factor if one divides $`N`$. Put

$$
Z=2\prod_i b_i\prod_{i\lt j}|D_{ij}|
       \prod_{\ell\le m,\ \ell\ \mathrm{prime}}\ell.
$$

Its factorization is assembled from those separate records; $`Z`$ is
never passed as a new factorer operand. Its last product costs
$`O(m\log(m+1))`$ bits and is optional if the scalar repair is omitted.
Here it is included, and $`\gcd(Z,N)=1`$.

Choose even $`d\ge m+2`$ and acquire the baseline's homogeneous monic
$`F`$, irreducible modulo two, with $`F(E)=0\pmod N`$. Use the least power
of two at least $`m+2`$, so $`m+2\le d\lt 2(m+2)`$. The rational source's
odd shape parameter $`d_0\asymp\sqrt{n/\log n}`$ controls its point
geometry only: no polynomial or coefficient law from that source is
retained, and there is no requirement $`d\ge d_0`$. The explicit
binary-field construction supplies the new irreducible reduction.

Suppose the first $`i-1`$ values are $`s_j^2`$, with $`s_j>0`$ and
$`\gcd(s_j,ZN)=1`$. Define the acquired factored moduli

$$
\ell_i=\prod_{j\lt i}D_{ji},\qquad M_i=2b_i|\ell_i|,
\qquad T_i=M_i\prod_{\ell\mid Z,\ \ell\nmid M_i}\ell,
$$

where the last product uses distinct primes. The current $`F(P_i)`$
has an acquired unit square root modulo $`M_i`$, as follows.

For odd $`\ell\mid b_i`$, primitivity and monicity give
$`F(P_i)=a_i^d\pmod\ell`$, with explicit nonzero root $`a_i^{d/2}`$.
Otherwise choose $`j\lt i`$ with $`\ell\mid D_{ji}`$. Then $`b_j`$ is also
a unit modulo $`\ell`$, since primitivity would otherwise force both
coordinates of $`P_j`$ to vanish. The two vectors are proportional by
$`\lambda=b_i/b_j`$, so homogeneity gives
$`F(P_i)=\lambda^d s_j^2\pmod\ell`$, with explicit nonzero root
$`\lambda^{d/2}s_j`$. Thus no finite-field square-root search is needed.
Derivative-unit Hensel lifting supplies a root to the full exponent in $`M_i`$.
Overlapping factors cause no conflict: only the residue-field square
condition is needed before lifting to the summed exponent.

At stage one, $`v_2(M_1)=1`$ because $`b_1`$ is odd, and the irreducible
reduction gives odd $`F(P_1)`$. At every later stage the common mod-8
cell and preserved first value give

$$
F(P_i)=F(P_1)=s_1^2=1\pmod8.
$$

Successive bit lifting therefore supplies a root at every required
power of two. All local-root operations have deterministic polynomial
work in the acquired prime-power bit lengths once the factor records
are supplied.

Combine those roots by CRT, imposing additionally $`s_i=1\pmod\ell`$
at each prime of $`Z`$ not dividing $`M_i`$. This gives $`0\lt s_i\lt T_i`$,
$`s_i^2=F(P_i)\pmod{M_i}`$ and $`\gcd(s_i,Z)=1`$. Test $`\gcd(s_i,N)`$;
a proper gcd exits. If it is $`N`$, test $`s_i+T_i`$ instead. Since
$`T_i`$ is an $`N`$-unit, this returns a factor or acquires

$$
0\lt s_i\lt 2T_i,\qquad \gcd(s_i,ZN)=1.
$$

In particular no congruence modulo $`N`$ is added to the short CRT modulus.
Factor this actual $`s_i`$ with $`A`$, obtaining the factor list for
$`v_i=s_i^2`$ by doubling exponents. The integer
$`t_i=(s_i^2-F(P_i))/(2b_i\ell_i)`$ then drives the baseline's explicit
update $`F\mapsto F+2t_iLYS`$. Its acquired seed preserves the old
values, monicity, degree, reduction modulo two and public root, and
sets the new value to $`s_i^2`$. No old integer record is refactored.

## 3. Simultaneous derivative gates with one scalar

After all extensions, use the baseline's correction
$`2c_0G L_mY^{d-m-1}`$ to acquire $`f'(x_0)=1\pmod N`$, where
$`L_m=\prod_i(b_iX-a_iY)`$ and $`x_0=r_0/Q\pmod N`$.
Let $`R=\mathrm{rad}(\prod_i s_i)`$, acquired from their factor lists.
Each prime $`\ell\mid R`$ exceeds $`m`$ and is coprime to $`2N`$, all
$`b_i`$ and all $`D_{ij}`$. For each $`i`$ with $`\ell\mid s_i`$, put
$`z_i=a_i/b_i\pmod\ell`$. In the family

$$
F_c=F+2cN L_mY^{d-m},\qquad
f_c(T)=f(T)+2cN\prod_j(b_jT-a_j),
$$

the derivative at $`z_i`$ has scalar slope
$`2Nb_i\prod_{j\ne i}(b_jz_i-a_j)`$, a unit modulo $`\ell`$.
There are at most $`m`$ forbidden residues of $`c`$. Since $`\ell>m`$,
testing $`0,\ldots,m`$ finds a permissible one, even when different
$`s_i`$ share this prime. CRT gives $`0\le c\lt R`$ satisfying every such
gate; use $`c=0`$ when $`R=1`$.

This correction preserves all targets, irreducible reduction, monicity
because $`d-m\ge1`$, and the entire polynomial modulo $`N`$, including
its derivative there. It acquires $`f'(a_i/b_i)\ne0\pmod\ell`$
for every prime $`\ell\mid s_i`$. No disjointness of target supports
or degree bound $`d\ge2m`$ is needed.

## 4. Explicit square-root ideals in the written order

For the final $`f`$ put $`K=\mathbb Q[T]/(f)`$, $`\alpha=T\bmod f`$ and
$`\mathcal O=\mathbb Z[\alpha]`$. Monicity and the targets give
$`\xi_i=a_i-b_i\alpha`$ with $`\mathrm{Nm}(\xi_i)=s_i^2`$.
Acquire $`q_i\in[0,s_i^2)`$ with $`b_iq_i=a_i\pmod{s_i^2}`$, using
$`\gcd(b_i,s_i)=1`$; for $`s_i=1`$ take $`q_i=0`$. Then
$`b_i^df(q_i)=F(P_i)=0\pmod{s_i^2}`$, so $`s_i^2\mid f(q_i)`$.
Set $`\tau_i=\alpha-q_i`$ and

$$
\mathfrak A_i=(s_i^2,\tau_i),\qquad \mathfrak J_i=(s_i,\tau_i).
$$

The principal-ideal identification is constructive. If
$`f(T)=\sum_{k=0}^d f_kT^k`$, the divided difference

$$
W_i=\sum_{k=1}^d f_k b_i^{d-k}
       \sum_{j=0}^{k-1}a_i^{k-1-j}(b_i\alpha)^j
$$

satisfies $`\xi_i W_i=F(P_i)-b_i^df(\alpha)=s_i^2`$.
Writing $`a_i-b_iq_i=k_i s_i^2`$ also gives
$`b_i\tau_i=k_i s_i^2-\xi_i`$. Thus $`s_i^2`$ and $`b_i\tau_i`$
belong to $`(\xi_i)`$; Bezout for $`b_i,s_i^2`$ puts $`\tau_i`$ there.
Conversely $`\xi_i=k_i s_i^2-b_i\tau_i\in\mathfrak A_i`$.
This proves $`\mathfrak A_i=(\xi_i)`$ with explicit generators.

Integer Taylor division supplies $`H_i`$ with

$$
0=f(q_i)+f'(q_i)\tau_i+\tau_i^2H_i(\alpha).
$$

The first and last terms belong to $`\mathfrak J_i^2`$, as does
$`s_i\tau_i`$. The derivative gates give $`\gcd(s_i,f'(q_i))=1`$;
its Bezout identity therefore puts $`\tau_i`$ in $`\mathfrak J_i^2`$.
The reverse inclusion follows from the product generators, proving

$$
\mathfrak J_i^2=\mathfrak A_i=(\xi_i).
$$

The fractional ideal $`\xi_i^{-1}\mathfrak J_i`$ is its explicit
inverse. This proves invertibility in the written order, without a
maximal-order computation or an index-prime hypothesis. The displayed
identities and ideal bases have polynomial written size and verification
work. The public simple map $`\alpha\mapsto x_0\pmod N`$ remains legal,
and $`\xi_i`$ maps to the acquired unit $`G(P_i)/Q`$.

## 5. Complete component cost and the retained distinction

From the actual moduli,

$$
\log_2T_i\le1+\log_2b_i+\sum_{j\lt i}\log_2|D_{ji}|
                   +\log_2\mathrm{rad}(Z).
$$

Hence every selected $`s_i`$ has
$`B_s=O(m^2\log(2V)+m\log(m+1))`$ bits. There are $`O(m^2)`$ initial
calls on at most $`1+2\log_2V`$ bits and $`m`$ calls on at most $`B_s`$
bits. No freshly expanded polynomial value, large CRT coefficient or
field discriminant is factored. Section 1 charges rejected proposals
and failed environments as well as the successful batch.

The larger targets still give polynomial coefficient height. With
$`H=\|F\|_1\ge1`$ and $`S_{\max}=\max_i s_i`$, the exact quotient gives
$`2|t_i|\le S_{\max}^2+HV^d`$. The baseline's bounds on $`L,S`$ therefore
bound each log-height increase by
$`O(B_s+n+d\log(2\max(V,M)))`$, where $`|r_0|,Q\le M`$.
There are at most $`m\le d`$ extensions. The last scalar repair has
coefficient norm at most $`2NR(2V)^m`$, with
$`\log R\le\sum_i\log s_i`$. Taylor, divided-difference and ideal
certificates consequently retain polynomial written work and height.

Combining with the endpoint rational source yields a polynomial $`P`$
and an absolute $`C`$ such that

$$
\mathbb E W_{\mathrm{square\ records}}^{A}(n,m)
\le P(n,m)\left(1+\overline T_A\left(
C\bigl((m+1)^2\lceil\sqrt{n\,\operatorname{bitlength}(n)}\rceil
 +m\log_2(m+1)\bigr)\right)\right).
$$

Here $`\overline T_A(s)`$ bounds mean complete-factorer time on all
inputs of at most $`s`$ bits. Condition before each call, when its operand
is fixed; this pays adaptive targets without a runtime/output independence
assumption. For fixed polylogarithmic $`m`$, operands have $`n^{1/2+o(1)}`$
bits. This is a component bound, not a complete-factorer recurrence.

All choices are public and preserve any supplied private root fibers
conditional on the public transcript. They create no new independent
saved-seed directions: incidence is inherited from the rational source.
The ideal equalities control neither real signs nor local square classes,
in particular at two, and give no useful global-square rate.

Earlier [joint determinant sources](shared-determinant-even-ideal-source.md)
already acquired square ideals. Here old integer values and factor records
remain fixed during each new extension using shorter factorer operands;
the final ideal certificates are recomputed in the resulting field. The
[frozen incremental module](../formalization/Wimmelbilder/IncrementalFieldRecords.lean)
checks baseline seed/update/parity/monicity algebra. The
[Taylor ideal lemma](../formalization/Wimmelbilder/IncrementalSquareIdeal.lean)
checks the two-generator square equality from Taylor and Bezout equations.
Batch acquisition, local roots, scalar selection, principal identification,
invertibility and the complete component cost remain ordinary proofs.

The one-claim pinned target passed without warnings, using only the
standard three axioms and all nine pinned dependencies. Source SHA-256:
`d0b27912622305840c4a729a63aae5018e649106940cacf69a1844fa5124f2d8`.
Log `/private/tmp/wimmelbilder-incremental-square-ideal-first-check.log`,
SHA-256 `a48abd8ce4e3b0533e73ca35551a3ba3880d7d68f46200c0cbf5bdf5e9831c55`.
