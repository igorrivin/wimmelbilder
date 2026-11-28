# Compiling endpoint seeds with bounded-size atom stars

The [fixed-template endpoint compiler](fixed-template-endpoint-seed-compilation.md)
can include more than a fixed public point baseline. For any **fixed**
integer $c\ge1$, it can identify every seed-dependent atom of size at most
$c$ and include all its whole-atom star rows in the structural readout
test. After selecting a seed, those rows' actual values are acquired by
enumerating at most $c$ points per admitted atom and evaluating their
inverse partners.

This is a separate ordinary extension of that theorem. It does not change
the published restricted menu, any source, or the sealed numerical protocol.
The case $c=1$ gives adaptive singleton stars. No useful-template existence
law is asserted.

## 1. A constant number of ordered witnesses detects large atoms

Retain the original setup: $K=2^n$, $P=K/2$, a fixed $e$-cell interval
partition preserving the original safe queries, $k$ fixed affine predicates,
and endpoint seed

$$
 y=(L_1,U_1,\ldots,L_k,U_k),\qquad
 0\le L_j\le U_j\le P.
$$

The normalized affine coefficients $a_j,b_j$ are fixed with respect to the
seed and have $O(n)$ bits. Potential atom labels are
$\alpha=(i,\varepsilon)$, with $E_*=e2^k$ possibilities. Write
$A_\alpha(y)$ for the actual atom in odd-index coordinates and
$X_\alpha(y)=\{2u+1:u\in A_\alpha(y)\}$ for its physical odd lift.

For a fixed positive integer $s$, define the positive flag

$$
 \mathrm{MANY}_{\alpha,s}
 =\{y:|A_\alpha(y)|\ge s\}.
$$

It has the exact ordered-witness description

$$
 \exists\,0\le u_1<\cdots<u_s<P:
       u_t\in A_\alpha(y)\quad(1\le t\le s).
$$

The ordering is important: repeated witnesses cannot falsely certify a
large atom. For each $u_t$ and each predicate, use its true interval band
or one of the two false bands $[0,L_j)$ and $[U_j,P)$. For a selected
branch, introduce quotients $z_{t,j}$ and impose

$$
 Pz_{t,j}+\ell_{t,j}(y)
     \le a_j u_t+b_j
     \le Pz_{t,j}+r_{t,j}(y)-1.
$$

Add the fixed base-interval constraints on each $u_t$, the seed bounds,
$u_t+1\le u_{t+1}$, and valid quotient bounds $0\le z_{t,j}\le P$.
Every inequality is linear in the seed and witness variables. The total
dimension is

$$
                         2k+s(k+1).
$$

There are at most $2^{ks}$ complement branches. At fixed $k,s$, this is a
constant number of explicitly bounded polytopes with $O_{k,s}(n)$ input
bits. Project each integer-point set onto the seed coordinates and take
their set union. Projection removes the multiplicity from different
ordered witness tuples; ordinary addition of their generating functions
would not do so.

