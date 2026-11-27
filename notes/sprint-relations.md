# Selected relations, public completion, and independent readout

A useful sufficient operation is now precise: acquire a **positive, polynomial-bit annihilator of one fresh uniform element**, with inverse-polynomial probability. Its selection may depend arbitrarily on that element. A public small-prime completion converts sufficiently many of those certificates into full-group annihilators. This removes the need to assume that the selected element remains uniform in the selected kernel, or that the possible output exponents form a small catalog.

The deterministic completion and collision certificates below are Lean-checked. The finite-group counting and halving probabilities are ordinary mathematical proofs here. No polynomial-cost general annihilator-acquisition algorithm is supplied.

## 1. Completion works simultaneously for every selected certificate

Let
\[
G=C_a\times C_b,\qquad 0<a,b<2^n,
\]
and sample a uniform element, represented diagnostically by independent uniform coordinates
\(z\in\{0,\ldots,a-1\}\), \(w\in\{0,\ldots,b-1\}\).
Fix a public integer \(B\ge2\). Call this sample good if
\[
 r\nmid z\quad(r\mid a,\ r>B),\qquad
 r\nmid w\quad(r\mid b,\ r>B),                         \tag{1}
\]
where the quantified \(r\) are primes. The coordinates and component orders are used in the proof, not as algorithm inputs.

For a prime \(r\mid a\), exactly \(a/r\) of the \(a\) coordinates are divisible by \(r\). Thus the probability of losing the full \(r\)-primary part of the element order is exactly \(1/r\). There are at most \(n\) distinct prime divisors in each component. A union bound gives
\[
 \Pr(\text{bad})\le \frac{2n}{B}.                      \tag{2}
\]
The exact diagnostic probability is
\[
 \Pr(\text{good})=
 \prod_{\substack{r\mid a\\r>B}}\left(1-\frac1r\right)
 \prod_{\substack{r\mid b\\r>B}}\left(1-\frac1r\right), \tag{3}
\]
because uniform cyclic coordinates have independent residues at distinct prime divisors; the two component coordinates are independent too. Neither product is needed by the public algorithm.

Suppose an acquisition procedure returns a positive integer \(M\), with a checked certificate \(u^M=1\) for its sampled element. In cyclic coordinates this says \(a\mid zM\) and \(b\mid wM\). On the good event, if \(r>B\) divides \(a\), then \(r\nmid z\), so the full prime power \(r^{v_r(a)}\) must divide \(M\). Primes at most \(B\) all divide \(B!\), and their exponents in \(a\) are at most \(n\). Consequently
\[
             a,b\mid M(B!)^n.                          \tag{4}
\]
The same reasoning applies to **every** positive certified \(M\) for a good sample. No union bound over possible outputs, and no assumption about output entropy, is involved.

The Lean theorem
[`factorial_completes_cyclic_certificate`](../formalization/Wimmelbilder/SmallPrimeCompletion.lean)
proves the componentwise implication
\[
 \begin{gathered}
 a>0,\ M>0,\ a<2^n,\quad a\mid zM,\\
 \forall r\text{ prime},\quad
 r\mid a\ \land\ B<r\Longrightarrow r\nmid z
 \end{gathered}
 \quad\Longrightarrow\quad a\mid M(B!)^n.              \tag{5}
\]
It does not assume the desired large-prime-power divisibility: that is derived by coprime cancellation. The same module separately checks the residual-order and prime-power formulations. It leaves (2), (3), and the group-coordinate interpretation as ordinary proofs.

## 2. Acquisition may select the sample adversarially

Suppose the acquisition procedure succeeds with probability \(\tau\), over the uniform element and any private randomness. Failure, timeout, or an invalid certificate is counted as failure. Its decision may depend on the whole element and any computed history. Nonetheless,
\[
 \Pr(\text{acquired and good})
 \ge \max\left(0,\tau-\frac{2n}{B}\right).             \tag{6}
\]
This is subtraction of a bad-event bound, **not** the unjustified product \(\tau\Pr(\text{good})\). Selected successful samples need not have the unconditional coordinate distribution.

Now take \(N=pq\) with distinct odd primes, \(a=p-1\), \(b=q-1\), and \(n=\operatorname{bitlength}N\). Given a returned certificate, form
\[
                             Q=M(B!)^n.
\]
Use an **independent fresh unit** for readout. First compute its \(Q\)th power and a gcd. A proper gcd is a checked factor; a global identity permits ordinary halving; otherwise return a miss. This identity check is necessary: on an acquired but bad sample, \(Q\) need not annihilate the fresh unit.

