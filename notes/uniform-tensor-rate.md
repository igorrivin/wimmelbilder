# An explicit rate for the existing uniform tensor engine

The inspected uniform construction admits the quantitative bound

$$
\exp\!\left(O\!\left(1+\frac{n}{(\log(n+2))^c}\right)\right),
\qquad c=\log_{16}(12/11)>0,
$$

for one deterministic finite-alphabet machine computing the smallest prime
factor of an input of bit length $n$. This is an ordinary quantitative
deduction from the existing source inequalities. It sharpens the reading of
that construction's stated subexponential bound; it is neither a new
factoring algorithm nor a polynomial-time bound.

A later [reviewed external composition](integer-factoring-half-rate-review.md)
gives the stronger complete bound $2^{O(n/\sqrt{\log n})}$ using a
different proved evaluator and schedule. The present note remains a
quantitative derivation for its explicitly pinned earlier construction.

The source snapshot is
`IsaacRudich/SubexponentialDeterministicFactoring` at
`c91cc3f4947caca8977e81a5d14244f73b5ae2b1`, locally under
`round13_sources/IsaacRudich-SubexponentialDeterministicFactoring-c91cc3f`.
This note records a static source and mathematical review, not a fresh
replay of the entire external development. In particular, the sharper
asymptotic estimate below is not attributed to a pre-existing Lean theorem.

## 1. The actual parameters and exponent

Use the source's names and put

$$
K_j=\mathrm{Kb}(48,j),\quad K_0=48,\quad
K_{j+1}=9K_j^{16},\quad G_j=3K_j^8,
\quad \ell=\mathrm{ellOf}(n),\quad P=K_\ell.
$$

The identities `Kb_succ` and the runtime definition `ellOf` are in
[UniParams](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniParams.lean).
For $\ell\ge1$, the theorems `Kb_ellOf_le`, `lt_Kb_ellOf`, and
`Kb48_ge` in
[UniExpChain](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniExpChain.lean)
give

$$
P^{40}\le n<9^{40}P^{640},\qquad K_j\ge48\,2^j.
$$

Equation (1).

The finitely many inputs with $\ell=0$ can be absorbed in the final
constant. Set $S=2^{\mathrm{sOf}(n)}$, $G=G_\ell$, and $A=G^4$.
The exact source envelopes in
[EngineCostFinal](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineCostFinal.lean)
are

$$
R_0=\mathrm{Ntn}=720S^4+306GS^3,\quad
W=\mathrm{Wn}=R_0+2\ell A,\quad
m_b=\mathrm{mbn}=2\,\mathrm{Mof}+1.
$$

Equation (2).

Here $A=81P^{32}$ exactly. `Ntop_S` and `S_le_n` in
[EngineCostRate](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineCostRate.lean)
bound the top clique's actual bit measure by $R_0$ and give $S^4\le4n+4$.
The source's original bottom envelope is

$$
\mathrm{W0n}=\left\lfloor(23/24)^\ell R_0\right\rfloor+1+2\ell A.
$$

We do not change that definition or the program. We obtain a sharper
bound directly for the actual widths and hence for the actual `chainMax`.
The exponent assembled by `UniExp.lean` is precisely

$$
Z_u(n)=z_T(\ell,n)+z_C(\ell,n)+z_P(\ell,n),
$$

where $z_C$ is `chainMax` at the actual top width, $z_T$ is `eTop`, and
$z_P$ pays the path count and other requirements. Thus bounds on actual
chain widths improve this same $Z_u$; they do not substitute a new
evaluator or omit selector enumeration.

## 2. Preserve the sharper one-level contraction

Let $L_\ell$ be the source's `Ltop`, and for $d<\ell$ let
$L_d=\mathrm{Lnext}(K_d,G_d,L_{d+1})$. Write $X_d=K_d^2L_d$.
Because $K_{d+1}=G_d^2$, the input bit measure for that level is
$G_d^4L_{d+1}=X_{d+1}$. The theorem `N_next` in
[EngineRate](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineRate.lean)
gives the actual inequality

