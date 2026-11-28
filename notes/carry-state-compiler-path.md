# Transporting carry-state witnesses through affine preprocessing

The public cubic source in [selector-fiber-path](selector-fiber-path.md)
has a stronger local description than an arbitrary cubic polynomial.
Every row comes with a shared affine selector and two rank-two quadratic
branches. This note proves that the witnesses survive the current affine
preprocessing, gives the exact four-piece source interfaces, and separates
that bounded source cost from the remaining contraction cost. It also
identifies a closed arithmetic transfer family for the carry chain; its
final live-multiplicand sum remains the divisor-counting problem.

The final section reports two actual sparse source-acquisition traversals.
Arithmetic trial outcomes remain in their separate saved ledger; no
generic polynomial factoring bound is asserted.

## 1. The supplied source witness

Use the Boolean algebra
\[
       \mathcal B_V=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i).
\]
A row consists of a polynomial $q$ and seven affine forms
$L,u_0,v_0,\ell_0,u_1,v_1,\ell_1$, with a verified identity
\[
 q=(1+L)(u_0v_0+\ell_0)+L(u_1v_1+\ell_1).
\]
This is a polynomial identity in the Boolean algebra, not just an
identity on a selected successful assignment. Its degree is at most
three. Constants and coincident affine forms are allowed.

For an interior carry-state row, put
\[
 \begin{aligned}
 L&=N_j+C_{j,0},\\
 u_0&=A_i,&v_0&=S_i,&\ell_0&=S_{i+1}+A_{i+1}+A_i,\\
 u_1&=A_i+a_i,&v_1&=S_i+a_i,&
 \ell_1&=S_{i+1}+A_{i+1}+a_{i+1}+A_i.
 \end{aligned}
\]
The top row uses the same two products and the common affine remainder
$c_\alpha+A_{\alpha-1}$. These are the explicit switched-row identities;
no rank search or selector enumeration is needed to acquire them.
Endpoint constants, $a_0=1$, and $a_{\alpha-1}=1$ only specialize the
forms. The source acquisition and sparse/dense storage distinctions are
proved in Section 7 of the preceding note.

Each carry row uses the same actual selector $L$ across its column
constraints. Sharing its expression or memoized substitution is legal.
Replacing repeated occurrences by independent selector variables is not.

## 2. Why final-RREF transport is sufficient

The frozen [preprocessor](../code/quadratic_phase_compiler.py) collects
all affine source equations, solves them by Gaussian elimination,
substitutes their unique pivot expressions into the nonlinear rows,
and repeats when a substituted row becomes affine. It does not combine
nonlinear rows into new nonlinear equations. Duplicate equations are
retained once.

Suppose the final affine system is consistent. Its reduced row echelon
form gives an affine parametrization $\rho$ of the original coordinates
by the remaining free coordinates. Every free assignment has exactly
one original assignment satisfying these affine rows. Substituting
$\rho$ is a homomorphism of Boolean algebras: affine Boolean values are
idempotent, so addition, multiplication and square reduction commute
with the substitution. Therefore
\[
 \rho(q)=(1+\rho(L))\bigl(\rho(u_0)\rho(v_0)+\rho(\ell_0)\bigr)
       +\rho(L)\bigl(\rho(u_1)\rho(v_1)+\rho(\ell_1)\bigr).
\]
All seven transported witness forms remain affine.

Using the final parametrization directly on an original row agrees with
all earlier substitutions followed by the final one. Every earlier
pivot relation is contained in the final affine row space. Hence its
substitution has no further effect after $\rho$. By induction over the
preprocessing passes, each original source row reduces either to zero
or to a polynomial retained in the final nonlinear list. Conversely
every polynomial in that list descends from an original source row.
Thus the **set of nonzero reduced source polynomials** must equal the
preprocessor's final nonlinear-key set.

This gives a precise validation procedure:

1. Obtain the final RREF rows and its canonical free-variable substitution.
2. Substitute every original row and its witness directly by that map,
   normalize in the Boolean algebra, and verify the transported identity.
3. Discard rows reducing to zero. A constant-one reduction certifies
   inconsistency; it is not a disposable row.
4. Map each remaining canonical polynomial to the first verified witness
   with that key, and compare the complete key set with the preprocessor's
   nonlinear list. A mismatch is an implementation/certificate failure.

An original affine pin or a cubic row promoted to an affine constraint
must reduce to zero under the final parametrization. If Gaussian
elimination detects inconsistency, the original system has no solutions
and its count parity is zero; the witness map need not be constructed.

Deduplication here uses idempotence of a constraint's indicator:
$[q=0]^2=[q=0]$. It is not XOR cancellation of repeated constraints.
If two original equations reduce to the same $q$, either verified
transported witness describes that same remaining constraint. Equal
polynomials may have different valid selectors; selecting one by a
fixed rule is sufficient. Sharing a selector without verifying its
identity for that polynomial is insufficient.

