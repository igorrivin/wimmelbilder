# Target-directed sampling from a public scaling chain

The [constant-geometry descent](constant-geometry-template-descent.md)
needs a useful template at each retained factor interval. A long list of
powers of one scale does not supply that law merely because the coordinate
dimension is constant. This note gives a sufficient, target-directed
sampling law and separates it from two elementary root-support tests.
There is no numerical experiment or general arithmetic coverage claim.

## 1. One hidden endpoint seed is sufficient

Fix a retained true-class interval and public affine overlay data with
fixed base-cell count $e$ and overlay count $k$. Let $y_*$ be one endpoint
seed, whose existence may be used in a proof without knowing how to find
it. Its actual ordered coefficient space embeds in $V=\mathbb F_2^D$,
where $D=(e2^k)^2$. Absent labels have zero coordinates. Let $B\subseteq V$
be the known baseline span, $t\in V$ the requested safe median target, and
$R_a\subseteq V$ the complete diagonal/polar row family at declared scale
$a$. The baseline and partition do not change when scales are added.
Unknown targets are not baseline equations.

For a binary vector $z$, write $\langle v,z\rangle$ for the ordinary
coordinate pairing. The baseline target duals are

$$
 \mathcal Z_t=\{z:\langle B,z\rangle=0,\ \langle t,z\rangle=1\}.
$$

A scale **hits** $z$ when some actual row $r\in R_a$ has
$\langle r,z\rangle=1$. Let $\mu$ be a publicly sampled distribution on
odd scales. The sufficient arithmetic premise at this one seed is

$$
 \Pr_{a\sim\mu}\{a\text{ hits }z\}\ge\varepsilon>0
 \quad\text{for every }z\in\mathcal Z_t.
$$

This is stronger than saying that every dual is hit somewhere in the
support. It does not require a useful endpoint seed to occupy a positive
fraction of the endpoint domain. The same $y_*$ must work for all these
duals and all draws in one trial; allowing a different endpoint witness
for each dual would not prove the conclusion.

Draw $m$ fresh scales from $\mu$. For each fixed $z$, the probability that
all draws miss it is at most $(1-\varepsilon)^m$. Finite-dimensional
duality and a union bound give

$$
 \Pr\!\left\{t\notin B+\sum_{i=1}^m\mathrm{span}(R_{a_i})\right\}
 \le |\mathcal Z_t|(1-\varepsilon)^m
 \le 2^D e^{-\varepsilon m}.
$$

No independence between different dual events is used. In particular,
$m\ge(D\log2+\log(1/\delta))/\varepsilon$ gives failure at most $\delta$.
The formula also holds when $\mathcal Z_t$ is empty, in which case the
target was already in the baseline.

## 2. A sequential rank bound gives a constant-success trial

The same premise yields a useful expectation bound without enumerating
the duals. After $j$ draws let

$$
 L_j=B+\sum_{i=1}^j\mathrm{span}(R_{a_i}),
 \qquad \tau=\inf\{j:t\in L_j\}.
$$

Before stopping, finite duality supplies some $z_j$ annihilating $L_j$
with $\langle t,z_j\rangle=1$. Choose it only for the analysis. It belongs
to $\mathcal Z_t$. Conditional on all previous draws, the next fresh scale
hits this vector with probability at least $\varepsilon$. Such a hit adds
a row outside $L_j$ and strictly increases its dimension. There can be at
most $D$ such increases before the target is known. For every horizon $T$,
the expected number of increases while active is therefore at least
$\varepsilon\mathbb E\min(T,\tau)$ and at most $D$. Hence

$$
 \mathbb E\tau\le D/\varepsilon,
 \qquad
 \Pr\{\tau>m\}\le\frac{D}{\varepsilon m}.
$$

Thus $m\ge2D/\varepsilon$ suffices for success at least one half. The
sampler never computes $z_j$, $L_j$ or $y_*$: it may acquire the whole
public list first. The argument is about that list's eventual span. The
more precise bound replaces $D$ by the available dimension above $B$.

On success, the list has a nonempty GOOD endpoint pool, because $y_*$
belongs to it. The [endpoint compiler](fixed-template-endpoint-seed-compilation.md)
then finds a readable seed and acquires its valued certificate. Its
growing-list existence/search theorem applies to this explicit list at
fixed $e,k$, with at most $O((m+1)^D)$ subset tests. It need not recover
the hidden witness or sample the union of the subsets' good pools.

