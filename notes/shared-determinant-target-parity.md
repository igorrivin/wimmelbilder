# Shared determinant targets: an acquired parity and its square test

Planting determinant-product values in one field pairs the good
ideal valuations of the resulting linear atoms. Their complete
product has even valuations outside the explicit bad integer and
the calibration factors. When the calibration factors are known
squares, they introduce no exceptional parity support, and an
even number of atoms also has an acquired square norm. This is
an actual square-class candidate. It need not be a global square.

When the number of points, field degree and expanded descriptions
are polynomial in the input length, this particular candidate has
polynomial expanded height. Its global-square test, root acquisition
and legal modular readout can then all be paid polynomially.
General supplied points still require the actual seed projection.
The full-size prime instance in Section 8 already supplies a
nonzero all-ones projection and the complete private fibers; its
final public lift also makes the aggregate totally positive.
Its only unproved event is the frequency of a global square.

## 1. Inputs and normalization

Let $F\in\mathbb Z[X,Y]$ be a degree-$d$ binary form,
$d\ge2$, and suppose its primitive part is irreducible over
$\mathbb Q$. Write

$$
 F=eF_{\rm prim},\qquad e>0,\qquad
 f(X)=F_{\rm prim}(X,1),\qquad A=\mathrm{lc}(f)\ne0.
$$

Let $K=\mathbb Q(\alpha)$, where $f(\alpha)=0$.
Supply distinct primitive projective points
$P_i=(a_i,b_i)$ with $b_i\ne0$, for $1\le i\le m$, and put

$$
 D_{ij}=a_i b_j-a_j b_i,\qquad
 D_i=\prod_{j\ne i}D_{ij}.
$$

Assume the actual prescribed targets are

$$
                  F(P_i)=|D_i|c_i,\qquad c_i>0,
$$

No smoothness bound or integer factorization is needed for the
algebraic conclusions or the single-aggregate square test.
Complete factorizations of the $D_{ij}$ and $c_i$ are optional
records. When these are requested in the determinant-target
source, the determinants are factored separately, rather than
factoring their large products afresh. The selected calibration
has $c_i=s_i^2$ with small supplied integers $s_i$.

Define the actual linear atoms and their aggregate by

$$
                 \xi_i=a_i-b_i\alpha,\qquad
                 \gamma=\prod_{i=1}^m\xi_i.
$$

They are nonzero because the targets are nonzero. Compute the
content, primitive form, leading coefficient and discriminant by
exact arithmetic. The bad integer may be taken as

$$
                T=2e\,|A\,\mathrm{disc}(f)|\prod_i c_i.
$$

Only its description, gcds and support as a mathematical set are
used; no factorization of $A$ or the discriminant is presumed.

## 2. Actual good-prime ideal pairing