The present preprocessor's substitution routine handles cubic monomials
algebraically; the older compiler's outer validation permits only degree
two. A new degree-three source interface must validate its own input
and witness bounds rather than bypass the older validation silently.

## 3. Four exact affine pieces, in two coefficient rings

On the branch $L=s$, the remaining equation is
$u_s v_s+\ell_s=0$. Its disjoint integral decomposition gives the four
supports
\[
 \begin{aligned}
 &[L=0,u_0=0,\ell_0=0],\quad
   [L=0,u_0=1,v_0+\ell_0=0],\\
 &[L=1,u_1=0,\ell_1=0],\quad
   [L=1,u_1=1,v_1+\ell_1=0].
 \end{aligned}
\]
Their natural-number sum equals $[q=0]$. The two selector values are
disjoint, and within either branch the two $u_s$ values are disjoint.
Gaussian normalization can remove inconsistent pieces, including those
caused by coincident forms or a constant selector. It never needs more
than four initial pieces for the row.

For parity only, the alternative identity
$[uv+\ell=0]=[\ell=0]+[u=1,v=1]$ gives
\[
 \begin{aligned}
 &[L=0,\ell_0=0]+[L=0,u_0=1,v_0=1]\\
 &\qquad+[L=1,\ell_1=0]+[L=1,u_1=1,v_1=1]
                 \quad\text{in }\mathbb F_2.
 \end{aligned}
\]
These pieces may overlap within a branch. Their overlaps cancel; the
natural-number disjointness or positive-mass assertions do not apply
here. In either coefficient ring, intersection with the transported
selector condition is mandatory.

[CarryRowAffineSplit](../formalization/Wimmelbilder/CarryRowAffineSplit.lean)
checks the supplied-value four-piece identities and the disjoint branch
labels. It does not formalize source acquisition, global affine
preprocessing, the Python compiler or its complexity.

The same row selector also gives an exact block-level identity:
\[
 \prod_i[q_i=0]
  =\sum_{s\in\mathbb F_2}[L=s]
           \prod_i[u_{i,s}v_{i,s}+\ell_{i,s}=0].
\]
This is one shared two-case split for the block, not separate free
selector choices per row. It does not bound the rank-two branch
products or show that expanding either branch is cheap.

## 4. Acquisition and contraction have separate ledgers

If $f$ free coordinates remain, each transported witness is seven
$f$-bit affine vectors plus constants. Each initial support has at most
three affine rows. Thus the four-piece source remains a bounded number
of descriptors even if the normalized polynomial has many monomials.

The required work still includes affine preprocessing, substitution of
all original rows and witness forms, checking the polynomial identities,
canonical-key comparisons, and normalization of all four pieces. An
original monomial of degree at most three can expand into up to
$(f+1)^3$ raw monomial occurrences. Those products and cancellations are
charged. Neither the constant number of pieces nor a compact witness
licenses omitting that expansion from the present verification path.
A future factored verifier would require its own proof and ledger.

A conservative fixed-degree bound also separates two implementations.
With $I$ source rows, the current repeated-substitution algorithm has at
most $V+1$ passes. A residual cubic has $O((V+1)^3)$ monomials, and each
can create $O((V+1)^3)$ raw terms under an affine substitution. Charging
$O(V+1)$ bits per packed mask gives a bound of
$\widetilde O(I(V+1)^8)$ using deterministic ordered/sorted parity
normalization, with Gaussian work included. The literal Python-set
prototype does not obtain a worst-case constant-time hash assumption
from this estimate; its saved ledger records selected operations.

A different, unimplemented preprocessing strategy can recompute every
original constant-term-count source row under the current full RREF
at each pass, instead of substituting expanded residual rows again.
The same final-parametrization argument proves correctness, while its
corresponding dense-mask bound is $\widetilde O(I(V+1)^5)$. Original
rows and all acquired affine consequences must remain available. This
is a concrete cost improvement to test separately if preprocessing is
the measured cap; it is not part of the present producer.

After source acquisition, every generated term pair, affine intersection,
private-variable elimination, identical-support cancellation, parallel
merge and descriptor comparison remains charged. A small final scalar
or four terms per source gives no bound on cumulative pair products.
The prototype's fixed caps must include preprocessing and witness
transport as well as the later bucket work. A cap is inconclusive; it
cannot certify a zero parity.

