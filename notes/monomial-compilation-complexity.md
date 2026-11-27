# Compiling constrained monomial families: upper and lower bounds

The subgroup generator construction
$c_i=a_i\prod_{j=1}^k b_j^{A_{ji}}$ can share substantially more work than
one separate product per output. Block subset tables give
$O(k^2/\log k)$ group multiplications. In a precisely restricted formal
model, this order is also necessary for almost every matrix in the
character-constrained family. Neither statement is a lower bound for
arithmetic modulo $N$, for factor extraction, or for relation acquisition.

Throughout, a square counts as one multiplication. A subgroup compiler may
also output $b_1^2,\ldots,b_k^2$; these extra $k$ squares are included in
the constructive bound below. The probability statements concern uniform
matrices, not a distribution on subgroup elements.

## 1. A streamed block construction

Let $k\ge2$ and choose

\[
 h=\lfloor\log_2 k\rfloor,\qquad q=\lceil k/h\rceil.
\]

Partition the indices of the $b_j$ into $q$ consecutive blocks of sizes
$h_1,\ldots,h_q\le h$. In a block of size $h_j$, the empty subset has
product $1$, and each singleton product is an input. Every remaining
subset can be obtained by multiplying one input by the already computed
product with that input removed. Thus the complete block table requires
exactly

\[
                         2^{h_j}-h_j-1                         \tag{1}
\]

multiplications by this procedure. Increasing binary subset index is one
valid order: remove a set bit to get a smaller index.

Initialize all $k$ accumulators at $a_i$. For each block, look up the subset
selected by that block of column $A_i$ and multiply it into the corresponding
accumulator. Empty subsets can be skipped, so $kq$ is an upper bound for
these output multiplications. Then discard the block table and proceed to
the next block. Including the $k$ squares, the complete bound is

\[
 T_{\rm block}\le
 \sum_{j=1}^q(2^{h_j}-h_j-1)+kq+k
 =\sum_{j=1}^q2^{h_j}+kq-q
 \le 2kq-q\le 2k\lceil k/h\rceil.                  \tag{2}
\]

Here $2^{h_j}\le2^h\le k$. This is $O(k^2/\log k)$ group
multiplications for every binary matrix, including matrices selected using
public character constraints. No inversion is needed after the input units
are available. The case $k=1$ uses a constant number of multiplications.

Only the current block table is retained. It has at most $2^h\le k$
entries, alongside the inputs, output accumulators and optional squares.
This is $O(k)$ group registers. For $n$-bit modular residues and an explicit
binary matrix, the retained integer and matrix payload is

\[
                              O(kn+k^2)\text{ bits}.             \tag{3}
\]

The block construction itself does not require storing all previously
computed tables or all individual factors used by each output.

The matrix must also be read honestly. Store each column as a packed bit
string, and extract its block using only the bytes intersecting that block.
At most two boundary bytes accompany its $h_j$ bits. This costs
$O(k^2)$ bit work over all columns and blocks. Repeatedly shifting or masking
an entire $k$-bit integer for every block is not automatically a constant-time
lookup in a bit-cost analysis. If an implementation starts from another
layout, conversion to packed columns is also charged.

With indexed storage and schoolbook modular multiplication, a safe arithmetic
and matrix-reading bound is

\[
 O\!\left(k^2+\frac{k^2}{\log k}n^2\right),                     \tag{4}
\]

apart from constructing the source generators, checking that they are units,
and reading or writing other protocol records. Table-address and index
bookkeeping adds at most $O(k^2)$ bit work in the corresponding indexed
memory model. If unit gcd checks are required, charge their cost separately;
for example $O(kn^3)$ is a conservative bound for $2k$ such checks.

## 2. The formal model for the lower bound

Take a free abelian group on the $2k$ independent formal generators
$a_1,\ldots,a_k,b_1,\ldots,b_k$. A program starts with these inputs and
the identity. Each counted gate either multiplies two earlier wires or
inverts one earlier wire. Its output is an **ordered list of $k$ wire
indices**, required to equal

\[
                 c_i=a_i\prod_{j=1}^k b_j^{A_{ji}},
                          \qquad 1\le i\le k.                   \tag{5}
\]

The program may be chosen separately and arbitrarily for every matrix $A$.
In particular, the argument does not require one fixed straight-line program
or charge the work of choosing its structure. All the freedom to choose
gate operands, multiplication versus inversion, and output wires is counted.
What is not allowed is an uncharged table of group elements depending on
the current $A$, a primitive that evaluates a whole monomial at unit cost,
or a representation-specific arithmetic operation outside these two gates.

Different matrices give different ordered formal output tuples: the exponent
of $b_j$ in output $c_i$ is exactly $A_{ji}$. Hence one fixed program can
produce the required tuple for at most one matrix. This remains true after
restricting $A$ to an affine family.

This is a formal computation model. Evaluated modulo a particular finite
$N$, different formal monomials may coincide, inputs may have special
relations, or another arithmetic operation may be available. Those
possibilities are not covered by the counting bound.

## 3. Counting programs with a public character constraint

Fix a nonzero row $\beta\in\mathbb F_2^{1\times k}$ and a row
$\alpha\in\mathbb F_2^{1\times k}$ before sampling $A$. The family

