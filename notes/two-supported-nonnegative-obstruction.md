# The clustered two-supported source has no nonnegative completion in its natural shift range

For every successful return of the
[two-supported CRT source](two-supported-exponent-source.md), the
whole nonnegative completion family is empty when

$$
                   s\ge12,\qquad 0\le b\le s+1,
                   \qquad
                   e=b\mathbf1+\kappa_1e_1+\kappa_2e_2.
$$

Both exceptional increments may be arbitrary integers. No numerical
cap on them is needed. The result holds for every integer completion
parameter, irrespective of its prescribed residue modulo $N$.

The proof has two steps. Nonnegative polynomial interpolation forces
both exceptional increments to vanish in this clustered geometry.
The remaining diagonal pattern is then excluded by reciprocal
quadratic identities and two integer test points.

This is a statement about the source's entire natural common-shift
window, not about isolated seeds. It does not exclude shifts outside
$[0,s+1]$, different coefficient geometry or exponent families, or
sign-changing completions with eligible smaller components.
Proper-factor exits of the source remain valid.

## 1. The actual source bounds

On a successful source return, the trial-division preprocessing gives
$p,q>16s$, hence $N>256s^2$. Write

$$
 m=s-2,\qquad u=aN,\qquad C=C_1=aBT,
 \qquad B=\prod_{j=3}^s(aw_j+1).
$$

Here $a,T\ge1$ and
$2jN\le w_j<(2j+1)N$, exactly as in the acquired CRT construction.
Thus

$$
 \begin{gathered}
 C\ge(6u)^m,\qquad
 C_1=C,\quad C_2=C+a,\quad C_j=C+aw_j+1,\\
 C\le C_i\le C+3su,\qquad
 |C_i-C_j|\ge u\quad(i,j\ge3,\ i\ne j).
 \end{gathered}
$$

All coefficients are ordered $C_1<C_2<\cdots<C_s$.
Since $m\ge10$ and $u\ge N>256s^2$, the first bound also gives
$C\ge6su$ and $C\ge2$. Consequently

$$
                         C\le C_i\le3C/2.
$$

These estimates use the actual products. They do not replace a
coefficient-bit bound by an unproved numerical bound.

For a real $c\ge2$, let

$$
 r(c)=\frac{\sqrt{c^2+4}-c}{2}>0,\qquad
 z(c)=-c-r(c)<0
$$

be the two roots of $Y^2+cY-1$. Over $C\le c\le3C/2$,

$$
 \frac1{3C}\le r(c)\le\frac1C,\qquad
 \frac1{9C^2}\le |r'(c)|\le\frac1{C^2},
 \qquad C\le|z(c)|\le2C.
$$

Indeed $r'(c)=-r(c)/\sqrt{c^2+4}$, and the stated bounds follow
from $c\ge C$, $c\le3C/2$ and $C\ge2$.
Also $|z'(c)|=1-|r'(c)|\ge1/2$.
Therefore distinct common slots have positive-root separation
at least $u/(9C^2)$ and negative-root separation at least $u/2$.
For either exceptional positive root $x=r(C_1)$ or $r(C_2)$,

$$
                         |x-r(C_j)|\le3su/C^2
                         \qquad(j\ge3).
$$

## 2. A nonnegative polynomial gives an exact vector interpolation bound

Suppose an integral monic $F$ of degree $2s+2$, with $F(0)=1$,
has the source remainders and is nonnegative on the real line.
A real polynomial of this form can be written

$$
                              F=U^2+V^2,
                              \qquad \deg U,\deg V\le s+1.
$$

For completeness, every real root of $F$ has even multiplicity.
Choose half of each such multiplicity and one root from each
nonreal conjugate pair to form a monic complex polynomial $G$
of degree $s+1$. Then $F=G\overline G$; writing
$G=U+\mathrm iV$ proves the identity with real coefficients.
No integrality or rationality of $U,V$ is assumed.

Use all $m$ positive common roots and any four distinct negative
common roots as interpolation nodes. There are $m+4=s+2$ nodes,
one more than the permitted degree of $U,V$. If $\ell_\xi$ is
the actual Lagrange basis polynomial of node $\xi$, then

