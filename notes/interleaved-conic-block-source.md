# Interleaved integral blocks from full conic root fibers

For every block size $k\ge2$ and distinct-odd-prime semiprime
$N=pq$, there is a polynomial expected-work factor-or-source
algorithm that acquires positive integer coefficients

$$
       A_1<B_1=A_1+1<A_2<B_2=A_2+1<\cdots<A_k<B_k=A_k+1
$$

and an integral block representative $W$ with

$$
 W\equiv Y^2\pmod{Y^2+A_iY-1},\qquad
 W\equiv1\pmod{Y^2+B_iY-1}.
$$

All $2k$ coefficient images are unit squares, and all $2k$ saved
private roots remain independent uniform members of their four-root
fibers conditional on the complete public source transcript. The
public images are correlated: each paired image differs by one. No
independence or uniformity on all public quadratic residues is claimed.

Writing $n=\mathrm{bitlength}(N)$, the final coefficient bit lengths
are $O(k^6(n+\log k))$. The source, its integral certificate and
signed common/block representatives are acquired at their stated
polynomial costs. This changes the separated geometry of the earlier
[growing source](growing-block-square-source.md); it does not establish
a nonnegative completion, an eligible field component, or a useful
admission probability. Section 7 records a complementary-label
irreducibility restriction that still holds in this new geometry.

The affine-edge Bezout, product-gcd and CRT-compatibility statements
are [Lean-checked](interleaved-block-crt-formalization.md).
The sampling, integral block certificate, height and expected-work
arguments remain ordinary proofs. No numerical experiment is used.

## 1. A conic pair with two complete private root fibers

First trial divide through the integer $16k^4+5$. A proper divisor
returns a factor. On the remaining branch both unknown primes exceed
that cutoff.

Sample a uniform private unit $\lambda\pmod N$ and form

$$
       u=(\lambda-\lambda^{-1})/2,\qquad
       v=(\lambda+\lambda^{-1})/2.
$$

Then $v^2-u^2=1$. Require both $u$ and $v$ to be units by
gcd tests. A proper gcd returns a factor; a failed gate with gcd $N$
discards this draw. On success publish only

$$
                         r=u^2,\qquad r+1=v^2,
$$

and keep $\lambda,u,v$ private. Repeat independently to acquire
$k$ accepted pairs before the batch gates below. A discarded batch
is replaced by an entirely fresh batch.

The source law has an elementary finite-field count. At an odd prime
$p$, the rejected unit parameters are those satisfying
$\lambda^2=1$ or $\lambda^2=-1$. The first equation has two
solutions; the second has $\nu_p\in\{0,2\}$ solutions, and
the two sets are disjoint. Thus the accepted set has size
$p-3-\nu_p$. For every public value

$$
 S_p=\{r\in\mathbb F_p:r\ne0,-1, r\text{ and }r+1
                         \text{ are squares}\},
$$

there are exactly four root pairs $(u,v)$, and
$\lambda=v+u$ bijects these pairs with the accepted parameters
above that value. Indeed $(v+u)(v-u)=1$, so this inverse is always
a unit and recovers the displayed parameterization. Consequently

$$
                   |S_p|=(p-3-\nu_p)/4\ge(p-5)/4,
$$

and the accepted public $r$ is uniform on $S_p$. No character-sum
theorem is needed. By CRT, conditional on a conic pass modulo $N$,
the two public prime coordinates are independently uniform on
$S_p,S_q$.

At each prime the conic pass probability is
$1-(2+\nu_p)/(p-1)\ge1-4/(p-1)>3/4$ under the cutoff.
Thus a complete conic draw passes with probability greater than
$9/16$. Uniform unit acquisition also has constant expected overhead:
sample residues and test their gcd with $N$, retaining proper-factor
exits. These operations and every failed draw are charged.

Conditional on a retained public $r$ modulo $N$, all $4^2$
unit root pairs are equally likely. The displayed conic equation
imposes no further constraint on their signs. It is already implied
by the public squares.

## 2. Public gates and a uniform batch bound

Let the retained public values be $r_1,\ldots,r_k$. For every
ordered pair $i\ne j$, define the public slope residue

$$
                             \bar h_{ij}=r_j-r_i.
$$

Use the following public gcd gates:

1. For every two distinct ordered off-diagonal pairs $(i,j)$ and
   $(h,\ell)$, require $\bar h_{ij}-\bar h_{h\ell}$ to be a
   unit modulo $N$.
