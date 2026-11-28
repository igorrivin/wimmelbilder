# Complete alignment readout on the edges it can change

The [component-fixed theorem](component-fixed-alignment-formalization.md)
locates the support of every new alignment equation. This permits a
smaller exact linear problem while preserving the complete original
prefix relation family. The construction below is an ordinary algorithmic
deduction from that checked support statement and the
[forest readout identities](graph-cut-promise-readout-formalization.md).
It is not implemented by the frozen dense-coordinate prefix engine.
The [whole-family movement formalization](movement-supported-alignment-formalization.md)
also checks support after point projection, the incident-edge bound
$r\le uE$, and the exact restricted pairing. Forest elimination and the
runtime arguments below remain ordinary.

## 1. The support parameter is acquired, not guessed

Use the full-cell baseline of the
[graph criterion](prefix-baseline-cycle-criterion.md): substitute known
diagonals, singleton point stars and range-zero entries, combine symmetric
coordinates, and retain all scalar corrections. The remaining unknown
unordered cell pairs are the edges of a graph $\Gamma$. Write

$$
 Bx=d,\qquad p\cdot x=b
$$

for its corrected margins and the one annular promise. A source-obligation
query has original value $c_i+w_i\cdot x$. The actual inverse kernel
supplies a consistent assignment on the semiprime promise. Formal affine
assignments below are not asserted to be inverse permutations.

Acquire the complete boundary-anchor catalogue and every sparse component
template on the original full partition. For scale $\beta$, let $L_\beta$
and $R_\beta$ be its source and target component labels. Put

$$
 U=\bigcup_\beta\{i:\ i\text{ is not removed as a point and }
                      L_\beta(i)\ne R_\beta(i)\},\qquad u=|U|.
$$

No incomplete or capped template may be used to assert that a cell is
fixed. Scales outside the complete catalogue have only the constant-domain
row, already in the baseline. The sparse acquisition cost is still paid.

Let $F$ be the unknown edges with at least one endpoint in $U$, and let
$R=\mathcal E(\Gamma)\setminus F$. Set $r=|F|\le uE$, where $E$
is the full cell count. The actual alternating coefficient of every
alignment diagonal or polar vanishes on $R$: both endpoint labels are
fixed at every scale. Thus each corrected alignment equation has the form

$$
                         a\cdot x_F=v.
$$

Its scalar $v$ is the acquired original row value plus the known diagonal
and point corrections. Removing zero-valued range entries changes no
scalar. No forest correction is needed for these rows, since their
$R$ coefficient is zero. This statement concerns the named baseline and
complete alignment family; arbitrary additional rows could have support
outside $F$ and would have to be handled explicitly.

## 2. Eliminate the remaining edges with their component balances

Choose a spanning forest of the graph with edge set $R$, including isolated
vertices, and root each component. Let $H$ be its non-tree edges. For a
coefficient row $w$, define the root-path potential and cycle signature

$$
 a_w(v)=\sum_{e\text{ on the root path to }v}w_e,
 \qquad \sigma_R(w)_e=w_e+a_w(s(e))+a_w(t(e))\quad(e\in H).
$$

On tree edges the corresponding expression is zero. The actual graph
identity is therefore

$$
 w_R=B_R^{\mathsf T}a_w+\widetilde\sigma_R(w),
$$

where the tilde extends the signature by zero on tree edges. Using
$B_Rx_R=d+B_Fx_F$ gives

$$
 w\cdot x=a_w\cdot d+\bar w\cdot x_F+\sigma_R(w)\cdot z,
 \qquad \bar w=w_F+B_F^{\mathsf T}a_w,\qquad z=x_H.
$$

The admissible $x_F$ cannot be chosen arbitrarily. For each $R$ component
$C$, retain the balance equation

$$
 \sum_{e\in F:\ |e\cap C|=1}(x_F)_e=\sum_{v\in C}d_v.
$$

These are the incidence equations on the graph obtained by contracting
the $R$ components. They are necessary because each internal $R$ edge is
counted twice. They are sufficient as well: assign any values to the
non-tree $R$ edges, then solve the tree-edge values from leaves to roots.
The last root equation is exactly the retained component balance.
Consequently every admissible $x_F$ extends, with **arbitrary** free
cycle coordinates $z$, to a solution of the margins. Omitting these
balances would give an incorrect larger quotient.

Apply the same transform to the promise. With
$\pi=\sigma_R(p)$ and $b'=b+a_p\cdot d$, it becomes

$$
                      \bar p\cdot x_F+\pi\cdot z=b'.
