# Amortizing one shared tensor representation along visited prefixes

Fix an input $N$ and one top dyadic width. Follow the prefix queries
actually visited by a specified construction, retaining earlier features,
equations, output labels and known constants. Different seeds may visit
different paths. The useful size is that of the **joint retained state**
on one path, together with every charged acquisition or update attempt.
It is not the product of separate average prefix sizes.

This note gives an exact allocation telescope and a conditional work
criterion. It does not assert a small joint profile for the arithmetic
construction or change any current numerical menu.

## 1. Stable coordinates are necessary for actual reuse

Let $B_t$ be the labels of the independent one-dimensional functions
retained after stage $t$, and $E_t$ the retained source/target row labels.
Assume these are nested finite sets. A newly independent feature is
appended to the old basis. Old feature coordinates acquire zero new
components; their existing components do not change.

Use permanent tensor-coordinate identifiers. For example, append the
new pairs $(i,j)$ in shells of increasing $\max(i,j)$. The shell with
maximum $r$ has $2r+1$ pairs, and the first $d$ shells have $d^2$ pairs.
This does not renumber old coordinates when $d$ increases. A row-major
integer encoding with current stride $d$ would renumber them and must
pay for that conversion instead.

Exact functional coordinates are one sufficient premise. For sampled
coordinates, the separate
[ideal-path/shared-probe coupling](shared-probe-prefix-coupling.md) must justify
the persistent basis. A change of field point, replacement of the old
basis, or recomputation of old coordinates is additional charged work.
It cannot be counted as zero extension.

## 2. An exact coefficient-cell telescope

Write $d_t=|B_t|$ and $e_t=|E_t|$. The actual possible coefficient cells
are
$$
                          C_t=E_t\times(B_t\times B_t).
$$
Their new cells form the disjoint union
$$
 C_{t+1}\setminus C_t
 =E_t\times\bigl(B_{t+1}^2\setminus B_t^2\bigr)
 \;\sqcup\;(E_{t+1}\setminus E_t)\times B_{t+1}^2.
$$
Consequently the new-cell count is exactly
$$
 e_t(d_{t+1}^2-d_t^2)+(e_{t+1}-e_t)d_{t+1}^2,
$$
and over any finite visited trace,
$$
 \boxed{\sum_{t<T}|C_{t+1}\setminus C_t|
                 =e_Td_T^2-e_0d_0^2.}
$$
Every possible retained coefficient address is introduced once. Repeated
rewrites of its contents are **not** introduced cells and are not bounded
by this equality. Zero initialization of the retained coefficient arrays
can use this bound; Gaussian reduction, repeated target tests and proof
updates require their own ledger.

The actual finite-set split, cardinalities and telescope are checked in
[PersistentTensorCells](persistent-tensor-cells-formalization.md).
Its cost corollary states that if a stage costs
at most $a_t+c|C_{t+1}\setminus C_t|$, then
$$
 \sum_{t<T}\text{cost}_t+c e_0d_0^2
                   \le\sum_{t<T}a_t+c e_Td_T^2.
$$
The supplied $a_t$ retains all other work; the theorem does not assume
that row elimination consists only of allocations.

## 3. Acquisition, elimination and provenance remain charged

Here is one conservative ordinary implementation envelope. At the end
of a finite path let $d=d_T$, $e=e_T$ and $w=1+d^2$. Let $K$ count all
examined feature descriptors, including duplicate proposals; $U$ count
all attempted source-row insertions, target reductions and rechecks; and
$T_0$ count the explicitly processed product/output incidences. Empty,
dependent and unsuccessful attempts remain in these counts. Let $A$
charge descriptor/seed acquisition, exact field evaluations, root values,
input loading and any work not covered below. Fix a field dimension $D$
and permanent identifiers, with addressing cost bounded by $\ell$ bits.

Feature elimination makes at most $d$ pivot tests per examined vector.
A binary source-row reduction makes at most $d^2$ pivot tests; each XOR
can carry both its $w$ coefficient bits and at most $e$ source/provenance
bits. One therefore obtains the conservative bound
$$
 \text{work}\le A+
 O\bigl(Kd(D+K)+T_0w+U w(w+e)
          +\ell(Kd+ew+e^2)\bigr).
