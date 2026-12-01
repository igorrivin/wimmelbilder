# Certified norm reduction in a retained ideal block

This gives an executable recombination step for the
[finite-quotient ideal probes](finite-quotient-ideal-probes.md).
It minimizes the norm over an explicitly acquired set of combinations
in the same written order. Shared support is split only when the
resulting ideals are verified invertible. No maximal order or
factorization of the field discriminant is needed.

Searching blocks of size $`O(\log^{\ast} n)`$ in a polynomial-size pool
costs $`n^{O(\log^{\ast} n)}`$ written work. Including randomized
probe acquisition, the complete loop has that expected-work budget.
This is the cost of the stated search and accepted reductions, not a
claim that a block
contains a strict reduction or a useful global relation.

The [low-degree lattice source](short-lattice-ideal-probes.md) also
supplies the invertible residual ideals and cochains required here.
It supports larger retained states and a chosen ideal factor in the
next probe. This reduction uses those certificates without requiring
the finite-quotient source's first-layer property.

## 1. Acquire a factor matrix in the original order

Supply integral nonzero invertible ideals $`K_1,\ldots,K_q`$ in an
explicit order $`\mathcal O`$, with HNFs and factored norms $`R_i`$.
Choose an integer $`\rho\ge1`$ such that every $`R_i\le2^\rho`$.
This bounds all input norms, not merely the desired output norm.

Start with these ideals as basis ideals, merging equal HNFs and
discarding units. Maintain verified identities

$$
K_i=\prod_{j=1}^s B_j^{E_{ji}},\qquad E_{ji}\ge0,
$$

where each $`B_j`$ is integral, proper and invertible. For each pair,
compute $`H=B_a+B_b`$. If it is the unit ideal, do nothing.
Otherwise test invertibility by $`H(\mathcal O:H)=\mathcal O`$.
On failure retain the pair. On success replace it by

$$
H,\qquad B_aH^{-1},\qquad B_bH^{-1}.
$$

These ideals are integral and invertible because
$`B_a,B_b\subseteq H`$. Replace the two old matrix rows by their
sum and their individual values; merge equal ideals and delete units
again. Repeat until a full pair scan makes no replacement.

Each successful replacement divides the product of the basis norms
by $`\mathrm{Nm}H\ge2`$. Merging and deleting only lower it
further. Its initial binary logarithm is at most $`q\rho`$, so
there are at most $`q\rho`$ successful replacements. Every basis
norm stays at most the largest input norm, and there are at most
$`q\rho`$ basis ideals. All failed tests and pair scans have
polynomial total cost. HNF, multiplication and colon arithmetic are
polynomial-time operations in a supplied order;
see [Buchmann--Lenstra, Proposition 5.8, pp. 245--246](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.113.pdf).
Each new norm divides a known basis norm, so exact division of the
supplied factor lists acquires its factorization without a new call.

The basis need not be pairwise comaximal. Its certificate is

$$
Ee\ge0\quad\Longrightarrow\quad
T(e)=\prod_iK_i^{e_i}=\prod_jB_j^{(Ee)_j}
\text{ is integral and invertible}.
$$

Call $`Ee\ge0`$ the certified cone. Each replacement enlarges it:
old nonnegative exponents become their sum and their individual
values. The converse implication is not asserted. Integral
combinations outside this cone may exist.

## 2. A proved exponent bound

Require $`\sum_i e_i=1`$. Every coordinate vector is feasible,
so the minimum norm in the cone is at most $`\min_iR_i\le2^\rho`$.
Every minimizer therefore has $`v=Ee`$ with $`0\le v_j\le\rho`$,
since every proper basis ideal has integer norm at least two.
The same argument bounds all entries of $`E`$ by $`\rho`$.

Fix any attainable $`v`$ in this box. Append the row of ones to
$`E`$ to obtain $`A`$, and append $`1`$ to $`v`$ to obtain $`b`$.
Let $`r=\mathrm{rank}A`$. Choose independent rows and an
invertible $`r\times r`$ column minor $`C`$, with determinant
$`\Delta`$. For each nonbasic column $`c_j`$, the vector with basic
part $`-\mathrm{adj}(C)c_j`$ and nonbasic coordinate
$`\Delta`$ is an integer kernel vector. It annihilates all rows
because the selected rows span the row space.

Use these vectors to reduce each nonbasic coordinate of an integer
solution of $`Ae=b`$ to $`[0,|\Delta|-1]`$. Cramer's rule and the
determinant bound $`r!\rho^r`$ give

$$
|e_i|\le(q-r+1)r!\rho^r\le H,\qquad H=q\cdot q!\rho^q.
$$

Every attainable small $`v`$ thus has a witness in this box.
Row reduction is used only for that witness proof. The optimization
retains **every** inequality $`0\le Ee\le\rho`$.

## 3. Exact norm minimization with rational data

Compute certified rational approximations $`\ell_i`$ with

$$
|\ell_i-\log_2R_i|\le\frac{2^{-\rho-4}}{qH}.
$$

Minimize $`\sum_i\ell_i e_i`$ over integer points satisfying

$$
\sum_i e_i=1,\qquad 0\le Ee\le\rho,\qquad -H\le e_i\le H.
$$