$$
X_d\le\rho_d X_{d+1}+2G_d^4,\qquad
\rho_d=\frac{11}{12}+\frac2{K_d}
=\alpha\left(1+\frac{24}{11K_d}\right),\quad\alpha=\frac{11}{12}.
$$

Equation (3).

All $\rho_d\le23/24<1$. Moreover, (1) gives

$$
\prod_{j=d}^{\ell-1}\rho_j
\le \frac{\alpha^{\ell-d}}
 {1-\sum_{j=d}^{\ell-1}24/(11K_j)}
\le C_0\alpha^{\ell-d},\qquad C_0=\frac{11}{10}.
$$

Equation (4).

The correction sum is bounded by
$(1/22)\sum_{j\ge0}2^{-j}=1/11$. For nonnegative $x_j$ with
$\sum x_j<1$, the finite product bound
$\prod(1+x_j)\le1/(1-\sum x_j)$ follows by induction, so (4) requires
no limiting product.
Unrolling (3), using $G_j\le G$ and $\rho_j\le1$ for additive errors,
yields simultaneously

$$
X_d\le C_0\alpha^{\ell-d}R_0+2\ell A,
\qquad X_d\le W.
$$

Equation (5).

Thus an integer replacement *bound* for the bottom width is
$\widehat W_0=\lceil C_0\alpha^\ell R_0\rceil+2\ell A$.
The factor $C_0$ is absolute, not a cost repeated once per level.

## 3. Every local table has the same bound

The source theorem `eLev_le` in `EngineCostRate.lean`, applied with
$K_0=K=K_d$, bounds the level exponent by

$$
\frac{14(X_{d+1}+2A)}{K_d}+7+
(A+9)\bigl(\lfloor\log_2(W+m_b+2G+64)\rfloor+1\bigr).
$$

Equation (6).

The displayed quotient is a real upper bound for the source's natural
division. Both adjacent widths are at most $X_{d+1}+2A$, so the hypotheses
of `eLev_le` hold. Its polynomial term is bounded using the same
`ePolyL_mono` argument as `chainMax_le`.
There is no need to replace $K_d$ by the constant $48$ in the first term:

$$
\frac{\alpha^{-d-1}}{K_d}
\le\frac1{44}\left(\frac6{11}\right)^d\le\frac1{44}.
$$

Equation (7).

Substitution of (5) into (6) makes its leading term at most

$$
\frac7{20}\alpha^\ell R_0
 +\frac{28(\ell+1)A}{48}.
$$

At the bottom, the exact `eBr` is
$X_0+2(\lfloor\log_2(m_b+48+64)\rfloor+1)$.
The maximum of these actual costs therefore satisfies

$$
z_C=O\!\left(\alpha^\ell R_0+\ell A+
 A\log(W+m_b+2G+64)+\log(m_b+112)+1\right).
$$

Equation (8).

This is the sharper analogue of the source's `chainMax_le` analysis.
That theorem itself uses the relaxed $23/24$ invariant; (3)--(8) instead
retain its precursor `N_next`. All widths and all level costs are unchanged.

## 4. Top, path count, and metadata remain smaller terms

On the source's `UGood` pairs, `good_bounds` and `good_logs` in
[UniExp](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniExp.lean)
give the convenient, deliberately coarse bounds

$$
G\le P^9,\quad A\le P^{36},\quad \ell A\le P^{37},\quad
m_b\le P^{778},\quad W+1\le P^{740}.
$$

Every logarithm used in (8), the top cost, and $z_P$, with its added one,
is at most $801P$. Hence (8) is
$z_C=O(\alpha^\ell R_0+P^{37})$.
Using the exact $G=3P^8$ and $S^4\le4n+4$ also gives

$$
R_0=O(n+P^8n^{3/4})=O(n).
$$

The exact source `eTop_split` is

$$
z_T\le\left\lfloor\frac{2160S^4}{P}\right\rfloor
 +1662GS^3+\mathrm{ePolyT},\qquad
\mathrm{ePolyT}\le801P^{10}.
$$

Equation (9).

