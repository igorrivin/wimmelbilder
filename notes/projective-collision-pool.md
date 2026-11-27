# Projective collision pools: exact probability and shared readout

Let $N=pq$ for distinct odd primes, $p<q$. The exact public projective
sampler from [the subgroup note](subgroup-image-critical-path.md) produces
independent uniform points in
\[
\mathbb P^1(\mathbb Z/N\mathbb Z)
 \cong\mathbb P^1(\mathbb F_p)\times\mathbb P^1(\mathbb F_q).
\]
Write $a=p+1$, $b=q+1$, and $I=ab$. The primes enter the proof of the law;
they are not inputs to the sampler or determinant gcd readout.

## 1. Lean statement first: the equality partitions

For any two lists $x_i\in A$, $y_i\in B$, the checked module
[EqualityPartition](../formalization/Wimmelbilder/EqualityPartition.lean)
proves the equivalence
\[
\begin{split}
&\text{no pair agrees in exactly one coordinate}\\
&\quad\Longleftrightarrow
 (\forall i,j,\ x_i=x_j\ \Longleftrightarrow\ y_i=y_j)\\
&\quad\Longleftrightarrow
 \text{there is a bijection of occupied images carrying every }x_i\text{ to }y_i.
\end{split}                                                   \tag{1}
\]
It also characterizes (1) by injectivity of both coordinate projections
from the occupied paired support. The statement requires neither finite
types nor a sampling law. The counting and complexity consequences below
are ordinary proofs, not assertions about what this Lean module checks.

For primitive representatives $(u_i,v_i)$ of projective points, put
\[
\Delta_{ij}=u_iv_j-u_jv_i\pmod N.
\]
Over each residue field, two nonzero vectors have zero determinant exactly
when their projective points agree. Therefore
$1<\gcd(\Delta_{ij},N)<N$ holds exactly when the local equality relations
differ on that pair. Equality at both primes gives gcd $N$, not a factor.
Unit rescaling of either representative does not change this gcd.

## 2. Exact law, including whole-modulus coincidences

For $m$ independent uniform points, let $F_m$ be the probability that no
pair gives a proper determinant gcd. Write $(a)_d=a(a-1)\cdots(a-d+1)$,
with $(a)_0=1$ and $(a)_d=0$ for $d>a$. Then
\[
\boxed{F_m=I^{-m}\sum_{d=0}^m {m\brace d}(a)_d(b)_d.}       \tag{2}
\]
Here ${m\brace d}$ counts partitions of the labeled index set into $d$
nonempty blocks; ${0\brace0}=1$.

By (1), a failing list has one common equality partition. For a partition
with $d$ blocks, assign distinct $p$-labels to the blocks in $(a)_d$ ways
and distinct $q$-labels in $(b)_d$ ways. There are ${m\brace d}$ such
partitions, out of $I^m$ equally likely paired lists. Repeated whole-modulus
points belong to the same block and are included in this count. No
independence of the $\binom m2$ pair events is assumed.

An integer recurrence avoids enumerating partitions. If $C_{m,d}$ counts
failing lists with $d$ occupied paired points, then
\[
C_{0,0}=1,\qquad
C_{m+1,d}=dC_{m,d}+(a-d+1)(b-d+1)C_{m,d-1}.               \tag{3}
\]
Restrict $0\le d\le\min(m,a,b)$ and take all other entries to be zero.
A new point either repeats one of the $d$ existing matched pairs, or uses
one unused label on each side. Equation (3) agrees with (2).

## 3. The exact sample order for this source law

