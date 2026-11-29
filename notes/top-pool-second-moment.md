# A smaller field pool from the actual top-count second moment

The multilevel construction's field pool can be reduced from
$\exp(\Theta(\Lambda))$ slots to an explicit pool with
$\log J=o(\Lambda)$, while retaining its top-parent coverage and
private-root law. The improvement uses a stronger second-moment bound
for the actual top relation count. It does not change the point source
or assume independence of values within one field.

The source is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf), pinned
in the [recursive bootstrap review](recursive-factorization-bootstrap.md).
We use the unconditioned part of its two-point proof and the ordinary
smooth-indicator part of its progression estimate. The resulting cost
improvement is recorded separately in
[the reduced-pool recurrence](reduced-pool-bootstrap-cost.md).

## 1. The same top count and reference law

Retain all the source's integer scales and constants. Write
$n=\mathrm{bitlength}(N)$, $m_b=\mathrm{bitlength}(n)$,
$D=\log N/\log\log N$ and
$\Lambda=(\log N)^{1/3}(\log\log N)^{2/3}$.
Fix a rational environment $g$ in its common good event
$\mathcal G$. For each admissible top prime $p\in(Y_0,2Y_0]$,
let $\mathcal A_p(g)$ be its actual primitive rationally eligible
point set. Under the original raw coefficient law $\nu_g$, put

$$
 X_P(F)=\mathbf1_{\{0<|F(P)|\in\mathcal S_y\}},
 \qquad Z_p(F)=\sum_{P\in\mathcal A_p(g)}X_P(F),
 \qquad \tau_p(g)=\mathbb E_{\nu_g}Z_p,
 \qquad y=Y_1.
$$

No field has yet been accepted, rejected or selected by its values.
All expectations in the next two sections use this raw law.

The one-point estimates and Proposition B.13 give, uniformly in
$g,p,P$,

$$
 a_P:=\mathbb E_{\nu_g}X_P\asymp c_P,
 \qquad c_P=\widehat\rho(2X_P^{\rm raw},y)\asymp c_0,
 \qquad c_0=\widehat\rho(2X_0,y),
$$

$$
 \tau_p\asymp
       \frac{V_0^2\rho_p c_0}{p\log B}.
$$

Here $\widehat\rho(x,y)=\Psi(x,y)/x$. These are actual expectations,
not a newly assumed density. In particular $\tau_p\ge\exp(\Lambda)$ eventually
uniformly: $V_0=Y_0^6$, $p\le2Y_0$, the densities have logarithmic
loss $O(\Lambda)$, and $\log Y_0/\Lambda\to\infty$.

## 2. The unconditioned two-point estimate

For distinct points $P_1,P_2\in\mathcal A_p(g)$, primitiveness and
positive denominator normalization imply
$\Delta=|\det(P_1,P_2)|>0$. The points satisfy the source's (B.23),
including $\gcd(N,G(P_j))=1$. Indeed their rational values are a
top prime times a smooth integer, all coprime to $N$ after preprocessing.

Lemma B.4 is stated under a prime-root condition. We do not substitute
one for that prime in the statement. Its proof first constructs the
**unconditioned** value law, before imposing or dividing by any root.
At that stage it gives a mixture of uniform laws on

$$
 W\cap\{(z_1,z_2)\in(2\mathbb Z+1)^2:
                  z_1\equiv\eta z_2\pmod K\},
 \qquad K=2\Delta,\quad\gcd(\eta,K)=1.
$$

The window $W$ is a translated parallelogram. With

$$
 s_j=h|G(P_j)|b_j^{d-1},\qquad
 X_j=8(d+2)s_j,\qquad \vartheta=b_1b_2/\Delta,
$$

its projection widths are comparable to $s_j$, its area is comparable
to $s_1s_2/\vartheta$, and its longest vertical chord is at least a
constant times $s_2/\vartheta$. The transposed statements hold too.
The total-variation error is at most $C E^{-4}$ at the source windows,
where $E=2^{d^2m_b}$ is its coefficient-width parameter. There is no
root-conditioning factor in this error. These claims follow from the
evaluation-lattice quotient and window translations already proved
before the root-division paragraph of Lemma B.4.

Repeat the ordinary smooth-indicator argument of Proposition B.9 and
Corollary B.10 on this raw window. There is no parent-prime band in
the value predicate, hence no exceptional-parent term. For a fixed
large constant $C_X$, take

$$
 T_j=X_jy^{-C_X},\qquad
 \lambda_1=T_1/(Cd),\qquad
 \lambda_2=T_2/(Cd(1+\vartheta)).
$$

The padding conditions are $\lambda_1/2\ge2y$ and
$\lambda_2/K\ge2y$. They are eventually satisfied uniformly:
$K,\vartheta\le C Y_0^{12}$ and the lower bound for $\log X_j$
contains $\log(hM)+6d\log Y_0-O(d)$. Thus its surplus over all
fixed multiples of $\log Y_0$ tends to infinity with $d$. Omitting
root division only increases the available widths.

The ordinary progression estimates contribute factors bounded by

$$
 Q_1=C\log(2y)(CX_1y/\lambda_1)^\gamma,
 \qquad
 Q_2=C\log(2y)(CX_2yK/\lambda_2)^\gamma,
$$

