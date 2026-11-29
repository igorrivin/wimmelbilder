# The direction-count scale and the rank estimate that matters

The occurrence of $n/\log n$ in the interleaved-source analysis
comes from inverting a height bound. It does not come from counting
prime labels, and does not give a useful-model probability.
Here $n=\lceil\log_2N\rceil$ is the input bit length.

## 1. The exact origin of the scale

The [repaired-source analysis](interleaved-gcd-repair-source.md#4-the-geometric-conditions-that-remain)
obtained the necessary conditions

$$
       N<D<T_k,\qquad T_k=96k^4(45k^4)^k
$$

for its then-considered complementary nonnegative completion.
The logarithm of the explicit threshold is

$$
 \log_2T_k
   =4k\log_2k+k\log_2 45+4\log_2k+\log_2 96.
$$

Thus $N<T_k$ implies

$$
                 n-1<4k\log_2k+O(k+\log k).
$$

More precisely, let $k_{\min}(n)$ be the least integer $k\ge3$
such that $T_k>2^{n-1}$. Then

$$
                    k_{\min}(n)\sim\frac{n}{4\log_2n}.
$$

To see the constant, substitute $k=c\,n/\log_2n$, with any
fixed $c>0$. Since
$\log_2k=\log_2n-\log_2\log_2n+\log_2c$, one obtains
$\log_2T_k/n\longrightarrow4c$. Monotonicity of $T_k$ then
gives the displayed asymptotic for its least qualifying integer.
Equivalently, when natural logarithms are used, the leading scale
is $(\ln2)n/(4\ln n)$. The variable being compared here is the
bit length $n$, not the numerical modulus $N$.

The numerical shape resembles a prime-counting scale because both
involve a logarithmic denominator. This calculation itself uses no
prime-counting estimate. In this source $k$ counts pairs of seed
coefficients; the helper or source labels need not be prime.

Moreover, the later
[integral-height exclusion](interleaved-integral-height-exclusion.md)
closes the natural complementary nonnegative family altogether.
Passing the old necessary height threshold therefore does not
open that family. The threshold explains the earlier scale; it
is no longer a sufficient source-design objective.

## 2. Count acquired seed relations, not labels

For one fresh batch of $s$ saved square-root fibers, acquire the
actual integer relations produced by the public models. Project
them to the original seed coordinates and compute their rational
row rank. The
[saturation theorem](saturated-seed-relation-basis.md)
acquires a primitive basis with actual annihilator witnesses.
It is this seed-image rank, rather than the number of helpers,
prime labels, models or algebraic units listed, that measures
available private-root directions.

For a finite public row menu, let $R_j$ be the rank after row $j$.
Start with $R_0=0$. Each additional row increases the rank by zero
or one, so the exact identity is

$$
              \mathbb E R_J
                    =\sum_{j=1}^J\Pr(R_j>R_{j-1}).
$$

A bounded adaptive stopping rule is handled by padding unused
slots with zero rows. No independence between the increments is
needed. Computing the rank is polynomial in the supplied matrices,
but acquiring those matrices and bounding the probabilities above
are separate arithmetic tasks. Having $J$ distinct labels, even
prime labels, proves no positive lower bound on any increment.

Across models that reuse one batch, the actual seed-image rows may
be pooled before saturation. After private readout has exposed
directions, the spent-parity-span conditioning rule in the same
note applies; a new basis does not create new private randomness.

## 3. The precise expected-work transfer

A complete proposal charges source generation, rejected models,
expanded data, relation acquisition, saturation and any readout.
Suppose its conditional mean work is at most $\mu$, uniformly
over reached histories. Let $R\in\{0,\ldots,s\}$ denote its
acquired seed-image rank, with the augmented score $R=s$ on
an early proper-factor exit. This convention does not assign an
uncomputed matrix a rank.

If fresh batches retain their full conditional private-root law
and $\mathbb E[R\mid\text{history}]\ge\eta>0$, the existing
[stateful relation readout](two-primary-relation-readout.md)
gives

$$
             \mathbb E[\text{total work}]
                         \le(n+2)\frac{s\mu}{\eta}.
$$

The stronger mean-surplus premise
$\mathbb E[R\mid\text{history}]\ge1+\delta$ gives the
single-batch alternative

$$
             \mathbb E[\text{total work}]
                         \le\frac{2(s-1)\mu}{\delta}.
$$

Neither bound assumes that work, rank and success are independent.
With polynomial $s,\mu$, the target
$\eta\ge n^{-O(\log^*n)}$ would give
$n^{O(\log^*n)}$ expected work. The height calculation in
Section 1 supplies no such rank estimate.

The current obstruction also rules out simply increasing separated
helper counts: the
[component target count](component-unit-seed-count.md)
proves the specified unit-resultant reducible interface empty for
even $s$, $h\ge s+1$, and nonconstant monic completions of degree
at most $2s+h+2$, including signed seed lifts and signed helper centers.
Those empty events cannot be used to assert positive rank drift.
An acquired alternative unit source must be assessed by its actual
projected relations and complete work, with a new arithmetic lower
bound on their mean. The logarithmic denominator alone provides
neither a construction nor that bound.
