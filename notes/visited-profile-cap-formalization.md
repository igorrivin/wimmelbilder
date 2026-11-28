# Checked finite first-moment caps on visited work

[VisitedProfileCap](../formalization/Wimmelbilder/VisitedProfileCap.lean)
checks a finite weighted cap theorem. The visit decisions and sizes may
depend on the same seed, so it does not require independence between
visited nodes, their sizes, or their selection. It reuses
[CostTruncation](../formalization/Wimmelbilder/CostTruncation.lean) and
[RetryCostComposition](../formalization/Wimmelbilder/RetryCostComposition.lean).

## The supplied finite ledger

Let $\Omega$ be a finite seed pool with rational weights $w_\omega\ge0$.
Let $I$ be a finite set of operation-occurrence labels, let
$V(\omega,i)$ specify which labels are visited, and supply nonnegative
sizes $\Psi(\omega,i)$. Put

$$
 W=\sum_{\omega\in\Omega}w_\omega,\qquad
 S(\omega)=\sum_{i\in I}[V(\omega,i)]\Psi(\omega,i).
$$

The labels must distinguish repeated operations if those repetitions
are to be charged. A Boolean visit predicate on distinct prefix names
alone would not count several evaluations of the same prefix. Separate
occurrence labels or another explicitly charged multiplicity model are
needed in that application. The Lean statements count the supplied
labels exactly; they do not construct a program trace.

For a profile $\Phi\ge0$, choose $\Psi=1+\Phi$. Then a visited node
with zero profile still costs at least one ledger unit.
`visited_node_count_le_sum` checks

$$
             \#\{i\in I:V(\omega,i)\}\le S(\omega)
$$

when every visited size is at least one. The nonnegativity and
single-visited-size lemmas also show that $S(\omega)\le B$ implies
$\Psi(\omega,i)\le B$ for every visited label. The reverse implication
is neither assumed nor generally true.

## First-moment cap mass

Suppose a supplied weighted first moment satisfies

$$
                  \sum_\omega w_\omega S(\omega)\le M,
                  \qquad B>0.
$$

`visited_profile_cumulative_mass_lower` proves

$$
 \sum_{S(\omega)\le B}w_\omega\ge W-M/B.
$$

Since the cumulative-cap event is contained in the event that every
visited size is at most $B$, `visited_profile_cap_mass_lower` gives the
same lower bound for that larger event. There is no union bound over
unvisited labels, and no independence assumption.

For normalized weights $W=1$ and $B\ge2M$, the checked
`visited_profile_cumulative_half` gives

$$
                        \sum_{S(\omega)\le B}w_\omega\ge\tfrac12.
$$

The cutoff remains positive when $M=0$. An additional theorem gives the
half-mass result without normalization under $2M\le BW$. These are
finite rational identities and inequalities, not formalized assertions
about conditional expectation or an infinite execution.

Choosing $\Psi=1+\Phi$ and capping the cumulative ledger therefore
controls both individual acquired profiles and the number of completed
operation occurrences on the retained event. A polynomial bound on the
size of the ambient label set is unnecessary for this finite implication.
A useful algorithm still has to acquire its visited path without
enumerating that ambient set.

## Work and retries are separate premises

A profile moment is not a work bound. To interpret the cap as an exact
algorithmic attempt, one needs a public node procedure whose work is
polynomial in the bounded incoming data, including the node which first
crosses the cap. Preparation, all failed acquisition, temporary work,
cap handling, output construction and final readout must be charged.
With sizes at least one, there are at most $\lfloor B\rfloor+1$ completed
occurrences before stopping immediately after a cumulative cap crossing,
but this count alone does not bound their individual costs.

The new module records the work distinction algebraically. Let $C$ be
separately supplied complete capped-attempt work with $0\le C\le P$,
let $s$ be the normalized mass of $S\le B$, and let
$\mu=\sum_\omega w_\omega C(\omega)$. Given the additional finite
Bellman equation

$$
                           T=\mu+(1-s)T,
$$

`visited_profile_capped_bellman_bound` proves $T\le2P$. It uses
$s\ge1/2$, $\mu\le P$, and the checked retry identity. No independence
between $C$ and completion is used. Identifying $T$ with an infinite
retry expectation, justifying fresh attempts, and coupling a capped run
to its ideal ledger are ordinary probabilistic/program arguments that
remain outside this Lean module.

The arithmetic application therefore still needs a supplied public
seed law, an actual first-moment bound on the sizes of the visited
occurrences, and polynomial acquisition and readout bounds. A small
expected final output profile or an average over unrelated prefixes
cannot replace those hypotheses. The ordinary conditional-mean route
is discussed in [tensor amalgamation](tensor-amalgamation-route.md)
and [prefix retry composition](prefix-retry-composition.md).

## Check scope

The new module and registered umbrella passed the pinned cached Lean
checker. Printed axioms are `propext`, `Classical.choice`, and
`Quot.sound`; there are no custom axioms, `sorry`, or `native_decide`.
No numerical observations or new dependency builds were executed.
