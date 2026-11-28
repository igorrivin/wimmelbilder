# A bounded implementation plan for eligible cubic saturation

This is a design and ordinary complexity proof, not a new arithmetic run.
The existing [degree-drop rule](cubic-degree-drop.md) can be implemented
with one shared reduced basis and small per-variable restriction kernels.
The resulting conservative bounds are
\(\widetilde O(I C_3^2+V^9)\) bit work and
\(\widetilde O(I C_3+V^6)\) stored coefficient/certificate bits,
including a compact versioned proof DAG. Here \(I\) is the number of
supplied source rows; source acquisition remains separate and charged.
These improve the previously proposed full auxiliary-basis bounds
\(\widetilde O(V^{10})\) and \(O(V^7)\) after input compression.
They do not prove useful arithmetic acquisition.

## 1. Exact rule and the shared systematic basis

Work in the squarefree Boolean ring on \(V\ge1\) variables. Let
\(C=C_3(V)=\sum_{j=0}^3\binom Vj\), with binomial coefficients zero
past \(V\). For coordinate \(i\), let \(\pi_i\) retain precisely the
cubic coordinates whose monomials do not contain \(i\), and put
\[
 K_i=\ker\pi_i,
 \qquad k=\dim K_i=C_2(V)+\binom{V-1}{2}=V^2-V+2.
\]
Distinct forbidden cubics produce distinct quartics after multiplication
by \(x_i\). Consequently
\[
 x_i f\in F_3\iff f\in K_i,\qquad
 P(S)=S+\sum_i x_i(S\cap K_i).
\]
No degree-four coordinates need be constructed to test eligibility.
The intended terminal result is the least \(P\)-stable space containing
the supplied space. It is not the full degree-three operator \(L_3\),
which also permits cancellations through degree-four intermediates.

Keep a **globally reduced** basis \(b_p\) of \(S\), indexed by its
pivot coordinates \(p\in J\): its pivot columns form an identity matrix.
Use a degree-compatible fixed column order; active cubic coordinates may
be appended, with zero entries in all older rows. A merely forward-echelon
basis does not suffice for the following restriction argument.

Set \(J_i=J\cap K_i\), meaning pivots whose coordinate monomials are
allowed, and \(a_i=|J_i|\le k\). In any combination
\(f=\sum_{p\in J}\lambda_p b_p\), the coefficient at a forbidden
pivot \(p\) is exactly \(\lambda_p\). Therefore
\[
 S\cap K_i
 =\left\{\sum_{p\in J_i}\lambda_p b_p:
             \sum_{p\in J_i}\lambda_p\pi_i(b_p)=0\right\}. \tag{1}
\]
The restriction includes forbidden **nonpivot** coordinates as well.
Discarding them would enlarge the kernel incorrectly.
[RestrictedPivotKernel](../formalization/Wimmelbilder/RestrictedPivotKernel.lean)
checks this abstract restricted-span identity and the vanishing of
forbidden pivot coefficients under explicit coordinate/projection
compatibility hypotheses. It does not formalize the dynamic updates,
queue, implementation or cost bounds below.

Let \(H_i\) have the \(a_i\) rows \(\pi_i(b_p)\), \(p\in J_i\).
Maintain an invertible row-operation matrix \(T_i\) with
\[
 E_i=T_i H_i.
\]
The nonzero rows of \(E_i\) have a set of identity pivot columns; its
other rows are zero. This is an arbitrary **systematic** pivot basis,
not necessarily the canonical leading-column RREF. A zero row supplies
an eligible polynomial via the same row of \(T_i\). Their actual
polynomials are retained immutably when first acquired.

Only these at-most-\(k\)-row tables are needed for each variable. There
is no per-variable copy of the full \(\dim S\)-row global basis.
Zero coefficient rows need only a zero marker, although their coefficient
transforms and saved eligible polynomials still consume charged storage.

## 2. One global insertion gives one inexpensive kernel update

Suppose a new independent global row \(r\) has pivot \(p\) and zero
coefficients at all old pivots. Before clearing its column in the old
rows, retain their old coefficients \(v_j=(b_j)_p\). The new global
reduced rows are
\[
 b'_j=b_j+v_jr,
\]
with \(r\) appended. The old pivot-column identities remain intact.
All auxiliary updates for this event finish before any newly queued
product is processed.

### Allowed new pivot

