# What remains to prove polynomial expected work

For the relation-based route, the decisive unresolved statement is an acquisition theorem, not a certificate-size or verification theorem. The repository now proves how sufficiently frequent positive relations for fresh uniform units would yield expected-polynomial factoring. It does not yet construct a source with that frequency on every promised semiprime. The current counting target is weaker than full counting modulo four: deterministic bit isolation reduces factoring to at most $2n-1$ parity queries, each with at most two unary pins on the original proper-factor network. An exact polynomial evaluator is available for supplied affine-parity networks, but constructing a suitable arithmetic representation remains open. A separate direct-search route now enumerates only the affine projection onto the first factor; it need not solve every pinned counting instance.

This note reviews that implication, the exact contributions of the current algebraic constructions, and the next arithmetic statements worth trying to prove. It concerns distinct odd semiprimes $N=pq$, with $n=\operatorname{bitlength}N$. Even and square semiprimes admit separate elementary preludes. No claim about arbitrary-composite recognition follows merely from this promised search problem.

## Current construction roadmap

The [adaptive roadmap](adaptive-critical-path.md) records the current
tensor-first discussion, exact next checkpoints, required measurements,
and the evidence that redirects acquisition, representation or sampling.
It supplements the detailed route inventory below.

```mermaid
flowchart LR
    N["Public N; sample length class and presentation"] --> Q["Direct quadratic circuit; retain full low space"]
    Q --> S["Least L-stable space: polynomial inference"]
    S --> U["OPEN: useful projected rank with sufficient probability"]
    U --> F["Enumerate projected candidates; verify divisor"]
    Q --> T["Alternative OPEN target: full or boundary flatness"]
    T --> C["Exact quotient repair and solution readout"]
    C --> F
    N --> A["Alternative: acquire an exact arithmetic DAG"]
    A --> R["Two forward/reverse evaluations and readout"]
    R --> F
```

For the current quadratic route, the missing theorem concerns the rank
reached on arithmetic inputs, or its useful probability under a public
presentation law. The active-column representation, monitored readout and
[affine compression](affine-worklist-compression.md) preserve the stated
completed-space semantics; they do not supply this law. The
[boundary-dual criterion](boundary-moments-and-flatness.md) isolates a
stronger sufficient hypothesis. The new
[flat-quotient completion](flat-quotient-completion.md) removes stability
from the other sufficient premise: any sound flat space containing the
original equations can be completed and read out in polynomial work.
Acquiring flatness remains open and is stronger than the primary target
of logarithmic projected rank or a polynomial trial cost/success ratio.
The [fixed-degree extension](degree-flat-completion.md) now completes
a supplied flat space at every fixed Boolean degree, with all degree
dependence explicit. The [boundary-only version](boundary-quadratic-projection.md)
is another sufficient condition: it can have large affine rank but only polynomially
many quadratic candidates. It is incomparable with small initial affine
rank, and does not require candidates to extend to internal wires.

For the alternative contraction route, public acquisition with a sufficient
cost law remains unresolved. Graph indices, intermediate tables and full
tapes are charged. The full two-solution tensor has rank at most two,
whereas literal carry-window keys can remain exponentially numerous;
acquiring a useful exact aggregate is still a separate construction.

| Alternative route | Acquired result | Missing quantitative statement |
|---|---|---|
| Arithmetic DAG / semantic aggregation | Exact residue compiler and linear coefficient-cost reverse readout | Polynomial expected total acquisition and evaluation, or a polynomial useful-trial ratio |
| Projected divisor candidates | Sound affine images, retained internal equations, exact candidate checks and completion of a supplied flat space | Useful low projected rank, sufficient flatness acquisition, or uniform completed-update progress at its conditional cost on a factor-containing class |
| Verified positive relations | Selection-safe completion and independent halving readout | A public relation source with sufficient accepted mass at its actual cost |

For fresh direct-factor trials the common sufficient target is
$\mu_N/s_N\le n^C$ on every promised fixed input. These routes are
alternatives; a theorem for one need not solve the others.

The next bounded milestones are now explicit in the
[eligible-cubic implementation plan](eligible-cubic-implementation-plan.md).
Sharing one globally reduced basis yields a reviewed
$\widetilde O(IC_3^2+V^9)$ work and
$\widetilde O(IC_3+V^6)$ storage bound. Its restricted-kernel lemma is
Lean-checked; 46,900 primitive updates pass on 817 matrices. The remaining
engineering stages are the persistent engine with complete certificates
and resource states, followed by the fixed four ambient continuations.
No favorable outcome is presumed for those runs.

The first tensor-sharing milestone is already complete:
[two acquired cubic constraints](shared-boundary-tensor.md) contract
through a common three-bit separator using two eight-entry tables.
Their exact joint count is 84 from 64 local evaluations and eight
products. This demonstrates actual reuse once; it is not yet a factor
readout. The next tensor question is how the retained representation
grows as further arithmetic constraints are incorporated. A calendar
estimate for the general acquisition/probability theorem is not justified
by completing either of these bounded milestones.

## 1. The sufficient algorithmic statement

There must be **one public, uniform algorithm**, with no factor-dependent advice, and fixed polynomial bounds. Given $N$, a fresh uniform unit $u\bmod N$, and its own bounded state, it must do polynomial bit work and return one of:

- a checked proper factor of $N$;
- a positive integer $M$, of polynomial bit length, with the verified identity $u^M=1\pmod N$;
- failure.

For every promised input, the probability of either useful output must be at least a known usable lower bound $\rho\ge n^{-d}$, for a fixed $d$. A stateless algorithm with fresh independent attempts suffices. If state is retained, the same work, state-size and probability bounds must hold **conditional on every old history at which the next attempt begins**. Averaging over favorable histories or conditioning on resource completion is insufficient.

A returned factor can be converted, on this promise, to the positive relation $M=(p-1)(q-1)$. Thus allowing direct factors does not weaken the reduction. It does preserve potentially useful exits that a relation-only analysis could miss. Zero is never an acceptable exponent. All construction, parameter search, quotient acquisition, output writing and verification costs count toward the attempt bound.

Exact uniform units can be sampled by raw sampling in $1,\ldots,N-1$ and gcd rejection. Proper raw gcds can be retained. On distinct odd semiprimes the unit fraction exceeds $1/2$; expected sampling work is polynomial. These internal sampling rejections are different from unsuccessful acquisition attempts.

The word **uniform** has two roles that should not be conflated: the acquisition algorithm is one algorithm for all inputs, and its fresh source has the specified uniform distribution. A relation accepted from that source need not retain a uniform conditional distribution.

## 2. The established route from acquisition to factoring

The bounded-work interface above does not exclude a variable-cost
expected-time construction. With mean attempt cost at most $M$ and
acceptance probability at least $\rho$, a clock at
$\max(1,\lceil2M/\rho\rceil)$ retains
acceptance probability at least $\rho/2$, by the
[cost-truncation argument](expected-weighted-search.md). Output writing,
verification and state semantics remain charged. Alternatively, a direct
factor source with fresh trials has restart expectation $\mu_N/s_N$;
cost and success within a trial may be correlated. These are sufficient
routes to the same expected-polynomial goal, not a requirement that
every random run finish quickly.


The detailed proof and costs are in [polynomial-reduction.md](polynomial-reduction.md). Its construction is explicit:

\[
B=\lceil2/\rho\rceil,\qquad t=\lceil\log_2(4n)\rceil,
\qquad K=\operatorname{lcm}(M_1,\ldots,M_t)(B!)^n. \tag{1}
\]

Obtain $t$ verified accepted relations, then test $K$ on a new independent uniform unit, retaining a proper endpoint gcd and otherwise using ordinary halving when the endpoint is one.

For a required prime $r\mid p-1$, a uniform cyclic coordinate fails to contain the full $r$-primary order with probability exactly $1/r$. Since acceptance has conditional probability at least $\rho$, the probability that an accepted relation omits that primary component is at most $1/(r\rho)$. This is a ratio bound, not an independence assertion. It remains valid for the next acceptance after a random waiting time by summing over possible preceding histories.

For $r>B$, the conditional omission probability is at most $1/2$. After $t$ acceptances it is at most $2^{-t}$, without independence between accepted outputs. A union bound over fewer than $2n$ required prime occurrences gives full large-prime coverage with probability at least $1/2$. The explicit factor $(B!)^n$ supplies the small primary parts. Therefore $K$ annihilates both local unit groups with probability at least $1/2$.

A fresh independent unit yields a factor by halving with probability at least $1/2$ for every such group annihilator. A block consequently succeeds with probability at least $1/4$, conditional on the history before the block. Incorrect guesses of full coverage remain harmless: endpoint checks and gcds keep all outputs sound.

If accepted exponents have at most $L$ bits, acquisition work is bounded by $P(n)$, and the rational $\rho$ has $w$ encoding bits, set

\[
b=\lceil\log_2(B+1)\rceil,\qquad H=tL+nBb+2.
\]

One safe expected block-cost bound is

\[
W=O\!\left(w^2+\frac t\rho(P(n)+Ln^2+n^3)
 +t^4L^3+(nBb)^2+H^2+Hn^2+n^3\right). \tag{2}
\]

The total expectation is at most $4W$: condition on reaching each block before charging its expected cost, then sum the geometric reach probabilities. Cost need not be independent of success. Numerical $B$, factorial construction, lcm growth and exact uniform sampling are included. Polynomial $P,L,1/\rho,w$ therefore suffice.

This implication is substantial, but its premise is not known. Conversely, a Las Vegas factor finder with a uniform known expected polynomial bound can be clocked at twice that bound; Markov's inequality gives a checked factor with probability at least $1/2$. Returning $(p-1)(q-1)$ then satisfies the acquisition interface. Thus the two promised search tasks are equivalent under the stated randomized expected-polynomial reductions. Reformulating acquisition as a graph or matrix certificate does not, by itself, move it closer to a general solution.

## 3. Which parts have actually been formalized?

| Dependency | Checked Lean content | Mathematical work not supplied by that check |
|---|---|---|
| Short certificates | [RelationExistence](../formalization/Wimmelbilder/RelationExistence.lean) proves a positive relation bounded by finite-group cardinality. | Efficiently finding it. |
| Completion | [SupportSaturation](../formalization/Wimmelbilder/SupportSaturation.lean), [ResidualAnnihilator](../formalization/Wimmelbilder/ResidualAnnihilator.lean), and [SmallPrimeCompletion](../formalization/Wimmelbilder/SmallPrimeCompletion.lean) prove deterministic divisibility/annihilation implications. | Acquiring the required support or cyclic relation. |
| Selection-safe probability | [PrimeDeficiencyProbability](../formalization/Wimmelbilder/PrimeDeficiencyProbability.lean) and [AcceptedBatch](../formalization/Wimmelbilder/AcceptedBatch.lean) prove finite counts, conditional inequalities, survival and union-bound algebra. | Their connection to the full random-waiting protocol, the halving law and the bit-cost theorem (2), presently proved in prose. |
| Graph and spectral compilation | [PowerPermutationCertificate](../formalization/Wimmelbilder/PowerPermutationCertificate.lean), [VariablePowerCycle](../formalization/Wimmelbilder/VariablePowerCycle.lean), and [RootedRelationGraph](../formalization/Wimmelbilder/RootedRelationGraph.lean) prove supplied-edge/cycle certificates, including unreduced root-path joins and commutative defects. | Finding useful edges, the spectral matching/lifting argument, and the graph implementation's cost. |
| Collision distributions | [CollisionFiber](../formalization/Wimmelbilder/CollisionFiber.lean) and [CollisionStar](../formalization/Wimmelbilder/CollisionStar.lean) give exact fiber and shared-anchor product equivalences. | The probabilistic interpretation, occupancy laws and halving distribution. |
| Local equality partitions | [EqualityPartition](../formalization/Wimmelbilder/EqualityPartition.lean) identifies no one-coordinate collision with matching equality relations and a compatible occupied-image bijection. | Projective determinant equivalence, exact partition counts, probability bounds, and polynomial readout costs. |
| Local collision mass | [LocalCollisionMass](../formalization/Wimmelbilder/LocalCollisionMass.lean) checks the finite weighted identity $s+2Q=A+B$, nonnegative rational bounds $Q\le A,B$, and $|A-B|\le s$. | Normalized source interpretation, independence of fresh draws, uniform-marginal Cauchy bound, rejection and torus distribution laws. |
| Quadratic coordinates | [QuadraticNormCoordinates](../formalization/Wimmelbilder/QuadraticNormCoordinates.lean) checks norm multiplicativity and scaled norm-one coordinates over a commutative ring with a supplied scalar norm inverse, the field rational version, and local coordinate-collision implications. | Acquiring/checking the scalar inverse by a gcd algorithm, finite-field torus orders, exact public sampling, character-conditioning laws, cyclic pattern counts, and bit costs. |
| Succinct cover certificates | [GraphCovers](../formalization/Wimmelbilder/GraphCovers.lean) checks closure identities; [MonomialCertificate](../formalization/Wimmelbilder/MonomialCertificate.lean) checks rectangular integer relation witnesses. | Acquiring closure or useful arithmetic column relations, determinant computation, and all cost/probability claims. |
| Compact subgroup family | [CompactSubgroups](../formalization/Wimmelbilder/CompactSubgroups.lean) checks the graph/kernel identity, syndrome surjectivity, injectivity of the graph family, and explicit coordinate/fiber equivalences. | Numerical binary family counts, sampling bit cost, and the arithmetic acquisition bridge. |
| Inherited images and exact character kernels | [SubgroupPowerImage](../formalization/Wimmelbilder/SubgroupPowerImage.lean) checks power containment under a surjective representation; [CharacterFilteredImage](../formalization/Wimmelbilder/CharacterFilteredImage.lean) checks character containment; [CharacterKernel](../formalization/Wimmelbilder/CharacterKernel.lean) checks exact positive-correction kernel generation. | Jacobi computation, finite compiler costs and lower bounds, subgroup-image distributions, and the SL₂ generation/projective sampling arguments. |
| Controlled feedback | [ControlProbability](../formalization/Wimmelbilder/ControlProbability.lean) and [InitialDistribution](../formalization/Wimmelbilder/InitialDistribution.lean) turn a supplied short-path premise and good-start mass into a probability bound. | Proving that arithmetic starting states have enough such paths. |

