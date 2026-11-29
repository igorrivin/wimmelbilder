# A growing-degree Gram anchor with complete private root fibers

Fix an odd semiprime $N=pq$ with distinct prime factors. For every public
$g\ge1$ and $s\ge1$, the following source acquires, in expected work
polynomial in $g+s$ and $n=\mathrm{bitlength}(N)$:

- a monic integer polynomial $A$ of degree $g$, with simple negative real
  roots and coefficients of $O(gn)$ bits;
- a unit square $P=A(0)\bmod N$ and its saved private root;
- unit square images $R_1,\ldots,R_s$ with $\prod_iR_i=P$, together
  with private roots that, conditional on all public source data, are
  independent and uniform in their full four-element root fibers.

This acquires the product interface for an anchor of arbitrary degree.
It does not construct the required later interpolation. Section 6 does
remove a separate irreducibility gate once a suitable interpolation
has been acquired: exact factorization and gcds select a field component
or return a factor of $N$.

## 1. Actual source and initialized continuants

Draw independent uniform units $x_1,\ldots,x_g$ modulo $N$ and set

$$
 r_i=x_i^2,\qquad d_1=r_1,\qquad
 d_i=r_i+r_{i-1}^{-1}\quad(2\le i\le g).
$$

All inversions in this public construction are of the verified units
$r_i$. Define the residue polynomials

$$
 K_0=1,\quad K_1=T+d_1,\quad
 K_i=(T+d_i)K_{i-1}-K_{i-2}\quad(i\ge2).
$$

Writing $P_0=1$ and $P_i=\prod_{j=1}^i r_j$, induction gives

$$
 K_i(0)=P_i.
$$

Indeed, the first step is initialized by $d_1=r_1$, and

$$
 (r_i+r_{i-1}^{-1})P_{i-1}-P_{i-2}
       =r_iP_{i-1}=P_i.
$$

This is also an actual Gram construction over $\mathbb Z/N\mathbb Z$.
Let $B$ be lower bidiagonal, with diagonal entries $x_i$ and
subdiagonal entry $x_{i-1}^{-1}$ in row $i$. Then $BB^{\mathsf T}$ has
diagonal $d_i$ and both adjacent off-diagonals equal to one. Its leading
$i$ by $i$ determinant is $(\prod_{j\le i}x_j)^2=P_i$. The
continuants are the characteristic polynomials with convention
$\det(TI+BB^{\mathsf T})$. The source need not construct or disclose
the private matrix $B$.

Choose the unique integer lift $D_i\in[3,N+2]$ of each $d_i$. Apply the
same recurrence over $\mathbb Z[T]$ to these $D_i$, and set
$A=K_g$. Reduction modulo $N$ gives the preceding residue recurrence,
so $A(0)\equiv P_g\pmod N$. The integer $A(0)$ need not itself be a
perfect square. The assertion is about its residue modulo $N$.

## 2. Exactly what is public and what remains fresh

The full public source includes $(D_i)$, or equivalently $(d_i)$,
and the prefix squares $P_i$. The diagonal determines all the original
squares by the actual triangular inverse

$$
 r_1=d_1,\qquad r_i=d_i-r_{i-1}^{-1}.
$$

For outputs of this source these recovered pivots are units. Thus
conditioning on the public diagonal discloses exactly the original
square tuple, without selecting among its private CRT signs.

Put $p_0=1$ and $p_i=\prod_{j\le i}x_j$. The map from the $x_i$ to
the $p_i$ is a bijection, with inverse

$$
                     x_i=p_i p_{i-1}^{-1}.
$$

It restricts to a bijection between the full product of root fibers
$x_i^2=r_i$ and the full product of root fibers $p_i^2=P_i$, with
$p_0=1$ fixed. Consequently, conditional on the entire public
diagonal, the $p_1,\ldots,p_g$ are independent uniform choices in
their respective four-element fibers. In particular $p_g$ is a fresh
uniform root of $P=P_g$.

One must not replace this conditioning statement by a claim that the
final polynomial alone recovers all pivots. The full diagonal and
prefix squares are retained as public data. Any later selection using
only these public data and independent public coins preserves the
conditional fiber law; root-dependent rejection or disclosure needs
a separate argument.

## 3. Splitting the anchor square into any number of images

Independently draw uniform units $y_1,\ldots,y_{s-1}$ and define

