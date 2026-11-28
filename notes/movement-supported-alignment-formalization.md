# MovementSupportedAlignment: exact incident-edge support

Source: [MovementSupportedAlignment.lean](../formalization/Wimmelbilder/MovementSupportedAlignment.lean).
Ordinary algorithm: [movement-supported alignment quotient](movement-supported-alignment-quotient.md).

The source uses the existing actual component-mask diagonal and polar
definitions from [ComponentFixedAlignment](component-fixed-alignment-formalization.md).
For a supplied finite scale catalogue and its component labels, it defines
the movement set itself:

$$
 U=\{i\notin P:\exists\beta\text{ in the catalogue},\quad
                         L_\beta(i)\ne R_\beta(i)\}.
$$

It does not assume a row-support conclusion. Outside this set and the
public points, actual labels agree at every supplied scale. The previous
diagonal/polar cancellation identities therefore extend by span induction
to the **entire combined alignment row span**. After the actual
coordinate-line projection at $P$, the alternating coefficient
$Q(i,j)+Q(j,i)$ vanishes when neither endpoint lies in $U$.

For a finite graph edge list with a canonical strict orientation $i<j$,
let $F$ contain exactly the edges incident with $U$. The module constructs
an injection $F\to U\times I$: move a moved endpoint to the first position,
choosing the original first endpoint when both moved. Canonical original
orientation prevents two different unordered edges from having the same
image. Hence

$$
                         |F|\le |U|\,|I|.
$$

This is an actual finite cardinal proof, not a supplied incidence bound.
It also bounds the nonzero alternating support of every full-family row.
Finally, for any finite edge weights, the full projected dual pairing is
proved exactly equal to the sum over $F$. The proof removes zero terms
derived from the actual component labels, rather than assuming the two
pairings equal.

Six statements cover label fixation outside movement, full-span endpoint
cancellation, projected support, the incident-edge injection/count, the
nonzero-support count, and exact restricted pairing. The endpoint sets,
rows and pairings are mathematical finite objects; their implementation
acquisition and storage remain paid separately.

The scope deliberately excludes forest surjectivity, contracted-component
balance equations, elimination of a promise-cycle coordinate, original
target-family readout, and runtime. It also does not acquire a complete
endpoint catalogue or prove that supplied component labels are correct.
Completeness of those supplied data is needed to apply the finite theorem
to the complete arithmetic menu. Diagonal and public-point scalar
corrections remain those of the original exact kernel; projection never
licenses keeping an unjustified old right-hand side. No numerical or
probabilistic assertion is formalized.

The target-only cached check and current registered umbrella passed in
session `23331` (exit 0), with six reports using only the standard
`propext`, `Classical.choice` and `Quot.sound` axioms and no warnings.
No fresh dependency build or numerical observation was executed. Independent
source and scope review also passed without a correction.

Source SHA-256:
`dbfb83133e26c1f1fe54776a3857374c2ea42ead087d603c5d67444b2fcdcccf`.
Registry edits remain with the parent; this check did not register the
module or change any published dependency or numerical artifact.
