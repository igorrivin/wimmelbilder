# Selector-dependent fibers and a multiplication-row target

A selector-dependent matrix need not force enumeration of its selectors.
A supplied binary system $C(x)\sigma=t(x)$ has an exact fiber count at
each retained assignment $x$. The useful arithmetic question is what
remains on the live boundary after acquiring and eliminating that fiber.
This note gives an explicit switched-addition row, distinguishes its
already available affine pivot from a new representation choice, and
states the conditions for the parity-only compiler. It reports no new
experiment or general factoring rate.

## 1. The exact fiber and the square-matrix exception

Let $x\in\mathbb F_2^r$ be retained variables and
$\sigma\in\mathbb F_2^d$ private selectors. Suppose the complete consumed
block has indicator
\[
                         [C(x)\sigma=t(x)],
\]
where $C(x)$ has $q$ rows. At each fixed $x$, Gaussian elimination gives
\[
 \sum_\sigma[C(x)\sigma=t(x)]
 =\begin{cases}
  2^{d-\mathrm{rank}C(x)},&t(x)\in\mathrm{im}C(x),\\
  0,&t(x)\notin\mathrm{im}C(x).
 \end{cases}
\]
Consequently its parity is one precisely when the system has a unique
selector solution. A uniform integral weight multiplies this formula;
arbitrary selector-dependent weights require the corresponding weighted
sum. All incident constraints and requested selector pins must be
included before the selectors become private.

For a **square** $d\times d$ matrix there is an additional simplification:
\[
          \sum_\sigma[C(x)\sigma=t(x)]\pmod2=\det C(x).
\]
An invertible matrix has one solution for every right-hand side. A
singular matrix has either no solutions or an even-sized fiber. Thus the
parity is independent of $t(x)$. This does not hold for an arbitrary
rectangular matrix: full column rank still leaves a consistency test.
Appending selector pins usually produces just such a rectangular system.

If every entry of $C(x)$ has Boolean polynomial degree at most $h$,
its determinant has degree at most $hd$, including after Boolean square
reduction. The sum of a Boolean polynomial over all $r$ free bits is its
coefficient of the monomial containing all those bits. Hence the complete
parity sum is zero if $hd<r$. With a remaining boundary factor whose
Boolean polynomial has degree at most $D$, the sufficient condition is
$hd+D<r$. Affine restrictions can first be parametrized, with $r$ then
counting the remaining free coordinates. These are degree certificates,
not instructions to expand a possibly large polynomial. They apply only
when the stated coefficient representations and degree bounds have been
acquired correctly.

Pointwise Gaussian elimination is polynomial in the supplied matrix
size and coefficient-evaluation cost. It does not sum the resulting
rank/consistency function over all live $x$. Even a pointwise unique
fiber can leave the entire original counting difficulty on that boundary.

## 2. An exact switched-addition block

For $m\ge1$, consider $m$-bit words $a,A,S$, an incoming carry $c_0$, an outgoing carry
$c_m$, and one selector $\sigma$. All bits are Boolean. The intended
integer relation is
\[
                 S+2^m c_m=A+\sigma a+c_0.
\]
A schoolbook multiplication row has this form: it adds either zero or
one shifted copy of the multiplicand to a partial accumulator. Bits
outside the affected interval are retained by copy equations.

The full-adder equations in column $i$ are, over $\mathbb F_2$,
\[
 \begin{aligned}
  S_i&=A_i+\sigma a_i+c_i,\\
  c_{i+1}&=A_i\sigma a_i+(A_i+\sigma a_i)c_i.
 \end{aligned}
\]
Together these two equations are equivalent to the corresponding integer
bit addition. The full-adder equivalence is already checked in
[DirectAdder](../formalization/Wimmelbilder/DirectAdder.lean).

The sum equation forces
\[
                          c_i=S_i+A_i+\sigma a_i.
\]
Substitute it into the carry equation and use $\sigma^2=\sigma$ and
$a_i^2=a_i$ in the Boolean ring. The exact result is
\[
 c_{i+1}=A_i(S_i+1)+\sigma a_i(A_i+S_i+1).
\]
This is linear in the one remaining selector, although its coefficients
are quadratic functions of retained bits. The original equations were
not jointly linear in the selector and carries; this substitution is
the required algebraic step, not an assumed matrix encoding.

