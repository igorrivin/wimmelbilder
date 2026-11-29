# Ratio certificates and the single-pair elliptic curve

The [paired specialization certificate](generic-pair-squareclasses.md)
can use ratios of the supplied units instead of their products. This
preserves every queried squareclass and halves the resultant's degree
in the completion parameter. For a single pair, the ratio generates
every acquired odd-degree field, so ordinary rational reducibility is
already an exact square test. No repeated-factor qualification is needed
in that single-pair case.

The single-pair polynomial is a plane model of an explicit genus-one
curve. Its rational points do not directly construct admissible
specializations: they give rational roots of the defining polynomial.
An isogeny construction that might avoid this problem is excluded by
the actual pole orders. These are exact statements, not a probability
bound for the correlated source parameters. All proofs below are
ordinary; no experiment or new Lean attribution is used.

## 1. The ratio has the same squareclass and saved-root law

Use the [two-reference source](reference-power-gate.md). Thus $N$ is
odd, $s=2k+1\ge3$, the controlled $C_i$ are distinct positive multiples
of four, and $r\in\{1,2\}$. Write

$$
 L=Y+N,\qquad q_i=Y^2+C_iY-1,\qquad
 H=\prod_iq_i,\qquad F_T=2+L^{2r}H(Y+T),
 \qquad d=2s+2r+1.
$$

Fix a nonempty selected set $J$ of pairs and let $m=|J|$. Put

$$
 E_J=\prod_{j\in J}q_{2j},\qquad
 O_J=\prod_{j\in J}q_{2j+1},\qquad
 V_J=O_J/E_J.
$$

At an acquired specialization $K_t=\mathbb Q(\alpha)$, the supplied
units $U_i=q_i(\alpha)/L(\alpha)^2$ give

$$
 V_J(\alpha)=\prod_{j\in J}\frac{U_{2j+1}}{U_{2j}},\qquad
 A_J:=\prod_{j\in J}U_{2j}U_{2j+1}
       =V_J(\alpha)\left(\prod_{j\in J}U_{2j}\right)^2.
$$

Consequently $V_J(\alpha)$ is square exactly when $A_J$ is square.
Both directions construct the root by multiplying or dividing by
the displayed acquired unit product. The ratio and its inverse have
integral power-order representatives, using the original literal
inverse certificates. Its norm is one, since every $U_i$ has norm one.

Its modular image is $\prod_{j\in J}R_{2j+1}/R_{2j}$, with saved
root $\prod_{j\in J}x_{2j+1}/x_{2j}$. The signed exponent vector has
the same nonzero parity as the original pair product. Thus the
conditional four-root law and factor probability $1/2$ are unchanged.
All choices and tests remain public until the final comparison.

## 2. An integral resultant of parameter degree at most 2m

Define

$$
 \mathcal S_J(T,Z)=4^{-m}\,
   \mathrm{Res}_Y\bigl(F_T(Y),\,Z^2E_J(Y)-O_J(Y)\bigr).
$$

The unit identities hold already in the finite free algebra
$\mathbb Z[T,Y]/(F_T)$. They give an integral representative of
$V_J$ there. Also $\mathrm{Norm}(q_i)=4$: modulo $q_i$ the defining
polynomial is exactly two, and $\deg q_i=2$. Hence
$\mathrm{Norm}(E_J)=4^m$, and the displayed resultant equals

$$
                         \mathrm{Norm}(Z^2-V_J).
$$

The integral multiplication matrix proves that
$\mathcal S_J\in\mathbb Z[T,Z]$ is monic in $Z$, with

$$
              \deg_Z\mathcal S_J=2d,\qquad
              \deg_T\mathcal S_J\le2m.
$$

For the second bound, the first resultant input is linear in $T$;
the second is independent of $T$ and has $Y$-degree $2m$.
The division by $4^m$ is exact coefficientwise. Its binary size is
$O(m)$, not an integer-factorization cost.

