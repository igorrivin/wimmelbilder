# Conic sources and commuting square representations

The existing conic source supplies two square images with all
sixteen conditional private root pairs. Its public difference
identity does not by itself supply a smaller commuting
representation with nonconstant joint multiplicities. This note
proves that distinction for the direct matrix construction,
generic rational formulas, and two explicit forms of
amalgamation. It gives no lower bound for general modular
algorithms and no new factoring rate.

The relevant acquired readout is
[commuting square representations](commuting-square-representation-readout.md).
Its input includes actual public matrices and the conditional
private-root law. The results below concern attempts to acquire
that input; they do not weaken either premise.

## 1. The conic source retains every root sign

Let $N=pq$ for distinct odd primes. Trial division through five
either returns a factor or leaves $p,q\ge7$. Acquire a uniform
private unit $\lambda$ modulo $N$, and set

$$
 u=\frac{\lambda-\lambda^{-1}}2,\qquad
 v=\frac{\lambda+\lambda^{-1}}2.
$$

Test that $u,v$ are units, retaining every proper gcd exit.
A failed nonfactor gate discards the draw. On success publish
only $r=u^2$ and $r+1=v^2$. All arithmetic and unit sampling
have polynomial expected bit cost in $\log N$.

At a prime $\ell\ge7$, the excluded unit parameters satisfy
$\lambda^2=1$ or $\lambda^2=-1$. If $\ell\equiv3\pmod4$, there
are two excluded parameters; if $\ell\equiv1\pmod4$, then
$\ell\ge13$ and there are four. Thus the prime pass probability
is at least $2/3$, and the whole conic pass probability is at
least $4/9$. Uniform unit acquisition has constant expected
overhead; every rejection is charged.

For a fixed accepted public $r$, every pair of unit roots
$u^2=r$, $v^2=r+1$ has

$$
 (v+u)(v-u)=1.
$$

Consequently $\lambda=v+u$ is a unit and is the unique parameter
producing that pair. This is a bijection, not merely a count.
There are four such pairs at each prime, hence sixteen modulo
$N$. Conditional on the public $r$, they are equally likely:
the two saved roots are independent uniform members of their
four-root fibers.

More explicitly, with

$$
 S_\ell=\{r\in\mathbb F_\ell^\times:
                 r+1\ne0,\ r,\ r+1\text{ are squares}\},
$$

the accepted public coordinates are independent uniform
elements of $S_p,S_q$, and
$|S_\ell|=(\ell-3-\nu_\ell)/4$, where
$\nu_\ell\in\{0,2\}$ counts the roots of $X^2+1$.
Independent accepted conic draws give the product law for
their public parameters and all their private root fibers.
Any subsequent selection using only these public values and
independent public coins retains the conditional private law.
Publishing $\lambda$ is not such a selection.

