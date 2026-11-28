# Sparse binomial output and the missing evaluation interface

Let $N=pq$ for distinct odd primes $p<q$, let $n$ be the bit length of $N$, and suppose

$$
p\le B<\min(2p,q).
$$

Work in $R=\mathbb Z/N\mathbb Z$. The [checked thin-band identity](semiprime-thin-binomial-band-formalization.md) says that the canonical degree-at-most-$B$ representative is

$$
F(T)=(1+T)^N-1,\qquad
G(T)=F(T)\bmod T^{B+1}=qT^p.
$$

Thus the required output really is one-sparse. This note distinguishes an acquired evaluation interface for that output from the available short circuit for $F$. It gives exact restrictions on particular evaluation methods, not a lower bound for factoring or for arbitrary compressed scalar contraction. No numerical experiment is used.

## 1. The ordinary circuit and the truncated circuit are different inputs

Binary powering gives an ordinary division-free straight-line program of $O(n)$ gates for $F$. Evaluating those gates in $R$, or in any explicitly supplied $R$-algebra, is legal and costs the corresponding algebra operations. Evaluating them in

$$
A_B=R[T]/(T^{B+1})
$$

produces the class of $G$. This is a short program **over the quotient algebra**. It is not automatically an ordinary polynomial straight-line program over $R$ whose output in $R[T]$ is $G$.

The distinction matters even for sparse interpolation over composite rings. Garg and Schost's [Theorem 1](https://cs.uwaterloo.ca/~eschost/publications/interp.pdf) accepts an ordinary straight-line program for a polynomial over an arbitrary coefficient ring, together with term and degree bounds. Its cost is $\widetilde O(L\tau^4\log^2 d)$ ring operations and a similar number of bit operations. Their construction evaluates that program in small root-of-unity quotient rings. Consequently, the composite coefficient ring is not itself the missing hypothesis: the program must compute the actual sparse polynomial to which the supplied term bound applies.

Here the ordinary polynomial $F$ has at least $p$ nonzero terms over $R$. Indeed, modulo $q$,

$$
F(T)=(1+T^q)^p-1
     =\sum_{j=1}^{p}\binom pj T^{qj},
$$

and every displayed coefficient is nonzero in $\mathbb F_q$ because $p<q$. The sparsity bound one applies to $G$, not to $F$. Running the original circuit in a root-of-unity quotient computes a reduction of $F$; it does not first discard the degrees above $B$.

This mismatch is visible at one fixed scalar, without interpolation:

$$
F(-1)=-1,\qquad G(-1)=-q.
$$

The first is a unit; the second has gcd $q$ with $N$. More generally, for every public unit $a\in R$,

$$
\gcd\bigl(\text{any integer representative of }G(a),N\bigr)=q,
$$

because $G(a)=qa^p$. A single acquired masked unit evaluation already suffices; locating the exponent by sparse interpolation is unnecessary.

In particular, a polynomial-time procedure that converts this public circuit and cutoff into a polynomial-size **ordinary** straight-line program for $G$ would factor a promised input by evaluating its output at one. Conversely, the factors give such a program with $O(\log p)$ gates. This is an exact equivalence of these promised acquisition tasks, not an argument that the conversion is impossible.

## 2. Which evaluations actually descend through truncation?

An $R$-algebra homomorphism $A_B\to R$ sending $T$ to $a$ requires $a^{B+1}=0$. Since $R\cong\mathbb F_p\times\mathbb F_q$ is reduced, this forces $a=0$. Every scalar evaluation that genuinely descends from this quotient therefore sends $G$ to zero.

Evaluation of the canonical representative at a unit is still a well-defined $R$-linear functional on $A_B$. It is not a multiplicative gate update: $T^B T=0$ in $A_B$, whereas its two evaluated factors multiply to the unit $a^{B+1}$. Acquiring that linear functional through the short quotient program is the substantive contraction problem. The [shared-query interface](binomial-shared-query-interface.md) specifies the coupled coefficient queries created by such multiplication gates.

There is also a precise matrix version. Suppose $Z\in\mathrm{Mat}_r(R)$ satisfies $Z^{B+1}=0$, so that substituting $T=Z$ is legal. If $r\le p$, reduction modulo $p$ gives a nilpotent $r$-by-$r$ matrix and hence $Z^p=0$ there. Modulo $q$ the coefficient $q$ vanishes. Therefore

