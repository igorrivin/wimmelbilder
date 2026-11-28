# Checked quotient fold and cyclic inverse algebra

[CyclicGateInverse.lean](../formalization/Wimmelbilder/CyclicGateInverse.lean)
contains six finite statements supporting the ordinary
[cyclic inverse circuit](cyclic-gate-inverse-amalgamation.md).

The first three statements prove an actual arithmetic identity. For natural
$y,x$ and positive natural $H$,
$$
 \left\lfloor\frac{y}{2H}\right\rfloor+
 \left\lfloor\frac{y+3H}{2H}\right\rfloor
 =\left\lfloor\frac{y}{H}\right\rfloor+1.
$$
Substituting $y=3x$ gives the scale-three two-lift quotient identity and
then its parity form. These proofs use the actual natural quotient and
remainder operations. They do not assume the desired carry identity, and
they do not require $x$ to be canonical or odd. Positivity of $H$ is
explicit.

The remaining statements work in supplied commutative rings. If $ab=1$
and $a\omega=\omega$, then $b\omega=\omega$. In characteristic two,
if also $\omega^2=0$, the theorem proves
$$
                         (a+\omega)(b+\omega)=1.
$$
Here the symbol $\omega$ is an arbitrary supplied ring element; its
application to the all-ones cyclic norm is ordinary mathematics.

The inverse-lift theorem takes an actual ring homomorphism
$\phi:R\to S$ between characteristic-two commutative rings. Given
$ab=1$, $a\omega=\omega$, $e^2=\phi(a+\omega)$ and
$e\phi(\omega)=\phi(\omega)$, it proves
$$
                    e\bigl(e\phi(b)+\phi(\omega)\bigr)=1.
$$
It does not assume that the candidate on the left is already an inverse.
Nor does it identify a supplied homomorphism with a particular group
quotient or inflation map.

The first target check passed, followed by the registered 152-module
umbrella. All six axiom reports contain
only standard `propext` and/or `Quot.sound`; there is no custom axiom,
`sorry` or `native_decide`. One harmless unused-section-variable warning
reports that the absorbed-norm lemma does not itself need characteristic
two. No dependency was built and no numerical observation was executed.

The cyclic quotient geometry, generator labels, Frobenius factorization,
implicit circuit size, coarse-quotient acquisition costs and unresolved
coefficient contraction remain ordinary statements in the companion note.
This module does not implement a cyclic inverse evaluator or establish an
expected running-time bound.