[SwitchedAdderStep](../formalization/Wimmelbilder/SwitchedAdderStep.lean)
checks the supplied single-bit sum substitution and carry identity over
$\mathbb F_2$. The full-row reconstruction and acquisition bounds here
remain ordinary proofs.

Define $m+1$ scalar equations $C_j(x)\sigma=t_j(x)$ as follows:
\[
 \begin{aligned}
 C_0&=a_0,&t_0&=S_0+A_0+c_0,\\
 C_{i+1}&=a_{i+1}+a_i(A_i+S_i+1),&
 t_{i+1}&=S_{i+1}+A_{i+1}+A_i(S_i+1)
       &&(0\le i<m-1),\\
 C_m&=a_{m-1}(A_{m-1}+S_{m-1}+1),&
 t_m&=c_m+A_{m-1}(S_{m-1}+1).
 \end{aligned}
\]
Here $x$ comprises $a,A,S$ and the two boundary carries. The first row
matches the supplied incoming carry; the middle rows match consecutive
reconstructed carries; the last row matches the outgoing carry.

Every satisfying selector reconstructs exactly one internal carry
assignment. Conversely every original addition assignment gives that
selector and reconstruction. This proves equality of counts, including
auxiliary multiplicities. The coefficients and right-hand sides have
constant-size Boolean polynomial descriptions per column, of degree at
most two. The descriptor has $O(m)$ monomials and $O(m\log(m+1))$ bits
of labels, and is constructed without enumerating selector or operand
assignments. Evaluating its rows and reconstructing a fiber at a supplied
boundary assignment takes $O(m)$ Boolean operations.

For one selector the complete integer fiber count is zero if the rows
are inconsistent, one if consistent with some $C_j=1$, and two if
$C=0,t=0$. Its parity is therefore the unique-selector case. This is an
actual rectangular arithmetic fiber; the square determinant shortcut
cannot simply replace its consistency rows.

## 3. The odd multiplicand pivot, and what is already implemented

In an odd-factor multiplication class, $a_0=1$. The first row is then a
fixed unit pivot:
\[
                              \sigma=t_0.
\]
The remaining block is exactly the conjunction
\[
                    C_j(x)t_0(x)+t_j(x)=0,
                    \qquad 1\le j\le m.
\]
Each residual has degree at most three and a bounded number of
monomials before any later substitution. All internal carries and the
selector have unique extensions. A pin $\sigma=b$ must become
$t_0(x)=b$ before the selector is dropped. A carry pin must likewise be
substituted into its explicit reconstructed expression.

The unit pivot alone is **not new inference**. In a ripple presentation
with explicit partial-product wires $p_i=\sigma a_i$, oddness makes
$p_0=\sigma$ an affine equation. Its first sum equation already yields
$\sigma=t_0$. The published
[affine preprocessing](../code/quadratic_phase_compiler.py) closes affine
rows and newly affine substitutions, so it can acquire that equation
when those source rows are present. Its chosen affine coordinates need
not name the selector as the pivot. The frozen
[direct source builder](../code/adder_presentations.py) uses column
compression trees, not an explicitly supplied whole ripple-row boundary;
no new behavior of that implementation is asserted here.

The representation change is to eliminate the functional partial-product
and carry wires together, reducing Boolean products explicitly, instead
of branching on $\sigma$. It trades auxiliary variables for the cubic
consistency predicates above. Eliminating $p_i=\sigma a_i$ is a nonlinear
functional substitution and is not the same operation as the current
purely affine preprocessing. Neither smaller source size nor this local
unique-extension proof bounds the cost of contracting the residual
predicates.

Across consecutive schoolbook rows, the outgoing accumulator of one row
is the incoming accumulator of the next. Those shared words cannot be
summed separately. A legal block can eliminate its internal accumulators
only after all their incident row equations are consumed. The simple
fiber formula does not make that contraction polynomial.

There is a useful limit case that exposes the remaining task. For a fixed
nonzero multiplicand $a$, a contiguous $k$-row block starting at shift $j$
has integer boundary relation
\[
                         S-A=2^j a\,u,
                         \qquad 0\le u<2^k,
\]
with sufficient word width and its declared endpoint conditions. Thus its
private multiplier block and deterministic internal wires have at most
one extension. At a fixed boundary, divisibility and range checks decide
that extension in polynomial bit work. Summing this predicate over a
live multiplicand is still a divisor-counting problem. For the whole
multiplication circuit it is the original proper-factor counting task,
not a new factor algorithm. This example shows why nullity zero alone
is not the required progress measure.

