# Raw carry incidence plans at the saved large inputs

The new planner acquires a legal balanced ownership schedule for every
variable of the raw witnessed source, using an explicit incidence formula.
It does not regenerate all source rows or construct dense equation masks.
The normalized tree compiler separately acquires its incidences after
preprocessing and source-list normalization; these two plans must not be
identified.

## Exact raw first and last occurrences

Let V=αβ and number scalar carry constraints by jα+i, followed by the
odd, leading-a and leading-b pins at V,V+1,V+2. Incidence means presence
in the polynomial **or any of its supplied witness forms**.

The variable a_t first occurs at max(0,t−1) and last occurs at
(β−1)α+t, except a_0 ends at V and a_(α−1) ends at V+1. A state variable
C_(j,t), 1≤j<β, first occurs at (j−1)α+t. For t>0 its last occurrence
is jα+t. For t=0 the common selector makes it occur throughout the
current word, ending at jα+α−1; C_(β−1,0) ends at V+2.

These statements follow directly from the witness roles: current state,
next state, adjacent bit and shared low selector. The affine witness
forms retain these occurrences regardless of the public digit values.
They are properties of the complete raw representation, even where the
polynomial alone has cancellations.

The smallest midpoint-tree interval containing a variable's first and
last occurrences contains every occurrence. No child of that interval
contains them all. Assign an unprotected variable to that node and sum
it there exactly once. Factor coordinates are protected. The planner
hashes every variable's first/last positions, containing interval and
protection flag; its output stores counts by owner interval and depth.

For V variables and I=V+3 leaves, acquisition uses O(V log I) interval
comparisons and polynomial-bit arithmetic. The implementation streams
variable descriptors and retains only the occupied owner counts. These
counts are not measurements of process memory. In the equal even-width
cases considered here, the raw root interface has 2α+1 shared variables:
α factor bits, α bits of the middle state, and one additional low selector
bit. The literal interface width therefore grows with the word length;
any smaller effective interface would need an acquired quotient or other
representation.

## Declaration and results

The [declaration](../code/results/large-carry-incidence-declaration.json)
fixes the two saved public N/length inputs, the source bindings, and a
variable cap before one two-input execution. No factor fields enter the
planner. Every ownership descriptor is hashed in the declared binary
encoding. There is no restart or omitted traversal.

| Input bits | Variables visited | LCA comparisons | Root shared variables | Occupied private-owner nodes | Seconds |
|---|---:|---:|---:|---:|---:|
| 2048 | 1,048,576 | 9,438,722 | 2,049 | 1,024 | 2.576 |
| 4096 | 4,194,304 | 41,946,114 | 4,097 | 2,048 | 10.527 |

The [full record](../code/results/large-carry-incidence-runs.json) has
SHA256 `7074f178bc9f5f3654fcf5edaf6d3443a21f82d024bc7d671c7f1e72c5c0e392`.
Together the traversals visit 5,242,880 variables and hash 125,829,120
descriptor bytes in 13.103 seconds. The saved integer-bit counters are
selected declared proxies, not an exact machine-operation clock.
These are real input-size scheduling measurements, not factorization
or normalized-message acquisitions.

## Independent checks

The [small-source checker](../code/check_carry_incidence_plan.py) enumerates
actual sparse generator records for 167 models through α=8,β=9. It
compares all 4,616 variable spans against the formula and chooses the
smallest containing node by an independent full interval-tree search.
All 5,117 source rows and the variable preflight control pass.

The [large checker](../code/check_large_carry_incidence.py) independently
reconstructs the raw neighbor-variable incidence sets and accumulates
first/last positions. It finds each owner by ascending the first leaf's
ancestor path, without calling either producer helper. It replays all
5,242,880 ownership descriptors. Both complete hashes and every owner
count agree. This additional audit takes approximately 46.15 seconds;
its work is separate from the producer measurements. The
[audit record](../code/results/large-carry-incidence-audit.json) binds its
source, declaration and producer data. It checks the raw incidence
schedule, not any dense preprocessing, tensor value or factor readout.