Finally the proof of `small_zP` supplies the numerical envelope
$z_P\le36000P^{38}$. This term includes
$\ell A(\lfloor\log_2(W+1)\rfloor+1)$, which pays the entire path bound
`NPof_le`: $\mathrm{NPof}\le(W+1)^{\ell A}$. It also includes logarithmic
allowances for $m_b$, $n+\ell+64$, $P^{40}$, and `lvlV(P)`.
No expectation or small-profile assumption is used.

Combining these bounds gives

$$
Z_u(n)=O\!\left(\alpha^\ell n+\frac nP+
 P^8n^{3/4}+P^{38}\right)
=O\!\left(\alpha^\ell n+n^{639/640}\right).
$$

Equation (10).

Indeed (1) implies $P\le n^{1/40}$ and
$P>9^{-1/16}n^{1/640}$. The mixed top term and $P^{38}$ are at most
constant multiples of $n^{19/20}$; the coarser $P^{37}$ term is smaller
still. The largest polynomial remainder displayed in (10) comes from
$n/P$, not from the chain or the path count.

## 5. Convert the tower depth to a logarithmic saving

The recurrence for $K_j$ has the exact real solution

$$
\log K_j=16^j\left(\log48+\frac{\log9}{15}\right)
 -\frac{\log9}{15}.
$$

The two inequalities in (1) consequently imply
$\ell=\log_{16}\log n+O(1)$. In particular

$$
\alpha^\ell=\Theta((\log n)^{-c}),\qquad
c=\log_{16}(12/11).
$$

Since $n^{639/640}=o(n/(\log n)^c)$, equation (10) becomes
$Z_u(n)=O(n/(\log n)^c)$ for sufficiently large $n$.
If one retained only the source's $23/24$ contraction, the same direct
division by $K_d$ would give the weaker constant
$c=\log_{16}(24/23)$. The stronger constant uses the summable errors in
(3), not an assumption of an exact $11/12$ contraction at every level.

## 6. The finite-alphabet time transfer has fixed degree

The proof of `uni_exp` uses this actual $Z_u$ for all requirements.
`uniReq_exp` in
[UniMain](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniMain.lean)
sets $V=2^{16Z_u+127}$; the extra factor $16$ and additive $127$ pay the
next tower value $9^{40}(P^{40})^{16}$ as well as the other requirements.
The source's `uniC_cost` in
[UniCost](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniCost.lean)
has the explicit fixed-degree bound

$$
\mathrm{cost}_{\mathrm{count}}(n)
\le C(V+1)^{2408},\qquad C=200(4\cdot4096^{100})^4.
$$

This degree is independent of $n$, $\ell$, and the group counts.
The counting command is the same fixed `uniC UP` for every input.
The driver cost, including its prefix calls, is bounded by
$200(n+1)^3(\mathrm{cost}_{\mathrm{count}}(n)+1)$.
`timeComp_wrapFn` in
[Time](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Time.lean)
squares this cost with constants depending only on that fixed source
program. `factoringInTime_of_timeComp` in
[Simulate/Main](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/Simulate/Main.lean)
then cubes the resulting bound and constructs the finite-alphabet machine.
These are exactly the two bridges used by
[UniFinal.subexp_of_cspec](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniFinal.lean).

Consequently the same constructed machine has time
$\exp(O(Z_u(n)+\log(n+2)))$, giving the rate at the start of the note.
The result holds for the external source's full factoring specification,
not merely the distinct-semiprime promise. It includes the existing
selector paths, multiplier handling, modulus loops, parameter construction,
prefix driver, and finite-alphabet simulation. It does not turn any of
those operations into a polynomial-time primitive, or settle the separate
goal of an unconditional polynomial factoring algorithm.

Merely allowing more contraction levels would not make this paid
certificate polynomial. Requiring its displayed $n/P$ and $P^{38}$
allowances both to be $O(\log n)$ imposes incompatible conditions
$P\ge n/O(\log n)$ and $P\le O((\log n)^{1/38})$. This diagnoses a
limitation of the present upper-bound certificate, not a runtime lower
bound. A polynomial route must also change the aggregate acquisition
bound rather than only accelerate width contraction.
