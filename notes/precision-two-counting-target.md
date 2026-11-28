# Precision two as a target for the counting engine

The counting route has a specific possible simplification on distinct
semiprimes: an unscaled proper-factor prefix count can be recovered from
its residue modulo four. This does **not** make the existing contraction
algorithm polynomial. Its recovery and representation costs must change.
The target below identifies an exact replacement operation and proves
that the replacement would suffice.

The mathematical implication and recurrence analysis here are ordinary
proofs. No new counting algorithm or Lean theorem is claimed.

## 1. The count that is actually needed

Let \(N=pq\), where \(p<q\) are distinct odd primes, and let
\(n=\lceil\log _2(N+1)\rceil\). For a binary prefix \(z\), define
\[
 C_N(z)=
 \#\{(d,e):2\le d,e<N,\ de=N,\quad
              \text{the \(n\)-bit encoding of \(d\) begins with \(z\)}\}.

\]

Equation (1).
Factors are ordered: the only eligible pairs are \((p,q)\) and
\((q,p)\). Consequently \(C_N(z)\in\{0,1,2\}\), including the empty
prefix, and
\[
 C_N(z)=0\quad\Longleftrightarrow\quad C_N(z)\equiv0\pmod4.

\]

Equation (2).
Starting from the empty prefix, query the extension by zero. Keep it
when its count is nonzero, and otherwise keep the extension by one.
The maintained prefix has a completion, so after at most \(n\) queries
it specifies a proper divisor. Verify the final divisor by division.
No local factor is an input to a query.

A Boolean multiplication circuit with comparisons and prefix tests gives
a polynomial-size network for (1). Give every internal gate its
deterministic truth table. Each satisfying input pair then has exactly
one extension to its internal wires; summing the zero-one tensors counts
the pairs without an unknown multiplier. Schoolbook multiplication alone
suffices for this polynomial-size statement. Faster multiplication is
irrelevant to the conditional polynomiality conclusion below.

There is also a direct connection to the existing formal development:
its theorem
[mulNet_value](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/MulCount.lean)
identifies the unscaled multiplication-network value over a commutative
ring with the count of divisors having prescribed high bits.
Subtracting the publicly known contributions of \(d=1\) and \(d=N\)
gives (1). This is a use of its exact value identity, not a claim that
its present evaluator has polynomial cost.

One can instead restrict \(d\le\lfloor\sqrt N\rfloor\); then the eligible
pair is unique and parity suffices. We keep (1), whose simpler ordered
form exposes the precision-two target without relying on an orientation
test. Neither small count bound holds for arbitrary composite inputs.
Also, the transformed child contractions need not remain small integer
counts: the required invariant is an exact ring identity.

The subsequent [prefix-parity reduction](prefix-parity-reduction.md)
shows that even this unchanged prefix oracle suffices modulo two:
partition the public interval below the square root into dyadic prefix
blocks, locate its unique odd block and descend. This needs at most
\(\lfloor\log_2(\lfloor\sqrt N\rfloor+1)\rfloor+1\) queries.
It is a reduction to a uniform evaluator, not its construction.

## 2. What the checked local engine already proves

The inspected local source is pinned to
\(c91cc3f4947caca8977e81a5d14244f73b5ae2b1\).
Its [statement](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/Challenge.lean)
asks for one finite-alphabet Mathlib TM2 machine computing the smallest
prime factor, with time \(C_k2^{n/k}\) for every fixed positive \(k\).
The [solution](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/Solution.lean)
and [assembly](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniMain.lean)
prove that statement. This assessment reads those interfaces and relevant
engine definitions; it does not announce a fresh replay of the entire
development.

The quantitative mechanism was already inspected in the workspace's
Rounds 13–14. For current width measure \(V=G^4\lambda\), its next measure
satisfies
\[
 V'\le
 \left(\frac{11}{12}+\frac1G+\frac1K\right)V+2G^4,
 \qquad G=3K^8.

\]