For a rational prime $p\nmid T$, the
[pinned multilevel source](https://crypto.sjtu.edu.cn/factoring.pdf),
Lemma E.1, page 86, supplies the following local fact. If
$p\mid F_{\rm prim}(P_i)$, then $b_i$ is a unit modulo $p$,
and exactly one prime ideal above $p$ meets $\xi_i$. It is the
degree-one ideal labeled by $a_i/b_i\bmod p$, and its valuation
is $v_p(F_{\rm prim}(P_i))$.
The pinned PDF is the November 26, 2026 version, SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.

The denominator assertion is essential and follows directly:
if $p\mid b_i$, primitivity gives $p\nmid a_i$, whereas
$F_{\rm prim}(P_i)\equiv A a_i^d\ne0\pmod p$.
Thus an edge $p\mid D_{ij}$ forces both incident denominators
to be units, because both corresponding targets are divisible
by $p$. The two incident points then have the same root label.

Fix one such label $s$, and let $I_s$ be its incident points.
Since $p\nmid e c_i$,

$$
 v_{\mathfrak p_s}(\xi_i)
     =v_p(D_i)=\sum_{j\ne i}v_p(D_{ij})
                    \qquad(i\in I_s).
$$

Every nonzero term in this sum has $j\in I_s$. Consequently

$$
 v_{\mathfrak p_s}(\gamma)
       =2\sum_{\substack{i<j\\i,j\in I_s}}v_p(D_{ij})
                         \in2\mathbb Z.
$$

Other primes above $p$ have valuation zero. This proves that
$\gamma$ has even valuations at every prime ideal away from
rational divisors of $T$. No independence, uniform prime
distribution, squarefreeness of the determinants, or uniqueness
of their prime factors is used.

The content is not silently discarded. It is removed in the
definition of $f$, and its prime divisors are included in $T$.
Each divides every raw target, so if complete target factor
records were requested, its factorization can also be recovered
from any one of those records.

For the stronger supplied targets $c_i=s_i^2$, use instead
$T_0=2e|A\,\mathrm{disc}(f)|$. At a prime outside $T_0$,
the local valuation formula has the additional term
$2v_p(s_i)$. Summing a root cluster gives

$$
 v_{\mathfrak p_s}(\gamma)
  =2\sum_{\substack{i<j\\i,j\in I_s}}v_p(D_{ij})
          +2\sum_{i\in I_s}v_p(s_i).
$$

The denominator argument still applies to every incident
point. Thus calibration primes need not be put into the
exceptional support in this square-calibration case.

For a monic form with content one and $c_i=s_i^2$, the
exceptional support can be sharpened mathematically. Put
$I=[\mathcal O_K:\mathbb Z[\alpha]]$. At every odd prime
$p\nmid I$, the same even-valuation conclusion holds, including
when $p$ ramifies. Indeed the natural map
$\mathbb F_p[X]/(f)\to\mathcal O_K/p\mathcal O_K$ is an
isomorphism because $p\nmid I$. Each represented linear root
label therefore gives exactly one prime ideal with residue
degree one, even when that linear factor is repeated.
The norm valuation of each atom equals its valuation at that
one prime, so the preceding cluster sum applies unchanged.
This is the local factor correspondence in
[Dedekind's theorem, Theorem 1 and its proof](https://kconrad.math.uconn.edu/blurbs/gradnumthy/dedekindf.pdf).
Thus in the monic case the possible odd exceptional support
lies over divisors of $I$, rather than every discriminant
prime. This statement does not compute $I$, a maximal order,
or its prime factors; the square test below needs none of them.

## 3. The exact norm and the remaining square class

The literal norm formula is

$$
                   \mathrm{Norm}_{K/\mathbb Q}(\xi_i)
                          =\frac{|D_i|c_i}{eA}.
$$

Every unordered determinant occurs twice in the product.
Because the targets use $|D_i|$, the resulting identity has no
orientation sign:

$$
 \mathrm{Norm}_{K/\mathbb Q}(\gamma)
       =\frac{\displaystyle
                  \prod_{i<j}D_{ij}^{\,2}\prod_i c_i}
              {(eA)^m}.
$$

For even $m$, its rational square class is exactly
$\prod_i c_i$. For odd $m$, the additional signed class
$eA$ remains. These statements do not require factoring $A$.

In particular, for even $m$ and supplied $c_i=s_i^2$, the
following rational square root is explicitly acquired:

$$
 \mathrm{Norm}_{K/\mathbb Q}(\gamma)
   =\left(\frac{\displaystyle
                  \prod_{i<j}|D_{ij}|\prod_i s_i}
                 {(eA)^{m/2}}\right)^2.
$$

Constructing this rational number uses known integer products,
not a factorization of $A$. The square-calibrated target
construction can therefore remove the rational-norm obstruction
while leaving the nonrational field square class to be tested.

The even-valuation conclusion puts $[\gamma]$ in the group
of field square classes with even valuations outside $T$
(or $T_0$ in the square-calibrated case),
as in source Appendix E.2. A remaining class can come from
units, ideal-class two-torsion, or the allowed bad support.
A rational square norm alone does not remove it.

## 4. Exact incidence ranks in the generic edge case

There is a useful precise test of what this pairing can guarantee.
Suppose that for each unordered pair $\{i,j\}$ there is a good
prime occurring to odd valuation in $D_{ij}$ and in no other
determinant or calibration factor. Its ideal-valuation column,
reduced modulo two, is exactly

$$
                              e_i+e_j.
$$

These columns span the even-sum hyperplane in $\mathbb F_2^m$.
The good-valuation parity kernel is therefore exactly the
one-dimensional space generated by the all-ones vector:
all other good columns also have even sum, by Section 2.

Over $\mathbb Q$, the same edge columns have full row rank for
$m\ge3$. Indeed a vector in their left kernel satisfies
$z_i+z_j=0$ for every pair; a triangle forces each of its
coordinates to be zero, and the other edges force all the rest.
The nonzero integer edge multiplicities do not change this
argument. Thus under these explicit hypotheses the linear atoms
have no nonzero exact multiplicative relation at all: their
valuations already exclude one.

This is not a claim that the source typically has exclusive edge
primes. It describes the literal incidence cost in that case.
For general targets compute the actual valuation columns or
their factored-label records. The all-ones good-valuation parity
is always acquired, but its dimension is not increased by the
number of edges or by copies of the same private seed.

## 5. An exact counterexample to automatic square cancellation

Take

$$
                  f(X)=X^3+3X^2-4X+1
$$

and points $(0,1),(1,1)$. Their determinant has absolute value
one, and both target values are one, so $c_1=c_2=1$.
The polynomial is irreducible over $\mathbb Q$: a rational root
would be $1$ or $-1$, but its values there are $1$ and $7$.

It has two real roots in $(0,1)$, since

$$
                 f(0)=f(1)=1,\qquad f(1/2)=-1/8.
$$

For a root $\alpha$, the aggregate is
$\gamma=\alpha(\alpha-1)$. Both factors are global units,
and $\mathrm{Norm}(\gamma)=1$. Nevertheless $\gamma$ is
negative at those two real embeddings, so it is not a square
in $K$.

Thus even an aggregate with square norm and no remaining ideal
valuations need not be a square. A general Bezout, resultant or
trace identity forcing this aggregate to be a square would
contradict this example. The example concerns the algebraic
implication; it asserts no frequency or behavior of a particular
semiprime input. It can also be moved to positive rational
point coordinates by a unimodular change of variables, which
changes this two-atom aggregate by a field square.

Exceptional ideal valuations can also genuinely remain.
Take the monic polynomial

$$
                 f(X)=X^3+54X+243
$$

and the nodes $0,3$. The values are $243=3\cdot9^2$
and $432=3\cdot12^2$, exactly the square-calibrated
determinant targets since $|D_{12}|=3$. The polynomial
is strictly increasing, and its unique real root lies
strictly between $-4$ and $-3$. A rational root would
be an integer, so it is irreducible.

Hensel lifting gives a $3$-adic unit $u\equiv1\pmod3$
with $3u^3+2u+1=0$. Thus $\rho=9u$ is a root of $f$
over $\mathbb Q_3$. The remaining quadratic factor,
after writing $X=3Z$ and dividing by nine, is

$$
                  Z^2+3uZ+3(2+3u^2).
$$

It is Eisenstein at three. At its quadratic prime,
with the integral valuation normalized to have value
group $\mathbb Z$, one has
$v_{\mathfrak p}(3)=2$, $v_{\mathfrak p}(\alpha)=3$,
and $v_{\mathfrak p}(3-\alpha)=2$. Consequently
$v_{\mathfrak p}(\gamma)=5$ is odd, although
$\mathrm{Norm}(\gamma)=243\cdot432=324^2$.
This prime is an index prime: $\alpha/3$ is integral,
satisfying $Z^3+18Z+9=0$, and does not lie in
$\mathbb Z[\alpha]$. This example refutes automatic
evenness at all primes; it makes no assertion about
the square frequency in the selected full-size prime trial.

## 6. A polynomial square decision for this expanded aggregate

Suppose $m,d$ and the field and point encodings have polynomial
size in the original input length. Multiplying the actual
$m$ linear atoms and reducing in $K$ gives $\gamma$ with
polynomial coordinate bit length. This is different from
expanding an old descent row with numerically enormous
signed multiplicities.

Form the explicit rational algebra

$$
                            K[Z]/(Z^2-\gamma).
$$

Its dimension is $2d$. It is a field when $\gamma$ is not
a square, and is $K\times K$ when it is a square. The
deterministic polynomial algorithms in
[Lenstra--Silverberg, Theorems 1.9--1.10](https://arxiv.org/pdf/1509.08843)
acquire the primitive idempotents and component maps from its
structure constants. In the split case either component has
dimension $d$; invert the linear map from $K$ to that
component and pull back the image of $Z$. This gives an
actual $\beta\in K$ with $\beta^2=\gamma$, verified by exact
field arithmetic.

This tests one supplied aggregate, including its nonsquare
outcome, in polynomial expanded-input work. It does not
enumerate a square-class group, find fundamental units or
factor the field discriminant.

## 7. Acquiring legal specialization gates

Let $N\ge3$ be odd. For the determinant-target source retain
$G(X,Y)=QX-rY$, its root $x_N=r/Q\bmod N$, and
$L=\prod_i(b_iX-a_iY)$. Assume $d\ge m+1$.
Let $\ell$ be the auxiliary prime used to impose an
irreducible reduction, and suppose the target construction
has already acquired

$$
       F(r,Q)\equiv0\pmod N,\qquad
       F\bmod\ell=h_d,\qquad F(P_i)=|D_i|c_i.
$$

Require the acquired units $Q,b_i,\ell,G(P_i)$ modulo
$N$, as in the
[determinant-target source](shared-determinant-target-source.md).
The source charges their gcd tests and handles proper-factor
exits. Neither $r$ nor a determinant or target is required
to be a unit for the argument below. In particular it
allows the acquired full-size prime trial with $(r,Q)=(0,1)$.
Optional determinant gcds must be made on the individual
nonzero determinants; a gcd of their large product can
equal $N$ without being a proper factor.

Put $s=d-m-1\ge0$ and acquire the two homogeneous corrections

$$
                    E_X=\ell GLX^s,\qquad E_Y=\ell GLY^s.
$$

Both preserve every target, the reduction modulo $\ell$,
and the root congruence modulo $N$. The leading coefficient
of $E_X$ is the unit $\ell Q\prod_i b_i$. The derivative
of $E_Y(X,1)$ at $x_N$ is the unit $\ell QL(x_N,1)$,
since each factor of $L(x_N,1)$ is $-G(P_i)/Q$.

If $s>0$, test the raw leading coefficient. A proper gcd
factors $N$; if its gcd is $N$, add $E_X$, making it a
unit. Next test the derivative. A proper gcd again factors;
if its gcd is $N$, add $E_Y$. This makes the derivative
a unit without changing the leading coefficient, because
$E_Y$ has $X$-degree less than $d$.

If $s=0$, the corrections coincide. Test $F+t\ell GL$
for $t=0,1,2$. Both the leading and derivative sequences
have unit steps. Without a proper-factor exit, each can
be zero modulo all of $N$ at at most one of these indices:
the nonzero index differences are $1$ and $2$, both units
modulo odd $N$. Some trial therefore has both unit guards.

This is a finite deterministic gate, not a source-success
assumption. It changes the public field law, which is not
asserted to be the original coefficient-window law.
The derivative unit forces the new content to be a unit
modulo $N$, because content divides every derivative value.
After dividing it out, the
primitive leading $A$ and $f'(x_N)$ are units. Thus the
monic integral generator $\theta=A\alpha$, with polynomial
$g(T)=A^{d-1}f(T/A)$, has the legal image
$A x_N$ and
$g'(A x_N)=A^{d-2}f'(x_N)$ is a unit.

There is a simpler monic version of the actual full-size prime
construction. Take $b_i=1$, $G=X$, $d=m+3$, and the
interpolation forms

$$
             B_i=Y^4\prod_{j\ne i}(X-a_jY).
$$

The initial form $F_*=\sum_i(v_i/D_i)B_i$ has $X$-degree
at most $m-1$. Hence the quotient of $h_d-F_*$ by $L$
over the auxiliary finite field is monic cubic. Lifting its
coefficients preserves leading coefficient one; the form
$F_1=F_*+LS_0$ is therefore monic over the integers.
The source root correction $\ell c_0LY^3$ also preserves
monicity. Finally $\ell LXY^2$ has $X$-degree $m+1<d$
and changes the derivative at zero by the unit $\ell L(0)$.
Its addition when the derivative has gcd $N$, or a proper
gcd exit, acquires the derivative guard without changing
monicity. Thus this selected field has $e=A=1$ exactly.
The target values, reduction modulo $\ell$, and root at
zero are all preserved throughout.

The canonical quotient lift alone is unsuitable for the square
event. To see the issue, sort the selected integer nodes as
$0<a_1<\cdots<a_m<N$, and write the polynomial after these
gates as

$$
 f_{\rm can}(X)=L(X)\mathcal Q(X)+F_*(X).
$$

Here $\mathcal Q$ is a monic cubic with nonnegative lower
coefficients: the canonical lift, root correction and possible
derivative correction all have that property. Away from the nodes,

$$
 \frac{F_*(x)}{L(x)}
       =\sum_{i=1}^m\frac{(-1)^i s_i^2}{x-a_i},
$$

because $m$ is even. At $x=a_1+1/2$, this sum has absolute
value at most $2m(\ell-1)^2$, while $\mathcal Q(x)>N^3/8$
for the full-size prime nodes. Thus
$N^3>16m(\ell-1)^2$ forces $f_{\rm can}(x)<0$, although
$f_{\rm can}(a_1)>0$. A real root between these points has
$L(\alpha)<0$. The canonical-lift experiment consequently has
zero global-square probability under this guard; it is not the
selected trial below.

The actual trial applies the following deterministic correction
before forming its final field:

$$
 B_{\rm shift}=m\ell^2,\qquad c_{\rm shift}=\ell N,\qquad
 k_{\rm shift}
   =\left\lfloor\frac{\mathcal Q(N)+B_{\rm shift}}{c_{\rm shift}}\right\rfloor+1,
$$

$$
 F_{\rm new}=F_{\rm can}-c_{\rm shift}k_{\rm shift}\,LY^3.
$$

It preserves every target, monicity, the reduction modulo $\ell$,
and every coefficient modulo $N$, including the derivative guard.
For $0\le x\le N$, the new quotient obeys
$\mathcal Q(x)-c_{\rm shift}k_{\rm shift}<-m\ell^2$.
Every interval on which $L<0$ is $(a_i,a_{i+1})$ for odd $i$.
The two adjacent summands in $F_*/L$ are both negative there.
All other nodes have distance greater than one, so the remaining
summands have sum at most $(m-2)(\ell-1)^2$.
It follows that $F_{\rm new}/L<0$ throughout each such interval,
and hence $F_{\rm new}>0$ there. Outside the node hull $L>0$,
and no node is a root because its target is positive. Therefore
every real root of the final polynomial has $L(\alpha)>0$:
the selected aggregate is totally positive.

The canonical coefficient bounds give
$\mathcal Q(N)<N^3+\ell N^2+3\ell N$.
Thus $k_{\rm shift}$ has $O(n+\log(2m)+\log\ell)$ bits,
and multiplying its displayed scalar by $L$ preserves polynomial
coefficient height and work in $(n,m)$. No factorization is used.
This explicit change of public field law removes the real-sign
obstruction; it does not prove that the remaining square class
is trivial. In the selected instance below, $F,f,K$ and $\alpha$
refer to the corrected form and its field.

If the square test gives $\beta^2=\gamma$, put

$$
       \Gamma=A^{2\lceil m/2\rceil}\gamma,\qquad
       \eta=A^{\lceil m/2\rceil}\beta.
$$

Then $\Gamma$ is integral and $\eta^2=\Gamma$, so
$\eta$ is integral. The monogenic trace-dual identity used
in source Appendix E.3 gives
$g'(\theta)\eta\in\mathbb Z[\theta]$. Compute its
coordinates and specialize that integer polynomial.
Dividing by the two verified units
$g'(A x_N)$ and $A^{\lceil m/2\rceil}$ gives an actual
public square root of $\psi(\gamma)$.
All expanded products, traces, rational linear algebra,
unit tests and modular inverses have polynomial bit cost.

This acquires square decision and readout for each actual
returned field. It gives no probability that the square
test succeeds after the public gate.

## 8. Seed incidence and the exact remaining event

The known modular image is

$$
                    \psi(\gamma)
                      =Q^{-m}\prod_iG(P_i)\pmod N.
$$

For general supplied points it must be related to the original released seed images
by an actual supplied incidence row and public square
correction. For example, even $m$ makes $Q^{-m}$ a
public square, but it does not itself cancel the factored
rational cofactors in $G(P_i)$. Repeated points,
representations or copied roots do not create new private
directions.

If the computed square root pulls back to a nonzero parity
of complete independent saved fibers, the usual conditional
gcd readout succeeds with probability at least $1/2$ for
an odd input with at least two prime divisors. All the
preceding choices and tests use only public data and
fresh public coins, so they preserve those supplied
fibers. Neither a nonzero projection nor the frequency
of a globally square aggregate is inferred from the
even-valuation theorem.

For this general input the operation is: acquire the
determinant-target form and any requested records, perform the public
unit gates, form the field and this explicit paired-valuation
aggregate for the accepted form, decide its square class in polynomial work,
and read a verified root on the square branch. The
source must still pay for a useful square branch with
the correct original seed incidence.

For the selected fully acquired instance, let $N$ be a distinct
odd semiprime, let $m\ge2$ be even, and put $k=m-1$.
The polynomial-cost
[full-size prime source](full-size-prime-seed-source.md)
returns either a factor or distinct unit primes
$v,u_1,\ldots,u_k\in(N/2,N)$, with independent complete
saved fibers $h_i^2=R_i=u_i/v\bmod N$. Use the $m$ points
$(v,1),(u_1,1),\ldots,(u_k,1)$ and the monic degree
$d=m+3$ construction above, including its final negative
constant shift. It requires no determinant
factor records and no repeated-column search.

Its actual aggregate is totally positive and satisfies

$$
                  \psi(\gamma)=v^m\prod_{i=1}^kR_i.
$$

The known correction $v^{m/2}$ therefore pulls any public
root of $\psi(\gamma)$ back to the nonzero all-ones
original seed parity. Its norm is the known integer square
$(\prod_{i<j}|D_{ij}|\prod_i s_i)^2$.
The polynomial square test applies directly to this
expanded integral element. On success, if $\beta^2=\gamma$,
the trace-dual calculation acquires
$S=f'(\alpha)\beta\in\mathbb Z[\alpha]$, and
$S(0)/f'(0)$ is a legal public root of $\psi(\gamma)$.

The complete mean work of a trial, including a negative
square test, is polynomial in $(n,m)$. Conditional on its public success,
comparison with $\prod_i h_i$ factors $N$ with probability
exactly $1/2$. No seed-incidence hypothesis is missing
in this selected instance: the only unproved probability
is that its constructed aggregate is globally square.
If that raw event has probability $\sigma_N$, it gives
factor success at least $\sigma_N/2$, with earlier factor
exits only helping. The determinant and norm identities
do not establish a lower bound on $\sigma_N$.
No smaller complete factoring exponent or general
algorithmic obstruction is claimed.
