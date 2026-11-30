# Reducing the degree in the complete descent

The field degree and the additive offset in the cutoff recurrence can
be changed together. This allows a smaller degree while retaining the
executed point-search cap. The program considered here uses

$$
d=\min\{d\ge3:d\text{ odd},\ 1000d^3m_b\ge n\},
\qquad
e_{i+1}=\max\left\{100dm_b,
       \left\lceil\frac{e_i+512dm_b}{4097}\right\rceil\right\}.
$$

Here $n=\mathrm{bitlength}(N)$ and $m_b=\mathrm{bitlength}(n)$.
Its complete expected-work bound is

$$
L_N[1/3,C_{\rm degree}],\qquad
C_{\rm degree}=\frac{9344/30}{1-2^{-1/3}},
\qquad 1509<C_{\rm degree}<1510.
$$

This is a factor of ten reduction in the leading constant of the
[previous complete bound](elementary-smoothness-density-retuning.md).
The growth exponent is still one third. The proof retains the actual
coordinate factorizations, point searches, relation trees and original
algebraic reconstruction.

## The program and its scale

Keep $\kappa=4504$, $q_*=4097$, $b_0=100$, $k=\kappa d$,
$B=2^{100dm_b}$ and $J=2^{m_b^2}$. Keep

$$
e_0=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,\qquad
Y_i=2^{e_i},\quad V_i=Y_i^6,\quad M=\lfloor N^{1/d}\rfloor,
$$

$$
E=2^{d^2m_b},\quad
W=M^2V_0^2E^4,\quad H=2^{d+20}d^{10}WE^4.
$$

All other parameters are evaluated at these actual integers. In the
field and point checks, replace the coefficient envelope $12d^2m_b$
by $3072d^2m_b$. Before sampling, also require the explicit integer guard

$$
1471(3072d^2m_b+6de_0)\le n-1.
$$

Keep the separate raw-value check
$|F(P)|\le\lceil N^{1/1471}\rceil$ and the check that every recursive
operand is strictly smaller than $N$. The existing initial scale
guards and persistent finite backup remain part of the program.

Put $\Lambda_b=(\log2)dm_b$ and
$\Lambda=(\log N)^{1/3}(\log\log N)^{2/3}$. Then

$$
d=(1/10+o(1))(\log N/\log\log N)^{1/3},
\qquad \Lambda_b=(1/10+o(1))\Lambda.
$$

The cutoff recurrence has fixed point $512dm_b/4096<100dm_b$.
Its depth is still
$j=\log D/(3\log4097)+O(1)$, where $D=\log N/\log\log N$.
Also $e_0/e_B\longrightarrow\infty$. Thus the scale, decrease and
depth checks pass beyond one fixed threshold.

## Coefficient windows and rational supply

The new degree rule gives the literal bounds

$$
\log_2 M\le1000d^2m_b,\qquad
e_0\le\frac{500}{\kappa}d^2m_b,\qquad
Y_0\le E^{500/\kappa}.
$$

For $h=2H+1$, the same exact coefficient calculation now gives

$$
\log_2(32(d+2)hM)
\le\left[8+1000\left(3+\frac6\kappa\right)\right]d^2m_b
       +O(d+\log d)<3072d^2m_b.
$$

The strict numerical margin is positive at $\kappa=4504$.
Consequently both the new coefficient check and the point envelope
$\log_2|F(P)|\le3072d^2m_b+6de_i$ hold eventually for every raw
field and every tested point in its prescribed box.

The identity
$\log Y_0=(1/(2\kappa)+o(1))\log M$ is unchanged. In particular
$V_0^2/M=\exp[-(1-6/\kappa+o(1))\log M]$ still tends to zero on
the larger $d\Lambda_b$ scale. The root- and parent-conditioned
value errors are bounded by

$$
E^{-4+1000/\kappa}e^{O(\Lambda_b)},\qquad
E^{-4+500/\kappa}e^{O(\Lambda_b)}.
$$

Both vanish since $1000/\kappa<4$. The initialization tests
$8MH<N$ and $2H+1<N$ hold because their logarithms are
$O(d^2m_b)=o(n)$.

The rational density must be recalculated. For every rational
smoothness endpoint, including the broad top-parent bands,

$$
u_r=\frac{\log x}{\log B}
\le \left[10\left(1+\frac3\kappa\right)+o(1)\right]d.
$$

Apply the finite growing-step Dickman estimate from the
[density proof](elementary-smoothness-density-retuning.md):
for any fixed $U>0$, uniformly for $u\le Ud$,
$-\log\rho_D(u)\le(U/3+o(1))\Lambda_b$.
The actual interval and global smooth-number comparisons used by the
source therefore give

$$
\rho_{r,i},\ \rho_p,\ \rho_{\mathcal J}\ge e^{-4\Lambda_b}
$$

eventually, since $10(1+3/\kappa)/3<4$. This replaces their
former sufficient lower bound $e^{-\Lambda_b}$.
The mesh conditions are unchanged. In the rational-environment
estimate, charging the new reciprocal density changes the displayed
failure bound to $\exp[-(8b_0-4+o(1))\Lambda_b]$.
It still vanishes exponentially. No smooth-value sampler is substituted
for the actual rational predicates.

## Algebraic density and conditional moments

The purpose of the larger cutoff offset is the exact cancellation

$$
\log_2(2X_i)<6d(e_i+512dm_b),\qquad
e_{i+1}\ge(e_i+512dm_b)/4097.
$$

Thus every required algebraic density has
$u\le6\cdot4097d=24582d$, including the clamped last transition.
Root and parent division can only decrease this upper bound.
The lower endpoint still has $u\ge cd$, for a fixed positive $c$,
and all endpoint shifts and direct short-interval comparisons retain
their stated ranges.

