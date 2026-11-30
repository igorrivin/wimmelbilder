# Complete square-kernel pooling across odd-degree fields

For elements supplied in several odd-degree number fields, the complete
square kernel in their full tensor algebra can be computed without
constructing that algebra or multiplying the written field degrees.
The algorithm uses one existing kernel computation per field and one
rational squareclass computation. Its root certificates are products
of separately written field elements, rather than coordinate arrays
in the potentially enormous tensor algebra.

This gives an actual readout cost saving and identifies exactly which
local relations can participate. It does not turn one planted smooth
value into a useful relation. In particular, rational norm pooling
cannot create an original field-row direction when every local
norm-normalized kernel is zero.

## 1. The exact transfer theorem

Let $K_1,\ldots,K_m$ be number fields of odd degrees $d_i$, and set

$$
 \mathcal A=K_1\otimes_{\mathbb Q}\cdots\otimes_{\mathbb Q}K_m.
$$

This is the full finite etale algebra; no linear-disjointness premise
is required. Supply nonzero $x_i\in K_i$ and put
$n_i=\mathrm N_{K_i/\mathbb Q}(x_i)\in\mathbb Q^\times$.
Write $\iota_i$ for the canonical embeddings into $\mathcal A$.
Then

$$
 \prod_i\iota_i(x_i)\in\mathcal A^{\times2}
 \quad\Longleftrightarrow\quad
 \left\{
 \begin{array}{l}
 x_i n_i\in K_i^{\times2}\text{ for every }i,\\
 \prod_i n_i\in\mathbb Q^{\times2}.
 \end{array}\right.                                      \qquad(1)
$$

Here being a square in the full algebra means being a square in
every simple factor. It does not mean being a square in just one
selected compositum component.

To prove necessity, let $D=\prod_i d_i$. The full norm to
$\mathbb Q$ of the product is
$\prod_i n_i^{D/d_i}$. Every exponent is odd, so a square product
has $\prod_i n_i$ rationally square. The norm to $K_i$ is

$$
 x_i^{D/d_i}\prod_{j\ne i}n_j^{D/(d_i d_j)}.
$$

Again all exponents are odd. Its squareclass in $K_i$ is that of
$x_i\prod_{j\ne i}n_j$. Combining this with the rational square
$\prod_j n_j$ proves that $x_i n_i$ is square. These norms are
determinants on the full free algebra; the argument remains valid
when the tensor algebra is a product of fields.

Conversely, acquire $u_i^2=x_i n_i$ and $q^2=\prod_i n_i$.
The literal certificate is

$$
                 \left(\frac{\prod_i\iota_i(u_i)}q\right)^2
                           =\prod_i\iota_i(x_i).       \qquad(2)
$$

The degree product $D$ occurs only in this proof. Neither the
algorithm below nor its certificate format constructs a $D$-entry
coordinate vector.

If the fields are linearly disjoint, their tensor algebra is their
field compositum and (1) is also the complete compositum criterion.
Without that hypothesis the single-component assertion is false.
For example, $\mathbb Q(\sqrt[3]2)$ and
$\mathbb Q(\zeta_3\sqrt[3]2)$ are distinct cubic fields with
intersection $\mathbb Q$. Their compositum has degree six and
contains $\sqrt{-3}$, although neither cubic does. Their full tensor
also has a cubic factor, so it correctly does not make $-3$ square.
A common selected root modulo $N$ supplies no identification of
the two fields over $\mathbb Q$.

## 2. Computing the entire kernel

In field $K_i$, supply atoms $x_{ij}\ne0$, $1\le j\le k_i$.
For a binary label $b_i$ define

$$
 \Gamma_i(b_i)=\prod_jx_{ij}^{b_{ij}},\quad
 n_{ij}=\mathrm N_{K_i/\mathbb Q}(x_{ij}),\quad
 N_i(b_i)=\prod_j n_{ij}^{b_{ij}}.
$$

Compute the rational norms by exact multiplication matrices and
determinants. Apply the
[complete supplied-field kernel reader](number-field-square-kernel.md)
to the actual atoms

$$
                        y_{ij}=x_{ij}n_{ij}.
$$

This acquires a basis of

$$
 V_i=\{b_i:\Gamma_i(b_i)N_i(b_i)\in K_i^{\times2}\}
$$

and an exact root for each literal binary basis product. Let the
basis vectors be $b_{i\ell}$ and their roots be $u_{i\ell}$, so

$$
 u_{i\ell}^2=\Gamma_i(b_{i\ell})N_i(b_{i\ell}).       \qquad(3)
$$

Next form the rational columns $N_i(b_{i\ell})$ for all blocks.
The gcd-free rational squareclass algorithm acquires their entire
binary kernel, with rational square roots of each selected product.
It uses integer gcds, integer square tests and binary linear algebra;
the norm numerators and denominators need not be factored.

The direct sum of the local basis-coordinate maps is injective.
By (1), projecting the rational kernel through those maps gives
exactly

$$
 V_{\mathcal A}=
 \left\{(b_1,\ldots,b_m):
       \prod_i\iota_i(\Gamma_i(b_i))\in\mathcal A^{\times2}\right\}.
                                                               \qquad(4)
$$

In particular, if $w=\sum_i\dim V_i$ and the rational column matrix
has rank $r$, the full tensor kernel has dimension exactly $w-r$.
Empty local kernels contribute no columns. There is no enumeration
of $2^w$ products.

The same algorithm also handles rows already spread across fields.
For a common index $1\le j\le k$, let row $j$ be the factored pure
tensor $\prod_i\iota_i(x_{ij})$. Compute each local normalized
kernel $V_i\subseteq\mathbb F_2^k$ and put
$n_j=\prod_i\mathrm N_{K_i/\mathbb Q}(x_{ij})$. The complete answer is

$$
 \left(\bigcap_i V_i\right)\cap
 \left\{e:\prod_j n_j^{e_j}\in\mathbb Q^{\times2}\right\}.
$$

Binary intersections and the same rational computation acquire it.
Local reader certificates are combined with the exponent corrections
below. This formulation directly accommodates one saved-seed row
whose acquired atoms lie in several fields.

## 3. Exact roots for the original binary labels

The basis-coordinate computation uses XOR, whereas multiplying the
roots in (3) adds integer exponents. The correction must be retained.
For a selected rational-kernel label $e_{i\ell}$, put

$$
 a_{ij}=\sum_\ell e_{i\ell}b_{i\ell j},\quad
 b_{ij}=a_{ij}\bmod2,\quad t_{ij}=\lfloor a_{ij}/2\rfloor.
$$

The rational algorithm supplies an actual $q\in\mathbb Q^\times$
with

$$
 q^2=\prod_{i,\ell}N_i(b_{i\ell})^{e_{i\ell}}
                  =\prod_{i,j}n_{ij}^{a_{ij}}.
$$

The correct root for the original binary product is

$$
 \beta_b=
 \frac{\prod_{i,\ell}\iota_i(u_{i\ell})^{e_{i\ell}}}
      {q\prod_{i,j}\iota_i(x_{ij})^{t_{ij}}},
 \qquad
 \beta_b^2=\prod_{i,j}\iota_i(x_{ij})^{b_{ij}}.        \qquad(5)
$$

All rational norm correction factors cancel in this expression.
Thus the certificate can be checked by the original field
multiplications, rational arithmetic and the recorded exponent
equalities, without constructing the tensor algebra.

## 4. Complete work and legal modular evaluation

Let $L$ include the total written field and atom bit lengths and
$k=\sum_i k_i$. Rational norms and the modified atoms have
$\mathrm{poly}(L,k)$ bit length. The direct odd-degree reader gives
the complete expected bound

$$
          \sum_i(d_i!)^{O(1)}\mathrm{poly}(L,k+1),      \qquad(6)
$$

with absolute exponents, plus polynomial work for rational pooling
and the corrections. Each first-stage product uses at most $k_i$
atoms, each second-stage certificate at most $k$ first-stage roots,
and $0\le t_{ij}\le k_i/2$. Standard multiplication-height and
trace-Gram bounds therefore keep every separately written
certificate polynomial in the original input size. No factor
depending on $(\prod_i d_i)!$ is incurred.

For modular readout, each field must have its own legal public map
on the required integral localization. There is no ring map from
the rational algebra $\mathcal A$ to $\mathbb Z/N$. Formula (5)
is evaluated instead by multiplying the separately acquired local
images and the rational correction in the target ring.

One sufficient executable setup is a monic presentation
$K_i=\mathbb Q(\theta_i)$ with polynomial $f_i$, a public root
$m_i\bmod N$, and $f_i'(m_i)$ a unit. Require the rational
coordinate denominators of the input atoms to be units modulo $N$,
as well as the atom images. Require also that BOTH the reduced
numerator and denominator of every rational norm $n_{ij}$ be
coprime to $N$; its defined modular image must be a unit. These
are actual gcd tests. A proper gcd is a factor exit; a whole-modulus
failure is not silently treated as an inverse.

For each root $u$ in (3), clear its squared radicand with an integer
$T$ built from those already legal rational denominators. Then
$Tu$ is integral and $f_i'(\theta_i)Tu$ lies in
$\mathbb Z[\theta_i]$ by the trace-dual formula. Its evaluation
divided by $T f_i'(m_i)$ acquires a legal modular image of $u$.
This avoids inverting arbitrary denominators of an unnormalized
root representation. The rational $q$ in (5) is also a unit:
its reduced numerator and denominator have no prime factor in
common with $N$, because its square is a product of rational units.
Thus every division in the evaluated certificate is justified.

If completed input labels have an acquired seed-incidence matrix,
apply that matrix to the output kernel and retain a basis of its
image. Its rank, rather than $w-r$ alone, is the number of useful
private directions. Public square corrections attached to those
labels are divided out as well. With the retained complete private
root fibers, useful rank $s$ gives the usual joint success
$1-2^{-s}$. Copies and rational helper rows have their actual
incidence; they are not new saved seeds.

A completed seed row may itself use atoms from several fields.
In that case take the inverse image of (4) under its supplied
binary atom-incidence map, and apply the corresponding integer
exponent correction from (5). Rational factors needed to align
the row with its saved square image are actual atoms, or are
incorporated into the field atoms before the computation. They
cannot be omitted merely because they are public.

## 5. What the planted one-point source supplies

The [degree-flexible one-point source](degree-flexible-planted-point.md)
really acquires a new odd-degree field after each eligible point,
with a complete factorization of one smooth value. The preceding
algorithm can pool records from those different fields without
expanding their compositum. This is a readout improvement on actual
inputs, rather than an assertion that they occupy one common field.

There is genuine rational norm-support reuse, with a precise
normalization. Write the primitive field form as $F$ of degree $d$
and leading coefficient $A$, let $\alpha$ be its affine root and
$\theta=A\alpha$. For a point $(a,b)$, the integral atom

$$
             x=Aa-b\theta
 \quad\hbox{satisfies}\quad
             \mathrm N(x)=A^{d-1}F(a,b).
$$

Since $d$ is odd, its rational norm class is exactly that of the
acquired smooth value $F(a,b)$. The content has already been
removed from the factored value. This identity requires no
factorization of the leading coefficient.

However, this integral atom has modular image
$A G(a,b)/Q$ in the source notation. At a top point with
$-G(a,b)=p n_P$, alignment to the parent $p$ uses the rational
multiplier $-Q/(A n_P)$. Its squareclass is not generally trivial.
For the aligned atom, the rational norm class includes that
multiplier, since a rational rescaling $x\mapsto cx$ changes
$\mathrm N(x)$ by $c^d$. In particular, new leading-coefficient
or rational correction classes cannot be discarded from the
pooling budget. The norm-normalized local class itself is
unchanged by this rescaling: $x\mathrm N(x)$ is multiplied by
the known square $c^{d+1}$.

The leading-coefficient, derivative and point-unit gates are
acquired by the source. Its smooth-value prime factors can be
gcd-tested individually against $N$; on a nonfactor branch they
are units. Thus the legal-readout conditions above can be imposed
without factoring an original-size integer. Their cost is
polynomial in the acquired records.

The remaining arithmetic requirement is visible in the algorithm:
one needs actual nonzero local kernels of $x\mapsto x\mathrm N(x)$
and a useful rational cancellation among their columns. With just
one atom in a field, its local kernel is nonzero exactly when that
atom is a rational squareclass in the field. A smooth norm alone
does not assert this. If every field's local kernel is zero, no
tensor relation can use any of those field atoms; rational helper
rows cannot restore those missing directions.

There is a sharper consequence for the actual ratios in the
[planted square-cofactor construction](planted-square-cofactor-ideals.md).
Those ratios already have square rational norms: the common incoming
prime and leading normalization cancel, leaving the square of the
ratio of the supplied cofactors. Their local normalized kernels are
therefore exactly their original global-square kernels, and every
rational norm column is zero. For such lists in separate odd-degree
fields, the full tensor kernel is the direct sum of the local
kernels. Two nonsquare ratios in different fields do not become a
square by this pooling. Rational rescalings do not create missing
local directions, and their added rational columns still have to
cancel. This source consequence uses its actual norm identity,
not a heuristic about independent fields.

Consequently this pooling avoids multiplication of written degrees
and can reuse already acquired norm support, but supplies no new
local-kernel probability, shared-source rank bound, or complete
factorer recurrence. Those source requirements remain to be proved
under the actual planted-field law and actual saved-seed incidence.

## 6. Pooling over a supplied common odd-degree base

The same exact theorem applies over an explicitly acquired number
field $F$ of odd degree over $\mathbb Q$. Supply fields $K_i/F$
of odd relative degree, explicit embeddings and relative bases.
Put $\mathcal A_F=\bigotimes_F K_i$ and
$n_i=\mathrm N_{K_i/F}(x_i)$. Then

$$
 \prod_i\iota_i(x_i)\in\mathcal A_F^{\times2}
 \quad\Longleftrightarrow\quad
 x_i n_i\in K_i^{\times2}\ \text{for all }i
 \quad\text{and}\quad \prod_i n_i\in F^{\times2}.
$$

The partial- and total-norm proof is identical, using odd relative
degrees. Local normalized kernels are acquired in the $K_i$;
the final pooled kernel is now acquired by the supplied-field reader
in $F$, instead of rational gcd-free arithmetic. Formula (5) holds
with $q\in F$ and the acquired embeddings. Direct-sum blocks and
general pure-tensor rows are handled as above.

The work is the sum of the local readers and one reader in $F$,
plus polynomial exact relative-norm and certificate arithmetic in
the supplied presentations. Since all absolute degrees are odd,
the direct odd-degree bounds apply to each reader. There is no
reader whose degree is $[F:\mathbb Q]\prod_i[K_i:F]$.

For modular readout, require compatible public specializations of
the supplied base and field orders and the certificate localizations.
Require explicitly that the relative norm images are units, with
legal coordinate denominators and derivative inverses for the
trace-dual root evaluations. Then the pooled root $q$ can be legally
evaluated in $F$ and its image is a unit because its square is a
product of norm units. Unit images of $x_i$ alone do not imply this
premise. No claim is made here for a compact cancellation of a
nonunit pooled denominator across arbitrarily many fields.

An acquired shared base can therefore reduce the remaining pooling
to a smaller field. The independent planted one-point source does
not supply such a common base, compatible embeddings, or a new
local normalized-kernel rate. None is inferred from the fact that
the separate defining polynomials have a common residue root.
