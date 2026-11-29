# When a bootstrap lowers the effective exponent

Write the expected work on each fixed input as
$T(n)\le n^{f(n)}$, with all expectations over the algorithm's own
randomness. Reducing a constant in $f$ and reducing its growth rate
are different operations. This note gives an explicit sufficient
recurrence for the latter and identifies the arithmetic operation
which the present construction would have to change.

The recurrence theorems below do not supply that operation. In
particular they do not change the complete factoring bound recorded
in the [complexity table](complexity-for-blake.md).

## 1. A uniform transformation of the effective exponent

One quantitative intermediate target is

$$
 f_{j+1}(n)\le\theta f_j(n)+g(n),\qquad 0<\theta<1.
$$

Its exact finite consequence is

$$
 f_j(n)\le\theta^j f_0(n)+
             g(n)\frac{1-\theta^j}{1-\theta}.
$$

For $g(n)\ge1$, after $O(1+\log^+(f_0(n)/g(n)))$ rounds the
effective exponent is $O(g(n))$, where $\log^+x=\max\{0,\log x\}$.
Thus $g(n)=\log\log n$ would give $n^{O(\log\log n)}$ work,
whereas bounded $g$ would give polynomial work. The additive
cost in the *exponent*, not just the contraction factor, determines
this bound. All the uniformity requirements below apply to this
transformation as well.

There is also a stronger sufficient transformation.
Suppose one executable transformation of algorithms, with all its
costs included, supplies majorants $f_j(n)\ge1$ satisfying

$$
 f_{j+1}(n)\le C\sqrt{f_j(n)}
 \qquad(C\ge1).
$$

Here $C$ and the threshold for $n$ must be independent of $j$. Induction
gives

$$
 f_j(n)\le
 C^{\,2(1-2^{-j})} f_0(n)^{\,2^{-j}}.
$$

Indeed the exponent of $C$ changes from $a$ to $1+a/2$, and
$a_j=2(1-2^{-j})$. Choose a computable integer $j(n)$ with
$2^{j(n)}\ge\max\{1,\log f_0(n)\}$. Then

$$
                    f_{j(n)}(n)\le eC^2.
$$

For $f_0(n)=O(\sqrt{n/\log n})$, only $O(\log\log n)$ rounds are
needed. Thus a *uniform complete* square-root transformation of the
effective exponent would be sufficient for polynomial expected work.
An additive constant also fits: for $f\ge1$,
$a+b\sqrt f\le(a+b)\sqrt f$.

The algorithm must generate or interpret the chosen number of rounds
within the stated bound. Merely having a different algorithm and an
uncontrolled threshold for every fixed $j$ does not establish this.
Nor does it suffice to reduce only a term in the cost expression:
the costs of constructing and evaluating the new representation,
recursive calls, failed draws and final readout belong in $f_{j+1}$.
This proposition describes a sufficient transformation; none of the
current arithmetic constructions is asserted to satisfy it.

## 2. A concrete recurrence which closes polynomially

There is a useful way to make the preceding idea less abstract. Suppose
the paid recurrence, for positive integer sizes, is

$$
 T(n)\le n^b+
       n^a\max_{\substack{1\le m\le n\\m^2\le n}}T(m)
 \qquad(n\ge4),
$$

where $a,b$ are fixed nonnegative integers. Choose an integer $c$ with
$c\ge a+1$ and $2c\ge b+1$. Let $K\ge1$ bound the finitely many base
cases by $T(n)\le K n^{2c}$ for $1\le n<4$. Then

$$
                         T(n)\le K n^{2c}
                         \qquad(n\ge1).
$$

Here is the full induction. Every permitted child has $m<n$, and

$$
 T(m)\le K m^{2c}=K(m^2)^c\le K n^c.
$$

Consequently

$$
 \begin{aligned}
 T(n)&\le n^b+K n^{a+c}\\
     &\le 2K n^{2c-1}
      \le K n^{2c}.
 \end{aligned}
$$

The last inequality uses $n\ge2$. The two exponent inequalities follow
from the choice of $c$. This is a total-work bound, including the
multiplicity $n^a$ of recursive calls.

