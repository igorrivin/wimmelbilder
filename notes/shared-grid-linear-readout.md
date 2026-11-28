# A proposed linear readout for shared inverse grids

A shared endpoint grid can support more than greedy complementary-phase
fusion. One can acquire a finite system of necessary linear equations over
$\mathbf F_2$ for all of its cell parities, then answer any requested output
whose coefficient vector lies in the known equation span. This note gives
that construction and its cost interface. It is **proposed and unimplemented**;
no numerical calls or new Lean checks are reported here. There is no
completeness theorem for the resulting evaluator.

The [subsequent orbit analysis](lift-orbit-linear-readout.md) proves that
this exact equation menu has independent recursive two-lift parameters.
It gives a complete sparse span test for the menu and an equivalent
remaining-query expression, avoiding the general dense elimination bound
below. Completeness for actual arithmetic outputs remains a separate
question; neither proposed evaluator has been implemented yet.

## 1. Common grids, including half-turn partners

Fix an odd $N$ and a coherent finite input family of maximum modulus width
$m$. At width $k\ge2$, write

$$
 M_k=2^k,\qquad H_k=2^{k-1},\qquad P_k=2^{k-1},\qquad J_k=2^{k-2}.
$$

$H_k$ is a physical half-turn; $P_k$ is the odd-index domain length, and
$J_k$ is its index shift. An index $j$ represents the odd residue $2j+1$.
Use **one common cut set on both axes**, formed from the union of the supplied
source and target endpoint families. The grid covers the entire odd domain,
including gaps outside all input masks. Those extra cells are necessary for
complete row and column equations.

At width $k$, include $0,P_k$, every endpoint $e\bmod P_k$ whose input
width is at least $k$, and the image of each cut under addition of $J_k$
modulo $P_k$. Include projected inherited cuts as well. Each endpoint has
at most two half-turn images. In particular $0,J_k,P_k$ are cuts, so the
physical half-turn sends each cell bijectively to one other cell; call this
involution on cells $\sigma_k$.

This active closure is polynomial. A cut from a higher-width input remains
a truncation of its endpoint, and

$$
 (e\bmod P_{k+1})\bmod P_k=e\bmod P_k.
$$

The higher half-turn shift equals $P_k$, so it disappears under this
projection. The current half-turn then creates at most two images again.
Domain ends project to zero. Thus repeated projection and the new shifts do
not create an exponentially growing orbit. Lower-width input endpoints
need not refine earlier grids.

Let $E$ count distinct supplied source **and** target endpoints. There are
$O(E+1)$ cells at each width, with one cell at width one. Write the physical
odd-word cells as $I_{k,i}$ and their number as $s_k$. A fine lower grid may
subdivide the projection of one upper cell; all resulting lower cells must
be retained in an equation, not replaced by a chosen representative.

## 2. Public cell variables and exact equations

For each $k\ge2$, introduce variables

$$
 x^{\varepsilon}_{k,i,j}
 =\sum_{a\in I_{k,i}}\sum_{b\in I_{k,j}}
          [ab\equiv n_{k,\varepsilon}\pmod{M_k}]
              \quad\text{in }\mathbf F_2,
$$

where $n_{k,0}=N\bmod M_k$ and $n_{k,1}=n_{k,0}\mathbin\oplus H_k$.
At width one there is only the odd base phase. Both phases are units modulo
$M_k$, so $f_{k,\varepsilon}(a)=n_{k,\varepsilon}a^{-1}$ is an involutive
permutation of all odd residues.

The following equations are exact and publicly acquired.

* **Transposition:** $x^{\varepsilon}_{k,i,j}=x^{\varepsilon}_{k,j,i}$.
* **Rows and columns:**
  $\sum_jx^{\varepsilon}_{k,i,j}=|I_{k,i}|\bmod2$, and the analogous
  column equation. Every odd source has exactly one inverse image in the
  full target partition.
* **Diagonal:** $x^{\varepsilon}_{k,i,i}$ equals the parity of the roots
  of $a^2\equiv n_{k,\varepsilon}\pmod{M_k}$ lying in $I_{k,i}$.
  Swapping the two coordinates pairs every non-diagonal solution inside
  the square. Odd square roots modulo powers of two can be acquired by
  bit lifting: there are at most four roots for $k\ge3$, with the smaller
  widths handled directly. This supplies constants without solving a
  general inverse-cell query or knowing a factor of $N$.
* **Product exclusion:** set a cell variable to zero when its ordinary
  positive product interval contains no integer congruent to its target.
  Endpoint products and one quotient/remainder test acquire this condition.
  Failure of the range test supplies no equation saying that the cell is
  nonzero.
* **Half-turn and phase:**

$$
 x^1_{k,i,j}=x^0_{k,i,\sigma_k(j)},\qquad
 x^0_{k,\sigma_k(i),\sigma_k(j)}=x^0_{k,i,j}.
$$

Indeed, oddness gives
$f_{k,1}(a)=f_{k,0}(a)+H_k$ and
$f_{k,0}(a+H_k)=f_{k,0}(a)+H_k$ modulo $M_k$.
These statements concern the ordinary inverse kernel after any required
coordinate transport; no extra symmetry of a translated inverse is assumed.

