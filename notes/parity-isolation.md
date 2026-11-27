# Unary bit isolation reduces the counting target to parity

The modulo-four prefix criterion remains sufficient, but it asks for more
count precision than necessary. On the distinct-semiprime promise, a
deterministic scan of unary factor-bit pins isolates an odd count. Parity
then suffices to recover a factor, with at most \(2n-1\) queries, each
using at most two unary pins. All queries after isolation are nonadaptive.
This changes the required representation theorem: it need only preserve
parity of the queried networks. It does not supply their evaluator.

## 1. The finite statements first

The checked statements are in
[TwoPointIsolation](../formalization/Wimmelbilder/TwoPointIsolation.lean).
Let \(S\) be a finite solution set and \(b_i:S\to\{0,1\}\) an observed
Boolean coordinate. Put
\[
 S_{i,c}=\{s\in S:b_i(s)=c\}.
\]
The two branches partition the solutions, hence
\[
 |S|\equiv |S_{i,0}|+|S_{i,1}|\pmod2.                       \tag{1}
\]
In Lean, `boolean_pin_card_partition`, `boolean_pin_parity_partition`
and `odd_solution_choose_branch` express the exact cardinality, parity
and odd-branch statements. In particular, once the current count is odd,
one can retain an odd branch using a single parity query. Uniqueness is
not required for this step.

Suppose now that \(S=\{s,t\}\), with \(s\ne t\). Then
\[
 |S_{i,1}|\equiv b_i(s)+b_i(t)\pmod2.                       \tag{2}
\]
If the observed bit vectors differ, some \(i\) has odd pin count; that
pin contains exactly one of the two solutions. These are
`two_point_pin_parity`, `two_point_odd_pin_isolates` and
`two_point_exists_odd_pin`. The formal statement retains the explicit
coordinate-distinguishability hypothesis. It does not infer that every
choice of observed wires distinguishes the solutions.

## 2. Application to proper factor pairs

Fix \(N=pq\) for distinct primes \(p,q\), and
\(n=\operatorname{bitlength}N\). The proper ordered factor-pair solutions
are exactly
\[
                       (p,q),\qquad(q,p).
\]
A deterministic multiplication circuit, including proper-factor tests,
has one internal-wire extension for each pair. Use the first factor's
\(n\) bits as the observed coordinates. Since \(p\ne q\), their bit
vectors differ. For each \(i\), query the parity of the same circuit with
the first-factor bit \(i\) pinned to one. Equation (2) guarantees that
some answer is one within \(n\) queries.

Retain that pin. For each remaining first-factor bit \(j\), query the
same circuit with just two pins: the isolating bit \(i=1\) and bit
\(j=1\). Since the first pin leaves a singleton, the answer is exactly
bit \(j\) of the isolated factor. These second-stage queries need not
depend on one another or retain earlier answers as additional pins.
This is `isolated_solution_bit_parity`. After at most \(n-1\) additional
queries every first-factor bit is known. Check directly that
\(1<d<N\) and \(d\mid N\), then return \((d,N/d)\).

Thus the total query bound is
\[
                             Q(n)=2n-1.                    \tag{3}
\]
The prime-divisor classification, circuit construction, query algorithm
and its bit-cost accounting are ordinary proofs; the finite parity and
isolation identities above are Lean-checked. The algorithm is public:
\(p,q\) appear in its correctness proof, not in its input.

Only unary pins are added. There is no need to add a comparator that
orients the two factors. The alternative public restriction
\(2\le d\le\lfloor\sqrt N\rfloor\) also leaves exactly the smaller
factor and yields a parity criterion, but the bit scan preserves the
original circuit layout.

Equivalently, define first and second Boolean moments
\[
 a_i=p_i+q_i,\qquad b_{ij}=p_i p_j+q_i q_j\quad\text{in }\mathbb F_2.
\]
Here \(b_{ii}=a_i\). If \(a_i=1\), the row \((b_{ij})_j\) is exactly
one factor's bit vector. Thus only first moments and one row of second
moments are needed. Computing all \(n^2\) second moments is unnecessary.

## 3. A weaker sufficient contraction interface

A uniform polynomial-time evaluator of **parity** for these at-most-two-pin
proper-factor networks suffices for polynomial-time factorization.
It may construct a different representation for each query. It need not
recover the unpinned count modulo four or supply an exact integer count.
All representation acquisition, entry generation and contraction work
remain charged.

For example, if an acquired parity-preserving representation has affine
Boolean local supports, its parity is the parity of one affine solution
space: one exactly when the system has a unique solution. Gaussian
elimination computes it. In this route even corrections disappear
entirely; the single-insertion modulo-four terms are unnecessary.
The representation for the actual arithmetic queries is still missing.
The existing fixed-layout AND/COPY obstruction already concerns parity
and is not removed by the lower count precision.

Likewise, a bounded-degree consequence procedure can answer a query if
it derives a contradiction or a small enough candidate space whose
members can all be checked. The following formal module isolates its
sound direction:
[BooleanConsequences](../formalization/Wimmelbilder/BooleanConsequences.lean).
Completeness at one fixed degree is a separate premise, not a consequence
of there being at most two genuine solutions.

## 4. Probabilistic polynomiality is sufficient

