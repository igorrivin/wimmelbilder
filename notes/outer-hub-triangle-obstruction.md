# An outer-cell triangle obstruction for complete alignment readout

This note identifies an actual source of surviving local ambiguity for the
full-partition prefix menu. It uses its exact interval geometry, full-cell
range zeros, singleton point rows, margins, root diagonals, symmetry and
complete scaled-alignment family. It does not apply to arbitrary additional
valued rows. In particular, it is neither a factoring lower bound nor a
claim that every central cut fails.

The graph coordinates and corrected constants are those of the
[baseline criterion](prefix-baseline-cycle-criterion.md); the support of
alignment rows is the one proved in the
[movement-supported quotient](movement-supported-alignment-quotient.md).
The checked [HubTriangleReadout core](hub-triangle-readout-formalization.md)
derives majority-atom fixation from actual finite permutation incidence,
constructs genuine triangle chains, derives their signatures from edge
memberships, and proves the fixed-alignment and protected-candidate
conclusions. The interval geometry, range-width bound, witness acquisition,
baseline classification and mass application below remain ordinary proofs.
No numerical call is used.

## 1. The exact outer cell

Assume the distinct odd-semiprime promise, and put

$$
 N=pq,\qquad n=\lfloor\log_2N\rfloor+1,\qquad K=2^n>N,
 \qquad S=\lfloor\sqrt N\rfloor.
$$

Thus $N\ge15$ and $K\ge16$. Refine the safe annuli on $[2,S]$ at
any supplied retained source cuts. Write the resulting physical integer
intervals as $A_i=[\ell_i,r_i]$ and retain every original label, including
those with no odd point. Its cofactor window is

$$
 B_i=[\lceil N/r_i\rceil,\lfloor N/\ell_i\rfloor],
 \qquad D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}.
$$

Here and below intervals denote their odd points when used as masks.
The full partition uses all source cuts, all window endpoints, including
empty-window endpoints, and the ends of the odd-index domain
$[0,K/2)$. Since $S^2<N$, every target endpoint is above the source
domain. In particular, every nonempty odd source mask is exactly one
full cell, denoted $s_i$, and sources are disjoint from all cofactor
windows. Every cofactor window ends at or below $\lfloor N/2\rfloor$.

The last full cell is exactly

$$
 H=\{x\text{ odd}:\lfloor N/2\rfloor<x<K\}.
$$

In odd-index coordinates $x=2u+1$, its interval and physical extrema are

$$
 \left[\left\lfloor\frac{N+1}{4}\right\rfloor,\frac K2\right),
 \qquad h_0=2\left\lfloor\frac{N+1}{4}\right\rfloor+1,
 \qquad h_1=K-1.
$$

Indeed, the largest target cut is $\lfloor N/2\rfloor+1$; converting
a physical cut $c$ to odd indices uses $\lfloor c/2\rfloor$.
No source or target cut lies above it. Thus $H$ is disjoint from every
$A_i$ and $B_i$. Also

$$
 h_0\le K/2+1,
 \qquad |H|=K/2-\lfloor(N+1)/4\rfloor\ge K/4\ge4.
$$

The original source cut at $2$ makes $\{1\}$ a singleton full cell.
Consequently every nonsingleton full cell has smallest odd point at
least $3$.

**Universal unknown hub edges.** Let $F\ne H$ be any nonsingleton
full cell, with odd extrema $a\le b$. Its integer product range with
$H$ has width at least

$$
 b(K-1)-a h_0
 \ \ge\ a(K-1-h_0)
 \ \ge\ 3(K/2-2)
 \ \ge\ K-1.
$$

Every closed integer interval of width at least $K-1$ contains an
integer congruent to $N$ modulo $K$. Hence the declared product-range
test cannot label $F\times H$ zero. Both cells are nonsingletons and
distinct, so this entry is neither point-known nor a diagonal entry.
It is therefore an edge of the unknown baseline graph. This conclusion
concerns the public range test: it does not assert that the rectangle
contains an actual inverse pair.

**Automatic fixed hub.** If $N\le K-3$, then $|H|>K/4$, strictly
more than half of the $K/2$ odd units. Multiplication by any odd scale
$\beta$ preserves cardinality, so $H\cap\beta H\ne\varnothing$.
The actual overlap graph consequently has an edge between its left
$H$ vertex and right $H$ vertex. Their component labels satisfy

$$
                         L_\beta(H)=R_\beta(H)
                         \quad\text{for every odd }\beta.
$$

When $N=K-1$, $|H|=K/4$ exactly. The strict pigeonhole argument no
longer applies; all results that need a fixed hub then retain that
condition explicitly.

## 2. Triangles and original obligation signatures

Substitute the acquired root diagonals, singleton point entries and
range-zero entries, retaining their scalar corrections. Combine symmetric
off-diagonal coordinates. Let $\Gamma$ be the graph of remaining
unknown unordered cell pairs, $B$ its binary incidence matrix, and
$x$ its unknown edge vector. The actual baseline is

$$
 Bx=d,\qquad p\cdot x=b.
$$

For each original safe obligation, write its **original** value as

$$
                  \kappa_N(D_i)=c_i+w_i\cdot x.
$$

Since the promise is the sum of all original $D_i$, its coefficient
is $p=\sum_i w_i$, with the corresponding corrected scalar $b$.
No projected right-hand side is substituted for an original value.

Suppose $s_i$ is nonsingleton and there is a nonsingleton full cell
$t_i\subseteq B_i$ such that $\{s_i,t_i\}$ is an unknown edge.
Section 1 supplies the other two edges of the actual triangle

$$
 z_i=\mathbf e_{\{s_i,t_i\}}+
     \mathbf e_{\{t_i,H\}}+\mathbf e_{\{H,s_i\}}.
