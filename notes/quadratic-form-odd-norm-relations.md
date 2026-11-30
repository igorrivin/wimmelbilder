# Odd products of represented values

For a supplied finite list of values of one positive binary quadratic
form, we can decide in polynomial written work whether an odd number of
them has square product. A successful relation gives an explicit integer
point on the associated conic. Neither step requires factoring the
represented values.

This simplifies the relation search: additional integer factor records
are unnecessary for this particular decoder. The remaining acquisition
question is whether a specified point source supplies an odd relation
often enough. The calculations below do not assign it a success rate.

## The integral decoder

Write

$$
 Q(x,y)=a x^2+bxy+c y^2,
 \qquad a>0,\qquad D=b^2-4ac\lt 0.
$$

Supply nonzero integer vectors $`P_i=(x_i,y_i)`$, and put
$`q_i=Q(P_i)>0`$. Suppose a selected set has odd cardinality
$`2r+1`$ and

$$
                       \prod_i q_i=z^2.
$$

The positive integer $`z`$ is obtained by an exact square-root test.
Multiply the following pairs using integer arithmetic:

$$
 \alpha_i=(2a x_i+b y_i)+y_i\sqrt D,
 \qquad \prod_i\alpha_i=U+V\sqrt D.
$$

The pair multiplication rule is

$$
 (u,v)(u',v')=(uu'+Dvv',\;uv'+u'v).
$$

Its norm is multiplicative, and

$$
 (2a x_i+b y_i)^2-D y_i^2=4a q_i.
$$

Consequently

$$
                 U^2-DV^2=(4a)^{2r+1}z^2.
$$

Now set

$$
 X=U-bV,\qquad Y=2aV,\qquad Z=2^{2r+1}a^{r+1}z.
$$

These are integers. Direct substitution gives

$$
 Q(X,Y)=a(U^2-DV^2)=Z^2.
$$

There is no search for a denominator. The bit lengths of the accumulated
coordinates and of this output are polynomial in the total written
input length.

To obtain a primitive pair, divide $`X,Y`$ by
$`g=\gcd(|X|,|Y|)`$. The pair is nonzero because its form value
is $`Z^2>0`$. Homogeneity gives $`g^2\mid Z^2`$, hence
$`g\mid Z`$; divide $`Z`$ as well. These are gcd and exact-division
operations, not integer factorization.

If $`D=-mN`$, with odd $`N>1`$ and
$`\gcd(a,N)=\gcd(m,N)=1`$, the primitive point satisfies

$$
 (2aX+bY)^2+mNY^2=4aZ^2.
$$

The existing
[primitive conic readout](conic-primitive-readout-formalization.md)
then returns a proper factor or a root of $`4a`$ modulo $`N`$.
Division by the unit $`2`$ gives a root of $`a`$. Even moduli are
handled by a gcd with $`2`$ first; squarefreeness is unnecessary.
A root comparison still needs the appropriate retained-root law. This
decoder alone does not assert that an arbitrary supplied form comes
with that law.

## Finding the odd relation without factoring

Apply the rational gcd-free squareclass algorithm from
[the quadratic kernel construction, Section 2](quadratic-squareclass-kernel.md)
to $`q_1,\ldots,q_s`$. It produces a binary matrix $`B`$ with

$$
 \ker B=
 \left\{e\in\mathbb F_2^s:
                \prod_i q_i^{e_i}\text{ is a rational square}\right\}.
$$

For these positive integers, a rational square product is an integer
square product. Repeated gcd splitting yields pairwise coprime bases.
Exact-square bases are removed; every remaining base has an independent
squareclass. The primes establishing independence are proof witnesses,
not factors supplied to the algorithm.

Gaussian elimination obtains a basis of $`\ker B`$. Evaluate the
linear functional

$$
                          e\longmapsto\sum_i e_i
$$

on that basis. If any value is one, that basis vector is already an odd
relation. If all values are zero, every relation in the supplied list
has even cardinality. Thus no enumeration of subsets is required.

Form the selected integer product, take its exact square root, and use
the integral decoder above. All steps have polynomial cost in the
written list and form. This is a complete algorithm for a supplied
list, including a correct negative answer for that list.

