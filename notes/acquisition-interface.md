# From algebraic power collisions to a positive scalar certificate

The acquisition target is a positive, polynomial-bit exponent $M$ for the **original sampled unit** $u$, with $u^M=1\pmod N$. A low-degree polynomial relation is not enough. This note gives a concrete compiler from characteristic-polynomial collisions, proves its representation bound, and separates that compiler from the still-missing probability of obtaining its input.

The new constructive statement is stronger than taking a determinant when $u$ is a verified eigenvalue rather than the determinant. The finite-cycle core is proved in [PowerPermutationCertificate.lean](../formalization/Wimmelbilder/PowerPermutationCertificate.lean). The spectral and prime-power lifting steps below are ordinary mathematical proofs, not yet formalized there.

## 1. What the norm certificate does give

Let $A$ be a finite free commutative algebra over $R=\mathbb Z/N\mathbb Z$. For a unit $v\in A$, put $u=\operatorname{Norm}_{A/R}(v)\in R^\times$. Suppose $m\ge2$ and an $R$-algebra automorphism $\sigma$ satisfy a **verified** identity

$$
v^m=\sigma(v).
$$

Multiplication by $\sigma(v)$ is conjugate to multiplication by $v$. Taking determinants and using multiplicativity of the norm gives

$$
u^m=\operatorname{Norm}(v^m)=\operatorname{Norm}(\sigma(v))=u,
\qquad u^{m-1}=1. \tag{1}
$$

The same argument applies to a unit matrix $T$ with $T^m=S^{-1}TS$: its determinant has the positive annihilator $m-1$.

This is a sound public certificate interface. For a **fixed** proposed $m$, however, its acceptance event is contained in the cheaper scalar test $u^{m-1}=1$. An algebraic test cannot enlarge that fixed-exponent event. It could still be useful if the acquired algebraic data efficiently selects a suitable input-dependent $m$ from a much larger catalog; that selection needs its own acquisition theorem.

The base must also be tracked. A norm generated from an arbitrary random algebra element is not automatically the original uniformly sampled scalar. One can prescribe a norm: for $r\ge1$, in $R[X]/(X^r-c)$,

$$
\operatorname{Norm}(1+X)=1-(-1)^r c,
$$

so setting $c=(-1)^r(1-u)$ gives norm $u$. Required unit guards and construction costs still apply. This changes the parametrization, not the probability bound in the preceding paragraph.

## 2. A positive compiler from a power-spectrum collision

Let $N\ge2$, let $T$ be an explicitly represented $r\times r$ matrix over $R$, with $r\ge1$, and let $u\in R^\times$ be the sampled scalar. Suppose integers $a>b\ge1$ satisfy the two public checks

$$
\chi_T(u)=0\pmod N,
\qquad \chi_{T^a}(Y)=\chi_{T^b}(Y)\pmod N. \tag{2}
$$

The first check links the sampled scalar to the matrix. It cannot be omitted. Define the explicitly represented positive integer

$$
P_{r,a,b}=\prod_{j=1}^{r}(a^j-b^j). \tag{3}
$$

Then

$$
 u^{P_{r,a,b}}=1\pmod{\operatorname{rad}(N)},\qquad
 \boxed{u^{N P_{r,a,b}}=1\pmod N}. \tag{4}
$$

For squarefree $N$, including a product of two distinct primes, the smaller exponent $P_{r,a,b}$ already suffices. The always-valid public compiler can return $M=NP_{r,a,b}$ and verify the final scalar power without a squarefree certificate or factorization of $N$.

To prove (4), reduce at a prime $\ell\mid N$ and split $\chi_T$ in an algebraic closure. List its roots $\lambda_1,\ldots,\lambda_r$ with multiplicities. The eigenvalues of a matrix power are the corresponding powers of its eigenvalues, including multiplicities: triangularize the matrix and inspect its diagonal. Thus the second identity in (2) provides a permutation $\pi$ satisfying

$$
\lambda_i^a=\lambda_{\pi(i)}^b. \tag{5}
$$

The first identity in (2) puts the nonzero scalar $u\bmod\ell$ among these roots. Its cycle contains no zero root, since $a,b>0$. If that cycle has length $k\le r$, iteration of (5) gives

$$
\lambda_i^{a^k}=\lambda_i^{b^k},\qquad
u^{a^k-b^k}=1\pmod\ell.
$$

The positive exponent $a^k-b^k$ divides (3), proving the first statement of (4). No cycle labels, eigenvalues or local primes are required by the compiler.