For one selected $J$, the Sylvester matrix has size $d+2m$.
Its entries, its two output degrees, and its coefficient heights
are polynomial in the expanded source size. Constructing this
bivariate polynomial, or evaluating it at the supplied $t$, therefore
has polynomial bit cost. No enumeration of all parity vectors is
included or required.

At a specialization let $V=V_J(\alpha)$,
$E=\mathbb Q(V)$, $f=[E:\mathbb Q]$ and $e=[K_t:E]$.
Both $e,f$ are odd. If $M_V$ is the minimal polynomial of $V$, then

$$
                         \mathcal S_J(t,Z)=M_V(Z^2)^e.
$$

The [odd-degree factor argument](generic-pair-squareclasses.md#4-a-low-parameter-degree-norm-certificate)
applies verbatim. A nonsquare gives one distinct irreducible factor
of even degree $2f$, repeated $e$ times. A square gives two distinct
irreducible factors, both of odd degree $f$, each repeated $e$ times.
Thus an odd-degree irreducible factor is an exact square certificate.
In the square case, writing one such factor as
$P(Z)=P_0(Z^2)+ZP_1(Z^2)$ acquires the root
$-P_0(V)/P_1(V)$ by one field inversion. The denominator is nonzero
because $\deg P_1<f$. The existing derivative multiplier then gives
the legal modular readout.

This is another implementation of the same global query. It improves
the parameter-degree description from $4m$ to $2m$; it does not
change the query's success event or establish its probability.

## 3. A single ratio always generates the odd-degree field

Take one pair with coefficients $C\ne D$ and write
$V=q_D(\alpha)/q_C(\alpha)$. The equation

$$
             (V-1)\alpha^2+(VC-D)\alpha-(V-1)=0
$$

is a nonzero polynomial equation of degree at most two over
$\mathbb Q(V)$. It cannot be the zero polynomial, since that would
require $V=1$ and $C=D$. Therefore
$[K_t:\mathbb Q(V)]\le2$. This degree divides the odd integer $d$,
so it is one. There is no restriction such as $3\nmid d$.

For a single pair, $\mathcal S_j(t,Z)$ is consequently either
irreducible of degree $2d$, or the product of two distinct monic
irreducible polynomials of degree $d$. It is reducible over
$\mathbb Q$ exactly when the pair is square in $K_t$.
Rational polynomial factorization and the preceding root formula
give a complete polynomial-cost test and certificate for each
supplied specialization.

The same primitivity holds generically over $\mathbb Q(T)$. The
generic root field has odd degree $d$ over $\mathbb Q(T)$, and the
same quadratic equation bounds its degree over $\mathbb Q(T,V)$
by two. The ratio is generically nonsquare by the simple-zero
argument for $q_D/q_C$. Hence $\mathcal S_j(T,Z)$ is irreducible
over $\mathbb Q(T)$, of degree $2d$ in $Z$.

## 4. The quadratic parameter equation is an elliptic model

Work now with the generic single-pair curve

$$
                        Z^2q_C(Y)=q_D(Y).
$$

In its function field set

$$
 z=Y-Y^{-1}
     =\frac{D-CZ^2}{Z^2-1},\qquad
 W=(Z^2-1)(2Y-z).
$$

The denominators are nonzero as rational functions. Since
$Y^2-zY-1=0$, these coordinates give

$$
 W^2=\Delta(Z),\qquad
 \Delta(Z)=(D-CZ^2)^2+4(Z^2-1)^2.
$$

Conversely,

$$
             Y=\frac{D-CZ^2+W}{2(Z^2-1)}.
$$

This proves birationality. As a quadratic in $Z^2$, $\Delta$ has
nonzero leading and constant coefficients $C^2+4$ and $D^2+4$.
Its discriminant is $-16(C-D)^2\ne0$. Thus the quartic has four
distinct roots and its smooth projective curve has genus one.
The point $(Z,W)=(1,D-C)$ is rational, so this is an elliptic curve
after a rational base point is chosen.

The completion parameter is the rational function

$$
                         T=-Y-\frac{2}{L(Y)^{2r}H(Y)}.
$$

Its degree on the elliptic curve is $2d$. Indeed its degree on
the rational $Y$-line is $d$, and the curve has degree two over
that line. The coordinate $Z$ has degree two on the curve.

The involution over $\mathbb Q(Z)$ sends $Y$ to $-1/Y$.
It does not fix $T$: at $Y=\infty$ the latter has a pole, whereas
at $Y=0$ it has the finite value $2/N^{2r}$. Therefore $T$ generates
the quadratic extension of $\mathbb Q(Z)$. In particular
$\mathcal S_j$ has degree exactly two in $T$.

If $a(Z)T^2+b(Z)T+c(Z)$ denotes this polynomial over $\mathbb Q(Z)$,
its discriminant has squareclass $\Delta(Z)$:

$$
                  b(Z)^2-4a(Z)c(Z)
                        \in\Delta(Z)\,\mathbb Q(Z)^{\times2}.
$$

Both square roots generate the same quadratic function field; this
also follows by reducing $T$ to a linear expression in $Y$ using
$Y^2-zY-1=0$. The equation is a low-degree description of the
cover, not a rational parametrization of the elliptic curve.

## 5. What this geometry does not construct

A rational point on the elliptic curve has rational $Y$, or lies
over $Y=\infty$. If its value of $T$ is finite, the defining
equation gives a rational root of $F_t$. Thus rational-point
generation on this elliptic curve does not produce a specialization
with irreducible $F_t$ of degree $d>1$. In particular it cannot
directly produce the source's odd-integer Eisenstein parameters.

A useful specialization instead has a fibre of the degree-$2d$
map $T$ consisting of two irreducible degree-$d$ closed points,
exchanged by $Z\mapsto-Z$. This is precisely the two-factor
criterion above. It is a condition on degree-$d$ divisors, not
merely on rational points of the elliptic curve.

One standard possible shortcut would factor the $T$-map through
a degree-$d$ morphism to another elliptic curve, followed by a
degree-two map to the projective line. That factorization is
impossible for this map. A finite morphism between smooth genus-one
curves in characteristic zero is unramified. Pulling back the pole
divisor of a degree-two function would therefore give either only
simple poles or only double poles.

The actual $T$ has both. Over each of the two points at
$Y=\infty$, it has a simple pole. At each of the four distinct
roots of $q_Cq_D$, the double cover of the $Y$-line is ramified,
and $T$ has a double pole. At the two points over $Y=-N$ it has
pole order $2r$; these are unramified since
$q_i(-N)=N(N-C_i)-1\ne0$. None of these poles cancels in
$-Y-2/(L^{2r}H)$. The mixed pole orders contradict the proposed
factorization. This excludes that specific isogeny construction,
not every possible construction using degree-$d$ divisors.

There is also a short field-theoretic obstruction to quadratic base
substitution. Put $B=\mathbb Q(T)$, $K=\mathbb Q(Y)$ and
$E=K(\sqrt V)$ for the single ratio. We have $[K:B]=d$ odd and
$\mathrm{Norm}_{K/B}(V)=1$. If a quadratic field $B(\sqrt a)$
lay in $E$, oddness would give $K\cap B(\sqrt a)=B$ and
$E=K(\sqrt a)$. Thus $V=ab^2$ for some $b\in K^\times$.
Taking norms gives $1=a^d\mathrm{Norm}(b)^2$, forcing $a$ to be
a square in $B$, a contradiction. Hence $E/B$ has no quadratic
intermediate field. In particular, a degree-two rational parameter
substitution cannot make this pair generically square: its compositum
with $K$ would then equal $E$. This is an obstruction to that
specific base-change construction, not a bound on integer
specializations or on higher-degree changes of source.

Finally, the controlled $C_i$ and prescribed short $t$ depend on
the same original public images. The elliptic model and the
quadratic-in-$T$ norm polynomial supply exact per-specialization
tests; they do not change this source law, acquire all exceptional
integer parameters, or prove a positive or negative density for
the useful event. The field, ratio units and all tests preserve
the saved-root law, but their success frequency remains unproved.
