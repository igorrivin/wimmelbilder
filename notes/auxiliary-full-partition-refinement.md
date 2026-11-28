# Prospective auxiliary cuts and conditional length-class readout

The current source-only-boundary interface is an implementation choice.
Mathematically, auxiliary public endpoints may refine the full odd domain
anywhere, including the outer hub, while the original safe queries and their
labels remain unchanged. This note records the exact extension and a possible
next conditional wide-input interface. Neither interface is implemented or
numerically executed here; there is no experimental gain claim.

## 1. Preserve the original query family exactly

Let the old full interval partition have function space $V$ and $E_0$ cells.
Insert a supplied finite set of auxiliary odd-index endpoints, obtaining
$V'\supseteq V$ with $E$ cells. Each old cell indicator is the sum of its
new child indicators. This is an injective function map, and its tensor
square preserves every old coefficient row and its actual inverse-kernel
value. Keep the original $q$ safe obligations $D_i$ and their original
valued promise/zero rows, now expressed through those child incidences.
Do not replace the old queries by new independent labels or discard their
outside tensor components.

Old symmetry/root rows lie in the refined symmetry/root span. Marginal rows
sum from child margins; old range-zero rectangles remain sums of range-zero
child rectangles; old singleton points remain singleton points. Every old
aligned mask pair remains available in the refined space. Thus retaining the
old rows and acquiring the complete new menu can only enlarge the original
valued target-relation family. This is coefficient embedding, not a projection
which silently drops unknown coordinates.

Suppose a proposed packet consists of supplied interval unions $U,V$ and an
odd scale $\beta$, with the actual equality $\beta U=V$ modulo $K$ certified.
Insert **both** unions' endpoints. Then their indicators belong to $V'$,
and the original diagonal packet has value

$$
 \kappa_N(\mathbf1_U,\mathbf1_V)
     =\sum_{x^2=\beta^{-1}N\bmod K}\mathbf1_U(x)
     \quad\text{in }\mathbb F_2.
$$

The matching same-scale polars have value zero. The usual finite root acquisition and
membership costs are charged. No requirement that inverse-image endpoints
fall inside the old source intervals is needed. If $U,V$ together have $k$
intervals, they add at most $2k$ distinct cuts, so $E\le E_0+2k$ and $q$
is unchanged. A generic modular image $\beta U$ need not have few runs:
its representation, equality certificate and every retained endpoint must
actually be acquired. Counting only the input union while treating its image
as free would invalidate this bound.

The complete boundary-anchor catalogue and sparse-copy proof continue to use
the **new full partition**, with the same proper-support/full-domain cases.
Their costs use $E$, not $E_0$. A conservative complete readout envelope is
still $\widetilde O(E^3(n+1)^2+E^6+qE^4)$, plus supplied representation and
endpoint acquisition. Rebuilding or transforming old coordinates/provenance
is paid. If new singleton point stars are projected out, each whole old or
new row gets the new exact point correction; its original right-hand side
cannot be reused as an uncorrected projected value.

Auxiliary cuts can split the outer hub and can split an old safe window into
many target cells. The fixed-hub and one-window-one-cell hypotheses of the
[restricted baseline obstruction](baseline-mean-mass-progress.md) then need
fresh analysis. Merely breaking those sufficient obstructions proves no
target gain: an actual valued local relation or complete dual decision is
still required.

## 2. A strict local-gain example, proved directly

This is a small mathematical example, not a program run or a proposed rescue
of an earlier experiment. Take $N=143=11\cdot13$, $S=11$, and retain source
cut $9$. The original safe obligation for $A=[9,11]$ has window $B=[13,15]$.
Both odd masks have two points. The source $[4,7]$ with window $[21,35]$
supplies another unknown obligation edge. The two hub triangles therefore
show that the old point-enriched baseline cannot read the individual value
of $D_A$.

