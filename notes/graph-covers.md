# Graph covers, succinct transport, and scalar certificates

Graph covers can change which units satisfy a power-relation graph. They do
not generally preserve the base graph's scalar exponent. The fixed-alphabet
containment in [critical-path.md](critical-path.md#4-what-the-present-acquisition-mechanisms-remove)
has a different, narrower statement: its vertex bound counts the **entire
explicit lifted graph**. Polynomial-size covers remain within that statement;
succinctly represented covers of larger degree need a separate cost analysis.

There are useful succinct transports whose closure produces a polynomial-bit
relation. Consequently, neither a large cover degree nor a small base graph
alone settles acquisition. One must specify the transport, the source label,
how closure is checked, and what positive integer certificate is extracted.

## 1. A cover need not have the base exponent

Consider a directed loop labeled by the relation $x^2=x$. On a group, its
only label is $x=1$. Its directed $k$-cycle cover instead has equations

\[
x_i^2=x_{i+1}\quad(0\le i<k),\qquad x_k=x_0=u.
\]

Writing $x_i=u^{2^i}$ gives the exact closure condition

\[
                         u^{2^k-1}=1.                 \tag{1}
\]

Thus a cover can accept nonidentity roots that the base loop rejects. For
example, modulo $91$, $9^2=81$ and $81^2=9$, so the two-cycle closes and
$9^3=1$, although $9^2\ne9$. This is a counterexample to a claim that covers
preserve the **base** annihilator. It is not a counterexample to a bound that
uses the lifted graph's size. Vertex labels need not be injective; a graph
cover is a combinatorial covering, not an embedding of its vertices in the
unit group.

More generally, a constant-label cycle with $x_i^a=x_{i+1}^b$, $a>b\ge1$,
gives

\[
                         u^{a^k-b^k}=1.                \tag{2}
\]

For $b=1$ the labels are constructed directly by repeated powering. For
general $b$, (2) follows from supplied valid labels and edges; constructing
the intermediate roots is an additional task. A repeated lift of a longer
base walk similarly replaces its accumulated products $A,B$ by $A^k,B^k$.

For a fixed $k$, the exact acceptance fraction of (1) among uniform units
modulo distinct primes $pq$ is

\[
 \frac{\gcd(2^k-1,p-1)}{p-1}
 \frac{\gcd(2^k-1,q-1)}{q-1}.                       \tag{3}
\]

The cover identity supplies this arithmetic condition, not a general lower
bound for its frequency.

## 2. What the polynomial explicit-cover bound actually says

If every possible lifted cycle has length $1\le k\le R$, the one public
integer

\[
 P_R(a,b)=\prod_{j=1}^{R}(a^j-b^j)                  \tag{4}
\]

annihilates every root accepted by one of these cycles. For $a\ge2$ it is
positive and at most $a^{R^2}$, so it has $O(R^2\log a)$ bits and can be
constructed with polynomial work when $R$ and the label bit lengths are
polynomial. This does not assert that testing (4) is equivalent to selecting
one cycle: its kernel may be larger than the union of the individual kernels.

The general fixed-alphabet argument uses the total number $V$ of explicitly
represented lifted vertices, not the number of vertices downstairs. A
spanning tree and one edge join use at most $2V-1$ scalar labels in each
joined exponent product. With a constant-size alphabet, the two products
in a positive difference certificate
therefore belong to a polynomial-size list of monomials in those labels.
The product of all nonzero pair differences, together with the monomials
needed for identity vertices, gives the public containing exponent.

A polynomial-size cover introduces new paths and may introduce new useful
relations, as in (1); those new relations are included when this compiler is
run with the correct $V$. The compiler does not bound direct factor exits
from nodes, edge differences, or normalization defects. It also does not
bound covers with exponentially many represented vertices by pretending
that their base graph is the whole input.

## 3. Two succinct cycles have very different costs

Suppose $k$ is given in binary, possibly with numerical value exponential
in $n=\operatorname{bitlength}N$.

For the squaring cycle, the written integer $2^k-1$ has exactly $k$ bits
when $k\ge1$. Constructing this particular scalar certificate costs at
least its output length. The direct closure test performs $k$ modular
squarings, with $O(kn^2)$ schoolbook work and $O(n+\log k)$ working bits.
Binary encoding of $k$ does not change those costs for this method.

This is not a lower bound for all possible closure tests or all certificates
of the same unit. A different algebraic representation could supply a
shorter certificate or a factor. Fast powering of a deck permutation alone
does not supply that representation: it certifies a return of an **index**,
not the required return of its arithmetic label. A succinct labeling rule
also needs a proved transport identity or another sound way of checking all
the needed edges; listing an exponential family of equations is not a
polynomial verification procedure.

In contrast, multiplication transport has the explicit labels

\[
                 x_i=u^i z,\qquad x_{i+1}=u x_i.
\]

For a unit $z$, closure is exactly

\[
                         x_k=z\iff u^k=1.             \tag{5}
\]

The positive exponent $k$ has only $\operatorname{bitlength}k$ bits, and
binary modular powering verifies (5) in $O(n^2\log(k+1))$ schoolbook work.
An exponentially large combinatorial cycle can therefore have a succinct,
efficient scalar readout. This transport involves multiplication by the
sampled label $u$; it is not an edge of the restricted two-node form
$x_i^a=x_j^b$ with fixed scalar exponents. Finding a useful $k$ at adequate
probability is still an acquisition problem, but the cover size itself is
not an obstruction to evaluating this readout.

## 4. A constructive monomial compression interface

One concrete way to make a succinct arithmetic transport verifiable is to
give a finite set of commuting unit generators $g_1,\ldots,g_d$ and an
explicit integer matrix $B\in\mathbb Z^{d\times e}$ whose columns satisfy

\[
              \prod_{i=1}^{d}g_i^{B_{i\nu}}=1
                    \qquad(1\le \nu\le e).             \tag{6}
\]

Negative exponents use verified unit inverses. Suppose the original source
is the listed generator $u=g_j$. A supplied vector $z\in\mathbb Z^e$ and
positive integer $M$ with

\[
                              Bz=M e_j                \tag{7}
\]

give a positive scalar certificate $u^M=1$: raise column $\nu$'s relation to
the power $z_\nu$, multiply, and collect each generator's exponent. This
argument requires commutation. The source linkage matters: a relation for
an unrelated generator is not a relation for the fresh source.

In the square case $e=d$, an immediately computable sufficient condition is
$\det B\ne0$. Since
$B\operatorname{adj}(B)=(\det B)I$, the appropriate signed column of the
adjugate gives (7) with $M=|\det B|$. Every generator is then annihilated.
With $H=\max(1,\max_{ij}|B_{ij}|)$,

\[
                       |\det B|\le d!H^d,            \tag{8}
\]

so the certificate has $O(d\log(d+1)+d\log(H+1))$ bits. Fraction-free
integer elimination computes the determinant in polynomial bit work; the
factorial bound is a size proof, not an instruction to enumerate
permutations. For a general $d\times e$ matrix, verifying (6) costs at most
$de$ modular powers with $O(\log(H+1))$-bit exponents, together with checked
inverses and products.
Verifying (7) uses explicit integer matrix-vector arithmetic. Every input
and output integer, including a supplied vector $z$, must be charged by its
actual bit length.

For example, verified monomial relations

\[
                     g_j^a=\prod_i g_i^{A_{ij}}
\]

give (6) with $B=aI-A$. A nonzero determinant yields the polynomial-bit
annihilator $|\det(aI-A)|$. This can compress a multi-generator transport
without enumerating its virtual vertices. Its many-input multiplicative
relations are a stronger interface than the fixed two-node scalar edges in
Section 2. The remaining task is to acquire these verified relations,
with a valid source linkage, frequently enough and at polynomial cost.

A nonzero full determinant is sufficient, not necessary. Let a monomial
transport on $(x,u)$ send $(x,u)$ to $(xu,u)$. Its column exponent matrix is

\[
 A=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
 A^k-I=\begin{pmatrix}0&0\\k&0\end{pmatrix}.        \tag{9}
\]

This singular matrix nevertheless has its first column equal to $k e_2$.
The closure relation for that column is exactly $u^k=1$, recovering (5)
through (7). Rejecting all singular matrices would discard this valid
succinct transport.

The entries of $A^k$ are not automatically small because $k$ is supplied
in binary. In (9) they have $O(\log(k+1))$ bits; for $A=(2)$ the single
entry is $2^k$ and has $k+1$ bits. Matrix powering, stored entries, relation
verification and the extracted certificate all require their own bounds.
Efficient index navigation or a compact matrix-power expression is not a
substitute for those bounds. A cover representation with polynomial-cost
transport and verification would be a valid constructive improvement.

## 5. Reidemeister--Schreier makes the subgroup computable

Reidemeister--Schreier is directly relevant. Let
$\Gamma=\langle a_1,\ldots,a_m\mid R\rangle$, let $H\le\Gamma$ have
finite index $D$, and suppose a verified coset action and a Schreier
transversal are available. Use right cosets $Ht$, and let
$\overline{ta}$ denote the chosen representative of $Hta$. The Schreier
generators are

\[
                    s_{t,a}=ta\,\overline{ta}^{-1}\in H.        \tag{10}
\]

Rewriting the conjugates $t r t^{-1}$ of the base relators gives a
presentation of $H$. There are at most $Dm$ candidate generators. A
prefix-closed tree transversal removes $D-1$ trivial candidates; when the
base group is free, the resulting rank is exactly $1+D(m-1)$. Given the
coset-transition table, rewriting uses
$O(Dm+D\sum_{r\in R}|r|)$ table transitions and generator occurrences.
This is a bound in the **explicit index**, with the additional bit work of
index encoding charged. Obtaining and checking the action/table is another
part of the algorithm; its cost is not bounded merely by the base
presentation's length.

For a concrete computational interface, the official
[GAP manual, Section 48.2](https://docs.gap-system.org/doc/ref/chap48.html)
describes subgroup-presentation routines based on subgroup or coset-table
data. That interface supports computability; the explicit cost discussion
here is the separate count of the represented operations.

The arithmetic transport can also share work. If a verified homomorphism
$\psi:\Gamma\to(\mathbb Z/N\mathbb Z)^\times$ is supplied by unit
images of the base generators satisfying every base relator, compute the
transversal images along their shared tree. Then

\[
 \psi(s_{t,a})=\psi(t)\psi(a)\psi(\overline{ta})^{-1}            \tag{11}
\]

uses $O(Dm)$ group operations with cached inverses. There is no need to
expand and evaluate every transversal word separately. Abelianizing the
rewritten relators now gives exactly an integer matrix of the form (6).
Alternatively, one may separately verify proposed arithmetic relations
without claiming an a priori presentation homomorphism.

This is a constructive method, but subgroup membership and arithmetic
annihilation are different. For example,

\[
 \Gamma=\langle a\mid\ \rangle\cong\mathbb Z,
 \qquad H=\langle a^k\rangle
\]

has a $k$-cycle coset action and the compact subgroup presentation
$H=\langle b\mid\ \rangle$ with $b=a^k$. Under $\psi(a)=u$ the generator
$b$ has value $u^k$, which need not be $1$. A return to the base coset
certifies $a^k\in H$, not $\psi(a)^k=1$. One needs a verified arithmetic
closure, a suitable relation on this generator, or a witness such as (7).
If $\psi(H)=1$ is established, then the arithmetic closure does follow;
that premise cannot be inferred from the coset action alone.

There is a further exact simplification for **inherited relators and a
commutative arithmetic target**. Let $B_0$ be the matrix of base-relator
exponent sums. Let $S$ record, column by column, the base-generator exponent
sums of the Schreier words (10), and let $B_H$ be the matrix of rewritten
relator exponent sums. Free-word rewriting followed by abelianization gives

\[
                              S B_H=B_0 C,                       \tag{12}
\]

where $C$ records which base relator was conjugated. Conjugation contributes
zero net exponent, so in the initial RS presentation each column of $C$
just selects that relator. Consequently a subgroup certificate
$B_H z=Mw$ gives

\[
                         B_0(Cz)=M(Sw).                         \tag{13}
\]

If the source is already linked to the base word with exponent vector
$Sw$, its annihilation is therefore also a consequence of the base
abelianized relation lattice. This does not say the subgroup presentation
is unchanged, or that all covers are computationally redundant. It says
that, under these explicit hypotheses, the pure scalar consequence of
inherited RS relators does not require a new arithmetic relation beyond
that lattice. Separately acquired modular relations, direct factor exits,
noncommutative arithmetic representations, or a new succinct source linkage
need their own analysis and are not covered by (13). In particular, an
arithmetic representation of $H$ that does not extend to $\Gamma$ need not
have the assumed base-word linkage; this containment does not cover it.

Nor does the explicit-index RS bound force every compressed presentation to
have size proportional to $D$: the cyclic example already has a one-generator
presentation. A structured transversal, a succinct action, or a small
monomial representation can be useful. The relevant proof obligation is
that construction, arithmetic evaluation, verification and the final
positive-certificate output all have polynomial bit cost.

## 6. A large subgroup family really can have a compact sampler

Subgroup growth provides relevant families to investigate. The general
finite-index viewpoint is described in Lubotzky and Segal's
[Subgroup Growth](https://math.huji.ac.il/~alexlub/BOOKS/subgroup%20growth/subgroup%20growth.pdf).
The following exact construction is elementary and needs no asymptotic
subgroup-counting theorem.

For any positive integer $k$, take the additive group
$G=\mathbb F_2^k\oplus\mathbb F_2^k$. For each binary $k\times k$ matrix
$A$, define

\[
                      H_A=\{(x,Ax):x\in\mathbb F_2^k\}.         \tag{14}
\]

The first-coordinate projection identifies $H_A$ with $\mathbb F_2^k$,
so it is a subgroup of dimension $k$ and index $2^k$. Two such graphs are
equal only when their matrices agree: the unique point above each $x$
determines $Ax$. Therefore (14) gives exactly $2^{k^2}$ distinct subgroups,
each sampled uniformly by $k^2$ independent fair bits.

The quotient is explicitly represented by the syndrome

\[
                 s_A(x,y)=y-Ax\in\mathbb F_2^k.                  \tag{15}
\]

It is surjective with kernel $H_A$. Membership, coset equality and addition
to a represented coset take $O(k^2)$ bit work; coset translation by $(x,y)$
is $z\mapsto z+s_A(x,y)$. Thus both the subgroup family and its
exponential-degree coset action have polynomial-size descriptions. The
explicit-vertex hypothesis of Section 2 does not cover this sampler.

There is also a free-group version. Pull $H_A$ back under the natural
surjection from the free group on $2k$ generators onto $G$. The preimage
has index $2^k$ and the same succinct syndrome action, while its full free
rank is $1+2^k(2k-1)$. An expanded free generating set is large even though
the action and membership rule are compact. This separates the cost of a
particular RS output format from the cost of using a subgroup description.

The arithmetic bridge is still an explicit requirement. A homomorphism
from the finite group $G$, or from one of its subgroups $H_A$, into the
modular unit group has only elements of order dividing two in its image;
it cannot be assumed to contain an arbitrary fresh unit. A homomorphism
from the free group can send a chosen generator to any unit, but a zero
syndrome then means membership in the
selected subgroup, not that the modular value is one. This is the same
distinction as the cyclic example in Section 5.

For a proposed polynomial-cost arithmetic test using (14), the relevant
claim would be a lower bound on its success probability over the fresh
source and the sampled matrix $A$; for each fixed source, this uses the
fraction of matrices producing a checked factor or a positive linked
relation. The exact uniform sampling law makes those fractions well-defined.
The number $2^{k^2}$ alone neither proves nor refutes the needed bound.
This compact family is a valid candidate space, not excluded by the old
explicit-cover argument.

## 7. Formal scope and the exact unresolved question

The checked module
[GraphCovers.lean](../formalization/Wimmelbilder/GraphCovers.lean) proves:

- the constant-label closed-chain relation (2);
- its containment in the bounded-length product (4);
- the squaring closure equivalence (1);
- the multiplication-transport step and closure equivalence (5).

These are group identities. The module does not formalize a combinatorial
cover, a succinct representation, a probability law, or a running-time
bound. The distinction matters: the supplied cycle closure is a hypothesis
until an actual algorithm establishes it. The companion
[MonomialCertificate.lean](../formalization/Wimmelbilder/MonomialCertificate.lean)
checks integer column-combination identities and the selected-coordinate
witness (7), with positive output obtained by taking an absolute value.
The determinant specialization, its costs, and the RS presentation and
abelianization arguments above are ordinary proofs here.

The checked companion
[CompactSubgroups.lean](../formalization/Wimmelbilder/CompactSubgroups.lean)
identifies the graph of a linear map with the kernel of its syndrome,
proves syndrome surjectivity and injectivity of the graph construction,
and gives explicit graph and syndrome-fiber equivalences. The finite binary
counts $2^{k^2}$ and $2^k$, the sampler, and their bit costs in Section 6
are ordinary consequences here, not separately formalized counting or
algorithmic theorems.

The useful next question is therefore concrete: can a public succinct
transport, together with a polynomial-size verified monomial or other
arithmetic representation, produce a positive polynomial-bit relation for
a fresh uniform source, or a checked factor, with a proved inverse-polynomial
probability? Graph covers are allowed in that question. The explicit
fixed-alphabet containment neither answers it nor rules it out.
