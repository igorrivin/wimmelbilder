# An explicit shared-residue counting network

[`code/shared_residue_network.py`](../code/shared_residue_network.py) builds
and contracts an actual shared-digit network for

\[
x\in I_x,\qquad y\in I_y,\qquad
xy\equiv N\pmod{m_j}\quad(1\le j\le s).                     \tag{1}
\]

All modular predicates use the same digits of \(x\) and \(y\). The
auxiliary state paths are deterministic, so there is no unknown
multiplicity in its count. The contraction uses exact arithmetic modulo
two or four and reports any resource limit as inconclusive.

This implements the representation proposed in the
[tensorCSP residue review](tensorcsp-residue-review.md). It supplies a
bounded reference contraction, not a polynomial-time contraction theorem
for arbitrary factor sizes. The saved controls are in
[`shared-residue-network-checks.json`](../code/results/shared-residue-network-checks.json).

## 1. Shared digits and unique auxiliary paths

Fix base \(B=2^b\). Each operand has a most-significant-first digit list
\(d_0,\ldots,d_{h-1}\). The leading digit's domain is reduced to the
number of bits actually needed for the interval's upper endpoint; later
domains have size \(B\). Leading zeros give a unique representation of
every integer in the represented range.

For each modulus and each operand, introduce states
\(r_0,\ldots,r_h\in\mathbb Z/m_j\mathbb Z\), with factors

\[
[r_0=0],\qquad
[r_{t+1}=B r_t+d_t\pmod{m_j}].                              \tag{2}
\]

The digit variable \(d_t\) has one identity in the factor graph, shared
by every modular track. There is no separately sampled copy for each
modulus. Given the digits, (2) has exactly one state path, ending at the
represented integer modulo \(m_j\).

Intervals are enforced exactly by another deterministic chain. Its four
states are pairs of Boolean flags saying whether the current prefix is
still equal to the lower and upper endpoints. The initial state has both
flags set. A digit is rejected if it violates an endpoint whose flag is
still set; each surviving equality flag is retained exactly when the
digit equals that endpoint digit. Thus a digit string has one valid range
path if its integer is in the interval and no path otherwise. Summing
the final range state needs no additional acceptance multiplicity.

Finally, each modulus has the two-state-input predicate

\[
[r_{x,h_x}r_{y,h_y}=N\pmod{m_j}].                           \tag{3}
\]

Every factor in this construction has arity at most three. The
implementation uses a factor graph with shared variable identifiers, so
it does not allocate a high-arity COPY table. In an ordinary tensor-network
presentation, a degree-\(d\) digit variable can be replaced by a tree
of ternary COPY tensors. Its internal labels are unique when all boundary
labels agree, preserving the count. Here a digit has degree \(s+1\),
giving \(\max(0,s-1)\) ternary COPY nodes per digit. This describes the
equivalent tensorization; the code contracts the factor graph directly.

It follows that the complete integer contraction equals the number of
pairs in (1), with multiplicity exactly one. No factors of \(N\), local
field decomposition, or source solution list is supplied to the builder.

## 2. When the congruence count is the product count

The arithmetic moduli are explicitly checked to be pairwise coprime.
Primality is unnecessary for the identity. Put

\[
M=\prod_jm_j,\qquad
E=\max\{|x_{\min}y_{\min}-N|,
          |x_{\max}y_{\max}-N|\}.
\]

The intervals are nonnegative, so every candidate satisfies
\(|xy-N|\le E\). If \(M>E\), simultaneous congruence in (1) is
equivalent to \(xy=N\). The builder records this sufficient condition as
`congruence_implies_equality`. If it fails, the network still has an exact
meaning, but its contraction is only the shared congruence count.

The suite deliberately retains this distinction. For \(N=77\), both
operands in \([2,15]\), and moduli \(2,3\), there are eight shared
congruence solutions but only two integer product solutions. Their counts
modulo four differ. Adding moduli five and thirteen gives \(M=390>148\)
and exactly the two product pairs. Neither a zero modular count nor a
completed congruence contraction is silently reinterpreted as absence
of integer factors.

## 3. Unary pins and parity factor recovery

An arbitrary bit condition on either factor becomes a unary predicate on
its shared block digit. Bits beyond the represented digits are zero, so
a pin there is the appropriate constant scalar. In particular, pins on
different bits of one base-four digit retain their joint meaning.

Two useful factor-count families now need only parity.

First, on the distinct-semiprime promise, restricting

\[
2\le x\le\lfloor\sqrt N\rfloor,
\qquad \lfloor\sqrt N\rfloor+1\le y\le N-1
\]

leaves exactly one possible factor pair. Every first-factor prefix count
is zero or one. The interval automata above implement these bounds
directly.

Second, for the symmetric proper ranges \([2,N-1]^2\), the two ordered
factor pairs are \((p,q)\) and \((q,p)\). The parity after pinning
first-factor bit \(i\) to one is \(p_i\mathbin\oplus q_i\). Some bit
therefore isolates a unique ordered pair. Once such \(i\) is known,
the parity with just the two pins

\[
x_i=1,\qquad x_j=1
\]

is the isolated factor's bit \(j\). The remaining queries do not need
growing prefixes and can be evaluated independently. At most
\(2\operatorname{bitlength}(N)-1\) calls suffice, provided each requested
parity is completed exactly.

The code reuses
[`parity_factor_recovery.py`](../code/parity_factor_recovery.py) for this
protocol. Its callback is the actual capped network contraction, not the
literal reference counter used elsewhere in the tests. The declared
control uses \(N=15\), ranges \([2,14]^2\), and arithmetic moduli
thirteen and seventeen, whose product exceeds the error bound 181.
Five completed contractions return the parities

