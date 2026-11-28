# What a shared binomial scalar contraction must preserve

The required public scalar is

$$
C_N(B)=[T^B](1+T)^{N-1}\pmod N,
$$

where $N$ is an odd semiprime and $B\le\lfloor\sqrt N\rfloor$. The [boundary reduction](binomial-boundary-factor-reduction.md) and [public cutoff law](binomial-public-cutoff-density.md) already supply a guaranteed public family and a constant-success public distribution. This note specifies the remaining contraction interface. Its identities are exact; no polynomial acquisition bound or numerical experiment is asserted.

## 1. Squaring asks for two copies with linked indices

Work in $R=\mathbb Z/N\mathbb Z$ and set

$$
F_e(k)=\binom ek\pmod N,
$$

with $F_e(k)=0$ outside $0\le k\le e$. Repeated squaring gives the division-free identities

$$
F_{2e}(k)=\sum_{i+j=k}F_e(i)F_e(j),\qquad
F_{2e+1}(k)=F_{2e}(k)+F_{2e}(k-1).
$$

The two child occurrences use the same function $F_e$, evaluated on two indices. Those indices are distinct summation variables coupled by $i+j=k$. They are neither identified with one another nor assumed statistically independent. A shared descriptor for $F_e$ can be stored once, but the contraction must still preserve this joint query. Substituting a pointwise square, a product of separate sums, or a diagonal-only query changes the scalar.

For example, pairing the terms under $i\leftrightarrow k-i$ gives

$$
F_{2e}(k)
=2\sum_{0\le i<k-i}F_e(i)F_e(k-i)
 +[2\mid k]F_e(k/2)^2.
$$

The coefficient two is a unit modulo odd $N$; these off-diagonal terms do not disappear. Already $e=k=1$ gives two from the two off-diagonal terms, while the diagonal-only expression is zero.

At a late squaring with $e\ge B$, direct scalar recursion for cutoff $B$ refers to every child index $0,\ldots,B$. Memoizing equal coefficient queries reuses repeated indices but still leaves $B+1$ distinct child values in this expansion. Symmetry reduces the number of products by about two, not to a polynomial in $\log B$. This is a count for that direct expansion, not a lower bound for a different evaluation method.

## 2. Exact pullback of a scalar query

Truncate indices to $0,\ldots,B$, and extend a weight $w$ by zero outside that interval. Define

$$
L_w(f)=\sum_{k=0}^{B}w(k)f(k),\qquad
H_w(i,j)=w(i+j).
$$

For two coefficient vectors $f,g$,

$$
L_w(f*g)=\sum_{i,j=0}^{B}H_w(i,j)f(i)g(j).
$$

This is the exact query pulled back through a multiplication gate. For the boundary query $w=[k=B]$, $H_w$ is the $(B+1)$-by-$(B+1)$ antidiagonal identity matrix. It has full rank over every field. Therefore a universal separated decomposition

$$
H_w(i,j)=\sum_{a=1}^{r}u_a(i)v_a(j)
$$

requires $r\ge B+1$. For a prefix-sum weight $w=[0\le k\le B]$, reversing the columns makes $H_w$ triangular with unit diagonal, so the same statement holds. Alternating signs only multiply rows and columns by units and do not change this rank.

This matrix cut groups **all** bits of $i$ on one side and all bits of $j$ on the other. It must not be confused with an interleaved-bit tensor train. The exact addition constraint has a two-state carry description when the bit pairs $(i_t,j_t)$ are processed together with the fixed bits of $B$, initial carry zero and final carry zero. A small carry alphabet therefore describes the boundary matrix compactly, but does not by itself contract the coefficient functions attached to its two legs. Their simultaneous restrictions must still be retained; an arbitrary weight $w$ additionally needs its own acquired representation.

There is a stronger version for an actual squaring query. Let

$$
Q_B(f)=\sum_{i+j=B}f(i)f(j).
$$

Over any commutative ring in which two is a unit, suppose a linear sketch $L$ and an arbitrary readout function $g$ satisfy $Q_B(f)=g(Lf)$ for **every** coefficient vector $f$. Then $L$ is injective. Indeed, if $h\in\ker L$, comparison with $f=0$ gives $Q_B(h)=Q_B(0)=0$, and comparison at arbitrary $f$ gives

