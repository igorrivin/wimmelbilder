# Acquiring native-character entries of the actual arithmetic gates

All four gate types in the source admit polynomial-cost native-character
entry constructors, with any requested absolute precision. The entire
`MID` plus `IB` block has the stronger exact output of one acquired
integer amplitude times one acquired root-of-unity phase. This does not
require factoring the transform modulus. It replaces exponential sums
over actual gate settings and acquires that whole middle block, but it
does not acquire the general contraction after the bounded input digits
are joined. One geometric-frequency family of that full bounded join
is also acquired below.

The source is `IsaacRudich/SubexponentialDeterministicFactoring` at
`c91cc3f4947caca8977e81a5d14244f73b5ae2b1`. The relevant primary definitions
are [`faOut`, `hatOut`, `midOut`, `ibOut`, and `sum_root`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Transform.lean)
and [`midV`, `mS`, `mV`, and `mW`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/MulNet.lean).
The actual finite character-sum and coset-cancellation identities used
in Section 2 are checked in
[BilinearCharacterSum.lean](../formalization/Wimmelbilder/BilinearCharacterSum.lean),
with the explicit faithfulness hypothesis described in its
[scope note](bilinear-character-sum-formalization.md).
The gcd arithmetic, source transforms, joined gates, acquisition and
statistical arguments below are ordinary proofs. No numerical execution
is reported.

## 1. The actual transform matrices

Use the source parameters

$$
 A=2^{s+1},\qquad L=2^{2s+1},\qquad m=4L,
 \qquad M=2^m+1,\qquad R=\mathbb Z/M\mathbb Z.
$$

Thus $A^2=2L$. Write $\omega=16\in R$, $\omega'=\omega^{-1}$,
and $\zeta=\omega^A$. The source proves
$\omega^{A^2/2}=-1$ and $\omega^{A^2}=1$.
In particular $\zeta^{A/2}=-1$.
The source's principal-root sum, applied at length $A$, gives