Add the single public target boundary $14$, leaving the original source
labels and queries unchanged. The old window becomes the singleton cells
$\{13\}$ and $\{15\}$. Their acquired point stars now read $D_A$ exactly:
$11\cdot13=143$, whereas the other three products from
$\{9,11\}\times\{13,15\}$ are $117,135,165$. These products have no
other modular lift at $K=256$. Hence the new original-valued relation is
$\kappa_N(D_A)=1$.

This is genuine additional local information from auxiliary point refinement,
not an alignment gain. Splitting a window of $b$ odd points into singletons
costs $O(b)$ endpoints/tests. Since a source of mass $m\ge2$ has window
mass at least $m-1$, this particular method does not cheaply eliminate a
large source mass by pretending that its cofactor window is small. Larger
gains need a useful compact packet/row certificate or another justified
acquisition mechanism.

## 3. Conditional source-length classes at genuine large width

A separate prospective interface may supply a public integer class index
$h\ge1$ with $2^h\le S$, so the class lies in $[2,S]$, and

$$
 A_h=[2^h,\min(2^{h+1}-1,S)],\qquad
 B_h=[\lceil N/\max A_h\rceil,\lfloor N/2^h\rfloor].
$$

Ignore publicly empty odd classes. Under the **additional promise that the
smaller prime belongs to $A_h$**, its safe count is one. The initial source
has one label and its full interval partition has $O(1)$ cells, regardless
of the bit length of $N$. One retained central cut creates two safe labels
and still $O(1)$ cells. Consequently a bounded complete acquisition at an
actual 2048/4096-bit $N$ is a meaningful prospect; the current dense engine's
initial $O(n)$ global-annulus geometry need not be substituted or capped
before this conditional query is formed. With constant geometry, the
arithmetic envelope above is $\widetilde O(n^2)$, with all actual helper,
certificate and input budgets still to be declared and verified.

There is an exact baseline negative control. If the class has odd mass
$M\ge7$, every central cut gives two children of mass at least three.
Their target windows are nonsingletons, so both original obligations retain
unknown edges. The point baseline therefore keeps mass $M$ and cannot read
which side contains the factor. Any complete-alignment improvement over this
baseline would be additional information, rather than singleton cleanup.

Conditional **values** of global factor-prefix queries are preserved: a
threshold outside the promised class is trivial, and a threshold inside it
is its safe child sum. The complete original global menu is not reproduced
for free. Retaining every outside annulus as a coefficient obligation would
restore its endpoint/row cost. The proposed small geometry is a different,
explicitly conditional readout interface.

For research controls, existing saved prime/factor certificates can bind
factor-containing classes before execution. That supplies the extra promise
to a fixture; it does not show how an $N$-only algorithm discovers the class.
There are $L=O(n)$ public nonempty length classes, exactly one containing the
smaller prime. A wrong class has actual total count zero. Adding a false
count-one row need not be detected by a partial or formal linear menu, so a
failed or apparently complete run does **not** certify that class empty.

A general algorithm can use bounded attempts and final direct verification
of $1<d<N$ and $d\mid N$. If every class attempt, including wrong classes and caps,
costs at most $Q(n)$, and the promised class succeeds with probability at
least $\eta(n)$, uniform class selection gives success probability at least
$\eta/L$ and expected paid work at most $LQ/\eta$ under the usual fresh or
reached-history retry hypotheses. A deterministic sweep must similarly pay
all classes and bound wrong-class behavior. Correct-class success/progress
is still an arithmetic assumption; constant initial geometry does not make
its exponentially many candidate integers small.

Implementation, source review, exact fixtures/caps, independent certificate
replay, metadata preparation and a fresh declaration are future work. No
frozen producer, experiment or artifact is changed by this note.

The [dyadic-class scope note](dyadic-class-verified-readout-formalization.md)
now records the Lean-checked unique public class, actual remainder verifier,
and joint class/seed success and cost identities. The checked list
$\{1,\ldots,n-1\}$ retains publicly empty classes, giving the slightly weaker
success denominator $n-1$. All probability, acquisition and implementation
scope above remains explicit.
