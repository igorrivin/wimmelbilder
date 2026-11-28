# Exact syndrome messages, query-aware sharing, and the next invariant

The completed [eight-state contraction](shared-boundary-tensor.md) has a
further exact quotient. Its scalar messages use only two linear forms of
the three shared bits. One private mixed-moment message breaks that
pointwise symmetry, but an exact pushforward still gives a four-state
join for every query with at most two pins. The
[four-state implementation and independent replay](shared-boundary-syndrome.md)
now preserve all 29 moments and 99 restricted counts. The frozen
eight-state moment experiment is retained as the charged source.

The identities below are ordinary finite algebra. They provide a precise
candidate family invariant; they do not assert that multiplication
networks have small syndrome descriptions or that those descriptions
are cheaply acquired.

## 1. A predetermined quotient of the actual separator

Write the separator as $(u,v,w)=(x_1,x_2,x_3)$, with integer index
$u+2v+4w$. Use
\[
 L(u,v,w)=(r,t)=(u\mathbin\oplus v,u\mathbin\oplus w),
 \qquad \text{quotient index }r+2t.
\]
Canonical representatives set $u=0$, giving indices $0,2,4,6$.
The exact fibers and their eight-bit masks are

| Quotient index | Fiber | Mask |
|---:|---|---:|
| 0 | $\{0,7\}$ | 129 |
| 1 | $\{2,5\}$ | 36 |
| 2 | $\{3,4\}$ | 24 |
| 3 | $\{1,6\}$ | 66 |

Thus the forgotten direction is simultaneous complementation of all
three separator bits. These choices follow from the displayed source
polynomials, not from selecting successful numerical outcomes.

Let $(a,d)=(x_0,x_4)$ and $(e,f)=(x_5,x_6)$ be the two private pairs.
The two source polynomials can be written over $\mathbb F_2$ as
\[
\begin{aligned}
 g_A&=w(1+u)(1+v)+a(v+w)+d(u+w)+ad(u+v),\\
 g_B&=f(1+r)(1+t+e).
\end{aligned}
\]
For a subset $J$ of a private pair, define the natural-number message
\[
 A_J(s)=\sum_{a,d}[g_A(s,a,d)=0]\prod_{j\in J}j,
\]
and define $B_J$ in the same way. There are eight such local messages.
Seven factor pointwise through $L$:

| Message | Values at quotient indices $0,1,2,3$ |
|---|---|
| $A_\varnothing$ | $[4,3,2,3]$ |
| $A_a$ | $[2,1,1,2]$ |
| $A_d$ | $[2,2,1,1]$ |
| $B_\varnothing$ | $[3,4,3,4]$ |
| $B_e$ | $[2,2,1,2]$ |
| $B_f$ | $[1,2,1,2]$ |
| $B_{ef}$ | $[1,1,0,1]$ |

In particular, as ordinary integer formulas on bits,
\[
 \overline A_\varnothing(r,t)=3+(1-r)(1-2t),\qquad
 \overline B_\varnothing(r,t)=3+r.
\]
The scalar contraction is therefore twice a four-entry dot product:
$2(12+12+6+12)=84$.

The exception is
\[
 A_{ad}=[1,1,1,1,0,1,1,1]
\]
in the original eight-state order. It takes different values on
separator indices 3 and 4, which lie in one fiber. For $u=v$, the two
exceptional separator assignments exchange the private equations
$a+d=0$ and $a+d=1$; both have two solutions and balanced first moments,
but their $ad$ moments differ. For $u\ne v$, the whole private equation
is unchanged by simultaneous complementation. This proves both the
seven invariances and the exception directly.

Consequently a common **pointwise** quotient for all eight messages
cannot discard the direction 111. Scalar-count symmetry alone is not
a certificate for restricted or mixed-moment messages.

## 2. Pushforward repairs the exceptional query without division

For any finite map $L:S\to U$, define the exact fiber sum
\[
 (L_*a)(z)=\sum_{s:Ls=z}a(s).
\]
For an arbitrary source message $a$ and an invariant partner
$b(s)=\overline b(Ls)$, distributivity gives
\[
 \sum_s a(s)b(s)=\sum_z (L_*a)(z)\overline b(z).       \tag{1}
\]
There is no division, averaging or uniform-fiber assumption.
[SharedPushforward.lean](../formalization/Wimmelbilder/SharedPushforward.lean)
checks this identity over a commutative semiring and its invariant-message
fiber-cardinality corollaries. It does not acquire the messages or prove
an arithmetic width bound.

