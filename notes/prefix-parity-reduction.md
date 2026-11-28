# Prefix parity, uniformity, and the proposed lemma

The image supplied in the discussion uses a count `C_b(k_x)` and a
first-determination rule for a class `b`. Neither notation nor that rule
has been located in the repository or the earlier prefix notes. This
note does not identify them with a different count by assumption. It
gives precise conclusions for the two nearby interpretations.

## 1. The repository's proper-factor prefix count

Use the definition in
[precision-two-counting-target](precision-two-counting-target.md): for
distinct odd primes \(p<q\), let \(N=pq\), let \(n\) be its bit length,
and write
\[
 C_N(z)=\#\{(d,e):2\le d,e<N,\ de=N,\quad
                 d\text{ has padded }n\text{-bit prefix }z\}.
\]
The eligible pairs are exactly \((p,q)\) and \((q,p)\). In particular,
this is also the number of proper divisors with that prefix, and every
count is 0, 1, or 2. Prefix length is supplied as part of the query.

The substantive complexity claim concerns a **single uniform
algorithm** \(F(N,z)\), correct for every promised input and every
prefix, with one polynomial bound in \(n\). Merely asserting that for
each fixed \(N\) there exists some polynomial-time function on its one
finite \(n\)-bit domain allows the entire finite answer table to be
hardcoded. That quantifier order supplies no uniform factoring algorithm.

## 2. Parity alone suffices without changing the counted predicate

**Theorem.** Suppose a supplied oracle returns \(C_N(z)\bmod2\) for
any prefix \(z\). A deterministic public procedure recovers the smaller
factor using at most
\[
 Q_N=\lfloor\log_2(\lfloor\sqrt N\rfloor+1)\rfloor+1
       \le\lfloor n/2\rfloor+1
                                                        \tag{1}
\]
oracle queries, with polynomial additional bit work. No interval
predicate or comparison circuit is added to the oracle's input.

**Proof.** Put \(m=\lfloor\sqrt N\rfloor\) and \(L=m+1\). Since

\[
                         p\le m<q,
\]
exactly one eligible first factor lies in \([0,L)\). The integers 0 and
1 are harmless because the count excludes them.

Expand \(L=2^{k_1}+\cdots+2^{k_t}\), with

\[
                         k_1>\cdots>k_t\ge0.
\]
Let \(a_j=\sum_{i<j}2^{k_i}\). Each interval

\[
                B_j=[a_j,a_j+2^{k_j})                 \tag{2}
\]
is aligned to a multiple of its length. It is therefore exactly one
padded \(n\)-bit prefix block, of prefix length \(n-k_j\). The blocks
are disjoint and cover \([0,L)\). Each contains zero or one eligible
first factor; exactly one contains \(p\).

Query them in the displayed decreasing-size order, stopping at the
first odd count, say block \(j\). Its count is exactly one. Split it
into its two child prefixes and query the zero child. An odd answer
selects that child; an even answer selects the one child. The selected
block again has exactly one eligible first factor. After \(k_j\)
steps the block is the singleton \(\{p\}\). Verify by division.

There were \(j+k_j\) queries. Strictly decreasing integer exponents
give \(k_j\le k_1-j+1\), so

\[
                         j+k_j\le k_1+1=Q_N.
\]
Computing integer square root, the dyadic blocks, prefixes and the final
division has polynomial bit cost. The bit-length estimate in (1)
follows from \(N<2^n\): for even \(n=2r\), \(m+1\le2^r\);
for odd \(n=2r+1\ge3\), \(m+1<2^{r+1}\). This proves (1).

Notice why directly descending from the empty prefix would not prove
the theorem: its count is two, hence even. The public interval and its
prefix decomposition create the count-one invariant before descent.

**Corollary.** On distinct odd semiprimes, uniform deterministic
polynomial-time factoring is equivalent to uniform deterministic
polynomial-time evaluation of \(C_N(z)\bmod2\), and also to evaluation
modulo four. In the forward direction, factor \(N\), compare the padded
encodings of \(p,q\) with \(z\), and add their two indicators. In the
reverse direction, apply the theorem; an answer modulo four also gives
parity. The earlier modulo-four nonempty-prefix descent remains valid.

If a parity query costs at most \(T(n)\), the reduction costs

\[
                       Q_N T(n)+\operatorname{poly}(n). \tag{3}
\]
The same expectation bound holds for an always-correct randomized
evaluator whose conditional mean query cost is uniformly at most \(T(n)\)
on every reached query. If correctness is only probabilistic, it needs
its own error and repetition argument; equation (3) does not silently
turn a noisy answer into an exact oracle. A fresh evaluator with bounded
error can instead be amplified per query, with all repetitions charged.

This equivalence does not prove that either evaluator is available or
impossible. A uniform polynomial-time proof of this factor-prefix
interpretation of the proposed lemma would itself settle the
deterministic factoring target on the stated promise.

## 3. Fixed-multiplier residue intervals are a different, tractable count

For public integers \(N>0,a\ge0,0\le L\le U\) and

\[
                         0\le A\le B\le N,
\]
define

\[
 D=\#\{L\le y<U:A\le ay\bmod N<B\}.
\]
Then the exact identity is

\[
 D=\sum_{y=L}^{U-1}
       \left(\left\lfloor\frac{ay-A}{N}\right\rfloor
             -\left\lfloor\frac{ay-B}{N}\right\rfloor\right).
                                                        \tag{4}
\]
Indeed, write \(ay=tN+r\), \(0\le r<N\). The two quotients are

\[
 t-[r<A]\quad\text{and}\quad t-[r<B],
\]
whose difference is exactly the interval indicator. Each sum in (4)
is an integer floor sum. Euclidean reduction, including quotient and
remainder normalization for its signed offset, evaluates it with
logarithmically many divisions and polynomial bit work when all supplied
parameters have polynomial bit length. No enumeration of \(U-L\)
terms is required. The
[AtCoder mathematical library documentation](https://atcoder.github.io/ac-library/master/document_en/math.html)
records the standard floor-sum algorithm and arithmetic-operation bound;
its fixed-width implementation is not being asserted to handle arbitrary
input sizes without an arbitrary-precision implementation.

Binary prefixes of the varying multiplier give intervals \([L,U)\),
and residue prefixes give intervals clipped to \([0,N)\). If the
first-determination rule means that every completion lands in one such
public class, its test is \(D=U-L\); if it means no completion lands in
that class, its test is \(D=0\). With a specified class and at most \(n\)
candidate depths, scanning these tests is polynomial as well. Whether
such a step exists and what output is required when none exists must
still be specified.

Here the multiplicand \(a\) is fixed and public. Applying (4) does not
evaluate the jointly varying proper-factor count in section 1. The
related distinction between affine residue charts and their aggregate
acquisition appears in
[arithmetic-parity-frontier](arithmetic-parity-frontier.md).

## 4. What remains needed to decide the image's exact statement

The required missing definitions are the class predicate, the counted
objects at each depth, and the first-determination rule. An evaluator
returning only a value at \(k_x\) is not automatically an oracle on all
prefixes used in section 2. Conversely, a fixed-multiplier interval count
does not become a joint factor count merely because \(N\) is semiprime.

The ordinary algorithmic proof above, the finite Lean counting lemmas,
and the numerical replay have separate scopes. The replay's large-input
oracle simulations use already supplied fixture factors and measure the
reduction only; they do not acquire the oracle or factor those inputs
from \(N\) alone.
