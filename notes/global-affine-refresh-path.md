# Global affine refresh and a protected factor-boundary message

A later parity message can become one affine indicator even when its
original source was nonlinear. Its equations can then be used globally
within that contraction. Protecting the factor coordinates gives a
stronger interface: acquire one exact message on those coordinates, then
obtain the factor-readout moments without rerunning the contraction.
The proofs below state which information is preserved and what work
still needs a global bound. No experiment is reported in this note.

## 1. A singleton parity factor can be consumed globally

At one stage, let $U$ be the live Boolean coordinates. Suppose the exact
current parity expression is
\[
        \sum_{x\in\mathbb F_2^U}[Ax=b]\prod_j F_j(x),
\]
with any scalar parity factor included separately. The functions $F_j$
are the other active messages. Every original factor and requested pin
is present in this factor-consuming representation.

If $Ax=b$ is inconsistent, the parity is zero. Otherwise its RREF solves
$k$ pivot coordinates uniquely in terms of the others, giving an affine
map $\rho:\mathbb F_2^{U\setminus P}\to\mathbb F_2^U$. Consequently
\[
 \sum_x[Ax=b]\prod_jF_j(x)
       =\sum_{z\in\mathbb F_2^{U\setminus P}}
                          \prod_jF_j(\rho(z)).
\]
There is no multiplicity $2^k$: the removed coordinates were forced.
Consume the singleton factor, substitute this same map in every other
active factor, normalize, and update the live domain and reconstruction
maps. A row-free singleton is scalar one and is removed without a
rank-progress claim. A zero message is an exact zero result.

[GlobalAffineRefresh](../formalization/Wimmelbilder/GlobalAffineRefresh.lean)
checks a supplied graph-substitution finite-sum identity, including
arbitrary weighted observables and restrictions. It does not compute
RREF, prove correctness of a particular implementation, or bound its
resources.

A factor $F_j=\sum_t[H_t x=e_t]$ over $\mathbb F_2$ becomes
$\sum_t[H_t\rho(z)=e_t]$. Every old term becomes at most one affine
term or zero. Thus substitution causes no term branching. Identical
supports may cancel and parallel supports may merge afterward. Those
operations preserve the function but their policy is nonconfluent;
this local nonincrease does not imply that every later capped run is
faster than the old elimination order.

Removed pivots must disappear from the live-variable set immediately.
Leaving them in the future elimination order would later treat them as
absent free bits and insert the incorrect factor $2=0$. All other
factors must be updated before the new state is used. A cap during an
unfinished refresh either aborts the query without a count or rolls
back to the previous exact state; a partially updated state is not a
valid continuation certificate.

## 2. What the new equations mean, and their cost

A singleton obtained after parity cancellation is a support equation
of the **current parity message**. It need not be a logical consequence
satisfied by every original assignment before the private summations.
For example, let a private bit $z$ be free when a retained bit $x=0$,
and require $z=0$ when $x=1$. The summed parity message is $[x=1]$,
although the original relation also had solutions with $x=0$.

The refresh identity is sufficient to count that query exactly. It does
not justify exporting the equation to an unrelated query pinning a
previously eliminated private variable. The protected-boundary invariant
below is the additional reason one specified family of later queries
can be shared.

Each nontrivial refresh removes at least one new live pivot. Hence at
most $V$ coordinates can be removed by such refreshes, where $V$ is the
initial variable count. Let $T_s$ be the total live terms updated by
refresh $s$. Dense affine substitution and Gaussian normalization give
a conservative bound
\[
       \widetilde O\!\left((V+1)^3\sum_s(T_s+1)\right)
       \le \widetilde O\!\left((V+1)^4(T_{\max}+1)\right).
\]
Here $T_{\max}$ bounds total live terms, not merely one factor's list.
The bound uses deterministic comparison/normalization structures and
charges all updates, key work and reconstruction maps; trigger scans
and zero-rank constant removals are additionally charged. Packed indices,
serialization and the actual implementation's allocation policy must
also be recorded. A bound on the number of pivots alone is not a bound
on $T_s$.

The current [scalar refresh helper](../code/global_affine_refresh.py) and
[scalar compiler](../code/refreshed_carry_compiler.py) use this identity.
They can install a partial bucket join as soon as it becomes a nonconstant
singleton, refresh globally, then resume. Let $E,P,J,S$ count completed
one-variable sums, newly removed refresh pivots, binary joins and consumed
singleton factors, respectively. For initial live size $V_0$ and factor
count $I_0$,
\[
                  E+P\le V_0,\qquad J+S\le I_0.
\]
An installed partial join has combined at least two old factors and
retains every unjoined factor. A scan finding no singleton is not a
progress event; a zero-rank constant pass progresses only by consuming
factors. The scalar loop has at most $V_0+I_0+1$ refresh invocations and
at most $2V_0+I_0+1$ internal scan passes, a conservative bound that also
charges the extra passes after pivot removal. Every scan and substitution
still costs work. The protected-boundary construction below is a further
interface, not a claim that this scalar implementation already retains
one shared boundary message.