2. Require all differences between distinct images among the $2k$
   labels $r_i,r_i+1$ to be units. The $k$ within-pair differences
   are identically one and need no test.

A proper gcd returns a factor. A failed nonfactor gate discards the
whole batch. Only the public squares control these choices. In
particular gate 2 includes all $r_j-r_i+1$ with $i\ne j$,
which will be the cross-edge residues in the construction.

None of the tested slope differences is structurally zero. The
coefficient vector of

$$
                         r_j-r_i-r_\ell+r_h
$$

is zero only if the two ordered off-diagonal pairs are the same.
Otherwise it has a nonzero coefficient in $\{\pm1,\pm2\}$.
That coefficient remains nonzero at every odd prime. Fixing all
other $r$ values therefore leaves at most one forbidden value of
one uniform $S_p$ coordinate. Each gate has failure probability at
most $1/|S_p|\le4/(p-5)$ at $p$. The same argument applies to
the nonconstant image-difference gates.

With $m=k(k-1)$ ordered slopes, the number of tests is at most

$$
 T_k=\binom m2+\binom{2k}2-k
     =\tfrac12k^4-k^3+2k^2-\tfrac32k\le k^4.
$$

Independence of the gates is unnecessary. The union bound over both
prime coordinates gives

$$
 \Pr(\text{some gate fails})
 \le4T_k\left(\frac1{p-5}+\frac1{q-5}\right)<\frac12.
$$

Thus a fresh accepted-conic batch passes all public gates with
probability greater than $1/2$, unless a factor is already returned.
This is a source acceptance bound, not a field-admission bound.

## 3. Integer lifts with distinct ordered slopes

Let $\widetilde r_i\in\{1,\ldots,N-1\}$ be the canonical
integer lifts. Use the explicit integer ruler

$$
 v_i=i+(2k+1)i^2,\qquad
 w_i=\widetilde r_i+4Nv_i\quad(1\le i\le k).
$$

All ordered nonzero differences of the $v_i$ are distinct. Indeed,
with $d=j-i\ne0$,

$$
                   v_j-v_i=d+(2k+1)d(i+j).
$$

Equality of two such differences determines $d$ modulo $2k+1$.
Since $-(k-1)\le d\le k-1$, it determines $d$ as an integer.
Cancelling the same nonzero $d$ then determines $i+j$, hence the
ordered pair. This ruler has $v_i=O(k^3)$.

The positive integers $w_i$ are strictly increasing, with successive
gaps greater than two, and have $O(n+\log k)$ bits. Their
ordered off-diagonal differences

$$
                              h_{ij}=w_j-w_i
$$

are all distinct integers. To verify this without a search, compare
two such differences. Their difference is

$$
 4N(v_j-v_i-v_\ell+v_h)
       +(\widetilde r_j-\widetilde r_i-
                           \widetilde r_\ell+\widetilde r_h).
$$

The first parenthesis is a nonzero integer by the ruler property.
The remaining canonical-lift error has magnitude less than $2N$,
so cancellation is impossible. Acquire the least common multiple

$$
 L=\mathop{\mathrm{lcm}}_{\{(i,j),(h,\ell)\}}
                           |h_{ij}-h_{h\ell}|.
$$

The lcm ranges over unordered pairs of distinct ordered off-diagonal
edges. Every entry is nonzero and a unit modulo $N$ by gate 1,
so $\gcd(L,N)=1$. Iterated gcds and exact division acquire this
least common multiple without factoring. The product of the entries
is used only as a bit-length upper bound; the actual construction
does not enlarge $L$ to that product.

Acquire the positive integer $a$ by CRT,

$$
                       a\equiv0\pmod L,\qquad a\equiv1\pmod N,
                       \qquad 0<a\le LN.
$$

For example, $a=Lz$ with $z$ the least positive inverse of
$L$ modulo $N$ has these properties. The reverse ordered slopes
are distinct, so $L$ includes a factor $2|h_{ij}|$; in particular
$a$ is larger than two.

## 4. Pairwise cross-coprimality and the actual CRT

Define signed cross edges

$$
                       E_{ij}=a(w_j-w_i)+1.
$$

The diagonal edges are one. Every off-diagonal edge is nonzero,
has absolute value greater than one, and is a unit modulo $N$:
its residue is $r_j-r_i+1$, covered by gate 2.

All off-diagonal edge absolute values are pairwise coprime. If an
integer $d>0$ divides two edges associated to distinct slopes
$h,h'$, it divides $a(h-h')$. Also $\gcd(d,a)=1$, because
each edge is one modulo $a$. Hence $d\mid h-h'$. That slope
difference divides $L$, and therefore $a$, so $d=1$.

