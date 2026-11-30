# Division polynomials in the prescribed-point parameter

The [prescribed-point reader](odd-annihilator-square-certificate.md) uses

$$
 B=R^{-1}-R^2-AR,\qquad
 E_A:\ y^2=x^3+Ax^2+Bx,\qquad P=(R,1).
$$

For every fixed positive odd integer $m$, its division polynomial evaluated
at $P$ has **exact degree $(m^2-1)/4$ in $A$**, with a leading coefficient
that is a unit whenever $R$ is a unit. This yields a quantitative bound for
a fixed menu of odd annihilators, including an adaptive choice from all
odd integers at most a specified numerical cutoff. It does not bound
searches over all integers of polynomial bit length.

## 1. Actual recurrence and base values

Work first over $\mathbb Z[R,R^{-1}]$, with $A$ an indeterminate.
Translate $x=R+X$ and write

$$
 D=A+3R,\qquad C=RD+R^{-1}-R^2.
$$

The curve and point become

$$
 y^2=X^3+DX^2+CX+1,\qquad P=(0,1).
$$

Let $\Psi_m=\psi_m(P)$ for the usual normalized division polynomials.
Their actual first values are

$$
 \Psi_0=0,\quad \Psi_1=1,\quad \Psi_2=2,\quad
 \Psi_3=4D-C^2,\quad
 \Psi_4=4(4DC-C^3-8).
$$

In particular the leading terms of $\Psi_3,\Psi_4$ in $D$ are
$-R^2D^2$ and $-4R^3D^3$. Translation between $D$ and $A$ does not
change degree or leading coefficient. The recurrences evaluated at
the literal point $P$ are

$$
 \Psi_{2j+1}=\Psi_{j+2}\Psi_j^3-
                         \Psi_{j-1}\Psi_{j+1}^3\qquad(j\ge2),
$$

$$
 \Psi_{2j}=\frac{\Psi_j}{2}
       (\Psi_{j+2}\Psi_{j-1}^2-
                         \Psi_{j-2}\Psi_{j+1}^2)\qquad(j\ge3).
$$