$$

The three vertices are distinct: sources and targets are disjoint, and
$H$ belongs to neither. Each vertex occurs in two triangle edges, so
$Bz_i=0$. Moreover,

$$
                   w_j\cdot z_i=[j=i],
                   \qquad p\cdot z_i=1.
$$

To verify this from the ordered tensor $D_j$, first combine its two
orientations on each unordered edge. Both hub edges have coefficient
zero because $H$ is outside every source and window. On the remaining
edge, only $s_i$ can lie in a source mask, and it lies in precisely
$A_i$. The cell $t_i$ lies in $B_i$. Thus its coefficient is the
displayed Kronecker value, even when other window memberships are
present. Empty odd obligations have zero signature. Known-entry
corrections are constants and disappear when pairing with a homogeneous
edge perturbation.

For distinct labels $i,j$, the sum $z_i+z_j$ therefore satisfies

$$
 B(z_i+z_j)=0,\qquad p\cdot(z_i+z_j)=0,\qquad
 (w_\ell\cdot(z_i+z_j))_\ell=\mathbf e_i+\mathbf e_j.
$$

These are genuine cycle perturbations in the retained coordinate system,
not a second inverse permutation or another integer input.

## 3. An exact baseline classification

Let $J_0$ be the labels for which $w_i\ne0$, equivalently those whose
source/window rectangle contains an unknown edge. Each such label has
the triangle of Section 2. Their pair differences show that every local
relation read by the point-enriched baseline has equal coefficients on
all of $J_0$.

If $i\notin J_0$, the entire original $D_i$ is known, with value $c_i$.
On the semiprime promise the obligation vector is one-hot. Therefore:

* If one of these completely known obligations has value $1$, the
  one-hot candidate set is exactly that label.
* Otherwise the exact baseline one-hot candidate set is $J_0$.

For the second assertion, the true label must belong to $J_0$.
Adding its triangle and the triangle of any other label in $J_0$ to
the actual affine assignment preserves every baseline row and changes
the original obligation vector to the other one-hot vector. Thus no
local valued relation can exclude that other label. All labels outside
$J_0$ have their acquired unit-zero relation and are excluded.

This is a classification for the named full-cell baseline, not for an
arbitrary enriched row family. In particular, an unknown edge need not
have actual value $1$ for its label to survive the linear information
and one-hot promise.

## 4. Untouched triangles survive the complete alignment menu

Acquire the complete catalogue and its component templates on the
original full partition. Let $U$ be the nonsingleton cells with
$L_\beta(F)\ne R_\beta(F)$ for at least one acquired scale. The
movement-supported theorem says that every alignment diagonal and
polar, after the known-entry corrections, has zero alternating
coefficient on any unknown edge whose two endpoints lie outside $U$.

Call a label **protected** if it has a witness $t_i$ as in Section 2
and each of $s_i,t_i,H$ lies outside $U$. The hub requirement is
automatic when $N\le K-3$. Every alignment row then annihilates
$z_i$, and each protected pair $z_i+z_j$ is a homogeneous dual for
the complete baseline-plus-alignment menu.

Let $\mathcal L$ be its complete original-valued local relation family:
$(\lambda,v)\in\mathcal L$ means the menu certifies
$\sum_i\lambda_i\kappa_N(D_i)=v$. For any protected $i,j$,

$$
                      \lambda_i=\lambda_j
                      \quad ((\lambda,v)\in\mathcal L).
$$

Thus all protected labels have exactly the same relation signature.
The complete one-hot readout retains them all or excludes them all.
The result is valid for all target combinations, not only the currently
requested upper-child row. It retains the full outside cells and the
corrected original constants throughout.

## 5. Candidate mass and a necessary escape condition

Let $C$ be the sound candidate set before a central-cut trial. Its
retained cuts ensure that the new source labels refine $C$: each new
odd source mask is wholly inside or outside $C$. Intersect the trial's
one-hot candidates with these prior exclusions, as required by the
retained-cut interface. Let $I$ be any protected set of labels contained
in $C$, and define

$$
                  m(I)=\sum_{i\in I}|A_i|,
                  \qquad M=|C|.
$$

**If the actual factor label belongs to $I$**, soundness retains that
label, so the equal-signature property retains every label in $I$.
Consequently

$$
                            M'\ge m(I).
$$

In particular, $m(I)>2M/3$ prevents the useful acceptance event
$M'\le2M/3$. If every nonempty refined source label allowed by $C$
is protected, then $M'=M$: the complete alignment trial removes no
allowed candidate. Old excluded-label unit-zero rows also annihilate
the paired witnesses, whose obligation signatures are supported inside
$I$.

The true-label condition is essential for a proper protected subset.
If the true label lies elsewhere, the entire protected signature class
may be excluded. Its mass alone is not a lower bound on retained mass.

For an all-protected state, a useful trial must escape at least one
hypothesis: a relevant source/window edge becomes known through the
point or range information, the required source or window witness cells
are moved by the complete alignment family, or the menu acquires an
additional row that does not annihilate the paired triangles. The hub
itself cannot be moved when $N\le K-3$. A positive movement count
elsewhere is insufficient; it must affect the relevant witness geometry
or another surviving dual. Failure of this sufficient obstruction does
not itself prove useful gain.

The conditions are acquired from the existing full-cell range tests and
complete component labels; no factoring oracle is used to establish
that all allowed labels are protected. The conditional subset conclusion
does use the specified location of the true label and must not be turned
into an unconditional fixed-input success-probability claim. This gives
a concrete target for a gain analysis of the accepted-mass policy while
leaving its actual useful-acceptance law open.
