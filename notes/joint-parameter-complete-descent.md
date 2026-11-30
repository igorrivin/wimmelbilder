# A joint parameter choice for the complete descent

Changing the degree scale, coefficient spread, smoothness floor and
cutoff recurrence together gives a complete expected factorization bound

$$
\mathbb E T(N)\le
\exp\left((C_{\rm joint}+o(1))
       (\log N)^{1/3}(\log\log N)^{2/3}\right),
\qquad C_{\rm joint}=\frac{72935}{852},
\qquad 85\lt C_{\rm joint}\lt86.
$$

This improves the constant in the
[previous complete descent](smaller-degree-complete-descent.md).
The growth exponent remains one third. The construction retains actual
coordinate and polynomial-value factorizations, failed point searches,
the original character certificate and the original algebraic
reconstruction. It does not use a new square-kernel reader or assume a
new source of useful relations.

The imported arithmetic construction is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
`2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9`.
Its analytic inputs are used with the existing
[concentration repair](multilevel-concentration-input-review.md),
[separate character ranges](rational-character-range-retuning.md),
[broad top-parent pool](broad-band-top-parent-pool.md) and
[sharp elementary density bound](elementary-smoothness-density-retuning.md).
The proof below checks the parameter-dependent uses of those results;
it is an ordinary mathematical proof, not a formal verification or an
implementation of the complete descent engine.

## 1. One fixed executable parameter tuple

Write

$$
n=\mathrm{bitlength}(N),\qquad m_b=\mathrm{bitlength}(n),\qquad
\Lambda_b=(\log2)dm_b,\qquad
\Lambda=(\log N)^{1/3}(\log\log N)^{2/3}.
$$

Use the fixed integers

$$
\begin{gathered}
h_{\ast}=284,\qquad T_{\ast}=h_{\ast}^3=22906304,\qquad
\kappa=4504,\qquad b_0=2000,\\
\epsilon_E=2048,\qquad a_{\ast}=11461000,\qquad q_{\ast}=5732,\qquad
R_{\ast}=3821,\qquad v_{\ast}=15295.
\end{gathered}
$$

Set

$$
d=\min\{d\ge3:d\text{ odd},\ T_{\ast}d^3m_b\ge n\},\qquad
k=\kappa d,\qquad B=2^{b_0dm_b},\qquad J=2^{m_b^2},
$$

$$
e_B=b_0dm_b,\qquad
e_0=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,\qquad
e_{i+1}=\max\left\{e_B,
          \left\lceil\frac{e_i+a_{\ast}dm_b}{q_{\ast}}\right\rceil\right\}.
$$

Stop at the first index with $e_j=e_B$. Keep the source's actual laws
and coefficient windows, evaluated at

$$
Y_i=2^{e_i},\qquad V_i=Y_i^6,\qquad M=\lfloor N^{1/d}\rfloor,
\qquad E=2^{\epsilon_Ed^2m_b},
$$

$$
W=M^2V_0^2E^4,\qquad H=2^{d+20}d^{10}WE^4.
$$

Replace the old coefficient envelope by $6a_{\ast}d^2m_b$. Require the
computable initialization guard

$$
1471(6a_{\ast}d^2m_b+6de_0)\le n-1.
$$

Retain all other size, initialization and point guards, including the
broad-band guard $e_1\lt\lceil e_0/4\rceil$. Every raw value is still
checked against $\lceil N^{1/1471}\rceil$, and every recursive integer
operand is checked to be strictly smaller than $N$. Zero and one are
handled directly. The finite fallback, persistent trial-divisor backup,
input preprocessing and complete-factorization worklist remain part of
the fixed program.

No asymptotic threshold is an input to this program. Failed guards use
the existing total fallback. All guards below hold beyond one fixed
threshold; the persistent backup also covers smaller inputs that happen
to pass them.

## 2. Degree, cutoff depth and literal height bounds

Least-odd rounding changes $d$ by at most two beyond the real threshold.
Consequently, with $D=\log N/\log\log N$,

$$
d=(1/284+o(1))D^{1/3},\qquad
\Lambda_b=(1/284+o(1))\Lambda.
$$

The cutoff has a fixed positive decrease margin:

$$
b_0(q_{\ast}-1)-a_{\ast}=1000.
$$

Its affine fixed point is therefore strictly below $e_B$, by a fixed
positive multiple of $dm_b$. Integer rounding does not prevent arrival
at the floor. Also $e_0/e_B\to\infty$, and

