# An acquired rectangle block and its exact private-root law

A four-atom rectangle gives an explicit integral exponent direction
supported on two atoms, together with a paid source for all four public
square images. Its private roots have three independent directions,
not four. The construction therefore supplies a concrete block
certificate without claiming the independent-seed law of the earlier
[two-supported source](two-supported-exponent-source.md).

There is a general compiler from a linear difference of two split
coefficient polynomials to a dense block direction. The rectangle
instantiates it at size four. Ordinary tensoring of the same source
does give larger public families, but it loses that linear difference
and has only logarithmically many independent private-root directions.
This note records the rectangle prototype. The later
[general block source](growing-block-square-source.md) acquires growing
blocks with all private directions, using a different ideal certificate.
Neither construction has a proved field-admission rate.

## 1. The integral block compiler

Let $S,T$ be disjoint lists of $k\ge2$ positive integer coefficients,
with all $2k$ coefficients distinct. Suppose the actual monic split
polynomials satisfy

$$
 P_S(X)=\prod_{c\in S}(X+c),\qquad
 P_T(X)=\prod_{c\in T}(X+c),\qquad
 P_S(X)-P_T(X)=\epsilon X,\quad\epsilon\in\{1,-1\}.
$$

Define $k_c(Y)=Y^2+cY-1$ and

$$
 H_S(Y)=\prod_{c\in S}k_c(Y),\qquad
 H_T(Y)=\prod_{c\in T}k_c(Y),\qquad H=H_SH_T.
$$

The literal substitution $X=Y-Y^{-1}$ gives the polynomial identity

$$
                  H_S-H_T=\epsilon Y^{k-1}(Y^2-1).
$$

Since $H_S(0)=(-1)^k$, $Y$ is an integral unit modulo $H_S$.
Monic integer division acquires a polynomial $E$ of degree below $2k$
such that $E Y^{k-1}=1\pmod {H_S}$. Consequently

$$
                         U(Y)=1-\epsilon E(Y)H_T(Y)
$$

has the actual remainders

$$
                   U\equiv Y^2\pmod {H_S},\qquad
                   U\equiv1\pmod {H_T}.
$$

It has degree below $4k=\deg H$. These are integral polynomial
congruences, not just pairwise rational compatibility. Every selected
quadratic norm of $Y^2$ is one, and all other component values are one.
Thus $U$ has determinant one as a multiplication operator on
$\mathbb Z[Y]/H$; its adjugate acquires its integral inverse. The
common direction $Y^2$ is also an integral unit. Signed common and
block exponents are therefore acquired at their numerical expansion
cost.

All these operations have polynomial bit cost in the expanded split
polynomials and the numerical exponents. This compiler requires the
displayed split-polynomial identity as actual acquired input. It does
not find integer roots of an arbitrary polynomial, prescribe the
coefficient images, or construct a field with a suitable unit rank.

## 2. A literal four-coefficient instance

Choose distinct positive integers $t,z$ and put

$$
 a=(t+1)(z+1),\qquad b=tz,\qquad
 c=(t+1)z,\qquad d=t(z+1).
$$

The four integers are positive and distinct: $b$ is smallest, $a$
is largest, and $c=d$ would force $t=z$. Direct multiplication gives

$$
                    ab=cd,\qquad a+b-c-d=1.
$$

Thus

$$
 (X+a)(X+b)-(X+c)(X+d)=X.
$$

For $H_S=k_ak_b$ and $H_T=k_ck_d$, the exact identity is

$$
                         H_S-H_T=Y(Y^2-1).
$$

In this case no general inverse computation is necessary. Since
$H_S(0)=1$, an explicit degree-seven block representative is

$$
                   U(Y)=1+\frac{H_S(Y)-1}{Y}H_T(Y).
$$

The quotient is an integer polynomial. Modulo $H_S$ it gives $Y^2$,
and modulo $H_T$ it gives one, by the preceding identity. This is an
actual two-slot supported direction in the four-component integral
order, alongside the common direction. It does not automatically
extend by one to additional unrelated quadratic components; that
would require another integral compatibility certificate.

## 3. A paid conic source for the four images

Let $N=pq$ with distinct odd primes. Trial division through five either
returns a proper factor or leaves $p,q\ge7$. Sample a uniform unit
$\lambda\pmod N$ and compute

