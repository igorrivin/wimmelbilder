# One-hot prefix observations and semantic closure

[OneHotPrefixReadout.lean](../formalization/Wimmelbilder/OneHotPrefixReadout.lean)
checks the finite algebra used in
[the one-hot prefix readout](onehot-prefix-semantic-readout.md).
Target check session **50871** passed this module and the existing
registered umbrella with pinned Lean 4.35.0 and cached dependencies.
All sixteen axiom reports use only the standard axioms `propext`,
`Classical.choice`, and `Quot.sound` (the common-value uniqueness theorem
uses no axioms). There is no `sorryAx`, no fresh dependency build, and no
numerical producer or reference call. Registered umbrella integration
passed session **16509**, importing all 172 proof modules.

The source first derives one-hot cell counts from an actual unique event.
If a predicate on a finite set holds exactly at a supplied point, and a
label map assigns each source point to a cell, the cardinality of each
labelled event set, reduced modulo two, equals the corresponding unit
coordinate. Thus this first theorem computes counts rather than assuming
the requested count vector or query answer.

The number-theoretic application remains ordinary: for distinct odd
primes $p<q$ and $N=pq$, the only divisor in
$[2,\lfloor\sqrt N\rfloor]$ is $p$. The source cells must partition that
interval, and the original cofactor-tightened rectangles must have their
proved nonwrapping divisor interpretation. Those conditions instantiate
the unique-event theorem; the Lean module does not establish primality,
acquire the partition, or identify an unknown prime.

For a finite cell index type, the actual binary pairing is

$$
 \langle w,z\rangle=\sum_i w_i z_i,
 \qquad (e_j)_i=[i=j].
$$

The module proves $\langle w,e_j\rangle=w_j$ and defines the finite
candidate set from the actual supplied observations:

$$
 J=\{i:\forall r,\ a_r(i)=b_r\}.
$$

It proves that the one-hot vectors satisfying all finite-sum equations
$\langle a_r,z\rangle=b_r$ are exactly $e_i$ with $i\in J$.
Any actual consistent one-hot vector therefore proves $J$ nonempty.
The relation index type may be arbitrary in this algebraic statement;
the algorithmic application supplies a finite valued relation basis.

The exact readout theorem quantifies all feasible one-hot vectors and
proves that their query pairing equals a proposed answer if and only if
$w$ has that value at every index in $J$. Unequal query values at two
surviving indices produce explicit feasible one-hot alternatives.
Those alternatives are in this local count model; the result does not
assert that both arise from factorizations or inverse permutations.
An empty candidate set is not a certified answer. The common value is
proved unique only when a candidate exists.

The module also proves that every excluded coordinate is zero and that
adjoining all such zero observations preserves exactly the same candidate
set. Define

$$
 E_J=\{u:u_i=0\text{ for every }i\in J\},
 \qquad C_J=\{w:w\text{ is constant on }J\}.
$$

Actual finite coordinate expansion proves that $E_J$ is the span of the
unit vectors outside $J$. The source proves

$$
 C_J=\mathrm{span}\{\mathbf1\}+E_J.
$$

This submodule identity also holds for empty $J$, where $E_J$ is the full
coefficient space; it does not bypass the nonempty requirement for a
unique numerical answer. The observed signature equations imply that
the span of their coefficient vectors lies in $C_J$. For any complete
local relation space $L\subseteq C_J$ containing $\mathbf1$, the checked
consequence is $L+E_J=C_J$. The dimension formula
$\dim C_J=q-|J|+1$ for nonempty $J$ is ordinary and is not a checked
dimension theorem in this module.

A separate theorem works for an actual linear map over any commutative
ring, with no injectivity assumption:

$$
 D^{-1}(A+D(E))=D^{-1}(A)+E.
$$

The proof extracts a genuine decomposition $Dx=a+De$ and uses
$D(x-e)=a$. Combining this identity with the constant-space result shows
that adjoining excluded local rows to a **complete** acquired space
already saturates the unchanged local coefficient family. Repeating the
same complete alignment acquisition cannot create further local
coefficient relations. A new partition or newly acquired global rows
changes the hypotheses and can create new information.

The formal statements distinguish coefficient spaces from scalar row
values. In the arithmetic application, all observations must refer to
the original divisor counts, restoring public-point, diagonal and other
known corrections first. An excluded original rectangle has value zero;
its projected row generally has the removed correction as its value.
Consistency of old and newly added constants follows from the actual
kernel and is not inferred from a submodule equality alone.

The source contains sixteen proved declarations. Candidate acquisition,
testing a finite valued basis, bit costs, divisor verification, complete
alignment acquisition and any probability of reaching a useful prefix
remain ordinary algorithmic obligations. No success or expected-cost law
is inferred from the semantic criterion.