Put

$$
 R_i=\prod_j|E_{ij}|,\qquad S_j=\prod_i|E_{ij}|,\qquad
                         K=\prod_{i\ne j}|E_{ij}|.
$$

The desired congruences are

$$
 M\equiv-aw_i\pmod {R_i},\qquad
 M\equiv-(aw_j+1)\pmod {S_j},\qquad M\equiv0\pmod N.
$$

They are compatible by ordinary pairwise-coprime CRT, with no
factorization of an edge. Equivalently assign the residue $-aw_i$
modulo each off-diagonal $|E_{ij}|$. The column residue agrees
because

$$
                    (-aw_i)-[-(aw_j+1)]=E_{ij}.
$$

Different off-diagonal moduli are pairwise coprime, and all are
coprime to $N$. Their product is $K$, so the full system has
least modulus $NK$. Acquire its least positive representative
$0<M\le NK$ and set

$$
                        A_i=M+aw_i,\qquad B_i=A_i+1.
$$

All coefficients are positive. The strict spacing of the $w_i$
gives the interleaved ordering at the start of this note. The image
conditions are exact:

$$
                     A_i\equiv r_i,\qquad B_i\equiv r_i+1\pmod N.
$$

Moreover $B_j-A_i=E_{ij}$, and the CRT gives
$R_i\mid A_i$, $S_j\mid B_j$. Thus the full cross-product
divisibilities required by the general integral block criterion hold.
Absolute values only remove irrelevant signs from these divisibilities.

## 5. Integral block acquisition and the private-root law

For completeness, let

$$
 P_A(X)=\prod_i(X+A_i),\quad P_B(X)=\prod_j(X+B_j),\quad
 H_A(Y)=\prod_i(Y^2+A_iY-1),\quad
 H_B(Y)=\prod_j(Y^2+B_jY-1).
$$

The cross-product $K$ divides both $P_A(0)$ and $P_B(0)$.
Conversely the additive group $\mathbb Z[X]/(P_A,P_B)$ has
order $K$, by the nonzero resultant determinant, and evaluation at
zero surjects onto $\mathbb Z/c\mathbb Z$, where
$c=\gcd(P_A(0),P_B(0))$. Therefore $c\mid K$ and $c=K$.
That evaluation map is an isomorphism, so
$X\in(P_A,P_B)$.

Substitute $X=Y-Y^{-1}$. The Laurent ring is free of rank two
over $\mathbb Z[X]$, while $Y$ is already a unit modulo each
monic $H_A,H_B$ because their constant terms are $\pm1$.
The ideal criterion therefore supplies

$$
                    U H_A+V H_B=Y^2-1
$$

with integral polynomial multipliers. These are actually acquired:
solve the nonsingular Sylvester system with both multiplier degrees
below $2k$. Its unique rational solution is integral, since an
integer solution can be reduced by monic division to those degree
bounds. Exact linear algebra gives polynomial bit cost and output
height, as in the
[general block compiler](growing-block-square-source.md).

The literal polynomial $W=1+V H_B$ has the required remainders
$Y^2$ on block $A$ and one on block $B$. Its multiplication
determinant on $\mathbb Z[Y]/(H_AH_B)$ is one, since each
quadratic component norm is one. The adjugate acquires an integral
inverse. The common direction $Y^2$ is also an integral unit.
Consequently every signed pattern

$$
                          e=b\mathbf1+\tau\mathbf1_A
$$

has an acquired integral representative, with expansion cost
polynomial in the expanded input and the numerical quantity
$1+|b|+|\tau|$.

The saved roots of the final coefficients are exactly the original
$(u_i,v_i)$. All gates, lift choices, inverses and CRT choices depend
only on the public $r_i$ and fixed public rules. Conditional on this
entire transcript, each accepted conic parameter still ranges
uniformly over its $4^2$ root pairs, independently for the $k$
pairs. Hence all $2k$ individual roots are independent uniform
four-root-fiber members. Public batch rejection and its recorded
history do not distinguish any choices within these fibers.

Unlike the earlier rectangle product map, this source outputs the
conic roots themselves. There is no extra private product constraint
or lost sign direction. The known differences between paired squares
restrict the public image law, which must be retained in any later
probability argument; they do not restrict the conditional private
sign law.

## 6. Complete work and height accounting

