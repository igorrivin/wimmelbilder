# Finite local characters for the acquired square-candidate span

A paid finite collection of residue-field characters improves the
[controlled global-square query](reference-power-gate.md) without
assuming that the characters determine every global squareclass.
Their common kernel contains every genuine square relation. Sampling
there gives an exact, pointwise improvement in the square-hit
probability, with the complete work of acquiring the characters charged.

There is also a certifying learner: with a separating local character
after each nonsquare response, at most $k$ global-square queries recover
the entire kernel on $k$ supplied candidates. This is a query bound.
A uniform polynomial expected cost for acquiring those separating
characters has not been proved here. A bounded search with no witness
is inconclusive. A nonzero character kernel cannot be identified with
the global square kernel without additional certificates.

The [finite Lean companion](local-square-character-formalization.md)
checks four arithmetic claims: denominator reduction, powering on a
finite group, annihilation of an actual selected square product, and
the pair-numerator identity. Field and prime acquisition, matrix
construction, probability, learner termination and all costs below
remain ordinary arguments.

## 1. Actual field and candidate inputs

Use an acquired field $K=\mathbb Q(\alpha)$, with monic irreducible
$F\in\mathbb Z[Y]$ of degree $d$, and supplied power-order units
$A_1,\ldots,A_k\in\mathbb Z[\alpha]$. Each unit and its inverse are
given as expanded integer polynomials of degree less than $d$.