## 4. Valid parity-only affine elimination

Start from exact integral source indicators, or directly from identities
in $\mathbb F_2$. For $q=uv+\ell$, both the disjoint integral source split
and the overlapping parity identity
\[
                     [q=0]=[\ell=0]+[u=1,v=1]
                     \quad\text{in }\mathbb F_2
\]
are exact. The latter follows from $[q=0]=1+q$; it is not a positive
partition and carries no positive-mass argument.

The signed phase compiler's coefficients involving $1/2$ cannot simply
be reduced modulo two: there is no homomorphism from
$\mathbb Z[1/2]$ to $\mathbb F_2$. The integral affine-source route avoids
that issue.

A factor-consuming bucket schedule has the invariant that each message
is the parity of extensions through precisely its consumed factors and
eliminated variables. Products join messages with the proper shared
variables; summation eliminates a variable only after every incident
factor and query pin is included. Under that invariant:

- identical affine supports add by XOR and can cancel;
- two distinct parallel supports still merge to their exact union;
- a forced affine variable has one extension and is substituted;
- an absent or genuinely free eliminated bit contributes $2=0$;
- an even-weight integer message is the zero function modulo two and
  can be dropped before future joins on its surviving variables.

Every operation preserves the pointwise message, so later factors on
surviving variables cannot restore an even message's parity. Later pins
on a variable already eliminated are different: they change the sum
that was performed. For example, summing the free indicator $1$ over a
private bit gives zero, whereas pinning that bit first gives one. Such
queries must be rerun with the pin present, or use a representation
proved to retain the required marked information.

[AffineParityStep](../formalization/Wimmelbilder/AffineParityStep.lean)
checks finite integral-to-parity algebra and supplied local operations.
It does not formalize the whole compiler, its acquisition, or its caps.
A capped run remains inconclusive, not a zero count. Reduced weights
can save work, but no completion probability follows from that saving.

## 5. A concrete next block test and a progress parameter

A future comparison should first acquire the switched-row descriptor
from a declared public ripple source, verify its reconstruction identity,
and retain the same boundary words and pins in both representations.
It should separate the affine pivot already available to preprocessing
from the additional nonlinear wire elimination. No arithmetic run or
source change is made in this note.

The block ledger should record source acquisition; private selector and
carry counts; supplied uniform pivots versus assignment-dependent pivots;
residual polynomial degree and term count; still-shared accumulator and
operand interfaces; generated and retained contraction pieces; all
join, substitution and canonicalization work; and every cap status.
Comparing only the number of selectors or their rank omits the residual
consistency cost.

The next useful theorem would identify legally consumed multiplication
blocks for which these residual consistency messages admit a compact
shared representation **and remain in that representation through the
next block join**. An acquired bound on total descriptor and contraction
work for the required one- and two-pin queries suffices for the existing
factor-readout reduction. Alternatively a public randomized block or
presentation policy can target a uniformly polynomial conditional
mean-cost/verified-success ratio for every fixed input, including the
cost of selecting a factor-containing length class. Cheap empty classes
and pointwise unique fibers alone satisfy neither target.

The switched row isolates the exact remaining nonlinear term: the
selector coefficient $a_i(A_i+S_i+1)$ becomes a cubic predicate after the
public unit-pivot substitution. A constructive rule that shares those
predicates across the next accumulator interface would advance this
route. Replacing them by independent scalar counts, discarding shared
operands, or assuming every pointwise Gaussian fiber can be summed
cheaply would not.

## 6. A linear query bound without knowing the factor lengths

There is a useful ordinary bound for the declared
[public parity readout](../code/public_affine_parity_factor.py), assuming
all required source acquisitions and counts complete correctly. Let
$N=pq$ with distinct odd primes, let $n$ be its bit length, and put
$h=\lceil n/2\rceil$. The algorithm orders all public length classes
$2\le\alpha\le\beta$ with $\alpha+\beta\in\{n,n+1\}$ by increasing gap.
These gaps are exactly $0,1,\ldots,n-3$, each once: for each gap, precisely
one of the two possible sums has the required parity. The balanced class
is $(h,h)$ and occurs first.

