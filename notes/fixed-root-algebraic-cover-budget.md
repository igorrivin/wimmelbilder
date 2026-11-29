# The degree budget of a complete cover of a fixed root collar

The [algebraic leaf resolver](algebraic-collar-leaf-search.md) acquires
degree-$D$ relations and uses them correctly. This note bounds the
degree budget needed to cover the **unchanged** candidate set of a
coarse root collar by such relations. It applies to arbitrary grouping,
not only consecutive slabs. It does not require a factoring algorithm
to cover every nuisance point, and is not a general factoring lower
bound.

## 1. A public square grid in the actual root

Let $N=pq$ be a distinct odd semiprime, $S=\lfloor\sqrt N\rfloor$,
and $T=2^{\mathrm{bitlength}(N)}>N$. Take a full dyadic root band
$[A,2A)$ with $A\ge512$ and $2A\le S$. Let $\mathcal C$ be its
actual integer candidates, with odd $P$ and $1\le Q<T$.
Both the endpoint-tangent root and the earlier midpoint-tangent root
contain the upper cap

$$
 A\le x<2A,\qquad N/x\le y\le U(x),
               \qquad U(x)=\frac{N(3A-x)}{2A^2}.
$$

Every retained lower tangent lies below $N/x$. The same invariant
also applies to any additional old tangent/secant masks whose source
intervals contain this whole root band; it does not assert that later
refinement masks retain the whole root cap.

Put $m=\lfloor A/256\rfloor\ge2$. Choose an odd integer $P_0$
within distance one of $3A/2-(m-1)$ and set

$$
 P_j=P_0+2j\quad(0\le j<m),\qquad
 Q_0=\lceil N/P_0\rceil+1.
$$

The extreme source columns are within distance $m$ of $3A/2$,
hence strictly inside the root band. The coarse-grid estimate gives

$$
\begin{aligned}
 U(P_{m-1})-N/P_0
 &\ge\frac{N\bigl(A^2-4m^2-64(m-1)A\bigr)}{32A^3}\\
 &\ge\frac{47m}{8}>m+1.
\end{aligned}
$$

For completeness, the first term comes from
$(P_0-A)(2A-P_0)\ge A^2/4-m^2$ and the secant's decrease across
the columns. The second inequality uses $A^2\ge256Am$,
$m^2\le Am$ and $N\ge A^2$.

Consequently the entire grid

$$
                \mathcal G=\{(P_j,Q_0+h):0\le j,h<m\}
$$

belongs to $\mathcal C$. Its top ordinate is less than
$U(P_{m-1})\le N/A<T$, and its bottom ordinate is positive.
The rectangle containing it is also inside the upper cap. In fact
every point of that rectangle has $PQ>N$, since
$P\ge P_0$ and $Q\ge Q_0>N/P_0$.

The parameters and rectangle corners have $O(\log N)$ bits and are
constructed by integer arithmetic. The argument does not enumerate
the $m^2$ grid points.

## 2. Every complete polynomial zero-cover pays total degree at least m

Let $\mathcal C\subseteq\bigcup_{i=1}^{B}E_i$. Suppose for each
$i$ there is a nonzero $F_i\in\mathbb Q[P,Q]$ of total degree $d_i$
vanishing on all candidates in $E_i$. Overlaps, arbitrary index sets,
empty pieces and nonconsecutive grouping are allowed. Empty pieces
may use the constant polynomial one.

The product $F=\prod_iF_i$ is nonzero, has degree $\sum_i d_i$,
and vanishes on $\mathcal G$: each grid point belongs to at least one
covered piece. A nonzero polynomial of total degree less than $m$
cannot vanish on an $m\times m$ Cartesian grid. Fixing a source value
would give a polynomial of degree less than $m$ with $m$ cofactor
roots; its coefficient polynomials then have $m$ distinct source
roots as well. Therefore

$$
                         \sum_{i=1}^{B}d_i\ge m.
$$

In particular, if all degrees are at most $D\ge1$, then

$$
                              BD\ge m.
$$

The actual grid evaluations, coefficient-degree bounds and both cover
budgets are [Lean-checked](grid-polynomial-cover-formalization.md).
The source uses nested polynomials over a field and proves the required
root count from linear factors. Placing this integer grid in the collar,
embedding its distinct coordinates into the rational field, and the
geometric and complexity consequences remain ordinary.

Each piece may first undergo its own invertible rational affine
coordinate change. Pulling its relation back preserves nonzeroness
and total degree, so the same proof applies. A noninvertible projection
whose pulled-back equation is the zero polynomial supplies no such
relation. Nonlinear substitutions must instead be charged by their
actual nonzero pulled-back degrees.

## 3. Consequences for the fixed-mask relation-cover parameter

Take $V$ to be the largest power of two at most $S$ and choose
$A=V/2$. For sufficiently large $N$, the preceding guards hold and
$A>\sqrt N/4$. Since $A\ge512$,

$$
                m=\lfloor A/256\rfloor\ge A/512
                       >\frac{\sqrt N}{2048}.
$$

Thus the consecutive-union parameter $B_D$ in the working algebraic
note satisfies

$$
                    B_D\ge\frac{m}{D}
                         >\frac{\sqrt N}{2048D}
$$

whenever the fixed slab family covers this whole unchanged root set.
The bound is stronger than needed for consecutive blocks: it holds
for any complete grouping into zero sets. If no such finite cover is
available, there is no successful complete relation cover to bound.

For a random choice of a complete cover, with the degree of every
piece bounded by the same public $D(n)$, its actual size $B$ satisfies
$\mathbb E B\ge m/D(n)$ for each fixed input. If a random slab family
covers the same root, its minimum feasible $B_D$ obeys this bound
pathwise and in expectation as well. A degree bound polynomial in
$n=\mathrm{bitlength}(N)$ therefore cannot give polynomial expected
cover size on this fixed old root.
More generally the expected total degree is at least $m$, even when
individual degrees are chosen adaptively.

This is a certificate budget. A compressed representation of a
very high-degree polynomial is not ruled out by degree alone; using
one would need its own acquisition and readout cost proof. The
existing monomial-moment resolver explicitly charges the numerical
degree and does not provide that compression.

Nor does the result strengthen the adaptive-tree bound automatically.
New collar masks can discard nuisance points from the old root, so
the final candidate sets need not cover $\mathcal C$. The earlier
[coarse-cap tree argument](coarse-collar-noncollinearity.md) follows
the cap on each current assigned interval instead; its hypotheses
and its $N^{1/4}$ scale are separate.

## 4. What a target-preserving alternative can change

The displayed grid is deliberately nontarget. Its bounding rectangle
has lower-left product greater than $N$, a public certificate that it
contains no factor pair. Deleting this rectangle is one acquired
geometric operation: represent the remaining polygon as a constant
number of disjoint polygon pieces, or subtract its acquired quadratic
character entry as a zero-target control at a no-alias projection.
The zero-cover proof no
longer applies to that particular deleted grid. This is a concrete
allowed escape from its premises, not a complete small-control cover
of the root collar.

Likewise, cancellation of an acquired signed aggregate need not assign
every nuisance point to a polynomial zero set. Such a construction
must still prove its actual target preservation, residual readout and
total fixed-input work. Merely allowing signs does not help if the
proposal still supplies a complete cover by low-degree zero sets.
The useful next operation must remove or cancel nuisance mass by an
independently priced arithmetic certificate, or find the factor without
completing that cover. No polynomial total construction is supplied
by the present degree-budget argument.