\[
\begin{array}{c|c}
\text{first-factor pins}&\text{parity}\\ \hline
x_0=1&0\\
x_1=1&1\\
x_1=x_3=1&0\\
x_1=x_2=1&0\\
x_1=x_0=1&1
\end{array}
\]

and recover the checked divisor three. The two-pin requirement is checked
in the saved transcript. A second control deliberately caps the first
join; the recovery protocol returns `oracle_inconclusive`, with no factor
or zero-parity inference. This is an end-to-end small control, not evidence
that the required family can be contracted cheaply at arbitrary sizes.

## 4. Exact capped contraction

`contract_network` works over \(\mathbb Z/2\mathbb Z\) by default and
also supports \(\mathbb Z/4\mathbb Z\). To eliminate a variable \(v\),
it collects **all** factors containing \(v\), multiplies them on their
shared union of variables, and sums over \(v\). This is the distributive
law in the specified finite ring.

The reference implementation streams the join assignments. It allocates
the new output table, not a full joined table. If \(U\) is the union
scope and \(d_u\) are the actual variable-domain sizes, it records

\[
J_v=\prod_{u\in U}d_u,\qquad
O_v=\prod_{u\in U\setminus\{v\}}d_u.                       \tag{4}
\]

These are respectively the streamed assignment count and allocated output
size. Caps are checked against both, their cumulative work, and the live
table storage. Storage accounting includes the retained immutable source
tables, all live intermediate tables, and the new output before consumed
intermediates are released. It counts coefficient slots, not Python
object overhead or process memory.

Every scalar factor is multiplied into a scalar accumulator. A declared
variable appearing in no factor contributes its domain cardinality.
Thus disconnected components and unused variables are not discarded.
A scalar or complete intermediate table which is zero in the chosen
ring certifies a zero contraction in that ring and permits an early exit.
This need not mean zero as an integer count.

Coefficient products and additions modulo two or four are constant-bit
operations. The recorded `index_updates` are integer multiply-add
operations, not individual bit operations. Their bit cost must also
charge the lengths of mixed-radix indices and domain products. For
example, a direct bound for a completed step is

\[
O\!\left(J_v\left[t_v+
\sum_{f\ni v}|\operatorname{scope}(f)|
\operatorname{poly}(1+\log J_v)\right]\right),                \tag{5}
\]

where \(t_v\) is the number of incident factors. The saved shapes make
this additional accounting explicit. An unfinished cap returns
`resource_limit` with its trace and pending shape; it has no count value.

The supplied order first eliminates the range states, then the two
accumulator tracks for each modulus, and finally the shared digits.
This preserves all inter-modulus correlations. It can still produce a
table on all factor digits. The implementation makes no polynomial
contraction claim for this order.

## 5. Encoding size and unallocated large descriptors

Let \(H=h_x+h_y\), let \(D\) be the sum of the individual digit-domain
sizes, and let \(s\) be the number of arithmetic moduli. Before additional
bit pins, the builder uses exactly

\[
V=(s+2)H+2s+2,\qquad
F=(s+1)H+3s+2
\]

variables and factors. Its explicit dense local tables contain

\[
(D+1)\sum_jm_j^2+2\sum_jm_j+16D+8                           \tag{6}
\]

coefficient entries. The accumulator/range transitions have at most
\(D(\sum_jm_j+4)\) nonzero entries. These formulas show a polynomial-size
encoding when the number and numerical sizes of the moduli and the block
alphabet are polynomially bounded. They are not bounds on contraction
intermediates.

The saved architecture-only records use two operands of at most 2048 or
4096 bits, base four, and consecutive primes until their product reaches
\(2^{2n}\). These are exact dimension calculations, with **no local
tensor tables or contraction intermediates allocated**:

The displayed product-error guarantee assumes \(0\le N<2^{2n}\),
which includes every \(n\)-bit input \(N\). No particular large
semiprime is selected for these descriptor calculations.

| Factor bit bound | Moduli | Largest modulus | Product bits | Variables | Dense local entries |
|---:|---:|---:|---:|---:|---:|
| 2048 | 419 | 2897 | 4104 | 863048 | 8723065134950 |
| 4096 | 759 | 5783 | 8202 | 3118576 | 125754049363898 |

The dense entry counts already greatly exceed the executable builder's
caps. Moreover, a conservative trackwise join bound has bit lengths 4108
and 8205 respectively. The descriptors therefore expose the actual
remaining size issue; they are not large factoring or large contraction
experiments. More compact local storage could improve the encoding
constants, but a further theorem is needed for compressed joins and
shared interval filtering.

## 6. Reproduction and exact scope

Run the bounded suite with

```sh
python3 code/shared_residue_network.py \
  --output code/results/shared-residue-network-checks.json
```

It checks 12 declared networks and completes all 24 requested modulo-two
and modulo-four counts. Seven networks are oriented prefix controls;
the others include symmetric factor ranges, a base-four representation,
and the deliberately insufficient-modulus example. Independent literal
pair enumeration supplies the comparison counts. A separate check follows
760 complete digit strings through the stored local transition tables,
verifying uniqueness and exact interval membership.

Six bit-pin controls include pins within a base-four digit and out-of-range
leading-zero bits. The disconnected control consists of two independent OR
relations, a free three-valued variable and scalar weight three; its full
count is 81, and both modular contractions retain all four contributions.
Five construction caps and seven contraction caps are exercised, as is the
inconclusive parity-recovery branch.

Across the 24 main contractions, the largest streamed join has 46208
assignments, the largest output table has 2432 entries, and the largest
retained-source-plus-intermediate storage is 28319 coefficient slots.
These are bounded structural checks of one exact representation. They
establish neither an inverse-polynomial factor-acquisition rate nor a
polynomial bound for arbitrary multiplication networks.