If \(p\in K_i\), the allowed domain grows by one. Write
\(v=(v_j)_{j\in J_i}\) and \(w=\pi_i(r)\). Then
\[
 H'_i=\begin{pmatrix}H_i+v w\\w\end{pmatrix}.
\]
Replace every old transform row \(t\) by \((t,tv)\). Its image is
still the old row \(tH_i\). Append the new transform row selecting
\(w\), reduce it against the existing systematic pivots, and, if it is
nonzero, choose and clear one new pivot column. These are invertible row
operations. A newly zero row is one new kernel direction.

In particular an old kernel vector \(\lambda\) transports as
\((\lambda,\lambda v)\). Its polynomial is unchanged:
\[
 \sum_j\lambda_j b'_j+(\lambda v)r
        =\sum_j\lambda_j b_j.                            \tag{2}
\]
There is no reason to re-emit or requeue that old polynomial.

### Forbidden new pivot

If \(p\notin K_i\), the domain does not grow. Now
\(v=H_i[:,p]\), \(w=\pi_i(r)\), and \(w_p=1\), so
\[
 H'_i=H_i+v w.
\]
The following rank-one update avoids recomputing elimination.

1. Inspect column \(p\) of \(E_i\). If it is zero, the table is unchanged.
2. Otherwise select a nonzero row \(q\) with entry one there. Add row
   \(q\) to each other row having entry one at \(p\), updating \(T_i\)
   identically. Replace \(q\)'s old auxiliary pivot by \(p\). The other
   chosen pivot columns remain identity columns.
3. After the global update only row \(q\) changes, by addition of
   \(w\). Its coefficient at \(p\) becomes zero. Reduce this one row
   against the remaining pivots; if nonzero, choose a new pivot and clear
   it in the other rows. If zero, it is one new kernel direction.

The old zero rows are untouched. Their polynomials also stay unchanged,
because \(\lambda H_i=0\) implies \(\lambda v=0\).
Each case uses \(O(a_i A+a_i^2)\) coefficient-bit work for active width
\(A\): a constant number of scans of at most \(a_i\) rows, each of
width at most \(A\), and the corresponding transforms of width \(a_i\).
Requiring canonical numerical pivot order afterwards would introduce
unnecessary extra work and is not part of this design.

The kernel dimension rises by at most one per global insertion.
Constructing its new eligible polynomial from the transform row costs
\(O(a_i A)\) bit work and checks that its forbidden restriction is zero.
Store its actual coefficients and enqueue \((i,f)\) exactly once.

The [bounded primitive checker](../code/check_restricted_pivot_update.py)
and its [saved records](../code/results/restricted-pivot-update-checks.json)
now implement these two updates. They cover every matrix of dimensions
at most3 by3 and every admissible update, plus128 fixed larger matrices:
817 matrices,38,501 allowed updates,8,399 forbidden updates and28,525 new
kernel directions. Exact transforms, invertibility, independent fresh
kernels and old zero-row transport are checked. The bounds of at most
2a and3a−1 systematic row operations are separate from the charged
coefficient-transform work. These are primitive tests, not an implemented
global engine or an asymptotic performance experiment.

## 3. Persistent engine and terminal certificate

A proposed deterministic engine has four kinds of pending work:
source insertion, completion of a global reduction/update, propagation
to auxiliary tables, and an eligible-product queue. A propagation event
records the new pivot, immutable new row, saved old pivot-column bits,
and next variable to update. New product processing is suspended until
that propagation is complete.

For a queued \((i,f)\), verify eligibility on the stored coefficients,
form \(x_i f\) by support union with Boolean cancellation, and insert it
globally. Existing source rows, all new global rows, and queued eligible
polynomials vanish on every original solution. Each successful global
insertion increases rank, at most \(C\) times. Each variable acquires
at most \(k\) independent eligible polynomials, hence there are at most
\[
 Q\le Vk=V(V^2-V+2)                                      \tag{3}
\]
product attempts, regardless of dependencies among their outputs.

At termination there must be no unread source, unfinished update,
unpropagated global row, or unprocessed product. The stored eligible
polynomials then span every \(S\cap K_i\), and each of their products
belongs to \(S\). Thus \(P(S)=S\). Every step lies in every
\(P\)-stable extension of the initial space: an eligible member remains
eligible when its ambient span grows. Induction proves leastness.
Changing within-degree order or queue order preserves that completed
space, but can change capped behavior and cost.

