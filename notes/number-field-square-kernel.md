# The complete square-parity kernel in a supplied number field

The [polynomial reader](polynomial-number-field-square-kernel.md) now
improves the degree dependence below to deterministic polynomial work
in the total written input, using the universal fixed zero-free
half-plane of Cureton–Thorner. The earlier theorem and its proof are
preserved here; their factorial degree costs are no longer the best
supplied-field bound.

For supplied nonzero elements of a number field, one can acquire the
entire binary square-product kernel, including an exact square root
for each basis product, by an unconditional Las Vegas algorithm.
The degree dependence is charged explicitly. No integer factorization,
maximal order, class group, fundamental units or GRH is an input.

The first construction below treats odd degree directly. Its complete
expected bit work is

$$
                  (D!)^{O(1)}\mathrm{poly}(A,B,k+1).
$$

The second construction treats arbitrary degree. With
$s=v_2(D)\le\log_2D$, a conservative complete bound is

$$
 \mathrm{poly}(D!,A,B,k+1)\,
                    [C(k+s+2)]^{O(s)}.                 \qquad(1)
$$

Every polynomial and every constant in these bounds has an absolute
exponent independent of the field degree. The algorithm returns the
entire kernel and exact certificates; its random choices affect
running time, not correctness. It does not prove that an arithmetic
source supplies any nonzero useful relation.

## 1. Explicit input and exact operations

Supply a monic irreducible polynomial $f\in\mathbb Z[X]$ of degree
$D\ge1$, put $K=\mathbb Q(\alpha)$ with $f(\alpha)=0$, and supply
$k\ge0$ nonzero elements $a_i\in K$ in the rational power basis of
$\alpha$. Let $A\ge1$ include the bit length of $f$ and its degree,
and let $B\ge1$ include the total reduced-rational coordinate length
of the atoms and their list length.

The desired output is a binary basis of

$$
 V_K(a)=\left\{b\in\mathbb F_2^k:
                    \prod_i a_i^{b_i}\in K^{\times2}\right\},
                                                               \qquad(2)
$$

with actual nonzero $\beta_b\in K$ satisfying

$$
                         \beta_b^2=\prod_i a_i^{b_i}.
                                                               \qquad(3)
$$

All labels in the direct reader are binary vectors in the ORIGINAL
input list. A tested element is always the literal product indexed
by such a vector, rather than a recursively nested product expression.