$$

If $\pi=0$, this is one additional valued equation on $x_F$. If
$\pi\ne0$, choose a coordinate $h_0$ where $\pi_{h_0}=1$. The
promise solves for that one free cycle coordinate and imposes no further
restriction on $x_F$. This is an exact projection of the formal affine
system, including constants.

## 3. Preserve all combinations of the original targets

For each original query $c_i+w_i\cdot x$, acquire

$$
 \alpha_i=c_i+a_{w_i}\cdot d,\qquad
 v_i=\bar w_i,\qquad s_i=\sigma_R(w_i).
$$

When $\pi=0$, keep these quantities and restrict the eligible target
combinations to

$$
                     S=\{\lambda:\ \sum_i\lambda_i s_i=0\}.
$$

The promise equation on $F$ is included with the contracted margins.
When $\pi\ne0$, put $\varepsilon_i=(s_i)_{h_0}$ and replace

$$
 s_i\leftarrow s_i+\varepsilon_i\pi,\qquad
 v_i\leftarrow v_i+\varepsilon_i\bar p,\qquad
 \alpha_i\leftarrow\alpha_i+\varepsilon_i b'.
$$

Again let $S$ be the kernel of the resulting signature map. For every
$\lambda\in S$ the original combined query is exactly

$$
                  \sum_i\lambda_i\alpha_i+
                       \left(\sum_i\lambda_i v_i\right)\cdot x_F.
$$

If $\lambda\notin S$, its remaining free-cycle coefficient is nonzero.
Changing those free coordinates while preserving the promise and $x_F$
changes the query without changing any alignment equation. Thus such a
combination is not **linearly** determined by the complete menu.
The earlier one/two-cycle construction supplies a homogeneous witness
supported on $R$ before any $F$ elimination.

Acquire a basis of $S$ in the original $q$ labelled coordinates. On
its effective $F$ queries, compute the complete relation space using
contracted margins, the effective promise when present, and all alignment
rows. Map the resulting relation basis back through the stored basis of
$S$, including the $\alpha$ corrections. This gives exactly the complete
original valued relation family. Testing only individual target generators
would not preserve this conclusion.

The one-hot postprocess is applied to this complete family afterward.
An individual target outside $S$ can still be semantically readable from
one-hot exclusions; an early failure of linear eligibility must not be
reported as failure of that semantic test.

## 4. Separation in only r edge coordinates

The [complete-family separator](dual-guided-alignment-readout.md) now
works on $r$ coordinates. A current homogeneous dual $z_F$ is tested
against a scale by toggling the same two component-label bins for each
nonzero edge of $z_F$. Only $F$ edges are needed: every alignment
coefficient on $R$ is zero. Use a sorted list of at most $2r$ bin keys,
combine equal keys modulo two, and select any nonzero bin. This costs
$\widetilde O(r)$ bit work per scale, including key creation, sorting
and cancellation; it does not initialize an $E^2$ scratch array.

A nonzero bin selects the same actual diagonal or polar as before.
Acquire its root value if required, restore all known scalar corrections,
and insert its alternating coefficients on $F$. Root sets are cached by
their actual scale. Component labels remain those of the **original full
partition**, even after point and graph reductions.

For a complete zero scan, the $F$ dual lifts to a full homogeneous dual.
Its contracted-margin equations imply that $B_Fz_F$ has even sum on
each $R$ component; the forest therefore supplies $z_R$ with
$B_Rz_R=B_Fz_F$. If $\pi\ne0$, add the fundamental cycle at $h_0$
when necessary to make the promise pairing zero. If $\pi=0$, the
effective promise equation already guarantees that pairing is zero.
The transformed query formulas prove that its separating pairing is
preserved. Alignment pairings depend only on $z_F$, so the zero scan
remains a certificate for the entire original menu.

There are at most $r$ strict row additions and at most $q$ terminal
target-family decisions. Their values and provenance are retained just
as in the original separator. The construction uses actual-kernel
consistency for unmaterialized valued rows; it is not a consistency
test for all those values on an arbitrary nonpromised input.

## 5. Cost and the expected movement moment

The coefficient interface matters. Source rectangles supply cell-membership
bits; their alternating coefficients are read from those bits on the
requested edges. Precompute the $O(qE)$ source/window membership table.
Do not extract one bit at a time from a newly constructed $E^2$-bit integer
and charge each extraction as constant work. Known point/root corrections
are computed on the acquired point pairs and roots. The algorithm below
is a new edge-coordinate construction, not a parameter change to the
frozen dense-tensor source.