$$
j=\frac{\log D}{3\log q_{\ast}}+O(1),\qquad
\frac{e_1}{e_0}\longrightarrow\frac1{q_{\ast}}\lt\frac14.
$$

Thus the cutoff, strict-decrease and broad-band guards eventually pass.
The degree rule and the definition of $e_0$ give the literal bounds

$$
\log_2M\le T_{\ast}d^2m_b,\qquad
e_0\le\frac{T_{\ast}}{2\kappa}d^2m_b.
$$

For the actual coefficient interval length $h_{\mathrm{win}}=2H+1$, the
source's coefficient calculation becomes

$$
\begin{aligned}
\log_2(32(d+2)h_{\mathrm{win}}M)
&\le8\epsilon_Ed^2m_b+3\log_2M+12e_0+O(d+\log d)\\
&\le\left[8\epsilon_E+
       T_{\ast}\left(3+\frac6\kappa\right)\right]d^2m_b+O(d+\log d).
\end{aligned}
$$

The exact coefficient margin is

$$
6a_{\ast}-\left[8\epsilon_E+T_{\ast}\left(3+\frac6\kappa\right)\right]
=\frac{106624}{563}>0.
$$

Hence the actual fields and points eventually satisfy the new envelope,
and at level $i$ the same source value bound is

$$
\log_2(2X_i)\lt6a_{\ast}d^2m_b+6de_i
                  =6d(e_i+a_{\ast}dm_b).
$$

All polynomial coefficient heights remain polynomial in $n$ as bit
lengths. The enlarged fixed constants do not change that assertion.

## 3. Exact value laws and rational supply

The key ratio is unchanged:

$$
\log Y_0=\left(\frac1{2\kappa}+o(1)\right)\log M.
$$

In particular $V_0^2/M$ tends to zero exponentially on the
$d\Lambda_b$ scale, because $1-6/\kappa>0$. The source's root- and
parent-conditioned value-law errors, including their conditioning
factors, are bounded by

$$
2^{-(4\epsilon_E-T_{\ast}/\kappa)d^2m_b}e^{O(\Lambda_b)},\qquad
2^{-(4\epsilon_E-T_{\ast}/(2\kappa))d^2m_b}e^{O(\Lambda_b)}.
$$

Here

$$
4\epsilon_E-\frac{T_{\ast}}{\kappa}=\frac{1748808}{563}>0,\qquad
4\epsilon_E-\frac{T_{\ast}}{2\kappa}=\frac{3180452}{563}>0.
$$

Thus both errors vanish uniformly. This is why the coefficient-spread
parameter $E$ is enlarged along with the degree rescaling; keeping its
old exponent would fail this check. The initialization guards
$8MH\lt N$ and $2H+1\lt N$ also pass eventually, since their logarithms
are $O(d^2m_b)=o(n)$.

For every rational smoothness endpoint used by the source, including
each of the broad top-parent bands,

$$
u_r\le\left[\frac{T_{\ast}}{b_0}
                   \left(1+\frac3\kappa\right)+o(1)\right]d.
$$

The growing-step Dickman inequality from the density proof gives,
uniformly for $u\le Ud$ and fixed $U$,

$$
-\log\rho_D(u)\le(U/3+o(1))\Lambda_b.
$$

The exact rational-density margin is

$$
R_{\ast}-\frac{T_{\ast}}{3b_0}\left(1+\frac3\kappa\right)
=\frac{312373}{422250}>0.
$$

The same actual global and direct-interval smooth-number comparisons
therefore yield

$$
\rho_{r,i},\ \rho_p,\ \rho_{\mathcal J}\ge e^{-R_{\ast}\Lambda_b}
$$

for all required labels, beyond one common threshold. This changes the
rational density bound, not the executed arithmetic predicates. The
mesh and rough-denominator conditions are unchanged asymptotically:
$\log K=o(\log B)$ and $K\log B/Y_i^2\to0$ uniformly down to $Y_i=B$.
The rational-environment failure estimate becomes

$$
\exp[-(8b_0-R_{\ast}+o(1))\Lambda_b]
=\exp[-(12179+o(1))\Lambda_b]=o(1).
$$

There remain only polynomially many predetermined broad parent bands;
the same environment and field pool cover them simultaneously. No
independence between those bands is assumed.

## 4. Algebraic density and the actual large means

The coefficient envelope and the actual integer cutoff give

$$
\frac{\log(2X_i)}{\log Y_{i+1}}\le6q_{\ast}d=34392d,
$$

