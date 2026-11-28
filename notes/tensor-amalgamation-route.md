# A rank-sensitive profile for tensor amalgamation

A useful tensor invariant must control both the number of acquired affine
pieces and their rank spread. It must also respect shared variables and
charge the work of obtaining each message. The profile below has exact
reduction and join laws. A public balanced-tree contraction satisfying a
specific linear profile recurrence would give a polynomial algorithm;
that recurrence is not proved for the full multiplication family.

## 1. One profile controls both parameters

For a nonempty acquired XOR list on $\mathbb F_2^V$, write
$$
 f(x)=\sum_{i=1}^T[A_i(x)],\qquad r_i=\mathrm{rank}(A_i),\qquad
 R=\max_i r_i,\qquad\Delta=R-\min_i r_i.
$$
Every $A_i$ is a nonempty consistent affine support. Define
$$
 \Phi(f;\mathcal A)=\sum_i2^{R-r_i},\qquad
 S=\sum_i|A_i|=\sum_i2^{V-r_i},\qquad
 \Phi=S\,2^{R-V}.
$$
The list, not just its represented function, is an argument of $\Phi$.
Repeated terms retain their multiplicity until an exact reduction removes
them. Define the profile of the empty list to be zero. Directly,
$$
                  T\le\Phi\le T2^\Delta,\qquad 2^\Delta\le\Phi.
$$
Thus polynomial $\Phi$ controls both supplied list length and spread;
absolute rank may still be proportional to $V$. Adding unused ambient
coordinates changes $S$ and its normalizing power equally, leaving $\Phi$
unchanged. This permits common public variable labels at every join.

An exact two-term affine XOR merge cannot increase $\Phi$. Its new support
has size $|A\mathbin{\triangle}B|\le|A|+|B|$, so total support mass $S$
does not increase. The parent equation rank is at most the larger input
rank under the complete common-hull criterion, so the maximum $R$ also
cannot increase. Therefore $S2^{R-V}$ cannot increase. Deleting cancelling
identical terms has the same property. Rank spread alone lacks this law:
merging two of three point terms into a line increases spread from zero
to one, while their profile remains three.

## 2. Private projection and affine restrictions

For one consistent term on $d$ private bits and retained bits $s$, let
its equation space $E$ have rank $r$. Its retained trace
$P=E\cap\{\text{affine forms supported on }s\}$ has rank $t$.
The private coefficient matrix has rank $r-t$. Hence each feasible
retained assignment has exactly $2^{d-r+t}$ private extensions, and its
feasibility equations are precisely $P$.

Modulo two, only terms with $r-t=d$ survive. Every survivor loses exactly
$d$ equation ranks. For a whole list projected over the same private
coordinates, its new maximum is at most $R-d$, so
$$
 \Phi_{\rm out}
 =\sum_{\rm survivors}2^{R_{\rm out}-(r_i-d)}
 \le\sum_{\rm survivors}2^{R-r_i}\le\Phi_{\rm in}.
$$
Subsequent cancellation or common-hull compression only decreases the
profile further. All incident factors and requested pins must be
consumed before a variable is privately summed; protected factor bits
are retained even when absent from a scope.

Adding $h$ affine pins gives a separate bound $\Phi'\le2^h\Phi$:
each surviving term's rank increases by an amount between zero and $h$,
while the maximum increases by at most $h$. Projection and recompression
then do not increase this bound. Two pins therefore cost at most a factor
four at this supplied-list interface, without requiring new contractions.

If a rank-$h$ core is contained in **every term's** equation space,
substitution subtracts $h$ from each rank and the profile is unchanged.
This is not a monotonicity theorem for every factor touched by global
refresh. Restricting another list by a core $H$ changes each consistent
rank to $r_i-\dim(E_i\cap H)$ in the solved chart. Variation in these
intersection dimensions can increase its profile. Such restrictions and
their resulting profiles must be charged and measured separately.

## 3. Exact join law on the shared interface

Let incoming blocks have disjoint private variables $x,y$ and the actual
shared variables $s$. Pull their equation spaces $E_i,F_j$ back to the
same coordinates $(x,s,y)$. For a consistent pair,
$$
 r_{ij}=r_i+q_j-h_{ij},\qquad h_{ij}=\dim(E_i\cap F_j).
