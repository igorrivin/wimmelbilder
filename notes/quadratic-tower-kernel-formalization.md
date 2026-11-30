# Formal scope of complete quadratic-tower kernel computation

The [algorithm](quadratic-tower-square-kernel.md) computes the entire
binary square-product kernel of supplied nonzero elements in a proper
quadratic tower. It returns exact roots for the binary basis products,
including their XOR carry corrections, without enumerating the seed
subsets. With depth $`t`$, degree $`D=2^t`$, tower and atom bit lengths
$`A,B`$, and $`K_{\ast}=k+t+2`$, its complete ordinary bit-cost bound is

$$
\mathrm{poly}(D,A,B,K_{\ast})[CK_{\ast}]^{O(t)}.
$$

This retains the depth-dependent factor. It is not a polynomial bound
in degree and written input alone. Polynomial input bounds in an
external parameter $`n`$ and $`t=O(\log^{\ast}n)`$ give
$`n^{O(\log^{\ast}n)}`$ work for this acquired-input operation.

## Actual relative norm and exact descent: ten statements

[QuadraticNormKernel.lean](../formalization/Wimmelbilder/QuadraticNormKernel.lean)
uses the actual two-element basis supplied by
`QuadraticBasisPresentation`. It assumes no norm or squareclass oracle.

- `quadratic_basis_coordinates_spec` and
  `quadratic_basis_mul_coordinates` describe the actual coordinates
  and their product in that basis.
- `quadratic_basis_norm_coordinates`, `quadratic_basis_norm_mul`,
  `quadratic_basis_norm_scalar`, `quadratic_basis_norm_ne_zero` and
  `quadratic_basis_norm_product` derive the coordinate formula,
  multiplicativity, scalar norm, nonvanishing and finite-product law.
- `quadratic_scalar_descent_has_square_norm` constructs a smaller-field
  norm root from any nonzero scalar-twist square certificate.
- `quadratic_norm_kernel_exact` proves both directions: a nonzero
  element has square relative norm exactly when it admits such a
  nonzero scalar-twist certificate. Its forward direction invokes the
  existing explicit sign-choice formula, including scalar elements.
- `quadratic_square_product_passes_norm_kernel` puts every actual
  square product in the first recursive norm kernel.

The formal norm uses a noncomputable choice of coordinates, whose
uniqueness and formula are proved. The ordinary algorithm instead
holds the coordinate arrays explicitly. No compiled norm routine or
machine-cost assertion is inferred from the formal definition.
The existing generic two-pass and signed-product lemmas supply the
other algebraic ingredients. The complete recursive basis construction
and its exact root reconstruction are ordinary mathematical proofs.

## Finite bookkeeping: ten statements

[QuadraticTowerBudget.lean](../formalization/Wimmelbilder/QuadraticTowerBudget.lean)
proves two list-length statements, four binary-tree depth/call
statements and four height-envelope statements.

Its list model maps every entry and appends one. At a reader node
with $`s`$ atoms, the norm child has $`s`$ atoms and the scalar child
has $`r+1\le s+1`$, where $`r`$ is an acquired kernel rank. Thus the
model is a width upper envelope; its list values are not asserted to
be the actual successive field inputs. The ordinary algorithm gives
the comparison with that envelope.

The finite call-tree bound allows stopped and single-child calls,
and gives at most $`2^{t+1}-1`$ calls at depth $`t`$. The height
theorems propagate a supplied one-step natural-number inequality.
They do not prove that Weil heights satisfy that inequality, acquire
number-field coordinates, or formalize a typed recursive reader.

## Ordinary arithmetic and application boundaries

The ordinary proof supplies the rational gcd-free base kernel, proper
field validation, the two recursive calls and their injective kernel
map, exact roots and XOR carries. It also proves the absolute-height
bounds, constructs an integral order by denominator scaling, and uses
its integer trace Gram matrix to obtain uniform coordinate bounds.
The resulting bit complexity includes every intermediate scalar and
root. Small final certificates alone are not used to bound the
intermediate work.

These results require a supplied quadratic tower. They do not convert
the separate odd-degree unramified source into such a tower, acquire
its elements or a legal modular specialization, or prove a useful
kernel rate. No complete factoring exponent improves here.

## Verification

Both frozen targets passed with Lean 4.35.0. Their twenty public
theorem axiom reports contain only subsets of `propext`,
`Classical.choice` and `Quot.sound`. The integration checks the
345-module umbrella with all nine dependency pins, reusing completed
module artifacts. It is not a fresh compilation of every module or
a dependency rebuild. No numerical observation is executed.

Frozen source SHA-256 values are

```text
c16ad19fe71588e410683390ed327cf6c0b857c6b00157ea9376acac7756736e  QuadraticNormKernel.lean
5a3501affa3a1ff0ab97b359bba5e99e9fca8021e977007adab86ab166c5d984  QuadraticTowerBudget.lean
bb38cd7eea63d5a365ba1bdc65a0115cd90afca2d8cf1bb665fbea218de6a9ff  quadratic-tower-square-kernel.md
```

The completed norm target log is
`/private/tmp/wimmelbilder-quadratic-norm-kernel-final-check.log`,
SHA-256
`fa511c23b1d54b4458808713cd813e701ffd8022e1c9404925b85600e5e9e0dc`.
The completed budget target log is
`/private/tmp/quadratic-tower-budget-pinned-pass.log`, SHA-256
`7fb7e441c51b95465aea3ec7b32988aeb10f4aed4d15b1cbaf074184a61ebff0`.

The integration rechecks all twenty axiom reports and nine pins in
`/private/tmp/wimmelbilder-quadratic-tower-axioms-check.log`, SHA-256
`0f3c00ca67ea9c74210604e5d4dc0ff091e45deda8f8f98f48c68d920766caed`.
The 345-module umbrella passes in
`/private/tmp/wimmelbilder-quadratic-tower-umbrella-check.log`, SHA-256
`f1789a387779cdd7d61335be8ce038fd1ffe874ef8c98ebc8fd013d5eec2592c`.
Both integration checks are warning-free. The list-envelope qualification
above and the ordinary proof obligations remain part of the checked scope.
