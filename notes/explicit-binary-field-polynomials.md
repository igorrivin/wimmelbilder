# Explicit polynomial-basis fields in power-of-two dimensions

An explicit sequence of binary irreducible polynomials supplies the fields
needed by
[the modular-mask generating-function evaluator](modular-mask-generating-functions.md).
It avoids irreducible-polynomial search and avoids converting a recursively
represented field into a polynomial basis. This is an ordinary construction
and cost proof; no implementation or numerical run is reported here.

The field dimension $D$ is the number of bits in a field element, not the
field cardinality $2^D$ or the bit length of an integer to be factored.

## 1. The doubling transformation

Start with $f_2(X)=X^2+X+1$. Suppose $f$ is monic irreducible of degree
$n\ge2$ over $\mathbb F_2$, with constant coefficient one and with both
its $X$ and $X^{n-1}$ coefficients equal to one. Define

$$
 Q(f)(X)=X^n f(X+X^{-1})
        =\sum_{i=0}^n f_iX^{n-i}(X^2+1)^i.
$$

The second formula shows this is a polynomial. Its leading and constant
coefficients are both one: only the $i=n$ summand can contribute to
degree $2n$ or degree zero. It is self-reciprocal, since

$$
 X^{2n}Q(f)(X^{-1})=Q(f)(X).
$$

Its degree-$2n-1$ coefficient is exactly $f_{n-1}=1$. The $i=n$
summand contains only even powers, the $i=n-1$ summand has leading
degree $2n-1$, and all earlier summands have degree at most $2n-2$.
Self-reciprocity then makes its degree-one coefficient one as well.

## 2. Irreducibility from an absolute trace

Let $\alpha$ be a root of $f$, and let
$K=\mathbb F_2(\alpha)$, a field of size $2^n$. Its nonzero constant
coefficient ensures $\alpha\ne0$. The reciprocal polynomial of $f$
is monic and has $\alpha^{-1}$ as a root. Its degree-$n-1$
coefficient is $f_1=1$, so

$$
 \mathrm{Tr}_{K/\mathbb F_2}(\alpha^{-1})=1.
$$

Absolute trace is unchanged by squaring, hence
$\mathrm{Tr}(\alpha^{-2})=1$ too. The map $z\mapsto z^2+z$ on $K$
has kernel $\{0,1\}$ and image contained in the trace-zero subspace.
Both sets have size $2^{n-1}$, so they are equal. Therefore

$$
                         z^2+z=\alpha^{-2}
$$

has no solution in $K$ and defines an irreducible quadratic extension.
Equivalently, if $\beta$ is a root of
$T^2+\alpha T+1$, then $z=\beta/\alpha$ satisfies that equation,
so $[K(\beta):K]=2$.

The quadratic's constant term gives $\beta\ne0$, and
$\alpha=\beta+\beta^{-1}$. Thus $K\subseteq\mathbb F_2(\beta)$ and
$K(\beta)=\mathbb F_2(\beta)$. Consequently $\beta$ has degree $2n$
over $\mathbb F_2$. It is a root of the monic degree-$2n$ polynomial
$Q(f)$, so $Q(f)$ is its minimal polynomial and is irreducible.

All hypotheses are therefore preserved by $Q$. Starting from $f_2$
and repeatedly applying $Q$ gives an explicit irreducible polynomial
$f_D$ for every $D=2^r$, $r\ge1$.

## 3. Acquiring the coefficients without polynomial expansion overhead

Represent binary polynomials as dense bit strings, with XOR as addition.
To build $Q(f)$, maintain

$$
                         u_i=(X^2+1)^i.
$$

Begin with $u_0=1$ and a zero accumulator. For $i=0,\ldots,n$, add
$X^{n-i}u_i$ to the accumulator if $f_i=1$, then advance by

$$
                         u_{i+1}=u_i+X^2u_i.
$$

In bit-string operations this is a two-place shift and XOR. Every
temporary polynomial has degree at most $2n+2$, and every accumulated
term has degree at most $2n$. Each of the $n+1$ iterations uses $O(n)$
bit work, including coefficient access and any shifted temporary. Thus
one doubling costs $O(n^2)$ bit work and $O(n)$ scratch bits. It does
not enumerate binomial coefficients or field elements.

For a final dimension $D$, the sum of these costs over
$n=2,4,\ldots,D/2$ is $O(D^2)$. Streaming the construction uses $O(D)$
bits of retained coefficients and scratch; retaining every earlier
polynomial also uses only $O(D)$ coefficient bits. Indexing, input
validation and any retained construction certificate remain charged
operations in an eventual implementation.

## 4. Field arithmetic and the nonbinary perturbation element

Use the ordinary polynomial basis

$$
                       \mathbb F_{2^D}=\mathbb F_2[X]/(f_D).
$$

An element is a polynomial of degree below $D$, represented by $D$
bits. Schoolbook carryless multiplication followed by reduction modulo
the supplied monic $f_D$ uses $O(D^2)$ bit work. Inversion by binary
powering to $2^D-2$ uses $O(D)$ multiplications/squarings, giving the
conservative bound $O(D^3)$. Both the exponent and the loop length are
represented with polynomially many bits; the field is not enumerated.

The class $\lambda=X\bmod f_D$ is neither zero nor one because
$f_D$ is irreducible of degree at least two. It is therefore a valid
fixed perturbation element for the denominator-zero evaluation proof.
No claim that $\lambda$ generates the multiplicative group is needed.
Independent uniform $D$-bit strings give exact uniform field elements.

Given a required sampling dimension $d$, choose the least power of two
$D\ge\max(2,d)$. Then $D<2\max(2,d)$, the field acquisition is
polynomial in $d$, and the generating-function probability bounds use
the actual cardinality $2^D$. This field construction supplies the
arithmetic model for those bounds; it does not certify a sampled zero
identity or prove that an inverse-kernel readout condition holds.