$$
 \sum_{j<A}\zeta^{(r-r')j}=A[r=r'].
$$

Here and below negative powers mean powers of the known unit inverse.
Since $M$ is odd, $A$ is a unit in $R$. Consequently the matrix

$$
 H_{jr}=\zeta^{jr}
$$

is invertible, with
$H^{-1}_{rj}=A^{-1}\zeta^{-rj}$. These facts do not require $M$ to
be prime.

Fix the gate label $k<A$. Define

$$
 J_{ji}=\omega'^{kj}\zeta^{-ij}.
$$

This is an invertible diagonal matrix times the inverse-root transform.
Direct substitution into the source's `midOut` gives, for its actual
two incoming vectors $a,b\in R^A$,

$$
 \mathrm{midV}_k(a,b)=J\bigl((Ha)\mathbin{\odot}(Hb)\bigr).
$$

The symbol $\odot$ denotes coordinatewise multiplication. The source
`MID` weight is identically one and its setting space is exactly
$R^A\times R^A$; there is no extra restriction being dropped here.

## 2. One entry becomes independent two-variable sums

Let $\chi(t)=\exp(2\pi i t/M)$. For canonical frequency vectors
$\alpha,\beta,\gamma\in R^A$, define the unnormalized entry of the
actual gate graph tensor by

$$
 \mathcal F_k(\alpha,\beta,\gamma)
 =\sum_{a,b\in R^A}
   \chi\bigl(\alpha^Ta+\beta^Tb+
                 \gamma^T\mathrm{midV}_k(a,b)\bigr).
$$

Opposite edge orientations are represented by negating the corresponding
frequency. No probability normalization is implicit in this definition.
Make the bijective substitutions $u=Ha$, $v=Hb$, and acquire

$$
 \mu=(H^{-1})^T\alpha,\qquad
 \nu=(H^{-1})^T\beta,\qquad c=J^T\gamma.
$$

Then

$$
 \mathcal F_k(\alpha,\beta,\gamma)
 =\prod_{i<A} S(c_i,\mu_i,\nu_i),\qquad
 S(c,a,b)=\sum_{x,y\in R}\chi(cxy+ax+by).
$$

There is no determinant Jacobian: the changes are bijections of finite
sets and the sums are unnormalized.

For canonical integer representatives, put $g=\gcd(c,M)$. Summing first
over $x$ gives

$$
 S(c,a,b)=M\sum_{y:\,cy=-a\ (\mathrm{mod}\ M)}\chi(by).
$$

If $g\nmid a$ there are no solutions. Otherwise choose the least
$y_0\in\{0,\ldots,M/g-1\}$ satisfying

$$
 (c/g)y_0=-a/g\pmod {M/g}.
$$

All solutions are $y_0+(M/g)t$, $0\le t<g$. Their character sum is
zero unless $g\mid b$. Thus the exact formula is

$$
 S(c,a,b)=
 \begin{cases}
 0,&g\nmid a\ \text{or}\ g\nmid b,\\
 Mg\,\chi(by_0),&g\mid a\ \text{and}\ g\mid b.
 \end{cases}
$$

The case $c=0$ is included by $g=M$: only $a=b=0$ survives,
and the value is $M^2$. In this case set $y_0=0$ directly, without
requesting an inverse modulo one. Otherwise $c/g$ is a unit modulo
$M/g$, and extended gcd acquires the required inverse.

## 3. Exact output and the paid constructor

Compute the three transformed frequency vectors. For each coordinate
compute $g_i=\gcd(c_i,M)$ and perform the two divisibility tests. If
one test fails, return zero. Otherwise acquire $y_i$ as above and return

$$
 \mathcal A=M^A\prod_{i<A}g_i,\qquad
 e=\sum_{i<A}\nu_i y_i\pmod M,
 \qquad \mathcal F_k=\mathcal A\chi(e).
$$

This is an exact symbolic value with a fixed interpretation, not a
floating-point approximation and not a dense cyclotomic coefficient
array. Its amplitude satisfies $1\le\mathcal A\le M^{2A}$; its output uses
$O(A(m+1))$ bits. If only the squared magnitude is requested, the
answer is the explicitly acquired integer $\mathcal A^2$ or zero.

The transforms can be computed by their $O(A^2)$ modular sums. Powers
of the fixed transform roots can be generated successively; Horner
evaluation avoids storing an $A\times A$ table. There are $O(A)$ gcds
and inverses on $O(m+1)$-bit integers. Multiplying the $A$ amplitude
factors and summing the phases also has polynomial bit cost.
A conservative schoolbook bound for one requested entry, including
input reading and the full output, is

$$
 O\bigl((A+1)^2(m+1)^3\bigr)
 \quad\text{bit operations},\qquad
 O\bigl((A+1)(m+1)\bigr)\quad\text{stored bits}.
$$

At the source choice $s=\mathrm{sOf}(n)$, its bounds give
$L^2=O(n+1)$, so this displayed work is $O((n+1)^2)$.
This is a bound per requested entry, not per table: there are
$M^{3A}$ possible frequency triples. Nor does the compact form imply
that arbitrary sums of entries have a compact acquired form.

For comparison, the actual `IB` gate is linear. If $B$ is its known
linear matrix, its corresponding character entry is exactly

$$
 \sum_{z\in R^A}\chi(\alpha^Tz+\gamma^TBz)
   =M^A[\alpha+B^T\gamma=0].
$$

The input `FA` messages are also linear, but their digits range over
bounded intervals and prescribed prefix bits rather than all of $R$.
Their transform must retain those restrictions. They cannot be replaced
by unrestricted linear-fiber indicators.

## 4. Bounded input digits and the actual carry gate

Put $B=2^L$, so $M=B^4+1$, and put $H=2^{\mathrm{fw}}=2B^4$.
Residue-message edges use characters modulo $M$. Carry-chain messages
must instead use characters modulo $H$: their canonical range is not
bounded by $M$. Use the common root $\chi_Q$, where $Q=MH$, when
combining the two kinds of phase. A frequency $\alpha_M$ modulo $M$
becomes $H\alpha_M$ modulo $Q$, and a frequency $\beta_H$ modulo
$H$ becomes $M\beta_H$ modulo $Q$.

Write

$$
 G_t(\eta)=\sum_{j<t}\chi_Q(\eta j).
$$

The input `FA` gate has $h=A/2$ digits. Its output messages are
linear in those digits. After taking the prescribed linear combination
of output frequencies, its exponent has the form $\sum_{i<h}\eta_i u_i$.
The source prefix test restricts each digit to a dyadic interval
$v_i\le u_i<v_i+2^{r_i}$ with $0\le r_i\le L$.
The global bound on the prefix word at gate zero is checked separately;
if it fails, return zero. Each `FA` entry is otherwise exactly

$$
 \prod_{i<h}\chi_Q(\eta_i v_i)G_{2^{r_i}}(\eta_i).
$$

For the unconditioned second factor, all intervals are $[0,B)$.
The coefficients $\eta_i$, intervals and phases are acquired by
polynomially many modular operations and public bit tests. In particular,
the bounded digit set is retained rather than replaced by all residues.

For a carry gate, let its coefficient be $c\in[0,B^4]$, its incoming
carry be $\kappa\in[0,2B^4)$, its prescribed digit be $d\in[0,B)$,
and its outgoing carry be $\kappa'$. The source's local condition is

$$
 c+\kappa=d+B\kappa'.
$$

Let $\alpha=H\alpha_M$, $\beta=M\beta_H$, and
$\gamma=M\gamma_H$ be the coefficient, incoming-carry and
outgoing-carry frequencies in $\mathbb Z/Q\mathbb Z$. Set $U=B^3$.
The entry of an interior carry gate is exactly

$$
\begin{aligned}
 &G_U(\alpha B+\gamma)G_{2U}(\beta B+\gamma)\,
 \bigl(\chi_Q(\beta d)G_{d+1}(\alpha-\beta)\\
 &\hspace{35mm}
 +\chi_Q(\beta(d+B)+\gamma+(\alpha-\beta)(d+1))
       G_{B-d-1}(\alpha-\beta)\bigr)\\
 &\quad+
 \chi_Q(\alpha B^4+\beta d+\gamma U)
       G_{2U}(\beta B+\gamma).
\end{aligned}
$$

To prove this, first write $c=Bu+r$ with $u<U$, $0\le r<B$,
and $\kappa=Bv+s$ with $v<2U$, $0\le s<B$.
The two possibilities are $r+s=d$ and $r+s=d+B$; their outgoing
carries are $u+v$ and $u+v+1$. The two residue sums give the
parenthesized expression. The remaining allowed coefficient $c=B^4$
forces $s=d$ and contributes the final line. Thus the endpoint of the
residue interval is included exactly once.

The first carry gate additionally has $\kappa=0$ and its entry is

$$
 \chi_Q(\alpha d)G_{U+[d=0]}(\alpha B+\gamma).
$$

The last carry gate has $\kappa'=0$ and its entry is

$$
 \chi_Q(\beta d)G_{d+1}(\alpha-\beta).
$$

The source has $A^2\ge4$ carry gates, so these endpoint cases concern
distinct gates. Frequencies on absent endpoint edges are simply omitted.

These formulas are exact compact expressions. For $\eta=0$ in
$\mathbb Z/Q\mathbb Z$, $G_t(\eta)=t$. Otherwise

$$
 G_t(\eta)=\frac{1-\chi_Q(t\eta)}{1-\chi_Q(\eta)},
 \qquad |1-\chi_Q(\eta)|\ge 4/Q.
$$

The zero-frequency test is discrete and exact. Hence these expressions
can also be evaluated to absolute error $2^{-b}$ in time polynomial in
their input bit lengths and $b$: the nonzero denominator loses only
$O(\log Q)$ precision bits. Roots of unity to a requested precision can
be computed by ordinary rational series for $\pi$, sine and cosine;
their arguments lie in a fixed bounded interval after modular reduction.
For example, the arctangent series in Machin's identity and the Taylor
series for sine and cosine require only polynomially many rational bit
operations. No exponential cyclotomic coefficient array is used.

## 5. An entire joined middle block is acquired

The `IB` indicators allow an exact first join, not merely a list of
individually acquired entries. If one such gate has linear output map
$B_0$, its native transform on the internal-edge frequency $-\nu$
and output frequency $\gamma$ is

$$
 M^A[-\nu+B_0^T\gamma=0].
$$

The $A$ internal edge-Fourier normalizers contribute $M^{-A}$.
Summing over $\nu$ therefore substitutes
$\nu=B_0^T\gamma$ into the adjacent `MID` entries with no remaining
normalizing factor. Do this for every `IB` gate. The complete `MID`
plus `IB` boundary entry is now a product of $A$ instances of the
constructor in Sections 2–3, with polynomially acquired frequency
substitutions. It is still zero or a single integer amplitude times one
phase. Its amplitude has $O(A^2(m+1))=O(n+1)$ bits, and its
acquisition is polynomial in the source input length. This calculation
does not enumerate its full boundary table.

The join has an exact statistical benefit as well. In the independent
edge sampler, let $\eta$ denote the $A^2$ frequencies on the
`MID`–`IB` edges and let $r$ denote all remaining frequencies.
Conditioned on $r$, the vector $\eta$ is uniform in $R^{A^2}$,
and all `IB` constraints together specify one value $f(r)$. If
$Y_{\rm IB}(r)$ is the sampler after the substitutions, then

$$
 Y(\eta,r)=M^{A^2}[\eta=f(r)]Y_{\rm IB}(r).
$$

Consequently

$$
 \mathbb E_\eta Y=Y_{\rm IB},\qquad
 \mathbb E_\eta|Y|^2=M^{A^2}|Y_{\rm IB}|^2.
$$

Thus eliminating the `IB` frequencies removes an exact exponential
second-moment factor; it does more than shorten a description. Its
remaining variance is evaluated in Section 6.

Joining the input gates next has a different result. The source's
transform and inverse-transform identity gives the actual convolution
of the bounded digits $P_i,Q_j$, $0\le i,j<L$. At output frequencies
$\gamma_0,\ldots,\gamma_{2L-1}$, the remaining entry is

$$
 \sum_{P_i\in I_i,\ 0\le Q_j<B}
 \chi_M\left(\sum_{i,j<L}\gamma_{i+j}P_iQ_j\right).
$$

Here the $I_i$ are exactly the input prefix intervals. The matrix
$(\gamma_{i+j})_{i,j<L}$ is a convolution Hankel matrix. One can sum
over each $Q_j$ first to write a product of geometric sums, but the
remaining sum over the bounded $P_i$ is not acquired by that rewriting.
The complete-ring orthogonality used for `MID` does not apply to
$[0,B)$, since $B<M$. This is the concrete next joined operation left
by the compiler, rather than an assumed cheap projection.

One whole bounded-input family is nevertheless acquired. For $s\ge1$,
$L$ is divisible by eight. Put $T=B^L$; since $B^4=-1\pmod M$,
we have $T=qM+1$ for an explicitly computed integer $q$. Choose
the geometric output frequencies $\gamma_j=tB^j\pmod M$.
The phase is then $tPQ$, where $P,Q$ are the encoded input integers.
For a valid prefix $0\le k\le L^2$ and $x<2^{L^2-k}$,
the permitted first inputs form the exact interval
$I=[x2^k,(x+1)2^k)$, and $0\le Q<T$. Complete periods in $Q$ give

$$
 \sum_{Q<T}\chi_M(tPQ)=1+qM[M\mid tP].
$$

Set $D=M/\gcd(t,M)$. The entire input-plus-middle entry is therefore

$$
 |I|+(T-1)\#\{P\in I:D\mid P\}.
$$

For $I=[a,b)$, the last count is
$\lfloor(b-1)/D\rfloor-\lfloor(a-1)/D\rfloor$, with ordinary
integer floors also when $a=0$. The case $t=0$ gives $D=1$ and
returns $T|I|$, as required. Every integer used has polynomial bit
length, and two floor divisions acquire the count. The fixed small
case $s=0$ can be evaluated directly.

This is an acquired complete bounded join on the stated frequency
family. Averaging these frequencies against $\chi_M(-tN)$ imposes
only $PQ=N\pmod M$. It does not retain all coefficient and carry
equalities. The general Hankel family, or a proved way to restrict
the full contraction to useful acquired families, remains the target.

## 6. Paid independent sampling and its actual-source variance

All gate formulas also make the most direct edge-character sampler
computable to controlled precision. The source has $5A^2-1$ active
edges: $2A^2$ from `FA` to `MID`, $A^2$ from `MID` to `IB`,
$A^2$ from `IB` to `CARRY`, and $A^2-1$ carry-chain edges.
Choose an independent uniform native frequency on each edge. Exact
uniform sampling modulo $M$ by rejection needs fewer than two
$(m+1)$-bit draws in expectation; the power-of-two carry modulus uses
one fixed-length draw. The expected random-bit and sampling cost is
polynomial. The frequency evaluations below have a deterministic
polynomial bound once these frequencies are supplied.

The exact product of the gate entries has magnitude at most the number
of locally allowed settings, itself bounded by

$$
 2^{2L^2}M^{3A^2}(MH)^{A^2}=2^{O(n+1)}.
$$

There are polynomially many gates and operations in the displayed entry
formulas. Evaluating their factors to $O(n+b)$ fractional bits, including
the $O(\log Q)$ division allowance, therefore acquires the complete
sample to absolute error $2^{-b}$ in polynomial $(n,b)$ bit work.
The exact sample is complex valued and unbiased; its computed
approximation has the stated deterministic absolute error. It is not
an exactly acquired integer-valued sample.
For complex samples, variance below means
$\mathbb E|Y-\mathbb EY|^2$.

There is, however, an actual-source obstruction to a polynomial-variance
bound for this independent sampling. Replace each message equality
by the sampled character of its message difference, using the two groups
specified above so that the equalities are tested without aliasing.

For each product of locally allowed gate settings, let $d$ be its full
vector of edge-message differences. Write $a_d$ for the number of those
settings with difference vector $d$. The complete character sample is

$$
 Y_\xi=\sum_d a_d\chi_\xi(d),\qquad
 \mathbb E Y_\xi=a_0=C,
 \qquad
 \mathbb E|Y_\xi|^2=\sum_d a_d^2.
$$

Here $C$ is the raw source count of all divisors in the prefix, before
subtracting the public contributions of $1$ and $N$. The pointwise
rarity identity and the second-moment identities concern these raw
samples. Centered variance is unchanged by that deterministic subtraction.

All $a_d$ are nonnegative integers. Therefore

$$
 \mathbb E|Y_\xi-C|^2
 \ge \sum_d a_d-C^2.
$$

Every valid prefix $k\le L^2$, $x<2^{L^2-k}$ admits locally allowed
settings, whether or not it contains a factor. Choose the input digits
of $P=x2^k$ and $Q=0$. At carry gate $j$, choose incoming carry zero
and coefficient $\mathrm{dgt}_L(N,j)\in[0,B)$; its outgoing carry is
zero and its local weight is one, including the endpoints. These choices
need not agree across the still-relaxed edges. The source has $A$ unrestricted `MID`
gates, each with $M^{2A}$ settings, and $A$ unrestricted `IB` gates,
each with $M^A$ settings. Consequently this particular estimator obeys

$$
 \mathbb E|Y_\xi-C|^2\ge M^{3A^2}-C^2.
$$

Since $mA^2=8L^2$, this is exponential in the input length on every
valid semiprime-prefix query, including a count of zero. Subtracting the public contributions
of the trivial divisors changes no variance. This is a statement about
the source's actual gates and this independent edge-frequency estimator,
not the earlier unrestricted-grid example.

The acquired `IB` elimination removes the precise factor just identified:

$$
 \mathbb E|Y|^2=M^{A^2}\mathbb E|Y_{\rm IB}|^2,\qquad
 \mathrm{Var}(Y)=M^{A^2}\mathrm{Var}(Y_{\rm IB})
                  +(M^{A^2}-1)|C|^2.
$$

The same actual-source lower bound therefore still gives
$\mathbb E|Y_{\rm IB}|^2\ge M^{2A^2}$ and
$\mathrm{Var}(Y_{\rm IB})\ge M^{2A^2}-C^2$ on every valid prefix
boundary. The improvement is real, but it does not yet produce a
polynomial-variance estimator. In particular, for distinct semiprimes
$C\le4$, so the variance of the proper-factor estimator after `IB`
elimination is at least $M^{2A^2}-16$. One must not replace the raw
$C^2$ in the exact rarity identity by the squared proper-factor count.

Taking only the real part does not remove this obstruction. Positivity
of the syndrome counts gives

$$
 \mathbb E Y^2=\sum_d a_d a_{-d}\ge C^2,\qquad
 \mathrm{Var}(\mathrm{Re}\,Y)
 =\tfrac12\bigl(\mathbb E|Y|^2+\mathbb E Y^2\bigr)-C^2
 \ge\tfrac12\mathrm{Var}(Y).
$$

After `IB` elimination, the Fourier coefficients count settings that
satisfy those restored internal equalities, so they are still nonnegative.
The same argument applies to $Y_{\rm IB}$, and the variance of its
real proper-count estimator is at least $(M^{2A^2}-16)/2$.
These are variance lower bounds, not a lower bound for every possible
statistic of these samples.

It does not apply after arbitrary analytic eliminations, importance
sampling, or to the translated-crossing sampler. In particular, for
native residues there is also the exact chirped crossing

$$
 R_h(x,y,u,v)=[x+y=u+v]\,
        \chi\bigl(xy-vu+(x-v)h\bigr),
 \qquad \mathbb E_hR_h=[x=v][y=u].
$$

It factors through one $M$-valued label using
$[x+y+h=k]\chi(x(y+h))$ and
$[u+h+v=k]\chi(-v(u+h))$.
Those nonconstant base phases permit cancellations inside a syndrome
class, so the preceding nonnegative-count lower bound does not transfer.
But exact sums of the resulting phases, and their actual global energy,
still require a paid construction. The polynomial MID-entry constructor
above supplies a concrete local operation for that investigation, not
a complete low-variance contraction.

## 7. Correlated modulus families and their exact scope

The actual labelled-period and weighted affine summations used here
are checked in
[CompletePeriodCharacterJoin.lean](../formalization/Wimmelbilder/CompletePeriodCharacterJoin.lean).
Its [scope note](complete-period-character-join-formalization.md)
leaves the integer-interval bridge, CRT, congruence acquisition and
cost analysis below as ordinary proofs.

The geometric-frequency entry remains acquired when several moduli
share the same input variables. Let $T\ge2$, let
$I=[a,b)\subseteq[0,T)$, and let the supplied positive moduli
$M_1,\ldots,M_r$ divide $T-1$. Set

$$
 M=\mathrm{lcm}(M_1,\ldots,M_r),\qquad
 t=\sum_{j=1}^r t_j(M/M_j)\pmod M.
$$

The product of their characters is exactly

$$
 \prod_{j=1}^r\chi_{M_j}(t_jPQ)=\chi_M(tPQ).
$$

Consequently the joint entry, with the **same** $P,Q$ in every factor,
is

$$
 \sum_{P\in I,\ Q<T}\prod_j\chi_{M_j}(t_jPQ)
 =|I|+(T-1)\#\{P\in I:D\mid P\},
 \qquad D=M/\gcd(t,M).
$$

This is a correlated acquisition, not a product of separately summed
entries. Its proof is the complete-period calculation of Section 5,
since $M\mid T-1$. Lcm, phase conversion, gcd and the two interval
floors have polynomial bit cost in the supplied list and $\log T$.
In the pairwise-coprime case $M=\prod_jM_j\le T-1$; without
coprimality it is the lcm, not the product, that measures the combined
congruence information. The case $M=1$ is trivial and returns $T|I|$.

Public affine offsets also preserve this acquired form. Products of
characters of separately affine-transformed factors reduce to
$\chi_M(\alpha PQ+\beta P+\gamma Q+\delta)$, for four acquired
coefficients modulo $M$. Summing $Q<T$ gives

$$
 \sum_{P\in I,Q<T}\chi_M(\alpha PQ+\beta P+\gamma Q+\delta)
 =\chi_M(\delta)\left(
   \sum_{P\in I}\chi_M(\beta P)
   +(T-1)\sum_{\substack{P\in I\\\alpha P=-\gamma\ (\mathrm{mod}\ M)}}
                  \chi_M(\beta P)\right).
$$

Both sums on the right are acquired geometric sums. For the second,
put $g=\gcd(\alpha,M)$. It is zero if $g\nmid\gamma$;
otherwise extended gcd gives one residue $P_0$ modulo $M/g$,
and intersecting $P_0+(M/g)\mathbb Z$ with $I$ gives the exact
progression endpoints by integer floors. If $\alpha=0$, test
$\gamma=0$ separately, without an inverse modulo one. A shift of
the length-$T$ interval for $Q$ only changes the linear and constant
coefficients. Thus these offsets need no independent-copy assumption
and have polynomial acquisition to any specified absolute precision.

There is a precise limitation of the resulting unweighted congruence
readout. Suppose $M>1$ and write $T=qM+1$. Averaging the joint
characters against the target phases enforces $PQ=N\pmod M$.
For each fixed $P$, one complete $Q$ period has
$g_P=\gcd(P,M)$ solutions if $g_P\mid N$, and none otherwise;
the final $Q=qM$ contributes $[M\mid N]$. Hence the exact joint
congruence count is

$$
 q\sum_{P\in I}g_P[g_P\mid N]+|I|[M\mid N].
$$

In particular, if $\gcd(N,M)=1$, it equals

$$
 q\#\{P\in I:\gcd(P,M)=1\},
$$

independently of which unit $N\pmod M$ is the target. This conclusion
holds for every prefix interval $I$. It is an exact limitation of this
unweighted complete-period readout, not an assertion that counting the
coprime elements of an arbitrary interval has already been acquired.
Nonunit targets are outside this conclusion; a proper gcd of $N$ and
$M$ would already give a factor directly. Regrouping the digits while keeping the
same input range and the condition $M_j\mid T-1$ does not change
the lcm argument.

There is also an exact way to leave the complete-period class, which
pinpoints a different joint operation. Let $T>2$ be even and use

$$
 M_-=T-1,\qquad M_+=T+1.
$$

Each separate integer-product entry is still acquired. The minus
modulus uses one complete period plus one point. For the plus modulus,
one complete period minus its last point gives

$$
 \sum_{P\in I,Q<T}\chi_{M_+}(tPQ)
 =M_+\#\{P\in I:M_+/\gcd(t,M_+)\mid P\}
       -\sum_{P\in I}\chi_{M_+}(-tP).
$$

These are scalar integer-product probes; no unchanged gate compiler at
a different auxiliary modulus is being assumed. Since the two moduli
are coprime, their simultaneous congruences are equivalent to one
congruence modulo $M_0=T^2-1$. For $0\le P,Q<T$ and
$0\le N<T^2-1$,

$$
 PQ=N\pmod {M_-},\quad PQ=N\pmod {M_+}
 \quad\Longleftrightarrow\quad PQ=N,
$$

because $PQ\le(T-1)^2<T^2-1$. This pair really can retain the
full integer-product constraint. However, its correlated entry is

$$
 \sum_{P\in I,Q<T}\chi_{T^2-1}(\tau PQ),\qquad
 \tau=(T+1)t_-+(T-1)t_+\pmod {T^2-1}.
$$

Here the $Q$ interval contains no complete period, and its complement
in a period has length $T^2-T-1$. Neither individual period formula
evaluates this joint entry. Even a per-entry algorithm for this bounded
bilinear sum would still leave the final target-weighted frequency
contraction to acquire; summing all $(T-1)(T+1)$ frequency pairs is
not polynomial in $\log T$. The
[bounded-entry construction](bounded-bilinear-character-acquisition.md)
now supplies that polynomial per-entry approximation, including all
sharp input bounds and numerical precision. The final target-weighted
frequency contraction is the remaining cost in this representation.