Equation (3).
Compatible heights obey \(K_{j+1}=9K_j^{16}\). The uniform engine
enumerates all selector paths, with one-level cardinality
\[
 \left(\left\lceil\frac{\lambda}{3}\right\rceil+1\right)^{G^4}.

\]

Equation (4).
These are explicit definitions in
[EngineGroup](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineGroup.lean),
[EngineRate](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/EngineRate.lean),
and [UniChain](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/UniChain.lean).
Improving a fixed contraction constant in this same representation does
not establish polynomial time.

Moreover, its crossing step gives a positive integer multiple of the
original count. That multiplier can be even. Substituting modulus four
into the existing weighted zero test can therefore erase the answer.
The proposed interface must preserve the unscaled value, or multiply it
only by an explicitly invertible scalar in the working ring.

## 3. Where the current OpenAI contraction spends precision

The primary October 25 source states a Boolean-network contraction
algorithm with cost
\[
 (s+\mathcal L)^{O(1)}2^{O(s/\sqrt{\log s})}.

\]

Equation (5).
Here \(s\) controls the wire count, \(\mathcal L\) is description length,
and the hypotheses also bound degrees, entry-evaluation cost, and
precision. The
[formalization scope](https://raw.githubusercontent.com/openai/math/main/lean/docs/378.md)
separately states the weaker logarithmic factors covered by its Lean SAT
theorem; we do not identify that theorem with the sharper manuscript
interface.
The [network theorem](https://raw.githubusercontent.com/openai/math/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex)
is the relevant algorithmic statement.

Write \(M\) for the current wire count, \(P\) for working precision,
\(u\) for retained valuation levels, \(2^a\) for packet length, and \(D\)
for the local tile parameter. The
[explicit recurrence](https://raw.githubusercontent.com/openai/math/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex)
has
\[
 P_{\rm child}=P+8hD+8M(a+1),\qquad
 h=\lceil3M/u\rceil,\qquad
 \log \#\text{mode tuples}=O\!\left(\sqrt{MP_{\rm child}/D}\right).

\]

Equation (6).
Tapered Hermite recovery gives \(P_{\rm child}=O(MD/u)\).
At depth \(j\), \(M=O(s8^{-j})\) and
\(u=\Theta((\log s)2^{-j})\); the mode costs sum to the exponent in (5).
These bounds hold even when the original requested precision is two.
Increasing \(u\) also increases explicit packet dimensions exponentially.
Thus the displayed estimates cannot certify polynomial time just by
selecting more valuation levels.

The useful exact feature is that a mode of weight \(w\) has coefficient
divisible by \(2^w\). At precision two only weight zero and weight one
can contribute. The current recovery step demands higher precision
before this saving can be used. Its packet-entry routines and terminal
enumeration also have charged nonpolynomial costs. All three costs,
not just the initial precision, matter.

For version identification, the inspected October build tree is
\(03fa560226ec9a7dcbdf7b08bc6fbe756c23fdf0\); the contraction source blob is
\(51ba54efc29f51bbc0426f848003030da484f354\), and the reduction source blob is
\(80389ac39d987133b71b2ddc2593e6fcdd99871a\).
The current primary files were checked on November 27, 2026.

The November 24
[iterated fixed-motif construction](https://raw.githubusercontent.com/openai/math/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex)
does allow repeated degree restoration and compact descriptions of local
maps. Its size statement counts old vertex factors and map occurrences
as unevaluated local contractions. It therefore does not, by itself,
supply the entry evaluator or the bound on the total selector sum
required below.

## 4. A sufficient precision-consuming recursion

Here is a falsifiable target for the arithmetic network family, including
every child descriptor that the proposed transformation creates. It is
not required for arbitrary tensor networks.

Let a descriptor \(T\) have value \(Z(T)\in\mathbb Z/4\mathbb Z\),
nonnegative integer size \(M\), and requested precision \(j\in\{1,2\}\);
precision one requests its reduction modulo two. Assume fixed constants
\[
 0<\rho<1,\quad B\ge1,\quad A,D\ge0,\quad M_0\ge1

\]

Equation (7).
independent of \(N\), the prefix, and recursion depth. Require:

1. Initial size and descriptor length are polynomial in \(n\).
   All generated descriptors, coefficient arithmetic and storage have
   polynomial bit bounds. A step uses polynomial work, bounded by a
   fixed polynomial in \(n\) times \((M+1)^A\). A size-\(M_0\) value is
   computable in polynomial time.
2. Every recursive child has size at most \(\rho M\).
   The value identity has at most \(B\) child occurrences at unchanged
   precision, counted across all its zero-weight sum and product terms.
   Their scalar coefficients are explicitly computable.
3. At precision two, the remaining terms have an explicit factor two.
   There are at most \((M+1)^D\) further child occurrences in total,
   all requested only modulo two. They occur in explicitly listed sums
   and products with computable coefficients. At precision one these
   terms vanish.
4. The identity is exact modulo \(2^j\), with no hidden precision lift,
   nonunit division, uncomputed coefficient-extraction oracle, or
   uncharged enumeration. Products are evaluated from their factors;
   there is no requirement to expand products of correction sums.

“Zero weight” in these hypotheses means no consumed two-adic precision.
It does not mean free computation.

**Conditional theorem.** These four properties give a deterministic
polynomial-time evaluator for (1) modulo four, and hence a
polynomial-time factoring algorithm on the distinct-semiprime promise.

**Proof.** Suppress the fixed polynomial bit overhead in \(n\), and let
\(T_j(M)\) bound the recursive work at precision \(j\). The hypotheses give
\[
\begin{aligned}
 T_1(M)&\le B\,T_1(\rho M)+O((M+1)^A),\\
 T_2(M)&\le B\,T_2(\rho M)
       +O((M+1)^D T_1(\rho M)+(M+1)^A).
\end{aligned}

\]

Equation (8).
Choose any fixed
\[
 c>\max\!\left(A,\frac{\log B}{\log(1/\rho)}\right).

\]

Equation (9).
The first recurrence gives \(T_1(M)=O((M+1)^c)\).
The second then gives \(T_2(M)=O((M+1)^{c+D})\), by induction and
\(B\rho^{c+D}<1\), with the finitely many base sizes absorbed in the
constant. Equivalently, only one positive-weight correction can be
traversed along a precision-two call path. The unchanged-precision
branching already has a polynomial bound; for \(B=64,\rho=1/8\), its
baseline exponent is two. Restoring bit overhead and making at most
\(n\) prefix queries preserves polynomiality. \(\square\)

The bounded \(B\) condition is substantive. Allowing \(M^{O(1)}\)
unchanged-precision children at every constant-shrink level generally
gives a quasipolynomial recurrence. In particular, polynomially many
interpolation calls cannot silently be treated as a constant number of
zero-weight branches.

## 5. The next operation to prove

The immediate target is an **integral, precision-preserving recovery**
for the canonical multiplication-and-prefix networks, together with
the closure and branch budgets in §4. The Cauchy mode identity already
suggests how weight-one corrections could be handled. What is missing
is recovery of the original contraction, not merely evaluation of a
deformed contraction at a localizing point.

There are two separate tests for a candidate:

- Does its formula recover the original unscaled value modulo four,
  including prefixes with count zero, without dividing by an even
  multiplier or asking for higher precision?
- After recovery, do the generated descriptors satisfy the same
  efficient entry and recursion interface, with a bounded number of
  unchanged-precision calls?

The semiprime bound in (1) answers neither question. Nor may one replace
\(\mathbb Z/4\mathbb Z\) by
\(\mathbb F_2[\epsilon]/(\epsilon^2)\): both have a square-zero ideal, but
their characteristics differ. Any proposed two-layer formula must
respect the actual mod-four additions and carries.

This target differs from merely improving the old crossing constant or
asserting a small tensor rank. It asks for a particular exact arithmetic
operation whose cost would close a polynomial-time recurrence. It also
remains an open construction problem. The existing sources establish
subexponential counting and useful local identities; they do not
establish the four properties above for the factoring networks.