For the second statement, write $z=u^P$. At every prime power $\ell^e\mid N$, we have $z=1\pmod\ell$. The elementary binomial induction

$$
w=1\pmod{\ell^j}\ \Longrightarrow\ w^\ell=1\pmod{\ell^{j+1}}
\qquad(j\ge1)
$$

shows $z^{\ell^{e-1}}=1\pmod{\ell^e}$. Since $\ell^{e-1}\mid N$, $z^N=1$ at every prime-power divisor of $N$, proving (4). This includes repeated prime factors and also works at $\ell=2$.

The Lean module proves the iterated relation (5) for an arbitrary index map, the annihilator from any supplied cycle, positivity of (3), its simultaneous coverage of all supplied cycles of lengths at most $r$, and the bound $P_{r,a,b}\le a^{r^2}$. It does not assume an algorithm for finding the eigenvalue permutation.

## 3. Representation and verification costs

Every factor in (3) is positive, and

$$
1\le P_{r,a,b}<a^{r(r+1)/2}\le a^{r^2}.
$$

Thus its bit length is $O(r^2\log a)$, and $NP$ has $O(\log N+r^2\log a)$ bits. Successively form $a^j,b^j$ for $1\le j\le r$ and multiply their positive differences. This constructs the actual integer exponent with polynomial bit work in the explicit dimension $r$, $\log N$ and $\log a$.

In particular, the compiler does **not** form $a^{\operatorname{lcm}(1,\ldots,r)}-b^{\operatorname{lcm}(1,\ldots,r)}$. That single exponent can require exponentially many bits as a function of numerical $r$.

The matrix powers in (2) take $O(r^3\log a)$ ring operations with ordinary matrix multiplication. Characteristic polynomials can be computed without assuming arbitrary pivots are units. For example, first test the scalar denominators $1,\ldots,r$ by gcd. A proper gcd is already a factor. On a composite input with a prime divisor at most $r$, ordinary trial division through $r$ finds such a factor; a small prime input is a separate completed case. Otherwise all these denominators are units, and Newton's identities

$$
c_0=1,\qquad
k c_k=-\sum_{i=1}^k c_{k-i}\operatorname{Tr}(T^i)
\quad(1\le k\le r)
$$

compute the coefficients of $\chi_T$ using safely inverted $k$. Iterative matrix powers and traces cost $O(r^4)$ ring operations per characteristic polynomial. A division-free characteristic-polynomial algorithm is another option. The same checks apply to $T^a,T^b$; Horner evaluation checks $\chi_T(u)=0$.

A practical bounded implementation must preflight the numerical dimension, exponent bit lengths and saved matrix entries, then retain an explicit inconclusive exit on any cap. The concluding power $u^{NP}\pmod N$ is a cheap certificate check at the proved bit bound. This note supplies the mathematical compiler and small exact controls, not a new large numerical benchmark or a proved acquisition probability.

## 4. A complete small certificate-to-factor chain

Take the chosen public arithmetic control

$$
N=91,\qquad u=9,\qquad T=\operatorname{diag}(9,81),\qquad (a,b)=(2,1).
$$

All computations below are modulo 91. The characteristic polynomial is

$$
\chi_T(Y)=Y^2+Y+1,
$$

and squaring swaps the diagonal entries. Both checks in (2) hold. The product is

$$
P=(2-1)(4-1)=3,\qquad 9^3=1.
$$

This is a relation for the sampled scalar, not yet a universal annihilator: $2^3=8\ne1$. In this chosen example, the separate small-prime completion with $B=2$ and bit bound $n=7$ produces $F=3\cdot2^7=384$. A fresh base 2 gives

$$
2^3=8,\qquad 8^2=64,\qquad64^2=1,\qquad\gcd(64-1,91)=7.
$$

This displays the complete arithmetic interface: matrix certificate, positive scalar relation, completion, fresh readout and checked factor. It establishes no lower bound on how often a public procedure finds the matrix certificate. The general completion theorem retains its stated hypotheses in [sprint-relations.md](sprint-relations.md) and [sprint-sources.md](sprint-sources.md).

Two further small controls distinguish the hypotheses:

- At $N=77$, $u=4$ and $T=\operatorname{diag}(4,16,25,9)$, squaring cyclically permutes the entries. Here $\chi_T=Y^4+23Y^3+45Y^2+23Y+1$, $P=315$, and $4^{315}=1$. The determinant is 1, so its norm certificate is trivial; the eigenvalue-linked certificate is genuinely about the nontrivial source 4.
- At $N=25$, $u=6$ and $T=I_2$, the two matrix-power characteristic polynomials agree and $\chi_T(6)=25=0$. But $P=3$ gives $6^3=16\ne1\pmod{25}$, while $6^{25\cdot3}=1$. This checks why the repeated-prime completion in (4) cannot simply be dropped.