On the event in (6), \(Q\) annihilates the entire unit group. For a fresh uniform unit, ordinary halving succeeds with probability at least \(1/2\). To prove this, write
\(\alpha=v_2(p-1)\), \(\beta=v_2(q-1)\). In a cyclic \(2^\alpha\)-group, the two-depth of a uniform element has masses
\[
  \Pr(T=0)=2^{-\alpha},\qquad
  \Pr(T=t)=2^{t-1-\alpha}\quad(1\le t\le\alpha).
\]
The equal-depth probability of the two components is therefore
\[
 \gamma=
 \frac{4^{\min(\alpha,\beta)}+2}{3\,2^{\alpha+\beta}}
 \le\frac12.
\]
For any positive global annihilator, halving factors exactly when the intrinsic depths differ. Hence the complete acquisition/completion/fresh-readout procedure succeeds with probability at least
\[
                 \frac12\max\left(0,\tau-\frac{2n}{B}\right).       \tag{7}
\]

A fresh uniform **negative-Jacobi** unit improves the constant to \(3/4\). If \(\alpha=\beta\), opposite local characters force different two-depths. If \(\alpha<\beta\), the only equal-depth possibility in the negative coset is \(T_p=T_q=\alpha\), whose conditional mass is
\(2^{\alpha-\beta-1}\le1/4\). Interchange the components for the other case. Thus (7) becomes
\[
                 \frac34\max\left(0,\tau-\frac{2n}{B}\right).       \tag{8}
\]
A verified negative-Jacobi anchor maps each fresh uniform unit onto that coset by the two-preimage rule already described in the project. The anchor may be fixed in advance; freshness of the readout input is still required. Raw nonunit proposals yield checked factors rather than being silently discarded.

For example, \(B\ge4n/\tau\) gives success at least \(\tau/4\) in (7), or \(3\tau/8\) in (8). This parameter choice assumes an available lower bound on \(\tau\); an unknown-rate scheduling theorem would be a separate statement.

The original relation is required to be positive. The tautology \(u^0=1\) gives no useful algorithmic certificate. With \(M>0\) and \(B\ge2\), \(Q\) is a positive even integer. Constructing the factorial costs \(B\) elementary integer multiplications, and
\[
 \operatorname{bitlength}Q
 =O\bigl(\operatorname{bitlength}M+nB\log B\bigr).
\]
Binary modular powering, gcds, and halving therefore have polynomial bit cost when \(B\), the certificate length, and the acquisition cost are polynomial in \(n\). No factorization of the factorial or the output exponent is required.

A fixed public filter \(E>0\), chosen before the acquisition sample, causes no difficulty. A certificate \((u^E)^k=1\), \(k>0\), supplies \(M=Ek\). Alternatively one can apply the argument in the two cyclic image groups, then multiply their completed annihilator by \(E\). The image-group formulation can omit prime powers already removed by the filter. It still requires a fresh original uniform unit for acquisition, so that the two filtered images are independent uniform elements of their images.

## 3. What an actual collision table certifies

Fix increasing public exponents \(t_0,\ldots,t_{q-1}\), and acquire the table \(y^{t_i}\), where \(y=u^E\). A global equality at distinct indices gives
\[
              u^{E(t_j-t_i)}=1.
\]
[`filtered_collision_annihilates`](../formalization/Wimmelbilder/CollisionCertificate.lean)
checks this in any left-cancellative monoid. Its companion theorem checks positivity when \(E>0\) and \(t_i<t_j\). Units modulo \(N\) satisfy the cancellation requirement.

Here is an exact acquisition law. Enumerate the candidate differences in a fixed public order \(\Delta_1,\ldots,\Delta_t\). For a cyclic filtered image of order \(H\), put
\[
 q_{H,i}=\frac1H
 \sum_{\substack{d\mid H,\ d\mid\Delta_i\\
                  d\nmid\Delta_j\ (j<i)}}\varphi(d).
                                                               \tag{9}
\]
This is the first local-hit mass. The total local acquisition probability is
\[
 A_H=\frac1H\sum_{\substack{d\mid H\\
                  d\mid\Delta_i\text{ for some }i}}\varphi(d).
\]
For independent uniform images in \(C_{H_p}\times C_{H_q}\), a scan that **stops at the first local hit**, returning a proper gcd on a one-sided hit, has
\[
 \eta=A_{H_p}+A_{H_q}-A_{H_p}A_{H_q},\qquad
 w_i=q_{H_p,i}q_{H_q,i},\qquad
 D=\eta-\sum_iw_i.                                    \tag{10}
\]
Here \(w_i\) is a first-global-hit mass and \(D\) is the immediate proper-factor mass. The product formula for \(w_i\) would be false for an algorithm that ignored earlier one-sided hits and waited merely for its first global equality.