One pair succeeds with probability
\[
s=\frac1a+\frac1b-\frac2{ab}.
\]
A union bound, valid despite pair dependence, gives
\[
1-F_m\le\min\left(1,\binom m2s\right).                  \tag{4}
\]
There is a useful lower bound with the same sample order:
\[
1-F_m\ge\left(1-\frac1b\right)
              \left(1-\frac{(a)_m}{a^m}\right).           \tag{5}
\]
To prove it, condition on the entire $p$-coordinate list. If there is a
collision, choose its first pair by a fixed index ordering using only
that list. The two $q$-coordinates of that pair are independent uniform
labels, even after this choice, and disagree with probability $1-1/b$.
The choice is a proof device, not an operation requiring knowledge of $p$;
the public all-pairs readout finds the resulting event.

For $m\le a$, the product bound $1-t\le e^{-t}$ implies
\[
\frac{(a)_m}{a^m}\le \exp\left(-\frac{m(m-1)}{2a}\right).
\]
For $m>a$ the left side is zero. Thus
$m=\lceil\sqrt{2a}\rceil+1$ gives success at least
$(1-1/b)(1-e^{-1})>1/2$, since $b\ge6$. Conversely $s\le2/a$,
so any fixed positive target success in (4) needs $m=\Omega(\sqrt a)$.
Consequently
\[
\boxed{m_{\rm constant\ success}=\Theta(\sqrt p).}       \tag{6}
\]
This holds also for unbalanced $p<q$. On balanced inputs it is
$\Theta(N^{1/4})$. Independent blocks amplify success in
$O(\sqrt p\log(1/\delta))$ total samples. Unknown $p$ need not be used
as a parameter: doubling block sizes gives expected $O(\sqrt p)$
samples. For example use independent blocks at each size; the lower
bound tends to $1-1/b\ge5/6$, so the expected geometrically increasing
tail is summable after the threshold. Repeated restarts are already
included; they do not turn (6) into a polynomial in $\log N$.

These are bounds for the specified independent uniform source and
pair-determinant event. They do not bound adaptive sources, other
invariants, or general factorization.

## 4. Removing the quadratic pair readout

The module [CollisionDerivative](../formalization/Wimmelbilder/CollisionDerivative.lean)
checks the derivative identity below over every commutative ring, even
with repeated indexed values, and proves its nonunit-difference corollary.
Deduplication, gcd refinement and algorithmic costs are ordinary proofs.

