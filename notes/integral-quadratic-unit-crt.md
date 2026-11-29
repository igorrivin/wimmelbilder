# Integral quadratic norm-one interpolation and its seed constraint

There is an explicit integral, monic interpolation construction with
quadratic atoms, varying linear remainders, and norm-one rows in degree
$2s-1$. Its common modular root, however, requires an exact product
constraint on the exposed seed squares. The construction therefore does
not acquire $s$ unrestricted fresh seed rows in that degree. A separate
calculation below shows that another simple choice of norm-one
remainders is incompatible with integral interpolation altogether.

These are ordinary algebraic constructions and proofs. No irreducibility,
signature, improved factoring bound, or new Lean theorem is asserted.
The private-root convention is the one in
[the shared-root readout](shared-root-quotient-readout.md).

## 1. An actual monic integral construction

Let $s\ge1$, and choose arbitrary integers $w,v_1,\ldots,v_s$. Define

$$
 h_i(T)=(T+w)(T+v_i)+1,
 \qquad H(T)=\prod_{i=1}^s h_i(T).
$$

Since $H(-w)=1$, the following quotient is an integer polynomial:

$$
                    f(T)=\frac{H(T)-1}{T+w}.
$$

It is monic of degree $2s-1$. This is a construction, not a rational
CRT solution followed by denominator clearing. In particular, it works
without assuming that the ideals $(h_i)$ in $\mathbb Z[T]$ are pairwise
comaximal.

The desired simultaneous remainders are

$$
                         f(T)\equiv T+v_i\pmod{h_i(T)}.
$$

Indeed, in $\mathbb Z[T]/(h_i)$, the element $T+w$ is a unit with
inverse $-(T+v_i)$. Both $(T+w)f$ and $(T+w)(T+v_i)$ equal $-1$
in this quotient, proving the congruence. The remainder has norm one
in the quadratic algebra because $h_i(-v_i)=1$.

The construction has polynomial bit cost in its actual input size.
To avoid any subset expansion, form the quotients recursively:

$$
 f_0=0,
 \qquad f_k=h_k f_{k-1}+T+v_k.
$$

Then $(T+w)f_k=\prod_{i\le k}h_i-1$. If every input integer has
at most $L$ bits, polynomial coefficients have
$O(s(L+\log(s+1)))$ bits, and these $s$ ordinary polynomial
multiplications and additions use polynomial bit work. Numerical
$w$ and $v_i$ are not enumerated.

## 2. The actual unit and norm identities

Put $\mathcal O=\mathbb Z[T]/(f)$ and let $\alpha$ be the image of
$T$. This is a free abelian algebra of rank $2s-1$, whether or not
$f$ is irreducible. Its displayed atoms satisfy

$$
                      \prod_{i=1}^s h_i(\alpha)=1.
$$

Thus every $h_i(\alpha)$ is an algebraic unit, with the explicit
inverse $\prod_{j\ne i}h_j(\alpha)$. Its determinant norm in this
algebra is exactly $1$, not merely a unit of $\mathbb Z$.
For a direct verification, write the two complex roots of $h_i$
with multiplicity as $\theta_1,\theta_2$. Monicity and the even
degree of $h_i$ give

$$
 \prod_{f(\gamma)=0}h_i(\gamma)
     =f(\theta_1)f(\theta_2)
     =(\theta_1+v_i)(\theta_2+v_i)
     =h_i(-v_i)=1.
$$

Products over roots include multiplicity, so the identity does not
need a squarefreeness assumption. If $f$ is irreducible, it is the
usual field norm of $h_i(\alpha)$. The construction itself does not
establish irreducibility or any specified real/complex signature.
In particular, those properties must not be credited as additional
acquired outputs of this formula.

## 3. The common modular root is exactly a seed-product constraint

Let $N>1$ be odd, let $m$ be public, and assume $m+w$ is a unit
modulo $N$. A gcd test checks this assumption; a proper nonunit gcd
is already a factor exit. Given public unit seed squares
$\sigma_1,\ldots,\sigma_s$, choose

