# An acquired common component for two public number-field models

Two independently acquired models can be placed in a common field
without assuming a compositum, a compatible specialization, or a
monogenic order. The operation below either returns a proper factor,
rejects an explicit discriminant guard, or constructs a common
component with legal polynomial transports. Its bit work is polynomial
in the two complete input descriptions.

The distinction from a direct product is substantive. A selected
common component can identify elements from the two fields. The
operation acquires that component and its maps; it does not assert
that the resulting joint relation lattice has a new seed direction.

## 1. Actual input and the rejection guards

Let $N=pq$ for distinct odd primes. Supply monic irreducible
polynomials $F_1,F_2\in\mathbb Z[Y]$, of positive degrees
$d_1,d_2$, and public integers $\rho_1,\rho_2$ satisfying

$$
                         F_i(\rho_i)\equiv0\pmod N.
$$

The models are $K_i=\mathbb Q(\alpha_i)$ with $F_i(\alpha_i)=0$.
Supply their actual unit atoms and inverse certificates. It suffices
that these are integral polynomials in $\alpha_i$. Rational
coordinate descriptions also work when their explicit denominators
are checked coprime to $N$. Their modular images are already
specified by $\alpha_i\mapsto\rho_i$.

The compiler itself only needs nonzero multiplicative atoms with
legal inverse descriptions. A field-unit-rank bound, or the
global-unit intersection conclusion in Section 4, additionally
requires that the atoms and their inverses are algebraic integers.
Rational coordinates alone do not establish that stronger property.
The normalized-unit source supplies explicit integral polynomial
inverses and therefore meets it.

For a shared seed batch, the retained row elements have actual public
monomial images in the original squares, possibly the constant one.
A row may be an atom or a product represented by a binary atom-exponent
column. Retain the corresponding integer seed-exponent columns.
No new private root is assigned to a repeated representation of an
existing image.

Put

$$
                          D=d_1d_2,\qquad M=D(D-1).
$$

Trial division by primes through $M+1$ either returns a proper
factor or establishes $p,q>M+1$. Generating and testing this
finite prime list has polynomial cost in $D$ and the bit length
of $N$. There is no search through primes up to the numerical
modulus. When $D=1$, the cutoff is one and this step is empty.

Compute the discriminants of both polynomials and their gcds with
$N$. A proper gcd returns a factor. A gcd equal to $N$ is a
charged rejected pair. Continue only when

$$
                    \gcd(\mathrm{Disc}(F_i),N)=1
                    \qquad(i=1,2).
$$

Degree-one discriminants are one. These guards are actual tests;
their frequency under a source is not presumed.

## 2. A bounded primitive-element search in the integral tensor order

Construct the order

$$
 R=\mathbb Z[X,Y]/(F_1(X),F_2(Y))
$$

with its literal rank-$D$ integer basis
$X^iY^j$, $0\le i<d_1$, $0\le j<d_2$.
Write $\alpha,\beta$ for the two coordinate classes. Its rational
algebra is the tensor product $K_1\otimes_{\mathbb Q}K_2$.
Monic polynomial reduction supplies its structure constants.
The given public roots supply the actual map

$$
            R\longrightarrow\mathbb Z/N\mathbb Z,\qquad
                          \alpha\mapsto\rho_1,\quad
                          \beta\mapsto\rho_2.
$$

For each integer $c=0,\ldots,M$, form $\gamma_c=\alpha+c\beta$.
Let $P_c$ be the $D$-by-$D$ integer matrix whose columns are the
coordinates of $1,\gamma_c,\ldots,\gamma_c^{D-1}$ in the displayed
basis, and put $\Delta_c=\det P_c$.

Compute $\gcd(\Delta_c,N)$. A proper gcd returns a factor.
A gcd equal to $N$ skips this value of $c$. A gcd equal to one
selects it. One such selection or an earlier factor is guaranteed.

To prove the guarantee, work over an algebraic closure of
$\mathbb F_p$, and then of $\mathbb F_q$. The discriminant
guards make both input polynomials separable. The $D$ tensor
embeddings are the ordered pairs of their roots, and the value of
$\gamma_c$ at a pair $(x,y)$ is $x+cy$.
Two different pairs with the same $y$ never collide. Two with
different $y$ collide for at most one value of $c$.
Thus at most $D(D-1)/2$ elements of either prime field are bad.

