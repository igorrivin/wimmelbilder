# Verified power graphs and positive relation extraction

A polynomial-size graph can compress many possible power relations without
enumerating its cycles. The extractor below either finds a checked factor,
produces a positive relation for its designated root, or reports that these
readouts did not succeed. Acquiring a useful graph at an inverse-polynomial
rate remains a separate, unresolved requirement.

The implementation is [relation_graph.py](../code/relation_graph.py). It uses
only the standard library and receives no factors or element orders.
The [saved checks](../code/results/relation-graph-checks.json) are bounded
controls, not an estimate of a general acquisition probability.

## 1. Edges, tree certificates, and the torsion precaution

Let the vertices be units $x_0,\ldots,x_{v-1}$ modulo $N$, with designated
root $x_0=u$. An oriented edge $(i,j,a,b)$ asserts

$$
x_i^a=x_j^b\pmod N,\qquad a,b>0.                 \tag{1}
$$

The reverse traversal swaps $a,b$. Self-loops and parallel edges are allowed.
All node gcds are checked. Each edge is checked by two modular powers and
$\gcd(x_i^a-x_j^b,N)$: a proper gcd is already a factor, gcd $N$ verifies
the edge, and gcd $1$ rejects it. A zero node is rejected. The implementation
checks the whole supplied graph before using its edges; verification work is
charged even if an earlier part could have sufficed.

Choose a spanning tree in the root's component. Store **unreduced** positive
integers $(A_i,B_i)$ satisfying

$$
u^{A_i}=x_i^{B_i},\qquad (A_0,B_0)=(1,1).        \tag{2}
$$

Traversing edge $(i,j,a,b)$ sets $A_j=A_i a$, $B_j=B_i b$.
Indeed, $(u^{A_i})^a=(x_i^{B_i})^a=(x_j^b)^{B_i}$.
This proof uses only powers of the indicated elements, so the tree and join
identities also hold in noncommutative groups.

Reducing $A_i/B_i$ is legitimate for comparing rational weights, but does
**not** preserve (2). For example, modulo $15$, $u=-1$, $x=1$ satisfy
$u^2=x^2$, whereas $u\ne x$. No exponent cancellation is assumed.

## 2. An inconsistent edge supplies a root relation

For any verified edge $(i,j,a,b)$ whose endpoints are reachable, (2) gives

$$
u^{A_i a B_j}=x_i^{B_i a B_j}
             =x_j^{b B_i B_j}=u^{A_j b B_i}.     \tag{3}
$$

If its two displayed exponents differ, then

$$
M=|A_i a B_j-A_j b B_i|>0,\qquad u^M=1.         \tag{4}
$$

The code checks this final modular identity as well. The certificate describes
the walk from the root to $i$, across the edge, and backwards from $j$ to the
root. Its length is at most $2v-1$. It need not be a simple cycle.

Writing $P_i=A_i/B_i\in\mathbb Q_{>0}$, an edge is consistent exactly when
$P_i a=P_j b$. If every reachable edge is consistent, multiplying these
identities around any closed walk gives $\prod a=\prod b$. Conversely, if
some closed walk in the component has unequal products, at least one edge
fails this test. Thus one spanning tree and one edge scan suffice to find
an inconsistent walk whenever one exists; there is no exponential cycle
enumeration. The code compares unreduced cross-products, without computing
reduced rational potentials.

An inconsistent cycle in a **different** component does not establish a
relation for $u$. The implementation does not use it for that purpose.

There is also a useful balanced case. If a reachable $x_i=1$, (2) immediately
gives $u^{A_i}=1$ with $A_i>0$. More generally, a separately verified positive
annihilator $x_i^q=1$ would give $u^{A_iq}=1$. The current code implements the
identity case; it does not assume known orders for other vertices.

## 3. Normalization defects can factor in a balanced graph

Although dividing the exponents in (2) is invalid, its defect is useful.
Let $g=\gcd(A_i,B_i)>1$ and, in the commutative unit group modulo $N$, set

$$
h=u^{A_i/g}x_i^{-B_i/g}.
\qquad h^g=u^{A_i}x_i^{-B_i}=1.                  \tag{5}
$$

This identity requires commutation, unlike the tree and join identities.
The modular unit group supplies it. Computing the inverse is legitimate
because the node gcd was checked.

After the identity and inconsistent-edge branches, the default implementation
examines these tree-pair defects. It verifies $h^g=1$, tests
$\gcd(h-1,N)$, and, if appropriate, applies ordinary halving with the known
annihilator $g$. For $g=2^s t$ with $t$ odd, compute $h^t$ and square until
the first identity. Only the predecessor of that identity needs an additional
gcd. There are at most $s$ squarings and one such gcd. All proper divisors
returned by either branch are checked gcd outputs.

For example, $N=77$, $u=9$, $x=2$, and the single edge $u^2=x^2$ have
consistent weights and no identity vertex. Nevertheless $g=2$, $h=43$,
and $\gcd(h-1,77)=7$. A second saved control has $u=6$, $x=3$, $A=B=30$:
$h=2$, the first gcd is $1$, and halving obtains the factor $7$.

These are direct factor exits. The exponent $g$ annihilates $h$, not
necessarily the original fresh $u$, and is never advertised as a certificate
for $u$. No uniformity or independent local distribution of the derived $h$
is assumed. Defect inspection is optional, and the code does not claim to
enumerate every possible torsion readout of the graph.

## 4. Which shared-power graphs are tautological?

