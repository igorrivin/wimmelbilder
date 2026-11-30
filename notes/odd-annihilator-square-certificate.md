# A public odd elliptic annihilator supplies a square certificate

The useful endpoint need not include a number field or an integral
cubic. This note acquires a nonsingular elliptic curve and a point
from one saved square image. A verified public odd annihilator of
that point then supplies a public square root of the image in
polynomial work in the input and annihilator bit lengths. Comparing
it with the saved root factors a distinct odd semiprime with
conditional probability exactly $1/2$.

The curve and the reader are acquired below. An odd annihilator
with a useful complete acquisition cost is not acquired here.

## 1. The direct certificate endpoint

Let $N=pq$ for distinct odd primes. Suppose the public images
$R_1,\ldots,R_k$ are units and the saved roots $h_i^2=R_i$ are
independently uniform on their complete four-element fibers,
conditional on the public transcript. A sufficient public certificate
is

$$
 e\in\mathbb Z^k,\qquad e\not\equiv0\pmod2,\qquad
 d\in(\mathbb Z/N\mathbb Z)^\times,\qquad
 d^2=\prod_iR_i^{e_i}\pmod N.
$$

The certificate and its selection must use only public information
and public coins. Verify the equation by binary modular powering,
using acquired inverses for negative exponents. Then
$z=d^{-1}\prod_i h_i^{e_i}$ is uniform on the four roots of one:
at least one odd exponent supplies a uniform local sign independently
at each prime. Thus $\gcd(z-1,N)$ is proper with probability $1/2$.
Only the **bit lengths** of the exponents enter this verification
cost; a polynomial bound on their numerical magnitudes is unnecessary.

The following construction produces the special certificate
$k=1$, $e_1=1$ from an odd point annihilator.

## 2. An acquired curve with the saved image as a coordinate

Trial division by $2$ and $3$ handles those factors. On the remaining
semiprime branch $p,q\ge5$, fix a public unit square $R=h^2$ with
its saved full root fiber. For a uniform public $A\in\mathbb Z/N\mathbb Z$,
set

$$
 B=R^{-1}-R^2-AR,\qquad
 E_A:\ y^2=x^3+Ax^2+Bx,\qquad P=(R,1).
$$

The inverse of $R$ is actually computed. The displayed definition
gives $P\in E_A$ exactly. Test
$\gcd(B(A^2-4B),N)$. A proper gcd is a factor; a full gcd is
rejected; a unit gcd certifies nonsingularity at both primes,
since the discriminant is $16B^2(A^2-4B)$.

For either prime $\ell\mid N$, the equation $B=0$ excludes at
most one $A$, because its coefficient $-R$ is a unit. Also

$$
                  A^2-4B=(A+2R)^2-4R^{-1}
$$

excludes at most two $A$. Uniform $A\bmod N$ has independent
uniform local residues. Consequently the unit gate has probability
at least

$$
           (1-3/p)(1-3/q)\ge\frac4{25}.
$$

This is a constant-mean polynomial-bit curve source for every
fixed unit $R$. The reference source may discard every nonunit
gate and retry; stopping on a proper factor only improves its
terminal work. All tests depend on $R,A$, not on the particular
saved $h$, so the four conditional private roots remain uniform.
The bound concerns nonsingularity, not odd order or smooth order.

## 3. Exact scalar multiplication without a hidden inverse

Here is an explicit computation over $\mathbb Z/N\mathbb Z$.
Maintain either the identity $O$ or an affine point that is finite
at both primes. Identity additions are immediate. To add affine
points $(x_1,y_1),(x_2,y_2)$, first test $\gcd(x_2-x_1,N)$.
A unit permits the ordinary chord slope; a proper gcd returns a
factor. If the difference is zero modulo $N$, test
$\gcd(y_1+y_2,N)$. A proper gcd again returns a factor, and
a full gcd means that the sum is $O$ at both primes. In the
remaining unit case, the curve equations imply

$$
          (y_2-y_1)(y_2+y_1)=0,\qquad y_2=y_1,
$$

so the tangent slope
$(3x_1^2+2Ax_1+B)/(2y_1)$ has an acquired unit denominator.
For either acquired slope $\lambda$, use

