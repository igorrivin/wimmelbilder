# Complete factoring cost with the smaller field pool

The [top-count second-moment proof](top-pool-second-moment.md) permits
the public field pool to have size

$$
 n=\mathrm{bitlength}(N),\qquad m_b=\mathrm{bitlength}(n),
 \qquad J=2^{m_b^2}.
$$

This note recomputes the complete cost of the November 26, 2026
[multilevel algorithm](https://crypto.sjtu.edu.cn/factoring.pdf), retaining
its original character certificate, binary elimination and algebraic
square-root readout. With this one change, the complete recursive
algorithm has expected bit work

$$
                         L_N[1/3,27\,000\,000\,000]
$$

for every fixed integer input. This is a leading-constant improvement
within the reviewed one-third-scale construction. It is not a new
growth exponent, a polynomial-time theorem, or a finite-size runtime
forecast. No polynomial degree for Ge's relation algorithm is assigned
or needed. The shared-atom readout remains available separately.

The arithmetic input for the smaller pool is stated explicitly below.
Its proof is in the companion note; the present note prices the actual
program after that input, rather than treating a second moment as a
free relation oracle. The [general-input factorer](quadratic-order-general-inputs.md)
and [recursive bootstrap](recursive-factorization-bootstrap.md) provide
the preprocessing, all-input termination and induction framework.

## 1. What changes, and what remains paid

Keep the source's choices

$$
 \kappa=10^7,\quad b_0=100,\quad q_*=2^{32},\quad U_*=6q_*,
 \qquad d=\min\{d\ge3:d\text{ odd},\ d^3m_b\ge n\},
 \qquad B=2^{b_0dm_b}.
$$

All coefficient windows, cutoffs, geometric proposal predicates,
recursive input guards, search caps, private-root conventions and
certificate algorithms remain the source's ones. Replace its larger
formula for $J$ by the integer expression above everywhere: field
allocation, column ceilings, character counts, public failure caps,
row-attempt bounds, tape addresses and copying bounds all use the new
actual $J$. No old numerical table is allocated behind a smaller
symbolic parameter.

Write

$$
 \Lambda=(\log N)^{1/3}(\log\log N)^{2/3}.
$$

Then $\log J=O((\log n)^2)=o(\Lambda)$, while
$(\log2)dm_b\sim\Lambda$. The new pool eventually dominates every
fixed power of $D=\log N/\log\log N$. Its definition needs no
knowledge of the exponent in the top-moment estimate.

Specifically, for every admitted top prime and good environment, the
companion proves

$$
 \mathbb E Z_p^2\le\tau_p+D^{C_0}\tau_p^2,
 \qquad \tau_p\ge\exp(c\Lambda).
$$

The original deterministic bound $Z_p\le U\tau_p$ is retained for
the field-rejection loss. Appendix D.2 therefore gives pool failure
at most

$$
 \epsilon_G+\frac{128(1+D^{C_0})}{J}
                       +32(\theta_N+U\rho)=o(1).
$$

The conditional loss of candidates to bad children is unchanged.
The field-rejection bound $\rho\le(2H+1)^{-1}$ still makes
$U\rho=o(1)$. There is no conditioning on field acceptance and no
union bound over every top prime. The same dense set of covered top
primes supplies the source's private shape lemma.

All original certificate events remain valid with this $J$: their
thresholds use $\mathrm{bitlength}(J)$, and their union bounds use
the actual number of slots. The rest of the source's success proof
therefore retains the conservative conditional epoch success
probability $1/128$ for every sufficiently large fixed input and
every previous history.

## 2. Sizes of the acquired objects

The following table bounds the coefficient of $\Lambda$ in each
logarithm; every entry allows an additive $o(\Lambda)$. Let
$\mathscr C$ denote the source's column ceiling, $\mathscr A$ its
retained atom-occurrence ceiling, and $L_{\mathrm{lift}}$ its
algebraic reconstruction bit precision. These are actual counts and
bit lengths, not unit-cost parameters.

$$
 r=101,\qquad s=r+2\kappa+10=20\,000\,111,
 \qquad v=U_*+10=25\,769\,803\,786.
$$

| Quantity | Upper logarithmic coefficient |
|---|---:|
| $J$ | $0$ |
| $B$ | $100$ |
| $\mathscr C,\mathscr C+1$ | $r$ |
| $R_{\mathrm{shape}},T_{\mathrm{search}}$ | $s$ |
| Point-proposal cap $r_s$ | $v$ |
| $P_{\mathrm{raw}}=T_{\mathrm{search}}r_s$ | $s+v$ |
| $\mathscr A,L_{\mathrm{lift}}$ | $r$ |
| Character-prime bit bound $S^*$ | $2/3$ |
| Number bound $Q_\chi$ for direct arithmetic calls | $2/3$ |

Here is the direct derivation from source Appendix F. The uniform
discriminant and class-group quantities $T^*,t^*,L_D^*,L_g^*$ are
polynomial in $n$; $\mathrm{bitlength}(J)=O((\log n)^2)$ does not
change that fact. Equation (F.3) gives

$$
 \mathscr C=2B+2+J(dB+1+t^*+L_D^*),
$$

whose logarithmic coefficient is at most $100$, hence is bounded
by $r$. The private-shape probability satisfies
$\log p_*^{-1}=(2\kappa+o(1))\Lambda$. Thus
$R_{\mathrm{shape}}=\lceil32(\mathscr C+1)/p_*\rceil$ and

$$
 T_{\mathrm{search}}
   =2kR_{\mathrm{shape}}(q_sM_c+1)^{j+2}
$$

have coefficient at most $s$, since
$j\log(q_sM_c+1)=O((\log n)^2)=o(\Lambda)$. The original
$p_{\mathrm{den}}=2^{-(U_*+10)dm_b}$ and equation (4.7) give
the stated $v$ for $r_s$.

For the retained data, equation (F.6) is still

$$
                 \mathscr A=2k(\mathscr C+1)(M_c+1)^{j+2}.
$$

Failed trees are discarded, so this ceiling has coefficient $r$,
not $s+v$. The source's formula for $L_{\mathrm{lift}}$ is a
polynomial in $n$ times $1+\mathscr A$ and polynomial-size atom
heights; it has the same coefficient. The character-prime bit bound
is $S^*=(2d)!(T^*)^4$, giving coefficient $2/3$ exactly as before.
Finally the actual $Q_\chi$ is a polynomial in $n$ times
$1+JS^*$, so its coefficient is at most $2/3$.

## 3. Direct work, including the original readout

Use the complete direct-work expression (F.9), replacing $J$ and all
dependent caps as above. Its exponential-scale terms have the
following bounds.

| Work term | Upper logarithmic coefficient |
|---|---:|
| Written base and dense elimination | $3r$ |
| $P_{\mathrm{raw}}J(B+S^*+1)$ | $s+v+100$ |
| $P_{\mathrm{raw}}(\mathscr C+1)^2$ | $s+v+2r$ |
| Capped direct routines $64Q_\chi^2(n+d+S^*+2)^{40}$ | $28$ |
| Original reconstruction bound (F.8) | $12r+100$ |

For the fourth entry, $2(2/3)+40(2/3)=28$. In the fifth,
the factor $2^{4d}(J+1)^2$ has logarithm $o(\Lambda)$, and
the twelfth power has coefficient at most $12r$; the displayed
additional $100$ is harmless conservative slack. The prefactor
$(n+2)^{100}$ in (F.9) also has logarithm $o(\Lambda)$.

This accounts for the whole original finite-field computation,
factor-list handling, denominator tests, sequential pool scans,
private-record copying, binary elimination, coefficient expansion,
character evaluation and algebraic-root reconstruction. In particular,
the costly readout has not silently been replaced by a polynomial
oracle with an unspecified degree.

The largest displayed term is $s+v+2r$. Hence we may take

$$
              a'_0=s+v+2r+1=25\,789\,804\,100.
$$

The original character routine is retained intentionally. The
shared-atom S-unit variant has a polynomial acquisition theorem,
but its cited degree is unspecified. It therefore does not by itself
justify substituting a smaller numerical readout coefficient here.

## 4. Recursive calls and uniform closure

The source's actual call ceilings remain

$$
 f'_1=16(n+2)^{100}R_{\mathrm{shape}},\qquad
 f'_2=8(n+2)^{100}P_{\mathrm{raw}}.
$$

They give the safe coefficients

$$
 a'_1=s+1=20\,000\,112,\qquad
 a'_2=s+v+1=25\,789\,803\,898.
$$

The auxiliary inputs are unchanged:
$b_s(N)=\lceil\sqrt{2N}\rceil$ and
$b_v(N)=\lceil N^{10^{-6}}\rceil$. In particular the second
cap applies to the raw form value, not its larger monic norm. With
fresh call randomness and canonical complete factor lists, the paid
recurrence is

$$
 \overline T_{\mathrm{new}}(N)
 \le\mathrm{poly}(n)\left[
       f'_0(N)+f'_1(N)\overline T_{\mathrm{aux}}(b_s(N))
              +f'_2(N)\overline T_{\mathrm{aux}}(b_v(N))\right],
 \qquad \log f'_i\le(a'_i+o(1))\Lambda.
$$

The call counts cover failed trees and all actual numerical call
occurrences. Their expected costs are bounded conditional on the
public history immediately before each call. The epoch success bound
then pays for restarts; no independence of duration and success is
assumed. Archiving and restoring the local state remains in the
$P_{\mathrm{raw}}(\mathscr C+1)^2$ term. Ancestors are not recopied
at every deeper call.

Set $C_*=27\,000\,000\,000$. The strict inequalities needed for
strong induction are

$$
 a'_0<C_*,\qquad a'_1+2^{-1/3}C_*<C_*,\qquad
 a'_2+10^{-2}C_*<C_*.
$$

For an entirely rational check, $2^{-1/3}<4/5$ gives
$a'_1+2^{-1/3}C_*<21\,620\,000\,112$. The last left-hand side
is $26\,059\,803\,898$, also strictly below $C_*$. These fixed
margins absorb every polynomial factor and every uniform $o(1)$
term beyond one fixed threshold.

Close the recursion with the same smaller-input factorer, using the
source's public scale guards, finite fair-bit and direct-call caps,
and persistent trial-divisor backup. Every tape terminates by strict
input induction. For expected work use a nondecreasing discretization
as in the bootstrap proof, choose the slack threshold before the
finite-input comparison constant, and apply strong induction on the
actual integer input. At most $2\,\mathrm{bitlength}(N)-1$ outer
factor-tree nodes contribute only a polynomial factor. The result is
the stated complete fixed-input $L_N[1/3,C_*]$ bound.

No unknown analytic threshold is an input to the program. The
explicit pool size and all caps are executed as written; the
trial-divisor backup handles finite exceptional sizes or persistently
failed epochs. This cost proof is ordinary mathematics. No new Lean
complexity claim or numerical experiment is involved.