Here
\[
 L_*A_{ad}=[2,2,1,2],\qquad
 \sum_z(L_*A_{ad})(z)\overline B_\varnothing(z)=25.
\]
The four pushed local tables for private pins $(a,d)=00,10,01,11$ are
respectively
\[
 [2,2,1,2],\quad[2,0,1,2],\quad[2,2,1,0],\quad[2,2,1,2].
\]
Their global counts are 25,17,17,25. The sole noninvariant private-pair
restriction already consumes both allowed pins, so it never has to be
combined with a separator pin in this query family.

For all other at-most-two-pin cases, the required private messages are
pointwise invariant. The separator multiplicities are exact:

- no separator pin: each quotient fiber has size two;
- one separator pin: each fiber contains exactly one assignment with
  the requested bit;
- two separator pins: the fiber has size one precisely when the XOR of
  the requested values equals $r$ for $(u,v)$, $t$ for $(u,w)$, or
  $r\oplus t$ for $(v,w)$; otherwise it is empty.

This determines all 99 at-most-two-pin counts using four-state joins.
Equivalently, compute the 29 moments (constant, seven first moments and 21
mixed moments), using the pushed exceptional moment, then use integer
inclusion–exclusion. It is a query-aware construction, not a common
pointwise compression of every local message. Acquiring the local
responses and their pushed tables remains charged.

The [eight-state moment audit](shared-boundary-moments-audit.md) already
checks all29 moments and 99 restrictions. Its separate literal enumeration
is validation, not the producer's source. The four-state comparison must
preserve that frozen experiment rather than silently replacing its cost.

## 3. Linear syndromes with arbitrary affine pins

Suppose messages on $s\in\mathbb F_2^m$ have supplied representations
$h_j(s)=\overline h_j(L_js)$. Let $L$ be a row-space basis of the stacked
maps, of rank $r$, and write $L_j=D_jL$. For affine pins $Ps=b$, put
$\rho=\operatorname{rank}[L;P]$. Every consistent pair $(z,b)$ has exactly
$2^{m-\rho}$ preimages, so
\[
 \sum_{s:Ps=b}\prod_j h_j(s)
 =2^{m-\rho}
   \sum_{z:(z,b)\in\operatorname{im}[L;P]}
           \prod_j\overline h_j(D_jz).                 \tag{2}
\]
Gaussian elimination supplies the consistency test and multiplicity.
After descriptor/table acquisition, the arithmetic work is
$O(2^r J)$ products/additions, plus polynomial linear algebra and index
work, for $J$ messages. Counts and products have their actual bit lengths;
this is not a unit-cost integer assertion.

The total stacked rank, rather than any individual message's rank, is
the relevant quantity. Two individually small syndromes can expose
independent information. Moreover, equation(2) applies only to messages
proved to have those representations for the requested restrictions.

## 4. A family theorem for chains and exact elimination schedules

There is a constructive closure statement for a supplied linear-syndrome
representation. Suppose an exact join has produced
\[
 F(y,z)=\overline F(Ay+Bz),
\]
where the stacked map $[A\ B]$ has full row rank $r$ and $z$ is a block
of variables to be summed out. Let $U=\operatorname{im}B$ and choose
$Q$ with kernel $U$. Then
\[
 \sum_z F(y,z)
 =2^{\dim z-\operatorname{rank}B}
    \sum_{u\in U}\overline F(Ay+u).                   \tag{3}
\]
The inner sum depends only on $QAy$. A table for it is acquired by one
pass over the $2^r$ input syndrome states, accumulating each value into
its coset label $Qw$. Thus elimination costs $O(2^r)$ additions and
linear/index work, and retains at most $2^{r-\operatorname{rank}B}$
entries. Constant factors and free-variable multiplicities are retained.

For a join, take a row basis of all incoming syndrome forms on the
common bag, express each old form in that basis, and multiply the table
values on each joint syndrome. Combining this operation with (3) gives
an exact algorithm on any declared variable-elimination schedule,
including chains and trees of overlapping constraints. Shared variables
are matched before any private variable is removed. Cyclic graphs require
an exact elimination/junction schedule; arbitrary loopy message updates
are not covered by this proof.

