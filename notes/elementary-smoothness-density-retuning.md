# An elementary improvement to the executed smoothness cap

The same field and point distributions admit a smaller numerical
proposal cap. An elementary iteration of the Dickman identity
improves the algebraic density loss from $2U_*/3$ to $U_*/3$.
With the retained $q_*=4097$ and $U_*=6q_*=24582$, the program
can use

$$
                 p_{\rm den,new}=2^{-8204dm_b}
$$

instead of $2^{-24592dm_b}$. This changes an executed search
limit, not only a displayed asymptotic estimate. All failed
proposals, smaller-input factorizations and dependent public
sampler caps must use the new limit.

Combined with the [near-$k$ broad-shape program](broad-band-descent-ledger.md),
the complete recurrence has coefficients

$$
             (a_0,a_1,a_2)
                =\left(\frac{34562}{3},
                         \frac{9344}{3},
                         \frac{33956}{3}\right).
$$

Its coordinate-recursion term again binds. The resulting fixed
program has expected bit work

$$
 L_N[1/3,C_{\rm smooth}],\qquad
 C_{\rm smooth}=\frac{9344/3}{1-2^{-1/3}}.
$$

The argument below retains the original character certificate
and algebraic reconstruction. It does not assume GRH, change
the one-third exponent, or supply a new field sampling law.

## 1. A finite Dickman bound with a growing step parameter

Write $\rho_D(u)=1$ for $0\le u\le1$. For $u>1$, use the
same positive decreasing Dickman function and identity already
used by the source:

$$
                 u\rho_D(u)=\int_{u-1}^{u}\rho_D(v)\,dv.
$$

Let $h\ge2$ be an integer. Integrating only over the first
$1/h$ of that interval gives the literal inequality

$$
             \rho_D(u)\ge\frac1{hu}
                              \rho_D(u-1+1/h).
$$

Fix a real $u_0\ge1$ and set

$$
                   J=\left\lceil\frac{hu_0}{h-1}\right\rceil.
$$

For every $0\le u\le u_0$,

$$
                         \rho_D(u)\ge(hu_0)^{-J}.
$$

For $u\le1$ this follows from $\rho_D(u)=1$ and $hu_0\ge2$.
For $u>1$, repeatedly subtract $(h-1)/h$ until the argument
first becomes at most one. There are
$\lceil h(u-1)/(h-1)\rceil\le J$ steps. The final argument
is strictly positive: the preceding one was greater than
one and the step is less than one. The terminal Dickman
value is therefore exactly one. Every denominator in the
iteration is at most $hu_0$, proving the bound. There is
no evaluation of $\rho_D$ or unbounded integration in the
program.

Now retain

$$
 n=\mathrm{bitlength}(N),\qquad
 m_b=\mathrm{bitlength}(n),\qquad
 d=\min\{d\ge3:d\text{ odd},\ d^3m_b\ge n\},
$$

$$
                 \Lambda_b=(\log2)dm_b.
$$

Take $u_0=U_*d$ and the proof parameter
$h=\mathrm{bitlength}(d)+1$. Then

$$
 J=(1+o(1))U_*d,\qquad
 \log(hu_0)=\log d+O(\log\log d),
 \qquad \frac{d\log d}{\Lambda_b}\longrightarrow\frac13.
$$

Consequently the finite inequality proves, uniformly for
all $0\le u\le U_*d$,

$$
              -\log\rho_D(u)
                    \le\left(\frac{U_*}{3}+o(1)\right)\Lambda_b.
$$

The original half-step iteration corresponds to $h=2$ and
gives the weaker coefficient $2U_*/3$. Letting this proof
parameter grow slowly requires no stronger smooth-number
theorem.

## 2. Applying the bound to the actual one-point densities