Consequently, a publicly justified inverse-polynomial $\varepsilon$
at one hidden endpoint seed per reached interval yields a constant useful
template probability using a polynomial scale list. Sampling, unsuccessful
compilations, root constants, certificate work and the polynomial dependence
on $m$ all belong in the trial cost. The arithmetic premise remains unproved.
A lower bound covering a different retained-history policy cannot be
substituted for it.

The hidden fixed seed is a sufficient device, not a necessary coverage
condition. The actual success event for the sampled list is

$$
 \exists y\ \forall z\in\mathcal Z_t(y)\ \exists i:
       a_i\text{ hits }z\text{ at }y.
$$

The compiler chooses its successful endpoint after seeing the scale list.
This event can be common even when each fixed seed succeeds rarely, because
different lists may require different seeds. A direct probability law for
this existential event is another valid route. It need not imply the
single-witness lower bound used above.

## 3. What a single cyclic chain does and does not supply

Let $K=2^n$, $n\ge4$, and $H=\langle\beta\rangle$ in the odd units.
Its order is a power of two. Successive squaring determines the order in
polynomial bit work; a fixed-length binary exponent samples $H$ exactly
uniformly, and modular powering acquires the scale. These operations do
not enumerate $H$. The sampled scales are fixed coefficients during each
endpoint compilation. Treating their exponents or multipliers as additional
endpoint variables would require a different encoding.

At a fixed seed there are only finitely many labelled component partitions
of the $2E$ left/right atom vertices, and the coefficient rows are determined
by these partitions. There are at most the Bell number of $2E$ possibilities
and at most $D$ strict span increases. Neither bound controls the exponents
at which new patterns occur. A polynomial initial segment of powers can
miss a necessary pattern even though the entire cyclic group contains it.

If the full chain already reads the target, every target dual is hit by
at least one scale. Uniform sampling then gives only
$\varepsilon\ge1/|H|$ without further arithmetic information. That may be
exponentially small. For the single-witness route, the needed strengthening
is a lower bound on the fraction of chain scales separating each target
dual at that same seed; adaptive-seed coverage remains a separate option.

There is also an exact root-support restriction. A diagonal at scale $a$
uses roots of $ax^2=N\pmod K$. Every odd square is $1\pmod8$.
For $N\equiv7\pmod8$, powers of $3$ have residues $1,3$ and powers of
$5$ have residues $1,5$ modulo eight. Both chains therefore have zero
scaled-root constants at every scale.

More generally, a cyclic chain can hit a scale $7\pmod8$ only if its
generator is itself $7\pmod8$. Then $\beta^2\equiv1\pmod{16}$, and
successive squaring gives $\beta^{2^{n-3}}=1\pmod K$. At most
$2^{n-4}$ chain elements have residue seven. Each root-bearing scale has
exactly four odd roots; distinct scales have disjoint root sets because
$a=Nx^{-2}\pmod K$ is uniquely determined by $x$. Thus when
$N\equiv7\pmod8$, any one cyclic chain exposes at most

$$
 4\,2^{n-4}=K/4
$$

source points through these diagonal constants, at most half the odd
domain. The four-root fact follows from the usual two-adic square-root
classification: the roots of an odd square are $\pm x$ and
$\pm x+K/2$. This support count is not a full-menu obstruction. Margins,
the known promise, range zeros and zero-valued alignment rows may still
combine to read a target. Zero root constants alone do not decide GOOD.

## 4. Two concrete scale families avoid parts of that defect

For every odd $N$, consider the coset family

$$
 a_j=N25^j\pmod K,
 \qquad 0\le j<2^{n-3}.
$$

The identity $v_2(25^{2^j}-1)=j+3$ follows by squaring a number
$1+2^{j+3}u$ with $u$ odd. Hence $25$ generates the full square
subgroup, of size $2^{n-3}$. This family is exactly $N$ times that subgroup,
so every scale is root-bearing. Its roots are
$\pm5^{-j}$ and $\pm5^{-j}+K/2$. Every odd point occurs at exactly one
scale. A uniform exponent therefore samples root sets of size four without
any missing residue class or group enumeration.