A resource exit keeps the current sound space and every pending-state
field. It is not a terminal certificate. A partially propagated event
must never be mistaken for an empty eligible queue. A factor readout may
use a sound retained affine chart even if some table update is unfinished,
but no auxiliary table with a stale version may generate a new product.

The first prototype should keep its variable chart fixed. The previous
least-\(L\) affine-refresh theorem is not automatically a transport
proof for this more restricted eligibility rule; a new chart operation
would need its own compatibility argument or an explicit new inference
contract.

## 4. Provenance, caps and the improved bound

Global backward reduction changes old coefficient rows. Preserve sound
certificates through immutable **version IDs**, not through unchanged
row IDs: a replacement is an XOR node with two earlier version parents.
A new eligible polynomial is a recorded combination of current global
versions; its product is a variable-multiplication node with a checked
eligibility certificate. Source nodes bind the original source tape.
Only current dense rows are retained. Historical dense row snapshots or
fully expanded original-generator multipliers are not required.

A final checker can verify the version DAG, global pivot identities,
\(E_i=T_iH_i\), invertibility of \(T_i\), systematic pivots, and equality
of the saved eligible span with the zero-row kernel. The product records
then prove terminal closure. Optional auxiliary-operation traces store
indices/operation references, not dense matrices after every operation.
Their writing, hashing and replay are charged separately. A proof digest
alone is not a soundness or terminal-closure certificate.

With \(A\le C\), global reduction and backward clearing cost
\(O((I+Q)A^2)\). At most \(C\) successful insertions trigger auxiliary
work, bounded by
\[
 O\!\left(C\sum_i(a_i C+a_i^2)\right)
       \subseteq O\!\left(CV(kC+k^2)\right).
\]
Constructing all new eligible polynomials costs \(O(QkC)\), already
covered. Therefore the conservative total coefficient-bit bound is
\[
 O\!\left((I+Vk)C^2+CV(kC+k^2)\right)
              =O(IC^2+V^9).                            \tag{4}
\]
The current global basis, auxiliary coefficient tables and transforms
use
\[
 O\!\left(C^2+VkC+Vk^2\right)=O(V^6)                    \tag{5}
\]
coefficient bits. Saved eligible vectors can use their compressed
\(K_i\) coordinates, adding at most \(Vk^2\) bits. Coordinate maps,
exact deterministic lookup structures, queue indices and provenance add
explicit index factors. There are at most
\(O((I+Vk)C+C^2+Vk^2)\) global/kernel certificate operations; even a
retained auxiliary operation log adds only \(O(VCk)\) events. Thus a
versioned DAG fits \(\widetilde O(IC+V^6)\) bits. Input files and inherited
certificates are additional payload. No average-time hash-table or fast
matrix-multiplication premise is used.

Use actual bit lengths for coefficient and witness XOR charges, with a
conservative prospective payload guard before every new row, transform
extension, queue entry, version node or active column. Reserve an entire
atomic update's charge before mutating it, or retain its exact unfinished
stage. Source reconstruction, RREF conversion, all kernel warm-up,
term construction, readout, output serialization and hashing must be
charged. Logical payload is not Python resident memory.

## 5. Proposed bounded declarations before any run

The following are proposed fixed declarations, not executed controls.
Changing one after seeing an outcome requires a separately disclosed run.

**Remaining engine validation.** The bounded primitive updates above
are already checked. The future engine must additionally test a cap at
each unfinished global/kernel/propagation stage. Independently compare complete
\(P\) closures with the slower full forbidden-first method on small
systems. Both the generic strict example and the acquired arithmetic
cubic identity should be included. Equality of final spans, rather than
selected witness presence, is the completion test.

**Boundary prototype.** Use all four already declared cubic boundary
preimages, with their existing source bindings; retain the two endpoint
coordinates. Fix \(V\le9\), active cubic columns at most130, global rank
at most130, and eligible queue at most1,000. Retain the previous boundary
budgets of one million source attempts, ten million term visits/XORs,
\(10^{10}\) selected bit work and \(10^8\) logical payload bits, adding
an explicit one-million-node certificate cap. Readout is the fixed
sixteen-candidate affine check; any separate flat repair must declare
and charge its additional inference/readout phase.

This boundary run is **validation, not a new factor-acquisition test**.
Its \(P\) closure is contained in the already completed boundary
\(L_3\) closure, which is nonflat and has a too-large affine cover in
all four cases. Consequently this weaker boundary inference alone
cannot improve those completed readouts. It should nevertheless recover
the concrete identity
\[
 g=xy+xz+yz+xw+yw+xyz,
 \qquad (x+y)g=(x+y)(z+w).
\]
The individual products \(xg,yg\) are cubic. This verifies the intended
eligible-cubic mechanism without allocating degree four.

