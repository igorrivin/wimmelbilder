# Exact exponent reduction for degree-four binary jets

[DegreeFourJetExponent.lean](../formalization/Wimmelbilder/DegreeFourJetExponent.lean)
checks the bounded exponent shortcut used after
[primitive-ray first-order regularization](primitive-ray-first-order-formalization.md).
It is separate from that frozen module and makes no runtime claim.

Over a commutative ring of characteristic two, three actual squarings give
$$
                         (1+x)^8=1+x^8.
$$
If $x^5=0$, then $x^8=x^5x^3=0$, hence $(1+x)^8=1$. The module constructs
an actual unit with value $1+x$ and inverse $(1+x)^7$. It also proves the
same exponent-eight identity for any supplied unit with that value.

For an arbitrary group element $u$ satisfying $u^8=1$, the checked signed
exponent identity is
$$
                         u^v=u^{v\bmod8}\qquad(v\in\mathbb Z).
$$
It uses Euclidean integer remainder, so it covers negative exponents.
The linked jet theorem explicitly obtains the natural exponent
$$
        e=(v\bmod8).\mathrm{toNat}<8,
        \qquad (1+x)^v=(1+x)^e,
$$
where the signed left side means the power of the constructed unit.
Thus the encoded exponent can be reduced to one of eight natural values
before computing this jet power; no enumeration depending on $|v|$ is
needed by the algebraic identity. The module does not price integer
remainder, serialization, multiplication or field construction.

The ordinary application is to a series truncated after degree four:
$x=\eta\varepsilon$ satisfies $x^5=0$ there. Identifying an implementation's
coefficient array with that truncated ring, or proving its arithmetic
correct, remains separate. Higher-order series would require their own
nilpotence bound; the exponent-eight reduction is not asserted for an
untruncated power series.

The proof uses the cached characteristic-two square identity and group
power API. It requires no new formal-series dependency build and no
numerical producer or arithmetic-reference run.

The target and registered 144-module umbrella passed in session 11637.
All seven main axiom reports contain only standard Lean axioms; no
numerical observation or fresh dependency build was performed.
