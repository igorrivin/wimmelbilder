# A unique product-based candidate for exact mask alignment

[OddMaskAlignment.lean](../formalization/Wimmelbilder/OddMaskAlignment.lean)
checks a constructive algebraic improvement over merely knowing that an
odd-cardinality mask has at most one aligning scale. If the mask products
are supplied, a single formula extracts that candidate. Exact image
verification is still required, and acquiring the products of succinct
large masks is a separate algorithmic problem.

Let $G$ be a commutative group and let $A,B$ be finite subsets. Write
$L=|A|$, $p_A=\prod_{a\in A}a$, and $p_B=\prod_{b\in B}b$. For every
scale $c\in G$,

$$
                      \prod_{x\in cA}x=c^L p_A.
$$

Multiplication by $c$ is injective, so forming the finite image loses no
product factors. Hence an exact alignment $cA=B$ implies
$p_B/p_A=c^L$.

Supply a common exponent $P$ with $g^P=1$ for every $g\in G$, and
natural numbers $e,t$ satisfying

$$
                         Le=1+tP.
$$

Then $(c^L)^e=c^{1+tP}=c$, and every exact alignment must equal

$$
                         c_*=(p_B/p_A)^e.
$$

Consequently there is an exact alignment if and only if $c_*A=B$.
The product equation is a necessary condition; the module does not replace
the final set-equality test by product equality. Two exact aligning scales
are equal because both decode to the same $c_*$.

For odd units modulo $2^k$, one can ordinarily take $P=2^{k-1}$, the
group cardinality. An odd $L$ is coprime to $P$, so an inverse-exponent
certificate exists. When $P=1$, choose $e=1,t=L-1$; for $P>1$, choose
the positive inverse of $L$ modulo $P$. This dyadic specialization uses
ordinary group-exponent and integer arithmetic facts, not an additional
theorem in the new module. The checked hypotheses also apply to other
groups whenever the same certificate is supplied.

The five reported declarations are:

* `scaled_mask_product`: exact covariance of a finite image product;
* `power_decode_of_exponent_certificate`: the inverse-power identity,
  requiring only a monoid and the supplied element's annihilating power;
* `aligned_mask_product_decoder`: the formula for any exact aligning scale;
* `aligned_mask_scale_unique`: uniqueness under the common exponent;
* `exact_mask_alignment_iff_decoded_candidate`: existence reduces to
  verifying the one decoded candidate's image.

The source imports the cached finite-product library only. Its target and
the registered umbrella, now 118 modules, passed the pinned cached checker
with exit zero on the first run. The inverse-power theorem has no axioms;
the other four reports use only `propext`, `Classical.choice`, and
`Quot.sound`. No numerical observation or fresh dependency build occurred.

This formalizes the algebraic candidate extractor, not a complexity bound
for traversing a finite mask, computing its product from an interval-union
description, finding the exponent certificate, or verifying the image.
Those acquisition steps must be charged separately. It also does not
classify even-cardinality masks or imply that an arbitrary inverse
rectangle admits an exact alignment.
