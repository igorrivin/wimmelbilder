# Checked finite rank-deficit histogram

The source is [RankDeficitProfileTail.lean](../formalization/Wimmelbilder/RankDeficitProfileTail.lean).
It imports the existing `affineRankProfile` definition and finite rational
weighted-cost sum. It does not change the profile, define a new sampler, or
assume that ranks of acquired arithmetic terms are random matrix ranks.

For supplied term labels $I$, ranks $r_i$ and common maximum $R$, define

$$
a_i=R-r_i,\qquad T=|I|,\qquad
A_d=|\{i\in I:d\le a_i\}|,\qquad
\Phi=\sum_{i\in I}2^{a_i}.
$$

Natural subtraction is the same as in the existing profile definition.
For the intended rank interpretation, the supplied ranks are bounded by
$R$. The histogram identity itself needs only the explicit deficit bound
$a_i\le D$. Empty lists, $D=0$, repeated terms represented by distinct
labels, and unequal individual ranks are all covered.

## Exact checked statements

The two scalar lemmas derive
$2^a=1+\sum_{j<a}2^j$ and its extension by zero terms to a supplied common
bound $D$. `affine_profile_deficit_tail` then counts the actual filtered
term labels and interchanges finite sums to prove

$$
\Phi=T+\sum_{j=0}^{D-1}2^j A_{j+1}.
$$

`finite_weighted_affine_profile_tail` proves the same identity under
the actual finite sum $\mathcal E[X]=\sum_{\omega\in\Omega}w_\omega X_\omega$.
Both the list and its ranks may depend on the seed. The algebra permits
arbitrary rational weights; a probability or cost-weighted interpretation
uses nonnegative weights, with normalization only when an expectation is
intended. In particular, an additional nonnegative cost factor can be
absorbed into $w_\omega$. Neither independence nor a product of marginal
means appears.

`finite_weighted_affine_profile_critical_tail` proves the division-free
critical-tail bound

$$
\left[2^d\mathcal E[A_d]\le B\quad(1\le d\le D)\right]
\quad\Longrightarrow\quad
2\mathcal E[\Phi]\le 2\mathcal E[T]+DB.
$$

Thus polynomial $D$, $B$ and mean term count suffice for a polynomial
profile first moment. Decay faster than $2^{-d}$ is unnecessary at a
polynomial finite width. The tail estimate is a hypothesis about the
actual acquired terms; Lean does not establish it for multiplication
tensors or any public construction.

## Whole visited families

The remaining three lemmas use a supplied finite set of occurrence labels
for each seed. For each visited occurrence $v$, its term list, ranks and
maximum are supplied separately. Put

$$
J=|\mathrm{visits}|,\qquad
M_0=\sum_{v\in\mathrm{visits}}T_v,\qquad
M_d=\sum_{v\in\mathrm{visits}}A_{v,d},\qquad
S=\sum_{v\in\mathrm{visits}}(1+\Phi_v).
$$

`visited_affine_profile_deficit_tail` proves

$$
S=J+M_0+\sum_{d=1}^{D}2^{d-1}M_d.
$$

`finite_weighted_visited_affine_profile_tail` averages this exact identity;
`finite_weighted_visited_affine_profile_critical_tail` proves

$$
2^d\mathcal E[M_d]\le B\ (1\le d\le D)
\quad\Longrightarrow\quad
2\mathcal E[S]\le2\mathcal E[J+M_0]+DB.
$$

Visitation and profiles may be arbitrarily correlated. Repeated paid work
on one prefix must be given distinct occurrence labels; genuine reuse
need not be charged as reacquisition. The theorem accepts the supplied
finite occurrence set and does not prove that it is an implementation's
complete work ledger. Restricting the seed pool to one history fiber gives
the corresponding finite conditional statement after normalization.

The relation to the existing capped execution theorem and the remaining
arithmetic obligations are stated in
[the ordinary histogram note](rank-deficit-profile-tail.md) and
[expected visited contraction](expected-visited-contraction.md).
Infinite execution, tail acquisition, rank computation, cancellation,
correct answers, polynomial overflow-node work, and restart coupling are
outside this finite core. A profile first moment by itself does not bound
an uncapped quadratic or higher-degree profile cost.

## Validation

The target and the unchanged registered umbrella passed the pinned cached
Lean checker in session `55272`, exit status zero. All eight reported
theorems use only `propext`, `Classical.choice`, and `Quot.sound`; there were
no warnings. The earlier elaboration `36347` failed on proof-script
details and was corrected before the successful check. No numerical
observation, producer, reference oracle, or fresh dependency build was run.
Root registered this as module 192. The updated umbrella passed the cached
checker in session `64245`, exit status zero, using the checked module artifacts.
This integration did not rebuild all 192 modules.