$$
The last term includes retained feature coordinates, coefficient/RHS
cells and dense provenance. A shared proof DAG is an alternative, but
its nodes, scans and materialization still have to be charged. The
coefficient-cell part of this term uses the telescope above. If old
rows are reduced again, those operations increase $U$. Nothing charges
only a net rank gain while discarding failed or dependent insertions.

This bound concerns a persistent implementation with the stated data
layout, not the existing separate-attempt prototype. Every kernel-row
constant and each output coordinate is preserved; correlated requests
are not merged merely because their answers happen to agree. The fixed
upper-child schedule has only $O(\log N)$ visited query intervals, but
this alone bounds neither the feature union nor the number of source
proposals needed to read them.

## 4. The relevant expectation is joint

With $N$ fixed, the uncapped expected work follows by averaging the
displayed **joint** bound. For instance it needs the corresponding
moment of $U w(w+e)$, not $\mathbb E[U]\mathbb E[w]
(\mathbb E[w]+\mathbb E[e])$. Even first moments of each size do not
control allocation: if $e=d=H$ with probability $1/H$ and both are zero
otherwise, then $\mathbb E[e]=\mathbb E[d]=1$ but
$\mathbb E[ed^2]=H^2$.

A first-moment route remains available through a whole-attempt cap.
For one ideal successful path define, for example,
$$
 Z=1+K+U+T_0+e+d+V+L,
$$
where $V$ is the number of charged stages and $L$ is the total acquired
descriptor/premise/output encoding length. These are counts for the
actually visited path and its retained union. Let $G$ be exact ideal
completion with all supplied premises correct. If
$$
 \Pr(G)=\rho>0,\qquad \mathbb E[Z\mid G]\le P(n),
$$
for a supplied computable polynomial bound, the cutoff
$B=\lceil2P(n)\rceil$ retains at least $\rho/2$ of the successful mass.
All the displayed size products are polynomially bounded on $Z\le B$.

An algorithm must separately have a public polynomial whole-attempt
bound $Q(n,B)$, including sample acquisition or abandonment, exact GF
work, overflow detection, failed reductions, roots and final validation.
Its short successful ideal paths must survive these guards. Choose any
fixed field/provenance capacity from this cutoff before sampling; a
default implementation cap is not automatically sufficient. Subject to
a separately justified probability at least $1-\varepsilon$ of following
each such ideal path correctly, the recognizable full-factor trial has
success probability at least $\rho(1-\varepsilon)/2$, giving expected
restart work at most
$$
                         \frac{2Q(n,B)}{\rho(1-\varepsilon)}.
$$
This is the existing
[successful-profile cap argument](success-weighted-shared-work.md), now
applied to a concrete persistent joint state. No moment condition on
failed ideal paths is needed, but their actual capped costs remain paid.
An incorrect isolated parity is not a recognizable restart condition;
the final divisor verification, or another exact completion certificate,
is required.

## 5. What can be measured or proved next

Nested ranks satisfy $d_T=d_0+\sum_{t<T}(d_{t+1}-d_t)$. Retained row and
feature counts similarly charge their first acquisitions once. Conditional
linearity of expectation applies to these sums on the reached path,
without independence of prefixes or features. A repeated operation is
still charged in $K,U,T_0,V$ even if it adds no new retained object.

The concrete target is therefore a bound on these joint acquisitions and
updates, coupled with readability of the visited targets. The compact
[principal-subgroup norm family](principal-subgroup-mask-norms.md) supplies
one polynomially acquired extension and exact known zero rows. It does
not yet bound the additional proposals needed, the final joint rank, or
the successful conditional mean above. Small individual prefix profiles
help only when their acquisition and mutual reuse have also been proved.

No numerical experiment accompanies this statement. The finite cell
ledger is exact; the arithmetic joint-profile moment, useful success
mass and all-outcome acquisition envelope remain explicit objectives.