Use the pinned November 26, 2026
[multilevel source](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9,
with the [separate-character parameters](rational-character-range-retuning.md)
and the [broad rational-parent range](broad-band-top-parent-pool.md).
The retained constants are

$$
                \kappa=4504,\quad q_*=4097,\quad b_0=100,
                \quad U_*=6q_*=24582.
$$

The actual coefficient windows and cutoff recursion still give

$$
 \log_2(2X_i)<6d(e_i+2dm_b),\qquad
 e_{i+1}\ge\frac{e_i+2dm_b}{q_*}.
$$

Hence every algebraic one-point density used in Lemma B.14
has smoothness argument $u\le U_*d$. The relevant divisions
by a root, a parent or a factor two cannot increase that
upper bound. The checked ranges in (B.26)--(B.30) are
unchanged: the actual arguments are comparable to $d$,
$\log y_i\gg d\log\log N$, the direct interval lengths are
admissible, and the saddle is taken at its stated smaller
endpoint.

In particular this does not replace a short-interval estimate
by subtraction of two global estimates. The source's direct
interval, ratio and one-/two-value comparisons remain in
force. Only its final lower estimate for the Dickman factor
is strengthened.

Lemma B.14 already applies the unconditional global
Hildebrand--Tenenbaum comparison, its reference [29,
Theorem 1.1], uniformly over the required scales. Applying
the new finite lower bound at that same step gives

$$
                 -\log c_\ell
                   \le\left(\frac{U_*}{3}+o(1)\right)\Lambda_b
$$

for every active internal label and every required top-band
label. Here $c_\ell$ is the actual one-point algebraic density
from the retained comparisons. At the top it is the same
$c_0$ across all the new parent bands. The error is uniform
over levels, points, roots and allowed environments.

The rational density remains at least $e^{-\Lambda_b}$.
This is also the bound proved for each new parent band.
The denominator-roughness factor $1/\log B$, fixed comparison
constants and geometric normalizations contribute only
$o(\Lambda_b)$ to the logarithmic loss. Therefore, on the
same good environment event,

$$
 \frac{\tau_\ell}{|\Omega_\ell|}
       \ge\exp\left[-\left(1+\frac{U_*}{3}+o(1)\right)
                                                     \Lambda_b\right].
$$

Since $U_*/3=8194$, this is at least
$2^{-8204dm_b}$ for one common sufficiently large threshold.
The difference of nine in the coefficients leaves fixed
positive slack. No pointwise density is asserted for an
arbitrary sampled field: $\tau_\ell$ is the conditional
reference mean, and the existing concentration and pool
arguments still supply the field or pool counts used by a
search.

## 3. What changes in the executed source

Use the fixed dyadic number

$$
                    p_{\rm den,new}=2^{-8204dm_b}.
$$

Its exponent and exact inverse have polynomial bit length
in $n$. The proof-only quantities $h$, $J$ and $\rho_D$
need not be computed. The program requires no unknown
input threshold or analytic constant.

Keep the original child ceiling and opportunity cap:

$$
 M_c=n+1,\qquad
 \epsilon_s=\frac1{16kM_c},\qquad
 q_s=128\,\mathrm{bitlength}(64kM_c).
$$

Replace the raw point-proposal cap everywhere by

$$
 r_s=4096\,p_{\rm den,new}^{-1}
                   \bigl(q_s+\mathrm{bitlength}(64kM_c)\bigr).
$$

Appendix D.3 is stated for any supplied density lower bound
$p$. With $p=p_{\rm den,new}$, its opportunity probability
$p/512$ and stopped-search argument prove the same failure
target $\epsilon_s$ for this smaller actual cap. The cap
$q_s$ on candidates entering child searches does not change.
Every numerical factorization before a verified opportunity
still runs to completion and is charged.

This substitution does not change the coefficient or point
distribution, the tested predicates, $q_*$, the field degree,
the value bound, the cutoff sequence, or a root-conditioned
incoming law. The large-mean and concentration proofs may
retain all their earlier, weaker lower bounds. Their
normalized conditional moments concern the same actual
random variables; no density parameter is silently changed
inside those moments.

The quasipolynomial pool remains $J_{\rm pool}=2^{m_b^2}$.
Its polynomial second-moment bound and common-environment
event are unchanged. For the rejected-field term one may
retain the old coarse deterministic envelope
$Z_p/\tau_p\le U_N$ and its already proved
$U_N\rho_{\rm reject}=o(1)$. The proof does not replace that
envelope by a smaller number without justification.
Alternatively $Z_\ell\le|\Omega_\ell|$ and the new mean
bound give the valid envelope $p_{\rm den,new}^{-1}$.
Either choice leaves the same pool success conclusion.

In source (C.60), Proposition A.1 and the density clause
of D.1, the numerical density lower bound can now be stated
with $p_{\rm den,new}$. Their actual means, large-mean
estimates, incoming profiles and rejection events remain
the same. No other occurrence of $U_*=6q_*$ in the cutoff
or value geometry is reduced.

## 4. Dependent caps, failed work and private roots

Keep the acquired near-$k$ probability $p_{\rm broad}$ and
its executable row-attempt cap $R_{\rm broad}$. Keep all
integer guards in that construction and the persistent
finite backup. There are still at most $4k$ top requests
per retained shape, with the same error allocation.

Use the new $r_s$ in the actual total-proposal ceiling

$$
 T_{\rm search}
       =4kR_{\rm broad}(q_sM_c+1)^{j+2},\qquad
 P_{\rm raw}=T_{\rm search}r_s.
$$

The search-state ceiling itself is unchanged because
only verified opportunities enter child searches.
The retained-atom ceiling remains

$$
             \mathscr A=4k(\mathscr C+1)(M_c+1)^{j+2}.
$$

Failed trees still consume their searches and proposals;
they do not enlarge the stored final successful trees.
The field pool, column ceiling, discriminant envelopes,
character-prime bounds and reconstruction precision are
therefore unchanged.

Recompute the public integer-sampler ceiling in Appendix F.5,

$$
 K_U=16\bigl(1+R_{\rm env}+J_{\rm pool}(d+1)
                  +P_{\rm raw}+J_{\rm pool}t^*R_\chi\bigr),
 \qquad
 u_U=\mathrm{bitlength}(128K_U)+n
$$

using the actual new $P_{\rm raw}$. Then the same coupling
and union bound $K_U2^{-u_U}<2^{-n}/128$ apply. All tape
addresses, live-state bounds, copying limits, direct-work
expressions and raw-value recursive-call counts use the
new actual ceiling. The character sampler and its caps
have no hidden dependence on the old $r_s$.

The numerical child caps remain
$\lceil\sqrt{2N}\rceil$ and $\lceil N^{1/1471}\rceil$.
The latter bounds the raw form value, not an expanded
monic norm. Every call continues to require a verified
input strictly smaller than the current operand.

The same good-pool event and source count, followed by
the same conditional search guarantee, give the previous
conservative epoch success bound $1/128$. This applies
to all sufficiently large preprocessed odd operands,
including the recursive ones. Source or sampler failures
remain charged; proper-factor exits remain additional
successes. A smaller public cap does not inspect a
private root except through its square, so every retained
root keeps its complete conditional fiber.

## 5. Complete cost and the binding recurrence

Use the same complete direct-work expression and original
certificate as in the broad-band ledger. The safe logarithmic
coefficients are now

$$
             r=101,\qquad s=\frac{9341}{3},\qquad v=8204.
$$

The five direct-work terms retain coefficients
$3r$, $s+v+100$, $s+v+2r$, $28$, and $12r+100$.
The largest remains $s+v+2r$. Including the retained
strict slack gives

$$
 a_0=s+v+2r+1=\frac{34562}{3},\qquad
 a_1=s+1=\frac{9344}{3},\qquad
 a_2=s+v+1=\frac{33956}{3}.
$$

These price all direct work, coordinate recursive calls
and raw-value recursive calls respectively. In particular
the private-shape cost $s$ is still present in $a_2$:
improving point acquisition does not make the preceding
shape attempts free.

The complete strict-comparison threshold is

$$
 \max\left\{\frac{34562}{3},
       \frac{9344/3}{1-2^{-1/3}},
       \frac{33956/3}{1-1471^{-1/3}}\right\}.
$$

The middle term is largest. Indeed $2(3/4)^3<1$ gives

$$
               \frac{9344/3}{1-2^{-1/3}}>
                                      \frac{37376}{3}.
$$

Also $1471>11^3$ gives

$$
 \frac{33956/3}{1-1471^{-1/3}}
         <\frac{373516}{30}<\frac{37376}{3},
 \qquad
                         \frac{34562}{3}<\frac{37376}{3}.
$$

There is also an exact integer bracket. For $C>9344/3$,
the coordinate comparison is equivalent to

$$
                     P(C)=2(3C-9344)^3-(3C)^3>0.
$$

Integer arithmetic gives

$$
 P(15097)=-3803130925<0,\qquad
 P(15098)=995477816>0.
$$

Hence $15097<C_{\rm smooth}<15098$, and 15098 is the
least integer satisfying all three strict ledger
comparisons. The other two thresholds are already below
$37376/3<15097$.

Every fixed constant strictly above $C_{\rm smooth}$
closes the same conditional-work recurrence for this
one modified program. The already proved
[all-input bootstrap](recursive-factorization-bootstrap.md)
charges epochs, smaller-input calls and the outer factor
worklist. The [same-program endpoint argument](closed-descent-ledger-constant.md)
then gives $L_N[1/3,C_{\rm smooth}]$ by a limit superior;
no zero-slack induction or input-dependent accuracy
parameter is introduced.

This is an improvement to the acquired density lower bound
and its complete cost. It is not an optimality statement
for the underlying source or for factoring algorithms.

The [finite BroadBandLedger companion](broad-band-ledger-formalization.md)
checks the new threshold bracket, its dominance over the
other two supplied comparisons, and the least-integer
equivalence. The Dickman iteration, actual density and
source laws, executable caps and full expected-cost proof
remain ordinary mathematics.

## 6. The separate conditional small-constant program

Section 7 of the pinned source is explicitly the improved
program under GRH. Its Section 7.4 coefficient below
$2967/1000$ uses different Gaussian coefficient sampling,
smaller search regions and bounded smoothness tests;
its curve-based recognition also invokes ordinary RH.
Those ingredients are not part of this unconditional
retuning. The present argument uses only the original
unconditional density comparison and the elementary
Dickman iteration above.