First consider an affine list $x_1,\ldots,x_m\in\mathbb Z/N\mathbb Z$.
Its corresponding projective representatives are $(x_i,1)$. Remove
duplicates modulo all of $N$ by sorting. This preserves the existence of
a proper pair gcd: copies have identical differences with every other
point, and the difference between copies gives gcd $N$ only. Let the
remaining distinct residues be $z_1,\ldots,z_r$ and form
\[
P(X)=\prod_{j=1}^r(X-z_j),\qquad
P'(z_i)=\prod_{j\ne i}(z_i-z_j).                          \tag{7}
\]
If all $\gcd(P'(z_i),N)=1$, no pair gives a factor. A proper one is already
a factor. If a derivative value instead has gcd $N$, at least one factor
in its product is nonunit. Form the scalar product tree for the $r-1$
differences from this selected $z_i$. Descend through a nonunit child,
returning any proper gcd encountered. Every leaf is nonzero modulo $N$
after deduplication, so the descent cannot end with gcd $N$ at a leaf.
It must find a proper factor. Constructing this last scalar tree needs
$O(r)$ modular multiplications and at most $O(\log(r+1))$ descent gcds.
It is required for at most one selected derivative value.

Thus the derivative readout detects exactly the same factor-existence
event as all affine pair gcds, including when different collisions make
a derivative vanish modulo both primes. Simply treating gcd $N$ as a
miss would be incorrect; $(0,p,q)$ is a small symbolic example.

The polynomial product tree and monic remainder tree evaluate (7) without
inverting any difference. Monic division is defined over this composite
ring. Fast division reverses the monic divisor to a series of constant
term one, whose reciprocal is obtained by the iteration
$h\mapsto h(2-fh)$ with successively doubled precision. This needs no
division by two and works in every commutative ring. At every tree level
the total degrees are $O(r)$.

Let $\mathcal M_N(r)$ bound multiplication of polynomials of length
$O(r)$ modulo $N$, including coefficient bit work, with the usual regular
growth and $\mathcal M_N(r)/r$ nondecreasing. Product/remainder trees
then give
\[
O\left(\mathcal M_N(r)\log(r+1)+r\,g(n)
                  +r\,\mu(n)+mn\log(m+1)\right)          \tag{8}
\]
bit work, where $n=\operatorname{bitlength}N$ and $g,\mu$ are scalar gcd
and modular multiplication costs. The final term covers deterministic
sorting. Coefficient trees use $O(rn\log(r+1))$ bits. This is an ordinary
algorithmic bound; the reference Python implementation uses sequential
deduplication and schoolbook polynomial primitives. Its quadratic
comparison bound is charged separately; it does not claim to attain
the sorting or fast multiplication bounds. The product/remainder method is standard; see the
[authors' account of multipoint complexity](https://cs.uwaterloo.ca/~eschost/publications/evalint.pdf)
and the [monic-ring implementation description](https://flintlib.org/doc/algorithms/polynomials/subproduct-tree.html).
The ring argument and the nonunit-descent requirement are explicit above.

For projective representatives $(u_i,v_i)$, first test $\gcd(v_i,N)$.
A proper gcd already succeeds. If it is $N$, primitivity makes the point
the common point at infinity; comparisons with affine points are units,
and comparisons with another such point vanish at both primes. Discard
these points. Otherwise normalize to $x_i=u_i/v_i$ and use (7). This
public extension may find a chart factor even when pair tests alone do
not; conditional on no chart exit it detects exactly the pair event.
It costs an additional $O(m)$ inversions/gcds. One may instead start
directly from independent uniform affine residues; equations (2)--(6)
then hold with $a=p$, $b=q$. Constant success remains $\Theta(\sqrt p)$;
the displayed threshold gives $(1-1/q)(1-e^{-1})>1/2$ for $q\ge5$.

The projective chart-plus-pair law is also exact. Its chart tests are
determinant comparisons with the fixed point at infinity. The common
equality partition's anchor block has prescribed labels; its other blocks
receive distinct unused labels. Therefore
\[
\Pr(\text{no chart or pair factor})
 =I^{-m}\sum_{d=0}^m {m+1\brace d+1}(a-1)_d(b-1)_d
 =F_{m+1}.                                                \tag{8a}
\]
The last equality extracts the initial $ab=I$ from the falling factorials
in (2). The optimized projective readout thus has success $1-F_{m+1}$
on $m$ accepted iid points.

Replacing affine all-pairs evaluation by this shared polynomial readout
removes the need for $\binom m2$ separate gcd operations and preserves
that affine event exactly. For the projective chart-plus-pair extension,
the chart-factor probability of each point is also
$s=(p+q)/I$. Hence the union bound
\[
\Pr(\text{chart or pair factor})\le
       \min\left(1,\left(m+\binom m2\right)s\right)
\]
still requires $\Omega(\sqrt p)$ samples for constant success; the pair
lower bound supplies the matching upper. This statement concerns the
accepted iid projective points; rejected raw sampler gcds are separate.
The output itself contains $\Theta(mn)$ bits if the sample is retained,
and every explicit readout must acquire its points. A polynomial-size
pool therefore still needs a different source law or a different event
to establish inverse-polynomial success on all balanced inputs.

## 5. A quantitative interface for a changed source law

The local coordinates of a new source need not be independent or uniform.
Let $\pi_{xy}$ be any joint distribution on finite local label sets, with
marginals $\alpha_x=\sum_y\pi_{xy}$ and $\beta_y=\sum_x\pi_{xy}$.
Draw the paired samples independently from this joint law. The chance
that a fresh point disagrees in exactly one equality test with $(x,y)$ is
\[
h(x,y)=\alpha_x+\beta_y-2\pi_{xy}.
\]
Consequently the exact pair success and overlapping-pair success are
\[
s=\sum_x\alpha_x^2+\sum_y\beta_y^2-2\sum_{x,y}\pi_{xy}^2,
\qquad r=\sum_{x,y}\pi_{xy}h(x,y)^2.                       \tag{9}
\]
The formula for $r$ conditions on the shared point; the other two samples
are independent after that conditioning. Let $Z$ count successful
unordered pairs in a pool of $m$ samples. Separating identical,
overlapping and disjoint edge pairs gives
\[
\begin{split}
\mathbb EZ&=\binom m2s,\\
\mathbb EZ^2&=\binom m2s+6\binom m3r+6\binom m4s^2.
\end{split}                                                \tag{10}
\]
For $s>0$ and $m\ge2$, Cauchy--Schwarz yields the explicit bound
\[
\Pr(Z>0)\ge
\frac{\binom m2^2s^2}
 {\binom m2s+6\binom m3r+6\binom m4s^2}.                  \tag{11}
\]
These are finite-sum identities and an ordinary inequality, not yet
Lean-formalized. They allow dependence between the two local coordinates;
they require independent draws from the stated joint law. An adaptive
process must justify fresh conditional laws or use a different argument.

A rare shared source can defeat a naive square-root gain. For
$\pi_{00}=1-\varepsilon$, $\pi_{01}=\varepsilon$ and
$0<\varepsilon\le1/2$, the exact success probability is
\[
1-(1-\varepsilon)^m-\varepsilon^m,
\qquad s=2\varepsilon(1-\varepsilon),
\qquad r=\varepsilon(1-\varepsilon).
\]
Constant success needs $\Theta(1/\varepsilon)$ samples, whereas
$1/\sqrt{s}=\Theta(1/\sqrt\varepsilon)$. The overlap term in (10)
records this concentration. For a proposed new distribution, (9)--(11)
are concrete quantities to bound before attributing independent gain to
the quadratic number of comparisons.

There is also a precise polynomiality criterion within this iid pair
model. If each draw has polynomial expected cost, a public inverse-polynomial
lower bound on $s$ suffices by repeating disjoint pairs. Conversely,
inverse-polynomial success from a polynomial number of iid points requires
inverse-polynomial $s$, by the union bound $\Pr(Z>0)\le\binom m2s$.
Thus $r$ controls the efficiency of pooling, while the size of $s$ already
decides polynomiality for this specified event and source. This criterion
does not assume that $s$ itself can be evaluated without the factors;
an implementable algorithm needs a proved usable bound or an appropriate
schedule. Constructing a public source that meets it remains unresolved.

## 6. Checks and the next mathematical target

[projective_collision_pool.py](../code/projective_collision_pool.py)
checks the partition count, the dependence-safe bounds, and the monic
derivative readout against direct pair gcds on bounded models. The
[saved checks](../code/results/projective-collision-checks.json) include
29 ordinary and anchored partition models, each totaling 39,068 enumerated
label sequences, 12 named arithmetic controls, 4,384 exhaustive residue
lists, four resource guards and four malformed-input controls.

The [large controls](../code/results/projective-collision-large.json) use
32 predeclared affine residues at each of 2048 and 4096 bits. Both completed
without a factor; each used 1,711 coefficient products and 32 gcds. The
records retain input seeds, the source digest, output coefficients and
timings. These measure the reference readout on small explicit pools;
they cannot test the exponential pool size in (6). They are affine
samples, not samples of the whole projective line. All numerical records
remain outside the manuscript.

The next target is quantitative: construct a polynomial-cost correlated
source whose local equality partitions disagree with inverse-polynomial
probability in a polynomial-size pool, and prove its actual law. A
nonuniform or adaptively selected list is outside (2), so the displayed
bound is not a refutation of that target. A shared table alone changes
evaluation cost; a changed source must also change the proved event rate.