**Sufficient invariant.** Let the schedule have $T$ joins/eliminations,
with at most polynomially many input messages per join. Let $r_t$ be the
rank of the *joined* syndrome before elimination, including local factors.
If source/descriptor acquisition is polynomial, all integers have at most
polynomially many bits, and
\[
 \sum_{t=1}^T 2^{r_t}\le\operatorname{poly}(n),          \tag{4}
\]
then the entire exact count has polynomial bit cost, with the prescribed
multiplication cost for its integer entries. In particular polynomial
$T$ and $r_t=O(\log n)$ suffice. Small outgoing rank alone is insufficient:
a large joined table could be summed to one scalar only after expensive
work. Equation(4) identifies a measurable family target beyond count 84.

For a schedule using only these structural linear transformations,
adding at most $h$ unary pins enlarges each joined row space by at most
$h$. This follows inductively: joins add the dimensions of new rows;
intersecting a nested pair of row spaces with the forms supported on the
remaining variables cannot increase their dimension difference.
Hence the same schedule handles the pinned family with at most a
$2^h$ factor in its table-size bound, plus polynomial bookkeeping.
Each pin is inserted once. This statement starts from the supplied
factor representations before its variable is eliminated.
Each active factor occurrence is consumed once by its join, as in
standard exact variable elimination or a rooted contraction tree with
disjoint factor provenance. An arbitrary DAG that duplicates a factor
or pin needs a separate argument. Under the stated schedule, joining
cannot increase the sum of rank excesses of active messages; restriction
to surviving-variable forms cannot increase an individual excess.

It does **not** apply automatically to an accidental scalar compression
made after eliminating that variable. For example, take any Boolean
$f(s)$ and a private bit $z$, with indicator values $f(s)$ at $z=0$
and $1-f(s)$ at $z=1$. Summing over $z$ gives the constant one, but
pinning $z=0$ recovers arbitrary $f$. A constant scalar message therefore
need not encode its private-pin responses. Query channels must be
retained, certified separately, or reacquired at their actual cost.

The actual A/B case shows both sides of this distinction: a lost private
mixed channel, and a small query-aware pushforward that still suffices
for the specified two-pin family. There is no general arithmetic claim
that such a repair always stays small.

## 5. Primary literature and what it suggests here

The following primary sources were checked directly. These connections
identify existing mathematical frameworks; no novelty claim is made.

- Kschischang, Frey and Loeliger's
  [Factor Graphs and the Sum-Product Algorithm](https://www.isiweb.ee.ethz.ch/papers/arch/aloe-2001-1.pdf)
  derives exact summaries on cycle-free graphs by distributivity and
  disjoint private-variable sets. This is the framework for the local
  A/B contraction. Their treatment distinguishes exact tree computations
  from iterative use on graphs with cycles.
- Kourtis, Chamon, Mucciolo and Ruckenstein's
  [Fast counting with tensor networks](https://arxiv.org/abs/1805.00475)
  gives exact CSP-to-tensor encodings and studies contraction-order
  heuristics. It motivates preserving the complete shared assignment,
  but supplies no width theorem for our multiplication family.
- Markov and Shi's
  [Simulating quantum computation by contracting tensor networks](https://arxiv.org/abs/quant-ph/0511069)
  proves polynomial-in-circuit-size, exponential-in-treewidth simulation
  in its stated setting. It exemplifies the kind of explicit structural
  parameter bound needed; importing its conclusion requires acquiring
  the corresponding representation and controlling that parameter.
- Darwiche's
  [On the tractable counting of theory models](https://arxiv.org/abs/cs/0003044)
  derives reuse for literal-count queries after compiling d-DNNF.
  Kimmig, Van den Broeck and De Raedt's
  [Algebraic Model Counting](https://arxiv.org/abs/1211.4475)
  provides the broader commutative-semiring compilation framework.
  Both support separating compilation from repeated-query evaluation;
  neither makes compilation of the present arithmetic family free.
- Koriche, Lagniez, Marquis and Thomas's
  [Knowledge Compilation for Model Counting: Affine Decision Trees](https://ijcai.org/proceedings/2013/145)
  uses affine tests and structured decompositions as a compilation
  language. It is a concrete alternative to literal-state keys, with
  compilation size/cost still an obligation for the chosen family.

The predetermined four-state comparison has now completed, with all
local channel/pushforward acquisition charged.
The broader mathematical question is whether public arithmetic
constraints admit a schedule with invariant(4), or a randomized
construction with a polynomial conditional cost/success ratio. Exact
linear quotient identities clarify that question; they do not answer
its arithmetic acquisition premise.
