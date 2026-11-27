# What remains to prove polynomial expected work

The decisive unresolved statement is an acquisition theorem, not a certificate-size or verification theorem. The repository now proves how sufficiently frequent positive relations for fresh uniform units would yield expected-polynomial factoring. It does not yet construct a source with that frequency on every promised semiprime.

This note reviews that implication, the exact contributions of the current algebraic constructions, and the next arithmetic statements worth trying to prove. It concerns distinct odd semiprimes $N=pq$, with $n=\operatorname{bitlength}N$. Even and square semiprimes admit separate elementary preludes. No claim about arbitrary-composite recognition follows merely from this promised search problem.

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

## 7. Ranked next proof targets

The first two targets concern the missing arithmetic, rather than another certificate compiler. Neither is established, and a reformulation of the acquisition premise is not evidence that it will hold.

**1. Prove a useful readout or source law beyond the inherited-image statement.** The exact Jacobi-kernel output is already solved by the linear compiler. Replacing it by a quadratic-size random matrix is not the next acquisition target. The square subgroup $K^2$, a different derived-unit distribution, or an independent arithmetic representation may carry additional information, but each needs its own public construction and quantitative law. Equal subgroup images do not force equal word-sampler distributions; conversely, proper image alone proves no factor progress.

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

## 8. Present conclusion

There is a rigorous conditional route to expected polynomial bit work, and several exact ways to compile or exploit acquired structure. No reviewed source yet proves the uniform inverse-polynomial acquisition or separation premise. The forest and graph improvements identify useful algebraic sharing. Exact character-kernel construction now has a linear compiler, and projective actions admit an exact public uniform sampler. Their exact laws also show why these supplied outputs do not establish the required acquisition rate.

The next successful theoretical step must provide a new quantitative arithmetic statement for an explicit public construction. Compact representation, reliable verification, a richer implicit catalog, removal of one invariant, or a finite favorable model cannot substitute for that statement.