$$
 \begin{split}
 (U(x),V(x))&=\sum_\xi\ell_\xi(x)(U(\xi),V(\xi)),\\
 \sqrt{F(x)}&\le\sum_\xi|\ell_\xi(x)|\sqrt{F(\xi)}.
 \end{split}
$$

The last inequality is the Euclidean triangle inequality. It is
an identity-based bound on the actual nonnegative polynomial,
not a proposed polynomial evaluator or a rank assumption.

## 3. Explicit Lagrange weights in this geometry

For a positive common node, every ratio between positive-node
distances is bounded by

$$
             \frac{3su/C^2}{u/(9C^2)}=27s.
$$

Each of its four negative-node ratios is at most three, since
opposite-sign distances lie between $C$ and $3C$. Therefore

$$
             |\ell_\xi(x)|\le81(27s)^{m-1}
                         \quad(\xi\text{ a positive node}).
$$

For a negative common node, each of the $m$ positive-node ratios
is at most $3su/C^3$. Each of its other three negative-node
ratios is at most $8C/u$, a conservative bound from Section 1.
Thus

$$
             |\ell_\xi(x)|
                \le512(3s)^m u^{m-3}C^{3-3m}
                         \quad(\xi\text{ a negative node}).
$$

In all common slots the source value is $F(\xi)=\xi^{2b}$.
As $0\le b\le m+3$, these bounds give

$$
 \begin{split}
 \sqrt{F(x)}
 \le{}&81m(27s)^{m-1}C^{-b}\\
     &+2048(3s)^m3^b u^{m-3}C^{b+3-3m}.
 \end{split}
$$

The factor four in the second line counts the four selected
negative nodes. Their absolute values are at most $2C<3C$.

## 4. Every exceptional increment must be zero

Suppose the increment at the chosen exceptional slot satisfies
$\kappa_i\le-1$. Its exact value is
$\sqrt{F(x)}=x^{b+\kappa_i}$, with $0<x<1$. Hence

$$
 \sqrt{F(x)}
       \ge x^{b-1}=\frac{x^b}{x}
       \ge3^{-b}C^{1-b}=:M.
$$

This includes $b=0$; no negative-power inequality is reversed.
Divide the first term of the interpolation upper bound by $M$.
Using $b\le m+3$ and $m/s<1$, it is at most

$$
 \frac{81m(27s)^{m-1}3^b}{C}
 \le\frac{81(81s)^m}{C}
 \le81\left(\frac{81s}{6N}\right)^m
 <2^{-63}.
$$

The last inequality uses $s\ge12$, $N>256s^2$ and $m\ge10$:
$81s/(6N)<1/128$ and $81<128$.

For the second term the ratio is at most

$$
 \begin{split}
 &2048(3s)^m3^{2b}u^{m-3}C^{2b+2-3m}\\
 &\qquad\le2^{21}(27s)^m u^{m-3}C^{8-m}\\
 &\qquad\le2^{21}(27s)^m C^{9-m}\\
 &\qquad\le\frac{2^{21}(27s)^m}{C}
 \le2^{21}\left(\frac{27s}{6N}\right)^m
 <2^{-69}.
 \end{split}
$$

Here $2048\cdot3^6<2^{21}$, $u^{m-3}\le C$, $m\ge10$,
and $27s/(6N)<1/512$. The total upper bound is strictly less
than $M$, contradicting the lower bound.

Thus both exceptional increments are nonnegative. Apply the same
argument to

$$
                            F^\#(Y)=Y^{2s+2}F(-1/Y).
$$

It is again integral and monic with constant term one, and remains
nonnegative. Its common shift is $b'=s+1-b$, still in $[0,s+1]$,
and its exceptional increments are $-\kappa_1,-\kappa_2$.
The unchanged coefficient geometry supplies the same interpolation
bound. Hence both increments are also nonpositive, and

$$
                              \kappa_1=\kappa_2=0.
$$

The reciprocal is used only in an impossibility proof. Its modular
evaluation point need not remain one.

## 5. The diagonal pattern also fails

We now have $F\equiv Y^{2b}\pmod{k_i}$ in every slot.
First, the zero-exception version of the
[central-shift argument](sparse-pattern-central-shifts.md) gives

$$
                               s-2<2b<s+4.
$$

