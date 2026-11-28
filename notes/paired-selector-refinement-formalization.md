# Checked paired-selector refinement

[PairedSelectorRefinement.lean](../formalization/Wimmelbilder/PairedSelectorRefinement.lean)
checks the actual mask patch and integer boundary identity used in
[the half-turn boundary catalogue](half-turn-kernel-boundary-catalogue.md).
It derives preservation of the old labels from the patch construction;
it does not assume that the resulting partition is already a refinement.

The data are an actual point map $\tau$, a cell label $c(x)$ unchanged by
$\tau$, and two Boolean selectors $H,G$ complemented by $\tau$. Each
paired cell has two supplied old labels $L_i,R_i$. The old label at $x$
is $R_{c(x)}$ if $H(x)=1$, and $L_{c(x)}$ otherwise. This is the finite
representation of the two original interval labels on each paired cell;
acquiring that representation from circular cuts remains ordinary.

The source constructs

$$
 F(x)=
 \begin{cases}
 G(x),&L_{c(x)}=R_{c(x)},\\
 H(x),&L_{c(x)}\ne R_{c(x)}.
 \end{cases}
$$

It proves $F(\tau x)=1-F(x)$, with Boolean complement understood, and
defines the new label as $(c(x),F(x))$. The explicit decoder sends
$(i,0)$ to $L_i$ and $(i,1)$ to $R_i$. Applying that decoder to the new
label recovers the old label at every actual point. Consequently every
old-label function, with values in an arbitrary type, is exactly a
function of the new labels. Equal new labels therefore imply equal old
labels. These conclusions concern all old-label functions simultaneously,
not one selected query.

For any complemented selector $F$, the source defines integer indicators

$$
 a_{i,b}(x)=[c(x)=i\ \text{and}\ F(x)=b],
 \qquad C_i(x)=[c(x)=i].
$$

It derives the actual identity

$$
                       a_{i,b}(x)+a_{i,b}(\tau x)=C_i(x).
$$

For an arbitrary step map $s$, taking the difference of this equality at
$sx$ and $x$ proves

$$
 \bigl(a_{i,b}(sx)+a_{i,b}(\tau sx)\bigr)
   -\bigl(a_{i,b}(x)+a_{i,b}(\tau x)\bigr)
                      =C_i(sx)-C_i(x).
$$

This is the integer common-boundary identity for both actual selector
pieces. It applies to the constructed patch using its proved
complementarity. Changing both boundary signs for the circular-polynomial
convention preserves the identity; the source does not conflate integer
indicators with binary addition.

Finally, on any finite pool closed under $\tau$, the source proves the
exact image-set identity

$$
 \{(c(x),F(x)):x\text{ in the pool}\}
      =\{c(x):x\text{ in the pool}\}\times\{0,1\}.
$$

Thus the number of occupied new labels is exactly twice the number of
occupied paired cells, including the empty-pool case. No transitivity,
uniform cell size or supplied nonempty-piece premise is required: the
second selector value is realized by $\tau x$.

There are nine reported declarations: patch complementarity, old-label
reconstruction, simultaneous old-function reconstruction, refinement of
label equality, the integer indicator sum, the step-boundary equality,
the actual label-image equality, its cardinality, and the cardinality
for the constructed patch.

The following remain ordinary: constructing the paired cells by
symmetrizing circular interval cuts; the bound of at most $E$ paired
cells; the physical modular affine selector and its complementarity;
the integer rational-kernel characterization; acquiring and valuing the
binary kernel span; the sparse collision decoder and $256E^2$ candidate
bound; exact overlap/root/row acquisition; preservation of the complete
valued alignment family under refinement; and every complexity or
prefix-progress conclusion. The checked label reconstruction supplies
the finite pointwise preservation needed by those applications.

Validation: target-only cached session **37846** exited successfully,
together with the unchanged registered umbrella. All nine reported
declarations use only subsets of `propext`, `Classical.choice` and
`Quot.sound`. There were no warnings, new dependency builds, numerical
observations, registry changes or umbrella-source changes.

Integration: the source is now registered as module 200. The updated
umbrella passed cached integration in session **71490** with exit code
zero. This checked the imports of all 200 registered modules; it did not
rerun numerical observations or freshly elaborate all module sources.