This is the source already acquired in
[the interleaved conic construction](interleaved-conic-block-source.md#1-a-conic-pair-with-two-complete-private-root-fibers);
no new source is asserted here.

## 2. The direct two-dimensional construction does not commute

Over $R=\mathbb Z/N\mathbb Z$, define

$$
 X=\begin{pmatrix}0&r\\1&0\end{pmatrix},\qquad
 J=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad Y=X+J.
$$

The literal identities are

$$
 X^2=rI,\qquad J^2=I,\qquad XJ=-JX,\qquad
 Y^2=(r+1)I.
$$

But

$$
                       XY-YX=2XJ
$$

is invertible because $2$ and $r$ are units. Thus these two
small square matrices do not satisfy the commuting input
condition. The conic difference identity makes their
anticommuting construction easy; it does not make the
commuting construction smaller.

The most immediate cut of the universal commuting algebra
also gives no component. If $x^2=r$, $y^2=r+1$ and $xy=yx$,
then

$$
                         (x+y)(y-x)=1.
$$

Both natural sum and difference operators are units, so their
multiplication kernels are zero over the supplied modulus.

## 3. Generic rational formulas have uniform multiplicities

Let $F$ be a field of characteristic different from two, and
let $r_1,\ldots,r_j$ be algebraically independent. Put

$$
 K=F(r_1,\ldots,r_j),\qquad
 E=K[x_1,y_1,\ldots,x_j,y_j]/
       (x_i^2-r_i,\ y_i^2-r_i-1:1\le i\le j).
$$

The $2j$ squareclasses of $r_i$ and $r_i+1$ are independent
in $K^\times/K^{\times2}$. Indeed these are pairwise distinct
prime polynomials in $F[r_1,\ldots,r_j]$. A nonempty product
with exponents zero or one has valuation one at a selected
prime polynomial, whereas a rational-function square has
even valuation there.

For completeness, this independence makes $E$ a field of
degree $2^{2j}=4^j$. The usual multiquadratic induction can
be proved directly. After adjoining the first $m$ independent
square roots, the squarefree monomials form a basis and the
independent sign changes are automorphisms. If a new base
element had a square root $z$ in that field, each sign
automorphism would send $z$ to $z$ or $-z$. Hence $z$ would
be a simultaneous eigenvector. The monomial basis has
distinct sign characters, so each simultaneous eigenspace
is one-dimensional over the base field. Thus $z$ would be
a base scalar times a squarefree monomial, contrary to
independence of the new squareclass. The next quadratic
extension therefore doubles the degree.

Now suppose matrices over $K$ of a positive dimension $a$
satisfy all these square identities and commute. They give
a unital action of the field $E$ on $K^a$. Therefore

$$
                     4^j\mid a.
$$

As an $E$-vector space, $K^a$ is a direct sum of
$a/4^j$ copies of $E$. After extending scalars to a field
containing the square roots, each of the $4^j$ joint sign
vectors consequently has multiplicity exactly $a/4^j$.
Every trace of a nonempty squarefree product of the
$2j$ generators is zero.

There is also an exact specialization consequence. Suppose
a fixed rational-formula family is defined over

$$
 \mathbb Z[r_1,\ldots,r_j,D^{-1}]
$$

for a nonzero integer polynomial $D$, and its commuting
square identities hold over $\mathbb Q(r_1,\ldots,r_j)$.
The preceding trace identities are identities in that
localized ring. At any specialization modulo an odd prime
$\ell$ where $D$ is nonzero and all $r_i,r_i+1$ are nonzero
squares, those traces are still zero. If also $\ell>a$,
simultaneous diagonalization and Walsh inversion imply
that all joint multiplicities are equal modulo $\ell$.
They lie in $[0,a]$, so they are equal as integers.

Applied at both prime divisors of $N$, this means that such
a formula has rank zero in the weighted Fourier readout
at every specialization with unit denominators and
$p,q>a$. This is stronger than a generic statement for
this particular class of formulas. The required small-prime
preprocessing and denominator gcds are paid in the written
input size.

The hypotheses are restrictive and essential. A modular
algorithm can use gcd branches, parameter-specific algebraic
equalities, rank drops, or exponentiation with exponents
depending on $N$. Its matrix identities need not be rational
identities in independent parameters. The result does not
exclude those algorithms, bound their costs, or show that
a useful modular representation cannot be acquired.

In particular, taking a kernel or quotient of a universal
tensor can change its dimension at an exceptional
specialization. The generic field argument does not bound
the frequency of that event for an arbitrary adaptive cut.

## 4. Monomial amalgamation charges the same sign rank

Start with $j$ independent conic pairs as in Section 1.
Arrange their $2j$ public square images as
$R_1,\ldots,R_{2j}$ and their private roots as
$X_1,\ldots,X_{2j}$. For a fixed integer matrix
$B=(b_{\nu i})$ with $k$ rows, form output images and saved
roots

$$
 T_\nu=c_\nu^2\prod_iR_i^{b_{\nu i}},\qquad
 Z_\nu=c_\nu\prod_iX_i^{b_{\nu i}},
$$

where each $c_\nu$ is a public unit. Negative powers are
allowed, using acquired inverses.

At either prime, the output sign vector is the image of
the uniform latent sign vector under $B\bmod2$. Its
dimension is $r=\mathrm{rank}_{\mathbb F_2}(B\bmod2)$.
The two prime sign vectors are independent. Thus the
$k$ output roots have all their independent four-root
fibers exactly when $r=k$. If $r<k$, the actual joint law
is uniform on the smaller sign image, not on $4^k$ tuples.

Over the generic conic parameter field, with fixed
exponents and nonzero public rational scalars $c_\nu$,
the squareclasses of the $T_\nu$ span a space of that
same dimension $r$. Their root field has degree $2^r$.
Therefore a monomial or unimodular change retaining all
$k$ private sign directions also retains generic degree
$2^k$. The generic degree saving from dependent output
rows is precisely the private sign-rank loss.

This statement concerns the actual incidence matrix.
It does not infer independence from the number of output
labels. Polynomial acquisition is charged in the expanded
output size and the binary exponent sizes; no large
unwritten tensor is supplied for free.

## 5. Multiplying conic parameters publishes a parity

Take two independent conic parameters and their four
saved roots. Multiplying the private parameters gives

$$
 u_{12}=u_1v_2+v_1u_2,\qquad
 v_{12}=v_1v_2+u_1u_2,\qquad
 v_{12}^2-u_{12}^2=1.
$$

If one publishes $r_{12}=u_{12}^2$ in addition to
$r_1=u_1^2,r_2=u_2^2$, then the transcript determines

$$
 w=\frac{r_{12}-r_1-r_2-2r_1r_2}{2}
                      =u_1v_1u_2v_2.
$$

All four original roots are units, so $w$ is a unit.
At each prime, its value fixes the product of their four
signs. Conversely $r_{12}$ depends on those signs only
through this product. Conditional on the enlarged public
transcript, exactly eight of the sixteen latent prime
sign vectors remain, uniformly. Across the two primes,
the original four roots consequently have $4^3=64$
possible tuples, rather than $4^4=256$.

Any unit gate on the new conic pair depends on $r_{12}$
and $r_{12}+1$, so it does not restore the consumed
direction. The apparent public square relation is

$$
             w^2=r_1(r_1+1)r_2(r_2+1),
$$

but its saved private monomial is already exactly $w$.
Comparing that monomial with the displayed public root
does not create an independent factoring trial.

One may discard old coordinates and choose a new set
with a verified full fiber law. That is a different
output interface, and any relation readout must use its
actual surviving sign incidence. These conclusions
rule out neither other conic constructions nor modular
representations acquired by a genuinely different
arithmetic operation. They identify why the constructions
above do not yet provide a positive useful-source rate.
