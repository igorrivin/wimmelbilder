# Exact pinned counts for a disjoint bilinear parity column

The [checker](../code/check_bilinear_column_counts.py) and
[saved result](../code/results/bilinear-column-counts-checks.json) verify the
integer count of
\[
 q(a,b)=\sum_{i=0}^{m-1}a_i b_i\pmod2,
 \qquad q(a,b)=c,
\]
under arbitrary unary pins on the \(2m\) Boolean input bits. Each bit is
free, pinned to zero, or pinned to one. The bit order in the artifact is
\(a_0,b_0,a_1,b_1,\ldots\).

This is **one abstract multiplication parity column with disjoint pairs**.
It is not a full multiplication circuit, an integer product constraint,
a carry computation, a prefix-factor count, or a factoring experiment.
Different columns of an actual multiplier reuse operand bits and cannot
be counted by multiplying these column counts.

## Exact formula and its hypotheses

Let \(e_i\) and \(o_i\) be the numbers of locally allowed assignments to
\((a_i,b_i)\) with product zero and one, respectively. The nine possible
pin patterns give

| Pin on \(a_i\) | Pin on \(b_i\) | \(e_i\) | \(o_i\) |
|---|---|---:|---:|
| free | free | 3 | 1 |
| free | 0 | 2 | 0 |
| free | 1 | 1 | 1 |
| 0 | free | 2 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | free | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Because the pairs are disjoint and every restriction is unary, the
allowed assignment set is the Cartesian product of these local sets.
Write \(E,O\) for its even- and odd-output counts. Then
\[
 T:=E+O=\prod_i(e_i+o_i),\qquad
 D:=E-O=\prod_i(e_i-o_i).
\]
The first equality counts all allowed assignments. For the second,
sum the sign \((-1)^{\sum_i a_i b_i}\), which factors into the product of
the local signed sums. Therefore
\[
 \boxed{\quad C_c=\frac{T+(-1)^cD}{2},\qquad c\in\{0,1\}.\quad}
\]
The numerator is an even nonnegative integer. The difference \(D\) must
be treated as signed: a pair pinned to \((1,1)\) contributes \(-1\).
The division is performed over the integers, not by assuming two is a
unit modulo two or four. Once the exact count is obtained, its residue
modulo either modulus is available.

For \(m=0\), both empty products are one. There is one empty assignment,
its parity is zero, and the formula gives \((C_0,C_1)=(1,0)\). This edge
case is included in the declared tests.

An independent recurrence starts at \((E_0,O_0)=(1,0)\) and updates
\[
 E_{i+1}=e_iE_i+o_iO_i,\qquad
 O_{i+1}=o_iE_i+e_iO_i.
\]
This follows by distinguishing whether the next local product preserves
or reverses the running parity. In the checker, this path acquires each
\((e_i,o_i)\) by explicitly testing all four local assignments; it does
not use the formula implementation's nine-entry lookup or its two
products.

The compact count does not require a smaller linear translation
quotient. In the unpinned case,
\[
 q(a+u,b+v)+q(a,b)
 =\sum_i(v_i a_i+u_i b_i+u_i v_i).
\]
This is identically zero only when \(u=v=0\). Thus a representation
\(q=\bar q\circ L\) through a linear map must have trivial kernel and
rank \(2m\). The same holds for either Boolean level-set indicator.
Nevertheless, the displayed counting formula takes polynomial bit work.
This observation concerns this polynomial and this type of quotient,
not arbitrary counting representations.

## Declared exhaustive small checks

Before execution, the grid was fixed to \(m=0,1,2,3,4\), every ternary
pin pattern, and both output parities. Literal validation enumerates only
the assignments compatible with the pins and evaluates the XOR of the
pair products directly.

| Pairs \(m\) | Input bits | All pin patterns | Compatible assignments across those patterns |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 |
| 1 | 2 | 9 | 16 |
| 2 | 4 | 81 | 256 |
| 3 | 6 | 729 | 4,096 |
| 4 | 8 | 6,561 | 65,536 |

All **7,381** patterns and **14,762** parity counts agree between the
product formula, independent recurrence, and literal enumeration. The
literal audit evaluates 69,905 compatible assignments and 274,960 local
pair products, with the same number of running-parity XORs. The identity
\(16^m\) for the fourth table column follows because each bit contributes
two assignments when free and one under either fixed pin.

Every small pattern's two counts, total count and signed difference are
retained. A base-three pattern code specifies the full pin list, with
digits zero/one/two denoting free/pin-zero/pin-one. The literal enumerator
rejects more than four pairs. Five validation controls also check odd
input width, invalid pins, Boolean-as-integer pins, the 4,096-bit input
limit, and the separate literal-domain limit.

## Actual-size count arithmetic, with no large domain enumeration

The second declared grid uses \(m=1024,2048\), meaning **2,048 and 4,096
Boolean input bits**, respectively. These are not semiprime input sizes.
Each scale has exactly eleven predetermined pin cases:

- no pins;
- \(a_0=0\) and \(a_0=1\);
- all four values of the same-pair pins \((a_0,b_0)\);
- all four values of the different-pair pins \((a_0,a_1)\).

All 22 cases, comprising 44 exact counts, agree with the independently
implemented recurrence. No complete large assignment is enumerated.
For the no-pin case, a third closed expression is also checked:
\[
 C_0=2^{2m-1}+2^{m-1},\qquad
 C_1=2^{2m-1}-2^{m-1}\qquad(m\ge1).
\]
The even/odd count bit lengths are 2,048/2,047 and 4,096/4,095 at the two
scales. Exact integer counts, sparse pins, local-pattern histograms and
both implementations' work ledgers are saved for every case.

## Arithmetic costs and proof scope

The formula acquires \(m\) local table entries, performs \(2m\)
multiplications, \(m+1\) additions, \(m+1\) subtractions and two exact
halvings. Both output parities share the same products. Every product
update multiplies a growing integer by a constant of absolute value at
most four. Intermediate integers have at most \(2m+1\) magnitude bits.
Consequently this sequential implementation uses \(O(m^2)\) elementary
bit work and \(O(m)\) working bits, including the explicit pin list but
excluding the retained audit records. This is a sufficient upper bound,
not an optimality claim.

The ledger charges a conservative schoolbook arithmetic proxy: a
multiplication costs the product of its two operand lengths, an addition
or subtraction costs the larger length plus one, and a halving costs the
numerator length. Zero is charged one bit. Local truth tests, input-pin
visits and literal-audit work are separately recorded. These proxies do
not include Python interpreter, assertion, metadata, histogram-key or
JSON serialization overhead, and are not reported as measured machine
bit-operation counts.

For example, the two no-pin formula runs have proxy totals 4,209,669 and
16,807,941; the independent recurrence has totals 8,390,666 and
33,558,538. Those are counts under the declared arithmetic model, not a
timing-based speedup claim. The recurrence uses \(4m\) multiplications,
\(2m\) state additions and separately charged local-count increments,
and has the same polynomial bit-work bound.

The saved artifact binds the final checker source by SHA-256. The proofs
above are ordinary finite counting arguments; this audit does not claim
that the complete theorem or Python implementation has been formalized
in Lean. Exhaustive small checks and the large recurrences verify the
declared instances and arithmetic paths. They do not establish a compact
counting representation for the shared-variable, carry-constrained full
multiplication network.