including the clamped last transition. Dividing by a parent or root
prime only decreases this bound. The source's retained value scales
also give $u\ge cd$ for a fixed positive $c$. Its global, direct-interval
and ratio comparisons are therefore still in their uniform ranges.
The sharp Dickman loss is at most

$$
(2q_{\ast}+o(1))\Lambda_b=(11464+o(1))\Lambda_b.
$$

Combining this with the rational density and the rough-denominator
factor gives the conditional reference-mean bound

$$
\frac{\tau_\ell}{|\Omega_\ell|}
\ge\exp[-(R_{\ast}+2q_{\ast}+o(1))\Lambda_b]
\ge2^{-v_{\ast}dm_b},\qquad v_{\ast}-(R_{\ast}+2q_{\ast})=10.
$$

This is not a pointwise assertion for every sampled field. The existing
concentration and pool arguments convert these actual means into the
counts used by a search.

The incoming large-mean check needs the sharper density estimate
before the primary proof deliberately weakens it. On a level with
$\xi=\log Y/\Lambda_b\ge b_0$, put

$$
c^+(\xi)=\min\left\{6q_{\ast},\frac{6a_{\ast}+6\xi}{b_0}\right\}.
$$

The preceding Dickman argument gives
$-\log\widehat\rho\le(c^+(\xi)/3+o(1))\Lambda_b$.
Primary Lemma B.12, pages 53--54, bounds its internal ratio
$\mu_{q,t}/v_{\max}$ by the same-level whole-box count
$Y^{12}\rho_r/(q\log B)$ times one smallest algebraic density in a
complete parent band. There is one rational-density loss and one
algebraic-density loss. Since $q\le Y$, this proves

$$
\frac{\log(\mu_{q,t}/v_{\max})}{\Lambda_b}
\ge11\xi-R_{\ast}-\frac{6a_{\ast}+6\xi}{3b_0}-o(1).
$$

For incoming requests from the top, primary Proposition B.13, page 55,
has the exact lower bound

$$
a_1/u_{\max}\gg V_0^2\rho_{\mathcal J}c_q/(q\log B).
$$

It again uses one rational density and one algebraic density, so the
same lower estimate applies at $\xi=\log Y_0/\Lambda_b$. The formal
weights are fixed before the coefficient tuple is sampled; this
calculation does not replace a correlated expectation by a product.

The common lower coefficient is increasing in $\xi$, and at the floor
it is

$$
11b_0-R_{\ast}-\frac{2(a_{\ast}+b_0)}{b_0}=6716>1000.
$$

Thus both actual ratios retain the required $e^{1000\Lambda_b}$ lower
bound. The ordinary reference means have the same lower estimate by
primary Appendix D.1. The incoming normalized second moments remain
$D^{O(1)}$. Reusing the older, deliberately weaker expression with
$2(6a_{\ast}+6\xi)/b_0$ would not prove this tuple admissible; the single
sharp density loss above is essential.

## 5. Character ranges, concentration and the common pool

The rational conductor ratio still tends to at most
$12/(\kappa-7/2)=24/9001$. The retained rational moment $8/3$ permits
$1/375$, leaving the exact strict margin

$$
\frac1{375}-\frac{24}{9001}=\frac1{375\cdot9001}>0.
$$

The algebraic moment remains $12/5$, with conductor ratio $O(1/d)$.
As in the smaller-degree proof, retain the height term at both algebraic
endpoints instead of using the obsolete sufficient shortcut
$\log(HM)\le d\log Y$:

$$
\log x_{-,F}\ge\log(HM)+(6d-14)\log Y-C_X\log y-O(d),
$$

$$
\log x_{+,F}\le\log(HM)+6d\log Y+O(d+\log d).
$$

For fixed $C_X$ and $d\to\infty$, these imply
$x_{-,F}\ge x_{+,F}^{1/2}$ uniformly. Also
$(\log y)^2/\log x_{+,F}\gg\log\log N$ and $u\asymp d$.
The reviewed small-conductor and exceptional-character estimates,
and the Harper ranges, remain valid. All constants in these statements
may depend on the fixed tuple above.

For the concentration argument use

$$
A=4^{j+10}=D^{\eta+o(1)},\qquad
\eta=\frac{\log4}{3\log5732},\qquad
\delta=\frac13-6\eta.
$$

Since $q_{\ast}=5732>4097$, the separate-character proof gives
$\delta>1/200000$. Retain its proof-only moment
$m=\lceil2^{21}A\rceil$. The same finite-pattern bounds are

