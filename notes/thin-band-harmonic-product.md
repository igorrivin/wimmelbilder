# The thin-band product reduces to one singular harmonic sum

Let $N=pq$ with distinct odd primes $p<q$, and suppose the public cutoff satisfies

$$
p\le B<\min(2p,q).
$$

This is the successful promise in the [boundary-binomial reduction](binomial-boundary-factor-reduction.md). Exactly one denominator among $1,\ldots,B$ is a nonunit modulo $N$: it is $p$. This gives a genuine first-order contraction of the normalized product. It does not yet give polynomial acquisition of the remaining harmonic quantity. No numerical computation is asserted.

## 1. An exact first-order identity

A rational number whose reduced denominator is coprime to $N$ has a well-defined residue modulo $N$, obtained by a unit inverse. All rational congruences below use only this domain. In particular, $N/j$ belongs to it for every $1\le j\le B$: if $j\ne p$, its denominator is already a unit, and if $j=p$, it equals the integer $q$.

Set

$$
P_B(X)=\prod_{j=1}^{B}(1-X/j),\qquad
H_B=\sum_{j=1}^{B}\frac1j.
$$

Every product of two or more **distinct** quantities $N/j$ is zero modulo $N$. If none of its denominators is $p$, it has at least two factors of $N$ over a unit denominator. If one is $p$, it is $qN^{r-1}$ over a unit denominator, where $r\ge2$, and again contains $N$. Expanding the finite product therefore gives

$$
\boxed{\quad P_B(N)=1-NH_B\pmod N.\quad}
$$

The normalized product is the integer

$$
P_B(N)=(-1)^B\binom{N-1}{B}.
$$

Consequently the alternating scalar satisfies the exact congruence

$$
\boxed{\quad A_N(B)=1-P_B(N)=NH_B=q\pmod N.\quad}
$$

The last equality follows by writing

$$
NH_B=q+\sum_{\substack{1\le j\le B\\j\ne p}}N/j;
$$

every term in the remaining sum is zero modulo $N$. The proof uses the hidden prime to establish the identity; it does not assume that the evaluator knows which denominator is exceptional.

Equivalently, $B!=pU$ with $\gcd(U,N)=1$. Every elementary-symmetric coefficient of $P_B$ has denominator dividing $B!$, so multiplication by $N$ makes its denominator a unit. Every degree at least two thus vanishes after substitution $X=N$ modulo $N$. This explains why the product's multilinear expansion has a stronger truncation property than its separate power sums.

## 2. What logarithmic truncation can and cannot claim

The formal rational identity is

$$
\log P_B(X)=-\sum_{r\ge1}\frac{X^r}{r}H_B^{(r)},
\qquad H_B^{(r)}=\sum_{j=1}^{B}j^{-r}.
$$

It is valid as a formal power series in $X$. But it is not a termwise small-valuation expansion after setting $X=N$. The exceptional summand in $N^rH_B^{(r)}$ is $q^r$, which is a unit modulo $p$ for every $r$. Dividing by $r$ supplies no increasing $p$-adic valuation; when $p\mid r$, even the denominator may fail to be a unit. Thus one cannot discard large $r$ by asserting that the logarithm's individual terms are divisible by $N$.

The exceptional normalized factor is $1-q$. It is not congruent to one modulo $p$ and can be zero modulo $p$ when $q\equiv1\pmod p$. Hence the factors do not all lie in a common principal-unit logarithm domain comparable to the known dyadic mask-product construction. Discovering prime-component normalizations or a nonunit factor must be paid; a nonunit can supply a factor only through an actually acquired proper gcd.

This does not invalidate formal truncation **before** substitution. Truncate the rational formal logarithm to degree one, exponentiate formally to degree one, and obtain $1-XH_B$. Section 1 proves that this first-degree product truncation is exact after substitution modulo $N$. Its justification is the distinct-denominator structure of the finite product, not vanishing of the separate higher logarithmic terms. The remaining acquisition task is precisely the reciprocal-weight sum $H_B$ with its singular denominator handled correctly.

