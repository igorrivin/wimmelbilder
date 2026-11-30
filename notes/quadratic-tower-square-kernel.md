# The complete square-parity kernel in an explicit quadratic tower

For supplied nonzero elements of an explicit tower of quadratic number
fields, the entire binary square-product kernel can be computed
deterministically, together with an exact root for every returned basis
product. The algorithm recursively applies the two-pass quadratic
construction. It never enumerates the binary subsets of its atom list.

Let the tower depth be $t$, its degree be $D=2^t$, the number of supplied
atoms be $k$, and the tower and atom descriptions have bit lengths $A$
and $B$. There are universal constants such that its complete bit work is

$$
 \mathrm{poly}(D,A,B,k+t+1)\,
                [C(k+t+2)]^{O(t)}.                    \qquad(1)
$$

Here and below, a polynomial has a fixed exponent independent of
$t,k,A,B$. Consequently, if $D,A,B,k$ are polynomially bounded in an
external parameter $n$ and $t=O(\log^{\ast} n)$, the work is
$n^{O(\log^{\ast} n)}$. The same accounting gives $n^{O(t+1)}$ for arbitrary
such explicit inputs. This is a computation theorem for supplied
elements. It supplies no probability that an arithmetic source has a
nonzero useful kernel.

## 1. Actual presentations and the required output

Supply a tower

$$
 K_0=\mathbb Q,\qquad
 K_j=K_{j-1}(\theta_j),\qquad
 \theta_j^2=\delta_j\in K_{j-1}^{\times},
 \qquad 1\le j\le t,                                  \qquad(2)
$$

where each $\delta_j$ is nonsquare in $K_{j-1}$. Thus every step is
actually quadratic. The written basis of $K_j$ is

$$
 e_S=\prod_{\ell\in S}\theta_\ell,
 \qquad S\subseteq\{1,\ldots,j\}.                       \qquad(3)
$$

Supply every $\delta_j$ by reduced rational coordinates in the preceding
basis. Let $A\ge1$ include the total binary length of these coordinates
and the tower length. Supply $k\ge0$ nonzero elements
$a_1,\ldots,a_k\in K_t$, with total reduced-rational coordinate length
$B\ge1$ including their list length. Dense vectors may be used throughout;
the degree $D$ is charged separately even if some input descriptions are
sparse.

Addition, multiplication, equality, conjugation over the preceding
field, relative norm, relative trace and inversion are exact effective
operations in this presentation. Multiplication reduces
$\theta_j^2$ using (2). In particular, quadratic-pair multiplication
uses at most five lower-field multiplications per level, hence
$O(5^t)=\mathrm{poly}(D)$ rational operations, rather than an
enumeration of unreduced formal monomials. Inversion can use the
nonzero multiplication matrix and rational linear algebra.
Their bit cost is polynomial in the
explicit degree, field-description length and operand coordinate
lengths. Section 6 gives uniform coordinate-height control for these
operations and all constructed elements. No maximal order or integer
factorization is an input.

The output is a basis of

$$
 V_t(a)=
 \left\{b\in\mathbb F_2^k:
        \prod_{i=1}^k a_i^{b_i}\in K_t^{\times2}\right\},       \qquad(4)
$$

with an actual nonzero $\beta_b\in K_t$ for every returned basis vector,
satisfying the literal binary equation

$$
                   \beta_b^2=\prod_i a_i^{b_i}.          \qquad(5)
$$

Thus the output is the entire kernel, rather than a collection of
sufficient relations. Every output equation can be checked by exact
tower arithmetic. The empty list has the zero-dimensional kernel and
returns an empty basis.

One may either supply valid field presentations (2), or validate them
inductively. To validate step $j$, check $\delta_j\ne0$ and run the
already constructed depth-$(j-1)$ algorithm on its one-element list.
It detects precisely whether $\delta_j$ is a square. This validation
uses only smaller depths and has the same overall bound (1).

## 2. The rational base case

At depth zero, compute the rational squareclass kernel by gcd-free
refinement, as in the
[quadratic-field kernel theorem](quadratic-squareclass-kernel.md).
Separate signs, numerators and denominators; refine positive integer
bases by pairwise gcds while carrying their exact exponent rows.
The potential given by the sum of the logarithms of the current
bases decreases at every nontrivial refinement. The resulting bases
are pairwise coprime.

