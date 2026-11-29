# Rank audit for the fixed signed quintic

This working note checks the extra-unit branch of the
[signed quadratic pair](signed-quadratic-unit-interface.md).
It counts all four directly supplied units and proves that every
integer parameter with $|a|\ge4$ gives five distinct real roots.
Consequently this branch does not provide a growing family with a
guaranteed unit-rank surplus. This is a statement about the displayed
family, not a lower bound for factoring or for other constructions.

## 1. The four actual units

Let $\sigma\in\{1,-1\}$ and $a\in\mathbb Z$. Set

$$
 b=a-\sigma,\qquad c=2b,\qquad
 q(Y)=Y^2+cY,\qquad h_\pm(Y)=q(Y)\pm1.
$$

After imposing the extra-unit condition $a=c/2+\sigma$, the monic
quintic completion is

$$
 \begin{aligned}
 F_{a,\sigma}(Y)
   &=Y+b h_+(Y)+h_+(Y)h_-(Y)(Y+a)\\
   &=(Y+a)q(Y)^2+bq(Y)-\sigma.
 \end{aligned}
$$

The literal remainders are $Y$ modulo $h_+$ and $Y+c$ modulo
$h_-$. Also

$$
                        F_{a,\sigma}(0)
                          =F_{a,\sigma}(-c)=-\sigma.
$$

If this quintic is irreducible and $\alpha$ denotes its root, the
four elements

$$
                h_+(\alpha),\quad h_-(\alpha),
                \quad\alpha,\quad\alpha+c
$$

are actual integral global units. Their norms, in this order, are

$$
                              1,\quad -1,\quad\sigma,\quad\sigma.
$$

For the quadratic atoms this follows from the literal resultant
calculation in the signed-pair note. For the linear atoms it follows
from the two displayed polynomial values and the odd degree.
An integer multiplication matrix of determinant $1$ or $-1$ gives
an inverse in $\mathbb Z[\alpha]$ by its adjugate. There is no
maximal-order or algebraic square-root acquisition in this assertion.

Thus a count of only three available units would miss $\alpha+c$.
Conversely, four supplied units need not be multiplicatively
independent, and their number alone does not imply a useful relation
when the field's free unit rank is four.

## 2. Five real roots for every $|a|\ge4$

Center the variable by $X=Y+b$. The polynomial becomes

$$
 G_{b,\sigma}(X)
       =(X+\sigma)(X^2-b^2)^2+b(X^2-b^2)-\sigma.
$$

First suppose $a\ge4$ and $\sigma=1$, so $b=a-1\ge3$.
Put

$$
                            x_L=-\sqrt{b^2+2/3}<-b.
$$

Direct substitution gives

$$
 G(x_L)=\frac{4x_L+6b-5}{9}>0,
 \qquad G(-b)=G(b)=-1,
 \qquad G(0)=b^3(b-1)-1>0.
$$

For the first strict inequality, both $6b-5$ and
$4\sqrt{b^2+2/3}$ are positive, and

$$
 (6b-5)^2-16(b^2+2/3)
               =20b(b-3)+43/3>0.
$$

The monic quintic has negative sign sufficiently far to the left
and positive sign sufficiently far to the right. Its signs at

$$
             -\infty,\quad x_L,\quad-b,\quad0,
             \quad b,\quad+\infty
$$

are therefore $-,+,-,+,-,+$. Each of the five intervening disjoint
open intervals contains a real root.

Next suppose $a\ge4$ and $\sigma=-1$, so $b=a+1\ge5$.
Use the ordered points

$$
       -\infty,\quad-b,\quad0,\quad
       \sqrt{b^2-2},\quad\sqrt{b^2-1},\quad b.
$$

Their signs are again $-,+,-,+,-,+$. Indeed,

$$
 \begin{gathered}
 G(-b)=G(b)=1,\qquad G(0)=-b^4-b^3+1<0,\\
 G\bigl(\sqrt{b^2-2}\bigr)
             =4\sqrt{b^2-2}-2b-3>0,\\
 G\bigl(\sqrt{b^2-1}\bigr)
             =\sqrt{b^2-1}-b<0.
 \end{gathered}
$$

The remaining positive inequality follows from
$\sqrt{b^2-2}>b-1$, giving a lower bound $2b-7>0$.
Thus there are five roots in disjoint open intervals in this case
as well.

Finally, the literal reflection identity

$$
                 F_{-a,-\sigma}(-Y)=-F_{a,\sigma}(Y)
$$

reduces $a\le-4$ to the positive-parameter cases. A degree-five
polynomial with five roots in disjoint intervals has exactly five
distinct real roots. The proof does not assume irreducibility and
does not use any computed examples.

## 3. Consequence and finite exceptions

Whenever $|a|\ge4$ and this polynomial is irreducible, its signature
is $(5,0)$ and its free unit rank is $5-1=4$. The four explicit
units in Section 1 therefore do not exceed that ambient rank. Their
actual relation lattice can still be computed, but this construction
has not proved it contains a nonzero useful private-root direction.
Torsion pooling handles a supplied nonzero relation; it does not
create one from an insufficient rank count.

The only integer parameters outside this all-real theorem are
$a\in\{-3,-2,-1,0,1,2,3\}$ with $\sigma=\pm1$: fourteen
explicit polynomials. No irreducibility or signature classification
of those finite exceptions is asserted here. Any proposed use must
check the actual polynomial and acquire its modular root and private
seed law. They are a finite exceptional family, not an unbounded
parameter regime hidden by the estimate.

This audit removes the unsupported one-real rank-surplus inference
from the large-parameter quintic branch. It does not rule out an
additional acquired unit or relation, a different signed family, or
the separately acquired growing-degree anchor source. All arguments
in this working note are ordinary arithmetic and real sign arguments;
no additional Lean module or complete complexity claim is attached.