The evaluated power matrix is Vandermonde in the $D$ values
$x+cy$, up to an invertible basis-evaluation matrix. Therefore
$\Delta_c$ vanishes in that prime field exactly when a collision
occurs. The integers $0,\ldots,M$ are distinct modulo each
prime. At most $M$ choices are bad in at least one of the two
characteristics, whereas the menu has $M+1$ choices.

For the selected $c$, write $\gamma=\gamma_c$,
$\Delta=\Delta_c$ and $z=\rho_1+c\rho_2$. The unit gcd
implies $\Delta\ne0$ as an integer, so the same powers are a
rational basis and $\gamma$ generates the full tensor algebra.
There is no additional characteristic-zero exceptional-set charge.

## 3. Actual transports and component selection

The adjugate of $P_c$ gives integer polynomials $A_1,A_2$ of
degree less than $D$ satisfying the literal tensor identities

$$
                       \Delta\alpha=A_1(\gamma),\qquad
                       \Delta\beta=A_2(\gamma).
$$

Compute the characteristic polynomial $\chi(T)$ of multiplication
by $\gamma$. It is monic integral of degree $D$. The tensor
algebra is a product of characteristic-zero fields, and $\gamma$
generates it, so $\chi$ is squarefree and is also its minimal
polynomial. Factor it over $\mathbb Q$:

$$
                          \chi(T)=\prod_\nu f_\nu(T),
$$

where the $f_\nu$ are distinct monic irreducible integer polynomials.
Rational polynomial factorization is the existing exact polynomial
operation used in the
[field-extraction procedure](factor-or-field-extraction.md).

For every factor compute $\gcd(f_\nu(z),N)$. A proper gcd
returns a factor. Otherwise exactly one factor has gcd $N$,
and all other factors have gcd one.

Indeed $\chi(z)\equiv0\pmod N$ by the actual order map.
Moreover, the selected $\gamma$ has distinct values over each
residue algebraic closure, so $\chi$ is squarefree modulo each
prime. Hence at each of $p$ and $q$, exactly one of the rational
factors vanishes at the specified residue $z$. If these two
factor indices differ, the gcd tests return proper factors.
If they agree, there is a unique full-modulus factor.

Choose that factor $f$ and acquire

$$
 L=\mathbb Q(\theta),\qquad f(\theta)=0,\qquad
 \iota_1(\alpha_1)=A_1(\theta)/\Delta,\quad
 \iota_2(\alpha_2)=A_2(\theta)/\Delta.
$$

These are actual unital field embeddings. They are induced by
projection of the tensor algebra to its selected field component;
a unital map from either input field has zero kernel. Reducing the
displayed identities verifies each defining polynomial and transports
every supplied unit and its inverse.

The common specialization is defined on the explicit localized order

$$
                         \mathbb Z[\theta,1/\Delta],
                         \qquad\theta\mapsto z\pmod N,
$$

enlarged by any already verified input denominators. It is not
a homomorphism from the whole rational field into the finite ring.
The adjugate identities and the original order map give
$A_i(z)\equiv\Delta\rho_i\pmod N$, so the transports preserve
every supplied atom image. Both the common algebra and its
compatible evaluation have been acquired.

## 4. The direct factor event and the remaining relation computation

The component tests have an exact factor event: the two residue
specializations choose different rational tensor components.
Its gcd readout uses only the public input. No private-root
comparison is needed for this event, and no source probability
for it is asserted.

If no factor is found, run the existing exact multiplicative-relation
algorithm on the transported atom list in $L$. Project the acquired
integer kernel to the original seed coordinates and apply
[saturation with its actual witnesses](saturated-seed-relation-basis.md).
This can exploit actual identifications inside the selected common
field, rather than pretending that independently presented field
elements already live in the same algebra.