\[
 \mathcal F_{\beta,\alpha}
     =\{A\in\mathbb F_2^{k\times k}:\beta A=\alpha\}             \tag{6}
\]

has exactly $2^{k(k-1)}$ elements, since each column has one nonzero linear
constraint. Its uniform sampler uses $k(k-1)$ independent bits and solves
for one pivot entry in every column. This is the same matrix condition as
the binary character-constrained generator construction; it does not impose
any additional relation on the formal group inputs.

Suppose at most $T$ gates are used, and set $W=2k+T+1$. At any gate there
are at most $W^2$ ordered multiplication choices and at most $W$ inversion
choices, at most $2W^2$ in total. There are at most $W^k$ ordered output
wire choices. A shorter program can be padded with identity multiplications,
without changing any output, so the number of distinct representable tuples
with at most $T$ gates is at most

\[
                              (2W^2)^T W^k.                    \tag{7}
\]

The gate count includes the construction of any shared subset tables.
Programs with many redundant descriptions only reduce the number of distinct
tuples, so counting descriptions gives a valid upper bound.

**Explicit consequence.** For every $k\ge64$, put

\[
 h'=\lceil\log_2k\rceil,\qquad
 T_0=\left\lfloor\frac{k^2}{32h'}\right\rfloor.
\]

For uniform $A\in\mathcal F_{\beta,\alpha}$,

\[
 \Pr(\text{some program of at most }T_0\text{ gates computes (5)})
 \le 2^{-29k^2/48}\le2^{-k^2/2}.                              \tag{8}
\]

Thus all but the displayed fraction require more than $T_0$ gates, even
when a different optimal program is allowed for each $A$. Together with
(2), this gives matching $\Theta(k^2/\log k)$ order for almost all matrices
in this restricted model.

To verify the constants, $h'\ge6$ and $h'\le k/8$ for $k\ge64$.
For the second inequality, handle $k=64$ directly; on
$2^{s-1}<k\le2^s$, $s\ge7$, use $s\le2^{s-4}<k/8$.
Also $W\le k^2\le2^{2h'}$. Therefore the binary logarithm of (7) is at most

\[
 T_0(1+4h')+2kh'
 \le\frac{25}{192}k^2+\frac14k^2
 =\frac{73}{192}k^2.
\]

The family has logarithmic size $k(k-1)\ge(63/64)k^2$. Subtracting gives
$63/64-73/192=29/48$, proving (8). No independence assumption about the
outputs or their gate structure is involved.

## 4. What preprocessing and other arithmetic can change

The explicit constant in (8) uses exactly $2k+1$ initial wires. A fixed
$Q(k)$-entry table of formal monomials, chosen independently of the current
$A$, can instead be allowed by replacing $W$ with $2k+Q(k)+T+1$.
For any fixed polynomial $Q$, the same counting proof still gives
$\Omega(k^2/\log k)$ for almost all matrices, with a constant depending on
the degree of $Q$. Its construction may be charged once or separately
amortized, but it must be specified.

An exponentially large table is different: preloading every subset product
of all the $b_j$ would allow only $k$ subsequent output multiplications.
The table itself has exponential size. An $A$-dependent initial table can
even preload the answers, which is why it is expressly outside the model.

The lower bound also does not prohibit fast algorithms using the actual
integer representation of residues, small orders, coincident group elements,
addition or division in a larger algebra, a different output interface,
or direct factor exits. It does not claim that factoring requires this many
operations. Conversely, an output interface that requires the entire generic
transform cannot silently charge its scalar powers or subset products as
free primitives.

There is a concrete cheaper output contract. Let the $2k$ original units
generate $K$, write them as $g_i$, and let a known $t\in K$ have negative
Jacobi character. Put $\varepsilon_i=0$ or $1$ according as $g_i$ has
positive or negative character. Then

\[
                   h_i=g_i t^{\varepsilon_i},\qquad t^2
\]

generate exactly the character kernel in $K$. Every displayed generator
has positive character. Conversely, substituting
$g_i=h_i t^{-\varepsilon_i}$ in a kernel word leaves an even total exponent
of $t$, hence a word in the displayed generators. When the negative pivot
$t$ is itself an input generator, its corrected output is $t^2$ and is
reused. If $r$ inputs have negative character, the construction then uses
exactly $r$ multiplications, counting that square, and no inversion, apart
from acquiring the pivot and evaluating the characters. It does not compute the prescribed
ordered outputs (5), reproduce the uniform-$A$ image distribution, or
reproduce its rare $K^2$ output in the rank-two case. Thus the formal
$\Theta(k^2/\log k)$ result is not an optimality claim for constructing
some proper subgroup. A proper subgroup alone is also not a factor.

The current conclusion is specific and useful: block tables compile every
explicit binary transform with $O(k^2/\log k)$ generic group operations,
and almost every character-constrained transform needs that order within
the formal multiplication/inversion model. Reading the explicit matrix is
still quadratic in bits. Neither the compiler nor its restricted lower bound
establishes an acquisition success rate or a general factoring algorithm.
All counting, probability and bit-cost statements in this note are ordinary
proofs; no Lean verification of the program-counting model is asserted.