Suppose nodes are constructed as $x_i=u^{e_i}$ with known positive integer
labels $e_i$, $e_0=1$, and every supplied edge is justified by the integer
identity

$$
                         e_i a=e_j b.           \tag{6}
$$

Then $P_i=e_i$ is a consistent potential. No inconsistent cycle can result.
Moreover $A_i=e_i B_i$ along each rooted tree path, so every normalization
defect is exactly $1$. This covers edges obtained merely by reassociating
power operations or multiplying their known integer exponents. It remains
true if the choices are adaptive. It does not depend on a random-graph model.

The generalization with $e_0\ne1$ is similar: integer equality
$e_0 A_i=e_i B_i$ still makes each reduced defect exactly $1$.
An actual identity node $u^{e_i}=1$ remains a useful exception; recognizing it
has acquired a positive relation, not a tautological equality over integers.

A true modular collision supplies another exception. If $u^h=u^k$ with
$h\ne k$, an equality edge between the corresponding table nodes breaks
(6) and certifies $u^{|h-k|}=1$. The saved triangle has nodes $2,4,16$
modulo $77$. The edges $2^2=4$, $4^2=16$, $2^4=16$ are balanced and do not
produce a relation. Replacing the last edge by $16^8=2^2$ produces $M=30$.

Other possible acquisition mechanisms include verified cross-power edges
between independently generated small bases, or between units produced by
affine/algebraic transformations. Their integer exponent labels need not be
known or consistent. But verifying a proposed edge cheaply is not a proof
that sufficiently many such edges exist, can be found cheaply, connect to
the sampled root, or produce a nontrivial readout. Parallel edges with
different ratios are sufficient; acquiring them is the substantive event.

## 5. Explicit bit cost and caps

Let $n=\operatorname{bitlength}N$, let $e$ be the edge count, and suppose each
positive label has at most $L$ bits. Set

$$
                         H=(2v-1)L+1.
$$

Every tree exponent has at most $(v-1)L+1$ bits; the joined products and the
positive difference in (4) have at most $H$ bits. The input graph, not the
number of its possible cycles, determines these bounds. Constructing the
graph is a separate cost and must be added.

Before modular work or adjacency allocation, the code caps vertices, edges,
modulus bits, label bits, and $H$. Reading and validating the explicit input
still costs work. A resource exit means the requested computation was not
completed. It is not a mathematical miss. Invalid syntax raises an error;
a well-formed false edge returns `invalid` or a checked factor.

Without defects there are at most $2e+1$ modular powers, $v+e$ gcds, $2(v-1)$
tree multiplications, and $4e$ join multiplications. Defects add at most $v$
integer gcds of $H$-bit quantities, $v$ modular inversions, $4v$ modular
powers, $vH$ squarings, and $2v$ modular gcds. The actual counters are saved.
These are upper bounds; extraction stops on its first successful readout.

Using schoolbook multiplication/division and a conservative cubic Euclid
bound, a safe total for verification and extraction is

$$
O\bigl((eL+vH)n^2+(v+e)n^3+(v+e)H^2+vH^3\bigr). \tag{7}
$$

The final term may be omitted when defects are disabled. Stored tree products
occupy $O(vH)$ bits; parent pointers, explicit graph storage, and defect records
are additional polynomial storage. Halving saves its initial and final state
and square count, not an exponentially expanded power or every possible path.
The plan's `retained_tree_product_bits_bound` concerns only those tree products,
not total serialized input/output. Numerical exponent values may be enormous;
binary modular powering pays for their bit lengths.

## 6. Checks, formal scope, and the remaining acquisition premise

Run:

```sh
python3 code/relation_graph.py check
python3 code/relation_graph.py extract graph.json
```

An input JSON has `N`, canonical `nodes`, `edges` of the form `[i,j,a,b]`,
optional `root`, and optional `caps` matching the function's keyword arguments.
The default root is vertex zero. To omit the torsion-defect branch, include
`"check_defects": false` in `caps`.

The saved suite checks 19 explicit controls and 1,944 small verified graphs.
Controls include reverse tree traversal, a disconnected inconsistent cycle,
false-edge and raw-node factors, an odd-order defect miss, the torsion trap,
five preflight caps, and actual modular powers with 4,097-bit labels. Every
reported tree equality and output relation is checked directly. The finite
graphs retain both successful and unsuccessful cases; their outcomes imply
no general success rate. No large-input benchmark is needed for this algebraic
compression step.

The checked [VariablePowerCycle](../formalization/Wimmelbilder/VariablePowerCycle.lean)
separates the chain/closed-walk theorem from
[RootedRelationGraph](../formalization/Wimmelbilder/RootedRelationGraph.lean),
which checks rooted two-path joining and the commutative normalization-defect identity. A graph
search implementation, its resource accounting, or a probability of useful
edge acquisition is not implied merely by proving those algebraic identities.

For the [accepted-relation reduction](polynomial-reduction.md), the outstanding
target is now a public graph builder with polynomial work and bit bounds
which, on a fresh uniform unit, produces a verified positive root relation
or a checked factor with inverse-polynomial probability, uniformly over the
promised semiprimes. Any adaptive version must give the corresponding bound
conditional on each old history. Under the semiprime promise, a checked factor
can itself be converted to a global certificate $(p-1)(q-1)$, if needed by the
reduction. All timeouts, false edges, and rejected graphs count against the
acquisition rate. Nothing here conditions accuracy on completion or assumes
independence among graph edges, paths, or probes.

The extractor removes exponential cycle search from that target. It does not
establish the missing acquisition probability.