## 3. The denominator itself is a factor certificate

Write $H_B=a/d$ in lowest terms with $d>0$. Then

$$
\boxed{\quad \gcd(d,N)=p.\quad}
$$

Indeed $H_B=1/p+u/v$ for some integers $u,v$ with $\gcd(v,N)=1$. The numerator $v+pu$ of this expression over $pv$ is nonzero modulo $p$, so exactly one factor $p$ remains in the reduced denominator. No denominator in the sum contains $q$. This proves the displayed gcd without computing the huge rational sum.

The scaled rational $NH_B$ does have a unit denominator and an $O(\log N)$-bit residue. Acquiring that residue also gives the larger factor directly, since it equals $q$. Thus an exact reduced-denominator oracle for $H_B$, or a denominator-aware modular oracle for $NH_B$, would both solve this promised factor problem. The identity does not supply either oracle.

The existing fixed-dimensional polynomial-weight counting interface does not acquire reciprocal weights automatically. Over $\mathbb Q$, any polynomial $R(X)$ agreeing with $1/j$ at all $j=1,\ldots,B$ has degree at least $B-1$: otherwise $XR(X)-1$ would have degree at most $B-1$ and $B$ distinct roots, hence would vanish identically, contradicting its constant term. Consequently replacing reciprocal weights by polynomial interpolation requires degree at least $B-1$. A theorem polynomial in the weight degree then gives no polynomial-in-$\log B$ bound through this substitution. This is a limitation of that interpolation route, not of every possible rational-weight algorithm.

## 4. Paid implementations and the precise missing primitive

There is an exact division-free two-state transfer. If $E=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$, then $E^2=0$ and

$$
\prod_{j=1}^{B}(jI+E)=D_B I+S_B E,
\qquad D_B=B!,\quad S_B=B!H_B\in\mathbb Z.
$$

Two blocks merge by $(D_1,S_1)(D_2,S_2)=(D_1D_2,D_1S_2+S_1D_2)$. Thus the transfer dimension is genuinely constant. For the shared block polynomial $Q_m(X)=\prod_{i=1}^{m}(X+i)$, its two entries are exactly $Q_m(X)$ and $Q'_m(X)$. Acquiring both by the [paid monic block evaluator](binomial-factorial-block-acquisition.md) has the same $\widetilde O((\sqrt B+1)\log N+\mathrm{poly}(\log N))$ classical bound, with all degree-sized data charged. Constant matrix dimension does not make a product of varying coefficients a logarithmic-length computation. On the thin band $D_B$ is nonunit; the quotient $NS_B/D_B$ cannot be recovered by modular division, while the acquired proper gcd of $D_B$ already returns $p$.

A direct factor-or-value implementation tests denominators in increasing order. Unit denominators can be inverted; the first nonunit is $p$ and its gcd with $N$ is a proper factor. On this promise it finishes after $p\le B$ tests, costing $O(B\,\mathrm{poly}(\log N))$ with ordinary gcd/modular arithmetic. The product-to-harmonic identity does not reduce the number of those tests.

Alternatively, literal common-denominator arithmetic can use $B!$ and an integer numerator for $H_B$. That explicit denominator has $\Theta(B\log B)$ bits. A balanced expression tree reduces depth, but does not make that chosen integer state polynomial in $\log B$. Modular block-product methods may do better and require their own paid analysis; this note asserts no lower bound for them or for a compressed rational representation.

The specific new primitive suggested here is to acquire

$$
\left[N\sum_{j=1}^{B}\frac1j\right]\bmod N
$$

on the thin-band promise, returning either its exact unit-denominator residue or a verified proper gcd when the representation encounters a nonunit. It must avoid scanning the exceptional denominator or explicitly manufacturing the common denominator. A polynomial expected acquisition theorem for this primitive would suffice through the already established fair pool of public cutoffs. The ordinary logarithm and fixed-degree moment algorithms do not presently prove that theorem. What is gained here is the exact removal of all higher multilinear product terms, together with an explicit description of the singular information that remains.