In contrast, forming all quotients of already acquired vertex
representations is covered by the
[spanning-forest compression](shared-root-quotient-readout.md#4-all-quotients-of-acquired-vertex-representations-need-only-a-forest).
Those artificial quotients add no seed-image directions. The present
compiler does not repeal that limitation. A selected common component
also need not provide new seed rank; its actual joint kernel must
be computed.

There is an exact criterion for what the joint kernel adds.
In the selected field, let

$$
 A_i:\mathbb Z^{m_i}\longrightarrow L^\times,\qquad
 G_i=\mathrm{im}(A_i),\qquad
 \mathcal L_i=\ker A_i
$$

be the actual transported row maps and their full relation lattices.
Let $B_i\in\mathbb Z^{s\times m_i}$ be their original-seed
exponent maps, so specialization of $A_i(e)$ is the monomial
$R^{B_i e}$. Define the already acquired seed lattice and the
joint relation lattice by

$$
 \begin{aligned}
 S&=B_1\mathcal L_1+B_2\mathcal L_2,\\
 \mathcal L_{\rm joint}
   &=\{(e_1,e_2):A_1(e_1)A_2(e_2)=1\},\qquad
 B=[\,B_1\ B_2\,].
 \end{aligned}
$$

For $g\in G_1\cap G_2$, choose actual exponent representations
$g=A_1(v_1)=A_2(v_2)$ and put

$$
                  \chi(g)=B_1v_1-B_2v_2\pmod S.
$$

Changing a representation changes its exponent vector by an
individual relation, so $\chi$ is a well-defined homomorphism.
The vector $(v_1,-v_2)$ is a joint relation. Conversely, a joint
relation gives the common element
$A_1(e_1)=A_2(-e_2)$. These two observations prove the exact
image identity

$$
              \mathrm{im}(\chi)
                       =(B\mathcal L_{\rm joint})/S.
$$

Equivalently,
$\mathcal L_{\rm joint}/(\mathcal L_1\oplus\mathcal L_2)$
is the actual group intersection $G_1\cap G_2$. The image identity
is sharper for factoring: new rational seed rank is exactly
the free rank of $\mathrm{im}(\chi)$, not merely the rank of
the common group. Identical transported representations can have
a large common group and $\chi=0$.

For global unit rows, $G_1\cap G_2$ consists of global units in
the embedded field intersection
$\iota_1(K_1)\cap\iota_2(K_2)$. If that field is $\mathbb Q$,
the common group is contained in $\{1,-1\}$; hence no additional
rational seed rank is possible. The two embedded field subspaces,
and whether their intersection has dimension one, are acquired
by rational linear algebra in $L$. No unit basis of the
intersection field is assumed. For arbitrary nonintegral atoms,
its rational multiplicative subgroup can have positive rank;
the global-unit conclusion must not be imported into that case.
Compact row kernels are acquired from the transported atom kernel
by the integer pullback in Section 5.

The [full-tensor comparison](full-tensor-relation-scope.md)
separates this component operation from direct-product or full-tensor
pooling. Operationally, one need not acquire generators of the
abstract group intersection: acquire $\mathcal L_{\rm joint}$,
project it by the literal matrix $B$, and use integer linear
algebra on the quotient by $S$. Saturation is performed on the
actual seed image with its relation witnesses. Thus the completed
pair operation can test an explicit enlarged event: a direct
factor exit, or a positive increase in the actual seed rank.
It does not give a frequency bound for that event.

## 5. Complete costs and the shared-root law

The numerical menu has $O(D^2)$ entries. All integer matrices have
dimension at most $D$, and the powers used to construct them have
exponent at most $D-1$. Monic reduction, exact determinants,
characteristic polynomials, adjugates, gcds, and rational
factorization have polynomial bit cost in the two polynomial
descriptions and $\log N$. Their intermediate and output bit
lengths are polynomial in those data. The selected $c$ has
$O(\log(D+1))$ bits, and $z$ has polynomial bit length.
No factorization of a large auxiliary integer is required.

Transport the original expanded atoms, not products with huge
numerical exponents. When a source uses a binary exponent matrix
to represent rows, retain that matrix and pull the exact atom
kernel back by integer linear algebra, as in the
[S-unit readout](s-unit-relation-readout.md#3-acquire-atom-relations-then-pull-them-back-to-the-rows).
This charges the actual transported descriptions without expanding
their stored powers.

For two inputs, $D=d_1d_2$ is polynomial in their complete
descriptions. Iterating this construction across many models can
instead produce a product of degrees. Its actual growing dimensions
and coordinate heights remain charged; polynomial cost for one
pair is not a polynomial bound for an unbounded chain of composita.
A source using many shared models must supply a controlled common
dimension or pay that growth.

Every guard, determinant, component choice and relation test uses
only public model data and public seed images. Conditional on
that entire transcript, the original saved-root fibers are retained.
Rows from the two models use the same original seed coordinates;
neither transport nor component selection manufactures independent
private roots. After previous private readout, the existing
spent-span conditioning rule still applies.

This is a complete pair operation with explicit failure guards and
costs. It establishes neither a useful frequency of component
mismatch nor a positive mean increase in the acquired seed rank.