Write $a\le b$ for the actual prime bit lengths; they are proof witnesses,
not algorithm inputs. If $a<b$, the balanced class is empty. Its total
parity and all $h-2$ interior unary moments cost $h-1$ queries. Every
following empty unequal class needs only its total parity: under the
semiprime promise it has at most one ordered factor assignment, so zero
parity certifies emptiness. The actual class has gap $g=b-a$ and total
parity one. Including that class, gaps $1,\ldots,g$ cost $g$ queries.
Its singleton factor bits then require $a-2$ unary queries. Thus
\[
                  Q=h-1+g+a-2=h+b-3\le h+n-4.
\]

If $a=b=h$, the first class has exactly the two ordered factor
assignments. Their first-factor words agree at the low and leading bits
but differ at an interior bit. Let $k\in\{1,\ldots,h-2\}$ be the first
odd unary moment, in increasing bit order. The total parity query costs
one, finding the anchor costs $k$, and the remaining $h-3$ bits use
anchor-plus-bit queries. Hence
\[
                      Q=h+k-2\le2h-4.
\]
The two-bit class with no interior coordinate cannot contain distinct
odd same-length primes, so it creates no missing balanced exception.
All these counts refer to distinct actual query keys. Every query has
at most two first-factor pins; no accumulating prefix is required.

If each acquired query costs at most $T(n)$, with its source construction
charged, this is $O(nT(n))$ plus the public class planning and final
integer verification work. An implementation must also charge failed
acquisition and capped queries; the prototype stops at the first such
failure rather than treating it as a zero answer. The bound does not
supply a polynomial $T(n)$ for arithmetic. It is a sharper readout
interface once such an evaluator is available, distinct from the older
dyadic-prefix parity query bound.

### A separate public shortcut for the balanced total

After an exact public nonsquare check, the **unpinned** equal-length
class always has even cardinality. Swapping the two factors is a
fixed-point-free involution: a fixed point would give $N=a^2$. This
argument does not require primality. Unique internal extension transfers
the involution to a parsimonious source even when its circuit wiring is
asymmetric.

A separately declared readout variant can therefore omit the initial
balanced total-parity query and use its proved value zero. It still
acquires every required unary and two-pin query, and it still uses the
semiprime promise for their singleton/two-point interpretation. Its query
bounds, when all needed queries complete, are one smaller than the
baseline above:
\[
             Q_{\mathrm{balanced}}=h+k-3,\qquad
             Q_{\mathrm{unequal}}=h+b-4.
\]
This is a scalar identity for the complete unpinned class, not a
pointwise zero-message identity. It does not justify deleting the source
and then trying to recover pinned counts from zero. The frozen baseline
formulas, calls and outcomes remain the baseline record; this shortcut
requires a separate experiment declaration.

## 7. A public carry-state source for the entire multiplication

The switched-row identity gives a concrete source to implement next.
Fix a public length class $\alpha,\beta\ge2$ with
$\alpha+\beta\in\{n,n+1\}$ for the odd input $N$. Retain the
$\alpha$ bits of $a$ and $\alpha$-bit states $C_j$ for
$1\le j<\beta$. Set the two endpoints from public data:
\[
                       C_0=0,\qquad C_\beta=\lfloor N/2^\beta\rfloor.
\]
The final constant fits $\alpha$ bits because $N<2^{\alpha+\beta}$.
For $0\le j<\beta$, require the exact integer recurrence
\[
                       2C_{j+1}+N_j=C_j+b_j a.
\]
Oddness of $a$ forces its selector bit to be
\[
                             b_j=N_j+C_{j,0}
                             \quad\text{in }\mathbb F_2.
\]

Acquire this recurrence by the switched-row formulas of Section 2 with
$m=\alpha$ and the following supplied boundaries:
\[
 \begin{aligned}
 A_i&=C_{j,i},&S_0&=N_j,\\
 S_i&=C_{j+1,i-1}\quad(1\le i<\alpha),&
 c_0&=0,\qquad c_\alpha=C_{j+1,\alpha-1}.
 \end{aligned}
\]
Indeed $S+2^\alpha c_\alpha=N_j+2C_{j+1}$. After the unit-pivot
substitution, the $\alpha$ residual rows of Section 3 impose exactly
this integer recurrence. No $b_j$ variables or private ripple carries
remain. Pin
\[
       a_0=a_{\alpha-1}=1,\qquad N_{\beta-1}+C_{\beta-1,0}=1.
\]
The last pin says that $b$ has length $\beta$. Its low bit is already
one because $C_0=0$ and $N$ is odd.