The declared numerical comparison uses the same ten public inputs
and symmetry-aware public length-class readout. Two source policies and
three elimination orders give sixty deterministic trials. Ascending and
descending original variable IDs supply the forty-policy subset matching
the preceding comparison. The twenty additional `states_forward` trials
were also declared before execution: eliminate free state coordinates
$i\ge\alpha$ in increasing order, then free factor coordinates
$i<\alpha$ in increasing order.
Counting caps are fixed in advance; any sparse large-source traversal
is a separate acquisition control, not a parity or factor search. All
factor fixtures remain outside the builder's public arguments. No
general completion probabilities are inferred from those trials.

## 5. A closed carry-transfer family, and its exact limitation

There is another rigorous description of the shared carry chain that
does not enumerate its exponentially large state domain. Fix an odd
positive multiplicand $a$ and restrict a state to $0\le C<a$. For one
public digit $\nu$, set
\[
 b=\nu+(C\bmod2)\quad\text{in }\mathbb F_2,\qquad
              T_\nu(C)=\frac{C+ab-\nu}{2}.
\]
The numerator is even, nonnegative and less than $2a$, so the next state
again lies in $[0,a)$. Modulo $a$,
\[
             T_\nu(C)\equiv 2^{-1}(C-\nu)\pmod a.
\]
Since $a$ is odd, this is a permutation of that state interval. Its
inverse is $C=(2C'+\nu)\bmod a$. Each transition has a unique selector
bit and internal extension.

For $k$ consecutive digits with word $R\in[0,2^k)$, the exact transfer
message between states $A,S$ is therefore
\[
 M_{k,R}(a;A,S)
   =[0\le A,S<a]\,[2^kS+R\equiv A\pmod a].
\]
To check both directions directly, a consistent fiber has the unique
integer
\[
                       U=(2^k S+R-A)/a.
\]
The numerator is greater than $-a$ and less than $2^k a$; divisibility
therefore forces $0\le U<2^k$. Its binary digits reconstruct exactly the
row selectors. Conversely telescoping a valid sequence gives the
congruence. The range-preserving transitions reconstruct the unique
intermediate states.

The message family closes under legal composition:
\[
 \sum_{B=0}^{a-1}M_{k,R}(a;A,B)M_{\ell,T}(a;B,S)
       =M_{k+\ell,R+2^kT}(a;A,S).
\]
There is at most one intermediate state on the left. Thus public word
lengths and digit blocks compose by shifts and additions without a
$2^\alpha$-entry carry table. The multiplicand may remain a live symbolic
parameter in this variable-modulus description. All range conditions
remain part of the message. Additional selector pins restrict the
reconstructed $U$ and must also be retained; the unqualified two-parameter
family is not closed after arbitrary selector restrictions.

Starting at zero and ending at the public $H=\lfloor N/2^\beta\rfloor$
reduces this message to $a\mid N$ together with the state range and
factor-length restrictions. It does not evaluate the final sum over
candidate multiplicands. In particular, storing this compact arithmetic
predicate is not equivalent to acquiring its parity over a Boolean
length/pin domain. This exact family explains both a real sharing
opportunity and the location where arithmetic counting remains.

## 6. The next measurable proof questions

The four-piece interface gives a concrete test of whether a smaller
parsimonious cubic source reduces total parity work under the existing
caps. The discriminating records are the final affine dimension,
transported selector spans, residual source and witness sizes,
generated/retained pieces at each shared boundary, cumulative product
and normalization work, and the exact query at which a cap or a
verified divisor occurs. The comparison must charge unsuccessful
source acquisition and every adaptive query, not only a completed
final contraction.

The [current sixty-trial ledger](../code/results/carry-state-factor-runs.json)
puts all forty-four unsuccessful trials in `bucket_join` (forty-three)
or `private_elimination` (one), not in source acquisition, witness
transport or initial preprocessing. This is a finite stage diagnosis,
not an asymptotic claim. It makes global reuse of acquired affine
constraints a more immediate experiment than the unimplemented
preprocessing optimization discussed above.

A precise next operation is a **current-message singleton refresh**.
Suppose the live parity product contains one unit-weight affine factor
$[Ax=b]$. A consistent RREF gives a unique pivot extension
$x=\rho(z)$, so
\[
       \sum_x[Ax=b]\prod_j F_j(x)
             =\sum_z\prod_j F_j(\rho(z))
             \quad\text{in }\mathbb F_2.
\]
Consume that factor, substitute its pivots into every other active
factor, normalize and coalesce, and remove the pivot coordinates from
the live-variable/order bookkeeping immediately. Otherwise a later
iteration could incorrectly count an already substituted pivot as a
free bit and introduce a zero factor. A row-free singleton is scalar
one and is simply removed; a zero factor gives zero parity.

Each existing affine term becomes at most one affine term under this
substitution, so the refresh itself requires no term branching. There
are at most $V$ newly eliminated pivot coordinates. If $T_s$ is the
total number of live terms touched by refresh $s$, a conservative bound
with deterministic normalization is
$\widetilde O(V^3\sum_s(T_s+1))$, at most
$\widetilde O(V^4(T_{\max}+1))$, plus charged trigger scans and
bookkeeping. Every factor update is charged. Nonconfluent coalescence
and changed elimination order prevent an automatic claim that every
capped run improves.

A singleton produced after parity cancellation is a support condition
of the **current query's parity message**. It need not be a logical
equation satisfied by every original assignment before private sums.
The displayed identity is sufficient for that query, with all its pins
already inserted. Exporting such a refresh to a different pinned query
would require a separate family certificate. This operation is a next
implementation target, not part of the frozen sixty-trial producer.

A useful sufficient certificate would bound the total work of acquiring
and consuming these shared interfaces for the required pinned queries.
One explicit, stronger certificate is a common affine cut span of rank
$O(\log n)$ fixing every $L,u_0,u_1$ needed by the sources: on each of its
fibers every remaining equation is affine and Gaussian counting is
exact. This extends the earlier rank-two cut-span test, but no such
small span is established for the arithmetic family. A local interface
schedule or the variable-modulus transfer language can be useful without
that global certificate.

The carry-transfer identity alone already eliminates the internal chain
symbolically; its unresolved step is the pinned divisibility sum over
the live multiplicand. The affine-list experiment asks whether an
acquired representation of that remaining interaction can stay small
under actual joins, rather than merely replacing the interaction by a
compact name. Alternatively, a public randomized policy can seek a
uniformly polynomial conditional mean-cost/verified-success ratio for
each fixed input, including length-class selection. Finite deterministic
completion or cap frequencies do not prove that ratio.


## 7. Actual 2048/4096-bit sparse acquisition controls

The [streaming driver](../code/run_carry_state_large_sources.py) uses
only the public $N,\alpha,\beta$ fields of the two existing plans in
[carry-column-large.json](../code/results/carry-column-large.json).
Their complete input-file hash is bound; diagnostic factor fields are
not used by the driver or passed to the builder. The
[declaration](../code/results/carry-state-large-declaration.json) was
saved before either traversal. Each pass fixes $V=\alpha\beta$,
expects exactly $V+3$ rows, and has a finite source-step cap
$1000(V+3)$. Encoded-row and aggregate-byte caps are respectively 8,192
and $8192(V+3)$; the row check follows serialization of the bounded-size
record and is not a strict allocator limit. The inputs have $\alpha=\beta=1024$ and $2048$.

Every emitted polynomial and all seven witness forms are serialized as
canonical compact JSON plus a newline and fed to SHA-256. The driver
keeps one row at a time, checks its metadata and counts the encoded bytes.
The builder keeps $O(\alpha)$ sparse affine forms and creates no
$V$-bit monomial masks on this path. The source is not saved as a giant
list or a giant serialized file. Both full traversals completed without
a restart or a source change:

| Input bits | Rows hashed | Source-step charges | Encoded bytes hashed | Elapsed seconds |
|---:|---:|---:|---:|---:|
| 2,048 | 1,048,579 | 50,238,511 | 380,386,041 | 48.31 |
| 4,096 | 4,194,307 | 201,336,791 | 1,625,092,104 | 179.76 |

The [saved results](../code/results/carry-state-large-sources.json) bind
the builder, driver, imported helper and input hashes. Across the two
passes, 5,242,886 rows and 2,005,478,145 encoded bytes were processed in
about 228.07 seconds. Both streams have maximum polynomial degree three,
maximum twelve polynomial terms per row, and maximum 423 bytes for one
encoded row. These are stream-record maxima, not process peak-RSS
measurements. The source-step counter charges the declared algebraic
visits/products; encoded byte counts and wall time additionally expose
serialization and hashing work. It is not a complete machine bit-cost
measurement.

Separate dense-builder calls used `max_input_bits=4096` and
`max_variables=4096`. Both rejected the variable count before source
emission, with zero source steps and zero emitted rows. No huge dense
array was allocated to demonstrate that rejection. These calls are
preflight controls, distinct from the completed sparse traversals.

The driver does not perform coefficientwise algebra replay of every
large witness, count any solutions, evaluate any factor assignment, or
search for a divisor. The source proof and the separately performed
bounded semantic audit justify the construction; these two controls
measure its actual acquisition and full-row hashing at the stated input
sizes. They establish no rate for later parity contraction.

Reproduce into fresh output paths to preserve the historical records:

```sh
python3 code/run_carry_state_large_sources.py --declare-only \
  --output /tmp/carry-state-large-declaration.json
python3 -u code/run_carry_state_large_sources.py \
  --declaration /tmp/carry-state-large-declaration.json \
  --output /tmp/carry-state-large-sources.json
```
