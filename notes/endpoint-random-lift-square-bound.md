# Square admission under fresh uniform endpoint lifts

For fixed endpoint weights, enlarging the interval of uniformly sampled
calibrated coefficients makes a nonzero global square kernel rare. The
bound below is uniform in the weights and has explicit exponential,
rather than an unspecified degree-dependent, dependence on the number of
units. It concerns fresh uniform coefficient lifts. It does not bound
the original canonical coefficient, or a targeted adaptive choice.

## 1. The precise coefficient law

Fix odd $`N\ge3`$ and distinct positive $`N`$-unit weights
$`w_0,\ldots,w_k`$, with $`k\ge1`$. Put

$$
 d=2k+1,\qquad W=\max_i w_i.
$$

Suppose the public endpoint selection in the
[common-field compiler](common-field-endpoint-source.md) has already
returned an endpoint $`e`$ with the required unit derivative residue.
This includes its actual gcd gates. Define

$$
 h(X)=(X-w_e)\prod_{i\ne e}(X-w_i)^2,
 \qquad P_e=w_e\prod_{i\ne e}w_i^2.
$$

Let $`\epsilon=1`$ at the minimum endpoint and $`\epsilon=-1`$
at the maximum. Choose the original signed representative $`C_0`$ with

$$
 C_0P_e\equiv1\pmod N,\qquad C_0\equiv2\pmod4,
 \qquad 0<\epsilon C_0<4N.
$$

For an integer $`T\ge2`$, sample $`t`$ uniformly from
$`\{0,\ldots,T-1\}`$ and use

$$
 C_t=C_0+4N\epsilon t,\qquad f_t(X)=1+C_t h(X).
$$

Every such coefficient keeps its endpoint sign, its residue modulo
$`4N`$, and its nonzero leading coefficient. Therefore every trial
retains the acquired simple modular map, reciprocal Eisenstein
certificate, one-real field $`K_t=\mathbb Q(\alpha_t)`$ of degree
$`d`$, and norm-one global units

$$
                 \eta_{i,t}=\frac{w_i-\alpha_t}{w_0-\alpha_t}
                 \quad(1\le i\le k).
$$

Their modular images and all retained private root fibers are unchanged.
Coefficient construction has polynomial written cost in
$`k,\log N,\log(1+W),\log T`$. The subsequent square-kernel
reader must still be paid separately.

Write $`\sigma_T`$ for the probability that some nonzero binary
parity of these $`k`$ units is a square in $`K_t`$. This is a
field-branch admission probability, not the probability of every factor
exit in an encompassing algorithm.

## 2. The effective primary theorem

We use Cluckers, Dèbes, Hendel, Nguyen and Vermeulen,
[Theorem 1.10, printed page 4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A7BCAEBF00B8B165D6DDB3FFB9B40B97/S2050509425100960a.pdf/improvements_on_dimension_growth_results_and_effective_hilberts_irreducibility_theorem.pdf),
in its one-parameter, one-polynomial-variable case. If
$`F\in\mathbb Z[t,Z]`$ is irreducible over $`\mathbb Q`$,
has total degree $`D`$ and positive $`Z`$-degree, then

$$
 \#\{t\in[-T,T]\cap\mathbb Z:F(t,Z)\text{ is reducible over }\mathbb Q\}
 \le A_0\,2^{118(D+1)}(1+\log H(F))^{10}\sqrt T.
$$

Here $`T\ge2`$, $`H`$ is projective coefficient height, and
$`A_0`$ is an absolute constant. There is no monicity hypothesis.
The cited theorem does not give a numerical value for this implied
constant; it does not hide further dependence on $`D`$
or the coefficients. All logarithms below are natural.

## 3. A small-degree irreducible polynomial for each parity

Fix a nonempty subset $`B\subseteq\{1,\ldots,k\}`$. Set
$`r=|B|`$, $`\rho=r\bmod2`$, and

$$
 a_B(X)=\prod_{i\in B}(X-w_i)(X-w_0)^\rho,
 \qquad s=r+\rho.
$$

This is squarefree, monic, and of even degree
$`2\le s\le k+1`$. The actual unit product satisfies

$$
 \prod_{i\in B}\eta_{i,t}
       =\frac{a_B(\alpha_t)}{(\alpha_t-w_0)^{r+\rho}}.
$$

Its denominator is a nonzero square. Thus this unit product is a square
exactly when $`a_B(\alpha_t)`$ is a square.

Now regard $`C`$ as an indeterminate. The equation
$`1+C h(X)=0`$ identifies its degree-$`d`$ function field over
$`\mathbb Q(C)`$ with $`\mathbb Q(X)`$, by
$`C=-1/h(X)`$. The simple zeros of $`a_B`$ make it nonsquare
in $`\mathbb Q(X)`$. Consequently

$$
 E=\mathbb Q(C)(X,Y),\qquad 1+C h(X)=0,\quad Y^2=a_B(X),
$$

has degree $`2d`$ over $`\mathbb Q(C)`$.

Among the integers $`2\le\lambda\le2d^2+2`$, some choice
makes $`Y+\lambda X`$ a primitive element of $`E`$. Indeed,
there are $`2d`$ distinct embeddings. For two embeddings with distinct
$`X`$-images, equality of their $`Y+\lambda X`$-images
excludes at most one value of $`\lambda`$. With the same $`X`$
image their opposite, nonzero $`Y`$-images never coincide. There
are at most $`\binom{2d}{2}`$ exclusions, fewer than the offered
integers.

This choice can also be acquired without factoring $`N`$: in the
basis $`1,X,\ldots,X^{d-1},Y,YX,\ldots,YX^{d-1}`$, test
linear independence of the first $`2d`$ powers of
$`Y+\lambda X`$ over $`\mathbb Q(C)`$. There are
$`O(d^2)`$ candidates. Exact rational-function linear algebra has
polynomial written cost for one supplied parity. No enumeration of
embeddings is required.