Drop exact square bases, reduce the other exponent rows modulo two,
and retain the sign row. Distinct remaining nonsquare coprime bases
have independent rational squareclasses: an odd prime valuation
witness for one of them occurs in none of the others. These witnesses
are not factored or acquired. Binary linear algebra gives the entire
kernel. For every returned basis vector, multiply its selected rational
inputs and take exact integer square roots of its positive numerator
and denominator. This supplies the exact rational root certificate.

The refinement, square tests, linear algebra, products and certificates
all take polynomial bit work in the rational list's total input length.
No factorization or enumeration of its kernel is hidden in this step.
An empty kernel returns an empty basis.

## 3. One recursive quadratic step

Suppose $j\ge1$ and the full algorithm is already available over
$F=K_{j-1}$. Write $K=F(\theta)$, $\theta^2=\delta$, with
$\delta=\delta_j$ nonsquare. The current list is
$a_1,\ldots,a_k\in K^\times$.

First compute the relative norms

$$
 n_i=N_{K/F}(a_i)\in F^\times.
$$

Recursively acquire a basis
$b^{(1)},\ldots,b^{(r)}$ of

$$
 W=\left\{b\in\mathbb F_2^k:
                 \prod_i n_i^{b_i}\in F^{\times2}\right\},
$$

together with the exact returned roots $s_\ell\in F^\times$.
For every basis row form

$$
 \gamma_\ell=\prod_i a_i^{b_i^{(\ell)}},
 \qquad N_{K/F}(\gamma_\ell)=s_\ell^2.                 \qquad(6)
$$

These are $r\le k$ products, not all $2^r$ elements of $W$.
If $r=0$, return an empty answer immediately: a square has square
relative norm, so the desired kernel is contained in $W=0$.

Choose the sign of each $s_\ell$ so that
$\rho_\ell=\gamma_\ell+s_\ell\ne0$. This is a literal equality test:
if the plus sign gives zero, use the minus sign. Both signs cannot
give zero, since $\gamma_\ell,s_\ell$ are nonzero and the
characteristic is zero. Set

$$
 \kappa_\ell=\mathrm{Tr}_{K/F}(\gamma_\ell)+2s_\ell
       \in F,\qquad
 \rho_\ell=\gamma_\ell+s_\ell\in K.                   \qquad(7)
$$

The quadratic equation of $\gamma_\ell$ gives

$$
                  \gamma_\ell\kappa_\ell=\rho_\ell^2. \qquad(8)
$$

In particular $\kappa_\ell\ne0$. This sign-choice formulation includes
scalar $\gamma_\ell\in F$: there is no exceptional zero scalar
certificate and no appeal to a positive ordering on $F$.

Next recursively compute the entire square kernel $Z$ of the
$r+1$ nonzero elements

$$
                  \kappa_1,\ldots,\kappa_r,\delta
                         \quad\text{in }F.           \qquad(9)
$$

For every returned basis vector $(e,f)\in\mathbb F_2^r\times\mathbb F_2$,
the recursive answer includes an exact nonzero $q_{e,f}\in F$ with

$$
 q_{e,f}^2=
           \left(\prod_\ell\kappa_\ell^{e_\ell}\right)\delta^f.
                                                               \qquad(10)
$$

Form

$$
 \widetilde\beta_{e,f}=
       \frac{\left(\prod_\ell\rho_\ell^{e_\ell}\right)
                          \theta^f}{q_{e,f}}\in K^\times.
                                                               \qquad(11)
$$

Equations (8)--(10) give
$\widetilde\beta_{e,f}^{\,2}=\prod_\ell\gamma_\ell^{e_\ell}$.
For the literal binary root required by (5), put

$$
 u_i=\sum_\ell e_\ell b_i^{(\ell)},\qquad
 b_i=u_i\bmod2,\qquad z_i=\lfloor u_i/2\rfloor,
 \qquad c=\prod_i a_i^{z_i},                           \qquad(12)
$$

and return

$$
              b,\qquad \beta_b=\widetilde\beta_{e,f}/c.
                                                               \qquad(13)