## 3. Protect the original factor observables

For the carry-state source, original factor coordinates have IDs
$0,\ldots,\alpha-1$, and private state coordinates have larger IDs.
Keep that priority in every highest-pivot RREF. A row whose pivot is a
factor coordinate cannot contain a private state coordinate: any such
coordinate would be a larger pivot candidate. Thus a removed factor
coordinate is expressed only in other live factor coordinates.

Maintain affine forms $\theta_i(y)$ for every original factor bit, where
$y$ consists of the remaining factor coordinates. Initially these come
from affine preprocessing. Composing a later factor-pivot substitution
preserves this property. Removing a state pivot or summing a private
state never inserts a state variable into $\theta_i$.

The map $\theta$ is injective: every remaining factor coordinate is
itself one of the original factor coordinates, and its component of
$\theta$ is the identity. A relabeling or coordinate change is permitted
only if its reconstruction and the protected/private pivot priority are
maintained. Arbitrary pivot choices need not have this property.

The useful invariant is stronger than one scalar count. If $f(a,c)$ is
the original source indicator, then for **every** supplied observable
$H$ of the original factor bits,
\[
 \sum_{a,c} f(a,c)H(a)
       =\sum_{y,z} F(y,z)H(\theta(y))
       \quad\text{in }\mathbb F_2.
\]
Here $z$ denotes the remaining private variables and $F$ the current
product of messages. Initial unique affine substitution proves it;
every global refresh composes the reconstruction map, and a private sum
commutes with $H(\theta(y))$ because that observable does not depend on
the private coordinate. This proves the invariant inductively.

Factor variables remain live even if absent from every current scope.
They are arguments of the desired message, not variables being summed.
Only a genuinely free **private** variable contributes a cancelling
factor two at this stage.

After all private variables are gone, the invariant describes an exact
factor-boundary function. In the parsimonious multiplication source,
there is at most one partner and one auxiliary extension for each
first factor. Therefore its original boundary parity is the indicator
of valid first factors. Injectivity of $\theta$ and the observable
identity imply that the final message $M(y)$ is exactly that indicator
on the acquired factor chart, and every valid factor remains represented
in that chart. More explicitly, the original
indicator is zero outside the image of $\theta$ and equals $M$ on it.

This indicator conclusion uses unique auxiliary extension. For a general
nonparsimonious relation, the same operations give boundary **parities**,
which need not indicate existence. Pins on original factor bits are safe
after acquisition precisely because they are observables through
$\theta$. Arbitrary pins on already summed state variables are not.

## 4. Complete the boundary joins before claiming a reusable list

Eliminating all private variables can leave
\[
                         M(y)=\prod_j\left(\sum_t[H_{jt}y=e_{jt}]\right).
\]
This product of lists is not yet one acquired XOR list. To use the
termwise readout below, acquire
\[
                              M(y)=\sum_{t=1}^T[A_t y=b_t]
                              \quad\text{in }\mathbb F_2.
\]
Every final boundary cross-product, normalization and cancellation must
be charged. $T$ means the size of this completed list, not the sum of
sizes of the unjoined lists. A different factored representation may
support shared queries, but it needs its own evaluation theorem.

For any requested one- or two-bit pin, append the corresponding
transported affine equations to each term. If $r$ factor coordinates
remain, that term contributes parity one exactly when the augmented
affine system is consistent and has rank $r$. Summing those contributions
by XOR gives the exact original pinned parity. This already supports
$O(n)$ adaptive readout queries in $O(nT\,\mathrm{poly}(n))$ work after
message acquisition. Acquiring all $O(n^2)$ pair queries would be a
different bound.

## 5. Two moment passes over at most four points per small term

There is a cheaper final readout. Let a completed term have affine
dimension $d$. Parametrize its support by $z\in\mathbb F_2^d$.
Every transported original bit is affine in $z$, and every product of
at most two such bits has Boolean degree at most two. A polynomial of
degree less than $d$ has zero sum over all $d$ Boolean coordinates.
Thus a term with $d>2$ contributes zero to the total parity, all first
moments and all second moments. The same holds for every indicator of
at most two arbitrary bit-value pins.

This discard is valid only after the complete boundary message has
been acquired and all original factors have been consumed. A later
join can reduce an affine dimension and make the discarded term
contribute. The low-dimensional terms need not represent the same full
function after the discard; they preserve exactly the specified moments.