The field identities in [CayleyFeedback](../formalization/Wimmelbilder/CayleyFeedback.lean) and [TracePowerSelector](../formalization/Wimmelbilder/TracePowerSelector.lean) are also checked. Their separate basin and density arguments remain ordinary proofs. None of these modules is a complete formal verification of a randomized factoring machine or its running time.

## 4. What the present acquisition mechanisms remove

**Power graphs remove cycle enumeration.** Supplied unit nodes and verified edges $x_i^a=x_j^b$ give unreduced rooted pairs $u^{A_i}=x_i^{B_i}$. An inconsistent edge produces

\[
M=|A_i a B_j-A_j b B_i|>0.
\]

A spanning tree and one edge scan detect every weight inconsistency in the root's component. Connected identity vertices also give relations. Common exponent factors cannot be cancelled: the separate defect $u^{A_i/g}x_i^{-B_i/g}$, $g=\gcd(A_i,B_i)$, is an annihilated unit that may instead reveal a factor. The [graph note](relation-graphs.md) charges all these operations. It does not establish that suitable graphs are cheaply acquired.

**Matrix compilation removes a spectral readout obstacle.** A verified scalar root $\chi_T(u)=0$ and power-spectrum equality $\chi_{T^a}=\chi_{T^b}$, $a>b\ge1$, produce a polynomial-bit scalar certificate by the [product compiler](acquisition-interface.md). But with fixed $a,b$ and polynomial dimension cap $R$, all accepted units already lie in the kernel of the one public exponent $\prod_{j=1}^R(a^j-b^j)$ on squarefree inputs. Sample-dependent matrices do not alter that containment. Cayley--Hamilton alone supplies no root-of-unity certificate.

**A large implicit parameter catalog is not a density theorem.** The [trace selector](adaptive-power-selection.md) chooses its exponent from the current sample, yet on balanced odd semiprimes its complete raw useful-output probability is at most $\min(1,32/\sqrt{p-1})$. The proof retains the same-source CRT dependence. This excludes that specified selector, not arbitrary adaptive algebraic selection.

**Collision pools remove selection bias.** Image-only selection from independent uniform samples gives an exactly uniform kernel ratio; one need not assume that a chosen colliding pair behaves like an unconditioned original source. This is a useful positive distribution theorem. The known exponent annihilates that derived ratio, not necessarily the original acquisition source. The pool supplies a direct checked factor route; its ratio certificate must not be relabeled as an accepted relation for a different unit. The size of the image still controls whether a collision is obtained.

**Exact character kernels no longer need a matrix family.** For a commuting input list $g_i$ generating $K$ and one listed Jacobi-negative pivot $t$, the positive corrections
\[
h_i=\begin{cases}g_i,&\chi(g_i)=0,\\g_i t,&\chi(g_i)=1,\end{cases}
\]
generate exactly $K\cap\ker\chi$; the pivot's correction is $t^2$. If $r_-$ inputs are negative, the construction uses exactly $r_-$ multiplications and no inversions. With no negative input the original list already generates the kernel. The [exact-kernel proof and scope](subgroup-image-critical-path.md) distinguish this linear compiler from the prescribed random-matrix transform, whose typical formal complexity is $\Theta(k^2/\log k)$. The latter is not the recommended construction when only the exact proper Jacobi kernel is required.

This solves an explicit subgroup-output problem, not the acquisition premise. On a Blum semiprime every unit of that kernel has equal intrinsic local two-depths, so halving-only with a global annihilator misses pointwise. The occasional smaller image $K^2$ of a random matrix is a separate target; the linear compiler does not recover the unknown square-class directions. No proper-image claim substitutes for a law of the actual factor or original-source relation readout.

### A further fixed-alphabet containment for graphs

Suppose all edge exponents belong to a public alphabet $\mathcal A_N$ of $s$ positive integers, fixed before sampling $u$. Use a common label bound $L\ge1$ bits, and suppose every explicit graph has at most $V\ge1$ vertices. If a graph cover is used, $V$ bounds the **total vertices after taking the cover**, not the vertices of the base graph. The alphabet must itself be supplied explicitly or constructed with charged polynomial work. Let $d=2V-1$, and let $\mathcal P_d$ be the distinct products of at most $d$ labels, including the empty product. Then

\[
|\mathcal P_d|\le Q:=\binom{d+s}{s}\le(d+1)^s,
\qquad P<2^{dL}\quad(P\in\mathcal P_d), \tag{3}
\]

where the strict size inequality also holds for the empty product because $dL\ge1$.

Every rooted identity-anchor exponent is in $\mathcal P_d$. Each side of a joined edge is also in $\mathcal P_d$, since it uses two tree paths and one edge. Consequently the public integer

