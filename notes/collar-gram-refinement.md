# Acquired Gram moments and correlated collar refinement

This note acquires the exact noncollinearity statistic of an actual collar
polygon, and derives its conditional refinement law under one shared
random offset. The six required moments have an elementary polynomial-bit
algorithm. The conditional mean is a weighted sum over triples; the
six-moment construction does not evaluate that sum. No polynomial
expected tree-size bound is asserted.

Use the candidate sets, half-open source ownership, affine leaf resolver
and rational masks of
[random-offset collar refinement](random-offset-collar-refinement.md).
All statements below are ordinary exact derivations. They involve no
numerical experiments or assumed counting oracle.

## 1. Six acquired moments detect the actual stopping condition

Let $S$ be the integer candidates in a current polygon, with odd source
$P$ and $1\le P,Q<T=2^n$. Define

$$
 M_{rs}=\sum_{(P,Q)\in S}P^rQ^s\quad(r+s\le2),\qquad M=M_{00},
$$

and

$$
 \Gamma(S)=\det
 \begin{pmatrix}
 M_{00}&M_{10}&M_{01}\\
 M_{10}&M_{20}&M_{11}\\
 M_{01}&M_{11}&M_{02}
 \end{pmatrix}.
$$

For a three-element subset $E\subseteq S$, let $\Delta(E)$ be the
determinant whose rows are $(1,P,Q)$ for its three points; its square
does not depend on their order. Cauchy--Binet gives the exact identity

$$
                       \Gamma(S)=\sum_{\substack{E\subseteq S\\|E|=3}}
                                            \Delta(E)^2.
$$

Equivalently, the sum over all ordered triples, allowing repetitions,
is $6\Gamma(S)$. Repeated points have zero determinant. Thus $\Gamma$
is a nonnegative integer and is positive exactly when $S$ contains
three noncollinear points. When it is zero, the existing empty/singleton
or affine-line resolver applies to the entire actual candidate set.

The checked [CollarGramVolume source](../formalization/Wimmelbilder/CollarGramVolume.lean)
derives the six-moment determinant, the ordered-triple identity,
nonnegativity, zero iff all triangle determinants vanish, and the common
line through two distinct points. Its
[scope note](collar-gram-volume-formalization.md) leaves unordered-subset
reindexing, moment acquisition, bit costs and all random-refinement laws
ordinary.

Subtracting one determinant row from the other two shows
$|\Delta(E)|<2T^2$. Consequently

$$
                    0\le\Gamma(S)\le4M^3T^4<4T^{10}.
$$

In particular the statistic has $O(n)$ output bits, including when a
resolved leaf has $\Gamma=0$. Sections 2--3 price its acquisition without
enumerating points or triples.

## 2. A closed, fixed-size weighted floor recurrence

For integers $\ell\ge0$, $m>0$, and possibly signed $a,b$, acquire all
ten quantities

$$
 F_{r,s}(\ell,m,a,b)=
 \sum_{i=0}^{\ell-1}i^r
       \left\lfloor\frac{ai+b}{m}\right\rfloor^s,
 \qquad r,s\ge0,\quad r+s\le3.
$$

This extends the smaller coupled system in
[one-overlay floor moments](one-overlay-floor-moments.md).
The four entries with $s=0$ are ordinary power sums. All entries vanish
at $\ell=0$.

First write $a=q_am+a_0$, $b=q_bm+b_0$, with
$0\le a_0,b_0<m$, using Euclidean quotients even for signed inputs.
Then expand

$$
 i^r\left(q_ai+q_b+
           \left\lfloor\frac{a_0i+b_0}{m}\right\rfloor\right)^s.
$$

Every resulting monomial belongs to the same family: its index degree
plus floor degree is at most $r+s$. Thus quotient removal is a fixed
linear transformation of one recursively acquired ten-entry vector.
If $a_0=0$, the reduced floor is zero and no reciprocal call is needed.

Now assume $\ell>0$, $0<a<m$, $0\le b<m$, and put

$$
 y=\left\lfloor\frac{a(\ell-1)+b}{m}\right\rfloor,
 \qquad
 g(t)=\left\lfloor\frac{mt+m-b+a-1}{a}\right\rfloor.
$$

When $y=0$, all entries with $s>0$ vanish. Otherwise let
$P_r(X)=\sum_{0\le i<X}i^r$ denote its Faulhaber polynomial.
For every $s\ge1$ the exact reciprocal identity is