**Ambient continuation.** The genuinely new acquisition test starts
from the four full archived spaces, not their boundary preimages:
source cases11,13,14,15, with variable counts63,100,74,86 respectively.
Use all four, with no outcome-based omission. Fix the previous new-source
limits:128 variables,200,000 active columns,60,000 retained global rows,
200,000 source/product attempts,20million term visits,50million
coefficient/witness XORs,\(2\cdot10^{12}\) selected bit work and
\(4\cdot10^9\) logical payload bits. Add fixed caps of two million
version nodes, \(Vk\) eligible entries, and129 public readout calls.
Use the existing compressed/decoded input caps of64/256MiB per proof,
with128MiB for the inherited family. All these are **new aggregate
continuation budgets**, not fresh budgets per variable or sweep.

Warm-up may exhaust these limits before new products are processed;
that is an informative resource exit, not a mathematical failure.
Do not allocate the worst-case per-variable table up front. Check each
actual table/transform growth against the one shared payload budget.
Charge the archived acquisition as inherited work and charge this new
reconstruction and RREF conversion again as newly performed work.
Pending initial generators must be inserted or remain explicitly pending.

Acquire one baseline projected readout after initial source installation,
then read out after each new independent affine pivot, with the same
sixteen-candidate ceiling. There are at most \(V+1\) such calls including
the baseline. Every call, including misses, is charged. Early proper
factor exits are verified directly. Factor diagnostics may be performed
only after the public result. A cap does not reset the budget or authorize
changing the variable order, candidate ceiling or declaration.

## 6. The next acquisition question

The four full source spaces contain sound information not present in
quadratic-only boundary projections. In the actual cubic-witness chart,
the observed forms are constants or distinct ambient variables, so its
two eligible products lift directly to ambient eligible products too.
This motivates the ambient continuation, but does not predict useful
rank, flatness or success on its other states.

The testable question is whether the new complete rule, or a charged
partial schedule with early checked readout, acquires small factor
projection rank or a usable flat boundary on a broader public
multiplication family. For a randomized public class/presentation trial,
the sufficient theorem remains a polynomial conditional mean-cost to
checked-success ratio on every promised fixed input. An exact space
comparison, a strict cubic witness and the polynomial bound (4) do not
supply that probability. The source/table reconstruction cost belongs
in the same numerator. No new arithmetic run or general progress theorem
is asserted by this plan.

## 7. How much of the critical path is bounded work?

The restricted-pivot primitive is checked. Building the persistent engine
with its proof DAG and atomic resource states is the next bounded
implementation/audit checkpoint; the four declared ambient continuations
are a subsequent bounded evidence checkpoint. Their results may be
factors, completed spaces or caps. There is no reason to promise a
specific arithmetic outcome or a calendar date for those runs.

A smaller [tensor-sharing demonstrator](shared-boundary-tensor.md) has
now completed and been checked. The two
already acquired equations in source case14 have supports
\(\{0,1,2,3,4\}\) and \(\{1,2,3,5,6\}\). For their common separator
\(s=(x_1,x_2,x_3)\), form the eight-entry tables
\[
 A(s)=\#\{(x_0,x_4):g_A=0\},\qquad
 B(s)=\#\{(x_5,x_6):g_B=0\}.
\]
The exact shared contraction is \(\sum_s A(s)B(s)\), which equals
the already certified zero count84. Acquiring these local tables uses
\(8(4+4)=64\) local equation evaluations and then eight table products;
it does not enumerate all128 joint assignments. The supplied-table
contraction is also checked in Lean. This concrete reuse example counts
the acquired two-equation system, not the original two-solution factor
network, so its spurious boundary points must not be called factors.

One such exact sharing example is enough to justify continuing that
construction route. It does not establish a polynomial contraction
width for the full arithmetic network. Beyond the bounded checkpoints,
two quantitative obligations remain: publicly acquire a sound useful
arithmetic state/representation at its charged cost, and prove enough
checked success or progress on every promised fixed input. A single
mean-cost/success theorem could discharge both. Neither obligation has
a defensible completion-time estimate at present. Finishing the engine
or this separator contraction is therefore distinct from finishing a
proof of expected-polynomial factoring.
