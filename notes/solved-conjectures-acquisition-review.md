# Acquisition review of `solved-conjectures`

This is a focused source review of [commit `19b8a61c035d88123b61adbaa09f1e6d70c75beb`](https://github.com/1337isnot1337/solved-conjectures/tree/19b8a61c035d88123b61adbaa09f1e6d70c75beb), read on 28 November 2026 through GitHub and `gh`. No repository program, build, or installer was run. The review asks which results could supply a paid operation for our fixed-input semiprime problem; it is not an audit of every conjecture or a novelty assessment.

The most relevant find is an actual approximation construction for a structured exponential-size transfer. Two other packages give useful finite identities or sampling machinery. None currently supplies our missing target-preserving aggregate or fixed-input factoring bound.

## 1. Best candidate: stable transfer, cyclic traces, and a permanent FPRAS

The [permanental-compound proof](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/perron-root-permanental-compounds/proof.md#L13) treats an explicit nonnegative rational $r\times r$ matrix $A$. Its degree-$k$ transfer $P_k(A)$ has entries $\mathrm{per}(A[I,J])$ on $k$-subsets and can have exponential dimension. The actual underlying operation is

$$
\mathcal T_A f=\mathcal M(f(A^{\mathsf T}x)),
$$

where $\mathcal M$ retains the multiaffine terms. The proof checks that this operation preserves real stability, including additional untouched variables. Its useful quantitative lemma is

$$
\frac{r!}{r^r}\Lambda(A)^t
\le Z_t(A):=\sum_{j=0}^r\mathrm{tr}(P_j(A)^t)
\le 2^r\Lambda(A)^t,
\qquad \Lambda(A)=\max_j\rho(P_j(A)).
$$

The lower bound applies the stable coefficient-capacity inequality to the actual symbol $\mathcal T_A^t\prod_i(x_i+y_i)$ after setting $y=x$. This is a quantitative substitute for enumerating all compound states. Its external input is the [Gurvits coefficient-capacity theorem](https://arxiv.org/abs/0711.3496v2), whose stated hypotheses match this use.

The [paid construction](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/perron-root-permanental-compounds/proof.md#L217) is particularly relevant:

$$
Z_t(sA)=\mathrm{per}(I_{rt}+s\,C_t\otimes A),
$$

where $C_t$ is the cyclic shift, with the overlapping identity/transition entries added when $t=1$. Log-concavity of the compound Perron roots gives

$$
\rho(P_k(A))=\inf_{s>0}\frac{\max_j s^j\rho(P_j(A))}{s^k}.
$$

Taking $t=O(r/\varepsilon)$ and a rational geometric grid of $O(r^2(L+r)/\varepsilon)$ values of $s$, for entry bit length $L$, reduces relative-$\varepsilon$ approximation to polynomially many constant-relative-error permanent calls on matrices of order $O(r^2/\varepsilon)$. The rational heights and confidence union bound are explicitly charged. The [nonnegative permanent FPRAS](https://eccc.weizmann.ac.il/report/2000/079/) is an existing external algorithm, not an unacquired oracle. A maximum-weight assignment detects the zero-root case exactly. The stable-symbol inequality, trace identity, parameter isolation, zero criterion, and stated bit accounting passed this static mathematical review. The package labels the result unrefereed and does not provide a Lean endpoint.

**Transfer to our task.** This is a real example of avoiding an exponential state space, but its output is a Perron root of this specific positive transfer, not an arbitrary coefficient or conditioned tensor contraction. An explicit polynomial-size nonnegative representation and a quantitative readout preserving our target are both needed before using it.

There is already a concrete test against the naive gatewise application. The Boolean multiplication gate has generating polynomial

$$
g(x,y,z)=1+x+y+xyz.
$$

It is not real stable: setting $z=2$ gives a nonzero polynomial that vanishes at $x=y=(-1+i)/2$, while real specialization preserves stability or gives the zero polynomial. Thus the ordinary multiplication-gate encoding does not inherit this stability-preserving construction. This calculation does not exclude a different representation or an aggregate transformation. Our complex character weights also fall outside the nonnegative permanent approximation theorem.

## 2. Exact symmetry reduction of a signed factorial contraction

The [Kauers–Koutschan proof, §§2–4](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/kauers-koutschan-recurrence/PROOF.md#L20) reduces a particular signed block-counting problem to a two-coordinate Schur moment. For derangement numbers $d_j$, its acquired scalar identity is

$$
C(k,j)=\frac{(-1)^j d_k-(-1)^k d_j}{k-j},\qquad k>j.
$$

The full sum $T_m=\sum_{j<m-j}C(m-j,j)$ obeys

$$
T_{m+2}=d_{m+1}-\frac{m+2}{2}T_m-\frac12 U_m
+\frac12[2\mid m](-1)^{m/2}d_{m/2},
\qquad U_{m+1}=d_{m+1}-U_m.
$$

The proof derives the moment from the actual two-chain adjacency model; it does not assume the desired coefficient formula. The [Lean Schur-moment theorem](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/lean/Conjectures/KauersKoutschanSchurMoment.lean#L76) and [actual-count endpoint](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/lean/Conjectures/KauersKoutschanConjecture.lean#L30) retain that distinction.

This is useful as a model for proving an exact residual-family closure by symmetry. It is not a polynomial-in-$\log m$ evaluator: forward evaluation still takes $O(m)$ recurrence steps, with large exact integers. Divisions in the rational identity are not automatically legal modulo a composite modulus. No matching two-chain/Schur symmetry of our reached selector has been established. Merely obtaining another constant-state recurrence would not improve our existing initialized matrix-product bound.

## 3. Rational soft selection with fully paid finite coins

The [threshold learner's implementation proof](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/steinke-zakynthinou-thresholds/EFFICIENCY.md#L5) chooses the worse of two children, whose known minimum losses differ by $\Delta$, with probability $s/(2(s+\Delta))$. The excess at a node is at most $s/2$. Its [finite-tree theorem](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/lean/Conjectures/SteinkeZakynthinou/Tree.lean#L106) proves the actual leaf-law telescope. A dyadic finite-coin implementation couples to the ideal law with explicitly bounded error.

For an explicit sample of size $r$, sorting supplies all losses and child minima; one path scans $O(r)$ entries, and the algorithm uses $O(r\log(r+1))$ fair bits. The [deterministic variant](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/steinke-zakynthinou-thresholds/DETERMINISTIC.md#L41) enumerates polynomially many explicit leaf masses. These are useful finite-precision sampling implementations once the scores are acquired. They do not acquire the minimum of an exponentially described candidate set. The CMI guarantee is an iid-pool information statement; it gives no fixed-semiprime success law. The [scope file](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/steinke-zakynthinou-thresholds/LEAN_REVIEW.md#L43) explicitly separates the Lean learner theorem from the written computational guarantees.

## 4. Other near matches and formal scope

- [Tom–Vailaya weighted trace](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/tom-vailaya-weighted-trace/PROOF.md): exact endpoint gluing, a polynomial color basis, and a dual test basis identify a transfer matrix. Its [Lean color matrix](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/lean/Conjectures/TomVailayaColorTrace.lean#L59) is still defined by a sum over colorings. The identity does not supply fast general entries or a smaller acquired separator for our tensor.
- [Steinerberger greedy Fourier](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/steinerberger-greedy-fourier/PROOF.md#L59): exact dyadic-grid Fourier magnitudes for a particular greedy sequence. These may certify such grids, but do not cancel the correlated product coefficients in our Fourier readout.
- [Pomerance–Sárközy fluctuations](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/pomerance-sarkozy-fluctuations/PROOF.md#L9): the main law samples the input integer uniformly up to $X$. It is not a success or work bound for each fixed semiprime. Its CRT/Poisson approximation cannot silently be substituted for that requirement.
- The catalogue's bounded-occurrence 3-CNF lower-bound supplement expressly adopts an external VP versus VNP claim as a standing research assumption. That conditional supplement supplies no unconditional acquisition step here; repository instructions and assumptions were not adopted.

For the threshold, recurrence, greedy-Fourier, and finite color-trace endpoints, 81 project modules in their import closures were fetched and statically scanned. No proof-position `sorry`/`admit`, custom axiom declaration, `native_decide`, unsafe implementation hook, or external-code hook was found in those fetched sources; the sole `admit` text match was ordinary prose in a comment. Relevant theorem statements and their actual definitions were inspected. This is not a fresh Lean replay or a repository-wide certification. The [recurrence receipt](https://github.com/1337isnot1337/solved-conjectures/blob/19b8a61c035d88123b61adbaa09f1e6d70c75beb/results/kauers-koutschan-recurrence/verification/order-thirteen/receipt.json) reports only `propext`, `Classical.choice`, and `Quot.sound`; all 36 fetched Lean files listed in that receipt matched its source hashes.

The recommended reusable lead is the positive stable-transfer/cyclic-permanent construction, with its hypotheses tested on an actual proposed representation before pursuing it. No inspected result currently closes the polynomial acquisition gap in the semiprime roadmap, and no change of the main route is justified solely by these repository results.

A subsequent [fixed-boundary construction](layered-positive-prefix-contraction.md)
makes this adoption test concrete. A word of different nonnegative
permanental transfers has one explicit polynomial-size permanent
with both boundary subsets forced. Matching already computes a
promised binary contraction. This is a proved operation for the
supplied positive word; constructing that word from the arithmetic
input remains open. It is a local consequence inspired by the reviewed
trace construction, not a claim about the external repository's scope.