Without the source linkage, take $T=I_1$ and an arbitrary sampled unit. The characteristic-polynomial collision always holds, but it says nothing about that unit's order. These controls are reproduced by [power_collision_checks.py](../code/power_collision_checks.py), using literal polynomial multiplication and modular powers; [saved results](../code/results/power-collision-checks.json) retain all outcomes. They are illustrative exact arithmetic, not statistical samples.

## 5. Exact limitations of natural implementations

**Determinant linkage.** If the sampled source is $u=\det T$, equality of the characteristic polynomials in (2) immediately implies $u^a=u^b$, hence $u^{a-b}=1$. This is a stronger and cheaper relation than the general eigenvalue compiler. The larger product (3) adds information only when the sampled scalar has a different verified link, such as $\chi_T(u)=0$.

**A fixed parameter pair.** For fixed $r,a,b$, every accepted unit already satisfies $u^{NP}=1$. Testing that scalar relation directly is cheaper and can only enlarge the acceptance event. A fixed polynomial-sized portfolio of parameter triples can likewise be covered by the product of their explicitly represented exponents. The role of the algebraic data must therefore be to choose useful input-dependent parameters or sources, rather than serve as an unnecessarily strict fixed-exponent gate.

More sharply, fix public $a>b\ge1$ and a dimension cap $R$. A sample-dependent matrix of any dimension $r\le R$ still has $P_{r,a,b}\mid P_{R,a,b}$. On a distinct semiprime $N=pq$, every accepted unit therefore belongs to the same fixed kernel. For a fresh uniform unit,

$$
\Pr(\text{accepted})\le
\frac{\gcd(P_{R,a,b},p-1)}{p-1}
\frac{\gcd(P_{R,a,b},q-1)}{q-1}. \tag{6}
$$

This follows just by counting roots in the two cyclic local unit groups and using CRT. It remains true when the matrix and its dimension are chosen adaptively from the current sample; the containment precedes the probability calculation. It is an upper bound for this fixed parameter family, not for arbitrary matrix-based procedures. Proper initial gcd exits lie outside this conditional-unit law. A genuinely different acquisition target must select $a,b$ from the sample or other data beyond a precompiled public polynomial-sized family, or use a different exponent mechanism.

**A consecutive power-orbit matrix.** The simplest construction is

$$
T=\operatorname{diag}(u,u^a,\ldots,u^{a^{r-1}}),\qquad b=1.
$$

The characteristic polynomials of $T^a$ and $T$ have all but one linear factor in common. Cancellation of the common monic polynomial over $\mathbb Z/N\mathbb Z$ gives the exact equivalence

$$
\chi_{T^a}=\chi_T\quad\Longleftrightarrow\quad u^{a^r}=u
\quad\Longleftrightarrow\quad u^{a^r-1}=1.
$$

Thus this particular matrix presentation is an ordinary short-period filter in disguise. Its exponent already has $O(r\log a)$ bits; the matrix does not improve its acquisition law. The control examples above exhibit the compiler but do not escape this limitation.

**Cayley–Hamilton alone.** The identity $\chi_T(T)=0$ is a polynomial relation, not a root-of-unity relation. Already a $1\times1$ matrix $T=[u]$ has the degree-one relation $T-uI=0$ for every unit $u$. It retains the entire original scalar-order acquisition problem. Over varying prime fields, the orders of such $u$ are unbounded even at dimension one. This observation concerns what follows from the polynomial relation; it does not claim that the positive scalar certificate needs many bits or is impossible to find. Positive polynomial-bit certificates exist for every sampled unit, as [relation-acquisition-target.md](relation-acquisition-target.md) explains.

## 6. The exact next acquisition question

The compiler replaces an order oracle by concrete, checkable data: an explicit polynomial-size matrix, a verified scalar root, and an equality of two matrix-power characteristic polynomials. Its candidate parameters may depend on the original sample and on acquired quotient coefficients. There is no requirement that all possible output exponents form a small catalog.

What remains is a single public procedure which obtains such data, or a weaker equally effective certificate, with inverse-polynomial probability for fresh uniform units on every input, while keeping all construction, search and verification work polynomial. The norm reduction, spectral cycle proof and small examples do not prove that probability. A useful next construction must justify how it chooses the successful matrix or exponents; compactness, finite-dimensionality, and cheap verification by themselves do not supply that step.