The objective error at each point is at most $`2^{-\rho-4}`$.
If the smallest norm is $`M\le2^\rho`$, a larger integer norm has
logarithmic gap at least

$$
\log_2\frac{M+1}{M}\ge\frac1{2M}\ge2^{-\rho-1}.
$$

The rational optimum therefore has exactly the minimum integer norm
in the certified cone. No irrational comparison oracle is used.
Certified logarithms need $`O(\rho+q\log(q\rho))`$ bits. After
scaling the argument to $`[1,2]`$, the series
$`\log x=2\sum_{j\ge0}z^{2j+1}/(2j+1)`$, with
$`z=(x-1)/(x+1)\le1/3`$, supplies explicit geometric error bounds.

Fixed-dimensional integer programming takes
$`q^{O(q)}\mathrm{poly}(L)`$ work in encoding length $`L`$;
see [Kannan, Theorem 1 and its bit-cost proof, p. 203](https://www.math.cmu.edu/~af1p/Teaching/AdditiveCombinatorics/LLLL.pdf).
Clear the rational objective denominator and binary-search its bounded
integer range. This uses polynomially many feasibility calls, including
unsuccessful calls, with the dimensional factor fully charged.

Construct the output as $`T=\prod_jB_j^{(Ee)_j}`$, using nonnegative
powers. Intermediate norms do not exceed the output norm. HNF
arithmetic and the output factor list consequently have polynomial
written cost; large signed ideal products need not be constructed.

## 4. Preserve the original root and the same field

Retain an integral invertible $`J`$ with $`J^2=(\eta)`$, public
unit-valued atoms $`\beta_i`$ satisfying $`K_i=(\beta_i)J^{-1}`$,
and the private root $`h_\eta^2=\eta(g)`$, where $`\eta(g)`$ is an
acquired unit modulo $`N`$. Then

$$
\beta_e=\prod_i\beta_i^{e_i},\qquad
(\beta_e)=JT,\qquad
T^2=(\eta_T),\qquad \eta_T=\beta_e^2/\eta.
$$

Both displayed generators are integral because their principal ideals
are integral. The retained root becomes

$$
h_T=\frac{\prod_i\beta_i(g)^{e_i}}{h_\eta},
\qquad h_T^2=\eta_T(g).
$$

Negative modular powers use acquired unit inverses. Conditional on
the public data, this is a bijection of the retained root fibers.
Different probes are not independent fresh private roots.

Include $`K_0=J`$ with $`\beta_0=\eta`$ as a baseline when minimizing
against the current state. Its coordinate vector guarantees output
norm at most $`\mathrm{Nm}J`$. This baseline need not be
coprime to $`J`$, and the output is not claimed coprime to the old
state. The next finite-quotient probe applies directly to the new
integral invertible ideal $`T`$.

Store the cochain as an exact straight-line expression and its value
modulo $`N`$. Each update adds $`O(q\log H)`$ binary-power arithmetic
nodes. The next HNF probe does not require its expansion in field
coordinates. No free bound for a later expanded-cochain computation
is inferred from this representation.

## 5. A bounded adaptive reduction loop

Fix a polynomial budget of fresh probes per round and block size
$`q=O(\log^{\ast} n)`$. Search the blocks, including the baseline,
using the preceding refinement and optimization. Retain a candidate
of norm at most half the current norm and begin another round.
If no such candidate is found, return the retained state and computed
candidates. Charge every attempt and rejected candidate.

Starting at norm $`S_0`$, at most $`\lfloor\log_2S_0\rfloor`$
halvings can be accepted. State norms stay at most $`S_0`$. Thus
when $`\log S_0=\mathrm{polylog}(n)`$, the probe keeps its
uniform bound

$$
\log_2|\mathrm{Nm}\beta|
\le(4D+2\log_2H_f)\lceil\log_2S_0\rceil.
$$

In the original-seed field this is $`n^{1/2+o(1)}`$ bits. Check the
actual residual index's gcd and smaller-input guard before calling
the **new-stage recursive factorer**. Refinement and recombination
reuse those factor records and make no additional calls.

A polynomial-size pool has $`n^{O(q)}`$ blocks. Each matrix, HNF
ideal and retained straight-line expression has polynomial encoding
length over the accepted rounds. The loop therefore uses expected
$`n^{O(\log^{\ast} n)}`$ nonrecursive work, plus polynomially many
paid calls on the stated smaller norms. Refinement and integer
programming are deterministic; the expectation charges the linked
probe's repeated cyclic-vector draws.

This finds the minimum in each acquired cone, not among all integral
fractional-ideal combinations. Also $`[T]=[J]`$ in the ideal class
group, since $`\sum_i e_i=1`$. Repeated reduction does not itself
change that class. Norm one supplies a global unit with retained
incidence; it is not automatically a global square or a factor of
$`N`$. Proving that the growing pool forces useful progress remains
separate from this executable reduction.

## Proof scope

For the fixed cubic source, [quadratic-algebra state compression](quadratic-algebra-state-compression.md)
also acquires a shorter description of the order and square ideal when
its actual size guards pass, preserving the retained root in the same field.
It does not supply a stopping bound for the probe loop above.

This is an ordinary proof and adds no Lean claim. The linked probe
module checks two finite algebra steps of probe construction. It
does not formalize integer programming, this optimization or a
complete factoring bound.
