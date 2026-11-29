# Square-root child costs: finite formalization scope

The checked source is
[BootstrapCostFloor.lean](../formalization/Wimmelbilder/BootstrapCostFloor.lean).
It proves complete majorants for supplied natural-number cost recurrences
with square-root-sized children, and with a nondecreasing integer exponent
budget. It does not establish that a factoring algorithm realizes either
recurrence.

For a natural size $n$, the source defines the actual finite set

$$
S(n)=\{m\in\{1,\ldots,n\}:m^2\le n\}
$$

and its actual cost maximum $M_T(n)=\max_{m\in S(n)}T(m)$, with the empty
maximum equal to zero. Repeated calls are not identified: a separate
finite-sum theorem retains arbitrary natural multiplicities and proves

$$
\sum_i w_iT(m_i)\le W M_T(n)
\quad\text{when }m_i\in S(n),\quad\sum_iw_i\le W.
$$

The main theorem assumes natural $K,a,b,c$, with
$a+1\le c$ and $b+1\le2c$, base bounds
$T(n)\le K n^{2c}$ for $1\le n<4$, and the actual recurrence

$$
T(n)\le K n^b+n^aM_T(n)\qquad(n\ge4).
$$

It derives $T(n)\le K n^{2c}$ for every positive $n$ by strong induction.
Every permitted child is strictly smaller, and its inductive bound gives
$T(m)\le K(m^2)^c\le K n^c$. Both paid terms then fit below
$2K n^{2c-1}\le K n^{2c}$. The polynomial budget is a conclusion,
not a hypothesis supplied for the child maximum or an execution tree.

The constant-local-cost corollary assumes base costs at most $K$ and

$$
T(n)\le K+n^aM_T(n),
$$

and concludes the same bound whenever $c\ge a+1$. Thus $K$ may pay a
polynomial cost in a fixed ambient input length: if the initial recursive
size is at most that length and $K$ is polynomial in it, the resulting
majorant is polynomial too. The branching factor in this statement is
polynomial in the **current recursive size**, not the unchanged ambient
input length.

The first seven reported statements establish: exact child membership; strict
decrease; the derived child maximum bound; the multiplicity-preserving
finite child-sum bound; paid one-step absorption; the complete
strong-induction bound; and its ambient-cost corollary. Zero multipliers,
empty child sets and zero call multiplicities are allowed. Size zero is
not a recursive input in the conclusions. No rounded real square root is
used: the exact guard is $m^2\le n$.

Four further statements treat a nondecreasing integer function $g$, with
$g(n)\ge1$ at positive inputs. The actual finite child set is now

$$
S_g(n)=\{m:1\le m<n,\quad m^{g(n)}\le n^{g(n)-1}\}.
$$

The source defines its actual finite maximum $M_{T,g}(n)$. Given
$C\ge a+1$, $C\ge b+1$, the corresponding base bounds, and

$$
T(n)\le K n^b+n^a M_{T,g}(n)\qquad(n\ge4),
$$

it proves $T(n)\le K n^{C g(n)}$ for all positive $n$. The substantive
child bound is derived as

$$
T(m)\le K m^{C g(m)}\le K m^{C g(n)}
       \le K n^{C(g(n)-1)}.
$$

The saved $C$ powers pay the branching exponent $a$ with at least one
power left over; the local term fits the same bound. These four statements
prove exact membership, this child maximum bound, paid one-step
absorption and the complete strong-induction conclusion. The explicit
guard $m<n$ supplies termination of the induction. With $g=2$, the size
rule is the square-root rule; a slowly growing $g$ gives the corresponding
$n^{O(g(n))}$ majorant. No claim is made that such a size rule has been
acquired for the arithmetic problem, or that computing the finite maximum
is itself inexpensive. It is an upper-bound device, not an enumerated
subroutine of a claimed algorithm.

The following probability interpretation is ordinary mathematics, not a
Lean statement in this module. Suppose every reached history of a size-$n$
call has an almost surely terminating local procedure, conditional mean
local work at most $K n^b$, and a finite collection of positive child sizes
satisfying the square-size guard. Suppose its conditional expected number
of calls is at most $n^a$, and the same guarantees hold at every subsequent
call history. Base calls terminate almost surely with the stated mean
bound. Strong induction, conditional expectation and summation of
nonnegative costs give the real-valued version of the same bound, without
cost/branch independence. Strict decrease and almost surely finite
branching give termination. A bound only for an unconditioned isolated
call does not supply these history-uniform hypotheses.

The module does not prove a uniform repeated exponent transformation,
bound the constants of such a transformation, construct recursive
arithmetic requests, or lower the local work of the existing factoring
algorithm. In particular geometric size shrinkage $n\mapsto\rho n$ is a
different recurrence: a polynomial branching cost at each such level
need not give polynomial total work. Infinite probability spaces,
expectations, termination semantics and the application to factoring
remain outside this finite algebraic check.

Validation used the pinned cached checker on this target and the unchanged
registered 255-module umbrella. Final session `83314` exited zero; the
durable log is
`/private/tmp/wimmelbilder-bootstrap-cost-floor-final-check.log`. All
eleven axiom reports contain only subsets of `propext`, `Classical.choice`
and `Quot.sound`. There were no warnings, admissions, fresh dependency
builds or numerical experiments. The final source SHA-256 is
`884877ac228ec5f1c261cab0a893218033c1d849e9b72efcaba741e9859b46bf`.

After registration, the updated 256-module umbrella was checked
separately against the existing compiled modules. Session `66810`
exited zero; the log is
`/private/tmp/wimmelbilder-bootstrap-registered-umbrella-check.log`.
The full ordinary proofs and final source/scope pair also received
independent review. Registration did not change the checked source.