$$
 F_{r,s}(\ell,m,a,b)
 =P_r(\ell)y^s
  -\sum_{t=0}^{y-1}\big((t+1)^s-t^s\big)P_r(g(t)).
$$

Indeed, writing $f_i=\lfloor(ai+b)/m\rfloor$, the identity
$f_i^s=\sum_{j=1}^{f_i}(j^s-(j-1)^s)$ counts its horizontal layers.
The layer $f_i\ge j$ starts at

$$
 \left\lceil\frac{mj-b}{a}\right\rceil=g(j-1),
$$

and its sum of $i^r$ is $P_r(\ell)-P_r(g(j-1))$.
The displayed reciprocal formula follows by exchanging two finite sums.

The polynomial in $(t,g(t))$ on its right has total degree at most
$(s-1)+(r+1)=r+s\le3$. Therefore **one** recursive vector at
arguments $(y,a,m,m-b+a-1)$ supplies every required term; this is not
a branching recursion over ten separate calls. The next modulus is
$a<m$, and after quotient removal the denominator pair follows Euclid.
Moreover $0\le y<\ell$ in the reduced case.

For $r\le2$, the only nonconstant Faulhaber denominators used in that
reciprocal formula divide six. They can be handled by exact rational
arithmetic or cleared before exact integer division. The pure $r=3$
entry is computed directly. If the original integer data have $H$ bits,
there are $O(H)$ Euclidean stages. All state dimensions and degrees are
fixed; quotient, offset and length heights, and the accumulated linear
transformations, have polynomial bit length in $H$. Thus the whole
vector is acquired with polynomial bit work and space. This argument
charges quotient removal, exact divisions and the unwind stack.

## 3. From affine polygon rows to the six moments

Substitute $P=2u+1$. A polygon specified by a polynomial-size list of
rational affine inequalities has, at each allowed integer $u$, a
cofactor interval $L(u)\le Q\le U(u)$, where $L$ is the maximum of its
lower lines and $U$ the minimum of its upper lines. Vertical constraints
give the source interval. Include $1\le Q<T$ among the inequalities.

Split the source at every pairwise rational line intersection, including
lower--upper crossings. Isolate integer crossing rows if necessary and
assign the remaining rows by half-open intervals. There are polynomially
many pieces. On each piece the active lower and upper lines are fixed,
and either $L>U$ throughout or $L\le U$ throughout. The former contributes
zero. On a latter piece put

$$
             f=\lfloor U(u)\rfloor,\qquad
             g=\lfloor-L(u)\rfloor=-\lceil L(u)\rceil.
$$

The three exact row sums are

$$
\begin{aligned}
 \sum_Q1&=f+g+1,\\
 \sum_QQ&=\frac{f(f+1)-g(g+1)}2,\\
 \sum_QQ^2&=
 \frac{f(f+1)(2f+1)+g(g+1)(2g+1)}6.
\end{aligned}
$$

The first is nonnegative even when the real interval contains no integer;
then all three formulas are zero. The power-sum polynomial identities
are valid for the signed $g$ as well. Multiplying the first formula by
$P$ and $P^2$, and the second by $P$, obtains the six moments. After a
source shift $u=u_0+i$, each term is one of the mixed floor monomials of
total degree at most three in Section 2. Rational line denominators are
cleared into positive integer moduli.

This prices the exact six moments and their $3\times3$ determinant in
polynomial work in the facet count and coefficient bit lengths. At a
reached random-refinement node these are polynomial in $n$: the retained
list has $O(n)$ inequalities and polynomial rational heights. No
pointwise scan, large Gaussian sum, or generic moment oracle is needed.

## 4. The shared-offset law for one actual triple

Condition on the complete history before an unresolved node's fresh
offset. Its $S$, assigned interval $[a,b)$, and $w=(b-a)/2$ are fixed.
For a point $(x,y)\in S$, write $d=xy-N$. The already proved
[one-point calculation](random-offset-collar-refinement.md) says that
the allowed position $u$ in its new width-$w$ cell is an interval $I(x,y)$:

* If $d=0$, take $I(x,y)=[0,w]$.
* If $d>0$ and $w^2-4Nd/y^2\ge0$, its endpoints are
  $w/2+d/y\pm\tfrac12\sqrt{w^2-4Nd/y^2}$; otherwise it is empty.