The actual quotient uniqueness comes from
[the finite overlay quotient graph](fixed-overlay-quotient-count-formalization.md).
The polynomial image-set and finite Boolean operations use the same
primary Barvinok–Woods Theorem 1.7 and Corollary 3.7 as the original compiler.
[Primary source](https://www2.oberlin.edu/faculty/kwoods/research/gf-jams.pdf).

For $s=c+1$, the dimension is $2k+(c+1)(k+1)$. Define the finite seed set

$$
 \mathrm{SMALL}_{\alpha,c}
   =\mathrm{MANY}_{\alpha,1}\setminus\mathrm{MANY}_{\alpha,c+1}.
$$

It is exactly $1\le|A_\alpha(y)|\le c$. In particular, singleton flags
use two ordered witnesses and total dimension **$4k+2$**. All negation is
performed after positive projection, relative to the finite seed universe.
There is no projection of an arbitrary complemented generating function.

## 2. Structural star coefficients need no inverse-partner flags

Augment each fixed flag pattern by these SMALL flags. There are still
only constantly many flags when $e,k,c$ and the declared scale count are
fixed. For every present atom $\alpha$ whose SMALL flag holds, add

$$
 \mathbf1_{X_\alpha}\otimes\mathbf1_{X_\gamma},
 \qquad
 \mathbf1_{X_\gamma}\otimes\mathbf1_{X_\alpha}
 \quad\text{for every present atom }\gamma.
$$

These are the **whole-atom** star rows in the existing coordinate space.
Their coefficient vectors are fixed unit tensor coordinates once the atom
labels and SMALL flags are fixed. Their coefficients do not depend on
which physical points are in the small atom, or where those points' inverse
partners lie. No individual point feature is silently inserted into the
partition, and the original safe query labels are unchanged.

The structural GOOD test can therefore include these rows before their
right-hand sides have been computed. As in the original theorem, only the
valid promise and previously certified local relations are known input
equations; requested targets remain outside the known-row matrix. The
test uses coefficient membership, not an unknown kernel value.

For every fixed flag pattern, build the complete declared-scale component
menu, append the indicated star coefficients, and run the finite binary
span test. Boolean union of its successful pattern sets produces the exact
good seed pool for this enlarged menu. The polynomial degree and constants
can depend on $e,k,m,c$.

## 3. Acquire all actual star values after selecting a seed

For a selected seed, exact atom counting confirms each admitted small atom's
cardinality $a\le c$. Enumerate its points by ranks $0,\ldots,a-1$.
Each rank is found by binary search using the clipped count

$$
                         |A_\alpha\cap[0,t)|.
$$

Every clipped count uses the same original atom description with one fresh
interval bound, and the fixed-overlay counting reduction. It needs
$O(\log(P+1))$ queries per point, hence $O(c\log(P+1))$ per small atom.
No scan of the odd domain or a multiplier's many preimage runs occurs.

For an acquired index $u$, put $x=2u+1$ and compute the canonical odd partner

$$
                         v=Nx^{-1}\pmod K.
$$

Locate $v$ in the actual full atom partition by its base label and predicate
values. Increment the corresponding target-atom parity. This gives, for all
$\gamma$,

$$
 \kappa_N(\mathbf1_{X_\alpha},\mathbf1_{X_\gamma})
  =\sum_{x\in X_\alpha}
      [Nx^{-1}\bmod K\in X_\gamma]\pmod2.
$$

The reciprocal map on physical odd points is an involution, so the transposed star has
the same value. All inversions, memberships, parity-table initialization,
coefficient/provenance operations and returned certificates are paid.
The work is polynomial at fixed $c,e,k$. These values are truthful for odd
$N$ independently of any conditional factor-in-class promise.

The inverse operation is performed on acquired numerical points **after**
seed selection. Its dependence on the endpoints is not encoded as a
bilinear constraint in the seed polytope. This is why singleton and
bounded-size stars can be added even though general inverse-kernel
rectangle counting is not supplied by this theorem.

After all required values are acquired, certified elimination produces the
target's actual valued certificate. An inconsistent conditional class still
requires the separate verified refutation interpretation; arbitrary errors
or resource exits are not class exclusions.

## 4. Counting, unranking and growing scale lists retain their scope

The enlarged GOOD generating function still has fixed denominator index.
Seed prefix-count queries intersect the **original compiled function** with
one fresh axis-aligned prefix box and then specialize. They do not intersect
the previous query's output recursively. Thus the $O(k\log(P+1))$
bisection steps do not cause denominator-index growth. Exact counting,
rank/unrank and uniform-rank sampling have the same scope as in the original
compiler, with the enlarged fixed constants.

For a growing explicit scale list and fixed $e,k,c$, the bounded-scale
witness theorem still gives polynomial existence/search. At a particular
seed, its small-atom stars are part of a baseline independent of which
scales are selected. At most $E_*^2$ actual supplying scales preserve the
needed added span. Enumerating those scale subsets and applying the fixed
compiler finds a good seed whenever one exists in the full supplied list.
This does not give an exact count or uniform sample from the union of all
successful subsets when the list grows.

The cardinality threshold $c$ is fixed here. Letting it grow with $n$ grows
the witness dimension, so the fixed-dimensional theorem gives no uniform
polynomial guarantee. Seed-dependent refined product-range zeros remain
outside this extension: their extrema/products require a different encoding.
The declared-scale completeness, all outside coordinates and actual
right-hand-side acquisition remain unchanged. No template-coverage law,
practical implementation or numerical gain follows solely from the extra
SMALL flags.

## 5. A smaller supplying-scale exponent from the baseline quotient

The ordered coordinate bound $E_*^2$ is sufficient but unnecessarily large
for this menu. At a fixed seed, substitute ordinary symmetry, root diagonals,
the inherited coordinate zeros and every acquired small-atom star entry.
The remaining unordered coordinates are the edges of a simple graph
$\Gamma$ on the $E$ present atom labels. Keep isolated vertices. Whole-leg
marginals give its incidence row space, of rank $E-c_\Gamma$, where
$c_\Gamma$ counts all connected components. Its residual cycle dimension is

$$
 d_\Gamma=|\mathrm{Edges}(\Gamma)|-E+c_\Gamma.
$$

A spanning forest gives actual coordinates for this quotient, as in the
[baseline cycle criterion](prefix-baseline-cycle-criterion.md). If the
count-one promise is independent of the incidence rows, let $\delta=1$;
otherwise let $\delta=0$. Further previously certified relations can reduce
the quotient dimension again. Thus its actual dimension $d$ satisfies

$$
                 0\le d\le d_\Gamma-\delta.
$$

Apply the bounded supplying-scale witness to the **images** of alignment
rows in this quotient. At most $d$ declared scales preserve the entire
added span modulo the known baseline. Their actual rows and values still
require acquisition; passing to the quotient does not discard scalar
corrections or grant an unknown target as a baseline row.

For $E\ge1$, every simple graph's cycle space embeds in that of the complete
graph on the same vertices. Hence the uniform bound is

$$
 d\le d_\Gamma\le\frac{(E-1)(E-2)}2
                  \le\frac{(E_*-1)(E_*-2)}2.
$$

The bound is zero for $E=1,2$. An empty edge set has $c_\Gamma=E$ and
$d_\Gamma=0$; disconnected graphs and point-star-isolated vertices therefore
need no special positive-rank assumption. The subtraction of one for the
promise is valid only on patterns where that promise is independent.

For a growing scale list, the baseline graph depends only on the constant
presence/SMALL flags and inherited base data, not on which scales are kept.
One may enumerate these constant many baseline patterns, restrict the seed
universe to each pattern, and use its own $d$ as the subset-size bound.
Alternatively the displayed uniform bound replaces $E_*^2$ in the earlier
$O((m+1)^D)$ existence/search enumeration. This improves a fixed polynomial
exponent; it supplies neither useful-template coverage nor a full-union
counting theorem when $m$ grows.