Rational arithmetic, field multiplication, relative norms and
membership in a supplied subfield use exact rational linear algebra.
Global square testing and root extraction use factorization of
$Y^2-\gamma$ over the supplied number field: it has a linear factor
exactly when $\gamma$ is a square. This is a deterministic polynomial
bit-time operation by
[A. K. Lenstra's number-field polynomial factorization algorithm](https://ir.cwi.nl/pub/2541/2541D.pdf).
Finite-field polynomial factorization uses a certified Las Vegas
algorithm, such as
[Cantor--Zassenhaus](https://doi.org/10.1090/S0025-5718-1981-0606517-5).
It is polynomial in the field and polynomial descriptions, including
the bit length of the characteristic. Exact primality testing is
polynomial in the candidate's bit length.

We use absolute logarithmic height $h$. In particular,
$h(xy)\le h(x)+h(y)$, $h(x+y)\le h(x)+h(y)+\log2$,
$h(x^{-1})=h(x)$ and $h(x^r)=|r|h(x)$.
For an integral power basis of degree $d$ with uniformly bounded
conjugates, its integer trace Gram matrix and its adjugate give

$$
 L_{\mathrm{coord}}(x)\le
              \mathrm{poly}(d,\text{field bits},h(x)+1).       \qquad(4)
$$

This is effective without factoring the Gram determinant. Sections
7--8 give the explicit uniform version needed for the expanded fields.
In the original field, the same argument gives polynomial coordinate
length for every binary input product and every root in (3).

The rational case $D=1$ uses the deterministic gcd-free
[rational squareclass computation](quadratic-squareclass-kernel.md).
The empty list returns the empty basis immediately.

## 2. Odd degree: the rational norm prepass

Assume $D$ is odd. Compute the nonzero rational norms
$n_i=N_{K/\mathbb Q}(a_i)$ and their complete rational squareclass
kernel

$$
 W=\left\{b\in\mathbb F_2^k:
                    \prod_i n_i^{b_i}\in\mathbb Q^{\times2}\right\}.
                                                               \qquad(5)
$$

This uses gcd-free refinement, integer square testing and binary
linear algebra, with no integer factorization. Every square in $K$
has square rational norm, so $V_K(a)\subseteq W$.
If $W=0$, the complete answer is already empty.

Initialize $U=W$. Every binary vector ever retained in $U$ consequently
has a square-norm product. For a nonsquare tested product
$\gamma=\prod_i a_i^{b_i}$, put $L=K(\sqrt\gamma)$.
Then $[L:\mathbb Q]=2D$ and $L$ has NO quadratic rational subfield.
Here is the exact reason.

If $\mathbb Q(\sqrt c)\subseteq L$ were a quadratic subfield,
oddness of $D$ would give
$K\mathbb Q(\sqrt c)=L$. Equality of these quadratic extensions of
$K$ gives $\gamma/c\in K^{\times2}$. Taking rational norms gives
$N(\gamma)/c^D\in\mathbb Q^{\times2}$. Since $N(\gamma)$ is square
and $D$ is odd, $c$ is square in $\mathbb Q$, a contradiction.

This is an acquired restriction on every tested element, not a
generic field or source distribution assumption.

## 3. Odd degree: a paid separating prime

Two primary analytic statements are used.
[Stark, Lemma 8, printed page 145](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf),
applies to any number field of degree $n>1$: a real zero in

$$
 \left[1-\frac{1}{4n!\log|\Delta|},\,1\right)
$$

forces a quadratic rational subfield. Normality is not required.
[Lagarias--Odlyzko, Theorem 1.3](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf),
gives, for a normal extension $L/K$ and a Frobenius class $C$,

$$
 \left|\pi_C(x)-\frac{|C|}{|G|}\mathrm{Li}(x)\right|
 \le \frac{|C|}{|G|}\mathrm{Li}(x^{\beta})
             +c_1x\exp\left(-c_2\sqrt{\frac{\log x}{[L:\mathbb Q]}}\right)
                                                               \qquad(6)
$$

once $\log x\ge10[L:\mathbb Q](\log|\Delta_L|)^2$.
The exceptional-zero term is omitted if absent, and all constants
are absolute and effectively computable. The linked text is a
retypesetting of the original 1977 paper; its attribution is also
listed on [Odlyzko's publication page](https://www-users.cse.umn.edu/~odlyzko/doc/zeta.html).

Apply these statements to the QUADRATIC extension $L/K$ above and
its nonidentity class. Its density among prime ideals of $K$ is
$1/2$; no normal closure of $L$ and no factorial density loss is used.
The absence of quadratic rational subfields gives

$$
                   1-\beta\ge
                 \frac{1}{4(2D)!\log|\Delta_L|}.       \qquad(7)
$$

All discriminant and excluded-prime bounds needed here are acquired
from the written input. If $q$ clears the coordinates of $\gamma$,
then $\eta=q^2\gamma\in\mathbb Z[\alpha]$ is integral and has the
same squareclass. The rank-$2D$ order
$\mathbb Z[\alpha,\sqrt\eta]$ has discriminant

$$
                 \mathrm{disc}(f)^2\,N_{K/\mathbb Q}(4\eta).
                                                               \qquad(8)
$$

Its nonzero integer absolute value bounds $|\Delta_L|$ from above.
It is computed by determinants; it is never factored.
Because $\gamma$ is a binary product of original atoms,
$\log|\Delta_L|$ has a uniform bound polynomial in $D,A,B,k+1$,
valid for every adaptive history.

There is also one fixed nonzero bad-prime integer. Write
$a_i=p_i(\alpha)/q_i$ with $q_i\in\mathbb Z_{>0}$ and
$p_i\in\mathbb Z[X]$, and take the absolute value of

$$
             Q_{\mathrm{bad}}=
          2\,\mathrm{disc}(f)\prod_i q_i
                       \prod_i N_{K/\mathbb Q}(p_i(\alpha)).
                                                               \qquad(9)
$$

Its bit length is polynomial in the original input. At any prime
not dividing it, the written order is etale and every input atom
has a nonzero reduction in every residue factor. Thus every
character row below is valid simultaneously for all input atoms.

Let $\Lambda\ge2$ be an explicitly acquired polynomial upper bound
for $1+\log|\Delta_L|+\log Q_{\mathrm{bad}}$ over all binary
input products. For a sufficiently large fixed effective constant,
choose an integer $x$ with

$$
 \log x\asymp
                C(2D)[(2D)!]^2\Lambda^2.              \qquad(10)
$$

The error terms in (6), at both $x$ and $2x$, are then less than
a fixed small fraction of $x/\log x$. Consequently the number of
inert prime ideals of $K$ with norms in $[x,2x]$ is
$\Omega(x/\log x)$. There are at most $D\sqrt{2x}$ prime ideals
in this interval whose rational residue degree exceeds one.
Deleting these, and the finite bad support, leaves the same lower
order of magnitude. One rational prime accounts for at most $D$
degree-one prime ideals. Therefore

$$
 \#\{\ell\in[x,2x]\text{ rational prime with a separating residue factor}\}
                       =\Omega\left(\frac{x}{D\log x}\right).
                                                               \qquad(11)
$$

Among rational primes in the interval this is probability
$\Omega(1/D)$. Sampling a uniform INTEGER in the interval,
with an exact primality test, has raw separating probability
$\Omega(1/(D\log x))$. This prime-generation factor is charged.
All trials use only $\mathrm{poly}(D,\log x,A,B,k+1)$ bit work.
Here and throughout, a dyadic scale may be rounded to an integer
or a power of two without changing these bounds.

## 4. The adaptive character reader and complete certificates

Given a candidate binary basis vector $b\in U$, form its literal
original-atom product $\gamma$. If it is square, retain an exact
root from the global square test. If it is nonsquare, sample until
the paid separating-prime procedure succeeds.

For a prime $\ell\nmid Q_{\mathrm{bad}}$, factor $f\bmod\ell$.
For each irreducible factor $g$, all atoms have images in the finite
field $\mathbb F_\ell[X]/(g)$. Compute their Euler square characters,
using exponent $(\ell^{\deg g}-1)/2$, and encode a row
$c\in\mathbb F_2^k$, with zero for square and one for nonsquare.
Inspect ALL factors. A separating factor gives

$$
                             c\cdot b=1.
$$

For every true global-square parity $v$, $c\cdot v=0$.
Indeed, at this good prime a square which is a unit reduces to a
square in the residue field. The global root is integral and a
unit in that local ring; excluding the written discriminant makes
this compatible with the computed residue factor.

Replace $U$ by $U\cap\ker c$, computing a fresh binary basis.
This preserves $V_K(a)\subseteq U$ and lowers $\dim U$ by at
least one. There are at most $k$ such cuts.
At each stage test the current basis products; if every one is
square, then $U\subseteq V_K(a)$, since products and XOR differ
only by explicit squares. Hence $U=V_K(a)$ and the reader stops.
There are at most $O(k^2)$ global square tests.

On the final pass return the directly acquired root of each
literal final basis product. No nested certificate or enumeration
of $2^k$ parities is used. All tested products satisfy
$h(\gamma)\le\sum_i h(a_i)$, and every final root has exactly
half its product's height. This gives a single polynomial height
bound valid uniformly over all adaptive choices. In particular
there is no union bound over the possible binary vectors.

The conditional separating probability at each nonsquare test
has the uniform lower bound (11). Thus every search has a finite
geometric expected cost, and the complete expected bit work of
the odd-degree reader is

$$
          ((2D)!)^{O(1)}\mathrm{poly}(A,B,k+1)
             =(D!)^{O(1)}\mathrm{poly}(A,B,k+1).       \qquad(12)
$$

All returned equations and all character rows are exactly checked.
This is a zero-error expected-time algorithm.

## 5. An odd base inside a known normal field

For the general reduction, an odd-degree field $F$ can have degree
as large as $D!$. Applying a fresh factorial bound to that degree
would be incorrect for (1). The following stronger version of the
base reader avoids it.

Supply $F\subseteq M$ explicitly, with $M/\mathbb Q$ normal,
$[F:\mathbb Q]=r$ odd, and an effective bound

$$
                        B_M\ge1+\log|\Delta_M|.
$$

Assume first that $F\ne\mathbb Q$. There is no real zero of
$\zeta_F$ in $[1-1/(4B_M),1)$. To see this, a zero there is
also a zero of $\zeta_M$, since $M/F$ is normal and the zeta
quotient is entire. The zero-free uniqueness region in
Lagarias--Odlyzko Theorem 1.3 makes it simple in $\zeta_M$.
[Stark's Theorem 3, printed pages 144--145](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf),
then says that its occurrence in $F$ forces a quadratic rational
subfield of $F$: the alternative rational field has no real zero
between zero and one. Oddness of $r$ excludes that subfield.
This use of the simple-zero theorem is unconditional; it does
not assume the Artin holomorphy conjecture.

For any nonsquare $\gamma\in F^\times$, put
$L=F(\sqrt\gamma)$. This extension need not lie in $M$, and no
normal closure of $L$ is constructed. Use the SIGNED prime-ideal
theorem, rather than discarding the sign of its exceptional term.
Lagarias--Odlyzko Theorem 9.2, applied to the identity extension
$A/A$, gives

$$
 \psi_A(y)=y-\frac{y^{\beta_A}}{\beta_A}+R_A(y),
 \qquad
 |R_A(y)|\le y\exp\left(-c\sqrt{\frac{\log y}{[A:\mathbb Q]}}\right)
                                                               \qquad(13)
$$

for $\log y\ge4[A:\mathbb Q](\log|\Delta_A|)^2$.
The negative exceptional term is absent when there is no such zero.
The function $\psi_A$ includes prime-ideal powers with their usual
von Mangoldt weights.

Apply (13) separately to $A=F$ and $A=L$. For $0\lt \beta\lt 1$,

$$
 \frac{(2x)^\beta-x^\beta}{\beta}
       =x^\beta\frac{2^\beta-1}{\beta}\le x^\beta.       \qquad(14)
$$

The base zero has gap at least $1/(4B_M)$, so its contribution
to the interval $[x,2x]$ is at most $\varepsilon x$ once
$\log x\ge C B_M$. The exceptional term for $L$ is always
NEGATIVE on this interval, whatever its origin. It therefore
improves the upper bound needed below.

Write $\Psi_A=\psi_A(2x)-\psi_A(x)$. If $\Lambda$ is an acquired
upper bound for $1+\log|\Delta_L|$, and $Q_{\mathrm{bad}}$ is
the written bad-prime integer for the current base-call input,
the explicit choice

$$
 \log x\asymp
      C(2r)\bigl(\Lambda+B_M+\log Q_{\mathrm{bad}}+1\bigr)^2
                                                               \qquad(15)
$$

makes both remainder terms small and gives

$$
          \Psi_F\ge(1-\varepsilon)x,\qquad
          \Psi_L\le(1+\varepsilon)x,\qquad
          \Psi_F-\tfrac12\Psi_L\ge
                             (\tfrac12-O(\varepsilon))x.
                                                               \qquad(16)
$$

For an unramified prime ideal of $F$, the contributions from a split
prime cancel in $\psi_F-\tfrac12\psi_L$. For an inert prime,
exactly its odd powers remain. Delete prime powers of exponent
at least two, rational residue degrees at least two, and the finite
bad or ramified support. Their weighted contribution is
$O(r\sqrt x\,\log(2x)+r\log Q_{\mathrm{bad}}\log(2x))$,
which is negligible at (15). This gives the dyadic count

$$
           \Omega\left(\frac{x}{r\log x}\right)       \qquad(17)
$$

of rational witness primes, exactly as in Section 3. Inspecting all
residue factors again acquires a row which cuts the selected
nonsquare vector.

This proves the adaptive reader over $F$ in complete expected time
polynomial in its written input, $r$ and $B_M$. No rational norm
prepass is required in this version. The possible inherited base
zero was paid using $M$; the possible extension zero was paid using
its negative sign. The case $F=\mathbb Q$ uses the rational
gcd-free reader directly.

The upper bound $\Lambda$ again comes from the rank-$2r$ written
order discriminant (8), now using an integral primitive generator
of $F$. It needs no conductor computation, factorization of a
discriminant or maximal order.

## 6. The general Sylow reduction and exact root pullback

Construct the normal closure $M$ of the original $K/\mathbb Q$,
with explicit embeddings and

$$
 G=\mathrm{Gal}(M/\mathbb Q),\qquad
 H=\mathrm{Gal}(M/K).
$$

Let $T$ be a Sylow two-subgroup of $H$, and extend it to a Sylow
two-subgroup $S$ of $G$. The containment $T\subseteq S$ is part of
the construction; choosing two arbitrary Sylow subgroups would
not suffice. Put

$$
                         E=M^T,\qquad F=M^S.
$$

Then $K\subseteq E$, $F\subseteq E$, and

$$
 [E:K]=\frac{|H|}{|T|}\text{ is odd},\qquad
 [F:\mathbb Q]=\frac{|G|}{|S|}\text{ is odd},\qquad
 [E:F]=\frac{|S|}{|T|}=2^{v_2(D)}.                    \qquad(18)
$$

Inside the two-group $S$, construct a chain from $T$ to $S$
with successive indices two. Reversing fixed fields gives an
explicit quadratic tower from $F$ to $E$ of depth
$s=v_2(D)$. A subgroup in this chain need not be normal in $G$;
index two makes each required adjacent inclusion normal.

Odd extension preserves the whole supplied square kernel.
If $q=[E:K]$ and $\beta\in E$ satisfies $\beta^2=\gamma\in K$,
then

$$
       \beta_K=
          \frac{N_{E/K}(\beta)}{\gamma^{(q-1)/2}}\in K,
                         \qquad \beta_K^2=\gamma.     \qquad(19)
$$

All factors are nonzero. Thus a product of the original atoms is
square in $E$ exactly when it is square in $K$, with the exact
root in $K$ acquired by (19). The norm is computed by a relative
multiplication determinant; no Galois hypothesis on $E/K$ is needed.

Run the complete
[two-pass quadratic tower algorithm](quadratic-tower-square-kernel.md)
on the original atoms embedded in $E$, with Section 5 as its
odd-degree base reader. At one quadratic step it first recursively
acquires the relative norm kernel and its exact roots. For its
independent basis products $\gamma_j$, choose the sign of the norm
root $u_j$ so that $\rho_j=\gamma_j+u_j\ne0$ and put

$$
 \kappa_j=\mathrm{Tr}(\gamma_j)+2u_j,\qquad
                         \gamma_j\kappa_j=\rho_j^2.
$$

The second recursive input is the $\kappa_j$ list with the
quadratic discriminant appended. Its binary kernel projects
injectively onto the entire required upper-field kernel.
The exact root uses the product of the $\rho_j$, the quadratic
generator and the second-pass root, followed by the explicit
XOR carry correction from the tower theorem.

Empty lists and empty first norm kernels stop immediately.
Every other call has at most two children and reduces the tower
depth by one. There are at most $2^{s+1}-1$ calls and list length
at most $k+s$. Finally pull every acquired root back using (19).
This proves the complete general algorithm once the following
construction and height costs are included.

## 7. Constructing the closure, groups and fixed fields

Set $N=D!$ as a budget bound and write $\nu=[M:\mathbb Q]\le N$
for the actual closure degree. The following constructions use
$\mathrm{poly}(N,A)$ bit work, with an absolute exponent.
The argument tracks heights from the original roots of $f$,
rather than iterating an unspecified polynomial size bound $D$
times.

Starting with $K$, factor $f$ over the current field. If it has
not split, adjoin a root of an irreducible factor of degree greater
than one. At most $D$ adjunctions suffice, and every intermediate
degree is at most $N$. Number-field polynomial factorization is
polynomial in these actual expanded degrees and coordinate lengths.
During an adjunction, the temporary tensor basis consists of the
integral monomials $\lambda_{\mathrm{old}}^u\alpha_j^v$,
with $0\le u\lt n_{\mathrm{old}}$ and
$0\le v\lt r_{\mathrm{adj}}\le D$, where these are the old
field degree and the relative adjunction degree. Its dimension
is $n_{\mathrm{old}}r_{\mathrm{adj}}\le N$.
The conjugate logarithmic sizes are polynomial in $N,A$ by the
bound below. The same integer
trace Gram argument therefore controls this temporary presentation
and the primitive-generator search before the next conversion.

After an adjunction, replace the primitive generator $\lambda$ by
$\lambda+c\alpha_j$, where $\alpha_j$ is the newly adjoined
ORIGINAL root of $f$. Among the embeddings of the new field, each
pair rules out at most one rational integer $c$: both generator
images cannot agree for distinct embeddings. Thus some
$0\le c\le N^2$ gives a primitive generator. Test these candidates
by the degree of their minimal polynomial, computed by a rational
Krylov-rank calculation. There are only polynomially many candidates.

At every stage, $\lambda$ remains an integer linear combination
of at most $D$ original roots, with coefficients at most $N^2$.
Cauchy's root bound for $f$ therefore gives the UNIFORM bound

$$
 \log\max(1,|\sigma(\lambda)|)
        \le R=O(A+\log(N+1)+\log(D+1))                \qquad(20)
$$

at every complex embedding. The generator is integral.
Its monic minimal polynomial has degree at most $N$ and
coefficient length $O(N(R+1))$. The power basis consists of
integral elements with conjugate log size $O(NR)$.
Its nonsingular integer trace Gram matrix has entry length
$O(NR+\log(N+1))$; adjugate and determinant bounds give inverse
entry lengths $\mathrm{poly}(N,R)$.

Consequently coordinates of an element $x$ in any such intermediate
field have total length

$$
                    \mathrm{poly}(N,R,h(x)+1).         \qquad(21)
$$

Coefficients of factors of $f$ are elementary symmetric functions
of subsets of its original roots and are integral with conjugates
bounded by $O(D(A+\log(D+1)))$ in logarithmic size.
Their coordinates therefore satisfy (21). The rational linear
algebra and changes of primitive generator also satisfy (21).
This bounds the actual field descriptions throughout the
adjunction construction by $\mathrm{poly}(N,A)$, with no
$A^{2^D}$ or other iterated exponent in the original height.

In the final normal field, factor the degree-$\nu$ minimal polynomial
of $\lambda$ over $M$. Its $\nu$ distinct roots give all
automorphisms $\lambda\mapsto\lambda_g$. Evaluate and compare
these images to acquire the full multiplication table of $G$.
The subgroup $H$ consists exactly of the automorphisms fixing
the original $\alpha$. These computations and all automorphism
matrices have polynomial cost and coordinate length in $N,A$.

The Sylow subgroups need no separate group oracle. For a two-subgroup
$U$ of an explicitly tabulated group, if $U$ is not Sylow, Sylow
containment and the normalizer property of finite two-groups give
an $x\notin U$ with $xUx^{-1}=U$ and $x^2\in U$.
Enumerate the group elements and test these conditions from the
table; then $U\cup xU$ is a two-subgroup of twice the order.
Starting from the identity in $H$ constructs $T$; continuing
from $T$ inside $G$ constructs $S$. Stop when the order reaches
the two-part of the ambient group order, acquired by repeated
division by two. The same method records the index-two chain
from $T$ to $S$. There are at most $\log_2N$ enlargement steps,
all polynomial in the explicit table size.

For any subgroup $U$, the integral trace-power elements

$$
              b_j=\sum_{g\in U}g(\lambda^j),
                    \qquad 0\le j\lt\nu,             \qquad(22)
$$

span $M^U$ over $\mathbb Q$: averaging is the surjective
projection onto the invariant subspace. Extract a basis by
rational linear algebra. All these elements have conjugate
log size at most $\nu R+\log\nu$.

If the extracted basis is $b_1,\ldots,b_r$, test
$b_1+z b_2+\cdots+z^{r-1}b_r$ for integers
$0\le z\le\binom r2(r-1)$. The basis separates the $r$ embeddings,
and each pair excludes at most $r-1$ values of $z$.
Some candidate is therefore an integral primitive generator of
the fixed field. Its conjugate log size is
$O(NR+N\log(N+1))$, and its degree is tested by rational
linear algebra. This constructs every needed fixed-field
presentation and embedding with $\mathrm{poly}(N,A)$ bits and
work. Factoring no discriminant is involved.

For an adjacent quadratic link, choose an integral fixed-field
basis element $u$ not fixed by the nontrivial adjacent
automorphism $\sigma$. Set $\theta=u-\sigma(u)$.
Then $\theta\ne0$, $\sigma(\theta)=-\theta$ and
$\delta=\theta^2$ belongs to the lower fixed field.
It is nonsquare there, since a square root there would force
$\theta$ to be a scalar up to sign. This acquires the actual
quadratic presentation and its coordinates by rational linear
algebra; the generators and their conjugate bounds are polynomial
in $N,A$.

Finally, compute an upper bound for $\log|\Delta_M|$ from the
discriminant of the acquired integral primitive polynomial of
$M$. The root-difference product and (20) give the explicit
bound $O(N^2(R+1))$ for its logarithm, so its bit length is
$\mathrm{poly}(N,A)$.
This is the $B_M$ required by Section 5. The degree factorial of
the possibly much larger odd fixed field is never introduced.

## 8. General height and expected-work accounting

All fixed fields and all relative tower operations can be represented
inside the one acquired normal field $M$. Its integral power basis
and trace Gram bound (21) give ONE global conversion between
intrinsic heights and rational coordinate lengths. Subfield and
relative coordinates are then found by exact rational linear
algebra with polynomially bounded field data.

This also gives relative multiplication bases and relative norm
matrices. For example, greedily adjoining vectors from a supplied
basis of $E$ to their $K$-span finds an $E/K$ basis by rational
rank tests inside $M$. There is no ideal or maximal-order step.

Write $U_0=\mathrm{poly}(N,A,B+1)$ for a bound on the original
atom heights, the acquired tower discriminant heights and one.
The same absolute-height proof as in the quadratic tower note
gives, at every depth-$s$ recursive input,

$$
 H\le [C(k+s+2)]^s U_0.                              \qquad(23)
$$

Local root products and XOR corrections have height at most
$O((k+s+2)^2H)$. Every returned exact root has half the height
of its literal binary input product. Equation (21) converts all
these bounds to coordinate lengths with a polynomial factor
in $N,A$, applied globally rather than multiplied at each level.

Every base call in $F$ has the reader of Section 5. Its
discriminant upper bounds, bad-prime integer and dyadic prime
bit length (15) are polynomial in the expanded coordinate
input and the fixed $N,A$. The conditional raw success
probability is $\Omega(1/(r\log x))$, with $r\le N$.
Thus the COMPLETE expected cost of a base call is polynomial
in these parameters. This includes its primality trials,
finite-field factorizations, character evaluations, all
adaptive cuts, global square tests and exact root certificates.

There are at most $2^{s+1}-1\le2D$ calls. Multiplying the
polynomial per-call bound by the count and substituting (23)
proves (1), since $N=D!$. Root pullback (19) has polynomial
additional work: $q=[E:K]\le N$, and its norm and scalar-power
intermediates have heights bounded by
$\mathrm{poly}(N,k,U_0)$ for the
final original-atom products. Exact rational linear algebra
returns their coordinates in the original $K$.

The output roots themselves have
$h(\beta_b)=\tfrac12 h(\prod_i a_i^{b_i})$ and polynomial
coordinate length in the original field description and atoms.
The construction and all randomness are independent of a
factorization of the original integers.

In an external parameter $n$, if $A,B,k$ are polynomial in $n$,
the conservative general bound is

$$
             \exp\bigl(O(D\log(D+1))\bigr)\,
                       n^{O(\log(D+1))}.
$$

The odd-degree direct bound lacks the second factor and is
polynomial in $n$ when $D\log(D+1)=O(\log n)$.
For arbitrary degree, $D=2^{O(\log^{\ast}n)}$ gives
$n^{O(\log^{\ast}n)}$. These statements concern the complete
reader for supplied atoms, including negative answers.

## 9. Formalization and source scope

The quadratic descent, actual relative norm kernel, discriminant
column, exact roots and XOR correction use the generic algebra
already proved in
[QuadraticNormKernel.lean](../formalization/Wimmelbilder/QuadraticNormKernel.lean)
and
[QuadraticSquareClassKernel.lean](../formalization/Wimmelbilder/QuadraticSquareClassKernel.lean).
The finite quadratic recursion budget is separately formalized
in
[QuadraticTowerBudget.lean](../formalization/Wimmelbilder/QuadraticTowerBudget.lean).
Odd-degree root pullback and the square-norm quadratic-over-odd
scalar statement use the actual algebra norm in
[OddNormSquareDescent.lean](../formalization/Wimmelbilder/OddNormSquareDescent.lean).
The finite adaptive-cut invariant, strict dimension drop, cut budget
and exact stopping criterion are proved in
[AdaptiveCharacterKernel.lean](../formalization/Wimmelbilder/AdaptiveCharacterKernel.lean).
The analytic estimates, expanded-field constructions and complete
expected bit-cost theorem in this note are ordinary proofs;
they are not claimed as Lean complexity or analytic theorems.

This reader is an actual acquisition algorithm for the ENTIRE
kernel of a supplied list. It removes neither the need for a
source nor the need for a useful-parity probability bound.
A factoring application must still acquire the atoms with its
retained private-root law, provide a legal public specialization
and readout, and prove a paid probability that a nonzero returned
parity reaches the original saved roots. No class-group or unit
distribution law for such a source is assumed here.
