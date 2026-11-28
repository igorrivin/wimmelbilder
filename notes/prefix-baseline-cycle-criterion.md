# Prefix readout as a cut-space test

The full-cell baseline in the
[new prefix interface](prefix-alignment-readout-implementation-plan.md)
has an exact graph interpretation. Its full marginals, point rows and
range zeros are an explicit enrichment of the earlier proper-support
baseline. The argument applies to that named menu, before arbitrary
alignment or other valued rows are adjoined. It supplies a concrete
target certificate or a homogeneous dual, not a second inverse graph.

## 1. Substitute the actually acquired scalar values

Let $F_1,\ldots,F_E$ partition the odd units modulo $K=2^n$ and write
$x_{ij}=\kappa_N(F_i,F_j)$. The inverse involution gives
$x_{ij}=x_{ji}$. Its diagonal is the acquired root parity
$\rho_i=\#\{x\in F_i:x^2=N\pmod K\}\bmod2$.
Since the cells cover the whole domain, their margins are

$$
                       \sum_j x_{ij}=m_i:=|F_i|\bmod2.
$$

Acquire every declared product-range-zero entry and every entry incident
to a publicly selected singleton cell, retaining its actual value.
For an arbitrary ordered coefficient matrix $Q$, first combine its
off-diagonal coefficients as $w_{ij}=Q_{ij}+Q_{ji}$. Substitute the
diagonal and all known off-diagonal entries. This gives an exact scalar
$c_Q$ and a remaining coefficient vector $w$ with

$$
                         \kappa_N(Q)=c_Q+w\cdot x.
$$

The unknown unordered pairs form the edges of a finite simple graph
$\Gamma$ on the cells. Let $B$ be its binary vertex-edge incidence
matrix. The corrected margin equations are

$$
 Bx=d,\qquad
 d_i=m_i+\rho_i+\sum_{j:\{i,j\}\text{ known}}x_{ij}.
$$

The original annular promise supplies one further equation
$p\cdot x=b$, after exactly the same corrections. The target supplies
$w,c_Q$. In particular, no value of a full source/cofactor rectangle is
replaced by one unless it is the correctly assembled annular promise.
All outside cells remain in the graph. Empty original obligations remain
zero coefficient vectors in their original labelled target family.

The actual inverse kernel satisfies this affine system on the distinct
odd-semiprime promise. The following value-determination criterion assumes
that consistency; an inconsistent system is not an answer.

## 2. An explicit signature of the cut quotient

Choose a spanning forest of $\Gamma$ and a root in each component.
For vertex $v$, let $P_v$ be the binary indicator of its tree path from
the root. For an edge $e=\{u,v\}$, define

$$
                          C_e=P_u+\mathbf e+P_v.
$$

Its incidence is zero: path boundaries telescope and the common root
cancels. For tree edges $C_e=0$; for the other edges it is the ordinary
fundamental cycle. For an edge coefficient vector $w$, set

$$
 \sigma(w)_e=w\cdot C_e,
 \qquad a_w(v)=w\cdot P_v.
$$

Then, on every edge,

$$
             \sigma(w)_e=w_e+a_w(u)+a_w(v).
$$

Consequently

$$
             \sigma(w)=0
               \quad\Longleftrightarrow\quad
             w\in\mathrm{rowspan}(B).
$$

The forward implication explicitly gives $w=B^{\mathsf T}a_w$.
For the converse every cut has zero pairing with a cycle. This proves
the kernel statement from the actual paths and incidence map; no
independently assumed cycle basis is required. Non-tree coordinates
suffice to store the signature.

## 3. The exact one-promise readout

Put $\pi=\sigma(p)$ and $\omega=\sigma(w)$. The target value is
determined by the baseline if and only if

$$
                  \boxed{\quad\omega\in\{0,\pi\}.\quad}
$$

If $\omega=\varepsilon\pi$ with $\varepsilon\in\mathbb F_2$,
let $a(v)=(w+\varepsilon p)\cdot P_v$. The cut identity gives
$w=B^{\mathsf T}a+\varepsilon p$, hence the actual readout is

$$
                         c_Q+a\cdot d+\varepsilon b.
$$

This retains the point/root/known-edge correction $c_Q$ and the corrected
margin and promise values. If $\pi=0$, consistency fixes $b$ from the
margins; the promise adds no new signature direction.

If $\omega\notin\{0,\pi\}$, one or two fundamental cycles certify
failure:

* If some $e$ has $(\pi_e,\omega_e)=(0,1)$, take $z=C_e$.
* Otherwise choose $e$ with $\omega_e=1$. Then $\pi_e=1$.
  Since $\omega\ne\pi$, there is $f$ with
  $(\pi_f,\omega_f)=(1,0)$. Take $z=C_e+C_f$.

In both cases

$$
                         Bz=0,\qquad p\cdot z=0,
                         \qquad w\cdot z=1.
$$

Adding $z$ to any affine solution preserves all named baseline values
and flips the query. This proves necessity as well as sufficiency.
The formal alternative need not represent a permutation or another
integer input. It is a dual certificate for this coefficient menu.

Each forest fundamental cycle has at most $E$ edges, so the witness uses
at most $2E$ edges. The statement concerns the baseline with its **one**
additional promise row. After arbitrary alignment rows are added, a
surviving dual can require more than two fundamental cycles.

## 4. Cost and the next arithmetic test

Once the corrected entry values and unknown-edge graph have been
acquired, forest construction and the signature/value test cost
$O(E+|\mathcal E(\Gamma)|)$ binary operations per supplied target,
plus coefficient and witness indexing. Path potentials can be computed
by one tree traversal; no path is expanded separately for every edge.
The wide integer geometry, roots, point partners and known-entry tests
remain separately charged. This graph algorithm replaces a dense
baseline elimination; it does not replace full alignment elimination.

A returned dual names a precise obstruction for further acquisition.
Any enrichment determining the target must invalidate that dual: at
least one added coefficient row must pair nontrivially with it.
Hitting one witness is necessary, not sufficient to settle all remaining
freedom. The complete local target quotient remains the useful-gain
measurement. Applying a different random order to the same completed
baseline cannot change its cut-plus-promise span.

The next complete-alignment test retains this baseline independently,
then checks which acquired alignment rows eliminate its surviving
cycles. No numerical outcome or fixed-input useful-probability claim is
made in this note.
