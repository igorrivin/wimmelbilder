# Checked finite arithmetic for the random balanced cuts

[RandomBalancedCut](../formalization/Wimmelbilder/RandomBalancedCut.lean)
formalizes the finite cut sets used in
[random-balanced-cut-path](random-balanced-cut-path.md). It is registered
in the cached checker and the umbrella. The pinned checker verified the
new module and umbrella without a dependency build or numerical run.
The printed axioms are only `propext`, `Classical.choice`, and `Quot.sound`.

## 1. The exact integer cut set

The definition is

$$
 \mathcal C_m=\{c\in\mathbb N:(m+2)\mathbin{\mathrm{div}}3
                         \le c\le(2m)\mathbin{\mathrm{div}}3\}.
$$

For m≥2 this is the intended interval from ceil(m/3) to floor(2m/3).
The checked statements give:

- its exact cardinality K=floor(2m/3)+1−ceil(m/3), with natural
  subtraction only after adding one to the upper endpoint;
- K_(3q)=q+1, K_(3q+1)=q, and K_(3q+2)=q+1;
- m≤4K and nonemptiness for m≥2;
- for every admissible cut, both c and m−c lie between one and
  floor(2m/3), and are strictly smaller than m.

These are `balanced_cut_card`, the three remainder-case theorems,
`balanced_cut_card_quarter`, `balanced_cut_nonempty`, and
`balanced_cut_child_bounds`. The local child bounds imply the ordinary
logarithmic-height argument. The logarithm and a randomized tree
construction are not formalized by this module.

## 2. Crossing cardinality and finite double counting

For supplied local first and last occurrences f,l, define the crossing
subset by f<c≤l. The checked identity is

$$
 \mathcal C_m\cap\{f<c\le l\}
 =\{\max(\lceil m/3\rceil,f+1),\ldots,
                         \min(\lfloor2m/3\rfloor,l)\}.
$$

The exact natural cardinality is

$$
 \bigl(\min(\lfloor2m/3\rfloor,l)+1\bigr)
                     -\max(\lceil m/3\rceil,f+1).
$$

In this displayed expression the subtraction is truncated natural
subtraction. Its placement matters for an empty interval: subtracting
before adding one would give the wrong answer. `crossing_cuts_eq_interval`
and `crossing_cut_card` prove these equalities. The crossing count C is
at most K and at most l−f, and the checked division-free bound is

$$
                         mC\le4(l-f)K.
$$

Thus for m≥2, dividing by positive mK gives C/K≤4(l−f)/m; C≤K gives
the additional bound one. No assumption f≤l is needed in the finite
statements. An absent variable must still be represented separately by
zero incidence, rather than by invented endpoints.

Finally, `balanced_cut_weighted_double_count` checks

$$
 \sum_{c\in\mathcal C_m}\sum_i w_i[f_i<c\le l_i]
       =\sum_iw_i\,|\{c\in\mathcal C_m:f_i<c\le l_i\}|,
$$

for arbitrary supplied finite labels and natural weights. Division by K
is the ordinary uniform finite-average formula. The identity does not
assume independent crossings. Acquiring valid local extrema, the random
bit sampler, its rejection caps, and conditional probability over an
adaptive tree are outside the formal statement.

The shared coefficient scope is also different from a padded domain of
protected coordinates. The latter may include protected bits absent from
all coefficients; this finite crossing count does not silently add them.

## 3. A separate exact closure target

The incidence expectation is a public geometric statistic, not a term-size
recurrence. A concrete stronger closure is available for the comparator
kernels discussed in [comparator-chain amalgamation](comparator-chain-amalgamation.md):

$$
 H_a(u,w)=[u\le w][((w-u)\mathbin{\&}a)=0],\qquad 0\le a<2^k.
$$

Their exact F₂ matrix product is H_a H_b=H_((a+b+1) mod 2^k).
Thus a legal unpinned chain join updates a k-bit parameter instead of
expanding the intermediate word or an affine XOR list. This is an actual
compositional representation invariant for that supplied family. It does
not follow merely from the random-cut crossing law.

[ComparatorBorrow](../formalization/Wimmelbilder/ComparatorBorrow.lean)
checks the deterministic local subtraction row, uniqueness of its two bit
outputs, its arbitrary-length natural telescope, and the final-borrow
comparison condition under explicit bounds. The matrix/binomial closure
is an ordinary proof in the linked note, not a Lean claim here.
The extension to a fixed number of pinned internal words is proved in
[comparator-chain-pins](comparator-chain-pins.md), with acquisition cost
and retained endpoint coupling explicit. Neither closure asserts that
all arithmetic carry messages belong to this comparator family.