\[
C_N=\left(\prod_{P\in\mathcal P_d}P\right)
\left(\prod_{\substack{P,Q'\in\mathcal P_d\\P<Q'}}(Q'-P)\right) \tag{4}
\]

is divisible by **every** positive root certificate returned by either of these branches. There are at most $Q^2$ factors in (4), each at most $2^{dL}$, so

\[
\operatorname{bitlength}C_N\le dLQ^2+1. \tag{5}
\]

For fixed constant $s$ and polynomial $V,L$, enumerating the monomials, forming their differences and constructing the actual product all take polynomial bit work. Duplicate monomials are removed; zero differences are never included. A simple exhaustive enumeration of the $s$-tuples of counts already suffices.

Thus sample-dependent topology and exponentially many possible walks remain inside one precompiled scalar kernel for this stated alphabet and total explicit vertex bound. For uniform units the root-certificate acceptance probability is at most

\[
\frac{\gcd(C_N,p-1)}{p-1}\,
\frac{\gcd(C_N,q-1)}{q-1}. \tag{6}
\]

This is not a theorem that the rate is small: $C_N$ might itself be a useful public filter. Nor is it an upper bound for node gcds, edge-difference gcds, or normalization-defect **factor** exits. Those channels need separate laws. The containment also does not cover an alphabet chosen from the current sample, or an alphabet whose size grows so that the bound $Q$ is no longer polynomial. The precise containment is relative to the specified total vertex bound; it is not invariance of the certificate under a graph cover.

**Covers can add information beyond the base graph.** A single loop labeled $(2,1)$ imposes $u^2=u$, hence $u=1$ in a group. Its three-sheeted cycle cover instead has labels $u,u^2,u^4$ and closes when $u^8=u$, giving the weaker constraint $u^7=1$, which admits new nonidentity sources. Thus it would be false to claim that the exponent of the base graph controls all its covers. Formula (4) is a new envelope built from the allowed size of the whole cover; with $V\ge3$ it includes $2^3-1=7$ among its difference factors. A polynomial-size explicit cover is covered by this enlarged envelope and can still improve on the original base test.

A succinctly described cover with exponentially many vertices is **outside the polynomial-cost conclusion** of (3)--(5). Nothing here rules out extracting useful new information from a deck-group, permutation, or other compressed description. Such a proposal needs a separate bound for constructing and checking its compressed relations, extracting a positive polynomial-bit scalar certificate or a checked factor, and acquiring that event often enough. For example, a binary description of a $k$-cycle labeled $(2,1)$ gives the formal exponent $2^k-1$, but its ordinary binary representation has $k$ bits; binary encoding of $k$ alone does not provide a polynomial-bit certificate. This observation about that direct expansion is not a general lower bound for succinct covers.

## 5. Shared anchors: exact gain, unchanged image requirement

Fix a homomorphism of finite groups, with image size $K\ge1$. Draw $m$ independent uniform sources. Classes here mean **equal full images**, including equality modulo all of $N$ for the power-map application. Conditional on the complete image list, choose one anchor in every occupied class using only that list and independent selection coins. If $D_m$ classes are occupied, the remaining $m-D_m$ source values give ratios to their anchors.

The product of the classwise star equivalences shows these ratios are **jointly iid uniform kernel elements**, conditional on the image list. A shared anchor introduces no residual correlation: the inverse map reconstructs every nonanchor as its independently chosen kernel ratio times the anchor. This requires a forest, not all edges of a cyclic comparison graph; cycle ratios satisfy deterministic constraints.

For the even-power map on units modulo distinct odd $pq$, let $\gamma\le1/2$ be the exact failure probability of one uniform-kernel halving-only readout, as in [image-collision-pool.md](image-collision-pool.md). Testing every star ratio until success has failure

\[
F_m=\mathbb E\,\gamma^{m-D_m}
 =K^{-m}\sum_{d=0}^{\min(m,K)}(K)_d\,{m\brace d}\,\gamma^{m-d}. \tag{7}
\]

Here \({m\brace d}\) is a Stirling number of the second kind. A direct recurrence, with out-of-range terms zero, is

\[
A_{0,0}=1,\qquad
A_{m+1,d}=\frac{K-d+1}{K}A_{m,d-1}
             +\frac{\gamma d}{K}A_{m,d},\qquad F_m=\sum_d A_{m,d}. \tag{8}
\]

New images preserve the number of ratios; repeated images add one independent halving failure. This proves (8) without pretending the ratios are independent of the random number $D_m$.

Put $c_m=\Pr(D_m<m)=1-(K)_m/K^m$. Pointwise in $D_m$,

\[
(1-\gamma)c_m\le1-F_m\le c_m
 \le\min\!\left(1,\frac{m(m-1)}{2K}\right). \tag{9}
\]

The lower endpoint is the single-selected-collision method. At fixed $m$, all forest readouts improve its success probability by a factor at most $1/(1-\gamma)\le2$. A polynomial pool cannot have inverse-polynomial unit-channel success when $K$ is superpolynomial. For constant success, $m=\Omega(\sqrt K)$ is necessary in this fixed-homomorphism collision family. A public polynomial upper bound on $K$ remains sufficient.

There is also an exact amplification inequality. Independent blocks satisfy $D_{s+t}\le D_s+D'_t$, hence

\[
F_{s+t}\le F_sF_t. \tag{10}
\]

A block of $O(\sqrt K)$ samples has failure at most $3/4$; partitioning a larger pool into such blocks bounds its failure by $\delta$ using $O(\sqrt K\log(1/\delta))$ samples for $0<\delta\le1/2$. The full forest can reuse anchors across those blocks, but this does not change polynomiality.

The [forest construction](image-collision-forest.md) also has a useful positive cost identity when readouts stop at their first factor:

\[
\mathbb E[\text{ratio readouts}]
 =\mathbb E\frac{1-\gamma^{m-D_m}}{1-\gamma}
 =\frac{1-F_m}{1-\gamma}\le2. \tag{11}
\]

This controls the expected extra readout work, not the acquisition of all $m$ images or the worst-case $m-D_m$ readouts. It follows from joint conditional independence, not just equal marginal ratio laws.

Equations (7)--(11) concern uniform units and the full-image kernel-halving channel. With raw sampling, proper initial gcds add the separate term: if $w=\varphi(N)/(N-1)$, full-pool success is $1-w^m+w^m(1-F_m)$. A small prime factor can make this raw channel useful even when $K$ is large.

Nor does (9) cover **partial local collisions** detected by $\gcd(x^E-y^E,N)$. Write the two local image sizes as $H_p,H_q$, so $K=H_pH_q$. For one pair of independent uniform units the exact proper-gcd probability is

\[
\frac1{H_p}+\frac1{H_q}-\frac2K.
\]

Including halving on a whole-modulus collision gives

\[
\frac1{H_p}+\frac1{H_q}-\frac{1+\gamma}{K}.
\]

Indeed the unrestricted ratio $xy^{-1}$ is uniform in the whole unit group, so this pair procedure has the same law as the existing fixed-$E$ local-identity/halving readout. One polynomial local image size can suffice even when $K$ is huge. Computing partial-collision gcds is an additional operation absent from the equality-only forest. The small-$K$ necessity in (9) therefore applies neither to all fixed-$E$ pool methods nor to arbitrary correlated sources or general factoring algorithms.

## 6. A concrete compressed-subgroup branch

The [graph-cover note](graph-covers.md) supplies a positive alternative to expanded scalar-edge graphs. Multiplication transport $x_i=u^i z$ closes at step $k$ exactly when $u^k=1$; the exponent has only $\operatorname{bitlength}k$ bits, even if the virtual cycle is exponentially long. Squaring transport instead gives the particular exponent $2^k-1$, whose binary expansion has $k$ bits. Compact index navigation and compact arithmetic transport are different properties, and either must be proved for the representation actually used.

A useful arithmetic interface is an explicit list of commuting units $g_1,\ldots,g_d$ and an integer $d\times e$ matrix $B$ of verified column relations
\[
                         \prod_i g_i^{B_{i\nu}}=1.
\]
If the original source is $u=g_j$, an integer witness
\[
                         Bz=M e_j,\qquad M>0                 \tag{12}
\]
gives $u^M=1$. This is not cancellation of group powers. When $B$ is square with nonzero determinant, a signed adjugate column supplies $M=|\det B|$. Singular matrices can also satisfy (12); the unipotent transport $(x,u)\mapsto(xu,u)$ gives a column $k e_2$ and the relation $u^k=1$.

The [checked monomial witness](../formalization/Wimmelbilder/MonomialCertificate.lean) verifies the column-combination implication. For explicit polynomial-size integer data, integer linear algebra also constructs a witness whenever $e_j$ lies in the rational column span. Choose independent columns and an invertible rank-sized row minor, solve by Cramer's rule, and clear its determinant. Entries bounded by $H$ give determinant at most $r!H^r$, so both the witness and exponent have polynomial bit length. Fraction-free elimination computes them without factoring $N$. Acquisition and verification of the column relations are additional work; a compact expression for a huge matrix does not by itself give these explicit bounds.

Reidemeister–Schreier makes subgroup data computable. From a verified degree-$D$ coset action of a group on $m$ generators, it produces at most $Dm$ Schreier candidates and rewrites the supplied relators with cost depending on $D$ and their represented lengths. Shared transversal evaluation avoids repeatedly expanding every word. A free base group has free subgroup rank $1+D(m-1)$, so these abstract covers alone create no torsion relators. For inherited relators and an arithmetic representation restricted from the base group, abelianization gives $S B_H=B_0 C$; a subgroup witness consequently maps to a witness in the base relation lattice. Independently verified subgroup representations or additional modular closure relations are outside that restriction. Neither statement precludes a useful succinct implementation.

There is an explicit compact family to which an arithmetic bridge could be attached. For $k\ge1$ and a binary matrix $A\in\operatorname{Mat}_k(\mathbb F_2)$,
\[
H_A=\{(x,Ax):x\in\mathbb F_2^k\}\le\mathbb F_2^{2k}.
\]
These are exactly $2^{k^2}$ distinct subgroups in this family, each of index $2^k$. Sampling uses $k^2$ fair bits, and the syndrome $y-Ax$ computes membership and coset actions in $O(k^2)$ bit work. Pullbacks to the free group on $2k$ generators retain this compact action despite their exponential free rank. Thus exponentially many choices and exponential degree can both be compact. A finite elementary-two-group arithmetic representation has only two-torsion images; a free-group representation can include an arbitrary source, but syndrome return then establishes subgroup membership rather than modular identity. The number of subgroups does not establish an arithmetic success law.

The inherited arithmetic images are now characterized more precisely. If the source group maps surjectively onto a represented group $K$, then the image of its pulled-back $H_A$ contains $K^2[K,K]$. For commuting semiprime units there are at most five images, and all retain the odd-order part of $K$. The [exact distribution](subgroup-image-distribution.md) is known under fixed generators and fresh uniform matrices; adaptive character selection has its own law. For the exact Jacobi kernel, the positive-correction compiler above already gives the required subgroup with linear group work. A useful remaining assertion must concern a smaller image, a different representation, or a derived-source/readout distribution; it cannot simply assert that a proper subgroup was produced.

There is also a precise noncommutative counting target. Let
\[
G_N=SL_2(\mathbb Z/N\mathbb Z),\qquad
B_N=\{\text{upper-triangular matrices in }G_N\}.
\]
For a prime $\ell$, a nonzero first column has $\ell$ determinant-one completions, so $|SL_2(\mathbb F_\ell)|=\ell(\ell^2-1)$. Also $|B_\ell|=\ell(\ell-1)$. CRT therefore gives
\[
I_N=[G_N:B_N]=(p+1)(q+1)=N+p+q+1.               \tag{13}
\]
An exact value of $I_N$ yields $S=p+q=I_N-N-1$ and then $p,q$ from the integer square root of $S^2-4N$, with polynomial bit work. Conversely the factors compute $I_N$. Equivalently $I_N=2N+2-\varphi(N)$ on this promise.

There is now a constructive image distinction. A public search over $a+zc$, $z=0,1,2$, finds a unit pivot in the first column of any determinant-one matrix: at most one candidate is forbidden in each residue field. Row elimination and a four-unipotent diagonal identity express the matrix as seven elementary unipotents. Since $2$ is a unit, each such unipotent is a square. Thus
\[
G_N^2=G_N.
\]
Every inherited $H_A$ image under a surjection onto this $G_N$ is the full group. For $p,q\ge5$, commutators with $\operatorname{diag}(2,1/2)$ also prove perfectness. These statements concern inherited normal quotient kernels; they do not cover the nonnormal Borel stabilizer or representations of a selected subgroup that do not extend to the base.

A public exact uniform projective sampler is also available. Draw $(a,c)$ uniformly modulo $N$ and accept precisely primitive pairs, $\gcd(a,c,N)=1$. Acceptance is $(1-p^{-2})(1-q^{-2})$, a constant lower bound. Every projective point has the same $\varphi(N)$ primitive representatives, so accepted points are exactly uniform without knowing the factors. Bezout completion, followed by a uniform choice among the $N$ possible second columns, similarly samples $G_N$ exactly.

For such a uniform projective point, the chart gcd has probabilities
\[
\Pr\bigl(\gcd(c,N)=1,p,q,N\bigr)
 =\frac{1}{I_N}(N,q,p,1).                       \tag{14}
\]
The proper-factor probability is $(p+q)/I_N$; on balanced inputs, the expected number of independent draws to any chart boundary is $\Theta(\sqrt N)$. This is a law of that specified sampler/readout, not a general lower bound. If initial nonprimitive proper gcds are retained and only the zero pair is redrawn, the entire two-stage factor probability is exactly $(p+q-2)/(N-1)$, the ordinary raw-scalar gcd rate.

The [complete proofs](subgroup-image-critical-path.md) therefore supply compact action and exact uniform sampling, with their actual chart law. Exact coset counting remains a separate operation: full listing has numerical size about $N$. A proved polynomial-cost way of obtaining (13) from the compact representation would solve the promised problem. Neither uniform sampling nor the subgroup's compact description supplies that count. This is an explicit missing count theorem, not a consequence of computability, Reidemeister–Schreier, or subgroup-growth estimates; its equivalence to factoring must remain visible. The SL₂, projective and chart statements in this paragraph are ordinary proofs, separate from the checked abstract image-containment algebra.

The [projective pool analysis](projective-collision-pool.md) now computes the richer pair-determinant law. Failure occurs exactly when the two local equality partitions coincide. With $a=p+1,b=q+1$, its probability for $m$ iid points is
\[
F_m=(ab)^{-m}\sum_d {m\brace d}(a)_d(b)_d.
\]
Constant success needs and is achieved by $\Theta(\sqrt p)$ points for $p<q$; adding chart tests preserves that sample order. Deduplication followed by a polynomial product/remainder tree and a scalar nonunit descent preserves all affine pair factor events without a separate gcd for each pair. The polynomial multiplication backend determines the charged evaluation cost. This is a useful sharing result, but the iid uniform sample count is still $\Theta(N^{1/4})$ on balanced inputs.

The chart-plus-pair refinement has exact failure $F_{m+1}$: chart gcds are comparisons with a fixed point at infinity, which gives one distinguished block in the common equality partition. The derivative-product identity and the equivalence between a nonunit derivative value and a nonunit difference are checked in [CollisionDerivative](../formalization/Wimmelbilder/CollisionDerivative.lean). The gcd refinement and implementation costs remain ordinary proofs.

### Exact local concentration and the norm-one test case

For two independent draws from a fixed normalized joint local law $\pi_{xy}$, define
\[
 A=\sum_x\alpha_x^2,\qquad B=\sum_y\beta_y^2,\qquad
 Q=\sum_{x,y}\pi_{xy}^2,\qquad s=A+B-2Q,
\]
where $\alpha,\beta$ are its marginals. The exact weighted identities give
\[
                          |A-B|\le s\le A+B.               \tag{15}
\]
Thus a proved inverse-polynomial gap between local marginal collision masses is a sufficient acquisition target. Coordinate independence within a source sample is not assumed; independence between the two fresh draws is needed for this probability interpretation.

Coupling two unchanged uniform marginals cannot improve the pair rate. If they are uniform on sets of sizes $a,b$, then $Q\ge1/(ab)$, so
\[
                     s\le 1/a+1/b-2/(ab),                 \tag{16}
\]
with equality precisely for the independent uniform joint law. More generally, conditioning each draw on a fixed event of probability $\eta>0$, while keeping the same output map and pair readout, gives $s_{\rm accepted}\le s/\eta^2$. Inverse-polynomial rejection acceptance cannot by itself turn an exponentially small base pair rate into an inverse-polynomial one. Neither statement covers a changed output map, jointly selected pool, or a new adaptively correlated source. Retained raw factor exits are separate.

The [quadratic-torus analysis](torus-local-concentration.md) gives an exact public test of these distinctions. Fix a unit discriminant $D$ of Jacobi symbol $-1$, and put
\[
 {\cal A}_D=(\mathbb Z/N\mathbb Z)[T]/(T^2-D),\qquad
 z=w/\overline w=w^2/\nu(w).
\]
Sampling two uniform coefficients of $w$, checking the scalar norm $\nu(w)$, and using one scalar inverse gives an exactly uniform norm-one element when the norm is a unit. Expected raw proposals are bounded by a constant. Proper norm gcds are retained; a whole-modulus norm zero has a further coefficient-gcd refinement. A negative-Jacobi $D$ can itself be sampled by random raw rejection with constant expected proposals. No deterministic short search for the least such $D$ is assumed.

Writing $\varepsilon=\chi_p(D)$, the local tori are cyclic with orders
\[
 H_p=p-\varepsilon,\qquad H_q=q+\varepsilon.
\]
Their local quadratic characters satisfy
\[
 \kappa_\ell(w/\overline w)=\left(\frac{\nu(w)}{\ell}\right).
\]
Thus negative norm-Jacobi selection samples an exact opposite-character coset while preserving uniform local marginals.

For a public exponent $E$ fixed before the fresh draws, put
$h_\ell=H_\ell/\gcd(E,H_\ell)$. The complete powered-image law is known:
if either $h_\ell$ is odd, negative-character selection gives independent uniform images, exactly as without selection; if both are even, it gives the opposite-character coset of the image groups. The tuple-equality mismatch rate is respectively
\[
 \frac1{h_p}+\frac1{h_q}-\frac2{h_ph_q},
 \qquad
 \frac1{h_p}+\frac1{h_q}-\frac4{h_ph_q}.                    \tag{17}
\]
This selection either leaves the rate unchanged or reduces it.

For the classical $E=N+1$ filter,
\[
 \gcd(E,H_p)=\gcd(E,H_q)=g=\gcd(H_p,H_q).
\]
The residual orders $h_p,h_q$ are coprime, so at least one is odd.
Negative-character selection therefore leaves the **entire powered-image distribution unchanged**, not merely its equality-collision rate. This applies to readouts using those fresh powered outputs. It does not assert equality for readouts also using original preimages, intermediate powers, or an exponent selected from the same source.

The implemented coefficient readout has a stronger exact event than tuple equality. For a uniform pair in a local cyclic image of order $h$, let $I$ mean both quadratic coordinates agree, $R$ only the first agrees, $S$ only the second agrees, and $O$ neither agrees. Then
\[
 \begin{split}
 P_h(I)&=1/h,\\
 P_h(R)&=(h-\gcd(2,h))/h^2,\\
 P_h(S)&=0\quad(h\text{ odd}),\\
 P_h(S)&=(h-2{\bf1}_{4\mid h})/h^2\quad(h\text{ even}),\\
 P_h(O)&=1-P_h(I)-P_h(R)-P_h(S).
 \end{split}
\]
For independent local images, as at $E=N+1$, testing each coefficient gcd has exact success
\[
 1-\sum_{t\in\{I,R,S,O\}}P_{h_p}(t)P_{h_q}(t)
       \le\min(1,3/h_p+3/h_q).                            \tag{18}
\]
This includes the additional coordinate-factor exits and does not replace them by the weaker tuple event (17). Earlier raw discriminant/norm exits are not included in either formula. A union bound over an iid pool's pairs is valid without declaring the pair events independent.

There is also a complete raw-protocol formula. With unit-proposal probability $U$, the norm-zero refinement makes raw factor mass $f=1-U-N^{-2}$. Write $u=U$ without character rejection and $u=U/2$ with it. Draw until factor or one source acceptance, repeat for a second source if necessary, and then use a conditional pair readout of success $c$. This stated restart protocol has
\[
 \Pr(\text{factor})=1-\left(\frac{u}{f+u}\right)^2(1-c),
 \qquad
 \mathbb E[\text{raw proposals}]=\frac{f+2u}{(f+u)^2}.
\]
At $E=N+1$, an output-only readout has the same $c$ in both cases, but the character filter can increase the full raw factor probability by exposing more rejected draws; it also increases proposal work. The image-erasure theorem is not an equality of these complete raw protocols. These identities analyze the specified mathematical restart procedure and do not assert that an unbounded wrapper has been implemented.

With $e=\operatorname{bitlength}E$, the source, power and pair readout take expected $O(e n^2+n^3)$ bit work under elementary arithmetic. Classical $p\pm1$ group structure and the existing [Cayley-feedback analysis](sprint-feedback.md) explain these filters; the new exact sampler/conditioning law is not a new general density theorem. Unknown residual-image sizes remain an arithmetic acquisition question. The source law can be used conditional on old history after fixing $D,E$ and taking fresh prescribed draws; conditioning on a subsequent successful readout requires a new argument.

## 7. Ranked next proof targets

The first two targets concern the missing arithmetic, rather than another certificate compiler. Neither is established, and a reformulation of the acquisition premise is not evidence that it will hold.

**1. Acquire useful local concentration or prove a genuinely different readout law.** A concrete sufficient target is one public polynomial-cost source, with CRT-readable coordinates, for which $|A-B|\ge n^{-C}$ for every promised input and a fixed $C$. Two fresh draws from its prescribed law then yield a checked factor with inverse-polynomial probability, provided local equality disagreement has the stated public gcd readout. If parameters or state are retained, the bound must hold conditional on each permitted old history before those draws. This is a sufficient criterion, not a claim that all useful sources must have unequal marginal concentrations.

Another concrete route is a public exponent-source construction that frequently acquires appropriately small residual images, together with a verified extraction law. For the torus filter, a small unequal residual pair can give concentration; a full annihilator instead calls for a fresh halving readout, rather than expecting two identical singleton images to collide usefully. The work and acquisition probability must be proved, not inferred from cheap exponentiation.

Further character conditioning of the same uniform fixed-filter source is not the priority: (16)--(17) give its exact limitation, and the $N+1$ case erases the conditioning entirely on the powered outputs. This does not restrict preimage-based readouts, a sample-selected exponent, or an adaptively changed source; those remain candidates with distinct proof obligations.

The exact Jacobi-kernel output is already solved by the linear compiler. Replacing it by a quadratic-size random matrix is not the next acquisition target. The square subgroup $K^2$, a different derived-unit distribution, or an independent arithmetic representation may carry additional information, but each needs its own public construction and quantitative law. Equal subgroup images do not force equal word-sampler distributions; conversely, proper image alone proves no factor progress.

The nonnormal Borel action is a concrete opening. Its compact operations and exact uniform sampler are known. Exact polynomial-cost computation of (13), or another specified readout from that action with an inverse-polynomial checked-factor probability, would suffice. The chart test in (14) does not establish that rate on balanced inputs. A proposal based on richer invariants or several sampled points must analyze their joint law and charge all acquisition; it cannot substitute exact uniform sampling for exact counting. The index target is equivalent to factoring here, so naming it is not itself progress toward its computation.

The uniform pair-determinant branch is now analyzed, including sharing its readout. For a different iid joint local source law $\pi$, with marginals $\alpha,\beta$, the exact pair success is $s=\sum\alpha^2+\sum\beta^2-2\sum\pi^2$. A polynomial-cost source with a proved inverse-polynomial lower bound on $s$ suffices by disjoint pair attempts; the union bound makes that size of $s$ necessary for inverse-polynomial success from polynomial iid pools. The explicit overlapping-pair moment in the pool note determines when pooling further improves sample order. A source whose successive draws are adaptively dependent is outside this criterion and needs its actual conditional law. Thus the next target is construction and analysis of a changed public source or readout, not further acceleration of the same uniform collision test.

Representations of selected subgroups that do not extend to the base are outside the inherited-image containment. A usable such construction must acquire and verify its arithmetic generators, relators and source linkage with polynomial work. For a relation-matrix route, this includes verified data (12), polynomial entry/witness lengths, and a success law for the actual specified fresh source. A free subgroup has no torsion relations to supply this automatically.

For graph-based realizations, the decisive event is still a checked factor, a connected identity anchor, or unequal rooted cross-products. Fixed $a,b$, constant public label alphabets and the present trace selector have the precise containments above. A new construction must escape their hypotheses or prove that its resulting public filter is already useful. If it relies on normalization-defect factors, it must analyze the derived units' actual law. None of these quantitative openings has been proved for all promised semiprimes.

**2. A quantitative separation theorem for an explicit enlarged control family.** There is already a polynomial-work quotient backend and a checked finite-control implication. A concrete candidate worth a sharply bounded analysis is the following family, which is different from the archived ratio-only rules. Set $R=\max(6,n)$, use states $(r,c)$, $2\le r\le R$, $c\in(\mathbb Z/N\mathbb Z)^\times$, and acquire

\[
D_{r,c}(X)=(1+X)^N-1-X^N\pmod{X^r-c}.
\]

Read every coefficient gcd. On a miss, permit ordered unit-coefficient ratios with exponents $1,r$, translations $c\mapsto c\pm1$, and conductor changes $r\mapsto r\pm1$ within the allowed range. Guard proposed new $c$ by gcd; retain a proper factor and make a whole-modulus zero a self-loop. Omit unavailable coefficient ratios. There are at most $2R(R-1)+4$ actions, and every action/readout has polynomial bit work. No unknown local operation is used.

Here is a falsifiable sufficient target: there exist fixed $C,d$ such that, for every promised $N$, at least $n^{-C}$ of starting states, with $r$ uniform on $\{2,\ldots,R\}$ and $c$ independently uniform among units, admit a successful word of length at most $d$ in this family. The finite-control theorem would give an inverse-polynomial success probability. More generally it suffices to bound the reciprocal probability of a particular good word polynomially; a long word with exponentially small sampling probability does not suffice.

Translations and conductor changes remove the *assumption* that one stays in a fixed multiplicative-coset invariant of a ratio-only rule. They do not prove a large separating basin or a short path. Translation alone can require a numerical number of steps, and leaving a coset is not a factor. This candidate has not been given a general density theorem or a new experimental success claim. The next mathematical task is to prove or refute its stated short-path bound, not assume mixing. A refutation would concern this family and these quantitative bounds, not randomized factoring generally.

**3. Close the formal probability composition while arithmetic work continues.** Formalize the random-waiting transfer to the next accepted relation, the fresh CRT halving law, and their composition with the already checked completion and batch lemmas. A subsequent machine-cost development could certify (2). This would strengthen assurance of the reduction and prevent conditioning mistakes, but would not supply the acquisition premise. It is worthwhile in parallel, not a replacement for targets 1 or 2.

## 8. The current parity target and its alternatives

### Unary pins reduce the required count precision to one bit

The parsimonious proper-factor network for $N=pq$ has exactly two full
solutions, corresponding to $(p,q)$ and $(q,p)$. Their first-factor bit
vectors differ. For a first-factor coordinate $i$, pinning that bit to one
leaves count parity $p_i+q_i$ in $\mathbb F_2$. At least one coordinate
therefore gives odd count. Scan at most $n$ coordinates to find it.
This first odd answer isolates one of the two solutions without a
comparison gate or a change to the original tensor family.

Retain the isolating pin $i=1$. For every other coordinate $j$, query the
same original network with just the two pins $i=1,j=1$. Because the first
pin already isolates a singleton, the answer is that solution's bit $j$.
These $n-1$ queries need no accumulating prefix and can be evaluated in
parallel once $i$ is known. Equivalently, the first moments are
$a_i=p_i+q_i$, and the second moments are
$b_{ij}=p_ip_j+q_iq_j$ over $\mathbb F_2$; any row with $a_i=1$ recovers
one factor's bits. Check the reconstructed proper divisor directly.
Thus parity on networks with at most two unary pins suffices in at most
$2n-1$ queries. The generic pin identities, existence
of an isolating coordinate for two distinct bit vectors, and odd-branch
rule are checked in
[TwoPointIsolation](../formalization/Wimmelbilder/TwoPointIsolation.lean).
The arithmetic circuit semantics and query-cost composition are ordinary
proofs, described in [parity isolation](parity-isolation.md).

The more general odd-count branch rule is also checked: the zero and one
branches partition the current solutions, so querying one branch suffices
to retain odd count without a uniqueness assumption. That rule remains
useful for other solution sets, but the two-solution promise gives the
stronger two-pin interface above.

Consequently a new representation needs to preserve only parity for
these queries. If its local tables reduce to supplied affine Boolean
constraints, only the base Gaussian calculation is needed; even
corrections and single-insertion calculations disappear modulo two.
No general multiplication representation in that class is known. The
previous modulo-four evaluator remains useful and correct, but precision
two is no longer a necessary target for this factoring reduction.

### The shared moment passes are now implemented

The [packed residue backend](residue-moment-contraction.md) evaluates all
first moments in one contraction and one selected mixed-moment row in a
second. It uses the actual shared-digit network, with each original bit
weighted once. The first coefficient algebra has dimension $n+1$; after
choosing an isolating bit, the second has dimension $2n$. Their packed
products take $O(n)$ bit work. The supplied-vector row identity is checked
in [MomentReadout](../formalization/Wimmelbilder/MomentReadout.lean).

For a fixed arithmetic contraction schedule valid over these rings,
$W$ coefficient operations and $H$ live entries lift to $O(nW)$ bit work
and $O(nH)$ coefficient bits. Every zero test must inspect the full
coefficient. A scalar trace that discarded a zero scalar part can omit
nonzero nilpotent terms, so its measured pruned work is not automatically
the lifted work. The implementation retains these terms, disconnected
scalar components and unused variables, and charges both actual passes.
Its complete $N=15$ example recovers $3$; this is a bounded implementation
check, not a contraction-width theorem or a large factoring experiment.

### Reverse differentiation improves readout after acquisition

The [reverse backend](reverse-moment-contraction.md) now acquires one
fixed arithmetic DAG for the formal moment polynomial, then evaluates
and reverses it first over $\mathbb F_2$ and then over the two-bit dual
ring with only the selected anchor perturbed. The two gradients give all
first moments and the selected mixed row; its diagonal uses the first
moment rather than the zero ordinary second derivative. Repeated child
edges contribute twice. Only formal zero/one identities and identical-wire
XOR cancellation are used; neither values at zero nor Boolean idempotence
may prune the polynomial.

After acquisition, $W$ arithmetic gates give $O(W+n)$ coefficient
operations for both readouts, improving the packed $O(nW)$ coefficient
cost. The forward values and adjoints are taped: their coefficient
payload is $O(W+n)$ bits and explicit graph metadata needs
$O((W+n)\log(W+n))$ bits. Acquisition, intermediate tables and index
arithmetic are additional costs. In the bounded $N=15$ example, acquiring
seven arithmetic gates still traverses 44,086 joined assignments and
91,844 symbolic requests. A small final DAG is not a bound on the work
needed to discover it. The expression-level square-zero expansion and
reverse/forward pairing are checked in
[ReverseDifferentiation](../formalization/Wimmelbilder/ReverseDifferentiation.lean);
shared-DAG implementation and cost are separately reviewed ordinary arguments.
The missing theorem is a useful bound on the entire acquisition and readout,
or their actual mean-work/success ratio, not another moment extraction rule.

### The stronger modulo-four route remains sufficient

The [architect's precision-two analysis](precision-two-counting-target.md)
uses the proper ordered-factor prefix count $C_N(z)\in\{0,1,2\}$.
Its exact residue modulo four therefore answers each binary-search query.
The current OpenAI mode decomposition assigns a factor $2^w$ to weight
$w$, suggesting that only weights zero and one would survive at this
precision. Existing Hermite recovery raises precision first, and its
local representations also have larger costs; that algorithm does not
already give the desired evaluator.

The concrete target is an exact, integral identity preserving the
**unscaled** count modulo four throughout the generated arithmetic family.
Require constant size shrinkage $M\mapsto\rho M$, at most a fixed $B$
unchanged-precision children in total, polynomially many correction
children evaluated modulo two, polynomial descriptor and entry costs,
and a constant-size base case. The two recurrence bounds in the linked
note prove polynomial total work under these requirements. The unresolved
operation is recovery with those properties; a sparse input solution set
alone does not establish it. This remains an alternative sufficient
construction, alongside parity evaluation and the source/control routes.

### An evaluator has now been acquired for an explicit class

The [changed recovery](precision-preserving-recovery.md) has a constructive
specialization. Given local tables $T_v=A_v+2B_v$ over $\mathbb Z/4\mathbb Z$,
where each $A_v$ is the zero-one indicator of an affine Boolean constraint,
the contraction is exactly its affine base count plus twice the sum of
single-insertion parities. All terms containing two even corrections vanish.
The [implementation](../code/affine_mod4_contraction.py) recognizes the
supplied affine supports and uses rollback Gaussian elimination to share
the systems with one vertex removed. A pinned insertion contributes odd
parity exactly when its affine system has a unique solution. All declared
variables remain counted when removing a constraint makes them free.

For polynomial total local-table size this is polynomial work in the
explicit input description. Constant or logarithmic arity is sufficient;
an exponentially large table is not implicitly acquired. Resource exits
remain inconclusive. The saved large controls evaluate connected networks
with independently known counts, not multiplication-prefix instances.
[SquareZeroContraction](../formalization/Wimmelbilder/SquareZeroContraction.lean)
checks the finite expansion, and
[AffineFiberParity](../formalization/Wimmelbilder/AffineFiberParity.lean)
checks the affine-fiber/kernel bijection and the uniqueness/parity
criterion. Neither module formalizes Gaussian bit cost or supplies a
rewriting of multiplication.

The representation question has consequently become sharper. The
[local gauge compiler](affine-gauge-compiler.md) completely handles its
stated COPY/XOR/AND library, but the unmodified standard multiplication
network fails the necessary edge compatibility. A particular AND–COPY
fusion also has an invariant rank-three cut, excluding affine support
under invertible leg gauges. These are exact exclusions for those layouts;
larger fusion, elimination, auxiliary variables and other tractable classes
remain outside them. A globally affine final solution set does not itself
provide its defining equations.

### What reciprocal elimination acquires, and what it leaves

The [arithmetic frontier](arithmetic-parity-frontier.md) eliminates one
odd factor exactly. In a length class with $m=\alpha+\beta\le n+1$, the
proper-factor contribution is an interval count of
$Q_N(d)=Nd^{-1}\bmod2^m$. Both the product and $N$ are less than $2^m$
once the candidate partner lies in its prescribed length interval, so
there is no omitted final overflow constraint.

For odd $a$ and $d=a+\sum_{j\in J}2^j x_j$ with $j\ge1$, the
multilinear arithmetic coefficients obey, for nonempty $S$,

\[
\left(a+\sum_{j\in S}2^j\right)c_S
 =-\sum_{j\in S}2^j c_{S\setminus\{j\}},\qquad
c_\varnothing=Na^{-1}\pmod{2^m}.
\]

The diagonal coefficient is odd. The possibly nonzero subsets satisfy
$\sum_{j\in S}j<m$, a downward-closed family with at most $e^{2\sqrt m}$
members. Recursive subset generation and the recurrence therefore acquire
the whole table with polynomial work per member, or
$\operatorname{poly}(n)e^{2\sqrt{n+1}}$ bit work. The stronger valuation
bound in the note can remove further entries. This is an actual public
coefficient algorithm, not an assumed sparse coefficient oracle.

It still does not evaluate the carry-sensitive interval indicator.
Divisibility of an arithmetic coefficient by four does not erase its
effect on that indicator's count modulo four. The note gives polynomial
floor-sum evaluation on a supplied sufficiently pinned chart, but the
number of those charts may be exponential. Its other concrete target is
a constant-degree Macaulay consequence procedure: acquire enough linear
consequences to leave a polynomial-size affine candidate set, then check
every candidate against every original gate. Residual dimension at most
$C\log_2 n$ for a fixed $C$ is sufficient; dimension at most one is a
stronger convenient stopping condition. Fixed-degree work is polynomial;
completeness on every required one- or two-pin instance is the unproved part.
The at-most-two true solutions do not imply that bounded degree suffices.

For any randomized rewriting or consequence search, failed attempts and
verification remain charged. The intended goal is a polynomial mean-work
to success-probability ratio on each fixed input, not a worst-case time
bound on every seed. The existing truncation theorem permits rare costly
runs under its stated mean-cost and success guarantees; it does not supply
those guarantees for a new representation finder. A sufficient uniform
condition is $\mu_{N,z}/s_{N,z}\le n^C$ for each required one- or two-pin set
$z$, with a successful attempt returning a sound exact parity result and
an unsuccessful one explicitly inconclusive. Fresh restarts then give
expected total query work $O(n^{C+1})$. Averaging over pin sets or over
an input distribution does not establish that conditional guarantee.

### Actual presentation changes and the smaller projection target

The [adder-presentation compiler](adder-presentations.md) now changes
both the auxiliary-variable encoding and the within-column compression
tree. Direct full adders use two outputs instead of five; their Boolean
integer semantics and unique outputs are checked in
[DirectAdder](../formalization/Wimmelbilder/DirectAdder.lean).
Their two equations already have degree-two derivations from the expanded
adder equations, also checked there. Smaller matrices can cost less,
but these identities do not show stronger one-step algebraic information
or dominance after every later substitution. Random compression trees
are genuine presentation changes; merely changing Gaussian pivot order
or applying an invertible affine reparameterization is not a source of
new full fixed-degree closure information.

For multiplication, even a sound incomplete closure has a useful readout.
Project its covering affine candidate space onto the first-factor bits,
compute an independent image basis, and let its rank be $r$. Enumerate
its $2^r$ distinct first factors $d$. Each divisor of $N$ has a unique
possible partner $N/d$; check its length and pins, simulate the unique
internal gate assignment, and recheck the original equations. Every
original solution is retained and counted once. The generic finite
coverage and injective-projection count identity is checked in
[ProjectionReadout](../formalization/Wimmelbilder/ProjectionReadout.lean);
Gaussian acquisition, division and the multiplier's unique-extension
argument are separate ordinary proofs. Arbitrary nonlinear systems with
multiple original solutions above one projection do not inherit this
readout.

The work is polynomial preparation plus $2^r$ times polynomial checking,
even when the full internal residual dimension $R$ is much larger. Thus
$\mathbb E[2^r]\le n^{O(1)}$, with polynomial expected preparation and a
uniform polynomial per-candidate bound, suffices for exact expected-time
readout. The finite tail identity is
\[
 \mathbb E[2^r]=1+\sum_{k\ge1}2^{k-1}\Pr(r\ge k).
\]
Rare large ranks are allowed. The analogous bound with $R$ remains a
sufficient generic candidate-checking condition, but is unnecessarily
strong for this functional multiplication family.

More weakly, **direct factor acquisition need not answer every pinned
query**. Sample a public operand-length class from the $O(n)$ classes
with $\alpha+\beta\in\{n,n+1\}$ and a genuine presentation. Run a
polynomial-cost capped closure; enumerate only if $r\le c\log_2 n$.
It suffices to prove
\[
 \Pr(\text{the sampled class contains a factor and }r\le c\log_2 n)
       \ge n^{-b}
\]
for fixed $b,c$, with all trial costs charged. If one actual length class
has good-presentation probability $\rho$, uniform class sampling loses
only an $O(n)$ factor. Empty classes with small rank establish no useful
factor event. Fresh restart work is the actual trial ratio $\mu_N/s_N$;
no independence between trial cost and success is required. This is an
alternative to the parity/moment route, not an extra requirement on it.

The earlier unbranched grid does not prove this probability bound. All 96 capped
projected readouts finish on its small controls, but every unpinned
degree-two first-factor projection still has rank $\alpha-2$, the full
odd fixed-length candidate range. Much of the observed completion is
therefore bounded trial enumeration, despite changes in internal ranks.
No polynomial expected-size or useful-seed theorem is established.

### Case splitting acquires additional projected information

The [case-closure backend](affine-case-closure.md) now implements a stronger
sound inference rule. For a current first-factor cover $A$ and a linear
form $\ell$, close the two systems with $\ell(x)=0$ and $1$. Intersect
each returned cover with its known half even if the call caps, then set
\[
 A'=A\cap\operatorname{Aff}(B_0\cup B_1).
\]
Every genuine solution remains covered. Retain the original quadratics
and all global affine equations; only consequences valid across the case
union become global. A missing chart falls back to its known half, and a
resource exit never establishes emptiness. Synthetic controls demonstrate
new common affine equations even when both branches are nonempty.

[AffineCaseSplit](../formalization/Wimmelbilder/AffineCaseSplit.lean)
checks this covering argument, Boolean gating, and the exact identity
$\operatorname{Aff}_{\mathbb F_2}\{p,q\}=\{p,q\}$ using arbitrary finite
affine combinations. Thus the exact first-factor affine hull would solve
the two-point promise, but its public acquisition remains the problem.
For fixed degree, polynomially many calls and hull operations have
polynomial work. Sweeps repeated only after strict projected-rank decrease
use at most $O(\alpha^2)$ branch calls for an $\alpha$-mask schedule.
This bounds the sound inference procedure, not its final rank.

The six declared coordinate-split trials make three strict projected
gains. At $N=60491$, the two presentations change ranks $6\to5$ and
$6\to4$. The latter enables the unchanged 16-candidate readout where
its baseline capped; the other four trials retain ranks four or five.
All three gains come from derived empty-branch contradictions, with every
closure call and failed branch charged. This is actual new factor
information, but no asymptotic useful-rank or seed-rate theorem.

A narrower [inherited-matrix procedure](case-split-derivations.md) also
shares one base degree-$D$ row basis across both cases of several forms. Its raw common affine
consequences have degree-$D+1$ certificates. That inclusion does not
extend automatically to branch substitution that lowers generator degree,
semantic contradiction completion, or iterated affine closure. The actual
shared-matrix control acquires three global rows and, after a charged root
refresh, reduces full residual dimension $38\to31$ while first-factor
rank stays $4\to4$. Reduced matrix construction work and reduced internal
dimension must still be distinguished from better factor acquisition.

### Random directions give a precise remaining refutation target

The [public direction sampler](random-affine-refutation.md) makes the
geometric part explicit. If a sound rank-$r$ cover contains the two true
vectors and $r\ge2$, a uniformly nonzero functional puts both in one half
with probability
\[
 \frac{2^{r-1}-1}{2^r-1}\ge\frac13.
\]
The other half is empty of genuine solutions. This finite count is
Lean-checked. Sampling an ambient uniform word and rejecting constant
restrictions produces exactly this law. One raw word, treating a constant
restriction as failure, instead has favorable probability
$1/2-2^{-r}\ge1/4$. No factors are needed to sample either distribution.

What remains is effective arithmetic refutation. Conditional on every
reached history, suppose the complete trial has mean bit cost at most $M$.
Conditional additionally on a favorable split, suppose it commits a
useful sound refutation/update with probability at least $\eta$. Include both branches,
sampling, merging and refresh; a contradiction computed before a later
cap that prevents installation is not this event. Then expected work to
rank at most one is bounded by $3\alpha M/\eta$ for accepted directions,
or $4\alpha M/\eta$ for one raw word, plus preparation and final checking.
This follows by summing costs over reached trials, with no within-trial
cost/success independence. Stopping at rank $O(\log n)$ also suffices.
Only a useful public length class needs the bound for direct search;
capped uniform class selection costs an additional $O(n)$ factor.

The six random-mask trials retain all 48 completed splits: 27 favorable
same-half splits, one committed rank gain, and no additional completed
16-candidate readout. Eight actual 2048-/4096-bit controls test the sampler
alone, with no refutation or factoring claim. These records do not prove
uniform inverse-polynomial $\eta$. They identify exactly which arithmetic
step must improve; the constant geometric probability is already known.

### The two-point target has a sparse relation basis

The checked [SparseAffineSplit](../formalization/Wimmelbilder/SparseAffineSplit.lean)
strengthens the structural description. For two binary vectors $p\ne q$,
choose a differing coordinate $h$. Fix $x_i=p_i$ where $p_i=q_i$; otherwise
impose $x_i+x_h=p_i+p_h$ for $i\ne h$. These $r-1$ independent singleton
or pair equations have exactly the two desired solutions. Unique extension
for every choice of row right-hand sides and anchor value certifies their
independence. The unknown anchor and signs are proof witnesses, not supplied
factor information.

Choose independent actual observed-coordinate restrictions of the current
cover and add the zero functional. Uniform distinct label pairs give a
catalog of $K_r=\binom{r+1}{2}$ nonconstant singleton/pair forms. If the
hidden difference has weight $t$, the favorable count is
$\binom t2+\binom{r+1-t}{2}$. Its sharp minimum fraction is
$\lfloor r/2\rfloor/(2\lfloor r/2\rfloor+1)\ge1/3$, also Lean-checked.
Dense affine directions are therefore unnecessary for this geometric
bound. The [dynamic sparse sampler](sparse-case-closure.md) is now
implemented, with chart refresh, rejection words, explicit masks, repeated
baselines and atomic update costs charged. Its six controls complete 48
attempts and 151 closure calls, with one projected gain and no additional
16-candidate completion. Its eight 2048-/4096-bit draws are sampler-only
controls, not arithmetic refutations.

A more discriminating [complete catalog test](sparse-acquisition-path.md)
examines every one of the 15 forms on each of two fixed rank-five covers
for $N=10403$. Ten forms are geometrically favorable, but all 15 fixed
trials stall without a refutation or projected gain. This is an exact zero
rate for those fixed acquisition states and that unchanged refuter, not a
few-seed estimate or a restriction on other inference rules. Merely
resampling the same static procedure cannot change that result.

### Retained internal equations can change later acquisition

The [iterated full-variable pool](iterated-case-pool.md) makes a real
state change: lift every acquired common affine row to original variables,
retain it, and resubstitute the immutable quadratics in a refreshed chart.
On the declared $N=2491$ control, the full sparse pool changes full dimensions
$38\to29\to26\to1$ and first-factor ranks $4\to4\to4\to1$. The final two
full candidates reconstruct and verify the factors 47 and 53. No larger
enumeration threshold is used. The fixed-three policy instead stops at
full dimension 29 and projected rank four. This demonstrates useful
internal information whose effect on factors appears only later; it does
not prove a general progress rate or outperform all small-input baselines.

For the two direct $N=10403$ presentations, a whole-pool call first stopped
at its existing merge preflight. The separately charged
[batched implementation](batched-case-pool.md) keeps the residual
system fixed across batches of at most eight selectors, unions their
common rows, and refreshes only afterward. Repeated base constructions and
the final union remain charged. Both controls now execute their pools:
full dimensions change $48\to42\to35\to35$ and $48\to43\to43$, while
projected rank remains five. They stop at no common affine gain, not at
the earlier preflight cap. No larger resource allowance or useful-rank
inference is substituted for that outcome.

The polynomial catalog permits a sharper conditional target. At each
reached nonsolved chart, suppose at least one catalog member yields a
completed, installed, genuinely new global affine relation with probability
at least $\sigma$. It need not immediately shrink the first-factor image.
With conditional mean complete trial cost at most $M$, uniform catalog
sampling gives sufficient expected work
\[
 V_0\binom{\alpha+1}{2}M/\sigma
\]
plus preparation and checking, since there are at most $V_0$ full-parameter
rank decreases. A deterministic effective member can instead be found by
a full fixed-state catalog sweep. The premise must hold after every
reached history, with the actual caps and update rule. It is not established
by the sparse representation theorem or the successful finite control.
Only a useful factor-containing length class needs this direct-search
premise, with public class-selection costs retained.

### Separate equal-space reuse from stronger quadratic inference

The [pin-template cache](cached-case-matrix.md) is implemented on one
fixed inherited row space. It precomputes $\pi(m)$ and $\pi(\ell_i m)$,
then constructs every sparse branch residual by at most three XORs.
The additive normal-form map is not multiplicative: products precede
projection, every base pivot must be processed, and base affine rows stay
in the output. [PinTemplate](../formalization/Wimmelbilder/PinTemplate.lean)
checks the abstract replacement identities. The implementation acquires
exactly the reference branch spaces. Across its five arithmetic batches,
term construction falls from 9,004 to 3,030 operations, while XOR bit work
rises from 1,708,422 to 1,962,368, plus 65,040 normal-form pivot tests.
Thus it demonstrates reuse, not a net runtime or acquisition-rate gain.
Any new base or chart requires a new charged cache.

A different [quadratic-retention theorem](quadratic-case-saturation.md)
changes the inference space. Write $F_d$ for Boolean polynomials of degree
at most $d$, and retain a sound quadratic row space $R\subseteq F_2$.
For every affine selector $\ell$,
\[
 (R+\ell F_1)\cap(R+(1+\ell)F_1)
 \ \subseteq\ L(R):=\left(R+\sum_i x_iR\right)\cap F_2.
\]
The identity $q=(1+\ell)r_0+\ell r_1$ proves the containment. One cubic
matrix therefore contains all common quadratic case consequences without
listing exponentially many affine directions. Cubic coefficients must be
eliminated, not dropped. Iterating $L$ on a fixed chart is sound,
inflationary and polynomial: at most $\dim F_2-\dim R$ strict rank gains
and one stopping pass. All learned quadratics must survive any affine
refresh. [QuadraticCaseSplit](../formalization/Wimmelbilder/QuadraticCaseSplit.lean)
checks the evaluated selector identity, strict AND quadratic consequences,
and an abstract strict-rank bound; the operator and bit-cost proof are
ordinary mathematics. No completeness claim follows from stabilization.

The [one-pass cubic implementation](cubic-affine-quotient.md) already
computes $M_3\cap F_2$ on the two previously stalled $N=10403$ charts.
Its low-degree ranks are 196 and 222, above the old quadratic ranks 41
and 46; its affine parts contain two and one new rows. A
[separately charged degree-two refresh](cubic-affine-refresh.md) installs
only those three affine rows, reducing full dimensions $35\to33$ and
$43\to37$. Both first-factor ranks remain five and both 16-candidate
readouts remain capped. This is actual new internal information, not a
factor count or a useful projected-rank result. Those affine-only
continuations are distinct from the subsequent full worklist.

### The full quadratic worklist now yields checked factor candidates

The [incremental worklist](incremental-quadratic-saturation.md) retains one
cubic echelon table and processes each newly inserted quadratic pivot once.
Its fixed-chart cost is $\widetilde O(V^9)$ after initial basis acquisition,
rather than rebuilding the full matrix at every low-rank gain.
[QuadraticWorklist](../formalization/Wimmelbilder/QuadraticWorklist.lean)
checks the abstract reachability invariant, terminal leastness and queue
cardinal bound. [WorklistGenerators](../formalization/Wimmelbilder/WorklistGenerators.lean)
checks that mutually spanning affine operator families give the same
complete step. These theorems establish an inference mechanism and its
invariances, not its arithmetic completeness.

The [actual bounded continuation](quadratic-saturation-experiment.md) on
both previously stalled $N=10403$ presentations now acquires affine
rank 34 of 35 and 42 of 43, respectively. Both first-factor images have
rank one. The unchanged 16-candidate readout checks the two assignments
$(101,103)$ and $(103,101)$ against the original circuit. All original
public acquisition, residual rebuilding, matrix work and readout costs
remain charged. This is progress on two presentations of one declared
input, not a distribution over general semiprimes.

The canonical queue processes all 629 low rows. The seed-0 queue reaches
its unchanged 20-million-XOR cap after processing 783 of 945 low rows;
its sound retained affine rows nevertheless suffice for the checked
readout. The ledger records 22,061 and 33,753 source insertions and about
$9.27\cdot10^{10}$ and $1.84\cdot10^{11}$ selected operand-bit operations.
No work is retrospectively removed because a factor could have been
read earlier. The auditor reconstructs 20,381 acyclic row certificates;
its 2048-/4096-bit controls are only circuit-size descriptors, with no
large matrix allocation or new large factor run.

A separate semantic certificate settles the low space in both cases.
The independent rows have ranks $C_2-2$, and all vanish at the two
reconstructed genuine parameter points. Evaluation at those points has
rank two, witnessed by $1$ and a differing coordinate. Rank-nullity
therefore identifies the complete quadratic evaluation kernel, which is
$L$-stable. The ordinary argument is in the
[incremental note](incremental-quadratic-saturation.md#5-what-this-does-and-does-not-acquire).
This proves semantic stability even for the capped record; it does not
assert that the producer finished the remaining queue or stored every
terminal cubic product. The points came from the public readout, not a
factor oracle supplied to inference.

The primary next target is useful projected rank on a broader public
multiplication family, or a fixed-input presentation/progress law at its
actual cost. Periodic low-rank readout may save remaining queue work;
its invocation schedule and candidate checks must be charged. A
[stronger eligible-cubic rule](cubic-degree-drop.md) has a checked
four-variable strictness example and a polynomial no-degree-four-column
implementation plan. It remains unimplemented and is an alternative if
needed, not the explanation for the current arithmetic gain. The example
is not a multiplication-family counterexample or a refutation-rate bound.

### Active columns and early readout broaden the checked family

The [early-readout construction](early-quadratic-readout.md) installs all
low-degree columns first and appends cubic columns only when they occur.
Zero extension preserves the full-space row operations. With a completed
queue it gives the same least $L$-fixed point; it may change costs and
partial output at a cap. The coefficient bound becomes
$O((I+VC_2)A_{\max}^2)$ for the actual active width, with support discovery,
indices and provenance charged separately. Early readout runs at baseline
and after new affine information. On one fixed continued trajectory it
finds any factor available from the final affine cover no later; extra
readout work can change a shared-cap outcome, so no capped-distribution
domination is inferred. [EarlyQuadraticReadout](../formalization/Wimmelbilder/EarlyQuadraticReadout.lean)
checks the abstract embedding and monitored-event statements.

The [predeclared family results](../code/results/early-quadratic-family-checks.json)
now contain all 16 trials: eight public input/length-class controls, each
with canonical and seed-0 direct presentations. Four factor readouts
already succeed at baseline ($1517,2257$). Six additional readouts succeed
after new worklist consequences ($4757,8509,17947$). The other six remain
inconclusive: $32881$ hits XOR or logical-storage caps; $67591$ hits
logical-storage or active-column caps; $130813$ hits logical-storage caps
in both presentations. Every outcome and performed cost remains retained.
These are small declared controls, not a success-frequency estimate for
general semiprimes.

None of the twelve actual worklists exhausts its queue: six stop on checked
factors and six at caps. Their successful readouts do not establish final
saturation, and their caps do not refute useful complete closure. Four
tiny controls separately compare completed active and full-universe
spaces. Both early readout and active columns change acquisition cost;
neither supplies the missing arithmetic rank law.

### Geometric affine refresh retains all remaining equations

The [geometric-refresh implementation](geometric-quadratic-family.md)
now restarts the cubic workspace after an affine reduction satisfying
$8V_{\rm new}\le7V_{\rm old}$. It substitutes every retained quadratic
and every initial generator not yet processed, and composes the original-
wire chart. Omitting pending inputs would lose constraints when a refresh
occurs during initial loading. Aggregate budgets remain spent across
phases. [AffineRefresh](../formalization/Wimmelbilder/AffineRefresh.lean)
checks least-space transport under explicit hypotheses; the ordinary
Boolean kernel argument explains why retaining the full low space
preserves completed inference. It does not promise the same partial output
or cheaper work under every cap.

On the same sixteen declared cases, the new algorithm has four baseline
factors, eight later verified factors and four caps, compared with the
earlier four, six and six. The additional successes are canonical
$32881$ and $67591$. There are 54 phases and 42 installed refreshes; no
actual arithmetic queue reaches a completed fixed point. The
[independent audit](geometric-quadratic-family-audit.md) reconstructs the
full quadratic and pending-input transitions, not only survival of known
assignments. All work before every refresh remains charged.

Two accounting qualifications remain explicit. The saved source allocates
bounded temporary lists just before their first storage guard; all actual
guards pass, but a universal before-allocation guarantee is not claimed.
A driver tuple/list comparison required repeating one baseline call, so
there are seventeen actual public calls for sixteen outcomes, with that
extra call charged separately. These are finite improvements under the
declared common caps, not a general factoring rate or fixed-point theorem.

The [boundary-moment target](boundary-moments-and-flatness.md) gives a
sharper structural question. Restrict all linear functionals annihilating
the learned quadratic space to the affine factor boundary. Exact recovery
would say that these restrictions are spanned by genuine evaluation
functionals. A public spurious boundary candidate can be extended to a
checkable extra functional when this exactness fails; that failure does
not exclude rank $O(\log n)$ or polynomial usefulness. The weaker
projected-rank or cost/success target remains primary.

### Flatness now suffices before stability

The stronger public flatness test equates
$\dim(F_2/R)$ and $\dim(F_1/(R\cap F_1))$. The new
[completion theorem and prototype](flat-quotient-completion.md) start from
any such $R$, without assuming $L$-stability. Choose affine representatives
of the quotient and form coordinate multiplication operators. Close the
span of their affine-alias, idempotence and commutator defects under those
operators. The quotient has dimension at most $V+1$, so this queues at
most $V+1$ independent vectors. Lifting the resulting space acquires
exactly the remaining least $L$-saturation.

After input-basis acquisition, the conservative coefficient-bit bound is
$\widetilde O(V^6)$, compared with the general worklist's
$\widetilde O(V^9)$. Inputs, normal forms, operators, certificates and
output remain charged. The final flat stable quotient has commuting
idempotent operators with cyclic vector $1$; its characters are exactly
the genuine solutions. This gives polynomial solution readout when $R$
contains the original equations and is sound on their solutions. The
completion prototype returns the completed row space; the separate
[boundary probe](boundary-quadratic-probe.md) now implements the joint
eigenspace readout on its flat controls.

All 4,405 bounded controls match an independent repeated-$L$ calculation
and literal solution counts. Of these, 4,262 need nonzero repair and 189
use a section that does not fix the literal unit. An essential-alias
example already has commuting idempotent operators, yet still needs the
alias correction; checking only those operator laws would be unsound.
[FlatQuotientDescent](../formalization/Wimmelbilder/FlatQuotientDescent.lean)
checks the supplied operator-descent implications, while the construction,
leastness and costs are ordinary proofs. The arithmetic worklists do not
yet call this prototype, and these controls prove no arithmetic flatness
frequency. The new acquisition target is sound flatness, not sound
flatness plus prior saturation; logarithmic factor-projection rank remains
the weaker sufficient target.

### Fixed-degree flatness and the richer boundary source

The [degree extension](degree-flat-completion.md) makes the sufficient
algebraic condition precise beyond quadratics. For fixed $D\ge1$, set
$C_D(V)=\sum_{j\le D}\binom Vj$ and
$L_D(R)=(R+\sum_i x_iR)\cap F_D$. If $F_D=R+F_{D-1}$, quotient
representatives of degree at most $D-1$ suffice. Closing their alias,
idempotence and commutator defects gives exactly the least $L_D$
closure and all Boolean zeros, at most $C_{D-1}(V)$. After acquiring the
input basis, a conservative dense coefficient-bit bound is
$\widetilde O(V^{3D})$. The exponent depends on $D$; an unbounded
increase in degree is not a polynomial-time conclusion.

The bounded helper and independent checker retain all 236 cases,
including 234 flat spaces and two nonflat ones, with 217 nontrivial
repairs and sixteen resource exits. These checks validate the stated
finite implementation behavior; the general completion proof remains
ordinary mathematics built on the checked abstract descent lemmas.
The large dimension controls allocate no matrix: at 1,024 and 2,048
observed bits, degree-four spaces already have 45,723,987,201 and
732,293,847,553 columns.

The new [four-case continuation](higher-boundary-completion.md)
uses the full retained cubic ambient space from the four remaining
geometric caps. It acquires a degree-three boundary preimage, retaining
missing ambient coordinates and charging any pending original inputs.
This differs from merely raising the closure degree of the old quadratic
boundary equations, which cannot remove any of their Boolean zeros.
Removing the fixed endpoint pins identifies these boundary systems
with 6, 7, 7 and 7 free middle bits; the saved queues use the original
8- or 9-bit boundary coordinates. All four boundary $L_3$ queues
complete, but none is flat or yields a new factor. Their flatness defects are 14, 35, 32 and 35. The full source adds
one genuinely cubic relation in source case 11 and two in case 14;
their residual relation ranks grow from 1 to 7 and from 2 to 3 under
$L_3$. Cases 13 and 15 acquire none. The original ambient caps remain
caps; completion of these smaller boundary queues does not reclassify
them. The [independent replay](higher-boundary-completion-audit.md) verifies
98,856 source rows, 252 exact kernel rows and 609 boundary-closure rows.
Its bounded diagnostic zero counts are 40, 128, 84 and 128; those
assignments do not supply public readout. These are certificates and
finite comparisons, not a probability estimate.

The next arithmetic target is not another fixed-degree termination
bound. It is a uniform useful-rank or flatness-acquisition statement for
a public input/presentation law, at the total acquisition and readout
cost. A positive result may use direct checked candidates without
answering every pinned parity query, and may use a polynomial
mean-cost/success ratio rather than bounded work on every random run.

### Boundary quadratic relations give a separate candidate route

For observed affine factor bits $f_i(x)$, substitute $y_i\mapsto f_i(x)$
and acquire $R_B=F_2^y\cap\phi^{-1}(R)$ by linear dependencies among
the reduced images of all boundary monomials of degree at most two.
This is an exact polynomial kernel calculation, including dependent or
constant observed bits. Every genuine factor vector is a zero of $R_B$;
other zeros need not extend to the internal wires. If this boundary space
is flat, quotient repair and eigenspace splitting acquire at most
$\alpha+1$ candidates, each checked by proper divisibility and the public
class constraints. The full ambient space need not be flat. Pair-product
relations $y_i y_j=0$ illustrate the distinction: the initial affine rank
is $\alpha$, but the exact zero set is only $0,e_1,\ldots,e_\alpha$.

Boundary-only $L$ closure can also be run before flatness. Every reached
low row lifts into the completed ambient $L$ space because multiplication
by an observed bit is an affine combination of ambient multipliers.
[BoundaryProjection](../formalization/Wimmelbilder/BoundaryProjection.lean)
checks this lift under explicit compatibility hypotheses. This gives a
different schedule on fewer variables, with kernel acquisition charged;
it does not create stronger completed ambient inference or guarantee
better capped costs.

The [bounded probe and audit](boundary-quadratic-probe.md) continue all
twelve original early-readout partial spaces, not the refreshed states.
Six earlier factor readouts succeed again;
all six earlier caps remain inconclusive. Canonical $8509$ improves its
affine dimension from four to two, but no final arithmetic boundary space
is flat. Literal residual enumeration is a diagnostic after readout and
never supplies candidates. Generic flat controls exercise the implemented
operator splitting without enumeration. Exact ranks, generated rows and
inherited ledgers are saved; no complete new bit-work or physical-memory
measurement is claimed. The useful boundary-acquisition law remains open.

### Smaller exact column descriptions are available

The [column compiler](carry-column-system.md) acquires a parsimonious
quadratic system with $O(n\log n)$ Boolean variables and $O(n^2)$ terms,
using one bounded binary carry per column. The weighted cancellation
and elementary carry bound are checked in
[CarryColumns](../formalization/Wimmelbilder/CarryColumns.lean).
Actual 2048- and 4096-bit coefficient streams have been acquired and
checked against diagnostic assignments; no solution search or parity
contraction is performed by those streams.

Its arithmetic equations use $M=2^{\lceil\log_2\min(\alpha,\beta)\rceil+1}$,
not modulus two. Count parity is still the target, but reducing these
arithmetic coefficients modulo two loses the outgoing carries. Moreover,
small sparse quadratic descriptions do not imply small indicator tensors.
The [coefficient-ring assessment](affine-refresh-formalization.md#3-the-compact-carry-equations-need-a-different-coefficient-ring)
gives a sound alternative module step over $\mathbb Z/2^b$: its strict
low-space chain has length at most $b\dim F_2$. Torsion prevents a direct
quotient-dimension count: for example,
$R=\langle2x\rangle$ in $\mathbb Z/4[x]/(x^2-x)$ is stable and flat,
with only the Boolean solution $x=0$, but its quotient is
$\mathbb Z/4\oplus\mathbb Z/2$. This does not block candidate readout.
Module flatness is equivalent to field flatness after reduction modulo
two, so field repair gives at most $V+1$ candidates; original checks remove
the torsion-induced false candidates. The
[precision-reduction proof](precision-reduction-and-candidates.md) explains
why this requires no torsion-free quotient.

The actual compact carry system has a sharper limitation. Every odd,
leading-pinned operand pair extends to its reduced equations, including
the last column. Direct reduction of plain module $L$ stays inside field
$L$ of that input, so its first-factor affine rank stays $r=\alpha-2$.
Its completed boundary flatness defect is $\binom r2$, positive for
$r\ge2$; on balanced classes the affine rank is $\Theta(n)$.
This excludes plain module closure followed by these direct modulo-two
readouts. It does not exclude valuation-aware extraction: dividing a row
with coefficient content $2^a$ gives a valid congruence at the reduced
precision, whose primitive modulo-two part may add information. Acquiring
and using that information at a useful cost remains an open construction,
not a generic obstruction to higher-precision reasoning or factoring.

The [divided-Frobenius construction](valuation-frobenius.md) is now a
specific operation outside plain module reduction. For an integer Boolean
polynomial $q$, $F(q)=(q^2-q)/2$ has integer coefficients after Boolean
reduction and
\[
 2^{k+1}\mid q\quad\Longleftrightarrow\quad
 2\mid q\ \text{ and }\ 2^k\mid F(q).
\]
The recursive parity packet recovers the original precision exactly;
it is not an assertion that its later parities are the literal binary
digits. [ValuationPacket](../formalization/Wimmelbilder/ValuationPacket.lean)
checks the finite packet and every prefix; ValuationFrobenius checks
the one-step equivalence, reduced-precision representative independence,
content division and the direct-adder identities. For a
$T$-term input, one explicit expansion emits at most $T(T+1)/2$ terms
and at most doubles degree. A succinct sequence of $e$ integer defects
uses $O(e)$ arithmetic gates, but its values can have
$O(2^e(B+1))$ bits from a $B$-bit input. Polynomial point evaluation for
$e=O(\log n)$ does not make expanded consequence closure polynomial.

The [declared actual-size experiment](valuation-column-stream.md) has
now streamed the first defect for columns $0,\alpha-1,L-1$ on both
existing 2048- and 4096-bit inputs. The center streams emit respectively
524,802 and 2,098,178 distinct raw ANF terms, predominantly quartic,
in about 1.203 and 4.837 measured seconds including hashing and two
outer diagnostic evaluations. All six streams together take about
6.764 seconds including separately charged diagnostic construction.
Their counts have a source-structure uniqueness proof, not an assumed
large-table deduplication. No factor search, contraction, closure or
useful progress rate was measured. The remaining question is whether
retaining this precision gives useful arithmetic constraints with
controlled degree, representation and expected inference work.

An exact ordinary elimination removes all carries using short quadratic
residue windows and interval tests, leaving just the operand bits.
The [window counter](carry-window-counter.md) now implements exact Boolean
restriction, constant-predicate pruning and memoized counts of complete
canonical residual conjunctions. A deterministic binary trie charges exact
key storage and lookup. With $U$ distinct visited states, its cost is
$\operatorname{poly}(n)(1+U)$, including index costs; a suitable expected
state bound for a public presentation/order would therefore suffice.
The bounded grid has zero nonterminal cache hits. It demonstrates pruning,
not shared evaluation of nonconstant suffixes, and remains separate from
the cheaper first-factor trial-division baseline in these controls.

There is now a proved limit on this particular scheme. For low-interleaved
restriction with only the stated normalization, if
$b+1\le t$ and $2t+2\le\min(\alpha,\beta)$, the completed uncapped counter
visits at least $2^{t-1}$ distinct nonterminal states. Odd prefix pairs
satisfying the product congruence modulo $2^t$ survive constant pruning,
and odd linear/quadratic window coefficients recover both prefixes from
the canonical key. The full argument is in
[the manuscript, Section 33](../manuscript/conditional-annihilators-and-feedback.md#33-literal-carry-window-restriction-and-a-prefix-state-bound).
This is exponential for balanced lengths once the displayed conditions
hold. It is not a lower bound for other orders, stronger algebraic
simplifications, capped direct-factor attempts or factoring in general.

In particular, it is **not a semantic rank obstruction**. A parsimonious
full proper-factor tensor for a distinct semiprime has exactly two
supported assignments. Across every variable cut it is the sum of two
singleton outer products, so its matrix rank is at most two over any
field. This uses the full constraint tensor and unique internal
extensions; intermediate tensors containing only some constraints need
not have that rank. Publicly acquiring a compact exact aggregate from
the local arithmetic description remains unproved. Its existence, using
the unknown solutions in the decomposition, supplies no algorithm.

The [adaptive prime-sum search](weighted-sum-search.md) meanwhile supplies
a fully constructive gap-dependent branch. With a known fifth-root
fallback its expected bound is
$\widetilde O(\min\{N^{1/5},1+(q-p)/N^{1/4}\})$.
The exact guard law removes a base-acquisition premise. A bound
$q-p\le N^{1/4}(\log N)^C$ makes this branch polynomial, but arbitrary
inputs do not satisfy that promise. The executable includes bounded
windows and explicit caps; the general fallback is a theorem-level
composition with the cited algorithm. Further weighted-grid compression
must handle both square-root centering errors and all candidate witnesses.

## 9. Next measurable proof questions

The following are alternative sufficient paths. A proof need not solve
all of them.

1. **Shared-residue elimination.** Keep every modulus coupled to the same
   factor bits, and give an explicit representation that stays closed under
   the at-most-two unary pins used above. Prove both exact joint parity and a polynomial
   expected construction/evaluation cost. The next concrete question is
   which intermediate symbolic state or elimination invariant can be
   bounded without expanding the full residue-product domain. The exact
   reverse-differentiation implementation improves extraction after one
   arithmetic DAG is acquired, but leaves its acquisition cost open. Seek
   a public exact aggregate of semantic continuation information, rather
   than assume literal key equality captures all available sharing. The
   full support-two tensor has low rank, yet acquiring its decomposition
   is unresolved. A product of separately computed counts does not
   answer the shared-assignment question.

2. **Fixed-degree Boolean consequence closure.** For a fixed public degree
   $D$, preserve the original quadratic gates and explicit affine
   expressions for every original wire. Substitution creates at most
   quadratic expressions, with $O(V^2)$ Boolean monomials per gate; it does
   not cause unbounded polynomial degree. A degree-$D$ row space has
   $V^{O(D)}$ size, and independent linear rank growth gives at most $V$
   rounds. Reconstruction from free variables and rechecking every
   original equation make completed counts sound. Preservation of satisfied
   equations under shared evaluation, and exact rechecking of an explicitly
   covering candidate set, are checked in
   [BooleanConsequences](../formalization/Wimmelbilder/BooleanConsequences.lean),
   not the affine-substitution compiler, rank algorithm or completeness.
   The sharper multiplication-specific question is whether genuine public
   presentation sampling or sound case inference yields a useful
   first-factor projection-rank law. The new specific target is a uniform
   conditional lower bound for committing an empty-half refutation under
   the public sampler and actual trial budget. The geometric favorable
   probability alone is insufficient. Sparse sampling and repeated full
   internal retention are now implemented. The weaker useful-member target
   above allows internal affine progress before projected rank changes.
   Full retained-quadratic $L$ saturation is now implemented, and its
   two declared continuations give checked factors. The next measurable
   question is a uniform useful-rank or conditional progress theorem,
   beyond the now-retained 16-trial public family. Active columns and early
   readout are implemented. The later geometric-refresh comparison has
   four baseline successes, eight later successes and four caps, versus
   the earlier four, six and six; no actual family queue exhausted. Keep these
   statuses, semantic certificates and completed-space statements separate.
   The boundary-moment extension and flatness tests isolate concrete
   sufficient structural premises. Flatness no longer needs prior
   saturation: exact quotient repair is proved and its bounded prototype
   is checked. The open question is how often public arithmetic inference
   acquires full flatness, fixed-degree boundary flatness, or logarithmic
   projected rank at its actual cost. The full-cubic-source continuation
   completes all four smaller boundary queues but produces no new factor;
   its finite outcomes do not settle this quantitative target. Boundary flatness and small initial affine
   rank are incomparable sufficient conditions; their public kernel and
   readout costs must both be charged. The stronger eligible-cubic rule
   remains an unimplemented global alternative. There is now an actual
   arithmetic boundary witness in source case 11: for
   $g=xy+xz+yz+xw+yw+xyz$, Boolean reduction gives
   $(x+y)g=(x+y)(z+w)$. Each of $xg$ and $yg$ has degree at most three,
   so their sum acquires this quadratic without a degree-four boundary
   space. In this saved chart the observed forms are constants or distinct
   ambient coordinates, so these particular products are eligible in the
   ambient space too. This is an explicit local derivation, not a run of
   the stronger global engine or an acquisition-rate theorem.
   A polynomial stopping bound for the present algorithm is proved; a
   general useful-rank bound is not. Reseeding the same deterministic
   saturated space cannot add information. Genuine presentation changes,
   stronger inference, or a theorem for the attained space are required.
   If only signed projected equations are retained, parity union-find can
   simplify bookkeeping; it does not replace general internal inference.
   Alternatively prove the expected-size criterion or the actual-class
   low-rank event above, charging public class
   selection and rechecking. Internal rank changes alone are insufficient.
   The direct projected route can return checked factors without supplying
   every pinned parity answer. For a
   parity backend, the completion guarantee must instead cover its actual
   required pin sets. Keep these alternative targets distinct. Rank stalls
   and closure caps remain inconclusive even if a separately charged
   projected readout later succeeds.

3. **A different parity-preserving representation.** Acquire an explicit
   polynomial-size rewriting into the affine class, or another proved
   tractable parity class. Charge local tables, auxiliary assignments,
   verification and all shared variables. Equivalence must preserve parity;
   introducing an even multiplicity can erase the needed odd answer.
   A randomized finder is acceptable under the per-query mean-cost to
   completion-probability bound above. No per-seed worst-case polynomial
   claim is required.

The relation, source and control targets in Sections 1–7 remain independent
alternatives with their own quantitative premises. Improvements to a
particular representation or sampler should be committed as checked
partial results while the missing arithmetic premise stays explicit.
The carry-window predicates provide another explicit input family for
these questions. Their exact counter is implemented, but polynomiality of
its completed low-interleaved literal-key version is excluded by the scoped
prefix-state bound. A different order or richer aggregate needs its own
quantitative theorem.

## 10. Present conclusion

The [shared-modulus construction](tensorcsp-residue-review.md) provides
another exact representation target. Each small-modulus digit tracker is
cheap to build, and all trackers must use the same factor digits. CRT and
an explicit product-range bound then make their conjunction exact; these
identities are checked in
[ModularConjunction](../formalization/Wimmelbilder/ModularConjunction.lean).
The outstanding construction is a joint representation closed under digit
and interval restrictions with polynomial expected contraction cost.
Separate modular counts do not supply the joint count. The unit-product
relation is a succinct inverse permutation but has full permutation rank,
so ordinary low-rank compression across the complete factor cut cannot
be presumed. This does not exclude a symbolic or differently ordered
representation.

There is a rigorous conditional route to expected polynomial bit work, and several exact ways to compile or exploit acquired structure. No reviewed source yet proves the uniform inverse-polynomial acquisition or separation premise. The forest and graph improvements identify useful algebraic sharing. Exact character-kernel construction now has a linear compiler, and projective actions admit an exact public uniform sampler. An exact norm-one sampler and fixed-filter character law now separate publicly available asymmetry from actual local concentration. The counting route now also has a deterministic parity-only reduction, an exact polynomial evaluator for the supplied affine-parity class, and a public subexponential reciprocal-coefficient construction. It still lacks a polynomial acquisition or elimination theorem for the required unary-pinned multiplication networks, or a useful projected-factor rank law for the direct-search alternative.

A sufficient next theoretical step is a quantitative arithmetic source theorem, an evaluable parity-preserving representation of the required one- and two-pin arithmetic family, or the direct projected-factor acquisition law above. Compact representation, reliable verification, a richer implicit catalog, removal of one invariant, or a finite favorable model cannot substitute for that statement.