$$
             u=\frac{\lambda-\lambda^{-1}}2,\qquad
             v=\frac{\lambda+\lambda^{-1}}2.
$$

Then $v^2-u^2=1$. Require $u,v$ to be units; a proper gcd with $N$
returns a factor, and a failed gate without a factor causes a retry.
Only $t=u^2$ is published from the retained pair. The retained
parameter and both roots remain private.

At a prime $p\ge7$, the rejected unit parameters are precisely those
with $\lambda^2=1$ or $\lambda^2=-1$. If $p\equiv3\pmod4$, at
most two of the $p-1$ units are rejected. If $p\equiv1\pmod4$,
then $p\ge13$ and at most four are rejected. In either case the
conditional pass probability is at least $2/3$. The two prime
coordinates of a uniform unit parameter are independent, so a whole
conic draw passes with probability at least $4/9$. Uniform unit
acquisition and every failed gcd gate have constant expected overhead.

Independently repeat the same operation to obtain private $r,w$ with
$w^2-r^2=1$ and publish $z=r^2$. Choose the positive canonical integer
lift of $t$ and, for example, the canonical lift of $z$ plus $2N$.
These are distinct positive integers of $O(n)$ bits, where
$n=\mathrm{bitlength}(N)$. The four rectangle coefficients therefore
have $O(n)$ bits and public images

$$
 R_a=v^2w^2,\qquad R_b=u^2r^2,\qquad
 R_c=v^2r^2,\qquad R_d=u^2w^2.
$$

Save the corresponding private roots

$$
                   X_a=vw,\quad X_b=ur,\quad X_c=vr,\quad X_d=uw.
$$

This is a polynomial expected-work factor-or-source operation. It
does not assert that the accepted public images are uniform or
independent quadratic residues.

## 4. The exact joint law and the consumed direction

For any retained public $t$, the map

$$
                    (u,v)\longmapsto\lambda=v+u
$$

is a bijection from all unit root pairs with $u^2=t$, $v^2=t+1$
to their accepted conic parameters; its inverse is the displayed
parameterization. Every such pair is admitted because the unit gates
depend only on the two public squares. Conditional on the public
transcript, $(u,v)$ is therefore uniform on all $4^2$ root pairs.
The second retained conic gives an independent pair $(r,w)$ with
the same law conditional on $z$.

The four output roots obey the exact relation

$$
                              X_aX_b=X_cX_d.
$$

At either prime, the map from four latent signs to the four product
signs has rank three over $\mathbb F_2$ and kernel consisting of
simultaneously flipping all four latent signs. Its image consists
exactly of sign tuples satisfying the displayed relation. Across the
two primes, each output tuple has four latent preimages. Hence the
output is exactly uniform on the $4^3=64$ root tuples satisfying
$X_aX_b=X_cX_d$, conditional on all the public data.

Any three of these four roots are independent uniform members of
their individual four-root fibers; the fourth is determined by the
relation. For a supplied integer exponent vector
$e=(e_a,e_b,e_c,e_d)$, the product $\prod_iX_i^{e_i}$ is uniform
on its four-root fiber precisely when

$$
               e\bmod2\notin\{(0,0,0,0),(1,1,1,1)\}.
$$

Indeed these are exactly the two characters trivial on the rank-three
sign image. If all four exponents are odd, the remaining root sign is
already fixed: $X_aX_bX_cX_d=R_cR_d=R_aR_b$, a public value.
Thus merely making $e$ primitive does not recover a fresh direction.
Any later relation/readout must use the actual sign incidence, or
explicitly verify the displayed nontriviality condition.

These assertions remain valid under selection using only public
$t,z$, the resulting coefficients and images, and independent public
coins. Publishing a retained conic parameter, or selecting according
to its private sign, would not satisfy this source law.

## 5. What ordinary tensoring actually acquires

Take $\ell\ge2$ independent retained conic pairs
$x_j^2=t_j$, $y_j^2=t_j+1$. For
$\varepsilon\in\{0,1\}^\ell$, form

$$
 C_\varepsilon=\prod_{j=1}^{\ell}(t_j+\varepsilon_j),\qquad
 X_\varepsilon=\prod_{j=1}^{\ell}
             \begin{cases}x_j,&\varepsilon_j=0,\\y_j,&\varepsilon_j=1.
             \end{cases}
$$

