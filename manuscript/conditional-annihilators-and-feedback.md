# Conditional relation acquisition and probabilistic semiprime factorization

Thanksgiving, 2026

**Working theoretical manuscript.** This draft develops exact affine contraction and shared parity readout for semiprime factorization, a normalized support-volume invariant for tensor joins, and conditional expected-polynomial reductions from relations or bounded-profile constructions. It does not establish an unconditional polynomial-time algorithm. Statements marked **Lean-checked** have corresponding proofs in the repository; other proofs below are ordinary mathematical arguments. Numerical experiments and their outcomes are maintained separately in the working notes and data, outside this manuscript.

## 1. Parameters and the missing theorem

Let `N = pq`, where `p` and `q` are distinct odd primes, and let `n = bitlength(N)`. We consider public computations using `N` and auxiliary parameters, without being given either factor.

Sections 241–252 develop the current square-relation construction.
Shared smoothness tests and a sparse dependency computation first
compose with the classical small-square sampler. Section 245 changes
the source to factored ideals and reduced class squares. A uniform
annulus count and cancellation of the square-class index give complete
expected work
$\exp((1+o(1))\sqrt{\log N\log\log N})$.
Section 246 extends the starting factorer to all recursive integer
inputs and composes it with the reviewed external multilevel-descent
construction. One round sends $L_N[1/2,c]$ to $L_N[1/2,c/\sqrt2]$;
uniform closure gives its $L_N[1/3,10^{13}]$ bound. The next scale
improvement must reduce the whole parent epoch. The ideal annulus
restricted by smoothness of its reduced square, with its full squaring
fibers retained, remains a separate acquisition target.
The thinner-window construction and the earlier routes below remain
alternative arithmetic representations.

Section 247 replaces the large square certificate by an exact relation
lattice on shared atoms. Signed descent makes the rows S-units; an
integer preimage gives an odd relation without expanding row powers.
Section 248 acquires an exact smooth marginal in polynomial expected
work and identifies its remaining joint modular and field-value
conditions. The complete one-third bound remains available; the next
scale improvement requires cheaper joint acquisition.
Section 249 acquires the exact residual kernel of unfinished rows by
coprime ideal refinement and gives a public rank-defect stopping test.
Section 250 constructs a reversible divisor-block transition for the
rational modular window. Their next probability questions are the
growth of the rank defect and, on the alternative sampler route,
joint initialization and mixing with all work charged.
Section 251 improves the complete bound to
$L_N[1/3,27\,000\,000\,000]$. An actual top-count second-moment
estimate reduces the field pool; the full recurrence retains and
charges the original certificate and reconstruction.
Section 252 rechecks the arithmetic ranges under smaller fixed descent
parameters and obtains complete expected work $L_N[1/3,200000]$.

Sections 202–209 give a binomial contraction route. A public cutoff law
produces a factor with probability at least $1/4$ when its one boundary
coefficient is evaluated exactly. The remaining premise is a polynomial
mean cost for that evaluation. A second reduction fairly interleaves
logarithmically many cutoffs and requires fast completion only in a
guaranteed separating band. These scalar targets permit shared tensor
evaluation without constructing the full coefficient array.
The public stride $N$ reduces the separating sequence to two states;
their initialization remains to be acquired. Shared factorial blocks
give a concrete classical cost baseline for this route.

Sections 214–219 give a normalized digit selector, one continuing
child per state, and initialized shared matrix recurrences. Their
polynomial acquisition remains the arithmetic target. Section 220
derives an explicit subexponential rate for the existing uniform
tensor evaluator and identifies the costs that its polynomial
extension would have to reduce.
Section 221 constructs an unbiased translated-crossing estimator,
prices one complete sample and derives the exact variance still
to be controlled on the multiplication queries.
Section 222 acquires the arithmetic middle block in native characters,
removes an exact second-moment factor and closes one geometric-frequency
family of the bounded input join. The general carry-constrained
contraction remains to be acquired.

Sections 223–225 retain both interval boundaries while combining modular
product tests. Every requested bounded bilinear character entry now has
a deterministic polynomial-precision constructor. The remaining target
is its separating Fourier coefficient, equivalently an exact dyadic
inverse-window count. The importance-sampling calculation rules out a
polynomial variance bound for the specified readouts on broad boxes;
it does not exclude other contractions. The
[proof-obligation map](../notes/unconditional-proof-obligations.md)
states how this route and the shorter selector route would each imply
the unconditional theorem, and identifies the arithmetic construction
and cost bound still required.
Section 226 gives elementary quadratic contractions on diamonds and
triangles. Section 227 acquires the full complex quadratic sum on every
bounded rational polygon, including weighted triangles and prefix
intersections, in polynomial binary-input work. Its Gaussian mask and
normalized period reduction remove the earlier numerical residue cost.
Section 228 retains the exact radix-two Fourier refinement, acquires
its initial zero packets and derives the shifted-grid alias variance.
The remaining correlated averages require a joint work bound.
Section 229 constructs a zero-target product-band control with a proved
variance reduction, and a tangent–secant collar with an explicit joint
polygon/grid tradeoff. Neither bound improves the best factoring bound.
Section 230 reuses exact collar counts to enumerate or sample their
integer candidates. This improves that collar construction to
$N^{1/3+o(1)}$ work, with a deterministic version using polynomial space.
It remains slower than the existing selector bound.
Section 231 makes the widths adaptive and resolves every collinear
candidate set by one quadratic equation. This gives
$O(N^{1/3}\,\mathrm{poly}(n))$ work, together with an exact random
refinement law. Its possible expected-time improvement depends on the
complete search policy, examined next.

Section 232 identifies a limitation of the current adaptive search:
wide caps force noncollinear integer sets, and uniform random root order
has expected $\Omega(N^{1/4})$ visits under the stated exit rule.
It also acquires an exact Gram statistic and derives a correlated
three-point refinement law. A faster construction must use additional
collective resolution or a different verified search law.

Section 233 acquires the aggregate Gram mass over any binary index
range of equal-width slabs in one fixed polygon. It gives an exact
Gram-weighted sampler with polynomial expected work, without first
visiting every slab. Indexed nonlinear collars and collective factor
resolution in zero-Gram slabs remain separate arithmetic tasks.

Section 234 tests complete polynomial covers against a large integer
grid in a fixed root, then acquires exact polynomial-weighted samplers.
The multivariate sampler competes simultaneously with every squared
polynomial of the chosen degree. A concentration theorem on a useful
fraction of public seeds would give a polynomial expected-work bound
without constructing the witnessing polynomials.

Section 235 uses an externally verified tensor constructor to evaluate
the fine collar family's prefix counts jointly in
$2^{O(n/\sqrt{\log n})}$ work. It avoids a scan of the numerical
number of pieces and gives a stronger complete collar readout.

One route seeks a verified positive relation for a freshly sampled unit. Sections 2–4 construct such relations from residual prime support, and Section 5 considers coefficient-controlled acquisition. Sections 7–8 prove how a sufficient relation-acquisition probability yields expected-polynomial factorization without assuming that selected samples remain uniform. Sections 9–11 develop matrix and graph certificates and analyze a particular adaptive selector. Sections 12–13 prove exact distribution and cost laws for shared image tables. Sections 14–15 extend the certificate interface to succinct covers and compact subgroup families. Each construction retains its quantitative acquisition premise.

A sufficient bounded-attempt interface is polynomial cost and inverse-polynomial success probability. More generally, fresh restarts require a polynomial ratio of mean trial cost to success probability; individual trials may be expensive. Section 24 proves this distinction and a truncation criterion. Efficient arithmetic alone does not establish the success bound.

Sections 16–21 analyze subgroup compilers, shared collision readouts and
local source laws. Section 22 adds an adaptive prime-sum search with a
gap-dependent expected bound. Section 23 gives a separate conditional
polynomiality criterion for precision-preserving tensor counting.
Sections 25–26 give an acquired tractable contraction class and a public
reciprocal representation, while retaining the missing arithmetic
representation and interval-counting premises.
Section 27 distinguishes shared modular constraints from reductions of
the coefficient ring.
Section 28 sharpens the required precision to parity, using only one-
and two-bit pins on the first factor.
Sections 29–31 analyze algebraic consequences, projection to candidate
divisors, and an exact quadratic description with bounded column carries.
Section 32 obtains the required moments by reverse differentiation of an
acquired arithmetic circuit. Section 33 analyzes exact carry-window
restriction, including a bound specific to literal residual keys.
Sections 34–36 strengthen affine inference by Boolean cases, give an exact
random-direction law and a conditional expected rank-reduction theorem,
and share an inherited-degree matrix basis across case tests.
Sections 37–38 give sparse descriptions of the exact two-point hull,
a polynomial catalogue of split directions, and repeated inference that
retains internal relations while updating the affine chart.
Sections 39–40 give exact normal-form sharing and a polynomial saturation
procedure whose cubic matrices contain all raw quadratic case consequences.
The arithmetic completeness of that stronger procedure remains open.
Section 41 computes its least fixed point with one persistent cubic
matrix and improves the elementary fixed-chart cost bound.
Section 42 gives a separate semantic certificate for the quadratic fixed
point, using acquired solutions and an exact rank calculation.
Sections 43–48 develop stronger cubic inference, early readout, affine
refreshes, flat completion, precision reduction, and boundary projection.
Section 49 extends exact flat completion to fixed higher degree.
Section 50 recovers successive precision constraints by divided Frobenius.
Sections 51–52 share reduced bases across eligible-cubic tests and contract
local constraints through a common separator.
Section 53 reuses conditional moments for every one- and two-bit restriction.
Section 54 contracts through exact fiber sums and gives a sufficient
joined-rank invariant for supplied linear-syndrome representations.
Section 55 reduces factor recovery to unmodified prefix parity queries.
Section 56 controls one- and two-bit restrictions under structural
syndrome elimination. Section 57 extends the message class to affine
supports with quadratic phases, retaining the cost of their sums.
Sections 58–59 give a scalar compiler, bound its coefficient precision,
and convert the original rank-two quadratics into disjoint affine pieces.
Sections 60–70 develop shared affine families, the sparse cubic carry
source, global substitution, protected boundaries and direct parity
moments. Sections 71–73 give complete affine XOR pair recognition and
exact partner indexing. Sections 74–75 acquire common equations and
bound randomized support-hull sampling by equation-rank spread.
Section 76 gives the normalized support volume, its tensor join and
private-contraction laws, and deterministic or conditional-mean profile
recurrences sufficient for polynomial expected factor work.
Sections 77–79 implement legal balanced ownership, give compact carry-prefix
tensors beyond the profile bound, and state the weaker conditional mean-size
route with charged truncation and restart work. Sections 80–82 prove
closed comparator-chain and series-parallel families, bound internal-pin
tensor stacks, and identify the distinct guarded modular-permutation
family of actual carry blocks.
Sections 83–86 retain masks through those blocks, count exact unknown-
multiplicand prefix families, bound their unranking work, and identify
the remaining nonwrapping inverse-interval parity interface.
Sections 87–93 acquire exact inverse charts, root and boundary reductions,
and dyadic residual decompositions, with local retry accounting.
Sections 94–96 acquire all-origin scores and rare budget pools, and prove
an all-origin obstruction for the current additive score. Sections 97–98
give a first-moment cap over visited work and exact residual-sharing
identities that preserve the family of requested prefix answers.
Sections 99–100 bound acquisition for a specified shared residual
normalizer and identify the cost of repeated product-endpoint tightening.
Section 101 gives a fixed-grid construction for fusing overlapping masks
with polynomial acquisition, while retaining terminal evaluation costs.
Section 102 isolates the overlap moment retained by this sharing and a
conditional drift criterion for reducing a compact large score before
evaluating the remaining queries.
Section 103 distinguishes single-origin separation from pooling several
exact expressions and gives a uniform positive-probability example that
acquires a large root-readable block.

## 2. Geometric differences and support saturation

### Proposition 1: geometric support — Lean-checked

Let `b >= 2` and `m >= 2`. For a prime `r`, the following are equivalent:

1. `r` divides `b^j-b^i` for some `0 <= i < j <= m`;
2. `r | b`, or `r | b^k-1` for some `1 <= k <= m`.

Indeed,

$$
 b^j-b^i=b^i(b^{j-i}-1).
$$

A prime dividing this product divides `b` or the second factor. Conversely, the difference between indices zero and `k` supplies `b^k-1`, and the difference between indices one and two supplies the prime divisors of `b`.

Thus a quadratic family of differences has the same prime support as `m+1` source integers. Their total represented bit length is `O(m^2 log b)`. This is a support identity, not a claim that quadratic pair readout has disappeared in every application.

### Proposition 2: saturation — Lean-checked

For positive integers `a,S`, if

$$
 a<2^n,\qquad
 \forall r\text{ prime},\quad r\mid a\Longrightarrow r\mid S,
$$

then `a | S^n`.

For every prime divisor `r` of `a`, its multiplicity in `a` is at most `n`, because `r >= 2`. Its multiplicity in `S^n` is at least `n`. Comparison of all prime multiplicities proves divisibility. The case `a=1` is included.

### Proposition 3: residual support — Lean-checked

Let `a,S > 0` and `a < 2^n`, and let `E` be an arbitrary natural number. It is enough to require

$$
 \forall r\text{ prime},\quad
 r\mid\frac{a}{\gcd(a,E)}\Longrightarrow r\mid S.
$$

Then

$$
                         a\mid ES^n.
$$

The residual is positive and at most `a`, so Proposition 2 applies to it. Multiply its resulting divisibility by `gcd(a,E) | E`.

The source condition must be acquired without being given `a` or its factorization. The propositions establish the consequence of coverage; they do not supply coverage for arbitrary inputs.

## 3. Streaming the exponent

### Proposition 4: monoid identity and annihilation — Lean-checked

In any monoid, define

$$
 x_0=u^E,\qquad x_{j+1}=x_j^S.
$$

Then `x_j = u^(E S^j)`. Under Proposition 3's hypotheses and `u^a=1`, the `n`th stream value is one. No commutativity or exact-order hypothesis is required.

The natural-residue implementation reduces modulo `N` at every step. Lean proves its equality to modular powering with exponent `E S^j` for every natural modulus, including its degenerate cases. Numerical evaluations use efficient native modular powering; these evaluations are distinct from the general kernel-checked identity.

If `s = bitlength(S)`, binary powering charges `O(n s + bitlength(E))` modular multiplications for a full stream. Each multiplication also has its own bit cost at modulus size `n`. Avoiding storage of the final exponent saves space but does not eliminate this arithmetic. For geometric support at fixed base, the support-size bound is `O(m^2)`, yielding `O(n m^2)` modular-multiplication work for the powering portion. Source compilation and gcd readout are additional.

For the odd semiprime setting, testing `gcd(x_j-1,N)` permits an early proper divisor. At a global identity one may run the usual halving readout on the known annihilator. An earlier global halving miss remains a miss for later multiples: the intrinsic two-adic depths of the two component orders do not change. This early-stop argument is an ordinary proof here, not yet a Lean theorem.

## 4. An exact bound for fixed sources

Fix `S` independently of a fresh uniformly sampled `u` in `{1,...,N-1}`, and suppose source construction has not already produced a factor. Put

$$
 F=(N-1)S^n,\qquad
 H_\ell=\frac{\ell-1}{\gcd(\ell-1,F)}\quad(\ell=p,q).
$$

Conditional on `u` being a unit, its final component images are independent and uniform in cyclic groups of sizes `H_p,H_q`. Every earlier local identity persists to the final exponent, because the stream exponents form a divisibility chain. Therefore a factor from an intermediate identity or from halving after a global identity requires at least one final component identity. Consequently,

$$
 \Pr(\text{stream success}\mid u\text{ unit})
 \le \eta=H_p^{-1}+H_q^{-1}-(H_pH_q)^{-1}.
$$

The probability of an initial nonunit is exactly

$$
 \nu=\frac{p+q-2}{N-1}.
$$

Hence raw success is at most `nu+(1-nu)eta`. This is an upper bound, since a global identity need not yield a factor. The argument is an ordinary proof here. It does not apply unchanged to `S=S(u)` selected from the same sample.

## 5. Coefficient-dependent control

For a unit `c` and a small numerical degree `L`, acquire

$$
 f_c(T)=(1+T)^N-1-T^N\pmod{T^L-c}.
$$

A basic feedback action selects two unit coefficients and replaces `c` by `c(f_i/f_j)^L`. A broader control set also permits exponent one. At even `L`, the basic action preserves the Jacobi character of `c`; a ratio of coefficients with opposite characters, raised to exponent one, reverses it. A character change certifies departure from that class, not successful separation of the two prime components.

For the canonical transport used in rectangular coefficient readout, let positive integers `r,s` define the dimensions and let `u,v` be commuting units. The weights are

$$
 w_k=u^{\lfloor k/r\rfloor}v^{\lfloor(N-k)/s\rfloor}.
$$

**Lean-checked recurrence.** For `k<N`,

$$
 w_{k+1}=w_k
 (\text{if }r\mid k+1\text{ then }u\text{ else }1)
 (\text{if }s\mid N-k\text{ then }v^{-1}\text{ else }1).
$$

With one initial power and a cached inverse, transport takes at most two boundary multiplications per step. Acquiring the quotient, computing the lift, multiplying coefficients by weights, and reading minors remain separately charged.

### Proposition 5: controlled success — Lean-checked

Consider a deterministic transition map on states, with a finite set of available actions at each state, and a predicate identifying success. At each nonsuccessful step choose freshly and uniformly from the available actions. If every set has at most `B >= 1` actions and a successful word of length at most `d` is available from the current state, then

$$
                          \Pr(\text{success within }d)\ge B^{-d}.
$$

Proof follows a successful branch by induction. Its probability is bounded below by `1/B` at each step; the probabilities of all other branches are nonnegative. Empty action sets at unsuccessful states have success probability zero and cannot satisfy the reachability premise. The Lean development also proves that the recursively defined rational probability lies between zero and one.

The state can contain both local components and the action can be shared. Thus the proposition does not require independence of their trajectories. With at most 60 actions and a separating word of length at most two, the checked numerical consequence is `1/3600`.

The missing arithmetic theorem is reachability with suitable quantitative bounds. If `B` is polynomial in `n` and `d` is bounded, or if `B` is constant and `d=O(log n)`, then the displayed conditional probability is inverse polynomial. Neither parameter regime is established for arbitrary semiprimes here. A theorem covering only an inverse-polynomial fraction of initial states would also suffice when combined with that fraction and the control bound.

## 6. Quantitative proof obligations

The preceding constructions leave two quantitative proof obligations:

1. a source-generation theorem giving sufficient residual-support coverage at acceptable probability and bit cost;
2. a coefficient-control theorem providing short separating paths for enough initial states.

The existing Lean results state how either premise would be used. The relation-acquisition formulation below also permits other constructions: it does not require geometric support or coefficient feedback.

## 7. Sample-selected relations

The newer [relation-completion note](../notes/sprint-relations.md) proves a conditional reduction that does not assume a uniform distribution after selecting a relation. If a procedure returns a verified positive relation `u^M=1` on a fraction `tau` of uniform unit samples, multiplying `M` by `(B!)^n` produces a full-group annihilator on probability at least `tau-2n/B`. A fresh readout then supplies the stated factorization probability. The exponent and its construction are fully charged.

An [accepted-relation batch](../notes/sprint-sources.md) reduces the necessary small-prime cutoff at the cost of collecting logarithmically many accepted relations. The scalar relations must still be acquired efficiently with a proved inverse-polynomial probability; the reduction does not construct that acquisition procedure. The deterministic completion and finite-coordinate probability lemmas are now included in Lean. The full reduction, sampling implementation, and total expected bit complexity are not yet a single formalized theorem.

## 8. A conditional expected-polynomial theorem

### Theorem 6: verified relation acquisition suffices

Suppose one uniform public procedure, with polynomial initialization and retained state, receives a fresh uniform unit $u$ modulo $N$ on each attempt. It takes at most $P(n)$ bit operations and returns failure or an integer $M$. Accept only outputs satisfying

$$
M>0,\qquad \mathrm{bitlength}M\le L,\qquad u^M=1\pmod N.
$$

Assume that, conditional on every preceding history, verified acceptance has probability at least a supplied rational $\rho>0$. If, for fixed constants $c,k,d$,

$$
L\le n^c,\qquad P(n)=O(n^k),\qquad \rho\ge n^{-d},
$$

and the supplied bound has polynomial encoding length, then there is an expected-polynomial-time algorithm returning a checked proper factor of $N$. Neither independence of accepted outputs nor uniformity after acceptance is assumed.

**Proof.** Set

$$
B=\left\lceil\frac2\rho\right\rceil,\qquad
t=\lceil\log_2(4n)\rceil,\qquad
C=(B!)^n.
$$

Acquire $t$ verified relations and let $R$ be their least common multiple. Write a uniform local unit at $p$ as $g^z$, where $g$ is a generator and $z$ is uniform modulo $p-1$. For a prime $r\mid p-1$, the element's order lacks the full $r$-primary part with probability exactly $1/r$. If it does not lack that part, every accepted annihilator contains it. Consequently

$$
\Pr\!\left(r^{v_r(p-1)}\nmid M\mid\text{acceptance, old history}\right)
\le\frac1{\rho r}.
$$

This inequality also holds for the next accepted output after a random number of failures: weight it by the probability of reaching each possible attempt and sum. Waiting terminates almost surely since the conditional acceptance probability is always at least $\rho$.

For $r>B$ the deficiency bound is at most $1/2$. Repeated conditional bounds give absence from $R$ with probability at most $2^{-t}$. There are fewer than $2n$ prime occurrences across $p-1$ and $q-1$, so a union bound gives

$$
\Pr\bigl((p-1)\mid RC\ \text{and}\ (q-1)\mid RC\bigr)
\ge1-2n\,2^{-t}\ge\tfrac12.
$$

Here $C$ supplies every required prime power whose prime is at most $B$; its exponent $n$ suffices because both local group sizes are less than $2^n$.

On this event $RC$ annihilates the entire unit group. Apply the known-annihilator halving procedure to a **fresh** uniform unit. If $\alpha=v_2(p-1)$ and $\beta=v_2(q-1)$, its two intrinsic depths agree with probability

$$
\gamma=\frac{4^{\min(\alpha,\beta)}+2}{3\,2^{\alpha+\beta}}\le\tfrac12.
$$

Different depths yield a proper factor. Thus each block succeeds with conditional probability at least $1/4$, and the expected number of blocks is at most four. Raw nonunit gcds and nonglobal endpoint identities can only add successful exits.

For completeness, let $w$ be the bit length of the supplied rational bound, $b=\lceil\log_2(B+1)\rceil$, and

$$
H=tL+nBb+2.
$$

The exponent $RC$ has at most $H$ bits. With schoolbook arithmetic and a conservative cubic bound for Euclid, a uniformly valid expected block cost is

$$
O\!\left(w^2+\frac t\rho(P(n)+Ln^2+n^3)
+t^4L^3+(nBb)^2+H^2+Hn^2+n^3\right).
$$

This includes exact uniform sampling, verification of every proposed relation, lcm accumulation, explicit factorial construction, and fresh halving. Summing conditional block costs over the probabilities of reaching each block multiplies the bound by at most four; independence of cost and success is unnecessary. For the supplied choice $\rho=n^{-d}$, a safe explicit polynomial bound is $O(n^\kappa)$, where

$$
\kappa=\max\{d+k+1,d+c+3,d+4,3c+4,2d+4\}.
$$

This proves the claim. The [full cost derivation](../notes/polynomial-reduction.md) retains the sharper logarithmic factors.

**Formal scope.** `SmallPrimeCompletion`, `PrimeDeficiencyProbability`, and `AcceptedBatch` check the deterministic completion, cyclic deficiency counts, and finite conditional-survival inequalities. The random-waiting argument, local halving law, and complete expected bit-cost theorem above are ordinary proofs, not a formalized machine analysis.

**Strength of the premise.** Every unit already has a positive relation with at most $n$ bits; `RelationExistence` formalizes the relevant finite-group existence statement. Efficient acquisition is a separate problem. Conversely, a factor algorithm with expected polynomial cost can be truncated at twice a known expectation bound; with probability at least one half it obtains $p,q$ and supplies $(p-1)(q-1)$. Thus the acquisition premise and expected-polynomial factorization are equivalent under the stated randomized reductions on promised semiprimes. The reduction identifies a sufficient constructive target; it does not make that target inexpensive by assumption.

## 9. Matrix power collisions compile to short relations

### Proposition 7: spectral-cycle certificate

Let $T$ be an explicitly represented $r\times r$ matrix over $\mathbb Z/N\mathbb Z$, and let $u$ be a unit. Suppose $a>b\ge1$ and

$$
\chi_T(u)=0,\qquad \chi_{T^a}(Y)=\chi_{T^b}(Y).
$$

For squarefree $N$, put

$$
P=\prod_{j=1}^r(a^j-b^j).
$$

Then $P>0$, $u^P=1$, and $P\le a^{r^2}$.

**Proof.** At each residue prime, work in an algebraic closure and list the eigenvalues with multiplicity. The equality of characteristic polynomials matches their $a$th and $b$th powers by a permutation. Follow the cycle containing the nonzero eigenvalue $u$. If its length is $j\le r$, successive powering gives $u^{a^j}=u^{b^j}$, so $u^{a^j-b^j}=1$. The corresponding factor divides $P$. Applying this argument at every residue prime proves the relation modulo squarefree $N$. Finally

$$
0<P\le a^{1+2+\cdots+r}\le a^{r^2}.
$$

The integer certificate therefore has $O(r^2\log a)$ bits and can be constructed with polynomial work in the explicit dimension and exponent bit lengths. For general $N$, the same argument first gives the relation modulo $\mathrm{rad}(N)$; the elementary prime-power lift gives $u^{NP}=1\pmod N$.

`PowerPermutationCertificate` checks the cycle identities, positive product, divisibility, and size bound. The spectral matching and prime-power lift are ordinary proofs. The [matrix note](../notes/acquisition-interface.md) supplies division-safe characteristic-polynomial computation and the remaining costs.

For fixed $a,b$ and dimension cap $r\le R$, every accepted unit is already in the kernel of $x\mapsto x^{P_{R,a,b}}$. Hence

$$
\Pr(\text{acceptance}\mid u\text{ uniform unit})
\le\prod_{\ell\in\{p,q\}}\frac{\gcd(P_{R,a,b},\ell-1)}{\ell-1}.
$$

Choosing the matrix from the sample does not change this containment. A broader construction must acquire suitable sample-dependent parameters or another kind of certificate. Cayley–Hamilton alone gives a polynomial relation, not a positive power annihilator.

## 10. Relation graphs without cycle enumeration

### Proposition 8: rooted joining and normalization defects — algebra Lean-checked

Let graph vertices $x_i$ be units, with root $x_0=u$. A verified oriented edge $(i,j,a,b)$ asserts $x_i^a=x_j^b$, where $a,b>0$. A spanning tree supplies positive, **unreduced** integers $A_i,B_i$ with $u^{A_i}=x_i^{B_i}$. Every verified edge in the rooted component then gives

$$
u^{A_i a B_j}=u^{A_j b B_i}.
$$

If the two exponents differ, their absolute difference is a positive annihilator of $u$. A tree and one edge scan suffice: if every edge satisfies $A_i a B_j=A_j b B_i$, the rational potentials $A_i/B_i$ multiply consistently around every closed walk, so no closed walk has unequal exponent products. An identity vertex also gives $u^{A_i}=1$ directly.

If each label has at most $L$ bits and the graph has $v$ vertices, the extracted relation has at most $(2v-1)L+1$ bits. The `VariablePowerCycle` and `RootedRelationGraph` modules check the propagation, joining, and bit-bound algebra; the spanning-tree completeness and algorithmic costs are ordinary arguments in the [graph note](../notes/relation-graphs.md).

Cancelling a common exponent is invalid in a finite group. Its defect can instead be retained. In the commutative unit group, let $g_i=\gcd(A_i,B_i)$ and

$$
h_i=u^{A_i/g_i}x_i^{-B_i/g_i}.
$$

Then $h_i^{g_i}=1$. Direct gcd and halving readouts on $h_i$ are sound, though their distribution requires separate analysis. The integer $g_i$ annihilates this derived element, not necessarily the original source $u$.

If every node is merely $x_i=u^{e_i}$ for known positive integers $e_i$, with $e_0=1$, and every edge follows from the integer identity $e_i a=e_j b$, then all weights are consistent and every normalization defect is one. Useful graph acquisition must therefore supply additional modular information, a genuine identity, or a useful direct factor exit. The number of possible graph cycles alone supplies no probability guarantee.

## 11. An adaptive trace rule with a complete probability bound

### Proposition 9: a bounded-fiber selector remains sparse

Suppose $p<q<2p$ are distinct odd primes. For a fresh uniform unit $u$ modulo $N=pq$, set

$$
z=u^N,\qquad w=\mathrm{rep}_N(z+z^{-1}),\qquad A=w+2.
$$

Probe $\gcd(u^{A-1}-1,N)$ and $\gcd(u^{A+1}-1,N)$. A proper gcd gives a factor; gcd $N$ gives a positive relation for the original $u$. Including the initial gcd from a uniform raw sample in $1,\ldots,N-1$, the probability of any useful exit is at most

$$
\min\left(1,\frac{32}{\sqrt{p-1}}\right)<2^{6-n/4}.
$$

**Proof.** The identity

$$
(u^a+u^{-a})-(u^b+u^{-b})
=u^{-a}(u^{a-b}-1)(u^{a+b}-1)
$$

links the two scalar probes to the trace of $\mathrm{diag}(u,u^{-1})$. `TracePowerSelector` proves the identity and its field-level zero criterion.

Fix the $p$-component $x$ of order $d\mid p-1$. The corresponding trace is fixed, while the opposite trace is $y^p+y^{-p}$. Since $p\nmid q-1$, powering by $p$ permutes $\mathbb F_q^\times$, and the reciprocal trace has fibers of size at most two. The canonical global trace values have the form $w_p+pj$, $0\le j<q$. Each of the congruences $d\mid w+1$ and $d\mid w+3$ selects at most $\lceil q/d\rceil$ such indices. Hence the conditional $p$-hit probability is at most $4\lceil q/d\rceil/(q-1)$.

Averaging over orders in the cyclic local group uses

$$
S(h)=\sum_{d\mid h}\frac{\varphi(d)}d\le\tau(h)\le2\sqrt h.
$$

Adding the analogous $q$-hit bound gives at most $22/\sqrt{p-1}+8/(p-1)$. The raw nonunit mass is at most $2/(p-1)$, giving the displayed bound. Finally $N<2p^2$ and $p-1\ge p/2$ give its expression in $n$.

The [full counting argument](../notes/adaptive-power-selection.md) retains the source-dependent CRT carry and both scalar probes. No independence between $u$ and $A$ is assumed. The result concerns this specified rule: polynomial work per attempt and an exponentially large implicit parameter catalog do not, by themselves, imply inverse-polynomial acquisition. The counting proof is ordinary mathematics; its trace identities are Lean-checked.

## 12. Image-only selection preserves a precise kernel law

### Proposition 10: conditional uniformity after collision selection

Let $\phi:G\to H$ be a homomorphism of finite groups with kernel $J$ and image size $K$. Draw $X_1,\ldots,X_m$ independently and uniformly in $G$. A selector depending only on the image tuple $Y=(\phi(X_1),\ldots,\phi(X_m))$ chooses distinct indices $i,j$ with $Y_i=Y_j$, whenever a collision exists. Then $X_iX_j^{-1}$ is uniform in $J$, conditional on every such image tuple. Independent selector coins may also be used.

**Proof.** Conditional on $Y$, the lifts remain independent and uniform in their specified fibers. For each fixed $h\in J$, the pairs with ratio $h$ are exactly $(hz,z)$ as $z$ ranges through the common fiber. There are $|J|$ such pairs out of $|J|^2$. Other coordinates cancel from this ratio of counts, and independent selector coins can first be conditioned on and then averaged out.

`CollisionFiber` checks the underlying equivalence and the exact ratio-fiber cardinality. The iid conditional interpretation is an ordinary finite counting proof. Original samples that happen to be equal must be retained: their ratio is the identity, one of the kernel elements. Selection based on the original lifts, a homomorphism chosen from those same lifts, or a table of correlated powers requires a separate argument.

Apply this proposition to $G=(\mathbb Z/N\mathbb Z)^\times$ and $\phi(x)=x^E$, with a positive even public exponent $E$ fixed before the fresh samples. Write

$$
g_p=\gcd(E,p-1)=2^\alpha o_p,\qquad
g_q=\gcd(E,q-1)=2^\beta o_q,
$$

where $o_p,o_q$ are odd and $\alpha,\beta\ge1$. Then

$$
|J|=g_pg_q,\qquad K=\frac{(p-1)(q-1)}{g_pg_q},\qquad
\gamma_E=\frac{4^{\min(\alpha,\beta)}+2}{3\,2^{\alpha+\beta}}\le\tfrac12.
$$

A selected ratio satisfies $h^E=1$. The halving-only readout fails precisely when its local two-depths agree, so its conditional failure probability is $\gamma_E$. There is no additional preliminary gcd of $h-1$ in this stated protocol.

The images are iid uniform among $K$ possibilities. With $(K)_m$ the falling factorial, interpreted as zero for $m>K$, the exact unit-pool success probability is therefore

$$
\boxed{\displaystyle
s_m=(1-\gamma_E)\left(1-\frac{(K)_m}{K^m}\right).}
$$

If $m(m-1)\ge2K$, then $s_m\ge(1-\gamma_E)(1-e^{-1})>1/4$. A proved public bound $K\le U$ permits $m=\lceil\sqrt{2U}\rceil+1$. For raw uniform draws from $1,\ldots,N-1$, retaining their initial gcds changes the exact law to $1-w^m+w^m s_m$, where $w=(p-1)(q-1)/(N-1)$. This follows by conditioning a virtual complete raw list on all entries being units, even if execution stops early on a factor.

The full-pool algorithm uses $m$ powers and gcds, an image-only merge sort with $O(m\log m)$ comparisons, one inverse, and one verified halving readout. With $\ell=\mathrm{bitlength}E$, a safe expected bit cost is

$$
O\!\left(m\ell n^2+mn^3+m\log(m)(n+\log m)+\ell n^2+n^3\right).
$$

Thus polynomial construction of a polynomial-bit $E$ and a proved polynomial bound on $K$ suffices for expected-polynomial work. The [pool derivation](../notes/image-collision-pool.md) specifies the protocol and its costs. The image bound remains an assumption. It is already sufficient for the earlier fixed-exponent local-identity readout: for $H_pH_q=K$, its identity-union mass satisfies $H_p^{-1}+H_q^{-1}-K^{-1}\ge2/\sqrt K-1/K$. The new content is the exact selection and pooling law, not a stronger unconditional factorization conclusion.

## 13. A shared anchor gives joint independence

### Proposition 11: the complete image-forest law

In the setting of Proposition 10, fix one anchor in each equal-image class, using only the full image list. Form the ratio of every other element of the class to its anchor. If $D_m$ distinct images occur, all $m-D_m$ ratios are jointly independent and uniform in $J$, conditional on that image list.

**Proof.** In each class, choosing the anchor lift and every kernel ratio reconstructs every original lift uniquely: $X_j=H_jX_a$. Across $D_m$ classes, every prescribed ratio vector therefore has exactly $|J|^{D_m}$ lift tuples, among $|J|^m$ possibilities. This proves the joint law, including shared anchors. `CollisionStar` checks the star product equivalence and exact joint-fiber cardinality; the product across classes and probability interpretation are ordinary counting arguments.

For the even-power map and halving-only readout of Section 12, let $\gamma=\gamma_E$. The forest is fixed before any ratio is examined. Execute its readouts in a predetermined order, stopping at the first factor. Given the images, complete failure has probability $\gamma^{m-D_m}$. Hence

$$
F_m=\mathbb E\,\gamma^{m-D_m}
=\frac1{K^m}\sum_{d=0}^{\min(m,K)}(K)_d S(m,d)\gamma^{m-d},
\qquad \Pr(\text{factor}\mid\text{unit pool})=1-F_m,
$$

where $S(m,d)$ is the Stirling number of the second kind. An exact nonnegative recurrence avoids a sum over image tuples: if $\gamma=A/B$, initialize $W_{0,0}=1$ and use

$$
W_{j+1,d}=B(K-d+1)W_{j,d-1}+A d W_{j,d},
\qquad F_m=\frac{\sum_dW_{m,d}}{(KB)^m},
$$

with unavailable entries zero. For example, the general symbolic laws are

$$
1-F_2=\frac{1-\gamma}{K},\qquad
1-F_3=\frac{(1-\gamma)(3K-2+\gamma)}{K^2}.
$$

The exact expected number of executed ratio readouts is

$$
\mathbb E[\text{readouts}]=\frac{1-F_m}{1-\gamma}\le2.
$$

Indeed, for $r=m-D_m$ available independent trials, the expectation is $1+\gamma+\cdots+\gamma^{r-1}$, interpreted as zero for $r=0$. All $m$ image powers remain charged, and a complete miss may execute all $m-D_m$ ratios. With a cached inverse per used anchor, the expected bit-cost bound of Section 12 continues to hold. Raw sampling changes success to $1-w^m+w^m(1-F_m)$.

The gain and its scope are exact. With $c_m=1-(K)_m/K^m$,

$$
(1-\gamma)c_m\le1-F_m\le c_m
\le\min\left(1,\frac{m(m-1)}{2K}\right).
$$

Thus the forest improves single-selected-collision success by at most a factor of two, and constant success still requires $m=\Omega(\sqrt K)$ for this full-image collision channel. This bound does not cover partial local collisions detected by gcds of unequal images, other readouts, or other source distributions. The [forest proof](../notes/image-collision-forest.md) specifies the full algorithm and its costs. Shared anchors remove a correlation obstacle; a general polynomial-cost acquisition theorem remains open.

## 14. Succinct covers and integer relation witnesses

A graph cover can change the root relations. A single loop $x^2=x$ forces a unit $x=1$, whereas its $k$-cycle cover with $x_i^2=x_{i+1}$ closes exactly when $u^{2^k-1}=1$. For $1\le k\le R$, all these relations divide the containing exponent $\prod_{j=1}^R(2^j-1)$, with $O(R^2)$ bits. The bound uses the number of lifted vertices, not the size of the base graph.

More generally, with a fixed public alphabet of $s$ positive scalar edge labels and at most $V$ explicit vertices, the rooted joins use products of at most $2V-1$ labels. There are at most $\binom{2V-1+s}{s}$ distinct such monomials. For constant $s$, the product of these monomials and their nonzero pairwise differences has polynomial bit length and contains every identity-anchor or inconsistent-edge root certificate. This containment does not bound direct factor exits or succinct covers of unbounded numerical degree; the [full argument](../notes/critical-path.md) states its hypotheses and costs.

Large degree alone does not force large readout cost. For positive $k$, a cycle with multiplication transport $x_i=u^i z$ closes exactly when $u^k=1$. A binary $k$ has only $O(\log(k+1))$ bits, and this closure can be verified by ordinary modular powering in polynomial work in $n$ and that bit length. In contrast, the particular written certificate $2^k-1$ has $k$ bits. `GraphCovers` checks these two closure identities and the bounded-product implication.

### Proposition 12: a selected-source integer witness — Lean-checked

Let $g_1,\ldots,g_d$ lie in a commutative group. Let $B$ be a rectangular integer matrix with verified column relations

$$
\prod_{i=1}^d g_i^{B_{i\ell}}=1\qquad\text{for every column }\ell.
$$

If an integer vector $z$ and nonzero integer $M$ satisfy $Bz=M e_j$, then

$$
g_j^{|M|}=1,\qquad |M|>0.
$$

**Proof.** Raise column $\ell$ to exponent $z_\ell$ and multiply all resulting identities. Commutation gives exponent $\sum_\ell B_{i\ell}z_\ell$ on generator $g_i$, leaving $g_j^M=1$. Inverting when necessary gives the positive absolute-value relation. `MonomialCertificate` checks this proof for finite row and column types, including singular and rectangular arrays.

For a square $B$ with nonzero determinant, the adjugate supplies such a witness with $M=\det B$. If $H=\max(1,\max_{i\ell}|B_{i\ell}|)$, then $|\det B|\le d!H^d$, so its bit length is $O(d\log(d+1)+d\log(H+1))$. Determinant computation and column verification have polynomial bit cost in their explicit input sizes. This adjugate specialization and cost analysis are ordinary proofs; no permutation expansion of the determinant is required.

Singular matrices can retain the selected-source witness. For example, multiplication transport on $(x,u)$ has column exponent matrix

$$
A=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
A^k-I=\begin{pmatrix}0&0\\k&0\end{pmatrix}.
$$

The first column of the closure matrix is $k e_2$, giving $u^k=1$ whenever the transport closes. Its entries have $O(\log(k+1))$ bits. General matrix powers need not have this size bound; construction, verification, witness length, and source linkage must each be justified. The [cover note](../notes/graph-covers.md) gives the explicit interface.

## 15. Subgroup presentations and compact sampling

Reidemeister–Schreier provides a subgroup construction. Given a finite presentation $\Gamma=\langle a_1,\ldots,a_r\mid R\rangle$, an index-$D$ subgroup, a verified right-coset action, and a Schreier transversal, its generators have the form

$$
s_{t,a}=ta\,\overline{ta}^{-1}.
$$

Rewriting conjugated relators produces a subgroup presentation. For explicit coset tables and a tree transversal, the rewriting uses $O(Dr+D\sum_{r_0\in R}|r_0|)$ table steps, after acquiring the coset data. Shared transversal images similarly evaluate Schreier generators using $O(Dr)$ group operations. Compressed actions can have different costs; this explicit-index bound is not a lower bound for every representation.

To use Proposition 12, the arithmetic generator images and relations must be verified. An abstract return to the base coset only asserts subgroup membership. Already $\Gamma=\langle a\rangle\cong\mathbb Z$ and its subgroup $\langle a^k\rangle$ have a computable $k$-cycle action and a one-generator subgroup presentation, but an arbitrary arithmetic image $a\mapsto u$ need not satisfy $u^k=1$.

For relators inherited from an already verified homomorphism into commuting units, abelianization makes the relation explicit. Let $B_0$ contain the base-relator exponent sums, $S$ the base-word exponent sums of the Schreier generators, and $B_H$ the rewritten-relator exponent sums. Then

$$
S B_H=B_0 C.
$$

Here $C$ records the conjugated base relators; conjugation vanishes under exponent summation. Thus $B_Hz=Mw$ implies $B_0(Cz)=M(Sw)$. If the source is already linked to that base word, this scalar consequence is inherited from the base relation lattice. This implication does not cover separately acquired arithmetic relations, subgroup representations that do not extend to the base group, noncommutative readouts, or direct factors. These are ordinary presentation arguments, not Lean claims.

### Proposition 13: exponentially many compactly sampled subgroups

For each binary $k\times k$ matrix $A$, define

$$
H_A=\{(x,Ax):x\in\mathbb F_2^k\}\le\mathbb F_2^{2k}.
$$

There are exactly $2^{k^2}$ distinct such subgroups. Each has index $2^k$, can be sampled uniformly with $k^2$ independent fair bits, and admits the compact coset map

$$
s_A(x,y)=y-Ax.
$$

**Proof.** Projection onto the first coordinate identifies $H_A$ with $\mathbb F_2^k$. Distinct matrices have distinct graphs. The syndrome map is surjective, with kernel $H_A$, and its translations describe the coset action. Matrix-vector multiplication and syndrome comparison take $O(k^2)$ bit work. No list of the $2^k$ cosets is needed.

`CompactSubgroups` checks the graph/kernel identity, syndrome surjectivity, injectivity of the graph family, triangular coordinates, and explicit graph/fiber equivalences for general linear maps. The numerical binary cardinalities, exact sampling law, and bit costs above are ordinary finite-dimensional arguments.

Pulling these subgroups back under the free group on $2k$ generators preserves the compact action and index, although the full free rank is $1+2^k(2k-1)$. Thus an exponentially large subgroup family and exponential cover degree are both compatible with a polynomial-size sampling description. This is a concrete candidate family in the finite-quotient approach to subgroup growth; it does not rely on an asymptotic counting estimate.

The remaining arithmetic assertion is a success bound for a specified construction using these samples. A representation of the finite elementary-abelian group itself has only elements of order dividing two in its image. A free-group representation can contain an arbitrary source, but a zero syndrome then asserts membership rather than arithmetic annihilation. A valid construction must bridge that distinction by producing verified linked relations, a suitable representation, or a direct factor with inverse-polynomial probability. The [critical-path review](../notes/critical-path.md) keeps this quantitative target separate from the established sampling and certificate theorems.

## 16. Arithmetic images of the compact subgroup family

### Proposition 14: power containment — algebra Lean-checked

For commuting units $a_i,b_j$, let $K=\langle a_i,b_j\rangle$ and map
$\mathbb Z^{2k}$ onto $K$ by these generators. For a prime $\ell$ and
$A\in\mathrm{Mat}_k(\mathbb F_\ell)$, lift the graph to

$$
L_A=\{(x,y):y-Ax\in\ell\mathbb Z^k\}.
$$

Its arithmetic image is

$$
S_A=\left\langle c_i=a_i\prod_j b_j^{A_{ji}},\ b_j^\ell\right\rangle,
\qquad K^\ell\subseteq S_A\subseteq K.
$$

Indeed $a_i^\ell=c_i^\ell\prod_j(b_j^\ell)^{-A_{ji}}\in S_A$;
commutativity then supplies the power of every element of $K$.
`SubgroupPowerImage` checks this generator argument for signed integer
exponents, as well as power containment under arbitrary surjective group
homomorphisms.

Let $V=K/K^\ell$, and let $U,W$ record the classes of the two generator
lists. With $\pi:K\to V$, the exact image description is

$$
S_A=\pi^{-1}\!\left(\mathrm{im}(U+WA)\right).
$$

For a semiprime unit group, $|K/K^\ell|=|K[\ell]|\le\ell^2$, so
$\dim_{\mathbb F_\ell}V\le2$. In particular, the binary family has at most
five possible arithmetic images under this fixed representation. The
relative quotient $K/K^2$ need not embed in the ambient square-class
quotient; the torsion count proves the bound without assuming that embedding.
Every binary image retains the entire odd-order part of $K$.

The image law can be counted exactly. Fix $U,W$ before a fresh uniform
matrix $A$, write $H=\mathrm{im}W$, $w=\dim H$, $d=\dim V$,
$m=d-w$, and $n_0=k-m$. A subspace $T$ has positive probability only if
$T+H=V$. For $t=\dim(T\cap H)\le n_0$,

$$
\Pr(\mathrm{im}(U+WA)=T)
=\frac{\prod_{i=0}^{t-1}(\ell^{n_0}-\ell^i)}
       {\ell^{wn_0+m(w-t)}}.
$$

To prove the formula, choose a complement of $H$ and column coordinates
in which projection of $U$ is $[I_m\ 0]$. The remaining $n_0$ columns are
uniform in $H$; their full-rank count on $T\cap H$ gives the numerator.
Each of the first $m$ columns must lie in a specified coset of $T\cap H$,
giving the remaining denominator. This is an ordinary counting proof;
the [distribution note](../notes/subgroup-image-distribution.md) includes
all degenerate cases.

For example, when $d=w=2$ and $\ell=2$, the zero subspace has mass
$4^{-k}$, each of the three lines has mass $(2^k-1)/4^k$, and the full
plane has mass $1-3\cdot2^{-k}+2\cdot4^{-k}$. These are probabilities of
subgroup images, not probabilities of uniformly sampled elements inside
them. The theorem does not constrain parameter choices depending on an
arithmetic character; that conditional law must be computed separately.

## 17. Character kernels and the complexity of their construction

For the additive Jacobi character $\chi:K\to\mathbb F_2$, let
$\alpha_i=\chi(a_i)$ and $\beta_j=\chi(b_j)$. If $\beta\ne0$, a pivot
in that row permits exact uniform sampling of the $2^{k(k-1)}$ matrices
satisfying $\beta A=\alpha$. Every compiled generator
$c_i=a_i\prod_jb_j^{A_{ji}}$ and every $b_j^2$ then lies in the character
kernel. Consequently

$$
K^2\subseteq S_A\subseteq K\cap\ker\chi<K.
$$

`CharacterFilteredImage` checks the character-kernel and strict-containment
implications. They do not assume that the resulting subgroup is uniformly
sampled element by element. If $K/K^2$ has dimension two and the $b_j$
span it, the conditional image equals $K^2$ with probability $2^{-k}$ and
$K\cap\ker\chi$ otherwise. This follows because each constrained output
column is independently uniform in the one-dimensional character kernel.

### Proposition 15: exact kernel generation — Lean-checked

Let $g_1,\ldots,g_m$ generate a commutative group $K$, and let
$\varepsilon_i=\chi(g_i)\in\{0,1\}$. Choose a listed pivot $t=g_s$ with
$\varepsilon_s=1$. Define

$$
h_i=g_i t^{\varepsilon_i},\qquad h_s=t^2.
$$

Then $\langle h_i\rangle=K\cap\ker\chi$. Every corrected generator lies
in the kernel. Conversely, if $g=\prod_i g_i^{n_i}$ belongs to the kernel,
then $\sum_i n_i\varepsilon_i=2r$ for some integer $r$, and

$$
g=\prod_i h_i^{n_i}(t^2)^{-r}.
$$

`CharacterKernel` proves the corresponding exact subgroup equality by
closure induction, including the positive-correction version. It explicitly
assumes the character equations, a nonidentity involution as pivot image,
and pivot membership. With a listed negative pivot, its square is already
one corrected output. If no generator has negative character, the kernel
is the original generated group.

If $r_-$ inputs have negative character, this compiler requires exactly
$r_-$ group multiplications and no inversions: $r_--1$ nonpivot corrections
and one reused square. For $m=2k$ and $n$-bit modular units, input gcd and
Jacobi evaluation give the bit-work upper bound

$$
O\!\left(k(g(n)+j(n))+r_-\mu(n)+kn\right),
$$

where $g,j,\mu$ bound gcd, Jacobi, and modular multiplication costs. A
conservative elementary specialization is $O(kn^3)$, with $O(kn)$ bits
of integer payload. This constructs an exact subgroup, not a factor or
an annihilator of its odd-order part.

There is a restricted exact optimality statement. In a free abelian group
on $m$ independent input generators, this nontrivial character kernel has
rational rank $m$. Only $m-r_-$ initial generator wires are themselves in
the kernel. A multiplication/inversion program with $T$ gates supplies at
most $T$ further kernel wires, so an explicit generating-list output has
rank at most $m-r_-+T$. Therefore $T\ge r_-$, attained by the construction.
The identity is the only additional initial group constant in this model.
This rank proof and its operation model are ordinary mathematics; they do
not assert a lower bound for finite-modulus arithmetic or factoring.

### Prescribed monomial transforms are a different output

If the entire ordered transform $c_i=a_i\prod_jb_j^{A_{ji}}$ is required,
block tables give the bound

$$
T(k,h)\le\sum_{\text{blocks }B}(2^{|B|}-|B|-1)
             +k\lceil k/h\rceil+k.
$$

Each table reuses the identity and singleton inputs. The last $k$ products
are the optional $b_j^2$. Taking $h=\lfloor\log_2 k\rfloor$ for $k\ge2$ gives
$O(k^2/\log k)$ multiplications, while streaming one table at a time uses
$O(k)$ group registers. Packed matrix access adds $O(k^2)$ bit work.

For completeness, in the formal multiplication/inversion model on the
$2k$ independent generators, $T$ gates and $k$ ordered outputs have at most
$(2W^2)^T W^k$ descriptions, $W=2k+T+1$. Distinct matrices give distinct
formal output tuples. For $k\ge64$, at most a fraction $2^{-k^2/2}$ of
the affine family $\beta A=\alpha$ can therefore be computed with at most
$\lfloor k^2/(32\lceil\log_2k\rceil)\rfloor$ gates. The
[full counting proof](../notes/monomial-compilation-complexity.md) supplies
the constants and permits a different optimal program for every matrix.
This gives matching typical $\Theta(k^2/\log k)$ generic gate complexity
for the prescribed transform. It is not an optimality claim for producing
some proper subgroup: Proposition 15 has the cheaper output contract.

Finally, properness must be separated from the factor readout. If
$p\equiv q\equiv3\pmod4$, every Jacobi-positive unit has equal intrinsic
two-depths at the two primes. Halving-only with a supplied global
annihilator then misses on every element of this character kernel. This
pointwise fact does not restrict other gcds, sources, or representations;
it identifies why the kernel construction alone is not a general
factorization algorithm.


## 18. Noncommutative images and exact projective sampling

The compact family from Section 15 can have many source subgroups but a
single arithmetic image. This can be proved constructively for
$SL_2(\mathbb Z/N\mathbb Z)$. A nonnormal stabilizer then gives a different
compact action, together with an exact uniform sampler and an explicit
chart law. None of these statements assumes access to the factors.

### Proposition 16: square generation and inherited images — ordinary proof

Let $N=pq$ be a product of distinct odd primes, $R=\mathbb Z/N\mathbb Z$,
and $G=SL_2(R)$. Then $G$ is generated by its squares. Every matrix is a
product of seven elementary unipotents, obtainable with polynomial bit work.

Write
$$
U(x)=\begin{pmatrix}1&x\\0&1\end{pmatrix},\qquad
L(x)=\begin{pmatrix}1&0\\x&1\end{pmatrix}.
$$
For $T=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in G$,
one of $a+zc$, $z=0,1,2$, is a unit. Indeed, unimodularity of the first
column excludes at most one of these three distinct candidates at each
residue prime. At most two candidates are excluded across both components.
The unit pivot can therefore be found with three gcd checks; any proper
gcd encountered may instead be retained as a factor.

For such $z$, put $t=a+zc$ and $b'=b+zd$. Direct multiplication gives
$$
T=U(-z)L(c/t)\mathrm{diag}(t,t^{-1})U(b'/t),
$$
and
$$
\mathrm{diag}(t,t^{-1})
   =U(t-1)L(1)U(t^{-1}-1)L(-t).
$$
These are the seven claimed unipotent factors. The unit inverse and all
matrix operations have polynomial bit cost. Since $2$ is a unit,
$$
U(x)=U(x/2)^2,\qquad L(x)=L(x/2)^2.
$$
Consequently $G^2=G$, where $G^2$ denotes the subgroup generated by squares.

Now let a source group $\Gamma$ map surjectively onto $G$. A pullback
$H_A$ of a graph subgroup in an elementary abelian two-quotient of $\Gamma$
contains every source square. Its arithmetic image therefore contains
every target square and equals $G$. This is true for every matrix $A$,
including an adaptively chosen one. It is a statement about this inherited
normal-subgroup mechanism, not about nonnormal stabilizers, independent
representations of a selected subgroup, or the distribution induced by
a particular word sampler.

When $p,q\ge5$, the stronger perfectness statement is also elementary.
For $D=\mathrm{diag}(2,1/2)$, with
$[g,h]=ghg^{-1}h^{-1}$,
$$
[D,U(x)]=U(3x),\qquad [D,L(x)]=L(-3x/4).
$$
Since $3$ and $4$ are units, every elementary unipotent is a commutator.
Thus $[G,G]=G$, and any inherited kernel of an abelian source quotient has
full image under a surjection onto this $G$.

The abstract transfer of power containment under a surjective homomorphism
is checked in
[SubgroupPowerImage](../formalization/Wimmelbilder/SubgroupPowerImage.lean).
The explicit $SL_2$ generation, perfectness, and their algorithmic cost
arguments above are ordinary proofs.

### Proposition 17: public uniform projective and group samplers — ordinary proof

Let $B_N$ be the upper-triangular determinant-one subgroup of $G$.
The coset space $G/B_N$ identifies with the projective line
$\mathbb P^1(R)$: primitive columns $(a,c)$, meaning
$\gcd(a,c,N)=1$, modulo unit scaling.

Draw $(a,c)$ uniformly from $R^2$ and reject nonprimitive pairs.
Acceptance has probability
$$
\theta=(1-p^{-2})(1-q^{-2}),
$$
bounded below by a positive constant. The sampler uses gcds and uniform
integer sampling only, with expected polynomial bit work. Proper rejected
gcds may alternatively be returned as factors.

Every projective point has exactly $\varphi(N)$ primitive representatives.
To see freeness of unit scaling, if $\lambda(a,c)=(a,c)$, a Bezout
combination of the primitive pair gives $\lambda=1$. Hence a uniform
accepted pair represents an exactly uniform projective point. Neither a
canonical representative nor the group order is required. Applying a
determinant-one matrix to the pair gives the compact projective action.

The same construction samples $G$ uniformly. Compute $\alpha,\beta$ with
$a\alpha+c\beta=1$ modulo $N$. A second column of determinant one is
$(-\beta,\alpha)$, and all completions are uniquely
$$
(-\beta,\alpha)+t(a,c),\qquad t\in R.
$$
Choose $t$ uniformly. Each primitive first column has exactly $N$
completions, so the resulting matrix is exactly uniform in $G$. This gives
a constructive sampler even though the numerical group order is not known.

### Exact charts distinguish sampling from counting

CRT gives
$$
I_N=|\mathbb P^1(R)|=(p+1)(q+1)=N+p+q+1.
$$
Each local projective point lies in its affine chart or is its point at
infinity. Consequently a uniform point represented by a primitive $(a,c)$
has the exact public-gcd law
$$
\begin{array}{c|cccc}
\gcd(c,N)&1&p&q&N\\ \hline
\Pr&N/I_N&q/I_N&p/I_N&1/I_N .
\end{array}
$$
The dense chart is represented by $(x,1)$, $x\in R$. The mixed chart
pieces have $q$ and $p$ points, and the double-infinity point is unique.
These counts use the factors only in their proof.

Thus this chart readout returns a proper factor with probability
$(p+q)/I_N$. Sampling independently until any boundary point has mean
$I_N/(p+q+1)$, which is $\Theta(\sqrt N)$ when $p<q<2p$.
This is an exact statement about the specified sampling/readout procedure,
not a general lower bound for projective invariants or compressed counting.

Retaining the initial nonprimitive gcds has an equally exact total law.
Redraw only the zero pair, return a proper $\gcd(a,c,N)$ when present,
and otherwise use the primitive chart gcd. For a uniform nonzero pair set
$$
z=\begin{cases}c,&c\ne0,\\a,&c=0.\end{cases}
$$
Each nonzero residue $z$ has exactly $N+1$ preimages: $c=z$ with arbitrary
$a$, and $(a,c)=(z,0)$. The combined factor event is exactly
$\gcd(z,N)>1$. Its probability is therefore
$$
\frac{p+q-2}{N-1},
$$
the ordinary raw-scalar gcd probability. Conditional on reaching the
primitive branch, the projective point remains uniform. Additional matrix
invariants, comparisons between several points, or sources chosen from the
observed coordinates require separate analyses.

An exact index computation would be different. From $I_N$ one obtains
$S=p+q=I_N-N-1$, followed by
$$
p,q=\frac{S\mp\sqrt{S^2-4N}}2
$$
with polynomial integer work. Compact action, exact uniform sampling,
and exact index computation are distinct operations. The first two have
been supplied here; a polynomial-cost exact-counting method for this
instance would solve the promised factorization problem. It is not implied
by the existence of the sampler or a compact coset description.

Section 17 already supplies the cheaper exact Jacobi-kernel construction
when that subgroup is the requested output. A useful subsequent theorem
must concern an actual arithmetic readout or derived-source law, a smaller
subgroup with justified acquisition, a nonnormal action, or an arithmetic
representation outside the inherited-image mechanism. The subgroup-image
and chart laws specify these distinctions without excluding such
constructions. The [detailed critical-path note](../notes/subgroup-image-critical-path.md)
contains the complete ordinary proofs and their scope; the sampler and
chart laws are not asserted to be Lean-formalized.

## 19. Projective collision pools and shared polynomial readout

For independent uniform projective points modulo $N=pq$, put $a=p+1$,
$b=q+1$, $I=ab$. A proper gcd of two representatives' determinant occurs
exactly when their local projective coordinates agree at one prime and
disagree at the other. Equality at both primes gives gcd $N$.

### Proposition 18: equality partitions and the exact pool law

The module
[EqualityPartition](../formalization/Wimmelbilder/EqualityPartition.lean)
checks, for arbitrary coordinate maps $x,y$, that absence of a pair
agreeing in exactly one coordinate is equivalent to
$$
\forall i,j,\qquad x_i=x_j\ \Longleftrightarrow\ y_i=y_j.
$$
It also constructs the compatible bijection between occupied coordinate
images. The finite counting argument that follows is an ordinary proof.

A failing list of $m$ points therefore has one common equality partition.
For a partition into $d$ nonempty blocks, assigning distinct labels to its
blocks gives $(a)_d(b)_d$ lists. Hence its exact failure probability is
$$
F_m=I^{-m}\sum_{d=0}^m {m\brace d}(a)_d(b)_d.
$$
The conventions ${0\brace0}=1$ and $(a)_d=0$ for $d>a$ include empty
pools and whole-modulus repetitions. This proof does not assume that
different pair tests are independent.

For $p<q$, the dependence-safe bounds are
$$
\left(1-\frac1b\right)\left(1-\frac{(a)_m}{a^m}\right)
\le1-F_m\le
\min\left(1,\binom m2\left(\frac1a+\frac1b-\frac2{ab}\right)\right).
$$
The upper bound sums single-pair probabilities. For the lower bound,
condition on the entire first-coordinate list and, if it has a collision,
select its first pair using only that list. Its two second coordinates
still disagree with probability $1-1/b$. This selection is used only in
the proof; the public determinant readout does not require local labels.

Since $(a)_m/a^m\le\exp(-m(m-1)/(2a))$ for $m\le a$ and is zero
otherwise, $m=\lceil\sqrt{2a}\rceil+1$ gives success greater than $1/2$.
Conversely the upper bound is at most $m(m-1)/a$. Constant success thus
requires and is attained by $\Theta(\sqrt p)$ samples in this model,
or $\Theta(N^{1/4})$ on balanced inputs. Independent blocks amplify the
success; the claim is specific to the stated source and determinant event.

### Proposition 19: a shared readout preserves every affine pair event

For an affine list modulo $N$, remove exact whole-modulus duplicates and
write the remaining residues as $z_1,\ldots,z_r$. Put
$$
P(X)=\prod_j(X-z_j),\qquad P'(z_i)=\prod_{j\ne i}(z_i-z_j).
$$
The derivative identity and its nonunit-product equivalence are checked
over arbitrary commutative rings in
[CollisionDerivative](../formalization/Wimmelbilder/CollisionDerivative.lean).
The factor refinement and complexity proof below are ordinary arguments.

All pair differences are units if and only if every derivative value is
a unit. A proper $\gcd(P'(z_i),N)$ returns a factor. If this gcd is $N$,
build the scalar product tree of the differences from this one $z_i$ and
descend through a nonunit child. A leaf cannot have gcd $N$, because exact
duplicates were removed. The descent therefore finds a proper factor.
It requires only one scalar tree, $O(r)$ additional multiplications and
$O(\log(r+1))$ descent gcds. Thus simultaneous collisions at both primes
are retained, including those that mask each other in a product.

Product and monic remainder trees compute all $P'(z_i)$ together. Monic
division works over the composite ring; no inverse of a point difference
is used. If $\mathcal M_N(r)$ is a regular bit-cost bound for polynomial
multiplication of length $O(r)$ modulo $N$, this gives
$$
O\!\left(\mathcal M_N(r)\log(r+1)+r g(n)+r\mu(n)
                         +mn\log(m+1)\right)
$$
bit work, including deduplication, where $g,\mu$ bound scalar gcd and
modular multiplication. The polynomial method and the full descent proof
are detailed in the [pool note](../notes/projective-collision-pool.md).
The algorithmic cost is an ordinary proof and depends on the polynomial
backend used; schoolbook implementations do not inherit a faster bound.

A public projective readout first tests the second coordinate's gcd.
A mixed chart immediately gives a factor; the common point at infinity
has no useful pair determinant with the remaining affine chart and can
be discarded. Normalize all other points and apply the affine readout.
This extension can also succeed from the chart test alone, so its complete
success event is larger than the pair event counted by $1-F_m$.
In fact the chart-plus-pair success is exactly $1-F_{m+1}$: the chart
gcds are determinant comparisons with the fixed point at infinity. The
common partition's anchor block has fixed labels, giving failure
$I^{-m}\sum_d {m+1\brace d+1}(a-1)_d(b-1)_d=F_{m+1}$.
Alternatively, uniform affine residues have the same partition law with
$a=p$, $b=q$, and the same $\Theta(\sqrt p)$ sample order.

### A quantitative target for a different source

For independent draws from any joint local law $\pi_{xy}$, write
$\alpha_x=\sum_y\pi_{xy}$, $\beta_y=\sum_x\pi_{xy}$ and
$h(x,y)=\alpha_x+\beta_y-2\pi_{xy}$. Then single-pair and overlapping-pair
success have exact probabilities
$$
s=\sum_x\alpha_x^2+\sum_y\beta_y^2-2\sum_{x,y}\pi_{xy}^2,
\qquad r=\sum_{x,y}\pi_{xy}h(x,y)^2.
$$
If $Z$ counts successful pairs among $m$ draws,
$$
\mathbb EZ=\binom m2s,\qquad
\mathbb EZ^2=\binom m2s+6\binom m3r+6\binom m4s^2.
$$
For positive expectation, Cauchy--Schwarz gives
$\Pr(Z>0)\ge(\mathbb EZ)^2/\mathbb EZ^2$. These ordinary identities
allow dependence between a point's two coordinates while retaining
independence between draws. They identify a concrete target for a new
source: prove bounds for its actual $s,r$ and its construction cost.
The quadratic number of comparisons alone does not determine their gain.
In this iid pair model, an inverse-polynomial lower bound on $s$, with
polynomial expected sampling cost, suffices by disjoint pair attempts.
Conversely the union bound makes inverse-polynomial $s$ necessary for
inverse-polynomial success from polynomial-size pools. Constructing a
public source with such a proved usable bound remains unresolved.

## 20. Local concentration and the cost of conditioning

Let $\pi_{xy}$ be a nonnegative joint law with marginals $\alpha,\beta$.
For two independent draws, define
$$
A=\sum_x\alpha_x^2,\qquad B=\sum_y\beta_y^2,
\qquad Q=\sum_{x,y}\pi_{xy}^2.
$$
The pair-mismatch identity in Section 19 now has a checked weighted form.
[LocalCollisionMass](../formalization/Wimmelbilder/LocalCollisionMass.lean)
proves $S+2Q=A+B$ for arbitrary finite commutative-semiring weight tables,
with $S$ defined by the exact one-coordinate mismatch indicator. For
nonnegative rational weights it proves $Q\le A,B$ and
$$
|A-B|\le S\le A+B.
$$
For normalized weights $S=s$; for integer counts of total mass $T>0$,
divide the squared quantities by $T^2$. These interpretations concern
independent draws from the specified joint law, without assuming that
the two coordinates within a draw are independent.

Thus a public polynomial-cost source with
$|A-B|\ge n^{-C}$, for a fixed $C$, would suffice for inverse-polynomial
pair success. This is a sufficient condition, not a necessary one.
Obtaining such a difference requires an actual arithmetic construction.

Two ordinary bounds clarify the role of conditioning. If the local
marginals remain uniform on sets of sizes $a,b>0$, then
$$
Q\ge\frac1{ab},\qquad
s\le\frac1a+\frac1b-\frac2{ab},
$$
with equality precisely for the independent uniform joint law. Expand
$\sum_{x,y}(\pi_{xy}-1/(ab))^2\ge0$ to prove the first assertion and
its equality case. Coupling these fixed uniform marginals cannot improve
this iid pair rate.

More generally, let a fixed source pass a rejection predicate with
probability $\eta>0$. With the output map and pair event fixed, two
independently accepted draws have success $s_C$ satisfying
$$
\eta^2s_C=\Pr(\text{base pair succeeds and both draws pass})\le s.
$$
The expected proposals per accepted draw are $1/\eta$. Consequently
inverse-polynomial acceptance alone cannot turn a superpolynomially small
base pair rate into an inverse-polynomial one. Rejected-draw factor exits
and changed output maps are separate events.

The overlapping-pair moment $r$ from Section 19 further gives a sufficient
pool size $O(\max(s^{-1/2},r/s^2))$ for constant success. Dividing the
second moment by its squared mean bounds the three terms by
$4/(m^2s)$, $4r/(ms^2)$ and $1$. This dependence on $r$ is an upper
bound, not an optimal sample bound for every joint law. The
[concentration note](../notes/local-collision-mass.md) gives the complete
finite-weight and conditioning arguments.

## 21. Opposite quadratic types and exact norm-one source laws

Fix a public unit $D$ with Jacobi symbol $-1$ modulo $N=pq$. Write
$\varepsilon=(D/p)$, so $(D/q)=-\varepsilon$, and put
$$
H_p=p-\varepsilon,\qquad H_q=q+\varepsilon.
$$
The local quadratic algebras have opposite types: one is a product of
two fields and the other is a quadratic field. Their norm-one groups
are cyclic of these respective orders.

### Proposition 20: the public norm-one source

In $R[T]/(T^2-D)$, $R=\mathbb Z/N\mathbb Z$, let
$w=a+bT$, $\overline w=a-bT$, and $\nu(w)=a^2-Db^2$.
Draw $a,b$ independently uniformly modulo $N$. On unit norm, compute
$$
z=w/\overline w=w^2/\nu(w)
 =\frac{a^2+Db^2}{a^2-Db^2}
  +\frac{2ab}{a^2-Db^2}T.
$$
This is exactly uniform on $T_p\times T_q$. Locally, the map is
$(u,v)\mapsto(u/v,v/u)$ in the split algebra and
$w\mapsto w^{1-\ell}$ in the quadratic field. Both maps are onto the
norm-one group with kernel the scalar group of order $\ell-1$.
Equal fibers and CRT prove the claimed uniformity.

The raw unit-acceptance probability is
$$
U=\frac{(p-1)H_p}{p^2}\frac{(q-1)H_q}{q^2}\ge\frac{32}{81}.
$$
Proper norm gcds yield factors. When the norm gcd is $N$, the nonsplit
component of $w$ is zero. A nonzero norm-zero split component has both
coefficients nonzero, so $\gcd(a,N)$ yields a proper factor unless
$w=0$ globally. This refinement retains every nonunit proposal except
the global zero. These raw exits are separate from the conditional
uniform source law.

[QuadraticNormCoordinates](../formalization/Wimmelbilder/QuadraticNormCoordinates.lean)
checks norm multiplicativity and the displayed norm-one identity over
commutative rings with a supplied scalar inverse of the input norm.
It also proves the field version with a nonzero-norm hypothesis. The
finite-field groups, acquisition of the scalar inverse, fiber counts and
sampling law are ordinary proofs.

### Proposition 21: character conditioning after a fixed power

The local quadratic character of the returned torus element satisfies
$$
z^{H_\ell/2}=\left(\frac{\nu(w)}\ell\right).
$$
In the split case, the characters of $u/v$ and $uv$ agree. In the
nonsplit case the identity follows from
$w^{-(\ell^2-1)/2}=\nu(w)^{(\ell-1)/2}$, since both are signs.
Thus conditioning on the public predicate $(\nu(w)/N)=-1$ selects
exactly the opposite-character coset, with probability $1/2$, and
preserves both uniform local marginals.

Fix $E\ge1$ before drawing $w$, and let
$g_\ell=\gcd(E,H_\ell)$, $h_\ell=H_\ell/g_\ell$. Unconditioned
powered outputs are independent uniform elements of the two images
of sizes $h_p,h_q$. Under negative norm-character conditioning they are:

- independent uniform on these same images if either $h_\ell$ is odd;
- uniform on their opposite intrinsic-character coset if both are even.

Indeed, in a cyclic group $\langle\zeta\rangle$ of order $H$, the
power kernel is generated by $\zeta^h$. For odd $h$, the original
character is balanced on every fiber. For even $h$, it descends to the
image and equals its intrinsic quadratic character, because $E/g$ is
odd. If either fiber is balanced, conditioning has probability $1/2$
at every powered output, proving the full distribution statement.

The conditioned tuple-mismatch probability is therefore
$$
s_-=
\begin{cases}
1/h_p+1/h_q-2/(h_ph_q),&\text{some }h_\ell\text{ is odd},\\
1/h_p+1/h_q-4/(h_ph_q),&\text{both }h_\ell\text{ are even}.
\end{cases}
$$
This conditioning never improves the fixed-power iid tuple rate.

For the public exponent $E=N+1$, the identity
$$
N+1=H_pH_q+\varepsilon(H_q-H_p)
$$
gives $g_p=g_q=\gcd(H_p,H_q)$. The residual image orders are coprime,
so at least one is odd. Negative norm-character conditioning then leaves
the entire powered-output law unchanged. This assertion concerns
readouts of those outputs; original preimages, intermediate powers and
sample-dependent exponents have different laws.

### The individual coordinate gcds

For two uniform elements of a cyclic local torus image of order $h$,
write $I,R,S,O$ for equality of both coordinates, only the first, only
the second, or neither. Their probabilities are
$$
P_h(I)=1/h,\quad P_h(R)=\frac{h-\gcd(2,h)}{h^2},\quad
P_h(S)=\begin{cases}0,&h\text{ odd},\\
(h-2\mathbf1_{4\mid h})/h^2,&h\text{ even},\end{cases}
$$
and $P_h(O)$ is the remaining mass. First-coordinate equality identifies
$z$ and $z^{-1}$; second-coordinate equality identifies $z$ and
$-z^{-1}$. The fixed points have orders dividing two and solving
$z^2=-1$, respectively. The coordinate implications are Lean-checked;
these cyclic counts are ordinary proofs.

For independent local powered outputs, the success probability of testing
both coordinate differences is exactly
$$
1-\sum_{t\in\{I,R,S,O\}}P_{h_p}(t)P_{h_q}(t)
\le\min(1,3/h_p+3/h_q).
$$
This stronger readout is included for $E=N+1$, before or after negative
character conditioning. It still requires an appropriately small local
image, or a changed source law, for a general inverse-polynomial bound.

With $e=\mathrm{bitlength}E$, one fresh powered sample has expected
cost $O(e\mu(n)+g(n)+j(n)+i(n)+n)$, including scalar multiplication,
gcd, Jacobi and inversion. A conservative specialization is
$O(en^2+n^3)$. Randomized acquisition of a unit $D$ of Jacobi symbol
$-1$ also takes expected constant proposals; no deterministic bound for
the least such $D$ is assumed. The
[complete torus analysis](../notes/torus-local-concentration.md) specifies
the conditioning and raw-exit scopes. These exact constructions and
laws do not yet supply the local concentration required by Section 20.

The raw exits can also be combined exactly with the pair readout. At
fixed $D,E$, let $f=1-U-N^{-2}$ be the raw factor probability after the
norm-zero refinement, and let $u=U$ or $U/2$ be the torus acceptance
probability, according to whether the character condition is imposed.
Repeat independent proposals until a factor or an accepted sample,
obtain two such samples unless a factor has already appeared, then apply
a pair readout of conditional success $c$. The complete factor
probability and expected number of raw proposals are respectively
$$
1-\left(\frac{u}{f+u}\right)^2(1-c),\qquad
\frac{f+2u}{(f+u)^2}\le\frac2{f+u}.
$$
Thus unchanged powered-output laws do not imply unchanged raw-exit
probabilities: rejecting more unit proposals exposes more raw gcds.
The formula charges those proposals and keeps their contribution explicit.

## 22. Adaptive prime-sum search and its exact rejection law

This section gives a gap-dependent algorithm and a quantitative base
selection law. It does not require a gap bound as input. Write
$D=q-p$, $L=\lceil2\sqrt N\rceil$, and $Y=p+q-L\ge0$.

### Proposition 22: the first local-order hit

Fix $m\ge1$ and draw $\alpha$ uniformly from $\{0,\ldots,N-1\}$.
First test $\gcd(\alpha,N)$, retaining a proper factor and rejecting
zero. For a unit, inspect $\gcd(\alpha^i-1,N)$ in increasing order
$1\le i<m$. Stop at the first nonunit gcd: retain a proper factor;
reject if it equals $N$. If there is no hit, retain the base.
The exact raw rejection probability is
$$
 R_m=\frac{1+\sum_{d\mid\gcd(p-1,q-1),\ d<m}\varphi(d)^2}{N}
 <\frac1N+\frac{m^3}{3N}.
$$
Indeed, the first hit is at the smaller local order. Unequal orders give
a proper gcd; equal orders $d<m$ give rejection. Cyclic groups have
$\varphi(d)$ elements of order $d$, so CRT gives the displayed count,
including the one raw zero. The bound follows from $\varphi(d)\le d$
and the sum of squares. Accepted bases have both local orders at least
$m$. If $N\ge32$ and $m\le\lfloor N^{1/5}\rfloor$, then
$R_m<11/96<1/8$. Fresh proposals therefore require fewer than $8/7$
trials in expectation to obtain a factor or a retained base.

The abstract first-simultaneous-divisibility lemma is **Lean-checked**;
the cyclic counts, CRT interpretation and waiting-time statement are
ordinary proofs. No order is supplied to the algorithm.

### Proposition 23: complete search of a prime-sum window

For a positive width $W$, choose $m=\lceil\sqrt W\rceil$ and
$J=\lceil W/m\rceil$. With a retained base, form
$$
 \beta_i=\alpha^i\ (0\le i<m),\qquad
 v_j=\alpha^{N+1-L}(\alpha^{-m})^j\ (0\le j<J).
$$
The identity $N+1-(p+q)=(p-1)(q-1)$ gives
$\alpha^{N+1}=\alpha^{p+q}\pmod N$. If $Y<W$, division with
remainder gives $Y=jm+i$ in the displayed ranges, hence $v_j=\beta_i$.
Sort the baby list and test every giant. For each match, check
$i+jm<W$, put $S=L+i+jm$, test the discriminant $S^2-4N$ and integer
parity, and verify the product of the candidate roots. A false candidate
is skipped while the remaining giants are retained. The true match
therefore gives a proper factor. Accepted babies are distinct, so its
index is unambiguous.

The exponent identity from a supplied annihilator, the discriminant
algebra, and exact interval coverage are **Lean-checked** in
[WeightedSumCertificate](../formalization/Wimmelbilder/WeightedSumCertificate.lean)
and [WeightedSumSearch](../formalization/Wimmelbilder/WeightedSumSearch.lean).
The complete algorithmic interpretation is an ordinary proof. There are
$O(1+\sqrt W)$ stored records and expected
$\widetilde O(1+\sqrt W)$ bit operations under Proposition 22's range
for $m$. Sorting and all scalar arithmetic are charged; no polynomial
product evaluator is required for these global matches.

### Corollary: an adaptive gap-dependent bound

Let $M=\lfloor N^{1/5}\rfloor$. Test widths $1,2,4,\ldots$ up to
$M^2$, clipping the last stage to that cap. After completed exhaustion
of the cap, invoke the known deterministic
$\widetilde O(N^{1/5})$ factorization algorithm.
[Harvey's theorem](https://arxiv.org/html/2010.05450v1) supplies this
fallback; the present executable implements the bounded window branch.
At each stage the guard uses fresh uniform proposals conditional on the
complete preceding history.

If $Y<M^2$, the first covering width is at most $2(Y+1)$; the sum of
the square roots of the preceding widths is $O(\sqrt{Y+1})$.
If $Y\ge M^2$, all window work is $\widetilde O(M)$ before the
fallback. Since
$$
 Y\le p+q-2\sqrt N
   =\frac{D^2}{p+q+2\sqrt N}\le\frac{D^2}{4\sqrt N},
$$
both cases give the expected bound
$$
 \boxed{\widetilde O\!\left(
       \min\{N^{1/5},\ 1+D/N^{1/4}\}\right).}
$$
The algorithm is public and the argument permits unbalanced factors.
For fixed $c$, the promise $D\le N^{1/4}(\log N)^c$ gives polynomial
expected bit complexity. This promise is not supplied for arbitrary
semiprimes. The bound is a composition of classical searches, not an
improved general exponent. See the [complete derivation](../notes/weighted-sum-search.md).

### Bit-length specialization

If $b=\mathrm{bitlength}N$ and $D<2^g$, the short-window bound
is $\widetilde O(2^{\max(0,g-b/4)})$ and the hybrid bound is
$\widetilde O(2^{\min\{b/5,\max(0,g-b/4)\}})$.
Thus the displayed guarantee is polynomial when the excess $g-b/4$
is $O(\log b)$. This is an upper bound for the specified algorithm,
not a lower bound outside that range. Gap size and the width of an
arbitrary interval of possible sums are different parameters.

For integer arithmetic, $L^2\ge4N$ and $S\ge L>0$ give
$$
 (S-L)(S+L)=D^2-(L^2-4N),\qquad
 0\le S-L\le\left\lfloor D^2/(2L)\right\rfloor.
$$
These identities and the consecutive-square certificate
$D^2<2S-1\Longrightarrow(S-1)^2<4N\le S^2$ are
**Lean-checked** in [GapCost](../formalization/Wimmelbilder/GapCost.lean).
The [bit-scale derivation](../notes/gap-bit-complexity.md) distinguishes
the formal integer bounds from their complexity interpretation.

## 23. A precision-preserving counting criterion

For a binary prefix $z$, let $C_N(z)$ count ordered pairs $(d,e)$ with
$2\le d,e<N$, $de=N$, and the fixed-length binary encoding of $d$
beginning with $z$. On the distinct-semiprime promise,
$$
 C_N(z)\in\{0,1,2\},\qquad
 C_N(z)=0\ \Longleftrightarrow\ C_N(z)\equiv0\pmod4.
$$
An exact modulo-four evaluator therefore finds a proper divisor using
at most $n$ prefix queries: query extension by zero, retain it if nonzero,
and otherwise take extension by one. A deterministic multiplication
circuit with prefix and proper-factor tests gives a polynomial-size
Boolean tensor network with exactly this count, since every input has a
unique extension to its internal wires.

Here is a sufficient contraction interface, stated as an open premise.
It requires one uniform step procedure with fixed constants and polynomial
exponents independent of $N$, the prefix and the recursion depth.
For every generated descriptor, suppose a step has polynomial bit cost,
shrinks an integer size $M$ to at most $\rho M$ for fixed $0<\rho<1$,
and preserves the unscaled value modulo $2^j$, $j\in\{1,2\}$.
Require at most a fixed $B$ child occurrences at unchanged precision,
and at most $(M+1)^d$ additional child occurrences at precision one,
whose terms have an explicit factor two. The latter terms vanish at
precision one. Descriptor lengths, coefficients, entry evaluation and
constant-size base cases must all have polynomial bit cost. No extra
precision or division by a nonunit is allowed in recovery.

Under these premises, after suppressing polynomial factors in $n$,
$$
 \begin{aligned}
 T_1(M)&\le B T_1(\rho M)+O((M+1)^a),\\
 T_2(M)&\le B T_2(\rho M)
            +O((M+1)^d T_1(\rho M)+(M+1)^a).
 \end{aligned}
$$
Choose $c>\max\{a,\log B/\log(1/\rho)\}$. Induction gives
$T_1(M)=O((M+1)^c)$ and $T_2(M)=O((M+1)^{c+d})$.
Polynomial initial size and at most $n$ queries then give polynomial
factorization on the promise. These are ordinary conditional proofs.

The [architect's source analysis](../notes/precision-two-counting-target.md)
explains why the existing valuation-weighted contraction does not yet
satisfy this interface: its recovery raises precision, and its generated
entry costs and unchanged-precision branch budget are larger. The next
construction must establish an exact recovery identity with the stated
closure and cost properties. The small initial count alone does not
establish that identity.

## 24. Variable trial cost and polynomial expected work

The objective permits expensive random executions. Fix a promised
input $N$. For a fresh trial, let $C\ge0$ be its complete bit cost and
$A$ its checked-factor event, with $\mu_N=\mathbb E[C]<\infty$ and
$s_N=\Pr(A)>0$. Independent restarts satisfy
$$
 \mathbb E[T_N]=\sum_{i\ge1}\mu_N(1-s_N)^{i-1}
              =\frac{\mu_N}{s_N}.
$$
Only the fresh trial's independence from the past is used. Its cost
and success event may be correlated. Bounds $\mu_N\le n^a$ and
$s_N\ge n^{-b}$ therefore give expected work at most $n^{a+b}$.
More generally, a polynomial ratio suffices. With adaptive trials,
uniform conditional bounds $\mathbb E[C_i\mid h]\le M$ and
$\Pr(A_i\mid h)\ge\rho$ at every reached unfinished history give
expected work at most $M/\rho$ by the same survival sum.

A bounded-trial target retains this flexibility. If $\mu_N\le M$
and $s_N\ge\rho>0$, choose
$B=\max(1,\lceil2M/\rho\rceil)$. Then
$$
 \Pr(A\ \text{and}\ C\le B)
 \ge s_N-\Pr(C>B)
 \ge s_N-\frac{\mu_N}{B}\ge\frac\rho2.
$$
The finite weighted cost-loss and half-mass inequalities are
**Lean-checked** in [CostTruncation](../formalization/Wimmelbilder/CostTruncation.lean).
The stochastic-process interpretation and charged machine costs are
ordinary proofs. Adaptive truncation requires a specified state rule
and conditional guarantees for the resulting histories.

The uniform claim bounds the expectation over random choices for every
fixed promised $N$. Averages over an input distribution are a different
scope. Rare events of probability $\epsilon$ and conditional mean cost
$H$ contribute $\epsilon H$; their presence is compatible with the
goal when that total contribution is controlled. For a randomized
weighted-search source, the remaining task is to prove a polynomial
mean-cost/success ratio or a suitable adaptive progress theorem. No
such general source is constructed by these inequalities.

## 25. Polynomial contraction with affine parity and even corrections

Let $T_v$ be explicit local tensors over $\mathbb Z/4\mathbb Z$, depending
on subsets of $w$ declared Boolean variables. Suppose each tensor's odd
support is affine over $\mathbb F_2$, allowing the empty set. Its canonical
zero-one indicator $A_v$ gives a unique decomposition $T_v=A_v+2B_v$ with
a zero-one table $B_v$. The finite identity
$$
 Z(T)=\sum_x\prod_v A_v(x)
       +2\sum_v\sum_x B_v(x)\prod_{u\ne v}A_u(x)\pmod4
$$
is **Lean-checked** in
[SquareZeroContraction](../formalization/Wimmelbilder/SquareZeroContraction.lean).
Every product of two even corrections vanishes.

The first sum is an affine solution count: zero if inconsistent, and
$2^{w-r}$ otherwise, where $r$ is the rank. For the insertion at $v$,
enumerate the local assignments with $B_v=1$ and pin their variables in
the affine system supplied by all other tensors. Only parity is needed.
A finite Boolean affine fiber has odd cardinality exactly when it has a
unique solution; this statement is **Lean-checked** in
[AffineFiberParity](../formalization/Wimmelbilder/AffineFiberParity.lean).
Gaussian elimination therefore evaluates every required contribution.
Variables absent after removing a tensor remain part of the declared
space. In particular an inconsistent base can have a nonzero correction.

The outside systems admit shared computation. Recursively bisect the
tensor list, maintaining a rollback Gaussian basis for the equations
outside the current interval. For a child, insert its sibling's equations;
afterward roll back. At a leaf this is precisely the required deleted-tensor
system. If there are $V$ tensors and $R$ affine rows, the total number of
row insertions, including the base and pins, is at most
$$
 R\bigl(1+\lceil\log_2\max(1,V)\rceil\bigr)
       +\sum_v h_v\lvert\mathrm{supp}B_v\rvert,
$$
where $h_v$ is the local arity. A triangular insertion takes at most $w$
XORs of $w+1$ bits. Affine recognition and equation construction are
polynomial in the explicit table size. These give a polynomial bit-cost
evaluator in the variable count, table description length and coefficient
bit length. The algorithm and cost proof are ordinary mathematical
arguments, separate from the two formal identities above.

Unary pins preserve the class. A polynomial-size representation in this
class preserving the multiplication circuit's open factor boundary would
therefore support the prefix queries of Section 23. Constructing that
representation is an open premise. The local gauge classification in
[the compiler note](../notes/affine-gauge-compiler.md) supplies some explicit
compatible networks; it does not place the standard multiplier in this
class. A representation of the closed scalar alone is insufficient for
prefix recovery.

## 26. A public reciprocal representation and its remaining interval count

Let $N$ be odd of bit length $n$. An ordered proper factor pair has
lengths $\alpha,\beta\ge2$ with $\alpha+\beta\in\{n,n+1\}$.
For each of these $O(n)$ length classes put $m=\alpha+\beta$. For odd
$d\in[2^{\alpha-1},2^\alpha)$, define
$$
 Q_N(d)=[Nd^{-1}]_{2^m}.
$$
Then $d$ belongs to a pair of this length class exactly when
$2^{\beta-1}\le Q_N(d)<2^\beta$. Both $dQ_N(d)$, under that interval
condition, and $N$ lie in $[0,2^m)$, so their congruence forces equality.
Every ordered pair is counted once. Prefix restrictions on $d$ fix some
bits and leave the exact public parametrization
$$
 d=a+\sum_{j\in J}2^j x_j,\qquad x_j\in\{0,1\},\quad a\text{ odd}.
$$

Over $R=\mathbb Z/2^m\mathbb Z$, the reciprocal has a unique multilinear
expansion $Q(x)=\sum_{S\subseteq J}c_S\prod_{j\in S}x_j$.
Writing $w(S)=\sum_{j\in S}j$, its coefficients satisfy
$$
 c_S\in 2^{w(S)+v_2(|S|!)}R.
$$
Indeed expand $N(a+z)^{-1}$ geometrically for
$z=\sum_j2^jx_j$ and reduce $x_j^k=x_j$ for $k>0$.
A term of support $S$ and total degree $|S|+h$ has power weight at
least $w(S)+h$; its multinomial coefficient has valuation at least
$v_2(|S|!)-h$. Thus each such term has the claimed divisibility.

In particular only subsets with $w(S)<m$ need be retained. They number
at most
$$
 \inf_{t>0}\exp\left(tm+\frac1t\right)=e^{2\sqrt m},
$$
using the generating product $\prod_{j\ge1}(1+e^{-tj})$.
Their coefficients can be acquired with shared work. Equating coefficients
in $(a+\sum_j2^jx_j)Q=N$ in the Boolean multilinear quotient gives
$$
 c_\varnothing=Na^{-1},\qquad
 \left(a+\sum_{j\in S}2^j\right)c_S
     =-\sum_{j\in S}2^j c_{S\setminus\{j\}}
       \quad(S\ne\varnothing).
$$
Every diagonal coefficient is odd and therefore invertible. The retained
subsets are downward closed, so size-ordered evaluation has total bit
cost $\mathrm{poly}(n)e^{2\sqrt{n+1}}$. These are ordinary proofs;
the construction does not use the factors of $N$.

This bound concerns acquisition of an arithmetic polynomial. It does
not evaluate the number of Boolean inputs for which its least residue
lies in the required interval. Carries can make the output-bit functions
nonlinear even when the arithmetic polynomial is linear. A polynomial
method for that interval count, or for a suitable representation closed
under these boundary tests, remains to be constructed.

## 27. Shared modular constraints and coefficient reductions

For a finite assignment pool $\Omega$, let $f,g:\Omega\to\mathbb N$
have values below $B$. For pairwise coprime positive moduli $m_j$ with
$M=\prod_jm_j\ge B$, the exact identity is
$$
 \sum_{x\in\Omega}\prod_j[\,f(x)\equiv g(x)\pmod{m_j}\,]
       =\sum_{x\in\Omega}[\,f(x)=g(x)\,].
$$
Each modular predicate uses the same assignment. This is the CRT
conjunction followed by the no-overflow bound. These implications, the
equality of the filtered solution sets and the two-modulus indicator
identity are **Lean-checked** in
[ModularConjunction](../formalization/Wimmelbilder/ModularConjunction.lean).
The product of separately summed modular counts is a different expression:
it permits different assignments in different components.

For multiplication one can use the length classes of Section 26, so
$B=2^{\alpha+\beta}$ bounds both candidate products and $N$.
In base $D$, each residue tracker has the deterministic transition
$r\mapsto Dr+d\pmod{m_j}$. Sharing the same digit $d$ across all trackers
gives a polynomial local description when the block alphabet, number of
blocks and $\sum_jm_j$ are polynomial. This local description
does not by itself bound the joint intermediate tables in a contraction.

A precise example distinguishes point evaluation from low tensor rank.
If $\gcd(N,M)=1$, the matrix
$$
 P_M(a,b)=[\,ab=N\pmod M\,],\qquad
 a,b\in(\mathbb Z/M\mathbb Z)^\times,
$$
is a permutation matrix: $b=Na^{-1}$. It has rank $\varphi(M)$ over
every field. For pairwise coprime moduli, CRT identifies it, up to
coordinate permutations, with $\bigotimes_jP_{m_j}$, whose rank is
$\prod_j\varphi(m_j)$. This bounds an ordinary linear bond across the
full $a\mid b$ cut; it is not a lower bound for arbitrary symbolic
algorithms. The permutation itself has an inexpensive inverse-map
description. The open constructive question is whether a concise state
description can also support shared digit and interval filtering and
exact contraction with polynomial expected work.

Reducing the coefficient ring is a separate operation. Contraction over
$R\times S$ equals the pair of contractions over $R$ and $S$; this finite
identity is also **Lean-checked**. CRT can reconstruct a bounded integer
count from sufficiently many coprime coefficient residues. In particular,
the promised prefix counts $0,1,2$ are already distinguished modulo three.
This observation supplies no modulo-three evaluator. Modulo four is
useful here because Section 25 actually evaluates its stated affine-parity
class. Nested moduli such as $2,4,8$ add no congruence information beyond
their largest member.

## 28. Two-point isolation and parity-only factor recovery

The modulo-four criterion in Section 23 is sufficient, but unnecessary
for count precision. On the distinct-semiprime promise the proper
ordered factor assignments are $(p,q)$ and $(q,p)$. Their first-factor
bit vectors differ. Let $S_{i,1}$ denote the assignments with that bit
$i$ equal to one. Then
$$
 a_i=|S_{i,1}|\bmod2=p_i+q_i\quad\text{in }\mathbb F_2.
$$
Some $a_i$ is one. That pin isolates exactly one of the two assignments.
For any other bit $j$, a query with just the two pins $i=1,j=1$ returns
$$
 b_{ij}=p_i p_j+q_i q_j,
$$
which is bit $j$ of the isolated factor. Hence at most $n$ isolation
queries and $n-1$ readout queries recover a factor. The second stage is
nonadaptive and no growing prefix or orientation comparator is required.
Direct division verifies the final answer.

The finite pin-parity, two-point isolation and singleton bit-readout
statements are **Lean-checked** in
[TwoPointIsolation](../formalization/Wimmelbilder/TwoPointIsolation.lean).
The semiprime divisor classification, parsimonious circuit encoding and
$2n-1$ query bound are ordinary arguments. The resulting sufficient
interface is a polynomial-cost parity evaluator for the proper-factor
network with at most two unary first-factor pins. A representation may
depend on the query, and need only preserve parity. Constructing that
representation remains open. For the acquired affine-parity class,
parity uses only its affine base count; even corrections disappear.

The moment queries can also share a fixed arithmetic contraction
schedule. In the square-zero algebra
$D=\mathbb F_2[\epsilon_0,\ldots,\epsilon_{n-1}]/
(\epsilon_j\epsilon_k:\text{all }j,k)$, attach weight
$1+b_j\epsilon_j$ to factor bit $j$. Contraction gives
$|S|+\sum_j a_j\epsilon_j$. After choosing $a_i=1$, a second pass in
$D_i[u]/(u^2)$, where $D_i$ omits $\epsilon_i$, weights bit $i$ by
$1+b_i u$ and the others by $1+b_j\epsilon_j$. The mixed coefficients
are $b_{ij}$. Both algebras have dimension $O(n)$ and multiplication
cost $O(n)$ over $\mathbb F_2$. A schedule valid for these boundary
weights therefore lifts from $W$ scalar operations to $O(nW)$ bit work.
This ordinary sharing identity does not bound $W$ for the arithmetic
network, or justify a scalar-only simplification over the lifted algebra.
For example $z^2=z$ holds on scalar $\mathbb F_2$ values but fails for
nonzero square-zero elements; agreement only on scalar inputs does not
justify such a lift.

Probabilistic polynomiality suffices. Put $Q=2n-1$. If each query aborts
or gives a wrong answer with conditional probability at most $1/(2Q)$,
uniformly over reached histories, an entire attempt succeeds with
probability at least one half. Arithmetic verification excludes false
factor outputs. Mean attempt cost $\mu_N$ then gives mean restarted
work at most $2\mu_N$, without cost-success independence within a trial.

For example, suppose fresh independent repetitions of each query return
a bit almost surely, with correctness probability at least $1/2+\gamma$
and mean cost at most $M$, uniformly over the allowed queries. An odd
number $r\ge Q/(2\gamma^2)$ of repetitions has majority error at most
$1/(4r\gamma^2)\le1/(2Q)$ by the variance bound for the number of
correct answers. The mean attempt cost is at most
$QrM+\mathrm{poly}(n)$. Polynomial $M$ and inverse-polynomial
$\gamma$ thus suffice for polynomial expected factorization. These are
ordinary conditional probability arguments, not guarantees established
for the current contraction constructions.

## 29. Sound linear consequences and expected candidate size

Encode the multiplication circuit and its unary pins by quadratic
equations $g_a=0$ in the Boolean ring
$$
 \mathcal B_V=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i).
$$
The uniquely determined internal wires preserve the count. Let $F_d$
be the vector space of multilinear polynomials of degree at most $d$.
For a fixed degree bound $D$, form the row space
$$
 \mathcal M_D(g)=\sum_{a:\deg g_a\le D}g_aF_{D-\deg g_a}.
$$
Its intersection with $F_1$ consists of sound affine consequences.
Eliminate higher-degree columns first to acquire that intersection,
then substitute independent affine equations into the original gates
and repeat. Affine substitution and Boolean reduction preserve degree
at most two. Every successful substitution round removes at least one
free coordinate, so there are at most $V$ such rounds. With polynomially
many gates and fixed $D$, the matrices and the entire procedure have
$V^{O(D)}$ bit cost. This is a bound on computing the specified closure,
not a completeness theorem for it.

The sound evaluation of equation multiples and combinations, Boolean
reduction at Boolean assignments, and exact rechecking of a candidate
set containing all genuine solutions are **Lean-checked** in
[BooleanConsequences](../formalization/Wimmelbilder/BooleanConsequences.lean).
The matrix algorithm, degree accounting and reconstruction of the affine
candidate space are ordinary proofs. A contradiction proves count zero.
If the residual affine dimension is $R$, checking all $2^R$ candidates
against the original gates recovers the exact count. Thus
$R=O(\log n)$ suffices for polynomial work; dimension at most one is a
particularly small special case.

A randomized presentation may suffice without a uniform bound on every
resulting dimension. For a nonnegative integer-valued residual dimension
$R_N$, the exact tail identity is
$$
 \mathbb E[2^{R_N}]
     =1+\sum_{k\ge1}2^{k-1}\Pr(R_N\ge k).
$$
It follows by summing
$2^r=1+\sum_{k=1}^r2^{k-1}$ and using nonnegative summands.
Polynomial expected preparation cost and polynomial
$\mathbb E[2^{R_N}]$, with polynomial work per checked candidate, give
polynomial expected evaluation. Alternatively, polynomial-cost attempts
that reach $R_N\le c\log_2 n$ with inverse-polynomial probability can
be restarted after verifying that dimension bound. These are sufficient
distributional targets; no such presentation sampler is supplied here.

One class of seed changes cannot alter full closure completeness.
An invertible affine coordinate change is an automorphism of
$\mathcal B_V$ preserving each $F_d$ bijectively. It preserves the degree
of every nonzero polynomial and carries $\mathcal M_D(g)$ exactly onto
$\mathcal M_D(\phi(g))$, including their affine intersections. After
restriction the same argument applies to the remaining free coordinates.
Thus row order, pivot order and invertible affine reparametrization cannot
change the result of the fully computed closure for the fixed generator
presentation. They can change running time and capped behavior. Sampling
a different gate presentation or auxiliary-variable construction is a
different operation whose acquisition costs and dimension law must be
analyzed. No lower bound against those alternatives follows here.

## 30. Projecting the candidate space to the first factor

For multiplication, the full affine candidate dimension in Section 29 is
more than must be enumerated. Let $A$ be an acquired affine space covering
all genuine circuit assignments and let $\pi$ retain just the first-factor
bits. Its image $\pi(A)$ is affine; write its dimension as $r$. A basis
for the image is obtained by Gaussian elimination on the projected
coordinate vectors, so its distinct elements can be enumerated in
$\mathrm{poly}(n)2^r$ bit work for a polynomial-size presentation.

For each candidate integer $d$, test divisibility and the public factor
bounds. If $d\mid N$, its partner is forced to be $N/d$. Check the
partner bounds and pins, and the original deterministic circuit extension
when needed. Every genuine factor remains in the projection, and each
accepted $d$ corresponds to exactly one original satisfying assignment.
Thus the exact count is recovered without enumerating auxiliary affine
freedom. Coverage and count preservation under an injective projection
of the genuine finite solution set are **Lean-checked** in
[ProjectionReadout](../formalization/Wimmelbilder/ProjectionReadout.lean).
The affine-image algorithm and functional multiplication interpretation
are ordinary proofs. This argument does not apply to arbitrary systems
with multiple genuine extensions of one observed candidate.

Consequently polynomial $\mathbb E[2^r]$, together with polynomial
expected preparation work and uniformly polynomial checking cost per
candidate, suffices for polynomial expected evaluation. A reduction in
internal dimension that leaves this image unchanged need not reduce the
number of candidate divisors.

There is an even weaker sufficient interface for direct factor search.
A trial samples a public factor-length class and a presentation, computes
sound consequences, and enumerates the projected candidates only when
their number fits a polynomial budget. A trial succeeds if it obtains a
checked proper divisor. It need not evaluate every unary-pinned count or
complete classes containing no factor. For $n\ge4$, the ordered length
classes $\alpha,\beta\ge2$ with $\alpha+\beta\in\{n,n+1\}$ number
$2n-5$. If at least one factor-containing class has a useful presentation
with probability $\rho$, uniform class selection loses at most this
linear factor. Polynomial mean trial work and inverse-polynomial total
success probability then suffice by the restart law of Section 24.
Equivalently, a polynomial mean-work/success ratio suffices directly.
No uniform useful-presentation probability is established here.

## 31. Direct adders and bounded column equations

A full adder on Boolean inputs can be presented by just the two equations
$$
 s+a+b+c=0,\qquad t+ab+ac+bc=0\quad\text{over }\mathbb F_2.
$$
They are equivalent to the ordinary integer identity
$a+b+c=s+2t$ and have a unique Boolean output pair. The half-adder equations
$s+a+b=0$, $t+ab=0$ similarly encode $a+b=s+2t$. These equivalences and
unique extensions are **Lean-checked** in
[DirectAdder](../formalization/Wimmelbilder/DirectAdder.lean).
They permit smaller multiplication presentations without changing counts.

This does not automatically give stronger bounded-degree information.
For the expanded full-adder generators
$$
 f_h=h+a+b,\quad f_s=s+h+c,\quad f_u=u+ab,\quad
 f_v=v+hc,\quad f_t=t+u+v,
$$
the direct sum equation is $f_h+f_s$ and the direct carry equation is
$f_t+f_u+f_v+cf_h$. These identities are also **Lean-checked**.
For a common compression tree the direct quadratic equations therefore
already have degree-two derivations from the expanded ones. Smaller
matrices can improve bounded computations without proving a stronger
uncapped consequence theorem. Changing the compression tree is a different
presentation operation requiring its own analysis.

A further exact representation uses one binary carry per multiplication
column. For a factor-length class put
$$
 L=\alpha+\beta,\quad m=\min(\alpha,\beta),\quad
 b=\lceil\log_2 m\rceil,\quad C=2^b-1,\quad M=2^{b+1}.
$$
Use Boolean operand bits and $b$ bits for each internal carry $c_k$;
set $c_0=c_L=0$. With $S_k=\sum_{i+j=k}x_i y_j$, impose
$$
 S_k+c_k\equiv N_k+2c_{k+1}\pmod M.
$$
Both sides lie in $[0,2C+1]$, since $S_k\le m\le C+1$.
They therefore agree as integers. Weighted summation cancels internal
carries and gives $xy=N$. Conversely ordinary multiplication has unique
carries $c_k<m$, so every genuine pair has exactly one encoded extension.
The generic weighted carry telescope and the elementary carry bound are
**Lean-checked** in [CarryColumns](../formalization/Wimmelbilder/CarryColumns.lean);
the complete compiler and binary product specialization are ordinary proofs.

This description has $L+(L-1)b=O(n\log n)$ Boolean variables and
$\alpha\beta+2(L-1)b+\mathrm{popcount}(N)$ nonzero quadratic terms.
It is acquired publicly by streaming one column at a time. Each coefficient
and variable index has $O(\log n)$ bits. The arithmetic modulus preserves
integer column constraints; reducing those constraints modulo two does
not preserve their solution set. Likewise, a compact polynomial expression
does not make the column's explicit truth table small.

One can eliminate the carries in the coefficient ring itself. With zero
padding beyond column $L-1$, define
$$
 R_k=\left[\sum_{j=0}^{b}2^j(N_{k+j}-S_{k+j})\right]_M.
$$
Because $2^{b+1}=0$ in the ring, these residues satisfy the backward
column recurrence. The original relation is equivalently
$R_0=0$ and $R_k\le C$ for $1\le k<L$, together with the input pins.
The finite window recurrence, its endpoint correction before truncation,
and recurrence unrolling are **Lean-checked** in
[CarryWindows](../formalization/Wimmelbilder/CarryWindows.lean). The complete
equivalence with the bounded integer column system is an ordinary proof:
set $c_k=R_k$, use the recurrence modulo $M$, and apply the same strict
range bound as above. Conversely unrolling an actual carry sequence over
$b+1$ columns gives $c_k=R_k$ modulo $M$, hence equality of their canonical
representatives. This removes carry variables at the price of joint
interval tests on quadratic residues using at most $b+1$ consecutive
columns. Efficient general parity evaluation remains open.

## 32. Reverse differentiation of an acquired contraction circuit

Let $S$ be the finite solution set of the proper-factor network, with
observed first-factor bits $x_0(s),\ldots,x_{n-1}(s)$. Over $\mathbb F_2$
form the multilinear polynomial
$$
 P(t)=\sum_{s\in S}\prod_{j=0}^{n-1}(1+x_j(s)t_j).
$$
Each observed bit is weighted exactly once. Then
$$
 a_j=\partial_jP(0),\qquad
 b_{ij}=\partial_i\partial_jP(0)\quad(i\ne j),\qquad b_{ii}=a_i.
$$
These are the moments used in Section 28. The diagonal convention matters:
the ordinary same-variable second derivative is zero.

Suppose a public computation acquires a fixed addition/multiplication DAG
for $P$ with $W$ nodes, using $A$ bit work. Its identities must hold as
formal polynomials, not just on scalar Boolean substitutions. Evaluate
its forward values $v_g$ at zero; set the output adjoint to one and all
other adjoints to zero. In reverse topological order use
$$
\begin{array}{c|cc}
g & \text{contribution to }\bar v_h & \text{contribution to }\bar v_k\\
\hline
h+k & \bar v_g & \bar v_g\\
hk & \bar v_gv_k & \bar v_gv_h
\end{array}
$$
and add contributions from every parent, including repeated child edges.
The input adjoints give all $a_j$ in $O(W+n)$ field operations.

Choose $a_i=1$. Evaluate and reverse the same DAG over
$\mathbb F_2[u]/(u^2)$, now setting $t_i=u$ and $t_j=0$ for $j\ne i$.
The input adjoint for $j$ is
$$
 \partial_jP(u e_i)=a_j+u\,\partial_i\partial_jP(0).
$$
Thus this second forward/reverse evaluation gives the entire selected
mixed row; replace its diagonal by $a_i$. Each dual coefficient has two
bits, so both evaluations together use $O(W+n)$ coefficient bit operations.
Section 28 then yields a checked factor on the promised two-solution
network. No growing list of unary pins or $n$-dimensional coefficient
algebra is required for this readout.

The exact square-zero expansion and forward/reverse derivative pairing
for fixed arithmetic expressions are **Lean-checked** in
[ReverseDifferentiation](../formalization/Wimmelbilder/ReverseDifferentiation.lean).
The extension to a shared DAG follows by accumulating local chain-rule
contributions along its edges; its implementation and complexity accounting
are ordinary arguments. The formal module does not verify a machine tape.

The improvement concerns the extraction cost after acquisition. The full
cost is $A+O(W+n)$ coefficient work plus graph-index access; a sequential
bit-machine implementation incurs the corresponding polynomial overhead
for encoded indices. Graph metadata takes
$O((W+n)\log(W+n))$ bits, and forward values and reverse adjoints require
$O(W+n)$ coefficient bits. This storage can exceed the largest live tensor
in an untaped contraction. A small final DAG alone does not bound $A$.
Constant folding and formal cancellation are valid; dropping a wire merely
because its value at zero is zero, or imposing $t_j^2=t_j$, can destroy
the required derivatives. A polynomial expected bound on the total acquired
representation and readout, or a suitable mean-work/success ratio for
capped trials, remains the missing construction theorem.

## 33. Literal carry-window restriction and a prefix-state bound

The windows of Section 31 give an exact finite counter by Boolean
restriction. A state is a conjunction of pairs $(U,f)$ representing
$[f]_M\le U$, with $U=0$ for the initial window and $U=C$ otherwise.
Normalize each multilinear quadratic polynomial by collecting coefficients
modulo $M$, remove satisfied constant predicates, reject false constants,
and remove duplicate predicates. Keep the next variable position in the
state key. Branch on that variable and add both child counts. If it is
absent, multiply the child count by two; an empty conjunction contributes
$2^r$ for the $r$ remaining variables. Exact keys permit sharing only
identical normalized residual descriptions.

Restriction induction proves correctness. An exact deterministic key
dictionary can charge the full encoded key length rather than assume
constant-time hashing. Every key has polynomial length in $n$: restriction
does not increase degree or introduce more than $O(n^2)$ distinct monomials
per window, and there are $O(n)$ windows with $O(\log n)$-bit coefficients.
If $S_N$ is the number of distinct visited states, this evaluator has
$\mathrm{poly}(n)(1+S_N)$ bit work. Consequently a public randomized
order or presentation with polynomial $\mathbb E[S_N]$ would suffice for
polynomial expected counting, provided acquisition has polynomial expected
cost. This is a target, not a bound established for arbitrary orders.

The literal representation has a precise limitation for one order.
Assume odd $N$, $L=\alpha+\beta\in\{n,n+1\}$, the ordinary odd/leading
operand pins, no additional pins, and an integer $t$ such that
$$
 b+1\le t,\qquad 2t+2\le\min(\alpha,\beta).
$$
Consider the cut after the low $t$ bits of both operands have been fixed,
under low-to-high interleaved restriction. The completed uncapped counter
with only the normalization above visits at least $2^{t-1}$ distinct
nonterminal states at this cut. This is an ordinary proof about this
specified counter, not a lower bound for factoring or for other
normalizations, orders, or early-exit searches.

First, the key retains both assigned prefixes. Write
$A=\alpha-2$, $B=\beta-2$, so the remaining free indices are
$t,\ldots,A$ and $t,\ldots,B$. Modulo two, the quadratic support of $R_k$
is exactly
$$
 Q_k=\{x_u y_v:t\le u\le A,\ t\le v\le B,\ u+v=k\}.
$$
Nonempty $Q_k$ identify $k$ uniquely: different diagonals have disjoint
monomial supports. For every $0\le i<t$, $Q_{B+i}$ contains
$x_t y_{B+i-t}$, while the linear coefficient of $y_B$ in $R_{B+i}$,
reduced modulo two, is exactly the assigned bit $x_i$. Higher terms of
the window have even weights. The symmetric predicates $R_{A+i}$ recover
$y_i$. These predicates cannot disappear as constants or become equal to
a different column's predicate. Thus distinct surviving prefix pairs give
distinct exact conjunction keys, even when the predicates are unlabelled
and sorted.

Second, at least $2^{t-1}$ prefix pairs survive. For each odd residue
$a\bmod2^t$, take the unique odd residue $d$ with $ad\equiv N\pmod{2^t}$.
Fix these two low prefixes. The windows fall into the following exhaustive
classes:

- If $k+b<t$, the window is constant and equals the ordinary low-product
  carry $c_k<t\le C$; for $k=0$ it is zero. This follows by unrolling the
  low-product carry recurrence modulo $M$.
- If $k<t\le k+b$, the coefficient of the free variable $x_t$ is
  $-2^{t-k}$ times an odd number, hence is nonzero modulo $M$.
- If $t\le k<2t$, the free variable $x_k$ has odd linear coefficient,
  supplied by the pinned bit $y_0=1$.
- If $2t\le k\le L-4$, the free quadratic support $Q_k$ is nonempty.
  For $k=L-3$, the free variables $x_A,y_B$ have odd linear coefficients
  from the leading pins.
- The last two windows are constants
  $N_{L-2}-1+2N_{L-1}\in\{0,1,2\}$ and $N_{L-1}\in\{0,1\}$.
  They satisfy the interval bounds since $C\ge3$.

No false constant occurs. Nor could one have occurred earlier: further
restriction cannot change a constant. Each chosen prefix pair therefore
reaches the cut and contributes a distinct nonterminal state. For balanced
operand lengths, choosing $t=\lfloor(\min(\alpha,\beta)-2)/2\rfloor$
when it meets the displayed conditions gives an exponential state bound
for this completed counter. Randomizing branch visitation alone does not
alter that conclusion. A polynomial expected method along this route must
use additional structure beyond this particular ordering and exact-key
sharing rule; the short window length by itself supplies no such bound.

## 34. Affine consequences obtained by Boolean cases

Let $\mathcal S\subseteq\mathbb F_2^V$ be the solution set of the
original quadratic multiplication equations and their public pins. Let
$\pi$ retain the first-factor coordinates, and let an acquired affine
space $A\subseteq\mathbb F_2^\alpha$ cover $\pi(\mathcal S)$.
Choose a linear form $\ell$ nonconstant on $A$. The cases
$\ell(\pi(s))=0$ and $1$ partition $\mathcal S$.

Run a sound consequence procedure on each case. Intersect its projected
cover with the known half $A\cap\{\ell=c\}$, even if the procedure stops
before using the case pin. Call the resulting covers $B_0,B_1$. Then
$$
 A'=A\cap\mathrm{Aff}_{\mathbb F_2}(B_0\cup B_1)
 \quad\text{satisfies}\quad
 \pi(\mathcal S)\subseteq A'\subseteq A.
$$
A missing branch chart can conservatively use its entire known half.
A resource exit alone cannot supply an empty cover. Only a sound
contradiction or complete verification of an empty candidate set does so.

For nonempty covers $B_0=a+U$, $B_1=b+W$, their hull is
$a+\mathrm{span}(U\cup W\cup\{a+b\})$. Gaussian elimination
computes it and its intersection with $A$. New projected equations can
be inserted into the original system; all original quadratics and all
previously acquired global affine equations remain in force. Case-local
internal equations require the same union argument before becoming global.

Boolean partition and branch-cover/hull/intersection soundness are
**Lean-checked** in
[AffineCaseSplit](../formalization/Wimmelbilder/AffineCaseSplit.lean).
That module also proves
$$
 \mathrm{Aff}_{\mathbb F_2}\{p,q\}=\{p,q\}
$$
using the definition by arbitrary finite affine combinations. Thus the
exact affine hull of the two first-factor vectors would suffice for
readout; it is its acquisition that remains open.

Case inference can produce relations absent from the degree-two affine
intersection in Section 29. For example, the equations
$$
 x+bz=0,\qquad y+bx=0
$$
have distinct quadratic pivots and no nonzero affine combination with
constant multipliers. The case $b=0$ gives $x=y=0$, and $b=1$ gives
$x=z=y$. Their union hull proves $x+y=0$. Both cases are nonempty.
This is a strict comparison with the stated degree-two procedure, not
with every larger degree or every possible Boolean simplification.

For a fixed degree and polynomial-size system, polynomially many case
calls and Gaussian hull operations have polynomial total work. A full
sweep through $\alpha$ chosen forms may be repeated only after a strict
projected-rank decrease; there are at most $\alpha$ such decreases.
This gives a polynomial procedure for the specified sound closure.
It supplies no bound on the dimension at which that closure stabilizes.
The exact candidate readout of Section 30 retains its $2^{\dim A}$ cost.

## 35. Uniform affine directions and conditional expected progress

Suppose a reached cover $A=a+U$ has dimension $r\ge2$ and contains two
distinct genuine factor vectors $p,q$. The nonzero vector $d=p+q$ lies
in $U$. Of the $2^r-1$ nonzero functionals in $U^*$, exactly
$2^{r-1}-1$ vanish on $d$. Consequently a uniform nonconstant affine
split puts both genuine factors in the same half with probability
$$
 \theta_r=\frac{2^{r-1}-1}{2^r-1}\ge\frac13.
$$
The other half is empty of genuine factors but is a nonempty affine
candidate set. The exact finite count and one-third inequality are
**Lean-checked** in
[AffineCaseSplit](../formalization/Wimmelbilder/AffineCaseSplit.lean).

This distribution has a public sampler. Draw a uniform ambient coefficient
vector $w\in\mathbb F_2^\alpha$ and reject when it is orthogonal to every
supplied basis vector of $U$. The restriction map to $U^*$ is surjective,
with equal fibers of size $2^{\alpha-r}$. Thus acceptance has probability
$1-2^{-r}\ge3/4$, and the accepted restriction is uniform nonzero.
The expected number of raw words is at most $4/3$, with every word and
basis dot product charged. A cap of $R$ fresh raw words fails with exact
probability $2^{-rR}$ and preserves the accepted distribution.

Alternatively use one raw word per trial and treat a constant restriction
as failure. The probability of a nonconstant split having an empty half
is then
$$
 (1-2^{-r})\theta_r=\frac12-2^{-r}\ge\frac14.
$$
These are probabilities over the algorithm's coins for each fixed input
and reached cover. The unknown difference $d$ is used only in the proof.

A precise sufficient arithmetic premise can now be stated. Conditional
on every reached history and on a favorable split, suppose the complete
branch procedure obtains and retains a sound refutation of its empty
half with probability at least $\eta>0$. The bound may average over
favorable directions, but must include the actual branch order, caps,
and completion of the update. Suppose also that complete trials have
conditional mean bit cost at most $M$, including all acquisition and
refresh costs. A retained refutation removes one half of $A$, so reduces
rank by at least one.

The conditional progress probability is at least $\eta/3$ for accepted
nonconstant directions, or $\eta/4$ for one raw word. If this lower bound
is $\rho$, the chance of reaching the $j$-th unsuccessful-stage trial is
at most $(1-\rho)^{j-1}$. Summing conditional mean costs bounds expected
work until a rank decrease by $M/\rho$, without cost-success independence.
There are at most $\alpha$ decreases before rank is at most one. Therefore
the respective sufficient expected bounds, including final checking, are
$$
 \frac{3\alpha M}{\eta}+\mathrm{poly}(n),\qquad
 \frac{4\alpha M}{\eta}+\mathrm{poly}(n),
$$
plus charged initial preparation. Stopping instead at rank $O(\log n)$
also permits polynomial candidate enumeration. A one-solution length
class has an empty half for every nonconstant split. Classes containing
no factor are handled by the capped public class-selection argument of
Section 30: a known polynomial mean completion bound on a useful class
can be truncated at twice that bound, retaining success at least one half.

These expected-cost statements are ordinary conditional proofs. The
uniform effective-refutation premise is not established for the current
bounded-degree procedure. Cases can also yield common affine relations
when both branches contain solutions; that additional progress is not
needed for the sufficient bound above.

## 36. Sharing a matrix basis across affine case tests

A conservative version of case inference admits explicit matrix sharing.
Fix the original generators $g$ and retain the degree convention of
Section 29. Compute one echelon basis for
$$
 R=\mathcal M_D(g).
$$
For an affine form $\ell$ and $c\in\mathbb F_2$, augment this fixed space
only by
$$
 (\ell+c)F_{D-1}.
$$
Its affine intersection $E_c$ consists of valid case equations. The common
space $E_0\cap E_1$ therefore gives global affine equations. One may pool
these common equations from several chosen forms and add them to the
original system for another sound consequence computation.

Keep higher-degree columns above affine columns. During one case, row
insertion adds new pivots without changing old basis rows. After extracting
the affine intersection, remove precisely those new pivots. This restores
the original basis for the next case and gives exactly the same row space
as rebuilding the augmented matrix from its original rows.

Write
$$
 C=\sum_{j=0}^{\min(D,V)}\binom Vj,\qquad
 P=\sum_{j=0}^{\min(D-1,V)}\binom Vj,
$$
and let $R_0$ be the number of generated original rows. For $s$ forms,
the shared construction generates $R_0+2sP$ rows, whereas independent
rebuilding generates $2s(R_0+P)$. Elementary bitset elimination takes
$O(R_0C^2+sPC^2)$ bit operations, plus polynomial affine merging and
indexing costs; its working matrix has $O(C^2)$ bits. Storing all returned
affine rows takes an additional $O(sV^2)$ bits. Fixed $D$ and polynomial
$s$ give polynomial work. Enumerating all affine directions is still
exponential; the sampler in Section 35 selects directions without doing so.

This inherited-budget construction has a useful degree certificate.
For a common equation $f\in E_0\cap E_1$, choose representations
$$
 f=r_0+\ell h_0=r_1+(\ell+1)h_1,\qquad r_0,r_1\in\mathcal M_D(g).
$$
In the Boolean ring, $\ell(1+\ell)=0$ and hence
$$
 f=(1+\ell)r_0+\ell r_1\in\mathcal M_{D+1}(g).
$$
Each original-generator multiplier acquires at most one extra degree.
The gated evaluation identity is **Lean-checked** in
[AffineCaseSplit](../formalization/Wimmelbilder/AffineCaseSplit.lean);
this multiplier-budget inclusion and the matrix algorithm are ordinary proofs.
It does not automatically apply to a procedure that first lowers generator
degrees by restriction and then increases their permitted multiplier degrees,
or repeatedly substitutes newly acquired affine equations.
Here $E_c$ is the raw affine row space. Replacing a space containing the
constant equation $1=0$ by every affine form is an additional valid semantic
inference, but is not part of this $D+1$ certificate statement.

For a concrete family, take variables $b,z_j,x_j,y_j$, $1\le j\le k$,
and generators
$$
 g_{1j}=x_j+bz_j,\qquad g_{2j}=y_j+b+bx_j.
$$
Their degree-two row space has distinct quadratic pivots and no nonzero
affine equation. One split on $b$ makes both cases affine. Their common
consequences include the $k$ independent equations
$$
 x_j+y_j+b=0,
 \qquad (1+b)g_{1j}+g_{2j}=x_j+y_j+b
$$
after Boolean reduction. Thus one shared pair of case computations can
acquire several new correlations. This proved family demonstrates the
inference and sharing mechanism; it supplies no arithmetic completeness
or useful-direction probability theorem for multiplication.

## 37. Sparse descriptions and sparse random splits

The exact affine hull in Section 34 needs only singleton and pair
equations. Let $p\ne q\in\mathbb F_2^r$, choose an index $h$ with
$p_h\ne q_h$, and put $I=\{i:p_i\ne q_i\}$. Impose
$$
 z_i=p_i\quad(i\notin I),\qquad
 z_i+z_h=p_i+p_h\quad(i\in I\setminus\{h\}).
$$
There is one equation for each index other than $h$. Once $z_h$ is
specified, every other coordinate is uniquely determined. The two
possible anchor values give exactly $p$ and $q$. The equations are
independent: arbitrary right-hand sides and an anchor value still have
a unique extension. These exact two-point, affine-hull and unique-extension
statements are **Lean-checked** in
[SparseAffineSplit](../formalization/Wimmelbilder/SparseAffineSplit.lean).
The unknown vectors and anchor are proof witnesses, not supplied
information for the factor algorithm.

Now let a public affine cover have dimension $r\ge2$. Choose $r$
independent observed coordinate restrictions, for example its RREF free
coordinates; together they identify the cover affinely with
$\mathbb F_2^r$. Write $\ell_i$ for these coordinate functionals and
$\ell_0=0$. Choose an unordered distinct pair of labels from
$\{0,1,\ldots,r\}$ uniformly, and use their sum as the split form.
This samples uniformly from
$$
 \ell_i\quad(1\le i\le r),\qquad
 \ell_i+\ell_j\quad(1\le i<j\le r),
$$
a catalogue of $K_r=\binom{r+1}{2}$ nonconstant forms. It does not choose
the two possible support sizes with equal probability. An ordered distinct
pair followed by forgetting order gives the same law.

If the two true factor vectors differ in $t$ of these coordinates, the
number of forms constant on both is
$$
 G_{r,t}=(r-t)+\binom t2+\binom{r-t}{2}
        =\binom t2+\binom{r+1-t}{2}.
$$
The extra zero label makes this the count of same-valued label pairs.
Its sharp minimum is
$$
 \min_{1\le t\le r}\frac{G_{r,t}}{K_r}
 =\frac{\lfloor r/2\rfloor}{2\lfloor r/2\rfloor+1}
 \ge\frac13.
$$
The nonconstant-form property, exact finite counts and sharp minimum
are **Lean-checked** in the same module. Thus the conditional expected
bound of Section 35 applies with sparse equations as well, provided
the effective-refutation premise holds for this new distribution.
A pairwise XOR equation is one affine constraint; it is not two fixed
unary pins. The coordinate basis must be recomputed when the retained
cover changes if this sampling law is to be used at the next stage.

The catalogue's polynomial size permits a weaker sufficient premise.
Suppose every reached nonsolved chart has at least one catalogue member
whose capped procedure obtains and installs a sound new relation. If
that procedure succeeds with probability at least $\sigma$ on that
member, uniform catalogue sampling has progress probability at least
$\sigma/K_r$. A deterministic effective member corresponds to
$\sigma=1$; a full catalogue sweep then finds progress without randomness.
This does not require a positive constant fraction of all directions
to be effectively refutable.

Let $V_0$ be the initial number of independent parameters in a retained
full-variable affine chart. If each installed relation removes at least
one such parameter, at most $V_0$ improving stages are needed. With
uniform conditional mean trial bit cost $M$, one sufficient expected
bound is
$$
 \frac{V_0\binom{\alpha+1}{2}M}{\sigma},
$$
plus initial preparation and final checking. Here $r\le\alpha$ is the
current first-factor image rank. This is an ordinary conditional bound,
using the same reached-trial cost summation as Section 35. The existence
of a useful, cheaply acquired member at every reached arithmetic chart
remains an additional theorem to prove. Sparse descriptions of the final
hull alone do not establish that acquisition statement.

## 38. Repeated global affine inference and chart updates

Projecting branch consequences immediately can discard internal relations
that become useful after substitution into the original multiplication
equations. A repeated full-variable procedure retains these relations.
Write the current chart as
$$
 v=a+Bz,\qquad z\in\mathbb F_2^V,
$$
covering every genuine original assignment. Choose original coordinate
anchors whose values are precisely the parameters $z$. Substitute this
chart into every immutable original quadratic and every previously
installed global affine equation. The resulting equations remain
quadratic. Select independent nonconstant first-factor coordinate forms
on the chart and pool inherited-degree case consequences as in Section 36.

Every returned affine row in $z$ lifts to an equation on the original
anchor coordinates. Retain it globally. A fresh sound closure gives a
local chart $z=c+Dw$; compose the charts to obtain
$$
 v=(a+Bc)+(BD)w.
$$
Thus no internal equation is forgotten, and every genuine solution
remains represented. The new anchor set and its coordinate expressions
are tracked explicitly. When a candidate set is small enough, reconstruct
its original assignments and check all original and retained equations.
An incomplete phase retains a sound covering chart, using the previous
chart if no new one is certified; it does not produce a count.

A nonzero new affine row on genuinely free chart coordinates either
proves inconsistency or removes at least one parameter. On a
factor-containing class the latter applies. Repetition only after strict
full-rank decreases has at most $V_0$ improving rounds. Fixed degree,
polynomially many sparse forms, and polynomial-size original equations
give polynomial work for this specified sound inference process. Its
stabilized first-factor image need not be small by anything proved here;
the missing arithmetic theorem concerns progress before that image is
small enough for the readout.

An empty-half refutation gives a useful row even in the raw inherited
matrix construction. If $1\in E_c$, then its branch pin
$\ell+c\in E_c$ implies $1+\ell+c\in E_c$. The latter is the opposite
branch's pin, so also lies in $E_{1-c}$. It therefore belongs to
$E_0\cap E_1$ and excludes the refuted half. This particular useful row
retains the degree-$D+1$ certificate from Section 36; it does not require
replacing an inconsistent branch row space by every affine form.

The sparse catalogue can also be processed in batches. For one fixed
residual system, each split's common row space depends only on that
system and its own two pins. Spanning the returned rows over all batches
therefore gives exactly the same global relation space as processing
the whole catalogue together, provided no inter-batch refresh changes
the base system. If $s$ forms are divided into $B$ batches and each batch
rebuilds its base, the generated-row count is
$$
 B R_0+2sP,
$$
with the notation of Section 36. The repeated bases and final affine
union are charged. Batching reduces a phase's storage or work allowance;
it does not erase total work or prove the missing progress condition.

## 39. A shared normal-form table for sparse case matrices

Fix one residual system and its inherited row space $R=\mathcal M_D(g)$
in the $C$ Boolean-monomial columns of degree at most $D$. Echelon
reduction at every base pivot defines an additive idempotent map
$\pi:F_D\to F_D$ with kernel $R$. A reduction that stops at the first
non-base leading column need not have this property. Here every base
pivot is processed, in descending order, so all base-pivot coordinates
of $\pi(f)$ vanish.

For any finite family of extension rows $u_a$,
$$
 R+\mathrm{span}\{u_a\}
   =R+\mathrm{span}\{\pi(u_a)\}.
$$
Indeed $u_a-\pi(u_a)\in R$, and idempotence gives
$\pi(\pi(u_a))=\pi(u_a)$. Intersecting either side with the affine-column
subspace preserves equality. [PinTemplate](../formalization/Wimmelbilder/PinTemplate.lean)
checks these identities using explicit finite Boolean row combinations
and an assumed additive idempotent map. Constructing the echelon map and
its cost remain separate ordinary arguments.

Let $\ell_1,\ldots,\ell_r$ be independent observed affine coordinate
forms, and put $\ell_0=0$. For every pin multiplier $m$ of degree at most
$D-1$, precompute
$$
 \pi(m),\quad \pi(\ell_1m),\ldots,\pi(\ell_rm).
$$
All singleton/pair case rows are obtained from this table by
$$
 \pi((\ell_i+\ell_j+c)m)
   =\pi(\ell_i m)+\pi(\ell_j m)+c\pi(m),\qquad c\in\mathbb F_2.
$$
This identity uses additivity, not multiplicativity: each product is
formed before applying $\pi$. The term for label zero is zero; the
separately stored $\pi(m)$ supplies the constant pin term.

Eliminate the resulting rows using only newly introduced pivots. Their
base-pivot coordinates remain zero. The base and extension echelon rows
together span the original branch space. With all higher-degree columns
ordered above affine ones, its affine intersection is spanned by the
affine-pivot rows from both bases. Thus base affine rows must be appended
when extracting branch consequences. Subsequent raw branch intersections
and pooling give exactly the same inference as the uncached construction.

Write $r_0=\dim R$, $P=\dim F_{D-1}$, and let $s$ be the number of
selected sparse forms. Besides base acquisition, product-row construction,
affine intersections and metadata, a conservative coefficient-bit bound is
$$
 O\!\left(C\big((r+1)P(r_0+1)+sP(P+1)\big)\right).
$$
The first term reduces the templates once; the second assembles and
eliminates at most $P$ residual rows per branch. Cached coefficients use
$O((r+1)PC)$ bits, in addition to the base and branch matrices. The full
sparse catalogue has $s=\binom{r+1}{2}$. Any change to the base or chart
requires a new charged cache. These bounds identify shared work; they
give neither a universal finite-size speedup nor a new consequence or
progress probability.

## 40. Pooling affine case consequences through cubic multiplication

The same case argument extends beyond retaining affine rows. Work in the
Boolean polynomial ring and write $F_d$ for the vector space of
multilinear polynomials of degree at most $d$. Fix a sound quadratic
relation space $R\subseteq F_2$. For an affine selector $\ell$, its raw
common quadratic space is
$$
 Q_\ell=(R+\ell F_1)\cap(R+(\ell+1)F_1).
$$
If $q=r_0+\ell a_0=r_1+(\ell+1)a_1$ lies in this intersection, then
$\ell^2=\ell$ gives
$$
 q=(1+\ell)r_0+\ell r_1
   =r_0+\ell(r_0+r_1).
$$
Consequently,
$$
 Q_\ell\subseteq L(R),\qquad
 L(R):=\left(R+\sum_{i=1}^{V}x_iR\right)\cap F_2.
$$
This holds for every affine selector, including those outside the sparse
catalogue. Computing $L(R)$ therefore acquires a sound containing space
for all their common quadratic consequences in one matrix calculation.
No converse inclusion is asserted: cubic cancellation can combine
different multipliers.

Keeping quadratics can strengthen a space that has no new affine row.
For the single AND equation $g=xy+z$, splitting on $x$ acquires
$$
 z+xz=g+x(y+z)=(x+1)z.
$$
This quadratic is not in the original one-dimensional span of $g$.
It is a valid consequence, as is $z+yz$. Discarding every non-affine
common row loses this particular enlargement.

[QuadraticCaseSplit](../formalization/Wimmelbilder/QuadraticCaseSplit.lean)
checks the Boolean case-certificate identity, the strict AND consequence,
absence of a nonzero affine consequence for that gate, and an abstract
strict-rank pass bound. The polynomial-ring filtration, operator and
matrix-cost argument below are ordinary mathematical proofs.

The operator $L$ is monotone, inflationary and sound. Retain its entire
quadratic output and repeat. With
$$
 C_2=\sum_{j=0}^{\min(2,V)}\binom Vj,
 \qquad C_3=\sum_{j=0}^{\min(3,V)}\binom Vj,
$$
there are at most $C_2-\dim R$ strict enlargements and one final
equality-checking pass. Each pass has at most $(V+1)C_2$ source rows and
$C_3$ columns. Ordering cubic columns above quadratic ones makes the
quadratic-pivot echelon rows span the exact intersection with $F_2$.
Ordinary bitset Gaussian elimination gives the conservative total
coefficient-bit bound
$$
 O\!\left((V+1)C_2(C_2+1)C_3^2\right),
$$
plus polynomial row-construction, storage and indexing costs. Thus this
fixed-chart saturation is a polynomial procedure with an exact stopping
test. Affine chart changes may accelerate it, provided all learned
quadratics are lifted, retained and resubstituted along with the original
equations; retaining only their affine projection defines a weaker process.

The remaining arithmetic statement is whether a publicly acquired
multiplication presentation reaches a fixed point with a sufficiently
small first-factor affine image. A proof for every relevant input would
yield a polynomial algorithm through the checked divisor readout. A
sampled-presentation theorem with inverse-polynomial useful probability
and polynomial mean total cost would instead suffice for polynomial
expected time. Neither conclusion follows merely from finite-dimensional
saturation. The degree-three bound describes each current matrix;
successive learned quadratics need not have degree-three certificates in
the original generators.

## 41. One persistent cubic matrix for the least quadratic fixed point

Repeated construction of the matrices in Section 40 is unnecessary.
Order the $C_3$ Boolean monomial columns by degree, with cubic columns
above quadratic columns. Start with the supplied quadratic rows and keep
one echelon table spanning $S\subseteq F_3$. Old pivot rows are never
changed. Each newly inserted row of degree at most two is placed on a
queue. Process every such row $r$ once, inserting all products $x_ir$ into
the same table. Any new low-degree pivot produced by elimination joins
the queue.

At every stage, the low-pivot rows form a basis of
$$
 R=S\cap F_2.
$$
Indeed, the greatest leading pivot in a nonzero combination of distinct
echelon rows cannot cancel. Thus every new low dimension appears as an
explicit new low pivot. There are at most $C_2$ queue entries altogether.
Once the queue is exhausted, $x_iR\subseteq S$ for every variable, so
$$
 L(R)=\left(R+\sum_i x_iR\right)\cap F_2
       \subseteq S\cap F_2=R.
$$
Inflationarity gives equality. A resource exit before exhaustion supplies
sound partial consequences, with no fixed-point conclusion from this
queue-stopping test alone.

The output is the least $L$-stable space containing the initial relation
space $R_0$. To prove this, let $U$ be any such stable space and define
$T(U)=U+\sum_i x_iU$. The invariant $S\subseteq T(U)$ holds initially.
Every newly acquired low row belongs to
$$
 S\cap F_2\subseteq T(U)\cap F_2=L(U)=U,
$$
so its variable multiples also belong to $T(U)$. At termination,
$R\subseteq U$. Since $R$ itself is stable and contains $R_0$, leastness
follows. [QuadraticWorklist](../formalization/Wimmelbilder/QuadraticWorklist.lean)
checks these abstract linear invariants, terminal leastness and the
finite queue-cardinality implication under explicit injective pivot
labels. The identification with Boolean degrees and the echelon
implementation are ordinary arguments.

For $I$ supplied input rows, at most $I+VC_2$ source rows are inserted.
Clearing at most $C_3$ pivots at $O(C_3)$ bit cost each gives
$$
 O\!\left((I+VC_2)C_3^2\right)
$$
coefficient-bit work. Product construction visits at most $VC_2^2$
low-degree monomials. With explicit indices and bounded-width bitsets,
the resulting fixed-chart bound is $\widetilde O(V^9)$ after acquiring
an input basis of at most $C_2$ rows. The persistent coefficient table
uses $O(C_3^2)$ bits. A finite derivation certificate can record each
successful insertion by its input/product source and a bitset of earlier
pivot rows added during reduction. There are at most $C_3$ successful
insertions, so these certificates use another $O(C_3^2)$ bits, plus
indices and source descriptions. Full traces and serialization remain
additional charged output.

This procedure implements the following exact rules: take linear
combinations in $F_3$, and multiply a consequence in $F_2$ by a variable.
It does not silently add a rule permitting multiplication of arbitrary
cubic rows whose degree might fall after Boolean reduction. Current
matrix degree and expanded original-generator certificate degree remain
distinct.

There is also an invariance relevant to randomized proposals. If two
families of multiplication operators are mutually affine linear
combinations of one another and the identity, they give the same
prolongation $T(R)$ on every $R$, hence the same $L$ and least fixed point.
[WorklistGenerators](../formalization/Wimmelbilder/WorklistGenerators.lean)
checks this operator statement. Multiplication by an invertible affine
coordinate family satisfies its hypotheses. Queue and pivot choices
also leave the completed least fixed point unchanged. They can affect
cost and partial results under caps. A useful completed-rank distribution
therefore requires changes beyond these exact-space invariances, such as
a genuinely different arithmetic presentation; its probability law
remains to be proved.

## 42. A two-point semantic certificate for the quadratic fixed point

Queue exhaustion is sufficient but not necessary for certifying the
retained quadratic space. Suppose a sound acquired subspace
$R\subseteq F_2$ has dimension $C_2-2$, and a public readout has found
two distinct parameter assignments $a,b$ satisfying the original system.
Verify that every retained basis row vanishes at both points. Consider
$$
 E:F_2\longrightarrow\mathbb F_2^2,
 \qquad E(f)=(f(a),f(b)).
$$
Choose a coordinate $j$ with $a_j\ne b_j$. The constant polynomial $1$
and $h=x_j+a_j$ have evaluation vectors $(1,1)$ and $(0,1)$.
Thus $E$ is onto, and rank-nullity gives
$$
 \dim\ker E=C_2-2.
$$
The verified inclusion $R\subseteq\ker E$ and equal dimensions imply
$R=\ker E$, where the kernel here is taken inside $F_2$.

Multiplication by any variable preserves vanishing at the two points.
Every quadratic row in $R+\sum_i x_iR$ therefore belongs to this kernel,
so $L(R)\subseteq R$. Inflationarity proves $L(R)=R$. For a space
reached by the worklist, the stable-envelope invariant from Section 41
then proves that this is already the least quadratic fixed point, even
if the persistent cubic space or its product queue remains incomplete.
The operational resource status and the semantic certificate are
different statements and should both be retained.

[SemanticFixedPoint](../formalization/Wimmelbilder/SemanticFixedPoint.lean)
checks that a low subspace intersected with a multiplication-invariant
evaluation kernel is fixed, and checks the explicit two-point
surjectivity witness. The rank-nullity identification and the
polynomial-coordinate interpretation above are ordinary linear-algebra
arguments. Numerical row independence, point evaluations and original
equation checks require their own exact verification.

This certificate uses solutions already acquired by the public readout;
it gives no method for supplying them beforehand. It can finish the
proof of an acquired state's meaning without proving that arbitrary
multiplication inputs reach such a state. In particular it supplies no
general success probability or factorization complexity bound.

## 43. Active cubic columns and monitored projected readout

The full cubic universe need not be allocated before inference. Install
all $C_2$ low monomials first and append each cubic support when it first
occurs in a source product. Never renumber columns. Zero extension embeds
the active coordinates into $F_3$, and all cubic columns remain above the
low columns. Every new source must discover its actual supports before
encoding; omitting an unseen term would change the inference.

If $\iota$ denotes this embedding, the local low space is
$\iota^{-1}(F_2)$. Consequently
$$
 \iota(S\cap F_2^{\mathrm{active}})=\iota(S)\cap F_2.
$$
[EarlyQuadraticReadout](../formalization/Wimmelbilder/EarlyQuadraticReadout.lean)
checks the general linear identity and equality preservation under an
injective encoding. At queue exhaustion the leastness argument of Section
41 applies in the full universe. Thus active columns and different orders
within the cubic block give the same completed quadratic fixed point.
They may change intermediate spaces, work and outcomes under a cap.

For maximum active width $A\le C_3$, elementary elimination has
coefficient-bit bound
$$
 O((I+VC_2)A^2).
$$
Support discovery, finite indexing, proof records and output remain
charged. Setting $A=C_3$ recovers the conservative worst-case bound;
there is no general small-active-support premise.

The affine cover changes only upon insertion of a new affine pivot.
Monitor the baseline cover and every new nonconstant affine pivot; a
constant-one pivot terminates the inconsistent class. At most $V+1$
projected readouts are required. Every observed state on the continued
trajectory equals one at an earlier monitored time. Thus any useful final
readout depending only on that state was available at a monitored time.
`early_readout_preserves_terminal_event` checks this abstract temporal
implication. It compares one continued trajectory, not runs with different
caps or inference choices. Extra readout work must still be paid.

More generally, if the projected factor image has affine rank $r$, exact
enumeration costs $2^r$ candidate checks. A bound $r\le c\log_2 n$ is
already sufficient for polynomial readout. Exact recovery of the two
genuine points is a stronger requirement. For independent complete trials
on a fixed input, including public length-class selection, acquisition,
inference and verification, the expected restart cost remains
$\mu_N/s_N$. A polynomial inference bound supplies only one part of this
ratio; it does not establish a useful-rank probability.

## 44. Affine elimination and geometric refreshes

Suppose a consistent affine space of known equations $A\subseteq F_1$
is contained in the acquired quadratic space $R_0$. Write $R_\infty$
for its least $L$-stable enlargement. An invertible affine coordinate
change turns a basis of $A$ into coordinates to be set to zero, giving
a filtered algebra surjection $\rho:\mathcal B\to\mathcal B'$ with
a filtered section. In particular $\rho(F_d)=F_d'$. The degree-$d$
kernel piece is
$$
 J_d:=\ker\rho\cap F_d=\mathrm{span}(A F_{d-1}).
$$
In eliminated coordinates this follows by factoring one eliminated
variable from each kernel monomial. Stability therefore gives
$J_2\subseteq R_\infty$ and $J_3\subseteq T(R_\infty)$.

For a linear map and subspaces $S,H\subseteq D$, the hypothesis
$\ker\rho\cap D\subseteq S$ implies
$$
 \rho(S\cap H)=\rho(S)\cap\rho(H).
$$
Indeed, representatives $s\in S,h\in H$ of the same projected vector
differ by an available kernel vector, so $h\in S$. This lifting step
and its stable-image consequence are checked in
[FilteredProjection](../formalization/Wimmelbilder/FilteredProjection.lean).
The polynomial-kernel identification and application here are ordinary
proofs.

The projected coordinate multiplication operators, together with the
identity, span the remaining-coordinate operators and identity. Thus
$\rho(T(R))=T'(\rho(R))$. Applying the lifting identity with
$S=T(R_\infty)$, $H=F_2$, $D=F_3$ shows that
$\rho(R_\infty)$ is $L'$-stable. Conversely, the low preimage of an
$L'$-stable space is $L$-stable. Leastness in both spaces yields
$$
 \rho(R_\infty)=\mathrm{sat}_{L'}(\rho(R_0)),\qquad
 R_\infty=F_2\cap\rho^{-1}
       \bigl(\mathrm{sat}_{L'}(\rho(R_0))\bigr).
$$
If the affine equations were acquired later, use the entire acquired
quadratic space as $R_0$. Its saturation is unchanged. This retention
condition permits dropping the old cubic workspace and restarting after
substitution without changing the completed quadratic result. It does
not equate global refreshes with arbitrary branch-local iterated rules.
If a refresh interrupts initial generator loading, every input generator
not yet inserted must also be retained and substituted. The acquired
low space alone need not yet contain the entire supplied system.

A refresh schedule can avoid a full restart after each single variable
elimination. Refresh only when $V_{i+1}\le V_i/2$, handling dimensions
zero and one directly. Then
$$
 \sum_i V_i^9\le\frac{512}{511}V_0^9,
$$
so closure phases retain a $\widetilde O(V_0^9)$ bound. All acquired
quadratic substitutions, original-wire chart compositions, derivations
and readouts remain additional polynomial work. This is an exact
compression construction, not a useful-rank theorem.

## 45. Boundary functionals and a sufficient flatness theorem

Let $G\subseteq F_2$ be the original equations, with Boolean solution
set $Z$. Suppose $R\subseteq F_2$ contains $G$, is sound on every point
of $Z$, and satisfies $L(R)=R$. Let
$B=\mathrm{span}\{1,f_1,\ldots,f_\alpha\}$ for the observed
factor-bit affine forms. Linear extension from a subspace of $F_2/R$
gives
$$
 \{\lambda|_B:\lambda\in R^\perp\}=(R\cap B)^\perp.
$$
When $Z$ is nonempty, normalized functionals with $\lambda(1)=1$ give
the acquired affine factor image, of rank
$$
 r=\dim B/(B\cap R)-1.
$$
Soundness includes all genuine boundary evaluations. Requiring their
span to be the entire restricted annihilator is an exact boundary
completeness statement. With two distinct genuine boundaries this forces
$r=1$. The weaker logarithmic-rank target from Section 43 suffices for
polynomial candidate enumeration.

There is a stronger sufficient criterion with a direct algebraic proof:
$$
 \dim(F_2/R)=\dim(F_1/(R\cap F_1)).
$$

Equation (\*).
Set $U=F_1/(R\cap F_1)$. Its natural injection into $F_2/R$ is then an
isomorphism; write $\nu:F_2\to U$ for the resulting normal-form map.
Define $T_i\nu(f)=\nu(x_if)$ for affine $f$. This is well-defined because
stability places $x_i(R\cap F_1)$ inside $R$.

Choose affine representatives $a_i,a_j$ of $\nu(x_if),\nu(x_jf)$ and
write $r_i=x_if-a_i\in R$, $r_j=x_jf-a_j\in R$. The identities
$$
 x_ia_i-a_i=r_i-x_ir_i,\qquad
 x_ia_j-x_ja_i=x_jr_i-x_ir_j
$$
have quadratic left sides and right sides in $T(R)$. Stability therefore
proves $T_i^2=T_i$ and $T_iT_j=T_jT_i$. For $e=\nu(1)$, the vectors
$e,T_1e,\ldots,T_Ve$ span $U$, so $e$ is cyclic. Each original quadratic
$g$ satisfies $g(T)e=\nu(g)=0$; commutation and cyclicity imply $g(T)=0$
on all of $U$.

The commuting idempotents split $U$ into joint Boolean eigenspaces.
For $a\in\mathbb F_2^V$, the corresponding projector is
$$
 E_a=\prod_{a_i=1}T_i\prod_{a_i=0}(I-T_i).
$$
Cyclicity gives $E_af(T)e=f(a)E_ae$, so each nonzero component has
dimension one. On that component $g(T)=0$ implies $g(a)=0$ for every
original equation. Conversely, soundness makes evaluation at each
$a\in Z$ a nonzero functional on $U$, with
$\epsilon_a(T_i u)=a_i\epsilon_a(u)$. It gives
$\epsilon_a(E_ae)=1$, so every genuine solution has a nonzero component.
Consequently
$$
                         \dim U=|Z|.
$$
If $U=0$, soundness forces $Z$ empty and the same equality holds.

The projector formula proves the correspondence without requiring
enumeration of all assignments. Successively splitting by the kernels
of $T_i$ and $T_i-I$ uses polynomial linear algebra: the dimensions of
nonzero components sum to $\dim U\le V+1$. Normal-form construction and
verification must also be charged. For a nonempty parsimonious semiprime
factor class with at most two solutions, condition (*) therefore forces
an affine chart of dimension at most one.

This section gives ordinary algebraic proofs, not Lean-certified
completeness of the Boolean worklist. Flatness, exact boundary recovery
and logarithmic boundary rank are successively weaker sufficient targets.
Neither a two-solution promise nor circuit acyclicity has been shown to
force any of them for the multiplication family. A uniform arithmetic
rank or useful-probability theorem remains the missing step.

## 46. Exact completion of a flat space without prior stability

The stability premise in Section 45 need not be acquired before applying
flatness. Let $R\subseteq F_2$ satisfy
$$
 \dim(F_2/R)=\dim(F_1/(R\cap F_1))=d\le V+1,
$$
without assuming $L(R)=R$. Put $A=R\cap F_1$, let
$\nu:F_2\to U=F_2/R$ be the quotient, and choose an affine linear
section $s:U\to F_1$ with $\nu s=I$. Define
$$
                          T_i u=\nu(x_i s(u)).
$$
Let $W_0$ span the alias defects $\nu(x_i a)$ for $a\in A$, the images
of $T_i^2-T_i$, and the images of $T_iT_j-T_jT_i$. Let $W$ be the least
subspace containing $W_0$ and invariant under every $T_i$. Bases of $A$
and $U$ suffice to generate the defects. An invariant-space worklist
queues at most $d$ independent vectors.

Write $R_\infty$ for the least $L$-stable enlargement of $R$. Every
initial defect lies in $\nu(L(R))$. For idempotence and commutation,
take $f=s(u)$, $a_i=s(T_i u)$ and $r_i=x_if-a_i\in R$. The identities
$$
 x_i a_i-a_i=r_i-x_i r_i,\qquad
 x_i a_j-x_j a_i=x_jr_i-x_ir_j
$$
have quadratic left sides and right sides in $T(R)$. Their normal forms
are the required defects. Moreover $\nu(R_\infty)$ is $T_i$-invariant:
if $r\in R_\infty$, then $s\nu(r)$ differs from $r$ by a member of
$R$, and is affine. Its variable multiples remain quadratic and belong
to $R_\infty$. Therefore $W\subseteq\nu(R_\infty)$.

Conversely, quotient by $W$. The descended operators on $Q=U/W$ commute
and are idempotent. For affine $f$, the difference $s\nu(f)-f\in A$
is removed by the alias defects, giving
$$
 \overline T_i\pi\nu(f)=\pi\nu(x_i f),
$$
where $\pi:U\to Q$. For $e=\pi\nu(1)$ this implies
$$
                         f(\overline T)e=\pi\nu(f)
                         \quad(f\in F_2).
$$
This holds even if $s\nu(1)\ne1$. Commuting idempotence extends the
left side to the whole Boolean ring, with a multiplication-invariant
kernel. Its low kernel $R^*=\nu^{-1}(W)=R+s(W)$ is therefore
$L$-stable. The two inclusions from leastness and defect containment give
$$
                          \boxed{R+s(W)=R_\infty}.
$$

The alias defects are essential. In three variables,
$R=\mathrm{span}\{x,y,xy+z,xz,yz\}$ is flat with quotient basis
$1,z$. Its natural operators already satisfy $T_x=T_y=0$ and
$T_z(1)=T_z(z)=z$, hence commute and are idempotent. Nevertheless the
alias defect $\nu(yx)=\nu(z)$ must be removed to recover the sole
genuine solution. Operator identities alone would retain an extra
quotient dimension.

After input-basis acquisition, dense quadratic normal forms cost
$O(C_2^3)=O(V^6)$ coefficient-bit work. Constructing and eliminating all
commutator images costs $O(V^2d^3)$, and invariant closure costs
$O(Vd^3)$. The final row basis fits the same $O(V^6)$ bound; explicit
index handling adds logarithmic factors. Input reading, sections,
operator construction, certificates and output remain charged. This
gives a conservative $\widetilde O(V^6)$ completion bound once flatness
is supplied.

The final space is both flat and stable, so Section 45 identifies its
quotient dimension with the number of genuine solutions. If the supplied
$R$ contains the original equations and is sound on their solutions,
polynomial joint-eigenspace readout and verification recover those
solutions. Thus acquiring any such flat space is sufficient; prior
worklist stability is unnecessary. No uniform arithmetic flatness or
useful-rank theorem follows from this conditional completion.

[FlatQuotientDescent](../formalization/Wimmelbilder/FlatQuotientDescent.lean)
checks the abstract descent of idempotence and commutation through a
surjective intertwined projection, and invariance of its kernel. The
Boolean section construction, exact leastness identity and cost above
are ordinary proofs. [AffineRefresh](../formalization/Wimmelbilder/AffineRefresh.lean)
separately strengthens Section 44 by checking least-space transport and
low-preimage recovery under explicit filtered-kernel hypotheses.

## 47. Why the smaller carry presentation needs torsion-aware inference

The compact carry equations use $O(n\log n)$ Boolean variables, but
their coefficients lie in $A=\mathbb Z/2^b\mathbb Z$ with
$b=O(\log n)$. Reducing coefficients modulo two can erase arithmetic
constraints. Over $A$, the degree-two Boolean piece has cardinality
$2^{bC_2}$, so a strictly increasing chain of submodules has at most
$bC_2$ steps. This bounds strict growth; it does not provide the field
elimination or candidate readout used above. Nonunit pivots and their
annihilator multiples require exact module operations.

There is also a specific failure of the field flatness interpretation.
In $A[x]/(x^2-x)$ for $A=\mathbb Z/4\mathbb Z$, let $R=\langle2x\rangle$.
Here $F_1=F_2$ and $x(2x)=2x$, so the affine-to-quadratic quotient is
flat and $R$ is stable. The only Boolean solution is $x=0$, whereas
$$
                  F_2/R\simeq\mathbb Z/4\times\mathbb Z/2.
$$
The second evaluation component survives as torsion, although the
equation evaluates to two at $x=1$. This invalidates exact solution
counting from the number of nonzero components alone. It does not prevent a polynomial
candidate superset followed by full-precision verification.

In fact, module flatness $F_2^A=R+F_1^A$ implies field flatness of the
reduced space $\overline R$ modulo two. The converse also holds: for
$M=F_2^A/(R+F_1^A)$, field flatness says $M=2M$, hence
$M=2^bM=0$. Section 46 applied to $\overline R$ consequently acquires
at most $V+1$ Boolean candidates containing every genuine original
solution. Torsion candidates may then be rejected by the original
equations or public divisor checks; no freeness hypothesis is needed
for this candidate statement.
[NilpotentFlatness](../formalization/Wimmelbilder/NilpotentFlatness.lean)
checks the nilpotent-surjective scalar-action implication; its quotient
application and the coefficient-reduction arguments here are ordinary
proofs.

There is a different, precise limitation for the plain module inference
rule. Coefficient reduction satisfies
$$
 \overline{L_A(R)}\subseteq L_{\mathbb F_2}(\overline R),
$$
because reduction of a low row in $R+\sum_i x_iR$ remains a low row
in the reduced prolongation. Iteration places every reduced module
consequence inside the completed field closure of the reduced input.

For the compact binary carry equations, that reduced input allows every
odd operand pair with the declared leading bits. At column zero,
$S_0=N_0=1$. At every column $1\le k<L$, choose the lowest incoming
carry bit as $z_{k,0}=N_k+S_k$ in $\mathbb F_2$; the outgoing carry
term vanishes modulo two, and all higher carry bits are free. This
includes the last column, where $S_{L-1}=0$. The observed first-factor
boundary is therefore the full pinned cube of affine rank $\alpha-2$.
Every reduced module consequence still vanishes on this cube.

When $\alpha-2\ge2$, a product of two free boundary coordinates cannot
equal an affine function on the entire cube. Thus plain module closure
cannot acquire boundary flatness detected by this reduction, and its
mod-two affine readout retains rank $\alpha-2$. Reduction need not
commute with boundary preimages; the containment above is sufficient.
This is a limitation of this representation and inference/readout
combination, not of factoring generally. Additional valuation, division
or range reasoning is outside the stated rule.

## 48. Quadratic projection onto the observed factor bits

Let $R\subseteq F_2(x_1,\ldots,x_V)$ be an acquired sound space, and
let $f_1,\ldots,f_\alpha$ be the observed factor-bit affine forms. Boolean
substitution defines a filtered homomorphism $\phi$ by $y_i\mapsto f_i$.
Acquire the exact boundary relation space
$$
 R_B=\{g\in F_2(y_1,\ldots,y_\alpha):\phi(g)\in R\}.
$$
This is a preimage, not a coordinatewise truncation of the old rows.
Compute the images of the $C_2(\alpha)$ boundary monomials, reduce them
modulo $R$, and take the kernel of that column map. Linear dependencies
give all of $R_B$, including those caused by noninjectivity of $\phi$.
The source basis, substitutions, reductions and kernel calculation all
have polynomial cost and must be charged.

Every genuine factor boundary vanishes on $R_B$. One may now saturate
these relations using only the boundary variables. This does not change
the completed global inference rule: every acquired low boundary row
lifts into the global least quadratic fixed point $R_\infty$. Indeed,
if $\phi(q)\in R_\infty$, then
$$
 \phi(y_iq)=f_i\phi(q)\in R_\infty+\sum_jx_jR_\infty.
$$
A low boundary combination remains low after affine substitution, so
global stability puts its image back in $R_\infty$. The invariant applies
to intermediate as well as completed boundary calculations.
[BoundaryProjection](../formalization/Wimmelbilder/BoundaryProjection.lean)
checks abstract prolongation containment, stable preimages, lifting of
reached low rows, and transfer of vanishing, with operator compatibility
and degree preservation supplied explicitly. The matrix construction
above is an ordinary argument.

A useful candidate criterion is boundary flatness:
$$
 \dim\frac{\phi(F_2(y))+R}{R}
       =\dim\frac{\phi(F_1(y))+R}{R}.
$$

Equation (\*).
The quotient isomorphism for a linear map identifies (*) with flatness
of $R_B$. Section 46 then completes $R_B$ and acquires its Boolean zero
set by joint eigenspace splitting. That set contains every genuine
factor boundary and has at most $\alpha+1$ points. Extra points need
not extend to all internal wires: public division and the original
length conditions reject them. Thus this supplies polynomial candidate
readout without a full-wire extension theorem or global flatness.

Boundary flatness is an alternative to small affine projection rank,
not an equivalent condition. For the relations $y_iy_j=0$ for all
$i<j$, the quotient is already flat and has the $\alpha+1$ Boolean
points $0,e_1,\ldots,e_\alpha$, whose affine hull has rank $\alpha$.
Conversely, a small affine cube can be cheaply enumerated while retaining
independent quadratic monomials and failing (*). Either useful condition,
acquired with a sufficient fixed-input probability at polynomial total
cost, would support the expected-time reduction. No uniform acquisition
bound for either condition is established here.

## 49. Fixed-degree flat completion and cubic boundary sources

The exact completion theorem of Section 46 extends to every fixed
Boolean degree $D\ge1$. Write $C_D(V)=\sum_{j=0}^{\min(D,V)}\binom Vj$,
and set
$$
 L_D(R)=\left(R+\sum_i x_iR\right)\cap F_D.
$$
Suppose $R\subseteq F_D$ satisfies $F_D=R+F_{D-1}$. Put
$A=R\cap F_{D-1}$ and $U=F_D/R$, with quotient $\nu$ and a linear
section $s:U\to F_{D-1}$. Define $T_i u=\nu(x_i s(u))$. As before,
let $W$ be the least $T_i$-invariant subspace containing the alias
vectors $\nu(x_i a)$ for $a\in A$, and all images of the idempotence
and commutator defects. Then
$$
                  R_\infty=R+s(W),\qquad
                  |Z(R)|=\dim(U/W)\le C_{D-1}(V).
$$

Equation (49.1).

For completeness, the degree-sensitive parts of the proof are as
follows. With $f=s(u)$, $a_i=s(T_i u)$ and $r_i=x_i f-a_i\in R$,
the identities
$$
 x_i a_i-a_i=r_i-x_i r_i,\qquad
 x_i a_j-x_j a_i=x_jr_i-x_ir_j
$$
have left sides in $F_D$ and right sides in the prolongation of $R$.
Thus all defects belong to $\nu(L_D(R))$. The image
$\nu(R_\infty)$ is invariant, because $s\nu(r)-r\in R$ and
$s\nu(r)\in F_{D-1}$ for $r\in R_\infty$. This gives one inclusion.

On $Q=U/W$, aliases imply multiplication compatibility on all of
$F_{D-1}$. Induction on squarefree monomials gives
$$
 f(\overline T)e=\pi\nu(f)\quad(f\in F_D),\qquad
 e=\pi\nu(1).
$$
The commuting idempotents therefore define a cyclic representation of
the whole Boolean ring whose kernel intersects $F_D$ in $R+s(W)$.
This intersection is $L_D$-stable, giving the reverse inclusion.
Simultaneous zero/one eigenspaces each have dimension one by cyclicity.
They recover exactly the Boolean zero set; every inference step
preserves that set. The statement includes the empty case.

After input-basis acquisition, dense normal forms, defect construction,
invariant closure and spectral readout cost
$$
 O\!\left(C_D^3+V^2C_{D-1}^3+VC_{D-1}^3\right)
       =\widetilde O(V^{3D})
$$
with explicit index costs included in the soft bound. Without flatness,
a persistent degree-$D$ worklist has at most $C_D$ independent low rows
to multiply and at most $C_{D+1}$ retained rows. Its conservative dense
bound for $I$ supplied rows is $O((I+VC_D)C_{D+1}^2)$, in addition to
input reading and index handling. These are fixed-degree bounds;
uncontrolled growth of $D$ changes the complexity conclusion.

There is a corresponding way to strengthen boundary acquisition. Let
$S\subseteq F_3(x)$ include the full sound cubic space retained by a
quadratic worklist, and let $\phi$ substitute affine factor-bit forms.
Acquire
$$
 R_B^{(3)}=\{g\in F_3(y):\phi(g)\in S\}.
$$
The kernel calculation must retain every residual cubic coordinate,
including coordinates absent from a sparse stored source. Degree-three
boundary closure lifts into global degree-three closure by filtered
substitution. Containment in the former degree-two closure is not
asserted. If $F_3(y)=R_B^{(3)}+F_2(y)$, (49.1) gives at most
$C_2(\alpha)$ candidates, all subject to the original public checks.

Higher-degree closure of the same old boundary equations preserves all
their zeros. Acquiring the richer source preimage is a separate step
that may remove spurious boundary points. Neither this possibility nor
the fixed-degree termination bound proves a uniform arithmetic
flatness or mean-cost/success theorem. The exact Boolean completion and
costs here are ordinary proofs; the existing Lean operator-descent and
worklist modules check their abstract component statements.

A concrete algebraic pattern explains one way a cubic can supply a new
quadratic without fourth-degree columns. In a commutative
$\mathbb F_2$-algebra, set
$$
 g=xy+xz+yz+xw+yw+xyz.
$$
Under $x^2=x$ and $y^2=y$, direct expansion gives
$$
 xg=xy+xz+xw+xyw,\qquad yg=xy+yz+yw+xyw,
 \qquad (x+y)g=(x+y)(z+w).
$$
Thus both multiplications stay cubic and their sum is quadratic.
Over $\mathbb F_2$, the zero set also has the exact disjoint affine
decomposition
$$
 \{g=0\}=
 \{x=y=0\}\ \sqcup\ \{x=y=z=1\}\ \sqcup\
 \{x+y=1,\ z+w=0\}.
$$
The identities, vanishing implication and this decomposition are checked
in [ArithmeticCubicWitness](../formalization/Wimmelbilder/ArithmeticCubicWitness.lean).
Intersecting many such unions may produce many affine pieces; a useful
shared representation still requires a cost bound. This local identity
does not itself prove a general progress rate for eligible cubic inference.

## 50. Divided Frobenius and exact recursive precision

There is a sound inference beyond the plain coefficient reduction in
Section 47. For an integer-valued Boolean polynomial $q$, define
$$
                         \mathcal F(q)=\frac{q^2-q}{2}.
$$
This has integer coefficients after Boolean reduction. Indeed, if
$q=\sum_m a_m m$ in distinct squarefree monomials, then
$$
 \mathcal F(q)=\sum_m\binom{a_m}{2}m+
                    \sum_{m<r}a_ma_r\,mr.
$$

Equation (50.1).
At each Boolean assignment, for every $k\ge0$,
$$
 2^{k+1}\mid q\quad\Longleftrightarrow\quad
      2\mid q\ \text{ and }\ 2^k\mid\mathcal F(q).
$$

Equation (50.2).
The forward direction follows from $2\mathcal F(q)=q(q-1)$.
For the reverse direction write $q=2t$. Then
$\mathcal F(q)=t(2t-1)$, and the odd factor cannot contribute a
power of two. Changing $q$ by a multiple of $2^{k+1}$ changes
$\mathcal F(q)$ by a multiple of $2^k$, so the operation is well-defined
at the reduced precision. More generally, cancelling supplied
coefficient content $2^a$ reduces the modulus by exactly the same
power; division by a nonunit at unchanged precision is not used.

Iterating (50.2) expresses $q\equiv0\pmod{2^b}$ as $b$ parity
equations from $q,\mathcal F(q),\ldots,\mathcal F^{b-1}(q)$. These
are recursive constraints, not an assertion that the later parities
are the literal binary digits of $q$. Formula (50.1) emits at most
$T+\binom T2$ terms for a $T$-term input, and at most doubles degree.
Cancellations can reduce the resulting support, but their acquisition
cost must be counted.

For the integer full-adder error $q=a+b+c-s-2t$ on Boolean inputs,
the next parity equation is
$$
 \mathcal F(q)\equiv ab+ac+bc+s+s(a+b+c)+t\pmod2.
$$
Together with $a+b+c+s=0$, this is exactly
$t+ab+ac+bc=0$, the direct quadratic carry equation. Thus the divided
operation recovers arithmetic information lost by plain reduction.

There is a precise cost distinction. A circuit evaluating $b$ successive
divided defects has $O(b)$ new arithmetic gates. Without intermediate
reduction, its integer bit lengths are at most
$O(2^b(B+1))$ for an initial $B$-bit value, giving polynomial evaluation
when $b=O(\log n)$ and $B$ is polynomial. Expanded polynomial support
can nevertheless grow much faster; succinct evaluation does not give
polynomial linear consequence closure or contraction. An inference
procedure using this precision must prove its own representation and
acquisition bounds.

[ValuationFrobenius](../formalization/Wimmelbilder/ValuationFrobenius.lean)
checks content cancellation, (50.2), representative independence,
addition and Boolean-term certificates, and the full-adder identities.
The polynomial support construction and complexity statements above
are ordinary proofs. No general acquisition probability follows from
these identities alone.

[ValuationPacket](../formalization/Wimmelbilder/ValuationPacket.lean)
also checks the finite iteration: a supplied sequence with
$2q_{j+1}=q_j(q_j-1)$ satisfies
$$
 2^e\mid q_s\quad\Longleftrightarrow\quad
       \forall j<e,\ 2\mid q_{s+j}.
$$
Every initial subpacket certifies its corresponding precision. This
statement makes no assumption that expanded polynomial coefficients or
their consequence spaces can be cheaply constructed.

## 51. Sharing one reduced basis across eligible cubic kernels

The stronger cubic rule of Section 43 admits a sharper implementation
bound than maintaining a full auxiliary basis for every variable. Put
$C=C_3(V)$, and let $\pi_i$ retain the cubic monomials not containing
$i$. Then
$$
 K_i=\ker\pi_i,\qquad
 k=\dim K_i=V^2-V+2,\qquad
 P(S)=S+\sum_i x_i(S\cap K_i).
$$
The criterion $x_i f\in F_3\iff f\in K_i$ uses only the existing
cubic coordinates. Work with one globally reduced basis $b_p$ of $S$,
whose pivot columns form an identity matrix. If a vector lies in
$S\cap K_i$, its coefficient on every forbidden-pivot row must be zero.
Consequently, with $J_i$ the allowed pivots,
$$
 S\cap K_i=
 \left\{\sum_{p\in J_i}\lambda_p b_p:
       \sum_{p\in J_i}\lambda_p\pi_i(b_p)=0\right\}.
$$

Equation (51.1).
There are at most $k$ such rows for each $i$. Remaining forbidden
nonpivot coordinates still impose equations. Full reduced pivot columns
are essential; distinct leading pivots alone do not imply (51.1).
[RestrictedPivotKernel](../formalization/Wimmelbilder/RestrictedPivotKernel.lean)
checks this restriction under explicit coordinate hypotheses.

Let $H_i$ consist of these at-most-$k$ projected rows. Maintain
$E_i=T_iH_i$, with $T_i$ invertible and the nonzero rows of $E_i$
having identity columns at chosen pivots. Canonical numerical pivot
order is unnecessary. The zero rows of $E_i$, interpreted through
$T_i$, give a basis of eligible polynomials.

Insert a new global reduced row $r$ with pivot $p$, after recording the
old coefficients $v_j=(b_j)_p$. Global backward clearing replaces
$b_j$ by $b_j+v_jr$. Write $w=\pi_i(r)$. There are two updates.

If $p$ is allowed, then
$$
 H_i'=\begin{pmatrix}H_i+v w\\w\end{pmatrix}.
$$
Replacing each old coefficient row $t$ by $(t,tv)$ preserves its image
$tH_i$. Append the row selecting $w$, reduce it against the chosen
pivots, and install a new pivot if it is nonzero. Old eligible
polynomials remain unchanged as physical vectors.

If $p$ is forbidden, then $v=H_i[:,p]$ and $w_p=1$. When $E_i[:,p]$
is nonzero, exchange one chosen pivot for column $p$ and clear that
column in the other rows. Under the update $H_i'=H_i+v w$, only the
chosen row now changes, by addition of $w$. Reduce and reinsert that
single row. When $E_i[:,p]=0$, no change is needed. Old zero rows are
unchanged because their coefficient vectors satisfy $tv=0$.

Each update costs $O(a_i C+a_i^2)$ coefficient-bit operations for
$a_i=|J_i|\le k$. It creates at most one new kernel direction. Store
the corresponding actual eligible polynomial and queue its coordinate
multiple once. Since $\dim(S\cap K_i)\le k$, there are at most
$Vk$ product attempts in total. At most $C$ independent global
insertions trigger auxiliary updates.

For $I$ supplied input rows, the resulting conservative bounds are
$$
 \begin{aligned}
 \text{bit work}&=\widetilde O\!\left(
       (I+Vk)C^2+CV(kC+k^2)\right)
       =\widetilde O(IC^2+V^9),\\
 \text{stored bits}&=\widetilde O(IC+V^6).
 \end{aligned}
$$

Equation (51.2).
The storage bound includes current global and auxiliary coefficient
rows, coefficient transformations, queued eligible polynomials, and
an immutable operation DAG with versioned row references. It does not
store every historical dense coefficient row. Source acquisition and
inherited source certificates remain additional charged inputs.

When all source rows, auxiliary updates and queued products have been
processed, the stored eligible vectors span every $S\cap K_i$, so
$P(S)=S$. Each operation belongs to every $P$-stable extension of the
input, proving leastness. A resource exit certifies only a partial sound
space. This computes the least eligible-cubic closure; it does not
include every cancellation through fourth-degree intermediate rows
allowed by full $L_3$ closure. The dynamic algorithm and bounds are
ordinary proofs, with their restricted-kernel premise separately checked
in Lean. No uniform arithmetic progress bound follows from (51.2).

## 52. Exact contraction through a shared separator

Tensor sharing can be expressed without expanding a union of local
pieces. Let $s\in S$ be the variables shared by two local predicates,
and let $a\in A$, $b\in B$ be their disjoint private variables. For
functions $f:S\times A\to K$ and $g:S\times B\to K$ over a
commutative semiring,
$$
 \sum_{s,a,b}f(s,a)g(s,b)
   =\sum_s\left(\sum_a f(s,a)\right)
           \left(\sum_b g(s,b)\right).
$$

Equation (52.1).
This follows by finite distributivity. With zero/one predicates and
$K=\mathbb N$, it counts their joint satisfying assignments. Reducing
in $\mathbb F_2$ gives their joint parity. The separator assignment is
the same in both factors; independently summing it twice changes the
represented problem.

[SharedSeparator](../formalization/Wimmelbilder/SharedSeparator.lean)
checks (52.1) and its conjunction-count specialization for finite sets.
The cost of acquiring a particular arithmetic table is separate.

The two local tables require $|S|(|A|+|B|)$ predicate evaluations and
$O(|S|)$ contraction operations, instead of inspecting all
$|S||A||B|$ joint assignments. Table acquisition, coefficient bit lengths
and retained payload must be counted. Unary restrictions on shared or
private variables can be included in their corresponding local factors.

Repeated contraction uses the same identity. If a supplied elimination
schedule has polynomially many retained entries and polynomially bounded
coefficient lengths, all its table operations have polynomial bit cost.
A more compact symbolic representation may replace entrywise tables,
provided its operations and equality identifications are exact and
their cost is proved. Establishing such a bound for the required
arithmetic family remains the acquisition problem; the existence of a
small final tensor alone does not bound intermediate representations.

## 53. Shared moments for all one- and two-bit restrictions

For a finite weighted Boolean family, let $Z$ be its total weight,
$M_i$ the weight with bit $i$ equal to one, and $M_{ij}$ the weight
with both bits equal to one. For the four joint restricted weights,
the exact additive identities are
$$
 C_{11}=M_{ij},\qquad C_{10}+M_{ij}=M_i,\qquad
 C_{01}+M_{ij}=M_j,\qquad C_{00}+M_i+M_j=Z+M_{ij}.
$$
For a unary restriction, $C_0+M_i=Z$. These identities hold in any
additive commutative monoid: partition the family by the observed bit
values and add the resulting disjoint weights. Thus they apply both to
natural counts and reduced count coefficients. Over natural numbers,
the recovered subtractions are justified by the same partition.
Repeated coordinates satisfy $M_{ii}=M_i$.

The shared-separator construction acquires these moments without
contracting a new full network for every pin choice. Split the observed
variables into separator $S$ and disjoint private sets $A,B$. For a
subset $J$ of at most two observed coordinates, define conditional local
moments
$$
 A_{J\cap A}(s)=\sum_a f(s,a)\prod_{i\in J\cap A}a_i,
 \qquad
 B_{J\cap B}(s)=\sum_b g(s,b)\prod_{i\in J\cap B}b_i.
$$
Finite distributivity gives
$$
 M_J=\sum_s\left(\prod_{i\in J\cap S}s_i\right)
                  A_{J\cap A}(s)B_{J\cap B}(s).
$$

Equation (53.1).
In particular cross-private second moments use two conditional first
moments at the same separator. Products of independently summed moments
would not express (53.1).

There are $1+\alpha+\binom\alpha2$ required moments for $\alpha$
observed bits. Once the conditional local moments are acquired on $R$
separator states, their contractions cost $O(R\alpha^2)$ coefficient
operations. All $1+2\alpha+4\binom\alpha2$ unary and pair assignments
then follow with $O(\alpha^2)$ further additions and subtractions.
For coefficients bounded by $B$ bits, charge their arithmetic and index
costs as well; the contraction arithmetic is bounded by
$O(R\alpha^2\mathsf M(B))$ with an appropriate integer multiplication
bound. Construction and storage of the conditional local moments remain
additional work and may dominate this bound.

[RestrictedMoments](../formalization/Wimmelbilder/RestrictedMoments.lean)
checks the additive recovery identities, diagonal identity and the
cross-private version of (53.1). The full general subset interpretation
and acquisition costs are ordinary arguments. For a relaxation of the
original factor network, these are moments of its possibly larger
support; the two-point isolation theorem requires the exact promised
support or a separate useful-readout argument.

## 54. Fiber sums and exact linear-syndrome elimination

Suppose a separator map $L:S\to U$ is supplied and one message has the
form $b(s)=\overline b(Ls)$. The other message need not be invariant.
Define its pushforward by the exact finite fiber sum
$$
 (L_*a)(u)=\sum_{s:Ls=u}a(s).
$$
Finite distributivity gives
$$
 \sum_s a(s)\overline b(Ls)=\sum_u(L_*a)(u)\overline b(u).
$$

Equation (54.1).
If $a=\overline a\circ L$, its pushforward is the fiber cardinality
times $\overline a(u)$. A restriction on $s$ replaces that cardinality
by the number of retained fiber points, which may be zero or unequal
between labels. No division or averaging is involved.
[SharedPushforward](../formalization/Wimmelbilder/SharedPushforward.lean)
checks these identities over a commutative semiring for supplied finite
states and maps.

Linear syndromes give a constructive family of such representations.
Suppose $h_j(s)=\overline h_j(L_js)$ for $s\in\mathbb F_2^m$.
Take a row-space basis $L$ of the stacked maps, of rank $r$, and write
$L_j=D_jL$. For affine pins $Ps=b$, put $\rho=\mathrm{rank}[L;P]$.
Every consistent pair $(z,b)$ has $2^{m-\rho}$ preimages, hence
$$
 \sum_{s:Ps=b}\prod_j h_j(s)
 =2^{m-\rho}\sum_{z:(z,b)\in\mathrm{im}[L;P]}
                     \prod_j\overline h_j(D_jz).
$$

Equation (54.2).
Gaussian elimination determines consistency and multiplicity. After
descriptor and local-table acquisition, the displayed join uses
$O(2^r J)$ coefficient operations for $J$ messages, plus linear algebra
and index handling. It is the stacked rank that controls this bound.

The representation is also closed under exact elimination. Suppose a
joined factor is $F(y,z)=\overline F(Ay+Bz)$, with $[A\ B]$ of full
row rank $r$. For $U=\mathrm{im}B$,
$$
 \sum_z F(y,z)
   =2^{\dim z-\mathrm{rank}B}
                \sum_{u\in U}\overline F(Ay+u).
$$

Equation (54.3).
Choose $Q$ with kernel $U$. The inner sum depends only on $QAy$.
Its table can be built in one pass over the $2^r$ input labels,
accumulating each coefficient at its coset label $Qw$. It retains at
most $2^{r-\mathrm{rank}B}$ entries. Multiplicities and coefficient
bit lengths remain charged.

Consider an exact variable-elimination schedule with polynomial
descriptor acquisition and polynomially many messages at each join.
Each active factor occurrence is consumed once by its join, with disjoint
factor provenance for the incoming partial contractions.
Let $r_t$ be the joined syndrome rank immediately before each elimination,
including every factor being joined. If coefficient bit lengths are
polynomially bounded and
$$
                         \sum_t2^{r_t}\le\mathrm{poly}(n),

$$

Equation (54.4).
then this construction has polynomial total bit cost, including its
Gaussian and index operations under polynomial-size explicit descriptors.
Small outgoing rank alone does not suffice: producing it may require
an expensive joined table. An exact schedule is required; arbitrary
iterative updates around cycles are outside this assertion.

Query information also matters. For any Boolean function $f(s)$, the
private-bit factor taking values $f(s)$ at $z=0$ and $1-f(s)$ at $z=1$
sums to the constant one over $z$. Pinning $z=0$ recovers arbitrary
$f$. Thus a small scalar message after elimination need not encode the
restricted messages needed later. Their channels must be retained,
certified by further pushforwards such as (54.1), or reacquired at their
actual cost. Formula (54.4) is a sufficient invariant for supplied
representations; proving it, or a suitable expected-cost version, for
the arithmetic family remains a separate task. The linear constructions
and complexity implications are ordinary proofs, distinct from the
Lean-checked finite identities.

## 55. Unmodified prefix parity is sufficient for factor recovery

For a padded binary prefix $z$, let $C_N(z)$ count proper ordered
factor pairs whose first factor begins with $z$. The statement here
requires one uniform evaluator on $(N,z)$, for all promised inputs and
prefix lengths. A separate hardcoded function for each fixed finite
input length does not supply that evaluator.

Put $m=\lfloor\sqrt N\rfloor$ and $L=m+1$. Exactly the smaller prime
lies in $[0,L)$; zero and one contribute nothing. Write
$L=\sum_{j=1}^t2^{k_j}$ with $k_1>\cdots>k_t$. The consecutive blocks
of those lengths, starting from zero, are aligned dyadic intervals
and hence ordinary padded binary prefixes.

Query their parities in decreasing-size order. Exactly one block has
odd count, and its count is one. If it is the $j$th block, descend its
$k_j$ remaining bits by querying the zero child at each step. Parity
selects the child containing the unique factor. The total query count is
$$
 j+k_j\le k_1+1
   =\lfloor\log_2(\lfloor\sqrt N\rfloor+1)\rfloor+1
   \le\lfloor n/2\rfloor+1.
$$

Equation (55.1).
Only ordinary prefix queries are used; no interval predicate is added
to the oracle. Integer square root, prefix construction and final
division take polynomial additional bit work.

Conversely, factoring supplies every prefix count by testing the two
factor encodings. Thus on the stated promise, uniform deterministic
polynomial-time prefix parity, prefix counting modulo four, and
factoring are equivalent. If a supplied exact parity evaluator costs
$T(n)$ per query, (55.1) gives total cost $Q_N\cdot T(n)+\mathrm{poly}(n)$.
This is a reduction, not a construction of that evaluator.

[PrefixParityIsolation](../formalization/Wimmelbilder/PrefixParityIsolation.lean)
checks the finite unique-odd-block and singleton-child assertions with
explicit cover and support hypotheses. The dyadic construction and
machine-cost implication are ordinary proofs. These prefix queries may
fix many bits; they are distinct from Section 28's at-most-two-pin queries.

## 56. Two pins under a structural syndrome schedule

For the elimination construction of Section 54, embed every active
syndrome row space in the dual of the original variable space. A join
adds the incoming row spaces. Eliminating a set of coordinates replaces
the joined space $U$ by $U\cap W$, where $W$ consists of forms zero on
those coordinates.

Compare the base schedule with the same schedule after inserting at
most $h$ unary pins, each once before its variable disappears. For every
active message its new row space $U'$ contains the old space $U$.
The modular dimension identity gives
$$
 \dim(U'\cap W)-\dim(U\cap W)\le\dim U'-\dim U,
$$
and, for nested pairs $U\subseteq U'$, $V\subseteq V'$,
$$
 \dim(U'+V')-\dim(U+V)
       \le(\dim U'-\dim U)+(\dim V'-\dim V).
$$
Inserting one pin adds at most one to this excess. A join consumes its
input occurrences, so the sum of excesses over active messages never
increases except at pin insertion. It is at most $h$. Consequently the
joined ranks satisfy $r'_t\le r_t+h$.

For $h=2$, the same structural schedule therefore has at most four times
the base table-size bound per query. Applying Section 28's at most
$2n-1$ queries gives polynomial total factoring work if acquisition,
descriptors and coefficient lengths are polynomial and
$\sum_t2^{r_t}$ is polynomial. The smaller prefix-query bound in
Section 55 does not automatically inherit this factor-four estimate.

[PinRankGrowth](../formalization/Wimmelbilder/PinRankGrowth.lean) checks
the local excess inequalities for a supplied monotone modular
natural-valued lattice rank. The finite-dimensional interpretation and
schedule induction above are ordinary proofs. Semantic compression
depending on the unpinned values is outside this argument: it can erase
responses to pins on an earlier private variable.

## 57. Affine-supported quadratic phases

A multiplication-column parity has the form
$q(a,b)=\sum_{i=1}^m a_i b_i$. Its translation difference vanishes
identically only for the zero translation, so a pointwise linear
syndrome representation has rank $2m$. Nevertheless, if $e_i,o_i$
count allowed assignments of the $i$th pair with product zero or one,
then
$$
 \#\{q=c\}
   =\frac{\prod_i(e_i+o_i)+(-1)^c\prod_i(e_i-o_i)}2.
$$

Equation (57.1).
Indeed, adjoining one pair changes the accumulated counts by
$(E,O)\mapsto(Ee_i+Oo_i,Eo_i+Oe_i)$. Their sum and difference multiply
separately. Unary pins merely change the local pair counts.
Equation (57.1) is evaluated with polynomial bit work and no full
syndrome table. It counts one column parity; outgoing carries and
other columns remain separate constraints.

A more general closed term is
$$
                         w[Ax=b](-1)^{q(x)},
$$

Equation (57.2).
where $A$ is binary, $q$ has Boolean degree at most two, and $w$ is
a rational number with power-of-two denominator. Products intersect
affine supports and add phases; pins add affine equations.
Private summation also preserves this class.

To prove the last assertion, solve the affine equations in the private
variables and substitute their affine parametrization. Quadratic
elimination then uses the exact kernels
$$
 \sum_{u\in\mathbb F_2}(-1)^{ua}=2[a=0],\qquad
 \sum_{u,v\in\mathbb F_2}(-1)^{uv+ua+vb+c}=2(-1)^{c+ab}.
$$

Equation (57.3).
An internal cross term removes a pair and adds the product of its
affine couplings to the remaining quadratic. An uncoupled internal
variable imposes an affine condition. The result is zero or one term
of form (57.2). Explicit affine elimination, quadratic substitution
and coefficient handling take polynomial bit work in their descriptors.
Canonical affine free coordinates and a reduced quadratic give an
exact identity test for merging matching terms.

AND gates obey $z+xy=0$; full adders obey
$s+x+y+z=0$ and $c+xy+xz+yz=0$ over $\mathbb F_2$. Together with
affine gates, fixed outputs and proper-factor comparisons, these give
a polynomial-size parsimonious quadratic system for the original
factor problem. Each equation has the identity
$$
                      [q_j=0]=(1+(-1)^{q_j})/2.
$$

Equation (57.4).
Thus all initial local factors are sums of two terms (57.2).
Expanding every equation immediately would still give $2^t$ selectors
for $t$ equations. Efficient single-term elimination does not remove
that cost.

An exact compiler can instead maintain sums of normalized terms along
a factor-consuming elimination schedule. A binary join with input
lengths $R_1,R_2$ charges all $R_1R_2$ products, their elimination,
normalization and merging. A polynomial bound on total processed terms,
descriptor lengths and coefficient bits would make the compiler
polynomial. It must cover the actual one- and two-bit queries or a
shared representation proved to retain those responses. Local closure
under a pin does not bound the size of a complete pinned run after
unpinned cancellations.

All divisions in (57.1) and (57.4) are exact integer or rational
operations. In the global selector formula, division by $2^t$ requires
the numerator modulo $2^{e+t}$ to recover the answer modulo $2^e$.
No inverse of two in the target residue ring is assumed.

[QuadraticPhaseElimination](../formalization/Wimmelbilder/QuadraticPhaseElimination.lean)
checks (57.3), sign multiplication and the even/odd convolution
identities underlying (57.1). General phase elimination, canonical
compilation and their cost implications are ordinary proofs. A uniform
arithmetic bound on the processed phase lists, or a polynomial
mean-cost/success ratio for a public randomized compiler, remains the
construction target.

## 58. A scalar phase compiler and an unconditional precision bound

The quadratic-phase class admits an exact one-variable implementation.
For a term $w[Ax=b](-1)^{q(x)}$, let $z$ be the variable to sum.
If any support equation contains $z$, solve it as $z=l(y)$ and
substitute into the remaining support and quadratic. For each surviving
$y$, the removed variable has one compatible value, so no factor two
appears. The criterion concerns the whole support column of $z$,
whether or not $z$ is a pivot in the current canonical basis.

If no support equation contains $z$, write $q=zL(y)+R(y)$.
Then
$$
 \sum_z w[Ay=b](-1)^{zL(y)+R(y)}
       =2w[Ay=b][L(y)=0](-1)^{R(y)}.
$$

Equation (58.1).
Append the affine equation $L=0$ and normalize. The result is zero or
one phase term. [QuadraticPhaseStep](../formalization/Wimmelbilder/QuadraticPhaseStep.lean)
checks the scalar identity and exact pinned substitution. Canonical
support acquisition and the compiler invariant are ordinary proofs.

A factor-consuming bucket schedule joins every active factor containing
the selected variable before applying this step. Matching canonical
affine supports and restricted quadratic phases can be merged by adding
their coefficients. Every original variable is summed once, including
a variable that disappears from the expression before its scheduled
step. That missing dependence still contributes a factor two.
Affine preprocessing has a different multiplicity: a substituted pivot
has one extension and contributes no factor two.

There is an unconditional coefficient bound for the Boolean source
of Section 57. For a message that has consumed $t$ quadratic
half-weight expansions and eliminated $e$ variables,
$$
 \text{every denominator divides }2^t,\qquad
                      \sum_\nu |w_\nu|\le2^e.
$$

Equation (58.2).
Initially each quadratic contributes absolute mass
$1/2+1/2=1$, and each affine factor contributes one. Product formation
multiplies the mass bounds and denominator bounds. Summing one bit
multiplies a surviving term's coefficient by at most two. Canonical
sign changes preserve mass, while merging and deleting terms cannot
increase it. Disjoint factor provenance and once-only summation prove
(58.2) by induction.

Writing a coefficient over denominator $2^t$, its numerator has
magnitude at most $2^{t+e}$. Therefore $I+V+1$ magnitude bits suffice
when the source has $I$ quadratic constraints and $V$ variables.
This removes coefficient precision as a separate unresolved assumption
for this particular exact compiler. It leaves the number of processed
phase terms and products uncontrolled.

With canonicalization by dense binary linear algebra, one term operation
has polynomial cost, conservatively $O(V^3)$ binary scalar operations
plus coefficient and indexing work. A direct polynomial-expansion
implementation must charge its actual substitution products instead.
A resource exit during a list join supplies no approximate count or
parity. A polynomial global bound still requires controlling every
processed product, including those later canceled or merged.

## 59. Two disjoint affine source pieces

The local equations of a direct Boolean multiplier have a stronger
property than arbitrary quadratics. Each AND or majority equation has
polar rank at most two, and affine substitution cannot increase it.
This applies to each original equation separately; arbitrary linear
combinations of distinct quadratic equations need not retain that rank.

For a nonaffine quadratic of polar rank two, choose a cross term and
write
$$
 q=x_i x_j+x_i a(z)+x_j b(z)+r(z).
$$
Set $u=x_i+b(z)$, $v=x_j+a(z)$ and
$\ell=r(z)+a(z)b(z)$. Then $q=uv+\ell$.
The invertible change $(x_i,x_j,z)\mapsto(u,v,z)$ exhibits a
nonsingular two-dimensional polar block. Rank two forces the remaining
polar form to vanish, so $\ell$ is affine after Boolean reduction.
Computing this identity and checking that $\ell$ has no quadratic terms
gives an explicit polynomial-cost certificate.

The exact indicator decomposition is
$$
             [q=0]=[u=0,\ell=0]+[u=1,v+\ell=0].
$$

Equation (59.1).
Its branches are disjoint. [RankTwoAffineSplit](../formalization/Wimmelbilder/RankTwoAffineSplit.lean)
checks (59.1), the zero-set equivalence and disjointness over
$\mathbb F_2$; the polar argument and extraction remain ordinary proofs.

This representation uses two affine-support terms of positive weight
one. Products intersect supports; summation projects them with their
exact affine fiber multiplicities. Projected pieces may overlap, so
coefficients must be added rather than replacing the list by an
unweighted union. For a message with $e$ summed variables, each
nonempty positive term has coefficient at most $2^e$: at any point
of its support its contribution is bounded by the total number of
compatible completions.

The source conversion avoids quadratic phase normalization and signed
fractions. It does not imply fewer terms: signed phases can cancel
where positive affine pieces cannot. Controlling actual list growth
under joins and preserving the required factor-bit responses remain
the arithmetic construction problem.

## 60. Source orientations and a common linearizing span

For the supplied decomposition $q=uv+\ell$ of Section 59, the three
nonzero cut directions give the exact identities
$$
\begin{aligned}
[q=0]&=[u=0,\ell=0]+[u=1,v+\ell=0],\\
&=[v=0,\ell=0]+[v=1,u+\ell=0],\\
&=[u+v=0,u+\ell=0]+[u+v=1,\ell=0].
\end{aligned}
$$
The last follows from $uv=(u+v)u+u$ for Boolean $u$.
[RankTwoOrientations](../formalization/Wimmelbilder/RankTwoOrientations.lean)
checks the three supplied-value formulas and the local distinction count:
every nonzero difference in $(u,v)$ is distinguished by exactly two of
the three cuts. That count does not bound the cost of a complete
elimination or the success probability of a factor-producing trial.

There is a concrete sufficient certificate for polynomial counting.
After affine preprocessing, let $W_j$ be the two-dimensional span of
the linear parts of $u_j,v_j$ in the dual of the remaining Boolean
space. Suppose a supplied row space $H$ of rank $r$ satisfies
$H\cap W_j\ne0$ for every nonaffine source equation. Choose one
nonzero cut from each intersection. On each of the $2^r$ affine fibers
of a basis of $H$, all these cuts are fixed and each source equation
becomes affine by the displayed identities. Gaussian elimination,
including any requested unary pins, counts each fiber exactly.
The total bit work is
$$
                       O(2^r\,\mathrm{poly}(I,V)).
$$
Counts have at most $V+1$ bits. The intersection condition is verified
in polynomial work. Public acquisition of $r=O(\log n)$ therefore
suffices for the required queries on a factor-containing source, or on
a publicly covered collection of length classes. An empty class alone
does not provide a factor.

Equivalently, every source polar form vanishes on $\ker H$:
its two generating linear forms restrict dependently there precisely
when their plane meets $H$. This proves the common-span criterion
without enumerating the Boolean cube.

For raw partial-product equations $z_{ij}+a_i b_j=0$, a matching of
$\min(\alpha,\beta)$ disjoint operand pairs gives that many polar
planes on disjoint coordinate supports. Nonzero choices from those
planes are independent. Hence any common linearizing span for this
subsystem has rank at least $\min(\alpha,\beta)$; taking all coordinates
of the smaller operand attains the bound. This statement precedes
arithmetic substitution. It directs the construction toward simplified
or local interfaces, rather than a change of raw global orientations.

## 61. Exact coalescence of parallel affine pieces

Two distinct parallel affine cosets over $\mathbb F_2$ have an affine
union. Suppose the same full-row-rank matrix $A$ describes both
supports, with right-hand sides $b\ne c$. Put $\delta=b+c$ and choose
$k$ with $\delta_k=1$. The parent equations are
$$
 (Ax)_i+b_i=\delta_i((Ax)_k+b_k),\qquad i\ne k.
$$
They say that $Ax+b$ is either zero or $\delta$. Thus their solution
set is exactly the disjoint union of the children. The equations have
rank one less than $A$: replace augmented row $i$ by row $i$ plus
$\delta_i$ times row $k$, then remove row $k$. Therefore
$$
 w[Ax=b]+w[Ax=c]=w[Ax+b\in\mathrm{span}\{b+c\}].
$$
The parent keeps weight $w$, including when it overlaps another piece
in the same weighted representation.
[ParallelCosetMerge](../formalization/Wimmelbilder/ParallelCosetMerge.lean)
checks the coordinate characterization, disjointness and natural-number
weighted identity; canonical row operations and rank are ordinary proofs.

This permits exact merging of distinct supports. One deterministic
policy maintains a table of canonical supports and an index by linear
row space and positive integer weight. An incoming term first combines
with an identical support; otherwise it combines with an equal-weight
parallel support, and the parent is reinserted by the same rule. Every
such reduction removes one represented term. If $T$ nonzero terms enter one
merge invocation, $R$ remain, $J$ identical-support combinations occur
and $C$ parallel combinations occur, then
$$
                              T=R+J+C.
$$
Key construction and row normalization are polynomial in their explicit
descriptors. Sorted or balanced comparison dictionaries suffice for a
polynomial overhead per processed term without assuming constant-time
hashing. This bounds the merging stage in terms of $T$; it does not
bound the products that generated those $T$ inputs.

The policy is not confluent. Six unit point indicators at
$\{0,1,2,3,4,5\}\subseteq\mathbb F_2^3$ can merge to a plane and a
line, or to three lines of distinct directions. Both terminal
representations are exact. Consequently a low-cost merge identity
does not imply that every merge order minimizes the representation.

A local example explains why coalescence is useful. After summing the
private output $z$ of $z+ab=0$, the two source branches become
$[a=0]+[a=1]=1$, retaining both operand variables. The parallel merge
removes a dependence that identical-support merging would retain.
By contrast, before summing any output, the graph of $m$ independent
AND gates has $4^m$ points and every affine subset has dimension at
most $m$: its projection into each three-coordinate gate graph has
dimension at most one. Any positive affine cover therefore needs at
least $2^m$ supports. This is a statement about that retained interface,
not a lower bound on scalar counting or on semiprime factorization.
The resulting target is a bound along an arithmetic elimination
schedule that preserves all remaining couplings.

## 62. Compressing an affine family before enumerating its members

Suppose a family of terms is supplied implicitly by matrices $A,B$,
an offset $b$, and one common nonnegative integer weight $w$:
$$
 F(x)=\sum_{\sigma\in\mathbb F_2^d}w[Ax=b+B\sigma].
$$
Choose $Q$ with $\ker Q=\mathrm{im}B$, and put $r=\mathrm{rank}B$.
The fiber of $B$ at a point of its image is a translate of $\ker B$,
which has $2^{d-r}$ elements. Therefore
$$
                 F(x)=w\,2^{d-r}[Q(Ax+b)=0].
$$
Gaussian elimination constructs $Q$ and $r$ from the supplied matrix
$B$ in polynomial bit work. The output weight needs at most $d$ more
bits than $w$. No enumeration of the $2^d$ selectors is needed.
Dependent columns of $B$ correspond to repeated children and explain
why the kernel multiplicity must be retained. Restrictions on selectors
can be incorporated as additional affine equations before projection.

[AffineBundleCount](../formalization/Wimmelbilder/AffineBundleCount.lean)
checks the finite equal-weight sum using the kernel cardinality and a
supplied exact quotient test, including an arbitrary target pullback.
The matrix construction and the rank-nullity expression $2^{d-r}$
are ordinary proofs. The two-coset rule is the case $d=r=1$.

This identifies an acquisition target stronger than merging an already
expanded list: recognize a consumed multiplication block whose remaining
families have a common support matrix, affine selector dependence on the
right-hand side, and common weights. All constraints coupling those
selectors to the remaining circuit must be included in the represented
message. Selector-dependent matrices or weights do not satisfy the
displayed hypothesis merely because each fixed selector gives an
affine piece. A polynomial bound on the acquisition and number of these
families along the required pinned contractions would give the counting
bound needed by the factor-readout reduction.

The distinction is visible in one source gate. Cutting $z+ab=0$ at
$a=\sigma$ gives $z+\sigma b=0$: the selector changes the matrix
coefficient of the retained variable $b$. Summing a private $z$ removes
this dependence, but a carry or output used by an unconsumed constraint
cannot be summed separately. The next block lemma must eliminate these
selector--boundary products within a valid joint projection, or bound
the number of pieces required to retain them.

## 63. Cancellative affine parity and a public readout shortcut

For parity queries, the integral affine representation can be reduced
to $\mathbb F_2$ throughout every product and finite sum. Identical
supports cancel. A private bit absent from an entire term contributes
zero; a bit forced by an affine row contributes its unique substitution.
These operations require every incident factor and requested pin to
have been consumed before summing that bit.
[AffineParityStep](../formalization/Wimmelbilder/AffineParityStep.lean)
checks these local identities and finite sum/product reduction.
This reduction starts from integral indicators; the half coefficients
of the earlier signed-phase representation cannot be reduced modulo two.

There is also a different two-piece source:
$$
                  [uv+\ell=0]=[\ell=0]+[u=1,v=1]
                  \quad\hbox{in }\mathbb F_2.
$$
Indeed the two sides are $1+uv+\ell$ and $(1+\ell)+uv$.
Overlaps cancel rather than increase an integer multiplicity.
[QuadraticParitySource](../formalization/Wimmelbilder/QuadraticParitySource.lean)
checks this equality. The positive-cover lower bound in Section 61
does not apply to these cancellative representations. It also does not
follow that this source is uniformly smaller along an elimination order.

The public length-class selection can be made explicit. Let
$n=\mathrm{bitlength}N$ and $h=\lceil n/2\rceil$. List all
$2\le\alpha\le\beta$ with $\alpha+\beta\in\{n,n+1\}$, in increasing
gap $\beta-\alpha$. Their gaps are exactly $0,\ldots,n-3$, each once.
The balanced class comes first. On the distinct odd-semiprime promise,
an unequal class has zero or one ordered factor assignment; its total
parity therefore decides emptiness. A nonempty unequal class is read
using its first-factor unary moments. A balanced nonempty class has
two assignments and is read by an odd unary anchor and two-pin moments.

Without any symmetry shortcut, balanced success with first odd interior
bit $k$ takes $Q=h+k-2\le2h-4$ queries. If the true factor lengths are
$a<b$, the empty balanced class takes $h-1$ queries, the subsequent
class totals take $b-a$, and the final unary readout takes $a-2$.
Thus $Q=h+b-3\le h+n-4$. These are distinct query keys, with at most
two pins per query. Source acquisition remains part of each query cost.

One query can be removed by a public proof. After checking that $N$ is
not a square, swapping the two coordinates is a fixed-point-free
involution of the unpinned equal-length factor class. Its parity is
therefore zero, even without a semiprime promise.
[FactorSwapParity](../formalization/Wimmelbilder/FactorSwapParity.lean)
checks this finite statement. The optimized bounds become
$h+k-3$ and $h+b-4$, respectively. This is a known scalar query value;
it does not make a pointwise message zero, and it cannot be reused as
the answer to a pinned query. With full per-query bit cost $T(n)$,
the readout costs $O(nT(n))$ plus polynomial public planning and integer
verification. A polynomial arithmetic evaluator $T$ is still required.

## 64. Selector-dependent fibers and switched addition

An acquired consumed block may have form $[C(x)\sigma=t(x)]$, with
retained bits $x$ and $d$ private selector bits $\sigma$. Its exact
pointwise sum is zero if inconsistent and otherwise
$2^{d-\mathrm{rank}C(x)}$. Its parity is one exactly when the selector
solution is unique. This follows from the affine-fiber results; it
does not require enumerating selectors at a fixed $x$.

For a square $d\times d$ binary matrix, the parity simplifies further:
$$
                   \sum_\sigma[C(x)\sigma=t(x)]=\det C(x)
                   \quad\hbox{in }\mathbb F_2.
$$
Invertibility gives one solution for every right-hand side; singularity
gives zero or an even number. Rectangular systems retain a consistency
test. If the matrix entries have Boolean degree at most $H$, its
determinant has degree at most $Hd$. Summing it over $r>Hd$ free boundary
bits therefore gives zero: a Boolean parity sum selects the coefficient
of the monomial containing every free bit. With a further boundary
factor of degree at most $D$, the sufficient condition is $Hd+D<r$.
These require acquired degree bounds and a valid complete block; they
do not evaluate the unrestricted boundary sum in general.

For $m\ge1$ and an actual switched addition $S+2^m c_m=A+\sigma a+c_0$, the bit
equations are
$$
 S_i=A_i+\sigma a_i+c_i,\qquad
 c_{i+1}=A_i\sigma a_i+(A_i+\sigma a_i)c_i.
$$
The sum equation forces $c_i=S_i+A_i+\sigma a_i$. Boolean substitution
reduces the carry to
$$
              c_{i+1}=A_i(1+S_i)+\sigma a_i(1+A_i+S_i).
$$
[SwitchedAdderStep](../formalization/Wimmelbilder/SwitchedAdderStep.lean)
checks the exact single-bit equivalence. It yields $m+1$ equations
linear in the selector, with quadratic coefficients in retained bits.
If $a_0=1$, the first row forces $\sigma=S_0+A_0+c_0$; substitution
leaves sparse cubic consistency equations and a unique extension.
The square-matrix shortcut does not apply to this rectangular system.
The unit pivot itself is already accessible to affine preprocessing
in a ripple presentation. The distinct construction is functional
elimination of the partial products and carry wires, trading variables
for cubic equations without branching.

## 65. A parsimonious cubic carry-state source

Fix an odd public $N$ and a public length class $\alpha,\beta\ge2$ with
$\alpha+\beta\in\{n,n+1\}$. Let $N_j$ be its low $\beta$ binary digits.
Use an $\alpha$-bit multiplicand $a$ and $\alpha$-bit states
$C_0,\ldots,C_\beta$, with public endpoints
$$
                         C_0=0,\qquad C_\beta=\lfloor N/2^\beta\rfloor.
$$
The endpoint fits the declared width. Introduce the exact integer rows
$$
                     2C_{j+1}+N_j=C_j+b_j a,
                     \qquad 0\le j<\beta.
$$
Since $a$ is odd, their low bits force
$b_j=N_j+C_{j,0}$ over $\mathbb F_2$. Thus no independent multiplier
bit is needed. For each row, apply Section 64 with
$A_i=C_{j,i}$, $S_0=N_j$, $S_i=C_{j+1,i-1}$ for $i\ge1$,
$c_0=0$ and $c_\alpha=C_{j+1,\alpha-1}$. Substituting the forced
$b_j$ leaves $\alpha$ Boolean equations of degree at most three.
Require $a_0=a_{\alpha-1}=1$ and
$N_{\beta-1}+C_{\beta-1,0}=1$ for the multiplier's leading bit.
Its low bit is automatically one because $N$ is odd and $C_0=0$.

Conversely, the exact switched-row equivalence reconstructs each integer
row from these cubic equations and pins. Multiplying row $j$ by $2^j$
and summing telescopes to
$$
  2^\beta C_\beta+\sum_{j<\beta}2^jN_j
       =C_0+a\sum_{j<\beta}2^j b_j.
$$
The public endpoints make the left side $N$, proving $N=ab$.
[CarryStateTelescope](../formalization/Wimmelbilder/CarryStateTelescope.lean)
checks the natural-number recurrence and endpoint product identity.
The encoding and unique-extension arguments here remain ordinary proofs.

Every factor pair in the declared length class has exactly one state
sequence. Explicitly,
$$
                  C_j=\left\lfloor
                      \frac{a(b\bmod2^j)}{2^j}\right\rfloor<a.
$$
The low $j$ bits of the partial product equal those of $N$, so these
states satisfy the recurrence and endpoints. The recurrence from $C_0$
also proves uniqueness. No additional inequalities $C_j<a$ are needed
in the Boolean source.

Before substituting the three pins, there are $\alpha\beta$ Boolean
variables and $\alpha\beta$ cubic equations. Each equation has at most
twelve raw monomial occurrences. Sparse acquisition therefore needs
$O(\alpha\beta\log(\alpha\beta))$ descriptor bits and polynomial work.
First-factor pins append affine equations, preserving parsimony. This
constructs a smaller wire representation with cubic consistency
constraints; it does not yet bound their contraction. The transported
four-piece interface below evaluates the complete cubic source through
affine-supported messages.

This particular cubic source also has constant-size affine descriptions.
For an interior row, put $L=N_j+C_{j,0}$ and retain the switched-row
notation. Its restrictions have the explicit product forms
$$
\begin{aligned}
 q|_{L=0}&=A_iS_i+(S_{i+1}+A_{i+1}+A_i),\\
 q|_{L=1}&=(A_i+a_i)(S_i+a_i)
                +(S_{i+1}+A_{i+1}+a_{i+1}+A_i).
\end{aligned}
$$
Each remainder is affine. For the top row, replace the remainder in
both branches by $c_\alpha+A_{\alpha-1}$. The two-piece identity of
Section 59, intersected with the corresponding $L$ branch, therefore
gives at most four disjoint affine pieces per cubic row. Endpoint
constants and affine substitutions preserve the displayed identities.
An implementation must transport the shared cut and its witness through
preprocessing. This bounds source size; it leaves the number of acquired
products and intermediate supports as the quantitative target.

## 66. Transported witnesses for the carry-state compiler

The source of Section 65 admits an executable certificate interface.
For every row supply its cubic $q$ and seven affine forms satisfying
$$
 q=(1+L)(u_0v_0+\ell_0)+L(u_1v_1+\ell_1).
$$
The explicit formulas above construct these forms from public bit
positions and the bits of $N$. Coefficientwise Boolean polynomial
arithmetic verifies the displayed identity without evaluating the
full assignment cube. The four disjoint supports are
$$
 [L=s,u_s=0,\ell_s=0],\qquad
 [L=s,u_s=1,v_s+\ell_s=0],\qquad s\in\{0,1\}.
$$
[CarryRowAffineSplit](../formalization/Wimmelbilder/CarryRowAffineSplit.lean)
checks their natural-number indicator sum and disjoint branch labels.
It also checks the alternative overlapping F2 supports
$[L=s,\ell_s=0]$ and $[L=s,u_s=1,v_s=1]$.
The decomposition is a supplied certificate, not a claimed property
of every Boolean cubic.

Let $\rho$ be the final affine parametrization produced by solving
affine source equations and iterating newly affine consequences.
Substitution by $\rho$ is a Boolean-algebra homomorphism. Applying it
to $q,L,u_s,v_s,\ell_s$ therefore preserves the witness identity and
the affine nature of its seven forms. Rechecking the identity gives a
direct certificate for each surviving polynomial.

For this preprocessing rule, every original equation restricted by
the final $\rho$ is either zero or a retained nonlinear equation.
The set of nonzero restricted source polynomials must equal the final
retained set exactly. This gives a checkable interface invariant.
If several original equations restrict to the same polynomial, retain
one verified witness: repeated equation indicators are idempotent under
conjunction. They must not be canceled as though they were repeated
summands. A constant-one equation certifies inconsistency. A cut $L$
that becomes constant simply deletes one branch after normalization.

The implementation charges source construction, dense conversion,
affine preprocessing, witness transport, identity verification and every
later product. Its sparse source interface stores monomials as lists
of at most three coordinate indices and can stream rows with $O(\alpha)$
live source forms. A separate dense adapter checks its dimension caps
before constructing variable-index bitmasks. Sparse descriptor size
must not be confused with storing every monomial in a $V$-bit mask.

All preprocessing degrees remain at most three. A conservative explicit
implementation has at most $V+1$ passes, at most $I$ rows with
$O(V^3)$ monomials each, and at most $O(V^3)$ expansion products per
substituted monomial. With $O(V)$-bit masks, this gives a coarse
$\widetilde O(IV^8)$ bit bound using deterministic parity normalization.
Recomputing the original constant-size rows under the current full
parametrization at every pass would instead give
$\widetilde O(IV^5)$, including Gaussian work when $I\ge V$.
The latter is an implementation alternative; the present compiler
reuses the existing expanded-row preprocessing. Python work counters
are separate measured proxies, not a claim of constant-time hashing.
Neither preprocessing bound controls the subsequent number of term
products or retained affine supports.

## 67. Global restriction by an acquired affine factor

Suppose a current parity contraction contains one factor $[Ax=b]$.
For a consistent system, Gaussian elimination gives a unique expression
$x_P=\rho(x_U)$ for its pivot tuple in the remaining coordinates.
Then, with every other factor and requested pin included in $F$,
$$
 \sum_{x_U}\sum_{x_P}[x_P=\rho(x_U)]F(x_P,x_U)
       =\sum_{x_U}F(\rho(x_U),x_U).
$$
[GlobalAffineRefresh](../formalization/Wimmelbilder/GlobalAffineRefresh.lean)
checks this finite-sum identity for a supplied tuple map, including
arbitrary weighted observables and restrictions. Gaussian construction
of the map remains an ordinary argument. Forced coordinates introduce
no free-variable multiplicity.

Substitute the same map into every active factor and remove the pivots
from the live coordinate set. An affine term restricts to one affine
term or zero, so this operation never branches the supplied list.
Further XOR cancellation and parallel-coset merging can shorten it.
An inconsistent affine factor gives zero; a row-free singleton is
scalar one and is consumed without a rank claim. The scalar compiler
now performs this operation, including when a partial join first becomes
one nonconstant affine term. A resource exit before completion supplies
no count.

These equations constrain the current parity message. They need not
hold on all original assignments before private summation. For example,
$$
                  \sum_{z\in\mathbb F_2}[xz=0]=[x=1].
$$
The original relation permits $x=0$, with two extensions whose parity
cancels. Thus sharing the new equation across different pin queries
requires an additional observable-preservation invariant.

For $T_s$ live terms updated at nontrivial refresh $s$, dense affine
substitution and normalization cost conservatively
$\widetilde O((V+1)^3\sum_s(T_s+1))$. At most $V$ new pivots can be
removed. Trigger scans, scalar-one removals and all joins remain charged.
For the complete scalar schedule, let $E$ count private sums, $P$
removed refresh pivots, $J$ completed binary joins and $S$ consumed
singleton factors. Then
$$
                 E+P\le V,\qquad J+S\le I.
$$
A private sum replaces one joined factor by one output; it does not
create another factor. A partial join installed before refresh retains
all its unjoined factors and reduces factor count. Hence the number of
strict operations is at most $V+I$, while their term-processing cost
still depends on the acquired representations.

## 68. One boundary message for all required factor moments

Protect the first-factor coordinates during private summation. In the
carry source, their indices precede all state indices. Highest-pivot
Gaussian elimination therefore expresses a removed factor coordinate
only in other factor coordinates. Maintain the resulting affine
reconstruction $\theta(y)$ of the original factor word.
Every remaining factor coordinate is itself an original coordinate,
so $\theta$ is injective.

The required invariant, for every observable $H$ of the original
factor word, is
$$
 \sum_{a,c} f(a,c)H(a)
       =\sum_{y,z}F(y,z)H(\theta(y))
                  \quad\hbox{in }\mathbb F_2.
$$
Global restriction composes $\theta$; summation over a private coordinate
commutes with the observable. Unused factor coordinates remain arguments
of the message, whereas an unused private coordinate contributes zero
parity. After all private coordinates are removed, unique auxiliary
extension of the multiplication source implies that the boundary message
is the indicator of valid first factors, in this chart.

To read its moments termwise, acquire a complete XOR list
$$
                       M(y)=\sum_{t=1}^{T}[A_t y=b_t].
$$
All remaining boundary joins must be performed and charged.
A product of several unjoined lists is a different representation and
does not yet supply this interface.

An affine support of dimension $d>2$ contributes zero to the total,
first and second moments. In an affine chart, each original bit has
degree at most one, and a product of two such bits has degree at most
two. Each monomial therefore omits a free coordinate and cancels in
the full Boolean sum.
[AffineMomentCancellation](../formalization/Wimmelbilder/AffineMomentCancellation.lean)
checks the three-free-coordinate core, including arbitrary remaining
parameters and two independently supplied affine observables.
The passage from affine dimension to a chart is an ordinary Gaussian
argument.

Consequently only terms of dimension at most two need be enumerated
for these moments, using at most four points per term. This deletion
is valid after complete message acquisition: subsequent intersection
with another constraint could reduce a discarded term's dimension.
The shortened list need not preserve the full boundary function.

In a first pass, XOR point multiplicities to obtain total parity $Z$,
and XOR reconstructed factor words to obtain the first-moment vector
$A$. If the class contains one factor, $Z=1$ and $A$ is its word.
If it contains two distinct factors $p,q$, then $Z=0$ and
$A=p+q\ne0$. Choose an index $h$ with $A_h=1$. In a second pass,
XOR only reconstructed words whose $h$th bit is one. This yields
$$
                       B_h=p_h p+q_h q,
$$
which is exactly one factor. Duplicate term points retain their XOR
multiplicities. The empty class has $Z=A=0$; every proposed divisor
is verified by division.

Point enumeration also has a direct vector formula. Write a point,
line or plane in the original factor coordinates with independent
directions $u,w$. Its contributions are
$$
\begin{array}{c|c|c|c}
 \hbox{support}&Z&A&B_h\\
 \{v\}&1&v&v_hv\\
 v+\langle u\rangle&0&u&u_hv+(v_h+u_h)u\\
 v+\langle u,w\rangle&0&0&u_hw+w_hu .
\end{array}
$$
Thus the plane contribution is independent of its offset.
[AffineSmallMoments](../formalization/Wimmelbilder/AffineSmallMoments.lean)
checks the line and plane formulas coordinatewise over $\mathbb F_2$.
The formulas allow the same two passes to work directly with affine
directions instead of enumerating the at most four points.

With canonical affine supports and the reconstruction already supplied,
extracting at most two free directions and transporting their points
costs conservatively $O(Tn^2)$ bit work, up to index factors. Gaussian
acquisition costs $O(Tn^3)$ when each supplied system has $O(n)$ rows;
otherwise its total input row count must also be charged.
This replaces repeated pinned contractions by one boundary acquisition
and two moment passes. The combined protected-boundary compiler and
direct point/line/plane reader are now implemented. Highest-pivot
substitution retains the factor chart; only private coordinates are
summed, and every remaining boundary product is acquired before readout.
[BoundaryObservable](../formalization/Wimmelbilder/BoundaryObservable.lean)
checks that preservation of all observables under an injective supplied
chart is equivalent to pointwise pullback and zero support outside its
image. The Python implementation is checked separately.

There is a separate sufficient certificate for an earlier deletion.
On a term's $d$-dimensional affine chart, let $G$ denote the product of
**all** other current factors and suppose its Boolean degree is certified
to be at most $D$. If $d>D+2$, every required observable $H$ satisfies
$$
                          \sum_z G(z)H(z)=0,
$$
because each monomial of degree at most $D+2$ omits a free coordinate.
The term can then be deleted before the remaining joins. This ordinary
degree argument requires acquisition and verification of the bound for
the complete restricted product, with that work charged. It preserves
the specified moments rather than the all-observable boundary invariant;
the modified message must not be asserted to be the exact factor
indicator. This is a further possible contraction rule, not part of
the implemented scalar compiler.

## 69. A finite progress target for polynomial expected work

For a nonterminal exact state define
$$
              \Phi=|\{\hbox{live coordinates}\}|
                        +|\{\hbox{active factors}\}|.
$$
A completed binary join, eligible private sum, or consumed singleton
strictly decreases this nonnegative potential. Include the final
boundary joins and set $\Phi=0$ at termination. Initially
$\Phi\le V+I$, so at most $V+I$ strict steps are needed.
Changing a presentation without such progress remains charged work.

Fix a polynomial budget for retained and transient representations.
Suppose that, conditional on every reached state and its full history,
a fresh public attempt has mean work at most $B(n)$ and probability
at least $\eta(n)>0$ of completing and installing a strict step within
that budget. Failed attempts retain the previous exact state.
Summing costs over attempt-reach events gives
$$
       \mathbb E[\hbox{contraction work}]
                     \le (V+I)\frac{B(n)}{\eta(n)}.
$$
The reach probability of attempt $t$ is at most
$(1-\eta)^{t-1}$. This proves the bound without independence between
an attempt's cost and its success. Polynomial $V,I,B,1/\eta$, together
with charged source acquisition and final readout, are sufficient.

There is a deterministic version for a fixed operation catalogue.
Let $K$ bound the total live affine terms. List all binary factor joins,
eligible private sums and singleton restrictions: at most
$I(I-1)/2+V+I$ candidates. Each can be tested in polynomial work in
$V,I,K$, using separately allowed $O(K^2)$ term scratch for joins.
If every reachable nonterminal state within the retained budget has
at least one candidate whose completed output also fits that budget,
exhaustive catalogue search installs a strict step and terminates after
at most $V+I$ such steps. Uniform catalogue sampling instead supplies
an inverse-polynomial conditional progress probability.

The candidate can also be a join followed by forced simplification.
Singleton restriction and a private sum whose entire incident product
is already one factor each map an input affine term to at most one
term or zero. Neither increases total piece count. Apply these moves
until none remains; a nonterminal residual state then has no singleton
factor, and every remaining private variable occurs in at least two
factors. Only a join can increase the list volume. Testing one pair
join followed by all such simplifications still costs polynomial work
with $O(K^2)$ term scratch. The sharper premise asks that some pair
returns this volume to at most $K$, or terminates, in every reached
residual state. It allows a temporary increase during the join.

One explicit implementation uses deterministic balanced-tree dictionaries
for canonical affine supports. Their keys have $O(V^2)$ bits, and
normalization of a generated term costs $O(V^3)$ bit work.
Each merge parent consumes a term-count decrease. With copying,
candidate rejection and at most $V+I$ cleanup operations included,
a conservative catalogue bound is
$$
 \widetilde O\!\left(
 (V+I)^2(I^2+V+I)(K+1)^2(V+1)^3
 \right).
$$
For $V,I=O(n^2)$ and $K=n^c$, this is
$\widetilde O(n^{2c+14})$ contraction work, with source acquisition and
preprocessing additionally charged. This is a conditional bound for
the specified catalogue construction, not a bound supplied by the
current capped scalar implementation or its Python counters.

The structural premise is the absence of a reachable state where all
strict moves exceed the retained budget. The existence of one small
path alone does not ensure that arbitrary earlier choices avoid such
a state. Establishing this premise for an appropriate polynomial budget,
or proving a weaker useful-presentation probability, is the next global
theorem target. These reductions specify sufficient conditions; they
do not yet prove them for the arithmetic family.

Whole-factor restarts remain a weaker alternative: a public trial with
mean cost $\mu_N$ and verified-factor probability $s_N>0$ gives expected
work $\mu_N/s_N$. Length-class selection, failed acquisition and
verification are included. This route need not complete every empty
class or guarantee progress from every internal state.

## 70. Public certificates for moment-preserving deletion

The general cancellation fact is now kernel-checked in
[BooleanDegreeCancellation](../formalization/Wimmelbilder/BooleanDegreeCancellation.lean):
a Boolean monomial whose support omits a coordinate has zero sum over
the full cube. The same holds for a finite weighted sum when each
monomial has proper support, even when their omitted coordinates differ.
Relating a supplied algebraic representation to those supports remains
a separate step.

There is a polynomial certificate for the degree bound in Section 68.
Let the current factors be XOR lists of affine indicators, on the
entire live coordinate space of dimension $v$. Choose a consistent
term $A$ from factor $i$, of dimension $d=v-\mathrm{rank}(A)$.
For each term $B$ of every other factor, test consistency of $A\cap B$.
When it is nonempty, put
$$
                 r_{A,B}=\mathrm{rank}(A\cup B)-\mathrm{rank}(A).
$$
On an affine chart of $A$, the indicator of $B$ is a product of
$r_{A,B}$ affine Boolean functions. If all terms of any other factor
miss $A$, the entire contribution is zero. Otherwise,
$$
 D_A=\sum_{j\ne i}\max_{B\text{ in factor }j,\ A\cap B\ne\varnothing}
                      r_{A,B}
$$
bounds the degree of the complete remaining product restricted to $A$.
No cancellation calculation or independence of the factors is assumed.
The inequality $d>D_A+2$ therefore certifies deletion of this contribution
for all required moments.

An additional bound is the rank $s_A$ of the span of all restricted
row normals. The remaining product is a function of $s_A$ linear forms
and hence has Boolean degree at most $s_A$. Replace $D_A$ by
$\min(D_A,s_A)$ when this helps. This rank can be acquired without
expanding a chart: after discarding terms inconsistent with $A$, let
$R$ span their augmented rows, the rows of $A$, and the constant row $1$.
Then
$$
                         s_A=\dim R-\mathrm{rank}(A)-1.
$$
The quotient by the equations of $A$ restricts to its chart; quotienting
by the constant row removes offsets. Consistency of $A$ makes that
constant row independent of its equations.
Gaussian restriction, consistency and
rank computations cost conservatively
$\widetilde O((T+1)(V+1)^3)$ per candidate for $T$ supplied live terms;
testing every candidate naively costs
$\widetilde O((T+1)^2(V+1)^3)$ per scan. Repeated scans, cached ranks and
their invalidation are additionally charged.

After a deletion the invariant is restricted to
$H\in\{1,a_h,a_h a_k\}$. Exact joins, private sums and affine refresh
preserve it, and it suffices for the adaptive choice of the readout
anchor: every possible second-moment row remains correct. The modified
function need not be the exact factor indicator. Deletions can be
certified and installed sequentially against the current expression.
This rule is a further construction; the current protected compiler
retains the stronger all-observable invariant.

If final boundary materialization becomes expensive, one may instead
traverse its product of lists by depth-first affine intersections.
At a leaf all factors are consumed and the small-support moment formula
applies. An internal node may be pruned using the certificate against
all unconsumed factors. Two traversals provide the first moments and
the selected second row, retaining XOR multiplicities of distinct
paths. With $J$ intersection attempts and $Q$ term restrictions inspected
for certificates, work is conservatively
$\widetilde O((J+Q+1)(V+1)^3)$ plus transport and readout.
The stack uses $O(I(V+1)^2)$ bits in addition to supplied lists and
moment accumulators. This reduces materialization storage but leaves
the possible exponential growth of $J,Q$ as an explicit obligation.

## 71. Exact compression beyond parallel affine cosets

There is a further exact operation before any moment-only deletion.
For a consistent affine support $A$, let $E_A$ be the vector space of
affine forms vanishing on it, represented by augmented rows including
the constant column. For two supports $A,B$, their affine hull $H$
has equation space
$$
                             E_H=E_A\cap E_B.
$$
Gaussian elimination acquires this intersection. Suppose
$\dim E_A-\dim E_H\le1$ and $\dim E_B-\dim E_H\le1$.
Choose extra affine forms $u,v$ such that
$A=H\cap[u=0]$ and $B=H\cap[v=0]$, using the zero form when no
extra equation is needed. Then
$$
              [A]+[B]=[H]\bigl([u=0]+[v=0]\bigr)
                       =[H][u+v=1]\quad\hbox{in }\mathbb F_2.
$$
[AffineXorCompression](../formalization/Wimmelbilder/AffineXorCompression.lean)
checks this Boolean identity with arbitrary common weights and supplied
pullbacks. Acquisition of the common equation space and the codimension
certificate is an ordinary Gaussian argument.

This one test includes disjoint parallel cosets, deletion of a
codimension-one subspace from its affine parent, and the symmetric
difference of two equal-dimensional spaces meeting in codimension one.
Identical supports cancel. The normalized result is one affine term or
zero, so a successful operation strictly reduces the term count and
preserves the full function. It does not need the weaker moment
invariant of Section 70.

One deterministic streaming pass tests each incoming term against the
retained terms, reinserting a merged parent until no pair qualifies.
For $T_0\ge1$ input terms there are at most $T_0-1$ nonzero pair reductions,
at most $O(T_0^2)$ candidate tests and a conservative
$\widetilde O(T_0^2(V+1)^3)$ bit bound. This is more candidate work than
a parallel-direction lookup; all tests and parents are charged.
The stronger normalization is now implemented at source conversion,
global restriction, private contraction and final joins, with no claim
that exhausted pair compression finds a minimum affine representation.
Using it inside a contraction requires charging this additional work,
rather than reusing a previous bound for a different normalization rule.

Under the distinct-semiprime promise, a nonempty unequal-length
first-factor class is a point, and a balanced class is the affine line
$$
                    \{p+t(p+q):t\in\mathbb F_2\}.
$$
An injective affine factor chart preserves this point/line description.
Thus one affine term suffices for the final exact boundary in principle.
This endpoint bound does not supply its public equations or bound the
intermediate products needed to acquire them. The new compression rule
is one concrete way to seek those equations during contraction.

## 72. Complete two-term tests and projected dependency certificates

The criterion of Section 71 is necessary as well as sufficient for two
nonempty affine supports to have an affine or empty XOR. Identical
supports give the empty case. If distinct $A,B$ are disjoint and
$C=A\cup B$ is affine, its cardinality is a sum of two powers of two.
This forces $A,B$ to have equal dimension and codimension one in $C$.
If $B$ is properly contained in $A$, an affine complement requires
$2^{\dim A}-2^{\dim B}$ to be a power of two, forcing codimension one.

In the remaining case $J=A\cap B$ is nonempty and proper in both.
If $C=A\mathbin{\triangle}B$ is affine, then
$A\cap C=A\setminus B$ and $B\cap C=B\setminus A$ are nonempty affine
intersections. Their sizes are powers of two, so
$\dim A=\dim B=\dim J+1$. The common hull has dimension $\dim J+2$.
This proves necessity. The cardinality of $C$ alone would not suffice;
its intersections with $A$ and $B$ are used.

Acquisition uses ordinary Gaussian elimination on augmented row vectors.
Tag each left input row by itself and each right row by zero, and
apply every elimination XOR to its tag. A zero-reduced row supplies
a dependency whose tag is its left contribution. Those tags span
$E_A\cap E_B$. The projected-kernel image identity is checked in
[RowSpaceIntersectionCertificate](../formalization/Wimmelbilder/RowSpaceIntersectionCertificate.lean)
for supplied additive maps. The Gaussian dependency algorithm remains
an ordinary linear-algebra argument.

The constant row $1$ must be allowed during this vector-space
elimination. The union of two consistent equation spaces can contain
it. Only a final affine system interprets $1=0$ as inconsistency.
For equation ranks $r,s$ and union rank $u$, the common rank is
$r+s-u$, so the exact eligibility condition is
$$
                           u\le\min(r,s)+1.
$$
The implementation rejects as soon as a partial union rank exceeds
that bound; later rows cannot decrease it. It also rejects rank
differences greater than one before elimination.

Complete pair recognition is not complete list minimization. The six
points $0,\ldots,5$ in $\mathbb F_2^3$ are a plane plus a line, but
also the union of the three disjoint nonparallel lines
$\{0,4\},\{1,3\},\{2,5\}$. The latter list has no reducible pair.
Hence different exhausted merge orders may still have different sizes.

## 73. Exact partner signatures at bounded equation rank

A rank-$r$ equation space has an exact partner index: its own space
and all its hyperplanes, each accompanied by one extra equation.
There are exactly $2^r$ keys over $\mathbb F_2$, including self.
Two supports sharing a key both extend it by at most one dimension,
so the key and stored extras directly supply the XOR parent.
Conversely, every eligible pair shares its common equation space
as a key. Thus the full index has no false matches or missed partners.

Key acquisition has a canonical formula. Let $r_1,\ldots,r_r$ be
RREF rows in decreasing pivot order. For each nonzero functional
$\lambda$ on their coefficient space, choose $k$ with the smallest
pivot among $\lambda_k=1$. Its kernel hyperplane has canonical rows
$$
                       r_i+\lambda_i r_k,\qquad i\ne k,
$$
and extra equation $r_k$. Altered rows retain larger pivots than
$r_k$; all remaining pivot columns are unchanged. The spanning
identity, including its coordinatewise vector version, is checked in
[HyperplaneSignature](../formalization/Wimmelbilder/HyperplaneSignature.lean).
Canonical acquisition and index construction are ordinary arguments.

Each key costs $O(rV)$ bit work. On a hit, reduce just the one new
parent equation against the already canonical key and clear its new
pivot backward. A parent's equation rank never exceeds the larger
input rank. Therefore, from canonical inputs of ranks at most $r_0$,
a deterministic comparison-dictionary implementation has bound
$$
                 \widetilde O((T_0+1)2^{r_0}(V+1)^2)
$$
for a complete greedy pass, with a conservative storage bound of the
same order. Key construction, incidence deletion and reindexing are
included; initial canonicalization is additional.
The logarithmic factors include the generated index size. Explicitly,
with $S=(T_0+1)2^{r_0}$, $B=(r_0+1)(V+1)$ and
$L=1+\lceil\log_2(S(B+1))\rceil$, safe bounds are
$O(S(B+L)L)$ work and $O(S(B+L))$ stored bits.
For $r_0=O(\log V)$ this is polynomial in the supplied $T_0,V$ and avoids the quadratic
candidate-pair dependence on $T_0$. A bounded-rank signature index is
now implemented, retaining the complete Gaussian test for pairs involving
higher ranks. Single-row insertion constructs a hit's parent directly.
For $P$ fallback tests, the corresponding comparison-dictionary bound is
$\widetilde O((T_0+1)2^{r_0}(V+1)^2+(T_0+P+1)(V+1)^3)$,
including generic higher-rank parallel-parent normalization.
The Python implementation records key-work and storage proxies; its hash
tables are not themselves a worst-case comparison-dictionary guarantee.
The exact kernel-image and independence statements are checked in
[HyperplaneSignatureCoverage](../formalization/Wimmelbilder/HyperplaneSignatureCoverage.lean).

There is a dual key family consisting of a space and every
one-dimensional extension inside a supplied common ambient space $W$.
If $\dim W=\rho$ and the current rank is $r$, it has $2^{\rho-r}$ keys.
Include the constant row in $W$, so every XOR parent stays inside it.
For a join, $W$ can be acquired from the two supplied factor lists
before generating term products. Every eligible pair shares its union
as a dual key. The cost must use the largest intermediate relative
corank: merging can lower equation rank.

These indexes give complementary bounded-rank and bounded-corank
regimes. They do not give a polynomial key count in unrestricted
middle ranks. Mixing partial indexes requires an explicit coverage
argument or a charged fallback. Nor does a fast partner index alone
bound how many terms the arithmetic contraction acquires.

## 74. Extracting common equations without a pair merge

For an acquired affine XOR factor $f=\sum_{i=1}^T[A_i]$, let $E_i$ be
the augmented equation space of the nonempty support $A_i$. The common
core $R=\bigcap_i E_i$ gives the exact identity
$$
                              f=[Z(R)]f.
$$
It follows termwise, so it does not require a successful pair merge.
Successive row-space intersections acquire $R$ in
$O(T(V+1)^3)$ bit work, conservatively. A nonzero common core can be
imposed on the entire current product, using one solved substitution
for every factor and every tracked observable. Each support restricts
to at most one support, with no product generation or multiplicity
factor. If $h=\dim R$, the live dimension decreases by $h$, and each
term of this factor loses exactly $h$ equations under the solved chart.

The supplied-support factorization, including arbitrary other factors
and observables, is checked in
[CommonSupportExtraction](../formalization/Wimmelbilder/CommonSupportExtraction.lean).
Acquiring the common row space and integrating this stronger refresh
into the arithmetic compiler remain separate operations. At most $V$
successful dimension-reducing passes occur, but all unsuccessful scans
and other compiler steps must also be charged.

The common core finds equations satisfied by every represented support.
Parity cancellation may make the support of the sum smaller. The next
construction acquires the latter's affine hull probabilistically.

## 75. Rank spread and randomized acquisition of the XOR support hull

Assume $T\ge1$ and write
$$
 r_- =\min_i\dim E_i,\qquad r_+=\max_i\dim E_i,
 \qquad \Delta=r_+-r_-.
$$
Choose a term uniformly and a point $X$ uniformly from its support.
Its point law is exactly
$$
                 \Pr(X=x)=\frac1T\sum_{i:x\in A_i}2^{\dim E_i-V}.
$$
Every point of $\mathrm{supp}(f)$ lies in at least one summand, so
this mass is at least $1/(T2^{V-r_-})$ there.

A nonzero multilinear Boolean polynomial of degree at most $d\le V$
has at least $2^{V-d}$ nonzero values. For an elementary induction,
write $g=g_0+x_Vg_1$. If $g_1=0$, the weight doubles from one fewer
variable. Otherwise, each nonzero value of $g_1$ contributes one
nonzero value among $g_0$ and $g_0+g_1$; its degree is at most $d-1$.
The degree-zero case is constant one. Each rank-$r$ affine indicator
has degree at most $r$, so nonzero $f$ obeys
$$
                         \Pr(f(X)=1)\ge\frac1{T2^\Delta}.
$$

Let $H$ be an affine hull of already sampled support points. If
$\mathrm{supp}(f)\not\subseteq H$, an affine form $\ell$ vanishes on
$H$ but not on all of the support. Then $f\ell$ is nonzero, of degree
at most $\min(V,r_++1)$, and is supported outside $H$. Hence
$$
               \Pr(f(X)=1,\ X\notin H)\ge\frac1{2T2^\Delta}.
$$
Empty $H$ satisfies the stronger preceding bound. These estimates hold
conditionally on the old history when each subsequent sample is fresh.

For $0<\delta<1$, set
$$
 M=\left\lceil 2T2^\Delta\log\frac{V+2}{\delta}\right\rceil.
$$
Start with the empty hull; enlarge it on each sampled support point
outside it. Stop after $M$ consecutive failures, resetting the counter
after each enlargement, or when the hull is the whole space. There
are at most $V+1$ enlargements. A union bound over at most $V+2$ stages
shows that the returned hull equals $\mathrm{aff}(\mathrm{supp}(f))$
with probability at least $1-\delta$, in at most $(V+2)M$ draws. A zero
function returns the empty hull exactly.

Canonical rows permit uniform support sampling, evaluation of the full
sum and hull maintenance with polynomial work per draw. Including the
expected cost of uniform index sampling from random bits, a conservative
bound is
$$
 \widetilde O\!\left(T(T+1)2^\Delta(V+1)^3
                       \log\frac{V+2}{\delta}\right).
$$
Thus logarithmic rank spread gives polynomial expected work in the
supplied $T,V$, even for large absolute ranks. This is an ordinary proof;
the sampling procedure and minimum-weight argument are not yet Lean
formalizations or integrated compiler operations.

Sampled equations carry the stated probability qualification. To use
them during a factor trial, assign summable conditional error budgets,
use fresh samples, and verify each returned divisor. Correct hull events
preserve the exact contraction; an incorrect event may cause a failed
trial. The total acquired term volume, rank spread and trial success on
each arithmetic input still require bounds. A product of affine lists
must not be treated as an already acquired short XOR sum.

## 76. Tensor amalgamation and normalized support volume

There is a single parameter controlling both term count and rank spread.
For a nonempty acquired list of ranks $r_i$ on $V$ live bits, set
$$
 R=\max_i r_i,\qquad
 S=\sum_i |A_i|,\qquad
 \Phi=\sum_i2^{R-r_i}=2^{R-V}S.
$$
For the empty list define $\Phi=0$. Since every summand in $\Phi$ is
at least one, and a minimum-rank term contributes $2^\Delta$,
$$
                          T\le\Phi,\qquad 2^\Delta\le\Phi.
$$
Polynomial $\Phi$ therefore controls both parameters. Unlike spread
alone, it is monotone under the exact pair reductions already available.
Replacing two supports by their affine XOR cannot increase the summed
support cardinality $S$; the parent's rank cannot exceed the larger
input rank, so the new maximum $R$ also cannot increase. Hence the
complete list's $\Phi$ cannot increase. This includes parallel merges,
which can increase spread by lowering only some term ranks.

For a private block of $d$ bits, write $t$ for the rank of a term's
projected equation space on the retained interface. Every nonempty
fiber has $2^{d-r+t}$ extensions. Parity keeps precisely the terms
with $r-t=d$, whose outgoing rank is $r-d$. All surviving terms lose
the same rank, while other terms disappear. Consequently raw private
parity projection, duplicate cancellation and subsequent affine XOR
compression all make $\Phi$ nonincreasing. Installing arbitrary new
equations is a join and is governed by the separate bound below.

Take blocks with disjoint private coordinates and shared coordinates
$s$. Let $E_i,F_j$ be their equation spaces, embedded in the joint
coordinate space. For consistent pairs,
$$
 r_{ij}=r_i+q_j-h_{ij},\qquad h_{ij}=\dim(E_i\cap F_j).
$$
Every common equation uses only $s$ and the constant coordinate, so
$h_{ij}$ is the intersection rank of the two interface traces. Let
$\omega=\max h_{ij}-\min h_{ij}$ over consistent pairs. The acquired
raw join obeys
$$
                         \Phi_{\mathrm{join}}\le
                               2^\omega\Phi_A\Phi_B.
$$
Indeed, if $R_C$ is its maximum rank and $h_-=\min h_{ij}$, then
$R_C\le R_A+R_B-h_-$. Each summand in its profile is at most
$2^\omega 2^{R_A-r_i}2^{R_B-q_j}$; sum over consistent pairs and bound
by the sum over all pairs. No independence assumption is used.
Projection and recompression can only improve this bound.

A public pre-expansion bound uses the interface traces $P_i,Q_j$.
Let $K$ be their common intersection and put
$a=\max_i\dim P_i$, $b=\max_j\dim Q_j$, $k=\dim K$. Then
$$
                         \omega\le\min(a,b)-k.
$$
The traces and their common core are acquired by Gaussian elimination
in $O((T_A+T_B)(V+1)^3)$ bit work conservatively. Thus the interface
correction can be bounded without first expanding every pair.

[AffineProfilePotential](../formalization/Wimmelbilder/AffineProfilePotential.lean)
checks the term-count bound, uniform rank-drop invariance,
surviving-subset monotonicity and the join inequality from supplied
rank identities and bounds. Their Gaussian/rank-nullity instantiations,
pair-compression monotonicity and the probability laws remain ordinary
proofs.

The sampling law can also use $\Phi$ directly. Choose a term with
probability $|A_i|/S$, then a uniform point of it. Equivalently, sample
uniformly from the tagged union of the supplied supports. The point
law is its covering multiplicity divided by $S$. Minimum weight gives
$$
 \Pr(f(X)=1)\ge\frac1\Phi,\qquad
 \Pr(f(X)=1,\ X\notin H)\ge\frac1{2\Phi}
$$
when the relevant support or outside-hull set is nonempty. In Section 75
replace $T2^\Delta$ by $\Phi$ in the stopping threshold. The resulting
expected-bit-work bound is conservatively
$$
           \widetilde O\!\left((T+1)\Phi(V+1)^3
                                 \log\frac{V+2}{\delta}\right).
$$
The powers of two specifying support sizes have polynomial bit length;
weighted index sampling, chart construction and full-sum evaluation
are included. This does not require enumerating the tagged union.

Tensor amalgamation can improve the multiplicative join bound when an
entire selector family is acquired as one joint affine system in its
retained and selector variables. Gaussian elimination contracts that
family with its exact fiber multiplicity, without listing all selector
values. In parity the result is zero or one affine support, with profile
zero or one. A shared selector is one coordinate throughout; replacing
it by independent copies changes the contraction. Affinity after fixing
each selector separately does not by itself establish this joint-affine
certificate.

One concrete sufficient theorem is now available. Suppose a public
balanced tree consumes the original factors, retaining every variable
still mentioned outside the consumed block. Suppose its source profiles
are bounded, and its actual charged reductions satisfy
$$
                     \Phi_{\mathrm{out}}\le
                              C(\Phi_A+\Phi_B)
$$
at every internal node, with an input-independent constant $C\ge1$.
At height $H$, every acquired profile is at most $C^H$ times the sum of
leaf profiles. For $H=O(\log I)$ and $I$ source factors this is polynomial
in $I$. Each raw join then has polynomially many term pairs, and the
established affine normalization and private projection operations give
polynomial total work, including source acquisition. The recurrence
must hold for a public construction, not just an unknown minimum
representation. Proving it, a comparable amortized bound, or a suitable
fixed-input probabilistic progress bound on the carry system is the
next structural target.

A conditional mean recurrence also suffices with explicit truncation.
Suppose the exact public node procedure has polynomial work on bounded
incoming lists and satisfies
$$
 \mathbb E[\Phi_{\mathrm{out}}\mid\text{incoming state}]
                  \le C(\Phi_A+\Phi_B).
$$
Let $U$ be the resulting polynomial upper bound on each node's expected
profile, and let $m$ be the number of nodes in the complete attempted
construction. In the ideal untruncated execution, a union of Markov
bounds gives
$$
             \Pr(\text{some node has }\Phi>2mU)\le\frac12.
$$
No independence of node profiles is required. Set $B=\lceil2mU\rceil$
and stop a trial when a completed node exceeds $B$. Children below the
cap supply at most $B^2$ raw join terms, so the explicit affine node
procedure can finish or reject with polynomial work even if its output
profile is large. Couple this capped procedure to the ideal execution.
It completes the same exact contraction with probability at least
one half. If completion supplies the required factor readout, fresh
restarts have polynomial expected total work. With multiple public length
classes, include all their nodes in $m$. This argument requires the
stated per-node acquisition/work bound; a mean bound on profiles alone
does not justify an unbounded search for a favorable representation.

## 77. Public balanced contraction and exact variable ownership

A concrete implementation now acquires the tree in Section 76. It first
performs the existing global affine preprocessing and transports each
source witness. The resulting coordinate chart is fixed throughout the
tree. Original factor bits retain their affine reconstructions; live
factor coordinates remain protected. Residual source factors are ordered
by their chosen original source index, and contiguous intervals split at
their midpoint.

Incidence is acquired from the full scopes of the normalized affine
pieces, including variables whose witness dependence cancels in the
represented polynomial. For each private variable, its first and last
leaf occurrences determine their lowest common ancestor. Assign that
variable to this node. Every occurrence lies in its interval, and no
child contains them all, so the variable is summed exactly once after
all its incident factors have been consumed. Variables absent from all
leaf scopes are still in the domain ledger: absent private bits belong
to the root, whereas absent protected bits remain in the boundary.
An empty source list represents the identity on that supplied domain.

Each internal node multiplies its child messages, then sums its assigned
private bits and applies exact affine XOR compression. The finite-sum
identity is valid because all outside factors are independent of those
private coordinates. An identically zero subtree makes the whole product
zero and permits an early return. A resource stop supplies no completed
boundary. The root's exact factor-boundary message supports the existing
shared moment readout. Node profiles, term counts, interface ranks and
both successful and incomplete work are charged; no small-profile premise
is assumed by the implementation.

For the raw witnessed carry source there is also an explicit incidence
formula. Number its scalar constraints by $j\alpha+i$, followed by the
three fixed pins. A factor bit $a_t$ first occurs at $\max(0,t-1)$;
its last carry occurrence is $(\beta-1)\alpha+t$, extended by its fixed
pin when applicable. A state bit $C_{j,t}$ first occurs at
$(j-1)\alpha+t$. Its last current-word occurrence is $j\alpha+t$ for
$t>0$, and $j\alpha+\alpha-1$ for $t=0$ because the selector is shared
throughout the word. The final low state bit also occurs in the leading
multiplier pin. These formulas permit polynomial-cost raw scheduling
without materializing all source equations. They describe the raw
witness representation; preprocessing and normalization can change its
incidences, so the implemented normalized tree acquires them afresh.

[BalancedProfileTree](../formalization/Wimmelbilder/BalancedProfileTree.lean)
checks the supplied additive recurrence on an arbitrary annotated binary
tree, its bound on every subtree, and its uniform leaf/height consequence.
The annotation may be a term count or a profile. The arithmetic recurrence
and variable-ownership acquisition are separate ordinary arguments.

## 78. Compact carry-prefix families beyond the profile bound

The profile is a sufficient size-and-sampling certificate, not a
necessary condition for efficient representation. A concrete carry
marginal separates these notions.

For a word of width $m\ge3$, let $k=m-2$ and $Q=2^k$. Write an odd
leading-one multiplicand as $a=2Q+2u+1$. In the fixed-digit carry branch
$\nu=1$, $\sigma=1$, restrict $D<2Q$. Nonnegative $C$ in
$$
                           2D+1=C+a
$$
forces $D\ge Q$. Write $D=Q+v$, where $0\le u,v<Q$. The relation becomes
$$
                      v\ge u,\qquad C=2(v-u).
$$
The private accumulator is unique and satisfies $0\le C<2Q<a$.
This exact equivalence, uniqueness and range are checked in
[CarryPrefixComparator](../formalization/Wimmelbilder/CarryPrefixComparator.lean).
Summing $C$ therefore gives the comparator indicator $[v\ge u]$.
This is an exact local marginal. In a full carry chain, $C$ may also
occur in a preceding constraint; that coupling must be consumed before
this marginal can replace the block.

The comparator has a disjoint affine prefix partition. One term fixes
the first differing position to $u_j=0,v_j=1$ and requires equality at
all more significant positions; the last term is full equality. There
are $k+1$ pieces. Their ranks are $2,3,\ldots,k+1$, together with $k$
for equality. Hence this explicit list has $\Phi=2^k+1$.

That exponential profile is unavoidable for every affine XOR list
representing this function. Its support has
$2^{k-1}(2^k+1)$ points, and its Boolean degree is $k+1$. The first-
difference expansion proves the degree upper bound. For the lower bound,
the least-significant differing-bit term contributes a degree-$k+1$
monomial involving both low bits which no other term contains. Any affine
XOR list must therefore have maximum rank at least $k+1$ and total support
mass at least the function's support size. The identity
$\Phi=2^{R-2k}S$ gives
$$
                        \Phi\ge2^k+1.
$$
Nevertheless the comparator has a constant-width tensor description.
Scanning the bit pairs from most significant to least significant needs
only the states less, equal and greater. Each retained operand word
has exactly one internal state path. The $O(k)$ local tensors therefore
encode the complete function without expanding its shared prefixes.
The arbitrary-length positive prefix expansion, disjointness, parity
cast and three-state fold identity are checked in
[ComparatorPrefix](../formalization/Wimmelbilder/ComparatorPrefix.lean).
Retained operand bits remain shared with the rest of the network.

Uniform sampling from this disjoint support is also polynomial. Suffix
counts or prefix-piece weights permit exact unranking in $O(k^2)$ bit
work conservatively. There is no cancellation rejection. Moreover, for
any affine form $\ell$ which is nonzero somewhere on the support,
$$
 \Pr(\ell(u,v)=1\mid v\ge u)\ge
          \frac{2^k+2}{4(2^k+1)}\ge\frac14.
$$
The first bound is attained by a suitable top-bit form. For a proof,
partition by the top bit pair into the greater cube and the two diagonal
smaller comparators. If $\ell$ is constant on the greater cube, that
cube or a full diagonal cell supplies the bound. Otherwise it takes
value one on half the cube, and induction supplies contributions from
both diagonal cells. The one-bit case starts the induction. An affine
form separating an incomplete sampled hull from another support point
then gives the same constant hull-escape bound.

The free-low-bit family
$[v>u]+[v=u,t=1]$ similarly has $k+1$ disjoint prefix pieces, minimum
profile $2^k$ and hull-escape probability at least one quarter. Thus
small acquired prefix structure can provide efficient exact contraction
and sampling even when minimum affine profile is exponential. Which
such structures survive the actual shared carry joins is a separate
closure question.

## 79. Expected representation size and charged restart work

Expected complexity concerns the public seed law at each fixed input.
For a complete attempt with cost $C_N(s)$ and seed probability $\pi(s)$,
$$
                         \mu_N=\sum_s\pi(s)C_N(s).
$$
A large conditional cost can contribute little if its branch probability
is correspondingly small. For a branch event $E$, its exact contribution
is $\Pr(E)\mathbb E[C_N\mid E]$. This is compatible with adaptive
procedures; their conditional laws and all acquisition work must remain
specified. A deterministic high profile does not itself imply high work,
as Section 78 demonstrates.

The sufficient recurrence in Section 76 can therefore use acquired term
count directly. Suppose an exact public node algorithm has polynomial
work in its supplied child-list sizes and $V$, and satisfies
$$
 \mathbb E[T_{\mathrm{out}}\mid\text{full old history}]
                         \le C(T_A+T_B)
$$
with bounded leaf sizes, constant $C$ and a logarithmic-height tree.
Then every node has a polynomial expectation bound $U$. For a forest of
at most $m$ nodes, stop a trial after a completed node whose count exceeds
$B=\lceil2mU\rceil$. A union of Markov bounds in the ideal execution
shows that all counts stay within $B$ with probability at least one half.
Until a stop, children have at most $B$ terms, so the charged explicit
join and normalization have polynomial work. This avoids assuming
independence between node sizes or an unjustified bound on their higher
moments. Include all public length classes in the forest.

When exact completion supplies a verified factor, independent fresh
attempts have polynomial expected total work, using the established
$\mu_N/s_N$ restart identity. The conditional mean-size recurrence still
needs proof for a chosen public randomized construction. Deterministic
orders and completed-node statistics from capped runs are not estimates
of its unobserved seed law or tail. An alternative representation may
use a different size annotation, provided its actual acquisition and
node-work bounds are supplied. This keeps the objective polynomial
expected work without requiring small $\Phi$ in every representation.

The time of conditioning matters. If a merge is deterministic once its
children are acquired, conditioning on those children leaves no averaging
of that merge. For randomness in a preceding cut and its recursive child
contractions, an appropriate target instead conditions before the cut:
$$
 \mathbb E[T_S\mid\mathcal H_S]
       \le C\,\mathbb E[T_L+T_R\mid\mathcal H_S].
$$
It requires uniform recursive bounds at every reached subproblem state
and the same charged-work assumptions. Child leaf counts add to the
parent count, so a bounded-height induction can then control expectations.
An exact random-cut crossing law gives expected incidence sharing; it
does not by itself establish this representation-size inequality. The
integer cut bounds, exact crossing cardinalities and finite weighted
double-count identity are checked in
[RandomBalancedCut](../formalization/Wimmelbilder/RandomBalancedCut.lean);
the adaptive probability and acquisition arguments remain ordinary.

A concrete public cut law preserves the fixed source order. For an
interval of length $q\ge2$, choose uniformly among integer cut positions
from $\lceil q/3\rceil$ through $\lfloor2q/3\rfloor$, relative to its
start. Both children have length at most $\lfloor2q/3\rfloor$, so the
height is logarithmic. Freeze the acquired leaf incidences before drawing
cuts. If $f,\ell$ are a variable's first and last occurrences inside
this interval, its exact conditional crossing probability is
$$
       \frac{|\{c\in\mathcal C:f<c\le\ell\}|}{|\mathcal C|}.
$$
A variable with no local occurrence contributes zero; clipping global
endpoints is not a substitute for finding local occurrences. Summing
these probabilities gives expected incidence sharing without independence.
Actual child-message scopes can shrink after cancellation. The formula
therefore provides a geometric input to a future size analysis, not the
conditional mean-size theorem itself.



There is also a useful sufficient mean-width criterion for a richer
representation. Suppose a complete public construction has polynomially
many nodes. Let $R_{\max}$ be the maximum number of simultaneous binary
state indices in its ideal execution. Assume a node's proposed state
count is detected before expanding its table, and capped acquisition
cost is polynomial in $n$ and $2^B$ when every allowed state count is at
most $B$. If, for each fixed input,
$$
                  \mathbb E[R_{\max}]\le c\log_2 n,
$$
then a cap at $B=\lceil2c\log_2 n\rceil$ is exceeded with probability
at most one half by Markov's inequality. The capped attempt therefore
has polynomial work and at least one-half exact-completion probability.
When completion includes the full factor network and its verified
readout, fresh restarts have polynomial expected work. This argument
requires a bound on the maximum over the execution; separate means at
individual nodes do not supply it automatically. Nor does it assert
that the uncapped expectation of $2^{R_{\max}}$ is polynomial. Detecting
the width before expensive expansion is part of the acquisition premise.

## 80. Comparator-chain closure by a two-state tensor

Word-length cost bounds in Sections 80–81 assume $k\ge1$. The width-zero
case has a single word and constant descriptor work per supplied node;
replacing $k$ by $k+1$ includes it uniformly.

The prefix family of Section 78 has an exact closure under repeated
word contraction. Work over F2, put $Q=2^k$, and define matrices on
$0,\ldots,Q-1$ by
$$
 H_a(u,w)=[u\le w][(w-u)\mathbin{\&}a=0],\qquad 0\le a<Q.
$$
The bitwise mask is evaluated only when $w\ge u$. Then
$$
                  H_aH_b=H_{(a+b+1)\bmod Q},\qquad H_{Q-1}=I.
$$
Here matrix multiplication sums the shared internal word. Its full
exponential domain need not be enumerated.

For a proof, let $S$ be the forward shift, so $S^Q=0$, and let
$G=I+S+\cdots+S^{Q-1}$. Thus $G(u,w)=[u\le w]$ and
$G=(I+S)^{-1}$. Repeated squaring in characteristic two gives
$(I+S)^Q=I$, hence $G^Q=I$. The bits of $Q-1-a$ complement those of $a$,
so
$$
 G^{a+1}=(I+S)^{Q-1-a}=\prod_{i:a_i=0}(I+S^{2^i}).
$$
The exponents contributed by distinct subsets are distinct. The
coefficient of $S^d$ is therefore one exactly when $d\mathbin{\&}a=0$.
This proves $G^{a+1}=H_a$, and exponent addition proves closure.
Equivalently, $\ell$ consecutive comparator constraints have boundary
$H_{(\ell-1)\bmod Q}$; their integer count at $u\le w$ is
$\binom{w-u+\ell-1}{\ell-1}$ before reduction modulo two.

The descriptor has a direct two-state tensor realization. Scan bits
from least significant to most significant with borrow states
$b_0=b_k=0$. The local relation is
$$
             w_i+2b_{i+1}=u_i+b_i+d_i,\qquad a_i d_i=0,
$$
where all local variables are bits. For fixed $u_i,w_i,b_i$, the pair
$(d_i,b_{i+1})$ is unique. Summing internal borrow states gives exactly
$H_a$: the final borrow enforces $u\le w$, and the mask forbids selected
nonzero difference bits. There are $k$ constant-size local tensors.
Adding two labels modulo $2^k$ and acquiring the output descriptor takes
$O(k)$ bit work. A supplied chain of $\ell$ such blocks therefore has
$O(k\ell)$ acquisition and joining work, with its two endpoint words
retained. A supplied binary chain length may instead be reduced modulo
$2^k$; this does not waive acquisition of separately supplied constraints.

This is an exact family closure, with deterministic cost. In applying
it to a carry presentation, every summed internal word must have no
unconsumed incidence outside its block. Recognizing a suitable block
and controlling residual couplings remain separate from the proved
join operation. The matrix closure proof is ordinary mathematics;
it is not asserted to follow from the earlier Lean prefix expansion.


## 81. Parallel closure and a bounded number of internal pins

The same comparator-mask family is closed under parallel composition:
$$
             H_a(u,w)H_b(u,w)=H_{a\,\mathrm{OR}\,b}(u,w).
$$
A nonnegative difference avoids both masks precisely when it avoids
their bitwise union. The order indicator is idempotent. Combined with
Section 80, this gives an induction on every supplied two-terminal
directed series-parallel decomposition: add labels plus one modulo
$2^k$ at a series node, and take their bitwise union at a parallel node.
Child private interiors must be disjoint except for the explicitly
identified terminals. For $I$ supplied edges, label construction has
$O(kI)$ bit work, plus decomposition-index bookkeeping. The complete
retained boundary still has a two-state tensor description. No assumption
about small expanded affine profile is required.

[ComparatorBorrow](../formalization/Wimmelbilder/ComparatorBorrow.lean)
checks the Boolean subtraction step and uniqueness, the supplied-row
borrow telescope, and the coordinate mask-union indicator product over
a semiring. The nilpotent-shift series identity and the resulting
series-parallel decomposition induction remain ordinary proofs.

A bounded number of internal queries also has a controlled representation
for a comparator chain. Consider $\ell$ successive $G=H_0$ kernels,
and unary pins on individual bits of chain words. Remove duplicate pins;
contradictory pins give zero. If $h$ distinct strictly internal word
positions are queried, split there into $r=h+1$ segments. Each segment
of length $d$ has label $(d-1)\bmod2^k$. Give every segment its own
borrow chain. At each bit column sum the $h$ intermediate word bits,
using the same bit in its two incident segment tensors and imposing its
pins locally. The incoming and outgoing borrow vectors have $2^r$
states each. Finite distributivity proves that this column chain is the
exact pinned endpoint function.

To acquire one column, enumerate its four endpoint bit pairs, $2^r$
incoming borrow vectors and $2^{r-1}$ internal-bit assignments. Each
assignment determines its $r$ outgoing borrow and difference bits.
Test their masks and pins and add the resulting entry in F2. Thus
acquisition costs $O(kr4^r)$ Boolean operations and $O(k4^r)$ coefficient
storage, plus polynomial bit work for indices and binary segment lengths.
At most two unary pins give $r\le3$ and bond dimension at most eight.
For fixed endpoints, vector propagation costs $O(k4^r)$ field operations.
If the endpoints are themselves private, their bits may be summed
locally as well. Otherwise their original indices remain retained.

All unqueried internal chain words must have no other outside incidence.
Arbitrary additional factors on those words need their own representation
and cost. This bounded-pin construction is an ordinary proof; the local
Lean borrow identities do not by themselves formalize its full finite-sum
rearrangement or acquisition bound.


## 82. The guarded modular-permutation family of actual carry blocks

The same retained parameter may occur in both children of a compact
join. If a comparator label is a publicly acquired circuit $g(x)$ in a
shared parameter $x$, the identities of Sections 80–81 hold pointwise at
that same $x$. Series and parallel joins construct label circuits using
addition modulo $2^k$ and bitwise union, without independently copying or
summing $x$. This gives polynomial descriptor acquisition for a supplied
parameterized decomposition. It does not perform the final sum over $x$.

Actual carry rows have their own exact family. Let $a$ be positive and
odd, let $\nu\in\{0,1\}$, and impose $0\le C,D<a$. In
$$
                      2D+\nu=C+\sigma a,
$$
parity forces the unique selector $\sigma=(\nu+C)\bmod2$.
The resulting $D=(C+\sigma a-\nu)/2$ is an integer in $[0,a)$.
Conversely, in this range the congruence $2D+\nu\equiv C\pmod a$
forces $2D+\nu-C$ to be either zero or $a$, hence supplies that selector.
Thus the row is the modular permutation
$$
                         D\equiv2^{-1}(C-\nu)\pmod a.
$$
A nonidentity permutation cannot have an upper-triangular matrix in a
fixed finite ordering: all images being at least their arguments would
force all to be equal. The comparator-mask kernels are upper triangular.
Consequently these carry rows generally require a different descriptor;
the comparator closure does not establish their membership.

The guards $C_j<a$ are sound for the full arithmetic source because
$C_0=0$. If $C_j<a$ and the selector is a bit, then
$2C_{j+1}\le C_j+a<2a$, so $C_{j+1}<a$. They cannot be inserted into
an isolated row lacking that preceding implication. After conjoining
the globally implied guards, define
$$
 B_{r,v}(a;C,D)=[0\le C,D<a][2^rD+v\equiv C\pmod a],
 \qquad 0\le v<2^r.
$$
The public digits of $v$ are ordered least significant first. Each
incoming state has exactly one outgoing state and one sequence of
internal states and selectors. In particular
$$
 \sum_{0\le E<a}B_{r,v}(a;C,E)B_{s,w}(a;E,D)
              =B_{r+s,\,v+2^r w}(a;C,D).
$$
The second congruence determines a unique $E$; substituting it in the
first gives the displayed label law. This is a natural-count identity,
so it also holds in parity without cancellation. The underlying integer
relation is $2^rD+v=C+ab$ for a unique $0\le b<2^r$.

A public digit block therefore has a compact exact descriptor, with
$a$ and its endpoint states retained. Direct evaluation at supplied
$a,C$ takes $O(r\alpha)$ elementary bit work for $\alpha$-bit words.
Acquisition of the digit block and labels is polynomial as well. The
private states must have no unconsumed outside incidences; quotient
leading-bit pins and any queried states require explicit retention or
reconstruction.

At the full endpoints, $r=\beta$, $C=0$,
$D=\lfloor N/2^\beta\rfloor$ and $v=N\bmod2^\beta$, the relation
is $N=ab$. Outgoing range gives $b<2^\beta$; the leading quotient bit,
first-factor length and proper-factor conditions must also be imposed.
The required count or moments still sum over the unknown allowed $a$.
Thus the next useful extension is a tractable acquisition-and-summation
rule for these transitions with their range and prefix masks. Compact
pointwise transition evaluation alone does not supply that rule. The
modular-permutation and guard proofs here are ordinary mathematics.

## 83. Masked permutation composition and exact interval counts

Masks can be retained through a block contraction without duplicating
the shared multiplicand. For a map $f:X\to Y$ and a weight $w:X\to R$
over a semiring, put $K_{f,w}(x,y)=w(x)[y=f(x)]$. For finite $Y$,
$$
 \sum_y K_{f,w}(x,y)K_{g,z}(y,u)
          =w(x)z(f(x))[u=g(f(x))].
$$
There is one possible intermediate state; its mask is evaluated at that
state. Parallel composition retains the additional condition
$[f(x)=g(x)]$. These identities also hold pointwise in a common retained
parameter. They are checked in
[GuardedPermutationMasks](../formalization/Wimmelbilder/GuardedPermutationMasks.lean).
The module proves the affine-unit specialization
$F_{q,v}(C)=q^{-1}(C-v)$ and its ordered composition
$F_{r,w}\circ F_{q,v}=F_{qr,v+qw}$ over a commutative ring with supplied
units. Constructing the unit two modulo an odd multiplicand and choosing
natural representatives remain ordinary arithmetic steps.

For a supplied modulus $a$, some masks have an exact polynomial count.
For $0\le U\le V\le a$ and any integer $z$,
$$
 [U\le z\bmod a<V]
 =\left\lfloor\frac{z+a-U}{a}\right\rfloor
  -\left\lfloor\frac{z+a-V}{a}\right\rfloor.
$$
Consequently an affine modular map restricted to two intervals is
counted by two floor sums. Define
$F(n,m,A,B)=\sum_{0\le i<n}\lfloor(Ai+B)/m\rfloor$ for $m>0$.
Then
$$
 \#\{x\in[L,R):(Ax+B)\bmod a\in[U,V)\}
 =F(R-L,a,A,AL+B+a-U)-F(R-L,a,A,AL+B+a-V).
$$
Arithmetic progressions are included by substituting their affine index.
Repeated residues retain their multiplicity.

Euclidean division removes the integer parts of $A/m$ and $B/m$,
contributing $q_A n(n-1)/2+q_B n$. In the remaining range
$0\le A,B<m$, write $An+B=qm+t$, $0\le t<m$. If $q=0$ the sum is
zero. Otherwise $A>0$, and counting integer levels gives
$F(n,m,A,B)=F(q,A,m,t)$. The positive modulus decreases according to
the Euclidean algorithm. There are $O(\log m)$ such steps; cubic bit
work in the total binary input length is a conservative classical bound.
This floor-sum algorithm and its cost are ordinary proofs.

For the carry block, set the multiplier to $2^r\bmod a$ and the offset
to $v\bmod a$, using $D$ as the summed variable. Any two interval masks
at arbitrary row positions reduce to their intervening block, because
its states extend uniquely backward and forward. Two masks at the same
position intersect directly. This yields exact counting with at most
two masked positions and free initial state, including a separately
charged acquisition of the intervening label. It does not assert the
same complexity after arbitrarily many mask positions or after summing
the variable modulus $a$.

## 84. Unknown-multiplicand pools and rounded-quadratic unranking

There is nevertheless a genuine parameter sum with fixed modulus.
Let $M=2^r$, $0\le v<M$, and consider $MD+v=C+ab$ with
$0\le C,D<a$ and $a$ positive odd. For $0\le L\le U\le M$, define
$$
 e_a(j)=\left\lceil\frac{aj-v}{M}\right\rceil
       =\left\lfloor\frac{aj+M-1-v}{M}\right\rfloor.
$$
The selector restriction $L\le b<U$ is exactly
$e_a(L)\le D<e_a(U)$. Since $e_a(0)=0$, $e_a(M)=a$ and $e_a$ is
monotone, the exact trajectory count is $e_a(U)-e_a(L)$ without clipping.
The quotient equivalence, interval equality and finite cardinality are
checked in
[SelectorPrefixIntervals](../formalization/Wimmelbilder/SelectorPrefixIntervals.lean).

For an unknown multiplicand progression $a_i=A+di$, $0\le i<s$, with
positive odd $A$ and positive even $d$, the full pool count is
$$
 P(s)=F(s,M,dU,AU+M-1-v)-F(s,M,dL,AL+M-1-v).
$$
This takes polynomial bit work even when $s$ and the state count are
exponential in their representation lengths. The incoming state is
summed freely; the initial-zero condition is not part of this count.
With $B$ bounding the numerical width $r$ and all other input bit lengths,
$O(B^3)$ is a conservative counting bound. Here width $r$, or the
$r+1$-bit representation of $2^r$, is charged explicitly.

Ordering by multiplicand and then outgoing state gives an exact unranker.
Find $j$ with $P(j)\le R<P(j+1)$, and set
$D=e_{a_j}(L)+R-P(j)$. Quotient and remainder of $MD+v$ by $a_j$
recover $b,C$. Binary search over all $s$ indices gives an $O(B^4)$ bound.
Uniform ranks therefore give uniform legal trajectories; ideal bit
rejection draws a rank in fewer than two proposals in expectation.
No cheap conditioning on $C=0$ is inferred from this fact.

For broad selector windows there is a sharper acquired search bound.
Assume $w=U-L>0$, $s\ge1$, and put
$$
 S(j)=Aj+\frac{dj(j-1)}2,\qquad Q(j)=\frac{wS(j)}M.
$$
Each difference of floors differs from $a_iw/M$ by less than one.
Thus $P(0)=Q(0)=0$ and $|P(j)-Q(j)|<j$ for $j\ge1$. Let $j_0$ be
the largest $j\le s$ with $Q(j)\le R$, and define
$$
                         H=\left\lceil\frac{sM}{wA}\right\rceil.
$$
The true unrank index lies between $j_0-H$ and $j_0+H$, clipped to
$[0,s-1]$. Indeed every increment of $Q$ is at least $wA/M$. Below
that interval, $P(j+1)\le R$; above it, $P(j)>R$. Both contradict the
rank inequalities. The endpoint $j_0=s$ only needs the lower exclusion.
An integer square root acquires $j_0$ from its quadratic inequality.
The exact search therefore needs
$O(1+\log\min\{s,2H+1\})$ count queries, with root and index work charged.
If $w/M$ is bounded below and $s=O(A)$, then $H=O(1)$ and unranking
has a conservative $O(B^3)$ bit bound. These are ordinary rounding and
acquisition proofs, not consequences attributed to the Lean interval count.

## 85. Initial state zero with a supplied selector prefix

The initial state can also be imposed exactly in a different family.
Fix $t\ge1$ and odd $0<v,c<2^t$, with $c$ the supplied first $t$
selector bits. The permitted positive multiplicands satisfy
$ac\equiv v\pmod{2^t}$. Set
$$
 q=2^t,\qquad a_0=(vc^{-1})\bmod q,\qquad a=a_0+qk,
 \qquad k\ge0.
$$
The residue $a_0$ lies in $[1,q)$. For $j\le t$, write
$c_j=c\bmod2^j$, $v_j=v\bmod2^j$. The baseline
$A_j=(a_0c_j-v_j)/2^j$ is a nonnegative integer, and every carry state is
$$
                   C_j=A_j+2^{t-j}c_jk.
$$
The initial state is zero. The natural identity and uniqueness from a
supplied baseline are checked in
[FixedSelectorFiber](../formalization/Wimmelbilder/FixedSelectorFiber.lean).
Solving the prefix congruence and acquiring the baselines are ordinary
arithmetic operations.

Every supplied interval mask on a state intersects an interval of $k$.
For $j\ge1$ the slope has exact two-adic valuation $t-j$, since $c_j$
is odd. A low-prefix mask $C_j\equiv d\pmod{2^u}$ is therefore either
a constant check, inconsistent, or one congruence on $k$ modulo
$2^{u-(t-j)}$. All such powers of two are nested; compatible congruences
reduce to a single strongest residue. Consequently the full mask
intersection is either empty or
$$
                 k=k_0+2^e z,\qquad z\in[Z_0,Z_1).
$$
In this parameterization,
$a=A_*+2^{t+e}z$ with $0<A_*<2^{t+e}$. There is no carry between the
fixed low word and $z$. Arbitrary unary factor-bit pins are therefore
constant checks below position $t+e$ and ordinary digit pins of $z$
at or above that position.

A binary digit scan counts the allowed $z$ in the interval. Unranking
adds the count below $Z_0$ to the desired rank and deposits its digits
into the unpinned positions. This gives distinct multiplicands, each
with a unique carry trajectory. For declared word width $W$ and $h$
supplied masks, $O((h+1)W^3)$ schoolbook acquisition work is a
conservative bound, with $O(W^2)$ for a count/unrank once the normalized
descriptor is acquired, plus index bookkeeping. No progression elements
are enumerated.

Concatenating specified selector prefixes refines the same power-of-two
progression; old states must be reparameterized or recomputed. Parallel
conditions use the same multiplicand and state identities. Compatible
prefixes and masks preserve the class. This does not include an
unrestricted sum over all selector prefixes: their number may be
exponential. A uniform candidate from a fixed acquired pool of size $Z$
returns an actual factor with probability $k/Z$ when exactly $k$ words
pass the original public arithmetic check. No general lower bound on
that probability is supplied by the mask-count theorem.

## 86. A precise remaining inverse-interval parity interface

Let $M=2^m$, and for odd $a$ write
$\iota_N(a)=(Na^{-1})\bmod M$ in $[0,M)$. For ordinary intervals $I,J$,
consider
$$
 K(N,M;I,J)=\#\{a\in I:a\text{ odd},\ \iota_N(a)\in J\}.
$$
Pointwise inversion is polynomial arithmetic. Counting its interval
inverse image is a distinct operation from the affine modular interval
count of Section 83, whose multiplier is fixed throughout its sum.

If $N<M$, $I\subseteq[1,A)$, $J\subseteq[1,B)$ and $AB\le M$, every
candidate product is below $M$. Thus $ab\equiv N\pmod M$ is equivalent
to $ab=N$, and $K$ is exactly the factor-pair count in the box. The
explicit no-wrap implication is checked in `FixedSelectorFiber`; the
supplied-unit inverse equation is checked in `GuardedPermutationMasks`.
The interval count itself is not formalized or acquired by those identities.

For the distinct odd-semiprime promise, put $n=\mathrm{bitlength}(N)$,
$A=2^{\lceil n/2\rceil}$, $B=2^n$, $M=AB$,
$I_0=[2,\lfloor\sqrt N\rfloor+1)$ and $J=[2,N)$. There is exactly one
eligible multiplicand in $I_0$, the smaller prime. Binary interval
parity queries for $K$ recover it in $O(n)$ calls; all query descriptors
have $O(n)$ bits. A uniform polynomial-cost exact evaluator would
therefore give polynomial factorization. Uniform conditional polynomial
expected query cost gives the analogous expected-time reduction.
Conversely, factoring the promised $N$ evaluates every such nonwrapping
box by checking its four divisors. This identifies a polynomially
interreducible target, rather than proving a bound against solving it.

The new pool and fixed-prefix families give exact acquired pieces of
this interface. The remaining task is to sum coupled, unfixed selector
prefixes with the initial and final arithmetic restrictions retained,
or prove an adequate public cost/success or progress law for that sum.

## 87. Acquiring affine charts for the variable inverse

The inverse-interval interface admits an exact chart algorithm. Set
$M=2^m$ and partition the odd units into acquired low-bit classes
$a=r+2^s t$. When $2s\ge m$, the perturbation has square zero modulo
$M$, so
$$
 N(r+2^s t)^{-1}=Nr^{-1}-N2^s r^{-2}t\pmod M.
$$
[SquareZeroInverse](../formalization/Wimmelbilder/SquareZeroInverse.lean)
checks the inverse formula in a commutative ring, including construction
of the perturbed unit. Its dyadic instantiation and the chart algorithm
below are ordinary arithmetic proofs.

Write $Q=M/2^s$, $b_0=Nr^{-1}\bmod M$, $d=b_0\bmod2^s$ and
$e_0=\lfloor b_0/2^s\rfloor$. The source interval restricts $t$ to an
integer interval; the target interval restricts the index $z$ in
$b=d+2^s z$ to another. The remaining chart count is an affine modular
interval count with modulus $Q$, slope $-Nr^{-2}$ and offset $e_0$.
Section 83 therefore evaluates it by two Euclidean floor sums.

These charts are constructed from the initial odd class. Splitting a
class partitions its next low bit, and the inverse of each child residue
is acquired by one-bit lifting. Inversion bijects each whole source
class with its corresponding target class. Consequently an empty mask
contributes zero, and a mask containing a whole class reduces the count
to the cardinality of the other mask in its class. A singleton is
decided by one inverse calculation. Necessary product bounds can also
discard a class or tighten both intervals without losing a solution.
All these operations precede the next split.

For $h=\lceil m/2\rceil$, the number of leaves is at most
$$
 L=\min\{2^{h-1},\ \#\{a\in I:a\text{ odd}\},\
                      \#\{b\in J:b\text{ odd}\}\},
$$
apart from an empty root. Indeed, a split occurs only when each masked
class contains at least two consecutive class indices. Both children
therefore inherit a point from each interval; terminal classes are
disjoint on both sides. Each node costs $O(m^3)$ elementary bit work,
including acquisition and a possible floor-sum calculation. If the
supplied integer $N$ has $B$ bits, a conservative total bound is
$O(B^2+(L+1)m^3)$.

This policy can acquire all $2^{h-1}$ affine leaves. For $N=1$ and
$I=J=[0,M/2)$, $m\ge4$, each terminal class remains half covered;
the necessary product bounds do not exclude or tighten it. This is a
limitation of the specified full-count policy. Its identical-mask
**parity** admits the different aggregation in Section 88.
For the nonwrapping semiprime bisection of Section 86, the smaller
source-interval bound gives $O(2^{n/2}\,\mathrm{poly}(n))$ total work:
the successive source lengths decrease geometrically. Controlling their
joint count more cheaply remains a substantive acquisition problem.

## 88. Involution aggregation with a retained mask

Let $G$ be a commutative group, let $S\subseteq G$ be finite, and let
$N,u\in G$. Then
$$
 \#\{a\in S:Na^{-1}\in uS\}
 \equiv\#\{a\in S:a^2=u^{-1}N\}\pmod2.
$$
To prove this, put $g(a)=u^{-1}Na^{-1}$. It is an involution. The set
$\{a\in S:g(a)\in S\}$ is invariant under $g$, even when $S$ is not.
Its nonfixed orbits have two elements and cancel in parity. Its fixed
points are precisely the displayed square roots in $S$.
[InverseInvolutionParity](../formalization/Wimmelbilder/InverseInvolutionParity.lean)
checks the finite-set cancellation and this scaled-target identity.

For the units modulo $2^m$, $m\ge3$, an odd target $t$ has square roots
exactly when $t\equiv1\pmod8$. There are then four. They can be acquired
without factoring: starting with $r=1$ at precision three, a lift from
precision $k$ to $k+1$ replaces $r$ by
$$
 r+\varepsilon2^{k-1},\qquad
 \varepsilon=\left((t-r^2)/2^k\right)\bmod2.
$$
The square changes by $\varepsilon2^k r$ modulo $2^{k+1}$, which
corrects exactly the next bit. Maintaining the full square incrementally
gives $O(m^2)$ elementary bit work. The roots are
$r,-r,r+2^{m-1},-r+2^{m-1}$ modulo $2^m$.
For completeness, if $x^2=r^2$, put $v=xr^{-1}$. The two adjacent even
integers $v-1,v+1$ have one two-adic valuation equal to one, so their
product being divisible by $2^m$ forces $v\equiv\pm1\pmod{2^{m-1}}$.
These are exactly the four stated possibilities.

Thus the scaled-mask parity costs polynomial arithmetic plus at most
four membership queries to the acquired descriptor of $S$. The root
algorithm and its bit bound are ordinary proofs; the Lean theorem
checks the group and finite-set identity. Arbitrary prefix restrictions
may be included in $S$, provided both masks use that same restricted
set after scaling. An unrelated target interval need not have the form
$uS$. If its indicator can be acquired as an XOR of $r$ such scaled
indicators, linearity gives $r$ root-based parity calculations, charging
both the decomposition and its full size. No general polynomial bound
for that decomposition is assumed.

## 89. Expected cost along the reached prefix path

Preserving the required prefix answers does not require a single random
representation to handle every query cheaply. Fix $N$. For each exact
query descriptor $x$, suppose a fresh attempt returns its exact answer
or an explicit inconclusive result. Write $\mu_x<\infty$ for the full
mean attempt cost and $s_x>0$ for its completion probability. Independent
fresh resets of this query's attempt law have expected total cost
$\mu_x/s_x$: the $j$th attempt is reached with probability
$(1-s_x)^{j-1}$, and its mean cost conditional on being reached is
$\mu_x$. This uses no independence between cost and success within
the same attempt. Acquisition, failed attempts and verification all
belong to the charged cost.

Exact deterministic bisection has a fixed path
$P_N=(x_1(N),\ldots,x_q(N))$ once $N$ is fixed. The implementation
discovers this path through its exact answers; the proof need not know
the smaller factor in advance. Local retries therefore give
$$
 \mathbb E[W_N]
   =\sum_{j=1}^{q}\frac{\mu_{x_j(N)}}{s_{x_j(N)}}
$$
for query work, with outside preparation and final readout added
separately. Only reached prefixes occur in this sum. Polynomial mean
cost on a uniformly sampled prefix would be a different statement.

For a more general adaptive retry policy, let $\mathcal H$ include the
entire reached history, retained data and current descriptor. Uniform
conditional bounds
$$
 \mathbb E[W\mid\mathcal H]\le B(n),\qquad
 \Pr(\text{exact completion}\mid\mathcal H)\ge\eta(n)>0
$$
give expected local query cost at most $B(n)/\eta(n)$. Indeed the
probability of reaching attempt $j$ is at most
$(1-\eta)^{j-1}$; sum the conditional expected work and pass from finite
partial sums by monotone convergence. Applying the tower rule at at
most $q(n)$ reached queries yields
$$
 \mathbb E[W_N]\le q(n)B(n)/\eta(n).
$$
The queries and their costs need not be independent. Query-specific
conditional bounds may instead be summed along the actual path; with
randomized query choices this sum is itself averaged under their
reached-history law. Restarting the whole computation after every
inconclusive query would unnecessarily demand simultaneous completion
of all queries in one trial. Local retry requires certified completion
before the next answer-dependent branch.

The averaged representation quantity must match the actual operation
cost. For a method costing a polynomial factor times $(T+1)\Phi$, its
mean cost involves $\mathbb E[(T+1)\Phi]$, not
$(\mathbb E T+1)\mathbb E\Phi$. Alternatively, truncate before costly
expansion and bound the exact-completion probability under that cap.
A separate compact representation may avoid a large affine-list
profile altogether, as in the earlier comparator family. All these
routes permit rare expensive seeds. Each still requires a proved law
for the public algorithm on each fixed arithmetic input; repeating an
unchanged deterministic capped counter supplies no new such law.

[RetryCostComposition](../formalization/Wimmelbilder/RetryCostComposition.lean)
checks the finite rational algebra: removing a supplied retry self-loop,
retaining success-weighted continuation values, telescoping the
sequential equations, and bounding their sum by $qB/\eta$. The
infinite-expectation, termination and reached-history arguments above
are ordinary proofs; the finite equations do not supply the arithmetic
cost or completion hypotheses.

## 90. Exact parity from an acquired mask boundary

Let $I,J$ be masks in the odd units modulo $M=2^m$. For a supplied
odd scale $u$, put $T=u^{-1}J$, $S=I\cap T$, and
$g(a)=u^{-1}Na^{-1}$. Split the two masks into their common part and
$A=I\setminus T$, $B=T\setminus I$. Since $g$ is an involution,
$$
 K_N(I,J)\equiv
 \#\{a\in S:a^2=u^{-1}N\}
 +\sum_{a\in A}[g(a)\in T]
 +\sum_{b\in B}[g(b)\in S]\pmod2.
$$
The common-to-common nonfixed orbits cancel. The remaining common-to-$B$
edges are reversed by $g$, producing the last sum. Both correction sums
therefore enumerate exactly
$$
 D(u)=|I\mathbin\triangle u^{-1}J|
     =|I|+|J|-2|I\cap u^{-1}J|
$$
candidate words. [MaskedOrbitPeeling](../formalization/Wimmelbilder/MaskedOrbitPeeling.lean)
checks finite parity peeling, the unique unmatched boundary representative,
and the rectangle remainder's injection into the symmetric difference.

For interval masks, $D(u)$ is acquired by one affine modular progression
count. Prefix counts of $I\setminus u^{-1}J$ are obtained by subtracting
that intersection count from the source prefix length. Binary search
unranks their words. For the other difference, unrank the corresponding
words of $J\setminus uI$ and multiply by $u^{-1}$. These are bijective
enumerations. Together with at most four root membership tests, this
gives a conservative $O((D(u)+1)m^4)$ bit bound, with input reduction
charged separately. The actual integer pair count is not asserted to
equal the fixed-point count.

In particular, two enormous intervals differing only by a polynomial
number of endpoint positions have a polynomial-cost parity evaluator
with $u=1$. A finite public scale catalogue can be scored before any
boundary words are enumerated. The size of that catalogue, its
construction and every score computation remain charged.

## 91. Nonwrapping matched masks lie on one primitive ray

Suppose positive masks lie in $[1,A)$ and $[1,B)$ with $AB\le M$.
For two matched points $b_i\equiv ua_i\pmod M$,
$$
 a_1b_2\equiv a_2b_1\pmod M.
$$
Both cross-products are below $M$, so they are equal as integers.
Thus every matched point lies on the same positive rational ray. Write
one acquired point as $(a,b)=(rt,st)$ with $t=\gcd(a,b)$ and
$\gcd(r,s)=1$. Every other point is uniquely $(rk,sk)$. All these
parameters are odd, so $t$ is invertible modulo $2^m$; cancelling it in
the original congruence gives $ur\equiv s$. Consequently the entire
matched mask is exactly the odd progression of $k$ satisfying both
interval bounds. A first point is acquired by floor-sum prefix counting
and unranking; no list of all matched points is required.

[BoundedScaleRay](../formalization/Wimmelbilder/BoundedScaleRay.lean)
checks bounded cross-product equality, the unique primitive-ray
parameter, and the converse with an explicit coprimality hypothesis
for cancelling $t$. The gcd decomposition and first-point algorithm
above are ordinary acquisition arguments.

This also identifies a limitation of boundary enumeration on the
proper-factor boxes. Let disjoint positive nonwrapping interval masks
have $a,b\ge2$ odd members. If the ray is $(1,1)$, disjointness makes
the intersection empty. Otherwise one primitive odd coefficient is at
least three. The matched intersection then has at most
$\lceil a/3\rceil\le a/2$ members, or at most
$\lceil b/3\rceil\le b/2$, respectively. Therefore every scale obeys
$$
                         D(u)\ge\min(a,b).
$$
This is a bound on this particular boundary-enumeration parameter.
It does not bound other representations or a full factoring algorithm.
Its constructive implication is to use the boundary evaluator where
the masks overlap suitably, including possible intermediate modular
queries, while seeking a different aggregate for disjoint nonwrapping
boxes.

## 92. A polynomially acquired dyadic decomposition

Write $K_m(S,T)$ for inverse-rectangle parity modulo $2^m$. For $m\ge2$
put $H=2^{m-1}$. Inversion satisfies
$f_N(x+H)=f_N(x)+H$. Let $S_0,S_1,T_0,T_1$ be the lower and translated
upper slices in $[0,H)$, and put
$A=S_0\mathbin\triangle S_1$, $B=T_0\mathbin\triangle T_1$.
For odd $x<H$, write the inverse as $y+eH$, where
$y=f_N(x)\bmod H$ and $e\in\{0,1\}$. Over $\mathbb F_2$, the two
source positions contribute
$$
 S_0(x)T_0(y)+S_1(x)T_1(y)+eA(x)B(y).
$$
[HalfTurnMaskSplit](../formalization/Wimmelbilder/HalfTurnMaskSplit.lean)
checks this two-state identity and its finite aggregate for a supplied
lift. The dyadic arithmetic instantiation and endpoint-count bound below
are ordinary proofs.
The last term retains the otherwise missing high inverse bit.
Since $K_m(A,H+A)$ is a half-turn matched-mask root query $R_m(A)$,
linearity gives the exact recurrence
$$
 K_m(S,T)=K_{m-1}(S_0,T_0)+K_{m-1}(S_1,T_1)
          +R_m(A)+K_m(A,H+(A\mathbin\triangle B)).
$$
Only the two smaller-modulus diagonal terms recurse. A full-side term
is the other mask's cardinality, and empty terms vanish. At any depth,
a nonterminal dyadic block must contain an endpoint of each original
interval. There are at most two such blocks per depth. Each split emits
one root term and at most eight interval rectangles from the XOR masks.
Hence the acquired expression has $O(m)$ nodes and obligations, with
$O(m^2)$ elementary descriptor work. This is a construction of the
decomposition, rather than a supplied representation hypothesis.

Its complete evaluation still charges the residuals. With chart leaf
bounds $L_j$ at residual widths $m_j$, a conservative bound is
$$
 O\!\left(B^2+m^3+\sum_j(L_j+1)m_j^3\right),
$$
where $B$ is the supplied numerator's bit length. The last term need
not be polynomial. In particular a cross-half rectangle can reproduce
or enlarge itself under root peeling; the construction leaves it as an
explicit obligation rather than repeating that operation indefinitely.

## 93. Random origins and screening before residual evaluation

A seed can change the acquired decomposition itself. Sample an even
$v$ uniformly modulo $M=2^m$ and conjugate the inverse map:
$$
 f_v(x)=N(x+v)^{-1}-v\pmod M.
$$
Translate both requested masks by $-v$. The count is preserved, $f_v$
is an involution, and it commutes with the half-turn. Reduction to each
smaller power of two preserves this form. The identity and half-turn
matched terms have fixed-point equations
$$
 (x+v)^2=N,
 \qquad (x+v)^2=N+2^{m-1}\pmod{2^m},
$$
respectively. Existing roots can therefore be shifted and tested against
the current mask. General translations do not preserve the negation
shortcut; that shortcut is omitted here.

Cyclic interval masks have two boundary points, so the $O(m)$ acquired
piece bound survives. Translating a residual rectangle back to the
original inverse coordinates splits it into at most four ordinary
rectangles. This is a public randomized mathematical construction;
Sections 94–96 acquire its score and admitted-seed pools, and identify
an obstruction to low-score admission on broad initial boxes. A single
seed correlates the dyadic origins at all widths.
The supplied-bijection transport of involution and commutation is also
checked in `HalfTurnMaskSplit`; that generic theorem does not assert
the arithmetic cost or probability bound.

For each acquired residual, score its chart bound $L_j$ and its boundary
size $D_j(u)$ for a fixed constant-sized public catalogue of scales.
With empty terms removed, define
$$
 C_j=\min\{L_j,\min_u D_j(u)\},\qquad
 \Lambda(v)=\sum_j(C_j+1).
$$
The score costs $O(m^4)$ bit work to acquire. Choosing the corresponding
exact evaluator for each residual gives total evaluation work
$O(m^4(1+\Lambda(v)))$. Thus a chosen cutoff $K$ rejects an expensive
representation before enumeration, while every admitted representation
can be evaluated with the stated sufficient resources.

Let $\rho_K=\Pr(\Lambda(v)\le K)>0$, let $A$ be screening work, and
let $C$ be the subsequent evaluation work on admission. Fresh local
retries have mean cost
$$
 \frac{\mathbb E[A]}{\rho_K}
       +\mathbb E[C\mid\Lambda(v)\le K].
$$
This follows by applying Section 89 to the attempt cost
$A+\mathbf1_{\{\Lambda\le K\}}C$. For fixed $c,d\ge0$, $m=O(n)$,
$K\le n^c$ and $\rho_K\ge n^{-d}$ uniformly at reached query histories,
the sufficient full prefix-query
bound is $O(n^{\max(c,d)+5})$, plus outside preparation and readout.
Only the screening work is paid again on rejected seeds. This sufficient
probability premise concerns an explicit, publicly scored event; it is
not a consequence of the decomposition theorem. Section 96 proves that
the event is empty below an exponential threshold for the present score
on broad initial boxes, motivating a stronger residual evaluator.

## 94. Acquiring the cost profile for all origins

For the translated construction, omit early matched-mask shortcuts and
stop only at empty or full-side nodes. Write $w=v/2$. The contribution
of all residuals emitted at width $k=r+1$ depends only on
$w\bmod2^r$; denote it by $h_r$. Then
$$
                         \Lambda(v)=\sum_{r=1}^{m-1}h_r(w\bmod2^r).
$$
Each $h_r$ is a nonnegative integer piecewise-affine function with a
bounded number of pieces independent of $m$. This is an acquired
description, not interpolation from sampled origins.

In odd-residue index coordinates, a partial dyadic block must contain
one of the two translated source endpoints. As $w$ ranges over one
period $[0,2^r)$, each endpoint's block index changes a bounded number
of times. On each resulting cell, local endpoints are affine functions
of $w$. Clipping, XOR, translating residuals back, and splitting wraps
introduce only a bounded number of affine comparisons. The four allowed
scale maps are affine maps $j\mapsto\pm j+c$ on unit indices. Their
intersection sizes, boundary distances, and minimum with the chart bound
are therefore piecewise affine as well. An empty or full ancestor cannot
hide a descendant partial in both masks.

An exact symbolic execution acquires the cells: when an affine comparison
or a floor quotient varies on the current parameter interval, split at
its exact integer crossing and execute the corresponding branch on each
piece. The level program has bounded size, and every arithmetic operand
has polynomial bit length. This gives polynomial acquisition of all
levels and their full score without enumerating origins. Keeping early
matched-ancestor shortcuts would require a different dependence analysis;
the present statement concerns the explicitly specified policy.

## 95. Exact acquisition of rare low-prefix seed pools

Suppose $h_k:[0,2^k)\to\mathbb N$, $1\le k\le d$, are supplied as
piecewise-affine integer functions with at most $c$ pieces each. For
a numerical budget $K$, consider
$$
 \mathcal P_K=\left\{w<2^d:
              \sum_{k=1}^{d}h_k(w\bmod2^k)\le K\right\}.
$$
Optional interval-union restrictions on individual low prefixes are
handled by intersecting the level pieces. Nonnegativity ensures that
cost levels above $K$ may be discarded. For $0\le t\le K$, each set
$E_{k,t}=\{x:h_k(x)=t\}$ is acquired as a bounded union of intervals:
a constant affine piece contributes its interval, and a nonconstant
piece contributes at most one integer solution.

Let $F_k(x,b)$ count words below $x\le2^k$ satisfying the first $k$
levels with total cost at most $b$. With $H=2^{k-1}$, put
$$
 P_k(y,b)=\lfloor y/H\rfloor F_{k-1}(H,b)
                         +F_{k-1}(y\bmod H,b).
$$
The previous constraints lift to two copies. For disjoint interval
pieces $[l,r)$ of $E_{k,t}$, the exact recurrence is
$$
 F_k(x,b)=\sum_{t=0}^{b}\ \sum_{[l,r)\subseteq E_{k,t}}
 \left(P_k(\min(x,r),b-t)-P_k(\min(x,l),b-t)\right).
$$
[PrefixBudgetRecurrence](../formalization/Wimmelbilder/PrefixBudgetRecurrence.lean)
checks the finite budget partition, supplied disjoint-piece recurrence,
clipped prefix subtraction and two-copy lift, including the endpoint
$y=2H$. Acquiring the level sets and bounding the memoized computation
remain ordinary algorithmic proofs.

Every recursive endpoint is a truncation of an acquired endpoint or
the queried $x$, together with zero/full endpoints. Consequently there
are $O(cd^2(K+1)^2)$ relevant endpoint/budget states. Each processes at
most $O(c(K+1))$ pieces. When the numerical widths dominate $\log K$,
a conservative arithmetic bound is $O(c^2d^3(K+1)^3)$, with supplied
coefficient acquisition and dictionary/index work charged separately.
A balanced lookup structure gives the corresponding logarithmic overhead.
This is polynomial in numerical $K$, not merely in its bit length.

The same cumulative table supports exact rank and unrank. One may choose
the first admitted word deterministically, or sample a uniform rank and
unrank it. The latter samples uniformly from the acquired pool, even
when its fraction of all $2^d$ seeds is exponentially small. Thus a
polynomially acquired exact score profile and the existence of a
polynomial-score origin suffice for polynomial seed acquisition; an
inverse-polynomial random admission probability is unnecessary. An empty
pool is detected exactly. Existence under the particular acquired score
still matters.

## 96. An all-origin obstruction for the present residual menu

The current score has a uniform lower bound on important prefix boxes.
Let $M=2^m$, $m\ge3$, and suppose
$$
 I\subseteq J\subseteq[0,M/4),\qquad
 a=|I\cap\text{odd}|,\quad b=|(J\setminus I)\cap\text{odd}|,
 \qquad a\le2^{\lceil m/2\rceil-1}.
$$
Folding the translated $J$ modulo $H=M/2$ is injective. The root masks
therefore have $A=\mathrm{fold}(I-v)$ and
$D=\mathrm{fold}((J\setminus I)-v)$, of masses $a,b$. Translating back
the emitted $A\times(H+D)$ selects either each original point or its
half-turn. Ordinary wrap splitting preserves disjoint partitions with
masses $a_i,b_j$, and emits their full Cartesian product.

The four scale images of a first-quarter odd point lie in distinct
quarters. The orbit saturations of $I$ and $J\setminus I$ are therefore
disjoint. Every catalogue overlap vanishes; its boundary size is
$a_i+b_j$. The chart cap exceeds $a_i$, so each emitted score is exactly
$1+\min(a_i,b_j)$. Hence, for every origin,
$$
 h_{m-1}(v/2)\ge\sum_{i,j}\min(a_i,b_j)
                    \ge\min\!\left(\sum_i a_i,\sum_j b_j\right)
                    =\min(a,b).
$$
If both masses are positive, setup adds at least one. The finite
sum-of-minima inequality and concrete zero-overlap menu bound are
checked in
[ResidualMenuLowerBound](../formalization/Wimmelbilder/ResidualMenuLowerBound.lean).
The translation and four-quarter geometry are ordinary proofs.

For the initial proper-factor box of Section 86, $b\ge a$ and
$a=\lfloor(\lfloor\sqrt N\rfloor-1)/2\rfloor$. The bound is attained
at the top level at origin zero: $\min_v h_{m-1}(v/2)=a+1$.
Thus no origin passes a polynomial threshold for this score on those
growing inputs. This is an obstruction to the present additive
chart/boundary menu; it is not a lower bound on actual residual evaluation
or joint contraction. Rare-seed acquisition now has an exact mechanism,
but this particular pool is empty below the displayed threshold. The
next improvement must strengthen the residual evaluator or exploit
shared information before adding the separate residual costs.

## 97. A first-moment target over visited prefixes

Polynomial expected work need not require every seed to produce small
messages. Fix $N$ and a public randomized exact construction, and let
$\Phi_v(\omega)$ be the acquired size parameter at a visited node.
For affine lists this may be the rank-sensitive profile of Section 76;
another shared representation must supply its own size and acquisition
bound. Define
$$
 S_N(\omega)=\sum_{v\text{ visited under }\omega}(1+\Phi_v(\omega)).
$$
Nodes here index charged acquisition or update occurrences; repeated
work on the same prefix is counted again. The added one charges zero
messages and the number of nodes. The same seed controls visitation
and profiles. Consequently
$$
 \mathbb E[S_N]=\sum_v\Pr(v\text{ visited})
                 \mathbb E[1+\Phi_v\mid v\text{ visited}].
$$
This is a nonnegative-sum identity, not an independence assertion. A
polynomial bound on this weighted sum is weaker than a uniform bound
on every possible prefix.

Suppose $\mathbb E[S_N]\le P(n)$ for every fixed input, where $P\ge1$
is polynomial. Assume that the next exact node and its bookkeeping can be
acquired in polynomial work $g(n,B)$ from supplied sizes and accumulated
node count at most $B$, even when its output exceeds $B$. Assume also
almost-sure termination with the required exact readout. Source messages
are included among the charged nodes or have separately proved
polynomial preparation and size bounds included in the cap. Preparation,
terminal readout and termination detection also have polynomial work
bounds in $n,B$. Set
$B=\lceil2P(n)\rceil$. Then
$$
                         \Pr(S_N\le B)\ge\tfrac12.
$$
A trial stops after the first node making the accumulated sum exceed
$B$. Before that node its inputs obey the bound; including an overflow
node there are at most $\lfloor B\rfloor+1$ completed nodes. Coupling
to the ideal execution shows that every seed with $S_N\le B$ completes
exactly. With charged preparation and readout, each capped trial has
polynomial work $Q(n,B)$, and fresh restarts have expected work at most
$2Q(n,B)$.

[VisitedProfileCap](../formalization/Wimmelbilder/VisitedProfileCap.lean)
checks the finite rational weighted cumulative-cap inequality, the
visited-occurrence count bound when sizes are at least one, and the
finite Bellman bound with a separately supplied attempt-work bound.
The arithmetic first moment, execution coupling and infinite retry
expectation are ordinary proof obligations outside that module.

No higher profile moment is needed for this capped construction. Merely
substituting $\mathbb E[\Phi]$ into a nonlinear node-work bound would
not justify the conclusion. If the ideal success probability is instead
$s_N$, truncation retains at least $s_N-P(n)/B$ successful mass; a
computable inverse-polynomial lower bound $\sigma_N\le s_N$ permits
the cap $B\ge2P(n)/\sigma_N$, with the same all-outcome work premises.

The all-origin inequality of Section 96 implies
$\mathbb E[\Lambda]\ge a+1$ for every distribution over those origins.
It therefore excludes that particular additive score as a polynomial
first moment on the broad boxes. It leaves open a smaller joint
contraction size or work law. Acquiring such a contraction and proving
its fixed-input mean bound is the structural theorem required here.

## 98. Exact residual sharing before individual evaluation

Write $K_m(N;A,B)$ for the number of pairs in supplied odd masks
with $ab\equiv N\pmod{2^m}$, reduced modulo two when used in a
parity expression. Three operations expose information ignored by the
separate geometric scores.

First, for $H=2^{m-1}$, $m\ge2$, and odd masks $A,D\subset[0,H)$,
$aH\equiv H\pmod{2^m}$ gives
$$
                    K_m(N;A,H+D)=K_m(N-H;A,D).
$$
This exact bijection exposes the lower-half ordinary product interval;
it does not by itself reduce the modulus.

Second, suppose positive interval masks have first and last odd values
$a_-,a_+$ and $b_-,b_+$. Put $P_-=a_-b_-$, $P_+=a_+b_+$.
If exactly one integer $T\equiv N\pmod{2^m}$ lies in
$[P_-,P_+]$, then the original congruence is equivalent to $ab=T$
throughout the box. For a power of two $Q>P_+-P_-$, $Q\ge2$,
the latter is equivalent to $ab\equiv T\pmod Q$ within the same
box. Positivity gives
$$
 a_+-a_-\le P_+-P_-,\qquad b_+-b_-\le P_+-P_-.
$$
Both operand masks therefore project injectively modulo $Q$. Trimmed
intervals split into at most two pieces each, preserving the count as
at most four smaller-modulus queries when $Q<2^m$. Endpoint acquisition
is polynomial in the original operand widths; lift tags retain those
widths for any later reconstruction. No congruent target means zero;
multiple targets do not justify this reduction. A singleton product
interval is handled by direct comparison.

Third, complementary numerator lifts can fuse before either is counted.
Let $m\ge2$, $Q=2^{m-1}$, and let $\pi_*A$ be the parity pushforward of $A$
modulo $Q$: each lower residue receives the parity of its two-sheet
fiber. The two congruence classes partition the lower-precision class,
so finite fiber summation proves
$$
 K_m(N;A,B)+K_m(N+Q;A,B)
                  =K_{m-1}(N;\pi_*A,\pi_*B)\pmod2.
$$
Fiber parity, rather than ordinary set image, is necessary when both
sheets contain the same lower residue. Interval pushforwards are
acquired by endpoint arithmetic, with XOR sweeps for supplied unions.
Likewise two same-source queries combine by symmetric difference of
their target masks.

[ComplementaryLiftFusion](../formalization/Wimmelbilder/ComplementaryLiftFusion.lean)
checks the actual natural-remainder partition modulo $2Q$ and $Q$, and
the resulting finite weighted parity sum after both operand masks are
pushed forward. It also checks the componentwise coefficient-sharing
identity below. These statements do not assume a probabilistic
independence of the two sheets.

For a family of prefix outputs, retain the incidences
$$
                    y_P=c_P+\sum_Q\alpha_{P,Q}K(Q)\pmod2.
$$
One acquired scalar query can serve several outputs. Cancellation is
componentwise in $P$; distinct requested answers are not discarded.
Complementary lifts with equal coefficient vectors fuse directly. With
unequal vectors, split their common support and fuse only that part,
retaining the unmatched incidences.

These identities permit a shared residual computation with exact prefix
answers. A terminating policy can require strict modulus descent for
every unresolved child of a proposed expansion, otherwise retaining the
original query for an exact terminal evaluator. Strict descent bounds
path length but not the number of acquired states. The next quantitative
target is the expected total acquisition, incidence-update and terminal
evaluation work after these normalizations, as in Section 97.

## 99. Polynomial acquisition for a restricted shared normalizer

There is a polynomial acquisition theorem for a specified subset of the
preceding operations. Supply $R$ descriptors, at most $m$ modulus bits,
$q$ output coordinates, and at most $C$ intervals in either mask of a
descriptor. The normalizer acquires all inputs, then processes a queue.
It applies empty/full and singleton reductions, whole-half orientations,
product exclusion, one simultaneous unique-target tightening, and strict
modulus reduction. It indexes completed local normal forms, merges equal
queries, and fuses complementary numerators on their common output
coordinates. It performs no new dyadic expansion and does not evaluate
retained inverse queries.

For an active descriptor with width $b$ and nonzero output vector
$\alpha$, charge $b|\alpha|$, where $|\alpha|$ is its number of set
bits. Put
$$
 P=\sum_{\text{active}}b|\alpha|,
 \qquad P_0=\sum_{\text{input}}b|\alpha|\le Rqm.
$$
A strict width reduction lowers $P$ by at least one. A complementary
fusion with common output support of cardinality $g>0$ lowers it by
exactly $(b+1)g$: two width-$b$ incidences become one width-$(b-1)$
incidence on each common output. Equal-query merging never increases
$P$; when its output supports are disjoint, $P$ stays unchanged but
the number of active descriptors decreases.

If $D$ is the current number of active descriptors, the combined
potential $2P+D$ strictly decreases on every width reduction, fusion,
duplicate merge or constant removal. Fusion can increase $D$ by at
most one. The finite numerical implications and marked-step budget are
checked in
[ResidualNormalizationPotential](../formalization/Wimmelbilder/ResidualNormalizationPotential.lean).
Their application to the actual descriptor transitions is an ordinary
algorithmic argument.

Let $F$ and $J$ count fusions and strict width reductions. Then
$F+J\le P_0$. There are at most $R+F$ duplicate merges. Local
arithmetic starts only for an input, a lower-width fusion child, or a
strict-width continuation; a coefficient-only child retains its already
normalized status. Thus there are at most $R+F+J$ local passes, each
emitting at most three transformations. Including input and shared-index
transformations gives at most $5(R+P_0)$ recorded events.

Piece growth is also controlled. The cyclic difference of the parity
pushforward of a $c$-interval mask is supported on the images of its
$2c$ endpoints. There are at most $c$ circular runs of ones; cutting the
circle at zero creates at most $c+1$ ordinary intervals. Clipping does
not increase piece count. Every projection along a mask lineage lowers
width, so every acquired mask has at most $C+m$ pieces.

For example, put $V=1+R+P_0$, $C_*=C+m+1$, and
$D_*=\max(1,L,2m+1,q,\lceil\log_2(10V)\rceil)$, where $L$
bounds supplied integer bit lengths. Conservative bounds including
the full immutable certificate history are
$$
 O\!\left(V^2(C_*+1)^2(D_*+1)^2\right)
 \quad\text{bit work},\qquad
 O\!\left(V(C_*+1)(D_*+1)\right)
 \quad\text{stored bits}.
$$
Even linear key lookup suffices for polynomiality. Fixed resource caps
can stop acquisition without returning a completed expression; the
bound does not promise completion under every chosen cap.

This establishes acquisition for the restricted family transformation.
The terminal queries still need exact evaluation. Extending the policy
with dyadic expansion or arbitrary grouping requires a new growth bound;
those omitted operations are not covered by the displayed potential.

## 100. Endpoint tightening and the local cost premise

The one-pass rule in Section 99 excludes a hidden divisor search. For
positive odd $N$ and odd $a$ with $a^2\le N$, write
$q=\lfloor N/a\rfloor_{\rm odd}$. Then $q\ge a$ and
$N=aq+r$ with even $0\le r<2a$. If $r=0$, $a\mid N$; otherwise
$a<N/q<a+2$. Consequently
$$
 \left\lceil\frac{N}{\lfloor N/a\rfloor_{\rm odd}}\right\rceil_{\rm odd}
 =\begin{cases}a,&a\mid N,\\a+2,&a\nmid N.\end{cases}
$$
Using $q=\lceil N/a\rceil_{\rm odd}$ and $N=aq-r$ similarly gives
$$
 \left\lfloor\frac{N}{\lceil N/a\rceil_{\rm odd}}\right\rfloor_{\rm odd}
 =\begin{cases}a,&a\mid N,\\a-2,&a\nmid N.\end{cases}
$$
Thus alternating exact quotient bounds can remove only one odd
candidate from each endpoint per round. In a distinct-semiprime box
whose smaller factor lies far from both endpoints, iterating to a
fixed point can take a number of rounds proportional to that distance.
One must charge these rounds or use a different operation.

There is also a quantitative limitation for the isolated broad initial
box. Let $N\ge256$, $m_0=n+\lceil n/2\rceil$, and
$u=\lfloor\sqrt N\rfloor_{\rm odd}$. One simultaneous tightening
of $3\le a\le u$, $3\le b\le N-2$ leaves the first mask unchanged
and replaces the second by
$$
 L=\lceil N/u\rceil_{\rm odd},\qquad U=\lfloor N/3\rfloor_{\rm odd}.
$$
The unique product target is $N$. Its new span $W=uU-3L$ satisfies
$$
 N^{3/2}/12<W<N^{3/2}/3.
$$
The least power of two $Q>W$ therefore reduces the padded modulus by
between one and five bits. This is a genuine reduction, while retaining
the leading $\tfrac32\log_2N$ width scale.

More generally put $A=3+2m_0$ and suppose $\sqrt N\ge8A$.
Under the strict-width-only continuation, with no extra masks, roots or
cross-query fusions, each pass moves either first-mask endpoint by at
most two. For at most $m_0$ passes the resulting extrema obey
$l\le A$, $u>\sqrt N-A$, $L<3\sqrt N$, $U>N/A-2$.
Hence each span exceeds $N^{3/2}/(4A)\ge2N$. Both masks remain below
half the next modulus, closing the induction without a wrap. Any
unresolved terminal width is therefore greater than
$$
                \tfrac32\log_2N-\log_2(4A),
$$
and its first mask retains at least $(u_0-1)/2-2m_0$ candidates, where
$u_0=\lfloor\sqrt N\rfloor_{\rm odd}$ is the initial upper endpoint.
This concerns the specified isolated interval continuation and its
generic chart estimate. Shared residual masks and numerator fusion can
change its hypotheses; their quantitative effects require their own
analysis.

## 101. Partial-mask fusion on fixed endpoint grids

The complementary rule need not require identical masks. For two
rectangles $A\times B$ and $C\times D$, put $E=A\cap C$ and
$F=B\cap D$. With $H=2^{k-1}$ and $k\ge2$, disjoint rectangle
partitions and the two-lift identity give
$$
\begin{aligned}
 K_k(n;A,B)+K_k(n+H;C,D)
 ={}&K_{k-1}(n;\pi_*E,\pi_*F)\\
 &+K_k(n;A\setminus C,B)+K_k(n;E,B\setminus D)\\
 &+K_k(n+H;C\setminus A,D)+K_k(n+H;E,D\setminus B)
 \pmod2.
\end{aligned}
$$
For output vectors $\alpha,\beta$, apply this rule on their common
support $\gamma=\alpha\mathbin{\&}\beta$, leaving the other output
incidences intact. The remaining same-width pieces prevent the potential
of Section 99 from automatically controlling repeated partial fusion.
A fixed common partition supplies a different acquisition bound.

Freeze a finite initial family with maximum width $m$. Assume its
numerators at width $k$ are the two lifts of a single fixed odd $N$
modulo $2^{k-1}$. At width one only the odd residue class is needed.
Let $E_A,E_B$ count the distinct supplied source and target endpoints
in odd-index coordinates. At each width include zero, the domain end
$2^{k-1}$, and every endpoint supplied at that width or a higher width,
reduced modulo $2^{k-1}$. Equivalently, insert the current-width cuts
and truncate the preceding grid's cuts. Lower-width inputs do not refine
a higher grid because contributions move only downward.
These cuts give $O((E_A+1)(E_B+1))$ rectangular cells per width and
$$
                   O\bigl(m(E_A+1)(E_B+1)\bigr)
$$
cells overall.

Intersections select existing cuts. Parity projection of a cell creates
at most two pieces on either axis, and its endpoints belong to the
lower grid: successive truncations equal direct truncation. Domain-end
cuts also represent full-circle contributions. Thus no new endpoint
outside this fixed family is introduced by the operation.

Overlay incoming rectangles by XOR updates to the two numerator-phase
coefficient tables. On each cell, compute $\gamma=\alpha\mathbin{\&}\beta$,
send its parity-projected rectangle to the next width, and retain
$\alpha\mathbin{\oplus}\gamma$ and
$\beta\mathbin{\oplus}\gamma$ as terminal coefficients at the current
width. Lower contributions again have numerator $N$ at that width;
the two-phase invariant is preserved. Descending-width processing
therefore preserves every requested output. Width-one contributions
are evaluated directly on the single odd residue.

All rectangle updates, endpoint lookup, coefficient-vector operations,
and certificates are charged. Each projected cell produces at most four
lower rectangles. If $G$ is the total cell count and
$J=\sum_i \#A_i\,\#B_i$ counts the input masks' interval pairs, the
pass uses at most $J+4G$ rectangle updates and $2G$ terminal records.
The implemented compiler uses four-corner XOR updates and prefix XOR
scans, with deterministic endpoint lookup and full coefficient tables
in its certificates. Even full scans of the lower grid per update would
give polynomial acquisition in the supplied family size, widths and
output count.

These acquisition and implementation arguments are ordinary proofs.
`partial_mask_congruence_fusion` checks the actual finite congruence
identity; `partial_mask_output_vectors` preserves the individual output
coordinates. They do not formalize the Python compiler. New quotient-derived
cuts are excluded during this phase because they need a separate closure
bound. The number of terminal cells is polynomial, but their inverse
counts remain unevaluated. A small expected terminal-evaluation cost
still requires an arithmetic theorem beyond this acquisition result.

## 102. Overlap moments and compact-score descent

Consider one output coordinate of a cell in Section 101. Its two phase
coefficients are Boolean random variables $X,Y$, defined on the same
seed space. Fusion retains $X\oplus Y$ at the current width and sends
$XY$ to the next width. For supplied charges $c,d$,
$$
 \mathbb E[c(X\oplus Y)+dXY]
 =c\bigl(\mathbb E[X]+\mathbb E[Y]\bigr)
       +(d-2c)\mathbb E[XY].
$$
This follows from $X\oplus Y=X+Y-2XY$ as an identity of integer
indicators. The finite rational weighted equality, without independence
or normalization assumptions, is Lean-checked in
`finite_weighted_overlap_charge`. The marginal coefficient frequencies
alone do not determine the overlap term.

Here $c$ must charge either retained upper query, and $d$ must charge the
whole projected lower obligation, including its necessary partitioning.
Acquisition and coefficient maintenance have separate costs. If
$d\le2c$, fusion does not increase this particular supplied query-charge
model. A smaller modulus does not by itself prove this inequality for
an implemented evaluator. For an adaptive contraction, condition the
identity on its reached history and sum the actual charged occurrences
in a finite or truncated execution. Separating the signed overlap terms
in an infinite sum requires integrability. This keeps the correlations
relevant to Section 97.

A compact large score admits a different sufficient expected-time
argument. Suppose a public update policy preserves all requested
answers, has uniformly polynomial bit cost on reached states, and
maintains a nonnegative score $W_t$ with zero absorbing and
$W_t\ge1$ whenever it is positive. Its description, score computation
and seed generation are included in that cost. Assume a deterministic
initial value $W_0$ and the conditional law
$$
 \mathbb E[W_{t+1}\mid\mathcal F_t]\le(1-\delta)W_t,
 \qquad 0<\delta<1.
$$
For $\tau=\min\{t:W_t=0\}$, absorption and the unit lower bound give
$$
 \Pr(\tau>t)\le\min\{1,W_0(1-\delta)^t\}.
$$
If $W_0\ge1$, let $t_0=\lceil\ln(W_0)/\delta\rceil$.
Summing the tail and using
$(1-\delta)^{t_0}\le e^{-\delta t_0}\le1/W_0$ proves
$$
                  \mathbb E[\tau]
       \le\lceil\ln(W_0)/\delta\rceil+1/\delta.
$$
For $W_0=0$ there are no updates; for $\delta=1$, a nonzero initial
score reaches zero within one update almost surely. This hitting-time
argument is an ordinary proof, separate from the Lean-checked cell
identity.

Consequently $W_0\le2^{p(n)}$ and $\delta\ge1/q(n)$, for fixed
polynomials $p,q$, imply a polynomial expected number of updates. A
polynomial exact readout at zero score and polynomial preparation then
give polynomial expected work. All root obligations and requested
prefix outputs must be included; an exponentially expensive update
cannot be paid for merely by this short expected update count.

The fixed-grid construction supplies polynomial acquisition for one
specified sharing operation. It does not yet supply a random update
policy satisfying the displayed arithmetic drift law. Establishing that
law, or the weaker visited-work first moment of Section 97, would turn
the present sharing identities into the required expected-work result.

## 103. Origin separation and a uniformly probable readable block

Fix a native modulus $2^k$, $k\ge2$, and put $h=2^{k-2}$.
Odd indices form the circle of length $2h$. A translated source with
physical origin $2s$ emits rectangles whose source lies in
$E_s=s+[0,h)$ and whose target lies in its complementary half-circle
$E_s+h$. This follows directly from its folded masks
$A=L_0\triangle L_1$, $B=R_0\triangle R_1$ and emitted rectangle
$A\times(h+(A\triangle B))$, followed by translation by $s$.
The same statement holds at every node of that native width.

Whole-half orientation by flags $\varepsilon,\beta\in\{0,1\}$ changes
the numerator phase by $\eta=\varepsilon+\beta\pmod2$. If
$\chi_s=1_{E_s+h}$, every point of the resulting rectangle satisfies
$$
                       \chi_s(x)+\chi_s(y)=1+\eta
                           \quad\text{in }\mathbf F_2.
$$
Opposite phases from a single origin therefore have disjoint Cartesian
supports. Width-preserving restrictions and grid refinement preserve
that separation. A width reduction or a second origin need not preserve
the same color function.

Pooling an odd number of complete expressions for the same prefix is
exact. In particular, three copies of its value $Q$ sum to $Q$ in
$\mathbf F_2$. All constants, roots and output incidences must be pooled
alongside the residual rectangles. At a fixed point and native width,
separated coefficients have three categories: phase zero, phase one,
or empty. For three independent draws with respective probabilities
$p_0,p_1,p_e$, the common coefficient has probability
$$
                           6p_0p_1p_e.
$$
The actual three-category XOR event and its finite product-weight mass
are Lean-checked in `triple_origin_common_iff` and
`triple_origin_overlap_mass`. An empty category is essential. For a
single lower-half split with origin-independent phase-forgotten support,
odd pooling cannot create overlap. Descendant full-mask stops can change
that support, as the following ordinary construction shows.

Let $d=2^r\ge4$, use top odd-index domain $[0,32d)$, and take
$$
 I=[d,2d),\qquad J=[d,9d),\qquad
 X=[3d/2,7d/4),\qquad Y=[d/4,d/2).
$$
The physical modulus at the top is $64d$. Examine the native odd-index
domain of length $4d$, whose physical modulus is $8d$. Choose each origin index
$s$ uniformly from $[0,32d)$, independently for three complete sources.
Consider the disjoint windows
$$
 W_1=[0,d/4),\qquad W_0=[11d/4,3d),\qquad W_e=[d,5d/4).
$$
Each has probability $1/128$.

For $s\in W_1$, the relevant native local masks are
$[d-s,2d-s)$ and $[d-s,4d)$. Their folded difference is
$[0,2d-s)$, and orientation emits phase one on $I\times[s,2d)$.
For $s\in W_0$, the local masks are $[5d-s,6d-s)$ and
$[5d-s,4d)$; the folded difference is $[4d-s,2d)$.
Both transported coordinates are upper-half pieces, giving phase zero
on $I\times[0,s-2d)$. Both rectangles contain the fixed $X\times Y$.
Their source-containing ancestors have nonfull targets, so these
native events are reached.

For $s\in W_e$, every point of $X$ belongs to the native block whose
target is full. That block, or a full-target ancestor, stops without
emitting the native residual. The wrapped source portion lies in
$[d,s)$, outside $X$. Since $|I|=d<2d$, no other source point can alias
onto $X$ under native half folding. Thus this window contributes neither
phase on $X\times Y$.

One origin in each window, in any order, gives both pooled phase
coefficients one throughout the fixed rectangle. The six assignments
are disjoint, so
$$
 \Pr(\text{common coefficient throughout }X\times Y)
                 \ge\frac6{128^3}=\frac3{2^{20}}.
$$
The rectangle is fixed before sampling, avoiding conditioning on a
cell chosen after observing the origins. This bound is uniform in $r$;
it is an ordinary window-counting proof, separate from the finite
categorical Lean theorem.

The windows are public. Sampling one origin from each acquires the block
with certainty in polynomial work; fixing one point in each window also
suffices. The ambient bound describes uniform whole-domain reseeding.
The three source acquisitions use the polynomial constructions above.
Introducing the four fixed mask boundaries for $X,Y$ refines each source
rectangle into at most nine pieces, so the subsequent shared acquisition
also retains polynomial size and work.

Complementary fusion projects this rectangle to physical modulus $4d$.
Projection is injective on each mask. At that modulus the odd-index
negation is $j\mapsto2d-1-j$, which maps $X$ exactly to $Y$.
Consequently the acquired lower query is a scaled-mask count with
scale $-1$. The involution identity of Section 88 gives its value as
$$
 \#\{a=2j+1:\ j\in X,\ a^2\equiv -N\pmod{4d}\}\pmod2.
$$
There are at most four such modular roots, acquired by bit lifting in
polynomial bit work. Thus the uniformly probable block has an actual
polynomial-cost parity readout even when its masks contain exponentially
many indices. Its acquisition and the rest of the expression remain
charged separately.

This theorem supplies a tractable portion for the specified interval
family and source law. The other pieces of the pooled expression still
require evaluation. Repeated use would need a closure or progress law
for those remaining pieces; neither the positive probability nor the
readable block establishes that law for arbitrary factor-prefix queries.

The same family permits an exact expectation calculation. Fix integer
$x\in X$, $y\in Y$, and let $t$ be the right endpoint of the translated
native block containing $x$, lifted so that $x<t\le x+4d$.
A uniform origin makes $t$ uniform on these $4d$ integers. The only
target lifts contributing to its folded parity are $y+2d$ and $y+4d$.
Their contribution is nonzero exactly for $y+2d<t\le y+4d$.
Whole-half orientation gives phase zero for
$y+2d<t\le x+2d$ and phase one for
$x+2d<t\le y+4d$. An earlier full-target stop cannot remove a
nonzero folded contribution. Thus
$$
 p_0=\frac{x-y}{4d},\qquad
 p_1=\frac{2d-x+y}{4d},\qquad p_e=\frac12.
$$
This exact law also strengthens the simultaneous block probability.
Write the origin index modulo $4d$ as $s$, so that $t=s$ for $s>x$
and $t=s+4d$ otherwise. The three disjoint residue windows
$$
 \begin{aligned}
 V_0&=[5d/2,7d/2),\\
 V_1&=[15d/4,4d)\ \cup\ [0,d/4),\\
 V_e&=[d/2,9d/4)
 \end{aligned}
$$
force phase zero, phase one and absence, respectively, simultaneously
for every integer $x\in X$, $y\in Y$. For example, $s\in V_0$
gives $t=s$ and $y+2d<t\le x+2d$ throughout the block. The two
parts of $V_1$ give the two choices of $t$ in the phase-one interval;
$V_e$ puts $t$ outside the occupied interval. Each residue occurs
eight times among the full $32d$ origins. Their probabilities are
$1/4,1/8,7/16$, giving the stronger bound
$$
 \Pr(\text{common coefficient throughout }X\times Y)
                  \ge 6\cdot\frac14\cdot\frac18\cdot\frac7{16}
                  =\frac{21}{256}.
$$

There is also a deterministic whole-width simplification. Physical
origins $0,6d,2d$ contribute, at the selected native modulus $8d$,
phase one on $I\times[0,2d)$, phase zero on $I\times[0,d)$,
and no residual, respectively. Their pool leaves a common block
$I\times[0,d)$ and the unmatched phase-one diagonal $I\times I$.
After fusion the former is a negative-mask query modulo $4d$; the
latter is a diagonal query modulo $8d$. Both are root-readable.
The first has even parity, since the roots of $a^2\equiv-N\pmod{4d}$
occur in pairs in its upper-half mask. For the second, an odd square
target modulo $8d$ has four roots, one in each odd-index quarter,
exactly when the target is one modulo eight. Its target is $N+4d$.
Thus the entire residual contribution at this selected width is
$$
                              [N\equiv1\pmod8].
$$
Other widths and source root/constant contributions remain in the
complete expression.

For three independent origins, let $U$ be the remaining upper coefficient
and $G$ the common coefficient transferred downward. Writing $p=p_0+p_1$,
the actual finite categorical events have masses
$$
 \mathbb E[U]=p^3+3pp_e^2,\qquad
 \mathbb E[G]=6p_0p_1p_e.
$$
The first equality counts an odd number of occupied draws. Both event
identities and the resulting charge formula are Lean-checked. At the
actual half density, supplied upper and lower prices $C,D$ satisfy
$$
 \mathbb E[CU+DG]=C/2+3Dp_0p_1\ge C/2\qquad(D\ge0).
$$
The single-origin expected upper price is also $C/2$. Even a free lower
readout therefore leaves this particular upper-incidence expectation
unchanged. This calculation does not price shared whole-rectangle
evaluation and is not a runtime lower bound. Targeting the public windows
uses a different law. Its relevant comparison must retain every root,
constant and unmatched rectangle of the complete expression.

## 104. A finite product pass and exact mask recompression

Subdivision in Section 101 may expose product exclusions or shorter
product spans. A fixed composition can use that information without
requiring an unproved bound on indefinite alternation. Partition the
acquired residual list into consecutive batches of a fixed size. Apply
the restricted normalizer of Section 99 once to each batch, concatenate
its retained lists, and add its constant output vectors. Each call
preserves the supplied expression. Their sum therefore preserves every
output, with no assumption about the arithmetic relations between batches.
Caller-owned constants and root obligations remain part of the full
expression. An incomplete call supplies no complete-family answer.

For each fixed modulus, numerator and entire output vector, parity is
linear in either mask:
$$
 K_k(n;A,B)+K_k(n;A,C)=K_k(n;A,B\triangle C).
$$
Group the post-pass records first by their source mask, replacing their
target masks by their symmetric difference. Then group the resulting
records by their target mask and symmetrically combine their source
masks. The keys also retain the modulus, numerator and entire output
vector. This ensures that the two operations preserve every requested
coordinate, even when other records have overlapping output supports.

A parity sweep on $2s$ interval endpoints produces at most $s$ intervals.
Each group retains its fixed mask once and emits at most one record.
Consequently neither pass increases record count or total interval-piece
count. Sorted endpoint sweeps and explicit grouping certificates have
polynomial bit cost in the acquired records, interval pieces and word
widths. The number of normalizer calls is linear in the original list
length, and each has the bound of Section 99. Full certificate writing
is charged in its explicit size. This proves polynomial acquisition for
the fixed composition.

Fewer records do not imply a smaller separate-query evaluation bound:
symmetric difference can split one mask into several long components.
For a completed candidate expression $\mathcal R$, one conservative
remaining-evaluation bound is a polynomial word-cost factor times
$$
 V(\mathcal R)=\sum_{q\in\mathcal R}
               \bigl(1+\min(|A_q|,|B_q|)\bigr).
$$
Enumerating the smaller mask and testing the unique inverse image
evaluates each query; its value serves all attached output coordinates.
Known root or constant terms may be removed only after their readout is
included in the accounting. Chart-based bounds can improve this supplied
bound and must also include their own acquisition and evaluation costs.

Keeping several complete representations permits a public choice of the
least of their certified full evaluation bounds. Include bound
computation and selection in the joint paid acquisition $P$. If the
bounds are $B_0,\ldots,B_j$, this policy has total work at most
$$
                         P+\min_{0\le i\le j}B_i.
$$
For random representations the same inequality holds in expectation,
without independence between the bounds. It allows shared information
and occasional expensive seeds. A polynomial bound on this expectation,
or conditional progress toward it, still concerns complete expressions
on each fixed input and every reached prefix. The finite acquisition
theorem alone does not supply that arithmetic estimate.

## 105. Complete sparse readout for a specified grid equation system

A common grid can use more relations than complementary fusion alone.
At each modulus $M=2^k$, $k\ge2$, include all gaps on both axes, use identical
axis partitions, and close their cuts under the physical half-turn
$H=2^{k-1}$. Include the projections of all higher cuts in each lower
grid. This closure still has $O(m(E+1)^2)$ cells across widths up to
$m$, for $E$ supplied endpoints. Consider exactly these equations:
transposition, half-turn/phase transport, full rows and columns,
diagonal square-root parities, product-span zeros, complementary lifts,
and the width-one value. Both numerator phases are tested for product
exclusion. This finite system has an explicit parameterization.

Choose its lower-half cells as representatives of the half-turn orbits.
For distinct representatives $A,B$, all entries between their orbits
reduce to two variables
$$
 a=K_{2H}(N;A,B),\qquad
 b=K_{2H}(N+H;A,B),\qquad a+b=L_{A,B},
$$
where $L_{A,B}$ is the entire projected lower rectangle, including
every subdivision in the finer lower grid. With binary coefficients,
$$
               \alpha a+\beta b
                    =(\alpha+\beta)a+\beta L_{A,B}.
$$
The supplied-value identity, its zero-coordinate cases, and constancy
on the whole two-solution fiber exactly when $\alpha=\beta$ are
Lean-checked in `LiftOrbitReadout`. The geometric acquisition and the
following full-system argument are ordinary proofs.

Product exclusions outside the base rectangle add no stronger condition.
Let its positive odd extrema be $a_0,a_1,b_0,b_1$, and write
$l=a_0b_0$, $u=a_1b_1$. Shifting its first axis by $H$ gives
$$
 [l+Hb_0,u+Hb_1]\supseteq[l+Hb_0,u+Hb_0].
$$
The constant offset is $H$ modulo $2H$. Thus a shifted-span exclusion
implies the opposite base-phase exclusion. Shifting both axes instead
contains the translated base span with offset
$H(a_0+b_0)+H^2$, which is zero modulo $2H$. Transposition and the
other single shift give the remaining cases. Testing both base phases
therefore acquires every zero imposed by a shifted product-span test.

If both base phases are excluded, $[l,u]$ misses the class $N$ modulo
$H$. Every lower refined rectangle has a contained product span and is
already excluded. Hence imposing $a=b=0$ supplies no new constraint on
the lower variables. Orbit-diagonal values are root constants, whose
sum is the lower diagonal parity. Upper rows sum $a+b$ over the target
orbits and follow from the lower complete rows; columns follow by
transposition.

Starting at width one, each distinct representative pair consequently
has precisely the following parameterization. If neither base phase
is excluded, introduce an independent bit $z$ and put $a=z$, $b=z+L$.
If only $a$ is excluded, put $a=0$, $b=L$; reverse this when only $b$
is excluded. If both are excluded, both are zero. Set orbit diagonals
to their root values and reconstruct the remaining cells by symmetry.
Every assignment of the new bits extends upward, and every solution of
the specified equations arises uniquely this way. These are formal
solutions of the linear equations; they need not be inverse-permutation
counts.

To read an output, process its coefficients downward. At an unexcluded
pair retain coefficient $\alpha+\beta$ on $z$ and send $\beta$ to the
lower rectangle. A zero first or second coordinate sends $\beta$ or
$\alpha$, respectively. Resolve diagonals by roots. Each output becomes
$$
                          c+\sum_j\gamma_jz_j.
$$
It is determined by this equation system exactly when every $\gamma_j$
vanishes. The local substitutions give a certificate of the determined
value. Otherwise toggling a bit with nonzero coefficient, then
reconstructing upward, gives two formal solutions with different output
values. This certifies insufficiency of this particular equation menu,
not a lower bound on the arithmetic problem.

The unresolved expression also retains an exact arithmetic meaning:
each $z_j$ denotes its actual base-phase inverse query, with the complete
output vector attached. Those queries may be evaluated by another
charged method. No value is assigned by choosing an arbitrary formal
solution.

Let $G$ count all grid cells, $J$ the supplied interval pairs and $q$
the output coordinates. Each lower projection is one consecutive
rectangle on the finer grid. Four-corner XOR updates and one prefix
scan per level acquire all substitutions in $O(G+J)$ rectangle updates
and $O(G)$ cell visits. Product tests, root acquisition, sorting, index
lookup and coefficient-vector operations have polynomial bit cost.
A conservative bound is
$$
 \widetilde O\bigl((G+J+1)(m+q+1)^2+m^4\bigr),
$$
plus reading the original numerator and unreduced inputs. A local
rewriting transcript avoids expanding a dense dual witness. This proves
a polynomial construction and complete span test for the stated
finite equation system. Its implementation and a uniform success or
progress law on the reached arithmetic prefixes remain separate tasks.
Additional relations, including scaled-mask root identities, can change
the parameterization and require their own analysis.

## 106. Exact capture probability for a uniform scaled root block

Let $G$ be a finite commutative group, let $N\in G$, and let $A,B$
be subsets. Put
$$
 S=\{(a,b)\in A\times B:ab=N\},\qquad C=|S|,
 \qquad D_c=A\cap c^{-1}B.
$$
The rectangle $R_c=D_c\times cD_c$ lies in $A\times B$. For a fixed
solution edge $(a,b)\in S$, membership in $R_c$ is equivalent to
$$
                    ca\in B,\qquad c^{-1}b\in A.
$$
The map $c\mapsto(c^{-1}b,ca)$ is a bijection between these eligible
scales and $S$, with inverse $(x,y)\mapsto ya^{-1}$. Its transformed
pair has product $ab=N$, and cancellation verifies both inverse laws.
Thus every fixed solution edge has exactly $C$ eligible scales.

Writing $X_c=|S\cap R_c|$, double counting gives
$$
 \sum_{c\in G}X_c=C^2,
 \qquad
 \mathbb E_{c\text{ uniform in }G}[X_c]=\frac{C^2}{|G|}.
$$
No independence between edges is needed. The explicit equivalences,
cardinalities and corresponding rational ratios are Lean-checked in
`UniformScaleHit`. The expectation is an enclosed-edge count, not a
nonempty-block or odd-parity probability for arbitrary $C$.

The block's parity is read by the scaled involution:
$$
 |S\cap R_c|\bmod2
       =\#\{a\in D_c:a^2=c^{-1}N\}\bmod2.
$$
That specialization is also Lean-checked. It supplies the parity of
the entire subrectangle without enumerating its individual edges.
For odd units modulo $2^m$, the required roots number at most four
when $m\ge3$ and are acquired by bit lifting. For interval masks,
membership in $D_c$ can be tested at those roots using $a\in A$ and
$ca\in B$. Representing or contracting the remaining expression
after subtraction is a separate cost.

If $C=1$, precisely one scale contains the unique edge, namely
$c=ba^{-1}$. Uniform sampling therefore has hit probability $1/|G|$;
independent repetitions take $|G|$ draws in expectation. For odd units
modulo $2^m$, this is $2^{m-1}$. This exact calculation concerns the
uniform-scale construction. Targeted scale acquisition, shared relations
acting on other retained queries, and other evaluators have different
success events and require their own expected-work analysis.

## 107. Negation supplies additional root equations

The finite menu of Section 105 can be enlarged without expanding the
residue domain. Close the common endpoint grids under negation as well
as the half-turn. On the odd-index circle, the new endpoint map is
$e\mapsto P-e$, where $P=M/2$. Each endpoint has at most four images
under these two operations, so the same polynomial grid bound holds.

For lower-half cells put $\tau A=H-A$, with $M=2H$. Actual solution
pairs give
$$
 K_M(n;A,B)=K_M(n;-A,-B)=K_M(n;\tau A,\tau B).
$$
The first equality and its generalization to simultaneous multiplication
by a supplied $\kappa^2=1$ are Lean-checked in NegationOrbitKernel.
For a pair $P=\{A,B\}$ and its reflection $P'$, the new rows are
$a_P+a_{P'}=0$ and $L_P+L_{P'}=0$. They can identify free variables
or impose equations on lower-width expressions. The latter rows cannot
be discarded merely because the baseline parameters were independent.

When $B=\tau A$, the involution $\kappa=H-1$ gives
$$
 a_P=\#\{a\in A:a^2=H-N\bmod M\}\bmod2,\qquad
 b_P=\#\{a\in A:a^2=-N\bmod M\}\bmod2.
$$
At most four roots are tested in each mask. These identities determine
a parameter left free by the baseline menu at every width $k\ge4$.
Indeed, take the four physical quarter cells, with lower representatives
$A=(0,M/4)\cap\{\text{odd}\}$ and
$B=(M/4,M/2)\cap\{\text{odd}\}$. Their product-span width is
$M^2/8-M\ge M$, so neither phase is excluded. The lower grids have no
free pair. Their projected opposite-diagonal count is zero, since roots
come in pairs in each half. Thus the baseline has $a_P=b_P=z$ with
one free bit.

An odd target has roots modulo $2^k$ exactly when it is one modulo eight.
Its four roots have one representative in each physical quarter:
the half-domain representatives $r,H-r$ lie on opposite sides of the
quarter boundary. Both $H-N$ and $-N$ are one modulo eight precisely
when $N$ is seven modulo eight. Therefore the new equations give
$$
                         a_P=b_P=[N\equiv7\pmod8].
$$
This is a strict extension of the baseline span for an entire family.

For arbitrary acquired grids, substitute the baseline parameterization
$x=c+Fz$ into every added equation $Cx=d$. The enlarged system is
$(CF)z=d+Cc$, including all lower-width feedback. An output $t+gz$
is determined exactly when $g$ lies in the row span of $CF$.
For $G$ total cells, there are $O(G)$ variables and extra rows.
After charged acquisition, dense elimination uses $O(G^3+qG^2)$
binary operations for $q$ outputs and polynomial storage. This
characterizes the enlarged finite menu; the arithmetic interpretation
does not assert that all inverse queries belong to its span.

## 108. Decoding scales from intervals and products

Let $M=2^k$, $P=M/2$, and write odd residues as $2j+1$.
A unit scale $c$ acts on indices by
$j\mapsto cj+(c-1)/2\bmod P$.
If cyclic intervals $A,B$ of common length $L$, with
$2\le L\le P-2$, satisfy $cA=B$, then
$$
                              c\equiv\pm1\pmod P.
$$
Indeed, $|A\cap(A+1)|=L-1$ implies $|B\cap(B+c)|=L-1$.
Replace both intervals by complements if necessary to obtain length
$\ell\le P/2$. For a shift $s$ the overlap is
$\max(0,\ell-s)+\max(0,\ell-(P-s))$.
Its value $\ell-1$ forces $\min(s,P-s)=1$.
Hence only the four physical scales $1,-1,1+P,P-1$ need testing.
Singletons and co-singletons instead determine their unique scale by
one modular inverse; empty/full cases are direct.

For finite masks in a commutative group, exact alignment $cA=B$ implies
$$
                    \frac{\prod B}{\prod A}=c^L,\qquad L=|A|.
$$
If a common exponent is $P$ and $Le=1+tP$, then necessarily
$$
                          c=\left(\frac{\prod B}{\prod A}\right)^e.
$$
Finite product covariance, decoding, uniqueness and the requirement
to verify this candidate's exact image are Lean-checked in
OddMaskAlignment. For odd $L$ in the units modulo $2^k$ one may take
$P=2^{k-1}$ and invert $L$ modulo $P$.

Products over succinct interval unions also admit polynomial
acquisition. Separate physical residues $4u+1$ and $4u+3$, writing
the latter as $-(1+4(-u-1))$. On $1+4\mathbb Z_2$, use the truncated
logarithm and exponential modulo $2^k$. The logarithm uses terms
$$
             \frac{(-1)^{i+1}4^i}{i}\sum_u u^i,\qquad 1\le i<k.
$$
Their valuations are at least $2i-v_2(i)$; higher terms vanish.
Power sums follow from
$$
 (j+1)S_j(a)=a^{j+1}
                -\sum_{i<j}\binom{j+1}{i}S_i(a).
$$
Compute $S_j$ to precision
$k+v_2(k!)-v_2((j+1)!)$. Before division by $j+1$, this retains
every necessary power of two; only its odd part is inverted.
The exponential similarly starts with
$k+v_2((k-1)!)$ bits of precision and drops $v_2(i)$ at its
$i$th division. All working integers have $O(k)$ bits.
The usual inverse logarithm/exponential identities on
$4\mathbb Z_2$ and $1+4\mathbb Z_2$ justify the truncations.
For $r$ interval pieces, a conservative schoolbook bound is
$O((r+1)k^4)$ bit work and $O(k^2+rk)$ working bits.
These acquisition and precision arguments are ordinary proofs.
The next section supplies a faster alignment procedure that also
handles even cardinalities and does not require these products.

## 109. All exact alignments from one sparse boundary

Let $A,B$ be canonical interval unions on the odd-index circle
$\mathbb Z/P\mathbb Z$, $P=2^{k-1}$. Write
$c=2u+1$, so multiplication by $c$ acts as
$f_u(j)=(2u+1)j+u$. Equal cardinalities are necessary.
In the integer group ring $\mathbb Z[X]/(X^P-1)$ put
$$
 D_A=(1-X)A(X),\qquad D_B=(1-X)B(X),
$$
using the indicator polynomials only for the proof. An interval
$[l,h)$ contributes $X^l-X^h$; the algorithm stores boundaries,
not all mask points. Define the sparse polynomial
$$
 F_u=(1-X^{2u+1})D_B-X^u(1-X)D_A(X^{2u+1}).
$$
Then, under equal cardinality,
$$
                              cA=B\quad\Longleftrightarrow\quad F_u=0.
$$
For sufficiency let $D=B(X)-X^uA(X^{2u+1})$.
The displayed expression is $(1-X)(1-X^{2u+1})D$.
Both shifts are transitive permutations, since $2u+1$ is odd.
Vanishing mixed difference first makes a first difference constant;
its coefficient sum is zero, so its integer constant is zero.
The remaining difference then makes $D$ constant, and
$\sum D=|B|-|A|=0$ forces $D=0$.
The finite integer kernel with explicitly supplied transitivity is
Lean-checked in IntegerMixedDifference. Cyclic instantiation and
sparse acquisition are ordinary arguments. Integer coefficients are
essential: zero-sum constants need not vanish in characteristic two.

For a boundary term $e_qX^q$ of $D_B$, the two terms of $F_u$ have
weights $e_q,-e_q$ and exponents $q,2u+q+1$. A boundary term
$d_pX^p$ of $D_A$ contributes weights $-d_p,d_p$ at
$(2p+1)u+p$ and $(2p+1)u+p+1$. There are at most
$4(r_A+r_B)$ terms, all with affine exponents in $u$.

Suppose both masks are proper and nonempty. Choose one positive
canonical boundary $X^b$ of $D_B$. If $F_u=0$, this positive term
must meet a negative term at the same exponent. Distinct constant
boundaries of $D_B$ cannot meet it. The remaining possibilities are:

* a negative shifted $D_B$ term, giving
  $2u+q+1=b\bmod P$; there are $r_B$ such terms and at most two
  solutions per term;
* a negative transformed $D_A$ term, giving an equation with odd
  coefficient $2p+1$; there are $2r_A$ such terms and exactly one
  solution per term.

Consequently at most $2(r_A+r_B)$ raw candidates contain every
alignment. Acquire them by linear congruences, remove duplicates,
and test each candidate by grouping equal exponents in $F_u$ and
summing their integer weights. The exact kernel criterion makes
this test both necessary and sufficient. The case $P=2$ still has
at most two solutions to a slope-two equation; for $P=1$ there
are no proper nonempty masks. Equal empty or full masks admit every
unit, represented by one residue class. Unequal cardinalities
admit none.

The positive-anchor collision, coverage by supplied candidate sets and
their union-size bound are Lean-checked in NegativeCollisionCover.
The particular modular root bounds and the complete acquisition
algorithm above remain ordinary proofs.

Each candidate uses $O(k)$-bit arithmetic and a sort of
$O(r_A+r_B)$ terms. For canonical masks,
$\log(r_A+r_B+2)=O(k+1)$. Thus all exact alignments are acquired in
$$
 O\bigl((r_A+r_B+1)^2(k+1)^2\bigr)\text{ bit work},
 \qquad O\bigl((r_A+r_B+1)(k+1)\bigr)\text{ working bits}.
$$
Noncanonical input reading and normalization are charged separately;
an expanded verification transcript also pays its written size.
The acquired list supplies exact counting, ranking and unranking.
Uniform selection from it requires no inverse-density search in the
ambient group.

The accepted scales have an even smaller intrinsic profile. If
$c_0A=B$, every alignment lies in $c_0H$, where $H$ stabilizes $A$.
For $k\ge2$, put $J=H\cap(1+4\mathbb Z)$ modulo $2^k$.
If $J$ is nontrivial, choose $g\in J$ minimizing
$s=v_2(g-1)$. Repeated squaring gives
$v_2(g^{2^t}-1)=s+t$, so its powers exhaust all units congruent
to one modulo $2^s$. Minimality forces $J$ to equal that subgroup.
If $J$ is trivial take $s=k$. Reduction modulo four shows that $H$
is one or two cosets of $J$. Thus the alignment set is one or two
equal-depth odd residue classes.

Writing $R=|J|=2^{k-s}$, invariance under $J$ makes the mask's
odd-index word repeat with period $2^{s-1}$, exactly $R$ times.
A proper nonempty periodic word has at least $R$ cyclic runs.
Since the commutative unit group gives $A$ and $B$ the same
stabilizer, their numbers of cyclic runs both bound $R$. Hence
$$
                      \#\{c:cA=B\}\le2\min(r_A,r_B).
$$
Empty/full masks are excluded from this last bound; their complete
scale set already has a one-class description. These subgroup and
run-count arguments are ordinary proofs and are not needed for the
candidate acquisition algorithm.

Every acquired alignment evaluates its entire inverse rectangle by
$$
 K_M(N;A,cA)=\#\{a\in A:a^2=c^{-1}N\bmod M\}\bmod2.
$$
Roots and mask membership have polynomial cost. This establishes a
polynomial evaluator for alignable interval-union rectangles, with
alignment itself acquired. Arbitrary rectangles may have no such scale.
Their decomposition into useful matched pieces, and the retained
remainder, are the next mathematical objects to control.

## 110. Expected visited size for the new primitive

The deterministic acquisition bound does not require every seed of a
larger contraction to have a small representation. Fix $N$ and consider
an exact, almost-surely terminating construction. Let
$$
 S_N=\sum_{v\text{ actually acquired}}(1+r_v),
$$
where $r_v$ measures all supplied interval pieces for the charged
operation; repeated work has separate occurrences. Include source
construction, changed decompositions and terminal readout in this
accounting, with polynomial bounded-input algorithms for each.
Suppose $\mathbb E[S_N]\le P(n)$ for a supplied polynomial $P\ge1$,
and all word widths are polynomial in $n$.

Cap the accumulated size at $B=\lceil2P(n)\rceil$. Markov's
inequality retains at least half the exact executions. Before an
overflow, every supplied representation has size at most $B$.
The alignment primitive of Section 109 takes polynomial work in
$n,B$, including acquisition and verification. The same must hold
for every other primitive and for completing or detecting an overflow
operation. At most $B+1$ charged operations occur in one trial.
Thus a full capped trial costs a polynomial $Q(n,B)$, and independent
restarts have expected work at most $2Q(n,B)$.

This uses a first moment of total visited size, without substituting
$\mathbb E[r_v]$ into a quadratic cost formula. The cap bounds the
actual sizes before the costly operations. The finite cap and retry
algebra is already Lean-checked in VisitedProfileCap; the arithmetic
mean bound and exact execution coupling are supplied hypotheses.
If the ideal construction succeeds with probability $s_N$ rather
than almost surely, the retained success mass is at least
$s_N-P(n)/B$, and an acquired inverse-polynomial lower bound for
$s_N$ gives the corresponding cap and restart theorem.

The unresolved structural statement is therefore precise: construct
the needed factor-prefix decomposition and complete readout with a
polynomial first moment of the charged visited representation size,
or prove a suitable conditional progress law. Rare large intermediate
profiles are compatible with this target.

## 111. Sparse elimination of the negation extension

The dense span test of Section 107 can be replaced by an exact sparse
parameterization of that same augmented menu. The issue is whether
reflection's forced phases can constrain lower parameters. In this
interval geometry, the apparent extra lower equations are already
consequences of the completed lower negation menu.

Let $A,B$ have odd extrema $a_0,a_1,b_0,b_1$ in the lower half
of $M=2H$. Their product-span widths and those of their reflection are
$$
 W=a_1b_1-a_0b_0,\qquad
 W'=(H-a_0)(H-b_0)-(H-a_1)(H-b_1).
$$
Writing $\Delta_A=a_1-a_0$ and $\Delta_B=b_1-b_0$ gives
$$
                         W+W'=H(\Delta_A+\Delta_B).
$$
A span with odd endpoints and width at least $2H-2$ contains every
odd residue modulo $2H$. If each reflected rectangle excludes some
phase, then $W,W'\le2H-4$, and hence
$H(\Delta_A+\Delta_B)\le4H-8<4H$.
The diameters are nonnegative and even, so
$\Delta_A+\Delta_B\le2$. Thus one axis is a singleton and the
other has at most two consecutive odd points.

The width identity and the small-rectangle conclusion from the supplied
width bounds and even diameters are Lean-checked in ReflectedSpanBound.
The modular exclusion premise and the following full-menu argument are
ordinary proofs.

Suppose now that opposite phases are excluded in the reflected pair.
When both axes are singletons, their products agree modulo $2H$,
so the two exclusions imply the lower singleton product is excluded
modulo $H$. Otherwise, after transposition, write
$A=\{a\}$ and $B=\{b,b+2\}$.
The reflected span has the same endpoint residues as $[ab,a(b+2)]$
in reverse order. Each endpoint lies in both top spans. The opposite
exclusions therefore imply
$$
                    ab,\ a(b+2)\not\equiv N\pmod H.
$$
If the lower grid splits the two-point axis, both resulting singleton
entries are directly product-zero. If it remains a cell, move both
axes to lower-half representatives modulo $H=2Q$, transporting the
target phase. The representative spans have lengths $2a_*$ and
$2(Q-a_*)$ and the same endpoints in reverse order. They are
complementary cyclic arcs. The transported target is not an endpoint,
so one span excludes it; lower negation then forces the other entry
to zero as well. At modulus four the two-point mask splits at the
required half-turn cut; modulus two is direct. Thus the forced
equation $L_P=0$ already belongs to the lower augmented menu.

Root-fixed pairs also impose no new lower constraint. If
$B=H-A$, the two prescribed root parities sum to the roots of
$a^2=-N\bmod H$ in the projected $A$. For any lower union
$U=\bigsqcup_i C_i$, simultaneous negation and transposition give
$$
                    K_H(N;C_i,-C_j)=K_H(N;C_j,-C_i).
$$
Off-diagonal entries cancel in the sum over $i,j$; the diagonals
are the supplied negative-mask root parities. Hence the lower menu
already proves the root identity for the whole refined union $U$.
This verifies the full lower compatibility of the top constants.

Reflection has at most one individually fixed interval cell.
Consequently a distinct unordered pair is self-reflected exactly
when $B=H-A$, where roots determine it. For each remaining
two-member reflection orbit, combine the product-zero flags from
both members. If neither phase is excluded, introduce one fresh
independent bit $z$ and set both phase-zero values to $z$, both
phase-one values to $z+L_P$. If one phase is excluded, it is zero
and the other equals $L_P$. If both phases are excluded, all four
values are zero; the preceding argument proves $L_P=0$ below.

Together with the existing diagonal roots and symmetry reconstruction,
these rules extend every lower formal solution. Rows and columns still
follow from the lower rows because each target orbit contributes
$a_P+b_P=L_P$. Conversely, every solution determines its fresh
bits at the unexcluded two-member reflection orbits. This is a
bijective parameterization of the entire augmented equation menu,
with independent fresh bits across widths.

To compile an output, first sum its coefficients over the two
reflected pairs, obtaining $\alpha,\beta$. The unchanged local
rewrite
$$
                    \alpha a+\beta b
                        =(\alpha+\beta)z+\beta L_P
$$
then sends one rectangular update to the finer lower grid.
Forced cases use their corresponding zero or root values.
Thus the $O(G+J)$ update count and $O(G)$ cell visits of
Section 105 remain valid. Two root towers, for $N$ and $-N$,
provide all constants, giving the same conservative bit bound
$$
 \widetilde O\bigl((G+J+1)(m+q+1)^2+m^4\bigr)
$$
plus input reading. A local transcript retains the at-most-two-cell
exceptional zero argument and the refined-union root cancellation;
it need not expand a dense dual vector over the original equations.
An output is determined exactly when its remaining fresh coefficients
vanish. This is sparse completeness for the stated enlarged menu;
arbitrary additional scale relations require their own analysis.

## 112. Weighted reflection readout before Cartesian expansion

The preceding symmetry can be recognized on whole masks before acquiring
the Cartesian grid. Assume $k\ge2$ and split the masks into lower-half pieces
$A=A_0\sqcup(A_1+H)$ and $B=B_0\sqcup(B_1+H)$, where $M=2H$.
With $U=A_0\triangle A_1$ and $V=B_0\triangle B_1$, bilinearity and
the complementary-lift equation give
$$
 K_M(N;A,B)=K_M(N;U,V)
             +K_H(N;A_0,B_1)+K_H(N;A_1,B_0).
$$
The two lower terms remain part of the expression. The upper term has
a useful weighted generalization.

Assume $k\ge3$, let $D$ be the lower-half odd points, and put
$\tau a=H-a$. For an arbitrary weight
$Q:D\times D\to\mathbb F_2$, define
$S(a,b)=Q(a,b)+Q(b,a)$.
If $S(\tau a,\tau b)=S(a,b)$, then
$$
 \sum_{a,b\in D}[ab=N\bmod M]Q(a,b)
 =
 \sum_{\substack{a\in D\\a^2=N\bmod M}}Q(a,a)
 +
 \sum_{\substack{a\in F\\a^2=H-N\bmod M}}S(a,\tau a),
$$
where $F$ is the odd part of $[0,H/2)$.

To prove this, use the disjoint decomposition $D=F\sqcup\tau F$.
On $F^2$ the two resulting weights are
$$
 d(a,b)=Q(a,b)+Q(\tau a,\tau b),\qquad
 e(a,b)=Q(a,\tau b)+Q(\tau a,b).
$$
The hypothesis makes both weights symmetric. Their product kernels
are respectively $[ab=N]$ and $[a\tau b=N]$, also symmetric.
Transposition cancels all off-diagonal contributions in characteristic
two. The first surviving diagonal has $a^2=N$ and combines the
two reflected root weights. The second has
$a(H-a)=N$, equivalently $a^2=H-N$, with weight $S(a,\tau a)$.
This proves the formula. At most eight modular root candidates are
needed before domain and mask filtering.

Weighted involution cancellation, the symmetric-matrix diagonal sum
and the finite two-sheet contraction with supplied symmetric kernels
are Lean-checked in WeightedSymmetricReadout. The arithmetic
quarter-domain realization, root acquisition and the representation
bounds below remain ordinary proofs.

For a single rectangle, a particularly small sufficient test is
stability of the binary mask span $\langle U,V\rangle$ under $\tau$.
Dependent masks already give zero or an ordinary diagonal root count.
For independent stable masks the involution on this two-dimensional
space is the identity, exchange, or one of the two shears. Writing
$R_t(W)$ for the parity of roots of $w^2=t\bmod M$ in $W$, these
give respectively
$$
 0,\qquad R_{H-N}(U),\qquad
 R_N(V)+R_{H-N}(V),\qquad R_N(U)+R_{H-N}(U).
$$
For the first shear, $\tau U=U$ and $\tau V=V+U$, so
$U=V+\tau V$ and the formula follows directly by bilinearity.
In the identity case simultaneous reflection acts freely on solution
pairs, giving zero. Four membership columns
$U,V,\tau U,\tau V$ on their common one-dimensional endpoint atoms
test all these cases in a linear number of atom visits.

This family includes unequal-cardinality masks: take $V$ to be the
first physical quarter and $U=V\sqcup\tau V$ the whole lower half.
For every $k\ge4$,
$$
 K_M(N;U,V)=[N\equiv1\pmod8]+[N\equiv7\pmod8].
$$
No unit aligns these two whole masks, since their cardinalities differ.
The joint reflection relation nevertheless reads the count.

For several rectangles, preserve the separate output coordinates:
$$
 Q_o(a,b)=\sum_{i=1}^R\alpha_{o,i}1_{U_i}(a)1_{V_i}(b).
$$
Acquire the common one-dimensional atoms of all masks and their
reflections, including gaps. With $E$ atoms, let
$B\in\mathbb F_2^{E\times d}$ be a full-column-rank basis of these
$4R$ columns, and retain their coordinates
$u_i,v_i,\bar u_i,\bar v_i$. For each output form
$$
 C_o=\sum_i\alpha_{o,i}
       (u_iv_i^T+v_iu_i^T+
        \bar u_i\bar v_i^T+\bar v_i\bar u_i^T).
$$
The matrix of $S_o+S_o\circ(\tau,\tau)$ is $BC_oB^T$.
A left inverse of $B$ proves that it vanishes exactly when $C_o=0$.
Consequently a zero matrix certifies the whole weighted readout;
different terms may cancel even when none passes an individual test.
This construction does not combine distinct requested answers.

A conservative bound is $O(ERd+qRd^2)$ binary field operations,
where $d\le\min(E,4R)$, plus endpoint, root and index arithmetic.
The shared basis, coordinates and output matrices use
$O(Ed+Rd+qd^2+qR+Ek)$ payload bits, with metadata charged separately.
The root points and their membership evaluations can be shared across
outputs. This avoids an $E^2$ Cartesian expansion for the certified
family. It supplies an acquisition shortcut within the negation menu;
all lower obligations and failed symmetry tests remain charged.

## 113. A polynomial catalogue for every cell-union alignment

Fix a partition of the entire odd-index circle into $E$ nonempty
interval cells, with $E$ distinct cyclic endpoints modulo
$P=2^{k-1}$. Include all gaps and split wrapped cells at zero if
needed. Let $\mathcal W$ consist of all $2^E$ cell unions.
The exact alignment construction of Section 109 extends to this whole
family without enumerating its masks.

For any proper nonempty $B=cA$ with $A,B\in\mathcal W$, its positive
target boundary $b$ is among the supplied endpoints. The anchor
argument puts $c=2u+1$ among the solutions of
$$
 2u=b-q-1,\qquad
 (2p+1)u=b-p,\qquad
 (2p+1)u=b-p-1\pmod P,
$$
for supplied endpoints $b,q,p$. Enumerate all such endpoint pairs,
without choosing masks or signs. The slope-two equations supply at
most two candidates each and the odd-slope equations one each.
Thus at most $4E^2$ raw candidates cover every nonconstant alignment.
The sole-unit case $P=1$ is direct. Empty and full masks supply only
zero and the known whole-domain permutation-count row, independent
of scale.

For a fixed candidate $c$, construct a bipartite graph on source and
target copies of the cells. Its edge $(i,j)$ means
$cA_i\cap A_j\ne\varnothing$, acquired by an affine modular interval
count. In odd indices the multiplier is the supplied odd $c$ and
the offset is $(c-1)/2$; the Euclidean floor-sum counter therefore
applies. Each vertex has positive degree.

For a connected component $C$, let $U_C$ and $V_C$ be its source
and target cell unions. Then $cU_C=V_C$. More generally, a pair of
cell unions is aligned exactly when its source and target selection
bits agree along every graph edge. These bits are therefore constant
on connected components. All aligned pairs are precisely
$$
 A=\bigsqcup_{C\in J}U_C,\qquad
 B=\bigsqcup_{C\in J}V_C,
$$
for component subsets $J$. The graph encodes all those choices.

Lift the roots of the single target $c^{-1}N\bmod M$ once, and
locate their source components to acquire every
$r_C=\#\{a\in U_C:a^2=c^{-1}N\bmod M\}\bmod2$.
The generating equations for this scale are
$$
 K_M(N;U_C,V_C)=r_C,
$$
and, for distinct $C,D$,
$$
 K_M(N;U_C,V_D)+K_M(N;U_D,V_C)=0.
$$
The cross equation follows by applying the root identity to
$U_C\sqcup U_D$ and adding the two individual identities.
Equivalently, the product-preserving map
$(a,b)\mapsto(c^{-1}b,ca)$ exchanges the two cross rectangles.

For an arbitrary component subset, expand its rectangle bilinearly:
the diagonal terms are the individual root rows and the off-diagonal
terms are the cross rows. Their sum is the full aligned-union root
identity. Conversely every generating row is a combination of
one-component and two-component union identities. Thus the two
families have exactly the same row span. Candidate coverage and the
constant-mask row extend this equality over every unit scale.

There are $O(E^2)$ candidate scales and $E^2$ graph edges to test
for each. The conservative interval-count bound gives
$O(E^4(k+1)^3)$ graph-acquisition bit work, plus endpoint and index
bookkeeping; shared root acquisition fits this bound. For each scale,
every cell-variable occurrence belongs to exactly one generating
row, indexed by the unordered pair of its source and target
component labels. Hence there are only $E^2$ raw incidences per
scale, and $O(E^4)$ over the entire catalogue.

There are at most $E^2$ unknown cell parities and $O(E^4)$ rows.
Streaming dense elimination has the conservative bound $O(E^8)$
binary field operations and $O(E^4)$ basis coefficient bits.
For $q$ supplied dense outputs their span tests add at most
$O(qE^4)$ field operations. Any retained expanded provenance or
proof DAG has a separate charged size; basis storage alone does not
bound it.

This acquires the complete finite menu of whole-mask scale relations
inside the supplied cell algebra, despite its exponentially many
masks. Rows, columns, product exclusions and inter-width lifts can
be retained alongside it. Arithmetic completeness on factor-prefix
queries, and a bound on the total acquired partitions or their
expected visited sizes, remain the next quantitative statements.

## 114. Equal dyadic cells need only the four symmetry scales

The complete catalogue has a useful specialization that distinguishes
acquisition from new information. Let $E=2^s$, $M=2^k$,
$P=M/2$, $L=P/E$ and $D=2L=M/E$, with
$k\ge\max(2s,s+2)$. Partition the odd indices into the equal cells
$[iL,(i+1)L)$. For this family, the entire cell-union alignment
span of Section 113 is already generated by
$$
                              1,\ -1,\ 1+M/2,\ -1+M/2.
$$

For $s\ge1$, every endpoint is a multiple of the even integer $L$,
so the slope-two candidate equations have odd right sides and no
solutions. For endpoints $p=iL$, $b=jL$, reduction modulo $P$
gives
$$
 (2p+1)^{-1}(b-p)=b-p,\qquad
 (2p+1)^{-1}(b-p-1)=b+p-1.
$$
Here $2pb$ and $2p^2$ vanish modulo $P$, and the inverse truncates
to $1-2p$. The catalogue is therefore exactly
$c=1+tD$ and $c=-1+tD$, for $t\bmod E$.

Write a physical point in cell $i$ as $a=iD+r$, with odd
$1\le r<D$. Since $D^2=0\bmod M$, the two target cell labels are
$$
                  j=i+tr,\qquad j=-i-1+tr\pmod E.
$$
At $t=0$ they give the two perfect matchings. Otherwise let
$v=v_2(t)<s$ and $h=2^{v+1}$. The condition $D\ge E$ ensures
that $r$ visits every odd residue modulo $E$. The components are
the complete bipartite graphs between source labels $i=a\bmod h$
and target labels $j=a+2^v\bmod h$ in the plus case, or
$j=-a-1+2^v\bmod h$ in the minus case. Thus there are at most
$2(s+1)$ distinct graph patterns.

When $v=s-1$, $t=E/2$ and the scale is one of the other two
displayed symmetries. When $v\le s-2$, each component union is
invariant under the half-turn $a\mapsto a+M/2$, since its
cell-label modulus $h$ divides $E/2$. Simultaneous half-turn
preserves the product and freely pairs every component rectangle.
All those rectangle parities are therefore zero; root constants
also vanish by pairing each root with its half-turn.

These are already consequences of the four-scale equations.
The $c=1$ cross rows give transposition, and the $c=1+M/2$ cross
rows give
$x_{i,j+E/2}=x_{j,i+E/2}$. They imply simultaneous half-turn
covariance, with antipairs covered by transposition and diagonals
by equal paired root constants. Summing that covariance over each
invariant component rectangle gives its zero row. Every other
catalogue row is therefore in the four-scale span, proving the
claimed equality. For $E=1$ only constant masks occur; for $E=2$
the catalogue already has only the four displayed scales.

Nonuniform partitions can have additional alignments. For example,
refine at the endpoints of $B=[0,P/4+1)$ and its three preimage
bands under $j\mapsto3j+1\bmod P$. The two masks belong to that
cell algebra and are uniquely aligned by $c=3$ for $k\ge4$.
Whether its equation adds an independent row to a chosen existing
menu requires a separate span comparison. The dyadic theorem does
not apply to those nonuniform endpoints, to arbitrary refinements,
or to other exact representations.

## 115. Random compression with an exact kernel certificate

The conservative $O(E^8)$ elimination bound in Section 113 can be
replaced by expected $O(E^6)$ binary operations while preserving the
complete acquired equation span.

The exact kernel certificate with supplied spanning columns is
Lean-checked in `CompressedKernelCertificate`. Acquiring those columns,
row-space duality, the probability calculation and the cost bounds below
are ordinary proofs.

Include the constants as a final column and write the acquired matrix
as $A\in\mathbb F_2^{R\times v}$, where $v=E^2+1$.
The number of rows and nonzero incidences are both $O(E^4)$.
Choose $t=v+2$, sample an independent uniform binary matrix
$S\in\mathbb F_2^{t\times R}$, and form $B=SA$.
Reduce $B$ and obtain a full basis $Z$ of its right kernel.
Accept exactly when the sparse product $AZ$ vanishes.

We always have $\ker A\subseteq\ker B$. The accepted check
gives the reverse inclusion because the columns of $Z$ span
$\ker B$. Equal kernels imply equal row spaces over the finite
dimensional coordinate space. Thus an accepted result has exactly
the original affine equations, including their constants. All
requested output span tests and determined values are preserved.

Let $r$ be the rank of $A$. For each fixed nonzero vector $y$ in
its image, the entries of $Sy$ are independent uniform bits, so
$\Pr(Sy=0)=2^{-t}$. A union bound over the $2^r-1$ nonzero
image vectors gives
$$
 \Pr(\ker B\ne\ker A)
 \le(2^r-1)2^{-t}<\tfrac14.
$$
Fresh sketches therefore require fewer than $4/3$ attempts in
expectation on every fixed matrix. Failed attempts are detected
by the exact kernel test and yield no claimed completed span.

For each nonzero $A_{ij}$, XOR the $t$-bit column $S_{*,i}$
into $B_{*,j}$. With $z$ nonzero incidences, forming $B$ costs
$O(t(R+z))$, including generation of the independent random bits.
Reduction and kernel acquisition cost $O(v^3)$; the sparse test
$AZ=0$ costs $O(zv)$. Hence the expected elimination bound is
$$
                 O\bigl(v(R+z)+v^3\bigr)=O(E^6).
$$
Graph and root acquisition occur only once. Including $q$ output
span tests, the full bound becomes
$$
             O\bigl(E^4(k+1)^3+E^6+qE^4\bigr),
$$
with input and index bookkeeping charged as in Section 113.
Keep the sketch matrix and elimination combinations over its
$t$ rows as a shared certificate, using $O(vR+v^2)=O(E^6)$
coefficient/provenance bits. Expanding intermediate combinations
into original-row coordinates would forfeit the improved work bound.

For an outer attempt making at most $B_0\ge1$ calls, allow
$\ell=\lceil\log_4(4B_0)\rceil$ sketches per call. The chance
of any cap is at most $B_0 4^{-\ell}\le1/4$, while every
attempt now has polynomially bounded work. If fresh inner coins
do not change the ideal outer path and completed calls return
canonical row spaces, this bound holds conditional on each ideal
path. It therefore preserves at least three quarters of any
specified successful path family, including one of small probability.
The remaining requirement is an effective arithmetic family of
partitions with the required expected total size and readout.

## 116. Only successful constructions need a small mean profile

The first-moment criterion in Section 110 can be weakened when an
ideal construction may fail or diverge. Fix $N$ and let $G$ be
the event of finite, verified exact completion, with probability
$s>0$. On that event let $S$ denote the complete visited-size
ledger. Define it to be zero elsewhere for the following expectation:
$$
                         M_+=\mathbb E[\mathbf1_G S].
$$
For $B>0$,
$$
 \Pr(G\land S\le B)\ge s-M_+/B,
$$
because $B\Pr(G\land S>B)\le M_+$. In particular,
$$
 \mathbb E[S\mid G]\le P(n),\qquad B\ge2P(n)
 \quad\Longrightarrow\quad
 \Pr(G\land S\le B)\ge s/2.
$$
There is no size-moment hypothesis on failing seeds. The cutoff
does not need the extra factor $1/s$ of an unconditional-moment
bound. The finite rational weighted inequalities, and the separate
supplied-work retry bound below, are Lean-checked in
`SuccessWeightedProfileCap`.

For an algorithmic consequence, supply an unconditional public attempt
that returns verified exact answers or an inconclusive result, preserves
every successful ideal path with $S\le B$, and costs at most
$Q(n,B)$ on every outcome. Work and allocation guards must bound
failed acquisitions as well. Small output descriptors alone do not
imply that obtaining those descriptors is cheap.

For a computable lower bound $0<\sigma(n)\le s$, fresh attempts
then have expected total work at most
$$
                            2Q(n,B)/\sigma(n).
$$
The attempt never tests $G$ in advance and never samples from the
distribution conditioned on $G$. It uses ordinary seeds, exact
completion checks and public guards. Within-attempt cost and success
may be correlated. Polynomial $P,Q,1/\sigma$ therefore suffice,
even if unsuccessful ideal executions have no finite mean size.

For shared tensors, $S$ may charge each acquired and retained object
once and every request, update, failed acquisition and readout when
it occurs. Canonical keys, output coordinates and certificates belong
to that accounting. Expected acquisition decomposes by discovery:
$$
 \mathbb E\sum_{v\in D}A_v
 =\sum_v\Pr(v\in D)\,\mathbb E[A_v\mid v\in D],
$$
with an analogous occurrence sum for uses. For countably many
nonnegative terms this follows by monotone convergence. Shared objects
can make the sum smaller than an unfolded expression tree, while
all actual uses remain charged. Neither uniform sampling of prefixes
nor independence between discovery and size is required.

For nonlinear processing, bound its actual mean charge or use the
cap argument. A small mean cell count alone cannot be substituted
into the sixth-power elimination bound of Section 115. The successful
visited-size criterion provides an explicit way to use a first moment
without making that substitution. Its remaining arithmetic premises
are the successful profile bound and an adequate success probability
for the actual construction on every fixed input.

The bounded inner sketches of Section 115 fit this interface by their
conditional coupling. They retain at least three quarters of each
successful capped ideal path. Combined with the half-mass profile cap,
this gives success at least $3\sigma(n)/8$ and expected work at most
$8Q(n,B)/(3\sigma(n))$, when $Q$ includes those bounded sketches
and all other guarded work. No additional profile moment is needed.

## 117. A new alignment equation for five source prefixes

The complete alignment catalogue supplies strictly more information
than the four involutive scales on a fixed, constant-size partition.
The separation persists under every refinement representing the same
masks. This is a statement about those alignment equations; additional
product exclusions, row/column counts and inter-width lifts are outside
the comparison.

Let $M=2^k$, $P=M/2$, $k\ge5$, and use odd indices $j$ for
physical residues $2j+1$. Set
$$
 B=[0,P/4+1),\qquad A=\{j:3j+1\bmod P\in B\}.
$$
Physical multiplication by three carries $A$ onto $B$. There are
three source bands:
$$
 A=[0,b_0)\sqcup[a_1,b_1)\sqcup[a_2,b_2),
$$
where
$$
 b_0=\lceil P/12\rceil,\quad
 a_1=\lceil(P-1)/3\rceil,\quad b_1=\lceil5P/12\rceil,\quad
 a_2=\lceil(2P-1)/3\rceil,\quad b_2=3P/4.
$$
They follow by solving $tP\le3j+1<tP+P/4+1$ for
$t=0,1,2$. All endpoints, including those of $B$ and the full
circle, define at most seven cells and have $O(k)$ bits.
In the kernel and root formulas, the same mask letters denote their
corresponding physical odd residues.

Put
$$
 H_4=\{1,-1,1+M/2,M/2-1\},\qquad y=M/8+1,
$$
and form the eight ordered points
$$
                   \mathcal O=\{(g,gy),(gy,g):g\in H_4\}.
$$
The four-element group $H_4$ consists of involutions. The orbits
of $1$ and $y$ are distinct: each has exactly one representative
in physical $B=\{1,3,\ldots,M/4+1\}$, respectively $1$ and
$y$. Their other representatives are outside that interval, as the
inequalities with $M=8D$, $D\ge4$ show. Thus the eight ordered
points are distinct.

For each $s\in H_4$, the map $T_s(a,b)=(sb,sa)$ permutes
$\mathcal O$ without fixed points and preserves every aligned
rectangle $U\times sU$. Its coefficient pairing therefore vanishes:
$$
       \sum_{(a,b)\in\mathcal O}[a\in U][b\in sU]=0\pmod2.
$$
This annihilates all four-scale alignment rows and their linear
combinations; the whole-domain row also has pairing zero. Aggregate
these eight point indicators into any partition's cell-pair coordinates.
The resulting homogeneous witness remains valid under refinement.

In contrast, the only point of $\mathcal O$ in $A\times B$ is
$(1,y)$. Target membership forces $g=1$ in either orientation;
$1\in A$ because $3\in B$, whereas $y\notin A$ because
$3y=3M/8+3$ lies beyond $B$ and below $M$. Hence the pairing
with this target row is one. It cannot lie in the four-scale span.
The finite orbit linearity, involutive cancellation, general span
obstruction and concrete interval inequalities are Lean-checked in
`OrbitAlignmentSeparation`; the dyadic realization and cell aggregation
above are ordinary proofs.

The complete catalogue does contain the target row, with value
$$
 K_M(N;A,B)=\#\{a\in A:a^2=3^{-1}N\bmod M\}\bmod2.
$$
Define ordinary source-prefix queries $F(t)=K_M(N;[0,t),B)$.
Their five-term sum
$$
             F(b_0)+F(a_1)+F(b_1)+F(a_2)+F(b_2)
$$
is exactly the newly determined target. Thus shared alignment yields
a new known linear combination of a constant-size prefix family.
It need not determine any specified individual prefix, and this family
is not identified with the factor-prefix boxes without a further
arithmetic argument.

## 118. Compact modular masks without interval-band expansion

The number of ordinary interval bands need not measure acquisition
cost. A mask such as $[3^h x\bmod 2^k\in I]$ retains a short
modular descriptor even when its interval expansion is large. Its
generating polynomial can be evaluated exactly in polynomial work.
This evaluates the supplied mask, not an arbitrary inverse-kernel count.

For nonnegative integer parameters with $m>0$, define
$$
 G(n,m,a,b;X,Y)=\sum_{i=0}^{n-1}X^iY^{\lfloor(ai+b)/m\rfloor}.
$$
Write $a=qm+a_0$, $b=rm+b_0$, with remainders below $m$.
Then
$$
 G(n,m,a,b;X,Y)=Y^rG(n,m,a_0,b_0;XY^q,Y).
$$
The empty sum is zero; slope zero gives a geometric polynomial.
For $n>0$, $0<a<m$, $0\le b<m$, put
$H=\lfloor(a(n-1)+b)/m\rfloor$. The first index with floor
value at least $j+1$ is
$$
 \ell_j=\left\lfloor\frac{mj+m-b+a-1}{a}\right\rfloor.
$$
Expand $Y^r=1+(Y-1)\sum_{j<r}Y^j$ and sum the corresponding
suffixes in $i$. This gives the polynomial identity
$$
 (1-X)G(n,m,a,b;X,Y)
 =1-X^nY^H+(Y-1)G(H,a,m,m-b+a-1;Y,X).
$$
There is one recursive child and the moduli follow the Euclidean
algorithm. For parameters of $O(k)$ bits the recursion has $O(k)$
frames and uses $O(k)$-bit quotients and exponents at each frame.
The finite weighted identity and its actual natural-floor threshold
substitution are Lean-checked in `WeightedFloorRecurrence`, over any
commutative coefficient ring, including the empty-sum case. The
algorithmic and field-evaluation bounds below are ordinary proofs.

The resulting rational expression has $O(k)$ denominator factors
$1-X^pY^q$. Each exponent pair is a row of the accumulated weight
changes $(X,Y)\mapsto(XY^j,Y)$ and $(X,Y)\mapsto(Y,X)$.
Their integer matrices are unimodular, so $(p,q)$ is primitive.

Denominator zeros do not require rejecting evaluation points. Over a
characteristic-two field of size at least four, choose
$\eta\notin\{0,1\}$ and, for nonzero supplied weights, substitute
$$
                    X=X_0(1+z),\qquad Y=Y_0(1+\eta z).
$$
A denominator factor vanishing at $z=0$ has linear coefficient
$p+\eta q$, one of $1,\eta,1+\eta$; it therefore has a simple
zero. If there are $L=O(k)$ factors, the full denominator has
vanishing order $r\le L$. Acquire the rational numerator and
denominator in the truncated ring through degree $L$. If their
coefficients at degree $r$ are $a_r,b_r$, with $b_r\ne0$, then
$$
                             G(X_0,Y_0)=a_r/b_r.
$$
Polynomial regularity proves this quotient formula, including
$a_r=0$. No division by a singular series occurs. Naive truncated
multiplication and binary powering give $O(k^4)$ field operations;
ordinary nonsingular evaluation uses $O(k^2)$. Retaining rational
pairs makes only one final field inversion necessary.

For example, with $d=c^{-1}\bmod M$, $b=dL\bmod M$, and
$n=U-L$, the pullback of an interval has generating value
$$
 \sum_{j=L}^{U-1}t^{dj\bmod M}
       =t^bG(n,M,d,b;t^d,t^{-M}).
$$
At $t=0$ use direct membership of residue zero. Affine offsets and
odd-only intervals change the initial offset and slope, without
enumerating the pulled-back bands.

Source-domain restrictions are also permitted. Let
$$
 W(n,m,a,b;t)=\sum_{i<n}t^i\left\lfloor\frac{ai+b}{m}\right\rfloor,
$$
mapping its integer coefficients into the field. Quotient extraction
uses geometric and index-weighted geometric sums. In the normalized
nonzero-slope case,
$$
 (1-t)W(n,m,a,b;t)
       =G(H,a,m,m-b+a-1;1,t)-Ht^n.
$$
At $t=1$ the integer Euclidean floor-sum recurrence applies; at
$t=0$ use the constant coefficient, with empty sums handled first.
The integer identity
$$
 [L\le u\bmod m<U]
 =\left\lfloor\frac{u+m-L}{m}\right\rfloor
  -\left\lfloor\frac{u+m-U}{m}\right\rfloor
$$
therefore evaluates a compact modular mask restricted to a supplied
source interval by two $W$ calls. Reflection transforms the interval
and affine coefficients, retaining a constant-size descriptor.
All shifted parameter bit lengths and source acquisition are charged.

## 119. Random identity tests for the compact weighted readout

Let $f_1,\ldots,f_R$ be supplied binary masks on $[0,M)$ with
the compact descriptors of Section 118, and set
$$
                   F_i(T)=\sum_{x<M}f_i(x)T^x\in\mathbb F_2[T].
$$
Every pointwise binary dependency is preserved by evaluation at a
field point. A nonzero binary combination has degree at most $M-1$.
For uniform $t\in\mathbb F_{2^D}$, a union bound consequently gives
$$
 \Pr(\text{any false dependency})
       \le(2^R-1)(M-1)/2^D.
$$
Expanding the evaluated values into $D$ binary coordinates permits
ordinary polynomial linear algebra. A sampled zero remains a
probabilistic identity decision; the generating-function evaluation
itself is exact, including singular points.

The weighted-reflection test can be cheaper. For each requested output
write $Q_o(x,y)=\sum_i\alpha_{o,i}1_{U_i}(x)1_{V_i}(y)$ on a
common index domain $[0,P)$, reflected by $\tau(x)=P-1-x$.
Its symmetrized reflection defect has generating polynomial
$$
 H_o(T,S)=\sum_i\alpha_{o,i}\bigl(
 F_{U_i}(T)F_{V_i}(S)+F_{V_i}(T)F_{U_i}(S)
 +F_{\tau U_i}(T)F_{\tau V_i}(S)
 +F_{\tau V_i}(T)F_{\tau U_i}(S)\bigr).
$$
The exact hypothesis in Section 112 is equivalent to $H_o=0$.
Its total degree is at most $2(P-1)$. At independent uniform field
points $t,s$, a nonzero defect vanishes with probability at most
$2(P-1)/2^D$: separate the possible zeros of its leading coefficient
in one variable, then bound the roots in the other. Thus for $q$
fixed outputs the probability of any false zero is at most
$$
                             2q(P-1)/2^D.
$$
No sampled shared basis or interval-cell expansion is required for
this sufficient test. On a true zero defect, the existing root formula
applies, and its root memberships can be evaluated directly in the
compact descriptors. Lower-width obligations remain explicit.

The field is also publicly constructible. Start with
$f_2(X)=X^2+X+1$ and repeatedly use
$$
                       Q(f)(X)=X^{\deg f}f(X+X^{-1}).
$$
If $f$ is monic irreducible with constant, linear and next-to-leading
coefficients one, then for a root $\alpha$ its inverse has absolute
trace one. Hence $z^2+z=\alpha^{-2}$ has no solution in its field.
A root $\beta$ of $T^2+\alpha T+1$ has twice the degree, since
$\alpha=\beta+\beta^{-1}$. It follows that $Q(f)$ is irreducible.
Reciprocity and coefficient inspection preserve the three coefficient
conditions. This gives degrees $D=2^r$, $r\ge1$.

The formula $Q(f)=\sum_i f_iX^{n-i}(X^2+1)^i$, with successive
powers updated by a two-place shift and XOR, constructs the coefficients
in $O(D^2)$ total bit work. Polynomial-basis multiplication costs
$O(D^2)$ and conservative powering-based inversion costs $O(D^3)$.
Thus each compact descriptor has the safe evaluation bound
$O(k^4D^2+D^3)$, plus its integer preparation. Choose the least
power of two at least the maximum of two and the required sampling
dimension; for required dimension at least two this increases it by
less than a factor two. Uniform $D$-bit strings
sample the field exactly, and the class of $X$ supplies the required
nonbinary perturbation element.

Families must be fixed before drawing their evaluation points. Adaptive
families use fresh points and an explicit conditional error allocation.
In a factorization wrapper, direct verification of the final proper
divisor ensures that an incorrect intermediate decision is never returned
as a factor. A polynomial expected restart bound still needs a proved
success or progress law for the resulting visited-query construction.
These algorithms remove the interval-band expansion cost of the stated
tests; they do not force the tested reflection identities to hold.

## 120. One compact tensor basis across all retained dyadic widths

Fix a top modulus $M=2^k$, $P=M/2$, and an odd numerator $N$.
A lower-width query at $m=2^\ell\mid M$, with odd numerator
$N_\ell$, has the exact lift
$$
 K_m(N_\ell;A,B)=K_M(N;\widehat A,\widehat B),\qquad
 \widehat B(b)=[N_\ell N^{-1}b\bmod m\in B].
$$
Here $\widehat A$ contains only the original representatives of $A$
below $m$. It is a literal source embedding. Each such source has one
top partner, and reducing that partner modulo $m$ proves the equality,
even for integer counts. Repeating $A$ periodically would change it.

For interval masks in odd indices, both lifted features have the form
$$
 f(2u+1)=[L\le au+b\bmod p<U],\qquad p\mid P.
$$
The source uses $p=P$; the target can use $p=m/2$. For a supplied odd
scale $c$, put $d=c^{-1}\bmod M$. Then $f(c^{-1}(2u+1))$ has
coefficients $ad$ and $a(d-1)/2+b$ modulo $p$. These descriptors stay
compact without expanding periodic bands. Fix the top width throughout
an attempt: lifting an already transformed mask to a still larger width
can introduce an extra intersection outside this single-predicate class.

Let $f_1,\ldots,f_R$ be the acquired features and let $C$ supplied
scales be fixed. Write $g_{c,i}(b)=f_i(c^{-1}b)$. Every root relation
obtained from a mask in the binary span of the original $f_i$ is in
the span of
$$
 D_{c,i}=f_i\otimes g_{c,i},\qquad
 B_{c,i,j}=f_i\otimes g_{c,j}+f_j\otimes g_{c,i}\quad(i<j).
$$
The first has known inverse-kernel sum
$\sum_{a^2=c^{-1}N}f_i(a)$; the second has sum zero.
Indeed the involution $(a,b)\mapsto(c^{-1}b,ca)$ cancels nonfixed
pairs, and expansion of $f=\sum_i z_i f_i$ gives all diagonal and
polar rows. Conversely the polar row is the sum of the diagonal rows
for $f_i+f_j$, $f_i$ and $f_j$. Thus at most
$J=CR(R+1)/2$ rows generate the complete stated menu, despite the
$2^R$ possible masks. The original-feature qualification matters:
root rows for the larger transported feature span require their own
scaled features.

Retain the $K\le(C+1)R$ original and transported features. Section 119
acquires one binary basis by exact generating-function evaluation in
$\mathbb F_{2^D}$, with failure probability less than $2^{K+k-D}$.
Choose $D$ as a power of two at least $\max(2,K+k+\eta)$.
On the good event, the acquired coordinate vectors $u_f\in\mathbb F_2^d$,
$d\le K$, represent actual independent functions. Their tensor products
are also independent: if $E$ is the conceptual evaluation matrix and
$LE=1$, then
$$
                    L(EZE^{\mathsf T})L^{\mathsf T}=Z.
$$
Neither exponentially tall matrix is constructed by the algorithm.
The recovery identity and injectivity of the two-index evaluation are
Lean-checked in `SharedTensorCoordinates`, with a supplied left inverse;
its existence for an independent finite feature family is used in the
ordinary basis argument above.
Consequently $u_f u_g^{\mathsf T}$ is a faithful $d^2$-coordinate
representation of every supplied tensor product. Binary elimination
acquires all root-row and target relations jointly, without an atomic
partition of the underlying domain.

If $T$ counts explicitly supplied target product terms and there are
$q$ requested outputs, a coarse bound is
$$
 K A(k,D)+O\bigl(DK^2+(J+T)d^2+(J+q)d^4\bigr),\qquad
 A(k,D)=O(k^4D^2+D^3),
$$
plus field construction, descriptor transport, modular roots, membership
tests and provenance. A shared XOR proof DAG needs at most
$O((J+q)d^2)$ nodes, whose indices and materialization remain charged.
Everything is polynomial in the acquired catalogue and target sizes.

True functional relations survive every sampled projection. A bad
sample can introduce extra dependencies, so positive readouts remain
probabilistic until covered by the error bound. Families are fixed
conditional on the preceding history before each fresh probe. Coupling
to an ideal successful bounded path, with total conditional error at
most $\varepsilon$, preserves at least a $1-\varepsilon$ fraction of
that path's probability. An ideal success mass $\rho$ therefore gives
at least $\rho(1-\varepsilon)$ success with the additional field
randomness. Final divisor verification remains exact.

The new acquisition theorem removes interval-band expansion from this
cross-width root menu. The next arithmetic statement is that the needed
prefix outputs enter such acquired spans with sufficient probability
and sufficiently small total visited catalogue cost. The successful-seed
moment theorem of Section 116 applies to that total cost; it does not
require every seed or every unused prefix family to have a small basis.

## 121. Four-scale completeness and a target-specific progress quantity

The number of scale labels need not grow without bound. Let
$U=(\mathbb Z/2^k\mathbb Z)^\times$. If every binary function on $U$
is available as a mask, then for a fixed $c$ the rows
$f(a)f(c^{-1}b)$ span precisely the functions invariant under
$S_c(a,b)=(c^{-1}b,ca)$. Singleton masks give its fixed-point
indicators; polarization of two singleton masks gives every two-point
orbit indicator.

A coefficient vector annihilates these rows exactly when it is
constant on each $S_c$ orbit and zero at each fixed point. For several
scales it is therefore constant on each orbit of the group generated by
the $S_c$, and zero on every such orbit containing a fixed point of any
of them. Each remaining orbit contributes one annihilator dimension.
This proves an exact full-space span criterion.

The composition $S_cS_d$ sends $(a,b)$ to $(ra,r^{-1}b)$ with
$r=d/c$. If these ratios generate $U$, each product fiber $ab=z$
is a single orbit. It contains a fixed point when $z/c$ is a square
for some supplied $c$. Thus scale ratios generating $U$ and scale
representatives for every class in $U/U^2$ suffice for the entire
coefficient space to be generated by root rows.

For $k\ge3$, the four scales $1,3,5,7$ meet both conditions.
Repeated squaring proves $v_2(5^{2^r}-1)=r+2$, so $5$ generates
the units congruent to one modulo four. The other coset contains $3$.
The squares are precisely the units congruent to one modulo eight,
whose four cosets have the stated representatives. Widths one and two
have the corresponding smaller scale sets.

This theorem uses the full arbitrary-mask space. A short operator
description does not yet evaluate its required sums: for $k\ge3$, formally
$$
 \sum_{r\in U}R_r=(I+R_3)\prod_{j=0}^{k-3}(I+R_{5^{2^j}}),
 \qquad R_r(a,b)=(ra,r^{-1}b),
$$
but applying this sum to $f(a)g(b)$ at a point gives exactly
$K_{2^k}(ab;f,g)$. The shared operator expression still needs a
proved evaluation representation.

For a fixed current target block $Q_1,\ldots,Q_q$, let $V_t$ be
the span of all acquired source functions and define
$$
 \delta_t=\dim\bigl(V_t+\langle Q_1,\ldots,Q_q\rangle\bigr)
                 -\dim V_t.
$$
Then $0\le\delta_t\le q$; retained source rows make it
nonincreasing, and zero means every target is readable. A new known
linear combination can decrease $\delta_t$ without determining an
individual target. Old and new spans must be compared in one common
representation, with fresh probes and their error budget where used.

Suppose an actual ideal sampling policy has a successful seed event $G$
of mass $\rho>0$. Conditional on each nonstopped history within $G$,
suppose its expected defect decrease is at least $\epsilon>0$ and its
expected full update cost is at most $A$. Telescoping the bounded
nonnegative defect gives
$\mathbb E[\tau\mid G]\le q/\epsilon$. Summing the conditional
update costs gives
$$
             \mathbb E\!\left[\sum_{t<\tau}w_t\mid G\right]
                         \le Aq/\epsilon.
$$
Progress and cost need not be independent. Preparation, all visited
blocks, failed proposals, probe work and final readout must also be
included in the complete bound. The successful-only cap theorem then
applies. Proving these drift and cost hypotheses for a specified
arithmetic process is the next target; full-space completeness alone
does not supply them.

## 122. Complete readout on a cyclic feature space

The four-scale theorem has a smaller sufficient interface than the full
function space. Let $W$ be an acquired binary feature space invariant
under $T_gf(a)=f(g^{-1}a)$ for $g\in U$. Suppose $W$ is cyclic:
$$
                  W=\langle T_gv:g\in U\rangle
$$
for some $v\in W$. Then, for $\mathcal C=\{1,3,5,7\}$ at
$k\ge3$ and the corresponding smaller scale sets at lower widths,
$$
 \left\langle f\otimes T_cf:f\in W,\ c\in\mathcal C\right\rangle
                         =W\otimes W.
$$

To prove it, let a bilinear form $B$ annihilate the displayed rows.
The identity scale gives $B(x,x)=0$, hence symmetry in characteristic
two. Polarizing $B(x,T_cx)=0$ shows that each supplied $T_c$ is
self-adjoint for $B$. Commuting products and inverses preserve this
property, so every $T_g$ is self-adjoint. For $g=ch^2$, the
square-class identity gives
$$
             0=B(T_hx,T_cT_hx)=B(x,T_gx).
$$
Consequently
$B(T_av,T_bv)=B(v,T_{ab}v)=0$. Bilinearity and the cyclic span
force $B=0$. Finite-dimensional annihilator duality proves the result.
The polarization, self-adjoint transport, square-class step and actual
linear-kernel span closure are Lean-checked in `CyclicRootReadout`.
Concrete group generation and the final tensor duality remain ordinary
arguments; the checked final theorem explicitly assumes self-adjointness
of the whole action.

There is also an exact diagnostic once the action matrices are acquired.
Put
$$
 JW=(T_3-I)W+(T_5-I)W,\qquad r=\dim(W/JW).
$$
The two commuting differences are nilpotent: if $e$ is a common
power-of-two exponent, each has $e$th power zero. Every product of
$2e-1$ differences therefore vanishes. If $r\le1$, choose $v$
whose image spans the quotient and let $W'$ be its orbit span. The
quotient $Q=W/W'$ satisfies $Q=JQ$; nilpotence forces $Q=0$.
Thus $W$ is cyclic, including $W=0$ when $r=0$.

Conversely a cyclic space has $r\le1$. If $r\ge2$, any alternating
bilinear form on $W/JW$ pulls back to a root-row annihilator, since
every group element acts trivially on that quotient. These forms give
at least $r(r-1)/2$ missing dimensions. Hence
$$
 \text{full four-scale readout on }W\otimes W
 \quad\Longleftrightarrow\quad W\text{ cyclic}
 \quad\Longleftrightarrow\quad r\le1.
$$
For an acquired $d$-dimensional space, computing $JW$ costs
$O(d^3)$ binary operations. The root rows number $O(d^2)$; their
ordinary elimination costs at most $O(d^6)$ coefficient operations,
with all basis, action, root, target and provenance acquisition added.
There is a cheaper readout when additional derived root targets are
allowed. For nonzero cyclic $W$, choose an original compact basis feature
$v$ outside $JW$; the zero space has a direct empty readout.
Its image generates the one-dimensional quotient, hence $v$ generates
$W$. A queue applying $T_3,T_5$ to accepted independent orbit vectors
has at most $2d$ proposals and acquires a basis $w_i=T_{a_i}v$ with
public unit labels $a_i$. Dense coordinate operations and inversion of
the basis matrix cost $O(d^3)$ binary work.

Each entry of the inverse-kernel matrix in this basis is directly known:
$$
 G_{ij}=K_M(N;T_{a_i}v,T_{a_j}v)
       =\sum_{x^2=N(a_i a_j)^{-1}\bmod M}v(x)\pmod2.
$$
Change variables by the two unit labels, then cancel nonfixed pairs
under inversion. The actual two-scaled-set parity identity is
Lean-checked in `OrbitBasisRootReadout`. There are at most
$d(d+1)/2$ root targets and at most four roots per target. For a basis
matrix $P$ and target coordinates $u,z$, the readout is
$(P^{-1}u)^{\mathsf T}G(P^{-1}z)$. With $T$ explicitly counted
scalar term/output incidences, the resulting bound is
$$
       \widetilde O\bigl(d^3+d^2\,\mathrm{poly}(k)+Td^2\bigr),
$$
plus prior acquisition of actual functional basis/action coordinates
and the explicit input/output costs. Compact generator membership,
unit labels, rejected basis proposals and all new roots are charged.
This uses derived scales; it does not claim the same cost for dense
elimination restricted to the original four-scale rows.

Acquiring full invariant closure need not be appropriate. In
$\mathbb F_2[U]$, Frobenius gives
$\mathbf f^e=\epsilon(f)[1]$, where $e$ is the group exponent
and $\epsilon(f)=\sum_a f(a)$. An odd-cardinality mask is therefore
a unit, and its entire orbit spans all $2^{k-1}$ function dimensions.
This is a full-closure statement; singleton queries themselves are easy.

The odd augmentation can be removed before closure. With
$\delta_1=\mathbf1_{\{1\}}$, set
$P(f)=f+\epsilon(f)\delta_1$. Then
$$
 K_M(N;f,g)=K_M(N;P(f),P(g))
  +\epsilon(f)g(N)+\epsilon(g)f(N)
  +\epsilon(f)\epsilon(g)[N\equiv1\pmod M].
$$
All corrections are directly acquired. A compact mask's augmentation
is its generating value at one; $P(f)$ remains an explicit XOR of
that mask and a singleton. Scaling moves the singleton as well, so
these terms must stay explicit. Even augmentation alone does not bound
orbit dimension. The target-specific partial-span and successful-cost
criteria remain available when acquiring full cyclic closure is costly.

## 123. Averaging lowers the exact compact-mask evaluation cost

For a fixed compact mask, uniform field sampling gives a sharper expected
cost while retaining exact evaluation at every singular point. This
statement concerns the weighted-floor calls generated by a mask, whose
two starting weights are related; arbitrary independent weights in a
general $G$ request need not satisfy it.

After slope normalization, a nontrivial weighted-floor evaluation calls
$$
                       G(H,a,m,m-b_0+a-1;1,t),\qquad 0<a<m.
$$
Let its Euclidean state be $(p,r)$ and its weight exponents $(u,v)$.
Initially they are $(m,a,0,1)$. For $q=\lfloor p/r\rfloor$, the
denominator weight is $t^{u+qv}$ and the reciprocal step sends
$$
 (p,r,u,v)\longmapsto(r,p\bmod r,v,u+qv).
$$
The invariant
$$
                      m=pv+ru=r(u+qv)+(p\bmod r)v
$$
proves $1\le u+qv\le m$ at every active frame. The actual div/mod
update, positivity, bound and monoid-power interpretation are
Lean-checked in `MaskDenominatorContinuant`. Intercepts can stop a chain
early but do not change its slope quotients. Both weighted-floor calls
therefore use prefixes of the same denominator-exponent list.

Writing $\kappa=\max(1,\mathrm{bitlength}(m))$, that list has at
most $2\kappa+1$ entries. For uniform $t\in\mathbb F_{2^D}$,
series fallback can occur only at a root of some $T^e-1$ with
$1\le e\le m$. The polynomial root bound gives
$$
 \Pr(\text{mask invokes jets})
       \le\min\left(1,\frac{(2\kappa+1)m}{2^D}\right).
$$
The mask's points zero and one have their direct exact branches. The
bound harmlessly includes one among the exceptional polynomial roots;
no evaluation point is rejected or resampled.

Let $k\ge\kappa$ bound the non-field integer parameters; the field
point has its separate $D$-bit encoding. Ordinary evaluation takes
$O(k^2)$ field additions/multiplications, while fallback takes at most
$O(k^4)$, including the abandoned ordinary work. Each path has only a
constant number of final inversions. Consequently the expected bit work,
after field acquisition, is
$$
 O\left((k^2+k^5 2^{k-D})D^2+D^3+k^3\right).
$$
The $D^3$ term pays for inversions and the $k^3$ term for elementary
integer preparation. If
$$
 D\ge\max\left(2,\ k+3\lceil\log_2(k+1)\rceil+\eta\right),
 \qquad\eta\ge0,
$$
this becomes $O(k^2D^2+D^3)$. The explicit field construction permits
rounding $D$ up to a power of two. Its $O(D^2)$ cost is shared only
when the algorithm actually shares the acquired field.

For $K$ fixed masks at the same random point, linearity of expectation
gives $O(K(k^2D^2+D^3))$ arithmetic evaluation work. Their exceptional
events may be correlated; independence is unnecessary. Shared-basis
fingerprinting chooses $D$ large enough for both this expectation bound
and its fixed-family error bound. Exact fallback preserves the uniform
sampling law. Certificates, hashing, serialization and all subsequent
tensor work remain separately charged.

This is a proved averaging improvement for mask acquisition. For adaptive
families it holds conditional on the prior history when a fresh point is
drawn after the family is fixed. The remaining global theorem must still
control the acquired families and useful target-span progress along the
actual factor-prefix path.

## 124. Pooling every pivot pair at a bounded radius

Let $U=(\mathbb Z/2^k\mathbb Z)^\times$, let $f_1,\ldots,f_R$
be supplied compact binary masks, and set
$$
 T_sf(x)=f(s^{-1}x),\qquad
 S_L=\{3^i5^j7^h\bmod2^k:|i|,|j|,|h|\le L\},\qquad
 C=\{1,3,5,7\}\bmod2^k.
$$
Duplicates are removed with charged work. For $A\subseteq\{1,\ldots,R\}$,
write
$$
 W_{L,A}=\langle1,T_sf_i:s\in S_L,\ i\in A\rangle_{\mathbb F_2},
 \qquad W_L=W_{L,\{1,\ldots,R\}}.
$$
Define the root-row span
$$
 \mathcal R_C(W)=\langle f\otimes T_cf:f\in W,\ c\in C\rangle.
$$
Then the exact pooling identity is
$$
                 \mathcal R_C(W_L)
                   =\sum_{|A|\le2}\mathcal R_C(W_{L,A}).
$$
Indeed, expanding $f\otimes T_cf$ over a generator list gives diagonal
rows $g\otimes T_cg$ and polar rows
$g\otimes T_ch+h\otimes T_cg$. Each uses at most two original feature
indices, even when several shifts of one feature occur. Constants use
none. Conversely, every smaller generator space lies in $W_L$.
The empty subset covers the constant-only case.

The underlying equality between all quadratic diagonals on a generated
space and generator diagonals/polar rows is Lean-checked in
`QuadraticSpanPooling`. It holds over any commutative coefficient ring;
the source-label interpretation above specializes it to the binary masks.

The identity preserves the known values: a diagonal row has inverse-kernel
value $\sum_{x^2=c^{-1}N}g(x)$ in $\mathbb F_2$, and a polar row has
value zero. One shared span therefore contains every individual
two-pivot readout, and can combine equations from different pairs.
There is no inverse probability of selecting a useful pair in this
construction.

Since $CS_L\subseteq S_{L+1}$, one catalogue suffices, with
$$
 K\le1+R(2L+3)^3,\qquad
 g\le1+R(2L+1)^3,\qquad
 J\le |C|g(g+1)/2.
$$
Section 123 supplies expected shared mask-evaluation work
$O(K(k^2D^2+D^3))$ at a field dimension meeting both its mean-cost
condition and the fixed-family fingerprint condition. The following
binary feature and tensor elimination, including source provenance,
is polynomial in these supplied sizes. For example, with $B$ source
equations, $q$ outputs, feature dimension $d\le K$ and $T$ scalar
term/output incidences, the conservative bound is
$$
 O\bigl((B+q)(d^2+1)(d^2+B+q)+T(d^2+1)\bigr),
$$
besides feature acquisition and index costs. Root acquisition, all
descriptor transformations, serialization and validation remain charged.
This is polynomial in the numerical radius $L$; it does not assert a
bound polynomial in $\log L$.

Known equations admit another shared operation. For every unit $a$, put
$\rho_a=T_a\otimes T_{a^{-1}}$. The substitution
$(x,y)\mapsto(a^{-1}x,ay)$ preserves $xy=N$, so
$$
                         K_N(\rho_a Q)=K_N(Q).
$$
The actual finite-sum change of variables, weighted row combinations and
external corrections are Lean-checked in `KnownRowTransport`.
Every term and right-hand-side correction of a supplied equation is
retained. Translating an original equation by $a\in S_L$ uses the same
catalogue, because $S_L$ is inverse closed. If the original equation
already uses radius $L_0$, the resulting radius bound is $L+L_0$.
Literal product exclusions and semiprime-promise totals are possible
additional sources; their arithmetic premises must be established before
transport. They are separate from the root-only pooling identity.

A conditional first moment of useful radius is sufficient with a cutoff.
For a fixed input, let a publicly acquired family and radius have useful
event $G$, defined from its exact functional equations before the field
point is sampled. Suppose a supplied computable bound satisfies
$$
 \Pr(G)=\rho>0,\qquad \mathbb E[L+1\mid G]\le A,\qquad A\ge1.
$$
If acquisition is capped, these quantities refer to its capped law,
with acquisition failures outside $G$. At $B=\lceil2A\rceil$,
$$
 \Pr\bigl(G\cap\{L+1\le B\}\bigr)\ge\rho/2.
$$
A fresh fingerprint with conditional failure probability at most $\zeta$
for every accepted family retains correct readout probability at least
$\rho(1-\zeta)/2$. No independence of radius and usefulness is required.
Assume the whole capped attempt has work at most $Q(n,B)$ and preserves
these useful short paths, including acquisition and stopping costs.
For a complete factor trial, with all required readouts included in $G$,
total fingerprint error allocated across them and final divisor
verification, fresh restarts then cost in expectation at most
$$
                         \frac{2Q(n,B)}{\rho(1-\zeta)}.
$$
For an isolated prefix, correctness of a sampled answer is not itself a
recognizable stopping event. The full trial and its final verification
are part of this expected-factorization conclusion.

Thus a polynomial conditional mean radius, an inverse-polynomial useful
probability and polynomial whole capped acquisition would suffice.
An uncapped algorithm can require a higher radius moment because its cost
is a higher-degree polynomial. Truncation removes that stronger moment
requirement. The arithmetic task is now to construct such a radius law,
or to prove paid target-quotient progress along the actual prefix path.

The radius need not be supplied by the sampler. For an acquired family
$F$, define $L_*(F)$ analytically as the least radius whose exact nested
equation span reads the target block, with value infinity on acquisition
failure or if no radius suffices. If $G=\{L_*<\infty\}$ and
$\mathbb E[L_*+1\mid G]\le A$, construct the radius
$\lceil2A\rceil-1$ pool directly. Nesting and the same Markov argument
give useful probability at least $\rho/2$. Neither $L_*$ nor $G$ is
an oracle supplied to the algorithm. Changing the sampled family can
change $L_*$; changing only its fingerprint cannot change this exact
functional quantity.

One optional augmentation proves eventual readability: include the
singleton mask $\delta_1$. Its translates are $T_s\delta_1=\delta_s$.
Once $S_L$ contains the unit group, they span the full function space,
and the cyclic root theorem applies. Thus every valid completed family
has finite $L_*$; if bounded acquisition always completes validly,
$\rho=1$. Acquisition failures still remain outside $G$ otherwise.
This supplies no small mean-radius bound: full orbit acquisition can
be exponential. The target remains a small useful radius for the
requested prefixes, without requiring full orbit closure.

## 125. Exact full-root defect for invariant mask ideals

Let $k\ge3$, $m=2^{k-2}$, and $U=(\mathbb Z/2^k\mathbb Z)^\times$.
Identifying masks with their group-algebra coefficient vectors gives
$$
 R=\mathbb F_2[U]\simeq\mathbb F_2[u,v]/(u^2,v^m),
 \qquad u=1+[-1],\quad v=1+[5].
$$
Here the ring identity $1=[1]$ is the singleton mask at the unit one,
not the constant-one function. Invariant feature spaces are ideals of
$R$. Write $A=\mathbb F_2[v]/(v^m)$, so $R=A\oplus uA$.

Every ideal with nonzero projection $(v^a)$ onto $A$ has the normalized
form
$$
 I=(f,g),\quad f=v^a+uh,\quad g=uv^b,
 \qquad 0\le b\le a<m,\quad \deg h<b,\quad v^{m-a}h\in v^bA.
$$
Indeed, the intersection with $uA$ is $uv^bA$. Choose a lift of $v^a$
and reduce its $u$ coefficient modulo $v^b$. Multiplication by $u$ gives
$b\le a$, and multiplication by $v^{m-a}$ gives the last constraint.
Subtracting a multiple of this lift from any element leaves the stated
intersection. Conversely these constraints suffice. Zero projection
gives the cyclic ideal $uv^bA$.

Set $c=v^{m-a}h/v^b$, a well-defined polynomial of degree less than $m$.
The syzygies of the two displayed generators are generated by
$$
 (u,v^{a-b}),\quad(0,u),\quad(v^{m-a},c),\quad(0,v^{m-b}).
$$
To verify completeness, write a relation as $xf+yg=0$ and split
$x,y$ into their $A$ and $uA$ components. Its ordinary component forces
$x_0=v^{m-a}z$. Subtract the third relation times $z$, then the first
relation times the remaining $u$ coefficient of $x$. The residue is
generated by the second and fourth relations.

The exterior square is generated by $f\wedge g$. Wedging these relations
with both generators gives exactly their coordinate ideal. Hence
$$
 \bigwedge_R^2 I\simeq R/(u,v^{a-b},v^{m-a},c)
                \simeq\mathbb F_2[v]/(v^d),
 \quad d=\min\{a-b,m-a,m-a+\nu_v(h)-b\},
$$
where the last entry is infinity for $h=0$. Cyclic ideals have exterior
square zero.

Let $D_I$ be the span of all fixed four-scale root rows
$x\otimes T_cx$, $x\in I$, $c\in\{1,3,5,7\}$. Then
$$
                  (I\otimes_{\mathbb F_2}I)/D_I
                         \simeq\bigwedge_R^2I.
$$
An annihilating binary bilinear form is alternating, and polarization
makes the scale actions self-adjoint. Since $3,5$ generate $U$, the form
is balanced over $R$. Square-class coverage additionally gives
$B(x,rx)=0$ for every $r\in R$. These are precisely the conditions for
its induced functional to descend to the exterior square. Conversely
every such functional annihilates the root rows. Finite-dimensional
duality proves the displayed quotient identity. Thus the exact full-root
defect is $d$, while the feature dimension can be $2m-a-b$.

For the augmentation ideal $\mathfrak m=(u,v)$, this defect is exactly
one. For comparison, $(u,v^a)$ has defect $\min(a,m-a)$, which can be
exponential in $k$. Two module generators alone therefore do not bound
the defect by a constant.

For an even-augmentation mask $f$, define in $\mathbb F_2$
$$
 \alpha(f)=\sum_xf(x)[x\equiv3\pmod4],\qquad
 \beta(f)=\sum_xf(x)[x\equiv3\text{ or }5\pmod8].
$$
The sign and log-$5$ characters give
$f\equiv\alpha(f)u+\beta(f)v\pmod{\mathfrak m^2}$. Since both $u$ and
$v$ annihilate $u\wedge v$,
$$
 f\wedge g=(\alpha(f)\beta(g)+\beta(f)\alpha(g))(u\wedge v).
$$
The residue-class counts are polynomially acquired for compact modular
interval masks. Thus every target row $Q=\sum_i f_i\otimes g_i$ has an
explicit remaining coordinate
$\kappa=\sum_i(\alpha(f_i)\beta(g_i)+\beta(f_i)\alpha(g_i))$.
The additional row $u\otimes v$ has the directly known value
$$
             K_N(u,v)=[N\equiv1]+[N\equiv5]
                            +[N\equiv-1]+[N\equiv-5]\pmod2.
$$
Consequently $Q+\kappa(u\otimes v)\in D_{\mathfrak m}$, and this
single known row completes the full augmentation-ideal root menu.

The algebraic mechanism is Lean-checked in
`MaximalIdealBilinearCompletion`: for an alternating $R$-bilinear map,
the actual relations $ux=0$ and $vx=uy$ imply that $u,v$ annihilate
$B(x,y)$. The determinant formula and reduction of all four coefficients
modulo their generated ideal are also checked. The concrete dyadic
group-algebra and exterior-square identifications above remain ordinary
proofs. The actual inverse kernel is not itself the alternating map in
this formal statement; the exterior-product map supplies that instance.

Arbitrary masks reduce to this case by the common singleton projection
$P(f)=f+\epsilon(f)\delta_1$, where $\epsilon(f)=\sum_xf(x)$.
Bilinearity gives
$$
 K_N(f,g)=K_N(P(f),P(g))+\epsilon(f)g(N)+\epsilon(g)f(N)
                         +\epsilon(f)\epsilon(g)[N\equiv1].
$$
Both character weights vanish at one, so peeling leaves $\alpha,\beta$
unchanged. Apply the formula to every target term, retaining all output
coefficients and known corrections. Subsequent translations retain the
singleton summands explicitly; the projection does not commute with them.

This computes the quotient coordinate; it does not yet acquire a short
expression for the remainder in root rows. Such an expression must retain
its actual masks, coefficients, root evaluations and verification cost.
The full augmentation ideal has dimension $2m-1$. In particular, writing
a generic mask in its two module generators can require solving a cyclic
difference equation, whose coefficients are parity prefixes along
consecutive powers of $5$. Those geometric prefixes are not supplied by
ordinary affine modular floor sums. The new target is a compact
root-row remainder certificate, or a proved expected acquisition law for
such certificates, on the actual requested prefix rows.

## 126. Every queried factor prefix at the input-width modulus

Let $N=pq$ be a product of distinct odd primes, $p<q$, and put
$n=\mathrm{bitlength}(N)$, $M=2^n>N$, $S=\lfloor\sqrt N\rfloor$.
For $2\le\ell\le r\le S$ with $r<2\ell$, define
$$
 I=[\ell,r],\qquad
 J=\left[\left\lceil\frac Nr\right\rceil,
          \left\lfloor\frac N\ell\right\rfloor\right].
$$
For nonempty $J$, every product in this box satisfies
$$
              0<ab\le r\left\lfloor\frac N\ell\right\rfloor
                          <2N<N+M.
$$
Since $N-M<0$, the only lift of $N$ modulo $M$ in the product range is
$N$ itself. Each divisor in $I$ has its unique cofactor in $J$. Thus,
before reducing counts modulo two,
$$
               K_M(N;I,J)=\#\{d\in[\ell,r]:d\mid N\}.
$$
This rectangle identity requires only odd $N$ and the displayed interval
hypotheses. Empty windows give zero. The endpoint arithmetic, upper-child
ratio, lift uniqueness and full modular-predicate equivalence with
$ab=N$ are Lean-checked in `FixedWidthPrefix`.

There is always a query schedule satisfying the ratio condition. Start
with $[2,S]$, whose divisor count is one by the semiprime promise. For
a current count-one interval $[\ell,r]$, let
$t=\lfloor(\ell+r)/2\rfloor$ and query only its upper child
$[t+1,r]$, with the corresponding cofactor window. Since $r<2(t+1)$,
the queried child always qualifies, even when its parent is broad.
Its parity is its exact zero-or-one count. Value one selects the upper
child; value zero selects $[\ell,t]$. After at most
$\lceil\log_2(S-1)\rceil$ queries, a singleton remains and is checked
by division. Every query uses one pair of literal masks at the same
$n$-bit modular precision, with no factor-balance assumption.

The known initial count must also have a correct representation at this
modulus. Partition $[2,S]$ into nonempty annuli
$$
 I_j=[2^j,\min(2^{j+1}-1,S)],\qquad j\ge1,
$$
and give each its own exact cofactor window $J_j$. Every annulus has
endpoint ratio less than two, so
$$
            Q_0=\sum_j\mathbf1_{I_j}\otimes\mathbf1_{J_j},
            \qquad K_M(N;Q_0)=1.
$$
There are $O(n)$ terms, with disjoint first-coordinate supports. This
represents the integer count by safe rectangles; the unchanged broad
rectangle $[2,S]\times[2,N-1]$ need not have modular count one.

Intersecting the annuli with any current interval gives at most $O(n)$
safe parent terms. On splitting one such term, each child's cofactor
window lies inside the parent's window. The removed lower strip has
products below $N$, and the removed upper strip has products above $N$;
both remain in $(0,2N)$ and therefore have kernel value zero. These
certified strips give the exact parent-equals-children row relation.
They also reconcile a single upper-child query with annular bookkeeping
when it crosses an annular boundary.

Transport every term of these known rows by reciprocal scales as in
Section 124. The initial right-hand side one and all zero-strip values
are retained. A later count-one premise depends on the correctness of
the earlier query; sampled answers retain their error conditions until
the full factor trial is verified. Initial windows take $O(n)$ divisions,
and a conservative complete schedule has $O(n^2)$ interval/strip records.
All of this acquisition is polynomial in $n$.

The remaining arithmetic target is now the parity of one tightened
upper-child rectangle, using the shared root equations and the explicitly
acquired promise/zero rows. One-step quotient tightening was already
available; the new schedule makes it applicable to every queried child
at input-width precision. It introduces no repeated tightening loop and
supplies no unproved count evaluation. Its least useful radius and compact
root-certificate acquisition remain the quantities to bound.

## 127. Compact subgroup sums and their acquired zero rows

Write $M=2^k$, $P=M/2$, with $k\ge3$. On odd indices let
$$
 f(2u+1)=[L\le(au+b)\bmod p<U],\qquad p\mid P,
$$
where $a$ is a unit modulo $p$. These predicates have the full top
domain. For $2\le h<k$, set $d=2^{h-1}$ and
$$
 H_h=\{1+2^ht\pmod M:0\le t<2^{k-h}\},\qquad
 \mathcal N_hf=\sum_{s\in H_h}T_sf,\quad T_sf(x)=f(s^{-1}x).
$$
The sum is in $\mathbb F_2$. Although the subgroup may be exponentially
large, its norm of a supplied predicate is one compact predicate.

Indeed, its orbit at $2u+1$ consists exactly of indices $u+dt\pmod P$.
If $p<P$, each visited residue modulo $p$ occurs the even number
$P/\max(p,d)$ of times, so $\mathcal N_hf=0$. If $p=P$, write
$U-L=qd+r$, $0\le r<d$. Counting the interval in residue classes gives
$$
 \mathcal N_hf(2u+1)=
 \begin{cases}
 [(au+b-L)\bmod d<r],&q\equiv0\pmod2,\\
 [(au+b-L-r)\bmod d<d-r],&q\equiv1\pmod2.
 \end{cases}
$$
Empty and full masks include the case $r=0$. For canonical $k$-bit
descriptors this takes $O(k)$ bit work, using division by powers of two.
All these norms of $R$ supplied masks therefore have $O(Rk)$ descriptors
and require $O(Rk^2)$ bit work and storage. Their subsequent evaluation
and row reduction are separate charges.

The principal-unit group gives, with $m=2^{k-2}$,
$$
 H_h=\langle5^{2^{h-2}}\rangle,\qquad
 \mathcal N_h=(1+T_5)^{m-2^{h-2}}.
$$
The first equality follows from $\nu_2(5^{2^j}-1)=j+2$; the second is
the geometric-sum identity in characteristic two. In particular,
$\mathcal N_h\mathcal N_j=0$ for every pair of nontrivial norms:
the exponents sum to at least $m$, and $(1+T_5)^m=0$.

The actual inverse kernel satisfies
$$
 K_N(\mathcal N_hf,g)=K_N(f,\mathcal N_hg).
$$
The finite single-scale change of variables and its sum over an arbitrary
finite scale family are Lean-checked in `ScaleSumTransfer`; no subgroup
invariance is supplied as a premise there. Consequently the rows
$$
 f\otimes\mathcal N_hg+\mathcal N_hf\otimes g,
 \qquad (\mathcal N_hf)\otimes(\mathcal N_jg)
$$
have known kernel value zero. There are at most $R^2(k-2)$ balance rows
and $R^2(k-2)^2$ double-norm rows. Their construction retains the common
target modulus and all output coefficients.

There is also an exact smaller-modulus interpretation. If
$\bar f(r)=\sum_{x\equiv r\pmod{2^h}}f(x)$ and similarly for $g$,
then grouping the inverse-kernel sum by its first residue gives
$$
 K_{2^k}(N;f,\mathcal N_hg)=K_{2^h}(N;\bar f,\bar g).
$$
Both fiber parities remain present. This identity supplies a smaller
kernel, whose evaluation cost is still charged. For peeled masks retain
$\mathcal N_hP(f)=\mathcal N_hf+\epsilon(f)\mathbf1_{H_h}$; the
subgroup indicator is itself the compact predicate $[u\bmod d=0]$.

These norms acquire some long combinations of translates directly and
give a polynomial new menu of exact relations. Their effect on useful
radius or the acquired target defect requires a further theorem.
Repeated nontrivial norm application alone is zero. A correlated
two-leg subgroup sum also retains its shared index; it is not replaced
by the product of two independently summed norms.

## 128. Persistent tensor coordinates and one probe along the ideal prefix path

An expected-size theorem need not bound every individual seed or every
possible prefix. Sharing also changes which size is charged. Let $B_t$
be nested sets of retained basis labels and $E_t$ nested sets of retained
row labels, with $d_t=|B_t|$ and $e_t=|E_t|$. The coefficient addresses
are the actual finite sets
$$
                         C_t=E_t\times B_t\times B_t.
$$
New addresses split disjointly into old rows at new tensor coordinates
and new rows at all current coordinates. Consequently
$$
 |C_{t+1}\setminus C_t|
 =e_t(d_{t+1}^2-d_t^2)+(e_{t+1}-e_t)d_{t+1}^2,
$$
and
$$
 \sum_{t<h}|C_{t+1}\setminus C_t|=e_hd_h^2-e_0d_0^2.
$$
The finite-set split, cardinality and telescope are Lean-checked in
`PersistentTensorCells`. Append-only functional basis choices permit
old coordinates to extend by zero, with stable tensor-pair labels.
This counts distinct coefficient positions, not all writes or all
Gaussian work. Every attempted row reduction and every query remains
charged. For example, $U$ dense reductions at final dimension $d^2$
with provenance width $H$ and output width $q$ have the separate coarse
bound $\widetilde O(Ud^2(d^2+H+q))$. Feature acquisition, root calls,
coordinate construction and any change of basis are additional work.

Persistent coordinates can also use one random evaluation point under
a precise semantic condition. Fix $N$ and every random choice other
than that point. Define the ideal run by exact functional dependencies,
exact row relations and correct prefix answers. Its decisions, including
canonical basis choices, must be independent of field encodings. Consider
only the descriptors encountered on this ideal run up to its declared
size guard. Their polynomial span $V$ is then fixed before sampling,
even though the actual algorithm discovers descriptors lazily.

Suppose $\dim_{\mathbb F_2}V=d$ and every polynomial has degree
less than $2^k$ in the common top-domain encoding. For uniform
$z\in\mathbb F_{2^D}$, the root bound and a union over the nonzero
members of $V$ give
$$
 \Pr[\text{evaluation at }z\text{ is not injective on }V]
 \le\frac{(2^d-1)(2^k-1)}{2^D}<2^{d+k-D}.
$$
Thus a public rank budget $b\ge d$ permits $D\ge b+k+\lambda$
and error at most $2^{-\lambda}$. Descriptor count and acquisition
cost are still separately bounded; sampled rank is not a certificate
of the true rank bound. Using the descriptor count in place of $b$
is always a valid conservative alternative.

On the injectivity event, induction along the ideal trajectory shows
that the sampled and exact computations choose the same labels,
dependencies, coordinates, row consequences and next prefixes. A first
disagreement would require an incorrect answer at an earlier shared
state. The deterministic oracle-run induction and its first-disagreement
form are Lean-checked in `SharedProbePrefixCoupling`. Its option-valued
version permits absorbing aborts: point-dependent work guards may stop
the trial, but may not select a different continuing path. The polynomial
root bound and its application to functional coordinates are ordinary
proofs. Tensor coordinates remain binary coordinates in $V\otimes V$;
multiplying two field evaluations is not substituted for this tensor.

No union over unvisited prefixes is needed. The same reasoning does not
apply to choices driven by raw field values or to a point-dependent
rerouting policy. The common field and its dimension are fixed before
the point is drawn. A fixed-seed generator does not supply the stated
uniform-field probability law merely by producing a field element.

For the expected-work composition, let $G$ be ideal verified completion
over the non-probe randomness, with $\Pr(G)=s>0$. Let $S$ be a size
ledger paying for the distinct retained objects and all attempted uses,
source encodings and required readout. Suppose
$$
                      \mathbb E[S\mid G]\le P(n).
$$
The success-weighted cap theorem gives
$\Pr(G\cap\{S\le B\})\ge s/2$ for $B\ge2P(n)$. Assume the
public size guard preserves those paths and bounds their ideal union,
and that the complete ideal work has conditional mean at most $A(n,B)$
over the fresh point, uniformly on those paths. This mean includes the
shared mask evaluations and every remaining operation. A work guard at
$4A(n,B)$ loses at most one quarter of the points on any such path.
With fingerprint error at most one quarter, a union bound retains at
least half of its points; no independence between singular evaluation
cost and fingerprint error is needed.

If every actual guarded attempt costs at most $Q(n,B)$, including
failed acquisition and final divisor verification, its completion
probability is at least $s/4$. Independent complete retries therefore
satisfy
$$
                     \mathbb E[C_N]\le\frac{4Q(n,B)}s.
$$
Polynomial $P,Q$ and inverse-polynomial $s$ suffice. This uses a first
moment of the successful joint size, rather than a product of marginal
means or a bound on every seed. The exact storage telescope and semantic
coupling make persistent sharing available for such an argument; the
arithmetic law for the acquired prefix families is still the theorem
to establish.

## 129. Half-turn certificate lifting with controlled shared dimension

Fix $M=2^k$, $H=M/2$, $k\ge3$, and odd $N$. On binary functions
on the odd residues modulo $M$, let
$$
 Jf(x)=f(x+H),\qquad q=1+J,\qquad
 \bar qf(r)=f(r)+f(r+H).
$$
The pullback $\iota$ from modulus $H$ satisfies $q=\iota\bar q$.
On each two-point orbit, $q^2=0$ and
$\ker q=\mathrm{im}\,q=\mathrm{im}\,\iota$.

Start with any acquired feature space $E$ of dimension $d$. It need
not be $q$-invariant. Put $r=\dim qE$, $i=\dim(E\cap qE)$, and
$E^+=E+qE$. Then
$$
 \dim E^+=d+r-i,\qquad q(E^+)=qE,
 \qquad \dim\ker(q|_{E^+})=d-i.
$$
Restriction of a kernel function to the canonical half is injective,
so the shared lower space
$$
 E_{\rm lower}=\mathrm{res}\bigl(\ker(q|_{E^+})\bigr)
 \quad\text{satisfies}\quad
 \boxed{\dim E_{\rm lower}=d-\dim(E\cap qE)\le d.}
$$
Thus adjoining the next half-turn images can increase the temporary
space to at most $2d$, but cannot increase its descended dimension.
This is a dimension statement about an acquired space; constructing its
functions and reading its targets are separate operations.

Here is the coefficient certificate that permits descent. In a working
space containing the target operands and the required scale companions,
suppose the projected tensor has an exact retained expression
$$
 (\bar q\otimes\bar q)Q=\sum_t\lambda_t\bar G_t
$$
in lower diagonal or polar root generators. Each seed has a retained
preimage. Lift those seeds and use the same scales to obtain top root
generators $G_t$. The scale actions commute with $q$, hence
$$
 R=Q+\sum_t\lambda_tG_t\in\ker(\bar q\otimes\bar q).
$$
Compute every lifted generator's actual top root constant. A lower
constant cannot be reused, since
$$
 r_{H,c,N}(\bar qf)=r_{M,c,N}(f)+r_{M,c,N+H}(f).
$$
A lower root has two top lifts whose common square belongs to one of
these two numerator phases. Thus a lower scalar answer alone cannot
replace the coefficient certificate.

Let $L=\ker(q|_{E^+})$. Choose preimages $p_1,\ldots,p_r$ of a
basis of $\bar q(E^+)$, and a basis $\ell_1,\ldots,\ell_h$ of
the full $L$. The independent projected basis tensors force the
$p_i\otimes p_j$ coefficients of $R$ to vanish. Therefore
$R\in L\otimes E^++E^+\otimes L$. Writing
$\ell_j=\iota\bar\ell_j$, residue grouping gives
$$
 K_M(N;p_i,\ell_j)=K_H(N;\bar qp_i,\bar\ell_j),
 \qquad K_M(N;\ell_i,\ell_j)=0.
$$
Symmetry combines both mixed orientations, leaving at most $rh$
lower bilinear incidences. Since $q(E^+)\subseteq L$, all their
operands lie in the one shared space $E_{\rm lower}$ of dimension
$h=d-i$. The full kernel can be larger than $q(E^+)$ and must be
retained. A separate lower family for each summand is unnecessary.

If no other features are acquired and the needed coefficient
certificates exist in the supplied menus, at most $k$ descents have
retained dimensions at most $d_0$, temporary dimensions at most $2d_0$
and at most $kd_0^2$ newly formed mixed incidences. There may be no
strict dimension decrease, but the modulus width decreases. This
controls the representation's algebraic dimension along the whole
descent, rather than multiplying a branching bound at every level.

Additional acquisition has an explicit accounting law. Let $a_t$
count all newly independent directions added at stage $t$, including
reacquired directions, and let $r_t$ be the subsequent half-turn rank.
Then $d_{t+1}+r_t=d_t+a_t$, and
$$
 2r_td_{t+1}+r_t^2+d_{t+1}^2
                 =d_t^2+2d_ta_t+a_t^2.
$$
Summing telescopes. With $S=d_0+\sum_ta_t$, the prefix bound
$d_t\le d_0+\sum_{j<t}a_j$ yields
$$
             2\sum_t r_td_{t+1}+\sum_t r_t^2+d_T^2\le S^2.
$$
Thus gross acquisition controls the new mixed incidences even when
some stages enlarge the family. The finite dimension/potential
accounting is Lean-checked in `KernelDimensionDescent`; the
function-space rank computation and certificate lifting above are
ordinary proofs. Dependent proposals, repeated reductions, output
coefficients and function evaluation remain separately charged.

Kernel bases can be retained as linear combinations of restricted
earlier masks. With no new acquisition, successive canonical
restrictions compose and their coefficient matrices can be composed
without expanding an expression tree. The current raw feature API,
however, does not cover every resulting bounded-source restriction or
its subsequent scale pullback. Compact evaluation and closure of that
language, together with acquisition of the projected root certificates,
are the remaining construction requirements. Their successful joint
first moment can enter Section 128; the dimension bound alone does not
supply that probability or work law.

## 130. Coefficient completion by compiled root packets

Let $M=2^k$, and use binary functions on its odd residues. For dyadic
$H\mid M$, write $s_H^M$ for extension by zero from the canonical odd
residues below $H$, and $\iota_H^M$ for periodic pullback. In a single
step $M=2H$, set $j=1+H$, $J=T_j$ and $q=1+J$. Then
$qs=\iota$, $J\iota=\iota$ and $qT_c=T_cq$.

For $D_c(f)=f\otimes T_cf$ and
$P_c(f,g)=f\otimes T_cg+g\otimes T_cf$, expansion gives
$$
 P_1(x,b)+P_j(x,b)=b\otimes a
 \quad\text{if }x+Jx=a\text{ and }Jb=b.
$$
Taking $x=s(\mathrm{res}\,a)$ gives an actual two-polar coefficient
certificate for every low-by-low tensor. Its kernel constant is zero.
For $F_H^M=s_H^M\otimes\iota_H^M$,
$$
 \begin{aligned}
 F_H^M(D_c(a))&=D_c(sa)+D_{jc}(sa),\\
 F_H^M(P_c(a,b))&=P_c(sa,sb)+P_{jc}(sa,sb).
 \end{aligned}
$$
These local identities, their actual tensor maps and transport of finite
coefficient certificates are Lean-checked in `HalfturnPolarCompletion`.
The section need not intertwine the scale action; the proof uses the
intertwining of $\iota$ and the displayed section relation.

Repeated paired lifting can be compiled directly. For
$C_{M,H}(c)=\{c'\in G_M:c'\equiv c\pmod H\}$,
$$
 \sum_{c'\in C_{M,H}(c)}D_{c'}(s_H^Ma)
                  =(s_H^Ma)\otimes\iota_H^M(T_ca).
$$
Indeed, at a fixed second argument $y$, the points $c'^{-1}y$ visit
every lift of $c^{-1}y\pmod H$ once, and only its canonical
representative lies in the section. The analogous polar identity follows
by linearity. Sections and inclusions compose, so a chain of these
mixed lifts remains one packet. Its $M/H$ individual scales are never
needed for its coefficient description or scalar readout.

Even a supplied subset $C\subseteq C_{M,H}(c)$ has an exact readout:
$$
 \boxed{
 K_M\left(N;\sum_{c'\in C}D_{c'}(s_H^Ma)\right)
 =\sum_{\substack{0<x<H\\x^2\equiv c^{-1}N\pmod H}}
                  a(x)[Nx^{-2}\bmod M\in C].}
$$
For each canonical $x<H$, the only possible upper scale is
$Nx^{-2}\pmod M$. There are at most four lower roots. Thus the
membership representation of $C$ is queried at most four times;
its acquisition and evaluation are charged. Every polar packet has
value zero.

For a raw modular-interval seed and a complete scale fiber, the
implemented compiler takes $O(k+h^2)$ bit work, where $H=2^h$.
Restricting the upper scales to one supplied interval takes
$O(k^2+h^2)$, including the upper inversions. Inputs and the returned
certificate have $O(k+h)$ bits up to fixed record overhead. These are
ordinary bit-complexity bounds for an explicitly supplied packet, with
no factor depending on $2^{k-h}$. They do not acquire a packet expression
for a general prefix tensor.

There is also an exact coefficient description for a clipped packet.
For $y\in G_M$, put $z=c^{-1}y\bmod H$ and
$c_y=yz^{-1}\bmod M$. Its two factors are $s_H^Ma$ and
$g(y)=a(z)[c_y\in C]$. Pointwise evaluation is polynomial for the
stated membership class. Acquiring the whole function's coordinates or
generating value is a separate operation.

This distinction appears in the other section lift. Let $H\mid K$,
$M=2K$, $U=s_K^M\otimes s_K^M$, and
$C=\{c'<K:c'\equiv c\pmod H\}$. Write $a_0=s_H^Ka$ and, on
$0<y<K$,
$$
 e_a(y)=a(z)[c_y\ge K],\qquad
 z=c^{-1}y\bmod H,\quad c_y=yz^{-1}\bmod(2K).
$$
The exact correction is
$$
 U\bigl(F_H^K(D_c(a))\bigr)
   =\sum_{c'\in C}D_{c'}(s_H^Ma)+F_K^M(a_0\otimes e_a).
$$
The two second-leg indicators are respectively $[y<K]$ and $[c_y<K]$.
Their sum is invariant under $y\mapsto y+K$ and restricts to the
displayed carry mask. For a clipped lower scale set $C_0$, replace its
condition by $[c_y\in C_0+K]$. Polar corrections retain both ordered
mixed terms.

The carry has an explicit public formula. Writing the integer
$t=(y-cz)/H$, possibly negative,
$$
 c_y=c+H\bigl(tz^{-1}\bmod(2K/H)\bigr).
$$
For $H=K$ this simplifies to
$e_a(y)=a(z)[(cz\bmod2K)\ge K]$, with $y=cz\bmod K$.
The correlation between $z$ and the carry condition remains in the
coefficient function.

Suppose a lower shared space $W$ has acquired coefficient certificates
for every basis tensor, and acquired coordinates for all seeds,
companions and carry images used in those certificates. Then the same
table completes every tensor on $sW+\iota W$: pure-section tensors use
the displayed carry correction followed by the table; mixed tensors use
$F$; low-by-low tensors use two polar rows. All output coefficients and
actual top constants are retained. Work is polynomial in the supplied
table, coordinate and membership sizes.

This canonical completion is a direct sum of dimension $2\dim W$.
An arbitrary earlier feature space need not fit it using only the
previous descended kernel: its two half restrictions can add directions.
Those directions enter the acquisition increments of Section 129.
Taking the full lower function space always supplies a finite table,
using $\delta_x\otimes\delta_y=D_{yx^{-1}}(\delta_x)$, but is
exponential in the width. The construction target is now acquisition
of the correlated carry coordinates and shared table with a useful
joint-size law. Complete or clipped packet readout itself no longer
requires an expanded scale enumeration.

## 131. Expected acquisition credits along the visited descent

The shared representation need not have small profiles on every seed.
Fix $N$ and average over the algorithm's own choices of representations
and visited prefixes. For the actual dimension balance of Section 129,
define
$$
 I_t=2d_ta_t+a_t^2,\qquad D_t=2r_td_{t+1}+r_t^2.
$$
The exact pathwise identity is
$$
 \sum_{t<H}D_t+d_H^2=d_0^2+\sum_{t<H}I_t.
$$
Suppose, uniformly over finite horizons $H$, the displayed expectations
are finite and satisfy
$$
 \mathbb E\sum_{t<H}I_t\le\theta\,\mathbb E\sum_{t<H}D_t+B,
 \qquad 0\le\theta<1,
$$
$$
 \mathbb E\sum_{t<H}C_t\le A\,\mathbb E\sum_{t<H}D_t+C_0,
 \qquad A\ge0,
$$
where $C_t\ge0$ includes every charged operation, including unsuccessful
acquisition and required readout. Nonnegativity of $d_H^2$ gives
$$
 \mathbb E\sum_{t\ge0}C_t
 \le\frac{A(\mathbb E[d_0^2]+B)}{1-\theta}+C_0.
$$
The finite-horizon bound follows by absorption; the infinite nonnegative
cost sum follows by monotone convergence. If active stages cost at least
one, finite expected work also implies almost-sure termination.
Initial acquisition and final verification are included in $C_t$ or
$C_0$. If termination is only a factor trial with verified success
probability $s$, fresh complete restarts with that same law add the
factor $1/s$.

The premises can be proved conditionally on the actual reached history,
with additive allowances whose expected sums are bounded by $B,C_0$.
There is no independence assumption on successive dimensions or on
acquisition and removal. Polynomial constants and inverse-polynomial
$1-\theta$ give polynomial expected trace work even when some stages
increase the dimension substantially.

`ExpectedDimensionCredit` checks the exact natural trace balance,
its finite weighted form, credit absorption and the finite-horizon
cost implication. Conditional probability, the infinite-horizon passage
and the arithmetic acquisition law are ordinary arguments. This
criterion differs from a first moment of dimension alone: it averages
the actual credits and their charged work. Alternatively, a construction
satisfying Section 128's size/work guard conditions can use a first moment
of successful joint size and restart. Both approaches retain correlations and avoid a bound
on every possible prefix.

## 132. Polynomial acquisition of a single-scale carry fingerprint

One carry correction from Section 130 has a fixed-dimensional lattice
encoding. Let $K=2^h$, $h\ge2$, let $c$ be odd with $1\le c<K$,
and write a supplied raw mask as
$$
 a(2u+1)=[A\le u<B]\,[L\le(\alpha u+\beta)\bmod p<U],
$$
where $p>0$, $0\le A\le B\le K/2$ and $0\le L\le U\le p$.
For $z=c^{-1}y\bmod K$ in its canonical range, the correction is
$e(y)=a(z)[(cz\bmod2K)\ge K]$.

Its supported output indices correspond bijectively to integer points
$(u,t,v)$ satisfying
$$
 \begin{aligned}
 A&\le u\le B-1,\\
 L&\le\alpha u+\beta-pt\le U-1,\\
 1&\le c(2u+1)-K(2v+1)\le K-1.
 \end{aligned}
$$
Both quotient coordinates are unique for a supplied $u$. The output
index is $w=cu+(c-1)/2-Kv-K/2$, with $0\le w<K/2$.
Multiplication by $c$ permutes the odd residues, so different admitted
source indices give different outputs. `SingleCarryLattice` checks
the integer index identity, range, exact modular-band equivalences and
uniqueness of the two auxiliary quotients. The full bijection and the
following generating-function algorithm are ordinary proofs.

In fixed dimension three, the signed unimodular construction of
[Barvinok--Pommersheim, Theorem 4.4](https://library.slmath.org/books/Book38/files/barvinok.pdf)
acquires the lattice generating function in polynomial encoding size
and time. Each term has integer sign and three primitive denominator
rays. This yields a compact representation of
$G(Z)=\sum_w e(2w+1)Z^w$ without expanding its degree.

There is an exact binary-field specialization even at poles of the
individual rational terms. At $z\ne0$ in $\mathbb F_{2^D}$, $D\ge3$,
choose three binary-linearly independent elements $\eta_i$ and substitute
$$
 X_i=z^{\ell_i}(1+\eta_i\varepsilon),\qquad \ell=(c,0,-K).
$$
For a primitive ray $v$, a singular factor has linear coefficient
$\sum_i(v_i\bmod2)\eta_i\ne0$. Every singularity is therefore simple,
and each term has pole order at most three. Numerator jets through
degree three and original denominator-factor jets through degree four
suffice for its Laurent constant. Sum these constants and multiply by
$z^{(c-1)/2-K/2}$ to obtain $G(z)$ exactly. At zero, evaluate $e(1)$
directly. The finitely many smaller fields admit fixed-dimensional
residue-class counting. Retaining the original integer-signed
multivariate expression avoids reduction of rational coefficients with
even denominators.

Thus one supplied single-scale carry fingerprint has polynomial
acquisition and evaluation cost in its encoded parameters and field
degree. This is an algorithmic existence proof using the cited lattice
algorithm; the corresponding compiler is not yet implemented here.
Repeated carries can increase lattice dimension or denominator index.
Their total encoded size and processing cost require a further bound,
potentially the correlated expected-work criterion of Section 131.
The bundled $H<K$ inverse-carry correction is not covered by this
fixed-scale linear encoding.

The simple-zero mechanism is now checked in `PrimitiveRayFirstOrder`:
actual signed unit powers give the coefficient sum, an integer Bézout
certificate gives a nonzero parity vector, and binary independence gives
nonvanishing. Full-series interpretation and the generating-function
algorithm remain ordinary proofs.

At the required precision, $(\eta\varepsilon)^5=0$, so
$(1+\eta\varepsilon)^8=1$. Every signed perturbation exponent can
therefore be reduced modulo eight before jet powering. The actual unit,
its exponent-eight relation and the signed reduction are checked in
`DegreeFourJetExponent`. Scalar exponents at a nonzero field point
separately reduce modulo $2^D-1$. Reading large exponents and acquiring
these reductions remain charged; only their jet powers become bounded.

## 133. Whole translation words and two-sheet carry composition

Fix $K=2^h$ and canonical odd residues $0<x<K$. For odd integer $c$,
write
$$
 R_cx=cx\bmod K,\qquad
 \epsilon_c(x)=\lfloor cx/K\rfloor\bmod2.
$$
Writing $bx=R_bx+Kq$ and using that $a$ is odd gives
$$
 \epsilon_{ab}(x)=\epsilon_a(R_bx)+\epsilon_b(x).
$$
Thus the XOR of carries along a coherent scale word is one endpoint
carry. The endpoint scale must be retained modulo $2K$: reducing a
canonical product $ab=c+Kq$ modulo $K$ alone discards the constant
phase $q\bmod2$. Multiplying $m$ supplied bounded-width scales modulo
$2K$ acquires the endpoint in $O(m(h+1)^2)$ bit work, without expanding
the carry masks. Reading and reducing wider inputs are additional work.

In the coordinates $f=s(u)+\iota(v)$, with half restrictions
$u=f_0+f_1$, $v=f_1$, the upper action is
$$
 \widetilde T_c=
 \begin{pmatrix}T_c&0\\E_c&T_c\end{pmatrix},
 \qquad E_cf=T_c(\epsilon_cf).
$$
Its product has lower-left block $E_aT_b+T_aE_b=E_{ab}$.
No product of two carry operators appears. Once a contribution enters
the periodic subspace, later scale actions keep it there. The actual
Boolean-sheet encoding, pullback composition and triangular linear-map
identity are checked in `TwoSheetCarryComposition`; their modular
instantiation is the ordinary cocycle proof above.

For two tensor legs retain the four types
$s\otimes s$, $s\otimes\iota$, $\iota\otimes s$ and
$\iota\otimes\iota$. Whole words collapse on each leg before this
four-block expansion, leaving at most one endpoint carry per leg.
The blocks remain correlated parts of one tensor. A polynomial-size
supplied list of such words has polynomial normalization cost; this
does not bound a branching product of sums or the number of distinct
acquired seeds.

A concrete certificate family respects this rule. Opposite-leg
transport preserves the inverse-product kernel and sends
$$
 (T_a\otimes T_{a^{-1}})D_c(f)=D_{ca^{-2}}(T_af).
$$
Transport an entire supplied coefficient certificate and target
together, retaining its constants. A transport word reduces to its
endpoint. Translated section seeds also preserve packet readout:
substitute $x=az$ and test the scale $Na^{-2}z^{-2}\bmod M$ in
the retained packet set. Complete packets use at most four roots at
the lower width, with the scale residue adjusted by $a^2$; clipped
packets additionally test their actual upper-scale membership. In the
raw seed and interval-window language, the respective costs remain
$O(k+h^2)$ and $O(k^2+h^2)$ after word normalization.

Selecting one half is a separate operation. Its coordinate matrix is
$$
 \Pi=\begin{pmatrix}I&I\\0&0\end{pmatrix},
 \qquad
 \Pi\widetilde T_a\Pi\widetilde T_b(u,0)
 =\bigl((T_a+E_a)(T_b+E_b)u,0\bigr).
$$
This contains $E_aE_b$, as the Lean expansion explicitly checks.
Such a product can also occur when an extracted correction operand
is reused as a seed at a later descent. It is not the off-diagonal
block of a whole translation word. The new normalization therefore
removes carry-depth growth from coherent transports; interleaved
section selection and general recursive coefficient acquisition still
enter the expected-work analysis of Section 131.

## 134. Inverse-lift correction pairs and transposed rows

Some extracted carry products also admit exact normalization. Fix one
width and choose $d=a^{-1}\bmod2K$, retaining the inverse lift. The
cocycle gives
$$
 \epsilon_d(R_ax)=\epsilon_a(x).
$$
Writing $M_e$ for multiplication by a binary mask, it follows pointwise
that
$$
 E_dE_a=M_{\epsilon_a},\qquad
 E_aE_d=M_{\epsilon_d},\qquad
 E_aE_dE_a=E_a,\qquad E_dE_aE_d=E_d.
$$
Replacing $d$ by its complementary lift $d+K$ makes both products
$E_{d+K}E_a$ and $E_aE_{d+K}$ zero. Consequently an alternating
inverse-lift carry word reduces to length at most two. For a supplied
seed, both starting orientations produce only
$f,E_af,E_df,\epsilon_af,\epsilon_df$. This describes typed
alternating words; it does not assert invariance of their span under
arbitrary further carry operations or changes of width.

There is an immediate application to an actual root certificate.
Transposition sends $D_a(f)$ to $D_d(T_af)$. Its correction seed is
$$
                 E_d(T_af)=T_d(E_af)=\epsilon_af.
$$
The forward row and its transpose thus share one acquired carry
predicate and its translate. The same rule applies separately to the
two seeds of a polar row, retaining their coefficient vectors. With a
canonical inverse only modulo $K$, an additional known constant phase
must be included: if $ad_0\equiv1+\eta K\pmod{2K}$, then
$E_{d_0}(T_af)=(\epsilon_a+\eta)f$.

For a raw modular-interval seed, all four nontrivial functions above
use at most one fixed-scale carry predicate. The lattice construction
of Section 132 applies; for $\epsilon_af$, use the source index as
the generating-function exponent. The resulting fixed-dimensional
acquisition avoids counting an inverse-pair chain as a growing list
of independent carry constraints. Unrestricted same-letter products
and different-width extractions retain their separate costs.

`InverseCarryPairs` checks the projection, triple-product, complemented
product and inverse-pullback transport identities as actual gated pullbacks by
an equivalence and its inverse. These function identities require only
a zero-valued codomain. The identification with modular carries,
alternating-word normalization and acquisition bounds remain the ordinary
arguments above.

## 135. Acquired carry geometry and a signed cone certificate

The three-dimensional construction in Section 132 admits explicit
nondegenerate vertex data, including singleton integer bands. Put
$\delta=(c-1-K)/2$ and
$$
 F(u,t,v)=(u,\alpha u+\beta-pt,cu+\delta-Kv).
$$
Its three integer coordinates must belong to $[A,B)$, $[L,U)$ and
$[0,K/2)$, respectively. For integer $z,l,h$,
$$
 l\le z<h\quad\Longleftrightarrow\quad
 l-\tfrac12\le z\le h-\tfrac12.
$$
Empty bands are direct. Every nonempty band has positive width after
this lattice-equivalent replacement. Since $pK\ne0$, the explicit
inverse of $F$ sends the eight box corners to eight distinct exposed
vertices. The supporting normal cone at each vertex is generated by
the appropriately signed vectors
$$
 (1,0,0),\qquad(\alpha,-p,0),\qquad(c,0,-K).
$$
Its unnormalized determinant has absolute value $pK$. This differs
from the primal ray index $K$ when $p\mid K$ and $c$ is odd.
`SingleCarryBoxGeometry` checks the padding equivalence, its actual
carry-band specialization, the affine inverse, distinct exposed corners,
the complete supporting-normal characterization and both determinant
formulas. The polyhedral and lattice-index interpretations are ordinary.

Here is an explicit acquisition bound for the signed dual decomposition.
For a nonsingular integer normal matrix $U$, put $J=|\det U|$.
Exact three-dimensional LLL applied to the integer lattice
$JU^{-1}\mathbb Z^3$ supplies a nonzero
$\lambda\in U^{-1}\mathbb Z^3$ with
$$
 \|\lambda\|_2\le\sqrt2\,J^{-1/3}.
$$
Set $w=U\lambda\in\mathbb Z^3$ and choose its sign so some
$\lambda_i>0$. Replacing column $i$ by $w$ gives a child with
coefficient $\mathrm{sign}(\lambda_i)$ and determinant
$\lambda_i\det U$; zero coordinates give no child. The cone identity
holds modulo lower-dimensional cones. Applying polarity before lattice
valuation removes these errors as line-containing cones. It would not
justify discarding primal boundary points.

Each child index satisfies $J'\le\sqrt2 J^{2/3}$. For $J\ge8$,
subtracting $\tfrac32\log2$ from $\log J$ makes this a contraction
by $2/3$. The branch depth until $J<8$ is therefore
$O(\log(1+\log J))$, and at most three children per node give
$$
 O\!\left((1+\log J)^{\log_{3/2}3}\right)
$$
leaves. At indices $2$ through $7$, choose a nonintegral column
$U^{-1}e_j$ and take its componentwise fractional part as $\lambda$.
Then $w=e_j-U\lfloor U^{-1}e_j\rfloor$ is integral and every child
index strictly decreases, without enumerating a fundamental domain.
All split coordinates satisfy $|\lambda_i|<1$, so each new ray has
maximum coordinate at most three times the previous maximum. The
encoded width grows by only a constant per level. Exact lattice
reduction and all node arithmetic consequently have polynomial bit
cost; the leaf bound is not itself the whole runtime bound.

At an index-one normal leaf, let $V=-U^{-\mathsf T}$. For the original
rational vertex $v$, its tangent-cone lattice points are exactly
$$
 (v+\mathrm{cone}(V))\cap\mathbb Z^3
 =V\lceil V^{-1}v\rceil+V\mathbb Z_{\ge0}^3.
$$
Thus the numerator is acquired by rounding in unimodular coordinates.
`UnimodularConeLattice` checks this lattice-set identity and uniqueness
of the nonnegative integer offset from compatible rational and integer
linear equivalences. Acquisition of those equivalences from an integer
determinant-one matrix is separate.
Retaining the original vertex, split relations, signs and these leaf
ceilings gives a replayable certificate for the signed expression.
The global cone, polarity and generating-function identities remain
ordinary proofs. This construction controls one acquired carry; the
number and dimensions of later coupled acquisitions still enter the
fixed-input expected-work criterion of Section 131.

## 136. One cone catalogue for a whole prefix family

Fix $\alpha,p,c,K$ in Section 135. The interval endpoints
$A,B,L,U$ and the affine constant $\beta$ may vary. Every nonempty
query has the same eight oriented normal cones: none of their ray
generators depends on those five varying integers. Acquire a signed
unimodular decomposition for each orientation once and retain its
leaf signs and bases. Denote the total number of retained leaves by
$H$. Empty bands return zero directly.

For a subsequent prefix query, acquire the eight vertices from the
new padded endpoints. A retained leaf with primal basis $V_j$ and
corner label $s_j$ has numerator
$$
 n_j(\beta,A,B,L,U)
   =V_j\left\lceil V_j^{-1}
                  v_{s_j}(\beta,A,B,L,U)\right\rceil.
$$
Its sign and all denominator rays are unchanged. Thus all prefixes
in this family share one acquired cone catalogue; they are not
enumerated before a query arrives. Each actual query needs only
eight rational vertices and $H$ integer numerator updates. If all
input and acquired leaf coordinates have at most $b$ bits, a
conservative schoolbook bound for these updates is $O(Hb^2)$.
The initial catalogue acquisition remains charged once, and every
later query or use is still charged.

The corresponding two-apex translation is also Lean-checked: changing
$v$ to $v'$ translates the lattice cone by the integer vector
$V\lceil V^{-1}v'\rceil-V\lceil V^{-1}v\rceil$. The cone basis and
unique nonnegative offset remain the same.

At a fixed nonzero $z\in\mathbb F_{2^D}$, $D\ge3$, and fixed linear form
$\ell$, all denominator jets, their valuations and their normalized
inverses are likewise independent of the prefix. Cache those data
once in records indexed by the retained leaf incidences. Numerator
powers may be computed directly, without a growing lookup cache.
Scalar numerator exponents reduce modulo $2^D-1$ and their
perturbation exponents modulo eight. With schoolbook field arithmetic,
$q$ supplied prefix queries consequently have the conservative bound
$$
 A(b)+O\!\left(D^2+(q+1)H\bigl((b+D)^2+D^3\bigr)\right),
$$
where $A(b)$ pays initial signed-cone acquisition and its certificates.
This is an ordinary construction of a shared evaluator. The current
supplied-term evaluator shares caches within a call; retaining a
catalogue and those caches across calls is an additional implementation.
Exact values remain valid for adaptively selected prefix endpoints.
Any use of a reused random point to infer polynomial identities must
separately justify its error bound under the actual query law.

For a varying family of affine coefficients, use one such catalogue
per actually acquired coefficient tuple. Its contribution to the
expected-work ledger is acquisition on first discovery plus every
subsequent numerator update and coefficient operation. This can
preserve a whole prefix family without requiring one small affine-XOR
profile for each member. It does not yet bound the number of new
coefficient tuples, higher-dimensional coupled constraints or the
complete inverse-kernel readout. Those quantities, over the visited
queries on each fixed $N$, are the remaining averaging target.

## 137. A finite algebra for repeated canonical corrections

At one fixed width $K=2^h$, $h\ge2$, put $H=K/2$. For canonical odd
$x$, use the pushforward convention
$$
 R_cx=cx\bmod K,\qquad
 \epsilon_c(x)=\lfloor cx/K\rfloor\bmod2,\qquad
 E_c=T_cM_{\epsilon_c}.
$$
For $c=3$ the carry-one branch is exactly $K\le3x<2K$, and the
actual modular step on this branch is $3x-K$. Put $a=3^m$. A path of
$m$ consecutive carry-one steps exists precisely when
$$
 |a(x-H)|<H;
 \qquad F_m(x)=H+a(x-H)
$$
is its endpoint. Intermediate conditions follow from the final one by
dividing out positive powers of three. Since $H$ is even and $x$ odd,
neither endpoint equality occurs. Thus
$$
 E_3^m=T_{3^m}M_{S_m},\qquad
 S_m=\{x\text{ canonical odd}:|3^m(x-H)|<H\}.
$$
Writing $J=\lfloor(H-1)/a\rfloor$ and $x=2u+1$, the source is the
single half-open index interval
$$
 \left[\left\lfloor\frac{H-J}{2}\right\rfloor,
       \left\lfloor\frac{H+J+1}{2}\right\rfloor\right).
$$
It is nonempty exactly when $3^m<H$. Consequently $E_3^\nu=0$ for
the least $\nu$ with $3^\nu\ge H$, and $\nu\le h$. A binary-encoded
depth $m\ge h$ returns zero before constructing $3^m$. Otherwise all
parameters have $O(h)$ bits and binary powering and endpoint acquisition
cost $O(h^2\log(h+1))$ schoolbook bit operations, in addition to reading
the supplied depth. This constructs a descriptor, without listing its
support. The exceptional modulus two has $E_3=I$.

For $K\ge8$, let $S=T_{-1}$. The four canonical square-class scales
$1,3,K-3,K-1$ satisfy
$$
 E_1=E_{K-1}=0,\qquad E_{K-3}=SE_3,\qquad
 S^2=I,\qquad SE_3=E_3S.
$$
Indeed, for a nonzero remainder of $cx$ modulo $K$,
$$
 \left\lfloor\frac{(K-c)x}{K}\right\rfloor
 =x-\left\lfloor\frac{cx}{K}\right\rfloor-1,
 \qquad (K-c)x\bmod K=K-(cx\bmod K).
$$
On odd inputs the quotient parities agree; reflection also preserves
the scale-three gate. Every supplied correction-only expression can
therefore be represented as
$$
 A(E_3)+SB(E_3),\qquad \deg A,\deg B<\nu,
$$
with binary coefficients. Its multiplication rule is
$$
 (A+SB)(C+SD)=(AC+BD)+S(AD+BC)\pmod{E_3^\nu}.
$$
An expression DAG with $L$ nodes compiles in $O(Lh^2)$ binary
coefficient operations. Applied to $R$ supplied seeds, its whole
correction-only closure is contained in the span of at most $2hR$
explicit transformed masks. The descriptors need not be independent;
rank computation, seed acquisition and requested readout remain charged.

For a raw compact seed $f$ in index $u$, put
$B=H(a-1)$ and $\delta=(a-1-B)/2$. On the surviving source interval
$U_m$, the output index is $w=au+\delta$. For nonzero field point $z$,
$$
 G_{E_3^mf}(z)=z^\delta\sum_{u\in U_m}f(u)(z^a)^u.
$$
Reflection replaces this by
$z^{H-1-\delta}\sum_{u\in U_m}f(u)(z^{-a})^u$.
Thus the existing two-dimensional compact-mask evaluator applies to
one clipped seed at a transformed point. Zero is handled directly from
the preimage of output index zero. A whole operator polynomial can
require $2\nu$ such evaluations; their costs are all included.

This transformation also admits a useful expectation bound. Choose
$D=2^s\ge2$. Since $2^D$ is four or seven modulo nine,
$\nu_3(2^D-1)=1$. On $\mathbb F_{2^D}^{\times}$ the map
$z\mapsto z^{\pm3^m}$ has at most three preimages per value, regardless
of $m$. For any fixed nonnegative evaluation-cost function $C$,
$$
 \frac{1}{2^D-1}\sum_{z\ne0} C(z^{\pm3^m})
 \le \frac{3}{2^D-1}\sum_{y\ne0}C(y).
$$
Applying this separately to each fixed descriptor and summing needs no
independence among the transformed points. The earlier expected
compact-mask bound survives a constant factor, with descriptor
acquisition and the additional field powers charged separately. The
family must be fixed before sampling the point, or satisfy the
ideal-path coupling of Section 128. This controls evaluation of the
acquired family; the expected number of acquired families remains a
separate quantity.

`RepeatedTripleCarry` checks the actual quotient gate, modular path,
affine endpoint, sharp odd-support cutoff, reflection and gated pullback
powers. `CanonicalTripleCarry` checks the complementary quotient and
remainder and the canonical reflected pullbacks. Transposition on the
finite odd domain gives the pushforward interpretation used here. The
operator-polynomial compiler, complexity bounds and finite-field
specialization are ordinary proofs. `BoundedFiberCost` checks the exact
finite fiber-sum identity, its cost inequality and the shared-sample
family sum; the three-preimage property of these field powers is the
ordinary cyclic-group argument above.

## 138. The boundary of the correction algebra

The preceding closure is at a fixed width and uses correction
operators. Translations occurring between extractions require their
own treatment. Already $T_3$ is outside that small algebra: for $K\ge8$,
$E_3^m\delta_1=0$ for $m\ge1$, so every $A(E_3)+SB(E_3)$ sends
$\delta_1$ into the span of $\delta_1,\delta_{K-1}$, whereas
$T_3\delta_1=\delta_3$.

There is a stronger statement about acquiring the entire mixed
operator algebra. Let $Q=(\mathbb Z/K\mathbb Z)^\times/\{1,-1\}$
and $M=|Q|=2^{h-2}$. Multiplication by three is one cycle on $Q$:
three has order $M$ and its subgroup does not contain minus one.
These facts follow from $v_2(3^{2^j}-1)=j+2$ for $j\ge1$ and
reduction modulo eight, with $h=3$ checked directly.

The reflection-invariant gate $e=\epsilon_3$ has
$q=\lfloor(K+5)/12\rfloor$ points on $Q$. Since $K$ is eight or
sixteen modulo 24, $q$ is odd. Regard $e$ as an element of
$\mathbb F_2[C_M]$. Frobenius gives $e^M=1$, so its translates
span all functions on $Q$.

On reflection-invariant functions, write $T$ for the induced cycle.
The algebra generated by $T_3,E_3$ contains $M_e=T^{-1}E_3$ and all
its conjugates $T^jM_eT^{-j}$. Their span contains every point
diagonal. Hence it contains every matrix unit
$$
 M_{\delta_i}T^{i-j}M_{\delta_j}.
$$
Its restriction is the full algebra $\mathrm{Mat}_M(\mathbb F_2)$,
and its dimension is at least $M^2=2^{2h-4}$. This is a bound on
explicitly acquiring the whole algebra. A supplied expression DAG,
its requested entries, or a sampled subset may admit a much smaller
evaluation; the dimension statement supplies no lower bound for those
tasks.

Width changes also retain lift information. The carry-friendly lift of
$K-3$ to modulus $2K$ is $K-3$, whereas the next canonical menu uses
$2K-3$. They differ by $K$ and complement the carry at the lower
width. The same applies to $K-1$ and $2K-1$. Thus the fixed-width
normal form cannot be substituted at all recursive widths without
retaining the lift or its phase correction.

The resulting route is precise: normalize actual correction-only
blocks before acquisition, retain intervening translations and lifts
as typed data, and charge only the mixed expressions reached by the
prefix procedure. For each fixed input, their joint expected
acquisition and readout work is the quantity to bound. It is not
necessary to acquire their full operator closure, or to make every
possible profile small.

## 139. Two correction blocks share one intervening quotient

The fixed-dimensional acquisition extends beyond correction-only words.
Let $K=2^h$, $h\ge2$, $H=K/2$, and let $s$ be a supplied canonical
odd unit. Consider
$$
                         E_3^bT_sE_3^a f.
$$
If either depth is at least $h$, the result is zero. Otherwise put
$A_0=3^a$, $C_0=3^b$, and
$$
 \delta_j=-\frac{(H-1)(3^j-1)}2.
$$
Section 137 acquires the source intervals $U_a,U_b$ of the two
correction blocks. The first block sends index $u$ to
$A_0u+\delta_a$. Multiplication by $s$ sends an arbitrary odd index
$v_0$ to $(sv_0+(s-1)/2)\bmod H$. Thus, with
$\gamma=s\delta_a+(s-1)/2$, the intermediate index is
$$
                 v=sA_0u+\gamma-Hq.
$$
Requiring $v\in U_b\subseteq[0,H)$ determines the integer quotient
$q$ uniquely. The last correction gives output index
$w=C_0v+\delta_b$.

For a raw seed
$$
 f(u)=[A\le u<B]\,[L\le\alpha u+\beta\bmod p<U],
 \qquad 0\le A\le B\le H,\quad0\le L\le U\le p,\quad p>0,
$$
the exact support is consequently described by just three interval
bands in integer variables $(u,t,q)$:
$$
 \begin{aligned}
 u&\in[A,B)\cap U_a,\\
 \alpha u+\beta-pt&\in[L,U),\\
 sA_0u+\gamma-Hq&\in U_b.
 \end{aligned}
$$
Every accepted source has a unique pair $(t,q)$. Its generating
monomial has exponent
$$
                  C_0sA_0u-C_0Hq+C_0\gamma+\delta_b.
$$
The affine map to these three bands has determinant $pH$. Therefore
the padded-box, signed-cone and specialization construction applies
in dimension three, independent of both block lengths. Nonzero blocks
have $O(h)$-bit parameters; arbitrary supplied raw-mask coefficients
contribute their own encoded lengths. If $s=3^r\bmod K$ is specified
by a binary exponent, its modular powering costs
$O(h^2(1+\log(r+1)))$ schoolbook work, in addition to input reading.
No translation orbit or carry history is enumerated.

This also preserves an entire output-prefix family. A condition
$P\le w<Q$ replaces $U_b$ by its intersection with
$$
 \left[\left\lceil\frac{P-\delta_b}{C_0}\right\rceil,
       \left\lceil\frac{Q-\delta_b}{C_0}\right\rceil\right).
$$
A final reflection replaces the requested output interval by
$[H-Q,H-P)$ before this step. For fixed $(h,a,s,\alpha,p)$, the cone
normals remain unchanged as $b$, the interval endpoints and $\beta$
vary. One catalogue therefore serves these queries. The output linear
form and transformed field point can change with $b$; their denominator
evaluations must still be charged.

The result is an exact two-block amalgamation with polynomial
acquisition in the modulus bit width $h$ and the other supplied encoding
lengths, not merely in $\log h$. It does not fix the dimension
for arbitrarily many separated blocks: further intervening modular
reductions may introduce further quotients. The relevant expected
complexity parameter is the number of quotients retained after the
available exact reductions, together with the costs of the reached
queries. The present single-carry implementation has a more restricted
third band; this generalized interface requires a separate extension.

`MixedCarryBlocks` checks the actual odd-index multiplication, its
composition with both gated paths, the two-quotient equivalence and
uniqueness, and the final affine output, range and reflection. Support
endpoint acquisition, output-prefix clipping and the generating-function
and complexity consequences above remain ordinary arguments.

## 140. A short cyclic inverse expression and its quotient readouts

The large mixed algebra of Section 138 still contains structured
elements with short exact descriptions. Use the cyclic coordinates
$Q_h=\langle3\rangle\pmod{\{1,-1\}}$, of size $M_h=2^{h-2}$,
and write the scale-three gate as
$$
 e_h(X)=\sum_{j=0}^{M_h-1}\epsilon_{3,2^h}(3^j\bmod2^h)X^j
 \quad\text{in }R_h=\mathbb F_2[X]/(X^{M_h}-1).
$$
Here $h\ge3$, $e_3=X$, and the singleton quotient at width two has
$e_2=0$. Define $\Omega_m=\sum_{i=0}^{m-1}X^i$: this is the
constant-one function on the cyclic group, whereas the scalar ring
identity is the point mass at its identity element.

The quotient map $\pi:R_h\to R_{h-1}$ sums coefficients in each
two-element fiber. The actual carry identity
$$
 \left\lfloor\frac{3x}{2H}\right\rfloor+
 \left\lfloor\frac{3(x+H)}{2H}\right\rfloor
 =\left\lfloor\frac{3x}{H}\right\rfloor+1
$$
implies $\pi e_h=\Omega_{M_h/2}+e_{h-1}$. Further quotient maps
kill the constant-one function, so the same form holds at every lower
quotient. In particular the final augmentation is one and
$e_h^{M_h}=1$. Its inverse $g_h$ has the exact Frobenius product
$$
 g_h(X)=e_h(X)\prod_{j=1}^{h-3}
       (\Omega_{M_h/2^j}+e_{h-j})(X^{2^j}).
$$

For an odd-augmentation element $e$ in an even cyclic group algebra,
$e\Omega=e^{-1}\Omega=\Omega$ and $\Omega^2=0$. Hence
$(e+\Omega)^{-1}=e^{-1}+\Omega$. Also the quotient of $e_h$ to
$Q_3$ is $\Omega_2+e_3=1$ for $h\ge4$. With
$\Omega_{\mathrm{even}}=\sum_iX^{2i}$, these identities give the
shorter recurrence
$$
 \boxed{g_h(X)=e_h(X)g_{h-1}(X^2)+\Omega_{\mathrm{even}}},
 \qquad g_3=X.
$$
This is an $O(h)$-node arithmetic expression with implicit gate inputs,
inflation, addition and cyclic multiplication. An individual input
coefficient $e_h[j]$ is acquired in polynomial work by modular powering.
Its whole generating polynomial is in cyclic exponent coordinates;
the physical odd-index compact-mask evaluator does not directly
evaluate it. The expression size therefore leaves its requested
coefficient contractions to be priced.

Their exact form is now explicit:
$$
 g_h[j]=[j\text{ even}]+\sum_{l\bmod M_h/2}
                  e_h[j-2l]g_{h-1}[l].
$$
At $a=3^j\bmod2^h$ and $x=[3^l]\in Q_{h-1}$, the first factor is
$\epsilon_{3,2^h}(ax^{-2}\bmod2^h)$. Its value is unchanged by
either sign or lift of $x$. Thus a top coefficient requires a weighted
inverse-square carry contraction; the current affine interval
evaluator does not supply that operation.

There is nevertheless an acquired readout family. For $3\le\ell<h$,
the quotient ring map sends
$$
 \pi_{h-\ell}g_h=\Omega_{M_\ell}+g_\ell.
$$
Every readout whose weight depends only on $Q_\ell$ therefore reduces
to the shared lower inverse. Acquire its $M_\ell$ coefficients and
invert by the Frobenius product. Even elementary polynomial products
use $O(\ell M_\ell^2)$ binary coefficient work, with gate acquisition
and weight evaluation additionally charged. For
$\ell=O(\log h)$ this gives polynomial total work without acquiring
the top inverse array. Arbitrary factor-prefix weights need not have
that quotient dependence.

`CyclicGateInverse` checks the actual natural quotient/parity fold
and the characteristic-two norm and inverse-lift identities. The
realization by cyclic quotient and inflation maps, the full inverse
expression, and these acquisition bounds remain ordinary proofs.

## 141. A carry-prefix family with acquired pair contractions

Fix $K=2^h$, $h\ge3$, and put $M=K/4$. The subgroup
$G=\langle3\rangle$ consists of the unit residues one and three modulo
eight and has order $M$. With $T_af(x)=f(a^{-1}x\bmod K)$, define
over $\mathbb F_2$
$$
 e=\mathbf1_G\epsilon_3,\qquad
 F_r=\sum_{j=0}^{r-1}T_3^je.
$$
The guard is part of the definition. The reflection-invariant gate on
all units would give a different kernel family. The odd augmentation
of $e$ gives $F_M=\mathbf1_G$ and $F_{r+2M}=F_r$. Thus an endpoint
word can be read and reduced modulo $2M$ before further arithmetic.

The carry cocycle, retaining its lift modulo $2K$, gives
$$
 F_r=\mathbf1_G(\epsilon_3+\epsilon_b),
 \qquad b=3^{1-r}\bmod2K.
$$
For a supplied unit $a$ and $d=a^{-1}\bmod2K$, it also gives
$$
                  T_aF_r=\mathbf1_{aG}
                            (\epsilon_{3d}+\epsilon_{bd}).
$$
The two copies of the carry of $d$ cancel. Each carry scale is reduced
modulo $2K$; its possible $K$-phase contributes a constant on the
guarded coset. These are exact point-membership formulas using
polynomial-bit modular powers.

Each translated feature also has an acquired physical-index generating
function. On either coset write $x=8v+j$, with its two permitted
residues $j\bmod8$ and $0\le v<M/2$. For a canonical odd scale $c$,
$$
 \epsilon_c(8v+j)
   =[M/2\le(cv+\lfloor cj/8\rfloor)\bmod M<M],\qquad
 \frac{x-1}{2}=4v+\frac{j-1}{2}.
$$
Consequently each guarded carry uses two raw compact-mask queries at
$z^4$, with prefactors $z^{(j-1)/2}$. A translated $F_r$ uses at most
four such queries and an elementary geometric guard term. The map
$z\mapsto z^4$ is bijective on a finite field of characteristic two,
including zero. For any fixed finite family of cost functions,
$$
 \sum_z\sum_i C_i(z^4)=\sum_i\sum_z C_i(z).
$$
Thus these shared transformed evaluations have exactly the same summed
mean costs; no independence between their points is required. Adaptive
choice of the family still requires the earlier sampling or coupling
premises.

There is a direct exact contraction of every pair, without a field
fingerprint. For any sequence $w$ in characteristic two, put
$$
 H_w(n)=\sum_{q<\lfloor n/2\rfloor}w(2q+(n\bmod2)).
$$
The adjacent-prefix identity
$H_w(n)+H_w(n+1)=\sum_{i<n}w(i)$ proves, by induction,
$$
 \sum_{i<r}\sum_{j<s}w(i+j)=H_w(r)+H_w(s)+H_w(r+s).
$$
Apply this to $w(t)=K_N(e,T_{c3^t}e)$. Transport and the involution
identity give
$$
 w(2q+\eta)=
       \sum_{x^2=(c3^\eta)^{-1}N\bmod K}(T_3^qe)(x).
$$
Hence, writing
$$
 R_d(N,c)=\sum_{x^2=(c3^{d\bmod2})^{-1}N\bmod K}
                      F_{\lfloor d/2\rfloor}(x),
$$
we obtain
$$
 \boxed{K_N(T_aF_r,T_bF_s)
       =R_r(N,ab)+R_s(N,ab)+R_{r+s}(N,ab).}
$$
Only two root sets occur, for scales $ab$ and $3ab$, each with at
most four roots. Each selected-prefix value uses the point formula
above. After input reading and endpoint reduction, a conservative
schoolbook bound is $O(h^3)$ per descriptor pair. Orbit lengths are
not enumerated.

`OrbitPrefixContraction` proves the actual finite rectangular identity
and its geometric-power specialization. `GuardedCarryMask` proves the
quotient, mask and odd-index arithmetic, as well as the finite-field
fourth-power bijection and shared cost identity. The carry-cocycle and
root realization of this family, its full generating function and its
bit-cost bound are ordinary consequences, rather than claims about
the scope of those Lean modules.

## 142. Physical half-prefixes and expected readable-block acquisition

The family has a concrete physical prefix. For odd $0<x<K$, put
$\Theta(x)=[x<K/2]$ and $C_j(x)=[x\equiv j\pmod4]$, $j=1,3$.
Direct quotient arithmetic gives
$$
                       \Theta=\epsilon_{1+K/2}+C_1.
$$
For $h\ge4$, induction by squaring shows
$3^{M/2}\equiv1+K/2\pmod{2K}$. With $s=K/2+3$, the coherent carry
formula and reflection therefore give
$$
                  \Theta=T_sF_{M/2}+T_{-s}F_{M/2}+C_1.
$$
For $h=3$, instead $\Theta=F_2$. The first quotient identity is
checked in `GuardedCarryMask`; the orbit realization is an ordinary
proof.

The added coarse masks have inexpensive pair values. For $h\ge4$,
the sums of $F_r$ on residues one and three modulo four are
$\lceil r/2\rceil\bmod2$ and $\lfloor r/2\rfloor\bmod2$,
respectively, by the gate's quotient to the two-element orbit.
For $h=3$ the two values are exchanged. A mixed pair
$K_N(T_bF_r,C_a)$ selects the component
$Nb^{-1}a^{-1}\bmod4$. Every coarse/coarse pair vanishes: an
admissible residue class contains $K/4$ points, an even number.
Thus the translated $F_r$ and the two coarse masks form a family with
an acquired polynomial pair readout, containing $\Theta$ and all its
multiplicative translates.

Choose a basis $w_1,\ldots,w_t$ of a supplied readable catalogue
from the descriptors themselves, and extend it to a basis of the
acquired ambient function space $V$. Let $W$ be its span. The Gram
entries $G_{ij}=K_N(w_i,w_j)$ read the whole block $W\otimes W$.
For a tensor $Q$, separate its first $t\times t$ coordinate block
$Q_{WW}$ from $Q_\perp$. For each other correctly valued source row
$K_N(R_i)=\gamma_i$, retain
$$
 R_{i,\perp}=R_i-(R_i)_{WW},\qquad
 \gamma_{i,\perp}=\gamma_i+K_N((R_i)_{WW}).
$$
Then
$$
 Q\in W\otimes W+\mathrm{span}\{R_i\}
 \quad\Longleftrightarrow\quad
 Q_\perp\in\mathrm{span}\{R_{i,\perp}\}.
$$
If $Q_\perp=\sum_i\mu_iR_{i,\perp}$, its value is
$K_N(Q)=K_N(Q_{WW})+\sum_i\mu_i\gamma_{i,\perp}$.
Thus the readable block is removed with its actual scalar contribution,
and reduction uses the remaining $\dim(V)^2-t^2$ coordinates.

A lazy construction needs only the $P$ distinct Gram entries actually
requested along the visited prefix path. With stable retained entries,
its total pair-readout arithmetic is $O(h^3P)$. Let $A$ charge all
other acquisition, input reading, failed proposals, representation
updates, residual elimination, provenance, coefficient incidences and
verification. Pointwise,
$$
                      C_N\le A_N+c h^3P_N
$$
for a fixed implementation constant $c$, so for each fixed input,
$$
                 \mathbb E[C_N]\le
                      \mathbb E[A_N]+c h^3\mathbb E[P_N].
$$
No independence of acquisition, prefixes or pair requests is assumed.
The expectation is over the construction's actual randomness for this
$N$. A pair that is discarded and later recomputed must be paid again;
either retain it or charge that recomputation in $A_N$.

There are two equivalent ways to target the pair moment. If $U(\omega)$
is the set of retained pair keys used by a run, then
$$
 \mathbb E[P_N]
    =\sum_e\Pr(e\in U)
    =\sum_{j\ge0}\Pr(P_N>j).
$$
`LazyGramExpectation` proves these identities for finite weighted
sample spaces and catalogues, together with the displayed work-bound
implication. The weights may be correlated with all reached decisions.
The usual nonnegative countable versions follow by monotone convergence;
that measure-theoretic extension is not part of the finite module.
Neither identity requires an algorithm to enumerate unused pair keys.

This permits rare large profiles. Alternatively, the successful-profile
cap criterion applies to a joint encoding-size variable: polynomial
conditional mean on a sufficiently probable successful set, a polynomial
all-outcome capped implementation, and the stated faithful-probe law
suffice for polynomial expected restart work. Marginal mean dimensions
alone are not the criterion. The arithmetic target is now a public
catalogue law that acquires the actual visited prefix tensors in the
readable block modulo correctly valued rows, with one of these expected
work bounds. Arbitrary physical thresholds need not belong to the
half-prefix family already proved here.

## 143. Shared half-prefix lifts make pair readout quadratic

The cubic bound per descriptor pair can be amortized. Normalize each
endpoint $r$ modulo $2M$ and acquire once
$$
                        L_r=3^{1-\lfloor r/2\rfloor}\pmod{2K}.
$$
For $r=2u+e$ and $s=2v+f$, with $e,f\in\{0,1\}$,
$$
 \left\lfloor\frac{r+s}{2}\right\rfloor=u+v+ef,
 \qquad L_{r+s}=L_rL_s3^{-1-ef}\pmod{2K}.
$$
The full-prefix lift used for its compact mask follows from the same
cached value:
$$
                         3^{1-r}=L_r^2 3^{-1-e}\pmod{2K}.
$$
Thus only one modular exponentiation is required per acquired
descriptor. For each pair, the three selected-prefix membership sums
use its two cached lifts and their constant-size product. No new
endpoint-dependent modular exponentiation occurs in the pair readout.

The actual sum $r+s$ is retained after the individual endpoint
normalizations. Reducing this sum modulo $2M$ before halving would
lose its coherent phase, since
$L_{d+2M}=L_d(1+K)\pmod{2K}$. The product formula retains that phase.
Cached translation inverses likewise supply the inverse of $ab$ and
$3ab$ by constant-size modular products.

The remaining pair operations have quadratic schoolbook cost. Newton
inverse lifting doubles precision, with squared widths summing to
$O(h^2)$. For an odd square root, the bit lift from precision $j$
changes $x$ by zero or $2^{j-1}$; retaining its full square allows the
update
$$
                     (x+2^{j-1})^2=x^2+x2^j+2^{2j-2}.
$$
There are $O(h)$ shifts and additions on $O(h)$-bit words, followed
by constantly many verification products. The two root sets contain
at most eight roots in total, and all selected-prefix memberships
use constantly many $O(h)$-bit products. This gives
$$
                          O(Rh^3+Ph^2)
$$
for $R$ acquired descriptors and $P$ requested distinct pairs at a
fixed width. Supplied word reading and all other representation,
coefficient, cache, failure and verification costs remain charged.

Writing $A_N$ for those other costs, the fixed-input expected bound is
$$
 \mathbb E[C_N]\le\mathbb E[A_N]
                     +c_1h^3\mathbb E[R_N]+c_2h^2\mathbb E[P_N].
$$
The variables may be correlated. If $h\le n$ and their respective
means are $O(n^a)$, $O(n^r)$ and $O(n^p)$, the resulting exponent is
$\max(a,r+3,p+2)$. These are whole-path counts. The improvement is
due to sharing acquired lift information across pairs; no additional
distribution premise is used to establish this arithmetic bound.

`CachedPrefixLift` checks the half-sum parity carry, cached group-power
product and its two cases, full-prefix recovery, endpoint shift, its
phase under a supplied power relation, and the doubled endpoint period.
The identification with modular units and the operation-cost analysis
above remain ordinary proofs.

## 144. Base five supplies quarter prefixes and periodic multiscale readout

The subgroup choice can enlarge the concrete prefix family. Put
$K=2^h$, $h\ge3$, $M=K/4$ and
$$
 H=\langle5\rangle=\{x\in(\mathbb Z/K\mathbb Z)^\times:
                                      x\equiv1\pmod4\}.
$$
Its other coset is $-H$. Define
$e=\mathbf1_H\epsilon_5$ and $F_r=\sum_{j<r}T_5^je$.
The coherent order relations are $5^M=1+K\pmod{2K}$ and
$5^{2M}=1\pmod{2K}$. The carry cocycle gives
$$
 F_r=\mathbf1_H(\epsilon_5+\epsilon_{5^{1-r}}),\qquad
 F_M=\mathbf1_H,\qquad F_{r+2M}=F_r.
$$
In particular the seed has odd augmentation on its orbit. For a
translation $a$ with inverse lift $d\bmod2K$,
$$
          T_aF_r=\mathbf1_{aH}(\epsilon_{5d}
                                      +\epsilon_{5^{1-r}d}).
$$

A coset is now one residue $t\in\{1,3\}$ modulo four. For
$x=4v+t$, $0\le v<M$, exact division gives
$$
 \epsilon_c(4v+t)
   =[M\le(cv+\lfloor ct/4\rfloor)\bmod(2M)<2M].
$$
The odd index is $2v+(t-1)/2$. Thus a descriptor has two compact-mask
queries at $z^2$, with their monomial prefactor. Keeping the full odd
lift in this formula preserves its carry phase. Squaring is a bijection
of a finite binary field, so the shared mean-cost identity applies.
The finite rectangular contraction and cached-half-lift identities
also apply with base five. They give two root sets for scales $ab$ and
$5ab$, and $O(Rh^3+Ph^2)$ arithmetic for a supplied catalogue.

Let $C_t(x)=[x\equiv t\pmod8]$, $t=1,3,5,7$. Folding the base-five
carry through one half-turn has no constant correction: the two carry
bits sum to the carry at the lower width. At width three the guarded
seed is the point $5$. Therefore
$$
 \sum_{x\equiv1\ (8)}F_r(x)=\lfloor r/2\rfloor\bmod2,
 \qquad
 \sum_{x\equiv5\ (8)}F_r(x)=\lceil r/2\rceil\bmod2.
$$
A mixed pair with $C_t$ selects the corresponding source residue
$Nt^{-1}a^{-1}\bmod8$, or gives zero if that residue is outside $H$.
Also $K_N(C_t,C_u)=[N\equiv tu\pmod8](K/8\bmod2)$.
Hence these four coarse masks can be included in the readable space.

For $h\ge4$, set $Q=K/4$, $c_1=1+Q$ and $c_3=1+3Q$. The actual
quarter-prefix identity is
$$
 [x<Q]=C_1(x)+C_3(x)
       +[x\equiv3\pmod4]\epsilon_{c_1}(x)
       +[x\equiv1\pmod4]\epsilon_{c_3}(x).
$$
Indeed, write $x=4v+t$. For $t=3$ use $c_1$ and for $t=1$ use
$c_3$; either carry has parity $v+[x\ge Q]$. The coarse terms
contribute $1+(v\bmod2)$.
Both scales belong to the subgroup generated by five modulo $2K$.
Their binary exponents $\lambda_i$ are acquired by successive digit
lifting in $O(h^3)$ schoolbook work. Then
$$
       \mathbf1_H\epsilon_{c_i}=T_{5^{1-\lambda_i}}F_{\lambda_i}.
$$
Reflection supplies the other coset, since $\epsilon_c(K-x)=
\epsilon_c(x)$ for canonical odd $c$. Thus the quarter-prefix uses
two translated descriptors and two coarse masks. At $h=3$ it is simply
$C_1$. The earlier half-prefix identity belongs to this same family.
All pairs between these half- and quarter-prefix representations are
therefore acquired within one readable tensor square.

There is also an exact periodic multiscale closure. Let
$\mathcal N_{h\to j}$ sum over fibers of reduction to modulus $2^j$,
with $3\le j<h$, and let $\iota_{j\to h}$ denote periodic lifting.
The carry fold and translation transport give
$$
 \mathcal N_{h\to j}(T_aF_r^{(h)})
          =T_{a\bmod2^j}F_r^{(j)}.
$$
Consequently a top descriptor paired with a periodic lower descriptor
reduces to the already acquired lower Gram value. Any two proper
periodic lifts have top kernel zero: at their maximum lower width every
pair has an even number of top lifts. A single lower residue class
paired with a top descriptor needs only one lower-prefix membership.
The generating polynomial of a periodic lift is its lower polynomial
times the finite geometric factor
$\sum_{v<2^{h-j}}z^{2^{j-1}v}$, acquired without listing the fibers.
Literal lower sections and products with section guards are separate
operations; this closure does not identify them with periodic lifts.

Changing generators inside the same subgroup can also be normalized.
For a positive integer $k$ and $b=5^k$ coherently modulo $2K$,
$F_r^{\,b}=T_{5^{1-k}}F_{kr}^{\,5}$. The proof is the carry seed
identity followed by $P_k(X)P_r(X^k)=P_{kr}(X)$ for finite geometric
prefixes. Such a generator change need not add a new feature type.
Cross pairs with a separate base-three catalogue are not supplied by
these statements. The two readable tensor squares can instead enter a
common valued span as separate blocks.

`QuarterPrefixCarry` checks the actual quarter-threshold quotient and
mask identities, the four-residue compact-mask arithmetic, and the
square-sample finite cost identity. The subgroup, root, coarse-mask and
multiscale applications above remain ordinary proofs. General thresholds
near the factor scale still require deeper acquired representations.

## 145. Actual prefix queries have a controlled diagonal defect

Return to $K=2^n>N$ and $S=\lfloor\sqrt N\rfloor$. Refine the
original dyadic annuli in $[2,S]$ only at the bisection cuts actually
reached. After $q$ cuts there are $t\le t_0+q$ source cells
$A_i=[\ell_i,r_i]$, with $t_0=O(n)$ and $r_i<2\ell_i$. Put
$$
 B_i=[L_i,H_i]=[\lceil N/r_i\rceil,\lfloor N/\ell_i\rfloor],
 \qquad D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}.
$$
Each value $z_i=K_N(D_i)$ is the parity of the divisors in $A_i$.
The nonempty cofactor windows are disjoint in reverse order. Partition
the target range at **every** $L_i$ and $H_i+1$, including coincident
cuts from empty windows and cuts whose adjacent masks contain no odd
points. This retains $O(t)$ atoms. Omitting an empty window's cut could
merge a gap across its below-$N$ and above-$N$ product regions.

For any atom rectangle, use its extreme odd elements to acquire the
integer product bounds $L,U$. A sufficient exact zero test is
$$
              \left\lceil\frac{L-N}{K}\right\rceil
                 >\left\lfloor\frac{U-N}{K}\right\rfloor.
$$
Empty masks are zero directly. Let $Z$ span the rows certified by these
$O(t^2)$ tests. Within a safe parent rectangle, cross cells and target
gaps miss $N$ by their cofactor inequalities and miss other lifts by
the safe product bound. Hence every original annular promise term and
visited upper-child query satisfies
$$
                    Q_I\equiv\sum_{A_i\subseteq I}D_i\pmod Z.
$$
Cross-annulus cells are included in $Z$ only when their own range test
passes. On the distinct odd-semiprime promise, $\sum_i z_i=1$.

Let $V$ be the acquired common function space, $W$ a readable catalogue,
and $P$ the span of other correctly valued rows. Define
$$
 d(\lambda)=\sum_i\lambda_iD_i,
 \qquad \mathcal L_W=d^{-1}(W\otimes W+Z+P).
$$
Each member of $\mathcal L_W$ has a full tensor certificate and an
acquired value. The query is readable when its cell-incidence vector
belongs to this space. This is an intersection in the full shared
coordinates: outside-support components of a global readable row must
cancel, rather than being projected away.

With only the local atom features outside $W$, there are $s=O(t)$
additional basis directions. Removing the readable square leaves at
most $2(\dim W)s+s^2$ tensor coordinates. Extra transported or global
rows can introduce additional features and keep their own costs.

The untransported local menu also admits a support filter before Gram
acquisition. All its diagonal, zero and valued rows are supported in
$A\times B$, where $A=[2,S]$ and
$B=[\lceil N/S\rceil,\lfloor N/2\rfloor]$. Let $W_A,W_B$ be the
subspaces of $W$ supported in these respective sets. Over the binary
field,
$$
 (W\otimes W)\cap(\mathrm{Fun}(A)\otimes\mathrm{Fun}(B))
                                  =W_A\otimes W_B.
$$
Apply the outside-support restriction to one tensor leg, then the
other; its kernels give the equality. Thus this local relation space
is unchanged if the readable block is replaced by $W_A\otimes W_B$.
If either space is zero, that catalogue supplies no new local relation.
Its two kernels can be acquired from restricted feature coordinates;
for a translated carry prefix, interval restriction just clips each
compact mask's source interval. This takes linear combinations lying
in $W$, rather than declaring all individually clipped masks readable.
Global transported or root rows can violate the common-support premise
and must retain the full intersection. Nor can separate readable
squares be filtered independently when their outside parts may cancel.
More generally, coefficient intersection can precede scalar acquisition:
pay for the Gram entries actually used by a resulting certificate, while
charging every failed coordinate construction and reduction.

A source-cell split has
$D_i\equiv D_{i,0}+D_{i,1}\pmod{Z_{\rm new}}$. The corresponding
coefficient map duplicates coordinate $i$ and is injective. Every old
valued relation maps to a new relation with the same value. Old target
cuts survive the refinement, so old zero rectangles remain available
as sums of newly certified atoms. Therefore, for
$\psi=t-\dim\mathcal L_W$,
$$
 \psi_{\rm new}\le\psi_{\rm old}+1
$$
at a split, and further acquired rows at fixed partition cannot increase
$\psi$. If $a_j$ counts splits and $g_j$ certified defect decreases,
the finite telescope is
$$
       \sum_jg_j+\psi_T\le\psi_0+\sum_ja_j\le t_0+q=O(n).
$$
Discarded certified span would be an additional injection and is not
covered by this bound.

The semiprime promise strengthens the active state. After a truthful
branch choice, every cell outside the chosen interval has integer
divisor count zero individually. Install those semantic zero values in
$P$; they do not follow from an arbitrary parity-zero sum. After the
first positive upper-child choice the current interval has endpoint
ratio less than two, and this persists. It meets at most two original
annuli; earlier bisection cuts are outside or at its endpoints. Thus at
most two source cells are active between queries, and at most three
during the next split. Their known total count one gives
$$
                   \psi\le1\text{ between queries},\qquad
                   \psi\le2\text{ before the next answer}.
$$
The earlier all-lower phase retains the $O(n)$ bound. All outside
tensor coordinates and previously acquired certificates are still kept
when finding new valued relations.

This supplies a precise expected-work target. At each reached history
where the current target is unreadable, let $C_j\ge1$ be the whole
paid acquisition-attempt cost and $G_j$ its certified defect decrease.
If a public policy satisfies
$$
 \mathbb E[C_j\mid\mathcal H_j]
      \le B(n)\,\mathbb E[G_j\mid\mathcal H_j],
$$
then summing over stopped finite traces and taking nonnegative limits
gives expected acquisition work at most $B(n)(t_0+q_{\max})$, where
$q_{\max}=\lceil\log_2(S-1)\rceil$ is the public cut bound. Add the
polynomial boundary, branch and final-verification work separately.
The unit charge rules out infinite zero-cost stalls; an unreadable
target requires continued acquisition or a charged, justified restart.
Expected cost at most $\mu(n)$ and conditional probability at least
$\eta(n)>0$ of a gain of one suffice with $B=\mu/\eta$.
These laws concern actual histories and include failed proposals,
fingerprints, helper calls, reductions, provenance and all retained
outputs. Sampled coordinates additionally require the stated
faithfulness or capped-retry argument.

`DiagonalPrefixQuotient` checks the actual coefficient duplication,
finite row-sum preservation, relation-submodule transport and finite
defect ledger. The interval realization, rank interpretation, semantic
promise application and conditional expected-time argument are ordinary
proofs; the count-one branch core was already checked in
`PrefixParityIsolation`. The remaining arithmetic theorem is a public
catalogue policy with polynomial $B(n)$ for these actual local targets.

## 146. A boundary-directed source and its shared cancellation test

Let $K=2^n>N$, $S=\lfloor\sqrt N\rfloor$, and let
$[\ell,r]\subseteq[2,S]$ be the current source interval. If its
upper child is nonempty on odd arguments, let $a$ be its first odd
argument. Then $3\le a\le r$, $r+2\le2a$, and $r^2<K$.
The following interval of odd scales is nonempty:

$$
 \mathcal C(a,r)=\left\{c\text{ odd}:\;
 \left\lceil\frac Ka\right\rceil\le c\le
 \min\left(K-1,\left\lfloor\frac{K-1}{a-2}\right\rfloor,
                   \left\lfloor\frac{2K-1}{r}\right\rfloor\right)
 \right\}.
$$

Indeed its least member is
$c_0=2\lfloor(K+a-1)/(2a)\rfloor+1$. The inequalities
$K\le ac_0<K+2a$ and $a^2<K$ give $c_0>a$ and
$c_0(a-2)<K$. Multiplying the upper product bound by $r$ and using
$ar<K$, $r+2\le2a$ gives $c_0r<2K$. In particular $c_0<K$.
Every member of the pool has the exact integer-quotient identity

$$
            \left\lfloor\frac{cx}{K}\right\rfloor=[x\ge a]
            \qquad(x\le r,\ x\text{ odd}).
$$

Thus these public sources agree with the desired source-child pattern
on the parent. Integer endpoints give the pool cardinality and rank
map directly. Uniform rank sampling has polynomial expected bit work,
including rejected ranks; it varies the outside pattern without varying
the local predicate. The guarded carries enter the readable orbit-prefix
span through the coherent group descriptors. The two coset guards are
retained separately.

More generally, suppose acquired binary functions $f_i$ have one common
nonzero restriction $g$ on a retained set $A$. Let
$O\lambda=(\sum_i\lambda_i f_i)|_{A^c}$ and
$s(\lambda)=\sum_i\lambda_i$. Their span contains $g$ extended by
zero precisely when

$$
                       O\lambda=0,\qquad s(\lambda)=1
$$

has a solution. Equivalently, the augmented map $(O,s)$ has rank one
larger than $O$. A complete outside-kernel basis therefore supplies a
deterministic witness test: one basis vector must have coefficient sum
one. If such a vector exists, translation by it interchanges the two
coefficient-sum fibers in the kernel, so exactly half of its vectors
are useful. No search through random subsets is needed after acquiring
that kernel.

The common pattern also shares fingerprint acquisition. If $F_i$ is
the full-function fingerprint and $G$ that of $g$ extended by zero,
the outside column is $F_i+G$. For a residue-guarded interval, $G$ is
an elementary geometric sum acquired once. Sampled kernel conclusions
require the simultaneous faithfulness event; this identity does not
make an unfaithful fingerprint exact. All acquisition, elimination and
rejected proposal work remains charged.

For the initial parent $[2,S]$ this particular source has a complete
localization obstruction. Here $S+3\le2a\le S+6$. Every pool scale
has quotient two on
$[2a,\lfloor3S/2\rfloor]$ and quotient three on $[3a,2S]$.
For $S\ge36$ both intervals are outside the parent, contain every
residue class modulo eight, and lie below $K/5$. Thus the scale-three
and scale-five seed carries are zero there and on the parent. For each
inside point, an outside point with the same odd residue and common
carry bit reproduces its entire evaluation row in the initial guarded
pool, seeds and coarse-mask catalogue. Consequently a combination
vanishing outside must vanish inside as well:

$$
                      W\cap\mathrm{Fun}([2,S])=\{0\}.
$$

This statement covers the whole specified initial pool and its reflected
guards. Randomizing within that same span cannot remove it. Additional
translations, different endpoints or outside components of global
valued rows change the tested space. They remain possible ways to
acquire the full diagonal target relation.

Expected complexity still concerns the complete reached path. For an
affine-list representation its node cost depends jointly on term count
and rank profile; separate averages of those quantities are insufficient.
The earlier successful-profile cap theorem permits rare large states.
Suppose the successful size mean is at most $P(n)$ and success has
probability at least $\sigma(n)>0$. Put $B=\lceil2P(n)\rceil$.
If every real capped attempt costs at most $Q(n,B)$ and preserves the
ideal successful runs of size at most $B$, fresh valid retries give
expected work at most $2Q(n,B)/\sigma(n)$. A compulsory comparator whose
every affine representation has profile at least $2^k$ cannot have
that affine mean reduced by reseeding. Retaining its compact prefix
tensor changes the size being charged. The acquisition target is a
useful expected-work law for these actual retained representations and
full tensor certificates.

`BoundaryCarryPool` checks the actual odd-ceiling construction and carry
quotients. `AlignedPrefixKernel` checks the finite localization
equivalence, equal kernel-fiber cardinalities and outside-row
reproduction implication. Group compilation, rank acquisition, the
initial interval realization and the expected acquisition law have
the separate ordinary scopes described above.

## 147. A common multiple controls translated outside repetitions

The preceding obstruction extends to an entire supplied translation
family. Let $L\ge1$ be an odd common multiple of its positive
translation magnitudes $d$. Suppose $S\ge32L+8$. For
$\sigma\in\{0,1\}$ put

$$
 Z_\sigma=
 \left[(2L+\sigma)a,
       \left\lfloor\frac{(2L+\sigma+1)S}{2}\right\rfloor\right].
$$

Every pool carry has quotient exactly $2L+\sigma$ on this interval.
The lower bound follows from $ca\ge K$, and the upper bound from
$cS<2K$. Since $2a\le S+6$, each interval contains at least $8L$
consecutive integers. They lie outside $[2,S]$ and below $K/5$.
For an inside odd $x$, choose an outside $y\in Z_{[x\ge a]}$
with $y\equiv x\pmod{8L}$.

For each $d\mid L$, the same integer $0\le j<d$ makes both
$x+jK$ and $y+jK$ divisible by $d$. The canonical inverse images are
$(x+jK)/d$ and $(y+jK)/d$, and their residues modulo eight agree.
The exact quotient identity is

$$
 \left\lfloor\frac{c((x+jK)/d)}K\right\rfloor
       =\left\lfloor\frac{\lfloor cx/K\rfloor+cj}{d}\right\rfloor.
$$

For the pool scales, replacing $x$ by $y$ adds $2L$ to the numerator
on the right and hence adds the even integer $2L/d$ to the quotient.
For the base seeds $c=3,5$, both original quotients are zero, so the
translated values also agree. All residue guards agree. Negative
translations follow by reflection of the canonical odd arguments.
Consequently every inside evaluation row is again reproduced outside
for the span of all these translated pool, seed and coarse-mask
features. Its source-supported subspace is zero.

This gives an acquired structural test before a field probe: compute
the common multiple of the proposed translation magnitudes and check
the displayed bound. It rules out usefulness of this supported menu
for all random choices within the specified span. It does not cover
arbitrary additional endpoints or global valued rows.

To evade this particular repetition argument, translations can have a
common multiple on the scale of $S$ or larger. Such integers still
have polynomial bit length. For example, an odd translation adjacent
to the public $S$ is acquired by integer square root and rounding, so
this necessary change need not increase the descriptor cost beyond a
polynomial. No positive localization or expected-gain theorem follows
merely from violating the sufficient obstruction bound.

`TranslatedBoundaryPool` checks the actual divisible-lift quotient,
canonical preimage, even shift and general pool band. The simultaneous
outside witnesses, group realization and full span consequence are
ordinary applications; an expected acquisition law remains separate.

## 148. Public endpoint compilation by binary lifting

The boundary scale determines a coherent lift $b=\pm c\pmod{2K}$
with residue one or three modulo eight. Its required exponent in the
base-three family can be acquired explicitly. Choose $p\in\{0,1\}$
from that residue, set $u=b3^{-p}\pmod{2K}$, and acquire
$k$ with $9^k=u\pmod{2K}$. Then $\lambda=p+2k$ and the prefix
endpoint is $r=(1-\lambda)\bmod(K/2)$.

For every $j\ge0$ there is an odd integer $v_j$ such that

$$
 9^{2^j}=1+2^{j+3}v_j,
 \qquad v_{j+1}=v_j+2^{j+2}v_j^2.
$$

Consequently multiplying any odd current value by $9^{2^j}$ preserves
its lower $j+3$ bits and toggles the next bit. Starting from one,
choose the bits of $k$ in increasing order until the product equals
$u$ modulo $2K$. Exactly $h-2$ bit steps suffice for $K=2^h$.
The inverse of three is also explicit: modulo $2^m$, use
$(1+q2^m)/3$ with $q=1$ for odd $m$ and $q=2$ for even $m$.
Verify the completed exponent by direct modular powering.

This uses $O(h)$ bounded-width modular products and $O(h^3)$
schoolbook bit work per endpoint. The current state and chosen-bit
prefix suffice for replay; no cyclic-group enumeration or archive of
all full-width intermediate states is needed. Descriptor acquisition,
syntactic deduplication and the derived guarded-carry coordinate maps
remain charged. `DyadicLogBitLift` checks the actual odd-coefficient
induction and the two next-bit congruences. The complete loop invariant,
inverse formula, implementation and complexity are ordinary applications.

## 149. The large-translation tier has a finite support container

The proposed translation, $t=S$ when $S$ is odd and $t=S-1$
otherwise, admits a further exact reduction. Assume $S\ge512$ and
write $R_t(y)=ty\bmod K$.
For each initial boundary-pool scale $c$, put $\delta_c=2K-ct$.
The pool conditions imply

$$
          0<\delta_c\le K(2a-t)/a<28S,
          \qquad c<5S.
$$

The quotient composition identity, reduced modulo two, gives

$$
 \epsilon_c(R_t y)
       =1+\epsilon_{\delta_c}(y)+\epsilon_t(y),
 \qquad
 \epsilon_3(R_t y)=\epsilon_{3t}(y)+\epsilon_t(y).
$$

Modulo-eight guards stay modulo-eight guards. Thus the pullback of
$W_0+T_tW_0$ lies in a guarded carry space with at most
$m=2q+3\le29$ positive odd slopes, all less than $28S<K/16$.
Including both base seeds adds only $5$ and $5t$.

The inverse image $A'=R_t^{-1}([2,S])$ has no adjacent points in
any fixed modulo-eight residue class: the images of $y,y+8$ differ
by $8t$ or $8t-K$, each too large in absolute value for two points
of $[2,S]$. In that residue class every carry combination is constant
between consecutive rational breakpoints $jK/c$. A nonzero combination
supported in $A'$ can therefore occupy only cells containing a single
residue-class point. An interior singleton cell has two distinct
breakpoints less than sixteen apart, belonging to different slopes.

For distinct slopes $c,d$, define

$$
                    B_{c,d}=\left\lfloor\frac{16cd-1}{K}\right\rfloor.
$$

Every such close pair satisfies
$0<|jd-kc|\le B_{c,d}$ with $1\le j<c$, $1\le k<d$.
Let $g=\gcd(c,d)$. Extended gcd acquires the solutions of
$jd-kc=e$ as an explicit arithmetic progression. Only nonzero
multiples $e$ of $g$ in the displayed range are possible; each has
at most $g$ interior solutions. There are therefore at most
$2g\lfloor B_{c,d}/g\rfloor\le2B_{c,d}$ close pairs.
Each contains at most eight odd integers. Adding the first and last
point of each odd residue class gives a public container $U$ with

$$
                        |U|\le8+16\sum_{c<d}B_{c,d}.
$$

Here every $B_{c,d}<12544$. The short determinant ranges and their
integer solution intervals are acquired without scanning a slope or
the unit domain. The container construction is polynomial in the bit
width and the supplied slope/count bounds, with potentially large
constants. Put $U_A=R_t(U)\cap[2,S]$. Every source-supported
function in the actual catalogue has support contained in $U_A$;
the individual point indicators need not themselves belong to it.

This also controls its local tensor information. Suppose the diagonal
target, the known zero rows and the valued rows are constant on the
same source/target atom rectangles and supported on $A\times B$.
In an intersection certificate,
$T=d(\lambda)-z-p\in W_A\otimes W_B$ is atom-constant and has
first-coordinate support in $U_A$. A source atom containing any point
outside $U_A$ forces its whole row in $T$ to vanish. Only atoms
wholly contained in $U_A$ can remain, and their total number of source
points is at most $|U_A|$.

All rectangles on these covered source atoms have a direct polynomial
readout: for each point $x$, acquire $Nx^{-1}\bmod K$ and test its
target-atom membership. Charge the supplied target partition as well.
These publicly valued rectangles contain all the local information
supplied by the readable square. For the semantic diagonal promise
menu modulo the atom-zero rows, the surviving diagonal values are
instead obtained by direct tests $x\mid N$ on the covered points.
No assertion is made that all localized Gram values vanish when none
of those points divides $N$: other rectangles can contain products
$N+jK$.

Thus this particular tier's local diagonal information is reproduced
by direct checks on an acquired polynomial-size candidate set.
Random choices within the same span cannot add information beyond
that set. The result leaves global or transported rows outside its
common-support and atom-constant hypotheses. The remaining acquisition
problem is effective candidate coverage, a source outside this
low-slope family, or useful full tensor relations involving those
global rows. The container enumeration and its complete arithmetic
application are ordinary proofs, rather than a formalized general
factorization algorithm. `LowSlopePullback` checks the actual quotient
composition, reflected-scale identity and modular-spacing exclusion.
`FiniteSupportAtomReduction` checks the atom-constant remainder
reduction and exact finite covered-fiber cardinality bounds. The
breakpoint container and its arithmetic acquisition remain ordinary.

## 150. Pool before localizing: an exact amalgamation criterion

Let $O$ be restriction outside a required prefix region, and write
$K(W)=W\cap\ker O$ for the supported part of an acquired feature space.
For two acquired spaces, pooling always preserves the individually
supported functions, but can supply more:

$$
 K(W_1)+K(W_2)\subseteq K(W_1+W_2).
$$

Every element on the right has form $u-v$, with $u\in W_1$,
$v\in W_2$ and $Ou=Ov$. This difference belongs to the left side
exactly when its common outside value belongs to $O(W_1\cap W_2)$.
Indeed a common preimage $w$ gives
$u-v=(u-w)+(w-v)$, a sum of old supported vectors. Conversely an
old supported decomposition recovers such a common preimage. Hence

$$
 K(W_1+W_2)=K(W_1)+K(W_2)
 \quad\Longleftrightarrow\quad
 O(W_1)\cap O(W_2)=O(W_1\cap W_2).
$$

In finite dimension the same construction induces

$$
 \frac{K(W_1+W_2)}{K(W_1)+K(W_2)}
 \simeq
 \frac{O(W_1)\cap O(W_2)}{O(W_1\cap W_2)}.
$$

Consequently the number of new independent supported directions is

$$
 g=\dim\bigl(O(W_1)\cap O(W_2)\bigr)
       -\dim O(W_1\cap W_2).
$$

For example, projection onto the first coordinate of $\mathbb F_2^2$
has zero kernel on each of $\langle(1,0)\rangle$ and
$\langle(1,1)\rangle$, but their sum contains the supported vector
$(0,1)$. Thus separately unsuccessful localization tests do not exclude
a successful pooled test. In particular the union of separate finite
support containers need not contain the pooled supported space.

With faithfully acquired common coordinates, Gaussian intersection and
matched preimages acquire these directions in polynomial work in the
supplied coordinate and catalogue sizes. The exact formula supplies an
observable statistic for randomized amalgamation. Its expectation uses
the joint spaces at the actual history; no independence is needed.
Useful progress still means an increase in the acquired diagonal relation
space, rather than merely a new supported function. Charging a complete
attempt against that useful gain retains the earlier conditional
expected-work target. All coordinate acquisition and failed matches are
included in the attempt cost.

`OutsideKernelAmalgamation` checks the actual matched-lift statements,
preservation and equality criterion. The quotient isomorphism, dimension
formula, arithmetic realization and probability law have the separate
ordinary scopes just described.

## 151. A finite global transport menu and its exact readout

Write $\kappa(Q)=\sum_{xy=N\bmod K}Q(x,y)$ over the binary field.
Opposite translations $\rho_a=T_a\otimes T_{a^{-1}}$ preserve this
functional. They therefore supply zero-valued rows

$$
                         Q+\rho_aQ
$$

even when $\kappa(Q)$ is unknown. For every selected unit $a$, include
these whole differences for the current source/target atom rectangles.
Together with the original promise and certified zero rows, they also
supply every transported promise and zero row. No term is cropped back
to its old support. Another consequence is the value-sharing identity
$\kappa(T_af,T_bg)=\kappa(f,T_{ab}g)$; this identifies values, while
the corresponding coefficient differences remain in certificates.

There is a concrete polynomial-size choice of scales. For each odd
source endpoint $x$ and target endpoint $y$, acquire $a=yx^{-1}\bmod K$
and its inverse. Then $(ax,a^{-1}y)=(y,x)$: the scale exchanges that
public corner. There are $m=O(t^2)$ such labels for $O(t)$ atoms.
This alignment alone makes no assertion about target gain.

Let $U$ span all one-variable legs in the target and known rows, and
let $W$ be a single fully readable feature space. Acquire $W_U=W\cap U$.
The tensor basis identity

$$
 (W\otimes W)\cap(U\otimes U)=W_U\otimes W_U
$$

trims the readable square without losing a certificate for these rows.
Choose a basis $u_1,\ldots,u_d$ of $U$ starting with a basis of $W_U$,
whose dimension is $w$. All symmetric tensors on $U$ are separately
readable: polar pairs have value zero and
$r_i=\kappa(u_i,u_i)=\sum_{x^2=N\bmod K}u_i(x)$ uses at most four roots.
For an actual coefficient matrix $q$, retain

$$
 v(Q)=(q_{ij}+q_{ji})_{i<j,\ j>w},\qquad
 c(Q)=\sum_iq_{ii}r_i+
       \sum_{i<j\le w}(q_{ij}+q_{ji})\kappa(u_i,u_j).
$$

The diagonal correction uses the basis coefficient diagonal, not the
physical diagonal values of a nonsymmetric tensor. Mixed coordinates
$i\le w<j$ remain in $v$. Its kernel is exactly
$(W_U\otimes W_U)+\mathrm{Sym}(U)$, and its dimension of coordinates is
$L=\binom d2-\binom w2$.

For known rows $R_j$ of actual values $\gamma_j$, form columns
$M_j=v(R_j)$ and corrected constants $b_j=\gamma_j+c(R_j)$.
The target is acquired precisely when

$$
 \mathrm{rank}[M\mid v(Q)]=\mathrm{rank}M.
$$

Any solution $M\lambda=v(Q)$ gives
$\kappa(Q)=c(Q)+\lambda^{\mathsf T}b$. If $D$ contains all $t$
diagonal target columns, the acquired relation dimension is exactly
$t-\mathrm{rank}[M\mid D]+\mathrm{rank}M$. This measures local progress;
growth of the known global rank alone need not answer a prefix.

For the selected scales, $d=O(mt)$ and there are $s=O(mt^2)$ rows
with $O(mt^2)$ total tensor terms. A conservative finite elimination
bound is $O((s+q)d^4)$ binary operations for $q$ targets, plus all
coordinate acquisition, coefficient formation, root evaluation and
provenance. Dense representations of $W_U$ may still use all original
readable descriptors; their underlying pair costs remain charged.
The specialization $W=0$ tests transport relations and symmetric root
readout without gate Gram entries. It supplies a concrete first test of
global cancellation, followed by enrichment with pooled readable spaces.

The finite transport and symmetric-readout identities have the earlier
checked cores. The complete compiler, endpoint catalogue and rank
application are ordinary constructions. Their polynomial supplied-menu
size does not yet bound the cost of acquiring a useful menu; the actual
conditional cost/gain law remains the next arithmetic theorem.

## 152. Shared transport dependencies and the effective base equations

The global menu admits a sparse presentation that identifies what must
be acquired. The nonempty original source and target atoms are disjoint;
let their indicators be a basis $f_1,\ldots,f_r$ of $U_0$. Empty atoms
retain their zero provenance, and cofactor windows are unions of target
atoms. For a distinct inverse-closed scale set $\mathcal A$ containing
one, label $g_{a,i}=T_af_i$. Define the actual evaluation map

$$
 \phi:\mathbb F_2^{\mathcal A\times\{1,\ldots,r\}}\longrightarrow U,
 \qquad e_{a,i}\longmapsto g_{a,i},\qquad
 \mathcal K=\ker\phi,
$$

where $U$ is the span of these functions. Distinct labels need not be
independent. A symmetric labelled Gram matrix $B$ descends to an actual
bilinear form on $U$ exactly when

$$
                         B(k,e_\ell)=0
                   \quad(k\in\mathcal K,\ \text{all labels }\ell).
$$

A spanning list of dependencies and a spanning list of labels suffice.
Changing a preimage changes either argument by a dependency, so the
descended bilinear form exists uniquely. `LabelledGramDescent` proves
this statement for actual linear and bilinear maps, without assuming a
linear section or that the supplied spanning lists are independent.

Acquire the prescribed diagonal $r_\ell$ from the shared modular roots.
After substituting it, a dependency equation has right-hand side
$k_\ell r_\ell$. Transport contributes the sparse equations

$$
                B_{(1,i),(1,j)}+B_{(a,i),(a^{-1},j)}=0
$$

for the declared atom pairs. Add the original valued equations. With the
full acquired $\mathcal K$, this is equivalent to the previous full
coefficient test. Formal solutions are dual witnesses for this linear
menu; they need not be realized by different modular inverse graphs.

Separate the off-diagonal variables $x$ of the original base Gram block
from the other variables $y$. Write the new equations as $Ax+Cy=b$.
The exact effective equations on $x$ are

$$
                  \lambda^{\mathsf T}Ax=\lambda^{\mathsf T}b
                  \quad(\lambda\in\ker C^{\mathsf T}).
$$

These are necessary and sufficient for extension, by the column-space
annihilator criterion. A target is acquired precisely when its base row
lies in the span of the original rows and these effective rows. Nonzero
dependency rank by itself is insufficient.

There is a useful exact rejection theorem. If all labelled functions
$g_{a,i}$ are independent, the transport menu acquires no new base-query
value, even when all base-pair transport differences are included. Take
any symmetric base matrix $B_0$ satisfying the original equations and
root diagonal. Set the block between copies $a,a^{-1}$ equal to $B_0$.
On a non-involutive copy, set its own block to its prescribed diagonal;
set all other cross-copy blocks to zero. On an involutive copy use $B_0$.
The last choice has the correct diagonal because $a^2=1$ gives

$$
 \kappa(T_af_i,T_af_i)=\kappa(f_i,T_{a^2}f_i)=\kappa(f_i,f_i).
$$

Every original admissible base form therefore extends. A full-column-rank
evaluation of the labelled functions certifies their actual independence:
linear evaluation cannot create independence. This rejection is sound
without a faithfulness assumption on a larger unrelated family. Rank
loss still requires certification before being used as a dependence.

Some dependencies can be acquired deterministically without a field
evaluation. For two copies, form a bipartite graph of their atom supports
$aF_i,bF_j$, joining them when their intersection is nonempty. Mark a
vertex if its atom meets the complement of the opposite atom union.
Each unmarked connected component gives a common function, the union of
its atoms on either side. These component indicators form the complete
basis of $T_aU_0\cap T_bU_0$: coefficients of a common function must
agree along every edge and vanish on every marked component.

An edge is decided by one bounded-source modular-interval count. A mark
is decided by comparing the atom size with the sum of its disjoint
intersection counts. Thus all pairwise copy intersections have a
deterministic acquisition bound $O(m^2r^2\,\mathrm{poly}(n))$, with
$m=|\mathcal A|$. Their labelled differences supply certified dependency
rows and a sound partial Gram test. Dependencies involving three or more
copies can remain, so this partial kernel is not silently identified with
$\mathcal K$. A zero pairwise kernel rejects only that partial policy;
it does not reject the complete joint menu.

This gives two concrete acquisition paths: deterministic pairwise
incidence, or a complete jointly faithful coordinate calculation. Both
must pass the effective-base target test and pay their actual acquisition
and elimination costs. The independent-copy extension, incidence graph,
effective elimination and arithmetic cost are ordinary applications;
the bilinear descent and generator criterion have the checked core above.

## 153. Sparse acquisition of complete pairwise copy intersections

The preceding pairwise graph can be acquired without listing its $r^2$
possible incidences. Put $P=K/2$ and use odd indices $0\le j<P$.
For copies $a,b$, let $\beta=b^{-1}a\bmod K$ and $c=(\beta-1)/2$.
A current group of left and right vertices represents original atom
unions $A,B$. Its support comparison is between $B$ and the affine
image $j\mapsto\beta j+c\bmod P$ of $A$.

Work over the integers modulo $X^P-1$. Set

$$
 H=B(X)-X^cA(X^\beta),\qquad
 F=(1-X)(1-X^\beta)H.
$$

Each interval contributes two signed boundary terms. For a group of $k$
ordinary vertices, $F$ has at most $4k$ raw terms, acquired from endpoints
without expanding either indicator polynomial. Sort the exponents and
sum their signed integer coefficients. A nonzero coefficient at $v$
implies that at least one of

$$
 H(v),\ H(v-1),\ H(v-\beta),\ H(v-1-\beta)
$$

is nonzero. Four membership tests therefore give an actual crossing
point and an edge leaving the current group. If $F=0$, the integer
mixed-difference kernel theorem makes $H$ constant, since shifts by one
and by the unit $\beta$ are transitive. Testing $H(0)$ either certifies
exact closure or supplies a crossing point. Signed integer coefficients
are essential; reducing this test modulo two would be invalid.

Maintain connected unforced groups, a forced-zero sink, and sealed
groups. Process a smallest active group. A crossing witness merges it
with another active group or forces it into the sink. Exact closure
seals it. Same-side atoms are disjoint, so a closed connected group is
one full unforced component and cannot be reached by a later crossing
edge. The sink can combine disconnected forced components; this records
their common value zero without asserting their graph connectivity.

Every comparison decreases the active-group count, giving at most $2r$
comparisons. On an unforced merge, the selected group's atoms move to a
group at least twice as large. Each atom receives such a charge at most
$\lfloor\log_2(2r)\rfloor$ times, plus a final seal or sink charge.
For $r\ge1$,

$$
 \sum_{\text{comparisons}}k
       \le2r\bigl(\lfloor\log_2(2r)\rfloor+2\bigr).
$$

Sparse endpoint arithmetic, sorting, membership lookup, the priority
queue and certificate bookkeeping consequently cost
$O(r\log^2(r+2)\,\mathrm{poly}(n+1))$. This acquires the complete
pairwise intersection basis and its left/right atom descriptions. The
empty atom family returns the zero space separately. An optional
outside-mark preflight uses only $4r$ modular-interval counts because
the original atom union has two physical intervals; it is unnecessary
for correctness of the sparse construction.

For a fixed atom partition, the graph depends only on the relative
scale $\beta$. Templates can therefore be reused over
$\mathcal A^{-1}\mathcal A$, with the partition version in the cache
key. If $\mathcal A=\{g^j:0\le j<m\}$, this set has at most $2m-1$
members. Computing ratios, lifting the templates into the relevant copy
labels, reducing dependency rows and forming Gram constraints remain
charged. The saving concerns graph acquisition; it does not grant a
complete joint kernel or a useful prefix relation.

The integer mixed-difference statement has its earlier Lean proof.
The graph algorithm, complete pairwise interpretation and amortized
cost above are ordinary proofs. They provide deterministic acquisition
of the shared functions needed by the partial Gram test, while its
effective-base gain and expected total work remain separate targets.

For the default construction without the optional count preflight, the
schoolbook bound sharpens to

$$
                 O\bigl((n+1)^2(1+r\log(r+2))\bigr).
$$

Indeed $r\le P$, so a size-$k$ comparison costs
$O(k(n+1)^2+k\log(k+1)(n+1))=O(k(n+1)^2)$.
The preceding doubling charge sums this over all selected groups.
Four membership probes, heap operations and the two modular inverses
obey the same bound. This assumes supplied scales have $O(n)$ bits;
reading and normalizing longer raw inputs is additional work.

## 154. Product fibers and paired overlap certificates

The complete transport quotient has an exact description. Let $G$ be
a finite commutative group and $V=\mathbb F_2^G$. Define

$$
 \mu(Q)(z)=\sum_{xy=z}Q(x,y).
$$

Let $\mathcal R$ be the span of all $Q+(T_a\otimes T_{a^{-1}})Q$.
Then $\ker\mu=\mathcal R$: each generator has zero convolution, and
transport by $x^{-1}$ identifies $\delta_x\otimes\delta_y$ with
$\delta_1\otimes\delta_{xy}$ modulo $\mathcal R$. Reducing every
point tensor this way proves the reverse inclusion.

The convolution of a symmetric polar is zero, while that of
$\delta_x\otimes\delta_x$ is $\delta_{x^2}$. Writing
$G^2=\{x^2:x\in G\}$ therefore gives

$$
 (V\otimes V)/(\mathcal R+\mathrm{Sym}(V))
                       \simeq\mathbb F_2^{G\setminus G^2}.
$$

This describes coefficient relations, not an algorithm for acquiring a
convolution histogram. The actual value is $\kappa_N(Q)=\mu(Q)(N)$.
Set $p(Q)=\mu(Q)|_{G\setminus G^2}$ and
$c_N(Q)=[N\in G^2]\mu(Q)(N)$. With declared valued rows $R_j$ of
values $\gamma_j$, the full transport and symmetric menu reads $Q$
exactly when $p(Q)$ lies in the span of the $p(R_j)$. A certificate
$p(Q)=\sum_j\lambda_jp(R_j)$ gives

$$
 \kappa_N(Q)=c_N(Q)+
                 \sum_j\lambda_j\bigl(\gamma_j+c_N(R_j)\bigr).
$$

The full point space and all scales give an upper envelope of a finite
selected menu. Rejection in that envelope rejects the smaller menu
only when both include the same declared valued information. Success
does not supply a compact histogram or finite-menu certificate.

There is a more direct sufficient certificate accessible to the sparse
pairwise compiler. For the original atom space $U_0$, acquire

$$
 D_\beta=\{f\in U_0:T_\beta f\in U_0\},\qquad
 A_\beta f=T_\beta f.
$$

The two descriptions of each common component give a basis of this
domain and its image in $D_{\beta^{-1}}$. For
$f\in D_\beta$ and $g\in D_{\beta^{-1}}$, the whole tensor

$$
 f\otimes g+A_\beta f\otimes A_{\beta^{-1}}g
$$

has value zero and belongs to the original tensor space. Basis pairs
generate this family with at most
$\dim D_\beta\dim D_{\beta^{-1}}$ rows. Equivalently, the two
equalities $T_af=T_bf'$ and $T_{a^{-1}}g=T_{b^{-1}}g'$ give
$\kappa_N(f,g)=\kappa_N(f',g')$. A dependency on only one leg is
insufficient. Every row is reduced in the actual target quotient;
domain dimension alone does not measure useful progress. Allowing all
base-pair transports is an explicit enrichment if the preceding menu
contained only source/target pairs.

## 155. Public point reduction and expected shared acquisition

Let $P\subseteq G$ be a publicly chosen finite point set and let
$E_P=\mathrm{span}\{\delta_a:a\in P\}$. For every supplied compact
function $g$,

$$
                 \kappa_N(\delta_a,g)=g(Na^{-1}).
$$

Thus the entire point-star space $E_P\otimes U+U\otimes E_P$ is
readable after acquiring the point inverses and the required function
evaluations. Enlarge $U$ by $E_P$ if necessary. Define
$\pi_Pf=f\mathbf1_{G\setminus P}$ and
$Q^\circ=(\pi_P\otimes\pi_P)Q$. The exact correction is

$$
 \kappa_N(Q)+\kappa_N(Q^\circ)
   =\sum_{a\in P}Q(a,Na^{-1})
    +\sum_{b\in P}[Nb^{-1}\notin P]Q(Nb^{-1},b).
$$

The two sums partition the removed inverse-graph points. In particular,
points whose two coordinates lie in $P$ occur once. The tensor kernel
of this projection is precisely the point-star space, so projection
retains every remaining coefficient obligation with its corrected
scalar. A formerly zero-valued transport row need not remain zero-valued
after projection. The same correction makes $\pi_PW$ readable from
an already acquired readable space $W$.

`PublicPointKernelProjection.lean` proves the actual finite involution
decomposition, both point-star evaluations, and the corrected value of
a reciprocal transport difference. No invariance of $P$ under transport
is assumed. The tensor-kernel identification and arithmetic cost are
ordinary applications, separate from those checked finite-sum identities.

For $T$ supplied separable terms, computing the correction costs
$O((T+1)|P|\,\mathrm{poly}(n))$, including point preparation and
compact membership arithmetic. An implicit expansion cannot be charged
as though its terms had already been acquired. Against the full point
space, even one point star would read all product fibers; the finite
algorithm supplies only its actually represented functions. The compact
representation and acquisition requirements remain essential.

Singleton source atoms give a public choice of $P$. Their values in the
nonwrapping cofactor-tightened rectangles are also direct divisibility
tests with the prescribed cofactor membership. Apply this baseline on
every input before attributing any further value to transport. Useful
gain means a new relation in the remaining diagonal target quotient.

The sharper sparse bound gives a concrete expected-work ledger. For a
fixed input $N$, let $\mathcal D_N$ index distinct completed template
acquisitions, keyed by the atom partition version and relative scale.
Their modulus widths are at most $n$. Let $r_v$ be their atom counts, and put

$$
 L_N=\sum_{v\in\mathcal D_N}\bigl(1+r_v\log_2(r_v+2)\bigr).
$$

If $A_N$ charges all other work, including failures, repeated
acquisition, cache requests, ratios, lifted rows, Gram elimination and
readout, then

$$
 \mathbb E[C_N]\le\mathbb E[A_N]+O\bigl((n+1)^2\mathbb E[L_N]\bigr).
$$

No independence between selected templates, their sizes or usefulness
is required. On the actual prefix partition $r_v=O(n)$, this component
is $O(n^3\log(n+2)\mathbb E[M_N])$, where
$M_N=|\mathcal D_N|$. These are whole-path counts, so no further
query multiplier is inserted. Rare large acquisitions are allowed by
the expectation, and the successful-path cap theorem allows a moment
bound only on verified completion paths. The arithmetic selection law
must still establish the required total cost and completion probability.

## 156. Complete alignment acquisition with sparse components

The paired-overlap zero rows introduce no additional information once
the complete scaled-alignment polar menu and ordinary symmetry are
available. Indeed, for $f\in D_\beta$ and
$g\in D_{\beta^{-1}}$, put $h=T_{\beta^{-1}}g\in D_\beta$.
Then $g=T_\beta h$ and

$$
 \begin{aligned}
 f\otimes g+T_\beta f\otimes T_{\beta^{-1}}g
  ={}& f\otimes T_\beta h+h\otimes T_\beta f\\
     &+T_\beta f\otimes h+h\otimes T_\beta f.
 \end{aligned}
$$

The first line is a scaled-alignment polar, and the second an ordinary
symmetric polar. Conversely the same identity expresses the alignment
polar using the paired row and the symmetric polar. Their row spans
therefore agree after adjoining that common symmetric subspace.
The scaled-alignment diagonals still require their separate root values.
This comparison concerns the complete specified menus; it does not
identify arbitrary joint-copy dependencies with pairwise overlaps.
`PairedOverlapPolarSpan.lean` proves the actual bilinear span equality,
its tensor-product instance and the inverse-domain reparameterization.
Neither symmetry of the row map nor involutivity of the transport is
assumed in that coefficient theorem.

For a supplied cyclic partition into $E$ odd-index intervals, the
existing boundary-anchor construction gives at most $4E^2$ raw scales
covering every proper nonempty aligned cell union. If the atom space
has proper support, every nonzero $D_\beta$ supplies such a union and
hence a catalogue scale. For the full partition, a noncatalogue scale
can have only the constant domain $\mathrm{span}\{\mathbf1\}$;
its sole aligned diagonal is the already known whole-domain count.
Thus no scale sampling is needed to acquire this complete class.

Replace each dense overlap graph in the full alignment construction by
the sparse compiler of Section 153. Its components are exactly the old
aligned pairs $\beta A_C=B_C$. Acquire the roots of $\beta^{-1}N$
once per scale and route them to source components, obtaining

$$
 \kappa_N(A_C,B_C)=r_C,\qquad
 \kappa_N(A_C,B_D)+\kappa_N(A_D,B_C)=0\quad(C\ne D).
$$

Diagonal and polar expansion still generates every aligned-union
identity, with the same constants. Across $O(E^2)$ scales, sparse
component acquisition costs
$O(E^3(n+1)^2\log(E+2))$ schoolbook bit work. Candidate construction,
deduplication and shared root acquisition add $O(E^2(n+1)^2)$.

There remain $O(E^4)$ raw row incidences. The previously proved exact
randomized compression therefore retains its expected $O(E^6)$ binary
elimination bound, including its full kernel acceptance check. With
$q$ supplied output tests, the combined bound is

$$
 O\bigl(E^3(n+1)^2\log(E+2)+E^6+qE^4\bigr).
$$

The sketches have constant success probability for each fixed acquired
matrix; arithmetic and root acquisition occur once before their retries.
Proof references remain shared, rather than expanding every intermediate
certificate into all original rows. For $E=O(n)$ and $q=O(n)$ this
is $O(n^6)$ expected work for one supplied partition. Rebuilding at
$O(n)$ visited partitions instead gives the conservative $O(n^7)$
bound for this acquisition stage. Further reuse needs its own charged
whole-path bound.

The paired/polar identity also survives public point projection, with
the corrections of Section 155 on every whole row. Cropping need not
commute with transport. Acquiring alignments of a newly cropped atom
algebra instead requires its own refined endpoint partition and cost.
The completed acquisition determines exactly which outputs follow from
the alignment menu; it does not assert that every required factor-prefix
output belongs to that span. That target membership, or an effective
enrichment of the menu, remains the next arithmetic question.

## 157. A retirement-size moment for shared acquisition

There is a more precise first-moment bound for the sparse compiler.
In one completed invocation, let $k_1,\ldots,k_t$ be the sizes of
groups retired by sealing or forcing into OUT. These groups partition
the $2r$ original vertices. Every selected group is either retired or
merged with an active group at least as large. Thus the selected-atom
work $S$ satisfies

$$
                  S=2r+\sum_{\text{merges}}a,
$$

where $a$ is the selected size in a merge with size $b\ge a$.
For $F(k)=k\log_2 k$,

$$
 F(a+b)-F(a)-F(b)
   =a\log_2(1+b/a)+b\log_2(1+a/b)\ge2a.
$$

The first term is at least $a$, and the second is at least $a$ by
$\log_2(1+x)\ge x$ on $[0,1]$. Track the sum of $F$ over active
groups and a ledger of retired groups. Retirement transfers potential
to that ledger; only merges increase the total. The initial singleton
potential is zero, so

$$
                   S\le2r+\frac12\sum_j k_j\log_2 k_j.
$$

Forced groups remain separate ledger entries: OUT need not be connected.
If all retired groups have size at most $B$, the bound becomes
$S\le r(2+\log_2 B)$. For a uniformly chosen original vertex, the
mean logarithm of its retirement-group size is
$(2r)^{-1}\sum_j k_j\log_2 k_j$; this is a size-weighted mean.

Consequently Section 155's expected-acquisition ledger can be sharpened
to $\mathbb E[C_N]\le\mathbb E[A_N]+O((n+1)^2\mathbb E[J_N])$,
where

$$
 J_N=\sum_{v\in\mathcal D_N}
       \left(1+2r_v+\frac12\sum_j k_{v,j}\log_2 k_{v,j}\right).
$$

All failures and other work remain in $A_N$. Random atom counts and
retirement patterns stay jointly inside the expectation. This ordinary
amortized theorem permits averaging over actual shared-group structure;
it does not supply the outer selection law or useful-prefix probability.

## 158. An exact graph criterion for the full-cell prefix baseline

Take the common full odd-cell partition, retaining its gaps and outside
region. Write $x_{ij}=\kappa_N(F_i,F_j)$. Ordinary symmetry identifies
$x_{ij}=x_{ji}$, root readout supplies $\rho_i=x_{ii}$, and the full
partition supplies margins $\sum_jx_{ij}=|F_i|\bmod2$. Substitute every
acquired range-zero entry and every entry incident to a public singleton
cell, retaining the scalar correction of each whole row.

The remaining unordered pairs form a graph $\Gamma$. Its binary
incidence matrix $B$ gives $Bx=d$, where $d$ is the corrected margin
vector. The original annular promise adds $p\cdot x=b$. A whole
target has value $c_Q+w\cdot x$. This is an explicit enrichment of
the earlier proper-support baseline by full-cell margins and zeros.
The actual kernel supplies a consistent assignment on the semiprime
promise; consistency is required for a value-determination conclusion.

Choose a spanning forest. Let $P_v$ be the root-to-vertex tree path and
$C_e=P_u+e+P_v$ for an edge $e=\{u,v\}$. Define

$$
 \sigma(w)_e=w\cdot C_e,
 \qquad a_w(v)=w\cdot P_v.
$$

Actual path cancellation gives
$\sigma(w)_e=w_e+a_w(u)+a_w(v)$. Hence $\sigma(w)=0$ exactly
when $w$ is a cut. With one promise row the exact readout criterion is

$$
                  \sigma(w)=0\quad\text{or}\quad
                  \sigma(w)=\sigma(p).
$$

If $\sigma(w)=\varepsilon\sigma(p)$, set
$a(v)=(w+\varepsilon p)\cdot P_v$. The returned value is
$c_Q+a\cdot d+\varepsilon b$. If both signature tests fail, either
one fundamental cycle has pairings $(p,w)=(0,1)$, or two cycles with
promise pairing one have different target pairings. Their sum in the
second case gives a dual $z$ satisfying

$$
                         Bz=0,\qquad p\cdot z=0,
                         \qquad w\cdot z=1.
$$

This witness uses at most two forest fundamental cycles and thus at
most $2E$ edges. It is a formal coefficient-menu dual, not a second
inverse permutation. Further valued rows must also annihilate it before
it certifies failure of an enriched menu.

`GraphCutPromiseReadout.lean` derives the cut criterion, one-promise
criterion, actual cycle-chain dual and scalar marginal readout from
genuine walks. It assumes no cycle-space basis. Forest acquisition,
the arithmetic baseline substitutions and the simple-path size bound
are ordinary applications. Given the corrected graph, a forest traversal
and signature test cost $O(E+|\mathcal E(\Gamma)|)$ binary operations
per target, with index work separately charged.

## 159. Which alignment components can change a prefix relation

For one acquired scale, let $L(i),R(i)$ be the common component labels
of source and target cell $i$. A component coefficient vector $a$ gives
aligned functions $f_a(i)=a(L(i))$ and $g_a(i)=a(R(i))$. Define the
moved cells by $M=\{i:L(i)\ne R(i)\}$.

If $M$ contains only public singleton cells, then after the point
projection $\pi$ one has $\pi g_a=\pi f_a$ for every $a$. Thus

$$
 (\pi\otimes\pi)(f_a\otimes g_a)=\pi f_a\otimes\pi f_a,
$$

and every projected alignment polar is an ordinary symmetric polar.
The complete projected alignment span is already symmetrically readable.
Exact point corrections retain its scalar values. Such a scale adds
no information beyond the symmetric/point baseline; acquiring an extra
scaled-root set is unnecessary merely to reject it.

More locally, if both cells $i,j$ have $L=R$, every alignment diagonal
and polar has alternating coefficient $Q_{ij}+Q_{ji}=0$ on that pair.
An edge dual supported entirely on such pairs therefore annihilates the
whole scale. If this holds at every catalogue scale, a surviving baseline
dual already certifies complete-alignment non-readability.

`ComponentFixedAlignment.lean` proves these statements from actual
component-label functions, including the full span and weighted edge
functional. Acquiring complete labels and checking their movement are
separate arithmetic operations. Movement of a nonsingleton cell is
necessary for new information after the point baseline, but is not
sufficient for useful target gain.

## 160. Deterministic complete-family readout by shared dual bins

Let $A$ be the complete alignment-plus-baseline coefficient span and
$B\subseteq A$ the rows actually acquired so far. Their values and
proofs are retained. For $w\notin B$, exact echelon reduction supplies
a homogeneous dual $z$ with $Bz=0$ and $w\cdot z=1$. Ordinary symmetry
and diagonal rows make its full-cell matrix symmetric with zero diagonal;
point-removed entries are zero.

For a scale with component labels $L,R$, toggle the unordered bins

$$
                   \{L(i),R(j)\},\qquad \{L(j),R(i)\}
$$

for each unordered cell pair $i<j$ with $z_{ij}=1$. A diagonal bin
$\{c,c\}$ is precisely the pairing with $A_c\otimes B_c$.
An off-diagonal bin $\{c,d\}$ is precisely the pairing with
$A_c\otimes B_d+A_d\otimes B_c$. This is the ordered-cell pairing
regrouped using the symmetry of $z$; no tensor row need be expanded
merely to perform the test.

A nonzero bin supplies a row outside $B$. Acquire that one row and its
value, apply its whole-row corrections, and repeat the target test.
If every bin at every catalogue scale is zero, $z$ annihilates the
complete menu and certifies $w\notin A$. Missing or capped component
templates cannot count as zero tests. Graph templates and acquired root
sets are cached by their actual keys.

The whole target relation family can be preserved. Let
$D:\mathbb F_2^q\to\mathbb F_2^V$ give the corrected coefficient
rows of the original obligations, retaining their scalar corrections
and empty labels. Maintain subspaces

$$
 K\subseteq\mathcal L:=D^{-1}(A)\subseteq C,
                   \qquad K=0,\quad C=\mathbb F_2^q.
$$

Choose $\lambda\in C\setminus K$ and test $D\lambda$ by the preceding
procedure, retaining this target after each row hit. A determined target
adjoins a proved valued relation to $K$. A complete-menu dual gives
$h=D^{\mathsf T}z$ with $h\cdot\lambda=1$; replace $C$ by
$C\cap\ker h$. Each terminal target call decreases
$\dim C-\dim K$, so at most $q$ such calls yield
$K=C=\mathcal L$. Across all calls, at most $V=O(E^2)$ independent
source rows are added. Testing only individual obligation generators
would not prove this complete relation-space statement.

There are $m=O(E^2)$ scales. Mutable array bins cost $O(E^2)$ small-index
operations per scale, including initialization, and dense reduction/dual
construction costs $O(V^2)$. At most $V+q$ iterations therefore cost
$O((V+q)(V^2+mV))$ operations. For the actual prefix regime $q=O(E)$,
target-subspace bookkeeping fits this bound. Including sparse component
and shared root acquisition gives

$$
 O\bigl(E^3(n+1)^2\log(E+2)+E^6+qE^4\bigr)
$$

in the binary-field/small-index operation convention, or
$\widetilde O(E^3(n+1)^2+E^6)$ bit work with explicit address and
index costs. This readout procedure is deterministic. It avoids both
the full $O(E^4)$ source-row list and randomized sketch acceptance.

Retained selected coefficients, duals and an unexpanded XOR proof DAG
use $\widetilde O(E^4)$ bits, in addition to component certificates.
Store deterministic scan endpoints and selected bins; recompute each
bin pass when checking rather than retaining every scratch array.
Actual-kernel consistency justifies the unselected valued rows; this
procedure does not check every unmaterialized right-hand side on an
arbitrary nonpromised input. The result determines exactly what the
complete alignment menu says about the requested prefix family. General
prefix readability or an effective further enrichment remains the
arithmetic target.

`ComponentBucketReadout.lean` proves the actual bin pairings, their
equivalence to annihilation of the whole scale span, and strict span
extension from a nonzero bin. Complete arithmetic catalogue acquisition,
the finite-rank iteration bound, data structures and costs remain
ordinary algorithmic arguments.

## 161. One-hot source counts strengthen the prefix readout

For $N=p_1p_2$ with distinct odd primes $p_1<p_2$, the only divisor in
$[2,S]$, where $S=\lfloor\sqrt N\rfloor$, is $p_1$. The retained source
cells $A_i$ partition that interval. The nonwrapping interpretation of
their cofactor-tightened rectangles $D_i$ therefore gives

$$
 z_i=\kappa_N(D_i)
     =\#\{d\in A_i:d\mid N\}\bmod2=[i=i_*],
$$

where $i_*$ is the unique cell containing $p_1$. This is stronger than the
annular parity promise alone. All values below refer to these original
counts; any point, diagonal or other known corrections must first be
restored.

Let $a_r\cdot z=b_r$ be an acquired basis of the complete valued local
relation space. Its surviving cell indices are

$$
 J=\{i:\ \forall r,\ a_r(i)=b_r\}.
$$

Since $a_r\cdot e_i=a_r(i)$, the feasible one-hot vectors are exactly
$\{e_i:i\in J\}$. In particular $i_*\in J$. A query $w$ is determined
by these observations exactly when $w$ is constant on $J$. Two surviving
indices with different $w$ values witness ambiguity in this local model;
they are not asserted to give two arithmetic factorizations.

For an upper-prefix query, $w_i$ indicates the source cells on the upper
side of its cut. Thus a prefix answer follows whenever all surviving
cells lie on the same side, even when $w$ is outside the original linear
relation span. Testing a valued basis of $r\le q$ relations costs
$O(qr)$ binary/index operations, followed by $O(q)$ per supplied query.
Here $q$ denotes the number of labelled source cells.

For nonempty $J$, define the excluded-coordinate space
$E_J=\{u:u_i=0\text{ for all }i\in J\}$. Then

$$
 \{w:w\text{ is constant on }J\}
   =\mathrm{span}\{\mathbf1\}+E_J,
 \qquad \dim=q-|J|+1.
$$

The space $E_J$ is generated by the unit coordinates outside $J$; each
corresponding original count is zero. If $L$ is the complete acquired
local relation space, its vectors are constant on $J$, and the annular
promise puts $\mathbf1$ in $L$. Hence

$$
                         L+E_J=\mathrm{span}\{\mathbf1\}+E_J.
$$

There is no further iterative closure on this unchanged family. For the
actual coefficient map $D$ and any subspaces $A,E$, one has

$$
                 D^{-1}(A+D(E))=D^{-1}(A)+E.
$$

Indeed $Dx=a+De$ implies $D(x-e)=a$; the reverse inclusion follows by
linearity. No injectivity is required. Applying this to $E_J$ shows that
adjoining the excluded-cell zeros to the complete alignment span yields
exactly the semantic query space already computed. Every remaining
$e_i$, $i\in J$, still satisfies all added observations. Refining the
partition or acquiring a new global row can change this conclusion's
inputs; repeating the same completed acquisition cannot.

`OneHotPrefixReadout.lean` proves one-hot cell counts from a unique finite
event, the exact candidate and readout criteria, the excluded-coordinate
span, and this preimage saturation identity. The arithmetic divisor
instantiation, dimension formula and costs are ordinary. If an excluded
original rectangle has known removed correction $c_i$, its projected
row receives value $c_i$, not automatically zero.

The arithmetic progress target is now the location of the surviving
cells, or their total odd-integer mass
$M=\sum_{i\in J}|A_i\cap(2\mathbb Z+1)|$ when actual candidate
enumeration is used. A small number of surviving cell labels alone does
not bound that mass. Probabilistic constructions may control their paid
cost and useful contraction in expectation on each fixed input; neither
that law nor general prefix determination is assumed by the readout.

## 162. Shared candidate filters and expected mass contraction

The one-hot consequence permits an arithmetic target that does not
require a prescribed upper-prefix answer. Let $C$ be the union of the
surviving odd source intervals and $M=|C|$. Every sound acquired menu
retains the smaller prime, which is the unique divisor in $C$. Ordered
interval masses and cumulative sums give an explicit rank bijection
$\{0,\ldots,M-1\}\to C$ using $O(n)$-bit arithmetic.

Suppose an attempted acquisition reaches a guarded uniform candidate
draw on an event $H$. Uniformity is required conditional on its acquired
representation and $H$; guarding before the draw, or capping rejection
sampling symmetrically over all ranks, preserves it. Exactly one rank
passes the divisor test. For fresh stationary attempts the exact laws are

$$
 s_N=\mathbb E\left[\frac{\mathbf1_H}{M}\right],
 \qquad
 \mathbb E[T_N]=\frac{\mathbb E[C_{\rm attempt}]}{s_N}.
$$

Every failed acquisition, capped draw and verification is paid. Polynomial
$\mathbb E[M]$ is unnecessary: a polynomial mean attempt cost and an
inverse-polynomial reciprocal-mass success term suffice. For a fixed
partition and the same complete valued menu, however, $M$ is deterministic.
Changing pivot or scan order does not change this law's candidate set.
An improvement through averaging requires an actual public variation in
the acquired arithmetic information.

Candidate filters from different interval partitions have an exact shared
representation. In the odd-integer coordinate $u=(d-1)/2$, the boundary
of their intersection is contained in the union of their boundaries.
Thus the common refinement has additive endpoint size. A two-pointer
merge computes the intersection in linear endpoint comparisons and
preserves the actual smaller prime. This bounds the candidate-filter
representation; the tensors and proofs used to acquire each filter
still require their own work bounds.

`IntervalFilterAmalgamation.lean` proves the actual Boolean conjunction's
support intersection, preservation of a commonly retained point, adjacent
boundary inclusion and additive boundary bound. The finite domain in
these statements describes the masks mathematically; the compact
endpoint sweep does not enumerate that domain. Its acquisition and
runtime remain ordinary.

Consider nested sound candidate sets $C_t$, with $M_t=|C_t|\ge1$,
and stop at $\tau=\inf\{t:M_t\le B(n)\}$ for a public $B(n)\ge1$.
Assume valid updates continue until that threshold and, at every reached
active history $\mathcal H_t$,

$$
 \mathbb E[M_{t+1}\mid\mathcal H_t]
        \le(1-\delta)M_t,\qquad 0<\delta<1.
$$

Failures leaving $M$ unchanged belong to this conditional average.
The killed mass $X_t=M_t\mathbf1_{\{\tau>t\}}$ obeys
$\mathbb E X_t\le M_0(1-\delta)^t$. Therefore

$$
 \Pr(\tau>t)\le
 \min\left\{1,\frac{M_0}{B(n)}e^{-\delta t}\right\},
 \qquad
 \mathbb E[(\tau+1)^k]
   =O_k\left(\left(\frac{1+\ln M_0}{\delta}\right)^k\right)
$$

for every fixed positive integer $k$. Here $\ln M_0=O(n)$. These
moments pay for polynomial growth of the shared endpoint state; a bound
only on $\mathbb E\tau$ would not justify a nonlinear maintenance cost.

For example, if each exact complete-alignment update adds $O(1)$ retained
cuts, then $E_t,q_t=O(n+t)$ and the deterministic rebuild costs
$\widetilde O((n+t)^6)$. Summing through $\tau$ and applying its tail
bound gives the conditional expected rebuild bound

$$
                         \widetilde O((n/\delta)^7).
$$

Add all separately charged preparation and policy work and the final
$O(B(n)\,\mathrm{poly}(n))$ divisor enumeration. This is polynomial
when those costs, $B(n)$ and $\delta^{-1}$ are polynomial. The
arithmetic contraction law and the stated cut/acquisition interface
are hypotheses; no such general refinement policy is proved here.
These expectation and stopping-time arguments use the checked finite
mask and one-hot algebra; they are not Lean runtime or probability
theorems.

## 163. A public central-rank refinement rule

There is a specific sampler for the preceding contraction target. Retain
the sound candidate odd set $C=\{d_1<\cdots<d_M\}$ and its safe source
partition, including all earlier cuts and exclusions. For $M>B(n)\ge3$,
draw an integer rank uniformly from

$$
             \lceil M/3\rceil\le j\le\lfloor2M/3\rfloor
$$

and insert the physical cut $c=d_j+1$. Exact interval unranking acquires
this cut without knowing the smaller prime. The two candidate sides
have masses $j$ and $M-j$, both between $M/3$ and $2M/3$.

Splitting a safe source interval at $c$ introduces at most three retained
boundaries: $c$ and the two cofactor cuts
$\lceil N/(c-1)\rceil$, $\lfloor N/c\rfloor+1$. Hence after $t$
attempts the full geometry has $E_t,q_t=O(n+t)$. Empty odd masks and
cofactor windows retain their labels and cuts. Old count equations pass
to the refinement through their certified zero-cell differences.

Acquire the new complete valued relation family, apply the one-hot
readout, and intersect with the old exclusions. Test the query
$w_i=[A_i\subseteq[c,S]]$ as a weighted sum of the safe rectangles
$D_i$. Its value is $[p\ge c]$. No equivalence with one broad modular
rectangle is needed. On the event $R_t$ that this query is semantically
determined, every surviving candidate lies on one side, so
$M_{t+1}\le2M_t/3$. On other outcomes retain only sound exclusions;
mass never increases.

Consequently the actual-history hypothesis

$$
 \Pr(R_t\mid\mathcal H_t)\ge\rho(n)>0
 \quad\Longrightarrow\quad
 \mathbb E[M_{t+1}\mid\mathcal H_t]
       \le(1-\rho(n)/3)M_t
$$

gives the conditional expected rebuild bound
$\widetilde O((n/\rho(n))^7)$ from the preceding section. Guarded
sampling and acquisition failures belong to this probability and its
paid work. Inserted cuts persist even after unsuccessful acquisitions;
resampling an existing cut is permitted and must be covered by the
same hypothesis. The rank sampler and the implication from readout to
mass reduction are exact. The arithmetic lower bound on $\rho(n)$ is
the next theorem required of this particular proposed policy.

## 164. New central cuts and preservation under refinement

Remove each surviving source cell containing only one odd candidate by
directly checking that candidate's divisibility, or terminate with a
verified factor. Every remaining source-cell mass is at least two.
Write these masses as $a_1,\ldots,a_q$ and their cumulative sums as
$s_i$. Distinct cumulative boundaries are separated by at least two.
Consequently, among the

$$
 T=\lfloor2M/3\rfloor-\lceil M/3\rceil+1
$$

central ranks, at most $\lceil T/2\rceil$ are old boundaries.
For $M\ge5$, at least $\lfloor T/2\rfloor\ge T/3$ split an actual
odd candidate block. CentralCandidateCuts.lean derives these finite
cardinality and balance statements from the cumulative-sum definition.
The mass-four exception is handled by a final threshold $B(n)\ge4$.
Filtering the sorted old boundary ranks gives a compact union of at
most $q+1$ integer gaps; exact rank and unrank sample new cuts without
enumerating the candidate set. A new cut is not necessarily a useful
cut.

Preservation of earlier prefix information is a separate exact
property. Let $\pi$ send a refined source label to its parent. Suppose
each old valued row $(\lambda_r,b_r)$ has an acquired finite expression
in the new valued rows $(\mu_s,c_s)$:

$$
 \lambda_r(\pi(j))=\sum_s a_{rs}\mu_s(j),\qquad
 b_r=\sum_s a_{rs}c_s.
$$

Every new candidate label therefore maps to an old candidate label.
With compatible physical labels, this implies actual point-set
inclusion $C'\subseteq C$ and integer mass monotonicity.
OneHotRefinementTransport.lean proves these implications using the
actual candidate signatures and finite supports. Both coefficients and
values must be transported; omitted point corrections invalidate the
second equality.

For the complete alignment construction, retained safe-source cuts
preserve old source and cofactor endpoints. Old cell unions remain
cell unions after refinement. The old full margins, point rows,
range zeros and alignment rows therefore embed in the complete new
menu, with their original values. Each old safe obligation is the sum
of its child obligations modulo certified range zeros. This arithmetic
embedding is ordinary; the Lean theorem checks the consequence of its
explicit valued-row certificate. Incomplete acquisition instead retains
the earlier sound filter without asserting a new complete menu.

## 165. Accept only certified mass reductions

There is a different policy which bounds geometry independently of the
retry count. Keep an accepted state with candidate mass $M>B(n)\ge4$.
Build each proposed one-cut refinement temporarily. Accept it only upon
a verified factor or a certified reduction $M'\le2M/3$; otherwise pay
for it and discard its temporary cut and proofs.

Every path has at most

$$
 J=\left\lceil\log_{3/2}(M_0/B(n))\right\rceil=O(n)
$$

accepted reductions before final enumeration, when $M_0>B(n)$.
Each adds at most three boundaries. Thus every temporary trial has
$E,q=O(n)$, even if there are arbitrarily many rejected trials.
Information from rejected refinements is lost under this policy.

Let $W$ be complete trial cost and $G$ useful acceptance. For every
reached active history $\mathcal H$, assume

$$
 \mathbb E[W\mid\mathcal H]\le C(n),\qquad
 \Pr(G\mid\mathcal H)\ge\rho(n)>0.
$$

The geometric tail bounds expected work until the next acceptance by
$C(n)/\rho(n)$. Cost may correlate with its own success, and successive
accepted states may be dependent. Conditioning at each reached state
and summing over at most $J$ acceptances gives

$$
 \mathbb E[C_{\mathrm{total}}\mid N]
 \le C_{\mathrm{initial}}(N)+J\,C(n)/\rho(n)
                           +O(B(n)\,\mathrm{poly}(n)).
$$

For stationary fresh retries at a fixed state, the exact cost is
$\mu/s$, with complete mean cost $\mu$ and acceptance probability $s$.
The sharper sufficient history-wise law
$\mathbb E[W\mid\mathcal H]\le K(n)\Pr(G\mid\mathcal H)$ bounds an
accepted stage by $K(n)$; almost-sure acceptance is required, or follows
if every entered trial costs at least one unit.

With complete dense-coordinate acquisition and all other overhead
bounded in conditional mean by $\widetilde O(n^6)$, the resulting
conditional total is $\widetilde O(n^7/\rho(n))$, plus preparation and
enumeration. All unsuccessful acquisition, proof transport, sampling,
logging and cleanup belong to $W$. The arithmetic acceptance law
concerns this actual policy; discarding failed cuts may change it.
These probability and runtime statements are ordinary deductions.

## 166. Eliminate edges untouched by every alignment

The component support theorem gives a smaller exact quotient while
preserving the complete original prefix relation family. After symmetry,
known diagonals, point corrections and range zeros, let the unknown
unordered cell pairs form a graph $\Gamma$ with incidence equations
$Bx=d$ and one corrected promise $p\cdot x=b$. Acquire the complete
component catalogue. Let $U$ be the union of nonsingleton cells whose
left and right component labels differ at some scale, and set $u=|U|$.
Every new alignment row is supported on the unknown edges $F$ incident
to $U$. Their number satisfies $r=|F|\le uE$.
MovementSupportedAlignment.lean derives this support for the entire
supplied alignment span after point projection, proves the incident-edge
count by an explicit injection, and checks exact restricted dual pairing.
Acquiring the complete catalogue remains an arithmetic obligation.

Let $R$ be the remaining edges. A spanning forest of $R$ eliminates its
tree variables, retaining a balance equation for each $R$ component.
For a query coefficient $w$, define the root-path potential $a_w$ and
the fundamental-cycle signature $\sigma_R(w)$. Then

$$
 w\cdot x=a_w\cdot d+\bar w\cdot x_F+\sigma_R(w)\cdot z,\qquad
 \bar w=w_F+B_F^{\mathsf T}a_w,
$$

where $z$ consists of the non-tree $R$ coordinates. The component
balances are necessary and sufficient for arbitrary $z$ to extend to
a solution of the margins. The promise either contributes one equation
on $F$, when $\sigma_R(p)=0$, or solves one free cycle coordinate.

Apply the same substitution to every original target and its constant.
The kernel of their remaining cycle-signature map identifies all
combinations eligible for readout on $F$. Compute that kernel in the
original target labels, then acquire its complete valued relation space
on $F$. This preserves combinations which are invisible when individual
targets are tested separately. The one-hot semantic step follows this
complete linear acquisition.

The shared-bin separator now uses only $r$ edge coordinates. Each scale
scan sorts and cancels at most $2r$ bin keys, without initializing a dense
$E^2$ scratch array. There are at most $r$ independent row additions and
$q$ terminal family decisions. Including the full component catalogue,
forest and signature acquisition, root values, provenance and index work,
the resulting prospective algorithm has the ordinary bound

$$
 \widetilde O\!\left(E^3(n+1)^2+q^2E^2+E^2r(r+q)\right)
 \ \le\ \widetilde O\!\left(E^3(n+1)^2+(1+u^2)E^4\right)
$$

for $q=O(E)$. This uses direct cell-membership coefficients on requested
edges, not constant-time bit access charged on newly built dense tensors.
The graph projection and this specialized algorithm are ordinary
deductions from the checked support and forest identities.

Under the accepted-trial policy, $E=O(n)$. A uniform actual-history
moment bound $\mathbb E[u^2\mid\mathcal H]=O(n)$ therefore gives mean
acquisition $\widetilde O(n^5)$. If all remaining trial costs fit that
bound and useful acceptance has probability at least $\rho(n)$, then

$$
 \mathbb E[C_{\mathrm{total}}\mid N]
 \le C_{\mathrm{initial}}(N)+\widetilde O(n^6/\rho(n))
                           +O(B(n)\,\mathrm{poly}(n)).
$$

The movement parameter is defined for every proposed complete partition;
outcomes capped before its acquisition remain in the paid expectation.
For a finite uniform rank pool $J$ with deterministic trial costs $c_j$
and nonempty useful subset $G$, the exact fresh-reset cost is
$\sum_{j\in J}c_j/|G|$. This identifies what must average out without
assuming independence. Small movement alone gives no useful-gain law:
when $u=0$, alignment adds no coefficient information beyond the baseline.
The movement moment and the useful-acceptance law remain the arithmetic
targets for this particular construction.

## 167. The outside cell and a protected candidate class

The full partition contains a useful distinguished cell. With $K=2^n$,
its final odd cell is exactly

$$
 H=\{x\text{ odd}:\lfloor N/2\rfloor<x<K\},\qquad
 |H|=K/2-\lfloor(N+1)/4\rfloor.
$$

It is outside every safe source and cofactor window. Its smallest odd
point is at most $K/2+1$. Every other nonsingleton full cell has
smallest odd point at least three, since $\{1\}$ is a retained singleton.
Its product range with $H$ consequently has width at least
$3(K/2-2)\ge K-1$ for $K\ge16$. The public range test cannot remove
this edge. Thus $H$ is adjacent to every other nonsingleton cell in
the unknown baseline graph.

For $N\le K-3$, the cell $H$ contains more than half the odd units.
Every unit permutation gives $H\cap\beta H\ne\varnothing$, so its
left and right component labels agree at every scale. The endpoint
case $N=K-1$ has exactly half the domain and retains the fixed-hub
condition as a separate hypothesis.

Let a source label $i$ have a nonsingleton source cell $s_i$ and an
unknown edge to a nonsingleton cell $t_i$ in its cofactor window.
The triangle $(s_i,t_i,H)$ has zero vertex incidence, obligation
signature $\mathbf e_i$, and promise pairing one. If all three
vertices are fixed by every acquired alignment, every alignment row
annihilates this triangle. Adding the triangles for labels $i,j$
then annihilates the whole named menu and has local signature
$\mathbf e_i+\mathbf e_j$.

It follows that every readable local relation has equal coefficients
on these protected labels. The one-hot readout retains them all or
excludes them all. If the true label belongs to a protected subset of
odd-point mass $m$, the retained mass is at least $m$. If all allowed
refined labels are protected, the trial has $M'=M$. A useful trial
must change the relevant witness geometry or acquire a row that does
not annihilate these paired cycles.

HubTriangleReadout.lean checks majority overlap and component fixation,
the actual triangle chains and their signatures, and protected-label
candidate equivalence. The arithmetic interval formulas, range widths,
witness acquisition and mass application are ordinary. These conditions
describe this particular menu; they do not assert that all cuts fail
or give a lower bound for general factorization.

## 168. Shared moments compress the complete valued alignment matrix

A different use of sharing can improve acquisition without a small
movement hypothesis. After known-entry substitutions, let
$A\in\mathbb F_2^{L\times d}$ be the augmented matrix of coefficients
and original corrected values, with $d=r+1=O(E^2)$.
All component diagonals and polars at $m=O(E^2)$ scales give
$L=O(E^4)$ rows. Each unknown edge contributes to at most two bins
per scale. The value column has $O(m(E+1))$ incidences from roots
and singleton inverse partners. Thus the total sparse size is $O(E^4)$.
This sparsity is used before any potentially dense forest substitution.

Over a binary extension field $F$ with $|F|\ge2d(d+1)$, draw
independent uniform $\alpha_j,\delta_j$ for each row and form

$$
                  C_i=\sum_j\delta_j\alpha_j^i A_j,
                                   \qquad 0\le i<d.
$$

These are sound valued equations for every draw.
This follows in Lean from SparseMomentAffineReadout:
it constructs the actual coefficient/value moments, derives span inclusion,
preserves every original affine solution and gives sound binary target
readout through the field embedding. For the ordinary completeness proof,
let $A$ have positive rank $k$ and choose a nonsingular $k$-minor;
rank zero is immediate. In the corresponding determinant of
the first $k$ compressed rows, Cauchy--Binet gives the coefficient of
$\prod_{j\in I}\delta_j$ as that nonzero minor times the Vandermonde
polynomial in $(\alpha_j)_{j\in I}$. Distinct row subsets have
distinct $\delta$ monomials, so this polynomial is nonzero.
Its degree is $k(k+1)/2$, giving rank preservation with probability
at least $3/4$. This preserves the entire augmented row space at once.

For a sparse column with entries $a_j$, its moments are the first
$d$ coefficients of

$$
                         \sum_j\frac{a_j\delta_j}{1-\alpha_j t}.
$$

A balanced rational-function product tree and truncated reciprocal
series acquire these coefficients in soft-linear time in its support
size plus $d$. Binary extension degree $O(\log E)$ permits this bit
bound by Kronecker encoding and fast integer multiplication.
All columns together cost $\widetilde O(s+d^2)$, with sampling and
explicit row labels costing $\widetilde O(L)$.

For the original targets $(w_i,c_i)$, compute residuals modulo the
compressed row space. Requiring
$\sum_i\lambda_i(w_i,c_i)+b(0,1)$ to have zero residual, and expanding
field coordinates over $\mathbb F_2$, gives the binary local relation
family. Values use the same weights as coefficients. On rank-preserving
draws this is the complete family; every other draw still gives sound
relations.

For any fixed admissible binary-field matrix exponent $2<\theta<5/2$,
fast rank decomposition and batched residuals cost
$O((d+q)^\theta)$ field operations. Such an exponent is supplied by
the earlier [matrix multiplication bounds](https://arxiv.org/html/2404.16349v2).
The rank and nullspace reductions are those of
[Jeannerod, Pernet and Storjohann](https://arxiv.org/abs/1112.5717);
the bit polynomial arithmetic uses
[Harvey and van der Hoeven](https://annals.math.princeton.edu/2021/193-2/p04).
Combining these costs with complete template acquisition gives

$$
       \widetilde O\!\left(E^3(n+1)^2+E^4+E^{2\theta}\right)
                         =\widetilde O(n^5)\quad(E,q=O(n)).
$$

This prospective implementation improves the acquisition bound
independently of the movement moment. Its rank-preservation and cost
arguments are ordinary; it has not replaced the frozen numerical engine.
It improves acquisition of the same information and supplies no new
useful-gain law.

## 169. Coupling capped compressed passes to the exact policy

Compression can change later accepted states when rank is lost. To use
a success law proved only for the ideal exact-menu policy, assume a
supplied inverse-polynomial lower bound $\rho(n)$ at its reached
active states. Use the canonical cuts and candidate intervals as the
sampling state, and reset each pass to one prepared sound starting state.
Handle an initially small candidate mass by direct enumeration.

Let $J_{\max}=O(n)$ bound accepted reductions and cap a pass at
$A=\lceil4J_{\max}/\rho(n)\rceil$ acquisition trials.
The ideal policy's mean trial count is at most $J_{\max}/\rho(n)$,
so it finishes within the cap with probability at least $3/4$.
Choose a field with
$|F|\ge2A d_{\max}(d_{\max}+1)$ for a public $d_{\max}=O(n^2)$.
Its degree is $O(\log n)$ under the supplied inverse-polynomial law.
Random monic polynomial generation and exact irreducibility tests
acquire it in polynomial expected work in that degree.

Each compressed acquisition now loses rank with conditional probability
at most $1/(4A)$. Couple the cut draws to those of the exact policy.
Until the first rank loss, their canonical states and decisions agree.
A conditional union bound makes the probability of any such loss at
most $1/4$. Therefore each real capped pass returns a verified factor
with probability at least $1/2$.

After a rank loss, no ideal-history success hypothesis is invoked:
all equations remain sound, accepted mass reductions still bound
geometry, and the trial-count cap still applies. With all remaining
overhead bounded in mean by $\widetilde O(n^5)$ per trial, fresh
capped passes have expected total cost

$$
              C_{\mathrm{initial}}(N)+
              \widetilde O(n^6/\rho(n))+
              O(B(n)\,\mathrm{poly}(n)).
$$

The cap bounds trial count, not wall-clock time for Las Vegas field
construction. All such construction and failed-pass work is paid;
cost and success need not be independent. This removes the need for a
movement-moment hypothesis or a success law on unintended compressed
histories. The exact policy's useful-acceptance law remains the
semiprime-specific arithmetic target.

## 170. Mean fractional shrinkage permits persistent refinements

An alternative retains every attempted cut and requires only mean progress.
Let the ideal exact-menu policy maintain nested candidate integer sets
containing the smaller prime, with masses $M_t$, and stop at the first
$\tau$ with $M_\tau\le B(n)$ for a public polynomial $B(n)\ge1$.
Each attempt adds only $O(1)$ source cuts. Assume a supplied public
inverse-polynomial $0<\delta(n)<1$ such that every reached active history
of this policy satisfies

$$
 \mathbb E[M_{t+1}\mid\mathcal H_t]\le(1-\delta)M_t.
$$

This allows small reductions and attempts with zero gain. It does not
require a readable central query or a positive probability of removing
one third of the mass. The rate measures fractional mass removal.

For $X_t=M_t\mathbf1_{\{\tau>t\}}$, conditional expectation gives
$\mathbb E X_t\le M_0(1-\delta)^t$. Consequently

$$
 \Pr(\tau>t)\le\frac{M_0}{B(n)}e^{-\delta t}.
$$

Cap each real pass at $A=\lceil(n+2)/\delta\rceil$ acquisitions.
Since $M_0\le2^n$, the ideal completion probability by this cap is
greater than $3/4$. All real paths retain at most $A$ cuts, so their
geometry satisfies $E,q=O(n+A)$ even after a compression rank loss.
Choose $d_{\max}=O((n+A)^2)$ and a binary extension field with
$|F|\ge2A d_{\max}(d_{\max}+1)$. Its degree is $O(\log n)$ under
the supplied inverse-polynomial law, and its construction has charged
polynomial expected cost in that degree.

Couple exact and compressed canonical histories until the first rank
loss. Each acquisition's conditional loss probability is at most
$1/(4A)$, so the probability of any loss is at most $1/4$.
Each real capped pass therefore returns a verified factor with
probability at least $1/2$. Soundness and the geometric cap continue
to hold after divergence; the ideal drift premise is used only before it.

The shared-moment acquisition envelope and fresh capped passes give

$$
 \mathbb E[T_N]\le \mathbb E[C_{\mathrm{initial}}(N)]
 +\widetilde O\!\left(
     \frac{n^6}{\delta^4}
     +\left(\frac n\delta\right)^5
     +\left(\frac n\delta\right)^{2\theta+1}\right)
 +O(B(n)\,\mathrm{poly}(n)),
 \qquad 2<\theta<5/2.
$$

Here all remaining sampling, transport, certificate and policy work must
fit the displayed acquisition envelope or be added separately. The bound
follows by multiplying $A$ by
$\widetilde O((n+A)^3(n+1)^2+(n+A)^4+(n+A)^{2\theta})$;
cost and progress within a pass need not be independent.
Its acquisition term is at most $\widetilde O((n/\delta)^6)$.
Thus controlling mean fractional progress suffices despite growth of
the retained partition. The argument is an ordinary conditional
algorithmic theorem using the checked valued-moment soundness; the
required arithmetic drift law for arbitrary semiprimes remains open.

The algorithm need not know $\delta$. At stage $j$ use
$A_j=2^j(n+2)$ trial slots and run at most eight fresh capped passes,
each with its own randomness and rank-loss allowance $1/(4A_j)$ per
acquisition. For analysis put $j_*=\lceil\log_2(1/\delta)\rceil$.
Every reached pass from stage $j_*$ onward succeeds with probability
at least $1/2$, so reaching stage $j_*+k$ has probability at most
$2^{-8k}$. The acquisition envelope grows by at most $2^{6k}$,
apart from fixed powers of logarithms. Their product is summable;
earlier stages form a geometric work sum. Hence the same soft bound
holds without supplying the rate to the algorithm. Only verified
factors terminate this schedule. Fresh resets, random field construction,
failed passes and final enumeration are all included in its expectation.

CappedMeanDrift.lean checks the finite rational-weight core: geometric
drift and threshold domination give a tail bound; actual deterministic
oracle runs give first-discrepancy coverage; a quarter-tail plus a
quarter-error budget gives half-success. Fresh random acquisitions are
indexed by history or trial number in that run interface. Conditional
probability, exponential estimates, field acquisition, the adaptive
schedule and arithmetic drift remain ordinary.

## 171. Admissible simultaneous alignment boundaries

Several cuts may be acquired together while retaining the same safe
source interface. An internal physical source cut $3\le c\le S$,
where $S=\lfloor\sqrt N\rfloor$, contributes the boundaries

$$
 c,\qquad \left\lceil\frac N{c-1}\right\rceil,\qquad
                 \left\lfloor\frac Nc\right\rfloor+1.
$$

An odd-index boundary $u$ comes from physical boundary $b=2u$ or $2u+1$.
Besides the direct choice $c=b$, the exact inverse tests for $b>1$ are

$$
 \left\lfloor\frac Nc\right\rfloor+1=b
 \quad\Longleftrightarrow\quad
 \left\lfloor\frac Nb\right\rfloor+1\le c
                     \le\left\lfloor\frac N{b-1}\right\rfloor,
$$

$$
 \left\lceil\frac N{c-1}\right\rceil=b
 \quad\Longleftrightarrow\quad
 \left\lceil\frac Nb\right\rceil+1\le c
                     \le\left\lceil\frac N{b-1}\right\rceil.
$$

Intersect these intervals with $[3,S]$; old boundaries need no new
cut. A set of desired boundaries is realizable exactly when each new
boundary has such a witness. Insert the union of the witness cuts.
Simultaneous insertion preserves all associated cofactor endpoints,
including endpoints not originally requested. Thus $k$ desired boundaries
require at most $k$ cuts and $O(k(n+1)^2)$ endpoint arithmetic, plus sorting.

SafeBatchEndpointCuts.lean checks the two inverse formulas, bounded
witness construction and exact physical-to-odd-index conversion.
Simultaneous endpoint persistence and the partition compiler are ordinary.

For a supplied packet of certified equalities $\beta_j U_j=V_j$,
test the boundaries of every $U_j$ and $V_j$. If admissible, the
refined partition represents these masks as cell unions. Its complete
alignment menu therefore contains their actual root-valued diagonal
rows and the zero-valued polars between pairs at the same scale.
Equality certificates and root values must themselves be acquired;
this construction assumes no alignment oracle and infers no
mixed-scale polar.

After accepted batches containing $k_t$ new cuts, the geometry is
$E_t,q_t=O(n+\sum_{j<t}k_j)$. With at most $k$ cuts per acceptance
and $O(n)$ accepted mass reductions, the shared-moment bound gives

$$
 \widetilde O\!\left(\frac n\rho
 \left[(n(k+1))^3(n+1)^2+(n(k+1))^4+
                         (n(k+1))^{2\theta}\right]\right)
$$

under the corresponding inverse-polynomial useful-acceptance law and
paid capped-pass coupling. Packet discovery and validation are included
or charged separately. Polynomial batch size therefore preserves
polynomial conditional acquisition without a compaction theorem.
Finding batches with adequate mean progress remains the arithmetic task.

## 172. A limitation of baseline-only central refinement

For the named safe source/window partition, the point-enriched baseline
alone has an explicit progress bound. This statement concerns identity-scale
root diagonals, margins, range zeros, singleton corrections, the annular
promise and retained exclusions. It excludes complete alignment and any
additional valued rows.

The safe windows
$B_i=[\lceil N/r_i\rceil,\lfloor N/\ell_i\rfloor]$ are reverse-disjoint
and above $S=\lfloor\sqrt N\rfloor$. Thus each nonempty source and
window is one full cell. If a source contains $m\ge2$ odd points with
extrema $a<b$, its reciprocal core has length

$$
 \frac Na-\frac Nb=\frac{N(b-a)}{ab}>2(m-1).
$$

Its window contains at least $m-1$ odd points. For $m\ge3$, the
source/window entry is therefore unknown and survives the product-range
test. The universal outside-cell edges give triangle witnesses showing
that all such unknown obligation labels are equivalent for the baseline.
This argument needs the universal edges, including at $N=2^n-1$,
but not hub fixation under nonidentity scales.

The true source, if nonsingleton, contains $p-2$ or $p+2$ as well as $p$.
Its window then contains respectively $q+2$ or $q-2$ as well as $q$.
Hence a completely known positive obligation requires source singleton
$\{p\}$. In the absence of that discovery, a new source cut can change
baseline eligibility only for its two children: the other disjoint
source/window cells remain unchanged. Each removed child has at most two
odd points, giving $M-M'\le4$.

At most one rank inside the true source cell isolates $p$ with a single
cut. There are
$T=\lfloor2M/3\rfloor-\lceil M/3\rceil+1\ge(M-1)/3$
central ranks. For uniform central-rank refinement from a completely
acquired active baseline state,

$$
 \mathbb E[M-M']\le4+\frac{M-1}{T}\le7,\qquad
 \mathbb E\!\left[1-\frac{M'}M\right]\le\frac7M.
$$

If no central rank isolates $p$, nonzero removal occurs only within two
odd ranks of a source-cell endpoint, with at most four eligible ranks
per candidate cell. With $c$ candidate cells, the sharper bound is
$\mathbb E[1-M'/M]\le48c/(M(M-1))$.

There is also an infinite growing-prime family giving a bound for every
central-rank sequence. Choose primes $p\ge5$ and $64p<q<128p$;
Bertrand's postulate supplies $q$. Then $S\ge8p$. The initial true
annulus has upper endpoint below $2p$ and is nonsingleton. Its candidate
ranks are less than $p$, so it is untouched while $M>3p$.
The initial baseline mass is at least $S/2-4$ and every such update
removes at most four candidates. For a terminal threshold $B(n)\le S/16$,
completion therefore needs at least $S/32-1$ cuts. Every polynomial
threshold satisfies this inequality eventually along the family.

Thus this particular baseline-only policy requires
$\Omega(\sqrt N)$ cuts even in expectation. This is an ordinary
arithmetic consequence of the baseline classification, not a bound
against general factorization or complete alignment. It identifies
which information the mean-progress construction must improve:
new valued relations must remove mass beyond these endpoint exclusions,
or the acquisition policy itself must change.

## 173. Auxiliary refinements and conditional length classes

The source-only boundary rule can be relaxed without altering the requested
safe counts. Insert arbitrary public auxiliary endpoints into the full
partition, keeping the original obligation labels. Each old cell indicator
is the sum of its child indicators; the induced tensor map preserves every
old coefficient row and its original value. Margins, symmetry/root rows,
range zeros and previously aligned masks remain available after refinement.
Singleton projection must again apply the exact whole-row scalar correction.

For a supplied certified alignment $\beta U=V$, insert the endpoints of
both interval unions. If together they have $k$ intervals, this adds at
most $2k$ cells while leaving the original query count $q$ unchanged.
The new full menu contains the root-valued diagonal and corresponding
same-scale polars. All mask representations and equality certificates
are paid; a generic modular image is not presumed to have few intervals.
Auxiliary cuts may split the outside cell and safe windows, so the earlier
baseline-only obstruction does not automatically extend to this interface.
A new valued target relation is still required to establish progress.

A second reduction controls initial geometry by a conditional length
class. For a public integer $h\ge1$ with $2^h\le S$, set

$$
 A_h=[2^h,\min(2^{h+1}-1,S)],\qquad
 B_h=[\lceil N/\max A_h\rceil,\lfloor N/2^h\rfloor].
$$

Under the additional promise $p\in A_h$, the safe count is one. Initially
there is one source label and only $O(1)$ full cells; a single central
split leaves both counts $O(1)$, independently of the bit length of $N$.
Complete acquisition at this fixed geometry has the conservative
$\widetilde O(n^2)$ arithmetic envelope. If its odd source mass is
$M\ge7$, every central split has both child masses at least three;
the baseline retains both unknown obligations and gives no mass gain.
Any added alignment improvement must therefore provide further information.

There are $L=O(n)$ public nonempty classes with $h\ge1$, exactly one
containing $p$. Conditional prefix values within that class agree with
the original factor-prefix values, but this does not reproduce the whole
global relation menu. A false class has actual count zero, and appending
a false count-one premise need not be detected by an incomplete menu.
Keep those attempts local and accept only a checked proper divisor.

If all class attempts, including false classes and resource exits, cost
at most $Q(n)$ and a correct-class attempt succeeds with probability
at least $\eta(n)$, uniform class selection gives success at least
$\eta/L$ and fresh verified retries cost at most $LQ/\eta$ in expectation.
Thus small conditional geometry is compatible with a general public
algorithm after paying for class selection. This is a prospective
construction: its useful arithmetic probability and its integrated
implementation are separate remaining tasks.

DyadicClassVerifiedReadout.lean checks the unique class acquired by the
actual binary logarithm, the smaller-factor square-root bound, and a
concrete remainder-based proper-divisor verifier. For the public list
$\{1,\ldots,n-1\}$, its finite joint class/seed theorem gives success
at least $\eta/(n-1)$ from a success premise only at the true class.
An exact cost identity includes every other class's paid seed costs.
The public list in this checked theorem is untrimmed; empty classes can
be failed attempts. Retry expectations, arithmetic success and work
bounds remain ordinary.

## 174. Compact aligned packets from common preimages

Let $K=2^n$, $P=K/2$, and choose odd positive $a,b<K$.
For $c_a=(a-1)/2$, multiplication by $a$ in odd indices is
$f_a(v)=av+c_a\bmod P$. A supplied interval $[s,t)\subseteq[0,P)$
has the exact preimage

$$
 f_a^{-1}([s,t))=
 \bigcup_{j=0}^{a-1}
 \left[
 \left\lceil\frac{s+jP-c_a}{a}\right\rceil,
 \left\lceil\frac{t+jP-c_a}{a}\right\rceil
 \right)\cap[0,P).
$$

This follows by partitioning $0\le av+c_a<aP$ according to its quotient
by $P$. A union of $r$ intervals therefore has at most $ra$ preimage
pieces, with $O(ra(n+1)^2)$ schoolbook endpoint work plus normalization.
The numerical size of $a$ is charged; polynomial acquisition uses small
public multipliers.

For a common mask $W$, set $U=a^{-1}W$, $V=b^{-1}W$ and
$\beta=b^{-1}a\bmod K$. These acquired masks satisfy $\beta U=V$.
Their original-valued diagonal has the common-coordinate formula

$$
 \kappa_N(U,V)=\#\{z\in W:z^2=abN\pmod K\}\pmod2.
$$

Indeed $(x,y)\mapsto(ax,by)$ sends the counted pairs to
$W\times W$ with product $abN$. Swapping coordinates cancels every
off-diagonal pair in parity. The same argument gives zero-valued polars
between masks using the same pair $a,b$.

If a supplied mask family shares $e$ endpoints, all its preimages share
$O(e(a+b))$ endpoints. Thus their cell unions and same-scale relations
are acquired in one common partition, while preserving the original
safe query labels. This supplies explicit packets for auxiliary
refinement without a mask-discovery oracle. It does not establish useful
prefix contraction: the swap acts on the full modular rectangle and its
other paired contribution cannot be dropped from a safe-query readout.
The packet compiler and these arithmetic identities are ordinary
applications of the interval and involution arguments.

## 175. A verified refutation can return a class value

A verified affine contradiction has more content than an inconsistency
status. Let $X$ be the actual inverse-kernel assignment and $P$ an original
safe class query. Suppose all other acquired rows satisfy $v_j\cdot X=r_j$.
A binary certificate under the sole additional hypothesis $P\cdot X=1$
has

$$
 \alpha_0P+\sum_j\alpha_jv_j=0,\qquad
 \alpha_0+\sum_j\alpha_jr_j=1.
$$

Pair the coefficient identity with $X$ and compare constants. This gives
$\alpha_0(P\cdot X+1)=1$, hence $\alpha_0=1$ and $P\cdot X=0$.
Projected certificates must retain their exact point corrections.
Additional unverified premises cannot silently be attributed to the class
hypothesis.

HypothesisRefutationReadout.lean derives this conclusion from the actual
finite coefficient/value combination. Its separate unique-event bridge
gives class emptiness once the query is interpreted as an indicator count
with at most one actual event. For a safe class on a distinct odd semiprime,
this is the smaller factor. The inverse-kernel vector itself is not one-hot.
Proof-DAG interpretation, source-row verification and the arithmetic bridge
remain explicit application obligations.

Conditional class filters can then be pooled soundly. For disjoint public
classes $A_h$, retain $C_h\subseteq A_h$ with
$p\in A_h\Rightarrow p\in C_h$. Their union contains $p$ even though only
one class's count-one premise is true. A checked refutation permits an empty
filter; an inconclusive attempt keeps the old filter.

With $M_h=|C_h|$, $M=\sum_hM_h>0$, class-selection probabilities $\pi_h$,
and conditional fractional shrinkages $\delta_h$ at the actual history,

$$
 \mathbb E\!\left[1-\frac{M'}M\mid\mathcal H\right]
    =\sum_{h:M_h>0}\pi_h\frac{M_h}{M}\,\delta_h.
$$

The endpoint representation is additive. This identity specifies the
weighted progress requirement while charging every selected class; it
does not supply a positive arithmetic rate. Alternatively, completing
and verifying a small filter in the true class can finish without making
the entire union small.

## 176. A support obstruction for the explicit median preimage packets

Consider the true length class $[L,S]$, with $L=2^h\ge16$,
$S=\lfloor\sqrt N\rfloor<2L$, and odd mass $M\ge7$. Split after
$j=\lceil M/2\rceil$ odd candidates, at $c=L+2j$. Write $A_+,B_+$
for the upper source child and its reciprocal window. Since
$c\ge(L+S)/2$ and $N<(S+1)^2$,

$$
 2N<2(S+1)^2\le4L(S+1)\le3L(L+S)\le6Lc.
$$

Every point of either mask is therefore below $3L$. For $W=A_+$ or
$B_+$, an odd point of $U_W=3^{-1}W\pmod K$ has
$3x=z+tK$, with $z\in W$ and $t\in\{0,1,2\}$. Its unwrapped
piece lies below $L$; its wrapped pieces lie above $K/3>N/L$.
Thus these preimages miss every original source and window mask.
Adding their endpoints leaves those original masks as single full cells.

Let $H_*$ be the final cell containing $K-1$, with least odd point $h_0$.
It misses all supplied masks and satisfies

$$
 h_0\le2K/3+L+2,\qquad
 L(K-1-h_0)\ge L(K/3-L-3)\ge K-1,
$$

using $K\ge2L^2$ and $L\ge16$. Its product ranges with the original
source and window cells therefore survive the range-zero test. The two
original obligation edges retain their unknown-edge hub triangles
$z_-,z_+$. Their sum annihilates the point-enriched baseline and the
count-one promise while exchanging the two obligation values.

Every diagonal or polar generated by the supplied common-scale packets
has ordered support contained in
$(U_{A_+}\cup U_{B_+})\times(A_+\cup B_+)$. All triangle vertices
lie outside the first factor, so these rows also annihilate $z_-+z_+$.
Actual root constants do not affect this homogeneous calculation. The
baseline plus this explicit packet span consequently retains both labels
and all candidate mass.

This is a restriction on the two supplied packet generators and their
linear combinations. The complete scale-three component family and the
complete multi-scale family can contain further rows. Those larger menus
are not bounded by this support argument. Common-preimage packets with
different small multipliers can instead place both low preimage pieces in
the query masks; proving that their acquired rows remove candidate mass
remains a separate requirement.

## 177. Expected work weighted by actual prefix progress

Fix the input and let $\mathcal H_t$ be the complete reached history.
Stop at a verified factor or a sound candidate set small enough for
separately charged divisor tests. Freeze the potential after this stopping
time $\tau$ and set subsequent costs to zero. Let $C_t\ge0$ include all
incremental acquisition, transport, failed trials and maintenance, and let
$V_t\ge0$ be adapted. Write

$$
 \mu_t=\mathbb E[C_t\mid\mathcal H_t],\qquad
 d_t=V_t-\mathbb E[V_{t+1}\mid\mathcal H_t].
$$

Suppose $A(n)\ge0$, finite-horizon integrability holds and, on reached histories,
$\mu_t\le A(n)d_t+b_t$, where $b_t\ge0$ is history-measurable and
$\mathbb E\sum_t b_t\le B_N$. Summing conditional expectations gives

$$
 \mathbb E\sum_{t<T}C_t+A(n)\mathbb E V_T
 \le A(n)\mathbb E V_0+\mathbb E\sum_{t<T}b_t.
$$

Nonnegativity and monotone convergence therefore imply

$$
 \mathbb E\sum_{t<\tau}C_t\le A(n)\mathbb E V_0+B_N.
$$

If every active stage costs at least one, this also bounds $\mathbb E\tau$
and proves almost-sure stopping. The allowance is a whole-execution budget;
a fixed allowance per attempt cannot be summed without controlling the
number of attempts. One may take $b_t=(\mu_t-A(n)d_t)_+$ and seek a
bound on its total expected sum. This permits rare histories with poor
cost-to-progress ratios, as well as paid stages with no immediate progress.

For nested sound filters containing the smaller factor, take $V_t=\log M_t$,
where $1\le M_{t+1}\le M_t\le2^n$. Then

$$
 d_t\ge\Delta_t
 :=\mathbb E\!\left[1-M_{t+1}/M_t\mid\mathcal H_t\right].
$$

Hence the joint conditional law $\mu_t\le A(n)\Delta_t+b_t$ yields
expected acquisition work at most $A(n)n\log2+B_N$. It requires neither
uniformly small profiles nor a fixed fractional gain at each successful
stage. The full nonlinear acquisition envelope must be averaged, including
its correlations with the reached state and retained representation.

There is a still weaker exact formulation when $V_t$ is pathwise
nonincreasing. On $d_t>0$ put $R_t=\mu_t/d_t$ and define the measure
on reached histories by

$$
 \nu(D)=\mathbb E\sum_{t<\tau}d_t[(t,\mathcal H_t)\in D].
$$

Its mass is at most $\mathbb E V_0$, and

$$
 \mathbb E\sum_{t<\tau}C_t
 =\mathbb E\sum_{t<\tau}\mu_t[d_t=0]+\int R\,d\nu.
$$

Thus even an unbounded ratio is admissible when its progress-weighted
integral and the zero-progress work are polynomially bounded. This is an
identity for the actual stopped execution, not a bound supplied by small
marginal mean profiles.

ConditionalPotentialCost.lean derives the finite rational core from actual
history fibers, including the terminal-potential telescope and stopped
active-count and tail bounds. Conditional expectations, logarithms,
infinite-horizon limits and the arithmetic cost-to-progress law remain
ordinary application obligations. Establishing that law for acquired
valued relations is the next substantive requirement.

A rational potential makes the mass step finite and directly checkable.
Define

$$
 H_M=\sum_{k=1}^{M}\frac1k,\qquad V(M)=H_M-1.
$$

For $1\le m\le M\le2^n$, each term of the removed tail is at least
$1/M$, while $H_{2m}-H_m\le1$. Iterated doubling therefore gives

$$
 V(M)-V(m)\ge\frac{M-m}{M},\qquad 0\le V(M)\le n.
$$

HarmonicMassPotential.lean proves these inequalities for the actual finite
rational sum, then derives the finite history-weighted cost bound directly
from positive nested integer masses and their fractional-loss premise.
For normalized path weights this bound is $A(n)n$ plus expected overhead.
The last step to mass one is included, with $V(1)=0$. This is a potential
for analysis; the algorithm does not enumerate or evaluate its harmonic sum.

## 178. A useful packet test must exclude zero-query repairs

The support obstruction of Section 176 can be escaped without obtaining a
local relation. Let the bit length be even, $L=2^{n/2-1}\ge256$,
$K=4L^2$, and assume the smaller factor is in $[L,S]$. At the class
median $c$, write $A_+=[c,S]$ and $B_+=[b_0,b_1]$ for the upper
safe source and window. Set

$$
 I=[\max(9c,7b_0),\min(9S,7b_1)],\qquad
 W=I\cap(2\mathbb Z+1),\qquad U=9^{-1}W,\quad V=7^{-1}W.
$$

Here $S\ge45L/32$, $c\le157S/180$, and $Z=\sqrt{63N}$ lies
strictly more than 18 from both ends of $I$. For example,
$Z-9c>S/20\ge18$ and
$7b_1-Z>(221/2512)S-7>18$; the other margins follow from
$b_0\le S+2$ and $N<(S+1)^2$. The low preimage pieces $U_0,V_0$
are therefore nonsingleton cells whose product range strictly straddles
$N$. All wrapped pieces lie outside the original source and window masks.
Cross-family pieces other than the two low pieces have distinct rational
offsets separated by at least $K/63$; the low pieces lie in disjoint
source and window masks. Pieces within each family are also disjoint.

The final outside cell $H_*$ has odd-extrema width at least
$K/9-2L-3$. Its product ranges with these cells have width at least
$K-1$. Hence the unknown-edge graph has an upper triangle through
$U_0,V_0,H_*$ and a lower triangle through the unchanged lower source,
window and $H_*$. The packet diagonal $D=\mathbf1_U\otimes\mathbf1_V$
pairs with these cycles as one and zero respectively. It is a new
ambient constraint beyond the named baseline and count-one promise.

Nevertheless, the last wrapped cells $U_8,V_6$ are nonsingletons with
minima exceeding $8K/9,6K/7$. Their product-range width exceeds
$220K/63$, leaving their mutual edge unknown. Their triangle with $H_*$
has zero signature on both original obligations but pairs to one with $D$.
Adding this triangle to the original pair repairs the dual. The baseline
plus this single supplied diagonal still admits both original one-hot
vectors and retains the full candidate mass. Further component generators
and scales can detect the repaired vector; they are outside this conclusion.

More generally, let $\mathcal Z$ be the baseline homogeneous space,
$Q$ its original-query map, and $R$ the joint pairing map of the added
packet rows. With $\mathcal Z_0=\mathcal Z\cap\ker Q$, the gain in
original local relation dimension is

$$
 \dim Q(\mathcal Z)-\dim Q(\mathcal Z\cap\ker R)
 =\mathrm{rank}(R|\mathcal Z)-\mathrm{rank}(R|\mathcal Z_0).
$$

Indeed a perturbation retains its original query signature while killing
the new rows exactly when a zero-query perturbation can cancel its entire
$R$-image. The packet above makes both ranks one. For a family of packets,
their joint image must therefore be tested after accounting for zero-query
repairs; separate ambient rank gains do not suffice.

## 179. Fixed modular overlays avoid enumeration of preimage runs

Large numerical multipliers need not force large interval partitions when
only a fixed number of modular predicates is retained. Write physical odd
residues as $x=2u+1$, with $0\le u<P=2^{n-1}$. Preserve an interval
partition of $e$ base cells containing all original source/window endpoints,
and overlay $k$ predicates

$$
 F_j(u)=[L_j\le(a_ju+b_j)\bmod P<U_j],
 \qquad 0\le a_j,b_j<P,\quad0\le L_j\le U_j\le P.
$$

Fix $k$ independently of the input width. Intersecting each base cell with
the Boolean truth patterns gives at most $E=e2^k$ nonempty atoms. Every
old safe query remains a union of these atoms. A false predicate splits
into its two disjoint complementary bands; across all patterns there are
at most $3^k$ band choices per base cell.

For base interval $[s,t)$ and chosen bands $[\ell_j,r_j)$, use the
bounded rational polytope

$$
 s\le u\le t-1,\qquad
 Pz_j+\ell_j\le a_ju+b_j\le Pz_j+r_j-1.
$$

An admitted integer $u$ has exactly one tuple of integer quotient
coordinates, $z_j=\lfloor(a_ju+b_j)/P\rfloor$. Conversely the displayed
inequalities force those quotients and the required remainders. This is
a bijection, so its lattice-point count is the desired band count.
FixedOverlayQuotientCount.lean constructs this simultaneous finite
equivalence, proves that unrestricted integer quotients are canonical,
and checks exact finite counts, disjoint complementary bands and the
realized-label bound $e2^k$. Polytope acquisition and its complexity remain
ordinary applications.
Dimension is at most $k+1$ and the binary input size is $O_k(n)$.
Exact counting is polynomial for fixed dimension by
[Barvinok–Pommersheim, Theorem 4.4 and Algorithm 5.2](https://library.slmath.org/books/Book38/files/barvinok.pdf).

For a declared odd scale $\beta$, counting the overlap of two transformed
atoms imposes the left $k$ predicates, the target base interval, and the
right $k$ predicates composed with
$u\mapsto\beta u+(\beta-1)/2\pmod P$. Composition is still affine
modulo $P$ after paying for coefficient reduction. The same construction
uses at most $2k+1$ quotient coordinates, hence dimension at most $2k+2$.
Multiplication by $\beta$ is bijective, so this count gives the exact
overlap without multiplicity.

These counts acquire the complete bipartite atom graph for each supplied
scale. Its components give the whole aligned subspace for that scale.
Diagonal values use at most four dyadic roots of $\beta x^2=N$; same-scale
polars have value zero. Atom counts give margins and recognize singletons;
binary search with interval-clipped counts acquires extrema and point-star
corrections. Extrema give sound, possibly incomplete range-zero tests even
for noncontiguous atoms. Original queries and their exact scalar
corrections are retained throughout.

For a supplied list of $m$ scales, this uses $O_k(e+nE+mE^2)$
fixed-dimensional counts and polynomial graph, root, tensor and binary
elimination work. Thus acquisition of the complete local relation space
for this declared menu is polynomial in $n,e,m,q$ at fixed $k$, even when
the numerical multipliers are large. This is an ordinary construction
using the counting algorithm, not a claim that the existing interval
implementation already executes it.

Completeness concerns the declared scales. The interval endpoint catalogue
does not transfer automatically to these Boolean atoms, and arbitrary
inverse-kernel rectangle counts have not been acquired. Preserving an
unbounded number of overlays also invalidates the fixed-dimension bound.
A fresh fixed-size overlay can retain certified interval candidate filters
while discarding its global rows, with the associated transport paid. The
remaining arithmetic target is useful original-query progress relative
to the complete cost of this actual policy.


## 180. Joint wrapped repairs preserve the valued query image

The single-packet repair extends to shared masks, but requires a joint
certificate. Let $Z$ be the named baseline homogeneous space, $Q$ the map
of all original query signatures, and $R$ the simultaneous packet map.
If a linear map $J$ satisfies

$$
 J(Z)\subseteq Z,\qquad QJ|_Z=0,\qquad RJ|_Z=R|_Z,
$$

then $z-Jz\in Z\cap\ker R$ and $Q(z-Jz)=Qz$. Consequently

$$
 Q(Z\cap\ker R)=Q(Z).
$$

For a common actual assignment $x_0$, the same correction applied to
$x-x_0$ preserves the full valued query image after imposing $Rx=Rx_0$.
SharedPacketLinearRepair.lean proves these identities, constructs
$Jz=\sum_ez_ec_e$ from actual finite columns, and derives simultaneous
matching from genuine optional hub triangles. The columns may also be
sums of several triangles when their joint properties are supplied.

Here is a sufficient arithmetic construction. Suppose all original masks
lie in $[1,D_0]$. Let shared masks $W_j$ be unions of common interval atoms
$I_\lambda\subseteq[1,T]$, each of real width greater than $4A$. Let
$\mathcal D$ be a finite divisibility antichain of odd integers at least
three, with $A=\max\mathcal D$, and assume

$$
 K>AT,\qquad K/A>D_0,\qquad K\ge8A.
$$

Refine at the preimages of every common-atom endpoint, including zero-mask
atoms, starting from the original query endpoints and the singleton one.
The last wrapped pieces

$$
 F_{d,\lambda}=\{x\text{ odd}:dx-(d-1)K\in I_\lambda\}
$$

are nonsingleton private cells outside all original masks. Their rational
wrap offsets differ from every other denominator's offset: equality would
force one denominator to divide another. The separation is at least
$K/(de)$, exceeding the possible low-interval displacement under $K>AT$.
An outside final cell supplies a nonsingleton hub. All these cells lie
above $K/2$, so their mutual product-range spans exceed $K$ and the named
range-zero test leaves the required triangle edges unknown.

Writing $w_\lambda$ for the joint shared-mask membership vector, the
triangle through $F_{d,\lambda},F_{e,\mu}$ and the hub has packet signature

$$
 \bigl(w_{\lambda,j}w_{\mu,j},\quad
 w_{\lambda,j}w_{\mu,\ell}+w_{\lambda,\ell}w_{\mu,j}\bigr)
$$

for the supplied diagonal and same-scale polar family at this pair, and
zero signature at every other denominator pair. Its original-query
signature vanishes. For an arbitrary unknown edge, sum at most two such
triangles per pair, one for each orientation. These actual columns give
$RJ=R$, $QJ=0$ and $J(Z)\subseteq Z$. Thus all supplied shared-mask
packets together leave the original valued query image unchanged under
these hypotheses. The modular placement and column expansion are ordinary
arguments; the finite correction and one endpoint-product bound are checked.

This conclusion concerns this specified packet family and baseline.
Additional scale-component rows, divisibility collisions, narrow common
atoms or unrelated high cuts require new analysis. A useful template must
be tested against the joint repair space, rather than separate ambient rank
gains.

## 181. Compile readable endpoint seeds instead of paying their rarity

Fix the number $e$ of base interval cells and the number $k$ of modular
predicates. Initially also fix the number $m$ of declared scales. Affine
coefficients and scales are normalized public $O(n)$-bit constants during
the endpoint search. Only

$$
 y=(L_1,U_1,\ldots,L_k,U_k),\qquad 0\le L_j\le U_j\le P,
$$

varies. There are at most $E_*=e2^k$ potential atom labels. Use symmetry,
root diagonals, margins, the valid current count-one promise, previously
certified fixed local relations, inherited base range zeros, and the complete
component diagonal/polar family for each declared scale. Omit newly inferred
seed-dependent singleton stars and refined product-range zeros. The original
safe query is a target row, never an assumed equation.

The structural event GOOD means that this target coefficient belongs to
the declared known-row span. It is determined by the finite flags

$$
 A_\alpha(y)\ne\varnothing,
 \qquad \beta A_\alpha(y)\cap A_\gamma(y)\ne\varnothing.
$$

There are at most $E_*+mE_*^2$ flags. Each positive flag is a union of a
fixed number of projections of bounded rational polytopes. For an atom,
include the $2k$ seed coordinates, an odd index $u$, and $k$ canonical
quotients. The inequalities

$$
 Pz_j+\ell_j(y)\le a_ju+b_j\le Pz_j+r_j(y)-1
$$

are linear in all variables, since $a_j,b_j$ are fixed. With explicit
bounds on indices and quotients, total dimension is at most $3k+1$.
For an overlap, compose the right predicates with the fixed affine map
of the odd scale, reduce its coefficients modulo $P$, and use at most
$2k+1$ quotients. Total dimension is at most $4k+2$.

The fixed-dimensional projection theorem gives the generating function of
each projected seed **set**, without witness multiplicities. Form unions
of projected branches, then complements relative to the finite seed domain.
Branch projections can overlap, so summing their counts is insufficient.
For each flag pattern the actual graphs, components and coefficient rows
are fixed; a finite binary span calculation decides GOOD. The fixed number
of flags permits Boolean compilation of its entire seed set. These steps
use the projection, specialization and fixed-number Boolean operations of
[Barvinok--Woods, Theorems 1.7, 2.6, 3.6 and Corollary 3.7](https://www2.oberlin.edu/faculty/kwoods/research/gf-jams.pdf).
No projection of an arbitrary complemented generating function is used.

The result counts the good endpoints exactly in polynomial time at fixed
$e,k,m$. If the count is positive, lexicographic unranking finds a seed
with $O(kn)$ prefix-count queries. Each query intersects the original
compiled function with one fresh prefix box, preventing denominator-index
growth across bisections. Uniform rank selection also gives an exact uniform
good seed with fewer than two bounded binary draws in expectation. Neither
method incurs the inverse density of good endpoints. After selection,
Section 179 acquires the actual row values and a certified target expression.
A structural rank decision alone is not the valued readout.

There is also a polynomial existence/search theorem for a growing explicit
scale list. Put $D=E_*^2$. At each endpoint seed, at most $D$ original
labelled rows span the entire added space, and their supplying scales number
at most $D$. BoundedScaleSpanWitness.lean proves this by actual coordinate
elimination over a field, then takes the selected labels' scale image. It
preserves every target and an arbitrary baseline. The partition and each
scale's row family are unchanged upon restricting the list.

Enumerate the $O((m+1)^D)$ scale subsets of size at most $D$, including the
empty subset, and run the fixed-size endpoint compiler for each. Some seed
works for the full menu if and only if one subset test has positive count.
Thus existence and finding a seed are polynomial in binary input size and
$m$ for fixed $e,k$. This does not construct the union generating function
of growingly many subsets, nor count or sample uniformly from that union.

The endpoint algorithm is an ordinary consequence of the cited counting
theorems and the checked finite span result. Its exponent can be large and
its implementation remains separate. Allowing the multipliers to vary as
seed coordinates introduces products of variables, outside this encoding.
Most importantly, a good endpoint pool need not be nonempty. The remaining
arithmetic question concerns useful template existence on reached states;
endpoint rarity within a successful fixed template has been removed.


## 182. Constant geometry through certified median descent

The fixed-template theorem can be iterated without making its base-cell
parameter grow. In a true dyadic factor class $[L,\min(2L-1,S)]$, retain
only a certified interval $C=[\ell,r]$ containing $p$. Its endpoint ratio
satisfies $r<2\ell$. With $K=2^n>N$, the reciprocal-window rectangle

$$
 C\times[\lceil N/r\rceil,\lfloor N/\ell\rfloor]
$$

contains only products between zero and $2N<N+K$. Congruence to $N$
modulo $K$ is therefore equivalent to exact multiplication. Since
$2\le\ell\le r\le S$, the count is exactly $[p\in C]$.
The actual quotient-bound and modular-uniqueness statements are already
checked in FixedWidthPrefix.lean.

Split the odd points of $C$ into median children $C_-,C_+$ and give each
its own reciprocal window. The same product bound holds for both. Their
counts add to the parent's: the omitted reciprocal-window strips have
products strictly below or above $N$ within the parent's no-wrap range.
Consequently their original safe tensors obey the derived count-one promise.
A readable upper-child value selects the unique child containing $p$,
reducing its odd mass $M$ to at most $\lceil M/2\rceil$.
ConstantGeometryDescent.lean proves the actual child modular-predicate
partition, disjoint finite counts and resulting parity identity. It also
constructs the physical odd-rank median cut and derives
$2^t(M_t-1)\le M_0-1$, hence termination within $n$ accepted steps when
$M_0\le2^n$. The coefficient-row provenance and the semiprime interpretation
of the unique accepted child remain ordinary applications.

The two source intervals need at most three cuts and the two reciprocal
windows at most four. Including the domain ends and the forced singleton
one gives at most ten cuts, hence nine base cells. Use a fixed number $k$
of overlays, so every trial has at most $9\,2^k$ atoms. On acceptance,
retain the selected interval and its certified promise, then discard the
global overlay rows. At most $n$ accepted cuts reach a singleton. The
proof chain has at most $n$ links; acquiring, storing and checking it remain
paid work. This policy preserves its certified factor interval, not every
previous global relation.

Suppose a public template sampler has, at each actual active true-class
history $\mathcal H$, the law

$$
 \Pr\{\text{the template has a nonempty GOOD endpoint pool}
                      \mid\mathcal H\}\ge\eta(n)>0.
$$

Assume the full trial, including failed compilations, selected valued
readout, sampler and certificate maintenance, costs at most $B(n)$ on
every outcome, including false classes. GOOD must complete within this
bound; if a resource guard can prevent completion, its loss belongs in
the success probability. Section 181 then finds a readable seed whenever
the selected legal template has one. The hypothesis is about template
nonemptiness, with no endpoint-density factor.

Let $\tau$ count trials until a true class yields a verified singleton.
Conditioning on reached histories, the expected number of accepted steps
before a finite horizon $t$ is at least $\eta\,\mathbb E\min(t,\tau)$.
Pathwise there are at most $n$ such steps. Monotone convergence gives

$$
                    \mathbb E\tau\le n/\eta.
$$

Failures retain the current certified interval, so this argument does not
require consecutive successes or multiply $n$ success probabilities.

Construct the $J=O(n)$ nonempty odd dyadic classes and pad the list with
dummy failures to power-of-two length $\Lambda<2J$. A fixed-length bit draw
selects a slot uniformly. A true-class pass capped at $H\ge2n/\eta$
trials completes with probability at least $1/2$ by Markov's inequality.
Only a verified proper divisor is returned; false classes, dummy slots,
contradictions and exhausted passes are paid failures. Each slot pass thus
has success at least $1/(2\Lambda)$ and cost $O(HB)$. Repetition gives

$$
                  \mathbb E[\text{total work}]
                  =O\!\left(\frac{\Lambda nB(n)}{\eta(n)}\right),
$$

with preparation and terminal verification absorbed or added explicitly.
If $\eta$ is unknown, use caps $H_j=2^jn$ and $4\Lambda$ fresh slot passes
per stage. Above the first sufficient cap, stage failure is at most
$e^{-2}$, while stage work doubles. The tail sums because $2e^{-2}<1$,
giving the same expected order. Indexing and any retained output must obey
the declared cost bound; extra implementation overhead is charged separately.

Thus polynomial trial cost and an inverse-polynomial reached-history
useful-template rate would give expected polynomial factorization with
constant geometric dimension. This is a conditional theorem. The arithmetic
coverage law for this precise interval-only policy remains to be proved.


## 183. Compile bounded-atom stars without inverse variables

The endpoint compiler can include more known rows than the initial menu of
Section 181. Fix a positive constant $c$. For each potential atom
$A_\alpha(y)$, its size exceeds $c$ exactly when there are ordered witnesses

$$
 0\le u_0<u_1<\cdots<u_c<P,\qquad u_i\in A_\alpha(y).
$$

For each fixed complement-branch choice, include the $2k$ seed coordinates,
these $c+1$ points and $k$ canonical quotients per point. All constraints
are linear, with total dimension

$$
                    2k+(c+1)(k+1).
$$

Their bounded-polytope projection gives the seed set with at least $c+1$
points. Take its complement relative to the finite seed universe and
intersect with the nonempty-atom flag. This compiles the exact flag
$1\le|A_\alpha(y)|\le c$. As before, projected branches are combined by
set union, and complements are taken only after projection. The number
of predicates and branch choices remains fixed when $e,k,c$ are fixed.
Singletons are the case $c=1$, of total dimension $4k+2$.

Conditioned on this flag, adjoin every coefficient row
$\mathbf e_\alpha\otimes\mathbf e_\gamma$ to the structural known menu.
Their right-hand sides need not be decided during endpoint compilation.
After a seed is selected, enumerate the at most $c$ points of the atom
using exact clipped counts and unranking. For the physical odd point
$x=2u+1$, compute $Nx^{-1}\bmod K$ and its target atom. Write
$X_\alpha=\{2u+1:u\in A_\alpha\}$ for the physical odd atom.
The actual value of the whole atom-star row is

$$
 \kappa_N(\mathbf1_{X_\alpha}\otimes\mathbf1_{X_\gamma})
 =\sum_{x\in X_\alpha}[Nx^{-1}\bmod K\in X_\gamma]\pmod2.
$$

All inverses exist modulo $2^n$. This is a polynomial acquisition from at
most $c$ points; no inverse partner or product of seed variables enters
the structural projection. Every acquired value remains part of the
readout certificate. Coefficient-span readability is tested with these
known unit rows; no unknown target value is assumed.

Thus fixed-template counting and selection, and growing-scale existence
search, extend to bounded-atom stars for any fixed $c$. Their scale-subset
argument still applies because these extra baseline rows depend on the
endpoint seed but not on which declared scales are selected. This is an
ordinary extension of the fixed-dimensional construction. A growing $c$
would grow the projection dimension, and seed-dependent refined
product-range zeros still require a different argument.

The supplying-scale exponent can also be reduced by the actual baseline
quotient. After substituting symmetry, root diagonals, inherited zeros and
bounded-atom stars, let $\Gamma$ be the simple graph of remaining unordered
coordinates on $E$ present atoms. Include isolated vertices when counting
its $c_\Gamma$ components. Margins have incidence rank $E-c_\Gamma$,
so the remaining cycle dimension is

$$
 d_\Gamma=|\mathrm{Edges}(\Gamma)|-E+c_\Gamma
              \le\frac{(E-1)(E-2)}2.
$$

The promise and prior certified rows can reduce this dimension further;
subtract one for the promise only when its coefficient is independent.
Write $d$ for the actual residual dimension. The bounded scale witness
applied in these quotient coordinates gives at most $d$ supplying scales.
A spanning forest supplies those coordinates. Enumerating the fixed number
of baseline flag patterns allows their separate $d$ values, or one may use
the uniform upper bound $(E_*-1)(E_*-2)/2$. Thus the scale-subset search
can replace the earlier exponent $E_*^2$ by this smaller bound. The quotient
and its scalar corrections remain acquired; this ordinary application does
not add unknown target rows to the baseline.

## 184. Hidden-seed dual hitting implies template coverage

One sufficient arithmetic route to the useful-template law does not require
finding a good endpoint seed beforehand. Fix a reached true-class interval,
public overlay coefficients and one endpoint seed $y_*$ whose existence is
used only in the proof. In its binary coefficient space $V=\mathbb F_2^D$,
let $B$ be the known baseline, $t$ the requested target and $R_a$ the full
added row family at odd scale $a$. Define the target witnesses

$$
 \mathcal Z_t=\{z:\langle b,z\rangle=0\ (b\in B),\quad
                         \langle t,z\rangle=1\}.
$$

Suppose a public scale distribution $\mu$ has, at this same seed, the bound

$$
 \Pr_{a\sim\mu}\{\exists r\in R_a:\langle r,z\rangle=1\}
                      \ge\varepsilon
 \qquad(z\in\mathcal Z_t).
$$

Draw $m$ independent scales. The probability that a fixed witness survives
all draws is at most $(1-\varepsilon)^m$. Binary duality says the target
remains unreadable precisely when some target witness survives. Therefore

$$
 \Pr\{\text{target unreadable at }y_*\}
 \le |\mathcal Z_t|(1-\varepsilon)^m
 \le2^D e^{-\varepsilon m}.
$$

Using the acquired baseline quotient from Section 183 replaces $D$ by its
residual dimension $d$ in these bounds. Different witnesses need not have
independent survival events. A list of
length at least $(D\log2+\log(1/\delta))/\varepsilon$ makes this
probability at most $\delta$.

FiniteBinaryDualHitting.lean constructs the actual coordinate separator,
represents it by binary dot coefficients, and proves the scale-hit/readability
equivalence. It bounds the finite target-witness count and derives weighted
unreadability at most $2^D\delta$ from individual survival mass at most
$\delta$. The independent-draw product estimate and its exponential bound
above remain ordinary applications of this checked finite statement.

There is also a rank argument. Until the target enters the accumulated
span, choose for analysis a witness annihilating that entire span. The
next fresh scale hits it with probability at least $\varepsilon$, forcing
a strict span increase. There are at most $D$ increases, so the expected
number of draws to readability is at most $D/\varepsilon$. A cap
$m\ge2D/\varepsilon$ gives success at least one half. The algorithm need
not know this chosen witness or $y_*$; it samples the public list and then
runs the endpoint existence compiler. Readability at $y_*$ guarantees that
the compiler's good pool is nonempty, even if it returns a different seed.

With an inverse-polynomial $\varepsilon$ at every reached state, this
would supply the constant useful-template probability required by Section
182 using a polynomial scale list. Acquisition and the compiler's polynomial
dependence on list length remain in the trial cost. The quantitative
arithmetic hit law is not established by finite-dimensional saturation.

The single hidden seed is sufficient, not necessary. The actual event is

$$
 \exists y\ \forall z\in\mathcal Z_t(y)\ \exists i:
              R_{a_i}\text{ contains a row pairing nontrivially with }z.
$$

Its probability can be large while each fixed seed succeeds rarely, since
the successful endpoint may depend on the sampled list. Directly bounding
this event preserves that additional possibility. The compiler respects
this quantifier order by choosing endpoints after acquiring the scales.


## 185. Robust one-hot hull progress is a coefficient-only target

A readable median-prefix tensor is sufficient but unnecessary for retaining
a shorter interval. Split the current safe source interval into a fixed number
$q$ of consecutive pieces, each with its own reciprocal window and tensor
$D_i$. Their values are one-hot under the true-class premise. For a supplied
known coefficient span $A$, compute the complete local relation space

$$
 L=\left\{a\in\mathbb F_2^q:\sum_i a_iD_i\in A\right\}.
$$

Choose a basis $a^{(1)},\ldots,a^{(s)}$ and attach to label $i$ the column
code $\sigma_i=(a_i^{(1)},\ldots,a_i^{(s)})$. After acquiring the actual
relation values $b$, the one-hot candidates are exactly the fiber
$J=\{i:\sigma_i=b\}$. Code equality is independent of basis choice.

For a nonempty set of labels $F$, let $H(F)$ be the odd mass of the physical
interval spanning its first and last pieces, including intervening excluded
pieces. Define a robust seed by requiring every nonempty code fiber to have
hull mass below a prescribed contraction threshold. This condition depends
only on coefficients and the fixed public source-piece masses. The finite
flag-pattern test of Sections 181 and 183 therefore compiles its entire
robust endpoint pool. Full atom margins and bounded-atom stars remain in
the menu; their truthful values are acquired after selecting a seed. No
compiler for their seed-dependent parities or inverse partners is assumed.

For four nearly equal odd-rank pieces, use cuts

$$
 \lfloor M/4\rfloor,\qquad \lfloor M/2\rfloor,\qquad
 \lfloor3M/4\rfloor.
$$

The local span generated by $(1,1,1,1)$ and $(1,0,1,0)$ has two fibers,
$\{1,3\}$ and $\{2,4\}$. Neither a coordinate unit nor the median-prefix row $(1,1,0,0)$ is in
this span, so neither an individual child nor that prefix is linearly readable. Nevertheless their hull masses are
at most $\lfloor3M/4\rfloor$ and $M-\lfloor M/4\rfloor$, respectively.
Every acquired alternating value therefore gives

$$
 M'\le M-\lfloor M/4\rfloor=\lceil3M/4\rceil.
$$

This is an algebraic strictness example; it does not assert that a specific
arithmetic template already supplies these two relations. At $q=2$ there
is no such distinction: the affine count-one line consists exactly of the
two one-hot vectors, so a proper nonempty candidate reduction fixes the
individual child values linearly.

For this rounded four-piece threshold, the robust gate has an exact simpler
form: the first and last column codes must differ. If they agree, their
fiber spans the entire interval. If they differ, every fiber misses at least
one outer piece, each having odd mass at least $\lfloor M/4\rfloor$.
Equivalently some $a\in L$ has $a_1\ne a_4$. Adding the known all-ones
row when necessary normalizes $(a_1,a_4)$ to $(1,0)$. Exactly four targets
remain:

$$
                 1000,\qquad1100,\qquad1010,\qquad1110.
$$

Thus the entire robust seed pool is the union of these four fixed-target
readability pools. Three are source-prefix sums; the alternating target is
the additional nonprefix possibility. This does not make an arbitrary
individual quarter sufficient: the span of $1111$ and $0100$ leaves the
fiber $\{1,3,4\}$ with full hull.

Retain the actual candidate fiber's interval hull and its containment
certificate, discarding its internal exclusions and global auxiliary rows.
The hull remains in the original dyadic class, with safe endpoint ratio
below two. Four source pieces and their reciprocal windows require at most
16 cuts and 15 base cells at every trial. Stop and test at most three odd
candidates once $M\le3$. Otherwise the shifted integer mass
$W=(M-3)_+$ satisfies

$$
                         4W'\le3W.
$$

Three accepted steps halve this shifted mass. Hence $M_0\le2^n$ implies
$M_{3n}\le3$. RobustFourPieceDescent.lean proves the actual four-label
fibers, physical odd-rank cuts, exact hull masses, rounding and this finite
terminal bound. The general relation-space compiler and arithmetic useful
seed law remain ordinary.

Adding known rows refines the code-fiber partition, so its worst hull mass
cannot increase. The bounded supplying-scale theorem therefore applies to
this robust gate: a subset preserving the entire added span preserves its
local relation space, and success persists when further scales are added.
The growing-list polynomial existence/search and smaller baseline-quotient
exponent retain their stated scope. No full-union count for a growing list
is inferred.

If completed public template trials cost at most $B(n)$ and have a nonempty
robust pool with conditional probability at least $\eta(n)$ at every reached
true-class history, at most $3n/\eta(n)$ trials are needed in expectation.
Capped public class passes give the same order $O(n^2B(n)/\eta(n))$,
including false classes, failed acquisitions and certificates. An empty
one-hot fiber is impossible in a true class; elsewhere it requires a
verified semantic refutation, not merely an error status. The robust pool
may omit seeds whose particular actual fiber is small but another fiber is
large. The quantitative useful-template law is still an arithmetic target.

## 186. Inverse matchings obstruct whole small-order scale templates

The earlier involutive repair has a stronger extension. Let all original
source/window masks $A_i,B_i$ be distinct low base cells in
$L_0=[1,D_0]\cap\Omega$, where $\Omega$ is the odd domain modulo $K$,
$D_0<K/4$ is odd, and the sole outside base cell is $H=\Omega\setminus L_0$.
Assume each original $A_iB_i$ pair remains unknown to the inherited
base-range test. Let a subgroup $G$ of odd units have order $h$ and satisfy

$$
                     gL_0\cap L_0=\varnothing
                         \quad(g\ne1).
$$

Refine by any Boolean predicates into at most $E_*$ atoms, keeping all
margins, root diagonals, inherited base zeros, stars for atoms of size at
most $c$, the single parent promise, and every component diagonal/polar
at every scale in $G$. Write Bad for the union of small atoms, so
$|\mathrm{Bad}|\le cE_*$. Every group orbit meets the low domain at most
once. Thus if

$$
 |A_i|,|B_i|>cE_*,\qquad
 J=\bigcap_{g\in G}gH,\qquad |J|>hcE_*,
$$

one can choose $a_i\in A_i$, $b_i\in B_i$ and $o\in J$ whose three
disjoint orbits avoid every small atom. This choice does not add singleton
features or require the actual partition to be group-invariant.

Write $A_g=ga_i$, $B_g=gb_i$, $O_g=go$. For every $g\in G$, take the
three undirected edges

$$
 \{A_g,B_{g^{-1}}\},\qquad
 \{A_g,O_{g^{-1}}\},\qquad
 \{B_g,O_{g^{-1}}\}.
$$

Their symmetric binary matrix $Z_i$ has degree two at every selected point.
All marginal sums vanish. Between any two labelled orbits its entry is
$[gh=1]$, giving the inverse intertwining

$$
                       Z_iP_\beta=P_\beta^{-1}Z_i
                         \qquad(\beta\in G).
$$

Therefore $Z_iP_\beta$ is symmetric, and its diagonal is zero because no
edge joins points from the same orbit. In characteristic two,
$f^TZ_iP_\beta f=0$ for every physical binary function $f$. Polarization
annihilates every same-scale polar. No involutivity assumption is used.
Only the crossing at $g=1$ meets an original query, giving signature
$QZ_i=\mathbf e_i$.

Push the matrix to actual atom coordinates by summing over point pairs.
Symmetry makes all contributions collapsed into one atom cancel on its
diagonal. The small stars vanish by orbit avoidance; inherited zeros vanish
by parent support. Every other used edge has an outside endpoint, whose
parent product range spans a full modulus. Thus these are actual homogeneous
witnesses before the parent promise. Adding $Z_i+Z_j$ preserves that promise
and transfers the true affine assignment's one-hot label from $i$ to $j$.
Every original label survives, so both individual-child and robust hull
progress fail for every endpoint choice in this specified template.

InverseMatchingRepair.lean constructs the finite inverse-matching functional,
proves its arbitrary-scale diagonal/polar and marginal cancellation, checks
coarse atom diagonal and avoided-star identities, and derives a query
signature from actual edge tests. Orbit placement, the matrix pushforward
and the full arithmetic application remain ordinary arguments.

A concrete scalable family is

$$
 G_h=\{1+jD\pmod K:0\le j<h\},\qquad
 h=2^s,\quad D=K/h,\quad n\ge2s.
$$

Here $K\mid D^2$, so multiplication adds $j$ modulo $h$. For odd
$x<D$, the image is $x+(jx\bmod h)D$. If $D_0<D$, every nonidentity
scale moves the low domain outside. For $h\ge4$, this already includes
noninvolutive scales with large numerical values.

For balanced-width safe classes with $K=4L^2$, $2L^2\le N<K$,
$L=2^{n/2-1}$, and the smaller factor in $[L,\lfloor\sqrt N\rfloor]$,
$q$ nearly equal source chunks have base-cell bound $e\le3q+3$. Put
$C_*=c(3q+3)2^k$. The sufficient conditions

$$
                  L\ge\max\{256,16q(C_*+2),8h\}
$$

ensure the preceding mass, range and displacement hypotheses. Thus even
endpoints chosen after the scale list cannot make these complete $G_h$
menus useful for the original query-code test. For fixed $k,c,q$ and
polynomial $h(n)$ the construction has polynomial witness acquisition
when the predicates admit the fixed-overlay counter.

This theorem uses inherited base zeros; new refined range-zero rows can
break it. Additional prior local equations must also be preserved rather
than silently discarded. Separate discovery and verification of a factor
among enumerated points is not excluded. The conclusion concerns the named
menu and geometric regime, not all scale families or factorization methods.


## 187. Acquire a targeted low return with large scale order

There is a public proposal that explicitly violates the displacement
hypothesis of Section 186. In a selected safe source piece $A$ and its
reciprocal window $B$, choose odd points $u,v$ and set

$$
                         \beta=vu^{-1}\pmod{2^n}.
$$

Then $\beta u=v$, so the scale has a witnessed return between two low query
cells. Small residue prescriptions also force large order. For $n\ge4$,
choose $v\equiv tu\pmod{16}$ using

| $N\bmod8$ | $t\bmod16$ | order of $\beta$ |
|---|---|---|
| 1 | 9 | $2^{n-3}$ |
| 3 | 3 | $2^{n-2}$ |
| 5 | 5 | $2^{n-2}$ |
| 7 | 7 | $2^{n-3}$ |

For residues three and five, $v_2(\beta^2-1)=3$; repeated squaring raises
that valuation by one each time, giving order $2^{n-2}$. For residue nine,
$v_2(\beta-1)=3$; for residue seven modulo sixteen,
$v_2(\beta^2-1)=4$. These give order $2^{n-3}$, including the boundary
case $n=4$. Every output therefore has order at least $2^n/8$ without
an order search or enumeration of the generated group.

In all four cases $\beta\equiv N\pmod8$, so $N\beta^{-1}$ is an odd
square modulo $2^n$. The scaled equation $\beta x^2=N$ has four roots,
which the dyadic lifting routine can acquire. The sampled $u$ need not be
one of them: that additional condition is $uv\equiv N$, which would be
an actual factor product in the safe rectangle and is not assumed.

A bounded sampling law is explicit. Fix an odd residue $r$ modulo sixteen.
The eligible sets $A_r$ and $B_{tr}$ are arithmetic progressions with
public first points and cardinalities. From each, take its initial segment
of largest power-of-two size, and draw its rank with a fixed number of fair
bits. This is uniform on the declared Cartesian subpool, not on all scales;
different pairs may produce the same scale. Eight odd points per interval
suffice to ensure every odd residue class is represented. Shorter intervals
can check the constant list of classes and retain a bounded failure.

Endpoint arithmetic, at most $2n$ random bits, one modular inverse and one
product acquire the proposed scale in $O(n^2)$ schoolbook work. Its large
numerical value is allowed by the fixed-overlay interface. The sampled scale
is fixed before endpoint compilation, so no variable scale enters a linear
seed polytope. Root acquisition and subsequent template work remain charged.

This is a concrete candidate source with proved low return, order and root
properties. It does not yet give a useful complete aligned domain or robust
query contraction. Even a new packet can be absorbed by an outside
zero-query repair. The next arithmetic test is the readable or robust seed
pool generated by these targeted scales, including their joint relations.


## 188. Certify the complete one-overlay contribution modulo small stars

Let $K=2^n\ge32$, and let a full interval base partition have last cell
$H=\{x>D_0\}$ in its odd domain, with odd $D_0<K/4$ and singleton cell $\{1\}$.
All original safe queries have both legs in the low domain. Choose a
nonempty low base-cell union $W$ and refine by $F=\beta^{-1}W$.
Every scale-$\beta$ overlap edge from atom $A$ to atom $B$ obeys

$$
                         \mathbf1_F(A)=\mathbf1_W(B).
$$

Hence the graph has two forced blocks. If both blocks are connected, its
entire aligned domain is $\langle\mathbf1,\mathbf1_F\rangle$, with image
$\langle\mathbf1,\mathbf1_W\rangle$. Modulo full margins and symmetry,
the complete diagonal/polar menus at $\beta$ and $\beta^{-1}$ add at most
the single row

$$
                             R=\mathbf1_F\otimes\mathbf1_W.
$$

There is a weaker sufficient certificate when all whole-atom stars of
atoms of size at most a fixed $c\ge1$ are known. In each forced block, it
suffices that all nonsmall side-labelled vertices belong to one connected
component. Every other component has both legs in the small-atom span $S$.
Modulo $S\otimes U+U\otimes S$, the distinguished component has the same
legs as the entire block. Expanding all component diagonals and polars again
leaves only $R$ modulo stars, margins and symmetry. The actual aligned
domain can have dimension greater than two under this weaker condition.

If every atom in $W$ is small, $R$ already belongs to the known star span,
without any outside-size hypothesis. Otherwise suppose both outside atoms
$C_1=H\cap F$ and $C_0=H\setminus F$ have size greater than $c$, and choose
a nonsmall atom $G\subseteq W$.
The symmetric off-diagonal triangle on $C_1,G,C_0$ annihilates all margins,
identity-scale atom root diagonals, symmetry rows, small-atom stars and low-supported queries,
but its pairing with $R$ is one. Inherited base zeros also vanish:
every triangle edge has an outside parent, and its parent product interval
has width at least $3(K-D_0-3)>K-1$.

Thus adjoining the complete two-scale menu leaves the entire original
local relation space unchanged. Previously known low-supported relations
are preserved by the same triangle. New refined product zeros or other
global rows require a new pairing check. This is a conditional statement
about the stated menu, not a uniform assertion of graph connectivity.

An exact certificate needs all atom counts and a witnessed forest connecting
the required nonsmall vertices in each block. Direct samples on either graph
side can supply edges, using $\beta$ or $\beta^{-1}$. Counting the atoms uses
one-overlay modular floor sums. At most $2E-2$ forest edges are retained;
every sampled proposal and count remains charged. Failure to obtain the
certificate within a bound is inconclusive. No sampling success law is used
in this ordinary finite argument.


## 189. Average the actual rank-deficit histogram

The expected-work objective does not require every tensor profile to be
small. All expectations hold with $N$ fixed; the eventual bounding
polynomials must be uniform over the promised inputs.
For an acquired affine list put $a_i=R-r_i$, where $R$ is its maximum
equation rank, and let $T$ count its terms. For a public bound $a_i\le D$,
define the actual tail counts

$$
 A_d=\#\{i:a_i\ge d\},\qquad
 \Phi=\sum_i2^{a_i}.
$$

Expanding each geometric sum and exchanging two finite sums gives the
exact identity

$$
                    \Phi=T+\sum_{d=1}^{D}2^{d-1}A_d.
$$

Consequently, for any joint distribution of the acquired ranks,

$$
 2^d\mathbb EA_d\le B(n)\quad(1\le d\le D)
 \quad\Longrightarrow\quad
 \mathbb E\Phi\le\mathbb ET+\frac{DB(n)}2.
$$

The decay exponent one is already sufficient: $D$ is finite and bounded
by the polynomial number of variables. No independence of terms is used.
The count tail is more precise than the maximum-deficit estimate
$\Phi\le T2^\Delta$.

RankDeficitProfileTail.lean checks the actual finite filtered-term identity,
its weighted version and the critical-tail bound. It also checks the
seed-dependent visited-occurrence identity and inequality below. Arithmetic
tail estimates, infinite execution and the capped algorithm's coupling
remain separate from these finite statements.

For the entire visited prefix family, let $I_v$ indicate a charged
acquisition or update occurrence. Put

$$
 J=\sum_vI_v,\qquad M_0=\sum_vI_vT_v,\qquad
 M_d=\sum_vI_vA_{v,d}.
$$

Then the cumulative profile obeys

$$
 S=\sum_vI_v(1+\Phi_v)
   =J+M_0+\sum_{d=1}^{D}2^{d-1}M_d.
$$

Thus $\mathbb E[J+M_0]\le a(n)$ and $2^d\mathbb EM_d\le B(n)$ give
$\mathbb ES\le a(n)+DB(n)/2$. Repeated work, failed proposals and biased
visitation remain in these counts. For countably many nonnegative
occurrences, use finite truncations and monotone convergence.

An ordinary central band is also affordable. If $0\le d_0\le D$ and
$2^j\mathbb EM_{d_0+j}\le B(n)$ for $1\le j\le D-d_0$, then

$$
 \mathbb ES\le\mathbb EJ+
      2^{d_0}\left(\mathbb EM_0+\frac{(D-d_0)B(n)}2\right).
$$

In particular $d_0=O(\log n)$ preserves polynomiality. This makes explicit
how rare large profiles may average out. The existing capped-execution
reduction converts a polynomial first moment into polynomial expected work
when exact node acquisition has polynomial cost in its supplied sizes and
the capped run preserves bounded exact executions. It does not substitute
a first moment into an uncapped higher-degree cost formula.

For a fixed binary contraction tree or forest, summing input sizes improves
the capped bound. Each accepted child is charged before its unique parent.
The documented Gaussian node envelope is at most
$\widetilde O((V+1)^4s_v^4)$ for $s_v=1+\Phi_A+\Phi_B$.
Under a cumulative node-profile cap $L$, including a final overflow,
$\sum_vs_v\le2L+1$. Hence all internal work is
$\widetilde O((V+1)^4(L+1)^4)$, without another node-count multiplier.
Taking $L=\lceil2P(n)\rceil$ for $\mathbb ES\le P(n)$ gives the same
bound with $P(n)+1$ in place of $L+1$ in expected internal work over fresh
attempts, under the exact-completion premise. Source acquisition, planning
and terminal readout are charged separately. This ordinary cost deduction
uses unique parent consumption; shared graphs or repeated prefix work
require their own paid parent-use ledger.

The remaining arithmetic task is a deficit-count law for an acquired legal
amalgamation policy preserving the requested prefixes. Random invertible
coordinate changes preserve the ranks of the same list. Private parity
projection, cancellation and a different exact representation can change
the histogram; their full acquisition costs must satisfy the stated work
premise.


## 190. A retained carry row separates affine profiles from tensor states

Consider the actual complete carry row

$$
 F_{m,\nu}(a,C,D)=[2D+\nu=C+\sigma a],
 \qquad \sigma=\nu\mathbin\oplus(C\bmod2),
$$

where $m\ge3$, $\nu$ is a public bit, $a$ is an odd leading-one $m$-bit
word, and both endpoint states are retained. Every allowed $(a,C)$ has
one allowed $D$, so the support on $3m-2$ free bits is $2^{2m-2}$.
The guarded version requires $C,D<a$. Its support is
$\sum_a a=3\cdot2^{2m-4}$, since for fixed $a$ the carry map permutes
$[0,a)$.

Put $k=m-2$ and restrict affinely to

$$
 a=2^{m-1}+2u+1,\quad C=2v+1-\nu,\quad
 D=z+2^k(1-h)+2^{k+1}h,
$$

with $u,v,z<2^k$ and $h$ a bit. The two high output bits are $(1+h,h)$
in binary coordinates. Both row functions pull back to
$z+2^kh=u+v+(1-\nu)$, including the guarded state conditions.
The squarefree coefficient of $z_0\prod_{i<k}u_iv_i$ is one: setting the
other output bits and $h$ to zero leaves $u+v+c=z_0$, with three
solutions for $c=0$ and one for $c=1$. Both original functions therefore
have degree at least $2m-3$.

Any exact affine XOR list for a nonzero function on $V$ bits has maximum
rank at least its degree, and its tagged support mass covers its support.
Thus $\Phi\ge|\mathrm{supp}f|2^{\deg f-V}$, giving

$$
 \Phi(F_{m,\nu})\ge2^{m-3},\qquad
 \Phi(F_{m,\nu}^{\mathrm{guarded}})\ge3\cdot2^{m-5}.
$$

The latter is integral for $m\ge5$. Visiting such a guarded boundary with
probability $\pi_m$ contributes at least $\pi_m3\cdot2^{m-5}$ to expected
profile. This constrains that representation at that boundary; it does not
show that a preprocessed factoring tree visits the unrestricted row.

The same row has an exact tensor description with just three horizontal
states, $(\sigma,c)=(0,0),(1,0),(1,1)$. Initialize
$\sigma=\nu\mathbin\oplus C_0$ and $c_1=(C_0+\sigma-\nu)/2$.
For each later bit enforce

$$
                    C_i+\sigma a_i+c_i=D_{i-1}+2c_{i+1},
$$

preserving $\sigma$, and finish with $D_{m-1}=c_m$. Every satisfying
retained assignment has exactly one internal path. Hence $O(m)$
constant-sized local tensors represent the full row over either natural
counts or parity.

The guard uses at most six states: adjoin the single subtraction-borrow
bit for $C-a$ and accept final borrow one. The row equation and $C<a$
already imply $D<a$. All multiplicand bits remain retained, permitting
arbitrary factor-prefix pins.

RetainedCarryRowAddition.lean checks the actual addition cofactor, its
width and guard bounds, and the finite three-versus-one solution sets and
parity. Its degree interpretation, support counts and profile lower bounds
are ordinary. ThreeStateCarryRow.lean checks the actual three-state
functions, local and finite-path uniqueness, output width, transition
telescope and exact whole-word carry equation iff. The tensor-sum
interpretation, combined six-state guard and costs remain ordinary.

The anchored two-row boundary is also compact. With
$r=N\bmod4$, $a=a_0+4t$ and $b=ra_0^{-1}\bmod4\in\{1,3\}$,
the output is $C_2=bt+(a_0b-r)/4$. Its two residue branches are $t$,
$3t$ or $3t+2$. The multiplication-by-three digit transition has three
states; its actual recurrence and telescope are also checked.

Many rows still share the multiplicand and whole intermediate state
words. A direct horizontal description may have $3^t$ carry-state tuples
for $t$ rows. The next closure theorem must control this joined
representation and its prefix readout. The single-row construction gives
a concrete compact tensor even where every affine XOR profile is large.


## 191. Acquire alignment scales from mask moments

Fix $K=2^n$, $n\ge1$, and a full partition of its odd residues into $E$
realized atoms. For an atom union $A$, put

$$
 c(A)=|A|,\qquad s(A)=\sum_{x\in A}x\pmod K.
$$

An actual alignment $\gamma A=B$ by an odd scale gives $c(A)=c(B)$
and $\gamma s(A)=s(B)$. If $c(A)$ is odd, then $s(A)$ is odd and

$$
                         \gamma=s(B)s(A)^{-1}\pmod K.
$$

This supplies one candidate, followed by an exact image test. For equal
cardinalities, $|\gamma A\cap B|=|A|$ is equivalent to $\gamma A=B$.
Moment equality alone is insufficient. If any atom has odd mass,
toggling it pairs even and odd unions: exactly $2^{E-1}$ unions are odd,
giving at most $4^{E-1}$ ordered candidate pairs.

The moments have a fixed-dimensional acquisition. In the fixed-$k$
modular-overlay presentation, physical points are $2u+1$ and an atom
branch has a unique quotient tuple in dimension $k+1$. Adjoin the integer
coordinate $0\le v\le2u$. Its $2u+1$ choices over each admitted $u$
make the dimension-$k+2$ lattice count the actual first physical moment.
The polytope is bounded, all coefficients have $O(n)$ bits, and its answer
is below $K^2$. Sum the disjoint branches using the same fixed-dimensional
counting theorem.

OddMomentScaleCatalogue.lean checks actual finite-mask transport, derives
the moment's coprimality from odd cardinality, constructs its inverse
ratio, and proves unique decoding and the candidate-image equivalence.
It also checks the extra-coordinate finite-set cardinality. Succinct
count acquisition, catalogue coverage and costs are ordinary consequences.

The construction extends to even masks. Give a nonzero canonical moment
its valuation $\nu(s)=v_2(s)$, and put $\nu(0)=n$. An odd alignment
preserves valuation. For common valuation $t<n$, put $M=2^{n-t}$,
$a=s(A)/2^t$ and $b=s(B)/2^t$. Both $a,b$ are odd. The exact list is

$$
 \gamma=\gamma_0+jM,\qquad
 \gamma_0=ba^{-1}\bmod M,\qquad 0\le j<2^t.
$$

These are exactly the $2^t$ odd moment-compatible residues modulo $K$.
MomentScaleLifts.lean checks the actual finite lift set, its cardinality,
bounds and oddness, and equivalence with the scaled congruence, given the
reduced residue and coprimality. Valuation extraction remains separate.
Zero moments impose no scale restriction and are excluded from this rule.

For $0\le h<n$, enumerate pairs of unions with the same moment valuation
$t\le h$, optionally requiring equal cardinality. If $b_t$ counts unions
of valuation $t$, candidate occurrences satisfy

$$
 L_h=\sum_{t=0}^h2^t b_t^2\le2^h4^E.
$$

At each distinct scale acquire its complete overlap graph and valued
component relations. Let $C_j$ be its left component unions and put
$\mu(\gamma)=\min_j\nu(s(C_j))$. Every aligned atom union is a union
of disjoint components. Divisibility of all component moments by $2^r$
implies divisibility of every union moment, and a minimizing component
attains the minimum. Thus every scale with $\mu(\gamma)\le h$ is
acquired. Flagging graphs by this condition gives the exact catalogue of
that class. Additional acquired scales need not be discarded.

This strictly extends odd-domain coverage. For $n\ge3$, the one-overlay
predicate $[2u\bmod(K/2)=0]$ gives atoms $A=\{1,1+K/2\}$ and its
complement. Both have even mass. The nonidentity scale $1+K/2$ preserves
both, whose moments have valuation one. The odd catalogue is empty,
whereas cutoff one acquires this scale. This proves coverage, without
asserting factor-prefix gain on that family.

All original query masks remain atom unions. For fixed $k$, exact graph
acquisition, root values, baseline and coordinate construction, and
streaming elimination give total work

$$
 (2^E+L_h)\,\mathrm{poly}_k(n,e,E,q)
 \le2\cdot4^E2^h\,\mathrm{poly}_k(n,e,E,q).
$$

Union preparation is paid even when the candidate list is empty. This
is polynomial for $E,h=O(\log n)$ and fixed $k$.

Expected work also permits larger values on rare reached trials.
Suppose the remaining public dimensions have polynomial bounds and trial
$v$ costs at most $p(n)2^{Z_v}$, with $Z_v=2E_v+h_v\le D(n)$.
For actual visit indicators $I_v$, including failed trials, set
$J=\sum_vI_v$ and $H_d=\sum_vI_v[Z_v\ge d]$. Then

$$
 \sum_v I_v2^{Z_v}=J+\sum_{d=1}^{D}2^{d-1}H_d.
$$

Consequently $\mathbb EJ\le A(n)$ and $2^d\mathbb EH_d\le B(n)$
imply expected catalogue work at most $p(n)(A(n)+D(n)B(n)/2)$.
This is the finite histogram identity, with nonnegative limits for an
unbounded execution. Correlated visits, cutoffs and atom counts stay inside
the same expectation. Other work and completion still need their own bounds.

The next arithmetic question is useful original relations at affordable
component-moment valuations under the actual partition law. Moment-derived
scales depend on its endpoints; the existing endpoint-seed compiler fixes
scale coefficients before varying those endpoints. Per-partition
acquisition is constructive, while the needed progress or joint-cost law
remains to be proved.


## 192. Products over succinct masks have polynomial acquisition

For a fixed number $k$ of modular predicates, the entire product
$P(A)=\prod_{x\in A}x\bmod2^n$ of a supplied atom is computable in
polynomial bit work. Its exponentially many possible points need not
be listed. This supplies the product previously required by the finite
mask-alignment decoder.

The additional counting ingredient is the uniform-degree weighted
lattice-sum theorem: in fixed dimension, an integer polynomial of degree
$D$ can be summed over a bounded rational polytope's lattice points in
time polynomial in $D$ and the input lengths, including evaluation of the
weighted generating function at one. Signed coefficients are permitted.
[De Loera et al., Lemma 3.1 and Lemma 3.3(i)](https://www.math.ucdavis.edu/~deloera/RECENT_WORK/fptasNLIP.pdf)

Assume $n\ge3$ and put $K=2^n$. Split the odd index as $u=2v+r$,
where $r\in\{0,1\}$. For $x=2u+1$,

$$
 (-1)^r x=1+4t_r(v),\qquad t_0(v)=v,\quad t_1(v)=-v-1.
$$

Write $j=2^{a_j}o_j$ with $o_j$ odd and form the degree-$n$ integer
polynomial whose canonical coefficients modulo $K$ are

$$
 P_n(T)=\sum_{j=1}^n c_jT^j,\qquad
 c_j=(-1)^{j+1}2^{2j-a_j}o_j^{-1}\bmod K.
$$

The dyadic logarithm and exponential are inverse homomorphisms on
$1+4\mathbb Z_2$ and $4\mathbb Z_2$, preserving congruences there.
[Conrad, Theorem 8.13 and the preceding isometry results](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf)
The logarithmic term has valuation at least $2j-v_2(j)$, so every
term after $j=n$ vanishes modulo $K$. Consequently
$P_n(t)=\log(1+4t)\bmod K$ for every integer $t$.
Only odd denominators are inverted.

Substituting $u=2v+r$ in each quotient polytope preserves its fixed
dimension $k+1$ and unique-quotient correspondence. Apply the weighted
counting theorem with weight $P_n(t_r(v))$, and separately count the
$r=1$ points. The resulting data are

$$
 L_A=\sum_{x\in A}\log((-1)^{r(x)}x)\pmod K,\qquad c_1(A).
$$

Across all atoms there are at most $2e3^k$ disjoint branch pieces.
The expanded polynomial has $O(n^2)$ description bits. Exact weighted
sums have $O(n^2)$ output bits as well: there are fewer than $K$ points,
the polynomial has degree at most $n$, and $|t|<K$.

The canonical $L_A$ is divisible by four. Write $j!=2^{b_j}w_j$
with $w_j$ odd, put $d_0=1$, $d_j=2^{2j-b_j}w_j^{-1}\bmod K$,
and let $Q_n(Z)=\sum_{j=0}^n d_jZ^j$. Since
$v_2(j!)\le j-1$, the exponential tail also vanishes. Therefore

$$
                     P(A)=(-1)^{c_1(A)}Q_n(L_A/4)\pmod K.
$$

All remaining factorials, odd inverses and polynomial evaluations have
polynomial bit work. The empty mask gives product one; every mask product
is a unit, including even masks with zero first moment.
Disjoint atom products give union products with their preparation paid.
This acquisition proof is ordinary; OddMaskAlignment.lean already checks
the actual finite product transport and odd-exponent decoder.

For aligned nonempty masks of equal mass $\ell$, transport now gives an
acquired equation

$$
                         \gamma^\ell=P(B)P(A)^{-1}\pmod K.
$$

The unit group is $C_2\times C_{2^{n-2}}$. With $t=v_2(\ell)$, a
solvable equation has exactly $2^{\min(t,1)+\min(t,n-2)}$ roots,
and otherwise has none. These can be found in polynomial preliminary
work and polynomial work per root: use the sign and the exponent of five,
acquire that exponent by bit lifting, and solve the two linear congruences.
There is one candidate for odd mass and at most $2^{t+1}$ for even mass.

Thus the full valued catalogue covering every scale with a component
mass of valuation at most $h$ has paid work
$4^E2^h\mathrm{poly}_k(n,e,E,q)$. It can be combined with the
first-moment catalogue. Products remove zero moments from this acquisition
step, but the number of candidate roots still counts toward complexity.
Useful prefix progress or a shared evaluation of those root families is
the next arithmetic requirement.


## 193. Refinement preserves the complete valued alignment family

Let a full atom partition with function space $U$ be refined to one
with space $U'$. The inclusion $U\subseteq U'$ preserves each old aligned
domain: $f,T_\gamma f\in U$ implies $f,T_\gamma f\in U'$.
This also preserves its tensor relations and their constants.

Indeed each old overlap component $(A,B)$ splits into new components
$(A_i,B_i)$ with $B_i=\gamma A_i$. The exact expansion is

$$
 1_A\otimes1_B
 =\sum_i1_{A_i}\otimes1_{B_i}
  +\sum_{i<j}
   (1_{A_i}\otimes1_{B_j}+1_{A_j}\otimes1_{B_i}).
$$

The cross terms are the same-scale polars and have value zero.
The old diagonal's scaled-root count is the sum of the new diagonal
counts. Old polars expand into new polars. Hence coefficients and actual
values are both retained. Original source and cofactor masks remain their
original functions; express them in the new coordinates.

For any supplied family of $m$ scales, isolate point $1$ and each supplied
$\gamma$. At most $m+1$ abstract atom splits suffice. The aligned singleton
$\{1\}\mapsto\{\gamma\}$ makes each scale available to the odd-moment
catalogue, which therefore contains its complete old menu after refinement.
For fixed modular overlays, point isolation uses interval cuts and keeps
the number of predicates fixed; fused residual atoms can instead retain
the abstract atom bound, with their piece-count overhead paid.

If some collection of scale menus reads the targets, choose a basis modulo
the original baseline. At most $d$ actual rows, hence at most $d$ supplying
scales, suffice, where $d\le E^2$ is the quotient dimension. The preceding
construction gives an existential refinement with at most $d+1$ new
abstract atoms that preserves that readout and exposes those scales.
The finite labelled-row selection is already Lean-checked; this refinement
and its tensor expansion are ordinary deductions.

Existence of such a refinement does not acquire its point parameters.
Its enumeration factor is $4^{O(E+d)}$, with fixed-overlay piece overhead
also paid. Moreover universal low-cutoff coverage of all $2^{n-1}$ unit
scales would require $4^{E'}2^h\ge2^{n-1}$, or
$2E'+h\ge n-1$. A useful small refinement must exploit the particular
target relations rather than promise every scale. No polynomial
expected discovery law for its unknown points is assumed.


## 194. Ordered endpoints in an anchored carry block

Let $q=2^t$, $t\ge1$, and $v=N\bmod q$ be odd. The first $t$ carry
rows starting at zero telescope to $qC_t+v=ab$, where $0<b<q$ is the
odd selector word. Write $a=qz+a_0$ and parameterize its low word by

$$
 a_0(b)=vb^{-1}\bmod q,\qquad
 d_b=\frac{a_0(b)b-v}{q}=\left\lfloor\frac{a_0(b)b}{q}\right\rfloor.
$$

The inverse map permutes the odd residues. The congruence gives
$0\le d_b<b$, and the exact endpoint is $C_z(b)=zb+d_b<a$.
Conversely this equation reconstructs the same guarded block with its
unique trajectory.

If $q\le2z$, increasing odd selectors give increasing endpoints:

$$
 b<b'\quad\Longrightarrow\quad
 C_z(b)<zb+q\le z(b+2)\le zb'\le C_z(b').
$$

For a leading-one $m$-bit multiplicand, $m\ge2t$ ensures this condition.
At a fixed high word $z$, two binary searches therefore turn any endpoint
interval into one odd selector interval $J$, using $O(t)$ inverse and
quotient evaluations, or coarse $O(tm^2)$ bit work.
Counting and unranking unrestricted low words are then elementary.

Retaining a factor-prefix interval $I$ for $a_0$ leaves exactly

$$
                \#\{(a_0,b)\in I\times J:a_0b\equiv v\pmod q\}.
$$

This preserves the requested prefix; it does not evaluate the remaining
inverse rectangle. Nor does interval compilation automatically include
the actual suffix. Writing $N=v+qw$, a suffix ending at zero requires
$w=C_t+ab_{\mathrm{tail}}$, hence

$$
                  C_t=w\bmod a,\qquad b_{\mathrm{tail}}=\lfloor w/a\rfloor.
$$

An exact suffix boundary $W(a,C)$ thus gives the joint contraction

$$
 \sum_{\substack{a_0\in I,\ b\in J\\a_0b\equiv v\pmod q}}
 W\!\left(qz+a_0,\ zb+\left\lfloor\frac{a_0b}{q}\right\rfloor\right).
$$

The suffix weight is correlated with the inverse pair and its product
quotient. Evaluating this weighted rectangle, while sharing acquisition
across the unfixed high words, is the precise remaining composition task.

AnchoredCarryIntervalOrder.lean checks the actual quotient decomposition,
endpoint equation and converse, range guard, strict order, leading-word
condition, suffix quotient/remainder equivalence and inverse bijection.
Binary-search complexity and the weighted readout are ordinary deductions.

One proposed separator cannot merge the inverse labels. Split the
retained variables as $a_0\mid(z,C_t)$ and fix $z=2^{m-t-1}$ with
$m\ge2t$. The $2^{t-1}$ odd selectors have distinct endpoints. The rows
$a_0(b)$ and columns $(z,C_z(b'))$ form the identity matrix $[b=b']$,
so this cut has rank $2^{t-1}$ over every field. This is a restriction
on that particular separation; interleaving the retained bits can use a
different tensor representation.


## 195. Acquire scale families by matching pairs

Let $K=2^n$, $n\ge3$, and $H=\{1+Dj\bmod K\}$, where $D$ is a
power of two with $4\le D\le K$. For equal-cardinality nonempty masks $A,B$ of mass
$c$ and an odd $r$, put

$$
 \mathcal Q_r(A,B)=\{(x,y)\in A\times B:y\equiv rx\pmod D\},
 \qquad Q=|\mathcal Q_r(A,B)|.
$$

Each matched pair determines one scale $\gamma=yx^{-1}\in rH$.
Consequently $Q=\sum_{\gamma\in rH}|\gamma A\cap B|$.
The pair count is polynomially acquired for fixed overlays: in odd
coordinates its additional constraint is the linear equation
$2v+1-r(2u+1)=Dz$. Including the unique signed quotient gives dimension
at most $2k+3$. Exact coordinate counts then unrank pairs by binary search.

The stabilizer $S=\{\eta\in H:\eta A=A\}$ is also acquired. The group
$H$ is cyclic of order a power of two, so its subgroups form a chain.
Test the nested powers of its generator $1+D$ against $A$ by exact
overlap counts; at most $n+1$ tests determine $s=|S|$.
The aligning scales in $rH$ are either absent or one coset of $S$.
If present, each contributes exactly $c$ matched pairs. Uniform matched
pairs followed by exact alignment verification therefore succeed with
probability exactly $cs/Q$.

Bound each random trial by padding $Q$ to the least power of two
$B_Q\ge Q$. Draw one rank below $B_Q$ and reject ranks at least $Q$.
Each genuine pair then has probability $1/B_Q$, and a nonempty alignment
event has probability at least $cs/(2Q)$. The draw uses at most $2n$
bits; no unbounded rejection loop enters its cost.

The acquired mask products supply the root equation
$\gamma^c=P(B)P(A)^{-1}$. Odd $c$ gives one direct candidate. For
$t=v_2(c)\ge1$, solve for one root $r$ and put
$D=2^{\max(2,n-t)}$. All roots are the two disjoint principal cosets
$rH$ and $-rH$. Their representatives and subgroup are computed without
enumerating their roots.

Only diagonal mask pairs are needed to span the complete all-scale menu.
If one scale aligns $A$ with $B$ and $C$ with $D'$, it aligns their
symmetric differences, and

$$
 1_{A\mathbin{\triangle}C}\otimes1_{B\mathbin{\triangle}D'}
 +1_A\otimes1_B+1_C\otimes1_{D'}
 =1_A\otimes1_{D'}+1_C\otimes1_B.
$$

Every diagonal may be acquired using any valid scale witness for that
particular pair: its coefficient and actual kernel value are fixed.
The identity therefore recovers the original polar, including its zero
value. Enumerating at most $4^E$ diagonal pairs suffices; no enumeration
of polar quadruples is required.

For each of the at most $F\le2\cdot4^E$ nontrivial branches with $Q>0$,
put $R=Q/(cs)$. Choose $b$ with $F2^{-b}\le\delta$ and take
$b\lceil2\max(1,R)\rceil$ fresh padded trials. Whenever an alignment
exists, its miss probability is at most $e^{-b}\le2^{-b}$.
The union bound gives the complete all-scale span with probability at
least $1-\delta$, in paid work

$$
 \left(4^E+
 b\sum_{\text{processed branches}:Q>0}\max(1,R)\right)
 \mathrm{poly}_k(n,e,E,q).
$$

Every returned valued row is sound on every seed. A missed row can
prevent readout, so a failed search is not a certificate that the complete
menu cannot read the target. The proof includes products, stabilizers,
counts, unranking, failed tests, roots and elimination. For random reached
partitions, this entire paid sum stays inside the expectation.

The ratio can be large even on intervals. For the lower half of the odd
residues and $H=1+4\mathbb Z/K\mathbb Z$, one has
$c=K/4$, $Q=K^2/32$, and $s=1$, since the unique order-two subgroup
exchanges the halves. Thus $R=K/8$. The interval-boundary construction
handles that family cheaply; a general polynomial bound must exploit
such structure or another representation instead of assuming this
sampler's ratio is always small.


## 196. Sparse boundaries with the integer kernel retained

Put $K=2P$, with $P$ a power of two. Supply $r\ge1$ nonzero directions
$d_j$ on the odd-index circle and acquire exactly

$$
 D(X)=\prod_j(1-X^{2d_j}),\qquad
 S_i(X)=D(X)\sum_{x\in A_i}X^x.
$$

Let $T$ be the support of $D$ and $S$ the union of all atom-boundary
supports, of sizes $a,b$. Sparse acquisition and coefficient lengths are
paid. A short descriptor alone supplies no bound on these supports.

For $g=\max_j\gcd(d_j,P)<P$, the integer kernels of $D$, $D(X^\gamma)$
and their product are all the functions periodic modulo $g$ in odd-index
coordinates. Here $\gamma$ is odd. To see this without Fourier analysis,
write $T_0$ for one-step translation. Each $T_0^g-I$ is a geometric
multiple of $T_0^{d_j}-I$, so its $r$-th power is a multiple of their
product. Integer permutation differences have no generalized zero-kernel.
The converse uses a factor whose gcd is $g$.

FiniteIntegerDifferenceKernel.lean checks the geometric telescope and
$\ker\Delta^{r+1}=\ker\Delta$. If $d=\Delta f$ is invariant under the
permutation, reindexing gives
$\sum_xd(x)^2=\sum_xd(x)(f(sx)-f(x))=0$; integer nonnegativity forces
$d=0$, and induction removes higher powers. The dyadic gcd/operator
application is ordinary. The argument does not hold after reduction
modulo two.

If an aligned union $A\mapsto B=\gamma A$ is not periodic, the identity

$$
                    D(X)S_A(X^\gamma)=D(X^\gamma)S_B(X)
$$

has nonzero sides. A surviving coefficient gives
$t+\gamma s=s'+\gamma t'$ modulo $K$, with $t,t'\in T$ even and
$s,s'\in S$ odd. Thus at most $a^2b^2$ candidates

$$
                         \gamma=(s'-t)(s-t')^{-1}\pmod K
$$

capture every scale with a nonperiodic aligned vector, without enumerating
atom unions.

Acquire the binary periodic space $W$ by the graph of atom overlaps
under index translation by $g$. Its components give a basis with $E$
vertices, without listing residue classes. For $f,h\in W$ the inverse
pairing is zero: each odd residue modulo $2g$ has the even number $P/g$
of lifts. Add $W\otimes W$ with that value. Every omitted scale has
its whole domain and image in $W$, so its menu is covered.
The candidate menus plus this enrichment equal all scale menus plus the
same enrichment, in coefficients and values.

For fixed overlay dimension, post-acquisition work is polynomial in
$n,E,r,a,b$ and coefficient lengths. Small boundary acquisition is still
required. Nonunit directions can be essential: the one-overlay mask
$\sum_{j<P/4}X^{2j}$ has two-point boundary under $1-X^2$, but every
product of unit-direction differences leaves at least $P/4$ nonzero
integer coefficients. Evaluation at $X=-1$ proves that lower bound.


## 197. Quadratic logarithmic moments reduce scale multiplicity

For $K=2^n$, $n\ge3$, put $M=2^{n-2}$ and write
$x=(-1)^{\epsilon(x)}5^{\chi(x)}$. The exponent character is additive
modulo $M$. Divide the integer coefficients of the logarithm polynomial
from section 192 by four, and multiply modulo $M$ by the odd inverse
$(P_n(1)/4)^{-1}$. This gives a degree-$n$ polynomial for $\chi$ on
each parity branch. Its square has degree at most $2n$, so weighted
counting acquires

$$
 L_1(A)=\sum_{x\in A}\chi(x),\qquad
 L_2(A)=\sum_{x\in A}\chi(x)^2\pmod M
$$

in polynomial work for fixed overlays. No even element is inverted in
a dyadic ring.

For an actual alignment $\gamma A=B$ of nonzero mass $c$, write
$\delta=\chi(\gamma)$. Translation gives
$L_1(B)-L_1(A)=c\delta$ and
$L_2(B)-L_2(A)=2\delta L_1(A)+c\delta^2$. Hence

$$
                (L_1(A)+L_1(B))\delta=L_2(B)-L_2(A)\pmod M.
$$

QuadraticLogMoment.lean derives these identities from actual finite
images and an additive character. Dyadic acquisition and decoding are
ordinary applications.

If the first congruence is consistent, any solution $\delta_0$ gives
$L_1(A)+L_1(B)\equiv2L_1(A)+c\delta_0$. Therefore

$$
 \gcd(M,c,L_1(A)+L_1(B))=\gcd(M,c,2L_1(A))=2^{\tau(A)},
$$

where $\tau(A)=\min(n-2,v_2(c),1+v_2(L_1(A)))$, with valuation
of zero modulo $M$ set to $n-2$. Consistent equations have exactly
$2^{\tau(A)}$ exponent solutions. The separate sign equation gives
at most two signs; exact overlaps test the resulting scales.

The minimum $\tau$ over nonempty aligned unions is attained by a
component, since cardinality and $L_1$ add and common divisibility
cannot decrease under union. The full low-$\tau$ catalogue thus costs
$(2^E+4^E2^{h+1})\mathrm{poly}_k(n,e,E,q)$.

For a strict comparison, take $n\ge5$, $P=K/2$, and the odd lower half,
remove $1,9$, and insert $P+3,P+7$. Its mass is $M$, physical moment
is zero modulo $K$, and character sum is odd. For any public $\rho$,
the pair $A,\rho A$ has equal products and zero physical moments, so
those two equations allow every odd scale. The quadratic equation leaves
two exponent lifts and two signs. This uniform fixed-overlay example
demonstrates decoding power; $\rho$ is public in its description.

Higher unmixed character moments alone cannot treat every family. The
unmodified odd lower half meets each negation pair once, so its character
multiset is the whole group and all such moment sums are scale-invariant.
Boundary acquisition handles that interval family. Mixed sign-character
data and useful prefix progress remain distinct questions.


## 198. A polynomial refinement preserving the original interval queries

Let $\tau x=x+K/2$ on odd residues modulo $K=2^n$, $n\ge3$, and put

$$
                         D(X)=(1-X^2)(1+X^{K/2}).
$$

Its integer kernel consists of functions for which $f+\tau f$ is
constant. Odd scaling preserves this kernel, which is also the kernel
of $D(X^\gamma)D(X)$: the latter is
$2(1-X^{2\gamma})(1-X^2)(f+\tau f)$, and the two unit-direction
differences have only constants in their integer product kernel.

Among binary masks this kernel contains $0,1$ and the complement
selectors $F+\tau F=1$, with the sum interpreted over the integers.
The mask collection need not be a binary linear space. On an acquired
atom partition, a half-turn overlap graph finds the periodic space $W$
and, when the graph is bipartite, a selector $F$. The binary span is
$W+\langle F\rangle$. Its exact inverse pairings are

$$
 \kappa_N(w,h)=0,\qquad
 \kappa_N(w,F)=\frac{|\mathrm{supp}(w)|}{2}\bmod2,\qquad
 \kappa_N(F,F)=0.
$$

The first two identities pair half-turn points. For the last, the
zero or four roots of $x^2=N$ form half-turn pairs, and $F$ selects
zero or two of them. Thus the kernel-span pairing has rank at most
two and is acquired from counts. If no selector exists, the actual
binary kernel span consists of constants.

The nonzero mixed-boundary argument from section 196 applies unchanged.
With $b$ points in the atom-boundary support union, it gives at most
$16b^2$ scale candidates. Adding the acquired kernel-span square with
its actual values covers all omitted menus. This retains the kernel
rather than discarding its mixed information.

Here the needed small boundaries have a constructive family. Start with
the full interval partition into $E$ original atoms. Close its cuts under
half-turn; there are at most $2E$ interval pieces, paired as
$C_i=J_i\cup\tau J_i$, with $J_i$ in the lower half. There are at
most $E$ such paired cells.

If the two halves belong to different original atoms, protect that cell
and use the physical-half selector there. Otherwise both halves lie
in one original atom, and a supplied affine modular half-selector may
be used there. Each choice is complemented by $\tau$, so the patched
global $F$ is a complement selector. The new atoms are
$C_i\cap F$ and $C_i\cap F^c$.

This partition refines the original one: on protected cells it preserves
the two old halves, while every subset of an unprotected cell lies in
one old atom. Hence every original function and query is retained.
Both new atoms are nonempty and

$$
 (1+\tau)1_{C_i\cap F}
 =(1+\tau)1_{C_i\cap F^c}=1_{C_i},
 \qquad
 D1_{C_i\cap F}=D1_{C_i\cap F^c}=(1-X^2)1_{C_i}.
$$

The new partition has at most $2E$ atoms and its boundary union at most
$4E$ points. Thus a list of at most $256E^2$ candidates, independent
of the selector's slope and phase, covers the complete menu modulo the
known kernel enrichment.

A quotient graph sharpens the bound to $8E^2$. Reduce the paired cells
modulo $K/2$ to their interval partition. Each quotient overlap edge has
one or two labels $F(\gamma x)+F(x)$; these are independent of the chosen
lift of $x$. The fine overlap graph is its two-sheet lift. Over a
connected quotient component it splits into two components precisely
when the edge labels are vertex differences; otherwise it is connected.
If the whole quotient graph is connected, every fine component mask lies
in the known kernel span. Only the at most $4E^2$ nonconstant quotient
alignment scales need be kept, each with its two odd lifts. This argument
retains mixed polars as well as diagonal rows.

Each new atom has at most two interval pieces, each with at most one
affine band predicate. Cell-dependent slopes do not create an intersection
of $E$ predicates. Fixed-dimensional counting therefore acquires all
counts, overlap graphs, root values and elimination in polynomial work
in $n,E$ and the coefficient input lengths. There is no smallness
assumption on the numerical slope.

PairedSelectorRefinement.lean constructs the patch and proves its
complementarity, explicit old-label reconstruction, simultaneous
preservation of old functions, the integer boundary identity and the
actual occupied-label count. Physical cuts, kernel values and the
complete acquisition bound are ordinary applications.

For a fixed-size original template, fix the slopes and vary a fixed
number of phase parameters. The complete scale list remains fixed, so
the endpoint-seed compiler applies to this cell-dependent linear-band
family. Its readable seed set can still be empty. Establishing useful
phase choices cannot be inferred from polynomial acquisition. The next
section proves emptiness for a specified top dyadic family. This
construction does not assert closure under retaining arbitrarily many
earlier overlay predicates.


## 199. Why outside patches cannot distinguish the two safe children

The preceding construction has at most one unprotected paired cell.
Indeed, an original interval can meet its half-turn only if it occupies
more than half the circle; at most one interval has that size. Its
intersection with its half-turn contains no further old or shifted cut.
For a low source-and-window template ending at $d<K/2$, all selector
freedom therefore lies in the paired outside cell. The query cells remain
unchanged.

Put $Q=K/2\ge8$ and suppose that the quotient partition has $e$ cells,
all but the final hub inside $[1,d]$. For an integer $c\ge1$, assume

$$
             d<Q/4,\qquad c\ge e-1,\qquad d^2<2c(Q-2).
$$

For every odd quotient scale $\beta\ne1$, every cell with more than
$c$ odd points lies in the component containing the hub vertices.
Here is the interval argument. A component outside the hub gives aligned
unions $A\mapsto B$, both inside $[1,d]$. If $A$ contains $c+1$
consecutive odd points, their images have a constant signed step $2a$,
where $a\equiv\beta\pmod{Q/2}$ and $2c|a|\le d$. The equal-sized
image union contains two consecutive points in one cell, giving an
inverse step $2b$, with $b\equiv\beta^{-1}\pmod{Q/2}$ and
$2|b|\le d$. Thus

$$
                   ab\equiv1\pmod{Q/2},\qquad |ab|<Q/2-1.
$$

It follows that $a=b=1$ or $a=b=-1$. Of the four possible lifts of
$\pm1$, only $\beta=1$ sends a positive low point back to the low
region. Applying the same argument to the inverse treats the target
cells too.

Let $S$ be the span of fine atoms of mass at most $c$, and let
$V_0=W+\langle F\rangle$ be the known kernel span. The two-sheet
classification now puts every component leg at every scale other than
$1$ and $1+Q$ in $V_0+S$. Outside the hub all cells are small. Over
the hub a split component can be extended to a global complement
selector by changing only small cells, while an unsplit component is
periodic. Consequently all its rows lie in

$$
                V_0\otimes V_0+S\otimes U+U\otimes S.
$$

The complete all-scale menu is therefore generated by the identity and
half-turn menus together with the known kernel square and small-atom
stars. This is an equality of valued relation spans.

For the actual top dyadic class, assume $N=pq$ for distinct odd primes
$p<q$ and that the retained source interval contains $p$. Let $L$ be
the largest power of two at
most $\lfloor\sqrt N\rfloor$, with $L\ge16$, and take a dyadic
$K>N$. Sources lie in $[L,\lfloor\sqrt N\rfloor]$ and their safe
windows below $d=\lfloor N/L\rfloor$. Then $d<Q/4$ and $d^2<8Q$.
The ordinary two-child template has at most nine quotient cells, so
$c=8$ satisfies the preceding inequalities.

Suppose each child source $A_i$ has at least ten odd points, with safe
cofactor window $B_i$. Each window then has at least nine odd points.
Choose a fine bulk atom $O$. The two triangles

$$
                (A_i,B_i,O,A_i),\qquad
                (\tau A_i,\tau B_i,\tau O,\tau A_i)
$$

define a binary symmetric edge functional $z_i$. Each vertex has even
degree, there are no loops or edges joining half-turn partners, and
the paired edge matrix commutes with the half-turn permutation.
These facts make $z_i$ annihilate margins and the complete identity and
half-turn menus. The two copies cancel on $W\otimes W$; even degrees
cancel the mixed $W,F$ terms, while symmetry cancels $F\otimes F$.
All vertices are nonsmall, so small-atom stars are also annihilated.

The used edges survive the actual refined range-zero tests. The low
source/window product interval straddles $N$. The high-copy edge has
product span greater than $K$. Either bulk atom has physical span at
least $Q-d-3$, so every bulk/query edge has product span at least
$L(Q-d-3)>K$. An interval of that length contains a representative
of $N$ modulo $K$, whatever outside selector was used.

The original child-query signature of $z_i$ is the $i$-th unit vector.
Hence $z_1+z_2$ annihilates the parent count-one premise while detecting
either child. The complete relation space on the two original
obligations is exactly $\{00,11\}$, with values $0,1$. Both possible
child labels survive every outside patch, leaving the full parent
candidate mass. A median split has the required masses once the parent
contains at least twenty odd points.

This conclusion concerns the stated local premise and baseline.
Previously acquired relations that distinguish the children, or
refinements of the low query cells, require a different analysis.

PairedTriangleKernelReadout.lean constructs the actual linear functional,
proves its cancellation on the full named algebraic row span, and
derives a rectangle's signature from its vertex memberships. The
interval rigidity, two-sheet graph classification, arithmetic edge
geometry and complete local-query conclusion above remain ordinary
proofs.


## 200. What separate safe subdivision can prove about cost

Let $N\ge15$ be odd and nonsquare, and put $S=\lfloor\sqrt N\rfloor$.
Partition a source interval in $[2,S]$ into disjoint integer intervals
$[l_i,r_i]$, retaining their odd masks $A_i$ and safe odd windows

$$
 B_i=[\lceil N/r_i\rceil,\lfloor N/l_i\rfloor]\cap\{\text{odd integers}\}.
$$

Write $m_i=|A_i|$ and $M_0=\sum_i m_i$. For $m_i\ge2$, let $a_i,b_i$
be the odd source extrema. The reciprocal interval has length
$N(b_i-a_i)/(a_ib_i)>2(m_i-1)$, so $|B_i|\ge m_i-1$. If $c_i,d_i$
are its odd extrema, then $c_i>S$ and the product span satisfies

$$
                 W_i=b_id_i-a_ic_i>2S(m_i-1).
$$

Suppose each retained dyadic modulus $R_i=2^{w_i}$, with $w_i\ge1$,
exceeds $W_i$, as
after the product-span reduction, or still exceeds $N$. The existing
independent chart bound uses

$$
              L_i=\min\{2^{\lceil w_i/2\rceil-1},m_i,|B_i|\}.
$$

Since $m_i-1\le S/2$, either modulus condition makes the integer chart
cap greater than $m_i-1$, hence at least $m_i$. Thus $L_i\ge m_i-1$.
A singleton with empty window is assigned $L_i=0$ and still contributes
one acquired source piece. Omitting empty source masks gives

$$
                         \sum_i(1+L_i)\ge M_0.
$$

This holds for every set of cuts, including randomly chosen cuts.
Consequently this particular sum of independent upper-bound surrogates
cannot prove polynomial expected work when $M_0$ is exponential in the
input width. The inequality is not a lower bound on actual execution.
Shared cancellations, certificates that eliminate whole families and a
smaller leaf evaluation bound remain possible.

If every nonsingleton also has $W_i<R_i\le R$, then
$m_i<1+R/(2S)$. The number of nonempty source pieces is therefore at
least $M_0/(1+R/(2S))$. In a broad top class with $M_0$ of order $S$,
successive modulus reductions force a corresponding increase in pieces
until singleton scale. A successful shared contraction must account for
that increase rather than charging each leaf by the old chart envelope.


## 201. A rank bound at the interleaved carry cut

The anchored $t$-row tensor has retained indicator

$$
             \mathcal A(a,C)=[\exists b<2^t:2^tC+v=ab],
$$

where $v$ is the odd public low word, $a$ is odd and leading-one of
width $m$, and $0\le C<a$. The selector and its guarded trajectory
are unique. Suppose $m\ge2t+1$, and put $q=2^t$, $j=m-t-1$, and
$z=2^j$. For odd $b<q$, set

$$
        a_0(b)=vb^{-1}\bmod q,\qquad d_b=(a_0(b)b-v)/q.
$$

Then $0<a_0(b)<q$ and $0\le d_b<b<q\le z$. At the cut after the
lowest $j$ bits of both retained words, take rows
$(a\bmod z,C\bmod z)=(a_0(b),d_b)$ and columns
$(\lfloor a/z\rfloor,\lfloor C/z\rfloor)=(q,b')$.
Every crossed assignment is the actual pair

$$
                        a=qz+a_0(b),\qquad C=zb'+d_b.
$$

Its leading bit and guard are valid even off the diagonal:
$C<z(b'+1)\le zq<a$. A hidden selector satisfying the anchored
equation must equal $b$, by reduction modulo $q$. The remaining equality
then forces $b'=b$, since $qd_b+v=a_0(b)b$ and $qz>0$.

Thus the actual interleaved flattening contains an identity submatrix
of size $q/2=2^{t-1}$. Its rank over every field, and the bond dimension
of any exact horizontal tensor chain at this cut, are at least that
large. The earlier $3^t$ count refers only to row carry-state tuples:
intermediate word links also cross the horizontal separator. It is not
an upper bound on the complete separator.

AnchoredCarryBitCut.lean checks selector recovery, the crossed endpoint
equivalence, every guard and the actual quotient/remainder coordinates.
The identity-minor and rank argument are ordinary. A full factor
contraction may use suffix constraints before reaching this boundary,
or avoid this horizontal cut altogether; neither possibility is excluded.


## 202. Nilpotent power tests and their separating degree

Let $N=pq$ for distinct odd primes $p<q$. In characteristic $p$,

$$
                (1+T)^N-1=(1+T^p)^q-1=qT^p+\cdots,
$$

whereas in characteristic $q$ its first nonzero term is $pT^q$.
For $1\le k<p$, both primes divide $\binom Nk$. Directly, the
identity $N\binom{N-1}{k-1}=k\binom Nk$ and prime cancellation
give each divisibility. Therefore the entire degree-below-$d$ jet
vanishes modulo $N$ whenever $d\le p$.

The same argument applies at every point of a nilpotent extension.
In any commutative semiring where $N=0$, if $z^d=0$ and $d\le p$,
the actual binomial expansion gives

$$
                              (x+z)^N=x^N.
$$

Every positive index below $d$ has zero coefficient, and every higher
index has a zero power of $z$. SemiprimeBinomialThreshold.lean checks
the coefficient divisibilities, the whole finite jet and this
perturbation identity, without a field assumption.

Multiplication by a polynomial of order $r$ on
$\mathbb F_\ell[T]/(T^d)$ has rank $\max(d-r,0)$: its unit factor
is invertible and its remaining factor is a shift by $r$. Applied here,
the two ranks are $\max(d-p,0)$ and $\max(d-q,0)$, so they first
differ when $d>p$. The complete residue product
$\prod_{x=0}^{N-1}(1+xT)-1$ similarly has first degrees $p-1$ and
$q-1$, since its reduction modulo $p$ is $(1-T^{p-1})^q-1$.
These exact rank and residue-product statements remain ordinary.

An exponential separating degree is not an execution-time lower bound.
The binomial power already has an $O(\log N)$-gate squaring circuit.
A compressed readout of its first nonzero coefficient index would return
$p$ itself. The next question is whether a needed scalar contraction can
be acquired without constructing the full coefficient tensor. Cyclic
quotients, where high degrees wrap, are outside the nilpotent argument.


## 203. Contracting a binomial prefix to one boundary

For $N=pq$ with distinct odd primes $p<q$, define

$$
              A_N(B)=\sum_{k=1}^{B}(-1)^{k-1}\binom Nk\pmod N.
$$

Pascal's identity cancels every interior term and leaves

$$
                   A_N(B)=1-(-1)^B\binom{N-1}{B}\pmod N.
$$

This is an actual scalar contraction of the prefix. It requires one
boundary coefficient, rather than its full coefficient list.

For $0<k<\min(2p,q)$ and $k\ne p$, neither prime divides $k$;
prime cancellation in $k\binom Nk=N\binom{N-1}{k-1}$ gives
$\binom Nk=0\pmod N$. At $k=p$,

$$
                 \binom Np=q\binom{N-1}{p-1}=q\pmod N.
$$

For the last congruence, Pascal recurrence and the vanishing of the
positive coefficients below $p$ give
$\binom{N-1}{k}=(-1)^k\pmod p$ for $k<p$. The exponent $p-1$
is even. Thus the second factor is one modulo $p$, and multiplying by
$q$ gives the claimed residue modulo $pq$.

Consequently, whenever $p\le B<\min(2p,q)$, the entire prefix tensor
is exactly $q\delta_p$. Its alternating contraction is $q$ because
$p$ is odd. SemiprimeThinBinomialBand.lean derives this actual delta
identity and its arbitrary weighted finite contraction. Its tensor bond
is one, but the support position and scalar are not supplied to the
algorithm.

Compute the public integer $S=\lfloor\sqrt N\rfloor$. The list
$B_j=\min(2^j,S)$, stopped when the power first reaches $S$, has
$O(n)$ entries. The first power reaching $p$ is less than $2p$;
clipping it to $S$, where $p\le S<q$, therefore gives a cutoff in
the separating band. Evaluating the boundary coefficients at these
public cutoffs and taking $\gcd(A_N(B_j),N)$ must produce a proper
factor. Every cutoff is below $q$, so an exact nonzero scalar always
has gcd $q$ with $N$. Scalar zero need not be monotone beyond the
thin band; the argument uses the list, not binary search on that scalar.

The full coefficient tensor has a different size. At the binary cut
$k=r+2^s h$, its rank modulo $q$ is exactly

$$
                      \min\{p,2^s,\lfloor N/2^s\rfloor+1\}.
$$

Its support modulo $q$ is $k=qj$, $1\le j\le p$, with nonzero
weights $\binom pj$. If $2^s<q$, the columns are distinct and the
occupied rows number $\min(p,2^s)$. If $2^s>q$, the rows are distinct
and the occupied columns run from zero to $\lfloor N/2^s\rfloor$.
These disjoint supports prove the rank formula. The public cut nearest
below $\sqrt N$ has rank greater than $p/2$. This bounds a full tensor
representation at that cut; it does not bound the scalar contraction
of the rank-one separating prefix.

The remaining acquisition target is

$$
 C_N(B)=e_B^{\mathsf T}(I+J_B)^{N-1}e_0\pmod N,
 \qquad J_Be_i=e_{i+1},\quad J_Be_B=0.
$$

The explicit shift has dimension $B+1$. Its short power circuit does
not supply a small contracted state space. To state the sharing task
directly, put $F_e(k)=\binom ek\pmod N$, zero outside its coefficient
range. The exact updates are

$$
 F_{2e}(k)=\sum_{i+j=k}F_e(i)F_e(j),\qquad
 F_{2e+1}(k)=F_{2e}(k)+F_{2e}(k-1).
$$

The addition constraint has a two-state carry tensor when the bits of
$i$ and $j$ are processed together. Its attached coefficient queries
still have different linked indices. Sharing their exponent descriptor
does not identify those indices or evaluate their joint contraction.
Vandermonde names the answer as $F_{2e}(k)$ but leaves that same
coefficient to be acquired.

In particular, division by
$B!$ modulo $N$ fails in the separating band, and the earlier
characteristic-two cancellation identities do not apply in
$\mathbb Z/N\mathbb Z$. A polynomial bound for this boundary
acquisition, including shared state and failed attempts, would complete
the reduction.


## 204. A public cutoff law with constant success

The boundary contraction also admits a single-query randomized
reduction. Keep $N=pq$, with distinct odd primes $p<q$, and
$S=\lfloor\sqrt N\rfloor$. For $0\le B\le S$, every term in
$A_N(B)$ is divisible by $q$. A cutoff therefore returns a proper gcd
exactly when $A_N(B)$ is nonzero modulo $p$.

Write $B=pj+r$, where $0\le r<p$. In characteristic $p$,

$$
 (1+T)^{pq-1}=(1+T^p)^{q-1}(1+T)^{p-1}.
$$

Since $\binom{p-1}{r}=(-1)^r\pmod p$ and $p$ is odd,

$$
 A_N(B)=a_j\pmod p,\qquad
 a_j=1-v_j,\qquad v_j=(-1)^j\binom{q-1}{j}\pmod p.
$$

The binomial recurrence gives

$$
                 (j+1)v_{j+1}=(j+1-q)v_j\pmod p.
$$

If two consecutive $a_j$ vanished, both corresponding $v_j$ would
equal one, forcing $q=0\pmod p$. Thus zero blocks cannot be adjacent.
This argument divides by no index and remains valid when $p\mid j+1$.
The first two values are $a_0=0$ and $a_1=q\ne0$.

Call a cutoff good when its scalar has a proper gcd, and let $G$ be the
number of good cutoffs in $\{1,\ldots,S\}$. Every bad cutoff
$B\ge p$ maps injectively to the good cutoff $B-p$. The image is
positive: the block with index one is good, so a bad cutoff cannot lie
there. The first $p-1$ positive cutoffs are bad. Consequently

$$
                          S\le p-1+2G.
$$

If $S\ge2p$, the entire good block $[p,2p-1]$ is present, so
$G\ge p$ and $S\le3G-1$. At least one third of the public prefix
is then good. If $S<2p$, its endpoint lies in the separating band,
and $A_N(S)=q\pmod N$.

Choose $B=S$ with probability $1/4$ and otherwise choose uniformly
from $\{1,\ldots,S\}$. The endpoint branch succeeds in the short
case; the uniform branch succeeds with probability at least
$(3/4)(1/3)$ in the other case. An exact scalar therefore gives a
verified proper factor with probability at least $1/4$ for every fixed
$N$. Exact uniform sampling uses rejection from an enclosing binary
interval, with fewer than two draws on average. Its bit work, as well
as the square root, gcd and verification, is polynomial in $n$.

Let $T_N(B)$ denote the conditional mean work of an exact scalar
evaluation, including its preparation and internal retries. If a fresh
whole trial has mean work $\mu_N$, then

$$
 \mu_N\le\mathrm{poly}(n)
       +\frac14T_N(S)
       +\frac{3}{4S}\sum_{B=1}^{S}T_N(B),
 \qquad
 \mathbb E[\text{total factoring work}]\le4\mu_N.
$$

To justify the last inequality, the cost of each fresh trial is
independent of earlier trials' outcomes. Its own cost and success may
be correlated. Summing the nonnegative costs over the events that their
trials are reached gives $\mu_N\sum_{i\ge0}(1-s_N)^i=\mu_N/s_N$,
where $s_N\ge1/4$. Rare expensive cutoffs are permitted in this mean;
the endpoint's quarter mass must still be paid. An evaluator that can
abort or return an incorrect scalar needs a separate joint bound on
its actual useful-output probability and work.

There is another sufficient cost condition. Interleave the $O(n)$
dyadic-cutoff jobs of the preceding section fairly, charging resumable
bit operations, scheduling and state access. One fixed guaranteed-band
job with mean completion cost $\mathbb E T$ then gives total mean
work $O(n\mathbb E T+\mathrm{poly}(n))$, even if other jobs never
finish. Each job may submit only a bounded canonical residue, with
output validation inside its charged slices, before a proper-gcd
check. This pathwise scheduling bound needs no independence between
job costs. It suffices to make a uniform scalar procedure fast on the
separating band; the scheduler need not know which listed cutoff lies
in that band.

BinomialBlockCutoffDensity.lean checks the actual block recurrence,
initial values, absence of adjacent zeros, shifted-cutoff injection
and finite density bounds. The Frobenius identification, public mixture,
gcd conclusion and expected-work reductions above are ordinary proofs.
The remaining theorem is a polynomial acquisition bound for the scalar:
either the displayed mixture mean, or one guaranteed-band job in the
fair schedule.


## 205. Acquiring a factor or the coefficient from shared factorial blocks

Let $N=pq$ with distinct odd primes $p<q$, and let
$0\le B\le S=\lfloor\sqrt N\rfloor$. An evaluator may finish by
returning a proper factor. This permits a simpler acquisition than
computing the coefficient on every branch. Acquire $D=B!\pmod N$.
Since $B<q$,

$$
 \gcd(D,N)=\begin{cases}1,&B<p,\\p,&p\le B.\end{cases}
$$

In the first case all denominators in the binomial product are units,
and each $(N-j)/j$ is $-1$ modulo $N$. Hence
$C_N(B)=(-1)^B$. In the second case the gcd itself finishes the
factorization. BinomialFactorialReadout.lean checks the actual factorial
gcd, the unit-branch coefficient and the tagged factor-or-value readout,
given an acquired correct residue $D$.

Allowing a verified factor output preserves the earlier cutoff success
bound. At every good cutoff, either that output or an exact scalar
completes the trial. The mean cost may therefore charge the work until
the first of those valid outputs, including all failed internal attempts.

There is a classical shared acquisition for that residue. For $B>0$,
put $m=\lceil\sqrt B\rceil$ and $B=mb+t$, where $0\le t<m$.
Form and evaluate

$$
 Q_m(X)=\prod_{i=1}^{m}(X+i),\qquad
 D=\left(\prod_{j=0}^{b-1}Q_m(jm)\right)
       \prod_{i=1}^{t}(mb+i)\pmod N.
$$

One product tree builds $Q_m$ and one monic remainder tree evaluates
all full blocks. Reversal of a monic divisor gives constant coefficient
one, so Newton series inversion uses no nonunit division. No inverse
of a difference between evaluation points is required. This is the
factorial blocking described by
[Bostan, Gaudry and Schost, pp. 1779–1780](https://specfun.inria.fr/bostan/publications/BoGaSc07.pdf).

If $\mathcal M_N(m)$ charges degree-$O(m)$ polynomial multiplication
modulo $N$, and $\mu(n),g(n)$ charge scalar multiplication and gcd,
the bit work is

$$
 O\bigl(\mathcal M_N(m)\log(m+1)+m\mu(n)+g(n)+\mathrm{poly}(n)\bigr).
$$

A stored product/remainder tree uses
$O(mn\log(m+1)+\mathrm{poly}(n))$ bits. Integer packing with
quasi-linear multiplication gives
$\widetilde O((\sqrt B+1)n+\mathrm{poly}(n))$ work. Increasing the
clipped dyadic cutoffs stops before $2p$, and their block sizes form a
geometric sum, giving
$\widetilde O(\sqrt p\,n+\mathrm{poly}(n))$ overall. These are
ordinary acquisition bounds for this classical implementation, not an
improvement on the stronger general bounds discussed earlier.

The next compression must reduce the acquired data. A block length
$d$ retains a degree-$d$ array and $\lfloor B/d\rfloor$ values;
their size is at least $2\sqrt B-1$. This is specific to that explicit
interface. The full-block product is also the structured resultant
$\mathrm{Res}(\prod_{j=0}^{b-1}(X-jm),Q_m)$, in that order, but a
short name for that scalar does not yet provide a smaller acquisition
algorithm.


## 206. A first-order contraction with one singular denominator

Suppose $p\le B<\min(2p,q)$. Rational congruences in this section
use reduced denominators coprime to $N$. Each $N/j$ for
$1\le j\le B$ belongs to this domain: the exceptional index is
$j=p$, where $N/j=q$; all other denominators are units.

Every product of two or more distinct quantities $N/j$ is zero
modulo $N$. If a denominator is $p$, it appears only once, leaving
at least one factor $N$ after cancellation. If none is $p$, all
denominators are units. Therefore, with
$H_B=\sum_{j=1}^{B}1/j$,

$$
 \prod_{j=1}^{B}(1-N/j)=1-NH_B\pmod N,
 \qquad A_N(B)=NH_B=q\pmod N.
$$

This removes all higher multilinear terms exactly. It does not justify
termwise truncation of the logarithmic power sums: the exceptional
term in $N^r\sum_jj^{-r}$ is $q^r$, nonzero modulo $p$ at every
order. The product truncates because its denominators are distinct.

If $H_B=a/d$ in lowest terms, then $\gcd(d,N)=p$. Indeed write
$H_B=1/p+u/v$, with $v$ coprime to $N$. The numerator $v+pu$ is
nonzero modulo $p$, so one factor $p$ remains in the denominator,
and no factor $q$ can occur. Either the reduced denominator or the
residue of $NH_B$ would expose a factor if acquired.

There is already a constant-size transfer for the unnormalized pair.
For $E^2=0$, the exact integer identity is

$$
 \prod_{j=1}^{B}(jI+E)=D I+S_1 E,
 \qquad D=B!,\quad S_1=D H_B.
$$

Its merge rule is
$(D_1,S_1)(D_2,S_2)=(D_1D_2,D_1S_2+S_1D_2)$.
The local state has two coordinates, but acquiring the product over
all varying $j$ still needs work. The shared block method applies
over this dual-number ring at constant overhead. Dividing $NS_1$ by
$D$ modulo $N$ is unavailable once $D$ is a nonunit; its gcd already
provides the factor if $D$ has been acquired.

The remaining primitive is a compressed reciprocal-weight contraction.
Polynomial interpolation alone cannot supply low degree: a rational
polynomial agreeing with $1/j$ at $1,\ldots,B$ has degree at least
$B-1$, since otherwise $XR(X)-1$ would have too many roots. This
restricts that interpolation route, not every rational representation.


## 207. Exact coefficient halving and the unit-stride invariant

For $0\le B<N$, put $d=B+1$ and $K=N-1-B$. The binomial series gives
$C_N(B)=[y^K](1-y)^{-d}$. Let $\Lambda_b$ select coefficients with
indices $2j+b$. An actual rational-state update is

$$
 \Lambda_b\left(\frac{P(y)}{(1-y)^d}\right)
   =\frac{\Lambda_b(P(y)(1+y)^d)}{(1-y)^d}.
$$

The identity follows by changing the denominator to $(1-y^2)^d$.
Beginning with $P_0=1$, consume successive low bits of $K$. The
numerator degree stays at most $B$, and the final answer is the
constant coefficient of the last numerator. Dense schoolbook updates
cost $O((B+1)^2\log(N+1))$ ring operations, including construction
of the fixed multiplier. This is an exact algorithm polynomial in
the numerical cutoff.

For a polynomial $A$,
$2(\Lambda_bA)(1)=A(1)+(-1)^bA(-1)$. Applied to
$A=P(1+y)^d$, this gives

$$
                    P_{r+1}(1)=2^B P_r(1),\qquad
                    P_r(1)=2^{rB}.
$$

Since $N$ is odd, this is a unit. BinomialCartierNumerator.lean
checks the actual finite parity section, its update, iteration and
absence of a factor $1-y$ in the numerator. The formal-series
interpretation and cost bound here are ordinary. In each prime
component the pole order remains exactly $B+1$; this does not
lower-bound other representations or scalar evaluation methods.

More generally, for integers $M\ge1$ and $a\ge0$, the sequence
$f(j)=\binom{Mj+a+B}{B}$ has generating function
$P(y)/(1-y)^{B+1}$ with $\deg P\le B$ and $P(1)=M^B$.
Expand $f$ in the Newton basis $\binom jr$; evaluation of the
numerator at one leaves $\Delta^B f(0)=M^B$. This is an integer
identity before reduction and uses no factorial inverse modulo $N$.
Every unit stride therefore preserves the pole order. A singular
stride can behave differently, including the public choice $M=N$,
whose gcd with $N$ supplies no proper factor.


## 208. The public singular stride collapses to an affine sequence

Return to $p\le B<\min(2p,q)$ and put $\sigma=(-1)^B$.
For every positive integer $t$, the same distinct-denominator argument
as in Section 206 gives

$$
 \boxed{\quad \sigma\binom{Nt-1}{B}=1-tq\pmod N.\quad}
$$

All higher products remain zero after multiplication by powers of $t$.
Thus the $N$-way section, at the public offset $a=N-1-B$, of the
series $(1-y)^{-(B+1)}$ is exactly

$$
 \sum_{j\ge0}\binom{N(j+1)-1}{B}y^j
       =\sigma\frac{(1-q)-y}{(1-y)^2}\pmod N.
$$

This is a genuine degree collapse. Modulo $p$ the numerator at one is
$-\sigma q\ne0$, so the remaining pole order is two. Modulo $q$
the numerator cancels one factor $1-y$, leaving order one. The common
two-state update has the public recurrence

$$
                        s_{j+2}-2s_{j+1}+s_j=0.
$$

SemiprimeSingularStride.lean proves the actual binomial affine identity
and its recurrence by prime cancellation and a finite alternating
binomial sum. The generating-function and module descriptions here are
ordinary consequences.

For a precise account of the retained information, let $E$ shift the
sequence and let $R=\mathbb Z/N\mathbb Z$. If
$u(E)$ annihilates it, put $a=u(1)$ and $b=u'(1)$. Since
$(E-1)^2s=0$, its action is
$a s+b\Delta s$. The coefficient of $j$ forces $aq=0$;
the constant term then gives $a=qb$. The ideals $pR$ and $qR$
intersect in zero, so $a=0$ and $b\in pR$. Conversely those conditions
annihilate the sequence. Its exact annihilator is therefore

$$
             \bigl((E-1)^2,\ p(E-1)\bigr),
 \qquad R[E]s\simeq R\oplus R/(pR)
$$

as an $R$-module. The smaller representation has retained one
factor-dependent parameter. Acquiring $s_0$ or the first difference
would give $q$ by the already proved readout. The public second-order
recurrence alone leaves that parameter undetermined. Even adjoining
the known formal value $\sigma\binom{-1}{B}=1$ does not determine
the slope: every sequence $1-tc$ has that value and zero second
difference. A polynomial initialization or direct readout of this
singular section remains the target; the degree collapse supplies
the desired small state but does not yet acquire it.

A procedure fast and correct only on this band fits the fair public
dyadic schedule of Section 204. Its implementation must act on the
public inputs $N,B$ and acquire the slope or a proper factor; the
proof's use of $p,q$ does not provide those values as inputs.


## 209. Normalized trace and the variable in which compression occurs

Keep the thin-band promise and put $d=B+1$ and $\sigma=(-1)^B$.
There is a finite-free trace realization of the selected sequence.
Over $\mathbb Z[[x]]$, use the rank-$N$ algebra

$$
                    \mathcal A=\mathbb Z[[x]][z]/(z^N-x).
$$

In the power basis, multiplication by $z$ is a shift with wrap factor
$x$. Its power has trace $Nx^{m/N}$ if $N\mid m$, and zero otherwise.
The element $1-z$ has inverse
$(1+z+\cdots+z^{N-1})/(1-x)$. For $w=z/(1-z)$, expansion gives

$$
 \mathrm{Tr}(w^d)
   =N\sum_{t\ge1}\binom{Nt-1}{B}x^t.
$$

Only finitely many terms contribute to each coefficient of $x$.
This proves the filter without adjoining roots of unity or inverting
$N$ in a residue ring.

Ordinary trace modulo $N$ loses this information: it is zero. For
$r=\sum_{i=0}^{N-1}r_i z^i$, retaining the integral functional
$\lambda(r)=r_0$ instead gives $\mathrm{Tr}(r)=N\lambda(r)$ and
allows direct reduction of $\lambda$ modulo $N$. Alternatively,
an acquired integral trace modulo $N^2$ can be divided by $N$ as an
integer to recover its normalized residue. For nonnegative $a$,

$$
                \frac{(Na)\bmod N^2}{N}=a\bmod N.
$$

CyclicTraceNormalization.lean checks the diagonal sum of the actual
cyclic coefficient matrix, its vanishing modulo $N$, the impossibility
of recovering arbitrary $r_0$ from that reduced trace alone, and the
displayed residue division. The quotient-algebra power identity above
is an ordinary argument.

The trace functions have denominators that are powers of $1-x$, so
they may be specialized at $x=2$ after clearing those denominators.
In $\mathcal A_2=\mathbb Z[z]/(z^N-2)$,

$$
 w=-2-z-\cdots-z^{N-1},\qquad
 h=\lambda(w^{B+1})=-2\sigma(1+q)\pmod N.
$$

Thus $\gcd(h+2\sigma,N)=q$. The algebra, element and requested
functional all have public descriptions. Acquiring $h$ still requires
work; the normalization identity does not supply it.

The entire sequence of power indices has a different size from the
fixed-index section in the variable $x$. If $W$ is multiplication
by $w$, its norm satisfies

$$
 \det(I-uW)=\frac{1-x(1+u)^N}{1-x}.
$$

Taking its logarithmic derivative over the integral series ring and
cancelling the integer factor $N$ gives the normalized traces. At a
specialization $x=c$, including $h_0=1$, their generating function is

$$
 H_c(u)=\sum_{k\ge0}\lambda(w^k)u^k
       =\frac{1-c(1+u)^{N-1}}{1-c(1+u)^N}.
$$

Assume $c$ and $1-c$ are units in $R=\mathbb Z/N\mathbb Z$.
Put $y=1+u$, $m=N-1$, $S_m=\sum_{i=0}^{m-1}y^i$,
$A=1-cy^m$ and $D=1-cy^{m+1}$. The geometric-sum identity gives

$$
                 (1+cyS_m)A-cS_mD=1-c.
$$

This explicit Bezout certificate makes $A,D$ coprime over $R[u]$.
The denominator has degree $N$ and unit leading coefficient $-c$.
If a normalized constant-coefficient recurrence has polynomial $Q$
and holds for the whole power sequence, even after a finite initial
segment, then $QH_c=P$ for a polynomial $P$. Thus $QA=PD$, and
the certificate implies $D\mid Q$. A nonzero multiple of $D$ has
degree at least $N$, so the exact recurrence order is $N$.
Conversely $DH_c=A$ supplies that order. The geometric-sum
certificates are Lean-checked; the polynomial and recurrence
consequences here are ordinary.

In particular, a single fixed linear realization of all power indices
on free $R$-coordinates needs at least $N$ coordinates, by
Cayley–Hamilton. Reseeding $c$ among values for which $c$ and $1-c$
are units does not lower this order. This does not bound the cost of
one requested coefficient or a method confined to the thin-band window.
On that window the earlier formula already has an alternating sequence
with one unknown amplitude. Nor does the order-$N$ statement contradict
the degree-two denominator in the different variable $x$.

A direct quotient implementation stores $N$ coefficients and uses
binary powering modulo $z^N-2$. With paid polynomial multiplication
cost $\mathcal M_N(N)$, its work is
$O(\mathcal M_N(N)\log(B+2)+N\,\mathrm{poly}(n))$.
This is worse than the factorial-block baseline. The remaining
possibility is a direct contraction for the requested index or window;
constructing a small fixed linear recurrence for all powers cannot
provide that improvement in this model.


## 210. One retained unit evaluation suffices

Keep the promise $p\le B<\min(2p,q)$ and write

$$
 F(T)=(1+T)^N-1,\qquad
 L_{B,a}(F)=\sum_{k=0}^{B}[T^k]F(T)\,a^k.
$$

The thin-band identity gives $L_{B,a}(F)=qa^p$ modulo $N$.
For every unit $a$, its integer representative therefore has gcd
exactly $q$ with $N$. In particular,

$$
                    L_{B,-1}(F)=-q,\qquad F(-1)=-1.
$$

SparseJetEvaluation.lean checks these actual finite-sum and gcd
identities. Thus an acquired retained evaluation at one public unit
is sufficient; finding the exceptional exponent is unnecessary.
The required contraction can remain scalar throughout.

The cutoff is part of that contraction. A scalar substitution that
descends through $R[T]/(T^{B+1})$, for $R=\mathbb Z/N\mathbb Z$,
would require $a^{B+1}=0$. Distinctness of the primes then forces
$a=0$, as also checked in Lean. The unit evaluation of the retained
representative is instead a linear functional. It must be transported
through multiplication with its linked coefficient indices intact.

The construction target is consequently a public procedure acquiring
$L_{B,-1}(F)$ or a verified proper divisor, with polynomial mean
completion cost on the thin-band promise. Section 204's fair public
cutoff pool then gives the unconditional factoring conclusion once
that cost theorem is proved. This is an outstanding proof obligation,
not a standing assumption allowed in the final theorem. Small local
carry tensors specify the contraction; their complete acquisition and
elimination cost is the remaining arithmetic question.


## 211. A factor-producing child in the halving identity

Write $N=2e+1$ and define

$$
 K_e^{rs}(b)=\sum_{u+v=b}\binom e{2u+r}\binom e{2v+s},
 \qquad r,s\in\{0,1\},
$$

with value zero for $b<0$. Splitting an unsigned square into parity
sectors and using $(1+T)^e(1-T)^e=(1-T^2)^e$ gives

$$
 \binom{N-1}{2b}=(-1)^b\binom eb+2K_e^{11}(b-1),
 \qquad
 \binom{N-1}{2b+1}=2K_e^{01}(b).
$$

These identities retain the two child indices separately. Their
signed part contracts exactly, while the other term is a genuine
restricted boundary query.

For factoring, an even thin-band cutoff permits an earlier exit.
Suppose $p\le2b<\min(2p,q)$. Then

$$
 \boxed{\qquad \gcd\left(\binom{(N-1)/2}{b},N\right)=p.\qquad}
$$

Indeed $b<p$, so $b!$ is a unit modulo $N$. Also
$e\bmod p=(p-1)/2$ and $e\bmod q=(q-1)/2$.
In the numerator $\prod_{j=0}^{b-1}(e-j)$, exactly one factor
vanishes modulo $p$, since $b\ge(p+1)/2$. None vanishes modulo
$q$, since $b\le(q-1)/2$. The numerator, and hence the binomial
coefficient, has gcd exactly $p$ with $N$. Acquiring this child
therefore removes the need to acquire the residual $K_e^{11}$.

The promise has a public even cutoff pool. Let $S=\lfloor\sqrt N\rfloor$
and let $S_{\rm ev}$ be the least even integer at least $S$.
Since $q$ is odd, $S_{\rm ev}\le q-1$. The list
$\min(2^j,S_{\rm ev})$, beginning at $j=1$ and stopping at
$S_{\rm ev}$, contains a cutoff in the required band: clip the
first power of two at least $p$. Its size is $O(n)$, so the same
paid fair schedule applies.

This changes the readout but does not yet improve its asymptotic
acquisition cost. In fact

$$
 2^b\prod_{j=0}^{b-1}(e-j)
       =(-1)^b\prod_{j=0}^{b-1}(2j+1)\pmod N.
$$

Thus the numerator is an odd factorial product up to a unit, and
its gcd equals that of $(2b)!$ on this band. The classical block
method still costs $\widetilde O(\sqrt b\,n+\mathrm{poly}(n))$.
HalfExponentBinomialReadout.lean now checks the numerator product
identity, its proper gcd, the unit factorial and the binomial readout,
including reduction of an acquired numerator modulo $N$. The signed
cancellation and public even-cutoff argument remain ordinary. This
factor exit does not provide a polynomial-cost recursive update.


## 212. Shared acquisition of an entire progression-prefix family

For fixed $r,D\in R=\mathbb Z/N\mathbb Z$, define

$$
                    P_{r,D}(k)=\prod_{j=0}^{k-1}(r+Dj).
$$

Given $v$ declared cutoffs $0\le k_i\le L$, all their exact residues
can be acquired together in $\widetilde O(\sqrt L+v)$ ring operations
with fast monic polynomial arithmetic. For $L\le N$, a conservative
bit bound is $\widetilde O((\sqrt L+v)n^2)$. This includes construction
and all unequal tails; it does not charge $v$ separate square-root
computations. The progression and the cutoffs are public inputs.

Choose a positive block width $\ell$ and put
$G(X)=\prod_{j<\ell}(X+Dj)$. A product tree acquires $G$, and a
monic remainder tree evaluates it at $x_t=r+D\ell t$ for every full
block through $L$. Multiplying the block values successively gives
all full-block prefixes. For $k_i=q_i\ell+s_i$, the exact identity is

$$
 P_{r,D}(k_i)
       =\left(\prod_{t<q_i}G(x_t)\right)
          \prod_{j<s_i}(x_{q_i}+Dj).
$$

The variable tails also share a tree. Each node $[a,b)$ stores
$G_{[a,b)}(X)=\prod_{a\le j<b}(X+Dj)$. Decompose $[0,s_i)$
into its canonical nodes and assign the point $x_{q_i}$ to each.
At a fixed depth, the total node degree is at most $\ell$ and at
most $v$ points are assigned: one query selects at most one node
at that depth. Batch monic evaluation therefore costs
$\widetilde O(\ell+v)$ per depth. The logarithmic tree depth,
full-block work and output products give total

$$
 \widetilde O(\ell+L/\ell+v)
$$

ring operations and $\widetilde O((\ell+L/\ell+v)n)$ retained bits.
For $L\ge1$, choose $\ell=\lceil\sqrt L\rceil$; when $L=0$ all
answers are one. All polynomial divisors are monic. Neither $D$
nor any progression factor is inverted, so nonunits and zero
prefixes are handled exactly.

ProgressionPrefixBlocks.lean checks the finite-product split,
full-block product, quotient/remainder tail and overlap identities,
as well as zero propagation. The interval-tree cover, monic
evaluation algorithm and cost proof above are ordinary. Taking
$r=1,D=2$ supplies the shared odd-prefix family used in Section 211.
A proper gcd of an acquired output is a verified factor.

This is a total-work improvement for a declared family. It does not
make a single large prefix polynomial in $\log L$, or acquire
different progressions and later enlarged query families for free.
The remaining target is the aggregate product across residue
branches without constructing their whole coefficient or value
tables. The current shared compiler retains the classical
square-root scale for that acquisition.


## 213. The aggregate reduction preserves its shifted tail

The aggregate-product target must include the short incomplete row.
For a unit progression step $D$, write $L=dm+t$, with $0\le t<d$
and $d$ a unit. Put

$$
 U=Dd,\qquad Q_m(X)=\prod_{j<m}(X+j),\qquad
 A_{r,D,d}(X)=\prod_{s<d}\bigl(X-(r+Ds)U^{-1}\bigr).
$$

There is an exact update over $R$:

$$
 P_{r,D}(L)=
 U^{md}\,\mathrm{Res}(A_{r,D,d},Q_m)\,
 P_{r+Ddm,D}(t).
$$

To prove it, partition the first $dm$ indices as $s+dj$.
Each factor is $U((r+Ds)U^{-1}+j)$. For the monic split polynomial
$A_{r,D,d}$, the resultant in the displayed order is the product
of $Q_m$ at those roots. This identity uses no inverse of a difference
between roots and holds even when roots coincide modulo a factor of $N$.
The remaining original indices give exactly the shifted tail.

ProgressionPrefixBlocks.lean checks this actual residue-class
partition and its shifted tail over any commutative semiring.
The unit normalization and resultant interpretation here are ordinary.

For $L\ge4$, take the largest power of two $d\le\sqrt L$.
It is a unit modulo odd $N$ and leaves $t<\sqrt L$. Repeating on
the tail gives only one descendant per level and depth
$O(\log\log(L+4))$; lengths below four are direct products.
Starting points are updated rather than reset, and the step $D$
is preserved. Thus the reduction retains the original prefix family.

All these parameter updates, powers and unit inverses cost polynomial
work for $L<N$. What remains unacquired is the norm at each level.
If $W_j$ denotes its fully charged work on the actual reached query,
the total product work is bounded by

$$
             \sum_{j<h}W_j+h\,\mathrm{poly}(n),
       \qquad h=O(\log\log(L+4)).
$$

A proper factor returned during a norm query stops the computation.
Otherwise its exact value is required. Taking expectations needs no
independence between query costs, but it does require a proved bound
on their actual sum. Neither that polynomial bound nor a public
compressed norm acquisition is supplied by the resultant notation.
They remain the construction and complexity obligations for the
unconditional factoring theorem.


## 214. Two cofactor moments give a smaller factor-preserving query

The factor readout permits a different reduction from exact norm
evaluation. For a unit step $D$, write $a=rD^{-1}$, so
$P_{r,D}(L)=D^LQ_L(a)$ with $Q_L(a)=\prod_{j<L}(a+j)$.
Their gcds with $N$ agree. The public even-cutoff pool supplies an
initial state $(a,L)=(2^{-1},b)$ with $L<p$ and proper gcd $p$.
Call any state with $L<p$ and a proper gcd **separating**. This
property is used in the proof, not tested by the algorithm.

For $L\ge16$, choose the largest power of two $d\le\sqrt L$
and write $L=dm+t$, with $0\le t<d$. Put

$$
 \alpha_s=(a+s)d^{-1},\qquad v_s=Q_m(\alpha_s),\qquad
 C_s=\prod_{h\ne s}v_h,
 \qquad u=\sum_{s<d}C_s,\quad w=\sum_{s<d}\alpha_s C_s.
$$

These are two finite sums, with no division by a branch value.
On a separating state exactly one factor $a+i$ vanishes modulo
the dividing prime, and none vanishes modulo the other: the length
is shorter than either prime. If that factor lies in the rectangle
$0\le i<dm$, exactly one $v_{s_*}$ vanishes in the dividing
component. Consequently

$$
                 u=C_{s_*}\ne0,\qquad w=\alpha_{s_*}u
                 \quad\text{in that prime field}.
$$

All other cofactors contain the zero branch, while $C_{s_*}$ is a
product of nonzero elements. ProgressionCofactorChildren.lean checks
this selection from the actual finite products and sums.

A proper $\gcd(u,N)$ finishes the factorization. Otherwise, on a
separating rectangle, $u$ is a unit and $z=wu^{-1}$ is defined.
Generate the public states

$$
                  (a-dz,d),\qquad(z,m),\qquad(a+dm,t).
$$

Both of the first two products vanish in the dividing component.
Indeed $z=\alpha_{s_*}$, so $a-dz+s_*=0$, and
$Q_m(z)=v_{s_*}=0$. They cannot both vanish in the other component.
If they did, zero-factor witnesses $s<d$ and $j<m$ would give
$a-dz+s=0$ and $z+j=0$, hence $a+s+dj=0$ in the parent rectangle,
contrary to its nonzero product there. This actual index argument
and its nonzero-parent consequence are also checked in Lean.
At least one of these two children is therefore separating.

If the original vanishing factor lies in the tail instead, the
third child is separating regardless of the rectangle's result.
Retain that child before requesting the moments. If the acquired
$u=0$ modulo $N$, skip only the rectangle children; this cannot
occur on a separating rectangle. At $L<16$, directly gcd-test
the at most fifteen factors. Every accepted divisor is verified.

Every child length is less than $2\sqrt L$. For internal nodes,
$x(L)=\log_2L-2$ therefore satisfies $x(L')<x(L)/2$.
The depth is $O(\log\log(L+2))$, and the whole tree, including
unsuccessful siblings, has

$$
            O\bigl((\log(L+2))^{\log_2 3}\bigr)
$$

nodes. All offsets are reduced modulo $N$. Apart from moment
acquisition, each node takes polynomial bit work. The uniqueness,
CRT conclusion and tree bound in this argument are ordinary;
the finite selection and child-product identities are checked.

There is an exact update once branch values have been acquired.
For product $C$ and moments $U,W$, insertion of $(v,\alpha)$ sends

$$
             (C,U,W)\longmapsto(Cv,\ Uv+C,\ Wv+\alpha C).
$$

Disjoint branch sets merge by
$(C_1C_2,U_1C_2+C_1U_2,W_1C_2+C_1W_2)$.
The monic block construction acquires the values and moments in
$\widetilde O(m+d)$ ring operations. Its three coordinates do not
make the acquired subtree products free; a separating full product
already gives a factor. The new target is direct acquisition of the
pair or a proper factor with polynomial expected work.


## 215. Only separating rectangle calls need a fast completion theorem

The descent also permits a precise weaker acquisition target.
Suppose a public job, on every separating state whose vanishing
factor lies in the rectangle, returns the exact pair or a verified
proper factor with conditional mean charged work at most $T(n)$.
This is the theorem still to be proved. It includes initialization,
internal retries, random draws and outputs. The bounded-pass
construction needs no correctness or finite completion mean on
other states.

Let $h\ge1$ bound path length and let $M$ bound all nodes of the
forest containing every public root. With $K=O(n)$ roots, one may
take $h=\lceil\log_2(n+1)\rceil+2$ and
$M=K\sum_{j=0}^{h}3^j=O(n3^h)$. Queue each tail before invoking
its moment job, and cap every job at $\lceil2hT(n)\rceil$ charged
bit operations. A bounded pair with unit $u$ produces the same two
shorter children even outside the promise. An absent or malformed pair
produces no rectangle children and leaves the queued tail intact.
All accepted factors are checked against $N$.

Fix one guaranteed separating root for the proof and follow a
separating child after each transfer. Tail steps need no successful
moment request. At most $h$ required rectangle calls occur. For
each, conditional Markov bounds the chance of a timeout by
$1/(2h)$. A union bound gives probability at least one half that
none of those calls is lost. A separating leaf or an earlier
proper-gcd exit then returns a factor. The algorithm explores
the generated forest; it need not recognize this proof path.

Every complete pass, including timeouts, arbitrary bounded
off-promise outputs and unsuccessful siblings, costs

$$
                 O\bigl(MhT(n)+M\,\mathrm{poly}(n)\bigr).
$$

Fresh passes have expected count at most two. No independence
between individual query costs was used; the conditional bound
is required on the reached promised calls. This closes the
scheduling and success argument once the arithmetic bound is
proved. Neither the finite cofactor identities nor the classical
batch computation establishes a polynomial $T(n)$, and that
unproved statement cannot remain an assumption in the final
unconditional factoring theorem.


## 216. A normalized polynomial selects the quotient digit

The cofactor construction can be normalized before evaluation. Let
$\ell=dm<p$, with $d,m\ge1$, and put

$$
 F(X)=\prod_{i<\ell}(X+i),\qquad
 C_i(X)=\prod_{\substack{j<\ell\\j\ne i}}(X+j),\qquad
 \lambda_i=\frac{(-1)^i}{i!(\ell-1-i)!}.
$$

All denominators are units modulo $N$. At $X=-i$, the surviving
cofactor is $(-1)^i i!(\ell-1-i)!$. The polynomials
$\lambda_iC_i$ are therefore the Lagrange basis on the distinct
nodes $0,-1,\ldots,-(\ell-1)$ in each prime field. Their sum is
the constant polynomial one. Consequently the actual polynomial

$$
 H_{\ell,d}(X)=-\sum_{i<\ell}\lfloor i/d\rfloor\lambda_iC_i(X)
$$

satisfies

$$
 H_{\ell,d}(-i)=-\lfloor i/d\rfloor\qquad(0\le i<\ell).
$$

These identities hold modulo $N$ by their validity in both prime
components. If the vanishing factor has index $i_*=s_*+dj_*$,
then $H_{\ell,d}(a)=-j_*$ in the dividing component. Thus
$(1,H_{\ell,d}(a))$ is a normalized selector pair. Its first
coordinate is already acquired; only its second remains to be computed.
The construction uses every actual interpolation node. The displayed
formula does not make their acquisition free.

NormalizedProgressionSelector.lean checks the actual cofactor partition
of unity over a field, the quotient-digit evaluation and its child-product
consequences. It also checks the binary sign of this same polynomial.
Grid injectivity is an explicit premise. The factorial specialization,
Newton formula below, matrix recurrence, CRT algorithm and complexity
arguments remain ordinary proofs.

There is a useful description in the Newton basis. Write
$f(i)=\lfloor i/d\rfloor$ and $c_k=\Delta^k f(0)$, where
$\Delta f(i)=f(i+1)-f(i)$. The ordinary generating functions give

$$
 \sum_{k\ge0}c_kz^k=\frac{z^d}{(1+z)^d-z^d},\qquad
 H_{\ell,d}(X)=-\sum_{k<\ell}c_k\binom{-X}{k}.
$$

For the first identity, the generating function $F_f(t)$ of $f$ is
$t^d/((1-t)(1-t^d))$, and the binomial transform gives
$(1+z)^{-1}F_f(z/(1+z))$. The second polynomial agrees with the prescribed values
at every node and has degree below $\ell$, so interpolation proves
the equality. The denominators $k!$ are units on the stated promise.

In particular, $d=2$ gives $c_0=c_1=0$ and
$c_k=(-2)^{k-2}$ for $k\ge2$. For even $\ell\ge2$, set

$$
 S_\ell(a)=\sum_{k<\ell}(-2)^k\binom{-a}{k}.
 \qquad
 H_{\ell,2}(a)=\frac{1+2a-S_\ell(a)}4.
$$

At a vanishing index $i_*<\ell$ in a prime component,
$\binom{-a}{k}=\binom{i_*}{k}$ for $k<\ell<p$; the terms with
$k>i_*$ vanish. The finite binomial theorem now gives the exact readout

$$
                     S_\ell(a)=(-1)^{i_*}
                     \quad\text{in that component}.
$$

This scalar records one binary digit. Its coefficients have a
first-order recurrence, but evaluating the truncated sum at the
public residue $a$ still needs an acquisition algorithm. In particular,
replacing the truncation by the full binomial theorem is unjustified.
For a nonnegative representative $A$ of $-a$, write
$A=i_*+\rho t$ at the dividing odd prime $\rho$. The full sum is
$(-1)^A=(-1)^{i_*}(-1)^t$. The unknown quotient parity is precisely
what that replacement would discard.

The recurrence can nevertheless be initialized entirely from public
data. Put $s_j=\sum_{k\le j}(-2)^k\binom{-a}{k}$.
The successive summands obey
$(k+1)t_{k+1}=2(a+k)t_k$, which gives

$$
 (j+1)s_{j+1}=(3j+2a+1)s_j-2(j+a)s_{j-1}.
$$

After scaling $y_j=j!s_j$, this becomes a division-free recurrence,

$$
 y_{j+1}=(3j+2a+1)y_j-2j(j+a)y_{j-1},
 \qquad y_{-1}=0,\quad y_0=1.
$$

The formula at $j=0$ gives $y_1=1+2a$ directly. Track $j!$ as
a third coordinate and multiply by

$$
 M_a(j)=\begin{pmatrix}
 3j+2a+1&-2j(j+a)&0\\
 1&0&0\\
 0&0&j+1
 \end{pmatrix}.
$$

Starting at $(1,0,1)$, the ordered product for
$j=0,\ldots,\ell-2$ returns
$(y_{\ell-1},y_{\ell-2},(\ell-1)!)$.
The last coordinate is a unit on the promise, and its inverse gives
$S_\ell(a)$. Direct evaluation costs $O(\ell)$ ring operations.
For a block of length $b$, the matrix polynomial
$M_a(X+b-1)\cdots M_a(X)$ has degree at most $2b$.
Product trees, monic multipoint evaluation at the block starts,
ordered multiplication of those acquired matrices and a direct
short tail give $\widetilde O(b+\ell/b)$ ring operations.
Taking $b$ near $\sqrt\ell$ gives the classical square-root
baseline, including acquisition. The selected ratio, or its
factor-producing readout, is now a fully initialized matrix-product
target. A faster acquisition theorem is still required.


## 217. Binary selection leaves one continuing child

The [public cutoff cover](../notes/public-even-root-cover-formalization.md)
is now Lean-checked: the pool computed from $N$ alone has at most $n$
even members and contains $B$ with $p\le B<\min(2p,q)$, together
with the corresponding factor-bearing numerator request. Integer square
root by binary search and repeated doubling acquire this list in
$O(n^3)$ schoolbook bit work. The finite cover proof does not evaluate
the numerator or supply the selector below.

The binary case simplifies the complete descent. Retain the same public
pool of initial states $(2^{-1},b)$. At a state $(a,L)$ with $L\ge2$,
write $L=2m+t$, $t\in\{0,1\}$, and $\ell=2m$. If $t=1$,
test $a+\ell$ by gcd before any selector request. On a separating
state, a zero in that tail would return a proper factor immediately.
If no factor is found, the unique vanishing index lies in the rectangle.

Request $S_\ell(a)$, or a verified factor. A weaker output is sufficient:
any residue $\delta$ satisfying
$\delta=(-1)^{i_*}$ in the dividing prime component. This is a
correctness condition to be proved for a concrete public construction;
neither $i_*$ nor that prime is given to it. Exact evaluation of the
preceding finite sum satisfies the condition.

Test $\gcd(\delta-1,N)$ and $\gcd(\delta+1,N)$. One test has
the dividing prime as a divisor. If neither gcd is proper, that test
must give $N$, so $\delta$ is globally $1$ or $-1$ modulo $N$.
Set $b=0$ or $1$, respectively, and continue only with

$$
                         \left((a+b)2^{-1},m\right).
$$

The bit $b$ equals the parity of $i_*$, so the child contains the
vanishing factor at index $\lfloor i_*/2\rfloor$. In the other
prime component every child factor is a unit: its double is
$a+b+2j$, an actual parent factor with index below $2m$.
Thus the only continuing child is separating. At $L=1$, a single
gcd test finishes. Off the promise, a returned residue that gives
neither a factor nor a global sign simply ends that root's chain.
All accepted divisors are verified.

There are at most $h=n+1$ states per root and $K=O(n)$ public roots.
This counts all generated states, without branching into possible
parities. The reached offsets also form a narrower public family.
From a root cutoff $B$, after $t$ continuations they have the form

$$
 D_t=2^{t+1},\qquad a_t=c_tD_t^{-1},\qquad
 1\le c_t<D_t,\quad c_t\text{ odd},\qquad
 L_t=\lfloor B/D_t\rfloor.
$$

The update is $c_{t+1}=c_t+bD_t$. On the guaranteed root, the
integer factors $c_t+D_tj$ are below $B<\min(2p,q)$; their unique
multiple of either prime is $p$. Hence $c_t=p\bmod D_t$ along
every surviving good chain. If the zero is in a tail, its gcd test
has already ended the chain. Acquisition need only be proved for
this reached dyadic family, rather than for arbitrary offsets.

The arithmetic question is whether a public selector job
can return a correct sign residue or a factor almost surely, with
conditional mean charged bit work $T(n)$ on every reached separating
rectangle. Let $P(n)$ bound the per-state arithmetic, output parsing
and verification outside that job. Initialization, randomness and
internal retries belong to $T(n)$.

For the guaranteed good root, every continuing state remains on this
promise. Conditional expectation therefore bounds the mean work of
its entire uncapped chain by $G(n)=h(T(n)+P(n))$, including early
termination. Cap each entire root chain at $\lceil2G(n)\rceil$
charged bit steps. A timeout or malformed output ends only that root.
Markov's inequality gives probability at least one half that the good
chain finishes within its cap. A complete pass through all roots costs
$O(KG(n))$, including every off-promise computation. Fresh complete
passes have expected count at most two and terminate almost surely.
More generally, a direct mean bound $G(n)$ for the whole correct good
chain suffices, charging shared acquisition once; a separate bound for
each call is unnecessary. The displayed per-call bound gives
$G(n)=h(T(n)+P(n))$ and therefore

$$
 \mathbb E[\text{total bit work}]
       =O\!\left(n^2\bigl(T(n)+P(n)\bigr)\right).
$$

No independence between calls within a chain is needed. A deterministic
polynomial promise-time bound instead supplies deterministic whole-chain
caps. The good chain finishes within its bound, while the other chains
remain capped, giving deterministic polynomial factoring. In either
case, the missing theorem is the actual
selector acquisition bound. The normalized interpolation formula and
the shorter chain prove the reduction, not a polynomial $T(n)$.


## 218. The shared square retains one boundary factor

The covariance between a parent and a binary child permits an exact
contraction of the terms beyond the child prefix. Let $2m<p$, $m\ge1$,
choose $b\in\{0,1\}$, and put $y=(a+b)/2$. Write

$$
 f_k(y)=\frac{2^kQ_k(y)}{k!},\qquad
 U(z)=\sum_{i<m}f_i(y)z^i,
 \qquad v_j(y)=\frac{2^jQ_j(y+m)}{Q_j(m+1)},\qquad
 V(z)=\sum_{j<m}v_j(y)z^j.
$$

All integer denominators here are units modulo $N$. Splitting the
actual products at $m$ gives

$$
                      f_{m+j}(y)=f_m(y)v_j(y),
                      \qquad 0\le j<m.
$$

This identity does not divide by $f_m(y)$, which may vanish in one
prime component. Thus, through degree $2m-1$, the child series is
$U(z)+f_m(y)z^mV(z)$. Its square has three contributions:
$U^2$, $2f_mz^mUV$ and $f_m^2z^{2m}V^2$.
The last starts beyond the retained prefix. Multiplication by
$(1-2z)^b$ leaves the entire first contribution within that prefix,
since its degree is at most $2m-1$.

Let $\Pi_r(P)=\sum_{k<r}[z^k]P$. The exact resulting identity is

$$
 S_{2m}(a)=(-1)^bS_m(y)^2+2f_m(y)T_{m,b}(y),
 \qquad T_{m,b}(y)=\Pi_m\bigl((1-2z)^bU(z)V(z)\bigr).
$$

The first term is obtained by evaluating the whole retained first
contribution at $z=1$. In the second term the shift $z^m$ lowers
the retained cutoff from $2m$ to $m$. These finite polynomial
identities retain the cross terms; they do not replace the correlated
prefix by a product of marginal prefix sums.

BinaryCovarianceTail.lean checks this finite multiplied-square
contraction over a commutative ring, together with the actual
progression-coefficient split and reconstruction over a field.
It also checks the paired-prefix telescope below. The parent-series
covariance, its intended unit-denominator range, the closed endpoint
formula, CRT conclusions and acquisition bounds remain ordinary proofs.

The correction has a linear-work baseline. Generate the $m$ values
of each sequence using

$$
 f_{i+1}(y)=\frac{2(y+i)}{i+1}f_i(y),\qquad
 v_{j+1}(y)=\frac{2(y+m+j)}{m+1+j}v_j(y).
$$

Form prefix sums $V_r=\sum_{j<r}v_j$, with $V_0=0$. Then

$$
 T_{m,0}=\sum_{i<m}f_i(y)V_{m-i},\qquad
 T_{m,1}=T_{m,0}-2\sum_{i<m-1}f_i(y)V_{m-1-i}.
$$

This acquires both corrections in $O(m)$ ring operations and
$O(m)$ stored residues, after the same order of sequence work.
Every division is by a known integer below $2m<p$. Their inverses
are acquired together from factorial prefixes, one checked inverse
of $(2m-1)!$ and a backward pass, all in $O(m)$ ring operations
plus that inversion. No inverse of the boundary factor is used.
Sharing removes a quadratic enumeration of index
pairs, but this bound is still polynomial in the numerical cutoff.

One combination of the corrections closes at an endpoint. For the
same child parameter $y$ and the same $U,V$,

$$
 T_{m,0}(y)+T_{m,1}(y)=2[z^{m-1}]U(z)V(z)
 =\frac{2\cdot4^{m-1}}{\binom{2m-1}{m}}
     f_{m-1}(y+1/2).
$$

The first equality is telescoping of consecutive coefficient prefixes.
For the second, compare the coefficient at $2m-1$ in the square
and use the rising-product duplication identity. The cancellation
of the symbolic factor $f_m(Y)$ is made in the polynomial ring
over the rationals before specializing $Y=y$. All remaining
denominators have prime factors below $p$, so the resulting identity
reduces modulo $N$ even when $f_m(y)$ is a zero divisor.
These two corrections correspond to the parents $2y$ and $2y-1$;
they are not the two different children of one fixed parent.
Their difference retains the prefix
$2\Pi_{m-1}(UV)$, so the endpoint equality alone does not acquire
both corrections.

If $b$ is the correct bit on a separating parent, $f_m(y)$ has a
proper gcd with $N$: its numerator is the actual selected child
product and its factorial denominator is a unit. The correction
therefore vanishes in the dividing prime component. This explains
why the parent sign can be read from the child there, but it gives
no permission to discard the correction modulo $N$, or to select
the bit before it is known. Acquiring the boundary factor itself
would already finish the factorization. The next shared acquisition
must either evaluate the required contraction with a proved
polynomial whole-chain mean or obtain a verified factor before
that evaluation completes.


## 219. The remaining correction has an initialized block algorithm

The correlated prefix in the preceding section admits a direct
recurrence. Keep its actual polynomials $U,V$ and put
$u_k=f_k(y)$ and $h_k=[z^k]UV$. The coefficient ratios give

$$
 (1-2z)U'-2yU=-m f_m(y)z^{m-1},
 \qquad
 z(1-2z)V'+[m-2(m+y)z]V\equiv m\pmod {z^m}.
$$

The first identity is exact for the finite polynomial $U$; the second
records all coefficients below $m$ of the finite polynomial $V$.
The product rule therefore yields

$$
 z(1-2z)(UV)'+[m-2(m+2y)z]UV\equiv mU\pmod {z^m}.
$$

The omitted boundary starts at degree $m$. No division by its value
has occurred. Comparing coefficients gives the initialized recurrence

$$
 (m+k)h_k-2(m+2y+k-1)h_{k-1}=m u_k,
 \qquad 0\le k<m,\qquad h_{-1}=0,\quad h_0=1.
$$

Together with $(k+1)u_{k+1}=2(y+k)u_k$, this evaluates the actual
linked coefficients without enumerating their index pairs.
SharedTailRecurrence.lean derives these retained operator coefficients
and the recurrence from the finite product definitions over a field,
with the nonzero integer denominators explicit. It also checks the
initialized scaled state, its step and both readouts below. The full
matrix composition, block acquisition, bit costs and CRT arguments
remain ordinary proofs.
To turn it into a polynomial-matrix product, set

$$
 E_k=k!(m+1)_k,\qquad F_k=E_ku_k,\qquad H_k=E_kh_k,
 \qquad P_k=E_k\sum_{j=0}^{k}h_j.
$$

All four initial values are one. Write

$$
 A_k=(k+1)(m+k+1),\quad
 \alpha_k=2(y+k)(m+k+1),\quad
 \beta_k=2m(y+k),\quad
 \gamma_k=2(k+m+2y)(k+1).
$$

The updates are exactly

$$
 \begin{pmatrix}F_{k+1}\\H_{k+1}\\P_{k+1}\\E_{k+1}\end{pmatrix}
 =
 \begin{pmatrix}
 \alpha_k&0&0&0\\
 \beta_k&\gamma_k&0&0\\
 \beta_k&\gamma_k&A_k&0\\
 0&0&0&A_k
 \end{pmatrix}
 \begin{pmatrix}F_k\\H_k\\P_k\\E_k\end{pmatrix},
 \qquad 0\le k<m-1.
$$

The final normalizer $E_{m-1}=(m-1)!(m+1)_{m-1}$ is a unit
under $2m<p$. The two acquired corrections are

$$
 T_{m,0}=P_{m-1}/E_{m-1},\qquad
 T_{m,1}=(2H_{m-1}-P_{m-1})/E_{m-1}.
$$

For $m=1$ the empty matrix product returns both values as one.
On other inputs the matrix product still uses only ring operations;
a proper gcd of its final normalizer gives a verified factor, and
no inverse is taken if that normalizer is a nonunit.

Every matrix entry has degree at most two in $k$. A block of $b$
consecutive updates is a matrix polynomial of degree at most $2b$.
Construct it by polynomial products, evaluate all sixteen entries
at the block starts using monic remainders, multiply the acquired
block matrices in their original order and execute the short tail.
The complete work is $\widetilde O(b+m/b)$ ring operations, plus
the final checked inversion. At $b$ near $\sqrt m$, this gives

$$
 \widetilde O(\sqrt m)\text{ ring operations},\qquad
 \widetilde O(\sqrt m\,n^2)\text{ conservative bit work},\qquad
 \widetilde O(\sqrt m\,n)\text{ stored bits}.
$$

Thus the correction's linear-work baseline is improved to a direct
square-root block algorithm, including all coefficient acquisition.
The parent selector already had a square-root algorithm, so this
does not improve its exponent. The full four-coordinate computation
also acquires the boundary through

$$
 f_m(y)=\frac{2(y+m-1)F_{m-1}}{mE_{m-1}}.
$$

Its denominator is a unit on the promise, and on the correct child
the numerator has a proper gcd with $N$. This supplies a factor exit
with only a known-unit update after the acquired matrix product.
It also makes the cost accounting explicit: this algorithm retains
the progression-product coordinate. A different method that acquires
only a needed correction may avoid that coordinate, but no such
polynomial expected-work bound has yet been proved.


## 220. A quantitative rate for the existing uniform tensor algorithm

The uniform tensor evaluator discussed in the precision-two route
already gives an unconditional subexponential factoring algorithm.
Its actual recurrence gives a more explicit rate than the statement
that its exponent is $o(n)$. This section derives that rate for the
same algorithm. It does not claim a new factoring construction or
the best general upper bound.

Section 235 records a stronger externally verified construction with
logarithmic saving exponent $1/2$. The calculation here remains a
quantitative analysis of the earlier pinned algorithm and its schedule.

Use the source's parameters

$$
 K_0=48,\qquad K_{j+1}=9K_j^{16},\qquad
 G_j=3K_j^8,\qquad \alpha=11/12.
$$

At input bit length $n$, the algorithm chooses the largest height
$\ell$ with $K_\ell^{40}\le n$, apart from a bounded initial range.
Put $P=K_\ell$ and $H=G_\ell^4$. If $X_j$ is the actual width at
remaining height $j$, its compression satisfies

$$
 X_j\le\left(\alpha+\frac2{K_j}\right)X_{j+1}+2G_j^4.
$$

This is the source's integer inequality N_next after division by
$12K_j$. The compatible clique dimensions are retained in $X_j$;
they are not treated as free padding.

Since $K_j\ge48\,2^j$, put $x_j=24/(11K_j)$ and obtain

$$
 0\le x_j\le\frac1{22\,2^j},\qquad
 \sum_j x_j\le\frac1{11}.
$$

For any finite family of nonnegative $x_j$ whose sum is $s<1$,
$\prod_j(1+x_j)\le(1-s)^{-1}$. Indeed, the reciprocal factors
are at least $1-x_j$, and the product of the latter is at least
$1-s$. Therefore every consecutive segment obeys

$$
 \prod_{j=d}^{\ell-1}\left(\alpha+\frac2{K_j}\right)
 \le\frac{11}{10}\alpha^{\ell-d}.
$$

Each individual contraction factor is at most $23/24<1$.
Unrolling the recurrence, including its additive terms, consequently
gives

$$
 X_d\le\frac{11}{10}\alpha^{\ell-d}X_\ell+2\ell H.
$$

This decay also controls the intermediate table costs. The level
ending at height $d$ has exponential cost bounded by
$14(X_{d+1}+2H)/K_d$ plus its explicitly charged polynomial
exponent. Its leading term is at most

$$
 \frac{14}{K_d}\frac{11}{10}\alpha^{\ell-d-1}X_\ell
 \le\frac7{20}\left(\frac6{11}\right)^d
       \alpha^\ell X_\ell.
$$

Thus a late local table does not lose the decay already gained by
earlier contractions. The bottom enumeration has the same bound
up to a constant. The source's remaining bounds include the top
table, every selector path, the modulus and all stored descriptors;
together they yield an exponent

$$
 Z(n)=O\left(
 \alpha^\ell n+\frac nP+P^8n^{3/4}+P^{38}
 \right).
$$

Here the top width is $O(n+P^8n^{3/4})$, the accumulated level
overheads are $O(P^{37})$, and the selector-path and metadata
exponents are $O(P^{38})$. These are paid parts of the algorithm,
not assumed unit-cost operations. The complete derivation and
pinned source interfaces are in the
[quantitative rate proof](../notes/uniform-tensor-rate.md).

The height definition gives

$$
 P^{40}\le n<9^{40}P^{640}.
$$

Hence every displayed remainder is $O(n^{639/640})$. The exact
parameter growth is

$$
 \log K_\ell=
 16^\ell\left(\log48+\frac{\log9}{15}\right)
 -\frac{\log9}{15}.
$$

It follows that $16^\ell$ is within constant factors of $\log n$,
and therefore

$$
 \alpha^\ell=\Theta\left((\log n)^{-c}\right),
 \qquad c=\log_{16}(12/11)>0.
$$

The fixed finite-alphabet compilation has polynomial overhead in
$2^{O(Z(n))}$ and in the input length. It preserves the resulting
deterministic time bound

$$
 \boxed{2^{O\left(n/(\log n)^c\right)}}.
$$

This is an ordinary quantitative consequence of the pinned source
algorithm. [UniformTensorRate.lean](../formalization/Wimmelbilder/UniformTensorRate.lean)
checks eleven finite estimates within its
[recorded scope](../notes/uniform-tensor-rate-formalization.md); it does not
replace the source's entire machine proof or formalize the logarithmic
asymptotics.

The calculation sharpens the next question. Reducing this geometric
width upper bound to $O(\log n)$ takes $\Theta(\log n)$ levels;
the present parameter growth permits only
$\Theta(\log\log n)$. More levels alone would still leave the local
table and selector-path costs to control. Nor can a new choice of
$P$ make all terms in the present displayed upper bound logarithmic:
the sufficient conditions $n/P=O(\log n)$ and $P^{38}=O(\log n)$
are incompatible. This is a limitation of that cost certificate,
not a lower bound on factoring. A polynomial result must improve
the actual shared acquisition, or acquire the needed scalar without
executing this full evaluator.


## 221. A translated crossing removes the coefficient-mode sum

There is an exact randomized alternative to the coefficient-mode
decomposition. It changes the acquired child tensors themselves.
Work over the integers, with three-bit words in $\mathbb F_2^3$.
All additions inside words in this section are modulo two. Define

$$
 F(p_1,p_2,p_3)=
 (p_1+p_2p_3,\ p_1+p_2+p_1p_3,\
 p_1+p_2+p_3+p_1p_2),
 \qquad \sigma(p,q)=(-1)^{F(p)\cdot q}.
$$

The map $F$ is a permutation of the eight words. The source's row
crossing is exactly

$$
 R(x,y,u,v)=[x+y=u+v]\,\sigma(x,y)\sigma(v,u).
$$

For a public uniform word $h$, translating the two middle arguments
preserves the balance condition and gives

$$
 R(x,y+h,u+h,v)
 =R(x,y,u,v)(-1)^{(F(x)+F(v))\cdot h}.
$$

Character orthogonality and injectivity of $F$ therefore give

$$
 \boxed{\quad
 \sum_{h\in\mathbb F_2^3}R(x,y+h,u+h,v)
 =8[x=v][y=u].\quad}
$$

This is an integer identity; its probabilistic form uses ordinary
expectation, not division by eight in a finite coefficient ring.
Every fixed sample still has the explicit three-bit factorization

$$
 R(x,y+h,u+h,v)
 =\sum_{k\in\mathbb F_2^3}
 [x+y+h=k]\sigma(x,y+h)
 [u+h+v=k]\sigma(v,u+h).
$$

[TranslatedCrossingSampler.lean](../formalization/Wimmelbilder/TranslatedCrossingSampler.lean)
checks the actual permutation,
character cancellation, translated crossing, row factorization and
finite weighted-sum identity, as well as the finite product identity
used below. The block construction and its
costs are ordinary proofs; see the
[sampler construction](../notes/translated-crossing-sampler.md)
and [formal scope](../notes/translated-crossing-sampler-formalization.md).

For words of length $\lambda$, pad to three-bit blocks and draw
independent translations for the blocks. The latent word needs
exactly $\lambda$ bits, rather than three times the rounded block
count: reindex each block by $k'=k+h$. Its support forces
$k'=x+y$, whose padded coordinates are zero. No nonzero summand
is lost. For each rectangle of the grid, use this sampled row
factorization. Independent averaging recovers all original crossing
equalities, with arbitrary signed integer tensor entries allowed.

Every pair of the $G$ rows now has the same width

$$
 c=G\lambda+\binom G2\lambda
   =\frac{G(G+1)}2\lambda.
$$

Keep these $G$ row tensors as the next clique. There is no grouping
search. The dense width measure changes exactly by

$$
 X=G^4\lambda,\qquad
 X'=G^2c=\frac{G+1}{2G}X.
$$

Use $K_0=48$, $K_{j+1}=K_j^2$ and, at the step ending at
height $j$, $G=K_j$. If $P=K_\ell$, repeated widths satisfy

$$
 X_d=2^{-(\ell-d)}X_\ell
       \frac{1-1/P}{1-1/K_d}
 \le\frac{48}{47}\,2^{-(\ell-d)}X_\ell.
$$

The equality follows from the finite identity
$(1-x)\prod_{j<r}(1+x^{2^j})=1-x^{2^r}$.
The improvement over the previous parameter tower concerns a
sampled contraction, not an exact deterministic count.

All tables can be acquired explicitly. One row has at most
$2^{G^3\lambda}$ settings, and its table has at most $2^{Gc}$
label assignments. Enumerating both and evaluating the original
entries costs a polynomial factor times
$2^{G^3\lambda+Gc}=2^{O(X/G)}$. If $b$ bounds the bit length
of an old entry, a new entry has at most
$Gb+G^3\lambda+O(1)$ bits. Multiplying this bound by the number
of new rows shows that the total bit-length allowance increases
by only $X+O(G)$ at that level. Signed arithmetic remains paid.

The source's initial integer tables can be retained. Choose
$P^{40}\le n<P^{80}$ along the square tower. Then
$2^\ell=\Theta(\log n)$. Its top-table exponent is bounded by
$O(n/P+P^8n^{3/4}+P^{10})$, all smaller than $n/\log n$.
The exact width formula bounds every subsequent local exponent
by $O(2^{-\ell}n)$; bottom enumeration has that same bound.
Thus one complete independent sample $Y$ is acquired in

$$
 C_s(n)=2^{O(n/\log n)}
$$

bit work, with $\mathbb E Y=C_N(z)$ for the requested integer
prefix count. The source's divisor count includes the trivial divisors;
subtract their publicly known prefix contributions from the sample.
This changes neither its variance nor its acquisition bound.
This is a bound on evaluating one random variable.
It is not yet a factoring-time bound.

The statistical cost has an exact expression. At one level, let
$A(\theta)$ be the product of the remaining tensor entries and
unchanged equality constraints. Restrict to assignments satisfying
every crossing balance equation. For such an assignment define
$s(\theta)$ as the product of its unshifted row signs, and let
$\omega(\theta)$ concatenate all words $F(x)+F(v)$. Put

$$
 a_\omega=
 \sum_{\theta:\,\omega(\theta)=\omega}
 A(\theta)s(\theta).
$$

These coefficients are used in the analysis; the algorithm does not
query them as supplied data.
The sampled contraction is its actual Fourier sum

$$
 Z_h=\sum_\omega a_\omega(-1)^{\omega\cdot h},\qquad
 a_0=Z,\qquad
 \mathbb E Z_h=Z,\qquad
 \mathrm{Var}(Z_h)=\sum_{\omega\ne0}a_\omega^2.
$$

Across independent fresh levels, the exact values of the acquired
networks form a martingale. Conditional orthogonality gives

$$
 \mathrm{Var}(Y)=
 \sum_{\text{visited levels }j}
 \mathbb E\left[\sum_{\omega\ne0}a_{j,\omega}^2\right].
$$

The coefficients at later levels include their acquired signed
weights. A small original count does not bound these squared sums.
For example, pin $y=v=0$ and leave $x,u$ free. The original
crossing has count one; for $t$ independent three-bit blocks its sampled value is $8^t$
with probability $8^{-t}$ and zero otherwise. Its variance is
$8^t-1$. This is a symbolic family identifying a missing premise,
not a lower bound on a preprocessed multiplication tensor.

If the whole-path variance were bounded by $V(n)$ on the needed
prefix queries, medians of $O(\log n)$ independent batch averages,
each using $O(1+V(n))$ samples, and final verification would give expected
factoring work $\widetilde O(n(1+V(n))C_s(n))$. Such a variance
bound is not established here. Even polynomial variance would
leave the displayed subexponential sample cost to improve for
the polynomial endpoint. The next theorem must control the joint
cost and squared Fourier coefficients of the actual multiplication
queries, or acquire their useful scalar by another construction.


## 222. Native characters acquire the arithmetic middle block

The arithmetic gates have a useful basis that differs from the binary
characters used in the translated crossing. The inverse-transform gate
is an invertible linear map over an odd-order residue ring. Pinning
some of its outputs leaves an odd number of settings. Every sum of
a binary sign over such a fiber is therefore odd and nonzero.
This statement concerns an isolated gate fiber, not its later joins.
Native additive characters instead give exact linear cancellation.

Use the source parameters

$$
 A=2^{s+1},\qquad L=2^{2s+1},\qquad m=4L,\qquad
 M=2^m+1,\qquad R=\mathbb Z/M\mathbb Z.
$$

Here $A^2=2L$, and at the source's input-size choice $L^2=\Theta(n)$.
The modulus $M$ is auxiliary and is not assumed prime. Let
$\chi(t)=\exp(2\pi i t/M)$. The elementary bilinear sum is

$$
 S(c,a,b)=\sum_{x,y\in R}\chi(cxy+ax+by).
$$

For canonical integer representatives put $g=\gcd(c,M)$. Summing
over $x$ first leaves the actual congruence fiber:

$$
 S(c,a,b)=M\sum_{y:\,cy=-a}\chi(by).
$$

There are no solutions if $g\nmid a$. Otherwise acquire $y_0$ by
solving $(c/g)y_0=-a/g\pmod{M/g}$ with extended gcd. All solutions
are $y_0+(M/g)j$, $0\le j<g$. Their characters cancel unless
$g\mid b$. Consequently

$$
 S(c,a,b)=
 \begin{cases}
 0,&g\nmid a\ \text{or}\ g\nmid b,\\
 Mg\,\chi(by_0),&g\mid a\ \text{and}\ g\mid b.
 \end{cases}
$$

When $c=0$, the only surviving case is $a=b=0$, with value $M^2$;
set $y_0=0$ directly. The algorithm does not require a factorization
of $M$ or an inverse of a nonunit.
[BilinearCharacterSum.lean](../formalization/Wimmelbilder/BilinearCharacterSum.lean)
checks the
finite character cancellations and the reduction to the actual
affine fiber and kernel, under an explicit faithful-character
hypothesis. The displayed standard character satisfies that
hypothesis. Its complex instantiation, gcd parameterization and
the algorithmic costs below are ordinary proofs.
The [formal scope](../notes/bilinear-character-sum-formalization.md)
records this boundary explicitly.

This scalar calculation evaluates the source's whole bilinear gate.
Put $\omega=16\in R$, $\zeta=\omega^A$, and
$H_{ir}=\zeta^{ir}$. The source root identity gives
$\zeta^{A/2}=-1$ and
$H^{-1}_{ri}=A^{-1}\zeta^{-ri}$. These identities hold over the
composite ring: $A$ is a power of two and is a unit modulo $M$.
For a gate with label $k$, put

$$
 J_{ji}=\omega^{-kj}\zeta^{-ij}.
$$

Its actual message map is
$\mathrm{MID}_k(u,v)=J((Hu)\odot(Hv))$.
At input frequencies $\alpha,\beta$ and output frequency $\gamma$,
make the bijective changes of variables $x=Hu$, $y=Hv$ and acquire

$$
 \mu=(H^{-1})^T\alpha,\qquad
 \nu=(H^{-1})^T\beta,\qquad c=J^T\gamma.
$$

The gate's character entry factors exactly as

$$
 \sum_{u,v\in R^A}
 \chi\bigl(\alpha^Tu+\beta^Tv+\gamma^T\mathrm{MID}_k(u,v)\bigr)
 =\prod_{i<A}S(c_i,\mu_i,\nu_i).
$$

If the divisibility tests all pass, its acquired value is

$$
 \mathcal A\chi(e),\qquad
 \mathcal A=M^A\prod_{i<A}\gcd(c_i,M),\qquad
 e=\sum_{i<A}\nu_i y_i\pmod M.
$$

Otherwise it is zero. The amplitude and phase use $O(A(m+1))$
bits. Direct transforms, gcds, inverses and amplitude multiplication
give the conservative bound $O((A+1)^2(m+1)^3)$ bit operations
per entry, including its output. Thus the original $M^{2A}$-term
sum has a polynomial acquisition algorithm. This is a requested
entry, not an expansion of the entire frequency table.

There is also a complete join that preserves this acquired form.
For an inverse-transform matrix $B$, the corresponding gate entry is

$$
 \sum_{z\in R^A}\chi(\alpha^Tz+\gamma^TBz)
 =M^A[\alpha+B^T\gamma=0].
$$

On an internal edge the two frequency signs are opposite. Summing
the $A$ internal frequencies therefore substitutes the known vector
$B^T\gamma$ into the bilinear gate and cancels the edge normalizer
$M^{-A}$ against $M^A$. Doing this at every inverse-transform gate
acquires the entire middle block as one amplitude and phase in
polynomial bit work. It does not enumerate the internal frequencies.

The bounded input and carry gates also have acquired character
entries. A permitted input digit lies in an explicit dyadic interval,
so its linear phase sum is a shifted geometric sum. For a carry gate,
put $B_0=2^L$. Its actual condition is

$$
 c+\kappa=d+B_0\kappa',\qquad
 0\le c\le B_0^4,\qquad0\le\kappa<2B_0^4.
$$

Splitting $c=B_0u+r$ and $\kappa=B_0v+t$ gives the two cases
$r+t=d$ and $r+t=d+B_0$, each a product of geometric sums.
The exceptional endpoint $c=B_0^4$ is added separately. The first
and last carry pins are retained. Residue edges use characters
modulo $M$ and carry edges modulo $2B_0^4$, preventing aliasing.
The [full gate compiler](../notes/native-arithmetic-gate-compiler.md)
gives the formulas and the bit-error bounds. Zero frequencies are
tested exactly; all other geometric denominators are bounded away
from zero by the inverse of a known modulus whose bit length is polynomial.
Thus every requested gate entry, and one complete independent-edge
sample at supplied frequencies, can be evaluated to absolute error
$2^{-b}$ in $\mathrm{poly}(n,b)$ bit work. Generating the exact uniform
frequencies has polynomial expected bit cost. No dense cyclotomic array
is assumed.

This cheap sampler has a statistical cost that can be proved, not
guessed. Write $C_{\rm raw}$ for the all-divisor prefix count before
subtracting the known trivial divisors. In the independent-edge
sampler $Y$, its Fourier coefficients count locally allowed settings
with a specified vector of message discrepancies. These coefficients
are nonnegative integers. Parseval therefore gives

$$
 \mathbb E Y=C_{\rm raw},\qquad
 \mathbb E|Y|^2\ge M^{3D},\qquad D=A^2.
$$

For every valid prefix, this lower bound follows by choosing one
allowed setting at every input and carry gate and allowing all
bilinear and inverse-transform settings to vary freely. It does
not assume that the prefix has a factor completion.

The exact inverse-transform join removes a measurable part of this
cost. Given all remaining frequencies, its $D$ internal frequencies
$\eta$ are uniform and must equal one computed vector $f$. If
$Y_{\rm joined}$ is the acquired sample after that elimination, then

$$
 Y=M^D[\eta=f]Y_{\rm joined},\qquad
 \mathbb E|Y|^2=M^D\mathbb E|Y_{\rm joined}|^2,
$$

and hence

$$
 \mathrm{Var}(Y)=M^D\mathrm{Var}(Y_{\rm joined})
                +(M^D-1)|C_{\rm raw}|^2.
$$

An exponential second-moment factor has been removed by a
polynomial-time join. The remaining variance is nevertheless at
least $M^{2D}-|C_{\rm raw}|^2$. For distinct semiprimes,
$C_{\rm raw}\le4$; subtracting the trivial-divisor contribution
does not change variance. Thus this independent-frequency sampler
does not obtain a polynomial variance bound from the new compiler.
The real-part estimator also has variance at least
$(M^{2D}-16)/2$: the nonnegative discrepancy counts give
$\mathbb E Y^2\ge C_{\rm raw}^2$, and the same argument applies
after the inverse-transform equalities have been restored.
This statement concerns its actual moments, not a lower bound on
other sampling rules or factoring algorithms.

The next unacquired join is now explicit. Joining the bounded input
digits requires sums of the form

$$
 \sum_{P_i\in I_i,\ Q_j\in[0,B_0)}
 \chi\left(\sum_{i,j<L}\gamma_{i+j}P_iQ_j\right),
$$

with the actual prefix intervals $I_i$. The coefficient matrix is
Hankel. Complete-ring orthogonality cannot be applied to arbitrary
bounded ranges. One full family does close: for $s\ge1$, set
$T=B_0^L=qM+1$ and $\gamma_j=tB_0^j\pmod M$. The encoded first
input runs through one interval $I=[a,b)$, and the second through
$[0,T)$. Summing its complete periods gives exactly

$$
 |I|+(T-1)\left(
 \left\lfloor\frac{b-1}{D_t}\right\rfloor-
 \left\lfloor\frac{a-1}{D_t}\right\rfloor\right),
 \qquad D_t=M/\gcd(t,M).
$$

Two floor divisions acquire this complete bounded-input entry.
The divisibility $8\mid L$ gives $T=1\pmod M$; $s=0$ is a
fixed small case. This family by itself tests only a modular product,
so it cannot replace the full carry constraints.
A useful next result must acquire the general needed join, or
preserve enough of it in a changed sampler to prove the required
joint work and progress bound. Polynomial entry evaluation alone
does not finish the contraction.

## 223. Combining modular tests while retaining their shared inputs

The acquired geometric family extends to a joint calculation over
several moduli. Let $I=[a,b)\subseteq[0,T)$ and let every supplied
$M_j$ divide $T-1$. Put

$$
 M=\mathrm{lcm}_j M_j,\qquad
 t=\sum_j t_j(M/M_j)\pmod M.
$$

Because the same two integers occur in every character,

$$
 \prod_j\chi_{M_j}(t_jPQ)=\chi_M(tPQ).
$$

The complete-period formula therefore acquires their joint entry as

$$
 \sum_{P\in I,Q<T}\prod_j\chi_{M_j}(t_jPQ)
 =|I|+(T-1)\#\{P\in I:M/\gcd(t,M)\mid P\}.
$$

This takes polynomial bit work in the supplied list and $\log T$.
In particular, it preserves the input correlations throughout the
calculation. The case $M=1$ gives $T|I|$ directly.

Affine changes of each factor separately are also allowed. For
the phase $\alpha PQ+\beta P+\gamma Q+\delta$ modulo $M$,
the corresponding entry is

$$
 \chi_M(\delta)\left(
 \sum_{P\in I}\chi_M(\beta P)
 +(T-1)\sum_{\substack{P\in I\\\alpha P=-\gamma\ (\mathrm{mod}\ M)}}
                   \chi_M(\beta P)\right).
$$

The congruence is either inconsistent or one arithmetic progression,
found by gcd and extended gcd. Its intersection with $I$ has explicit
endpoints, so both sums are geometric. They admit polynomial-cost
evaluation to any requested absolute precision. The detailed
[joint construction](../notes/native-arithmetic-gate-compiler.md)
includes the zero-coefficient cases.

[CompletePeriodCharacterJoin.lean](../formalization/Wimmelbilder/CompletePeriodCharacterJoin.lean)
checks the actual affine sum over $q$ labelled copies of the residue
ring and one extra zero. It retains all input labels and weights.
The interval bijection, modulus composition and bit bounds are ordinary
proofs; the [formal scope](../notes/complete-period-character-join-formalization.md)
separates these from the checked finite identities.

There is a sharp distinction between this entry and the count obtained
after imposing the modular product. Write $T=qM+1$, with $M>1$.
For each $P$, a complete period contains $\gcd(P,M)$ solutions of
$PQ=N\pmod M$ if that gcd divides $N$, and none otherwise. The
one extra point has residue zero. Consequently the count is exactly

$$
 q\sum_{P\in I}\gcd(P,M)[\gcd(P,M)\mid N]+|I|[M\mid N].
$$

If $\gcd(N,M)=1$, this becomes
$q\#\{P\in I:\gcd(P,M)=1\}$, independent of the particular
unit target $N$. Combining more moduli dividing $T-1$ preserves
this limitation, because their lcm still divides $T-1$.

Two individually acquired families can nevertheless retain the full
integer product when joined. For even $T>2$, take $M_-=T-1$ and
$M_+=T+1$. The first marginal uses a complete period plus one
point, and the second uses a complete period minus one point.
Their product modulus is $T^2-1$. Since $PQ\le(T-1)^2<T^2-1$,
for $0\le N<T^2-1$ the two congruences together are equivalent
to $PQ=N$.

Their joint character entry is a bounded bilinear sum modulo
$T^2-1$, over only $T$ values of the second input. Neither marginal
period formula acquires it. Moreover, an algorithm for each such
entry would still need to acquire the final target-weighted frequency
contraction. These are the two operations to acquire in this exact
two-modulus representation; the next section acquires the entry.

## 224. Polynomial acquisition of each bounded bilinear character entry

The first of those two operations has a deterministic polynomial
algorithm. Let $M\ge1$, let $I,J$ be bounded integer intervals,
and let $\alpha,\beta,\gamma,\delta$ be integer coefficients. Write
$\lambda$ for their total binary input length, including the modulus
and interval endpoints. For any requested precision $b\ge0$, one can
acquire a dyadic complex number $v$ satisfying

$$
 \left|v-
 \sum_{P\in I,Q\in J}
 \chi_M(\alpha PQ+\beta P+\gamma Q+\delta)\right|
 \le2^{-b}
$$

in deterministic $\mathrm{poly}(\lambda+b)$ bit work. This includes
every requested $K_I(\tau)$ from the preceding section, for every
frequency, without requiring a factorization of the modulus. The output is an absolute
approximation, not a dense exact cyclotomic representation.

Empty intervals and $M=1$ are immediate. Otherwise shift the second
interval to $0\le Q<V$,
absorbing the shift into the linear and constant coefficients. With
$r=\alpha P+\gamma\pmod M$ in its canonical range, the inner sum
is $V$ if $r=0$, and otherwise

$$
 \frac{1-\chi_M(Vr)}{1-\chi_M(r)}.
$$

The zero-residue inputs form one acquired arithmetic progression, or
the empty set. Their remaining linear-character sum is geometric.

Partition the nonzero residues into disjoint narrow bands. On the
positive half, a band begins at $R$ and ends at
$R+\lfloor R/8\rfloor$, clipped at the midpoint; then start the
next band at the following integer. Reflect the construction for the
negative half, counting the midpoint only once. There are
$O(\log M)$ bands. If $z=\chi_M(r)$ and $z_0$ is the character
at the signed band anchor, then

$$
 \left|\frac{z-z_0}{1-z_0}\right|\le\frac\pi{16}<\frac14.
$$

Use the actual degree-$h$ polynomial

$$
 H_h(z)=\sum_{j=0}^{h}\frac{(z-z_0)^j}{(1-z_0)^{j+1}}.
$$

Its exact residual is

$$
 H_h(z)-\frac1{1-z}
 =-\frac1{1-z}
       \left(\frac{z-z_0}{1-z_0}\right)^{h+1}.
$$

Since $|1-\chi_M(r)|\ge4/M$ for nonzero residues, the reciprocal
error is at most $M4^{-h}$. The total error after multiplication by
the numerator and summation is at most $2|I|M4^{-h}$. Thus
$h=O(b+\log(|I|+1)+\log M)$ suffices. Expanding $H_h$ in powers
of $z$ leaves only polynomially many linear-character sums.

Each band is represented by the integer points of a two-dimensional
rational polygon:

$$
 P\in I,\qquad r_{\min}\le\alpha P+\gamma-Mk\le r_{\max}.
$$

There is exactly one label $k$ for each admitted input. The
fixed-dimensional generating-function algorithm of
[Barvinok–Pommersheim, Theorem 4.4](https://library.slmath.org/books/Book38/files/barvinok.pdf)
constructs its signed rational representation with polynomial total
bit length. Each fraction has at most two binomial denominator
factors. Evaluating it at the required roots of unity acquires the
linear-character sums.

This last evaluation includes singular terms. A public integer
perturbation direction avoids every denominator vector. Exact modular
tests identify the factors that vanish at the requested root, and
constant-order Laurent coefficients give each fraction's finite
contribution. Pole order is at most two. Nonzero root denominators
have magnitude at least $4/M$; the acquired exponents have polynomial
bit length. Together with the bound on the coefficients of $H_h$,
these facts give a polynomial guard-bit budget for all cancellations.
The [full acquisition proof](../notes/bounded-bilinear-character-acquisition.md)
gives the formulas and error allocation.

[CharacterBandKernel.lean](../formalization/Wimmelbilder/CharacterBandKernel.lean)
checks the finite kernel, its residual, the polynomial constructor and
the weighted power-sum identity. The analytic band estimates,
generating-function construction and bit-cost theorem are ordinary
proofs, with their boundary recorded in the
[formal scope](../notes/character-band-kernel-formalization.md).

The remaining operation is now the target Fourier coefficient itself.
The polygon above depends on the supplied frequency through
$\alpha$. Making that frequency another summation variable introduces
a product of variables in its defining inequalities. The fixed-dimensional
linear-polytope algorithm therefore does not acquire that last join.
Nor does the approximation proved at one root embedding automatically
remain valid at all its conjugates. The entry theorem removes one
arithmetic acquisition cost; a polynomial total-work coefficient
construction remains to be proved.

## 225. What importance weighting must remove from the Fourier readout

Polynomial entry acquisition makes frequency sampling concrete. Its
expected-work analysis must still account for the arithmetic mass away
from the queried coefficient. This mass cannot in general be removed
by changing the single-frequency sampling probabilities.

For a retained rectangle, let $a_s$ count its pairs with integer
product $s$, and choose $M$ larger than every product and the target
$N$. Put

$$
 K(\tau)=\sum_s a_s\chi_M(s\tau),\qquad
 X_\tau=\mathrm{Re}\bigl(\chi_M(-N\tau)K(\tau)\bigr),\qquad
 C=a_N=\frac1M\sum_\tau X_\tau.
$$

For any positive proposal probabilities $q_\tau$ summing to one,
the importance sample $Y=X_\tau/(Mq_\tau)$ satisfies

$$
 \mathbb E_qY=C,\qquad
 \mathbb E_qY^2\ge\left(\frac1M\sum_\tau|X_\tau|\right)^2,
 \qquad
 \mathrm{Var}_q(Y)\ge
 \left(\frac1M\sum_\tau|X_\tau|\right)^2-C^2.
$$

The bound follows from finite Cauchy--Schwarz and is sharp when the
proposal is proportional to $|X|$ on its nonzero support.
[FourierImportance.lean](../formalization/Wimmelbilder/FourierImportance.lean)
checks the actual estimator's mean, second moment and variance
identities and inequalities for positive proposals. The arithmetic
application and zero-support extension are ordinary; see the
[formal scope](../notes/fourier-importance-formalization.md).

A large non-target product coefficient gives an actual lower bound
on that absolute mean. Character orthogonality gives

$$
 \widehat X(m-N)=\frac{a_m+a_{[2N-m]_M}}2\ge\frac{a_m}2,
 \qquad
 \frac1M\sum_\tau|X_\tau|\ge\frac{a_m}2.
$$

Such a coefficient exists even in broad odd factor boxes. Take odd
$P\in[A,2A)$ and $Q\in[B,2B)$, with
$\min(A,B)\ge2^{\eta n}$ for a fixed $\eta>0$ and
$A,B\le N$. Bertrand's theorem supplies an odd squarefree
$m_0\le\min(A,B)/64$ with $k=\Omega(\sqrt n)$ distinct primes.
Some multiplicative bin $[a,9a/8)$ contains at least
$2^k/O(\log m_0)$ of its divisors. Let $L$ and $R$ be the least
odd integers at least $5A/(4a)$ and $5Ba/(4m_0)$.
For every divisor $d$ in that bin,

$$
                    P=Ld,\qquad Q=R m_0/d
$$

lies in the stated box. Indeed the rounding increments are less than
two, so

$$
 \frac{5A}{4}\le P<\frac{369A}{256}<2A,
 \qquad \frac{10B}{9}<Q<\frac{41B}{32}<2B.
$$

All these distinct pairs have product $m=LRm_0$. For $k\ge3$
this product is not the queried semiprime. Thus $a_m$ and the
uniform absolute mean grow as $2^{\Omega(\sqrt n)}$ up to
polynomial factors, while $C\le4$. Every single-frequency importance
proposal consequently has superpolynomial variance on this family.
The [full readout argument](../notes/fourier-readout-acquisition.md)
also covers polynomial small-row removal and polynomial-size dyadic
coset batches. It keeps the actual intervals and the fixed target $N$.

This is a moment bound for the specified estimators. It is not a
factoring-time lower bound or a statement about arbitrary correlated,
biased or nonlinear readouts. An acquired control $V_\tau$, with
acquired mean $\mu$, has the more precise obligation

$$
 \mathrm{Var}\left(\mu+
       \frac{X_\tau-V_\tau}{Mq_\tau}\right)
 \ge |\widehat X(d)-\widehat V(d)|^2-(C-\mu)^2.
$$

If the residual mean and desired variance are polynomially bounded,
the control must match the large witness coefficient to polynomial
additive error. Its values, mean and proposal normalization must all
be acquired; a formula for pointwise entries alone supplies none of
these averages.

One part of the final trace does have an exact closed form. For
$[s]_M\in[0,M)$,

$$
 F_M(s)=\frac1M\sum_{t=1}^{M-1}
          \frac{\chi_M(-st)}{1-\chi_M(t)}
       =\frac{M-1-2[s]_M}{2M}.
$$

Pairing opposite frequencies gives the value at zero; successive
differences are $-1/M$ until the wrap. For a unit $P$ and
$s=[NP^{-1}]_M$, this yields

$$
 \frac TM+F_M(s)-F_M(s-T)=[s<T],\qquad 0<T<M.
$$

Choosing $T=2^n>N$ and $M=T^2$ makes every odd input a unit.
For odd $N$, even inputs cannot contribute, and $PQ<M$ prevents
aliasing. The raw all-divisor prefix count is therefore the existing dyadic
inverse-window count

$$
 \#\{P\in I:P\text{ odd},\ [NP^{-1}]_{2^{2n}}<2^n\},
 \qquad I\subseteq[1,2^n).
$$

The trace has removed its reciprocal denominator. Acquiring the sum
of these inverse-window indicators with polynomial total expected
work is still required.

## 226. Quadratic sums acquire diamonds and triangular boundaries

Straight boundaries other than the original coordinate intervals can
also be retained at polynomial cost. Write
$\chi_M(t)=\exp(2\pi it/M)$. The one-dimensional input to this
construction is the polynomial-precision algorithm for finite quadratic
sums in [Hiary, Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p03-p.pdf).
At fixed weight degree zero, its work is polynomial in the binary input
length and requested accuracy. The stated polynomial error prefactor
is absorbed by increasing the internal precision. This is an existing
unconditional theorem; the following reductions specify its use here.

First consider the integer points satisfying

$$
 U_0\le P+Q\le U_1,\qquad V_0\le P-Q\le V_1.
$$

Set $u=P+Q$, $v=P-Q$. The inverse map gives integer $P,Q$ exactly
when $u,v$ have the same parity. Moreover,

$$
 4(\alpha PQ+\beta P+\gamma Q+\delta)
 =\alpha u^2+2(\beta+\gamma)u
  -\alpha v^2+2(\beta-\gamma)v+4\delta.
$$

For each of the two parities, the character sum therefore factors into
one sum over the supplied $u$ interval and one over the supplied $v$
interval, using modulus $4M$. Four quadratic sums acquire the full
complex entry. Each factor is bounded by its interval length; the
extra precision needed for the two products is linear in the endpoint
bit lengths. No enumeration of the diamond's points is needed. Section
227 supplies the more general constructor for prefix intersections.

A triangular domain has a separate exact real-part contraction. For
$C\ge0$ put

$$
 T_C^+(\tau)=\sum_{\substack{P,Q\ge1\\P+Q\le C}}
                   \chi_M(\tau PQ),\qquad
 A_C=\sum_{k=0}^{\lfloor C/2\rfloor}\chi_M(\tau k^2),\qquad
 B_C=\sum_{k=0}^{\lfloor(C-1)/2\rfloor}
                         \chi_{4M}(\tau(2k+1)^2).
$$

The last sum is empty at $C=0$. Then

$$
                 \Re T_C^+=|A_C|^2+|B_C|^2-\Re A_C-C.
$$

To see this, the same coordinate map turns the nonnegative triangle
into $0\le u\le C$, $-u\le v\le u$, with equal parity. For each
parity class $E$, writing $z_u=\chi_{4M}(\tau u^2)$ gives

$$
 2\Re\sum_{\substack{u,v\in E\\v\le u}}z_u\overline{z_v}
       =\left|\sum_{u\in E}z_u\right|^2+|E|.
$$

The positive and negative $v$ values pair. The even class counts
$v=0$ twice and requires subtracting $\Re A_C$. The nonnegative
triangle consequently has constant term $C+1$ in this formula.
Removing its $2C+1$ axis points gives the displayed positive-triangle
identity. Approximating $A_C,B_C$ with
$b+O(\log(C+2))$ guard precision acquires this real entry to error
$2^{-b}$ in polynomial bit work. Subtraction acquires a supplied
diagonal strip $C_0<P+Q\le C_1$ at the same polynomial scale.

The [finite triangle identity](../notes/quadratic-triangle-character-formalization.md)
is Lean-checked in its division-free, opposite-frequency form, including
the actual index equivalence and even/odd layer reindexing. Complex
specialization and the analytic acquisition and precision bounds above
remain ordinary proofs.

The [complete polygon derivation](../notes/quadratic-polygon-character-acquisition.md)
also treats $aP+bQ\le C$ for positive coprime integer weights. The
coordinate map $u=aP+bQ$, $v=aP-bQ$ retains an involution on
$2ab$ residue classes. Acquiring and pairing those progression sums
costs $O(ab)$ times a polynomial in the binary input and accuracy.
This gives a polynomial bound for polynomially bounded $ab$; the
residue count is not removed by writing the weights in binary. The
different construction in Section 227 removes this numerical dependence.

The coefficient needed for factoring is still a separate aggregate.
If $M>N+\lfloor C^2/4\rfloor$, character orthogonality gives

$$
 \frac2M\sum_{\tau=0}^{M-1}
       \cos(2\pi\tau N/M)\,\Re T_C^+(\tau)
 =\#\{(P,Q):P,Q\ge1,\ P+Q\le C,\ PQ=N\}.
$$

The factor two removes the half introduced by taking real parts, and
the modulus guard excludes the reflected coefficient at $-N$.
For distinct primes $N=pq$, subtracting the two known trivial-pair indicators leaves
$2[p+q\le C]$. Its exact evaluation would locate $p+q$ by binary
search and then recover the factors from $X^2-(p+q)X+N$.
Weighted triangles give the corresponding threshold for
$\min(ap+bq,aq+bp)$ after subtracting their known trivial terms.
The construction above acquires each frequency entry. A polynomial
bound for the complete threshold evaluation remains to be proved.

## 227. Quadratic character sums on arbitrary rational polygons

There is now a uniform constructor for all the planar quadratic entries
used above. Let $\mathcal P$ be a bounded convex rational polytope in
$\mathbb R^2$, given by its complete list of rational linear inequalities,
and let $Q$ be a rational polynomial of degree at most two. For every
integer $b\ge0$, a deterministic algorithm approximates

$$
 Z(\mathcal P,Q)=\sum_{x\in\mathcal P\cap\mathbb Z^2}e^{2\pi iQ(x)}
$$

to absolute error $2^{-b}$ in time and space polynomial in the total
binary input length plus $b$. Empty sets, points and segments are
included. The weights and translations of a triangle enter through
their binary lengths, as do any additional prefix inequalities.

The first ingredient is an approximation of an integer interval mask
on the whole lattice. If $l\le h$, the construction gives rational
parameters and polynomially many terms

$$
 g(x)=\sum_\nu(u_\nu x+v_\nu)e^{-\pi\gamma_\nu(x-\mu_\nu)^2},
 \qquad \gamma_\nu>0,
 \qquad \sum_{x\in\mathbb Z}|g(x)-[l\le x\le h]|\le\epsilon.
$$

Its cost is polynomial in the endpoint lengths and $\log(1/\epsilon)$.
Here is why a long interval does not require a long list. Set
$L=l-1/2$, $H=h+1/2$, $R=h-l+1$, and

$$
 W_s(x)=\frac1s\int_L^H e^{-\pi(x-u)^2/s^2}\,du.
$$

At a sufficiently small dyadic width $s_0$, every integer is at least
half a unit from the two boundaries, so the total smoothing error is
exponentially small in $s_0^{-2}$. Double the width until
$R\le s_J<2R$, and retain the identity

$$
 W_{s_0}=W_{s_J}+\sum_{j<J}(W_{s_j}-W_{2s_j}).
$$

There are only logarithmically many scales. Each adjacent difference
is the difference of two integrals of $y e^{-\pi t^2y^2}$ over
$1/2\le t\le1$. The coarse term is a translated Gaussian integral on
$[-1/2,1/2]$. Rational interpolation on fixed short subintervals gives
geometrically decreasing quadrature error with a Gaussian envelope.
The envelope is summable on the entire integer line. Taking interpolation
degree $O(\log(1/\epsilon)+\log(R+J+2))$ therefore bounds the total
error. The coarse term is essential: it retains the interval's mass.
All nodes, weights and Gaussian parameters are rational, with polynomial
bit lengths. The [mask proof](../notes/gaussian-mask-quadratic-acquisition.md)
gives the explicit interpolation and lattice-error constants.

For a fixed number $q$ of facets, multiply the facet masks and two
coordinate masks for a containing integer box. If the box has side
cardinalities $R_x,R_y$ and each one-dimensional error is at most
$\delta\le1$, the total error is at most

$$
 \delta(R_x+R_y+\delta)
 +q\delta(1+\delta)^{q-1}(R_x+\delta)(R_y+\delta).
$$

The coordinate masks control the infinite sum even when a facet form
has infinitely many lattice points in one fiber. Choosing $\delta$
with $O(\log R_x+\log R_y+b)$ additional accuracy bits suffices.
The [finite product and coordinate error identities](../notes/finite-mask-product-error-formalization.md)
are Lean-checked; the infinite summability and analytic construction
remain ordinary proofs.

Expanding these masks gives polynomially many terms
$p_\nu(x)e^{-\pi R_\nu(x)}e^{2\pi iQ(x)}$. Their polynomial degrees
are at most $q+2$. Each $R_\nu$ is an explicit positive rational sum
of squared affine forms; its quadratic matrix is positive definite
because the two coordinate Gaussians are present. Coefficients may
be large, but their binary lengths and the required guard precision
are polynomially bounded.

The second ingredient evaluates each such infinite Gaussian sum.
Complete the squares as
$R(x)=(x-\mu)^TG(x-\mu)+\eta$, where $G>0$ and $\eta\ge0$.
For $\tau=X+iG$ and $z=v+iy$, use the normalized theta function

$$
 \Theta(z,\tau)=e^{-\pi y^TG^{-1}y}
       \sum_{m\in\mathbb Z^2}e^{\pi i m^T\tau m+2\pi i m^Tz}.
$$

Its individual term magnitudes are centered Gaussians. Keeping this
normalization avoids constructing large real exponentials merely to
cancel them later. The period-reduction theorem of
[Kieffer, Section 4.1, Theorem 4.3 and Lemmas 4.4–4.6](https://arxiv.org/pdf/2010.10094)
gives polynomial work and logarithmic height bounds for the required
integer symplectic transformations. Exact rational replay retains the
original input. At the final period, a checked relaxed-domain condition
implies $\Im\tau>\tfrac14I$.

Basis changes and symmetric translations preserve $\Theta$ after the
explicit integer or half-integer argument changes. Partial Poisson
summation in the first coordinate, with $t=\tau_{11}$, gives

$$
 \Theta(z,\tau)=(-it)^{-1/2}
       e^{-\pi i\Re(z_1^2/t)}\Theta(z',\tau').
$$

The square root is the principal branch on the right half-plane.
The remaining factor has modulus one. The complete rational updates,
fixed generator words, height bounds and precision accounting appear
in the [Gaussian evaluation proof](../notes/rational-gaussian-theta-acquisition.md).
At the reduced period, enumerate around the exact rational Gaussian
center. A square of radius $O(\sqrt{b+\mathrm{poly}(\mathcal L)})$
has a sufficiently small omitted tail, so only polynomially many points
are evaluated. Fixed-degree polynomial weights follow from real finite
differences in $z$, with the Gaussian moment bounds paying for their
step sizes and cancellation. This establishes the claimed polynomial
bit cost for every expanded term.

Finally, a growing facet list does not require multiplying all its
masks. Compute the rational vertices and triangulate. For cyclically
ordered vertices $v_0,\ldots,v_{r-1}$, the exact closed-set identity is

$$
 [\mathcal P]=\sum_{i=1}^{r-2}[\mathrm{conv}(v_0,v_i,v_{i+1})]
              -\sum_{i=2}^{r-2}[[v_0,v_i]].
$$

The subtracted segments remove the duplicated internal spokes,
including their common endpoint. Each piece has a fixed number of
facets. There are $O(r)$ pieces of polynomial binary size; adding
$O(\log(r+1))$ accuracy bits pays for their signed sum. Points and
segments are handled directly. This completes the polygon theorem.

The acquired operation now includes arbitrary supplied polygonal
intersections and full complex translated or weighted triangles.
Its proof is an ordinary analytic and bit-complexity proof supported
by the stated finite Lean identities. The final frequency aggregate
still requires another argument: its joint phase contains $\tau PQ$,
which is cubic. Polynomial evaluation of the quadratic entries does
not supply that aggregate or its expected acquisition cost.

A useful precise next target has only constant requested accuracy.
For $T=2^n>N$ and an integer interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$, put

$$
 H_N(I)=\sum_{P\in I}\sum_{Q=1}^{T-1}
                     e^{-\pi(n+4)(PQ-N)^2}.
$$

Only $(p,q)$ can have zero defect in this box. Every other integer
defect has square at least one, so
$0\le H_N(I)-[p\in I]<T^2e^{-\pi(n+4)}<1/16$.
An approximation within $1/8$ therefore gives the exact count by
rounding; $O(n)$ interval bisections recover the factor. The
[squared-product reduction](../notes/squared-product-gaussian-target.md)
constructs the coordinate masks and proves their complete error bound.
Each resulting Gaussian term has the additional nonnegative square
$(n+4)(PQ-N)^2$. Its evaluation is the specific new operation required
here, and remains open. Gaussian Fourier inversion expresses it as an
integral of the acquired entries, but does not yet bound the joint work.

## 228. What a shared Fourier refinement must evaluate

Poisson summation already appears inside the theta constructor. A theta
chart is a chosen integer symplectic transformation: it rewrites the
same lattice sum using basis changes, phase changes and Gaussian Fourier
duality. This makes a supplied quadratic entry cheap. The finite Fourier
transform that selects its product coefficient is a further operation.
Its radix-two structure can be retained exactly.

Let $I_o$ be the odd integers in a requested interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$, let $a=|I_o|$, and set
$T=2^n>N$. Empty intervals are immediate. Otherwise take
$h=\lceil\log_2\max I\rceil$, $J=n+h$ and $M=T2^h$.
For $e(t)=\exp(2\pi it)$, define

$$
 F(t)=e(-Nt)\sum_{P\in I_o}\sum_{0\le Q<T}e(tPQ)
     =\sum_{0\le m<M}a_m e((m-N)t).
$$

Here $a_m$ counts the original product occurrences, including repeats.
The modulus exceeds both $N$ and every product in the box, so
$a_N=[p\in I]$. For $0\le j\le J$, define

$$
 U_j(t)=2^{-j}\sum_{r<2^j}F(t+r/2^j)
       =\sum_{2^j\mid m-N}a_m e((m-N)t).
$$

Splitting the finer grid into its even and odd points gives

$$
 U_{j+1}(t)=\frac{U_j(t)+U_j(t+2^{-(j+1)})}{2},
 \qquad U_0(t)=F(t),\qquad U_J(t)=a_N.
$$

Put $C_j=U_j(0)$ and $D_j=U_j(2^{-(j+1)})$. Then
$2C_{j+1}=C_j+D_j$. The
[finite congruence and odd-frequency identities](../notes/fourier-alias-refinement-formalization.md)
are Lean-checked without dividing by the modulus. Their proofs retain
the actual integer defects $PQ-N$, including negative defects and
repeated products, and derive the odd packet by geometric cancellation.
The complex specialization and the work bounds here are ordinary.

For $j\le n$, the full $Q$ interval contains $T/2^j$ copies of every
residue modulo $2^j$. Since $P$ is odd,

$$
 C_j=aT/2^j,\qquad D_j=0\quad(0\le j<n).
$$

Thus these initial packet values are acquired. This does not acquire
the whole shifted function $U_j(t)$. The first remaining packet is
explicit. Write

$$
 q_0(P)=[NP^{-1}]_T,\qquad b(P)=\frac{Pq_0(P)-N}{T}.
$$

Because $0<N<T$ and $0<q_0<T$, the integer $b(P)$ satisfies
$0\le b(P)<P$. Therefore

$$
 U_n(t)=\sum_{P\in I_o}e(Tb(P)t),\qquad
 D_n=\sum_{P\in I_o}(-1)^{b(P)},\qquad
 C_{n+r}=\#\{P\in I_o:2^r\mid b(P)\}.
$$

After $h$ further refinements only $b(P)=0$ remains. The logarithmic
number of refinements is established; their joint evaluation cost is
not supplied by the recurrence.

A random shift of a small grid has an exact statistical cost to address.
Let $S$ be a power of two dividing $M$, let $R=M/S$, and draw $\tau$
uniformly modulo $R$. The shifted average is

$$
 Z_S(\tau)=\frac1S\sum_{r<S}F(\tau/M+r/S)
          =\sum_{r\bmod R}b_r e(r\tau/R),
 \qquad b_r=a_{[N+Sr]_M}.
$$

Finite character orthogonality gives

$$
 \mathbb E Z_S=a_N,\qquad
 \mathbb E|Z_S-a_N|^2=\sum_{r\ne0}b_r^2,
 \qquad
 \mathrm{Var}(\Re Z_S)=\frac14\sum_{r\ne0}(b_r+b_{-r})^2.
$$

For $S\le T$, the same complete-period count gives
$\sum_r b_r=aT/S$. Since the coefficients are nonnegative integers
and $a_N\in\{0,1\}$,

$$
 \mathbb E|Z_S-a_N|^2\ge aT/S-a_N,
 \qquad
 \mathrm{Var}(\Re Z_S)\ge\tfrac12(aT/S-a_N).
$$

This is a fixed-input variance bound for the specified shifted-grid
estimator. If it acquires its $S$ entries separately, their count times
the complex variance is at least $aT-Sa_N$. It is not a lower bound for
all sampling procedures, shared controls or Fourier algorithms.

Ordinary FFT arithmetic shares a grid's operations, but the present
full grid still has numerical width $M$. A sparse-spectrum premise is
also unavailable: one nonempty $P$ row already supplies $T$ distinct
product indices, while the requested coefficient is at most one.
The [shared Fourier construction target](../notes/fft-shared-product-readout.md)
is therefore a representation that evaluates the reached correlated
averages with polynomial total work, or a changed randomized contraction
with a proved useful cost-to-success law. The finite refinement is
correct; the required bound on its acquired states remains open.

## 229. Acquired controls for the product Fourier readout

The Fourier sampler admits an explicit control whose mean is known and
whose values are acquired in polynomial bit work. It reduces the raw
broad-prefix variance, although its complete factoring bound is still
worse than the existing algorithms. A finer polygonal construction then
gives a deterministic tradeoff between the number of pieces and the
Fourier grid width. Both constructions keep the original target pair.

First partition the odd values of $P$ in the requested interval $I$
into dyadic bands $A\le P<2A$. In each band retain only

$$
 \left\lceil\frac N{2A}\right\rceil
       \le Q\le\left\lfloor\frac NA\right\rfloor,
$$

intersecting these ranges with the original box. There are $O(n)$
rectangles with disjoint $P$ ranges. If $PQ=N$, then
$N/(2A)<Q\le N/A$, so the target remains. Every retained product
satisfies $N/2\le PQ<2N$. The discarded region therefore has zero
target Fourier coefficient. Its entry, and the retained entry, are
acquired by the quadratic rectangle constructor. Oddness is retained
by substituting $P=2u+1$.

This preservation concerns the ordinary Fourier coefficient, or the
original grid with no product aliases. Only after restricting the
region do we use the smaller safe modulus $M=2T>2N$. The discarded
part need not have zero mean on this smaller grid. Nor does the clipped
$Q$ range retain the earlier complete-period proof of the first $n$
zero packets. Those identities cannot be combined with this control
without acquiring the corresponding corrections.

Let $r_m$ count retained product pairs, and let $Y$ be their target-phased
character sum at a uniform frequency modulo $M$. Orthogonality gives
$\mathbb EY=r_N=C_N(I)$ and $\mathbb E|Y|^2=\sum_m r_m^2$.
The latter is the number of ordered collisions $PQ=RS$.
Each positive collision has the explicit parameters

$$
 g=\gcd(P,R),\quad b=P/g,\quad c=R/g,\quad d=Q/c,
 \qquad
 P=gb,\quad Q=cd,\quad R=gc,\quad S=bd.
$$

Indeed $\gcd(b,c)=1$ and $bQ=cS$, which imply $c\mid Q$ and
$b\mid S$. Reconstruction makes this map injective, and the common
product is $gbcd$. Thus, for $X=2N$,

$$
 \sum_m r_m^2
 \le\#\{(g,b,c,d)\in\mathbb Z_{>0}^4:gbcd\le X\}
 \le X\left(\sum_{j=1}^{X}\frac1j\right)^3
 \le X(1+\ln X)^3.
$$

For the middle bound, fix $g,b,c$, count at most $X/(gbc)$ choices of
$d$, and extend each of the other ranges to $[1,X]$. Consequently both
the complex centered second moment and the real variance are at most
$2N(1+\ln(2N))^3$. This holds for every fixed input and every requested
prefix; no distribution on primes is assumed.

The [gcd constructor, decoder and finite collision injection](../notes/product-collision-parameters-formalization.md)
are Lean-checked. The harmonic estimate and the analytic variance and
work arguments remain ordinary proofs. The finite four-factor set is
used for counting; the algorithm does not enumerate it.

One sample evaluates $O(n)$ acquired rectangles. Error at most
$1/(32B)$ per entry, where $B$ is the nonempty piece count, gives a
pathwise sample error at most $1/32$. Empty lists return zero.
Chebyshev averaging with the public bound $V_N=2N(n+2)^3$ uses
$\lceil64V_N/\delta\rceil$ samples to recover a count with failure
probability at most $\delta$. Choosing $\delta=1/(4n)$ along the at most
$n$ bisections gives a correct factor with probability at least $3/4$
per complete pass. Verification and fresh restarts give expected
$O(N\,\mathrm{poly}(n))$ bit work, including numerical precision and
failed passes. The [full control proof](../notes/dyadic-product-band-control.md)
contains this accounting. On a prefix of width $\Theta(\sqrt N)$, it
replaces the raw sampler's $\Omega(N^{3/2})$ real variance by a proved
$O(N\log^3N)$ upper bound. This is a gain for that sampler, not a new
best factoring bound.

A finer construction reduces the Fourier modulus itself. Fix an integer
$K\ge1$ and divide each dyadic band into $K$ rational subintervals
$[a,b)$ of width $A/K$. Put $c=(a+b)/2$ and retain the lattice polygon

$$
 a\le P<b,\qquad
 \frac{N(2c-P)}{c^2}\le Q\le\frac{N(a+b-P)}{ab},
$$

together with the original prefix, oddness and box restrictions. These
are linear inequalities in $P,Q$. On the hyperbola $Q=N/P$, the lower
line is tangent and the upper line is a secant, so every target pair
remains. The half-open intervals assign each integer $P$ to one piece;
their integer bounds are $\lceil a\rceil\le P\le\lceil b\rceil-1$.

The exact identities

$$
 P\frac{N(2c-P)}{c^2}
     =N\left(1-\frac{(P-c)^2}{c^2}\right),
 \qquad
 P\frac{N(a+b-P)}{ab}
     =N\left(1+\frac{(P-a)(b-P)}{ab}\right)
$$

show that every retained pair satisfies

$$
                  |PQ-N|\le H=\frac{N}{4K^2}.
$$

Here $c\ge A$, $ab\ge A^2$, and each numerator is at most
$(b-a)^2/4$. Choose the smallest power of two $m>H$. Then a retained
integer defect divisible by $m$ must be zero. The normalized $m$-point
Fourier sum therefore returns the exact prefix count, even when
$m<N$. This uses the centered defect bound, rather than a bound on
the original product sizes.

There are $O(nK)$ acquired polygons and
$m=O(1+N/K^2)$ frequencies. Each input has $O(n+\log K)$ bits.
Approximating each entry to accuracy proportional to the reciprocal
piece count and taking the normalized average recovers the integer by
rounding. The resulting deterministic query cost is

$$
             O\bigl((K+N/K)\,\mathrm{poly}(n+\log K)\bigr).
$$

The [collar construction](../notes/tangent-secant-fourier-collars.md)
pays for all pieces, frequencies, boundary conventions and precision.
Optimizing this certified tradeoff gives $\sqrt N\,\mathrm{poly}(n)$,
which also does not improve the existing factoring bound. It identifies
the work that a further tensor or FFT construction must share: the
Cartesian product of the polygon list and the frequency grid in this
Fourier implementation. The next section gives a cheaper readout by
counting and selecting the retained lattice points directly.

## 230. Reusing collar counts to select integer candidates

The collars from Section 229 also admit an exact count at frequency zero.
Let $\mathcal C_K(I)$ be their disjoint union and put
$M=|\mathcal C_K(I)|$. Each piece is a rational polygon with a constant
number of facets. Its lattice-point count, including any further
coordinate-interval restrictions, is computable in polynomial bit work.
An elementary construction splits the source interval at the intersections
of the affine bounds and sums the resulting rational floors by the
Euclidean algorithm. No Fourier grid is required for this operation.

For each piece, bisect its integer coordinate ranges and count the two
children. Discard children of count zero. After $O(n)$ cuts along a path,
a nonempty leaf is a single physical pair $(P,Q)$, whose product can be
checked exactly. At any depth, distinct nonempty nodes contain distinct
candidate points. Consequently all visited nodes number
$O(nK+nM)$, including the original piece list and empty-child tests.
Generate the pieces sequentially and discard each emitted pair after its
test. The resulting deterministic work and storage bounds are

$$
 W(N,I,K)=O\bigl((K+M)\,\mathrm{poly}(n+\log(K+1))\bigr),
 \qquad
 S(N,I,K)=\mathrm{poly}(n+\log(K+1)).
$$

For any prefix this enumerates all its possible target pairs, so it also
decides a zero count. For the full interval
$I=[2,\lfloor\sqrt N\rfloor]$, it must find the unique pair $(p,q)$.
The counts used to prune the search are acquired by the explicit polygon
routine; no factor-prefix oracle is assumed.

The number of retained points has a useful arithmetic bound. Write
$h=\lfloor N/(4K^2)\rfloor$. The map

$$
                  (P,Q)\longmapsto(PQ,P)
$$

is injective on positive pairs: from $(m,d)$ its inverse is $(d,m/d)$.
Every image has $N-h\le m\le N+h$ and $d\mid m$. Thus, writing
$\tau(m)$ for the number of positive divisors of $m$,

$$
 M\le\sum_{m=N-h}^{N+h}\tau(m)
   \le(2h+1)\max_{1\le m\le2N}\tau(m).
$$

The [actual divisor encoding and finite cardinality bound](../notes/product-window-candidates-formalization.md)
are Lean-checked. The divisor sets are used in this proof; the algorithm
does not construct them or factor the neighboring integers.

For every fixed $\varepsilon>0$, the elementary divisor bound is
$\tau(m)\le C_\varepsilon m^\varepsilon$. To see this, split the prime
factors at $2^{2/\varepsilon}$. The exponents at larger primes contribute
at most $m^{\varepsilon/2}$, since $a+1\le2^a$. There are only a fixed
number of smaller primes; their contribution is a fixed power of
$1+\log m$, bounded by another constant times $m^{\varepsilon/2}$.
It follows uniformly for the present candidates that

$$
 W(N,I,K)
 =O\left(\left[K+\left(1+\frac{N}{K^2}\right)N^{o(1)}\right]
                   \mathrm{poly}(n+\log(K+1))\right).
$$

Taking the public integer $K=\lceil N^{1/3}\rceil$ gives
$N^{1/3+o(1)}$ work. This improves the previous
$\sqrt N\,\mathrm{poly}(n)$ collar readout, but does not improve the
existing selector or global factoring bounds. It remains exponential
in the input length.

The same counts support an expected-work version. Order the $M$ points
first by piece and then lexicographically. A uniform rank can be decoded
by count-guided coordinate bisections. On the full interval, the exact
test $PQ=N$ succeeds with probability $1/M$, so independent draws need
mean $M$ trials. Preparation is retained between draws. To pay for access
to a large piece list even on a sequential machine, draw and sort a batch
of $M$ ranks, then merge it with the stored prefix counts in one scan.
A batch succeeds with probability
$1-(1-1/M)^M\ge1-e^{-1}$ and costs
$O((K+M)\,\mathrm{poly}(n+\log(K+1)))$ in expectation, including
uniform-rank rejection sampling. Fresh batches preserve the same expected
bound. The [complete counting and sampling proof](../notes/collar-candidate-readout.md)
contains the floor-sum algorithm and the access accounting.

The remaining polynomial-time construction must reduce this total
acquisition or select useful candidates more efficiently. The displayed
bound alone cannot do so by adjusting $K$; its two numerical scales
balance at the cube-root scale. This is a statement about the proved
construction, not a lower bound against other ways to share its data.

## 231. Adaptive collars and collective resolution on a line

Refinement should discard an empty piece as soon as its exact count is
known. A stronger simplification is available when all its integer points
are collinear: the whole piece can be resolved without enumerating them.
We first make the collar family nested. On $[a,b]$, use

$$
 L_c(P)=\frac{N(2c-P)}{c^2},\qquad
 U_{a,b}(P)=\frac{N(a+b-P)}{ab},\qquad
 \max\{L_a(P),L_b(P)\}\le Q\le U_{a,b}(P).
$$

Every point with $PQ=N$ is retained. For an interior cut $a<m<b$, each
child collar lies in the parent: on the left, $L_m\ge L_b$ and
$U_{a,m}\le U_{a,b}$; on the right, $L_m\ge L_a$ and
$U_{m,b}\le U_{a,b}$. Half-open source intervals assign common integer
endpoints once. These boundary comparisons, target retention and the
defect bound $|PQ-N|\le N(b-a)^2/(4ab)$ are
[Lean-checked](../notes/endpoint-tangent-collars-formalization.md).

Count a piece by the exact floor-sum algorithm of Section 230. If its
count is zero, discard it. If it is one, recover and test that point.
Otherwise recover two distinct ranked points and form their integer line
$AP+BQ=C$, with $(A,B)\ne(0,0)$. Count the intersection of the piece
with this line. Equality with the original count proves that every
candidate lies on the line. Both this equality constraint and coordinate
cuts preserve the acquired rational-polygon counting problem.

When $A$ or $B$ is zero, a coordinate is fixed and exact division resolves
the target. Otherwise every target point on the line satisfies

$$
 AP^2-CP+BN=0,
 \qquad (2AP-C)^2=C^2-4ABN.
$$

An integer-square-root test and divisibility tests therefore produce at
most two possible values of $P$. Check their cofactors, original masks
and products. This either finds the factor or discards the entire
collinear candidate set. The
[line equations and vertex-area identity](../notes/collar-line-readout-formalization.md)
are Lean-checked; the exact counting and square-root algorithm are
ordinary arithmetic constructions. Only pieces containing noncollinear
integer points need further subdivision.

The closed endpoint collar is the triangle with vertices

$$
 (a,N/a),\qquad
 \left(\frac{2ab}{a+b},\frac{2N}{a+b}\right),\qquad
 (b,N/b).
$$

Its area is $N(b-a)^3/(2ab(a+b))$. In a dyadic band $[A,2A)$,
subintervals of width $A/K$ thus have area at most $N/(4K^3)$.
Three noncollinear integer points span a triangle of area at least
$1/2$, since their doubled area is a nonzero integer determinant.
Consequently every piece is collinear, or empty, once
$K\ge\lceil N^{1/3}\rceil$. Dyadic refinement reaches this scale after
$O(n)$ levels and visits at most $O(nN^{1/3})$ pieces. Each piece costs
polynomial bit work, including the line test and collective resolution.
Depth-first traversal uses polynomial working space. The resulting
deterministic bound is

$$
                         O(N^{1/3}\,\mathrm{poly}(n)).
$$

The [adaptive construction](../notes/adaptive-collar-refinement.md)
also records the actual visited-node bound: empty and collinear regions
stop early, so no global fine grid is constructed. The area argument
replaces the divisor-growth estimate in this bound. It does not improve
the stronger selector baseline.

Random local widths admit an exact calculation. Let a current piece
contain a fixed point $(P,Q)$, put $d=PQ-N$, and choose a shifted grid
of cell width $w\le P/2$. Intersect each new endpoint collar with the
old piece. For a continuous uniform shift, write

$$
 r=\frac{2\sqrt{N|d|}}{Qw}.
$$

The point's survival probability is

$$
 \begin{cases}
 1,&d=0,\\
 \sqrt{\max\{0,1-r^2\}},&d>0,\\
 \max\{0,1-r\},&d<0.
 \end{cases}
$$

These formulas follow directly from the secant and the two tangent
inequalities, under the inherited bound $|d|\le N/4$. A finite equally
spaced grid of $G$ offsets changes each probability by at most $2/G$.
Choose a power of two $G\ge32M$, where $M$ is the current acquired
count. This needs only $O(n)$ random bits and makes the conditional
expected sum of child counts, before leaf resolution, differ from the sum
of the displayed survival probabilities by at most $1/16$.
Correlations between points are retained:
linearity of expectation is sufficient for this identity.

The [finite random-refinement construction](../notes/random-offset-collar-refinement.md)
uses $w$ equal to half the current source width, creates at most three
children, and pays for all old constraints, counts and discarded pieces.
It preserves the target on every seed. A size-class argument and one
extra refinement of narrow boundary pieces give the same
$O(N^{1/3}\,\mathrm{poly}(n))$ bound on every seed.

Let $V_N$ denote its actual number of visited pieces, including empty
ones. Its exact arithmetic and bounded description lengths give

$$
             \mathbb E[W_N]\le\mathrm{poly}(n)\,(1+\mathbb E[V_N]).
$$

Thus the expected-time question is now about the adaptive tree's total
size, especially the pieces whose integer points remain noncollinear.
The one-point survival law is proved; a polynomial bound for this
expected branching has not followed from it. Near-zero defects can
survive with probability close to one, and reductions in point mass do
not by themselves count the work needed to resolve all surviving pieces.

## 232. Coarse caps and a correlated noncollinearity readout

The local refinement law must be tested against the actual geometry.
Consider a full band $[A,2A)$ below $\lfloor\sqrt N\rfloor$ and an
assigned interval $[a,b)$ within it. Every retained tangent lies below
$N/x$. Every ancestral secant dominates the secant $U_{a,b}$ on the
assigned interval. Thus the entire upper cap

$$
             a\le x<b,\qquad N/x\le y\le U_{a,b}(x)
$$

survives all previous masks, including clipped random-grid cells.
Temporary cuts used to unrank points or test a line do not become
pruning constraints. The original integer source and cofactor bounds
are still imposed.

If $b-a\ge16\sqrt A$, choose an odd integer $P$ within distance one
of the midpoint. Both $P,P+2$ lie strictly inside the interval, and

$$
 U_{a,b}(P+2)-N/P
 \ge\frac{N((b-a)^2-4-64A)}{32A^3}>2.
$$

Consequently $Q=\lceil N/P\rceil$ gives four retained integer points
$(P,Q),(P,Q+1),(P+2,Q),(P+2,Q+1)$. They satisfy the box restrictions;
three have determinant $2$. A piece this wide cannot be an affine leaf.
The terminal intervals in a completed band tree must therefore number
more than $\sqrt A/16$, independently of the chosen offsets.

This also yields a fixed-input expected lower bound for a specified
search order. Let $V$ be the largest power of two at most
$\lfloor\sqrt N\rfloor$. Of the full bands $[V/4,V/2)$ and $[V/2,V)$,
at least one does not contain the smaller factor. A uniform root
permutation places that false band before the target root with
probability $1/2$. If roots are completed one at a time and only a
verified target $PQ=N$ stops the search, the false band must be
resolved on that event. The expected visited-piece count is therefore
at least $N^{1/4}/(32\sqrt8)$ for sufficiently large $N$.
Source-ascending root order also forces completion of a false balanced
band whenever $p>\lfloor\sqrt N\rfloor/2$.

The [full cap and ordering proof](../notes/coarse-collar-noncollinearity.md)
is ordinary. It rules out polynomial expected work for this particular
root-order and exit policy. It does not cover other early-search laws,
additional factor-producing tests, or collective resolution of
noncollinear pieces. Altering the offset distribution alone cannot
remove the completed-band invariant.

To study the joint geometry, we can acquire more than the point count.
For the actual integer set $S$ in one piece, let
$M_{rs}=\sum_{(P,Q)\in S}P^rQ^s$ and form

$$
 \Gamma(S)=\det
 \begin{pmatrix}
 M_{00}&M_{10}&M_{01}\\
 M_{10}&M_{20}&M_{11}\\
 M_{01}&M_{11}&M_{02}
 \end{pmatrix}.
$$

For each three-element subset $E$ of $S$, let $\Delta(E)$ be its signed
integer triangle determinant. Its sign depends on an ordering, but
its square does not. Finite determinant expansion gives

$$
                   \Gamma(S)=\sum_{\substack{E\subseteq S\\|E|=3}}
                                            \Delta(E)^2.
$$

Thus $\Gamma$ is a nonnegative integer, and $\Gamma=0$ exactly when
every actual triangle determinant vanishes. Two distinct points then
determine the common line for the existing collective resolver.
The six-moment formula, ordered-triple identity and common-line
reconstruction are [Lean-checked](../notes/collar-gram-volume-formalization.md).
The formal identity uses all ordered triples and reads
$6\Gamma=\sum\Delta^2$; repeated indices have zero determinant.

All six moments have polynomial acquisition cost. After splitting the
polygon into its affine row intervals, they reduce to the ten mixed
floor sums

$$
 F_{r,s}(\ell,m,a,b)=\sum_{i<\ell}i^r
                      \left\lfloor\frac{ai+b}{m}\right\rfloor^s,
 \qquad r+s\le3.
$$

Signed quotient removal preserves this fixed set of degrees. After
handling $\ell=0$, assume $\ell>0$, $0<a<m$, $0\le b<m$, and put
$y=\lfloor(a(\ell-1)+b)/m\rfloor$ and
$g(t)=\lfloor(mt+m-b+a-1)/a\rfloor$. If $s>0$, horizontal layer
counting gives the exact reciprocity

$$
 F_{r,s}=P_r(\ell)y^s-
     \sum_{t<y}\big((t+1)^s-t^s\big)P_r(g(t)),
$$

where $P_r$ is the ordinary power-sum polynomial. The right-hand
polynomial has total degree at most $r+s$. One recursive ten-entry
vector supplies every term, and the moduli follow Euclid. The
[moment construction](../notes/collar-gram-refinement.md)
pays for coefficient lengths, exact divisions and the entire recursion.
It does not enumerate the candidate points or triples.

The shared random offset also gives an exact correlated law. For a
fixed triple, let $x_0$ be its smallest source coordinate, let
$t_i=P_i-x_0$, and put $s=\max_i t_i$. If $s\ge w$, the points
cannot share one half-open child cell. Otherwise, writing $I_i$ for
the one-point allowed interval derived in Section 231, their common
retention event is

$$
             u\in J_E=[0,w-s)\cap\bigcap_i(I_i-t_i).
$$

It is one interval, including the same-child restriction. Its
continuous probability is $p_E=|J_E|/w$; its finite $G$-offset
probability $p_{E,G}$ differs by at most $2/G$. Therefore

$$
 \mathbb E\left[\sum_c\Gamma(S_c)\mid\text{history}\right]
     =\sum_{\substack{E\subseteq S\\|E|=3}}\Delta(E)^2p_{E,G}.
$$

Choosing a power of two $G\ge32\max\{|S|,\Gamma(S)\}$ makes the
continuous-reference error at most $1/16$ for both the point-count
and Gram laws. Since $\Gamma(S)<4T^{10}$, this still needs only
$O(n)$ random bits. Parent and drawn-child moments are acquired by
the proved floor-sum construction. The weighted triple mean itself
has not been jointly acquired or given a useful branching bound.

This provides an exact statistic for testing collective refinements.
It does not evade the coarse-cap result: under uniform root order
and the same affine-only exit rule, the modified finite offset policy
still has the stated lower bound. The next faster construction needs
an operation that resolves or combines such noncollinear regions
without paying for their complete separate exploration.

## 233. Joint Gram acquisition across a fixed polygon

The Gram statistic can be acquired across many pieces at once when
they share a fixed rational polygon. Let $S$ be its integer points with
$1\le P,Q<T=2^n$ and $P$ odd. Supply a rational $a$, a rational $w>0$ and a positive
integer $K$ in binary, and define

$$
 S_j=\{(P,Q)\in S:a+jw\le P<a+(j+1)w\},\qquad 0\le j<K.
$$

For every integer range $0\le l\le r\le K$, we can compute

$$
                         A(l,r)=\sum_{j=l}^{r-1}\Gamma(S_j)
$$

in polynomial bit work in the complete binary input, including the
polygon facets and $T$. In particular the cost is polynomial in
$\log(K+1)$, without an initial loop through the numerical $K$ slabs.

To prove this, use seven integer variables
$(u_1,Q_1,u_2,Q_2,u_3,Q_3,j)$ and put $P_i=2u_i+1$.
Require each point to lie in the original polygon and box, impose
$l\le j<r$, and impose the same slab inequalities on all three points.
These constraints are affine because the polygon, $a$ and $w$ are
fixed. Clear positive denominators and decrease strict integer upper
bounds by one. The resulting bounded rational polytope $\mathcal P$
has the exact integer-point identity

$$
 6A(l,r)=\sum_{z\in\mathcal P\cap\mathbb Z^7}
 \big((P_2-P_1)(Q_3-Q_1)-(Q_2-Q_1)(P_3-P_1)\big)^2.
$$

Every admitted ordered triple has one common slab index. Repeated
points contribute zero. Signed integer division, the actual fiber Gram
sum, common-index aggregation and the linear slab encoding are
[Lean-checked](../notes/fixed-slab-gram-formalization.md).

The square has at most 36 terms before combining, each a signed
coefficient times a degree-four monomial in positive physical
coordinates. For each coordinate occurrence $x$ in a monomial,
introduce an independent integer $z_x$ satisfying $0\le z_x<x$.
The number of these auxiliary choices is exactly that monomial.
Thus a constant number of unweighted rational-polytope counts in
dimension at most eleven acquires the whole sum. Fixed-dimensional
lattice counting has polynomial binary-input cost; the
[full acquisition proof](../notes/fixed-slab-gram-acquisition.md)
gives the precise external ingredient and accounts for the construction.
There are fewer than $T^6$ base triples, each weight is less than
$T^4$, and each triple has at most one slab index. Output and
returned lifted-count lengths are therefore $O(n)$. The lattice
counter's internal rational data have polynomial length in the full input.

Nonnegativity now supports two joint operations. If $H$ slabs have
positive Gram value, bisecting index ranges and discarding zero totals
lists all of them in $O(1+H\log(K+1))$ polynomial-cost queries.
This is a bound in terms of the actual number of outputs, not an upper
bound on that number. Alternatively, when $A=A(0,K)>0$, draw an
exact uniform rank $R\in\{0,\ldots,A-1\}$ and descend by cumulative
left-range masses. This uses at most $\lceil\log_2K\rceil$ queries
and returns

$$
                            \Pr(j)=\frac{\Gamma(S_j)}{A}.
$$

Since $A\le\Gamma(S)<4T^{10}$, rank generation uses $O(n)$ bits
per draw and fewer than two draws in expectation. Hence this sampler
has polynomial expected total bit work for every fixed input.

This acquired probability law measures noncollinearity. A factor may
lie in a zero-Gram slab: width-one vertical slabs all have zero Gram
value, even when their union contains the factor pair. Skipping a zero
range therefore does not resolve the product equation there. Nor does
the linear encoding cover the changing indexed collars. For example,
the tangent at $c_j=a+jw$ requires
$Qc_j^2\ge N(2c_j-P)$, with a surviving $j^2Q$ term. A collective
factor readout must handle these remaining arithmetic constraints;
the fixed-polygon sampler alone supplies no success bound for it.

## 234. From complete covers to polynomial-weighted sampling

A complete low-degree cover of an unchanged root collar has a large
degree budget. In a full band $[A,2A)$, with $A\ge512$ and
$2A\le\lfloor\sqrt N\rfloor$, put $m=\lfloor A/256\rfloor$.
The retained upper cap contains an explicit $m\times m$ odd-source
integer grid. Its bottom ordinate can be chosen as
$\lceil N/P_0\rceil+1$, so every point of its bounding rectangle has
product greater than $N$.

Suppose nonzero polynomials $F_i$ of degrees $d_i$ vanish on pieces
covering the entire unchanged candidate set. Their nonzero product
vanishes on this grid. Applying the univariate root bound first in
one coordinate and then in the other gives

$$
                              \sum_i d_i\ge m.
$$

This actual polynomial argument is
[Lean-checked](../notes/grid-polynomial-cover-formalization.md).
The [geometric proof](../notes/fixed-root-algebraic-cover-budget.md)
places the grid in the retained cap and shows that one balanced root
has $m>\sqrt N/2048$. Thus any complete cover there by degree-$D$
relations requires more than $\sqrt N/(2048D)$ pieces, regardless
of grouping or invertible affine coordinates. The bound holds on each
seed that covers the unchanged root. It does not cover an algorithm
that first deletes target-free regions, or one that finds the factor
without completing such a cover. The displayed grid itself has a
public target-free rectangle certificate.

Weighted sampling offers a different use of the acquired moments.
Let $S$ be the physical integer candidates in a supplied rational
polygon or a disjoint list of polynomially many such polygons. For
an acquired nonnegative integer polynomial weight $W$, exact moment
sums on coordinate cuts supply an exact sampler with probability
$W(x)/\sum_S W$. The weight stays fixed throughout the cuts. Its
degree, coefficient bits, all moments, rank draws and failed branches
are charged. This has polynomial expected per-draw work in the full
input length and numerical degree.

There is a public choice that competes with every squared polynomial
of a selected degree $D$. Acquire the Gram matrix of all monomials
of total degree at most $D$, using moments through degree $2D$.
Exact elimination selects a basis for their restrictions to $S$,
including the constant function. Write its feature vector as $v(x)$
and its size as $r\le(D+1)(D+2)/2$. For nonempty $S$, the matrix

$$
                G=\sum_{x\in S}v(x)v(x)^{\mathsf T}
$$

is positive definite. Define the rational leverage and integer weight

$$
 \ell(x)=v(x)^{\mathsf T}G^{-1}v(x),\qquad
 W(x)=v(x)^{\mathsf T}\,\mathrm{adj}(G)\,v(x).
$$

Exact finite sums give $\sum_S\ell=r$ and
$\sum_S W=r\det G$. For every degree-$D$ polynomial $g$ with
nonzero squared norm,

$$
                       \frac{g(x)^2}{\sum_Sg^2}\le\ell(x).
$$

Indeed $g_x(y)=v(y)^{\mathsf T}G^{-1}v(x)$ represents evaluation
at $x$ in the squared-sum inner product, and its norm squared is
$\ell(x)$. Cauchy's inequality proves the displayed comparison;
$g_x$ attains equality. Thus the acquired sampler has

$$
                 \Pr(x)=\frac{\ell(x)}r
                    \ge\frac1r\frac{g(x)^2}{\sum_Sg^2}
$$

for all candidates and all these polynomials simultaneously. The
[actual finite identities](../notes/finite-feature-leverage-formalization.md)
for reproduction, squared norm, mass and domination are Lean-checked
from a verified left inverse of the actual feature Gram. The
[complete construction](../notes/polynomial-moment-sampling.md)
bounds all minors and weights by polynomial bit lengths and accounts
for the fixed-weight unranking. No individual evaluation rows of the
large set $S$ are enumerated to construct $G$.

This turns the next step into a concentration question. If a family
contains the target $x_*=(p,q)$ and some real degree-$D$ polynomial
has $g(x_*)=1$ and $\sum_Sg^2\le R$, then the public sampler
succeeds with probability at least $1/(rR)$. It needs neither the
factor nor the coefficients of this witnessing polynomial. The same
comparison holds for sums of squared degree-$D$ polynomials.

Fresh random families give a weaker expected-time sufficient condition.
Each trial constructs its family, draws once and checks $PQ=N$;
empty families fail immediately. If a set of public seeds of probability
at least $\eta$ admits the preceding witness, all feature ranks are at
most $r_{\max}$, and the mean complete trial cost is $\mu_N$, then

$$
                      \mathbb E W_N\le
                            \frac{\mu_N r_{\max}R}{\eta}.
$$

All expectations are over seeds for each fixed $N$. Target retention
on every seed is unnecessary. What remains is a public family with a
proved useful ratio $\eta/R$ and paid preparation.

The simplest defect-only specialization does not give that estimate
on the old coarse collars. The same note acquires the exact minimizer
of $\sum_S F(PQ-N)^2$ subject to $F(0)=1$ and $\deg F\le D$.
An elementary polynomial derivative bound on shifted integer grids
gives normalization greater than $N/(2^{18}D^3)$ when the candidate
set contains a sufficiently wide balanced cap. This bounds its exact
target-pair acceptance probability by $2^{18}D^3/N$. It does not
bound the larger bivariate feature space, changed candidate families,
or additional factor-producing exits.

## 235. A shared evaluator for the fine collar family

Return to the full disjoint collar construction of Section 230, with
source coordinates $2\le P\le S=\lfloor\sqrt N\rfloor$. Choose
$K=2^{\lceil n/2\rceil}$ subdivisions per dyadic band. Since
$K^2\ge2^n>N$, every retained integer pair satisfies

$$
                  |PQ-N|\le\frac{N}{4K^2}<1,
                  \qquad\text{hence }PQ=N.
$$

Exact-product retention and half-open source ownership give one copy
of $(p,q)$. Use every band meeting $[2,S]$, retaining the original
tangent/secant endpoints when clipping its source range. For a source
interval $I$, the joint fine-family count is therefore exactly

$$
 C_N(I)=\#\{d\mid N:2\le d\le S,\ d\in I\}=[p\in I].
$$

The total count is already known to be one. Locating its point requires
the interval counts, or another separating readout; knowing the total
does not supply a sampler for free.

The external constructor below gives an acquired evaluator for this
specific query. Decompose the clipped integer interval into at most
$2n$ disjoint binary-prefix blocks. Its divisor-prefix routine counts
divisors greater than one in each block. Their sum equals $C_N(I)$.
All calls use the same input length and parameter schedule. Thus one
interval count, and $O(n)$ such counts for binary unranking, have
total work $2^{O(n/\sqrt{\log n})}$. The compiler never writes the
$K$ collar pieces. This is an application of an external algorithm to
the required joint readout, not an independent new general factoring
bound.

The [uniform half-rate theorem](https://github.com/1337isnot1337/integer-factoring/blob/e91442d3162cae7f775e008efb2ea998c4478344/formal-appendix/HalfTheorem.lean)
in `1337isnot1337/integer-factoring` supplies one deterministic
finite-alphabet Turing machine computing the smallest prime factor of
every binary input $N\ge2$. Its time bound is

$$
                         2^{O(n/\sqrt{\log n})}.
$$

This is an external result, combining the proved Anthropic Appendix B
clique evaluator with the multiplication-network reduction of Isaac
Rudich and Louis-Martin Rousseau. The adapter constructs the actual
input tables and pays for their representation. It improves the bound
recorded in Section 220; it is not obtained by changing that section's
height parameter alone.

For a fixed sufficiently large $x_0$, the new schedule is

$$
 K_0=2^{x_0},\qquad g_d=2^{3d+x_0}K_d,\qquad K_{d+1}=g_d^2.
$$

Here the evaluator parameter $P$ denotes its clique size. For
$n\ge K_0^{40}$, choose the greatest $\ell$ with $P^{40}=K_\ell^{40}\le n$ and
put $r=2^{\lfloor\ell/2\rfloor}$. The source proves

$$
 \log_2K_d=(3x_0+6)2^d-6d-2x_0-6,
 \qquad \log_2n\le160(3x_0+6)r^2.
$$

Its signed-table evaluator has a sufficient padding coefficient
$e_\ell\le0.85\,2^{-\ell/2}$. An explicit integer pad replaces
the evaluator contract's existential sufficient length. For table
width $\lambda$ and entry-bit bound $B$, its exponent is

$$
 q_{\mathrm{pad}}=\left\lfloor\frac{P^2\lambda}{r}\right\rfloor+1+
 C_0P^2\,\mathrm{size}(P(\lambda+B)).
$$

The constructor includes a search over $P^{3P^8}$ groupings, every
label row and every local gate-state assignment. Its master exponent

$$
 E=3P^9+(P-1)\lambda+B+q_{\mathrm{pad}}
 \quad\text{satisfies}\quad
 rE\le(20004+500C_0)n.
$$

Writing the unary pad, constructing the signed tables, running the
evaluator and compiling to a finite alphabet have a fixed polynomial
cost in the complete encoded input. The resulting cost is therefore
$2^{O(n/r)}=2^{O(n/\sqrt{\log n})}$. Exact divisor-prefix counts,
with divisor one removed, give the smallest prime factor in $n$ binary
steps. The finite initial range is absorbed in one fixed time constant.
The [pinned source review](../notes/integer-factoring-half-rate-review.md)
records the actual constructor, integer-width and machine interfaces;
no scalar or table entry is assumed available for free.

The independent verification record reports Lean and nanoda acceptance
at commit `e91442d3`, with only the three standard axioms. The reviewed
later snapshot has identical proof files and checker. This repository
inspected those sources and records; it did not rebuild that external
development or add it to the local Lean registry.

This improves the full collar readout asymptotically from its earlier
$N^{1/3+o(1)}$ bound, while remaining superpolynomial in $n$.
The [focused critical step](../notes/polynomial-critical-step.md)
keeps the remaining task on this same family: prove polynomial expected
total acquisition for its separating interval queries, including all
shared construction and failures. A new cost bound must follow from
an actual evaluator; adjusting $K$ or knowing the unique total count
does not supply it.

The original indexed family has a checked compact form for that next
contraction. Put $d=K+j$, $E=NK(A(2d+1)-KP)$ and
$F=A^2d(d+1)Q$. Its source and vertical constraints are exactly

$$
                  Ad\le KP<A(d+1),\qquad
                  0\le4(E-F)\le A^2Q.
$$

The [actual boundary equivalence](../notes/indexed-collar-slack-formalization.md)
is Lean-checked, as is the aligned factorization of the slack by
$N-PQ$. The physical integer box, oddness and prefix pins are retained
in the ordinary compiler. This representation still contains $j^2Q$;
it does not turn the joint query into an affine lattice-point count.

## 236. A positive layered contraction has an explicit boundary readout

There is a precise positive transfer class for which shared tensor
evaluation is polynomial. Let $A_0,\ldots,A_{L-1}$ be explicitly
given nonnegative rational matrices of order $r$, and let $U,V$ be
$k$-subsets of their index set. Write
$P_k(A)_{T,S}=\mathrm{per}(A[T,S])$. Although these compound
matrices may have exponential order, their boundary contraction

$$
 Z_{V,U}=\bigl(P_k(A_{L-1})\cdots P_k(A_0)\bigr)_{V,U}
$$

is one permanent of order $r(L+1)$. Construct $L+1$ layers of
$r$ vertices. Give unused vertices identity loops, join successive
layers by the entries of $A_i$, and close the final subset $V$ to
the initial subset $U$ by one fixed bijection. Delete the identity
loops at $V$ in the final layer.

Every perfect matching must use all the closing edges. At each layer
exactly $k$ vertices therefore use forward edges. Their subsets give
one term of the compound product; the matchings between successive
subsets give its permanent factors. Conversely every such term
extends uniquely by the fixed closing edges and unused identity loops.
There is no extra factorial multiplier. This proves the claimed
identity, including zero entries and $k=0$; an empty transfer word
simply tests $U=V$.

The [complete construction](../notes/layered-positive-prefix-contraction.md)
charges the written matrix and its rational bit lengths. A perfect
matching in its positive support decides $Z_{V,U}>0$ in polynomial
deterministic work. On the promise $Z_{V,U}\in\{0,1\}$, this
already computes the value exactly. For general magnitudes the
nonnegative-permanent approximation theorem applies to the same
explicit matrix. Neither procedure expands the compound state space.

This strengthens the proposed use of the external stable-transfer
construction. If the actual collar query $C_N(I)$ can be compiled
into such a word with polynomial total size and construction cost,
its readout needs no further spectral-gap estimate. Polynomial
deterministic factoring would follow by bisection. That arithmetic
compiler is not supplied by the external signed crossing decomposition.
Nor is a literal replacement of verifier gates sufficient: the stable
input $(x_0+x_1)y_0$ would become $x_0y_0+x_1y_1$ under bit
copying, but the latter vanishes at
$x_0=y_0=1+i$, $x_1=y_1=-1+i$. The stated stable operations
cannot produce this nonstable output. This local test leaves an
input-specific global representation open.

Random assignment sampling has a separate exact diagnostic. In a
nonnegative integer tensor, total contraction one forces a single
nonzero assignment of weight one. If a proposal places mass $q_*$
on that assignment, its ordinary importance sample $Y$ satisfies

$$
                    \mathbb E Y=1,\qquad
                    \mathbb E Y^2=1/q_*,\qquad
                    \mathrm{Var}(Y)=1/q_*-1.
$$

These [finite identities](../notes/unique-tensor-importance-formalization.md)
are Lean-checked for the actual product of local entries. They show
exactly what a probabilistic contraction must gain in this sampling
class: useful mass on the witness, together with paid construction
and sampling. The identities do not estimate that mass for the
arithmetic network, and do not apply to arbitrary signed estimators.

## 237. One marked contraction recovers the factor sum

The exact external evaluator can share the entire factor readout in
one contraction. Use its original multiplication network with all
factor-input digits free. For $N=pq$ with distinct odd primes, the
source has exactly four valid global settings, one for each first
coordinate $1,p,q,N$. This uniqueness is part of the source's
arithmetic network theorem.

Keep its clustering and top grouping. Let $d_\gamma(z_\gamma)$
be the sum of the first-factor input digits owned by group $\gamma$,
with their original binary place values. Each digit has exactly one
owner, so their sum on an assembled state is its first coordinate.
Put $R=2^{n+3}$. Replace the original Boolean row sum by

$$
 \widetilde F_\gamma(\theta)=
 \left[\sum_z b_\gamma(z,\theta)
           (1+R d_\gamma(z))\right]_{R^2},
$$

where $b_\gamma$ is the original local validity test and the brackets
denote the canonical integer residue. This is an explicit modified
constructor: it uses the same local-state loop, computes the mark,
and reduces its accumulator after every addition. Its entries are
ordinary nonnegative integers, so the external integer-table evaluator
applies without an assumption about its internal arithmetic over a
quotient ring.

Let $V$ be the exact integer contraction of these written tables.
Reduction modulo $R^2$ commutes with the original finite sums and
products. Products of two marks vanish, giving

$$
 V\equiv\sum_{d\mid N}(1+Rd)
   =4+R(1+N+p+q)\pmod{R^2}.
$$

Since $4<R$ and $1+N+p+q<4N<R$, integer division of
$V\bmod R^2$ by $R$ recovers $\sigma_1(N)=1+N+p+q$.
Subtract $N+1$ to obtain $h=p+q$, then use
$h^2-4N=(q-p)^2$ and an exact integer square root. Verification
of the resulting divisor completes the readout in polynomial work.
The [square-zero and digit identities](../notes/square-zero-marked-moment-formalization.md)
are checked separately from the ordinary source adapter.

The [cost argument](../notes/one-contraction-factor-moment.md)
keeps the state enumeration budget separate from the new entry height.
The former is unchanged; every new entry has at most $B'=2n+6$
bits. In the external evaluator this height contributes
$O(P_{\mathrm{top}}^2\log n)$ to the pad exponent. Its selected
schedule satisfies $P_{\mathrm{top}}^{40}\le n$ and
$r\le P_{\mathrm{top}}$, hence

$$
 rP_{\mathrm{top}}^2\log n
       \le n^{3/40}\log n=O(n).
$$

The original grouping, written rows and state loops still cost
$2^{O(n/r)}$, and marking adds only polynomial bit work per
summand. The exact output has polynomial bit length. Consequently
one marked contraction factors the promised semiprime within the
same bound $2^{O(n/\sqrt{\log n})}$, with all construction and
decoding included. The earlier adaptive sequence of prefix calls is
unnecessary for this adapter.

This gives a single acquired contraction to compress further. The
large written tables and the signed recursive evaluation remain.
A constant-relative approximation of $V$ would not determine its
residue, so the positive approximation theorem cannot replace this
exact call without a further readout argument. The remaining goal is
a proved polynomial total cost, or polynomial complete-attempt ratio
$\mu_N/s_N$, for an actual improved construction.

## 238. Interpolation acquires the grouped rows and survives raw merging

The marked constructor can avoid its local-state enumeration. Use the
actual source parameters

$$
 A=2^{s+1},\qquad h=A/2,\qquad L=A^2/2,\qquad
 M=2^{4L}+1,\qquad w=4L+1.
$$

The public choice of $s$ gives $n\le L^2\le\max(4,16n)$.
Choose a power of two $P\mid A$, with $P\ge2$. Color FA-P,
FA-Q, MID and IB gate $i$ by $i\bmod P$, and carry gate
$j_1+Aj_2$ by $j_2\bmod P$. This grouping requires no search.
For $d=A/P$, two distinct groups share $6d^2$ fields between
the three complete adjacent layer pairs, $2d^2$ IB-to-carry fields,
and at most $2d$ carry-chain fields. Thus

$$
                       \lambda=10d^2w
$$

is a sufficient uniform edge width. The fields are literal message
values, with unused padding fixed to zero.

An FA gate of index $r$ has only $h$ input digits. Its message to
MID gate $k$ is

$$
 y_k=\omega^{rk}\sum_{i<h}u_i\zeta^{ik},
           \qquad \omega=16,\quad\zeta=\omega^A\pmod M.
$$

For a group of color $\gamma$, choose $\epsilon\in\{0,1\}$
of opposite parity. All $h$ indices $k=\epsilon+2j$ lie outside
the group, so their messages are supplied by its boundary row. With
$\eta=\zeta^2$ and
$v_j=\omega^{-r(\epsilon+2j)}y_{\epsilon+2j}$, recover

$$
                  u_i=h^{-1}\zeta^{-\epsilon i}
                       \sum_{j<h}v_j\eta^{-ij}.
$$

This is an exact Fourier inverse in the composite ring. The source
has $\omega^L=-1$, the transform length is a power of two, and
$2$ is a unit modulo the odd integer $M$. These facts give the
principal-root sums and the inverse of $h$. More generally, any
$h$ exposed coordinates suffice because their node differences are
units. The [finite root-count and uniqueness proof](../notes/unit-difference-interpolation-formalization.md)
checks this algebra over a commutative ring with zero divisors; it
does not assume a field. The actual modulus, Fourier inverse and
source reconstruction are established in the ordinary
[row-construction proof](../notes/interpolated-top-row-acquisition.md).

Reject recovered coefficients outside $[0,2^L)$. The remaining
internal MID inputs are then fixed by decoded FA outputs or supplied
boundary values. IB states follow in the same way. Each internal
carry run starts at its supplied incoming boundary carry, or at zero
if it begins at index zero, and is determined in increasing order.
Check every original weight, internal equality, boundary message,
range and padding bit. A passing row has exactly one compatible
local state. Its unmarked value is one, and its marked value is
$[1+R d_\gamma]_{R^2}$; a failing row is zero. All these operations
take polynomial bit work, including arbitrary invalid rows.

This representation has an exact closure property. For $P\ge4$,
merge colors $\gamma$ and $\gamma+P/2$. The result is precisely
the construction with $P/2$ groups, and still has enough exposed
MID coordinates for the same reconstruction. The parent row therefore
evaluates the sum over its children's shared labels without enumerating
them. The unmarked equality holds over the integers; marked values
are reduced modulo $R^2$, using
$(1+Rd_0)(1+Rd_1)\equiv1+R(d_0+d_1)$.

Repeated merging reaches two groups. For the unconditioned query
$k=L^2$, $y=0$, their polynomial-time row procedures give predicates
$a_0(z),a_1(z)$ and decoded contributions $d_0(z),d_1(z)$.
Set a contribution to zero on an invalid row. The remaining sum is

$$
            \sum_z a_0(z)a_1(z)(d_0(z)+d_1(z))=1+N+p+q.
$$

Exactly four labels satisfy both predicates, by local reconstruction
uniqueness and the source's four valid global settings. The common
boundary has $(2A^2+A-1)w=\Theta(n)$ actual bits. The final merge
to one group exposes no evaluations, so the interpolation argument
does not evaluate this last sum.

The new row procedure can still feed the external exact evaluator
by writing its required table. Choose the largest scheduled
$P=K_x(\ell)\le A$ and put $r_\ell=2^{\lfloor\ell/2\rfloor}$.
Its schedule gives $r_\ell=\Omega(\sqrt{\log n})$ and
$P^2\lambda=O(n)$. The written table costs
$P2^{(P-1)\lambda}\mathrm{poly}(n)$, while the evaluator's pad
exponent is $O(n/r_\ell+P^2\log n)=O(n/r_\ell)$.
The same half-rate follows with no state enumeration or grouping
search. All fixed smaller lengths are handled separately.

The next improvement must contract the acquired row procedures
without expanding their full boundary set. For this explicit grouping,
the written table alone has $2^{\Omega(n^{3/4})}$ entries, and the
specified unary pad has length $2^{\Omega(n/\sqrt{\log n})}$.
These are costs of this implementation, not lower bounds on the
scalar or on factoring. The raw merging invariant has not been
extended to the external evaluator's signed piece tensors.

## 239. A complete boundary support can be counted and sampled

The row decoder can be strengthened to an exact count and sampler
for all valid rows on one side. This requires a different grouping
of the middle layer. Retain $A,h,L,M,w,W$ from Section 238, and
write $B=2^L$, so $M=B^4+1$. Color the FA and IB gates by their
index modulo $P$, and the carry gate $j_1+Aj_2$ by $j_2\bmod P$.
Color MID index $k$ by $\rho(k)\bmod P$, where $\rho$ reverses
the $\log_2A$ bits of $k$.

The groups have the same sizes and edge-width bound as before,
and still coarsen by merging colors modulo $P/2$. Each FA gate
has at least $h$ exposed values, so the unit-separated interpolation
proof continues to reconstruct its digits. At two groups, however,
the MID indices of color $\gamma$ now form a contiguous half,
while its carry-block indices still have parity $\gamma$.

This makes the needed inverse block nonsingular. Put
$\xi=(\omega')^A$ and $\tau=(A^2)^{-1}$ in $\mathbb Z/M\mathbb Z$.
The IB output at $j_2$ is

$$
                 y_{j_2}=\tau\sum_{k<A}x_k\xi^{kj_2}.
$$

For an owned IB gate, the inputs from owned MID gates are already
known. The missing inputs have indices $k=k_0+t$, $0\le t<h$,
where $k_0=(1-\gamma)h$. Its owned carry outputs have indices
$j_2=\gamma+2s$. Their matrix entries factor as

$$
 \xi^{(k_0+t)(\gamma+2s)}
    =\xi^{k_0(\gamma+2s)}\xi^{t\gamma}(\xi^2)^{ts}.
$$

The two outer factors are units and the remaining matrix is the
principal $h$-point Fourier matrix. Consequently any prescribed
owned output vector has exactly one missing input vector, acquired
by its Fourier inverse. This argument works over the actual
composite modulus. The earlier parity partition on both indices
would instead have rank $A/4$ when $A\ge4$.

It remains to count the permitted carry outputs. In a run of $A$
owned carry gates, let $d_i$ be the digits of $N$. Its equations are

$$
 \kappa_i+c_i=d_i+B\kappa_{i+1},\qquad
 0\le c_i\le B^4,\quad 0\le\kappa_0<2B^4.
$$

The first global incoming carry and the last global outgoing carry
are pinned to zero; other run endpoints are free. All intermediate
carries stay below $2B^4$ because
$\kappa_i+c_i<3B^4\le B(2B^4)$. Multiplication by $B^i$ and
summation gives the exact equivalent low-digit condition

$$
 V:=\kappa_0+\sum_{i<A}B^ic_i
       \equiv\sum_{i<A}B^id_i\pmod{B^A}.
$$

A final zero pin replaces this congruence by equality.

There is a constant-state transfer for this count. Write each
$c_i<B^4$ as four base-$B$ digits; the additional coefficient
$B^4$ is represented by a flag contributing one in column $i+4$.
A free incoming carry has four base-$B$ digits and a top bit.
At any column there are at most five free digits, four pending
endpoint flags and an arithmetic carry between zero and six.
Indeed their total is at most $6+2+5(B-1)<7B$. Hence at most
$7\cdot2^4=112$ states suffice.

For $1\le r\le5$, the number of labeled free digits summing to
$S$ is

$$
 E_r(S)=\sum_{v=0}^r(-1)^v\binom rv
                       \binom{S-vB+r-1}{r-1},
$$

where infeasible binomial terms are zero. These fixed-degree
formulas, and their cumulative versions, acquire every transition
weight in polynomial bit work. Unrestricted high output digits
are summed by the cumulative formula. The bound
$V<2B^4+B^4B^A/(B-1)<B^{A+5}$ shows that $A+5$ columns suffice.
Counts have $O((A+1)L)$ bits. Backward counts and binary-search
unranking of each bounded digit tuple give exact uniform samples
in polynomial expected work. The same transfer handles any supplied
fixed coefficient slots by adding their known digits to the column
offset. The [complete recurrence and sampling proof](../notes/bounded-carry-run-counting.md)
includes both endpoint choices and the exceptional coefficient.
The [Lean core](../notes/bounded-carry-run-formalization.md) checks
the actual finite alphabet identity, the division-generated carry
range, the telescoping identity and both local-to-global digit
equivalences, together with the column-carry bound. The transfer
construction, sampling and bit-cost argument remain ordinary proofs.

Let $\mathcal S_\gamma$ be the set of valid boundary labels for one
group in the unconditioned query. We now have a bijection between
this set and three independent choices: its $L$ owned FA digits,
the $L$ external-FA residues entering its MID gates, and compatible
configurations of its $h$ carry runs. The first two choices determine
all owned MID outputs. The third prescribes the owned carry
coefficients, and the inverse block above determines the missing
MID-to-IB messages. All remaining fields follow by forward
evaluation. Conversely, row uniqueness recovers these parameters
from the boundary. Therefore

$$
 |\mathcal S_\gamma|
       =2^W M^L\prod_{\mathrm{owned\ runs}}C_{\mathrm{run}}.
$$

This is an acquired exact count and an acquired uniform sampler.
The canonical marked sum is also explicit: if $J_\gamma$ consists
of the owned first-input bit positions below $\log_2R$ and $W$,
then

$$
 \sum_{z\in\mathcal S_\gamma}[1+Rd_\gamma(z)]_{R^2}
   =|\mathcal S_\gamma|
         \left(1+\frac R2\sum_{j\in J_\gamma}2^j\right).
$$

Replacing the free external-FA residue vectors by their injective
digit images enforces both groups' FA constraints directly. Carry
choices remain independent, and the resulting support has count
$2^{2W}\prod C_{\mathrm{run}}$. This removes a factor
$(M/B)^L>2^{3W}$ while retaining every global solution.

The next join is explicit. With input digits $p_u,q_v$, the true
coefficient at $j$ is $c_j(P,Q)=\sum_{u+v=j}p_uq_v$.
For every input pair, $c_j\le L(B-1)^2<M$ since $L\le B$;
the canonical residue is therefore the actual integer coefficient.
Agreement with external MID gates fixes half of each owned run to these
values. The transfer acquires the resulting conditional count
$C_{\mathrm{run}}(P,Q)$ for every supplied input pair. Their sum
over all input pairs is not acquired by that pointwise operation;
the other IB outputs and crossing carries must still agree too.
The [boundary construction](../notes/bit-reversed-boundary-support.md)
gives the precise remaining equations.

Exactly four labels survive the complete join. Uniform one-side
sampling meets it with probability $4/|\mathcal S|$, and canonical
marking improves any event's probability by at most a factor two.
These samplers alone therefore do not give polynomial expected
common-boundary rejection. The gain is a polynomial exact aggregate
and conditional construction for one side; the remaining task is
to contract the shared input-dependent counts without enumerating
their digit assignments.

## 240. The two transform sides have an acquired joint distribution

The next join in Section 239 can be completed without enumerating the
input pairs. We first restrict the auxiliary coefficient and carry
ranges while retaining every global multiplication setting. Write
$A=2h$, $L=2h^2$, $B=2^L$ and $W=L^2$. For candidate inputs
$P,Q<B^L$, their convolution coefficients satisfy

$$
 f_j(P,Q)=\sum_{u+v=j}p_uq_v\le L(B-1)^2<LB^2.
$$

Their actual carries, started at zero, satisfy $\kappa_j\le L(B-1)$.
Indeed the sum of this carry bound and the coefficient bound is
$LB(B-1)$, and division by $B$ preserves the bound. We may therefore
restrict each still-free coefficient to $[0,LB^2)$ and each free
incoming run carry to $[0,2LB)$. These ranges also remain closed
under every local update, since
$\kappa+c<2LB+LB^2\le B(2LB)$.

In a carry block of color $\gamma$, consistency with the actual MID
outputs fixes coefficient $i$ when $i\equiv\gamma\pmod2$. The
remaining coefficient slots are free. Suppose a free coefficient
$x$ is followed by a fixed coefficient $f$, with entering carry
$\kappa$ and prescribed digits $a,b$. Both digit conditions are
equivalent to

$$
                  x\equiv a+Bb-\kappa-Bf\pmod{B^2}.
$$

Every residue has exactly $L$ representatives in $[0,LB^2)$.
Thus a run with $h$ such pairs and free endpoints has exactly

$$
                         R_{\mathrm{run}}=2B L^{h+1}
$$

states. Each choice leaves the same number of continuations; the
fixed coefficients and target digits do not change that count.

For the opposite order, first impose the required residue of the
incoming carry, giving $2L$ choices. Each nonfinal free coefficient
enforces its own digit and the next fixed digit, again leaving $L$
choices. The last free coefficient has only one digit condition,
leaving $LB$ choices. The same count $R_{\mathrm{run}}$ follows.
If the incoming carry is pinned to zero, the initial fixed digit
must already match; on that condition the count is $B L^h$.
These are explicit arithmetic-progression choices. The actual
[residue bijections and carry bounds](../notes/bounded-residue-fiber-formalization.md)
are Lean-checked; the source-specific pairing and complete count
are ordinary proofs.

It remains to determine which input pairs meet the two endpoint
conditions. The first block is possible precisely when
$p_0q_0\equiv N\pmod B$. Since $N$ is odd, choose odd $p_0$ and
set $q_0=[Np_0^{-1}]_B$. All other digits remain free at this step.

The last block begins at $2L-A\ge L$, so every prescribed digit
there is zero. Its final carry is zero. Nonnegativity forces its
incoming carry and all its coefficients to be zero as well. It is
therefore possible exactly when the pinned odd coefficients at
indices $2L-A+1,2L-A+3,\ldots,2L-1$ vanish, and its state is then
unique.

Split each input into even and odd digit lists of length $t=L/2=h^2$.
The last condition concerns the two independent cross pairs
$(P_{\mathrm{even}},Q_{\mathrm{odd}})$ and
$(P_{\mathrm{odd}},Q_{\mathrm{even}})$. In each pair, the numbers
$a,b$ of leading zero digits must satisfy $a+b\ge r$, where
$r=h-1$. Assign leading-zero count $t$ to a zero list. The condition
is the disjoint union of $a\ge r$ and the $r$ cases
$a=i$, $b\ge r-i$ for $0\le i<r$. Its exact count is

$$
 Z=B^{2t-r}+r(B-1)B^{2t-r-1}
     =B^{L-h}(hB-h+1).
$$

These boxes constrain only parity-list positions at least
$t-r=h^2-h+1\ge1$. The lowest digits $p_0,q_0$ remain free,
so the odd-inverse choice imposes the first condition independently.
The common input mask $\mathcal M$ consequently has count

$$
                         K=|\mathcal M|=\frac{Z^2}{2B}.
$$

All these integers have polynomial bit length. Choosing a box by
its explicit count, filling its free digits, and applying the odd
inverse gives an exact uniform sampler for $\mathcal M$ in polynomial
expected bit work. No candidate input loop is used.

There are $A$ carry blocks in total. The first contributes $B L^h$,
the last contributes one, and each of the other $A-2$ blocks
contributes $R_{\mathrm{run}}$. Thus every input pair in $\mathcal M$
has exactly

$$
 D=B L^h(2B L^{h+1})^{A-2}
     =2^{A-2}B^{A-1}L^{L+h-2}
$$

carry completions. This proves the acquired partial-join count
$KD$. The samplers above and the progression choices produce the
exact uniform law on these states. Their total expected bit work
is polynomial for every fixed $N$.

The first-input moment is also explicit. In each of the $h^2$ box
pairs, the lowest $P$ digit has mean $B/2$ under the uniform odd
law. Each other $P$ digit is zero, uniform in $[0,B)$, or uniform
in $[1,B)$, with mean respectively $0$, $(B-1)/2$ or $B/2$.
Multiply the place-weighted mean by that box's exact count and by
$D$, then sum the box pairs. The inverse determining $q_0$ does
not change the marginal distribution of $p_0$.

Because $B$ and $L$ are powers of two, the progression choices give
an explicit bijection from $\mathcal M\times\{0,1\}^d$ to the
partial states, with

$$
 d=\log_2D=(A-1)L+(L+h-2)\log_2L+(A-2)
       =O(n^{3/4}+\sqrt n\log n).
$$

The [complete construction](../notes/alternating-carry-join-sampling.md)
also samples the original wider coefficient law exactly. Removing
only the endpoint $B^4$ gives an input-independent baseline fiber
on each side. Restoring it adds one to the two-digit or one-digit
residue count exactly when the required residue is zero; the
baseline counts are $B^2$ and $B^3$. The product increase is less than two on each side,
uniformly over all input pairs in its mask. Proposing a uniform
common-mask input and accepting proportionally to the two acquired
fiber counts therefore has acceptance at least $1/4$. Sampling
the carry fibers after acceptance gives the original partial-join
law without its exact normalization sum. This extension has
polynomial expected bit work too.

The scope of the join is precise. Both sides now use the same full
input pair, every FA-to-MID message agrees, and every IB gate
receives its actual full MID vector. The remaining external
IB-to-carry ends and crossing-carry ends are still separate values.
Imposing their equality leaves the four full multiplication settings;
that contraction and its marked moment have not yet been acquired
in polynomial work. The input mask is still exponentially large,
so the bound on the auxiliary carry cube is not a total factoring
bound.

For the acquired uniform partial law, full matching has probability
exactly $4/(KD)$. Since $K\ge B^L/2$ and $D\ge1$, independent
repetition takes at least $2^{n-3}$ trials in expectation even to
reach a full match. The separate $1/4$ rejection bound above
concerns generation of the partial law. Neither it nor its exact
first moment provides a factor-success bound.

## 241. Shared acquisition of square relations

We now apply sharing to square relations themselves. This gives a
complete expected-work calculation whose acceptance probability can
be improved independently of the factor readout. The construction
uses classical product/remainder trees and the random-squares method;
it is not a new general factoring bound.

Let $N=pq$ with distinct odd primes, and let $\mathcal F$ contain $h\ge1$
distinct primes below $N$, with construction cost $T_{\mathcal F}$.
First test their gcds with $N$. If none
splits $N$, put $Z=\prod_{\ell\in\mathcal F}\ell$. A fresh uniform
unit $x$ gives $w=[x^2]_N$. Write $\rho_N$ for the probability that
$w$ has all its prime divisors in $\mathcal F$.

Generate a batch of $h$ independent such pairs. A product tree on
the $w_i$, followed by a remainder tree, computes all $z_i=Z\bmod w_i$
in $\widetilde O(hn)$ bit work. The base product is built once.
Choose $s=\lceil\log_2 n\rceil$ and compute

$$
                   g_i=\gcd(w_i,z_i^{2^s}\bmod w_i).
$$

Only $s$ modular squarings are required at each leaf. Every prime
power dividing $w_i<2^n$ has exponent less than $n$, whereas every
base prime occurs in $Z^{2^s}$ to exponent at least $n$. Consequently
$g_i$ is exactly the part of $w_i$ supported on $\mathcal F$.
The equality $g_i=w_i$ is the exact smoothness test. No large power
$Z^{2^s}$ is written. The
[arithmetic formalization](../notes/batched-smooth-part-formalization.md)
checks support saturation and the residue computation; the tree's
bit bound and the probabilistic argument here are ordinary proofs.

Process accepted rows in their original order, factoring only those
rows over the supplied base. Retain independent original exponent
vectors modulo two. If a new vector is dependent, choose its
dependency using the new exponent vector and the retained data.
The new row occurs once. Thus the selected roots and exponent sums
give $X^2=Y^2\pmod N$, with $Y$ computed modulo $N$ from the even
exponent sums.

Condition on the full past and on the new residue $w$. Its fresh
root is still uniform on four possibilities. Multiplying by the
fixed old-root product and by $Y^{-1}$ carries these bijectively
to the four roots of one. Exactly two give a proper gcd with $N$.
Each fresh dependent row therefore succeeds with probability
$1/2$, including after earlier failed gcds. There are at most $h$
independent insertions and an expected two dependent trials, so
the expected number of accepted rows is at most $h+2$.

The final batch may include unused proposals; charging the whole
batch adds at most $h$ proposals. Accepted trial division, exponent
storage, ordinary binary elimination and modular readout are all
included in

$$
 \mathbb E T_N
   \le T_{\mathcal F}+\widetilde O\bigl(\mathrm{poly}(n)
                       (h/\rho_N+h^3)\bigr).
$$

Testing every proposal separately by trial division instead gives
the term $h^2/\rho_N$. The shared tree removes one factor $h$
from that term without changing the root distribution.

For completeness, this calculation has an elementary unconditional
instantiation. Put $u=\log N$, $t=\sqrt{u\log u}$ and
$X_0=\lfloor\sqrt{N-1}\rfloor$. Choose

$$
 k=\max\left(1,\left\lfloor
       \sqrt{\frac{n}{4\lceil\log_2 n\rceil}}\right\rfloor\right),
 \qquad b=\lfloor X_0^{1/k}\rfloor,
 \qquad\mathcal F=\{\ell\le b:\ell\text{ prime}\}.
$$

All these parameters are obtained by integer arithmetic and integer
roots; a sieve constructs the base with its full cost charged. For
large $N$, $k=(1/2+o(1))\sqrt{u/\log u}$ and
$h=\exp((1+o(1))t)$. Let $a$ count the base-smooth positive integers
at most $X_0$. Products of exactly $k$ base primes give
$a\ge h^k/k!$, hence

$$
                 a\ge\exp(u/2-(1/2+o(1))t).
$$

The estimate uses only the elementary prime-counting bound
$\pi(b)\ge c b/\log b$ for large $b$.
Partition these smooth integers into their four unit square classes
modulo $N$. Weight an integer $v$ by $1/\tau(v)$. Cauchy's
inequality, first on the integers and then on the four classes,
shows that the total weight of ordered same-class pairs is at least
$a^4/(4V^2)$, where
$V=\sum\tau(v)\le X_0(1+\log X_0)$.
Each product is a smooth quadratic residue below $N$. The total
weight of its representations is at most one, since
$\tau(v_1v_2)\le\tau(v_1)\tau(v_2)$. Each unit quadratic residue
has four roots, so

$$
 \rho_N\ge
 \frac{a^4}{N X_0^2(1+\log X_0)^2}
 \ge\exp(-(2+o(1))t).
$$

Substitution gives the complete fixed-input expected bound
$\exp((3+o(1))t)$, including base construction.

The acquired small-square sampler improves this calculation further.
Set $H=4\lceil N^{1/3}\rceil^2$, using an integer cube root, and
handle the finitely many inputs with $2H\ge N$ separately. The
Vallée sampler, with Gentry's exact-probability correction, draws
uniformly from the half-interval representatives whose centered
squares lie in $[-H,H)$. Reject the representative zero and choose
an independent sign. The rejection has success at least $1/2$, since
the representative one is also present. This gives an acquired
uniform draw from all nonzero roots in the window, in polynomial
expected bit work. The source constructions and their precise domain
are recorded in the
[full acquisition proof](../notes/batched-square-relation-acquisition.md#7-complete-composition-at-the-two-thirds-scale).

There are at most $8H$ such roots, since each of the $2H$ possible
residues has at most four roots. Accept only positive smooth residues
in the window. Each batch contains $h$ raw window draws; negative
residues occupy dummy leaves with an ineligibility flag, rather than
being replaced by additional uncharged draws. A nonzero nonunit root may return its proper gcd
immediately; ignoring that exit only increases the analyzed cost.
With $X_0=\lfloor\sqrt{H-1}\rfloor$, the same weighted-product
proof now gives

$$
 \rho_N\ge\frac{a^4}{8H X_0^2(1+\log X_0)^2}.
$$

Choose the base by the preceding integer schedule with
$\mathrm{bitlength}(H)$ in place of $n$. Write
$t_H=\sqrt{\log H\log\log H}$. Then
$h=\exp((1+o(1))t_H)$ and
$\rho_N\ge\exp(-(2+o(1))t_H)$, while every draw and every arithmetic
leaf still has polynomial cost in the original $n$. Batching gives

$$
 \mathbb E T_N\le\exp((3+o(1))t_H)
       =\exp((\sqrt6+o(1))\sqrt{\log N\log\log N}).
$$

This is a complete improvement of the elementary full-range
calculation through an already acquired sampler. For comparison,
[Lenstra and Pomerance, Theorem 10.5](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf),
already establish $\exp((1+o(1))t)$ by a different construction.

Exact uniformity is not essential for continuing this route. If,
conditional on the past and each new residue, the largest root
probability is at most $D$ times the smallest, the same dependency
test succeeds with probability at least $1/(D+1)$. Positive tensor
weights preserve that ratio when their auxiliary sum is the same
multiplier $A(w)$ for all four roots of $w$. In particular this holds
when the witness set and its weights depend on $w$ alone. This identifies what
the next shared contraction must acquire: useful smooth relations
with controlled root probabilities and a better complete acquisition
cost. Sampling a smooth square together with its known integer root
does not meet this distribution condition.

## 242. Retaining prime-bin labels improves the complete density bound

The product count can retain more of its tensor structure. We use
two primes from each of several disjoint bins. A product then has
at most two assignments within each bin, instead of an arbitrary
permutation of all its prime occurrences. This gives a stronger
density estimate for the same acquired root sampler.

Fix $R=256$ and integers $J\ge1$, $2\le H<N/2$, and $Y$ with
$Y^{2J}\le(H-1)R^{J(J-1)}$. Define the disjoint prime sets

$$
 \mathcal F_j=\{\ell:\ell\text{ prime},\quad
                   Y/R^{j+1}<\ell\le Y/R^j\},\qquad 0\le j<J.
$$

Put $h_j=|\mathcal F_j|$, $M=\prod_jh_j$, and use the union of
these sets as the prime base. Check its gcds with $N$ first. In the
remaining branch every base prime is a unit.

A word chooses one prime from each bin. Partition its $M$ possible
values by the square class of their product modulo $N$. There are
four such classes, and each has square one. If their sizes are
$m_0,\ldots,m_3$, then

$$
 \#\{(a,b):a,b\text{ have the same square class}\}
       =\sum_{i=0}^3m_i^2\ge M^2/4.
$$

Every pair counted here gives a positive smooth unit quadratic residue
$w=\prod_ja_jb_j\le H-1$. For any fixed integer $w$, unique prime
factorization determines the two prime occurrences in each bin.
Any other representation either keeps them assigned to the same
words or swaps them. Consequently each product has at most $2^J$
preimages. Equal prime occurrences only reduce that number.
The [finite formalization](../notes/separated-prime-products-formalization.md)
checks the coordinate matching and actual binary-swap construction;
its scope distinguishes these finite statements from the analytic
and complexity arguments below.

Thus at least $M^2/(4\cdot2^J)$ distinct positive smooth unit
quadratic residues lie below $H$. The acquired window has at most
$8H$ nonzero roots, and every displayed residue contributes four.
Its actual acceptance probability therefore satisfies

$$
                         \rho_H\ge\frac{M^2}{8H\,2^J}.
$$

The words and their hidden square classes are used only to prove
this inequality. The algorithm samples roots using Section 241;
it does not enumerate the words or acquire square roots of their
products. Its fresh dependent relations retain success probability
$1/2$ conditional on the processed past and the new residue.

Here is the full public schedule. For
$H=4\lceil N^{1/3}\rceil^2$ and
$n_H=\mathrm{bitlength}(H)$, choose

$$
 J=\max\left(1,\left\lfloor
       \sqrt{\frac{n_H}{\lceil\log_2n_H\rceil}}\right\rfloor\right),
 \qquad
 Y=\left\lfloor\bigl((H-1)R^{J(J-1)}\bigr)^{1/(2J)}\right\rfloor.
$$

Integer arithmetic computes both parameters. The radicand has
$O(n)$ bits. The public guards $2H\ge N$, $Y\ge N$ or an empty
bin use trial division; the estimates below show that only finitely
many inputs enter these guards. The sieve and bin construction cost
at most $Y\,\mathrm{poly}(n)$.

Write $v=\log H$ and $t_H=\sqrt{v\log v}$. Then
$J=(1+o(1))\sqrt{v/\log v}$, and rounding the integer root gives

$$
 2J\log Y-J(J-1)\log R=v+o(1),\qquad
 \log Y=(1/2+o(1))t_H.
$$

Elementary central-binomial estimates imply, for all sufficiently
large $x$,
$x/(4\log x)\le\pi(x)\le8x/\log x$.
With $R=256$ this gives
$\pi(x)-\pi(x/R)\ge x/(8\log x)$.
The smallest bin endpoint tends to infinity, so every bin satisfies

$$
                         h_j\ge\frac{Y}{8R^j\log Y}.
$$

No prime-gap assumption is used. Multiplying these inequalities and
retaining the exact product-budget cancellation yields

$$
 2\log M\ge v-2J\log\log Y-O(J)=v-(1+o(1))t_H.
$$

The swap cost $J\log2$ is also $o(t_H)$. Hence
$\rho_H\ge\exp(-(1+o(1))t_H)$, while the base size is
$h=\exp((1/2+o(1))t_H)$. Both paid terms $h/\rho_H$ and $h^3$
are at most $\exp((3/2+o(1))t_H)$. Including preparation,
window sampling, rejected proposals and dense elimination, this gives

$$
 \mathbb E T_N\le
 \exp((3/2+o(1))t_H)
 =\exp\bigl((\sqrt{3/2}+o(1))\sqrt{\log N\log\log N}\bigr).
$$

The [complete proof](../notes/separated-prime-product-density.md)
includes the elementary prime-counting estimates and all finite
conventions. This sharpens Section 241 through the retained bin
labels and the resulting smaller prime base. The classical
Lenstra–Pomerance comparison still has the smaller constant one.
The next acquisition target remains a narrower residue window with
a controlled total sampling cost.

## 243. A sparse dependency and the cost of refining the window

The parity matrix already has few nonzero entries. We can use that
structure while retaining the four-root argument by collecting a whole
fresh block for each trial. This removes the cubic elimination term
from the complete cost.

Acquire $h+1$ independent accepted relations for a prime base of size
$h$. Their parity columns form $A\in\mathbb F_2^{h\times(h+1)}$.
Put $D=h+1$, append a zero row to obtain $B$, and let $b$ be the last
coordinate vector. Then $b$ is outside the image of $B$.
If $m_b$ is the monic polynomial of least degree with $m_b(B)b=0$,
we have $1\le\deg m_b\le D$ and $m_b(0)=0$. Otherwise that identity
would express $b$ as an element of the image. Therefore

$$
               v=(m_b/X)(B)b\ne0,\qquad Bv=0,\qquad Av=0.
$$

The inequality follows from the minimality of $m_b$. This gives a
specific dependency once $m_b$ has been computed.

The [finite Lean proof](../notes/sparse-relation-kernel-formalization.md)
defines the padded operator and its actual power sequence. It derives
the zero constant coefficient and nonzero kernel vector from the first
dependence, and proves that such a dependence exists over a finite
module. The sharp degree bound, recurrence algorithm and complexity
calculation here are ordinary proofs.

Save the $2D$ vectors $B^jb$, $0\le j<2D$, and initialize $g=1$.
At each coordinate $i$, let $d=\deg g$ and apply Berlekamp–Massey to

$$
 r_j=\sum_{k=0}^{d}g_k(B^{j+k}b)_i,
                  \qquad 0\le j<2(D-d).
$$

Inductively $g$ divides $m_b$, so the residual vector $g(B)b$ has
minimum polynomial $m_b/g$, of degree at most $D-d$. Its scalar
coordinate recurrence therefore has a monic minimum polynomial $f$
dividing $m_b/g$, determined by these terms. Replace $g$ by $gf$.
This kills that coordinate of every shifted residual vector and
preserves previously killed coordinates. After all coordinates,
$g(B)b=0$ and $g\mid m_b$, hence $g=m_b$. Reaching degree $D$ earlier
also gives equality. In the forward monic recurrence convention,
retain zero constant coefficients; they encode the singular case.

This is the coordinate construction of
[Wiedemann, Algorithm 2 and Section III](https://www.enseignement.polytechnique.fr/informatique/profs/Francois.Morain/Master1/Crypto/projects/Wiedemann86.pdf),
with a deterministic choice of the vector outside the image.
Each residual sequence is one polynomial convolution of length $O(D)$.
The sum of the degrees added to $g$ is at most $D$, so all scalar
recurrence computations cost $O(D^2)$ field operations. The parity
matrix has at most $Dn$ nonzero entries. Saving powers, sorting the
indexed table once into coordinate sequences, computing convolutions
and reading out $v$ cost $h^2\mathrm{poly}(n)$ bit work in total.
The [complete construction](../notes/sparse-square-relation-kernel.md)
gives the sequence-length argument, bit-access implementation and
finite parameter conventions.

The dependency depends only on the accepted residues' exponent vectors.
Conditional on those residues and every selected root except one, the
remaining selected root is uniform on four possibilities. Exactly two
give a proper divisor. A trial therefore succeeds with probability
$1/2$. Discard the whole block after failure. Fresh trials have expected
count two, even when the cost and success of one trial are correlated.
The final acquisition batch and trial division of accepted relations
are charged, giving

$$
 T_{\mathcal F}+\widetilde O\!\left(
       \frac{h(A_H(N)+\mathrm{poly}(n))}{\rho_H}
                       +h^2\mathrm{poly}(n)\right).
$$

Retune Section 242 by choosing
$J=\max(1,\lfloor\sqrt{\lfloor n_H/(2\lceil\log_2n_H\rceil)\rfloor}\rfloor)$
and the same integer-root formula for $Y$. With
$t_H=\sqrt{\log H\log\log H}$, the finite product count now gives
$\log h=(1/\sqrt2+o(1))t_H$ and
$\rho_H\ge\exp(-(1/\sqrt2+o(1))t_H)$.
Thus $h/\rho_H$ and $h^2$ both cost at most
$\exp((\sqrt2+o(1))t_H)$. The acquired classical window yields

$$
 \mathbb E T_N\le
 \exp\!\left((2/\sqrt3+o(1))\sqrt{\log N\log\log N}\right).
$$

This improves the coefficient in our composition. To improve the
exponent's dependence on input length, the next construction must
reduce the residue width with its sampling cost included. In terms of
$m=\lceil\log_2H\rceil$, the transfer is
$(A(n,m)+\mathrm{poly}(n))\exp(O(\sqrt{m\log m}))$.
It becomes polynomial at
$m=O((\log n)^2/\log\log n)$ if $A(n,m)$ is polynomial.
Repeated fixed-factor reductions of $m$ take $O(\log n)$ stages;
a fixed multiplicative cost per stage would remain polynomial, whereas
a polynomial multiplier at every stage would give only
$n^{O(\log n)}$. The
[refinement ledger](../notes/polynomial-critical-step.md#12-what-a-repeatable-window-refinement-would-have-to-achieve)
records the intermediate rates and the required distribution bounds.
These are consequences for a refinement procedure, whose joint
sampling construction remains to be supplied.

## 244. Factored drawers give a cheaper thin-window proposal

We can acquire thinner windows at a smaller cost than rejecting samples
from the classical two-thirds window. Let $N=p_1p_2$ be a distinct odd
semiprime and let $2\le H<N/2$. The reference set consists of units
$x\bmod N$ whose centered square $w$ belongs to $[-H,H)$, excluding
positive integer-square values of $w$. Write its size as $S_H$.
The construction below is coupled to a fresh draw on this set with
point-probability ratio at most two. Some branches return a verified
factor earlier. The roots conditioned on avoiding those exits are not
claimed to have the full reference distribution.

For $H\ge C\sqrt N\log N$, with a sufficiently large fixed constant
$C$, its expected acquisition cost is

$$
 A_H^*(N)\le\mathrm{poly}(n)
                  \left(1+\frac{\sqrt N}{H^{3/4}}\right).
$$

Here $A_H^*$ prices the factor-or-reference procedure, including every
rejection. In the narrower range $H\le N^{2/3}$, the nonconstant term
is $(N^{2/3}/H)^{3/4}$. Direct rejection from the classical window has
scale $N^{2/3}/H$ under the same population estimate.

Choose an integer Farey order $K\asymp(N^2/H)^{1/4}$. For each
half-root $0<x<N/2$, retain the primitive fractions $a/q$ satisfying

$$
 1\le q\le K,\qquad 0\le a\le q,\qquad
                    |2Kqx-KaN|<N.
$$

Every half-root belongs to one or two such intervals. Put
$z=2qx-aN$ and $t=(z^2-4q^2w)/N$. These are integers, and

$$
 |z|<N/K,\qquad z^2\equiv Nt\pmod{4q^2},\qquad
              -H\le\frac{z^2-Nt}{4q^2}<H.
$$

The last inequality is retained exactly. For a supplied root class
modulo $4q^2$, it cuts the $z$ progression into at most two intervals.
Integer square roots and division count their points and unrank any
one in polynomial bit work. No sum over those points is needed.

The denominator is generated together with its factorization, using
[Kalai's factored-integer sampler](https://mit6875.github.io/FA23HANDOUTS/adam-kalai-generating-factored-numbers.pdf).
This permits indexed modular-root extraction without factoring a
supplied arbitrary denominator. In a dyadic denominator band
$Q\le q<2Q$, $Q=2^s$, an explicit corrected proposal for coprime
ordered products $q=de$ gives every such pair raw mass
$1/(2Q(s+1))$. There are exactly $2^{\omega(q)}$ pairs. Padding the
CRT root choices to $R(q)=4\cdot2^{\omega(q)}$ slots cancels this
multiplicity. One indexed root is constructed in polynomial expected
work; the slots are not enumerated.

Partition the line indices into a central block (rejecting $t=0$) and full
positive dyadic blocks. If $J$ is a block and $U$ bounds the number
of admissible progression points in one root slot, give the box
weight $Q(s+1)|J|U$. Let $W$ be the sum of these explicit integer
weights. For unit denominators, each actual incidence has raw mass
$1/(8W)$ before a final constant thinning. The central progression
bound is $O(1+\sqrt H/Q)$; a positive block $[T,2T)$ beyond the
central region has bound $O(1+H/\sqrt{NT})$. Summing these bounds
across the dyadic boxes gives

$$
 W\le\mathrm{poly}(n)\left(
 K+\frac NK+\frac{K^3H}{N}+\sqrt H+H
                         +\frac{K^2H^{3/2}}N\right).
$$

At the stated $K$, this is at most
$\mathrm{poly}(n)(H+\sqrt N H^{1/4})$.
The [full construction](../notes/thin-window-factored-drawers.md)
specifies the integer caps, exact pair correction, root indexing and
all endpoint conventions.

Nonunit denominators need a separate argument. If $d=\gcd(q,N)>1$,
the public procedure immediately returns that factor. For the
comparison with the full reference law, a primitive incidence has
$\gcd(z,q)=d$ and $d\mid t$. The restricted prime-power congruence
has at most $dR(q)$ roots. On a full nonzero dyadic block, the number
of multiples of $d$ compensates for this extra factor. At most two
original roots correspond to a fixed $(q,z,t)$ after imposing the
actual square equation. Consequently at most $6R(q)|J|U$ actual
incidences belong to the box at this denominator. The gcd-exit
probability dominates assigning mass $1/(48W)$ to each of them.
Thinning the unit-denominator outputs by $1/6$ gives that same mass.
The [finite Lean proof](../notes/dyadic-root-capacity-formalization.md)
checks the actual two-root fiber bound and the divisor-weighted dyadic
count. Prime-power capacities, the coupling and its costs are ordinary.

Excluding integer-square residues removes $t=0$, where the dyadic
cancellation would fail. This deletion preserves all four roots of
every retained unit residue and removes at most $4\sqrt H$ points.
The virtual complete incidence law, followed by a fair sign, therefore
has full reference support and probability ratio at most two. An
actual factor exit only stops the factoring procedure sooner.

For completeness, the reference population has an unconditional
estimate. If $\chi_1,\chi_2$ are the quadratic characters, the number
of unit roots over a residue $w$ is
$(1_{p_1\nmid w}+\chi_1(w))(1_{p_2\nmid w}+\chi_2(w))$.
Summing over the interval and completing the character sums gives

$$
 S_H=2H\frac{\varphi(N)}N
               +O(\sqrt N\log N+\sqrt H).
$$

The main coefficient is bounded below by an absolute positive
constant. Hence $S_H\gg H$ in the stated range. Without this range,
and when $S_H>0$, the direct acquisition bound has $S_H$ in its denominator; no
unproved thin-interval population estimate is used.

The separated-bin density estimate survives the deletion: at most
$\sqrt H$ of its positive products are integer squares, whereas its
certified product count is $H\exp(-O(\sqrt{\log H\log\log H}))$.
For the complete factoring cost, no separate population hypothesis is
needed. Let $G$ count these nonsquare smooth residues. Each has four
roots, each of raw mass at least $1/(96W)$, so raw smooth acceptance
is at least $G/(24W)$. Batch the raw proposals, with rejected and
ineligible draws marked as dummy leaves. Acquiring $h+1$ accepted
relations costs $O(hW/G)$ raw proposals plus the last-batch overhead.
The virtual fresh-block dependency splits with probability at least
$1/3$. Including the sparse kernel gives
$T_{\mathcal F}+\mathrm{poly}(n)(hW/G+h^2)$ expected work.
Hence, uniformly over $N>2H$ as $H\to\infty$, the complete factoring
cost is bounded by

$$
 \mathrm{poly}(n)\left(1+\frac{\sqrt N}{H^{3/4}}\right)
          \exp\bigl((\sqrt2+o(1))\sqrt{\log H\log\log H}\bigr).
$$

The reference population has cancelled from this composition; the
earlier range restriction applies to the standalone window acquisition.
This improves the paid proposal entering the factoring calculation.
Optimizing this particular full expression still chooses
the two-thirds scale and retains Section 243's leading coefficient.
A further bootstrap must reduce the new sampling factor while keeping
the exact band condition and the factor-or-reference coupling.

## 245. Factored ideals and cancellation of the square-class index

We can move the relation calculation to the class group of an imaginary
quadratic field. Reduction then supplies a smaller norm scale while
retaining a useful fiber of the squaring map. With all preparation and
rejections included, this gives

$$
 \mathbb E T_N\le
 \exp\!\left((1+o(1))\sqrt{\log N\log\log N}\right)
$$

for every fixed semiprime. This improves the coefficient in Sections
241–244 and agrees with the established
[Lenstra–Pomerance comparison](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf).
The construction and its bit-cost proof are ordinary mathematics.
The finite group cancellation is checked separately in Lean.

After handling even inputs and prime squares, write $N=p_1p_2$ with
distinct odd primes. Choose a known factored odd squarefree multiplier
$c$ coprime to $N$, and let $D=-cN$ or $-4cN$ be the fundamental
discriminant. Put $\Delta=|D|$ and $C=\mathrm{Cl}(D)$. Canonical
reduced forms represent the classes; composition and reduction have
polynomial bit cost. We use no class number or class-group generators.

First acquire a raw source. Choose a public power of two $Q$ with
$(100\Delta)^{20}\le Q<2(100\Delta)^{20}$. Corrected ordered coprime
pairs of uniform factored integers give a norm $q\in[Q,2Q)$ with raw
weight proportional to $2^{\omega(q)}$. Reject ramified and inert
prime divisors. Choosing independently one of the two prime-ideal
orientations above each remaining prime cancels that weight. Every
actual primitive ideal of eligible norm has raw mass

$$
                    \frac1{2Q(1+\log_2Q)}.
$$

Factored integer generation, local roots and the rational correction
coins have polynomial expected bit cost. A failed proposal remains a
failure; we do not normalize by the probability of producing a class.
The [source proof](../notes/raw-ideal-class-source.md) gives the exact
ordered-pair correction and handles even norms as well.

For a reduced form $f$ of discriminant $D$, the ellipse annulus
$Q\le f(x,y)<2Q$ has area $2\pi Q/\sqrt\Delta$ and perimeter
$O(\sqrt Q)$, uniformly in the form. Primitive vectors with norm
coprime to $D$, modulo the two units, count the eligible ideals in its
corresponding class. Möbius inversion and residue counting modulo
$\mathrm{rad}(\Delta)$ give the primitive-vector count

$$
 \frac{2\pi Q}{\sqrt\Delta}\delta_D
       +O\!\left(\Delta^2\sqrt Q(1+\log Q)\right),
 \qquad
 \delta_D=\frac6{\pi^2}\prod_{\ell\mid D}\frac\ell{\ell+1}
       \ge\frac6{\pi^2(1+\log\Delta)}.
$$

The displayed public $Q$ makes the relative error at most $1/3$.
Thus every class has raw mass at least
$1/(\sqrt\Delta\,\mathrm{poly}(n))$, and the maximum and minimum
masses have ratio at most two. The prime factors of $D$ occur only
in this proof, not as input to the source algorithm.

Now set $H=\lfloor\sqrt\Delta/4\rfloor$ and $R=256$. Use $J$ disjoint
split-prime bins $(Y/R^{j+1},Y/R^j]$, with
$Y^{2J}\le(H-1)R^{J(J-1)}$. Fix one orientation $P_\ell$ over each
base prime. A word chooses one prime from each bin. If there are
$M$ words and $g=|C/C^2|$, at least $M^2/g$ ordered word pairs have
the same image in $C/C^2$. Their products lie in $C^2$ and have norm
below $H$.

Those products are primitive because only one orientation above each
prime occurs. Centering their middle coefficient already gives a
reduced form: for norm $a<H$, its last coefficient is
$(b^2+\Delta)/(4a)>a$. Distinct norms in this family therefore give
distinct classes. A fixed norm has at most $2^J$ word-pair
representations by the same binwise swap argument as in Section 242.
Consequently there are at least $M^2/(g2^J)$ distinct smooth square
classes. Every square class has exactly $|C[2]|=g$ preimages. Hence
the raw smooth-square probability satisfies

$$
 \rho\ge\frac{M^2}{g2^J}
                \frac{g}{\sqrt\Delta\,\mathrm{poly}(n)}
       =\frac{M^2}{2^J\sqrt\Delta\,\mathrm{poly}(n)}.
$$

This cancellation occurs before any class-number normalization.
Neither the words nor the class group is enumerated. The
[finite Lean proof](../notes/class-square-cancellation-formalization.md)
isolates the square-map counting argument; prime supply, ideal geometry,
probability and bit cost remain ordinary proofs.

The split bins can be acquired with a public multiplier test. Fix
$J\sim\tfrac12\sqrt{\log N/\log\log N}$ from $N$ alone, and draw
factored uniform $c\le L$, where $\log L=O(\sqrt{\log N\log\log N})$.
A polynomial grid of power-of-two endpoints contains all bins for all
possible actual discriminants. For a grid bin with $h_0$ primes at most
$Y_{\max}$, complete-period cancellation of distinct prime characters
gives

$$
 \mathbb E_c\left(\sum_{\ell\text{ in bin}}(-N/\ell)(c/\ell)\right)^2
       \le h_0+h_0^2Y_{\max}^2/L.
$$

There are only $O(1)$ zero symbols in a bin, by its minimum prime size
and the bound on $c$. A second-moment estimate and a union bound show
that every grid bin has at least a quarter of its primes split with
probability $1-o(1)$. Odd squarefree integers have constant density.
Intersecting the two events, without assuming independence, gives a
constant expected number of multiplier trials. All bin populations are
actually tested. Exact public guards and a finite fallback make the
procedure total. The [multiplier proof](../notes/split-bin-multiplier-density.md)
gives the integer schedule and the complete preparation cost.

The norm budget uses the actual $\Delta$, including its multiplier.
Writing $t_N=\sqrt{\log N\log\log N}$, the resulting estimates are
uniform in every passing multiplier:

$$
 \log Y=(1/2+o(1))t_N,
 \qquad 2\log M\ge\log H-(1/2+o(1))t_N,
$$

$$
 h\le\exp((1/2+o(1))t_N),
 \qquad \rho\ge\exp(-(1/2+o(1))t_N).
$$

For each accepted class $I_i$, canonically reduce $I_i^2$ and read its
signed prime-ideal exponents $e_{i\ell}$. A nonzero binary dependency
$v$ on $h+1$ such rows gives

$$
 A=\prod_i I_i^{v_i}
       \prod_\ell[P_\ell]^{-\frac12\sum_i v_i e_{i\ell}},
                         \qquad A^2=1.
$$

Conditional on all reduced squares, each $I_i$ ranges independently
over its full $C[2]$-coset with probability ratio at most two. The
dependency uses only the exponent rows. Conditioning on every selected
class except one makes $A$ range over all of $C[2]$ with that ratio.
The explicit ambiguous-form map has equal fibers over the coprime
factorizations of the odd part of $D$. Half separate $p_1,p_2$, so a
fresh block returns a proper factor with probability at least $1/3$.
This is the required success law for the actual dependency, not an
assumption of a random kernel vector.

Batch raw proposals using the shared smoothness tree. Factor only the
accepted leading coefficients, and use Section 243's deterministic
sparse kernel. Keeping class products reduced bounds every stored
coefficient by $O(n)$ bits. All preparation, rejected proposals, the
last batch, signed rows and failed whole blocks are charged in

$$
 T_{\mathrm{base}}+
       \mathrm{poly}(n)\left(h/\rho+h^2\right)
       \le\exp((1+o(1))t_N).
$$

Proposal durations may correlate with their outputs; only their
uniform conditional mean before each draw is used. Factor exits stop
no later than a virtual process that treats those proposals as failures.
The [complete composition](../notes/class-square-relation-acquisition.md)
records these stopping and conditioning details.

This proof improves the coefficient while retaining the square-root
logarithmic exponent. At $\log Y=\beta t_N$, its cost coefficient is
$\max\{\beta+1/(4\beta),2\beta\}$, minimized at one. A smaller norm
cutoff introduces the raw sampling factor $\sqrt\Delta/H$.
A further bootstrap must improve the acquisition of smooth reduced
squares, with the entire squaring fiber retained, rather than merely
repeat reduction at the same discriminant.

The next contraction has a canonical integer input. Every eligible
ideal is represented once by a pair $(q,b)$ with

$$
 Q\le q<2Q,\quad 0\le b<2q,\quad \gcd(q,D)=1,
                         \quad b^2\equiv D\pmod{4q}.
$$

Its form and reduced square are computable without factoring $q$.
Restrict these pairs by smoothness of that square's leading coefficient
and count under binary-coordinate prefixes. Equal raw ideal mass means
these are unweighted integer counts. Their values have $O(n)$ bits,
and $O(n)$ exact prefix queries suffice to sample uniformly from the
restricted set. This preserves the complete squaring fibers and hence
the factor law. Acquiring these counts with a polynomial base and
polynomial expected total work would complete this route. The present
proof acquires the raw source and prices its rejection; the restricted
count is the next arithmetic sum to evaluate more cheaply.

## 246. A complete recursive bootstrap

Write

$$
 L_N[\alpha,c]=\exp\!\left((c+o(1))
                 (\log N)^\alpha(\log\log N)^{1-\alpha}\right).
$$

The class-square factorer supplies the starting bound $L_N[1/2,1]$.
To use it recursively, we first need the same statement for arbitrary
integer inputs. We can then compose it with the actual multilevel epoch
in [*Provable Integer Factorization via Multilevel Descent: Approaching
Heuristic Bounds*](https://crypto.sjtu.edu.cn/factoring.pdf), dated
26 November 2026. The resulting $L_N[1/3,10^{13}]$ bound is supplied by
that external construction. We give the composition and cost argument
here; the [input review](../notes/recursive-factorization-bootstrap.md)
records the arithmetic checks and a local normalization repair.

First let $N$ be any odd composite which is not a perfect power. With
the known multiplier from Section 245, $D=-cN$ or $-4cN$ is a negative
discriminant, possibly nonfundamental. Work in the group of proper
invertible ideals of $\mathcal O_D$. For a primitive form $(a,b,c_0)$,
put $x=(-b+\sqrt D)/2$ and $I=(a,x)$. Since
$x^2+bx+ac_0=0$, the literal product $I\overline I$ is contained in
$a\mathcal O_D$ and contains $a^2,ab,ac_0$. A Bézout equation for
$\gcd(a,b,c_0)=1$ gives

$$
                  I\overline I=a\mathcal O_D.
$$

The [Lean proof](../formalization/Wimmelbilder/PrimitiveOrderIdeal.lean)
derives both inclusions and the integer Bézout equation, without an
invertibility premise. Fractional-ideal invertibility follows in the
ordinary application. Ideals of norm coprime to $D$ still have the same
primitive-vector parametrization, local orientations and annulus count.
The small-norm injection and square-map cancellation from Section 245
therefore apply. The ambiguous-form theorem for arbitrary negative
discriminants maps the two-torsion group with equal fibers onto the
coprime factorizations of the odd part of $D$. Half separate any chosen
two distinct primes of $N$. The ratio-two conditional law thus retains
factor probability at least $1/3$.

Primality, powers and even factors are handled first. Interleave each
remaining class split, one bit-machine step at a time, with trial
division. This ensures termination on every random tape while at most
doubling its expected work. Recursive splitting produces at most
$2\,\mathrm{bitlength}(N)-1$ outer calls, so the coefficient-one bound
survives complete factorization. The
[general-input proof](../notes/quadratic-order-general-inputs.md)
gives the nonfundamental-order count, readout and stopping details.

Now let $A$ be any correct complete factorer with every-tape termination.
The external epoch uses $A$ only for exact prime lists of auxiliary
integers. Give each call fresh coins and canonicalize its output. Its
two input types have sizes at most

$$
       b_s(N)=\lceil\sqrt{2N}\rceil,
       \qquad b_v(N)=\lceil N^{10^{-6}}\rceil,
       \qquad 2\le m<N.
$$

Let $\Lambda(N)=(\log N)^{1/3}(\log\log N)^{2/3}$.
The direct work and call-count bounds satisfy
$\log f_i(N)\le(a_i+o(1))\Lambda(N)$, where

$$
 a_0=1\,030\,992\,164\,870,\qquad
 a_1=25\,789\,803\,908,\qquad
 a_2=51\,559\,607\,694.
$$

All field acquisition, failed trees, columns, precision and square
reconstruction are included. For every sufficiently large admitted
input, each fresh epoch has conditional success probability at least
$1/128$. Writing
$\overline T_A(x)=\max_{2\le m\le x}\mathbb E T_A(m)$, condition
immediately before each call. Its input is then fixed. Summing the
conditional means over the capped call positions and over the
geometrically decreasing probabilities of reaching successive epochs
gives

$$
 \overline T_{\mathcal B(A)}(N)\le\mathrm{poly}(n)
 \left[f_0(N)+f_1(N)\overline T_A(b_s(N))
                 +f_2(N)\overline T_A(b_v(N))\right].
$$

Duration and success need not be independent. The functions $f_i$ may
be replaced by nondecreasing upper envelopes when bounding the outer
factor tree, without changing their leading coefficients.

For $\Psi(N)=\sqrt{\log N\log\log N}$, we have
$\Lambda=o(\Psi)$, $\Psi(b_s)/\Psi\to1/\sqrt2$ and
$\Psi(b_v)/\Psi\to10^{-3}$. One application therefore sends
$L_N[1/2,c]$ to $L_N[1/2,c/\sqrt2]$. This proves the improvement
for each fixed number of rounds. Uniform closure requires a separate
argument.

Use the same procedure on every strictly smaller auxiliary input.
The source's finite integer guards eventually pass; only their finitely
many failing sizes use the starting factorer. Large even, perfect-power
and small-factor cases use preprocessing and this same recursive
procedure on the smaller factors or base. A persistent trial-divisor
counter advances after failed finite epochs. Direct routine caps include
finite-interval fair-bit sampling; a timeout rejects the epoch. Coupling
to the ideal draws pays this failure without conditioning their law on
completion. Induction on the input gives every-tape termination.

For the expectation, choose a nondecreasing comparison
$\phi(N)\sim\Lambda(N)$. Since
$\phi(b_s)/\phi\to2^{-1/3}$ and
$\phi(b_v)/\phi\to10^{-2}$, the recurrence closes whenever

$$
 C>\max\left\{a_0,\frac{a_1}{1-2^{-1/3}},
                         \frac{a_2}{1-10^{-2}}\right\}.
$$

The choice $C=10^{13}$ has positive slack. Fix the slack and a large
threshold before choosing the induction multiplier. Enlarge that
multiplier to cover the complete costs and local split costs of the
finite smaller set. Each local split includes its complete auxiliary
factorizations, whose inputs satisfy the strong-induction hypothesis.
The subsequent outer proper-factor calls form a tree with at most
$2n-1$ nodes. Its polynomial overhead is absorbed by the slack.
This proves the stated expected bound for one fixed program.

The arithmetic concentration input needs one explicit correction.
In the source's display (C.34), a crude bound on discarded values is
absolute; normalization by the smooth density needs an additional
$c_{\min}^{-1}$. With its notation, a sufficient replacement is

$$
 \frac{|\mathbb Ef_P-\mathbb ED_P^U|}{c_P}
 \ll dD^{C_0}\eta+
 \frac{Cd}{c_{\min}}
       \left(z^CU^{-1/\log z}+Uz/X_P+y^{-C_X}\right)
       +\frac{2\epsilon_1}{c_{\min}}.
$$

Here $D=\log N/\log\log N$ is the source's size parameter.
Its bound $c_{\min}\ge e^{-C_\rho\Lambda}$, the choice
$C_U>C_\rho+2$ and its existing $b_0C_X>2C_\rho+20$ absorb this
factor. The [termwise estimate](../notes/multilevel-concentration-input-review.md)
preserves the required concentration and cost exponents.

In bit length, the bootstrap changes the effective degree from
$O(\sqrt{n/\log n})$ to $O((n/\log n)^{1/3})$.
The next change must reduce the complete parent epoch: relation
acquisition, factor base, field pool, columns and square certification.
The same recursion alone retains their one-third scale. This conclusion
concerns the acquired bound, and is not a lower bound against other
constructions. The analytic descent and complete complexity proof in
this section are ordinary; the new Lean result is precisely the finite
ideal-product identity above.

The retained parent operations also explain why parameter tuning alone
does not lower this scale. Set $L=\log N$ and $b=\log B$.
Writing the base costs $\exp(\Omega(b))$. The current unconditional
certificate uses a prime of at least $(2d)!$ bits. Uniform geometric
proposals must pass the rational $B$-smoothness test with parameter
$u\ge L/(db)+5-O(1/b)$ (and $+6$ at internal levels); within the reviewed smooth-number range,
$\log(1/\rho)=(1+o(1))u\log u$. These retained charges give the ledger

$$
 \Phi_L(d,b)=\max\left\{b,d\log(d+1),
           \frac{L}{db}\log\left(2+\frac{L}{db}\right)\right\}.
$$

Its infimum is $\Theta(\Lambda)$, where
$\Lambda=L^{1/3}(\log L)^{2/3}$. Indeed suppose
$E=\Phi_L(d,b)\le\Lambda$. If $d<L^{1/4}$, the third term exceeds
$\Lambda$ eventually. Otherwise $d\le4E/\log L$, so
$u=L/(db)\ge L\log L/(4E^2)\ge L^{1/4}$ eventually. Thus
$E\ge L(\log L)^2/(16E^2)$. Conversely
$d\asymp(L/\log L)^{1/3}$ and $b\asymp\Lambda$ make every term
$O(\Lambda)$. The [operation-level derivation](../notes/multilevel-parent-scale.md)
specifies the proposal and certificate scope. It guides the next change
to those operations and asserts no lower bound for general factoring.

## 247. Exact relations among shared atoms

The large square certificate in Section 246 can be replaced. We first
change the descent to cancel good large ideal valuations over the integers,
then acquire exact multiplicative relations among its original atoms.
Keeping those atoms separate is essential: neither completed field
products nor their large signed powers need to be expanded.

In field $K_j=\mathbb Q(\alpha_j)$, an atom at $P=(a,b)$ is
$\xi_P=a-b\alpha_j$. Suppose its signed multiplicity is $c$ and a
good prime ideal above $\ell>B$ occurs with valuation $v$. Request
the existing child at that same field and root, and give its atom
multiplicity $-cv$. The active child's incoming valuation is one;
its other nonterminal prime divisors lie below the next cutoff.
Induction down the descent therefore cancels every good valuation
above $B$, including even valuations. Each insertion preserves the
modular row identity because its atom and rational correction together
evaluate to one. Bad primes and primes at most $B$ remain terminal.

This enlarged child list is covered by the source's existing formal
incidence count, which already includes every distinct cofactor prime.
One successful child is reused with its signed multiplicity. Its
search is not repeated for each unit of that multiplicity. All actual
occurrences and failed searches are still charged. With $O(\log n)$
levels and valuations below $n$, the multiplicities have
$O((\log n)^2)$ bits.

Let $S_j$ consist of the prime ideals above primes at most $B$ or
dividing the explicit bad-prime integer $D_j^*$. A completed row gives

$$
 g_i=(q_i,\gamma_{i1},\ldots,\gamma_{iJ})
       \in E^\times,\qquad E=\mathbb Q\times\prod_jK_j,
 \qquad \gamma_{ij}\in\mathcal O_{K_j,S_j}^{\times}.
$$

The rational component is supported on the base primes and the setup
prime $Q$. Put $b_j=\lceil\log_2\max(2,|D_j^*|)\rceil$.
The generated row group $H$ has free rank at most

$$
 r_*=\pi(B)+1+
       \sum_j\bigl(d_j(\pi(B)+b_j)+d_j-1\bigr).
$$

This uses $|S_j|\le d_j(\pi(B)+b_j)$ and the S-unit rank theorem;
no factorization of $D_j^*$ or S-unit basis is acquired. The fields
have odd degree, so their only roots of unity are $\pm1$. Hence
$\dim_{\mathbb F_2}(H/H^2)\le r_*+J+1$. Taking
$m=r_*+J+2$ rows forces their exact integer relation lattice to
contain a vector with an odd coordinate. The source's row-attempt
caps are enlarged to this actual $m$; their old values are not reused.

To acquire that relation without expanding rows, place every original
atom in its own field coordinate of $E$, with ones elsewhere. Include
the used rational primes and $-1$ in the rational coordinate. For this
explicit list $a_1,\ldots,a_s$, define

$$
 A:\mathbb Z^s\longrightarrow E^\times,
 \qquad A(u)=\prod_k a_k^{u_k}.
$$

The saved binary signed exponents form an integer matrix $C$ with
$A(Ce)=\prod_i g_i^{e_i}$.
[Lenstra–Silverberg, Theorem 1.11(i)](https://arxiv.org/pdf/1509.08843)
acquires integer generators $R_A$ of $\ker A$ in deterministic
polynomial time in these explicit atom and algebra descriptions.
The dimension of $E$ is $1+\sum_jd_j$; no compositum is formed.
Project an integer generating set of

$$
 \ker_{\mathbb Z}[\,C\mid-R_A\,]
       =\{(e,z):Ce=R_Az\}
$$

onto its $e$ coordinates. The resulting generators span exactly
$\mathcal L=\{e:\prod_i g_i^{e_i}=1\}$. This is an integral
kernel computation; clearing denominators in a rational nullspace
would not justify the claim. At least one generator has an odd
coordinate. Atom-relation acquisition, the integral kernel and its
projection all have polynomial bit cost in the full acquired input,
including dimensions, atom coordinates and binary exponents.

Choose an odd $e\in\mathcal L$ by a public deterministic rule and
write $e=v+2w$, where $v_i=e_i\bmod2$ and $w_i=\lfloor e_i/2\rfloor$.
The checked rows satisfy $R_i=h_i^2\pmod N$, with $h_i$ the private
root retained by the source. The exact tuple relation evaluates to
$\prod_iR_i^{e_i}=1$ in the localization generated by the original
unit atoms. Thus

$$
 X=\prod_{i:v_i=1}h_i,\qquad
 Y=\prod_iR_i^{-w_i},\qquad
 X^2=\prod_iR_i^{v_i}=Y^2\pmod N.
$$

Only modular powers with binary exponents are evaluated. Intermediate
rational pivots in the relation algorithm are never mapped modulo
$N$. Original atom denominators and modular inverses have the existing
gcd guards. Since $v\ne0$ and the choice of $e$ uses only public data,
the conditional independent root law is preserved, even for repeated
public rows. For odd $N$ with at least two distinct prime factors,
$\gcd(X-Y,N)$ is proper with probability at least $1/2$.

The [full construction](../notes/s-unit-relation-readout.md) gives
the literal descent, support, enlarged acquisition caps and localization
details. It removes the factorial certificate primes and algebraic
root reconstruction. It does not reduce the current number of atoms
acquired. At the existing parameters, its unspecified polynomial
processing degree retains $L_N[1/3,O(1)]$; interleaving with Section
246 preserves that section's explicit $10^{13}$ bound. The
[Lean companion](../notes/s-unit-relation-readout-formalization.md)
checks eleven finite statements, including shared-atom expansion,
the integral-preimage certificate and the displayed modular square
identity. Rank, acquisition, probability and complexity remain ordinary
proofs.

## 248. Acquiring a smooth marginal and preserving its joint conditions

Smoothness rejection itself can be removed for an unconstrained
integer value. Let $X,B\ge2$, $k=\mathrm{bitlength}(X)$ and
$h=\mathrm{bitlength}(k)$, with $k^4\le B$ and $B^h\le X$.
There is an exact uniform sampler for the $B$-smooth integers in
$(X,2X]$, returning their factorizations in expected polynomial bit
work in $k$. It requires neither an enumerated prime base nor a
smooth-number counting oracle.

For $1/2\le\alpha\le1$, independent geometric prime exponents give

$$
 \Pr(V_p=e)=(1-p^{-\alpha})p^{-\alpha e},\qquad
 \Pr(M=m)=m^{-\alpha}/Z_B(\alpha),\qquad
 Z_B(\alpha)=\prod_{p\le B}(1-p^{-\alpha})^{-1}.
$$

On the shell, accepting with probability $(m/(2X))^\alpha$ gives
every smooth integer equal retained mass. The Euler product is used
only in the proof. To generate the prime exponents without writing
the prime base, set

$$
 I_\alpha=\int_1^B t^{-\alpha}\,dt,
 \qquad w_a=\int_{a-1}^a t^{-\alpha}\,dt.
$$

Generate Poisson marks of mean $4I_\alpha$, choosing integer $a$
with probability $w_a/I_\alpha$. Reject composite marks. For a prime
$p$, write $q=p^{-\alpha}$, draw $J\ge1$ with probability
$(1-q)q^{J-1}$ and retain it with probability
$q/(4w_pJ(1-q))$. The retained counts of $(p,j)$ are independent
Poisson variables with mean $q^j/j$. Their product generating function
is $(1-q)/(1-qz)$, exactly the required geometric law.

Choose $\alpha$ uniformly from the finite rational grid

$$
 \alpha_j=1-j/k^2,\qquad
 0\le j\le\lfloor k^2/2\rfloor,
 \qquad B^j\le k^{4k^2}.
$$

Every grid point has $I_{\alpha_j}\le k^5$. One lies within
$1/k^2$ below the saddle point. The unconditional
[Hildebrand–Tenenbaum estimates, Theorems 1 and 3](https://tenenb.perso.math.cnrs.fr/PPP/Psi%2B.pdf)
give shell mass $\Omega(1/k)$ at that point and hence total trial
acceptance $\Omega(1/k^3)$. All accepted grid components have the
same uniform conditional law. Exact fair-bit comparisons use certified
intervals for rational powers and logarithms; their precision tails,
the Poisson marks and primality tests all have polynomial expected
cost. Products are capped only after a mark is retained. Fresh restarts
therefore give the claimed mean bound and almost-sure termination.
The [sampler proof](../notes/tilted-smooth-shell-source.md) supplies
the implementation, analytic range and finite-size details. This is
an ordinary proof, not a Lean-certified sampler.

The relation source needs a joint law. At a fixed internal parent,
write $t=rb-Qa$, retain $a\equiv sb\pmod\ell$, and put
$C=Q\ell$, $\lambda=(r-Qs)^{-1}\pmod C$. The exact remaining
denominator is

$$
 b=[\lambda t]_C,
 \qquad a=(rb-t)/Q,
 \qquad V/2<b\le3V/4,
 \qquad P^-(b)>B.
$$

Here $t$ lies in $[MV/16,MV/8]$ and is $B$-smooth. The denominator
has at most one admissible representative, so no hidden multiplicity
appears. On the source's good environments, a uniform smooth value
passes this mask with probability $\Theta(V/(M\ell\log B))$.
The [exact fiber calculation](../notes/smooth-value-modular-window.md)
also shows that a distinct eligible multiplicative move needs a reduced
multiplier at least $4C/(3V)$. Single-prime updates cannot provide a
conditioning step in the present range. These statements price those
particular samplers, not every possible joint construction.

In addition the same fixed field must satisfy
$0<|F(a,b)|/\ell\in\mathcal S_y$. Its current coefficient and point
windows give, with $L=\log N$ and $\beta=\log B$,

$$
 u_a\gtrsim U_L(d,\beta)
       :=\frac{L}{d\beta}+d+\frac{d^2\log L}{\beta}.
$$

The retained algebraic rejection estimate and explicit factor base
therefore have the balance

$$
 \inf_{d,\beta}\max\{\beta,
       U_L(d,\beta)\log(2+U_L(d,\beta))\}
       =\Theta\bigl(L^{1/3}(\log L)^{2/3}\bigr).
$$

For the lower estimate, $L\le\beta U_L^2$ and a budget $T$ bounds
$\beta\le T$ and $U_L=O(T/\log(2+T))$. Thus
$L=O(T^3/\log^2(2+T))$. Choosing
$d\asymp(L/\log L)^{1/3}$ and
$\beta\asymp L^{1/3}(\log L)^{2/3}$ attains the matching order.
The [operation-level proof](../notes/algebraic-value-acquisition-scale.md)
derives the parameter from the actual field heights and specifies the
source's uniform density range. This is a balance for those retained
operations, not a general factoring lower bound.

The next improvement must therefore acquire the modular window and
the fixed field's smooth value jointly, or replace the per-row descent
by another paid source of exact relations. A new source must also
control the full size on which Section 247's polynomial processing
acts: fields, rows, atoms, binary exponents and failed attempts. An
expected bound on data length alone is insufficient for a polynomial
of that random length; the resulting expected total work is the
quantity to bound.

## 249. Cancel partial rows before completing them

The preceding readout does not require every row to finish its descent
separately. We can acquire all combinations that cancel the remaining
ideal valuations across a supplied pool. The acquisition is polynomial
in the full written pool, without factoring either atom norms or
pairwise point determinants. It uses classical ideal refinement,
specialized to the terminal support already present in the construction.

Work first in one field. If $f$ has leading coefficient $A$ and
root $\alpha$, use $\beta=A\alpha$ and the explicit order
$\mathcal O=\mathbb Z[\beta]$. Its defining polynomial
$A^{d-1}f(T/A)$ is monic integral. An original atom
$\xi_P=a-b\alpha$ gives the integral ideal

$$
 I_P=(Aa-b\beta)\mathcal O,
 \qquad \mathcal N(I_P)=[\mathcal O:I_P]
                  =|A|^{d-1}|F(P)|.
$$

Let $T_S=|D|\prod_{p\le B}p$, where $D=eA\mathrm{disc}(f)$.
This written integer contains every prime dividing the order
discriminant. The base and this product are charged at their actual
sizes. No maximal order is computed.

For $M=\mathrm{bitlength}(\mathcal N(I_P))$, form the integral
saturation

$$
 J_P=\{x\in\mathcal O:T_S^Mx\in I_P\}
                  =\mathcal O\cap T_S^{-M}I_P.
$$

In the finite additive group $\mathcal O/I_P$, every strict increase
in the kernel of multiplication by $T_S^k$ at least doubles its
size. Equality at one step forces stabilization. Thus step $M$ has
removed exactly the primary components at primes dividing $T_S$.
The norm of $J_P$ is coprime to $T_S$, and its other valuations
are unchanged. Outside this support the order agrees with the
maximal order, so $J_P$ is invertible and has exactly the original
atom's nonterminal valuations.

Keep the nonunit $J_P$ in a list with their individual exponent rows.
Whenever $I+J=G\ne\mathcal O$, replace the pair by

$$
                 G,\quad IG^{-1},\quad JG^{-1},
$$

omitting unit ideals. Replace the corresponding exponent rows $u,v$
by $u+v,u,v$. Each original ideal retains its exact factorization.
All resulting ideals are integral and invertible. The potential

$$
        \Phi=\sum_{I\text{ in the list}}\log_2\mathcal N(I)
$$

drops by $\log_2\mathcal N(G)\ge1$ at each split. The number of
splits and the list length are therefore bounded by the sum of the
input norm bit lengths. At termination the nonunit ideals
$B_1,\ldots,B_r$ are pairwise coprime, and an acquired integer
matrix $E$ records $J_P=\prod_kB_k^{E_{kP}}$.

Each $B_k$ has a prime-ideal divisor that occurs in no other basis
ideal. It follows that, for every signed integer vector $u$,

$$
       \prod_P\xi_P^{u_P}\in\mathcal O_{K,S}^{\times}
                     \quad\Longleftrightarrow\quad Eu=0.
$$

These prime ideals are used only to prove the equivalence; they are
not factored or listed. HNF ideal sums, products, intersections and
inverses acquire the entire construction. For an ideal of norm $q$,
its inverse lies in $q^{-1}\mathcal O$ and is found by integer linear
congruences. All refined norms stay below the largest original norm,
so all HNF heights and denominators stay polynomial in the supplied
input length. The exponent rows have polynomial bit lengths as well.
The [full proof](../notes/gcd-free-ideal-refinement.md) gives these
operations and bounds. The underlying refinement is the classical
algorithm of [Ge, §§2 and 5](https://cr.yp.to/bib/1994/ge.pdf), applied
here without changing the order.

For several fields, combine the matrices in blocks. Let $C$ be the
saved signed row matrix and $m$ the number of genuine partial rows.
Their rational corrections must already have the declared terminal
support; otherwise rational residual valuations must also be included.
The acquired statistic is

$$
       r_V=\mathrm{rank}_{\mathbb Q}(EC),\qquad \nu=m-r_V.
$$

The row group's valuation image has free rank $r_V$, while its kernel
lies in the terminal S-unit group of free rank at most $r_*$. Thus
its total free rank is at most $r_V+r_*$. Its torsion contributes
at most $J+1$ dimensions modulo squares. Consequently

$$
                         \nu>r_*+J+1
$$

forces an odd exact relation among the original rows. Section 247
acquires that relation and reads the factor. The valuation kernel is
saturated, since its quotient embeds in a free abelian group; there
is no finite-index parity loss.

With fields and support fixed, adding one row increases the true
valuation rank by zero or one. Hence $\nu$ is nondecreasing and
increases by one exactly on a dependent new valuation column.
Recomputing the coprime basis changes its representation, but not
this true rank. The [pooled rank proof](../notes/pooled-ideal-valuation-kernel.md)
also gives an elementary alternative based on point determinants.

Only genuine fresh rows carry the independent private roots required
by the readout. Appending products of old rows and their saved roots
does not create factor progress. The new acquired kernel permits
shared cancellation and supplies a public stopping test; a positive
expected growth bound for $\nu$ under a paid fresh-row source is
still needed. The [Lean companion](../notes/pooled-valuation-kernel-formalization.md)
checks the finite kernel identities, including $\ker(WE)=\ker(E)$
when each basis column of $W$ has a nonzero private label. Ideal
refinement, rank, probability and bit complexity are ordinary proofs.

## 250. A divisor-block transition inside the modular window

There is also an acquired transition for the rational window in
Section 248. Let $E$ denote its eligible smooth numerators and retain
their factorizations. For a divisor $c$ of a current $t\in E$, put

$$
 \Omega_c=\{(u,b):T_-\le cu\le T_+,\ b_-\le b\le b_+,
                   \ cu\equiv\kappa b\pmod C\},
 \qquad K_c=|\Omega_c|,
$$

where $C=Q\ell$, $\kappa=r-Qs\pmod C$, and the integer endpoints
are the rounded source intervals. Since $c$ is smooth, it is a unit
modulo $C$. With $\sigma_c=\kappa c^{-1}\pmod C$ and
$u_-=\lceil T_-/c\rceil$, $u_+=\lfloor T_+/c\rfloor$,

$$
 K_c=\sum_{b=b_-}^{b_+}
 \left(\left\lfloor\frac{u_+-\sigma_cb}{C}\right\rfloor
       -\left\lfloor\frac{u_--1-\sigma_cb}{C}\right\rfloor\right).
$$

Euclidean floor-sum recurrences evaluate this count and every
denominator prefix in polynomial bit work. Uniform rank selection
and bisection then sample $\Omega_c$ exactly. No modulus-sized table
or smooth-fiber count is used.

Choose $c\mid t$ uniformly from its known factorization, draw a
uniform point of $\Omega_c$, and put $t'=cu$. Factor the smaller
integers $u,b$ with the available complete factorer. Reject unless
$t'$ is smooth and $b$ is rough. Otherwise accept with probability
$\min\{1,\tau(t)/\tau(t')\}$. For distinct eligible states the
actual transition is

$$
 P_{\rm div}(t,t')=
 \frac1{\max\{\tau(t),\tau(t')\}}
       \sum_{c\mid\gcd(t,t')}\frac1{K_c}.
$$

This is symmetric, so the uniform law on $E$ is invariant. The sum
describes the transition; the algorithm samples one divisor and
does not enumerate the sum. Mixing this transition with a direct
uniform proposal from $\Omega_1$ and a holding step retains the
original minorization $\asymp\rho/\log B$. It gives no improved
mixing estimate by itself.

At the current source parameters the proposed rational integers
have logarithm $O(L^{2/3}(\log L)^{1/3})$, where $L=\log N$.
The complete smaller-input factorer therefore charges each rational
transition expected work

$$
 \exp\bigl(O(L^{2/9}(\log L)^{7/9})\bigr)
                   =\exp(o(\Lambda)).
$$

This includes rejected proposals and is a fixed-input conditional
mean bound. The [transition proof](../notes/divisor-block-modular-kernel.md)
derives the floor recurrence, detailed balance and full costs.

A chain still needs an acquired starting state and a bound on its
conditional mixing or regeneration. Uniform marginal stationarity
alone does not give fresh uniform draws after conditioning on past
failures. Moreover the fixed field's smoothness predicate is still
required. Restricting this symmetric transition to that joint state
set preserves symmetry, but its norm factorization can cost
$\exp(O(\Lambda))$ at the source's permitted operand cap, and its
mixing need not match the rational chain. These are the acquisition
quantities to improve; no smaller complete exponent is inferred from
one cheap rational transition.

## 251. The top pair law shrinks the field pool

The field pool contributes a large part of the parent cost in Section
246. Its size was chosen using the deterministic ceiling
$Z_p\le U\tau_p$ to infer
$\mathbb E(Z_p/\tau_p)^2\le U$. The actual pair distribution gives
a polynomial second-moment bound instead. This changes the acquired
pool and lowers the complete leading constant, without changing the
point source or the final square readout.

Fix a rational environment $g$ in the common good event and an
admissible top prime $p$. Under the original raw field law, let

$$
 X_P(F)=\mathbf1_{\{0<|F(P)|\in\mathcal S_{Y_1}\}},\qquad
 Z_p=\sum_{P\in\mathcal A_p(g)}X_P,\qquad
 a_P=\mathbb E X_P,\quad \tau_p=\mathbb E Z_p.
$$

The one-point estimates give
$a_P\asymp\widehat\rho(2X_P^{\rm raw},Y_1)$ and

$$
           \tau_p\asymp
           \frac{V_0^2\rho_p\widehat\rho(2X_0,Y_1)}{p\log B}.
$$

This mean exceeds $\exp(\Lambda)$ uniformly for all sufficiently
large inputs: $V_0=Y_0^6$, $p\le2Y_0$, the density losses have
logarithm $O(\Lambda)$, and $\log Y_0/\Lambda\to\infty$.

For two distinct primitive points, $\Delta=|\det(P,P')|>0$.
Before its root-conditioning step, the source's two-point proof gives
the raw values as a mixture of odd lattice windows

$$
 W\cap\{(z_1,z_2):z_1,z_2\text{ odd},\quad
                    z_1\equiv\eta z_2\pmod{2\Delta}\},
 \qquad\gcd(\eta,2\Delta)=1,
$$

up to total-variation error $O(E^{-4})$. Thus no substitution of one
for a prime in a conditioned theorem is needed. The ordinary
smooth-indicator progression argument applies directly to this raw
window. Its padding inequalities are no weaker without root division.
The sharp saddle estimate
$1-\beta\ll\log D/\log Y_1$, together with the fixed ratio bound
for $\log Y_0/\log Y_1$, bounds the pair multiplier by a fixed
power of $D=\log N/\log\log N$. Central strips and the distributional
error remain negligible after normalization by both point densities.
Consequently

$$
       \mathbb E(X_PX_{P'})\le D^C a_Pa_{P'}\qquad(P\ne P').
$$

This bound holds for every nonzero determinant. There is no additional
rational cell estimate or independence assumption. Expanding the
actual finite count and using $X_P^2=X_P$ gives

$$
 \mathbb E Z_p^2
     =\tau_p+\sum_{P\ne P'}\mathbb E(X_PX_{P'})
     \le\tau_p+D^C\tau_p^2.
$$

It follows that $\mathbb E(Z_p/\tau_p)^2\le D^{C'}$ for a fixed
$C'$. These are expectations before field acceptance. Rejection
cannot be assumed independent of the count.

Now choose the explicit number of independent raw field slots

$$
            J=2^{m_b^2},\qquad m_b=\mathrm{bitlength}(n).
$$

It dominates every fixed power of $D$ and satisfies
$\log J=o(\Lambda)$. The same pool proof uses Chebyshev and Markov
to bound the fraction of top labels whose empirical normalized count
differs from one by more than $1/4$. Its failure term is now
$128D^{C'}/J$. The deletion of bad children and rejected fields still
has expected normalized loss at most $\theta_N+U\rho$, using the
original deterministic ceiling $U$. The pool therefore satisfies the
same lower and upper count bounds on at least three quarters of all
top labels, except with probability

$$
 \epsilon_{\mathcal G}+128D^{C'}/J+32(\theta_N+U\rho)=o(1).
$$

The average over labels avoids a union bound over the enormous top
band. The pool is fixed before private roots are drawn, so all later
root and rational-shape arguments are preserved. The
[arithmetic proof](../notes/top-pool-second-moment.md) supplies the
raw-lattice extension, normalized errors and accepted-pool inequalities.

Every cap using $J$ is recomputed: field slots, columns, row attempts,
character probes, finite interval samplers, precision and copying.
Retain the source's original certificate and reconstruction so that
its explicit arithmetic cost bounds still apply. The complete direct
work and two recursive call counts then have logarithmic coefficients

$$
 (a'_0,a'_1,a'_2)=
 (25\,789\,804\,100,\ 20\,000\,112,\ 25\,789\,803\,898)
$$

on the $\Lambda$ scale. The auxiliary inputs remain at most
$\lceil\sqrt{2N}\rceil$ and $\lceil N^{10^{-6}}\rceil$.
For $C_*=27\,000\,000\,000$ the three strict inequalities

$$
 a'_0<C_*,\qquad
 a'_1+2^{-1/3}C_*<C_*,\qquad
 a'_2+10^{-2}C_*<C_*
$$

close the same strong induction. All polynomial factors, outer
factor-tree work and uniform lower-order terms fit its fixed slack.
Finite exceptional inputs retain the source's persistent trial-divisor
backup. Thus one fixed program has complete expected work

$$
                         L_N[1/3,27\,000\,000\,000]
$$

for every fixed integer input. The
[complete recurrence calculation](../notes/reduced-pool-bootstrap-cost.md)
charges failed searches, original root reconstruction and all actual
auxiliary factorizations. This constant improvement uses the smaller
pool alone; it makes no numerical-degree assumption about the separate
relation-lattice algorithm. The one-third growth exponent is unchanged.

The [finite Lean companion](../notes/top-count-second-moment-formalization.md)
checks eight statements for the actual weighted Boolean count,
including its diagonal expansion, second-moment inequality, variance
identity and deviation bound. The arithmetic pair law, independent
pool coverage and complete complexity proof in this section are
ordinary mathematics.

## 252. Retuning the descent with its analytic ranges retained

The smaller field pool allows a second improvement of the complete
constant. We now set

$$
 \kappa=16384,\qquad q_*=8192,\qquad b_0=100,
 \qquad U_*=6q_*=49152,
$$

and retain $J=2^{m_b^2}$ and the source's integer cutoff recurrence

$$
 e_{i+1}=\max\left\{b_0dm_b,
          \left\lceil\frac{e_i+2dm_b}{q_*}\right\rceil\right\},
 \qquad e_0=\left\lfloor\frac{n-5}{2\kappa d}\right\rfloor-1.
$$

The new depth is
$j=\log D/(39\log2)+O(1)$. Keep the analytic amplification
$A=4^{j+10}=D^{2/39+o(1)}$, but use moment order
$m=\lceil1000A\rceil$. These last two quantities are used in the
proof; the program does not build the density proxy or execute a
loop of length $m$.

Changing the depth requires a new check of the concentration proof.
Its three controlling comparisons now read

$$
 4m\gamma_{\max}\log(2z)=D^{-3/13+o(1)},\qquad
 \eta_{{\rm FO},U}\le D^{-1/39+o(1)},\qquad
 A^5/d=D^{-1/13+o(1)}.
$$

Thus the growing-moment hypothesis and finite-pattern ranges still
hold. The weaker proxy error is sufficient: multiplying its logarithmic
decay by $m$ gives more than $10A\log D$, since $1000/39>10$.
The proxy deviation therefore retains failure probability at most
$D^{-10A}$. The corrected centering estimate from Section 246 is
used throughout; its discarded-value normalization is not omitted.

The remaining errors retain their required ranges as well. In
particular

$$
 D^{1/4}\gg D^{1/6}(\log\log N)^2
              \gg A(\log D)^2,
 \qquad A\log D=o(\Lambda).
$$

These inequalities pay the character residual, thin pairs, discarded
patterns and endpoint errors. The retained-cell and Bonferroni sizes
remain below the available $d\log Y$ widths. The normalized
total-variation errors decay on the larger $d\Lambda$ scale.
After transfer, the same incoming-measure failure target $D^{-2A}$
is available. Backward propagation remains effective because

$$
                   A/2^j=D^{1/39+o(1)},
$$

so $(A/2^j)\log D\gg(\log D)^2$, which dominates the
remaining logarithmic losses in the failure estimate.

The rational character range is a separate check. Its sufficient
conductor-to-endpoint ratio is now bounded by

$$
              \frac{12}{\kappa-7/2}+o(1)<\frac1{1000}.
$$

This has strict margin at $\kappa=16384$. The algebraic ratio still
tends to zero as $d\to\infty$. The small-conductor endpoint and
smoothness ranges also remain valid. The
[full range audit](../notes/retuned-descent-parameters.md) derives
these comparisons from the actual windows and the primary character
estimates, rather than applying statements with their former numerical
constants unchanged.

The candidate-density budget is recomputed directly. The same field
windows give

$$
 \log_2(2X_i)<6d(e_i+2dm_b),\qquad
 e_{i+1}\ge(e_i+2dm_b)/q_*.
$$

Hence the smoothness parameter is at most $U_*d$. The Dickman lower
bound, rational eligibility and denominator roughness retain
$p_{\rm den}=2^{-(U_*+10)dm_b}$. The large-mean estimates and the
top-pair argument of Section 251 remain uniform. Their fixed constants
may change; the explicit $J$ still dominates every fixed power of $D$.
The pool is fixed before private roots, and the same conservative
conditional epoch success probability $1/128$ is preserved.

The changed raw-value bound must be used in the executable recursion:

$$
 |F(P)|<N^{(3+6/b_0)/\kappa}<N^{1/4096}.
$$

Thus the two actual auxiliary caps are
$\lceil\sqrt{2N}\rceil$ and $\lceil N^{1/4096}\rceil$,
with the explicit requirement that every recursive input be strictly
smaller than $N$. The second cap applies to the raw form value, not
its expanded monic norm.

Retain and fully charge the original certificate, dense elimination
and algebraic square-root reconstruction. The column and retained-data
coefficient is $r=101$; the shape and search coefficient is
$s=r+2\kappa+10=32879$; the point-proposal coefficient is
$v=U_*+10=49162$. The complete direct-work and recursive-call
coefficients are therefore

$$
       a_0=s+v+2r+1=82244,\qquad
       a_1=s+1=32880,\qquad a_2=s+v+1=82042.
$$

These include failed trees, all actual auxiliary factorizations,
field scans, copied local states, character arithmetic and the final
readout. For $C=200000$ the strict induction margins are

$$
 a_0<C,\qquad
 a_1+2^{-1/3}C<a_1+4C/5=192880<C,
 \qquad a_2+4096^{-1/3}C=a_2+C/16=94542<C.
$$

The complete fixed-input expected bound is consequently

$$
                              L_N[1/3,200000].
$$

The same finite guards and persistent trial-divisor backup handle
exceptional sizes and give termination on every tape. Strict slack
absorbs the uniform lower-order terms and outer factor-tree cost.
This proof changes the complete leading constant while preserving
the one-third growth exponent. It is an ordinary analytic and
complexity proof; the finite count identities used in the field-pool
step remain the Lean scope of Section 251.

## 253. Reusing private roots through their actual relation space

The shared-atom construction extends to rows that reuse private roots.
Let $h_1,\ldots,h_s$ be independent uniform units modulo an odd
semiprime $N=pq$, $p\ne q$, and expose only $\sigma_v=h_v^2$.
For a public integer matrix $B$, the represented row squares are

$$
 R_i=\prod_v\sigma_v^{B_{vi}},\qquad
 p_i=\prod_vh_v^{B_{vi}},\qquad p_i^2=R_i.
$$

Suppose the acquired atom columns $C_i$ represent these rows, and let
$\mathcal L=\ker(A\circ C)$ be their exact integer relation lattice.
Section 247 acquires this lattice in polynomial work in the full field,
atom and binary exponent descriptions. For $e\in\mathcal L$, write
$e=\epsilon+2w$ coordinatewise, with $\epsilon_i\in\{0,1\}$.
The computed roots

$$
 X=\prod_i p_i^{\epsilon_i},\qquad Y=\prod_iR_i^{-w_i}
$$

satisfy $X^2=Y^2$ and

$$
                         XY^{-1}=\prod_vh_v^{(Be)_v}.
$$

Thus $Be\bmod2$ is the parity that matters for the private-root
argument. Conditional on the entire public acquisition, the $h_v$
remain independent uniform points in their four-element square fibers.
A nonzero seed parity makes $XY^{-1}$ uniform among the four roots
of one, giving a proper factor with probability $1/2$.

More is available from the same roots. Select relations whose seed
parities form a binary basis of rank $r$. The induced map from the
product of the seed fibers onto $r$ root-of-one coordinates is
surjective, with equal fibers. The $r$ readouts are therefore jointly
independent, and their failure probability is exactly $2^{-r}$.
Earlier failures do not spoil the next test outside their parity span.
All relation selection must use the public data; additional exposure
of private roots is outside this conditional law. If $Be=0$ over the
integers then $X=Y$ identically. If $Be$ is even but nonzero, the ratio
is public and may yield a factor, but it has no fresh-root guarantee.

This gives a sharper stopping test for unfinished rows. With the exact
outside-support matrix $V$ from Section 249, acquire an integer basis
$Q$ of $\mathcal K_S=\ker_{\mathbb Z}(VC)$ and compute

$$
                   \eta=\mathrm{rank}_{\mathbb F_2}(BQ\bmod2).
$$

The image $H_S=A(C\mathcal K_S)$ consists of S-units and obeys
$\dim(H_S/H_S^2)\le t_*=r_*+J+1$. The kernel of
$\mathcal K_S/2\mathcal K_S\to H_S/H_S^2$ is
$(\mathcal L+2\mathcal K_S)/2\mathcal K_S$: a square in the
generated subgroup has a preimage there, so its exponent differs from
twice another preimage by an exact relation. Applying the seed map
can lose at most $t_*$ dimensions. Consequently

$$
 \mathrm{rank}_{\mathbb F_2}(B\mathcal L\bmod2)\ge\eta-t_*.
$$

An acquired surplus of $r$ therefore forces at least $r$ independent
tests. With fixed seeds, fields and support, each new row increases
$\eta$ by zero or one. Taking $B=I$ recovers the previous rank defect.

There is also an exact compression of the complete quotient family.
Suppose each vertex square has an acquired atom column $D_v$, and
edge representations are obtained by taking these vertex quotients.
Then $C=DB$, where $B$ is the oriented incidence matrix, and

$$
 B\mathcal L_{\rm edge}
       =\ker(A\circ D)\cap\mathrm{im}_{\mathbb Z}B.
$$

The integer incidence image consists of vectors with coordinate sum
zero in each connected component. A spanning forest has exactly the
same image. Orienting its edges toward the component roots gives an
explicit lift: the coefficient on an edge is the sum of the desired
vertex coefficients in the subtree below it. These sums add only
$O(\log s)$ exponent bits. Intersecting the vertex relation lattice
with the component-sum constraints and lifting its generators therefore
preserves all attainable seed exponents. For an implicitly specified
complete quotient family, no quadratic edge list is needed. A supplied
arbitrary graph still requires reading its actual edge list.

Extra edges can matter when they acquire new arithmetic representations,
so that $C$ no longer factors as $DB$. The probability of finding such
edges has a useful exact form. Fix a public subset $S$ of the square
group with density $\rho>0$. At vertex $i$, retain one edge to an
earlier vertex if any quotient lies in $S$. The selected graph is a
forest. Its size $F_s$ satisfies

$$
 \mathbb E F_s=\sum_{i=1}^s\bigl(1-(1-\rho)^{i-1}\bigr)
             =s-\frac{1-(1-\rho)^s}{\rho}.
$$

Condition on the square at vertex $i$: its quotients with the earlier
independent squares are independent uniform group elements. This proves
the formula without assuming independence of all pair tests. In the
sparse range it gives $\mathbb E F_s\sim\rho s(s-1)/2$.
For $\mu=\binom{s}{2}\rho\ge16$ and $(s-2)\rho\le1/16$,
the finite pair-count argument gives
$\Pr(F_s\ge\mu/4)\ge1/2$.

The work of finding the forest is separate. Scanning each vertex's
earlier neighbors in a fixed order until the first hit uses exactly
$\mathbb E F_s/\rho$ membership tests in expectation. Thus the
quadratic growth in candidate pairs saves seed draws but does not by
itself save the arithmetic tests. The selected quotient squares also
have a conditioned distribution; they cannot be substituted as fresh
uniform seeds in another round without a new proof.

The [full construction](../notes/shared-root-quotient-readout.md)
includes the exact kernel acquisition, the finite pair-count estimate
and the conditional-history guard. The
[Lean companion](../notes/quotient-star-compression-formalization.md)
checks the concrete incidence, component sums, star lift and quotient
product identities for the complete within-component family. The rank,
probability and complexity arguments in this section are ordinary
proofs. They improve the representation and readout of shared rows;
they leave the complete bound of Section 252 unchanged. The next
operation is an arithmetic search that raises the acquired seed-visible
rank at lower total cost.

## 254. Conditioning on a composite ideal before sampling a point

There is an acquired way to impose a whole residual ideal on the next
linear atom. Write $\beta=A\alpha$ and $\mathcal O=\mathbb Z[\beta]$,
where $A$ is the leading coefficient of the supplied polynomial.
Let $J$ divide the saturated ideal of $Aa_0-b_0\beta$ for a primitive
point $(a_0,b_0)$, and put $q=[\mathcal O:J]$. Its support is away
from $A\,\mathrm{disc}(f)$. If $q>1$, primitiveness gives
$\gcd(b_0,q)=1$. Thus $r=a_0b_0^{-1}\bmod q$ is computable.

The quotient $\mathcal O/J$ is killed by $q$, and its atom relation
gives $\beta=Ar$. It is therefore generated additively by one and
is isomorphic to $\mathbb Z/q\mathbb Z$. In particular,

$$
 J=(q,\beta-Ar),\qquad
 Aa-b\beta\in J\quad\Longleftrightarrow\quad a\equiv rb\pmod q.
$$

Substituting $a=rb+qz$ converts any bounded rational point polygon
with a fixed number of facets into a two-dimensional integer polygon.
The earlier Euclidean counter supplies its exact count and, through
coordinate cuts and integer unranking, a uniform geometric sample.
The count is polynomial in the supplied binary data; sampling has
polynomial expected work. No factorization of $q$ or enumeration of
its residue classes is needed. Primitive, rough and smooth predicates
are subsequent conditions whose acceptance has not been estimated by
this geometric construction.

The amount of reusable norm has an exact restriction. Two different
primitive points, normalized by positive second coordinate, in the
box $|a|,b\le V$ satisfy

$$
               q\mid ab'-a'b,\qquad 0<|ab'-a'b|\le2V^2.
$$

Hence $q\le2V^2$. For a short patch $P_{u,v}=uP_0+vQ_0$,
$|u|,|v|\le T$, with $\det(P_0,Q_0)\ne0$, every shared good prime-ideal label divides
$\det(P_0,Q_0)(uv'-u'v)$. After removing the support of the first
determinant and all primes up to $2T^2$, distinct normalized patch
atoms have pairwise coprime residual ideals. Every nonunit residual
then has a private valuation coordinate. Enlarging the terminal
support to obtain this statement must be charged in its rank bound.

Higher-degree atoms give a larger acquired coefficient lattice, but
their index needs care. For $h(T)=\sum_{j=0}^t c_jT^j$,
$1\le t<d$, the map $c\mapsto A^th(\alpha)\bmod J$ has image
order $q_t\le\mathcal N(J)$, which is acquired by integer lattice
arithmetic. Only when it is onto may one replace $q_t$ by
$q=\mathcal N(J)$. Under this surjectivity condition, if the box $|c_j|\le V$ contains $t+1$
independent vectors in this lattice, Hadamard's inequality gives

$$
                  q\le(t+1)^{(t+1)/2}V^{t+1}.
$$

The retained resultant bound is
$|\mathrm{Res}(f,h)|\le\|f\|_2^t\|h\|_2^d$.
After the largest norm removal permitted by that full-rank budget,
its logarithmic reference still contains
$t\log C_f+(d-t-1)\log V$, where $C_f=8MH$ is the source's
coefficient envelope. For $t\le(d-1)/2$ the old one-third balance
remains; for larger $t$, the coefficient-height contribution alone
is at least a constant times $\log N$. These are statements about
the retained reference bounds, not lower bounds on actual resultants.
Lower-dimensional fibers and specially small-resultant families need
their own analysis. Neither uniform sampling in variable dimension
nor a cheaper relation source follows merely from an acquired HNF.

The [full proof](../notes/composite-ideal-conditioned-atoms.md)
includes the exact integral normalization, a sufficient surjectivity
condition and the two degree ranges. This is an ordinary arithmetic
and acquisition proof. It supplies a geometric conditional operation
for the shared search; the complete factoring bound is unchanged.

## 255. Prescribing prime values while retaining independent seed squares

The field and its points can be constructed jointly, avoiding a
smoothness search for one explicit family. Take odd $d\ge3$, handle
$3\mid N$ by a gcd, and draw $d$ independent uniform unit seeds
with exposed squares $\sigma_i=h_i^2$. CRT gives distinct increasing
integers $0<a_i<3Nd$ with

$$
                 a_i\equiv\sigma_i\pmod N,
                 \qquad a_i\equiv0\pmod3.
$$

Choose $3<A<6N$ with $A\equiv1\pmod3$ and
$A\prod_i\sigma_i\equiv3\pmod N$. The polynomial

$$
                        f(T)=A\prod_{i=1}^d(T-a_i)+3
$$

is primitive and Eisenstein at $3$, has $f(0)=0\bmod N$, and
satisfies $f(a_i)=3$ for every $i$. All choices use only the exposed
squares. The coefficients have $O(d(n+\log d))$ bits, so the actual
construction after exposing the seeds is polynomial in $n,d$; including
their acquisition gives polynomial expected work. There is no claim that the
coefficient $A$ has been factored.

For $K=\mathbb Q(\alpha)$, $f(\alpha)=0$, put
$\zeta_i=a_i-\alpha$. Then

$$
           \mathrm N(\zeta_i)=3/A,
           \qquad \prod_i\zeta_i=3/A,
           \qquad \zeta_i\longmapsto\sigma_i\pmod N.
$$

The last map is acquired using the monic integral model
$\beta=A\alpha\mapsto0$ and localizing only at known modular
units. All principal fractional ideals $(\zeta_i)$ are equal.
Away from $3A$, the atoms are locally integral and their product
has valuation zero. Above a prime dividing $A$, a negative valuation
forces $v(\alpha)<0$, and every $v(a_i-\alpha)$ is then equal.
Above $3$, the product identity and $3\mid a_i$ give the common
valuation $v(3)/d$. These cases prove the equality without factoring
$A$ or computing the maximal order. Thus the quotients
$\zeta_i/\zeta_d$, $i<d$, are genuine norm-one units.

The exact relation rank can be computed from the same construction.
Because the $a_i$ are separated by at least three, the polynomial
has one real root $\alpha_j$ in each interval $(a_j-1,a_j+1)$.
At its endpoints the product term has magnitude at least
$2^{d-1}>3/A$, and the two signs differ. For

$$
                         M_{ji}=\log|a_i-\alpha_j|,
$$

every off-diagonal entry is positive, while each row sum is
$\log(3/A)<0$. Therefore
$|M_{jj}|>\sum_{i\ne j}|M_{ji}|$. If $Me=0$, a coordinate of
largest absolute value contradicts this strict diagonal dominance
unless $e=0$. The $d$ atoms are multiplicatively independent, and
their $d-1$ unit quotients are independent as well. A graph relation
among their reused quotients consequently has integer seed exponent
$Be=0$ and yields identical roots in Section 253's readout.

Adding the scalar $3/A$ does not change this conclusion. Its sole
relation with these atoms is $(1,\ldots,1,-1)$; its available private
root is $\prod_i h_i$. The actual seed matrix $[I\mid\mathbf1]$
kills the relation. An independent root of that fixed residue would
require another acquisition.

Changing the constants in this linear family cannot freely change
the signature. More generally, suppose
$f(T)=A\prod_i(T-a_i)+c$ is irreducible, the distinct $a_i$ are
integers, and all $(a_i-\alpha)$ equal one fractional ideal $J$.
Let $g>0$ be the gcd of the differences $a_i-a_1$. Since $g\in J$,

$$
           |c/A|=\mathrm N(J)\le g^d,
           \qquad b_i=(a_i-a_1)/g\in\mathbb Z,
           \qquad |t|=|(c/A)/g^d|\le1.
$$

The normalized polynomial is $\prod_i(T-b_i)+t$. If $d\ge5$,
its product at every $b_i\pm1/2$ has magnitude at least

$$
                  \frac12\frac12\frac32\frac32\frac52
                         =\frac{45}{32}>1.
$$

These are the five smallest possible distances to distinct integer
centers; further distances exceed one. The perturbation $t$ preserves
the opposite endpoint signs, giving $d$ real roots. Every field in
this equal-norm, common-ideal integer-linear family is therefore
totally real for $d\ge5$.

For a cubic, sort and shift the normalized centers to $0<u<v$.
If $v\ge5$, the six half-unit endpoint magnitudes are at least
$9/8$, so the field is again totally real. A complex pair requires
$0<u<v\le4$. After preprocessing $\gcd(N,6)=1$, each of the at
most $36$ labeled patterns imposes

$$
 v(\sigma_{\rm middle}-\sigma_{\rm left})
       =u(\sigma_{\rm right}-\sigma_{\rm left})\pmod N.
$$

Given two independent square residues, it determines at most one
value of the third. The probability is at most $36/|G|$, where
$G=(\mathbb Z/N\mathbb Z)^{\times2}$; selecting triples of distinct
indices from a pool of $s$ independent seeds gives the bound
$36\binom{s}{3}/|G|$. This permits public
selection of the polynomial and CRT representatives after the seeds
are exposed. It concerns this signature construction, not other
possible factor exits. For distinct odd semiprimes, $|G|=\Theta(N)$.

The [full construction and proof](../notes/prescribed-norm-seed-family.md)
separate prescribed prime polynomial values from the unfactored norm
denominator. The rank, ideal and probability arguments are ordinary.
The [cubic Lean companion](../notes/cubic-integer-endpoints-formalization.md)
checks the actual six signed endpoint values and their margins after
the shift. The real-root and higher-degree arguments remain ordinary.
This construction supplies cheap units with an exactly determined
rank, rather than a smaller complete factoring bound.

It also identifies a different arithmetic target. In any odd-degree
field with $r_2\ge1$ complex pairs, $d$ atoms with positive norms
whose principal fractional ideals are equal generate a group of rank at most
$d-r_2$. Its torsion is trivial: the field's only possible roots of
unity are $\pm1$, and the positive norm condition excludes $-1$.
The exact relation lattice is therefore saturated and has rank at
least $r_2$. If those atoms represent $d$ independent seed squares,
it supplies at least $r_2$ independent visible parity relations.
Section 253 then gives failure at most $2^{-r_2}$.

The theorem applies to nonlinear atoms as well. What is required is
an actual constructor using only the exposed squares and public coins,
preserving those independent seed images and having polynomial expected
total work, with the common-ideal and signature properties proved.
The linear construction above cannot provide it. A generic larger
coefficient box retains Section 254's cost, so the next attempt must
construct the needed resultants and ideal equalities directly.

## 256. Mixed signature with an explicit quadratic norm equation

Mixed signature and independently seeded quadratic atoms can be acquired
together. Let $d=2m+1$, $m\ge1$, and expose independent unit squares
$\sigma_0,\ldots,\sigma_m$ modulo $N$, after the gcd with $3$.
Choose an integer lift $u$ of $\sigma_0$. CRT supplies distinct
positive multiples $c_i$ of $3$, each smaller than $3N(m+1)$, with
$u^2+c_i\equiv\sigma_i\pmod N$. It also supplies $3N<A<6N$,
$A\equiv1\pmod3$, and $Au\prod_i\sigma_i\equiv3\pmod N$.
Put

$$
 P(Y)=Y\prod_{i=1}^m(Y^2+c_i),\qquad a=3/A<1/2,
 \qquad F(T)=A P(T+u)-3.
$$

Before translation, the polynomial is primitive and Eisenstein at $3$.
Moreover $F(0)=0\bmod N$. These choices have polynomial bit cost
after the seeds are exposed, and the entire acquisition has polynomial
expected work. If $\gamma$ satisfies $P(\gamma)=a$, the supplied
modular map sends $\gamma$ to $u$ and $\gamma^2+c_i$ to
$\sigma_i$. The integral model $\beta=A\gamma$ has monic equation
$T\prod_i(T^2+A^2c_i)-3A^{d-1}$ and maps $\beta$ to $Au$.
Only $A$ and the original unit-valued atoms are localized.

The norms and ideals are

$$
 \mathrm N(\gamma)=a,\qquad
 \mathrm N(\gamma^2+c_i)=a^2,
 \qquad J=(\gamma),\qquad (\gamma^2+c_i)=J^2.
$$

For the ideal equality, away from $3A$ all atoms are locally integral
and their product has valuation zero. Above $A$, $v(\gamma)<0$,
so the quadratic term is uniquely smallest. Above $3$, the product
identity forces $d v(\gamma)=v(3)$ and
$2v(\gamma)<v(3)\le v(c_i)$. Thus the same equality of valuations
holds everywhere. No maximal-order computation or factorization of
$A$ is used.

The derivative

$$
 P'(x)=\prod_i(x^2+c_i)+2x^2\sum_i\prod_{j\ne i}(x^2+c_j)>0
$$

shows that the field has signature $(1,m)$. Its unit rank is $m$;
the generated atoms have one ideal direction and positive norms, so
their torsion-free group has rank at most $m+1$. There are $m+1$
seeded rows. This calculation supplies no rank surplus and makes no
claim that these particular atoms are independent.

The next quadratic can be tested without expanding a large expression.
For $q(T)=T^2+bT+c$, compute the remainder of $P$ modulo $q$ as
$v+u_1T$. Start with $(v,u_1)=(0,1)$; each factor $T^2+c_i$ gives

$$
 v'=(c_i-c)v+bcu_1,
 \qquad u_1'=-bv+(c_i-c+b^2)u_1.
$$

The trace is $S(b,c)=2v-bu_1$, and the exact resultant identity is

$$
 \mathrm N(q(\gamma))
   =a^2+c\prod_i((c-c_i)^2+b^2c_i)-aS(b,c).
$$

Thus the desired norm is equivalent to

$$
                 A c\prod_i((c-c_i)^2+b^2c_i)=3S(b,c).
$$

This is an acquired $O(m)$-step arithmetic contraction with polynomial
intermediate bit lengths. If $b,c\in3\mathbb Z$, this exact norm
also proves $(q(\gamma))=J^2$: at $3$ and above $A$ the leading
term has the required uniquely smallest valuation, and outside $3A$
integrality and the norm rule out any remaining valuation. For a fresh
target square $\sigma$, its modular image is imposed by
$c\equiv\sigma-u^2-bu\pmod N$. A successfully acquired extra
independent row would exceed the rank ceiling.

Several candidate classes can be removed exactly. Since $\gamma^2$
generates this odd-degree field,

$$
         \mathrm N(\gamma^2+c)=a^2+c\prod_i(c-c_i)^2,
$$

so changing only the constant gives existing rows or $\gamma^2$.
If a monic integer quadratic $q$ has a nonreal root $\theta$, its
norm equation gives $|P(\theta)-a|^2=a^2$, hence
$|P(\theta)|<1$. But $|P(\theta)|^2=\mathrm{Res}(q,P)$ is a
nonnegative integer. It vanishes, forcing $q=T^2+c_i$ for some $i$.
If $q$ is reducible, its roots are integers; the same equation and
$1/a>2$ force both roots to be zero. Therefore every new monic
integer quadratic at this norm has positive nonsquare discriminant.

The [construction and ideal proof](../notes/mixed-signature-quadratic-seed-family.md)
are ordinary. The
[Lean contraction](../notes/mixed-quadratic-norm-formalization.md)
checks the actual remainder multiplication, factor-list evaluation,
norm, trace and shifted root product over a commutative ring.
Finding coefficients is separate from evaluating them. Nor is the
restriction to monic quadratics a requirement of the factor readout;
more general atoms with compact descriptions remain available.

## 257. A complete root-fiber source and an integral interpolation test

Independence of the public squares is stronger than the readout needs.
For a distinct odd semiprime $N=pq$, take a uniform unit $t$ and set

$$
                   h=(t+t^{-1})/2,\qquad v=(t-t^{-1})/2.
$$

Expose $v$ and retain $h$. The map is a bijection from units to the
full conic $h^2-v^2=1$: its inverse is $t=h+v$, with inverse unit
$h-v$. Consequently, conditional on any public $v$, every root of
$v^2+1$ occurs with equal weight. Unit status is determined by $v$,
so retaining unit roots preserves the entire four-element fiber.
Independent calls give the product of these conditional fiber laws.
This acquires the positive quadratic $(T+v)^2+1$ with its required
private root in polynomial expected work. The public square
$v^2+1$ is generally not uniform in the square group.

The actual implementation samples $t$ uniformly in $[1,N)$, returning
a proper gcd when $t$ or $h$ is a nonunit and retrying only when
$h=0\bmod N$. If $a_r$ denotes the number of roots of $-1$ modulo
$r\in\{p,q\}$, the raw retry probability is exactly
$a_pa_q/(N-1)$. All other outcomes return a factor or a unit root.
Fair-bit range sampling, gcds, inversion and the returned coefficients
therefore have fixed-input expected $O(n^3)$ work under the stated
padded arithmetic implementation. The
[source proof](../notes/conic-root-source.md) gives the complete
conditional law and accounts for retries. The
[Lean core](../notes/conic-root-source-formalization.md) checks the
actual ring-unit, conic and fixed-offset fiber equivalences. The
probability and bit-work arguments remain ordinary.

The local source does not settle global interpolation. An explicit
integral construction illustrates what must still be paid. For $s\ge1$
and integers $w,v_1,\ldots,v_s$, let

$$
 h_i(T)=(T+w)(T+v_i)+1,
 \qquad f(T)=\frac{\prod_i h_i(T)-1}{T+w}.
$$

This is monic and integral of degree $2s-1$, even without comaximal
moduli. The recursion $f_k=h_kf_{k-1}+T+v_k$, $f_0=0$, acquires
it in polynomial work. Its remainders are $T+v_i$, and the atoms
in $\mathbb Z[T]/(f)$ are actual norm-one units with product one.
Irreducibility and a particular signature are not asserted.

If a public $m$ has $m+w$ invertible modulo $N$, assigning
$h_i(m)=\sigma_i$ gives the exact equivalence

$$
               f(m)=0\pmod N
                    \quad\Longleftrightarrow\quad\prod_i\sigma_i=1.
$$

For independent uniform square seeds this has probability $1/|G|$.
Enforcing it by making the last private root the inverse product of
the earlier ones makes the known relation's seed parity zero. If
independent roots happen to meet the constraint, their product already
supplies the root-of-one test before the field is built.

There is a separate integral obstruction for the conic quadratics.
If an integer polynomial has remainders $T+a$ and $T+b$ modulo
$(T+a)^2+1$ and $(T+b)^2+1$, evaluation at $-a+i$ and $-b-i$
forces $(b-a)+2i$ to divide $2i$ in $\mathbb Z[i]$. Norms force
$a=b$. This rules out that particular pair of prescribed remainders
in every degree, while leaving the conic source and other prescriptions
intact. The [full integral argument](../notes/integral-quadratic-unit-crt.md)
separates global units from rational elements merely having norm one.

## 258. Constant-probability coverage with short power descriptions

For semiprimes, the mixed-signature construction has a stronger
existence property than its monic-quadratic extension. Use $m=3$,
so the degree is seven, with the original uniform-unit-square source.
Its three supplied units

$$
            U_i=(\gamma^2+c_i)/\gamma^2,
            \qquad R_i=\sigma_i\sigma_0^{-2}\pmod N
$$

have norm one and trivial principal ideals. Conditional on $\sigma_0$,
the images $R_1,R_2,R_3$ are independent uniform elements of

$$
          G=\mathrm{QR}_N\simeq C_{(p-1)/2}\times C_{(q-1)/2}.
$$

The decomposition is used only in the proof. No group order or factor
is supplied to the constructor.

For each prime $\ell$ dividing $|G|$, its primary component has
quotient dimension $r_\ell\le2$ modulo multiplication by $\ell$.
Three uniform vectors span that quotient with probability
$\prod_{j=0}^{r_\ell-1}(1-\ell^{j-3})$. Spanning is equivalent
to generating the primary group: the quotient by the generated
subgroup would otherwise be a nonzero finite group on which
multiplication by $\ell$ is surjective, which is impossible.
The primary components are independent. Therefore

$$
 \Pr(\langle R_1,R_2,R_3\rangle=G)
       \ge\frac1{\zeta(2)\zeta(3)}>\frac25.
$$

Integral comparison gives $\zeta(2)<2$ and $\zeta(3)<5/4$,
so this is an exact uniform bound for every fixed admitted semiprime.
A proper gcd during seed acquisition is already a factor exit;
the same uniform-source coupling gives the factor-or-coverage bound.
The coverage event is not claimed to be publicly detected.

On this event, every target square $\sigma\in G$ has exponents

$$
 \prod_{i=1}^3R_i^{e_i}=\sigma\sigma_0^{-2},
 \qquad 0\le e_i<\mathrm{ord}(R_i)\le|G|<N.
$$

Consequently

$$
 \chi=\gamma^2\prod_iU_i^{e_i},
 \qquad (\chi)=J^2,
 \qquad \mathrm N(\chi)=a^2,
 \qquad \chi\longmapsto\sigma.
$$

This is a polynomial-size description on the original shared atoms:
the three exponents use at most $3n$ bits. Expanding the powers into
field coordinates can require much larger height and is unnecessary
for the shared-atom relation method. The existence statement is
simultaneous for every target; it includes a further independently
sampled square without imposing a quadratic coefficient restriction.

Acquiring the exponent vector remains a separate computation. A
proposed vector is checked by polynomial-time modular powering. Once
it is supplied, a compatible root is computed without field expansion:

$$
       k=\sigma_0^{\,1-\sum_i e_i}\prod_i h_i^{e_i}\pmod N,
       \qquad k^2=\sigma.
$$

Comparison with a fresh private root of $\sigma$ then has the usual
conditional success probability $1/2$. Choosing the exponents first
and manufacturing the target root from this expression supplies no
fresh ambiguity. Likewise, the characteristic-zero atom-relation
algorithm does not acquire an unknown column from its modular image.

The [coverage proof](../notes/mixed-unit-image-coverage.md) settles
existence and compressed size with constant fixed-input probability.
The remaining operation is paid modular representation, including
behavior when the sampled images fail to generate. The conic source
of Section 257 has a different public distribution and does not
inherit this coverage estimate. These ordinary results leave the
complete bound of Section 252 unchanged.

## 259. Seven square tests with an acquired modular readout

There is a smaller operation to attempt than finding all modular
coordinates. In the degree-seven construction, factor $X^2-U_S$
over $K$ for each of the seven nonempty subsets $S\subseteq\{1,2,3\}$.
All input degrees are fixed and their coefficient bit lengths are
$O(n)$. Polynomial factorization over the supplied number field
therefore acquires every successful root with polynomial bit cost.
This is a direct use of Lenstra's algorithm, with its hypotheses and
sizes recorded in the [readout proof](../notes/mixed-unit-square-readout.md).

The root's rational-coordinate denominators need not be invertible
modulo $N$. An integral multiplier resolves this when the selected
modular root is simple. Put $\beta=A\gamma$ and

$$
 g(T)=T\prod_i(T^2+A^2c_i)-3A^6,
 \qquad m=Au\pmod N.
$$

If $v^2=U_S$, then $v$ is an algebraic integer and
$g'(\beta)v=H(\beta)$ for an integer polynomial $H$ of degree
below seven. Indeed, summing
$v_jg(T)/(T-\beta_j)$ over the conjugates gives a Galois-invariant
polynomial with algebraic-integer coefficients. It equals $H$.
Computationally, multiplying the acquired power-basis root by $g'$
and reducing modulo $g$ obtains $H$ directly.

If $\gcd(g'(m),N)=1$, set $Y=H(m)/g'(m)\bmod N$. The integer
polynomial

$$
 H(T)^2T^{2\lvert S\rvert}
       -g'(T)^2\prod_{i\in S}(T^2+A^2c_i)
$$

is divisible by the monic $g$. Evaluation, followed by inversion of
the verified units $m$ and $g'(m)$, proves $Y^2=\prod_{i\in S}R_i$.
Thus no evaluation of an arbitrary rational denominator is assumed.
A proper derivative gcd is a factor; a gcd of $N$ rejects the family.

Since

$$
 g'(m)=A^6\prod_i\sigma_i
                \left(1+2\sum_iR_i^{-1}\right)\pmod N,
$$

conditioning on $R_1,R_2$ leaves at most one bad $R_3$ in each
prime's square group. The CRT coordinates are independent, so the
total-modulus rejection probability is at most $4/\varphi(N)\le1/6$.
For a public choice of nonempty successful $S$, the private product
$X=\prod_{i\in S}(h_i h_0^{-2})$ has the full root fiber.
Consequently $\gcd(X-Y,N)$ is proper with conditional probability
$1/2$. One complete attempt has polynomial expected work.

The remaining probability concerns a square product and a usable map
jointly. No independence between these events is assumed. The explicit
double-cover construction in the readout proof explains the guard's
role: it produces an algebraic square, but its two residue branches
merge at the chosen primitive element, forcing the derivative to
vanish modulo both factors.

## 260. Changing the local square classes without changing the seed images

The CRT lifts control more than coefficient size. Choose $A$ odd
and $c_i\equiv i\pmod4$ for $i=1,2,3$, retaining their original
congruences modulo $3$ and $N$. This preserves the field construction
and all modular images. Nevertheless all seven products $U_S$ are
nonsquares in $K$.

Here is the obstruction. In $R=\mathbb Z_{(2)}[\gamma]$, reduction
modulo two gives a reduced degree-seven algebra. Every square root
in $K$ of an element of $R$ therefore belongs to $R$: a minimal
power-of-two denominator would give a nonzero nilpotent after
reduction. For $U(c)=1+c\gamma^{-2}$, the lift $B(c)=1+c\gamma^{-1}$
has a normalized square defect modulo four. At residues $1,2,3$ the
three defects are, with $z=\gamma\bmod2$,

$$
                 \frac{z}{(z+1)^2},\qquad
                 z^{-2},\qquad (z+1)^{-1}.
$$

Defects add under products. Clearing their unit denominators gives

$$
  (\lambda_1+\lambda_3)z^3
       +(\lambda_2+\lambda_3)z^2+\lambda_2.
$$

No nonzero polynomial of degree at most three vanishes in the
degree-seven quotient. Thus the defects are independent and every
nonempty product fails. Modular-image coverage still has probability
greater than $2/5$; it does not imply algebraic square dependence.
The [finite defect calculation](../notes/mixed-unit-square-classes-formalization.md)
is Lean-checked. Its local-order interpretation and the following
number-field arguments are ordinary proofs in the
[squareclass note](../notes/mixed-unit-square-classes.md).

For the next source choose instead $c_i\equiv0\pmod8$, preserving
the other congruences. This costs polynomial work and gives
$U_i\in1+8R$. Successive two-adic lifting makes every $U_i$ a square
at every place above two. At odd places the units give unramified
quadratic extensions; at the unique real place they are positive.
Hence $K(\sqrt{U_1},\sqrt{U_2},\sqrt{U_3})$ is everywhere
unramified. Either a nonempty product is already a square, or this
extension has group $(C_2)^3$, forcing the ordinary ideal class
group to have two-rank at least three.

This supplies a local correction and an exact global alternative.
The next section counts the square alternative under the actual
uniform-square source and changes the required continuation.

## 261. The square-producing parameters are sparse under the actual source

The corrected local conditions do not make ordinary reseeding
effective. For every fixed admitted semiprime, the probability that
the four uniform square seeds admit any compatible parameters
$A,c_1,c_2,c_3=O(N)$ with a nonempty square product is
$O(N^{-1/2}\log N)$. The implied constant is independent of $N$.

To prove this, first regard the four parameters as indeterminates and
put $F=\mathbb Q(A,c_1,c_2,c_3)$. The polynomial $A P(T)-3$
is irreducible of degree seven: it is primitive and linear in $A$,
and Gauss's lemma transfers irreducibility to $F[T]$. Its root gives
$K=\mathbb Q(c_1,c_2,c_3,\gamma)$, with $A=3/P(\gamma)$.
For nonempty $S$, write $s=\lvert S\rvert$ and
$H_S(T)=\prod_{i\in S}(T^2+c_i)$. The valuation at
$c_i+\gamma^2$ proves that $U_S=H_S(\gamma)/\gamma^{2s}$ is
not a square generically. It also generates $K/F$: a rational value
$r\in F$ would make the nonzero polynomial $H_S(T)-rT^{2s}$
of degree at most six vanish at $\gamma$, and seven is prime.

Hence the fixed polynomial

$$
 F_S(Y)=3^{-2s}\mathrm{Res}_T
              \bigl(A P(T)-3,\ Y^2T^{2s}-H_S(T)\bigr)
$$

is monic and irreducible of degree fourteen. Its coefficients are
polynomials in the four parameters with rational coefficients. The
leading resultant coefficient is $A^{2s}\mathrm N(\gamma)^{2s}
=3^{2s}$. At every admitted specialization, $U_S$ still generates
the septic field, so its seven conjugates and their fourteen square
roots are distinct. If $U_S$ becomes a square, $F_S$ splits into
two degree-seven factors.

The Cohen–Serre quantitative Hilbert irreducibility theorem therefore
bounds all such exceptional integer parameter tuples of height at
most $H$ by $O(H^{7/2}\log H)$, after taking the union over the
seven subsets. This is a theorem for fixed generic polynomials; its
constants do not depend on $N$. All admitted points avoid its pole
and discriminant exceptions.

The source is not uniform on the parameter box, so one more count is
needed. A fixed compatible tuple determines $u=\sigma_0$ through
$A P(u)=3\pmod N$. There are at most seven roots modulo each
prime, hence at most $49$ modulo $N$. Each fixes the other squares
by $\sigma_i=u^2+c_i$. There are
$\lvert\mathrm{QR}_N\rvert^4$ equally likely square tuples, and
$\lvert\mathrm{QR}_N\rvert\ge6N/35$. Consequently

$$
 \Pr[\text{some compatible square-producing tuple of height }\le H]
            \le\min(1,C H^{7/2}\log H/N^4).
$$

This bounds every choice among all admissible lifts in the box.
At $H=O(N)$ it gives the asserted rate, including the modulo-eight
repair. The [full density proof](../notes/mixed-unit-square-density.md)
states the external theorem and treats the separate seed and derivative
factor exits; on balanced inputs even the specified complete fresh
attempt needs $\Omega(\sqrt N/\log N)$ expected repetitions.
These are ordinary probability and arithmetic arguments.

The square tests remain polynomial and useful for a different
constructor. The next task is to acquire exceptional parameters
directly at larger controlled bit height, or to change the atom
family or source law. Polynomial bit height allows $N^C$, so it is
not ruled out by the numerical-$O(N)$ theorem. Neither a larger box
nor a formal root adjunction supplies its search or modular map.

## 262. An explicit family in which the algebraic square is forced

The cubic case admits an exact parameterization of the square
condition. Let $a,c>0$ be rational, suppose $X^3+cX-a$ is
irreducible, and let $\gamma$ be its root. Then
$U=(\gamma^2+c)/\gamma^2=a/\gamma^3$ is a square in
$\mathbb Q(\gamma)$ if and only if rational $r,s$ satisfy

$$
                          r^2=2as,\qquad c=s^2-2r.
$$

For necessity, a square root of $U$ gives a primitive element
$w$ with $w^2=\gamma/a$. Choose its sign so that its norm is
$-1/a$. Its minimal polynomial, multiplied by $a$, has the form
$G(W)=aW^3+rW^2+sW+1$. The distinct cubic factors of
$a^2W^6+cW^2-1$ are $G(W)$ and $G(-W)$, up to the leading
sign. Comparing their product gives the two displayed equations.
Conversely those equations give the literal identity

$$
 (X^2+c+r)^2-(X^2+c)(X+s)^2=-2s(X^3+cX-a).
$$

It supplies the square root $(\gamma^2+c+r)/(\gamma+s)$ of
$\gamma^2+c$. The denominator is nonzero because $\gamma$ is
irrational. These identities and their guarded readout are checked
in the [finite Lean core](../notes/cubic-square-construction-formalization.md).
The classification and field arguments remain ordinary proofs.

An integer subfamily is immediate:

$$
 a=3/A,\qquad r=6T,\qquad s=6AT^2,\qquad
                         c=36A^2T^4-12T.
$$

For $A>6$ coprime to three and $T\ge1$, the polynomial
$A(X^3+cX)-3$ is Eisenstein at three. Its derivative is positive
on the real line, so the field has signature $(1,1)$. The same
valuation argument as before gives
$(\gamma^2+c)=(\gamma)^2$, while their norms are $a^2$ and
$a$. Thus $U$ is a global norm-one unit and an algebraic square.

To match a fresh square, fix a public unit $u\pmod N$; $u=1$
suffices. Sample a uniform unit $h$, retain it privately, and expose
$\sigma=h^2$. Choose $3N<A<6N$ by the public congruences
$A u\sigma=3\pmod N$ and $A=1\pmod3$. The remaining
acquisition is

$$
                  36A^2T^4-12T=\sigma-u^2\pmod N.
$$

A root has a representative $1\le T\le N$, so the constructed
$c$ is below $1296N^6$ and every coefficient has $O(n)$ bits.
The integral defining polynomial $X^3+A^2cX-3A^2$ has public
root $Au$. The identities give
$(r+\sigma)^2=\sigma(u+s)^2$. If either $u+s$ or
$r+\sigma$ vanishes modulo a prime factor, both vanish, and
$r^2=2u\sigma s$ then forces $\sigma=-2u^2$ there. Therefore
the public guard $\gcd(\sigma+2u^2,N)=1$ makes the readout

$$
                        Y=(r+\sigma)(u+s)^{-1}\pmod N
$$

valid for every compatible solution. A proper guard gcd is already
a factor. The [complete construction](../notes/cubic-square-construction.md)
includes all denominator and integer-lift arguments.

## 263. A constant solvability rate for the exceptional congruence

The new family has a counted existence law. Fix a prime
$\ell\ge5$ and nonzero $u$. Write
$R=\sigma/u^2$, $v=s/u$, and $w=r/u^2$. The two parameter
equations become

$$
                       w^2=2Rv,\qquad R=v^2-2w+1.
$$

They imply $(w+2v)^2=2v(v+1)^2$. Away from $R=-2$,
putting $t=(w+2v)/(v+1)$ gives

$$
 v=t^2/2,\qquad w=t((t-1)^2+1)/2,\qquad
                         R=((t-1)^2+1)^2/4.
$$

These formulas also prove the converse. Hence a nonzero square
$R=y^2$ occurs exactly when at least one of $2y-1$ and
$-2y-1$ is a square, with zero allowed. Let
$d=\chi_\ell(-1)$ and $e=\chi_\ell(-2)$. Summing the product
$(1-\chi_\ell(2y-1))(1-\chi_\ell(-2y-1))$ and removing
$y=0,\pm1/2$ counts the failures. The two linear character sums
vanish, and the quadratic sum is $-d$, by the elementary count
of $(x-z)(x+z)=1$. After identifying $y$ and $-y$, the image
contains $(3\ell-2e-d)/8$ nonzero squares.

The excluded value $R=-2$ belongs to this image whenever it is a
square, since $y^2=-2$ gives $2y-1=(y+1)^2$ and
$-2y-1=(y-1)^2$. The exact good count is therefore

$$
                  B_\ell=(3\ell-4-6e-d)/8.
$$

For $\ell\ge11$, this is at least $(\ell-1)/4$; at five and
seven every nonzero square is good. The two CRT coordinates of a
uniform unit square are independent. Thus for every fixed admitted
semiprime the quartic is soluble with a unit readout denominator
with probability at least $1/4$. Once a root is found using public
data, comparison with the private $h$ gives a factor with probability
$1/2$. Public selection and rejection preserve its complete root
fiber; a failed private comparison requires a fresh seed.

This proves the constant existence rate and short coefficient
descriptions. Finding the quartic root is still a separate modular
computation. A scan of all $N$ residues is finite but exponential in
the bit length. Characteristic-zero polynomial factorization does not
replace that search. A faster root finder must charge unsuccessful
instances as well as successful ones; the present stage does not
change the complete factoring bound.

## 264. A uniform bootstrap of the effective exponent

There is a precise distinction between improving a leading constant
and improving the growth of the effective exponent. Suppose a single
algorithm transformation, including all acquisition, recursive calls,
failures and readout, gives

$$
 T_j(n)\le n^{f_j(n)},\qquad
 f_{j+1}(n)\le C\sqrt{f_j(n)},\qquad f_j(n)\ge1,
$$

with one constant $C\ge1$ and one input threshold valid for every
round. Induction gives

$$
 f_j(n)\le C^{2(1-2^{-j})}f_0(n)^{2^{-j}}.
$$

Choosing $2^j\ge\max\{1,\log f_0(n)\}$ bounds the final exponent by
$eC^2$. Starting with $f_0(n)=O(\sqrt{n/\log n})$ would need
only $O(\log\log n)$ rounds. Generating or interpreting those rounds
must also fit the bound. Separate assertions for every fixed round,
with uncontrolled thresholds or construction costs, do not suffice.

A concrete sufficient recurrence is

$$
 T(n)\le n^b+
 n^a\max_{\substack{1\le m\le n\\m^2\le n}}T(m)
 \qquad(n\ge4).
$$

Choose an integer $c\ge a+1$ with $2c\ge b+1$, and let $K\ge1$
cover the base cases. Strong induction gives
$T(m)\le K(m^2)^c\le K n^c$ for every child. Therefore
$T(n)\le n^b+K n^{a+c}\le2K n^{2c-1}\le K n^{2c}$.
This proof also holds for real expected-work majorants when the
conditional child costs and retries have already been charged.

The same proof allows a slowly growing effective exponent. Let
$g:\mathbb N\to\mathbb N$ be nondecreasing and positive. Restrict the
children to $1\le m<n$ with $m^{g(n)}\le n^{g(n)-1}$, and suppose
the complete recurrence has local term $K n^b$ and multiplicity
$n^a$. For $C\ge\max\{a,b\}+1$, the bound is
$T(n)\le K n^{C g(n)}$, once it holds on the finite base cases.
Indeed the child term before multiplication is at most
$K m^{C g(m)}\le K n^{C(g(n)-1)}$. Both terms of the parent
recurrence are then at most $K n^{C g(n)-1}$, whose sum fits for
$n\ge2$. In particular $g(n)$ of order $\log\log n$ gives
$n^{O(\log\log n)}$ work. Bounded $g$ gives polynomial work.

In the square-size recurrence the child has at most $\sqrt n$ bits.
Factoring an auxiliary
integer of size $\sqrt N$ gives about $n/2$ bits instead. The current
descent has the latter reduction and retains the one-third parent
cost. It does not yet supply any of the strengthened recurrences above.
For a tensor construction with a fixed $n$-bit modulus, the same
induction can instead use a shrinking active parameter $m$,
initially at most $n^{O(1)}$. With polynomial base cases,
an additive polynomial in $n$ and a multiplicative $m^a$ at each
square-root reduction of $m$ still give polynomial total work.
The [complete recurrence discussion](../notes/uniform-exponent-bootstrap.md)
specifies these distinctions and the required joint arithmetic
acquisition.

## 265. Recovering the full unit group from the supplied units

When the supplied short units have full rank in fixed degree,
their full positive unit group is accessible by a finite polynomial
computation. The complex cubic and the modulo-four septic family
meet this premise. In the complex cubic, write
$U=(\gamma^2+c)/\gamma^2=\varepsilon^k$, where $\varepsilon>1$
generates the positive unit group. Its complex conjugates have
absolute value $\varepsilon^{-1/2}$. Therefore

$$
 1\le|\mathrm N(\varepsilon-1)|<4(\varepsilon-1),
 \qquad \varepsilon>5/4,\qquad \varepsilon^4>2.
$$

Since $a=3/A$, the cubic equation gives
$\gamma\ge a/(c+1)$ and
$U<Z=1+A^2c(c+1)^2$. With $H=\mathrm{bitlength}(Z)$ we have
$1\le k<4H$. Factoring $X^j-U$ over the supplied field for every
$1\le j\le4H$ finds $k$ as the largest successful root index;
the corresponding positive root is $\varepsilon$. Every returned
root is a global unit, since it and its inverse are integral over
the ring of algebraic integers. The factorization degrees and
coefficient bit lengths are polynomial in the original description.

There is also a fixed-rank version. Let the signature be $(1,r)$,
where $r\ge1$ is fixed, and suppose $r$ independent positive units
have been supplied. Their weighted complex logarithms are
$\lambda_j(W)=2\log|\sigma_j(W)|$; the real logarithm is
$-\sum_j\lambda_j(W)$. Set
$\delta=(4\cdot3^{2r})^{-1}$ and $\eta=\delta/(2r)$.
A nonidentity positive unit cannot have all these coordinates
smaller than $\eta$ in absolute value: otherwise

$$
 1\le|\mathrm N(W-1)|
 \le(e^\delta-1)(e^\delta+1)^{2r}
 \le2\delta\,3^{2r}=\tfrac12.
$$

Let $H$ be a public integer bound for the supplied logarithmic
coordinates, obtained from coefficient bounds. Coset representatives
in their logarithmic parallelepiped lie in $[-rH,rH]^r$ and are
separated by at least $\eta$. Thus their subgroup has index at most

$$
 B=\left(2+\left\lceil4rH/\eta\right\rceil\right)^r.
$$

Test all primes $p\le B$ and exponent vectors modulo $p$ normalized
to have first nonzero coordinate one. A root of
$X^p-\prod_iV_i^{e_i}$ replaces the corresponding basis unit and
enlarges the subgroup by exactly $p$. A proper subgroup must admit
one of these roots. At most $\log_2B$ enlargements therefore recover
the whole positive unit group. All tests have polynomial degree
and bit size for fixed $r$.

The basis can also be normalized without computing a regulator.
Track its rational exponent lattice in the original units and the
known index $D\le B$. Multiplying by $D$ gives an integer lattice
containing $D\mathbb Z^r$. Its reduced Hermite basis has entries
bounded by $D$. For each column $h$, factor
$X^D-\prod_iU_i^{h_i}$ and take its positive root. These guaranteed
roots form a full basis with logarithmic coordinates bounded by
$rH$. This pays for reconstruction without expanding a potentially
large cancellation of basis powers.

The [complete unit-group proof](../notes/cubic-unit-saturation.md)
includes coefficient bounds, exact membership and sign tests, and
the guarded modular readout. Its finite cubic index bound and the
odd/even root-transport identities are separately Lean-checked.
The degree-seven modulo-four construction supplies the required
independent units; its initial subgroup has odd index.

## 266. Searching bounded-height quadratic atoms by their units

This unit basis removes the numerical coefficient search from the
fixed-field quadratic-atom problem. Let $L$ bound the coefficient
bits of $q(T)=T^2+bT+t$. A candidate with
$(q(\gamma))=(\gamma)^2$ and norm $a^2$ gives a positive unit
$W=q(\gamma)/\gamma^2$. Elementary conjugate bounds supply a
computable logarithmic bound $L'=O_d(n+L)$ for $W$.

Let $V$ be the matrix of logarithmic coordinates of the normalized
unit basis. Its entries are bounded by $rH$. The lattice separation
above gives $|\det V|\ge\eta^r$: a smaller covolume would put two
points of the cube $[0,\eta)^r$ in the same lattice coset, contradicting
the separation. If $W=\prod_j\varepsilon_j^{e_j}$ and
$\|\lambda(W)\|_\infty\le L'$, the adjugate formula gives

$$
                  |e_j|\le
            \frac{r!\,L'(rH)^{r-1}}{\eta^r}.
$$

Enumerate this integer exponent box and compute $\gamma^2W$
exactly. Keep the elements with the required monic quadratic form,
integer coefficients, bit bound, and public modular image. Additional
coefficient congruences are exact filters. Every permitted candidate
appears, and all work is polynomial in the supplied field size and
numerical $L$ for fixed $r$. When $H,L'=O(n)$, the box has
$O_d(n^{r^2})$ entries; this counts entries, not the full bit cost
of processing each one.

This search uses ordinary field coordinates and evaluates the accepted
integer quadratic at the known public root. It does not require
modular evaluation of the recovered unit generators. An additional
independently seeded atom, if found, supplies a unit relation and the
existing private-root readout.

The remaining construction must make such an additional atom exist
with sufficient probability at polynomial expanded height. The next
section shows why allowing only fixed degree cannot supply this rate
for independent uniform images, even under joint field choice. Binary
exponents with only polynomially many bits can describe units of
exponentially large expanded height; the earlier modular coverage
result does not bound that height. The new algorithm closes the
bounded-height search, without changing the complete factoring bound.

## 267. Short relations constrain the degree of an independent-image construction

Let $s=r+1$ positive units in a field of signature $(1,r)$ have
weighted complex logarithms bounded by a public integer $H\ge1$. Their field may be
chosen after their prescribed independent uniform images
$R_1,\ldots,R_s$ in a finite abelian group $G$ are known.
The elementary separation bound from Section 265 already gives a
restriction uniform over all these field choices. A sharper bound
follows from [Dimitrov's Theorem 1](https://arxiv.org/pdf/1912.12545):
a nonidentity positive unit of degree at most $d=2r+1$ has a
conjugate of absolute value at least $2^{1/(4d)}$. Thus its weighted
log vector has sup norm at least

$$
                              \eta=\frac1{8dr}.
$$

Put $C=2+32dr(r+1)H$ and $M=C^r$. The $(M+1)^s$ products with
exponents in $[0,M]^s$ have log vectors in $[-sMH,sMH]^r$.
Cubes of side $\eta/2$ cover that box using at most
$(MC)^r=M^s$ cells. Two products therefore agree. Dividing their
exponent difference by its gcd preserves the relation because the
positive unit group is torsion-free. Every admitted tuple consequently
has a primitive relation $e$ with $|e_i|\le M$.

For a fixed primitive $e$, Bézout coefficients $a_i$ give a section
$g\mapsto(g^{a_i})_i$ of the monomial $\Phi_e(x)=\prod_i x_i^{e_i}$.
Every fiber has $|G|^{s-1}$ elements. Taking a union over the bounded
relation family yields

$$
 \Pr[\text{admission}]
 \le\min\left(1,\frac{(2M+1)^s-1}{|G|}\right),
 \qquad
 \log((2M+1)^s)=O(r^2\log((r+1)(H+2))).
$$

This proof needs no union over number fields. Every successful field
choice supplies a relation in the same public box. For
$G=\mathrm{QR}_N$, distinct primes $p,q\ge5$ give
$|G|\ge6N/35$. With polynomial expanded height,
$r=o(\sqrt{n/\log n})$ therefore gives admission probability at
most $N^{-1+o(1)}$. An inverse-polynomial rate requires
$r=\Omega(\sqrt{n/\log n})$. Selecting from a polynomial raw pool
does not change this conclusion.

This restricts the independent-image positive-unit construction, not
all factoring algorithms. Large compressed powers can have expanded
heights outside its premise. The
[complete admission proof](../notes/short-unit-relation-admission.md)
also gives a self-contained separation bound and a direct search for
the short modular relation at fixed rank. The actual monomial section,
fiber cardinalities and finite union bound are Lean-checked; the
number-field height and probability arguments are ordinary proofs.

## 268. A growing-degree interpolation problem with polynomial readout

The rank restriction still permits polynomial degree. Draw $s=r+1$
independent uniform unit seeds $z_i$ and expose their squares
$R_i=z_i^2\pmod N$. All parameter choices and acceptance decisions
use only these public images and independent public coins. Seek integer parameters
and a monic irreducible polynomial $F$ of degree $2s-1$ with exactly
one real root such that

$$
\begin{aligned}
 h_i(T)&=(T+v_i)(T+w_i)+1,&1+v_iw_i&\equiv R_i\pmod N,\\
 F&\equiv T+v_i\pmod{h_i},&F(0)&\equiv0\pmod N.
\end{aligned}
$$

For $F(\alpha)=0$, the units $U_i=h_i(\alpha)$ have norm
$\mathrm{Res}(h_i,T+v_i)=1$. Their inverses belong to
$\mathbb Z[\alpha]$ by the integer adjugate of multiplication.
Evaluation $\alpha\mapsto0$ is therefore valid on these units and
sends them to $R_i$. The single real place makes all $U_i$ positive.
There are $r+1$ such units in a torsion-free group of rank $r$.

The exact multiplicative-relation algorithm used earlier is polynomial
in the full supplied algebra and atom data even when the degree grows.
It obtains a nonzero relation, whose exponent gcd can be divided out.
For the resulting primitive $e$, the private product
$Z=\prod_i z_i^{e_i}$ is a uniform root of one, conditional on the
publicly selected field and relation. Hence $\gcd(Z-1,N)$ is a proper
factor with probability $1/2$. This uses neither a growing-degree
full unit basis nor enumeration of all square products.

For supplied $v_i,w_i$, every remainder equation is integer linear
in the coefficients of $F$; adding $F(0)=Nt$ keeps it so. Integer
normal forms decide feasibility in polynomial bit work. When the
$h_i$ are pairwise coprime over $\mathbb Q$, the candidate of degree
below $2s$ is unique. Its irreducibility and signature then have
polynomial verification cost. Choosing the parameters so that this
candidate passes, with polynomial expected total acquisition work,
remains the arithmetic target. The
[interpolation derivation](../notes/growing-degree-unit-interpolation.md)
gives the exact pair compatibility condition and separates the paid
completion from this parameter choice. No improved complete factoring
bound is inferred from the interpolation equations alone.

## 269. Acquiring every local quadratic candidate

The pair compatibility problem from the preceding section has a
complete classification. Translate the base to $h=X^2+cX+1$, first
with $c\ge3$, and write a neighbor as
$h_{a,b}=(X+a)(X+c+b)+1$. For $(a,b)\ne(0,0)$, put
$g=\gcd(a,b)$, $a=gA$, $b=gB$, $U=A+B$ and $V=A(c+gB)$.
The resultant condition becomes

$$
 \mathrm{Res}(h,h_{a,b})=g^2(U^2-cUV+V^2),
 \qquad U^2-cUV+V^2=\pm1.
$$

Thus the primitive difference $UX+V$ is a unit of the actual order
$\mathbb Z[X]/(X^2+cX+1)$. Let
$\alpha=(c+\sqrt{c^2-4})/2$. Multiplying a positive unit by a
power of $\alpha$ reduces it to $1\le\varepsilon<\alpha$.
Write $\varepsilon=x+y\alpha$ with integer $x,y$. Norm $+1$
gives $0\le y<1$, hence $\varepsilon=1$. Norm $-1$ gives
$0<y<2$, so $y=1$ and $x(x+c)=-2$. Only $c=3$ and
$\varepsilon=\alpha-1$ survive this interval. The order units are
therefore exactly $\pm\alpha^k$ for $c\ge4$, and
$\pm(\alpha-1)^k$ for $c=3$. No unit saturation or maximal-order
computation is required.

Only the first few powers can describe neighbors. Sign and conjugation
reduce the tail to directions with $0<V<U/2$ and $U-V>c$.
Since $A\mid V$, we have $|A|\le V$ and $B=U-A>0$.
The equation

$$
                         g=\frac{V-cA}{A(U-A)}
$$

then gives $0<|g|<1$, whether $A$ and $g$ are positive or negative.
The recurrence $P_0=0$, $P_1=1$, $P_{j+1}=cP_j-P_{j-1}$ shows
that every norm-one power of index at least three satisfies this tail
condition. For $c=3$, the powers of $\alpha-1$ of index at least
six do as well. Checking the remaining powers gives the complete list.

For $c\ge4$, the pairs with $ab\ne0$ are four divisor families

$$
          (c\pm d,-c),\qquad(c,-c\pm d),
          \qquad d>0,\quad d\mid c,
$$

and six exceptions

$$
 \begin{gathered}
 (c-1,-c+1),\quad(c+1,-c-1),\\
 (1,-c-1),\quad(-1,-c+1),\quad(c+1,-1),\quad(c-1,1).
 \end{gathered}
$$

Pairs with a zero coordinate are handled separately. For $c=3$, add
$(2,-4),(4,-2),(-2,-2),(2,2)$. Negative $c$ is handled by
negating $X,a,b,c$. The common-coordinate families are exactly
$a=0$ with arbitrary $b$, and $b=0$ with arbitrary $a$.

This classification gives a polynomial targeted search even when
$c$ is numerically large. Suppose $3\le c<N$ and $m,m+c$ are
units modulo $N$. Put $R=h(m)$ and prescribe a target image $S$.
In the four divisor families the image differences are

$$
                       S-R=\pm md
                  \quad\text{or}\quad
                       S-R=\pm(m+c)d\pmod N.
$$

Each congruence determines at most one integer $1\le d\le c<N$.
Acquire it by modular inversion and test $d\mid c$ directly.
The fixed exceptions are evaluated directly. The two common-coordinate
families give single arithmetic progressions, by the linear congruences
$mb\equiv S-R$ and $(m+c)a\equiv S-R$. Intersecting with endpoint
windows of at most $N$ integers leaves at most twelve candidates for
$c\ge4$, or sixteen for $c=3$. This is a complete local list, with
polynomial bit cost and no factorization of $c$.

The necessary base is also acquired from the original source. Draw a
uniform unit $z$, expose $R=z^2$, and test $\gcd(R-1,N)$ for a
factor. For $R-1$ a unit, draw an independent uniform unit $v$ and
take the canonical representative $w=(R-1)/v\pmod N$. Reject
$|w-v|\le2$. The remaining base $(T+v)(T+w)+1$ has image $R$,
unit endpoints and $3\le|w-v|<N$.

After division by two and three is handled, distinct primes $p,q\ge5$
give $\Pr[R-1\text{ unit}]\ge1/4$. For each fixed eligible $R$,
each of the five rejected differences forces one monic quadratic
congruence in $v$, with at most four roots modulo $N$.
At most twenty of the $\varphi(N)\ge24$ choices are rejected.
Thus raw base acceptance is at least $1/24$, and every sampling and
gcd operation has polynomial expected bit cost. Conditional on the
public output, the retained $z$ still has its complete four-root
fiber; the accepted images themselves need not remain uniform.

The [complete classification and acquisition proof](../notes/quadratic-unit-neighbor-search.md)
includes the small-power calculation, negative-gap transport and exact
progression representation. Ten resultant, inverse, gcd and pair
interpolation identities are separately Lean-checked. A constant local
list does not bound the work of choosing one candidate for every seed:
the joint integer interpolation, monicity, modular root, irreducibility
and signature conditions need a separate total-cost argument. The next
section supplies it for one shared canonical window.

## 270. Polynomial joint selection and its source probability

Fix the base from Section 269, one shared integer endpoint interval
containing at most $N$ integers, and distinct target images different
from the base image. Each local candidate either shares an unordered
endpoint with the base or belongs to at most ten fixed exceptions.
There are therefore two stars, centered at the base endpoints $v,w$.
In each star a target image determines at most one unordered quadratic:
the other endpoint solves a linear congruence with a unit coefficient,
and the shared interval gives at most one lift.

Call an index special if it admits a fixed exception or a star
quadratic with endpoint gap at most two. There are at most ten fixed
exceptions and five small-gap quadratics per center. Since images are
distinct, at most twenty indices are special. Every regular candidate
belongs uniquely to one star and has two real roots.

A regular quadratic $\{v,t\}$ has at most twenty-one compatible
regular neighbors in the other star. Sharing an endpoint with
$\{w,u\}$ forces $u=t$, apart from the excluded base. All other
possibilities are among at most ten exceptions for each of the two
orientations of $\{v,t\}$. Thus a compatible selection using both
stars has at most twenty-one regular rows in each, or forty-two in
total. With more regular indices, only the two all-one-star choices
remain. The finite filtered-neighbor implication is Lean-checked.

For each such choice, the location of the unique real root forces all
regular orientations. For $h=(T+a)(T+b)+1$ with $a<b$ and gap at
least three, both quadratic roots lie between $-b$ and $-a$.
The remainder $T+a$ is negative at both roots, so the real root of
$F$ must lie to their right; the remainder $T+b$ requires it to
their left. Sort the quadratic roots and inspect their at most
$2s+1$ open complementary intervals, including the base. A valid
$F$ cannot vanish at a selected quadratic root, so this enumeration
misses no valid orientation pattern.

When there are at most forty-two regular indices, brute force on them
and the at most twenty special ones uses at most $16^{62}$ choices.
Otherwise the two centers, their real-root intervals and the special
indices use at most $(4s+2)16^{20}$. These exponents are absolute
constants. Each resulting assignment has a unique degree-bounded
rational CRT candidate: distinct images give distinct quadratics,
and each is irreducible or a squared integer linear factor, so distinct
members are pairwise coprime. Integrality, degree, monicity, the modular
root, irreducibility and signature all have polynomial verification
cost. This proves a complete polynomial selector for the stated
fixed-base, shared-window predicate.

Its success rate must be analyzed separately. Condition on a base
chosen independently of the remaining uniform square targets, and
reject duplicate images. The probability that any target is special
is at most $20(s-1)/|\mathrm{QR}_N|$. If none is special and
$s>43$, all selected quadratics belong to one common unordered star.
Shift its center to zero and write

$$
 h_i=Y^2+c_iY+1,\qquad |c_i|\ge3,
 \qquad F\bmod h_i=Y+\delta_i c_i,
 \quad\delta_i\in\{0,1\}.
$$

Same-sign $c_i$ have nested real-root intervals, so different
orientations would require the unique real root of $F$ on opposite
sides of overlapping intervals. For opposite signs, different
orientations would require $|c_i-c_j|=\gcd(c_i,c_j)$ by the pair
criterion, whereas $|c_i-c_j|=|c_i|+|c_j|$ is larger. All
orientations agree. They give either $F=Y$, which fails the degree,
or $F=(\prod_i h_i-1)/Y$, which at the public root requires
$\prod_iR_i=1$. That product event has probability $1/|\mathrm{QR}_N|$
conditional only on the base. Consequently

$$
 \Pr[\text{field admission}\mid\text{independent accepted base}]
       \le\frac{20(s-1)+1}{|\mathrm{QR}_N|},\qquad s>43.
$$

The [complete selector and source analysis](../notes/two-star-global-selection.md)
includes bit costs, root-cell completeness and duplicate handling.
The selector remains valid when the base is chosen from all the public
images; the displayed probability bound does not apply to that changed
law. The next construction must obtain the exceptional arithmetic
relation deliberately or change the interpolation family, while
retaining a useful private-root direction. Independent-base rejection
does not provide the required field-admission rate.

## 271. Polynomial search at an odd prime-power scale

The local quadratic search admits a larger scale without enumeration
up to that scale. Let $\ell$ be a supplied odd prime, $k=2j+1\ge1$,
$Q=\ell^k$, and $C=Q+2$. Put $h(X)=X^2+CX+1$.
All directions $UX+V$ of norm $\pm\ell^e$, $0\le e\le2k$,
within a supplied coefficient-bit bound $H$ can be acquired in work
polynomial in $k,\log\ell,H$.

Let $\alpha>1$ satisfy $\alpha^2-C\alpha+1=0$, and set

$$
 \beta=(\alpha-1)/\ell^j,\qquad S=\ell^{j+1}.
$$

Then $\beta^2-S\beta-\ell=0$ and $\mathrm N(\beta)=-\ell$.
Work in the explicit order $B=\mathbb Z[\beta]$; no maximal order
is needed. A primitive numerator $a+b\beta$ has norm
$a^2+Sab-\ell b^2$ of $\ell$-valuation zero if $\ell\nmid a$,
and one otherwise. Thus norm $\pm1$ forces every $\ell$-denominator
to cancel in both coordinates. Since
$\mathbb Z[\alpha][1/\ell]=B[1/\ell]$, every target has the form

$$
                  UX+V=\pm\varepsilon^t\beta^e,
                  \qquad X=-\alpha,\quad t\in\mathbb Z,
$$

where $\varepsilon>1$ generates the positive units of $B$.

This generator is acquired. Positive units in a compact interval
contained in $(0,\infty)$ form a finite set, and the known unit
$\alpha$ proves cyclicity by
choosing the least unit in $(1,\alpha]$. Integral trace and norm
$\pm1$ give $\varepsilon^2>2$. Hence $\alpha=\varepsilon^m$
with $m<2\,\mathrm{bitlength}(C)$. Factor $Z^r-\alpha$ over the
supplied quadratic field for every $r$ in this polynomial range.
Retain only positive roots with integral $\beta$-coordinates, and
verify their norms and powers. The largest successful $r$ yields
$\varepsilon$. Polynomial factorization over the explicit number
field and exact coordinate tests pay for this entire scan.

For $|U|,|V|<2^H$, both embeddings have absolute value below
$M=(C+2)2^H$. The nonzero integral norm bounds either embedding
away from zero by $1/M$. Since $1<\beta<C$, putting
$J=\mathrm{bitlength}(MC^{2k})$ gives $|t|<2J$.
Enumerating these powers, both signs and $0\le e\le2k$ uses
$O(k(H+k\log C))$ candidates. If a product is $a+b\beta$,
membership in $\mathbb Z[\alpha]$ is the exact test $\ell^j\mid b$;
then $U=-b/\ell^j$ and $V=a+U$. All expanded coordinates have
polynomial bit length.

Apply this to scaled pair interpolation

$$
 F\equiv QX\pmod h,\qquad
 F\equiv Q(X+a)\pmod{(X+a)(X+C+b)+1}.
$$

For $ab\ne0$, write $a=gA,b=gB_1$, $g>0$ their gcd, and set
$U=A+B_1$, $V=A(C+gB_1)$.
The resultant and primitivity force
$\delta=V^2-CUV+U^2\mid Q^2$.
The integer tail argument gives $|U|\le2C$, $|V|\le2C^2+Q$
and $g\le C+Q$. Thus the preceding norm list covers every genuine
direction with polynomial cost in the bit length of $Q$.

At a public evaluation point $m$, a distinct prescribed target gives
$\Delta=g(Um+V)\pmod N$. If $C<N$, gcd testing either factors
$N$, rejects the direction, or determines $g\pmod N$.
There are at most two lifts in $1\le g\le C+Q<2N$.
The equation $gA^2-(C+gU)A+V=0$ gives at most two integer
candidates per lift. The final exact interpolation tests are

$$
 \delta\mid QAU,\qquad
 \delta\mid QA\bigl(U(C+gU)-V\bigr).
$$

Norm divisibility alone would omit these necessary tests. The
common-coordinate rays retain their separate linear congruences.

The [complete local proof](../notes/odd-power-quadratic-norm-search.md)
includes every height, sign and recovery case. Seven finite arithmetic
claims are Lean-checked, including the actual denominator induction.
The global polynomial must be constructed separately: an original
constant-$-\ell$ Eisenstein model cannot have these scaled norms
when $k>1$. A proposed constant-$-Q$ positive base also fails its
[literal constant-term test](../notes/scaled-base-constant-term.md).
The acquired improvement is polynomial local search in $\log Q$;
a growing admissible family and its source probability remain the
next arithmetic construction.

## 272. Torsion images can be pooled across fields

A primitive relation is useful even when its algebraic product is a
root of unity rather than one. Consider supplied global units
$U_1,\ldots,U_s$ in a number field of degree $d\le D$, with
generated free rank less than $s$. An actual multiplicative
specialization sends them to public residues $R_i=h_i^2\pmod N$.
Conditional on the entire past and the fresh public model, require
the saved $h_i$ to be independent and uniform on their four-root
fibers. Model admission and relation choice use only those public
images and independent coins.

Polynomial exact relation acquisition gives a nonzero vector $a$
with $\prod_iU_i^{a_i}=1$. Set $g=\gcd_i|a_i|$ and $e=a/g$.
Then $e$ is primitive and $\zeta=\prod_iU_i^{e_i}$ is a root
of unity. Compute the modular products

$$
                 \omega=\prod_iR_i^{e_i},\qquad
                 Z=\prod_i h_i^{e_i},\qquad Z^2=\omega.
$$

Binary exponent lengths suffice; $\zeta$ need not be expanded.
If its order is $t$, cyclotomic degree gives $\varphi(t)\le d$.
The elementary inequality $\varphi(t)^2\ge t/2$ implies
$t\le2D^2$. To see the inequality, use
$\varphi(t)^2/t=\prod_{\ell\mid t}\ell^{a_\ell-2}(\ell-1)^2$:
every odd-prime factor exceeds one and the factor at two is at least
one half.

For fixed $N=pq$, the residues satisfying $w^t=1$ number at most
$t^2$, by the polynomial root bound in each prime field. Therefore
all fields of degree at most $D$ share the same image bound

$$
          |\Omega_D(N)|\le M_D=\sum_{t=1}^{2D^2}t^2=O(D^6).
$$

Neither this set nor the factors of $N$ are computed. Store one
root under each encountered key $\omega$. On a repeated key, compare
the new $Z$ with the stored root $Y$ using $\gcd(Z-Y,N)$.

Primitivity makes at least one $e_i$ odd. Thus the product of the
independent CRT signs is uniform in $C_2\times C_2$, even after
conditioning on all earlier failures and the current public key.
Exactly two of the four possible roots $Z$ agree with $Y$ at one
prime and disagree at the other. Every repeat therefore succeeds
with conditional probability $1/2$.

There are at most $M_D$ first occurrences. The number of repeat
comparisons has tail at most $2^{-j}$ after $j$ failures and mean
at most two, without independence of the keys or repeat times.
The expected number of admitted models is at most $M_D+2$.
If a call returns a model or a factor with uniformly bounded
conditional expected acquisition work $A(n)$, and the supplied
data have length at most $L(n)$, total expected work is at most

$$
                  (M_D+2)\bigl(A(n)+P(n,L(n))\bigr),
$$

where $P$ pays for relation acquisition and dictionary processing.
This follows by charging each call on its past-measurable event of
being reached; call duration and outcome may correlate.

For odd-degree fields, torsion is only $\{1,-1\}$. Under a
specialization preserving the ordinary scalar $-1$, initialize the
dictionary with the known root $1$ of $1$. At most one new key then
occurs, giving expected work for at most three calls. Positivity of
the individual units is unnecessary. For a totally imaginary field
of degree $2s$, the free unit rank is $s-1$, so $s$ supplied units
already suffice; torsion needs no extra unit row.

The [full proof](../notes/torsion-image-pooling.md) states the
specialization, freshness, stopping and input-size conditions. Its
finite root-pool count and chronological dictionary budget are
Lean-checked; the number-field, probability and cost arguments are
ordinary proofs. Its bound concerns acquired models. The next task is a source satisfying
those conditions with polynomial expected acquisition work; storing
torsion images does not increase a sparse admission probability.

## 273. A signed pair with a paid modular-root completion

The preceding readout permits quadratic atoms of either norm sign.
If a monic irreducible $F$ of degree $2s-1$ has one real root and satisfies

$$
 h_i=(T+v_i)(T+w_i)+\epsilon_i,
 \qquad F\bmod h_i=T+v_i,
 \qquad \epsilon_i\in\{1,-1\},
$$

then $\mathrm N(h_i(\alpha))=\epsilon_i$. These are integral
global units, with inverses in $\mathbb Z[\alpha]$ by the
integer adjugate identity. A public root of $F$ therefore gives a
valid ring specialization. There are $s$ units in free rank at most
$s-1$, and the odd-degree pooling theorem applies once their fresh
private roots and model acquisition are supplied.

Mixed signs give an explicit new compatible pair. For even $c$, put

$$
 h_\pm(Y)=Y^2+cY\pm1,
 \qquad F_0(Y)=Y+(c/2)h_+(Y).
$$

The remainders are $Y$ modulo $h_+$ and $Y+c$ modulo $h_-$.
The two quadratics have resultant four; the integer interpolant
exists exactly when $c$ is even.

Their square images have an acquired source. For a uniform unit $t$
modulo $N$, set

$$
 z_+=(t+2t^{-1})/2,\qquad z_-=(2t^{-1}-t)/2,
 \qquad R_\pm=z_\pm^2.
$$

Then $R_+-R_-=2$, and the inverse is $t=z_+-z_-$.
Every pair with this squared difference has unit $t$, because
$(z_+-z_-)(z_++z_-)=2$. Conditional on a public pair of unit
squares, all sixteen private CRT root pairs occur equally often.
After division by the fixed small primes through seven, at most four
unit parameters per prime are excluded by zero roots. The remaining
source accepts with probability at least $9/25$, or finds a factor
through a gcd. Its complete expected acquisition cost is polynomial.

Choose a public unit $u$. The congruence
$c=(R_+-u^2-1)u^{-1}\pmod N$, followed by an even integer lift,
places both images at $u$ while retaining their private-root law.
It does not make $F_0(u)$ zero. That condition would additionally
require

$$
                 u^2=R_+(R_+-1)/(R_+-2)\pmod N.
$$

There is instead a paid degree-five completion. Let $H=h_+h_-$
and choose

$$
 F=F_0+H(Y+a),\qquad
 a=-u-F_0(u)(R_+R_-)^{-1}\pmod N.
$$

An integer lift gives a monic polynomial with both remainders and
the required public root in polynomial work. Irreducibility and
signature still have to be checked. Even if the polynomial is
irreducible with one real root, degree five has unit rank two, equal to the number of
supplied units. This completion therefore gives no forced relation.
No degree-three completion exists, since every completion differs
from $F_0$ by a multiple of the monic degree-four $H$.

The possible extra unit is explicit: $\mathrm N(\alpha)=a-c/2$.
Making $a=c/2\pm1$ would supply it, but must be reconciled with
the modular-root congruence and a fresh private root for the image
$u$. The [full signed-pair proof](../notes/signed-quadratic-unit-interface.md)
records the general pair divisibilities and these costs. This is an
acquired pair and completion, not yet a growing family with a unit-rank
surplus. Its probability and complexity arguments are ordinary proofs.

## 274. A growing Gram anchor with complete square-root fibers

The product of the atom images can be prescribed without fixing their
private root product. We first acquire a public polynomial whose constant
term has a saved root with its entire conditional CRT fiber. Its degree
can grow with the input length.

For positive integers $m,s$, let $x_1,\ldots,x_m$ be independent uniform units modulo the fixed
odd semiprime $N=pq$, and expose only $r_i=x_i^2$. Set

$$
 d_1=r_1,\qquad d_i=r_i+r_{i-1}^{-1}\quad(2\le i\le m).
$$

These are the diagonal entries of $BB^{\mathsf T}$, where $B$ is
lower bidiagonal with diagonal $x_i$ and subdiagonal $x_{i-1}^{-1}$.
Its two neighboring diagonals are one. Define the monic continuants

$$
 K_0(T)=1,\qquad K_1(T)=T+d_1,\qquad
 K_i(T)=(T+d_i)K_{i-1}(T)-K_{i-2}(T).
$$

They are the leading-principal characteristic polynomials of the
tridiagonal matrix, with the sign convention $\det(TI+BB^{\mathsf T})$.
The initialized recurrence gives

$$
            K_i(0)=\prod_{j=1}^i r_j
                  =\left(\prod_{j=1}^i x_j\right)^2\pmod N.
$$

Lift each $d_i$ publicly to an integer $D_i\in[3,N+2]$ and use
the same recurrence over $\mathbb Z[T]$. The resulting anchor
$A=K_m$ has degree $m$ and a saved private root
$P=\prod_i x_i$ of $A(0)$ modulo $N$. This does not assert that
the integer $A(0)$ is a square. The coefficient $\ell^1$ norm of
each prefix is at most $(N+4)^i$, by induction in the recurrence.
Thus all written coefficients and the complete construction have
polynomial bit cost in $m,n$, where $n=\mathrm{bitlength}(N)$.
Unit generation has polynomial expected cost; a proper gcd is an
earlier factor exit.

The conditioning is exact. The public diagonal recovers
$r_1=d_1$ and $r_i=d_i-r_{i-1}^{-1}$. Conditional on the entire
public construction, the $x_i$ therefore remain independent uniform
choices from their four-root fibers. Prefix multiplication is a
bijection on these fibers: if $p_i=\prod_{j\le i}x_j$, its
inverse is $x_1=p_1$, $x_i=p_i/p_{i-1}$. In particular, publishing
the anchor preserves all four choices of $P$.

Now choose fresh independent uniform units $z_1,\ldots,z_{s-1}$
and set

$$
 z_s=P\left(\prod_{i<s}z_i\right)^{-1},
 \qquad R_i=z_i^2.
$$

Then $\prod_iR_i=A(0)$ automatically. Conditional on the anchor
and this public image tuple, every one of the $4^s$ private root
tuples is equally likely. Indeed, each such tuple determines its
unique hidden $P=\prod_i z_i$, one of the four allowed roots of
$A(0)$, and determines the first $s-1$ raw roots. This is a
bijection of the complete sampling fibers. The public images are
correlated: conditional on the anchor they are uniform on the product
fiber $\{(R_i)\in\mathrm{QR}_N^s:\prod_iR_i=A(0)\}$.
No rejection for that product equation is required.

This source gives a concrete interpolation interface. If $m<2s$,
monic integer quadratics $h_i$ with $h_i(0)=R_i\pmod N$ and
$\mathrm{Res}(A,h_i)=\pm1$ would give

$$
                F=\prod_i h_i-A,\qquad F(0)=0\pmod N.
$$

The polynomial is monic of degree $2s$. If it has no real roots,
the factor-or-field procedure below returns a factor of $N$ or a
totally imaginary component with all $s$ unit images and rank at most
$s-1$. Irreducibility need not be an additional source condition.
The source and public root condition are acquired here; the
simultaneous resultants and real-root condition remain to be acquired.

The anchor does supply one exact unit relation. Define $Q_0=0$,
$Q_1=1$ and let the $Q_i$ satisfy the same recurrence as the $K_i$.
Direct induction gives

$$
                    K_{i-1}Q_i-K_iQ_{i-1}=1.
$$

Thus $K_{i-1}$ has an explicit inverse modulo $K_i$, and consecutive
resultants are $\pm1$. This does not make every prefix a unit:
in a field defined by $K_3$, the norm of $K_1$ is $D_3-D_1$.
Nor is the anchor itself a field of the desired signature. The lifted
matrix is real symmetric with simple spectrum, so $K_m$ has $m$
simple real roots; the positive lifts make them negative.

The [complete source proof](../notes/tridiagonal-gram-anchor.md)
accounts for the raw draws, integer lifts, coefficients, conditioning
and product split. It acquires a growing-degree anchor with the needed
root law, while keeping the compatible-atom and signature requirements
explicit.

Eight finite recurrence, adjacent inverse and complete square-fiber
declarations are Lean-checked. The matrix and spectrum interpretation,
conditional sampling, component extraction and cost bounds remain
ordinary proofs.

## 275. Extracting a field component is a paid operation

Let $F\in\mathbb Z[T]$ be monic, let $u$ be a public residue with
$F(u)=0\pmod N$, and let $h_1,\ldots,h_s$ be integer polynomials
with $\mathrm{Res}(F,h_i)=\pm1$. These are explicit polynomial
identities and tests. Factor $F$ over $\mathbb Q$ in polynomial
work in its written description:

$$
                         F=\prod_j f_j^{e_j}.
$$

Gauss's lemma makes each monic irreducible factor $f_j$ integral.
Resultant multiplicativity gives

$$
              \pm1=\prod_j\mathrm{Res}(f_j,h_i)^{e_j}.
$$

Every factor on the right is an integer, so each is $1$ or $-1$.
Thus every $h_i$ becomes an integral global unit in every field
$\mathbb Q[T]/(f_j)$, with its inverse already in the monogenic
order. Repeated factors of $F$ do not affect this argument.

Compute $\gcd(f_j(u),N)$ for each component. A proper gcd is the
desired factor. If none is proper, at least one is $N$: otherwise
all component values would be units and their product could not be
zero modulo $N$. Choose such a component. Evaluation at $u$ is a
valid unital map from its monogenic order to $\mathbb Z/N\mathbb Z$,
carrying every unit to the original image $h_i(u)$.

Write $d_j=\deg f_j$ and let $r_j$ be its number of real roots.
Its unit rank is

$$
                         (d_j+r_j)/2-1.
$$

If every component satisfies $d_j+r_j\le2s$, the selected field
therefore has rank at most $s-1$ and retains all $s$ supplied unit
rows. Two sufficient conditions on the original polynomial are
degree $2s$ with no real roots, and degree $2s-1$ with exactly one
real root. In the latter case at most one component has a real
root; every component still satisfies the same inequality.

Polynomial factorization, real-root counting, gcd tests, polynomial
reduction and unit inverse computation all have polynomial bit cost
in the explicit input. Every choice uses public polynomial data, so
the conditional private square-root law survives. The general
torsion-image readout then uses the selected field with degree cap
$\deg F$. An odd-degree original polynomial may have an even-degree
selected factor, so the three-call refinement applies only when the
selected degrees are themselves odd. If the global signature
criterion is unavailable, the same procedure may select an eligible
component with $N\mid f_j(u)$ or return a factor; otherwise it
reports that this candidate has not supplied the required rank.

The [complete reduction](../notes/factor-or-field-extraction.md)
removes irreducibility from the joint source obligations. It does not
acquire the resultant conditions, a sufficiently small component rank,
or a successful candidate distribution. These remain the arithmetic
conditions to establish for the growing anchor construction.
