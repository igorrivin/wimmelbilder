# The real-root profile of natural complementary block completions

The natural complementary family of the repaired interleaved source
has too many real roots for its two-helper field-signature test.
For $s=2k$, $k\ge3$, every completion has at least $2k$ distinct
real roots for the adjacent trace $r=1$, and at least $2(k-1)$
for every odd $3\le r\le s+1$. This holds for every real
completion parameter, every positive repaired or prime-filtered
multiplier, and every compatible positive translation.

The result strengthens failure of nonnegativity to a real-root count.
It does not exclude a smaller actual supplied-unit rank, other exponent
labels, or a proper-factor exit. The finite translated-helper search
remains correct. Its field-signature branch needs a different label
or more independent helpers in this source.

## 1. Source geometry and the integral height bound

Use the [repaired interleaved source](interleaved-gcd-repair-source.md),
optionally with its [prime filter](interleaved-prime-support-budget.md).
Write

$$
 A_i=m_0+aw_i,\qquad B_i=A_i+1,\qquad
 A_1<B_1<\cdots<A_k<B_k,
 \qquad \ell=A_1,\quad D=B_k-A_1,
$$

where $a,m_0,Q$ are positive and

$$
 w_i=Q\bigl(r_i'+4N[i+(2k+1)i^2]\bigr),\qquad 1\le r_i'<N.
$$

The source preprocessing gives $N>256k^4$. Set

$$
 \alpha=12aNQk>3072k^5>32k^3,
 \qquad \delta=\frac{\alpha}{8k}>4k^2.
$$

Every gap $A_j-A_i$ for $i<j$ exceeds $2\alpha$, and

$$
                             D<\frac43 k^2\alpha<2k^2\alpha.
$$

Let

$$
 M(Z)=\prod_i(Z-A_i)(Z-B_i),\qquad
 H(Y)=\prod_i(Y^2+A_iY-1)(Y^2+B_iY-1).
$$

The actual integral trace-one interpolant $R_1$ has values zero at
$A_i$ and $B_i$ at $B_i$. Thus its leading coefficient is the
positive integer

$$
 1\le c_1=[Z^{s-1}]R_1
       =\sum_i\frac{B_i}{M'(B_i)}.
$$

All the $2k-2$ factors of $M'(B_i)$ other than its own paired
factor $B_i-A_i=1$ have absolute value greater than $\alpha$.
They occur in positive pairs. Consequently

$$
                  \alpha^{s-2}<k(\ell+D).
$$

These are the [integral-height inequalities](interleaved-integral-height-exclusion.md).
They imply three convenient estimates:

$$
             \ell>\frac{\alpha^{s-2}}{2k},\qquad
             \ell>D,\qquad \ell>4k\alpha.
$$

Indeed $D<2k^2\alpha<\alpha^{s-2}/(2k)$, since
$s\ge6$ and $\alpha>32k^3$. Subtract this bound on $D$
from the preceding lower bound on $\ell+D$. The other two
inequalities follow from the same estimates, using
$\alpha^{s-3}>8k^2$.

## 2. Exact paired evaluations and a rational function with positive residues

For odd $r\ge1$, put

$$
 V_r(Z)=y^{-r}-y^r,\qquad Z=y^{-1}-y,
$$

and let $R_r$ be the acquired integer interpolant of degree below
$s$ with values zero on block $A$ and $V_r(B_i)$ on block $B$.
For positive $Z$, $V_r(Z)\ge Z^r$.
Lagrange interpolation supplies the exact partial-fraction identity

$$
 S_r(Z):=\frac{R_r(Z)}{M(Z)}
   =\sum_i\frac{c_i}{Z-B_i},\qquad
 c_i=\frac{V_r(B_i)}{M'(B_i)}>0.
$$

There are no poles at $A_i$, since the interpolated value there is
zero. This identity is over the rationals; it does not assume that
the individual residues are integers.

For $z>0$ define

$$
 y(z)=\frac{\sqrt{z^2+4}-z}{2},\qquad
 \lambda(z)=y(z)^{-1},\qquad w(z)=y(z)+y(z)^{-1}.
$$

Here $0<y(z)<1$, $\lambda(z)\le z+1$, and
$w(z)\le z+1$ for the large positive arguments used below.
The second quadratic root is $-1/y(z)$.

For $r\le s-1$, the literal complementary completion is

$$
 F_t=H(Y)(Y^2+tY+1)
        +Y^{s+1}\bigl(Y^r+R_r(Y^{-1}-Y)\bigr).
$$

Its exponents are $e_A=(s+1+r)/2$, $e_B=(s+1-r)/2$.
At any $z$ away from the coefficient nodes, direct substitution gives

$$
 \begin{aligned}
 \frac{F_t(y(z))}{y(z)^{s+1}}
     &=M(z)\bigl(w(z)+t+S_r(z)\bigr)+y(z)^r,\\
 \frac{F_t(-1/y(z))}{\lambda(z)^{s+1}}
     &=M(z)\bigl(w(z)-t-S_r(z)\bigr)+y(z)^{-r}.
 \end{aligned}
$$

For the endpoint $r=s+1$, use the convenient monic expression

$$
 F_t=H(Y)(1+tY)
       +Y^{s+1}\bigl(Y^{s+1}+R_{s+1}(Y^{-1}-Y)\bigr).
$$

The two displayed identities remain valid after replacing their
respective occurrences of $w(z)$ by $y(z)^{-1}$ and $y(z)$.
This endpoint parameter is an integer translate of the original
completion parameter, as recorded in the
[endpoint proof](interleaved-complementary-endpoints.md). The present
real-root count is uniform over all real parameter values, so that
change of coordinates does not affect it.

## 3. Two samples in each long coefficient gap

Fix $i<k$. The long gap $(B_i,A_{i+1})$ has length greater
than $2\alpha-1$. Both points

$$
                     z_L=B_i+\delta,\qquad z_R=B_i+2\delta
$$

lie in it. There is no pole of $S_r$ between them. Every term
in its difference is positive, and its own $B_i$ term gives

$$
 S_r(z_L)-S_r(z_R)
   \ge d_i:=\frac{c_i}{2\delta}
       =\frac{V_r(B_i)}{2\delta M'(B_i)}.
$$

The exact product ratio, for $x=\delta$ or $2\delta$, is

$$
 \frac{M(B_i+x)}{M'(B_i)}
   =x(x+1)\prod_{j\ne i}
       \left(1+\frac{x}{B_i-A_j}\right)
       \left(1+\frac{x}{B_i-B_j}\right).
$$

Every denominator on the right has absolute value greater than
$\alpha$. All factors are positive. Bounding each below by
$1-x/\alpha$ and applying Bernoulli's inequality yields

$$
              M(z_L)>\frac34\delta^2 M'(B_i),\qquad
              M(z_R)>2\delta^2 M'(B_i).
$$

For example, the first product exceeds
$1-(2k-2)/(8k)>3/4$ and the second exceeds
$1-(2k-2)/(4k)>1/2$. In particular both values of $M$ are
positive.

For $3\le r\le s+1$, the height estimate $\ell>4k\alpha$
also gives

$$
 r\frac{\delta+1}{\ell}
   <\frac{2k+1}{16k^2}<\frac12.
$$

For an integer $r$, $(1+x)^r\le1/(1-rx)$ when $x\ge0$
and $rx<1$, by bounding the binomial coefficients by $r^j$.
Therefore

$$
 \frac{\lambda(z_L)^r}{V_r(B_i)}
   \le\left(1+\frac{\delta+1}{B_i}\right)^r<2.
$$

Together with $y(z_R)^r<1$, the preceding product bounds show

$$
 \frac{y(z_L)^{-r}}{M(z_L)}
    +\frac{y(z_R)^r}{M(z_R)}
       <\frac7\delta d_i<\frac14d_i.
$$

The second strict inequality uses $\delta>4k^2\ge36$.
These small terms are the exact positive baselines in the two
branch evaluations; they have not been discarded.

## 4. The parameter inequalities are incompatible in every gap

There is also a uniform lower bound for the main drop. Since all
other node differences have absolute value at most $D$,
$M'(B_i)\le D^{s-2}$. Thus, using $r\ge3$ and
$\ell>\alpha^{s-2}/(2k)$,

$$
 \begin{aligned}
 \frac{d_i}{\ell}
 &\ge\frac{\ell^{r-1}}{2\delta D^{s-2}}\\
 &>\frac{\alpha^{s-3}}{k(2k^2)^{s-2}}\\
 &>2^{4s-13}k^{s-6}\ge2048.
 \end{aligned}
$$

For the last line use $\alpha>32k^3$ and $s\ge6$.
Meanwhile $z_L,z_R<\ell+D$, so

$$
                      w(z_L)+w(z_R)<5\ell
$$

by $D<\ell$ and $\ell>2$.

Suppose both $F_t(y(z_R))$ and $F_t(-1/y(z_L))$ were
nonnegative. For $r\le s-1$, their exact evaluations would require

$$
 \begin{aligned}
 t&\ge -w(z_R)-S_r(z_R)-\frac{y(z_R)^r}{M(z_R)},\\
 t&\le w(z_L)-S_r(z_L)+\frac{y(z_L)^{-r}}{M(z_L)}.
 \end{aligned}
$$

The lower endpoint minus the upper endpoint is strictly greater than

$$
                   d_i-5\ell-\frac14d_i>0,
$$

a contradiction. For $r=s+1$, the two drift terms are
$y(z_R)^{-1}$ and $y(z_L)$ instead; each is at most the
corresponding $w$, so the same contradiction applies.

Hence every long gap has a strictly negative sample on at least
one of the two real branches. Both ends of either branch interval
are quadratic roots at coefficient nodes, where $F_t$ has its
prescribed positive even-power value. The intermediate value theorem
therefore supplies two distinct real roots inside the selected
interval.

The $k-1$ long coefficient gaps are disjoint. Their images under
$z\mapsto y(z)$ are disjoint positive intervals, their images under
$z\mapsto-1/y(z)$ are disjoint negative intervals, and the two
families cannot intersect. The roots just counted are all distinct.
This proves

$$
               \#\{\text{distinct real roots of }F_t\}\ge2(k-1)
                \qquad(3\le r\le s+1,\ r\text{ odd}).
$$

## 5. Adjacent labels and the field-rank consequence

For $r=1$, the Laurent trace polynomial is $2M+1$. At every
paired midpoint $z_i=A_i+1/2$, its own pair contributes $-1/4$
to $M$, while each other pair contributes at least $15/4$.
Thus $2M(z_i)+1<0$ for $k\ge2$. The sum of the two positive
branch normalizations is negative, so at least one branch value is
negative. Its endpoint values at the $A_i,B_i$ quadratic roots are
positive. The same disjoint-interval argument now gives at least
$2k$ distinct real roots.

The reciprocal operation $F(Y)\mapsto Y^{2s+2}F(-1/Y)$ exchanges
the complementary labels and preserves the number of nonzero real
roots. Constant term one excludes zero roots. All exchanged labels
therefore satisfy the same counts.

Every integer completion in this natural family is
[irreducible](interleaved-complementary-endpoints.md). Its field
degree is $2s+2$, so with $r_{\mathbb R}$ real roots its unit rank
is $s+r_{\mathbb R}/2$. The sufficient field criterion for $h$
independent kernel helpers is

$$
                        r_{\mathbb R}\le2h-2.
$$

Consequently that criterion needs $h\ge k$ for $r\ge3$ and
$h\ge k+1$ for $r=1$. In particular two helpers cannot pass it
when $k\ge3$. This concerns the field-rank certificate; a directly
acquired smaller rank of the particular seed/helper subgroup is
not excluded.

## 6. A paid larger-helper menu and the remaining choice

The [translated-helper eliminant](translated-completion-helper.md)
also gives a finite acquisition for an arithmetic progression of
more shifts, with step exactly $N$. For a supplied integer $m\ge2$,
first acquire its at most $4s+2$ integer candidate pairs $(t,j)$.
For each, test the additional literal equations

$$
                    F_t(-j-vN)=1\qquad(2\le v<m).
$$

This exhausts the specified full-norm-one progression of $m$ shifts:
every such progression contains the initial two shifts already covered
by the nonzero eliminant. A successful progression has $m\le D$, since
its $m$ distinct points are roots of the nonzero degree-$D$ polynomial
$F_t-1$. Thus $m>D$ is an immediate empty-case test. The $m-1$
consecutive unit ratios specialize to one. Together with the coordinate
unit, they give $m$ supplied kernel-helper candidates.

The additional evaluations, inverse constructions and relation-rank
test have polynomial expanded cost in $n,k,E,m$ for the existing
numerical exponent cap $E$. No new unbounded integer search is
introduced. Use the polynomial exact-relation procedure from the
[several-helper readout](several-kernel-unit-readout.md) to acquire
the actual helper rank $h\le m$ and select an independent subset
of the supplied helpers with the same rational span. This does not
use the more expensive exceptional-parameter catalogue. Check the
actual generated rank, or the sufficient signature inequality
$r_{\mathbb R}\le2(h-1)$, for that actual retained subset. Counting
the ratios does not prove independence.

For a specified helper cap $h_{\rm cap}$, taking $m\le h_{\rm cap}$
ensures $h\le h_{\rm cap}$. If larger stacks are considered, a rank
above the cap must be rejected or a different explicitly selected
subset must have its own rank condition rechecked. Arbitrary truncation
does not preserve the readout condition.

The later [power-of-two relation readout](two-primary-relation-readout.md)
improves the earlier $n^{O(h_{\rm cap})}$ processing estimate.
With uniformly polynomial expanded data, it permits polynomially
many helpers and uses at most $n+2$ admitted calls in expectation.
Suppose every complete reached-history proposal has polynomial
conditional expected work and a useful-model or proper-factor
probability at least $n^{-a(n)}$. All failed source, eliminant,
stack, rank and signature tests belong to that proposal. Select
one model publicly before private readout. The charged complete
bound is now

$$
                            n^{a(n)+O(1)}.
$$

The target $n^{O(\log^*n)}$ now needs
$a(n)=O(\log^*n)$, with polynomial bounds on $k,m$ and all
explicit data. The real-root lower bound still requires enough
independent helpers for the field criterion. Neither an eligible
stack nor the useful rate is acquired here; improving readout does
not supply the missing source construction.

Another already-paid change is to leave the complementary label
line inside the existing two-parameter block compiler. The present
root-count proof uses the opposite traces $r,-r$ and does not cover
such labels. Neither option is claimed to have a positive useful
rate. The source-height improvements remain valid; they cannot by
themselves change the real-root count proved here.

This note contains ordinary proofs and finite acquisition statements.
It uses no numerical experiment or new dependency build.