For the current source, $A_j=U_{2j}U_{2j+1}$, $s=2k+1$, and the
[two reference powers](reference-power-gate.md) give either a proper
factor of $N$ or such a field with $\gcd(F'(1),N)=1$. Every nonzero
binary product of the $A_j$ has a nonzero original seed parity.
The source also makes every product totally positive and a square at
the dyadic completion. These last local properties are not required
to construct the odd-prime characters below.

Define the actual linear map and its kernel by

$$
 \Phi:\mathbb F_2^k\longrightarrow K^\times/K^{\times2},
 \qquad b\longmapsto[A^b],\qquad
 H=\ker\Phi,\qquad c=\dim\mathrm{im}\Phi.
$$

Thus $\dim H=k-c$. The integer $c$ is not assumed known. Each
query product $A^b$ uses at most $k$ supplied units, with binary
exponents, so monic reduction has polynomial expanded coefficient
size. The existing [global-square reader](canonical-global-square-readout.md)
tests $A^b$ by factoring $Z^2-A^b$ over the supplied field and acquires
a root when one exists.

## 2. Acquiring actual characters at finitely many primes

Choose a public finite prime menu. A concrete unconditional policy is
to sieve all odd primes $\ell\le B$, where the numerical bound $B$ is
part of the charged input. Alternatively, supplied binary prime labels
may be verified by a proved primality algorithm, with their verification
work and total bit lengths charged.

First compute $\gcd(\ell,N)$. A proper gcd is a factor exit. The
remaining construction uses only primes coprime to $N$. At such a
prime factor the monic reduction $\overline F$ into irreducible
factors, with their multiplicities. Retain each factor $f$ satisfying

$$
                     \gcd(f,\overline {F'})=1
                         \quad\text{in }\mathbb F_\ell[Y].
$$

This is exactly the condition that $f$ have multiplicity one.
If no factor passes, the prime supplies no row. The simpler policy
that skips every prime with $\gcd(\overline F,\overline {F'})\ne1$
is also valid, but unnecessarily discards usable simple factors.
No factorization of the integer discriminant is requested. The
factorwise gcd tests cost polynomial work in $d$, the coefficient
sizes and $\log\ell$.

For each retained factor of degree $e$, form the actual field

$$
              E_{\ell,f}=\mathbb F_\ell[Y]/(f),
                      \qquad |E_{\ell,f}|=\ell^e.
$$

Reducing the supplied polynomial inverse of $A_j$ proves that its
image $a_j$ is nonzero in every such field. Compute

$$
              a_j^{(\ell^e-1)/2}=(-1)^{m_{\ell,f,j}},
                  \qquad m_{\ell,f,j}\in\mathbb F_2.
$$

The exponent has $O(e\log\ell)$ bits. Binary powering therefore
acquires the entire row $m_{\ell,f}$ in polynomial bit work; it
does not enumerate the residue field or compute a discrete logarithm.
For the actual two-reference source, the character can be acquired
directly from its degree-four numerator:

$$
 \chi_{\ell,f}(A_j)=
    \chi_{\ell,f}(q_{2j}(\overline Y)q_{2j+1}(\overline Y)).
$$

Indeed, $F_r$ reduces to two modulo $L$ and modulo every $q_i$.
Thus none of these factors vanishes in $E_{\ell,f}$ when $\ell$
is odd. The omitted denominator $L^4$ is a nonzero square.
This acquires the local rows without expanding the normalized unit
polynomials solely for that purpose. Actual global-square queries
still use their charged expanded representatives.

There are at most $d$ factors at any one prime. Finite-field
factorization has its standard expected polynomial bit cost in
$d,\log\ell$; all its random work is included. Thus a menu of
polynomial total bit size has polynomial expected acquisition cost.
The sieve policy is polynomial in the numerical $B$, not merely
$\log B$.

Each row vanishes on $H$, including when a global square root does
not belong to the power order. Indeed, if $\beta^2=A^b$, then
$\beta$ is integral because $A^b$ is integral. The integral
derivative-multiplier lemma gives

$$
                 F'(\alpha)\beta=T(\alpha),
                \qquad T\in\mathbb Z[Y],\quad\deg T<d.
$$

Writing $V$ for the reduced polynomial representing $A^b$, monic
division gives $F\mid T^2-F'^2V$ in $\mathbb Z[Y]$. In $E_{\ell,f}$
the element $F'$ is invertible by the retained factorwise test, so
$V=(T/F')^2$. It follows that $m_{\ell,f}\cdot b=0$.

This supplies the needed reduction of a possible integral square
root without computing a maximal order or assuming a map from the
whole field to the residue field. At an excluded repeated factor
the argument does not justify the same character claim.

## 3. Exact filtered query law and complete cost

Place the acquired rows in a binary matrix $M$, and compute

$$
                      r=\mathrm{rank}(M),\qquad W=\ker M.
$$

The preceding proof gives $H\subseteq W$, so $r\le c$ and
$\dim W=k-r$. No independence among character rows or prime choices
is required.

If $W=0$, then $H=0$: this field has no nonzero relation in the
candidate span, and the complete trial restarts. Otherwise acquire
a basis of $W$ and choose a uniform nonzero vector in it. Uniform
binary coordinates with rejection of the zero vector use at most
two draws on average. Conditional on the entire public field,
character menu, factorization outputs and resulting matrix, the exact
probability of a global square is

$$
             \Pr(A^b\in K^{\times2}\mid K,A_1,\ldots,A_k,M)
                  =\frac{2^{k-c}-1}{2^{k-r}-1}.
$$

Equivalently, with $w=k-r$ and $\delta=c-r$, it is
$(2^{w-\delta}-1)/(2^w-1)$. The relation-existence condition
$H\ne0$ is exactly $\delta<w$.

This is at least the unfiltered probability
$(2^{k-c}-1)/(2^k-1)$, with equality permitted. If $H\ne0$ and
$c-r\le C$, it is at least $2^{-C-1}$. The measured character rank
therefore changes the remaining quantitative target from $c$ to the
unmeasured residual $c-r$; it does not itself prove that this residual
is small or that $H\ne0$.

For the current source, all prime choices, character computations
and query-vector choices use public data and independent public
coins. They preserve the full original private-root fibers.
A returned global root has the acquired legal modular readout, and
comparison with the saved seed-root product factors $N$ with
conditional probability exactly $1/2$.

Define $\theta_{\mathrm{loc}}$ as the expectation of the displayed
ratio on branches acquiring a field and a nonzero $W$, and zero on
earlier factor exits or $W=0$. Let $\rho_{\mathrm{fac}}$ count proper
factor exits before this query, including any from the prime menu.
For a uniform history-conditional complete expected trial cost
$\mu_{\mathrm{loc}}$, and corresponding uniform lower bounds on
these scores, fresh restarts give, when the denominator is positive,

$$
 \mathbb E T_N\le
 \frac{\mu_{\mathrm{loc}}}
      {\rho_{\mathrm{fac}}+\theta_{\mathrm{loc}}/2}.
$$

All failed square tests, discarded primes, field construction, matrix
work and character acquisition are included in $\mu_{\mathrm{loc}}$.
With a finite polynomial-cost menu there is at most one global query per
complete trial. If a joint probability at least $\rho$ reaches the
query with $H\ne0$ and $c-r\le C$, its contribution alone gives
expected work at most $2^{C+2}\mu_{\mathrm{loc}}/\rho$.

On branches without a new prime-menu factor exit, the improvement in
the conditional square-hit probability is pointwise. On a prime-menu
factor exit success is already certain. Thus adding the finite filter
cannot decrease the complete trial's success probability under the
same raw source law, although it increases its charged work.
There is no assertion that the new mean work divided by success is
automatically smaller.

## 4. A certifying learner with at most k square queries

The following finite procedure separates exact certification from
the cost of obtaining local witnesses. Maintain binary subspaces

$$
                           S\subseteq H\subseteq W,
                    \qquad S=0,\quad W=\mathbb F_2^k
                         \text{ initially}.
$$

For each basis vector of $S$, retain an actual global square-root
certificate. Character rows define $W$. If $S\ne W$, choose
$b\in W\setminus S$ by binary linear algebra and perform one global
square query.

* If $A^b$ is square, add $b$ to $S$ and retain the acquired root.
  Every combination in the enlarged $S$ is a square.
* If it is nonsquare, acquire a good-prime character row $m$ with
  $m\cdot b=1$ and replace $W$ by $W\cap\ker m$.
  This row vanishes on $H$ and on $S$, and decreases $\dim W$
  by exactly one.

In either case $\dim W-\dim S$ decreases by one. Consequently the
procedure finishes after exactly $k$ updates when started with no
rows, or at most $k$ updates with existing rows or square certificates.
It uses at most $k$ global queries and at most $c$ newly acquired
separating characters. Upon termination, $S=W=H$, so it returns the
complete kernel with square-root certificates and the exact rank
$c=k-\dim S$.

These statements do not assume that the supplied candidates are
independent as elements of $K^\times$. Every queried exponent is
binary, including after changes of basis, so no large numerical
exponent or exponentially expanded product is hidden in the query
count. The procedure can instead stop at the first nonzero verified
square if only one factoring readout is required.

Alternatively, keep the learning phase entirely public and defer all
private-root comparisons until it stops. If the acquired space $S$
has dimension $h>0$, its basis gives $h$ independent original seed
parities, with actual public square roots. Their corrected private
products are jointly independent uniform roots of one. The batch
factor probability is therefore $1-2^{-h}$, by the existing
[unimodular root-fiber argument](saturated-seed-relation-basis.md).
This readout uses the dimension actually acquired; it supplies no
additional square vectors or separator-acquisition bound.

A separator for a specified nonsquare exists among odd good primes:
apply Chebotarev to $K(\sqrt{A^b})/K$ and omit the finitely many bad
primes. This existence statement is not a polynomial expected
witness-acquisition bound. A bounded prime search that finds none
must be recorded as an unresolved witness request, not as a proof
that $A^b$ is square or that $W=H$.

## 5. What unconditional prime estimates currently pay

The supplied controlled fields have odd degree. Every product $A^b$
has norm one. A rational squareclass in an odd-degree field is fixed
by taking the norm, so a nonsquare product here cannot have a
rational squareclass. If $K(\sqrt{A^b})$ contained a quadratic
subfield $E/\mathbb Q$, oddness would give $K\cap E=\mathbb Q$ and
$K(\sqrt{A^b})=KE$, making its class rational. Thus this quadratic
extension has no quadratic subfield over $\mathbb Q$.

This does not make the known unconditional varying-degree witness
bound polynomial. The primary
[Lagarias--Odlyzko estimate](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko-dyslexic.pdf),
Theorem 1.3, includes a possible exceptional-zero term.
[Stark's Lemma 8](https://doi.org/10.1007/BF01405166) gives, without
normality over $\mathbb Q$, the zero-free gap involving
$4(2d)!\log|\mathrm{Disc}(K(\sqrt{A^b}))|$.
The reviewed descent's explicit implementation in
[Appendix E.2](https://crypto.sjtu.edu.cn/factoring.pdf) consequently
uses prime bit length with a factor $(2d)!$. The same distinction is
already recorded in the
[S-unit replacement](s-unit-relation-readout.md).

These are effective unconditional estimates, but the factorial is
not polynomial in the varying field degree. In the present source
$d=4k+5$ or $4k+7$, so this generic witness bound does not improve
the worst-case exponential search over the $k$ parity directions.
It is not a lower bound against a better witness algorithm, and no
claim about nonexistence of a polynomial algorithm is made.

The finite filter in Sections 2--3 is unconditional with its full
numerical prime budget charged. The learner in Section 4 has an
exact finite query count and verifiable stopping condition. The
remaining task for a polynomial full-rank algorithm is a uniform
polynomial expected separator-acquisition bound for these actual
fields, or another acquired operation supplying the missing
characters. Neither local square eligibility nor counting prime
labels alone establishes that bound.

## 6. Adaptive new rows and a charged progress bound

A local row need not separate the currently queried nonsquare.
Maintain $S\subseteq H\subseteq W$ as above and, after a nonsquare
query, retain its vector $b\in W\setminus H$ as pending.
Accept any valid character row that is nonzero on $W$ and intersect
$W$ with its kernel. If $b$ survives, keep it pending; only after it
is eliminated issue another global query. Thus previously known
nonsquares are not queried repeatedly. Reusing a completed fixed
prime menu supplies no new rows: all its rows already vanish on $W$.

An attempt includes any newly needed global query and the actual
public work trying to acquire new character rows. A square response
adds one dimension to $S$. Otherwise each independent new row removes
one dimension from $W$. A failed character search changes neither.
Writing

$$
                         \Psi=\dim W-\dim S,
$$

the actual progress $D$ is the decrease of $\Psi$ in the attempt.
It is a nonnegative integer. The pending-vector rule still permits
at most $k$ global queries: each nonsquare query is followed by at
least one character-rank increase before the next query, while each
square query increases $\dim S$.

Here is a sufficient quantitative premise, not a claimed law for the
current source. Fix an integer $B\ge1$. At every active history of
the chosen procedure suppose its complete attempt cost $T$ satisfies

$$
               \mathbb E[T\mid\mathcal F]
                    \le B\,\mathbb E[D\mid\mathcal F].
$$

Every unsuccessful prime proposal, primality test, polynomial
factorization, character computation, square query and matrix update
belongs to $T$. Require at least one unit of work per active attempt.
For example, a complete conditional mean cost at most $\kappa$ and
a conditional probability at least $\varepsilon$ of positive
verified progress imply this premise with
$B\ge\kappa/\varepsilon$. No independence between cost, primes,
progress or earlier outcomes is used.

Apply the inequality to finite prefixes stopped at termination.
The total progress is at most the initial gap $\Psi_0$, so summing
conditional expectations and then taking the monotone limit gives

$$
                       \mathbb E T_{\mathrm{phase}}
                                  \le B\Psi_0.
$$

The unit work charge makes an infinite active run have infinite
work. Finite expected work therefore proves almost-sure termination,
provided the stated conditional premise holds at every active
history. This implication does not follow from the finite query
bound alone.

For first-square stopping, start with $S=0$ and local rank $r_0$.
If $H\ne0$, there can be at most $c-r_0$ further independent
character rows before $W=H$; the next query is necessarily square.
Thus the total progress up to the first square is at most
$c-r_0+1$. Each nonsquare pending vector must have been eliminated
by that stage. If $H=0$, the procedure can instead certify it by
reaching $W=0$.

For a complete source bound, let $\mu_0$ include source acquisition,
the initial finite filter, and a uniform bound for the final modular
readout. A fixed public field state here includes the field, supplied
candidates and completed initial filter $M_0$; all good-event
conditioning below is on that entire state. Thus random initial
menus, and their resulting $r_0$, are included. Suppose the progress
premise holds uniformly over acquired
public fields and their subsequent histories. If acquired fields
with $H\ne0$ have probability at least $\rho$, first-square stopping
and fresh source restarts give

$$
                   \mathbb E T_N
                      \le\frac{2(\mu_0+kB)}{\rho}.
$$

Earlier factor exits only improve this bound. The source probability
of a nonzero global kernel is still required; character learning
does not create one.

There is also a version requiring a progress law only on good fields.
Let a fixed public-field event have probability at least $\rho$.
For every field in that event, require both

$$
                 c-r_0\le C<k-r_0
$$

and the same conditional cost/progress premise at every history
given that fixed field. The inequality on $C$ implies $H\ne0$.
The first-square phase then has conditional expected work at most
$B(C+1)$. Run it with a deterministic work cap $2B(C+1)$ on
every field, stopping without a claim if the cap is reached.
Markov's inequality gives at least one-half completion probability
on each good field. The completed square readout has an additional
conditional factor probability one-half, so

$$
              \mathbb E T_N
                 \le\frac{4\bigl(\mu_0+2B(C+1)\bigr)}{\rho}.
$$

The cap charges bad fields as well. Conditioning on a favorable
event cannot silently transfer a progress estimate proved only
without that conditioning: the displayed premise is explicitly
required for the subsequent histories of each fixed good field.
This theorem identifies the actual conditional rank-growth estimate
that would improve the complete source cost. It does not supply
that estimate or an independent-prime model.