This is a coset of a cyclic subgroup, not generally a cyclic subgroup
containing the identity. It fits Sections 1–2 unchanged. Full root support
still gives no target-hit bound: the aligned domain
$U\cap T_{a_j}^{-1}U$ can be too small, and root-bearing scales omit other
zero-valued rows that a structural certificate might need.

A different small deterministic proposal is

$$
 \{1,-1\}\ \cup
 \{\,\pm5^{2^j}:0\le j\le n-3\,\}.
$$

It has $O(n)$ elements and includes all four odd residue classes modulo
eight. It therefore contains root-bearing scales for every odd $N$, but
its roots cover only $O(n)$ source points. These scales generate the unit
group under multiplication; that does not mean their acquired alignment
rows generate the rows of every product scale. The atom-function space
need not be invariant under intermediate transports. The complete target
span must still be checked, or a separate transport-closure lemma proved.

For either family, one sufficient next theorem would establish the hit
inequality of Section 1 for every target dual at one legal endpoint seed
for each reached median interval. For the deterministic list, hitting every
such dual is the exact target-span criterion; a uniform distribution on a
polynomial list would then have inverse-polynomial hit probability.
The [full negation-menu obstruction](negation-closed-median-menu-obstruction.md)
shows why a specified small subgroup can fail even with its complete
component rows. Its involutive argument does not extend automatically to
long powers of $3$ or $5$. Neither generator coverage, root coverage nor
finite-dimensional saturation supplies the missing arithmetic lemma.

## 5. Checked finite duality and event cover

[`FiniteBinaryDualHitting`](finite-binary-dual-hitting-formalization.md)
checks the finite core used in Section 1. Actual coordinate elimination
constructs a separator for a target outside a subspace; its coordinate-unit
values give an actual binary dot-product witness. The source proves the
baseline witness count at most $2^D$ and the exact equivalence between target
readability and hitting every witness with an actual row of a selected scale.
It then derives a finite weighted unreadability bound $2^D\delta$ from
per-witness survival masses bounded by $\delta$, using the existing finite
union theorem. The iid estimate $\delta=(1-\varepsilon)^m$, sequential rank
expectation, scale arithmetic, endpoint compilation and runtime remain
ordinary arguments with the hypotheses stated above.

## 6. Uniform scales can be too sparse for a fixed interval seed

Fix an endpoint seed whose full physical partition has $E$ interval cells,
after splitting wrapped intervals and including gaps. The
[complete interval catalogue](sparse-complete-alignment-acquisition.md)
contains at most $4E^2$ raw candidate scales. Outside its deduplicated set
$\mathrm{Cat}$, the aligned domain is exactly $\mathrm{span}\{1\}$.
The only diagonal is $1\otimes1$, already the sum of the whole-leg margin
rows, and all constant polars vanish. Thus an outside scale cannot hit any
baseline-annihilating target witness.

For a nonempty finite scale set $H$, uniform sampling gives, for every such
witness $z$,

$$
 \Pr_{\beta\sim\mathrm{Unif}(H)}
       \{\text{some scale-}\beta\text{ row hits }z\}
 \le\frac{|\mathrm{Cat}\cap H|}{|H|}
 \le\frac{4E^2}{|H|}.
$$

When the target is not already in the baseline, its witness set is
nonempty. A proposed common lower bound $\varepsilon$ for this fixed seed
must therefore obey that upper bound. Constant or polynomial $E$ and an
exponentially large uniform chain cannot by themselves provide the desired
inverse-polynomial hit law. Already-readable seeds need no hitting law.

This is a fixed-seed, fixed-interval-partition statement. It does not bound
the event that some endpoint seed works after a sampled scale list, nor a
nonuniform sampler directed toward an acquired catalogue. Boolean overlay
atoms can have exponentially many physical interval runs even with few
labels; their label count cannot be substituted for $E$ here. This gives a
specific reason to investigate compressed large multipliers or a paid,
catalogue-directed public scale law, without claiming that either ensures
useful original-query gain. A known public partition has an acquired
catalogue, but the catalogue of an unknown witness seed $y_*$ depends on
that seed. It cannot be supplied before endpoint selection for free.
Joint endpoint/scale design needs a further acquisition argument; directly
controlling the adaptive event that some seed succeeds remains a distinct
alternative to the sufficient fixed-hidden-seed hit law.