The parity evaluator need not be deterministic. Suppose a complete
recovery attempt uses at most \(Q\) queries, and each query aborts or
returns a wrong answer with conditional probability at most \(1/(2Q)\), uniformly over reached
histories. A union bound gives probability at least \(1/2\) that every
answer is correct. On that event the factor is found. Incorrect answers
cannot cause acceptance of a nonfactor because of the final arithmetic
check.

If the expected total attempt cost is \(\mu_N\), fresh attempts therefore
have expected cost at most \(2\mu_N\). Cost may be correlated with the
answers or with success. This is precisely the earlier
\(\mu_N/s_N\) accounting; it is not a worst-case bound on every seed.

A weak bounded-error parity source would suffice as well. Suppose each
fresh call returns a Boolean answer almost surely and is correct with probability at least
\(1/2+\gamma\), with independent repetitions and mean cost at most
\(M\). These hypotheses must hold uniformly for every possible unary
pin query used by the procedure. Take an odd number \(r\ge Q/(2\gamma^2)\) of repetitions and
use majority. If \(X\) is the number correct, then
\[
 \mathbb E X\ge r/2+r\gamma,\qquad
 \operatorname{Var}X\le r/4,
 \qquad
 \Pr(X\le r/2)\le\frac1{4r\gamma^2}\le\frac1{2Q}.           \tag{4}
\]
This elementary variance bound is enough for polynomiality; a sharper
tail estimate is unnecessary. One attempt has mean cost at most
\(QrM+\operatorname{poly}(n)\). If \(M\) and \(1/\gamma\) are polynomial
in \(n\), verified restarts give polynomial expected work. This is an
ordinary conditional argument. No such general parity source has yet
been constructed, and finite successful controls do not establish its
uniform guarantees.

## 5. Executable scope

[parity_factor_recovery.py](../code/parity_factor_recovery.py) implements
the query protocol with a supplied callback. It treats resource exits
as inconclusive and checks every reported factor. Its bounded
[reference controls](../code/results/parity-factor-recovery-checks.json)
use explicitly charged enumeration, not an efficient counting oracle.
They include eight small semiprimes and injected answer errors. The
reference enumeration is exponential in input bit length; its purpose
is to check the recovery protocol.

The [shared-residue implementation](shared-residue-network.md) supplies
actual modular tensor contractions to the recovery protocol in a small
end-to-end control. It recovers a checked factor of 15 in five queries,
with at most two pins in each query. This verifies the composition, not
a polynomial contraction bound. The
[Boolean consequence implementation](boolean-linear-closure.md) separately
evaluates completed small length-class counts. Its stalls and resource
caps are inconclusive. Neither a cap nor failure of one fixed degree
decides the complexity of other representations or of probabilistic
algorithms.

## 6. Sharing the moment computations in two algebraic passes

The first moments and the selected second-moment row can be computed
together by a fixed contraction schedule. This is an exact algebraic
sharing statement, conditional on the schedule's own cost.

In the first pass use
\[
 D=\mathbb F_2[\epsilon_0,\ldots,\epsilon_{n-1}]
      /(\epsilon_j\epsilon_k:\text{all }j,k).
\]
An element is a scalar plus an \(n\)-component vector, and addition and
multiplication cost \(O(n)\) bit operations. On factor bit \(j\), attach
the unary weight \(1+b_j\epsilon_j\). The contracted result is
\[
                 |S|+\sum_j a_j\epsilon_j.
\]
Choose \(i\) with \(a_i=1\). In the second pass use
\[
 D_i=\mathbb F_2[\epsilon_j:j\ne i]/(\epsilon_j\epsilon_k),
 \qquad E_i=D_i[u]/(u^2).
\]
This algebra has dimension \(2n\) over \(\mathbb F_2\), with linear
cost for addition and multiplication: multiply \((a+ub)(c+ud)\) as
\(ac+u(ad+bc)\), using the square-zero vector product in \(D_i\).
Weight bit \(i\) by \(1+b_i u\) and the others by
\(1+b_j\epsilon_j\). The result is
\[
 |S|+a_i u+\sum_{j\ne i}a_j\epsilon_j
             +\sum_{j\ne i}b_{ij}u\epsilon_j.
\]
Its mixed coefficients give the isolated factor's remaining bits.

Thus a schedule using \(W\) scalar additions and multiplications and
\(H\) stored scalar entries lifts to these two passes with \(O(nW)\)
bit work and \(O(nH)\) stored bits, apart from polynomial decoding and
verification. The schedule must be a valid arithmetic computation for
the boundary weights, not merely a scalar trace simplified at all weights
equal to one. An entry-dependent simplification needs its own justification
over the lifted algebra. Even agreement on all scalar \(\mathbb F_2\)
weights is insufficient: the scalar identity \(z^2=z\) fails for a
nonzero square-zero element. Ordinary tensor contraction by distributivity
does lift. These ordinary identities share arithmetic and
avoid \(n^2\) separate pair queries; they do not make a large \(W\) or
\(H\) polynomial. A separate
[packed-coefficient backend](residue-moment-contraction.md) now implements
both passes on the acquired shared-residue networks, with full-coefficient
zero tests and charged coefficient storage and arithmetic.