The division polynomials themselves have integral coefficients; for the
leading-term induction it also suffices to work in the characteristic-zero
domain $\mathbb Z[1/2,R,R^{-1}][D]$. There is no division by an index $j$.
The recurrence and the torsion-zero criterion are the standard ones in
[Schoof, *Elliptic Curves Over Finite Fields and the Computation of Square
Roots mod p*, Section 2, pp. 485–486](https://pages.cs.wisc.edu/~cs812-1/Schoof85.pdf).
The general Weierstrass base formulas, specialized here to
$(a_1,a_2,a_3,a_4,a_6)=(0,D,0,C,1)$, also give the displayed bases directly.

## 2. Degree and leading coefficient, with reduction justified

For $m\ge1$, set

$$
 d_m=\begin{cases}(m^2-1)/4,&m\text{ odd},\\
                  (m^2-4)/4,&m\text{ even}.
       \end{cases}
$$

The exact characteristic-zero statements are

$$
 \deg_A\Psi_m=d_m,\qquad
 \mathrm{lc}_A(\Psi_m)=
 \begin{cases}
 (-1)^{(m-1)/2}R^{d_m},&m\text{ odd},\\
 (-1)^{m/2-1}mR^{d_m},&m\text{ even}.
 \end{cases}
$$

Here and below a nonzero constant has degree zero. The four displayed
bases start a strong induction.

For index $2j+1$, if $j$ is odd, the first recurrence summand has degree
$j(j+1)$ and the second has degree $j(j+1)-3$. If $j$ is even, these
roles are reversed. The leading summand therefore cannot cancel. Its
coefficient, including the subtraction sign in the second case, is
$(-1)^jR^{j(j+1)}$.

For completeness, the even leading term also follows without assuming
noncancellation. If $j$ is odd, both terms inside the even recurrence's
parentheses have degree $3(j^2-1)/4$. With
$s=(-1)^{(j+1)/2}$, their leading-coefficient difference is

$$
 s\bigl((j-1)^2-(j+1)^2\bigr)R^{3(j^2-1)/4}
                  =-4jsR^{3(j^2-1)/4}.
$$

Multiplication by $\Psi_j/2$ gives degree $j^2-1$ and coefficient
$2jR^{j^2-1}$. If $j$ is even, the common inner degree is $3j^2/4$,
and, with $s=(-1)^{j/2}$, the difference instead is

$$
 s\bigl((j+2)-(j-2)\bigr)R^{3j^2/4}=4sR^{3j^2/4}.
$$

Multiplication by $\Psi_j/2$ gives coefficient $-2jR^{j^2-1}$.
These are exactly the asserted even cases and complete the induction.

Now specialize $R$ to a nonzero element of an odd-characteristic field.
For odd $m$, the leading coefficient is still a unit, so the exact
degree $d_m$ survives reduction, **including when the characteristic
divides $m$**. An even leading coefficient can vanish when the
characteristic divides $m$; only an upper bound is asserted in that
case. The induction was performed before reduction and does not divide
by that vanished coefficient. These are degrees in the family parameter
$A$, not the usual degree statements in the curve coordinate $x$.

## 3. Fixed menus and adaptive choices below a numerical cutoff

Let $N=pq$ with distinct primes $p,q\ge5$, fix a unit $R\bmod N$, and
draw $A$ uniformly modulo $N$. For a nonsingular specialization, $P$
is outside two-torsion, and

$$
                 [m]P=O\quad\Longleftrightarrow\quad\Psi_m(A)=0.
$$

For every fixed positive odd $m$, the preceding nonzero polynomial
has at most $d_m$ roots at each prime. The two residues of uniform $A$
are independent. Consequently

$$
 \Pr_A\bigl(E_A\text{ nonsingular at both primes and }[m]P=O
                        \text{ at both primes}\bigr)
 \le \min\left\{1,\frac{(m^2-1)^2}{16N}\right\}.
$$

The nonsingularity condition only removes possible polynomial roots.
No assumption $p\nmid m$ or $q\nmid m$ is used.

For a finite menu $\mathcal M$ of positive odd integers fixed before
the coefficient draw, the union bound gives

$$
 \Pr_A\bigl(\text{some admitted }m\in\mathcal M\bigr)
 \le \min\left\{1,\frac1{16N}
                         \sum_{m\in\mathcal M}(m^2-1)^2\right\}.
$$

The algorithm may choose which members to test and which successful
member to output after seeing $A$ and previous test results. The event
is still contained in this fixed union. In particular, any adaptive
procedure whose output is an odd integer $1\le m\le M$ satisfies the
raw bound

$$
                  \Pr_A(\text{admitted output})
                          \le\min\{1,M^5/(16N)\}.
$$

The menu may depend on earlier public information and on the fixed
$R$, or on independent coins chosen before $A$. Conditioning on that
information proves the same bound, then averaging preserves it. A
small menu chosen adaptively from unrestricted large integers is not
covered merely because few of its members were evaluated.

The actual reference source retries $A$ until $\gcd(B(A^2-4B),N)=1$.
The earlier reader proves that this unit gate has probability at least
$4/25$. Conditioning on that specific gate thus costs at most a factor
$25/4$ in the displayed upper bounds. Any additional rare postselection
must be charged separately. Implementations that return a proper gcd
earlier can factor outside the event being bounded here.

## 4. Cost and source boundary

For numerically polynomial $M$ or a polynomial-size menu of numerically
polynomial scalars, the displayed admission bound is $\mathrm{poly}(n)/N$,
where $n=\mathrm{bitlength}(N)$. The
[constant odd-order event](odd-order-curve-frequency.md) is compatible
with this: it proves existence of an odd common annihilator below $N$,
not its concentration in a small numerical range.

The degree calculation does not impose an $\Omega(m^2)$ cost on testing
an acquired candidate. The gcd-tested group arithmetic in the reader
verifies $[m]P=O$ using a number of additions proportional to
$\mathrm{bitlength}(m)$, or returns an intervening factor. A dense
expansion in $A$ has $d_m+1$ coefficient slots, so an algorithm choosing
that representation must pay for it; a short recurrence evaluation
does not expand that array. No polynomial-cost acquisition of a useful
large $m$, and no lower bound on all acquisition algorithms, follows.

The first nontrivial case also has a direct certificate interpretation.
The actual base formula rearranges to

$$
 R^2\Psi_3(A)=4R^3-
                    \bigl(R^2(A+2R)-1\bigr)^2.
$$

Thus, if a public $A$ with $\Psi_3(A)=0\bmod N$ is acquired, then

$$
                 d=\frac{R^2(A+2R)-1}{2R}
                 \quad\text{satisfies}\quad d^2=R\bmod N.
$$

Only the already legal inverses of $2$ and $R$ occur. This is an
explicit readout from a successful coefficient, not a way to acquire
that coefficient for free. Every coefficient choice and test here is
public, so the original four saved-root fibers remain intact.