where the sharp saddle estimate gives
$\gamma\ll\log D/\log y$. Since
$\log Y_0/\log y\le Cq_*$ and $q_*$ is fixed, it follows that
$Q_1Q_2\le D^{C_1}$ for a fixed constant $C_1$. The chord-length
padding factors remain bounded; there is no reciprocal-determinant
loss in this argument.

The central-strip errors, including their endpoint terms, are at most
$Cd(y^{-C_X}+1/X_1+1/X_2)$. After division by $c_{P_1}c_{P_2}$,
they tend to zero by the same density lower bound and sufficiently
large fixed $C_X$ used for the ordinary branch of Corollary B.10.
The raw distributional error also obeys

$$
        E^{-4}/(c_{P_1}c_{P_2})
                  \le E^{-4}\exp(O(\Lambda))=o(1).
$$

This proves, for some fixed $C_2$ and all sufficiently large inputs,

$$
 \mathbb E_{\nu_g}[X_{P_1}X_{P_2}]
       \le D^{C_2}a_{P_1}a_{P_2}
       \qquad(P_1\ne P_2),
$$

uniformly over the stated environment and top-parent domain. The
conversion from $c_P$ to $a_P$ uses their uniform one-point comparison.
No rational cell estimate or new concentration theorem is needed:
the pair estimate holds for every nonzero determinant.

## 3. Summing the actual count

Because $X_P^2=X_P$, expansion of the finite double sum gives

$$
 \mathbb E Z_p^2
   =\tau_p+\sum_{P\ne P'}\mathbb E(X_PX_{P'})
   \le\tau_p+D^{C_2}\tau_p^2.
$$

The off-diagonal sum was bounded using $a_P\ge0$; no independence
of points within a field was asserted. Since $\tau_p\ge1$, a fixed
$C_3$ therefore gives

$$
             \mathbb E(Z_p/\tau_p)^2\le D^{C_3}=:K_0.
$$

The original pool proof used the much larger estimate
$\mathbb E(Z_p/\tau_p)^2\le U$, deduced just from
$Z_p\le U\tau_p$. The latter deterministic ceiling remains valid
and will still pay field-rejection losses. It is no longer used to
price the variance.

## 4. Coverage with the smaller explicit pool

Draw the same independent raw field slots conditional on $g$, now with

$$
                         J=2^{m_b^2}.
$$

This is one explicit integer rule, independent of the unspecified
constant $C_3$. It satisfies $K_0/J\to0$ and $\log J=o(\Lambda)$.
It is quasipolynomial in $n$, not polynomial; all its slots are paid.

Use exactly the source's completed-candidate count $D_{p,a}$ and its
field-acceptance indicator $A_a$, where an immediate factor is counted
as success. Define

$$
 T_p=\frac1J\sum_{a=1}^J\frac{Z_{p,a}}{\tau_p},\qquad
 L_p=\frac1J\sum_{a=1}^J
      \frac{(Z_{p,a}-D_{p,a})+(1-A_a)Z_{p,a}}{\tau_p}.
$$

Conditional independence of field slots gives
$\mathrm{Var}(T_p\mid g)\le K_0/J$.
Chebyshev followed by Markov, averaging over the actual top labels,
shows that at most one eighth of them violate
$T_p\in[3/4,5/4]$, except on an event of probability at most
$128K_0/J$. There is no union bound over the number of top primes.

The existing backward good-state estimate and deterministic count
ceiling still give

$$
                 \mathbb E\,\mathrm{avg}_p L_p
                              \le\theta_N+U\rho.
$$

Here $\rho$ bounds rejection without a factor. It has not been
replaced by a variance estimate or assumed independent of the counts.
With failure probability at most $32(\theta_N+U\rho)$, at most
one eighth of the labels have $L_p>1/4$. Thus at least three quarters
of all top labels satisfy the same accepted-pool bounds as before:

$$
 \sum_a A_aD_{p,a}\ge J\tau_p/2,\qquad
 \sum_a A_aZ_{p,a}\le5J\tau_p/4.
$$

Including the environment event, the new failure estimate is

$$
 \epsilon_{\mathcal G}+128K_0/J+32(\theta_N+U\rho)=o(1).
$$

The unchanged bounds $\rho\le(2H+1)^{-1}$,
$H\ge2^{8d^2m_b}$ and $\log U=O(\Lambda)$ absorb the last rejection
term. The backward exceptional measure $\theta_N$ is independent of
the number of sampled field slots and still tends to zero.

All later searches use precisely these pool counts. Their density,
child-completion and rational-shape estimates therefore remain valid.
The pool is fixed before any private root is drawn, so the conditional
private-root argument is unchanged. Finite interval-sampling caps,
character-probe caps and all dimensions are recomputed using this
actual $J$; the old pool cost is not silently retained or discarded.

The reduction is an ordinary arithmetic and probability proof. It
changes the field-pool operation and its complete cost, while retaining
the source's square certificate and reconstruction when invoking the
explicit improved recurrence. It does not rely on assigning a numerical
polynomial degree to the separate Ge/Lenstra–Silverberg readout.

The [finite Lean companion](top-count-second-moment-formalization.md)
expands the actual weighted Boolean count, separates its diagonal,
and derives its second-moment, variance and deviation bounds from
the off-diagonal pair inequalities. The arithmetic inequalities in
Section 2, independence of the field slots, the coverage argument and
the complete cost remain ordinary proofs.