$$
G(Z)=qZ^p=0\quad\text{over }R\qquad(r\le p).
$$

Any nonzero evaluation of this form requires $r\ge p+1$. The same statement holds in a finite free $R$-algebra of rank $r$, by its faithful regular multiplication representation: multiplication by $z$ is nilpotent, and multiplication by $qz^p$ is zero when $r\le p$. This extends the [nilpotent threshold](nilpotent-frobenius-separator-thresholds.md) from the standard shift to arbitrary explicitly represented nilpotent matrices. It does not cover implicit algebras with uncharged operations, nonlinear readouts, or cyclic quotients in which $T$ is a unit.

## 3. What direct truncation actually costs

The quotient program can be evaluated using dense coefficient arrays of length $B+1$. If $\mathcal M_R(B+1)$ counts the ring operations needed to multiply and truncate two such polynomials, binary powering takes

$$
O\bigl(n\,\mathcal M_R(B+1)\bigr)
$$

ring operations, with $O((B+1)n)$ bits of coefficient storage when the arrays are reused. Schoolbook polynomial and integer arithmetic gives the concrete upper bound

$$
O\bigl((B+1)^2 n^3\bigr)
$$

bit operations, plus lower-order input and gcd work. Faster multiplication improves this paid bound but does not make the array length logarithmic in $B$.

The final one-term support does not bound the support at earlier gates. This holds for every addition-chain computation of the powers, not just binary squaring. Start with exponent one and obtain each later exponent by adding two earlier exponents, until reaching $N$. At the first exponent at least $p$, both parent exponents are less than $p$, and their sum is at least $p$. One parent therefore has exponent

$$
\lceil p/2\rceil\le e<p.
$$

All $e+1$ coefficients of $(1+T)^e$ are nonzero modulo $p$: the factorials in $\binom ej=e!/(j!(e-j)!)$ are units in $\mathbb F_p$. They are consequently nonzero modulo $N$. Since $B\ge p>e$, truncation retains every one of them. Thus every completed addition-chain execution that stores the power polynomials as explicit sparse monomial lists must retain at least $\lceil p/2\rceil+1$ entries at some gate. The same first-crossing argument applies to a topologically ordered multiplication DAG whose nodes are powers and whose exponent inputs are zero or one.

Randomizing the addition chain cannot reduce this maximum-support bound: it holds on every completed realization, hence also for the expected maximum support of an almost surely completing random chain. An aborted attempt need not reach the crossing. This statement concerns explicit expansion at power-only multiplication gates; it does not constrain a direct masked contraction, another type of circuit, or a representation that never acquires those coefficient lists.

## 4. The constructive target left by sparsity

The one-sparse output would make interpolation easy **after** an ordinary sparse-output circuit or a suitable masked-evaluation oracle had been acquired. Neither ordinary unit evaluation of $F$ nor a small explicit nilpotent evaluation acquires it. Direct truncation is a valid paid algorithm with the degree-dependent cost above; the [factorial block route](binomial-factorial-block-acquisition.md) supplies a better existing factor-or-value bound.

A concrete improvement would therefore be a binomial-specific procedure that, from $(N,B)$ and the original short circuit, acquires one masked unit value, one nonzero output coefficient, or a verified proper divisor on the thin-band promise, with polynomial expected cost in $n$. It need not reconstruct the sparse polynomial. Such a theorem must preserve the truncation through shared gate queries or supply another actual cancellation mechanism; sparsity of the eventual representative alone does not supply that mechanism.

A procedure guaranteed to finish only in the thin band can be used through the fair pool of $O(n)$ public clipped dyadic cutoffs in the [boundary reduction](binomial-boundary-factor-reduction.md). At least one job satisfies its promise. With the stated charged resumable implementation and final proper-divisor verification, fair scheduling pays an $O(n)$ factor relative to that job's completion work; other jobs need not finish. The constant-success quarter-endpoint law does **not** assert constant probability of landing in the thin band. It applies instead to a globally correct alternating-prefix or boundary-binomial factor-or-value evaluator, with its full joint mean cost charged under that law. For masked evaluation, choosing the unit $-1$ gives the required alternating-prefix scalar after a sign change; an arbitrary unit is not covered by that global density theorem.

Outside the thin band, neither the one-term formula nor a one-sparse interpolation bound is assumed. Any global use retains the paid all-outcome and proper-divisor verification requirements of the boundary reduction.
