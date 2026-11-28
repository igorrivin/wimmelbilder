# Component buckets: complete dual test and strict row progress

[ComponentBucketReadout.lean](../formalization/Wimmelbilder/ComponentBucketReadout.lean)
checks the finite algebra behind the
[dual-guided alignment readout](dual-guided-alignment-readout.md).
Target check session **38589** passed the module and the existing
registered umbrella using pinned Lean 4.35.0 and cached dependencies.
All six axiom reports use only the standard axioms `propext`,
`Classical.choice`, and `Quot.sound`, with no `sorryAx`. No fresh
dependency build was needed. Registered umbrella integration passed
session **16509**, importing all 172 proof modules. No numerical producer
or reference calls are involved.

The actual source and target component labels are $L,R:I\to C$. A finite
edge family has endpoints $s,t:E\to I$ and binary dual weights $z_e$.
The source defines the **ordered** bucket

$$
 B_{cd}=\sum_{e\in E}z_e\left(
 [L(s(e))=c][R(t(e))=d]
 +[L(t(e))=c][R(s(e))=d]\right).
$$

It proves by the actual definitions and linearity that the pairing with
the component-$c$ alignment diagonal is $B_{cc}$ and the pairing with
the component-$c,d$ alignment polar is $B_{cd}+B_{dc}$. Thus an unordered
off-diagonal implementation adds the two ordered bins. A diagonal bin is
tested once, not replaced by $B_{cc}+B_{cc}$.

The complete-zero theorem states

$$
 (\forall c,\ B_{cc}=0)\ \land\
 (\forall c,d,\ B_{cd}+B_{dc}=0)
 \quad\Longleftrightarrow\quad
 z\text{ annihilates the entire alignment-row span at this scale}.
$$

The span on the right contains diagonals and polars for **all** binary
component coefficient functions. Completeness is not an assumed matrix
property: the source proves that the finite component unit functions span
the full coefficient space, constructs the actual bilinear row map, and
applies the checked quadratic-span pooling theorem. The converse tests
the corresponding actual unit-component generators.

If the same dual annihilates an acquired submodule $A$ and a diagonal or
off-diagonal bucket is nonzero, the source selects its actual alignment
generator $Q$ and proves $Q\notin A$. A final theorem proves the strict
inclusion $A<A+\mathrm{span}\{Q\}$. These six theorems support a complete
separation test and strict coefficient progress; no numerical rank or
successful acquisition premise replaces that argument.

The formal label interface directly describes a full partition, with one
label for each unforced component. In a proper-support implementation,
OUT is a forced zero and must be omitted from candidate component bins;
it must not be treated as an additional freely weighted component. That
restricted-domain variant, completeness of the acquired component labels,
and their arithmetic interpretation remain ordinary obligations.

Scalar values are also separate: a selected diagonal needs its root value,
a polar has its independently proved zero value, and every whole-row
point-star and known-edge correction must be retained before returning
the reduced constant. The dual pairs with the actual alternating
coefficient row, as defined in
[ComponentFixedAlignment](component-fixed-alignment-formalization.md).
The source does not silently identify a coefficient row with a value.

The finite-dimensional bound on the number of strict additions, the
deterministic search schedule, data structures, sparse bucket accumulation,
Gaussian elimination, provenance storage, index bookkeeping and claimed
bit-operation bounds are ordinary algorithmic consequences, not Lean
runtime theorems. In particular the result gives no probability that the
complete menu determines the actual factor-prefix target. A zero-bucket
dual certifies only non-readability for that named acquired menu.
