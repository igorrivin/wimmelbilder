# A shared cyclic inverse circuit for the scale-three gate

This ordinary proof gives exact normalization and a quotient readout family.
It does not price the contraction of the full inverse circuit. There are no
numerical calls or changes to any frozen producer or experiment.

## Quotient coordinates and the actual gate

For $h\ge3$, put $K=2^h$ and
$$
 Q_h=(\mathbb Z/K\mathbb Z)^\times/\{1,-1\},\qquad M_h=2^{h-2}.
$$
The class of $3$ generates $Q_h$. We label its elements by
$j\in\mathbb Z/M_h\mathbb Z$, with $j$ representing $[3^j]$.
For canonical odd $0<x<K$, let
$$
 \epsilon_{3,K}(x)=\left\lfloor\frac{3x}{K}\right\rfloor\bmod2.
$$
This gate is invariant under $x\mapsto K-x$: since $3x/K$ is not an
integer, the two quotients sum to two. It therefore defines a function
$e_h$ on $Q_h$. Identify that function with the cyclic group-algebra element
$$
 e_h(X)=\sum_{j=0}^{M_h-1}\epsilon_{3,K}(3^j\bmod K)X^j
 \quad\text{in }R_h=\mathbb F_2[X]/(X^{M_h}-1).
$$
Define $Q_2$ to be the singleton quotient at modulus four and $e_2=0$.
At modulus eight, $e_3=X$.

Two operations must be distinguished. The quotient map
$\pi_j:R_h\to R_{h-j}$ sends $X$ to $X$ and sums coefficients whose
indices agree modulo $M_h/2^j$. The inflation map in the other direction
sends a lower polynomial $f(X)$ to $f(X^{2^j})$. Both are ring maps, but
inflation is not a choice of one representative in each quotient fiber.

Write
$$
 \Omega_n=1+X+\cdots+X^{n-1}.
$$
This is the **pointwise constant-one mask** on a cyclic group of order $n$.
It is different from the scalar ring identity $1$, the mask of the identity
group element. Consequently, the pointwise complement of a mask $f$ is
$\Omega_n+f$.

## Exact folds and the inverse product

Set $H=K/2$. A fiber of $Q_h\to Q_{h-1}$ is represented by $x,x+H$,
where $x$ is an odd representative modulo $H$, with signs identified.
The following quotient identity holds for all nonnegative integers $x$
and positive $H$, without even requiring a canonical $x$:
$$
 \left\lfloor\frac{3x}{2H}\right\rfloor+
 \left\lfloor\frac{3(x+H)}{2H}\right\rfloor
 =\left\lfloor\frac{3x}{H}\right\rfloor+1.
$$
Indeed, if $q=\lfloor3x/H\rfloor$, the two quotients on the left are
$\lfloor q/2\rfloor$ and $\lfloor(q+3)/2\rfloor$, whose sum is $q+1$.
Taking parity proves the actual fiber formula
$$
 \pi_1e_h=\Omega_{M_h/2}+e_{h-1}.
$$
Every further two-to-one quotient kills the constant-one mask. Induction
therefore gives
$$
 \boxed{\pi_je_h=\Omega_{M_h/2^j}+e_{h-j}}
 \qquad(1\le j\le h-2).
$$
The final quotient is the singleton mask $1+e_2=1$. Thus $e_h$ has odd
augmentation. Frobenius in $R_h$ gives $e_h^{M_h}=1$, so it is a unit.

Let $g_h=e_h^{-1}$. Since Frobenius squaring folds indices and then
inflates the result, the inverse has the exact factorization
$$
 \boxed{
 g_h(X)=e_h(X)\prod_{j=1}^{h-3}
   \bigl(\Omega_{M_h/2^j}+e_{h-j}\bigr)(X^{2^j}).}
$$
An empty product gives $g_3=X$. Each factor is a known lower gate's
pointwise complement, inflated into the top cyclic algebra. The formula
keeps the correlations imposed by cyclic convolution; it does not replace
that convolution by pointwise multiplication of masks.

## A linear-size shared inverse circuit

For a cyclic group of even order and an odd-augmentation element $e$,
$$
 e\Omega=\Omega,\qquad e^{-1}\Omega=\Omega,\qquad \Omega^2=0.
$$
Expansion therefore proves
$$
                       (e+\Omega)^{-1}=e^{-1}+\Omega.
$$
For $h\ge4$, the square of $e_h$ is the even-index inflation of
$e_{h-1}+\Omega_{M_h/2}$. Write
$\Omega_{\rm even}=\sum_{i=0}^{M_h/2-1}X^{2i}$.
The sums of $e_h$ on the two exponent-parity cosets are its quotient to
$Q_3$, namely $\Omega_2+e_3=1$. Consequently
$e_h\Omega_{\rm even}=\Omega_{\rm even}$. Combining these facts gives
$$
 \boxed{g_h(X)=e_h(X)g_{h-1}(X^2)+\Omega_{\rm even}},
 \qquad g_3=X.