The same Dickman estimate bounds the algebraic logarithmic loss by
$(8194+o(1))\Lambda_b$. Combining this with the new rational loss
and denominator roughness gives

$$
\frac{\tau_\ell}{|\Omega_\ell|}
\ge \exp[-(8194+4+o(1))\Lambda_b]
\ge 2^{-8204dm_b}.
$$

Hence the actual point-proposal cap from the preceding program can
be retained. Its six units of fixed slack absorb all lower-order
terms.

The large-mean checks also survive. Write
$\xi=\log Y/\Lambda_b\ge100+o(1)$. The same-level density argument
now uses
$c^+\le\min\{24582,(3072+6\xi)/100\}$. Even the more conservative
estimate needed for the incoming diagonal terms gives

$$
\log(\text{mean ratio})/\Lambda_b
\ge11\xi-4-\frac{2(3072+6\xi)}{100}-o(1).
$$

The right side is increasing in $\xi$ and is $1022.56>1000$ at
$\xi=100$. Thus the retained exponential large-mean bounds and
polynomial normalized second moments remain valid. The exact one-
and two-value laws are unchanged; only their fixed scale constants
and density bounds have been recalculated.

## Character estimates and propagation

The rational conductor comparison still has limiting ratio
$12/(\kappa-7/2)$. It depends on $\log Y_0/\log M$, which has
not changed. The separate rational moment $8/3$ and algebraic
moment $12/5$ therefore keep their strict conductor margins.

One earlier shortcut must be replaced. The old proof used
$\log(HM)\le d\log Y$ to bound both algebraic endpoints.
Here retain the height term at both endpoints instead:

$$
\log x_{-,F}\ge\log(HM)+(6d-14)\log Y-C_X\log y-O(d),
$$

$$
\log x_{+,F}\le\log(HM)+6d\log Y+O(d+\log d).
$$

Since $\log y\le\log Y$, $C_X$ is fixed and $d\to\infty$,
these give $x_{-,F}\ge x_{+,F}^{1/2}$ uniformly.
They also give
$(\log y)^2/\log x_{+,F}\gg\log\log N$ and $u\asymp d$.
The reviewed small-conductor estimate, including its exceptional
character, remains applicable.

The concentration proof uses the same
$A=4^{j+10}=D^{\eta+o(1)}$ with
$\eta=\log4/(3\log4097)$ and the same positive exponent gap
$1/3-6\eta$. Multiplying the leading constant of $d$ by $1/10$
does not change these powers of $D$. Fix the revised density
constant first, then the analytic cutoff constants as in the
[concentration repair](multilevel-concentration-input-review.md).
The baseline and incoming failures, backward propagation and
ordinary top-count second moment follow with the same powers and
possibly different fixed constants.

The pool $J=2^{m_b^2}$ still dominates every fixed polynomial in
$D$, including the union over broad parent bands, while
$\log J=o(\Lambda_b)$. The field-rejection loss remains negligible:
its deterministic count envelope is $\exp(O(\Lambda_b))$ and
$H\ge E^8$.

## Recursive operands and complete work

The private-shape schedule, exact bound $p_{\rm broad}$ and
cap $R_{\rm broad}$ are evaluated at the smaller $d$.
The exact separation $16(2Y_0)^{2k}\le N$ uses the unchanged
definition of $e_0$, so the near-$k$ count and full conditional
root fibers remain valid for all preprocessed odd operands.
Its logarithmic loss is still
$(2\kappa/3+o(1))\Lambda_b$.

The raw-value cap is retained through its actual check, rather
than through the former coarse sufficient inequality. Indeed,

$$
\frac{3072d^2m_b+6de_0}{\log_2N}
\le\frac3\kappa+o(1)<\frac1{1471}.
$$

Here $d^2m_b/n\to0$ and $3\cdot1471<4504$.
The new initial guard consequently passes eventually. When it passes,
the point envelope is at most $(n-1)/1471\le(\log_2N)/1471$,
so every candidate already satisfies the numerical child bound.
The finitely many earlier operands are covered by the existing
guarded program and persistent backup. The coordinate cap remains
$\lceil\sqrt{2N}\rceil$.

All search, retained-state, public-sampler and character caps use
the new actual integer parameters. Failed shapes still pay their
coordinate factorizations; failed point proposals still pay their
raw-value factorizations. In units of $\Lambda_b$, the complete
ledger is unchanged:

$$
r=101,\quad s=9341/3,\quad v=8204,\qquad
(a_0,a_1,a_2)=(34562/3,\ 9344/3,\ 33956/3).
$$

Converting to $\Lambda$ multiplies all three coefficients by
$1/10$. In particular the factorial cost of character-prime sizes
also scales, since
$\log(2d)!=(2/3+o(1))\Lambda_b$.
The original reconstruction and its written precision remain
included.

The complete threshold is consequently

$$
\frac1{10}\max\left\{\frac{34562}{3},
\frac{9344/3}{1-2^{-1/3}},
\frac{33956/3}{1-1471^{-1/3}}\right\}
=C_{\rm degree}.
$$

The coordinate term still binds. The existing uniformly conditional
epoch argument retains success at least $1/128$. The
[recursive bootstrap](recursive-factorization-bootstrap.md) charges
every smaller-input call and restart, and the
[same-program endpoint argument](closed-descent-ledger-constant.md)
gives the displayed limiting constant. All of these assertions concern
one fixed program with explicit integer parameters.

The imported source is the November 26, 2026 multilevel manuscript
already pinned in the preceding notes, SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
This note rechecks the parameter-dependent uses of that source.
The finite scaled-ledger identities and numerical margins have a
[Lean companion](degree-scaled-ledger-formalization.md); the analytic acquisition and expected-work
arguments above are ordinary mathematics.
