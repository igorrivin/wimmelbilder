# First-order regularization of primitive integer rays

[PrimitiveRayFirstOrder.lean](../formalization/Wimmelbilder/PrimitiveRayFirstOrder.lean)
checks the characteristic-two coefficient argument used in the
[single-carry generating-function note](single-carry-lattice-generating-function.md).
The product, its negative powers and its linear coefficient are actual
algebraic constructions. Nonvanishing of that coefficient is derived
from a primitive-ray certificate and binary independence.

## 1. Explicit first-order arithmetic

The module constructs pairs $(a,b)$ with multiplication
$$
                  (a,b)(c,d)=(ac,ad+bc)
$$
and identity $(1,0)$ over any commutative ring $F$. It checks that this
is a commutative monoid. The pair represents the constant and linear
coefficients of $a+b\varepsilon$ with $\varepsilon^2=0$; no unavailable
dual-number or formal-series dependency is built.

For every $\eta\in F$, the pair $(1,\eta)$ is constructed as an actual
unit with inverse $(1,-\eta)$. Induction on natural exponents followed
by the actual unit-group inverse proves, for every signed integer $v$,
$$
                     (1,\eta)^v=(1,(v:F)\eta).
$$
The finite product theorem then proves
$$
          \prod_{i\in S}(1,\eta_i)^{v_i}
                  =\left(1,\sum_{i\in S}(v_i:F)\eta_i\right).
$$
The signed-power statement is not a definition of the right-hand side.
It uses the monoid multiplication, its proved unit inverse and integer
power operations. The empty product is included.

## 2. A primitive-ray certificate and binary independence

For a finite indexed integer ray $v$, the formal primitive certificate is
a supplied integer vector $c$ with
$$
                         \sum_i c_i v_i=1.
$$
Lean proves that the parity vector $(v_i:\mathbb F_2)$ is nonzero and
that some coordinate $v_i$ is odd, including negative coordinates.
This is a Bézout form of integer primitiveness. Its equivalence with a
gcd-one definition and acquisition of $c$ are not formalized here.
A column of a supplied unimodular integer basis comes with such a
certificate from the matching row of its inverse; this ordinary
interpretation introduces no factoring oracle.

In characteristic two, `BinaryCoefficientIndependent` is explicitly
injectivity of the finite coefficient map
$$
       (b_i)_i\in(\mathbb F_2)^I
           \longmapsto\sum_i \iota(b_i)\eta_i\in F,
$$
where $\iota$ is the canonical binary ring map. This is binary-linear
independence written directly, without importing a separate basis API.
The theorem applies this injectivity to the actual nonzero parity vector
and derives
$$
                         \sum_i(v_i:F)\eta_i\ne0.
$$
There is no hypothesis already asserting that this particular linear
coefficient is nonzero. Construction of independent $\eta_i$, or the
field-size bound that allows it, remains a separate premise.

## 3. The denominator has a nonzero coefficient in degree zero or one

For a first-order pair $p=(p_0,p_1)$, the actual pair of
$1-bp$ is defined as
$$
                     (1-bp_0,-bp_1).
$$
Apply it to the proved integer-power product. If $b\ne1$, its constant
coefficient $1-b$ is nonzero. If $b=1$, the checked result is
$$
       \text{constant}=0,\qquad
       \text{linear}=\sum_i(v_i:F)\eta_i\ne0.
$$
Characteristic two supplies the equality of the negative linear
coefficient with the displayed positive sum. Thus the proof covers both
zero output exponents and roots of unity: neither case can remove the
linear coefficient of a primitive ray.

The connection to full series is ordinary: truncation through degree
one preserves products and inverses of units, so these pairs are the
actual first two coefficients of
$$
                 1-b\prod_i(1+\eta_i\varepsilon)^{v_i}.
$$
The checked pair statements establish the needed coefficients; a
formal power-series valuation theorem is not included. The ordinary
series consequence is a denominator of order zero when $b\ne1$ and
exactly one when $b=1$.

## 4. Limits

This module does not construct a lattice cone decomposition, prove a
generating-function algorithm or its bit complexity, clear the original
multivariate rational identity, or compute higher jets and Laurent
constants. Those remain separate parts of the single-carry theorem.
It checks the substantive first-order nonvanishing step without assuming
its conclusion. No numerical producer or arithmetic reference is run.

The target and registered 142-module umbrella passed in session 41399.
All eight main axiom reports contain only standard Lean axioms. The
check reused the pinned compiled dependencies without building a new
dual-number, basis or formal-series dependency tree.
