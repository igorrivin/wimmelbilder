# A recursive bootstrap from square classes to the one-third scale

There is an actual recursive operation behind the proposed bootstrap.
Use the multilevel relation epoch in the 26 November 2026 manuscript
[*Provable Integer Factorization via Multilevel Descent: Approaching
Heuristic Bounds*](https://crypto.sjtu.edu.cn/factoring.pdf), with the
conservative tail repair below, and supply its auxiliary factorizations
by our [quadratic-order algorithm](quadratic-order-general-inputs.md).
One application changes an $L_N[1/2,c]$ bound to
$L_N[1/2,c/\sqrt2]$. Closing the recursion gives

$$
 \mathbb E T_N\le
 \exp\!\left((10^{13}+o(1))
          (\log N)^{1/3}(\log\log N)^{2/3}\right).
$$

This uses the external manuscript's arithmetic construction and explicit
costs. It is not a new bound attributed to this repository. Our contribution
here is to check the inputs used in the composition, repair an intermediate
normalization estimate, extend our starting factorer to all recursive
inputs, and make the bootstrap and its remaining scale explicit. These
are ordinary proofs. The Lean library checks finite algebraic components,
not the analytic descent theorem or the complete displayed complexity.

The inspected primary PDF has SHA-256
`2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9`.
The [concentration review](multilevel-concentration-input-review.md)
records the source ranges and the exact local repair. No numerical run
or implemented full descent engine is asserted here.

## 1. The acquired operation on a complete factorer

Let $A$ be a fixed correct algorithm for complete integer factorization.
Each invocation gets fresh random bits and runs to completion. We can
require termination on every random tape: our starting algorithm has a
stepwise trial-division backup, with only a constant expected-work factor.
Canonicalize the returned prime lists and keep auxiliary coins and
scratch state separate. The epoch uses only these exact lists, so its
arithmetic transcript does not depend on the factorer's internal choices.
Canonicalization and copying cost polynomial output work.

Write

$$
 \Lambda(N)=(\log N)^{1/3}(\log\log N)^{2/3},
 \qquad
 \Psi(N)=\sqrt{\log N\log\log N}.
$$

The external epoch is a public finite algorithm, not a relation-count
oracle. It samples its coefficient windows, tests the actual candidate
points, calls $A$ to factor the tested integers, follows the bounded
descent trees, computes a binary dependence and verifies a second square
root. The first square roots are retained independently until that final
verification. The construction uses polynomial values and ordinary prime
factor lists; neither a class-group oracle nor a factorization of a field
discriminant is supplied.

For every sufficiently large admitted input $N$, its two kinds of
auxiliary input satisfy

$$
 m\le b_s(N)=\lceil\sqrt{2N}\rceil,
 \qquad\text{or}\qquad
 m\le b_v(N)=\lceil N^{10^{-6}}\rceil,
 \qquad 2\le m<N.
$$

The second bound applies to the raw polynomial value, not to a larger
monic norm. Direct work is bounded by $f_0(N)$ and the two call counts
by $f_1(N),f_2(N)$, with

$$
 \log f_i(N)\le(a_i+o(1))\Lambda(N),
$$

$$
 a_0=1\,030\,992\,164\,870,\qquad
 a_1=25\,789\,803\,908,\qquad
 a_2=51\,559\,607\,694.
$$

These are deliberately conservative analytic bounds on full bit work.
They include the source's finite-field routines, field pool access,
failed trees, stored occurrences, coefficient precision and reconstruction.
When bounding a whole outer factorization tree, replace each $f_i$ by
its nondecreasing upper envelope over smaller inputs. Its displayed
leading coefficient is unchanged. This envelope is used only in the
proof; the program executes the original finite caps.
An epoch succeeds with conditional probability at least $p_0=1/128$,
uniformly over its preceding history. All auxiliary factorizations must
be correct; their running times need not be independent of their outputs.

Let $\overline T_A(x)=\max_{2\le m\le x}\mathbb E T_A(m)$. Conditioning
immediately before each call makes its input fixed, so the tower property
and the deterministic call ceilings give

$$
 \mathbb E[W_{\mathrm{epoch}}\mid\text{past}]
 \le C\left(f_0(N)+f_1(N)\overline T_A(b_s(N))
                        +f_2(N)\overline T_A(b_v(N))\right).
$$

Unused call positions contribute zero. A fresh failed epoch is discarded.
The probability of reaching epoch $j$ is at most $(1-p_0)^{j-1}$.
Summing the conditional cost above over reached epochs pays for retries
without multiplying separate cost and success expectations. Preprocessing,
verification and the at most $2\,\mathrm{bitlength}(N)-1$ nodes of the
outer factorization tree contribute only a polynomial factor. Thus the
complete transformed factorer satisfies

$$
 \overline T_{\mathcal B(A)}(N)
 \le \mathrm{poly}(n)\left(
 f_0(N)+f_1(N)\overline T_A(b_s(N))
                  +f_2(N)\overline T_A(b_v(N))\right)
$$

eventually, after enlarging the bound for finitely many smaller inputs.
The finite input guard and persistent backup are part of the program.
No asymptotic threshold needs to be supplied to it as an oracle.

## 2. Why one round reduces the square-root coefficient

Suppose $\overline T_A(N)\le\exp((c+o(1))\Psi(N))$ for a fixed $c>0$.
Then

$$
 \frac{\Lambda(N)}{\Psi(N)}\longrightarrow0,
 \qquad
 \frac{\Psi(b_s(N))}{\Psi(N)}\longrightarrow2^{-1/2},
 \qquad
 \frac{\Psi(b_v(N))}{\Psi(N)}\longrightarrow10^{-3}.
$$

All direct epoch work and call-count factors disappear on the
$\Psi(N)$ scale. The shape-coordinate calls dominate, giving

$$
 \overline T_{\mathcal B(A)}(N)
       \le\exp((c/\sqrt2+o(1))\Psi(N)).
$$

For every fixed integer $r\ge0$, iterating this actual operation from
the coefficient-one class factorer therefore yields

$$
 \overline T_{\mathcal B^r(A_0)}(N)
       \le\exp((2^{-r/2}+o_r(1))\Psi(N)).
$$

The call multiplicities have already been charged in the functions
$f_i$. This is a complete-algorithm recursion; it does not require
transplanting the external polynomial distribution into our quadratic
class sampler.

Fixed-$r$ asymptotics alone do not justify substituting $r=r(N)$.
The next argument supplies the uniform bound needed to close the recursion.

## 3. Closing the recursion uniformly

Use the same factoring procedure on every strictly smaller auxiliary
input. Finite caps on the local searches and a persistent trial-divisor
counter give termination on every random tape by induction on the
input integer. Each auxiliary call terminates before the parent resumes.
The direct caps include exact fair-bit sampling of finite intervals,
as specified after (E.24); a sampling timeout rejects the epoch.
The probability analysis couples this bounded execution to the ideal
draws, without conditioning the ideal law on absence of timeout.
The counter advances after failed finite epochs; at most $\lfloor\sqrt N\rfloor$
such advances are needed at a composite input. Only the finitely many
sizes failing the source's computable size guards use the starting
factorer with its stepwise backup. On large inputs, even factors,
perfect powers and small prime factors are handled by the source's
preprocessing, followed by this same recursive procedure on the smaller
factors or power base. There is no infinite exceptional family sent
back to the square-root-scale algorithm.

For expected work, use a public nondecreasing discretization
$\phi(N)\sim\Lambda(N)$ and the comparison function
$E_C(N)=\exp(C\phi(N))$. The two child scales obey

$$
 \frac{\phi(b_s(N))}{\phi(N)}\longrightarrow2^{-1/3},
 \qquad
 \frac{\phi(b_v(N))}{\phi(N)}\longrightarrow10^{-2}.
$$

Consequently all epoch terms have strictly smaller leading exponent
than $C\phi(N)$ when

$$
 C>\max\left\{a_0,
       \frac{a_1}{1-2^{-1/3}},
       \frac{a_2}{1-10^{-2}}\right\}.
$$

The source's choice $C=10^{13}$ satisfies these inequalities with
positive slack. Choose that slack first. There is a fixed threshold
$N_0$, independent of any induction constant, above which the sum of
the epoch terms, restarts and polynomial overhead, after factoring out
a trial induction constant $A_*\ge1$, is at most
$\exp((C-\eta)\phi(N))$ for some fixed $\eta>0$.

Now choose $A_*\ge1$ large enough to bound both complete work by
$A_*E_C(m)$ and local split work by
$A_*\exp((C-\eta)\phi(m))$ on every input $m<N_0$.
This is possible because the finite fallback terminates on every tape
and has a finite mean. Assuming
$\overline T(m)\le A_*E_C(m)$ for every $m<N$, the conditional call
bound controls each local split. Here a local split includes all its
complete auxiliary factorizations but excludes the subsequent outer
calls on the two proper factors. Those outer calls form a tree with at
most $2n-1$ nodes; each node's auxiliary inputs are strictly below $N$
and therefore covered by the same induction hypothesis. This polynomial
node count is absorbed by the exponential slack. The finitely many
small outer nodes obey the separately chosen local bound, so no
large-input success estimate is applied to them. This closes strong
induction and establishes the
displayed $L_N[1/3,10^{13}]$ expected bound for one fixed program.

The starting class algorithm is useful both as an independently acquired
general-input factorer and as a total fallback. The one-third bound is
supplied by the imported multilevel construction with its complete
arithmetic proof and costs, rather than by declaring a factorization
call free.

## 4. The arithmetic proof inputs and the local repair

The external construction needs two estimates under one shared random
polynomial: concentration of the available relations, and a second
moment for the density of child requests. The latter controls the
distribution selected by earlier relations. Their finite composition is

$$
 \delta_i\le\varepsilon_i+4M_iK_i\sqrt{\delta_{i+1}},
 \qquad \delta_j=0.
$$

Here $M_i$ counts children, $K_i$ is the corresponding $L^2$ density
bound, and $\delta_i$ measures the exceptional targets under the actual
comparison law. The source's growing moment makes the concentration
error small enough to survive all the square roots in this recurrence.
These weights are proof objects; the program tests actual candidates.

The source comparisons used in this composition were reviewed as follows.

| Input | Mathematical check |
|---|---|
| Rational supply and initial shapes | Smooth–rough products make the large-sieve coefficients bounded; complete root/cell unions are paid. Coprime same-square-class prime products give distinct quotients and unique shortest vectors. |
| One and two polynomial values | The actual finite coefficient boxes give the required interval and congruence-lattice laws, including root conditioning and distributional errors. |
| Concentration | The primary smooth-number and character estimates apply on the displayed ranges; both conductor factors and the common determinant are retained. The corrected tail bound below suffices. |
| Child incidences | Conditional means stay within the stated deterministic profiles. Their positive band sums preserve the comparison, and the actual request density has the required second moment. |
| Square certification and factor readout | Algebraic roots, precision, sign choices and sampled characters are charged. The retained original roots remain independent on their full fibers after conditioning on the public calculation. |
| Complete work | Raw value bounds, all recursive call occurrences, failed trees, final reconstruction and input induction are included. |

For the intermediate display (C.34), a bounded discarded test contributes
an absolute error. Normalizing by its smooth density requires an extra
$c_{\min}^{-1}$. With the source's notation, a directly justified bound is

$$
 \frac{|\mathbb Ef_P-\mathbb ED_P^U|}{c_P}
 \ll dD^{C_0}\eta+
       \frac{Cd}{c_{\min}}
       \left(z^C U^{-1/\log z}+Uz/X_P+y^{-C_X}\right)
       +\frac{2\epsilon_1}{c_{\min}}.
$$

Here the source's $D$ is $\log N/\log\log N$, not an order
discriminant. Since $c_{\min}\ge e^{-C_\rho\Lambda}$, choosing
$C_U>C_\rho+2$ and retaining the stated $b_0C_X>2C_\rho+20$ makes
the extra factor harmless at the required scale. The
[detailed repair](multilevel-concentration-input-review.md#3-the-finite-proxy-its-moment-range-and-the-tail-repair)
derives each corrected tail term. It preserves the concentration theorem,
the algorithmic exponents and the complete expected bound.

This is a review of the stated mathematical inputs and their composition,
not a kernel verification of the external manuscript. The local Lean
scope remains explicit.

## 5. The next scale

The subsequent [shared-atom S-unit construction](s-unit-relation-readout.md)
replaces the certificate described above and avoids expanded row
products. The bootstrap and its explicit bound remain available.
The [current acquisition cost](algebraic-value-acquisition-scale.md)
comes from the retained algebraic smoothness search; the original
parent balance below records why parameter changes alone did not
improve the earlier epoch.

In bit length $n$, the two acquired bounds have effective degrees

$$
 \exp(O(\Psi(N)))=n^{O(\sqrt{n/\log n})},
 \qquad
 \exp(O(\Lambda(N)))=n^{O((n/\log n)^{1/3})}.
$$

The bootstrap changes the growth rate of the effective degree. Applying
the same operator after reaching the one-third scale pays
$\exp(O(\Lambda(N)))$ again at the parent, so its present estimate
stays on that scale. This is a statement about the acquired cost bound,
not a lower bound on all further constructions.

The next improvement must reduce the whole parent epoch: relation
acquisition, the factor base, field pool, recorded columns and square
certification. Its replacement must preserve the prescribed-parent and
actual-child success laws while bringing direct work and recursive call
multiplicities to $\exp(o(\Lambda(N)))$. A faster relation search alone
does not suffice while the other dimensions retain their present scale.

Sharing conditional relation and child-incidence calculations is a
candidate construction, because their joint distribution is specified.
The positive comparison profiles used in its proof are not yet an
executable compressed evaluator. Repeating recursive substitution alone
does not lower the acquired exponent below one third. The present
completed bootstrap supplies a smaller starting exponent for that task.

The [parent cost balance](multilevel-parent-scale.md) identifies three
retained charges. With $L=\log N$ and $b=\log B$, their logarithmic
budget is

$$
 \max\left\{b,\ d\log(d+1),\
       \frac{L}{db}\log\left(2+\frac{L}{db}\right)\right\}.
$$

Its infimum is $\Theta(L^{1/3}(\log L)^{2/3})$. Thus freeing these
parameters alone does not lower the scale within the retained base,
certificate and uniform-proposal analysis. This directs further work
toward changing those operations; it is not a lower bound for factoring.
