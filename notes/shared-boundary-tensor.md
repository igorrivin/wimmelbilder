# One exact shared-separator contraction on an acquired arithmetic boundary

The [producer](../code/shared_boundary_tensor.py) extracts the two cubic
relations already acquired for the canonical \(N=130813\) state, builds
two local tables, and contracts them over their common variables. The
result is **84 assignments**. The [saved record](../code/results/shared-boundary-tensor-checks.json)
binds the original preimage, its independent audit and both source hashes.
No factors enter table construction, and the producer does not enumerate
the full seven-variable assignment set.

This demonstrates exact sharing on one actual acquired multiplication
boundary. It is not a factor readout, a proof of small contraction width
for multiplication, or a general polynomial-time algorithm. Acquiring the
source preimage was a separately charged earlier computation.

## The two relations and their shared variables

The source is trial 14 of
[the cubic boundary continuation](higher-boundary-completion.md).
Substitute its two endpoint pins, then row-reduce the remaining cubic
space. The non-alias space has dimension two. Write \(x_0,\ldots,x_6\)
for the seven middle first-factor bits. The two rows have monomial-mask
supports
\[
 A:\ \{5,8,9,10,12,14,18,19,21,24\},\qquad
 B:\ \{64,66,68,70,72,74,76,96,98,100\}.                 \tag{1}
\]
Mask \(m\) means \(\prod_{i:m_i=1}x_i\), with coefficients in
\(\mathbb F_2\). The producer derives these rows from the frozen source
preimage; it does not use fixture factors to select or construct them.
The relation choice is the one previously identified, with no new search
or tuning.

Their scopes are
\[
 \operatorname{vars}(A)=\{0,1,2,3,4\},\qquad
 \operatorname{vars}(B)=\{1,2,3,5,6\}.
\]
Thus \(s=(x_1,x_2,x_3)\) is the shared separator. The private variable
pairs are \(a=(x_0,x_4)\) and \(b=(x_5,x_6)\). Define natural-number
tables
\[
 T_A(s)=\sum_{a\in\{0,1\}^2}[A(s,a)=0],\qquad
 T_B(s)=\sum_{b\in\{0,1\}^2}[B(s,b)=0].                 \tag{2}
\]
Each table requires exactly \(8\cdot4=32\) evaluations of one five-bit
local polynomial. All private assignments, including multiplicities, are
retained in the count. The result also saves four-bit local validity masks
as small certificates for the entries.

The table index is \(s_0+2s_1+4s_2\), where
\((s_0,s_1,s_2)=(x_1,x_2,x_3)\):

| Index | \(T_A\) | \(T_B\) | Product |
|---:|---:|---:|---:|
| 0 | 4 | 3 | 12 |
| 1 | 3 | 4 | 12 |
| 2 | 3 | 4 | 12 |
| 3 | 2 | 3 | 6 |
| 4 | 2 | 3 | 6 |
| 5 | 3 | 4 | 12 |
| 6 | 3 | 4 | 12 |
| 7 | 4 | 3 | 12 |

## Why the contraction counts the shared problem

For each fixed \(s\), the two private variable sets are disjoint.
Distributivity therefore gives
\[
 \begin{aligned}
 C&=\sum_s\sum_a\sum_b [A(s,a)=0][B(s,b)=0]\\
  &=\sum_s T_A(s)T_B(s)=84.                              \tag{3}
 \end{aligned}
\]
There is one separator assignment \(s\) in this expression. Replacing
the two occurrences by independent separator assignments defines a
different problem on ten variables, whose count is
\[
 \left(\sum_sT_A(s)\right)\left(\sum_sT_B(s)\right)
 =24\cdot28=672.                                        \tag{4}
\]

Separately, \(A=0\) allows 24 of its 32 local assignments, and \(B=0\)
allows 28. Lifted to the seven-variable domain, those counts are 96 and
112. In this particular instance, the product of the two marginal
probabilities happens to give the same joint count:
\(128(96/128)(112/128)=84\). Thus this fixture is **not** a numerical
counterexample to independence of the two zero events. Equation (3)
justifies the result without needing that coincidence; nonconstant tables
retain their shared separator throughout the computation. Dividing an
independently contracted count by eight is not a general replacement for
(3).

The count agrees with the pre-existing independent exhaustive boundary
count in [the audit](higher-boundary-completion-audit.md). That value is
consulted only after compiling and contracting the local tables. No new
full seven-bit enumeration is performed by this producer. Enumerating
monomial descriptors during endpoint elimination is distinct from
enumerating assignments.

## Explicit acquisition and representation costs

The new local-table computation performs 64 polynomial evaluations and
640 monomial tests/parity XORs, because each row in (1) has ten terms.
It uses 64 additions to accumulate local entries and 16 further additions
for the separate local totals. The actual contraction uses eight integer
multiplications and eight additions. Coordinate assembly and the 16
validity-mask population checks are reported separately. Reading the
bounded input artifacts, endpoint substitution, exact row extraction,
validation and serialization remain separate work; the local-table counts
are not a total runtime or memory measurement.

As logical payload, the 20 input monomial masks occupy 140 bits when packed
at width seven. The 16 compiled counts lie in \(\{0,1,2,3,4\}\), so
they need 48 packed bits. The optional local validity certificates need
another 64 bits. Eight products need at most five bits each, and a final
count on seven variables needs at most eight bits. These are representation
sizes, not Python object sizes. No large tensor is allocated.

This sharing avoids reevaluating each local predicate for all assignments
of the other predicate's private variables. It establishes no analogous
separator bound for the full multiplier or for other acquired relation
families. In particular, 84 allowed boundary words do not satisfy the old
sixteen-candidate factor-readout limit.

```sh
python3 code/shared_boundary_tensor.py \
  --output code/results/shared-boundary-tensor-checks.local.json
```

[SharedSeparator.lean](../formalization/Wimmelbilder/SharedSeparator.lean)
kernel-checks `shared_separator_contraction` over any commutative semiring,
and `shared_assignment_indicator_product` and
`shared_separator_conjunction_count` for predicates on the same assignment.
Its `supplied_separator_contraction_84` and
`supplied_separator_marginal_totals` check the displayed tables, their
contraction 84 and totals 24 and 28. The pinned Lean 4.35.0 check uses only
standard Lean axioms, with no placeholders or custom axioms. Acquiring
these tables from the arithmetic preimage, source linkage and operation
counts remain the separately checked Python computation.