The statement also applies to a real nonnegative expected-work majorant:
the induction uses only inequalities. To derive its premise for a
randomized algorithm, condition before each actual child call, bound
the child's expected work for that fixed input and history, and sum
over all paid calls. Retry costs must already be included. No product
of separate unconditional expectations is being assumed.

The new [Lean scope](bootstrap-cost-floor-formalization.md) records
the exact discrete version checked in the kernel.

## 3. Bit-length reduction, not square-rooting the integer

In the recurrence above, $n$ is a bit length. A child of at most
$\sqrt n$ bits is an integer of size at most $2^{\sqrt n}$.
A child integer of size at most $\sqrt N$ instead has about
$n/2$ bits. These are very different reductions.

For example, the exact dyadic recurrence

$$
 U_0=1,\qquad U_j=2^{aj}U_{j-1}
$$

has solution

$$
 U_j=2^{a j(j+1)/2}.
$$

With $n=2^j$ this is $n^{(a/2)(\log_2 n+1)}$. Polynomially many
children at each geometrically smaller size can therefore accumulate
to quasipolynomial work. This is an example, not a lower bound for
factoring.

There is a second formulation useful for tensors whose modulus stays
fixed. Let $n$ denote that ambient bit length and $m$ an active size
parameter, initially at most a polynomial in $n$. A recurrence

$$
 A_n(m)\le n^b+
 m^a\max_{r^2\le m,\ r\ge1}A_n(r)
 \qquad(m\ge4)
$$

with polynomial base cases at $m=1,2,3$ also closes polynomially
in $n$ and $m$.
Divide the recurrence by a sufficiently large polynomial base bound
in $n$ and apply the same proof with additive term at most one.
Thus ordinary modular arithmetic may still use all $n$ bits.
The multiplicative call count must depend on the shrinking $m$ as
shown, or have an equally strong aggregate bound. Replacing $m^a$
by $n^a$ at every level changes the conclusion.

## 4. A prescribed slowly growing effective exponent

The square-root recurrence has a more general form which answers the
intermediate question directly. Let $g:\mathbb N\to\mathbb N$ be
nondecreasing, with $g(n)\ge1$ on positive sizes. Define the actual
permitted child sizes by

$$
 \mathcal C_g(n)=
 \{m:1\le m<n,\quad m^{g(n)}\le n^{g(n)-1}\}.
$$

An empty child maximum has value zero. Suppose, for $n\ge4$,

$$
 T(n)\le K n^b+
 n^a\max_{m\in\mathcal C_g(n)}T(m).
$$

Choose a fixed integer $C\ge\max\{a,b\}+1$ and assume the finite
base bounds $T(n)\le K n^{C g(n)}$. Then

$$
                         T(n)\le K n^{C g(n)}
                         \qquad(n\ge1).
$$

For a permitted child, strong induction and monotonicity give

$$
 T(m)\le K m^{C g(m)}
       \le K m^{C g(n)}
       \le K n^{C(g(n)-1)}.
$$

Both the local term and the multiplied child term are at most
$K n^{C g(n)-1}$: the second uses $C\ge a+1$, and the first
uses $g(n)\ge1$ and $C\ge b+1$. Their sum is at most
$K n^{C g(n)}$ for $n\ge2$. This proves the assertion.

Thus a complete recurrence with $g(n)=\max\{1,\lceil\log\log(n+3)\rceil\}$
gives $n^{O(\log\log n)}$ work; bounded $g$ gives polynomial work.
Equivalently, the permitted child size is at most
$n^{1-1/g(n)}$. This is an explicit sufficient child-size condition
for the selected rate, with polynomial recursive multiplicity retained.
It is not a statement that such arithmetic children have been acquired.
The kernel proof uses the displayed integer-power condition directly,
without real logarithms.

## 5. Where the current arithmetic sits

The [existing bootstrap](recursive-factorization-bootstrap.md) reduces
auxiliary bit lengths by constant factors and still pays a parent
cost on the scale

$$
 \Lambda(n)=n^{1/3}(\log n)^{2/3}.
$$