$$

This is the necessary XOR carry correction. Its numerical exponents
are at most $r/2$; it does not involve large integer relation vectors.
All divisions above are by nonzero field elements. If the second
kernel has an empty basis, the returned basis is empty.

## 4. Completeness and independence of the returned basis

Every square in $K$ has square relative norm, so $V_j(a)\subseteq W$.
The first returned basis therefore expresses every candidate binary
vector uniquely.

For a scalar $u\in F^\times$,

$$
 u\in K^{\times2}
 \quad\Longleftrightarrow\quad
 u\in F^{\times2}\ \text{or}\ u\delta\in F^{\times2}.    \qquad(14)
$$

Indeed a root $x+y\theta$ has irrational square coefficient $2xy$,
so $x=0$ or $y=0$. Multiplying or dividing by $\delta$ gives the
same squareclass. Nonsquareness of $\delta$ makes the choice between
the two alternatives unique.

Let $e\in\mathbb F_2^r$ and let $b$ be its XOR combination of the
first-pass basis rows. The product
$\prod_\ell\gamma_\ell^{e_\ell}$ differs from
$\prod_i a_i^{b_i}$ by the explicit square $c^2$ in (12).
Multiplying (8) shows that this product is square in $K$ exactly
when $\prod_\ell\kappa_\ell^{e_\ell}$ is square in $K$.
By (14), this occurs exactly when there is an $f\in\mathbb F_2$
with $(e,f)\in Z$. Thus the image of $Z$ under (12) is precisely
$V_j(a)$.

The map is injective. If its output $b$ is zero, independence of
the first-pass basis gives $e=0$. Then
$\delta^f\in F^{\times2}$ forces $f=0$. Therefore the images of a
basis of $Z$ are already an independent basis of the entire desired
kernel. No additional subset search, filtering of dependent output
rows or unproved lifting of labels is needed. Equations (11)--(13)
give the exact roots of these binary basis products.

This proves correctness by induction on $j$, starting with Section 2.

## 5. List sizes, calls and intrinsic heights

Use the absolute logarithmic Weil height $h$, with $h(0)=0$.
The standard elementary rules used here are

$$
 \begin{split}
 h(xy)&\le h(x)+h(y),&
 h(x+y)&\le h(x)+h(y)+\log2,\\
 h(x^{-1})&=h(x),&
 h(x^q)&=|q|h(x).
 \end{split}                                          \qquad(15)
$$

Height is invariant under number-field conjugation. In particular,
for a relative quadratic norm and trace,

$$
 h(Nx)\le2h(x),\qquad
 h(\mathrm{Tr}x)\le2h(x)+\log2.                  \qquad(16)
$$

A recursive first child has the same list size as its parent.
The second child has size $r+1\le k+1$ for a parent list of size $k$.
Consequently, along any branch the size is at most the original
$k$ plus the number of descents. Put

$$
                         K_{\ast}=k+t+2.
$$

Every list has size below $K_{\ast}$. Each call has at most two children
and lowers the field depth by one. The main call tree therefore has
at most $2^{t+1}-1=2D-1$ nodes. Early stops can only reduce it.
In particular, there is no $2^k$ list or call count.

Suppose the current atom heights are at most $H\ge1$, and $H$ also
bounds all tower discriminant heights. For a current list of size
$s\lt K_{\ast}$, equations (6)--(7) give

$$
 \begin{split}
 h(\gamma_\ell)&\le sH,&
 h(s_\ell)&\le sH,\\
 h(\rho_\ell)&\le2sH+\log2,&
 h(\kappa_\ell)&\le3sH+3\log2.
 \end{split}                                          \qquad(17)
$$

The bound for $s_\ell$ follows from
$2h(s_\ell)=h(N\gamma_\ell)\le2h(\gamma_\ell)$.
It uses the exact returned root, regardless of the expression used
to construct it.

The first child's atoms have heights at most $2H$. The second
child's atoms have heights at most $6K_{\ast}H$. Thus, if
$U\ge1$ bounds the original atom heights and every $\delta_j$,
every recursive input atom has height at most

$$
                         H_{\ast}= (6K_{\ast})^t U.             \qquad(18)