To prove soundness, multiply recurrence $j$ by $2^j$ and sum. The state
terms telescope, giving
\[
 a\sum_{j<\beta}2^j b_j
   =\sum_{j<\beta}2^jN_j+2^\beta C_\beta-C_0=N.
\]
The endpoint pins make both reconstructed factors proper and of their
declared lengths. [CarryStateTelescope](../formalization/Wimmelbilder/CarryStateTelescope.lean)
checks the supplied natural-number recurrence telescope and its endpoint
product consequence. The bit representation, unique extension and source
acquisition arguments remain ordinary proofs here.

Conversely, for a genuine factor pair $ab=N$, set
\[
 C_j=\left\lfloor\frac{a(b\bmod2^j)}{2^j}\right\rfloor
     =\frac{a(b\bmod2^j)-(N\bmod2^j)}{2^j}.
\]
The second equality uses equality of the low $j$ product bits. These
states satisfy the recurrence and $0\le C_j<a<2^\alpha$, so they fit
the declared bit widths. For fixed factors, the recurrence starting at
$C_0=0$ determines every next state uniquely. Thus the acquired Boolean
system is parsimonious: its assignments are in bijection with the
ordered factor pairs in the public class. No additional inequality
$C_j<a$ is needed to exclude spurious solutions; the exact recurrence
and endpoints already establish that bijection.

Before affine pins are substituted, the source has exactly
$\alpha+\alpha(\beta-1)=\alpha\beta$ Boolean variables and
$\alpha\beta$ residual rows, plus the three displayed pins and any
requested first-factor pins. Every row has degree at most three. An
interior residual has at most twelve raw monomial occurrences before
Boolean cancellation; a final-column residual has at most nine.
The coefficient stream is therefore acquired with $O(\alpha\beta)$
constant-size monomial operations and sparse coordinate-list payload
$O(\alpha\beta\log(\alpha\beta))$ bits. A packed monomial-mask
implementation can instead use $O((\alpha\beta)^2)$ bits for those
rows and must charge its chosen representation. Neither estimate
includes a contraction of the acquired system.

This source uses only $N$, public lengths and pins. Factor values appear
only as proof witnesses for its bijection. It is an exact Boolean cubic
encoding, not a reduction modulo two of the higher-precision column
congruences in [carry-column-system](carry-column-system.md), which would
lose arithmetic information. At the time of this note, this construction
is a proved source design, not an implemented or measured counting gain.
The current rank-two quadratic source interface does not accept general
cubic rows; it needs a separately checked source extension first.
Its next test is whether the fewer retained wires and constant-size cubic
rows improve the parity compiler's full acquisition-and-contraction
cost under a declared unchanged-cap comparison.

## 8. Four affine source pieces without expanding a general cubic

For each new row, retain its shared public affine selector
$L=N_j+C_{j,0}$. The interior residual has the explicit restrictions
$$
\begin{aligned}
 q|_{L=0}&=A_iS_i+(S_{i+1}+A_{i+1}+A_i),\\
 q|_{L=1}&=(A_i+a_i)(S_i+a_i)
                 +(S_{i+1}+A_{i+1}+a_{i+1}+A_i).
\end{aligned}
$$
The second equality uses $a_i^2=a_i$. At the top row, the affine
remainder in both branches is $c_\alpha+A_{\alpha-1}$. Apply the exact
rank-two split to each branch, including its equation $L=0$ or $L=1$.
This gives at most four disjoint affine pieces per cubic source row.
Column-zero identifications, endpoint constants and affine substitutions
preserve these identities; no polar-rank search is needed.

The next implementation should transport $L$ and the explicit product
witness with every source through affine preprocessing. If polynomial
deduplication combines identical rows, one valid transported witness
suffices. The whole row block has one common outer split
$\sum_{s\in\mathbb F_2}[L=s]\prod_i[t_i+sC_i=0]$;
independent copies of the selector would change the represented problem.
The four-piece source and shared cut do not bound subsequent list growth.
This interface is a proved construction to implement, not an executed
alternative to the frozen parity runs.
