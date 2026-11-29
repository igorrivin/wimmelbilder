# External integer-factoring repository: the uniform half-rate theorem

A subsequent [one-contraction adapter](one-contraction-factor-moment.md)
uses this exact integer evaluator with modified marked tables to
recover the factor sum. It retains the half-rate bound while sharing
the full readout. The adapter and its new cost argument are ordinary
local proofs; they are not part of the external kernel theorem reviewed
below.

This is a source and proof-interface review of
[`1337isnot1337/integer-factoring`](https://github.com/1337isnot1337/integer-factoring/tree/1b331929bb774ae8dcb8f50cdd10a3243b7c649f)
at commit `1b331929bb774ae8dcb8f50cdd10a3243b7c649f`. It identifies an
externally checked deterministic bound

$$
                         2^{O(n/\sqrt{\log n})}
$$

for binary input length $n$. This is stronger than the quantitative
reading of the original uniform source in [our earlier rate note](uniform-tensor-rate.md),
whose logarithmic exponent is $\log_{16}(12/11)<1/2$. It uses an additional
proved tensor evaluator and an explicit constructor; it is not a new
derivation from that earlier recurrence alone. It is not a polynomial
factoring theorem or a claim about the best factoring bounds in general.

The review read the pinned source files and public verification records.
It did not execute repository scripts, install dependencies, run numerical
experiments, or rebuild the external Lean development.

## 1. Exact statement and the verification boundary

The endpoint is
[`IntegerFactoring.HalfAppendix.sqrtLogLog_factoring`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/HalfTheorem.lean),
of type `Factoring.SqrtLogLogConjecture`. The imported
[`Challenge.lean`](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/Challenge.lean)
defines this proposition as

$$
 \exists C\in\mathbb N,\quad
 \text{FactoringInTime}\left(n\mapsto
 C\,2^{\left\lfloor Cn/(\lfloor\sqrt{\lfloor\log_2 n\rfloor}\rfloor+1)\right\rfloor}
 \right).
$$

Here `factor = Nat.minFac`, with binary `encodeNat` input and output.
`FactoringInTime` quantifies one Mathlib `TM2ComputableInTime` machine;
`FactorsWithin` requires every stack alphabet to be finite and bounds
its time function for every input length. Thus $n$ is the actual binary
length, not the numerical input $N$, a circuit rank, or a unit-cost
arithmetic parameter. The same machine and constant cover all $N$.
Repeated minimum-factor calls also give full factorization with a
polynomial overhead.

The independent [verification report in issue 28](https://github.com/1337isnot1337/integer-factoring/issues/28)
states that Comparator accepted the theorem with both Lean and nanoda,
using only `propext`, `Classical.choice`, and `Quot.sound`. Its linked
[public run 41108289491](https://github.com/bigospeedrun/verifier/actions/runs/41108289491)
has status Success. That run used commit
`e91442d3162cae7f775e008efb2ea998c4478344`, not the later review pin.
Comparing the two complete Git trees establishes that all 105 Lean files
under `formal-appendix/` and `formal/`, both directory trees, and
`tools/check_half_appendix.sh` are unchanged. The directory tree IDs are
respectively `daeb08b3e0cf4460683ad0dfa39648ab43985a6b`
and `3036d1da05c8a5d1b367a464406a4ede5e5a4fdb`.
Source equality, rather than the later commit date, is what transfers
that verification record.

The pinned factoring challenge itself contains an unrelated `sorry`
in its original `subexponentialRate` placeholder. The inspected endpoint
does not invoke that theorem; the reported endpoint axiom set contains
no `sorryAx`. A static scan of the 105 downloaded Lean files found no
`sorry`, `admit`, new `axiom`, `unsafe`, or `native_decide` usage.
This scan supplements the kernel report; it does not replace it.

## 2. The additional evaluator and its paid interface

The two imported pins are the original factoring source
`c91cc3f4947caca8977e81a5d14244f73b5ae2b1` and Anthropic's
`formal-math` Appendix development at
`16a5ce41304fcdaea4e0be7c132e1c361dc26da5`.
The latter's
[`GeneralPieces.Main`](https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/proof/rates/GeneralPieces/Main.lean)
assembles `AppRunningTime.thmHalfPieces` and `thmRunningTime` from their
proved components. The
[`AppRunningTimeStatement`](https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/proof/statements/AppRunningTimeStatement.lean)
specifies their computational meaning.

The half pieces have $\rho=1/\sqrt2$. Their sum is a known positive
integer multiple of crossing equality, and their row/column factors
are signed integers with explicit height and evaluation bounds. The
assembled evaluator accepts **written integer tables**, not a table
oracle. It is `PolyT` in its encoded input and unary pad. For width
$\lambda$, entry bound $B$, and level $\ell$, a sufficient pad exponent
is bounded by

$$
 e_\ell K_\ell^2\lambda+
 C_0K_\ell^2\log_2(K_\ell(\lambda+B)),
 \qquad e_\ell\le0.85\,2^{-\ell/2}.
$$

The positive crossing multiplier, signed intermediate values and their
bit work are inside this evaluator contract. No rational-scalar oracle
or unpriced cancellation is introduced in the factoring adapter.

The source contract initially gives an existential sufficient `need`.
[`ExplicitPad.explicit_of_parts`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/ExplicitPad.lean)
replaces it by the actual integer expression

$$
 q=\left\lfloor\frac{P^2\lambda}{r}\right\rfloor+1+
 C_0P^2\,\mathrm{size}(P(\lambda+B)),\qquad
 r=2^{\lfloor\ell/2\rfloor},\quad P=K_\ell.
$$

The program constructs the corresponding $2^q$ unary pad. The proof
does not assume it can compute the existential `need` for free.

## 3. Why the schedule gives a square-root logarithm

For one fixed sufficiently large integer $x_0$, the evaluator schedule is

$$
 K_0=2^{x_0},\qquad g_d=2^{3d+x_0}K_d,
 \qquad K_{d+1}=g_d^2.
$$

The proved schedule formulas are

$$
 \log_2K_d=(3x_0+6)2^d-6d-2x_0-6,
 \qquad K_d<K_{d+1}\le K_d^{10}.
$$

For sufficiently large $n$, select the greatest $\ell$ with
$P^{40}=K_\ell^{40}\le n$. The actual bounded search and maximality
are in
[`LevelSelect`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/LevelSelect.lean).
Thus $n<K_{\ell+1}^{40}\le P^{400}$ and

$$
 \log_2n\le160(3x_0+6)r^2,
 \qquad r=2^{\lfloor\ell/2\rfloor}\le P.
$$

These are the inequalities used in
[`HalfSchedule`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/HalfSchedule.lean).
Consequently a proved exponent $O(n/r)$ is $O(n/\sqrt{\log n})$.
The improvement changes both the available pieces and the schedule;
substituting extra levels into our older paid upper bound would not
establish it.

## 4. The constructor, entry heights and all large loops are charged

For every requested divisor prefix, the adapter builds the original
arithmetic network, groups its nodes, and writes a $P$-vertex clique.
With $\lambda=\text{topWidth}+1$ and $B=\text{topEntryBits}$, the
formal arithmetic bounds used by the final composition include

$$
 P^2\lambda\le6000n,\qquad PB\le8000n,
 \qquad
 r q\le(6001+500C_0)n.
$$

They are instantiated in
[`SelectedPadCost`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/SelectedPadCost.lean).
Entry bounds come from the cardinality of actual local state spaces,
not from the small final divisor count. Top grouping uses $3P^8$ nodes
and explicitly searches the $P^{3P^8}$ assignments; its logarithmic
cost is bounded by $3P^9$. A row table has $2^{(P-1)\lambda}$
possible labels. Local-state enumeration, equality tests, table entries,
and input encoding are all part of the constructed program.

[`MasterPad`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/MasterPad.lean)
uses the public master exponent

$$
 E=3P^9+(P-1)\lambda+B+q
 \quad\text{and proves}\quad
 rE\le(20004+500C_0)n.
$$

Its pad pays for the grouping search, all label rows, the local state
loop and the evaluator. The concrete
[`SelectedTable`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/SelectedTable.lean)
is a written `PInst`; `selectedTable_polyT` and `selectedTable_eq`
prove both its charged construction and exact identification with the
intended clique. This is the crucial additional acquisition statement,
beyond a finite-alphabet rank identity.

## 5. Prefix counts, finite inputs and the final machine

[`SelectedPrefix`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/SelectedPrefix.lean)
evaluates the written clique and subtracts the explicitly known divisor
$1$. `selectedPrefix_eq` connects this output to the exact divisor-prefix
query. The concrete
[`SelectedFactor`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/SelectedFactor.lean)
performs the binary prefix search, with special values $2$ for input
$0$ and $1$ for input $1$. It proves both `selectedFactor_polyT` and
the unconditional `selectedFactor_correct`, supplying the evaluator and
fixed constants rather than leaving them as a final hypothesis.

[`DiscreteRate.masterExponent_le_rateQuot`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/DiscreteRate.lean)
handles all small lengths by the finite maximum of $E(n)$ below the
fixed threshold $K_0^{40}$. The program remains defined and correct
there; this finite maximum only enlarges the uniform time constant.

[`PaddedWordMachine`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/PaddedWordMachine.lean)
actually doubles a unary pad until the public exponent is reached and
invokes the constructed padded program. Its finite-alphabet compiler
gives a fixed polynomial bound of the form

$$
 q_0(E+2)(3n+2\cdot2^E+W+5)^{q_0},
$$

where $W$ bounds output encoding length. The endpoint proves
$W\le2n+5$ and absorbs this overhead using
[`PaddedMachineRate`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/PaddedMachineRate.lean).
Thus the exponent is preserved up to an absolute factor. This transfer
covers table writing, integer bit lengths, padding and machine steps;
it is not a real-RAM estimate.

## 6. Reusable frontier ideas, with their missing operation retained

The repository also contains ordinary constructive reductions, explicitly
separate from its checked half-rate endpoint. Three are relevant here.

* [The inverse-word construction](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/research/one-trace-inverse-words.md)
  has the pointwise identity $XJ_h(X)=1-(1-X^2)^{\lceil h/3\rceil}$,
  where $J_h=X\sum_{j<\lceil h/3\rceil}(1-X^2)^j$.
  For odd $X$, this supplies the inverse modulo $2^h$ with a small
  division-free circuit. Its no-wrap inverse-window test matches our
  exact dyadic interface. Summing the mask remains a separate operation.
* [Trace-dual native counts](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/research/trace-dual-native-counts.md)
  use a trace-dual basis to map one field input bijectively to candidate
  bits, followed by explicit polynomial Boolean gates for odd division.
  This removes nonuniform trace fibers and nonunit division gates.
  After an actually performed trial pretest it also reduces the needed
  count precision. None of these changes acquires the sum of the shared
  circuit over its exponentially large field domain.
* [Native parity hashes](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/research/native-parity-hashes.md)
  give direct linear hash masks and bit tags at precision one. Their
  required scalar is exactly the coefficient of $X^{2^d-1}$ in the
  circuit remainder modulo $X^{2^d}-X$. The actual masked provider is
  still open; the consumer does not infer existence from one unmasked
  parity. This is useful guidance for a precise low-precision contraction
  target, not a completed faster evaluator.

There is also an elementary [deep-root projection](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/research/deep-class-root-projection.md):
if a finite abelian group has order at most $2^L$ and
$z^{2^{2L}}=g^{2^L}$, then $g(z^{2^L})^{-1}$ is the two-primary
component of $g$, independently of the valid root returned. The root
always exists, and verification costs $O(L)$ group operations.
The arithmetic deep-root engine is not supplied, and the class-group
factoring reduction retains a separate analytic generation premise.
This review adopts the finite-group identity, not that unreviewed
analytic premise as a new unconditional factoring ingredient.

The most direct completed import is therefore the stronger uniform
tensor baseline and its paid constructor. The inverse/hash interfaces
provide concrete alternative representations of our open aggregate
readout. They do not settle the new polynomial-concentration condition
for [our moment sampler](polynomial-moment-sampling.md).

## 7. Review ledger

The source snapshot was read as text only. Both Git trees used for
comparison were nontruncated. The exact unchanged `formal-appendix`
tree hash is `daeb08b3e0cf4460683ad0dfa39648ab43985a6b`; the `formal`
tree hash is `3036d1da05c8a5d1b367a464406a4ede5e5a4fdb`.
The script [`tools/check_half_appendix.sh`](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/tools/check_half_appendix.sh)
was inspected, not executed. It pins both upstream sources, ports the
factoring modules to the Appendix toolchain, builds the bridge, and
rejects missing endpoint reports or axioms outside the three named
above. Its stated dependencies and checks match the public independent
verification report. No external proof is added to our local Lean
registry by this review.

## 8. Use the complete bound alongside the moment search

The external machine can serve as an unconditional stopping bound for
our acquired randomized moment search on the distinct-semiprime promise.
Include proper-factor verification in both procedures; return
$\min(d,N/d)$ if retaining the minimum-factor output interface.
Interleave their bit steps on separate tapes. For
each fixed input and random tape, the combined work is at most a fixed
constant times the smaller of their two complete running times, plus
polynomial initialization. The scheduler does not change either
procedure's arithmetic or the random branch's coin sequence.

If $T_{\mathrm{half}}(N)$ is the deterministic machine's running time
and fresh moment-family trials have mean cost $\mu_N$ and success
probability $s_N>0$, then

$$
 \mathbb E W_{\mathrm{combined}}\le
 O\!\left(\min\{T_{\mathrm{half}}(N),\mu_N/s_N\}
                       +\mathrm{poly}(n)\right).
$$

Indeed the pointwise minimum is bounded by either running time;
take expectations and use the fresh-restart identity. If $s_N=0$, the
deterministic bound still applies. This gives a complete algorithm with
the reviewed tensor upper bound while retaining any smaller expected
bound proved for the sampler. It does not establish that the sampler's
mean is polynomial. The construction is an ordinary composition
argument, not an additional local Lean machine implementation.