$$

At one node, the selected product in (10), the products in (11)
and the carry product in (12) all have height $O(K_{\ast}^2H)$.
For example, $z_i\le r/2$ and there are at most $s$ original
factors in the carry product. Every intermediate root and field
element constructed at that node therefore has height
$O(K_{\ast}^2H)$ after reduction to its field value. Consequently the
whole run has intrinsic height bound $O(K_{\ast}^2H_{\ast})$.

The final answers are smaller: the exact identity (5) gives

$$
                 h(\beta_b)=\tfrac12
                    h\left(\prod_i a_i^{b_i}\right)
                          \le \tfrac{k}{2}U.          \qquad(19)
$$

The output certificates thus have polynomial coordinate length in
the original explicit input, even though the conservative
intermediate bound (18) need not be polynomial in that input.
Equation (19) alone does not remove the height growth of the
intermediate descent scalars.

## 6. An explicit coordinate-height bound

Here is a factorization-free bound connecting the intrinsic heights
above with the written rational coordinates. It prevents an
unaccounted basis-conditioning factor at every recursion level.

Let $T\ge1$ be the product of the positive denominators of all
rational coordinates in all $\delta_j$. Then $\log T=O(A)$.
Define

$$
 q_j=2^{j-1},\qquad \eta_j=T^{q_j}\theta_j,\qquad
 \eta_S=\prod_{j\in S}\eta_j.                          \qquad(20)
$$

Writing $\delta_j=\sum_S c_{j,S}e_S$, the square relation is

$$
 \eta_j^2=\sum_{S\subseteq\{1,\ldots,j-1\}}
       c_{j,S}T^{\,2q_j-\sum_{\ell\in S}q_\ell}\eta_S. \qquad(21)
$$

Each exponent of $T$ on the right is at least one, since
$\sum_{\ell\lt j}q_\ell=q_j-1$. Every rational denominator divides
$T$, so all coefficients in (21) are integers. The
$\mathbb Z$-span $\mathcal O_{\ast}$ of the $D$ monomials $\eta_S$
is an explicit order: reducing squares by (21) proves closure
under multiplication, and the monomials are linearly independent
over $\mathbb Q$. Its basis and multiplication matrices are acquired
by rational and integer arithmetic. No maximal-order computation
is involved.

All coefficients in the $j$th relation (21) have logarithmic
absolute size $O(2^jA)$. Let $M_j$ be the maximum, over all complex
embeddings and monomials in the first $j$ generators, of
$\log\max(1,|\sigma(\eta_S)|)$. The quadratic relation gives

$$
 M_j\le\tfrac32M_{j-1}+O(2^jA+j).
$$

Starting with $M_0=0$, this yields $M_j=O(2^jA)$ and
$M_t=O(DA)$. Since every $\eta_S$ is integral,

$$
 h(\eta_S)=O(DA),\qquad
 h(e_S)=O(DA),\qquad h(\delta_j)=O(DA).                \qquad(22)
$$

For the initial atoms one can obtain the same polynomial bound
without a loose repeated sum-height estimate. If $Q$ clears the
denominators of the coordinates of one atom $x$, then
$T^{D-1}Qx$ is integral by (20). Its complex absolute values are
bounded by its $D$ integer coefficients and the just obtained
bound on the $\eta_S$. Since $\log Q=O(B)$, this gives

$$
               h(x)=O(B+DA+\log(D+1)).
$$

Thus one may choose

$$
                  U=C_0(B+DA+\log(D+1)+1)             \qquad(23)
$$

in Section 5, for a universal sufficiently large $C_0$.

Conversely, let $x\in K_t$ be any element constructed by the
algorithm, and form the trace Gram matrix of the integral basis
of the written order:

$$
 G_{S,R}=\mathrm{Tr}_{K_t/\mathbb Q}(\eta_S\eta_R).
$$

It is an integer nonsingular matrix. Nonsingularity follows from
separability and the fact that the $\eta_S$ are a rational basis;
it does not require $\mathcal O_{\ast}$ to be maximal. The archimedean
bound above gives entry length $O(DA+\log(D+1))$.
Hadamard's inequality and the adjugate formula bound the rational
entries of $G^{-1}$ by polynomial bit length in $D,A$.
The nonzero integer $\det G$ has absolute value at least one;
it is computed but never factored.