For orientation, consider the exact model
$H(n)\le A\Lambda(n)+H(n/2)$ for a logarithmic work budget.
At levels with $n/2^j\ge2$,

$$
 \Lambda(n/2^j)\le2^{-j/3}\Lambda(n).
$$

The sum of the parent budgets is at most
$A\Lambda(n)/(1-2^{-1/3})$. This explains why recursion can absorb
its own calls on this scale. It does not remove the cost at the
first level. This simple model illustrates the existing
strong-induction argument; it is not substituted for its two child
types or its uniform error estimates.

After removing the original square certificate, the retained
[algebraic-value search](algebraic-value-acquisition-scale.md) still
has smoothness parameter at least a constant times

$$
 U_L(d,b)=\frac{L}{db}+d+\frac{d^2\log L}{b},
 \qquad L=\log N,\quad b=\log B.
$$

The explicit base and reciprocal-density search retain the budget
$\max\{b,U_L\log(2+U_L)\}$. Its optimized order is still
$L^{1/3}(\log L)^{2/3}$. Evaluating the same norm by several smaller
tensors does not by itself change this arithmetic event or its
probability.

The next reduction must therefore acquire the *joint* relation
condition more cheaply: the rational window, its smoothness,
the fixed field's algebraic smoothness and the prescribed parent
condition must remain coupled. A tensor representation is useful
here if its contraction or conditional sampling comes with the
complete smaller recurrence, rather than only small local tables.
Its subproblems must retain enough information for the same
factor-producing root comparison.

The two quantitative tests are now explicit: either establish a
uniform transformation of the complete effective exponent as in
Section 1, or construct a smaller-parameter acquisition with a paid
recurrence such as Section 2 or 3. A slower-growing unbounded exponent
would already be a substantive improvement, but the present note
does not assert an acquired step below the one-third scale.

## 6. A polynomial operation acquired inside the proposed next stage

The [bounded quadratic catalogue](bounded-quadratic-unit-catalogue.md)
now solves one growing-degree task uniformly: for a supplied simple
totally real anchor, it lists every quadratic unit atom within a
coefficient-bit bound in polynomial work. This replaces the numerical
search through all coefficient lifts. The reduction is substantive:
strict concavity puts every eligible lattice point among polynomially
many vertices of certified two-dimensional integer hulls.

This does not yet instantiate a smaller-child recurrence from Sections
2--4. For the Gram source with an anchor chosen before fresh product-split
square targets, even the complete catalogue has only polynomially many
possible images. Its target-hit probability is therefore at most
$\mathrm{poly}(n)/|\mathrm{QR}_N|$ when all description bounds are
polynomial. Repeating that source would retain an exponential expected
acquisition cost.

The next arithmetic operation must instead couple the public anchor
to the square images, retain a complete conditional private-root fiber,
and acquire a compatible low-rank completion. The catalogue can then
be used as an actual polynomial subroutine. Any proposed recursive
version must also give the smaller parameter and the conditional
number of calls, so that its whole work enters one of the recurrences
above. Local polynomial enumeration and a paid global bootstrap are
distinct steps.

## 7. A budget on actual shared work

The [conditional queue criterion](expected-shared-bootstrap-budget.md)
replaces a worst-child bound by the actual expected total child weight.
For each processed state $\sigma$, require

$$
 \mathbb E\left[W/P(n)+\sum_{\tau\in\mathcal C}v_n(\tau)
                  \,\middle|\,\mathcal H\right]\le v_n(\sigma),
$$

where $\mathcal C$ contains the newly scheduled states, including
retries and unfinished continuations, and $W$ charges all local
work and every lookup. The initial weight $V_0$ then gives
$\mathbb E W_{\mathrm{total}}\le P(n)V_0$ by finite telescoping
and monotone convergence. Every processing step must finish almost
surely and cost at least one operation; correctness and the required
joint sample law are separate.

This is a precise way for tensor reuse and average child sizes to
improve a complete recurrence. It does not assume independence between
the work and the created states. The current supported sources instead
give paid nonrecursive trials: their next required estimate is the
rate of obtaining a usable component.