$$
4m\gamma_{\max}\log(2z)=D^{-1/3+2\eta+o(1)}=o(1),\qquad
\eta_{{\rm FO},U}\le D^{-\delta+o(1)},\qquad
A^5/d=D^{-1/3+5\eta+o(1)}=o(1).
$$

Retain the factor $A^4(\log D)^4$ in the Bonferroni order. Fix a density
constant for the revised tuple first, and then enlarge the fixed
analytic cutoff constants as in the concentration repair. The value-law
errors remain negligible after the growing moment is taken. Markov
therefore gives the required $D^{-10A}$ close-proxy failure, using
$2^{21}>10\cdot200000$, and the
unchanged residual comparisons give baseline failure $D^{-3A}$ and
incoming failure $D^{-2A}$. Backward propagation closes because
$A/2^j=D^{\eta/2+o(1)}$ dominates the logarithmic losses.

The ordinary top-count second moment and the simultaneous broad-band
pool argument now apply with the recalculated reference means.
$J=2^{m_b^2}$ dominates every fixed polynomial in $D$, including the
number of top bands, while $\log J=o(\Lambda_b)$. Rejected fields still
have negligible normalized mass: their deterministic count envelope is
$\exp(O(\Lambda_b))$, whereas $H\ge E^8$ has logarithm of order
$d\Lambda_b$. No field is conditioned to have a successful search.

## 6. Executed searches and recursive integer operands

Use the actual dyadic density bound
$p_{\rm den}=2^{-15295dm_b}$. Keep

$$
M_c=n+1,\qquad \epsilon_s=\frac1{16kM_c},\qquad
q_s=128\,\mathrm{bitlength}(64kM_c),
$$

$$
r_s=4096p_{\rm den}^{-1}
       \bigl(q_s+\mathrm{bitlength}(64kM_c)\bigr).
$$

The source's stopped-search proposition applies to this supplied lower
density. Every numerical factorization used to test a candidate runs
to completion and is charged, including unsuccessful candidates. The
candidate/child ceiling $q_s$ is unchanged. The same good-pool and
private-shape argument retains epoch success at least $1/128$,
uniformly over earlier history on every sufficiently large fixed input.

The exact separation $16(2Y_0)^{2k}\le N$ follows from the unchanged
definition of $e_0$. Thus the broad near-$k$ private-shape schedule still
has logarithmic inverse probability

$$
\log p_{\rm broad}^{-1}
=\left(\frac{2\kappa}{3}+o(1)\right)\Lambda_b.
$$

Its acceptance predicates use saved roots only through their squares.
The public pool precedes the private roots, and the full conditional
root fibers used by the final comparison are retained. Failed shapes
still pay for their coordinate factorizations.

The two actual recursive caps are

$$
b_s(N)=\lceil\sqrt{2N}\rceil,\qquad
b_v(N)=\lceil N^{1/1471}\rceil.
$$

The latter bounds the raw form value, not an expanded monic norm.
Indeed

$$
\frac{6a_{\ast}d^2m_b+6de_0}{\log_2N}
\le\frac3\kappa+o(1)\lt\frac1{1471},
\qquad 3\cdot1471\lt4504.
$$

Thus the explicit raw-value initialization guard eventually passes;
when it passes, the whole point envelope obeys the cap. Strict decrease
of every recursive operand is separately tested, including on small
inputs.

## 7. Complete written-work ledger

Use exactly the source's recomputed column, shape, tree, occurrence,
character and precision ceilings. In units of $\Lambda_b$ put

$$
r=b_0+1=2001,\qquad
s=r+\frac{2\kappa}{3}+10=\frac{15041}{3},\qquad v=v_{\ast}=15295.
$$

Here $r$ bounds the column count, retained atom occurrences and
reconstruction bit precision; $s$ bounds the private-shape and tree
search caps; and $s+v$ bounds all raw point proposals. Failed trees are
discarded, so their proposal exponent does not enter the retained
occurrence and lifting-precision bounds.

More explicitly, source (F.3) has
$\mathscr C=2B+2+J(dB+1+t^*+L_D^*)$, giving coefficient at most $b_0$,
and hence at most $r$. Its discriminant and class-group bounds have
polynomial bit length in $n$. The broad-shape count gives coefficient
at most $s$ for $R_{\rm broad}$ and
$4kR_{\rm broad}(q_sM_c+1)^{j+2}$. The retained occurrence bound is
$4k(\mathscr C+1)(M_c+1)^{j+2}$, of coefficient at most $r$.
The original written lifting precision has that same coefficient.