Assume $q=O(E)$ and $O(n)$-bit normalized endpoints and scales. Full
unknown-edge geometry costs $O(E^2(n+1)^2)$; complete sparse component
acquisition and the union $U$ cost
$\widetilde O(E^3(n+1)^2)$. Forest transforms and the entire eligible
combination kernel cost at most $\widetilde O(q^2E^2)$. There are
$m=O(E^2)$ scales. Dense exact reduction in $r$ coordinates costs
$O(r^2)$ per row/query; a full sparse-bin scan costs
$\widetilde O(mr)$. Together with initial contracted margins, query
bookkeeping, selected-row values and proof representation this gives

$$
 \widetilde O\left(E^3(n+1)^2+q^2E^2+
                         E^2r(r+q)\right),\qquad r\le uE.
$$

The initial margin elimination fits the displayed envelope: its
$O(Er^2)$ cost is bounded by $O(r^3+E^2r)$, and $r\le E^2$.
Cases $r=0$ use only the forest/signature/scalar calculation. The
$O(E^2(n+1)^2)$ shared root cost and point corrections are dominated
by the component acquisition term. Full duals may be stored by their
$F$ vector and the shared forest correction, rather than expanding every
tree path separately. Address, sorting and index factors are included
in the soft bound; discarded or reacquired templates remain paid.

Since $q=O(E)$, a convenient form is

$$
             \widetilde O\left(E^3(n+1)^2+(1+u^2)E^4\right).
$$

The worst case $u=E$ retains the earlier sixth-degree bound when
$E=O(n)$. If $u^2=O(E)$, the same regime costs
$\widetilde O(n^5)$. This is a parameter-dependent algorithmic bound,
not a claim that small movement produces a useful relation: $u=0$
actually certifies that alignment adds no coefficient information beyond
the point/symmetric baseline.

For a random trial with $E=O(n)$, a conditional bound
$\mathbb E[u^2\mid\mathcal H]\le O(n)$ therefore suffices for
$\widetilde O(n^5)$ conditional mean acquisition, with all template
and support acquisition included. No independence of movement and useful
gain is needed. A useful success or mass-contraction law is still required
separately. For growing retained-cut states, use the actual joint sum
$\mathbb E\sum_t (1+u_t^2)E_t^4$; a product of marginal means is
not a substitute. This is the concrete movement moment that an averaging
argument must control for this quotient construction.

## 6. Combine movement averaging with accepted mass reductions

The [accepted-trial policy](accepted-mass-trials.md) retains a cut only
after a certified factor answer or a mass reduction $M'\le2M/3$.
It gives $E,q=O(n)$ on every disposable trial and at most $O(n)$
accepted transitions. Suppose, for the actual law at every reached
history $\mathcal H$,

$$
 \mathbb E[u^2\mid\mathcal H]\le C_1n,\qquad
 \Pr(G\mid\mathcal H)\ge\rho(n)>0.
$$

If all remaining trial overhead also has conditional mean
$\widetilde O(n^5)$, the complete mean trial cost has that bound.
Here $u$ is defined by the complete mathematical template family of
every proposed partition, including outcomes where an implementation
caps before acquiring it. Alternatively, charge those unfinished
outcomes separately. A mean conditioned on completed templates alone
would not bound the complete trial cost.
The accepted-trial theorem therefore gives

$$
 \mathbb E[C_{\mathrm{total}}\mid N]
 \le C_{\mathrm{initial}}(N)+\widetilde O(n^6/\rho(n))
                         +O(B(n)\,\mathrm{poly}(n)).
$$

No independence between movement, cost and useful acceptance is assumed.
The movement moment bounds cost; the acceptance law bounds retries.
Neither arithmetic hypothesis has been proved for general semiprimes.
Their combination is an ordinary conditional algorithmic consequence,
not a Lean theorem about random execution or a bound for the frozen code.

For a fixed accepted state with a finite uniform rank pool $J$, a
deterministic full trial cost $c_j$, and useful subset $G\subseteq J$,
the exact reset cost is

$$
 \frac{\sum_{j\in J}c_j}{|G|}\qquad (G\ne\varnothing).
$$

Thus the quotient cost would bound this expression by

$$
 \widetilde O\!\left(
 \frac{n^5|J|+n^4\sum_{j\in J}u_j^2}{|G|}\right),
$$

with the other full-trial costs added to the numerator. This finite
identity is a direct test of the proposed averaging: it uses the same
rank pool for costs and useful gains. The new-cut cardinal theorem
alone supplies no lower bound on $|G|$.
