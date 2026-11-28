# Shared tails and rational coordinates for the dyadic selector

This note keeps the actual scalar from the
[binary selector chain](binary-digit-selector-descent.md),
$S_\ell(a)=\sum_{k<\ell}f_k(a)$, where
$f_k(a)=2^kQ_k(a)/k!$ and $Q_k(a)=\prod_{i<k}(a+i)$.
We work modulo a distinct odd semiprime $N=pq$, $p<q$.
All identities with factorial denominators below use $\ell<p$;
the rational-coordinate identities have only power-of-two unit
normalizations. The constructions are exact, but they do not yet
improve the polynomial-mean acquisition target of the binary chain.
The [checked finite core](binary-covariance-tail-formalization.md)
proves the multiplied-square prefix identity, actual progression
coefficient reconstruction and paired-prefix telescope. Parent covariance,
the endpoint formula, rational coordinates and acquisition costs below
remain ordinary proofs.

## 1. The covariance retains one shared tail

Fix $b\in\{0,1\}$, $y=(a+b)/2$ and $\ell=2m<p$. Define

$$
U(z)=\sum_{i<m}f_i(y)z^i,\qquad c=f_m(y),\qquad
V_j=\frac{2^jQ_j(y+m)}{(m+1)(m+2)\cdots(m+j)},\quad V_0=1.
$$

Only coefficients $j<m$ of $V(z)=\sum_jV_jz^j$ are needed.
Their denominators contain integers at most $2m-1<p$, so are units.
The actual product split gives $f_{m+j}(y)=cV_j$ without dividing
by $c$. In particular, modulo $z^{2m}$,

$$
F_y(z)=(1-2z)^{-y}=U(z)+cz^mV(z).
$$

Covariance gives $F_a=(1-2z)^bF_y^2$. The term
$c^2z^{2m}V^2$ has no retained coefficient. The polynomial
$(1-2z)^bU^2$ has degree at most $2m-1$, so its entire prefix
sum is its value at $z=1$. Hence the exact parent readout is

$$
\boxed{\quad S_{2m}(a)=(-1)^bS_m(y)^2+2cT_b(y),\quad
T_b(y)=\sum_{k<m}[z^k](1-2z)^bU(z)V(z).\quad}
$$

For the correct bit of a separating parent, the child product
$Q_m(y)$ has the parent's proper gcd with $N$, and thus so does $c$.
On the guaranteed root's chain this divisor is $p$. The wrong bit's
child product is a unit. No derivation may cancel $c$ in the correct
branch. Acquiring it already supplies a factor.

The correction is not an $m$-by-$m$ acquisition. If
$u_i=f_i(y)$, $v_j=V_j$ and $W_r=\sum_{j\le r}v_j$ with $W_r=0$
for $r<0$, then

$$
T_0=\sum_{i<m}u_iW_{m-1-i},\qquad
T_1=T_0-2\sum_{i<m}u_iW_{m-2-i}.
$$

The exact updates

$$
u_{i+1}=\frac{2(y+i)}{i+1}u_i,\qquad
v_{j+1}=\frac{2(y+m+j)}{m+j+1}v_j
$$

start at $u_0=v_0=1$. Acquire the inverses of $1,\ldots,2m-1$
with factorial prefixes, one checked inverse of their total product,
and a backward pass. They then acquire both arrays, the prefix sums
and both corrections in $O(m)$ ring operations plus one extended gcd.
All those integers are units on the promise; a proper gcd in the
denominator guard may return a factor instead. No inverse of $c$ is used.
A conservative implementation with classical arithmetic pays
$O(mn^2)$ bit work and $O(mn)$ bits of stored residues. This is a
paid exact baseline, not polynomial work in $n$ when $m$ is large.

The [initialized shared-tail recurrence](initialized-shared-tail-contraction.md)
now improves this direct baseline to $\widetilde O(\sqrt m)$ ring
operations. It acquires both corrections by a four-coordinate polynomial
matrix product, with the original linked coefficients and denominator
guard retained. The parent's square-root baseline is unchanged.

## 2. One paired-tail combination closes to a boundary

Keep the **same** child offset $y$ and length $m$. Thus $T_0(y)$
and $T_1(y)$ belong to parents $2y$ and $2y-1$, respectively;
they are not the two bit choices of one fixed parent.

Write $h_k=[z^k]UV$. Directly from the prefixes,

$$
T_0+T_1=2h_{m-1},\qquad
T_0-T_1=2\sum_{k<m-1}h_k.
$$

The first combination has a boundary formula:

$$
\binom{2m-1}{m}(T_0+T_1)
   =2\,4^{m-1}f_{m-1}(y+1/2).
$$

To prove it, the coefficient of $z^{2m-1}$ in $F_y^2=F_{2y}$
is $2f_m(y)h_{m-1}$: neither $U^2$ nor the squared tail contributes.
Duplication of the rising product gives the displayed identity.
Cancellation of $f_m(y)$ here is a polynomial identity over the
rationals before specialization, not division by its possibly nonunit
modular value. The remaining factorial denominators are units under
$2m<p$, so the identity specializes modulo $N$.

