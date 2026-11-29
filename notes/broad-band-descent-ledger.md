# Complete descent cost with broad-band private shapes

The acquired broad-parent pool and near-$k$ product count give
a fixed recursive factoring algorithm with expected bit work

$$
 L_N[1/3,C_{\rm broad}],\qquad
 C_{\rm broad}=\frac{83120/3}{1-1471^{-1/3}},\qquad
                    30377<C_{\rm broad}<30378.
$$

This improves the complete leading constant from
$C_{4504}=9120/(1-2^{-1/3})>44207$. The change is an actual
enlargement of the accepted private shapes and a smaller paid
attempt cap. It retains the original character certificate
and algebraic square-root reconstruction. No new reader is
substituted, and the one-third growth exponent is unchanged.

The arithmetic inputs are the
[broad rational-parent pool](broad-band-top-parent-pool.md),
the [general odd-input finite count](broad-band-private-shapes.md),
and the [near-$k$ schedule](near-k-band-private-shapes.md).
All three concern the actual source, before private roots
are used in a readout. The analytic parameter estimates remain
those of the [separate-character retuning](rational-character-range-retuning.md).
The complete bookkeeping below uses the pinned November 26,
2026 [source](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9,
and the [smaller-pool ledger](reduced-pool-bootstrap-cost.md).

## 1. The fixed program and its new rational cap

Keep

$$
 \kappa=4504,\quad q_*=4097,\quad b_0=100,\quad
 n=\mathrm{bitlength}(N),\quad m_b=\mathrm{bitlength}(n),
$$

$$
 d=\min\{d\ge3:d\text{ odd},\ d^3m_b\ge n\},\quad
 k=\kappa d,\quad B=2^{100dm_b},\quad J=2^{m_b^2}.
$$

Keep the original $e_0$, cutoff recursion, coefficient windows,
raw field law and accepted-field tests, evaluated at these
constants. Write $Y_0=2^{e_0}$ and
$\Lambda_b=(\log2)dm_b\sim
\Lambda=(\log N)^{1/3}(\log\log N)^{2/3}$.

Compute the near-$k$ integer schedule

$$
 \ell=\mathrm{bitlength}(k),\quad
 z=\lceil k/\ell\rceil,\quad
 m=2\lceil(k+z)/2\rceil,\quad
 t=\lfloor k(e_0+1)/m\rfloor-1,
$$

$$
 H=\lfloor(e_0-t-1)/2\rfloor,\qquad Q=2H+1,\qquad
 \gamma=\frac{Q}{400e_0}.
$$

Here $H$ is the integer band half-width; it does not replace
the source's coefficient-window parameter. Test every guard
in the schedule note, including $m\le2k$, the band endpoint
guards and $e_1<\lceil e_0/4\rceil$. A failed initial guard
uses the existing persistent finite backup.

The executable probability bound is the exact rational number

$$
 p_{\rm broad}=
       \frac{\gamma^{2m}}
        {256\,4^k(mH+1)^2(m!)^2}.
$$

All schedule variables have polynomial bit length.
The factorial and powers have total bit length
$O(k\log n)$; exact division and ceiling operations are
polynomial-bit computations. In particular
$p_{\rm broad}$ is computed without the good-prime sets,
$\omega(N)$, an analytic threshold, or an unknown success
probability.

After the existing canonical shortest-vector computation and
the two coordinate factorizations, accept squarefree absolute
coordinates with at most $2k$ prime factors in
$(2^{\lceil e_0/4\rceil},2Y_0]$. Empty products, unit checks
and proper-factor exits are handled as before.
The program need not test the central-band sum used to
prove the lower bound. Optional square-part removal is not
needed for this theorem.

Let $\mathscr C$ be the original actual column ceiling,
evaluated with the unchanged field pool. Replace the old
private-shape attempt cap by

$$
 R_{\rm broad}
       =\left\lceil\frac{32(\mathscr C+1)}{p_{\rm broad}}\right\rceil.
$$

The top request count in the search and retained-state caps
is now at most $4k$ rather than $2k$. The value of $k$ in
the height definition and cutoff formulas is not doubled.

## 2. Uniform success, including all odd recursive inputs

After the existing classifiers and small-prime preprocessing,
consider any remaining odd non-perfect-power input. It has
at least two distinct prime factors, all above $B$.
The broader pool theorem uses the same raw field slots
and gives simultaneous coverage in every required dyadic
band with probability $1-o(1)$, uniformly in this input.
There is no additional field-selection law.

For every such good pool, the near-$k$ count proves a
conditional shape probability strictly greater than
$2p_{\rm broad}$ for a uniform private unit.
The proof works for all odd $N$: its same-square-class
loss $2^{\omega(N)}$ cancels the corresponding number of
roots of each unit square. Preprocessing pays the required
prime-population inequality without computing $\omega(N)$.

The source's private bit block yields a unit with probability
at least $1/4$ eventually. A counted shape has at most $4k$
good top requests. With the unchanged
$\epsilon_s=1/(16kM_c)$ and $M_c=n+1$, their joint search
failure is at most $4k\epsilon_s\le1/4$.
Thus the existing conservative lower bound
$p_{\rm broad}/8$ for a completed row or a proper factor
continues to hold, conditional on every unsuccessful history
and the fixed good pool.

The expected wait for each further row or factor is therefore
at most $8/p_{\rm broad}$. The displayed $R_{\rm broad}$
retains the original $3/4$ success guarantee for collecting
$\mathscr C+1$ rows or a factor. All public sampler and
certificate caps are recomputed with the new actual counts.
The final private comparison still has conditional factor
probability at least $1/2$. The earlier uniformly conditional
epoch lower bound $1/128$ remains conservative.

No independence between cost and success is used. The pool
precedes the private roots; the enlarged acceptance test
depends on a private root only through its square. All
retained roots therefore keep their full conditional fibers.
Bad shapes and failed top searches consume their actual
attempts and smaller-input calls.

## 3. Everything else remains explicitly priced

The field degrees, coefficient windows and top point box
are unchanged. Every accepted parent is above the original
$Y_1$, so the first child cutoff, all internal levels and
their root-conditioned laws remain the original ones.
The number of levels is unchanged.

The broad-pool argument unions over polynomially many bands;
the existing quasipolynomial pool $J$ already pays for this
without allocating new field slots. Prime-band populations
are used in the proof, not enumerated by the program.

With the old numerical search limits $q_s,r_s$, safe caps are

$$
 T_{\rm search}
       =4kR_{\rm broad}(q_sM_c+1)^{j+2},\qquad
 P_{\rm raw}=T_{\rm search}r_s,
$$

$$
 \mathscr A=4k(\mathscr C+1)(M_c+1)^{j+2}.
$$

They count every search state and proposal, including failed
trees, and every retained atom occurrence. Only the successful
trees contribute to $\mathscr A$, so the proposal exponent
does not enter its height bound.

The column ceiling (F.3), field-discriminant bounds, character
groups, original certificate and reconstruction formulas
(F.4), (F.7)--(F.9) are retained with these actual caps.
In particular the character-prime bit bound still has
logarithmic coefficient $2/3$, and the previously charged
direct arithmetic contribution $28$ is unchanged.
The integral lifting precision still has coefficient $r$
below, not the larger search or proposal coefficient.
Doubling the top occurrence prefactor changes these bit
lengths by at most lower-order terms.

The numerical inputs retain their checked caps

$$
 b_s(N)=\lceil\sqrt{2N}\rceil,\qquad
 b_v(N)=\lceil N^{1/1471}\rceil.
$$

The second cap applies to the actual raw form value, whose
field and point envelopes have not changed. It is not a
cap for an expanded monic norm. Every recursive call also
tests that its integer input is strictly below $N$; zero
and one are handled directly.

There are at most two coordinate calls per private attempt
and at most one raw-value call per point proposal. All such
calls run the same recursively closed algorithm. Sequential
field scans, base processing, state archiving and restoring,
factor-list verification, denominator tests, character work,
coefficient expansion and square-root reconstruction remain
in the full ledger. No polynomial relation oracle or
unpriced algebraic root replaces them.

## 4. The new complete ledger

The exact probability formula has

$$
 \log p_{\rm broad}^{-1}
       =\left(\frac{2\kappa}{3}+o(1)\right)\Lambda_b.
$$

The other acquisition estimates are unchanged. Thus the
safe logarithmic coefficients are

$$
 r=101,\qquad
 s=r+\frac{2\kappa}{3}+10=\frac{9341}{3},\qquad
 v=6q_*+10=24592.
$$

Here $r$ bounds the column, retained-atom and reconstruction
precision counts; $s$ bounds $R_{\rm broad}$ and
$T_{\rm search}$; $v$ bounds $r_s$; and $s+v$ bounds
$P_{\rm raw}$. Computing the exact rational cap adds only
polynomial work. Real asymptotic coefficients need not be
rounded to integers; all executed caps already are integers.

The five direct-work comparisons from (F.9) remain

$$
                    3r,\quad s+v+100,\quad
                    s+v+2r,\quad 28,\quad12r+100.
$$

The largest is $s+v+2r$. With the retained strict slack,

$$
 a_0=s+v+2r+1=\frac{83726}{3},\qquad
 a_1=s+1=\frac{9344}{3},\qquad
 a_2=s+v+1=\frac{83120}{3}.
$$

The last two coefficients price the actual coordinate and
raw-value recursive-call counts, respectively. More precisely,
the complete source bounds have
$\log f_i(N)\le(a_i+o(1))\Lambda(N)$ and give the same
conditional-cost recurrence

$$
 \overline T(N)\le\mathrm{poly}(n)
 \left[f_0(N)+f_1(N)\overline T_{\rm aux}(b_s(N))
                    +f_2(N)\overline T_{\rm aux}(b_v(N))\right].
$$

The expected work of every call is bounded conditional on
its full public history immediately before that call.
Epoch restarts and the outer factor worklist are paid by
the [all-integer bootstrap](recursive-factorization-bootstrap.md).
No averaging over the input or over hypothetical successful
source states is introduced.

## 5. The raw-value recursion now binds

The complete strict-comparison threshold is

$$
 \max\left\{\frac{83726}{3},
       \frac{9344/3}{1-2^{-1/3}},
       \frac{83120/3}{1-1471^{-1/3}}\right\}.
$$

The last term is $C_{\rm broad}$. For $C>83120/3$, its
strict comparison is equivalent to the exact integer
polynomial inequality

$$
                  P(C)=1471(3C-83120)^3-(3C)^3>0.
$$

Direct integer arithmetic gives

$$
 P(30377)=-567094459190<0,\qquad
 P(30378)=208105226320>0.
$$

The other terms lie below 30377. The direct slack there is
$30377-83726/3=7405/3>0$. Also
$2(4/5)^3>1$ implies $2^{-1/3}<4/5$, so the
coordinate-recursion threshold is less than

$$
                       5(9344/3)=46720/3<30377.
$$

Therefore $30377<C_{\rm broad}<30378$, and 30378 is the
least integer strict comparison for this supplied ledger.
The binding term has changed from coordinate recursion
to raw-value recursion.

Every fixed $C>C_{\rm broad}$ closes the recurrence for
this same fixed program, with all guards, capped samplers
and the persistent finite backup. The
[endpoint argument](closed-descent-ledger-constant.md)
then gives $\exp((C_{\rm broad}+o(1))\Lambda(N))$ for that
program by a limit superior; it does not use a zero-slack
induction or an input-dependent tolerance.

All source acquisition, analytic estimates and complete
expected-cost conclusions here are ordinary mathematics.
The finite central-word companion certifies only its
stated counting core. The separate
[BroadBandLedger companion](broad-band-ledger-formalization.md)
checks the cube brackets, the dominating raw-value threshold,
and the exact least-integer equivalence for the three displayed
ledger comparisons. It does not formalize their source
coefficients or the asymptotic recurrence.
The improvement does not formalize
the entire algorithm, change its growth exponent, or
establish optimality among other source constructions.
