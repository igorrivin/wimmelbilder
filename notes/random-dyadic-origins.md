# Random dyadic origins with an exact residual-cost screen

The deterministic [dyadic decomposition](inverse-dyadic-cancellation.md)
now acquires a short list of root terms and interval remainders. A genuine
randomization can change that list by moving the dyadic origin. This note
specifies the mathematical construction and its exact expected-cost
criterion. The [translated reference](translated-inverse-reference.md),
[symbolic all-origin profiles](dyadic-origin-profiles.md), and
[exact budget pools](prefix-cost-pools.md) now implement the construction
and acquisition of its admitted seeds. The present additive score has
an [all-origin lower bound](origin-score-obstruction.md) on broad initial
factor boxes. Consequently its polynomial-budget admission event is
empty there; the retry formula below is a conditional theorem, not an
admission claim for those boxes.

## 1. Conjugate the inverse map, including its masks

Let $N$ be odd, $M=2^m$, $m\ge2$, and sample an even $v$ uniformly modulo $M$, using
exactly $m-1$ unbiased bits. On odd residues define
$$
 f_v(x)=N(x+v)^{-1}-v\pmod M.
$$
This is conjugation of $f_N(a)=Na^{-1}$ by the translation $x\mapsto x+v$.
Consequently $f_v$ is an involution. The requested count is unchanged:
$$
 K_m(N;I,J)
 =\#\{x\in I-v:f_v(x)\in J-v\}\pmod2.
$$
The translated masks are cyclic intervals, each represented by at most
two ordinary intervals. The same translation must be applied to both
masks and to the map. Applying the old inverse map to shifted masks
would be a different query.

Put $H=M/2$. The half-turn commutes with $f_v$:
$$
 f_v(x+H)=f_v(x)+H\pmod M.
$$
Reduction modulo $H$ gives the same construction with $N\bmod H$ and
$v\bmod H$. Thus the half-slice recurrence applies unchanged to the
translated maps. An ordinary same-mask root term uses
$$
                         (x+v)^2=N\pmod M.
$$
A half-turn matched term uses
$$
 f_v(x)=x+H
 \quad\Longleftrightarrow\quad (x+v)^2=N-H=N+H\pmod M.
$$
Acquire the existing modular roots, subtract $v$, and retain the current
mask membership. These are the only matched shortcuts required here.
For general $v$, $f_v$ does not commute with negation. A quadratic
fixed-point equation for $-f_v$ therefore does not justify cancelling its
other orbits. The negative-mask shortcuts of the origin-zero producer
must be omitted unless their involution hypothesis is separately proved.

## 2. The decomposition remains polynomial to acquire

Each cyclic interval has two boundary points. A nonterminal diagonal
node must contain a boundary point of each original translated mask;
empty or full-side nodes stop. At most two such blocks occur per depth.
Splitting interval unions and taking their XOR differences involves only
a constant number of endpoints at each node. Hence the same argument
gives $O(m)$ nodes and $O(m)$ root/residual obligations, with changed
constant bounds for cyclic pieces.

At a node of width $k$, translate a residual interval pair back by
$v\bmod2^k$. Each side splits into at most two ordinary intervals, so
at most four ordinary rectangles result. They are queries for the
original inverse map at modulus $2^k$, with the reduced numerator.
They may overlap between obligations; their coefficients are XOR, not
natural-count additions. Width-one nodes are handled directly.

This supplies a public seed-dependent decomposition. A single sampled
$v$ correlates all the smaller dyadic origins; no independent-origin
assumption is made. Changing the order of a fixed traversal would not
give this transformation.

## 3. Score the acquired residuals before evaluating them

For a residual rectangle $R_j$ at width $k_j$, the chart evaluator has
the bound
$$
 L_j=\min\{2^{\lceil k_j/2\rceil-1},
                 |I_j\cap\text{odd}|,|J_j\cap\text{odd}|\}.
$$
Alternatively, for any supplied odd scale $u$, the
[boundary evaluator](inverse-mask-peeling.md) acquires
$D_j(u)=|I_j\mathbin\triangle u^{-1}J_j|$ by floor sums before
enumeration. Use a fixed constant-sized scale catalogue, for example
the distinct odd residues among $1,-1,1+2^{k_j-1},-1-2^{k_j-1}$.
Empty rectangles are removed directly. Define
$$
 C_j=\min\{L_j,\ \min_u D_j(u)\},\qquad
 \Lambda(v)=\sum_j(C_j+1).
$$
Every minimum here is over explicitly acquired quantities. It is not a
free optimization over all scales. Descriptor construction, all floor
sums, mask transformations and index work are charged. Their total has
a conservative $O(m^4)$ elementary bit bound for an $O(m)$-bit numerator.

Choose the chart evaluator when its $L_j$ is smaller and the boundary
evaluator otherwise. The existing individual bounds then give total
root and residual work
$$
                      O\bigl(m^4(1+\Lambda(v))\bigr).
$$
In particular a publicly chosen cutoff $K$ can reject a decomposition
with $\Lambda(v)>K$ before expensive residual enumeration. An accepted
decomposition is evaluated exactly, with resources sufficient for this
proved bound. A further implementation cap must instead be included in
the actual completion event. The scalar screen is sufficient; it may
reject a decomposition whose actual arithmetic counting would be cheap.

## 4. The resulting expected-cost theorem

For each fixed reached query, let
$$
 \rho_K=\Pr_v(\Lambda(v)\le K).
$$
Write $A$ for all screening work and $C$ for the subsequent exact
evaluation on an accepted seed. Under fresh resets, if $\rho_K>0$,
the mean work to obtain an exact answer is
$$
 \boxed{\frac{\mathbb E[A]}{\rho_K}
                         +\mathbb E[C\mid\Lambda(v)\le K].}
$$
Indeed one attempt costs $A+\mathbf1_E C$, where $E$ is admission.
Its mean-cost/completion-probability ratio is the boxed expression.
Screen cost may correlate with admission. No independence between cost
and success inside one attempt is needed.

For fixed $c,d\ge0$, $m=O(n)$, $K\le n^c$ and $\rho_K\ge n^{-d}$, the bound is
$$
 O(n^{d+4}+n^{c+4})
$$
per query, and $O(n^{\max(c,d)+5})$ for $O(n)$ locally retried prefix
queries when the admission bound holds uniformly at their reached query
histories, with polynomial outside preparation/readout added. Expensive
residual evaluation occurs only after admission; multiplying its cost by
$1/\rho_K$ would lose this sharper accounting.

The exact low-prefix pool now removes a rarity penalty whenever a
polynomial-budget admitted origin exists: one can count the pool and
unrank a member directly. For the broad initial boxes, however, the
all-origin bound excludes such a member under this score. An expectation
over origins cannot lower a quantity bounded below for every origin.

The next theorem must concern a stronger actual residual evaluator or a
joint contraction before separate costs are added. Polynomial expected
joint work would suffice even if some seeds produce large messages. Its
expectation must include acquisition, every visited prefix, and rejected
attempts on each fixed arithmetic input. The saved small composition
checks in the pool note compare complete translated evaluations with
literal parity; the large symbolic controls acquire scores only.