Its slight hypothesis change is justified here by $C_i\ge s+1$.
For $2b\le s-2$, the quotient in
$F=Y^{2b}+HQ$ is an integer monic quadratic, and

$$
 |H(-C_i)|\ge(C_i-1)^{s-1}
           \ge2C_i^{s-2}>C_i^{2b}.
$$

Weak alternating signs would require $s-1\le4$, a contradiction.
The reciprocal excludes $2b\ge s+4$. Replacing $F$ by its
reciprocal when needed, assume $b\le(s+1)/2$. Thus the only cases
are $2b=s$ for even $s$, and $2b=s-1$ or $s+1$ for odd $s$.
In particular $1\le b\le s$.

Put

$$
 \Pi(z)=\prod_{i=1}^s(z+C_i),\qquad
 z=Y-Y^{-1},\qquad w=Y+Y^{-1}.
$$

Literal multiplication gives $H(Y)=Y^s\Pi(z)$. Since $F(0)=1$,
the actual quadratic quotient has the form

$$
                  F=Y^{2b}+H(Y^2+tY+(-1)^s)
$$

for some integer $t$. The rest of the argument even permits real $t$.
For each real $z$ there is a positive $Y$ with $Y-Y^{-1}=z$;
the other branch is $-Y^{-1}$ and has the same $z$.

If $s$ is odd and $2b=s+1$, division by $Y^{s+1}$ gives

$$
                             1+(z+t)\Pi(z)\ge0
                             \quad\text{for all real }z.
$$

If $s$ is odd and $2b=s-1$, the two branches instead give

$$
          1+Y^2(z+t)\Pi(z)\ge0,\qquad
          1+Y^{-2}(z+t)\Pi(z)\ge0.
$$

They imply $(z+t)\Pi(z)\ge-\min(Y^2,Y^{-2})\ge-1$.
Thus the same necessary inequality holds in both odd cases.
At the two integer points

$$
                              z_4=-C_4+1,\qquad z_5=-C_5+1,
$$

the product $\Pi$ is respectively negative and positive, with
integer absolute values at least one. All relevant gaps exceed
two. The necessary inequality therefore forces

$$
 t\le C_4-1+\frac1{|\Pi(z_4)|},\qquad
 t\ge C_5-1-\frac1{\Pi(z_5)}.
$$

These bounds contradict $C_5-C_4>2$.

If $s$ is even, $2b=s$. On the positive branch $w=Y+Y^{-1}>0$,
and the two branch inequalities are

$$
             1+Y(w+t)\Pi(z)\ge0,\qquad
             1+Y^{-1}(w-t)\Pi(z)\ge0.
$$

At $z=z_4$ write $\Pi(z_4)=-A$, where $A\ge1$. Dividing the
first inequality by $Y$ and multiplying the second by $Y$,
then adding, gives

$$
                             w(1-2A)\ge0.
$$

This is impossible because $w>0$. Every remaining diagonal case
has now been excluded.

## 6. Consequence for the acquired algorithm

On every successful return of this exact CRT source, with $s\ge12$,
the closed nonnegative interval is empty for every natural-window
triple, independently of the two exceptional increments and of the
completion congruence. Its admission probability is therefore zero.
Reseeding or increasing the exceptional-exponent cap cannot make
this particular event useful.

The source and its integral directions remain correctly acquired.
The generic [critical-component search](critical-component-completion.md)
still exhausts its finite parameter list, but the separate
[component-degree theorem](two-supported-component-degree.md) proves
that this actual source has no integer critical parameters for $s\ge6$.
Its subsequent affine selector instead targets squarefree reducible
completions. Common shifts outside $[0,s+1]$, changed coefficient
geometry and other exponent families are not covered by this
nonnegative exclusion. Earlier proper-factor exits are not excluded
either. No useful probability is inferred for any remaining route.

The sum-of-squares interpolation and these geometric bounds are
ordinary proofs. No numerical evidence or completeness claim for
semiprime factorization is used.

The actual reciprocal product identities and the even/odd scalar
bracket consequences have a separate
[Lean formalization](reciprocal-quadratic-product-formalization.md).
That finite scope does not formalize the interpolation, source geometry,
central-shift reduction or full exclusion theorem.