[AffineMomentCancellation](../formalization/Wimmelbilder/AffineMomentCancellation.lean)
checks the total, first and second cancellations for three supplied free
Boolean coordinates and subsequent summation over an arbitrary remaining
index. The affine-chart and general dimension argument here is ordinary
mathematics; that module does not acquire a chart or prove a compiler.

For every remaining term, enumerate its at most four chart points and
transport them through $\theta$ to original factor-bit vectors. Retain
XOR multiplicities, including repeated points across different terms.
Two passes suffice:

1. XOR one for each point to obtain total parity $Z$, and XOR its factor
   vector to obtain the first-moment vector $A$.
2. If the readout chooses an anchor bit $h$, XOR the factor vectors of
   points whose $h$th bit is one. This gives the mixed-moment row $B_h$.

For a singleton class, $Z=1$ and $A$ is the factor vector. For a class
with exactly two distinct first factors $p,q$, $Z=0$ and $A=p+q\ne0$.
Choose $h$ with $A_h=1$; exactly one of $p,q$ has that bit one, so $B_h$
is that factor vector. For an empty class, both are zero. This is the
existing distinct-semiprime readout promise applied to the original
boundary function, not to the possibly overlapping list of enumerated
term points. Every returned divisor is checked by integer division.

Canonical affine supports and $\theta$ supply the point parametrizations
in polynomial time per term. A conservative bound is $O(Tn^3)$ bit work;
with their RREF already acquired, extracting at most two free directions
and transporting the at most four points costs $O(Tn^2)$ elementary bit
work up to index factors. A second pass can recompute the small point
sets instead of retaining them. These bounds include neither the prior
contraction nor the charged final boundary joins.

The publicly known zero scalar parity of a balanced nonsquare class
cannot replace this boundary function by zero. Its first moments are
precisely the information used to isolate a factor.

## 6. A global growth certificate, not only a local closure theorem

A deterministic sufficient bound is a bound on the complete acquired
operation ledger
\[
 \mathcal L=
   \sum_{\mathrm{joins}}T_{\mathrm{left}}T_{\mathrm{right}}
   +\sum_{\mathrm{private\ sums}}T_{\mathrm{input}}
   +\sum_{\mathrm{refreshes}}(T_{\mathrm{all\ live}}+1)
   +T_{\mathrm{final}}.
\]
All term normalizations, merge parents and descriptor comparisons are
charged against the corresponding generated/updated terms. Polynomial
source acquisition, polynomial $V,I$ and polynomial $\mathcal L$, with
polynomial descriptor/index lengths, give polynomial total bit work.
A small final list or few refreshes alone does not establish this bound.

There is also a concrete conditional-progress target. Represent a state
by its live coordinates, active factors, protected chart and exact
provenance. Apart from terminal states, use the potential
\[
                        \Phi=|U|+\#\{\text{active factors}\}.
\]
Initially $\Phi\le V+I$. The allowed strict steps are:

- a completed join of two active factors, reducing their number by one;
- a private-variable sum after all its incident factors are joined,
  removing that live coordinate;
- a singleton refresh, consuming a factor and removing its pivots;
- removal of a scalar-one factor, or an exact terminal-zero decision.

Final boundary joins are included. A completed boundary message is a
terminal acquisition state; its remaining protected coordinates are not
summed. Set the potential to zero at termination. There are at most
$V+I$ successful strict steps. Reorienting or reorganizing a representation
without a strict step does not consume this bound and must remain part
of the charged attempt work.

### A finite catalogue with an explicit no-trap premise

Fix a total retained-term budget $K\ge1$, across **all** active factors,
not a separate bound for each list. Assume polynomial source acquisition
and polynomial descriptor lengths. At any state there are at most
\[
                  I(I-1)/2+V+I
\]
primitive candidates: unordered pair joins, eligible private-coordinate
sums, and singleton refreshes or scalar-one removals. A private sum is
eligible only when every factor incident to that coordinate has already
been combined into its one active factor, or when it is genuinely free.
Protected coordinates are never eligible private sums. Exact terminal
zero and completed boundary-message states are handled separately.

A candidate join generates at most $K^2$ term pairs. Give its exact
normalization and coalescence a separate $O(K^2)$ term scratch budget,
with the polynomial descriptor/index storage also charged. Test the
**completed** result against the retained budget $K$. A stricter transient
cap that aborts before cancelling these terms does not implement this
catalogue theorem. Failed candidates leave the old state intact and their
full acquisition, normalization and rollback work is charged.

Only joins can increase term volume. A private sum of one affine term
is another affine term or zero, and global singleton substitution also
maps each old term to at most one term. Therefore exhaust deterministic
singleton/free/one-factor-private cleanup first. In any nonterminal core
left afterward, there is no singleton factor and every remaining private
coordinate is incident to at least two factors. If no private coordinate
remains, the still-unjoined boundary factors must nevertheless be joined.