Conditioned on a global first-hit label, each component is uniform on its exact first-hit subset, not generally on the entire annihilator kernel. This is why same-sample readout and independent readout must be distinguished.

For an explicit table, acquiring powers separately costs at most \(O(q\log t_{q-1})\) modular multiplications; adjacent-power sharing can improve that bound for particular exponent sets. Literal pair scanning costs \(O(q^2)\) gcds. These are charged operations. The formulas in (9) are diagnostic descriptions, not factor-free algorithms for evaluating the unknown acquisition probability.

## 4. Catalog concentration: a weaker secondary bridge

Suppose output exponents \(M_i\) belong to a fixed catalog, and let \(w_i\) be the unconditional probability of returning label \(i\) with a valid certificate for a uniform unit. Selection may otherwise be arbitrary. Define
\[
 \kappa_{\ell,i}=\frac{\gcd(M_i,\ell-1)}{\ell-1}.
\]
Event containment alone implies \(w_i\le\kappa_{p,i}\kappa_{q,i}\). There is no claim of conditional uniformity of the acquired sample.

For any positive even \(M_i\), a fresh ordinary-unit identity/halving readout has success
\[
 s_i=\eta_i-\gamma_i\kappa_{p,i}\kappa_{q,i}
       \ge\eta_i/2,
 \quad\eta_i=\kappa_{p,i}+\kappa_{q,i}-\kappa_{p,i}\kappa_{q,i},
\]
where \(\gamma_i\le1/2\) is the same depth formula, now with kernel two-depths \(\min(v_2(M_i),\alpha)\) and \(\min(v_2(M_i),\beta)\), both positive. Thus
\[
 s_i\ge\tfrac12\sqrt{w_i}\ge\tfrac12w_i.
\]
If \(N-1\mid M_i\), a fresh negative-Jacobi unit satisfies the stronger \(s_i\ge3\eta_i/4\). For completeness, let \(\alpha\le\beta\). Then \(v_2(M_i)\ge\alpha\), so the smaller-depth identity event is independent of its local character. Conditioning the two characters to be opposite therefore leaves the union-of-identities probability \(\eta_i\) unchanged. If \(\alpha=\beta\), global halving cannot miss. Otherwise its negative-coset miss mass is
\[
 \mu_i=\frac{2^{\alpha-\beta-1}}{R_{p,i}R_{q,i}},
\]
where \(R_{\ell,i}\) is the odd part of the residual image order. The smaller-depth image order is odd, so \(\eta_i\ge1/R_{p,i}\), and \(\mu_i\le\eta_i/4\).

Writing \(\tau=\sum_iw_i\), acquisition followed by independent readout consequently has success at least
\[
 c\sum_i w_i^{3/2}\ge c\tau^{3/2}/\sqrt t,
 \quad\text{and also}\quad
 c\sum_iw_i^2\ge c\tau^2/t,                            \tag{11}
\]
with \(c=1/2\) ordinarily, or \(c=3/4\) for the stated negative-Jacobi setup. Immediate proper exits add to these bounds.

The rational weighted-sum and Cauchy steps in (11) are checked in `relation_collision_mass_bound` and `relation_catalog_transfer`. The arithmetic bounds on \(s_i\), and their probability interpretation, are ordinary proofs above. The quantity \(\sum_iw_i^2\) is exactly the probability that two independent acquisitions both succeed and return the same labeled exponent.

An explicitly represented polynomial-size public catalog can be simplified further: compute \(L=\operatorname{lcm}_iM_i\) directly. Its bit length is at most the sum of the catalog exponent lengths. Every successful acquisition lies in \(\ker L\); hence
\(\tau\le\kappa_p(L)\kappa_q(L)\), and a fresh fixed-\(L\) readout already succeeds with probability at least \(c(2\sqrt\tau-\tau)\). In that setting, relation selection is unnecessary. This is the existing public-lcm mechanism, not a new input class.

Output concentration is relevant when possible exponents form a large implicit family that cannot be compiled within the claimed budget. But the small-prime completion in Sections 1–2 is stronger: it removes the concentration condition entirely. The unresolved task is acquiring positive polynomial-bit certificates with sufficient unconditional probability and paid polynomial work.

## 5. Verification boundary

Both new Lean modules compile against the pinned toolchain and dependencies, without proof placeholders, custom axioms, or `native_decide`. They formalize deterministic divisibility/cancellation and a finite rational inequality, not the cyclic uniformity or halving probability arguments.

A bounded independent check additionally enumerated all cyclic-coordinate pairs for \(1\le a,b\le16\) and \(B\in\{2,3,5\}\): 768 models and 55,488 element pairs. It verified (3) and the completion implication using the minimal sampled annihilator. These checks are finite diagnostics; the general claims rest on the proofs above.
