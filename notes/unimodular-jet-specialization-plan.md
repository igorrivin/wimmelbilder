# Bounded specialization of a supplied unimodular generating function

This is a source-only interface and control plan. No new arithmetic call,
numerical declaration, lattice decomposition or package installation has
been performed. The mathematical input is the signed integer identity in
the [single-carry construction](single-carry-lattice-generating-function.md).
Acquiring that identity from a polytope is a separate compiler task.

## 1. Input and output contract

The proposed new module is `code/unimodular_jet_specialization.py`, with
public entry

```
specialize_unimodular_gf(required_degree, linear_form, point, terms,
                       *, prefactor_exponent=0, caps=None)
```

`linear_form` is a length-three signed integer vector. Each term has
exactly `sign`, `numerator` and `rays`: the sign is +1 or -1, the numerator
is a signed integer vector of length three, and there are zero to three
signed denominator rays. All supplied integers have explicit bit caps.
The requested field degree is at least three; the deterministic existing
Q construction rounds it to a power of two, hence at least four.
`point` is a nonzero polynomial-basis element of that field. Evaluation
at zero belongs to a caller with its own constant-term argument.

Each denominator ray is checked primitive. A three-ray matrix must have
determinant +1 or -1. With two rays the gcd of its three maximal minors
must be one; with one ray the gcd of its coordinates must be one. Thus
each permitted denominator list extends to an integer unimodular basis.
These finite tests certify the supplied cone directions, not equality
of the supplied sum with a particular lattice-point set.

The arithmetic input represents

$$
 z^\delta\sum_t\sigma_t
 \frac{X^{p_t}}{\prod_{v\in V_t}(1-X^v)},\qquad
 X_i=z^{\ell_i}(1+\eta_i\varepsilon),\quad
 (\eta_0,\eta_1,\eta_2)=(1,2,4).
$$

The three displayed elements are independent over the prime field in
the acquired polynomial basis. The signs remain in the certificate but
both reduce to one in characteristic two. On arithmetic completion the
result returns the Laurent coefficients in degrees -3,-2,-1,0, a named
`laurent_constant`, and the diagnostic `negative_coefficients_zero`.
It does not return a factor, an inverse-kernel count or a declaration
that the original rational sum is a polynomial. If the caller supplies
the signed integer polynomial identity, cancellation is guaranteed and
the constant is its value at the supplied nonzero point. Cancellation
at this one point alone does not certify that identity.

A resource result omits all final Laurent answers while retaining
validated inputs, completed field levels, completed cache entries and
term prefixes, the current stage and attempted/completed work. Invalid
well-shaped calls return an invalid-input diagnostic without an answer;
malformed cap dictionaries are rejected before construction. The code
does not silently retry with larger budgets.

## 2. Exactly five jet coefficients suffice

For a primitive ray, the denominator has order zero or one: if its
scalar value is not one its constant is nonzero; otherwise its linear
coefficient is the nonzero binary combination of the three `eta`
elements. This is the ordinary series interpretation of the checked
[first-order ray result](primitive-ray-first-order-formalization.md).
At most three factors therefore give pole order at most three.

Compute numerator jets through degree three and denominator jets
through degree four. Divide a singular denominator by epsilon, invert
each resulting unit through degree three, and multiply the numerator
by these unit inverses through degree three. If the total pole order
is r, coefficient j of this product is Laurent coefficient j-r. This
recovers all negative coefficients and the constant, including r=0.

There is an exact finite shortcut for negative and enormous integer
exponents. In characteristic two,

$$
 (1+\eta\varepsilon)^8=1+\eta^8\varepsilon^8
                         =1\pmod{\varepsilon^5}.
$$

Consequently every signed perturbation exponent is reduced modulo
eight before powering. This includes negative powers because the
perturbation is a unit of order dividing eight in the truncated ring.
The scalar exponent is independently reduced modulo `2^D-1`, since
the point is nonzero. Reading, signed division/reduction and acquiring
these remainders remain charged; no large exponent is expanded into
a series. The certificate records both reductions.

## 3. Implementation and cost boundary

Reuse the frozen `BinaryField`, `Series`, `Meter` and Q-construction
method from `compact_mask_evaluator.py`, with one cumulative meter.
There is no call to its batch experiment entry and no reset helper
budget. The new unit-series inverse is the length-four triangular
recurrence with one inverse of its nonzero constant. Cache identical
ray jets, scalar powers and field inverses. Cache lookup uses a charged
deterministic linear search, avoiding a hidden adversarial hash-table
assumption; cache size, retained coefficients and all certificates are
bounded. Every cache insertion is reserved before publication.

For T terms, acquired field degree D and maximum encoded integer width
B, a deliberately coarse envelope is polynomial in T,B,D: ray
validation and integer arithmetic, O(T) fixed-length jet operations,
O(T) scalar powers and inverses, plus O(T^2) cache comparisons. Field
multiplication costs O(D^2) and the frozen inverse costs O(D^3).
The implementation reports those actual logical charges rather than
substituting this envelope for work. It separately counts signed
exponent reductions, cache hits/misses, singular factors, completed
terms and zero enumerated lattice points. Logical payload caps are not
claims about measured process RSS. Serialization and independent audit
have their own later driver budgets.

No supported lattice acquisition tool was found on the current PATH
or in the searched Homebrew/local-source prefixes: Barvinok, LattE,
ISL, Sage and Normaliz commands were absent. The current Python also
has no `islpy`, `sage`, `ppl`, `cdd`, `gmpy2` or `sympy` module spec.
This is a report about those inspected locations, not the whole
machine. No dependency was installed.

## 4. Bounded controls to declare after source review

The principal certificate family is a finite lattice parallelepiped.
For a supplied unimodular basis v1,v2,v3, lengths Li and shift p, its
eight signed corner terms share a denominator and equal

$$
 X^p\prod_{i=1}^3\frac{1-X^{L_i v_i}}{1-X^{v_i}}.
$$

An independent oracle can evaluate three finite geometric sums;
at scalar value one each sum is `Li mod 2`. Small lengths also permit
literal lattice enumeration. Identity, signed and sheared unimodular
bases exercise negative rays and numerators. Fully singular `z=1`,
ordinary and partially singular points exercise every pole order.
Additional small cases include polynomial monomials, cancelling signed
terms, a genuinely uncancelled pole, primitive but non-unimodular
rejections, malformed dimensions/zero point and explicit early/late
resource limits. Independent jet arithmetic must use a different
inversion or coefficient recurrence, rather than replay the producer's
own expected values.

Large controls will use a small fixed number of these *supplied*
eight-term identities with 2048/4096-bit lengths or exponent vectors,
including the specialization `(c,0,-K)`. At least one bounded case at
each actual field degree 2048 and 4096 will be considered; `z=1`
avoids long scalar powers while still exercising genuine large-field
jet normalization. All large outcomes, including resource exits, will
be retained. Their closed-form oracle need not enumerate a huge box.
Saved public integers may supply lengths or exponents, but this does
not acquire their carry polytope or read a factor prefix.

The exact finite recipes, count, budgets, bindings and fresh artifact
destinations are to be fixed in a separate immutable declaration before
any producer or reference arithmetic. Small field degrees in wide
exponent controls do not imply a faithful top-width fingerprint;
probabilistic dependency bounds require their own field-size premise.
