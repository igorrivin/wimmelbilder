# Square admission in the canonical universal cubic source

The [universal one-unit source](principal-anchor-unit-compiler.md#an-actual-universal-cubic-source-for-one-saved-square)
does not acquire a global square at an inverse-polynomial rate merely
because its field has unit rank one. For its actual canonical coefficient
choices, at most $1008\sqrt N$ input residues give a global square.
This note audits that source and a specified repetition procedure;
it is not a lower bound for general factoring algorithms.

## 1. The fixed source and its square event

Let $N=pq$, with distinct odd primes $p,q$, so $N\ge15$. For each
unit $R$ modulo $N$, the source chooses the positive odd representative

$$
 B\equiv-R^2-R^{-1}\pmod N,\qquad 1\le B\lt2N,
$$

and then sets

$$
 A=2B^2+2[R-B^2]_N,\qquad f_R(X)=X^3-AX^2-BX-1.
$$

Here $[z]_N$ is the least nonnegative representative. In particular
$A\equiv2R\pmod N$, $A$ is even, and

$$
              2B^2\le A\lt8N^2+2N\lt10N^2.
$$

The source proof gives an irreducible one-real cubic
$K_R=\mathbb Q(\theta)$, with $f_R(\theta)=0$, and the norm-one
global unit $\theta$. It also gives
$f_R(R)=0$ and $f_R'(R)=R^{-1}\pmod N$.
Define the actual admission fraction

$$
 \sigma=\frac{|\{R\in QR_N:\theta\in K_R^{\times2}\}|}{|QR_N|},
$$

where $QR_N$ denotes the unit squares modulo $N$. Every field and
generator in this definition is the one constructed from that same $R$.

## 2. A global square forces two bounded integers

Suppose $\theta=\beta^2$ with $\beta\in K_R$. Integrality of
$\theta$ makes $\beta$ integral, and its norm is $1$ or $-1$.
Choose its sign so that $\mathrm{Nm}(\beta)=1$.
Since $\mathbb Q(\theta)\subseteq\mathbb Q(\beta)\subseteq K_R$,
the degree of $\beta$ is exactly three. Its minimal polynomial is

$$
                       Y^3-sY^2+tY-1,
                       \qquad s,t\in\mathbb Z.
$$

Squaring its three conjugates and comparing the two elementary
symmetric functions with $f_R$ gives the literal identities

$$
                       A=s^2-2t,\qquad B=2s-t^2.
$$

Thus $s\ge1$ and $t^2\lt2s$. Since these are integers,
$|t|\le s$: otherwise $|t|\ge s+1$ would contradict
$t^2\lt2s$. If $s\ge4N$, then

$$
 A\ge s^2-2s\ge16N^2-8N\gt10N^2,
$$

a contradiction. Consequently every admitted input determines a pair

$$
                     1\le s\lt4N,\qquad |t|\lt\sqrt{8N}.
$$

The sign with norm one is unique. Moreover the pair determines the
input residue by $R\equiv(s^2-2t)/2\pmod N$.

## 3. The monic sextic counts the actual inputs

The source calibration is $R^3+BR+1=0\pmod N$. Substituting
$2R=A$ and multiplying by eight gives
$A^3+4BA+8=0\pmod N$. Hence every pair above satisfies

$$
 (s^2-2t)^3+4(2s-t^2)(s^2-2t)+8=0\pmod N.
$$

For each fixed integer $t$, the left side is monic of degree six
in $s$. It has at most six roots modulo each of $p,q$, and thus
at most 36 residue classes modulo $N$. The interval $1\le s\lt4N$
has at most four representatives of each such class. No separability
or lower bound on $p,q$ beyond the stated assumptions is required.

There are at most $2\lfloor\sqrt{8N}\rfloor+1\le7\sqrt N$
possible integers $t$. Counting pairs, which also bounds the number
of admitted input residues, proves

$$
 |\{R\in QR_N:\theta\in K_R^{\times2}\}|
 \le144(2\lfloor\sqrt{8N}\rfloor+1)\le1008\sqrt N.
$$

Since $\varphi(N)/N\ge8/15$ and $|QR_N|=\varphi(N)/4$,

$$
                         \sigma\le\min\{1,7560/\sqrt N\}.
$$

This uses the canonical coefficient size bound and its actual residue
calibration. Other coefficient laws or unbounded coefficient lifts
require a fresh count; no assertion about their admission is made here.

## 4. All factor exits of one literal procedure

For this paragraph fix exactly the following epoch. Draw $h$ uniformly
modulo $N$ and compute $g=\gcd(h,N)$. Return a factor if
$1\lt g\lt N$; return FAIL if $g=N$. On $g=1$, set $R=h^2$,
run the canonical compiler, and apply the exact field-square test.
That test returns only a square certificate or a nonsquare answer.
On a nonsquare return FAIL. On a square, use the acquired trace-dual
readout to obtain $d^2=R$, and return a factor precisely when
$\gcd(h-d,N)$ is proper. Otherwise return FAIL. Restart every failure
with a fresh epoch, including the event $h=0$.

These are the only factor-return instructions of this procedure.
The derivative inverse in the readout is the already known residue $R$;
it adds no factor exit. The field-square computation uses its exact
number-field output and independent public coins, and does not add
other modular or integer-factor returns to the procedure being counted.

Exactly $p+q-2$ residues have proper $\gcd(h,N)$. Conditional on
being a unit, $R=h^2$ is uniform on $QR_N$. For every admitted $R$
and fixed public reader transcript, $h$ is uniform on all four roots;
exactly two yield a proper comparison gcd. Thus the complete raw epoch
success probability is exactly

$$
                \pi=\frac{p+q-2}{N}
                       +\frac{\varphi(N)}{2N}\,\sigma.
$$

If $p,q\le C\sqrt N$ for a fixed balance constant $C$, then
$\pi\le(2C+3780)/\sqrt N$. Fresh epochs therefore require at least
$\sqrt N/(2C+3780)$ trials in expectation. This is an
$\Omega(\sqrt N)$ trial bound for this literal balanced-input procedure,
including its elementary gcd exits. It does not constrain additional
factor-finding operations or a different source.

The five public claims in
[`Wimmelbilder.CanonicalCubicSquareCount`](../formalization/Wimmelbilder/CanonicalCubicSquareCount.lean)
prove the integer trace bounds from the explicit trace equations, the
actual calibrated monic sextic of degree six, its six-root field bound
and its 36-pair bound over two finite fields. The minimal-polynomial
interpretation, integer lifts and CRT input count, actual source
distribution and literal-epoch probability argument remain ordinary
mathematical proofs.