The integer lifts can be chosen to make every coefficient distinct:
at each new step choose $t_j$, in its prescribed residue class,
larger than the largest previously formed coefficient. If
$t_jA=(t_j+1)B$ for two previous coefficients, either $A=B$ is
impossible or $t_j\le B$, contrary to the choice. Existing distinctness
is preserved within each half. The resulting coefficient bit lengths
and total work are polynomial in the expanded number $2^\ell$ of
coefficients and $n$.

There are nevertheless only $\ell+1$ independent output sign
directions at each prime. The output sign as a function of
$\varepsilon$ has the affine form

$$
              \sigma(\varepsilon)=\sigma_0+
                       \sum_{j=1}^{\ell}\varepsilon_j\sigma_j
                       \quad\text{in }\mathbb F_2.
$$

Every affine sign function occurs equally often. Across the two
primes the output is uniform on $4^{\ell+1}$ joint root choices,
with $4^{\ell-1}$ latent preimages per choice. In particular, the
number of independent directions grows logarithmically in the
number of atoms. All two-dimensional faces obey their exact
multiplicative rectangle relation.

Nor does this tensor family preserve the linear-difference certificate.
Divide the $2^\ell$ coefficients into the even- and odd-parity lists,
each of size $k=2^{\ell-1}$, and let $P_{\mathrm{ev}}$ and
$P_{\mathrm{odd}}$ be their monic split polynomials. Their constant
terms agree: each $t_j$ and $t_j+1$ occurs $2^{\ell-2}$ times in
each product. But

$$
 \sum_{\varepsilon\text{ even}}C_\varepsilon-
 \sum_{\varepsilon\text{ odd}}C_\varepsilon
   =\prod_{j=1}^{\ell}\bigl(t_j-(t_j+1)\bigr)=(-1)^\ell.
$$

Consequently $P_{\mathrm{ev}}-P_{\mathrm{odd}}$ has exact degree
$k-1$, with leading coefficient $(-1)^\ell$, and zero constant.
Only $\ell=2$ gives the required difference $\pm X$. For larger
$\ell$ it is $X$ times a nonconstant polynomial; that extra factor
has not been proved invertible in the block quotient. The compiler
of Section 1 therefore does not apply merely by tensoring rectangles.

## 6. The product-constrained target and its general replacement

The rectangle is an acquired prototype, not a growing source with
enough fresh directions for a field-rank argument. A useful extension
would acquire larger split blocks with a literal integral certificate

$$
                         U H_S+V H_T=Y^2-1
$$

and a public-image source whose actual sign incidence retains enough
independent directions after all known relations. The linear
split-polynomial difference is one sufficient way to supply that
certificate; tensoring alone supplies neither it nor linearly many
private directions.

The constant terms of the linear-difference identity already force

$$
                         \prod_{c\in S}c=\prod_{c\in T}c.
$$

If a source supplied fully independent private roots for all these
public square images, their block-product ratio would be a uniform
square root of one modulo $N$. A gcd comparison with one would then
factor $N$ with probability $1/2$ before any field construction.
The actual rectangle instead imposes the private block-ratio relation
one and consumes that sign direction.

A precise growing source target is therefore the uniform law on the
joint root fiber subject to the chosen block-product ratio being one.
On $2k$ atoms that law has $2k-1$ independent sign directions at each
prime, compared with the tensor family's only $\ell+1$ directions on
$2^\ell$ atoms. The general target law has not been acquired here.
It would have to be proved under the full public transcript, together
with any additional known constraints; field-rank accounting must
allow for the lost direction. No claim is made that other relations
in a proposed source could not themselves provide a direct factor.

The later [general ideal criterion](growing-block-square-source.md)
removes the equality of block products and acquires a growing source
with all $2k$ independent directions in polynomial expected work.
The [linear-difference restriction](growing-block-critical-path.md#6-why-the-old-linear-split-certificate-cannot-grow)
also proves that split polynomials differing by $\pm X$ have degree
at most three, so that particular sufficient certificate cannot scale.
The general source uses the full ideal condition instead.

The rectangle's literal polynomial identities, actual root map and
prescribed-square fiber bijection are now
[Lean-checked](rectangle-block-compiler-formalization.md).
Its conic sampling law, positivity, modular CRT application and costs
remain ordinary proofs. Field/component admission and its expected
cost remain separate for both constructions; no improved complete
factoring bound or numerical claim follows from this note.