In particular, inserting recursive factorizations of these same values
cannot by itself establish an exponent improvement: the relation
computation already uses none. A smaller-input algorithm must change
which useful relations are acquired, not merely provide these records.

## Which familiar operations preserve the missing parity

Include the anchor $`P_0=(1,0)`$, whose value is $`a`$. For two
supplied points define

$$
 P\star P'=
 \bigl(a xx'-c yy',\;a(xy'+x'y)+b yy'\bigr).
$$

The embedding satisfies $`\alpha_P\alpha_{P'}=2\alpha_{P\star P'}`$,
giving

$$
                       Q(P\star P')=a Q(P)Q(P').
$$

Record each point by the augmented column

$$
       v(P)=([Q(P)],1)
       \quad\text{in}\quad
       \mathbb Q^\times/\mathbb Q^{\times2}\times\mathbb F_2.
$$

Here the squareclass group is written additively. An odd square-product
relation exists exactly when $`(0,1)`$ belongs to the span of the
columns. The multiplication identity gives

$$
                 v(P\star P')=v(P_0)+v(P)+v(P').
$$

Thus adjoining a multiplication point leaves that span unchanged.
Multiplying a point by a nonzero rational scalar, or dividing a common
integer coordinate factor, changes its value by a known square and also
leaves its augmented column unchanged. These operations cannot create
an odd relation absent from the original list with its anchor.

There is a related exact identity for two vectors:

$$
 4Q(P)Q(P')=
 \bigl(2a xx'+b(xy'+x'y)+2c yy'\bigr)^2
                 -D(xy'-x'y)^2.
$$

Its principal norm contains two represented-value incidences. Counting
it as an additional odd incidence would drop the anchor correction.

This calculation is restricted to the displayed operations. Independently
acquired point values may enlarge the augmented span. Establishing that
enlargement at a paid rate is the next arithmetic question for this
route.

The [square-divisor lattice construction](forced-square-lattice-source.md)
supplies an explicit map $`Q(P_i)=s_i^2 A_i`$ to reduced values
$`A_i\le\sqrt{|D|/3}`$. The rational kernel can use these short values;
its selected square root is multiplied by the known $`s_i`$ before
the integral decoder. A useful-relation frequency remains to be proved
for the actual choices of correction ideals.

## Formal statements and verification

[QuadraticFormNormRelations.lean](../formalization/Wimmelbilder/QuadraticFormNormRelations.lean)
proves four statements with the literal general-middle-coefficient form:

- `quadratic_form_coordinates_norm` derives the norm $`4aQ(P)`$.
- `quadratic_form_product_move` derives the coordinate multiplication,
  the anchor correction and the resulting four-value square product.
- `quadratic_form_list_norm` proves the norm of the actual recursive
  coordinate product by induction on the input list.
- `quadratic_form_odd_norm_relation` derives the displayed integral
  triple and its nonzero final coordinate from an actual odd list and
  its square product. A conic point is not a premise.

The first three identities work over a commutative ring. The decoder is
an integer theorem and requires $`a,z\ne0`$. Positive definiteness,
primitive normalization, runtime and the interpretation of the rational
kernel remain ordinary proofs above. The existing
[gcd-free squareclass lemmas](../formalization/Wimmelbilder/GcdFreeSquareClasses.lean)
verify the independent-basis parity criterion; construction cost and
Gaussian elimination are not newly formalized here.

All four statements passed Lean 4.35.0 with the repository's nine pinned
dependency revisions, without new dependency builds or warnings. The
axiom reports contain only the standard `propext`, `Quot.sound`, and,
for the integer decoder, `Classical.choice`.

The checked source SHA-256 is
`0ba2bf48a2b5e908af22e2999a11d43a47226f75460464d8928935f7c6b505e3`.
The target-check log SHA-256 is
`f598a115c37079894a6db0cc931b405674e430f2361fbf781e60376c85b27ab5`.
The 381-module registry and umbrella then passed with all nine pins
verified, reusing the checked module artifacts. Its log SHA-256 is
`fe6fd2e6ab60d7e45656704de440b58275750446bc18ace9973c094d41b82254`.