A more useful catalogue entry is consequently **one pair join followed
by all this forced cleanup**. Cleanup cannot increase the join's term
volume, so $O(K^2)$ scratch still suffices; its at most $V+I$ strict
operations, scans and substitutions are polynomially charged. Every
accepted entry decreases $\Phi$ at least once.

The arithmetic target is now precise: every reachable nonterminal
$K$-bounded core in a policy-closed invariant family has a pair whose
fully completed join-and-cleanup result returns to total retained volume
at most $K$, or terminates exactly. Exhausting the polynomial catalogue
then finds a strict step and finishes in at most $V+I$ accepted steps,
with polynomial total work for polynomial $V,I,K$. Uniformly sampling
the catalogue instead gives an inverse-polynomial progress probability
from its size, without guessing a refutation rate.

One explicit conservative bit bound for this catalogue is
\[
 \widetilde O\!\left(
 (V+I)^2(I^2+V+I)(K+1)^2(V+1)^3
 \right).
\]
There are at most $V+I$ accepted moves and $I^2+V+I$ tested candidates
per state. For this bound, $V$ also bounds the original coordinates whose
affine reconstructions are retained, not only the current free dimension.
A join generates at most $K^2$ terms; each canonical affine
support has at most $V$ rows and $O(V^2)$ coefficient bits. Use a
deterministic balanced comparison dictionary for identical supports and
parallel-direction groups. A lookup costs $O(V^2)$ times a logarithmic
factor, and normalizing a term or a merge parent costs $O(V^3)$.
Each merge reduces the number of terms, so cascades create only linearly
many parents in the number of generated terms. There is no all-pairs
support-comparison factor hidden in this choice of data structure.
Cleanup has at most $V+I$ strict steps and never more than $O(K^2)$
terms, giving a per-candidate bound
$\widetilde O((V+I)(K+1)^2(V+1)^3)$. Factor-header scans, copying and
rollback, affine reconstruction maps, and their substitutions fit this
bound; source and preprocessing acquisition remain separate.

In particular, $V,I=O(n^2)$ and $K=n^c$ give the deliberately loose
contraction bound $\widetilde O(n^{2c+14})$. This is an ordinary bound
for the specified catalogue implementation under the no-trap premise,
not a claim about current Python counters, wall time, or an acquired
multiplication-family bound on $K$.

This premise must cover every state the actual selection policy can
reach, including its accepted candidate outputs. Merely exhibiting one
good path from the initial state is insufficient: another accepted join
may enter a state where every subsequent join exceeds $K$. No such
no-trap theorem is currently proved for the multiplication family, and
the scalar compiler above does not search this complete catalogue.
It is a concrete growth target for that family, beyond local refresh
correctness.

### Conditional progress and complete factor trials

Fix a polynomial retained/transient-state budget. Suppose that, uniformly
for every reached nonterminal state and its entire history on each fixed
input, a fresh public attempt has conditional expected work at most
$B(n)$ and conditional probability at least $\eta(n)>0$ of completing
and **installing** one strict step within that budget. Failed attempts
must leave the previous exact state intact, and their work remains
charged. Then repeated attempts cost at most $B(n)/\eta(n)$ in
conditional expectation per strict step, giving
\[
       \mathbb E[\text{contraction work}]
                \le (V+I)B(n)/\eta(n).
\]
To prove this, sum expected attempt costs over reach events; the chance
of reaching attempt $t$ is at most $(1-\eta)^{t-1}$. No independence
between an attempt's cost and its success is required. Uniform
conditional bounds also permit the states and policies to depend on
all earlier outcomes.

This would be polynomial for polynomial $B,V,I,1/\eta$, with source
acquisition and final readout additionally charged. The premise is a
specific small-interface property of the arithmetic family: some useful
operation must remain attainable with nonnegligible conditional chance
at every reached state. It is not implied by the local refresh identity
or by the existence of a path seen in a finite experiment. A successful
refutation or small final output reached only after exceeding the
attempt's resource budget does not satisfy the progress event.

An alternative, weaker full-factor route uses whole trials: publicly
select a length class and presentation, acquire the protected message
under caps, and attempt verified factor readout. If its mean cost is
$\mu_N$ and verified-factor success probability is $s_N>0$, fresh
restarts have expected work $\mu_N/s_N$, without within-trial
cost/success independence. A uniform polynomial bound on this ratio
for every promised input suffices. This alternative needs no guarantee
that every empty class or every reached internal state completes cheaply.
Class selection and failed trials remain part of $\mu_N$, and an empty
completed message is not a factor success.

These are alternative sufficient targets. The next bounded experiment
should measure the cumulative ledger, pivot/active-factor potential,
final boundary-join work and moment-readout work separately. It should
also retain the exact operation and state where a cap occurred. Neither
finite completion frequencies nor the new scalar-refresh identity alone
prove either global target.