$$
0=Q_B(f+h)-Q_B(f)-Q_B(h)
 =2\sum_{i=0}^{B}f(i)h(B-i).
$$

Taking $f$ to be each coordinate unit vector forces every coordinate of $h$ to vanish. Over a field, such a sketch consequently needs at least $B+1$ dimensions. Directly over $R=\mathbb Z/N\mathbb Z$ with $N>1$, an injective sketch into $R^r$ gives $N^{B+1}\le N^r$, hence $r\ge B+1$ as well; no reduction of the nonlinear decoder modulo a prime is needed. This rules out a universal small linear-summary update, even with a nonlinear output decoder. It does **not** rule out a special representation for the binomial vectors $F_e$, an interleaved tensor algorithm, or a procedure designed for one requested scalar. The [full-tensor rank note](binomial-coefficient-cut-rank.md) likewise distinguishes representation bounds from the rank-one separating prefix.

## 3. What the binomial identities close, and what they leave open

Vandermonde proves

$$
\sum_i\binom ei\binom f{k-i}=\binom{e+f}{k}.
$$

Thus a symbolic polynomial descriptor $(1+T)^e$ is closed under multiplication by adding exponents. At a squaring gate this names the output coefficient $F_{2e}(k)$, exactly the value being requested. It does not reduce that coefficient query to already acquired smaller-exponent scalar values. The short descriptor and the evaluation interface are different objects.

Pascal's identity is division-free and supplies the adjacent-exponent update. The alternating-prefix telescope genuinely cancels all interior indices and leaves one boundary coefficient. That cancellation is already used in defining $C_N(B)$; it cannot be reapplied as if the remaining boundary were known.

Another exact binary identity follows from

$$
(1+T)^{2e}=(1+2T+T^2)^e:
$$

$$
F_{2e}(k)
=\sum_{\substack{0\le r\le e\\ k-r\ \mathrm{even}}}
2^r\binom er\binom{e-r}{(k-r)/2},
$$

where an out-of-range lower binomial index means zero. This organizes a choice of linear and quadratic terms, but retains a sum over $r$ and coefficients with shifted upper index $e-r$. Since two is a unit modulo $N$, its powers give no truncation analogous to a computation modulo a power of two. The identity alone therefore supplies no bounded family of acquired scalar states.

Finally,

$$
(k+1)F_e(k+1)=(e-k)F_e(k)
$$

is valid without division. Solving it by modular division requires $k+1$ to be a unit. A nonunit gives a potentially useful gcd, which must actually be computed and verified; it cannot be silently inverted. At the desired thin-band cutoff $p\le B<q$, the straightforward denominator sweep encounters $p$ after $p$ steps. The recurrence does not itself skip those steps. Keeping a numerator and denominator modulo $N$ does not restore the lost quotient when both contain a nonunit factor.

## 4. A valid shared interface and the next concrete theorem

A proposed representation may share the exponent descriptor, immutable subcircuits and previously acquired data. Its query keys must also retain every actual index restriction, carry endpoint, external prefix pin and weight. Two occurrences can share a cached answer only when those complete queries agree. For example, an acquired marginal for one index does not supply a product with the same function at its complementary index. Shared storage may reduce acquisition cost, but it cannot change the contraction being represented.

The useful next theorem is a **binomial-specific factor-or-value closure**. For the actual exponents on the binary powering path to $N-1$, it would give an acquired representation of the linked-index contractions above, preserve every requested boundary/prefix condition, and produce either the exact scalar $C_N(B)$ or a verified proper divisor. It must supply a paid update and final readout, rather than return another unevaluated descriptor of the same coefficient. Inversions may be used only after a unit check; a nonunit branch may return its verified proper gcd, if one is obtained. A gcd equal to $N$ is not a factor answer.

Two concrete scopes suffice for the existing reductions: polynomial expected total work under the proved quarter-endpoint/public-uniform law, or polynomial mean completion on the thin-band promise $p\le B<\min(2p,q)$ with a resumable implementation for the fair pool of public cutoffs. The former may allow rare expensive boundaries; the latter need not terminate off promise. Both must count all shared-state construction, duplicate work, restricted-copy contractions, failures and readout. No such closure or cost theorem is supplied by the identities in this note. Their role is to fix exactly which correlated quantity a new cancellation or tensor invariant must acquire.