$$
 y_s=p_g\left(\prod_{i<s}y_i\right)^{-1},\qquad R_i=y_i^2.
$$

Then $\prod_iR_i=P$ exactly. For fixed public diagonal and a public
tuple $(R_i)$ satisfying this product constraint, the map

$$
 (p_g,y_1,\ldots,y_{s-1})\longleftrightarrow(y_1,\ldots,y_s),
 \qquad p_g=\prod_i y_i,
$$

is a bijection between the relevant full root fibers. The left-hand
source has equal mass on every such choice: $p_g$ is a uniform root
of $P$, and the first $s-1$ roots were independent uniform units.
There are therefore exactly $4^s$ equally likely target root tuples.
The public square tuple is uniform among square tuples with product
$P$, but its coordinates are not unconditionally independent under
that constraint.

The statement includes $s=1$, where $y_1=p_g$. More generally the
unused anchor prefix roots $p_1,\ldots,p_{g-1}$ remain independent of
the target root tuple conditional on the public data. There are
$g+s-1$ independent private CRT-sign coordinates in the joint source,
not $g+s$: the saved final anchor root obeys $p_g=\prod_i y_i$ and
cannot be counted as an extra fresh root direction.

This is different from manufacturing a root of a fixed product such
as one. The anchor product $P$ is itself acquired together with a
fresh, undisclosed uniform root. No modular square-root oracle is
used in the split.

## 4. Integer spectrum, Bezout identity, and the unit scope

The integer recurrence is the determinant of the real symmetric
tridiagonal matrix with diagonal $D_i$ and adjacent entries one.
Since $D_i\ge3$, its quadratic form is positive definite: bound each
cross term $2v_iv_{i+1}$ below by $-v_i^2-v_{i+1}^2$. Every eigenvalue
is positive. For any eigenvalue, the tridiagonal equations determine
all vector coordinates from the first one, which cannot vanish in
a nonzero eigenvector. Each eigenspace is one-dimensional; real
symmetric diagonalization then gives a simple spectrum. Thus all
$g$ roots of $A$ are distinct and negative.

There is also a literal polynomial inverse certificate. Define
$Q_0=0$, $Q_1=1$, and propagate the same recurrence

$$
                 Q_i=(T+D_i)Q_{i-1}-Q_{i-2}.
$$

Direct substitution gives the constant Wronskian

$$
                  K_{i-1}Q_i-K_iQ_{i-1}=1.
$$

Hence $K_{g-1}$ has the explicit inverse $Q_g$ in
$\mathbb Z[T]/(A)$. This conclusion needs no irreducibility premise.
If $A$ is irreducible, $K_{g-1}(\alpha)$ is therefore a global unit
in the number field and already a unit in the displayed monogenic
order. The recurrence similarly gives

$$
             \mathrm{Res}(K_i,K_{i-1})=(-1)^{i(i-1)/2}.
$$

These are adjacent-pair statements. They do not supply all earlier
prefixes as units in the final field. For example,

$$
 K_3(-D_1)=D_1-D_3,
 \qquad
 \mathrm N_{\mathbb Q(\alpha)/\mathbb Q}(K_1(\alpha))=D_3-D_1
$$

when $K_3$ is irreducible. This need not be $1$ or $-1$.
The anchor's constant term is not generally a unit norm either.
Also, the anchor itself has a totally real signature; the construction
does not acquire a complex-signature field. Counting its degree and
actual unit rows is necessary in any later composition.

## 5. Complete source cost and remaining acquisition

A uniform residue proposal has unit probability
$\varphi(N)/N=(1-1/p)(1-1/q)\ge8/15$. Rejection until a unit therefore
has constant expected repetitions. A proper gcd can instead return
a factor immediately. There are $g+s-1$ such independent unit draws;
all modular multiplication, inversion, lifting, and prefix operations
have polynomial bit cost. If observation of running time is part of
the public history, pad the bounded deterministic arithmetic on an
accepted seed to a public polynomial schedule. The number of preceding
rejections is independent of that final uniform unit. The subsequent
diagonal and polynomial construction uses only public squares.

For the coefficient one-norm, the recurrence gives

$$
 \|K_i\|_1\le (N+3)\|K_{i-1}\|_1+\|K_{i-2}\|_1
                  \le (N+4)^i.
$$