$$
 x_3=\lambda^2-A-x_1-x_2,\qquad
 y_3=\lambda(x_1-x_3)-y_1.
$$

These cases implement the group law at both primes or return a
proper factor. They also cover a point of order two: its tangent
branch returns $O$. They never invert a quantity merely because
it is nonzero modulo $N$. Binary addition and doubling therefore
compute any supplied scalar multiple in polynomial bit work.
If the two local computations would require different identity,
inverse, or tangent cases, the intervening gcd test exposes a
proper factor. Thus on the no-factor branch every maintained
state really is either affine at both primes or $O$ at both.

The field group law and the underlying addition formulas are the
standard ones in [Lenstra, *Factoring integers with elliptic curves*,
Section 1.1, p. 652](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1987c/art.pdf).
Translation of $x$ removes the quadratic coefficient when desired;
$3$ is a unit after preprocessing. The gcd case analysis above
specifies the composite-modulus implementation used here, without
requiring an oracle for either local group.

## 4. The odd-annihilator readout

Supply a positive odd integer $m$, acquired publicly. First verify
by Section 3 that

$$
                              [m]P=O.
$$

If a proper gcd occurs, return that factor. If the computed point
is not $O$, reject this candidate $m$. On the verified no-factor
branch the equation holds at **both** primes. Compute

$$
                       T=[(m+1)/2]P=(u,v).
$$

Then $[2]T=P$ at both primes. In particular $T$ is neither the
identity nor a point of order two at either prime. Its affine
coordinate $v$ is therefore a unit; the algorithm still performs
the actual gcd and inverse computation for $2v$.

The doubling formula has the exact polynomial identity

$$
 (3u^2+2Au+B)^2
       -4(u^3+Au^2+Bu)(A+2u)=(u^2-B)^2.
$$

Using $v^2=u^3+Au^2+Bu$, it follows that

$$
            x([2]T)=\left(\frac{u^2-B}{2v}\right)^2.
$$

Hence the acquired public residue

$$
                              d=\frac{u^2-B}{2v}
$$

satisfies $d^2=R\pmod N$. It is automatically a unit because
$R$ is a unit, and its square is checked directly. Conditional
on this full public transcript, the saved $h$ is still uniform
on all four roots of $R$. Thus $\gcd(h-d,N)$ is proper with
probability exactly $1/2$.

An annihilator at only one prime is a different event. The scalar
computation can then expose a proper gcd before this readout;
it does not certify the displayed public square root. The theorem
does not replace a one-prime event by a two-prime one.

The [finite companion](odd-annihilator-certificate-formalization.md)
checks the prescribed-point coefficient identity and derives the
literal doubling-square identity from the curve equation and an
inverse of $2v$. Nonsingularity, the elliptic group, scalar
computation, odd-annihilator implication, inverse acquisition,
private fibers, and all probability and bit-cost statements remain
ordinary proofs.

## 5. Complete work and the remaining arithmetic target

Write $n=\mathrm{bitlength}(N)$ and
$b_m=\mathrm{bitlength}(m)$. Each scalar computation uses
$O(1+b_m)$ group operations and gcd tests on $O(n)$-bit
residues. Even a conservative schoolbook implementation takes
$O((1+b_m)n^3)$ bit work, besides the actual work of acquiring
$m$. Curve construction has constant expected attempts, each
with polynomial bit cost. Every failed candidate annihilator,
coefficient draw, gate, inverse, and final gcd is charged.

An odd $m$ with the required property exists exactly when both
local point orders are odd. This equivalence is not an algorithm
for acquiring $m$, nor a probability estimate for this source.
An explicitly acquired odd smooth-order multiple can be tested
by the procedure above. Neither a useful smoothness rate nor
polynomial expected annihilator acquisition is proved here.

For fresh complete attempts with mean work $\mu_N$, let $\rho_N$
be the actual joint probability of reaching a verified odd
annihilator before any earlier factor exit. If $\rho_N>0$,
the saved-root readout contributes success at least $\rho_N/2$,
so complete expected work is at most $2\mu_N/\rho_N$; earlier
factors can only improve it. No independence between work and
success is assumed. The arithmetic target is to bound this paid
ratio under an acquired annihilator procedure. This note changes
the sufficient certificate, not the current complete factoring
bound.