The character-prime bit bound remains
$S^*=(2d)!(T^*)^4$, with coefficient $2/3$ in $\Lambda_b$, since
$\log(2d)!=(2/3+o(1))\Lambda_b$. The direct-call number $Q_\chi$ also
has coefficient at most $2/3$. All these bounds use the actual degree
$d$; the fixed scale factor $1/284$ has not been omitted from the final
conversion to $\Lambda$.

The five direct-work contributions in source (F.9), including (F.8),
are bounded as follows:

| Actual work | Coefficient in $\Lambda_b$ |
|---|---:|
| Base construction and dense elimination | $3r=6003$ |
| $P_{\rm raw}J(B+S^*+1)$ | $s+v+b_0=66926/3$ |
| $P_{\rm raw}(\mathscr C+1)^2$ | $s+v+2r=72932/3$ |
| Capped direct arithmetic | $28$ |
| Original character evaluation and reconstruction (F.8) | $12r+100=24112$ |

In particular the second term uses the new $b_0=2000$, not the old
value 100. The additive 100 in the final row is unchanged conservative
slack in the reconstruction bound: polynomial atom heights have only
polynomial bit length, and the degree-twelve expression has coefficient
at most $12r$. The source prefactor $(n+2)^{100}$ has logarithm
$o(\Lambda_b)$.

All five terms are strictly below

$$
a_0=s+v+2r+1=\frac{72935}{3}.
$$

In particular $a_0-24112=599/3>0$, so the old reconstruction does not
silently become the dominant cost. The ceilings on coordinate and raw
value calls give

$$
a_1=s+1=\frac{15044}{3},\qquad
a_2=s+v+1=\frac{60929}{3}.
$$

Thus there are explicit direct-work and call-count functions $f_i$
with $\log f_i\le(a_i+o(1))\Lambda_b$. The ledger includes sequential
pool access, prime enumeration, exact factor lists, copying and
archiving state, denominator tests, characters, coefficient expansion,
the actual second-root reconstruction and its verification.

## 8. Closing the same complete algorithm

The [recursive-factorization argument](recursive-factorization-bootstrap.md)
conditions immediately before each auxiliary call. Its input is then
fixed and its factorization is correct; no independence of cost and
success is needed. All failed epochs and smaller-input calls are charged.
After geometric restarts and the polynomial-size outer factorization
worklist are included, the complete recurrence is bounded by

$$
\overline T(N)\le\mathrm{poly}(n)
\left[f_0(N)+f_1(N)\overline T(b_s(N))
                 +f_2(N)\overline T(b_v(N))\right]
$$

eventually, with finite exceptional inputs covered by the same total
program. For a nondecreasing comparison scale $\phi\sim\Lambda$,

$$
\frac{\phi(b_s(N))}{\phi(N)}\to2^{-1/3},\qquad
\frac{\phi(b_v(N))}{\phi(N)}\to1471^{-1/3}.
$$

The strict closure threshold is therefore

$$
\frac1{284}\max\left\{a_0,
        \frac{a_1}{1-2^{-1/3}},
        \frac{a_2}{1-1471^{-1/3}}\right\}.
$$

Both child terms are strictly smaller than the direct term. For the
coordinate term the exact certificate is

$$
2(57891)^3-(72935)^3=49305997567>0,
$$

which gives $a_1/(1-2^{-1/3})\lt a_0$. For the raw-value term,
$1471>11^3$ gives $1471^{-1/3}\lt1/11$, and

$$
a_0-\frac{11}{10}a_2=\frac{59131}{30}>0.
$$

Thus the maximum is exactly $a_0$, and its scaled value is
$72935/852$. For every fixed $C>72935/852$, all three inequalities
have strict slack. The uniform strong-induction and finite-backup
argument closes for this one fixed program. Finally the
[same-program endpoint argument](closed-descent-ledger-constant.md)
gives the displayed $C_{\rm joint}+o(1)$ bound; it does not perform a
zero-slack induction or choose a new algorithm for each $C$.

The [finite Lean companion](joint-parameter-ledger-formalization.md)
checks six exact bundles: the tuple identities, literal rational margins,
all five direct-work comparisons, both child comparisons from their
nonnegative cube equations, the scaled strict-ledger threshold, and its
least natural comparison constant 86. Identifying the cube roots with
asymptotic child scales, and proving source laws, analytic guards,
probabilities, written-work estimates and the complete expected-work
recursion remain the ordinary arguments above.