$$
The intersection contains only equations on $s$ and the constant
coordinate. It equals the intersection of the two retained interface
traces, not a projection of arbitrary private equations.

If any consistent pairs exist, let $h_-$ and $h_+$ be the minimum and
maximum such overlaps, and $\omega=h_+-h_-$. If $R_A,R_B$ are incoming
maximum ranks and $R_J$ the raw joined maximum, then
$R_J\le R_A+R_B-h_-$. Consequently
$$
 \begin{aligned}
 \Phi_{\rm raw}
 &=\sum_{\rm consistent\ (i,j)}2^{R_J-(r_i+q_j-h_{ij})}\\
 &\le 2^\omega
       \left(\sum_i2^{R_A-r_i}\right)
       \left(\sum_j2^{R_B-q_j}\right)
   =2^\omega\Phi_A\Phi_B.
 \end{aligned}
$$
No independence of term supports is assumed. Inconsistent pairs are
zero; if every pair is inconsistent the joined profile is zero. Legal
private projection and exact pair compression after this join cannot
increase the raw profile.

The [interface-rank review](tensor-amalgamation-rank-review.md) gives a
public pre-expansion bound on $\omega$. If incoming traces have maximum
ranks $a,b$ and their joint common core has rank $k$, then
$\omega\le\min(a,b)-k$. Gaussian acquisition of those traces and the
core is charged. A small overlap variation alone is insufficient:
the two input profiles still multiply.

[AffineProfilePotential](../formalization/Wimmelbilder/AffineProfilePotential.lean)
checks the supplied numerical profile inequalities: cardinality, uniform
rank drop, surviving subsets/lower maximum, and the consistent-pair join
bound under explicit rank identities. Geometric ranks, support masses,
compiler acquisition and probability are ordinary proofs here.

## 4. Sampling an actual list support with public rank weights

The profile also improves a concrete sampler. Draw uniformly from the
**tagged disjoint union** of the supplied supports: term $i$ has weight
$|A_i|=2^{V-r_i}$. A single uniform integer below $S$ chooses its component
interval and a uniform rank within that affine support. Canonical RREF
gives an affine unranking map. Cumulative interval lengths have only
$O(V+\log(T+1))$ bits; their acquisition is polynomial in the supplied
list. Exact rejection sampling needs fewer than two random-word proposals
in expectation. No union cardinality or factorization oracle is used.