* If $d=-e<0$, its endpoints are
  $(\sqrt{Ne}-e)/y$ and $w-(\sqrt{Ne}+e)/y$; it is empty when
  these are reversed.

All nonempty intervals lie in $[0,w]$ under the actual guards
$w\le x/2$ and $|d|\le N/4$. Their closed endpoints retain equality
in the tangent/secant masks. Source ownership is separately half-open.

Fix an unordered triple $E=\{(x_i,y_i):1\le i\le3\}$. Set
$x_0=\min_i x_i$, $t_i=x_i-x_0$, and $s=\max_i t_i$.
If $s\ge w$, the points cannot share one half-open grid cell.
If $s<w$, let $u$ be the position of $x_0$ in its cell. All three
points are retained in that same child exactly when

$$
 u\in J_E:=[0,w-s)\ \cap\
                  \bigcap_{i=1}^3\bigl(I(x_i,y_i)-t_i\bigr).
$$

This is one interval, possibly empty or a singleton. The same-cell
condition is essential: three surviving points in different children
do not contribute to any child's Gram determinant. The old masks add
no new test to this formula because all three points already belong to
the fixed parent set $S$.

For a continuously uniform offset the exact probability is

$$
                         p_E=|J_E|/w,
$$

with $p_E=0$ for $s\ge w$. For $G$ equally spaced offsets, the
corresponding positions of $x_0$ are a rotated equally spaced grid.
Let $p_{E,G}$ be the fraction satisfying the exact rational masks and
same-child test. Interval counting, with the displayed endpoint
conventions, gives

$$
                         |p_{E,G}-p_E|\le2/G.
$$

This includes isolated equality hits. The refinement itself evaluates
only rational inequalities; it does not approximate the square roots.
For one specified triple its finite probability could also be obtained
by exact interval endpoint counting, using integer square-root and
rational comparisons. No such enumeration over all triples is part of
the per-node algorithm.

## 5. An exact conditional Gram law with paid finite coins

For the disjoint actual children $S_1,S_2,S_3$ (omitting empty source
cells), Cauchy--Binet and the preceding indicator identity give

$$
 \mathbb E\left[\sum_c\Gamma(S_c)\mid\text{history}\right]
       =\sum_{\substack{E\subseteq S\\|E|=3}}\Delta(E)^2p_{E,G}.
$$

In particular,

$$
 \left|\mathbb E\left[\sum_c\Gamma(S_c)\mid\text{history}\right]
       -\sum_{\substack{E\subseteq S\\|E|=3}}\Delta(E)^2p_E\right|
                       \le\frac{2\Gamma(S)}G.
$$

This suggests a concrete modification of the previous finite policy:
at an unresolved node acquire its moments and choose the least power
of two

$$
                         G\ge32\max\{M,\Gamma(S)\}.
$$

Draw the uniform offset using exactly $\log_2G$ fair bits. Acquire
all child moments before applying their affine leaf resolutions.
The actual sum $\sum_c\Gamma(S_c)$ is then acquired on that draw.
Both the mass-reference error and the Gram-reference error are at most
$1/16$, conditionally for this fixed input and complete history.
The bound $\Gamma<4T^{10}$ makes $\log_2G=O(n)$, so the modified
policy still has polynomial per-node work, polynomial coefficient
heights and the same pathwise cube-root bound proved for every offset
sequence in the earlier note. Resolved leaves require no draw.

Affine children have zero Gram determinant, so removing those children
does not change this one-step Gram sum. Its positivity detects precisely
whether any noncollinear child remains. Nevertheless, neither the
weighted triple mean nor its continuous reference has been acquired
jointly here. The interval endpoints and the same-cell restriction
depend on the three points together, and the six unweighted parent
moments do not evaluate those weights by the formulas above.

The bound $p_E\le\max\{0,1-s/w\}$ is immediate, but supplies no
uniform contraction for clustered triples in coarse cells. A useful
expected-work theorem would require a further estimate or acquired
aggregate controlling the actual noncollinear children. The
[coarse-cap witness](coarse-collar-noncollinearity.md) already forces
many such pieces in completed balanced bands, and under its specified
uniform-root search law. The present result is the exact acquired
statistic and correlated refinement identity, not a new factoring-time
bound.