The same elementary bound applies to the auxiliary Bezout sequence.
Thus all coefficients have $O(g\log(N+4))$ bits. Multiplication by
$T+D_i$ takes only a linear number of coefficient operations at step
$i$; storing or computing all prefixes has polynomial total work in
$g,n$. No matrix determinant expansion, enumeration of private roots,
or factorization of $N$ is required.

The construction is a factor-or-source algorithm with expected work
polynomial in $g+s,n$. Its source conclusion is conditional on returning
the source rather than an earlier verified factor. Later admission
tests may be applied publicly, but their success rate and repeated
acquisition work are not provided by this source theorem.

## 6. Extracting a field component without an irreducibility gate

Here is an actual further polynomial-work operation on a supplied
interpolation. Suppose $g<2s$ and monic integer quadratics $h_i$ have
been acquired with

$$
 h_i(0)\equiv R_i\pmod N,\qquad
 \mathrm{Res}(A,h_i)\in\{1,-1\}.
$$

Set $H=\prod_i h_i$ and $F=H-A$. Then $F$ is monic of degree $2s$,
$F(0)\equiv\prod_iR_i-P=0\pmod N$, and

$$
                    \mathrm{Res}(F,h_i)=\mathrm{Res}(A,h_i)\in\{1,-1\}.
$$

The minus sign on $A$ makes no difference because $\deg h_i=2$.
Assume the actual public polynomial $F$ has no real roots, a condition
that can be verified by exact real-root isolation. There is no
irreducibility assumption on $F$.

Factor it over $\mathbb Q$ as $F=\prod_j f_j^{e_j}$, with distinct
monic irreducible integer $f_j$. Exact polynomial factorization has
polynomial bit cost in the supplied degree and coefficient length;
for example it is the rational-field instance of
[Lenstra, Theorem 4.5](https://ir.cwi.nl/pub/2541/2541D.pdf).
The factor coefficients also have polynomial bit length. Multiplicativity
of the integer resultant gives

$$
             \prod_j\mathrm{Res}(f_j,h_i)^{e_j}\in\{1,-1\},
$$

so every individual $\mathrm{Res}(f_j,h_i)$ is $1$ or $-1$.

Compute $\gcd(f_j(0),N)$ for every factor. A proper gcd is already a
factor of $N$. Otherwise every gcd is $1$ or $N$, and at least one is
$N$: if all were one, their product $F(0)$ would be a unit modulo
$N$, contrary to $F(0)\equiv0$. Select such a factor $f_j$ by a public
rule and put $K=\mathbb Q[T]/(f_j)$, with generator $\alpha$.

The map $\alpha\mapsto0\pmod N$ is an actual unital ring evaluation
of $\mathbb Z[\alpha]$, since $N\mid f_j(0)$. Every
$h_i(\alpha)$ is a unit already in this order: its integer
multiplication matrix has determinant $\mathrm{Res}(f_j,h_i)=\pm1$,
and the adjugate supplies an integer inverse. Thus the specialization
of the units and inverses has no derivative or denominator gate, and
their images are still the prescribed $R_i$.

Every conjugate root of $f_j$ is a root of the real-root-free $F$.
Consequently $K$ is totally imaginary, of even degree $d\le2s$, and
its unit free rank is $d/2-1\le s-1$. All $s$ supplied unit rows
survive this component selection. Their norms are in fact positive,
so the individual resultants for the selected imaginary field equal
$1$ rather than $-1$; negative signs do not introduce an additional
failure branch.

All selection and verification use public data. The full private root
law from Section 3 therefore survives, including conditioning on a
particular selected component. The exact relation engine and
[torsion-image pooling](torsion-image-pooling.md) then apply to an
admitted model, with their complete costs charged. In particular,
irreducibility of $F$ need not be an acquisition event.

The operation is polynomial in the complete supplied interpolation
description. It does not acquire the $h_i$, their required resultants,
or the no-real-root condition at a useful rate. Those are the remaining
joint-construction requirements. No improved complete factoring bound
is claimed here.

The local [checked finite core](tridiagonal-gram-anchor-formalization.md)
derives diagonal injectivity, the literal constant-term recurrence,
an actual adjacent Bezout inverse, and explicit cumulative-product
equivalences on the full square fibers. Its eight checked claims do
not include the matrix or spectrum arguments, product-split probability,
component extraction, admission, or runtime statements above.