The binomial normalizer is also a unit on this promise; its value
and the boundary coefficient still require acquisition if used.
The difference retains a lower prefix. Thus this is a partial closure,
not evaluation of each $T_b$.

For clarity, let $R_b=2cT_b$. The same identity also says

$$
R_0+R_1=2f_{2m-1}(2y).
$$

On the correct child of a separating parent, this progression starts
at $2y=a+b$ and has length $2m-1$. It is contained in the original
parent for both bits, and the selected zero now has the even index
$i_*-b\le2m-2$. No factor vanishes in the other prime component.
The sum therefore has the parent's proper gcd, namely $p$ on the
guaranteed good chain. This does not
supply a new fast factor readout: it is precisely a shortened parent
progression boundary, whose acquisition must still be paid.

## 3. Exact rational coordinates preserve the requested coefficient

The initial offset has a fixed-degree rational diagonal. With
$\mathrm{Diag}\,R(t)=\sum_{j\ge0}[z^jx^j]R(z,x)t^j$,

$$
\frac{(1-2t)^{-1/2}}{1-t}
 =\mathrm{Diag}\frac{1}{(1-zx)(1-z(1+x)^2/2)}.
$$

Expanding the two geometric series gives
$\sum_{k\le j}\binom{2k}{k}/2^k$ at diagonal index $j$.
Taking the $z$ coefficient first yields the more direct formula

$$
S_\ell(1/2)
 =2^{1-\ell}[x^{\ell-1}]\frac{(1+x)^{2\ell}}{1+x^2}.
$$

This is a genuine rational-diagonal representation of the retained
scalar. It is not a few evaluations of the numerator. In the parity
class $k\equiv\ell-1\pmod2$, the mirror terms $k$ and $2\ell-k$
have opposite phases at $x=i$. The full root-of-unity sum cancels
them instead of returning the retained half.

All reached offsets admit an exact rational parametrization. For
$D$ a power of two and odd $1\le c<D$, put

$$
A_D(x)=\frac{(1+x)^D-(1-x)^D}{2Dx},\qquad
B_D(x)=\frac{(1+x)^D+(1-x)^D}{2}.
$$

Both constant terms are one. Set

$$
z=\frac{DxA_D(x)}{(1+x)^D}
  =\frac{1-((1-x)/(1+x))^D}{2}.
$$

The leading coefficient of this substitution is the unit $D$, and
its derivative is exactly

$$
\frac{dz}{dx}=\frac{D(1-x)^{D-1}}{(1+x)^{D+1}}.
$$

Changing variables in the coefficient residue of
$G_{c/D}(z)=(1-2z)^{-c/D}/(1-z)$ now gives

$$
\boxed{\quad
S_\ell(c/D)=D^{1-\ell}[x^{\ell-1}]
\frac{(1+x)^{D\ell+c-1}(1-x)^{D-c-1}}
     {B_D(x)A_D(x)^\ell}.
\quad}
$$

This selects the initialized branch: $(1-2z)^{1/D}=(1-x)/(1+x)$
has constant term one. Equivalently that branch is the unique
constant-one $D$th root over $R[[z]]$, since $D$ is a unit.
The substitution and every displayed denominator series are
invertible at zero; no factor-valued normalization is cancelled.
For $D=2,c=1$ the formula reduces to the preceding initial case.

The polynomials have degrees $D-2$ and $D$, with the public doubling
identities

$$
A_{2D}=A_DB_D,\qquad B_{2D}=B_D^2+(DxA_D)^2.
$$

They therefore have short shared descriptions. Their expanded
powers in the residue formula have degrees of order $D\ell$.
Alternatively, binary powering and formal inversion truncated at
$x^\ell$ acquire the exact scalar in
$\widetilde O(\ell\log(D\ell+2))$ ring operations and
$\widetilde O(\ell n)$ bits of residue storage in the reached
$D\ell\le B<N$ regime. The constant-size matrix block method already
gives the better square-root-in-$\ell$ baseline. Neither the short
descriptions nor the fixed initial diagonal prove polynomial work
in the input bit length.

## 4. What the shared formulas do and do not acquire

The shared-tail formula isolates the correction and gives it an
exact linear-cost evaluation. One paired combination reduces to a
boundary; the other is still a prefix. Rationalization replaces each
algebraic generating function by an explicit rational coefficient
problem, with the retained index and all normalization units tracked.
It does not discard the mixed term $2cT_b$: an invertible change of
formal variable preserves the equality containing that term.

No identity above yet eliminates the individual correction with
polynomial bit work, or acquires the selector more cheaply than the
existing classical block baseline. The original target remains a
public sign-or-factor acquisition on the actual dyadic chains, with
a proved total mean cost. These representations give concrete inputs
for that next arithmetic step; they are not additional assumptions
under which the factoring goal is declared complete.