The vector
$u_R=\mathrm{Tr}_{K_t/\mathbb Q}(x\eta_R)$ is rational.
Applying (15) to its $D$ conjugate summands gives

$$
 h(u_R)\le D\,h(x)+O(D^2A+D).
$$

The rational $\eta$-coordinates of $x$ are exactly $G^{-1}u$.
Multiplying each coordinate by the corresponding power of $T$
then gives its original $e$-coordinates. The estimates just
listed imply the uniform, deliberately coarse total-coordinate
bound

$$
 L_{\rm coord}(x)\le
 C_1D^4\bigl(A+h(x)+\log(D+1)+1\bigr).                \qquad(24)
$$

The same proof applies to any lower field in the tower, with the
global $D,A$ as upper bounds. Computing the trace matrices,
their inverses and the multiplication tables is polynomial in
$D,A$. Formula (24) is an ordinary height bound for the exact
reduced values. It does not assume that arbitrary unreduced
arithmetic circuits have small descriptions.

## 7. Complete bit work and scope

Maintain reduced rational coordinates after every field operation.
At a node, there are polynomially many field operations and
binary linear-algebra operations in its list size and field
degree. Products over selected basis rows, the carry correction,
and their exact certificate checks are included. Rational base
calls have polynomial work in their actual coordinate input
length. Sections 5--6 bound every such length by a polynomial in

$$
       D,\ A,\ B,\ K_{\ast},\ (6K_{\ast})^t.
$$

There are at most $2D-1$ nodes. Multiplying this count by the
per-node polynomial proves (1). If field validation is requested,
the validation trees have total $O(D)$ nodes as their depths
range from zero to $t-1$, with widths at most $t+1$ and the
same height analysis. They remain within (1).

This proof establishes the conservative exponent proportional to
tower depth. It does not establish a polynomial bound in
$D,A,B,k$ alone. Recomputing exact roots or reducing their labels
keeps the final certificates small, but does not by itself
eliminate the products that define the next recursive
$\kappa$-inputs.

The one-step algebra is already generic over the scalar field in
[QuadraticSquareClassKernel.lean](../formalization/Wimmelbilder/QuadraticSquareClassKernel.lean):
the norm-square descent, scalar discriminant column, full second-pass
criterion and exact root formula require no rational ordering.
The constructed relative norm, its multiplicativity and nonvanishing,
and the exact norm-kernel descent are proved in
[QuadraticNormKernel.lean](../formalization/Wimmelbilder/QuadraticNormKernel.lean),
including the theorem quadratic_norm_kernel_exact. The separate XOR
certificate correction is likewise algebraic.
[QuadraticTowerBudget.lean](../formalization/Wimmelbilder/QuadraticTowerBudget.lean)
proves finite list-length, stopped-call-tree and height-envelope
bookkeeping. Its height theorem assumes the literal one-step inequality;
it does not formalize number-field heights or bit costs.
The tower induction, number-field coordinate bounds and complete
bit-work claim in this note are ordinary proofs, not a claim of a
machine-checked complexity theorem.

There is an actual distinction from an odd-degree field:
rational squareclasses can become squares in an even-degree
tower, and the discriminant columns detect the supplied
interactions. If $r$ independent rational squareclasses become
squares in $K_t$, their multiquadratic field lies inside $K_t$,
so $2^r$ divides $2^t$ and $r\le t$. This observation does not
provide a distribution or a useful-kernel lower bound for a
source. For example, independent canonical quadratic units have
descent classes $2(a_i+1)$ and discriminant classes
$(a_i-1)(a_i+1)$; in the generic rational-function family,
valuations at each $a_i-1$ and then $a_i+1$ show that these
units still have no nonzero kernel in their common compositum.

No modular specialization is assumed in this theorem. A factoring
application must separately acquire its source, retain its private
root law, provide legal public specialization and denominator
gates, and prove a paid lower bound for a nonzero useful returned
parity. The algorithm above solves the complete supplied-kernel
computation once those elements are available; it does not
establish those acquisition or success-rate claims.