The resulting point law is
$$
                    \Pr(X=x)=\frac{\#\{i:x\in A_i\}}{S}.
$$
Evaluate the full XOR $f(X)$, rather than accepting membership in the
chosen component. If $f$ is nonzero, it has Boolean degree at most $R$.
The elementary minimum-weight bound gives at least $2^{V-R}$ nonzero
values; see the induction in
[affine-core acquisition](affine-core-acquisition-path.md). Therefore
$$
                         \Pr(f(X)=1)\ge1/\Phi.
$$

If a proper affine space $H$ is spanned by previously accepted points
and does not yet contain the support, choose an affine form $\ell$
vanishing on $H$ but not on the whole support. The nonzero polynomial
$f\ell$ has degree at most $\min(V,R+1)$. The same point law yields
$$
                 \Pr(f(X)=1,\ X\notin H)\ge1/(2\Phi).
$$
This holds conditionally on every preceding history with fresh draws.
For $0<\delta<1$, stopping after
$$
       M=\left\lceil2\Phi\log\frac{V+2}{\delta}\right\rceil
$$
consecutive failures at any hull stage recovers the actual affine hull
with probability at least $1-\delta$, in at most $(V+2)M$ draws. There
are at most $V+1$ successful enlargements; union-bound the false-stop
probabilities over at most $V+2$ stages. The empty input list is immediate
zero; a nonempty list representing zero returns the empty hull exactly.

Including rank-weight preparation, full-list evaluation and hull updates,
a conservative expected bound is
$$
 \widetilde O\!\left(T\Phi(V+1)^3
                         \log\frac{V+2}{\delta}\right),
$$
plus acquisition of the supplied list itself. Since $T\le\Phi$, polynomial
profile suffices for this local sampling task. Sampled-hull equations
are correct on the probability event, not individually certified rows.
A final factor remains subject to integer divisibility verification.
No sampler implementation or factor-success rate is claimed here.

## 5. Complete affine bundles can collapse a block before enumeration

Suppose a public block certificate gives its **complete joint family**
as one affine system
$$
                         A x+D z=b,
$$
where $x$ is retained and $z$ includes all selectors and private coordinates
to be summed. Every relevant pin or equality between selectors is already
included. Gaussian elimination gives zero if the system is inconsistent;
otherwise each feasible $x$ has $2^{\dim z-\mathrm{rank}D}$ extensions.
In parity a nontrivial kernel makes the whole message zero. If $D$ has
full column rank, the result is the one affine consistency support
$[Ax-b\in\mathrm{im}D]$. Its nonempty output profile is one, regardless
of the number of latent selector assignments.

A shared selector is one coordinate in this matrix. Two separately
conditioned factors do not acquire independent copies of it. Additional
joint selector equations are appended to the same system before summation.
Boundary pins are retained or included; a later pin on an already summed
selector cannot be recovered from the collapsed message alone.

The [affine bundle identity](../formalization/Wimmelbilder/AffineBundleCount.lean)
checks a supplied fiber-multiplicity interface. Constructing the block
certificate is a substantive acquisition step. Having an affine support
for each separately fixed selector is insufficient: its coefficients may
depend on the selector, making the joint system bilinear. Multiple
certified bundles may still be useful, but their number, output ranks,
acquisition and joins must all enter the profile/work ledger.

## 6. A precise public family theorem

Fix one public length class and a public binary contraction tree for
its source factors. Keep a common original-variable labeling. Every
shared original wire remains on a block boundary until its last outside
occurrence has been consumed; each private coordinate is summed exactly
once, and protected factor coordinates are never privately summed.
Unused private coordinates also belong to this domain ledger and cannot
silently disappear. This avoids incompatible child charts and independent
copies of shared selectors.

Suppose there are $I$ polynomially acquired source factors, at most $V$
original variables, leaf profiles at most $L$, and tree height $H$. Let
the **stated public normalizer**, after each join and its legal private
projection, actually acquire outputs satisfying
$$
                    \Phi_{\rm out}\le C(\Phi_A+\Phi_B)
$$
for a fixed constant $C\ge1$. This is a property of its acquired outputs,
not of an existential smallest representation. Then every message has
$$
                           \Phi\le B:=C^H I L.
$$
The proof expands the additive recurrence down the tree. If
$H=O(\log I)$ and $I,V,L$ are polynomial in input bitlength, $B$ is
polynomial. A polynomially growing $C$ is not automatically enough:
$C^{O(\log I)}$ can be quasipolynomial. More generally, a polynomial
bound on the product of the actual amplification factors along every
root-to-leaf path suffices.

Since $T\le\Phi$, each raw binary join generates at most $B^2$ terms.
Private affine projection and pair compression never increase that term
count. The explicit Gaussian normalizer costs
$\widetilde O(T_0^2(V+1)^3)$; allowing up to $V$ private projections and
recoalescences at a node gives the safe total bound
$$
                    \widetilde O\bigl(I B^4(V+1)^4\bigr)
$$
plus source/preprocessing and any separately acquired block certificate.
This is a concrete polynomial algorithm under the stated profile law.
High absolute equation ranks are allowed; a polynomial-size list can
always use Gaussian pair search instead of an exponential signature index.

There is also a sufficient conditional-mean version. Suppose the ideal
exact node algorithm has a uniform polynomial work bound in its supplied
list sizes and $V$, and, conditional on the acquired children and all
old history,
$$
        \mathbb E[\Phi_{\rm out}\mid\text{history}]
                          \le C(\Phi_A+\Phi_B).
$$
Leaf profiles are bounded by a supplied $a$, and $C\ge1$ is a supplied
constant. Every node then has expected profile at most $M_0=aIC^H$.
For at most $m\le2I-1$ nodes choose $B=\lceil2mM_0\rceil$. A union
of Markov bounds gives probability at least one half that every ideal
node profile is at most $B$, with no independence between nodes required.

A capped trial uses the same public algorithm and randomness, stopping
only after a completed node whose profile exceeds $B$. Until that stop,
both child lists have at most $B$ terms, so completing the node costs the
known polynomial amount even if its resulting profile is very large.
The profile itself is computed with polynomial-bit integers. Coupling
to the ideal tree proves success of all node computations with probability
at least one half. For all public length classes, use the total leaf/node
counts of their forest in the same budget. If complete exact contraction
and readout yield a factor in at least one class, fresh full-trial restarts
have expected at most two trials and polynomial expected total work.
Unbounded search for a favorable normalization is excluded by the node
work hypothesis; a small conditional output mean alone does not pay for
that search. These mean-profile premises remain unproved for multiplication.

The witnessed carry source has at most four affine pieces per scalar
source row, each with at most three equations, hence leaf profile at
most 32 before further exact reductions. Its size and variable count
are polynomial. What is unproved is the displayed **additive profile
law**, or an adequate fixed-input expected-work/success substitute, for
a public arithmetic contraction procedure. A few low-profile endpoints
or a favorable private order do not prove it.

## 7. Actual carry blocks and the next closure question

For one carry row write
$$
                 2D+\nu=C+\sigma a,\qquad
                 \sigma=\nu+(C\bmod2)\pmod2,
$$
with odd multiplicand $a$ and the declared binary widths. The entire
$\sigma=0$ branch is already an affine block: $C_0=\nu$,
$D_i=C_{i+1}$ for lower output bits, and the highest output bit is zero.
This identity acquires that joint branch without independent choices
for every bit gate. It is an exact constructive compression of one
cofactor, not a useful-frequency theorem for the whole multiplication.

The $\sigma=1$ branch is addition and is generally not affine while
both $a$ and $C$ remain live. For width three and $\nu=0$, use odd
leading-one $a\in\{5,7\}$ and $C\in\{1,3\}$. The four output words
$D=(C+a)/2$ are respectively $3,4,4,5$. Their input words form an affine
parallelogram, but the XOR of the four output words is $6\ne0$.
Thus this complete branch cannot be one affine graph or the nonzero
parity output of one jointly affine private-selector bundle. This is
an elementary algebraic example, not a factor experiment or a general
representation lower bound.

Consecutive carry blocks share the multiplicand and an entire carry
word, not only the low bit used by the selector. The concrete next
question is whether an acquired partition into joint bundles or another
exact block representation keeps the normalized output profile additive,
or keeps its path amplifications polynomial, after summing genuinely
private carries. The zero-selector cofactor supplies one closed piece;
the remaining addition branch identifies where a stronger certificate
is needed. Merely duplicating selectors or forgetting carry-range
constraints changes the arithmetic problem.

One concrete public schedule to test is a balanced tree over a declared
ordering of the source constraints. On a fixed global coordinate chart,
record each private variable's first and last incident constraint. For a
contiguous block, it may be summed exactly when both positions lie inside
the block and it is not protected. A child retains variables also used
by its sibling or any outside constraint. This gives legal private sets
without assuming a small separator. Record acquired trace ranks, profiles,
the overlap-variation bound and the actual ratio
$\Phi_{\rm out}/(\Phi_A+\Phi_B)$ with every node's complete work.
This is a future implementation protocol, not a reported experiment.

Finally the profile must control **local acquired messages**, not a
mandatory global expansion. For
$f=\prod_{k=1}^m(1+x_k y_k)$, degree $2m$ and support size $3^m$ force
any affine XOR list to have $\Phi\ge3^m$: its maximum rank is at least
the function degree, and its support mass is at least $|\mathrm{supp}f|$.
Yet if these disjoint pairs are private, each local parity sum is
$3\bmod2=1$, so legal local elimination returns one in $O(m)$ work.
This positive example explains why amalgamation and early private sums
matter; it makes no obstruction claim about carry tensors or factoring.

The separately supplied [finite profile controls](../code/check_affine_profile.py)
and [saved checks](../code/results/affine-profile-controls.json) test the
rank/merge/projection and sampling inequalities on bounded examples.
They are not a proof of the arithmetic additive-profile premise.
