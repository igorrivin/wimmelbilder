# A constant-term test for a proposed scaled base

This test rejects one attempted extension of the
[odd-power local norm search](odd-power-quadratic-norm-search.md).
It does not change that local theorem.

Let $\ell$ be prime, let $k\ge1$ be odd, and put $Q=\ell^k$.
For a positive integer $x$, consider

$$
 h_x(T)=(T+x-1)(T+x+Q+1)+1.
$$

If an integer polynomial satisfies

$$
 F(0)=-Q,\qquad F\equiv Q(T+x-1)\pmod{h_x},
$$

then necessarily $x=1$. No degree, irreducibility or signature
hypothesis is needed.

Indeed, evaluation at zero gives

$$
 D=x^2+Qx-Q\mid Qx.
$$

For $x\ge1$, $D>0$, so $D\le Qx$ and $x^2\le Q$.
Every prime divisor of $D$ divides $Q$: otherwise it divides $x$
and the equation $D\equiv-Q\pmod x$ gives a contradiction.
Thus $D=\ell^b$ for some $b\ge0$.

Write $a=v_\ell(x)$. Since $\ell^{2a}\le x^2\le\ell^k$
and $k$ is odd, $2a<k$. In $D=x^2+Q(x-1)$ the first summand
has valuation $2a$ and the second has valuation at least $k$;
therefore $b=2a$. But

$$
 \ell^{2a}=D=x^2+Q(x-1)\ge\ell^{2a}+Q(x-1),
$$

which forces $x=1$.

In particular, the proposed positive CRT lift $x\equiv0\pmod{\ell^3}$
cannot extend to this constant-term model. A conic sampler may still
produce its modular square image, but that fact gives no admissible
global polynomial. The zero lift has $h_0(1)=1$ and does not supply
the intended fresh image. Negative lifts and different constant terms
are outside this statement.

The next global construction must pass the literal constant-term
divisibilities before signature or relation-rank arguments are used.
This is an ordinary arithmetic proof; no new complete complexity
bound is asserted here.