Let $\ell=n+\log(k+1)$. The source uses $O(k^4)$ public gcd
gates after a polynomial numerical cutoff, and the accepted-conic
batch has pass probability bounded below by a constant. Unit draws,
conic rejections, failed batches and all proper-factor exits are
charged. Thus the complete source has polynomial expected bit work
in $k,n$.

The integer lift and CRT heights can be bounded directly:

* Each $w_i$, slope and slope difference has $O(\ell)$ bits.
* There are $O(k^4)$ entries in the lcm defining $L$. Its
  product upper bound gives $O(k^4\ell)$ bits for $L$ and $a$.
* Each $E_{ij}$ has $O(k^4\ell)$ bits. Their $O(k^2)$-fold
  product $K$, the CRT representative $M$, and every final
  $A_i,B_i$ have $O(k^6\ell)$ bits.

All gcds, extended inverses and CRT computations are polynomial in
these bit lengths. No auxiliary integer is factored. The subsequent
polynomial products, Sylvester solve and adjugate operations also have
polynomial dimensions and coefficient heights. These bounds concern
the actual acquired source, not a description that defers an integer
or field search.

## 7. What the changed geometry does and does not acquire

The two coefficient blocks now interleave in matched pairs of gap
one. They are not two separated clusters, so an argument whose
essential premise is that every $A_i$ lies below every $B_j$
cannot simply be transferred. No positive signature-admission rate
follows from removing that premise.

In fact one exact complementary-label restriction survives by a
different argument. Put $s=2k$,

$$
 \mathcal M_A(Z)=\prod_i(Z-A_i),\qquad
 \mathcal M_B(Z)=\prod_i(Z-B_i),\qquad
 \mathcal M=\mathcal M_A\mathcal M_B.
$$

For odd $1\le r<s-1$, let $V_r(Z)=y^{-r}-y^r$ with
$Z=y^{-1}-y$, and let $R_r$ be the degree-below-$s$ integer
interpolant that is zero on $A$ and $V_r$ on $B$. The general
block certificate acquires this interpolant. Since the nodes occur
in the displayed interleaved order,
$\mathcal M'(B_i)>0$ for every $i$. The literal Lagrange formula
therefore gives

$$
             [Z^{s-1}]R_r
                   =\sum_i\frac{V_r(B_i)}{\mathcal M'(B_i)}>0.
$$

There is also an integral lower bound. Write $c_r$ for this leading
coefficient and $\ell=A_1\ge2$. The acquired interpolant $R_1$
has integer coefficients, so its positive leading coefficient satisfies
$c_1\ge1$. Positivity of every weight in the displayed sum gives

$$
 c_r\ge\ell^{r-1}c_1,
 \qquad V_r(B_i)\ge B_i^r\ge\ell^{r-1}B_i.
$$

Thus $\deg R_r=s-1$, and
$J_r=R_r(R_r-V_r)/\mathcal M$ has degree $s-2$ with leading
coefficient $c_r^2$. For $k\ge3$ and odd
$1\le r\le s-5$, the
[complementary norm identity](complementary-block-admission.md)
again excludes reducibility of every integer completion: its term
$-2tR_r$ forces $t=0$, after which the degree-$s-2$ term
$-J_r$ cannot cancel the degree-$r+1$ baseline. The component-degree
argument only needs distinct integer coefficient nodes and remains
valid with the paired gaps one. It does not assume that every gap
is greater than two: the two extreme nodes have the same resultant
sign, and each remaining node is more than two from at least one
extreme when $s\ge6$.

At the remaining boundary $r=s-3$, cancellation of the two
degree-$s-2$ terms would require $c_r^2=1$. But $r\ge3$
and $c_r\ge\ell^{r-1}c_1>1$. Therefore every integer
completion is irreducible throughout the full interior complementary
range $1\le r\le s-3$, including both cases when $k=3$.
This proof uses interleaving and the integral certificate; it does
not depend on a lower bound for the multiplier or common translation.

The [stronger integral-coefficient bound](interleaved-integral-height-exclusion.md)
now excludes every natural complementary nonnegative completion,
and the [endpoint argument](interleaved-complementary-endpoints.md)
completes irreducibility of that menu. A different
[gcd-repair multiplier](interleaved-gcd-repair-source.md) preserves
the full conditional private-root law and certificate without forcing
the full slope lcm. Its public acceptance law is broader.
The irreducibility argument above still applies to that replacement.
Other exponent patterns, actual generated-unit rank and useful
event probabilities require their own estimates. No complete
factoring exponent follows from the source construction alone.