$$
This is an exact $O(h)$-node shared arithmetic circuit with implicit gate
inputs, inflation, addition and cyclic multiplication. Widths and exponents
have $O(h)$-bit encodings. It does not construct an $M_h$-entry coefficient
array.

A requested input coefficient $e_h[j]$ is acquired by modular exponentiation
$3^j\bmod2^h$ followed by the carry test, in polynomial bit work. However,
$e_h(X)$ is a polynomial in **cyclic exponent coordinates**. The existing
compact-mask generating-function engine uses the physical odd index
$(x-1)/2$. A small descriptor in one coordinate system is not automatically
an acquired generating-function evaluator in the other. In particular,
neither arbitrary field evaluation of these implicit input polynomials nor
coefficient extraction from their product is priced by the circuit size.

## The exact remaining coordinate contraction

The recurrence gives a requested top coefficient explicitly:
$$
 \boxed{
 g_h[j]=[j\text{ even}]+\sum_{l\bmod M_h/2}
                    e_h[j-2l]g_{h-1}[l].}
$$
Let $a=3^j\bmod K$ and let $x$ represent $[3^l]$ modulo $H=K/2$.
Then
$$
 e_h[j-2l]=\epsilon_{3,K}(a x^{-2}\bmod K).
$$
This is well-defined from the lower quotient: changing the sign of $x$ or
replacing it by $x+H$ does not change $x^2\bmod K$. Thus the next operation
is a weighted inverse-square carry correlation with the lower inverse
coefficient function. It is not the affine modular-interval sum handled by
the current floor-sum/GF primitive.

The generator labels themselves can be converted in polynomial bit work:
the group has known power-of-two order, and successive binary digit tests
using the precomputed powers of $3$ recover its exponent, after choosing
the sign that lies in $\langle3\rangle$. This does not evaluate the displayed
correlation. The new contraction is the remaining obligation, rather than
an assertion that all discrete logarithms or all inverse counts are hard.

Root-membership constants and target tensor coefficients still require
their exact stated correlations. Random translation of the gate merely
translates its inverse, and does not by itself give a bound on average
coordinate-evaluation work. An expected-work claim needs a specified legal
query policy and a bound on its actual visited contractions.

## An acquired subfamily: quotient-constant readouts

There is a useful exact class that does not require a top coefficient.
For $3\le\ell<h$, applying the quotient ring map to an inverse gives
$$
 \boxed{\pi_{h-\ell}g_h=\Omega_{M_\ell}+g_\ell.}
$$
Indeed, the image of $e_h$ is $\Omega+e_\ell$, and its inverse is
$\Omega+g_\ell$ by the preceding norm identity. At the final singleton
quotient, the image of $g_h$ is one; this case does not invert $e_2=0$.

For any supplied binary weight $w$ on $Q_\ell$, this yields
$$
 \sum_{j\bmod M_h}g_h[j]w(j\bmod M_\ell)
 =\sum_{i\bmod M_\ell}(1+g_\ell[i])w(i).
$$
Thus all inverse-coordinate sums with quotient-constant weights reduce to
one shared lower inverse. The lower $M_\ell$ gate coefficients can be
acquired by modular multiplication/exponentiation. Its full inverse can
then be computed by the displayed Frobenius product using
$O(\ell\,\mathsf M(M_\ell))$ bit work for binary polynomial products,
where $\mathsf M(n)$ is their chosen multiplication bound; reductions
modulo $X^{M_\ell}-1$ take linear time. Standard quasi-linear polynomial
multiplication gives $O(2^\ell\mathrm{poly}(h))$ acquisition and
readout work, including explicitly supplied or polynomially evaluable
weight entries. Even elementary quadratic multiplication gives a polynomial
bound when $\ell=O(\log h)$. Many such queries share the lower inverse.

These quotient-constant coefficient queries are a genuine acquired
subfamily. No claim is made that arbitrary factor-prefix tensor queries
have this property, or that their root-certificate coefficients can be
replaced by coarse quotient sums.

## Formal and implementation scope

The new [CyclicGateInverse](../formalization/Wimmelbilder/CyclicGateInverse.lean)
module isolates the actual natural-number quotient/parity fold and the
characteristic-two absorbed-norm, complement-inverse and inverse-lift
identities. Its supplied ring map is not a formalization of the cyclic
quotient geometry. The group-algebra realization, whole inverse circuit,
cost bounds and acquired quotient readout in this note remain ordinary
proofs. No inverse-circuit or correlation evaluator has been implemented.