$$
           v_i\equiv(\sigma_i-1)(m+w)^{-1}-m\pmod N.
$$

Then $h_i(m)\equiv\sigma_i$. All these choices are public and
polynomial time. Canonical representatives, or representatives
separated by successive multiples of $N$, have polynomial bit length.
One may simply take $m=0,w=1$ to avoid a nonunit branch.

The defining polynomial identity now gives the exact equivalence

$$
 f(m)\equiv0\pmod N
       \quad\Longleftrightarrow\quad
                   \prod_{i=1}^s\sigma_i\equiv1\pmod N.
$$

Changing the integer representatives $v_i$, or choosing $m,w$
adaptively from the exposed squares while retaining the stated unit
condition, does not change this equivalence. When it holds, evaluation
$\alpha\mapsto m$ defines the required algebra map to
$\mathbb Z/N\mathbb Z$, with the units $h_i(\alpha)$ mapping to
the desired squares. When it fails, this proposed map is not defined.

For independent uniform unit seeds $b_i$, put $\sigma_i=b_i^2$ and
let $G$ be the image of squaring on $(\mathbb Z/N\mathbb Z)^\times$.
The $\sigma_i$ are independent uniform elements of $G$, so the
displayed product constraint has probability exactly $1/|G|$.
This is the cost of imposing this particular mask by fresh rejection;
it is not a lower bound for other factoring operations or factor exits.

The cheap alternative

$$
                  b_s=\left(\prod_{i<s}b_i\right)^{-1}
$$

enforces the constraint, but the last private representative is then
manufactured from the first ones. The literal algebraic relation
$\prod_i h_i(\alpha)=1$ has private product $\prod_i b_i=1$,
so its actual seed-incidence vector is zero. It supplies no fresh
root ambiguity. Choosing a fresh square-root fiber over the same last
square would instead require multiplying this known root by a fresh
square root of one; a nontrivial such root is already a factor readout.

Conversely, if genuinely independent seeds happen to satisfy the
constraint, their product is already a square root of one. Conditional
on all their exposed squares it is uniform on the kernel of squaring.
The associated gcd readout can be performed before constructing $f$.
Thus the displayed unit relation does not evade the acquisition cost
of its own public seed constraint. Additional relations in a specially
chosen polynomial are not ruled out, but none are acquired by this
identity alone.

## 4. A second local norm-one choice has an integral incompatibility

Consider distinct integers $a,b$ and the positive quadratics

$$
       q_a(T)=(T+a)^2+1,
       \qquad q_b(T)=(T+b)^2+1.
$$

Each linear element $T+a$ or $T+b$ has norm one in its respective
quadratic algebra. Nevertheless there is no integer polynomial $F$,
of any degree, satisfying both

$$
 F\equiv T+a\pmod{q_a},
 \qquad F\equiv T+b\pmod{q_b}.
$$

To prove this, evaluate at $x=-a+i$ and $y=-b-i$ in
$\mathbb Z[i]$. The congruences give $F(x)=i$ and $F(y)=-i$.
For every integer polynomial, $x-y$ divides $F(x)-F(y)$ in
$\mathbb Z[i]$. Consequently

$$
                     (b-a)+2i\ \mid\ 2i.
$$

Taking integer norms shows that $(b-a)^2+4$ divides $4$. This forces
$a=b$, a contradiction. Rational interpolation does not repair the
stated integral remainder construction. Clearing denominators changes
those remainders and removes the monic integral-model guarantee that
the atoms are global units. The normalized field norm can still be
one; that alone does not make a fractional element a global unit.

The first construction therefore provides a paid integral interpolation
formula with an explicit seed-product constraint. The second excludes
one tempting family of independently compatible local remainders.
Neither statement settles varying integer slopes
$u_iT+v_i$ with norm one in real quadratic algebras; that is a different
construction problem, with its integrality, field, signature and
private-root costs still to be acquired.