For such a choice define the integer resultant

$$
 R_B(C,Z)=\mathrm{Res}_X\bigl(1+C h(X),
                  (Z-\lambda X)^2-a_B(X)\bigr).
$$

It has $`Z`$-degree $`2d`$, leading $`Z`$-coefficient
$`C^s`$, and total degree at most $`2d+s\le5k+3`$.
Primitivity of the element proves irreducibility over $`\mathbb Q(C)`$.
There is no nonconstant $`C`$-content: any such content divides
$`C^s`$, whereas specialization at $`C=0`$ is the nonzero
constant $`(\lambda^2-1)^d`$ if $`s=2`$, and $`(-1)^d`$
if $`s>2`$. Hence $`R_B`$ is irreducible in
$`\mathbb Q[C,Z]`$ as well.

At every actual coefficient $`C_t\ne0`$ it still has degree
$`2d`$. If $`a_B(\alpha_t)=\beta^2`$ in $`K_t`$, its
specialization is

$$
 C_t^s\,
 \mathrm{Nm}_{K_t/\mathbb Q}(Z-\lambda\alpha_t-\beta)\,
 \mathrm{Nm}_{K_t/\mathbb Q}(Z-\lambda\alpha_t+\beta).
$$

Both norm polynomials are monic of degree $`d`$, so this is a genuine
reducible specialization. No zero-polynomial or degree-drop exception
is needed. Other causes of reducibility only enlarge the exceptional
set used in the upper bound.

## 4. Heights and the resulting probability

Substitute $`C=C_0+4N\epsilon t`$ into $`R_B`$. The result
is still irreducible over $`\mathbb Q`$, since this is an invertible
affine substitution over that field. All its coefficients are already
integers; no rational denominator clearing is needed.

For coefficient height, use the coefficient $`\ell^1`$ norm.
The two polynomials in the Sylvester determinant satisfy

$$
 \|1+(C_0+4N\epsilon t)h(X)\|_1
       \le9N(1+W)^d,
$$

$$
 \|(Z-\lambda X)^2-a_B(X)\|_1
       \le2(2d^2+3)^2(1+W)^s.
$$

Every determinant term has exactly $`s`$ entries from the first
polynomial and $`d`$ from the second. Thus the height is at most

$$
 (d+s)!\,[9N(1+W)^d]^s
             [2(2d^2+3)^2(1+W)^s]^d.
$$

Dividing out scalar integer content cannot increase this bound.
Put $`s_*=k+1`$, $`M=d+s_*`$, and define the uniform bound

$$
 \Lambda=M\log M+s_*\log(9N)+2ds_*\log(1+W)
               +d\log2+2d\log(2d^2+3).
$$

The logarithmic height of every parity polynomial is at most
$`\Lambda`$. Apply the cited theorem with parameter interval
$`[-T,T]`$, which contains our actual $`T`$ choices, and sum
over the at most $`2^k-1`$ nonempty parities. This gives

$$
 \boxed{\displaystyle
 \sigma_T\le\min\left\{1,
      A_0\,2^{591k+472}(\Lambda+1)^{10}T^{-1/2}\right\}.}
$$

The exponent is $`k+118(5k+4)=591k+472`$. The sum over parities
is a counting argument, not an assertion that a kernel reader must
enumerate them. Acquiring every auxiliary polynomial explicitly would
cost $`2^k`$ times the polynomial work per parity.

When $`W<4N`$ and $`n`$ is the bit length of $`N`$,
$`\Lambda=O(k^2(n+\log(k+2)))`$. In particular, for
$`k=O(\log n\,\log^{\ast}n)`$ the exponential prefactor is
$`n^{O(\log^{\ast}n)}`$. The explicit choice $`T=N`$ therefore gives

$$
                       \left.\sigma_T\right|_{T=N}\le
                       \frac{n^{O(\log^{\ast}n)}}{\sqrt N},
$$

which is smaller than any fixed inverse polynomial in $`n`$.
This is the lift-interval law in Section 1,
not the original canonical compiler's admission probability. This
choice still uses $`O(n)`$ coefficient-lift bits. No such conclusion
is asserted for every polynomial-size interval. The bound charges the
displayed dependence on $`k`$ and is not based on random squareclasses.

## 5. The mod-four variation and the scope of the bound

For the public CRT weights $`w_i\equiv1\pmod4`$ in
[the dyadic refinement](endpoint-dyadic-squareclasses.md), every generated
unit class is everywhere unramified, with splitting at the real place.
Outside the square-admission event all $`k`$ classes are independent.
Consequently, for these fixed weights and this fresh-lift law,

$$
 \Pr\left(\dim_{\mathbb F_2}\mathrm{Cl}(K_t)[2]\ge k\right)
       \ge 1-\min\left\{1,
         A_0\,2^{591k+472}(\Lambda+1)^{10}T^{-1/2}\right\}.
$$

This is a consequence of the actual unramified classes and the ordinary
class-field correspondence. It is not an average-class-group assumption.
Removing the dyadic obstruction can therefore leave independent global
classes and a large class-group two-rank, rather than produce a square
relation.

The original canonical compiler chooses the single residue-dependent
coefficient $`C_0`$. It does not sample the interval in Section 1.
The displayed bounds give no estimate for its admission probability.
They also do not bound the success of a targeted adaptive choice or the
existence of a favorable coefficient in a searched menu. A structured
coefficient construction remains a different possible source law.
Finally, these bounds neither include earlier factor exits nor establish
a lower bound for arbitrary factoring algorithms. No complete exponent
improvement is claimed.
