# Checked arithmetic of the retained carry-row cofactor

[RetainedCarryRowAddition.lean](../formalization/Wimmelbilder/RetainedCarryRowAddition.lean)
checks the actual natural-number cofactor and finite solution counts used
in [the retained-row profile argument](retained-carry-row-profile.md).
The source imports existing carry telescoping and finite-set machinery;
it does not import or invoke a numerical producer.

For $H,u,v,z,h,c\in\mathbb N$, with $c\le1$, it proves

$$
2(H+z+Hh)+(1-c)=(2v+c)+(2H+2u+1)
\quad\Longleftrightarrow\quad
z+Hh=u+v+c.
$$

The separate output-encoding lemma derives
$H+z+Hh=z+H(1-h)+2Hh$ when $h$ is a bit. With
$u,v,z<H$ and $h,c\le1$, the actual addition equality implies
the declared input and output widths and both state guards:
$C=2v+c<2H<a=2H+2u+1<4H$ and $D=H+z+Hh<a$.
The low-bit lemma also derives $C\bmod2=c$ and $(1-c)+c=1$.
Thus this is an actual selector-one cofactor, without summing away a
retained endpoint or silently removing its range condition.

`lowOutputAdditionSolutions M c` is the actual finite set of triples
$((u,v),z)$ with $u,v<M$, $z<2$, and $u+v+c=z$.
For every $M\ge2$, two set-equality proofs give exactly

$$
\begin{aligned}
c=0 &: \{((0,0),0),((1,0),1),((0,1),1)\},\\
c=1 &: \{((0,0),1)\}.
\end{aligned}
$$

Cardinality and parity follow from these derived sets: the count is three
or one, and in both cases its residue modulo two is one. Taking $M=2^k$
with $k\ge1$ gives the finite count used for the ordinary ANF coefficient
calculation. The formal theorem does not assume that coefficient is nonzero.

Two additional lemmas check the positive anchored two-row descriptor's
actual multiplication-by-three transition. For an input bit and a carry
at most two, division and remainder by two produce an output bit and
another carry at most two. Those actual quotient/remainder transitions
telescope to

$$
\mathrm{prefixWord}(\mathrm{output},n)+2^n\mathrm{carry}_n
=3\,\mathrm{prefixWord}(\mathrm{bits},n)+\mathrm{carry}_0.
$$

This uses the existing checked natural carry telescope. No assumed
terminal multiplication identity replaces the local recurrence.

The following remain ordinary in the accompanying note: interpreting the
odd finite count as a squarefree polynomial coefficient; degree monotonicity
under affine substitution; full and guarded support cardinalities; the
degree/support-to-profile inequality and its visitation consequence;
the three-state full-row and six-state guarded-row tensor constructions;
the anchored two-row residue decomposition; complete compiler work and
the next shared-row closure problem. In particular, these checked arithmetic
lemmas do not establish a factoring algorithm, an expected profile law,
or that the existing preprocessed tree acquires the unrestricted row.

## Validation

The target and the unchanged registered umbrella passed the pinned cached
checker in session `68622`, exit status zero. All ten reports contain only
the standard axioms `propext`, `Classical.choice`, and `Quot.sound`
(some use only a subset); there were no warnings. Earlier sessions `66515`
and `47713` exposed a finite-product simplification issue, corrected before
the successful check. No producer, numerical reference, experiment, or
fresh dependency build was run. Root registered this as module 193. The updated umbrella passed session
90300, exit status zero, using the checked artifacts; this did not rebuild
all 194 registered modules.