Finally, **complementary-lift equations** relate adjacent widths:

$$
 x^0_{k,i,j}+x^1_{k,i,j}
   =\sum_{r,s}p_{i,r}p_{j,s}\,x^0_{k-1,r,s}.
$$

Here $p_{i,r}$ is the fiber-parity coefficient of the projected upper cell
on lower cell $r$. The active cut closure makes it constant on each lower
cell. The lower grid can have extra cuts, which the displayed sum includes.
At width one, the unique base variable is one.

The half-turn equations allow all phase-one variables to be eliminated if
desired. Keeping them explicitly makes the complementary equations and
certificates easier to inspect. Redundant equations are harmless. For
example, with the half-turn and complete lower equations, an upper row sum
already follows by summing the appropriate lower rows: the upper cell has
one lower-sheet image of the same cardinality.

## 3. Certified output evaluation and acquisition bounds

The total variable count and the number of displayed equations are

$$
              W=O\!\left(m(E+1)^2\right).
$$

A lower-projection row may be dense in these variables. Construct it
explicitly; no cheap cell count is assumed. Endpoint sorting, half-turn
closure, product exclusions, and square-root membership are polynomial in
the supplied endpoint widths and family size. Direct bit lifting of each
of the $O(m)$ odd square-root targets separately is already polynomial;
sharing those lifts is optional.

Write the acquired system as $Ax=b$. Its actual arithmetic cell vector is
a solution, so consistency is a mathematical invariant of correct
acquisition. Inconsistency would expose an acquisition or certificate bug,
not prove that the original factoring instance has no solution.

Each requested scalar output has the form $c+\ell x$, where $c$ is already
known. Gaussian elimination can test whether $\ell$ belongs to the row
span of $A$. If it does, return a witness $z$ with

$$
                        \ell=z^TA,
 \qquad\text{and hence}\qquad c+\ell x=c+z^Tb.
$$

The equality can be verified by a finite XOR of the public equation rows.
If the span test fails, this evaluator returns inconclusive. It does not
choose a free variable value, infer that the output is nonzero, or declare
that another exact method must fail. Row witnesses can be retained with
ordinary bitset provenance, without expanding a proof into arithmetic
assignments.

With $O(W)$ rows, dense elimination and $q$ output reductions use
$O(W^3+qW^2)$ field operations and $O(W^2+qW)$ coefficient bits, including
row-combination witnesses. Index and address arithmetic must also be
charged; it has polynomial bit cost in the explicit dimensions. Acquiring
the matrix, reading unreduced inputs, root/product arithmetic, endpoint
lookup and translating the input outputs into cell coefficients are
separate polynomial costs. For example, if $J$ is the input Cartesian
interval-pair count, even an $O(JW)$ full-grid scan with charged output
vectors is polynomial. These are deliberately coarse acquisition bounds,
not timing claims or a fixed-cap completion promise.

Caller-owned root obligations and original-word lift tags remain separate
unless they are explicitly acquired and included. The proposed readout
certifies only the supplied output expression.

## 4. What is stronger, and what remains free

This is stronger than the current gamma-only compiler as an evaluator.
For distinct cells, the same-phase output

$$
                    K_k(n;I_i,I_j)+K_k(n;I_j,I_i)
$$

vanishes by transposition. A gamma-only input containing these two terms
and no opposite phase has nothing to fuse and retains both nonzero cell
coefficients. Diagonal queries similarly reduce to square-root membership
without requiring an explicitly supplied complementary query.

These are not new number-theoretic identities. They assemble existing
inverse-permutation, involution and dyadic relations into one finite linear
closure, allowing relations to combine across several cells and levels.
Thus the appropriate comparison is with the implemented greedy compiler,
not with an unspecified exhaustive use of all old identities.

There can still be homogeneous freedom in this linear relaxation. At one
level, after transposition and fixed diagonals, off-diagonal unknowns can
be viewed as edges. Row equations prescribe vertex degrees modulo two;
their homogeneous solutions form the cycle space of the graph of
unfixed edges. Product exclusions and the cross-level equations can
remove some of this freedom.

A more specific surviving pattern is possible at the highest width. Take
two distinct half-turn cell orbits $\{i,\sigma(i)\}$ and
$\{j,\sigma(j)\}$. Toggle all four undirected edges between these two
orbits, together with their transposed entries, and leave every lower
variable unchanged. Each affected row changes twice, half-turn symmetry
is preserved, neither phase diagonal changes, and every complementary
lower-projection sum changes twice. Thus this is a homogeneous direction
for the displayed structural equations **provided no product-zero equation
fixes any of those edges**. Phase-one entries are changed according to the
half-turn identification.

This construction concerns the linear equations, not the existence of a
different inverse permutation realizing those toggles. It is not a
factorization lower bound. The relevant next bounded experiment is to
acquire this system for the retained families, test the actual requested
output vectors against its row span, and record both successful dual
certificates and the remaining nullspace. No completeness or favorable
frequency is asserted in advance.
