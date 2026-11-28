# Exact masked permutation contraction

[GuardedPermutationMasks](../formalization/Wimmelbilder/GuardedPermutationMasks.lean)
checks a finite contraction interface for the guarded carry-block family
in [comparator-carry-embedding](comparator-carry-embedding.md). Masks and
shared parameters survive the contraction. The module also proves the
ordered affine-unit label law, rather than assuming that law as a
premise. It does not acquire a small representation of the resulting
masks or sum over an unknown multiplicand.

## 1. The finite graph interface

For a supplied map f:X→Y and a mask M:X→R, define

$$
                   K_{f,M}(x,y)=M(x)[y=f(x)].
$$

R can be any semiring. A mask may include range restrictions, original
query pins, or other weights. For finite Y, a supplied second map g:Y→Z
and a second mask N:Y→R, the checked identity is

$$
 \sum_{y\in Y} K_{f,M}(x,y)K_{g,N}(y,z)
       =M(x)N(f(x))[z=g(f(x))].
$$

The multiplication order displayed here is valid even when R is not
commutative. The proof isolates the unique possible intermediate state
f(x); it contributes its actual mask N(f(x)), with multiplicity one.
Neither map needs to be bijective for this graph contraction. The
module separately proves the simpler form with only an intermediate
mask, as `guarded_graph_mask_contraction`.

`masked_transition_series` proves the general formula. The theorem
`masked_transition_parameter_series` applies it pointwise to f(p,x),
g(p,y), M(p,x), and N(p,y), using the same retained parameter p in both
children. The parameter is not independently copied or summed.

Parallel composition has a different exact update:

$$
 K_{f,M}(x,y)K_{g,N}(x,y)
       =M(x)N(x)[f(x)=g(x)][y=f(x)].
$$

This is `masked_transition_parallel`. It retains the equality of the
two destinations as an incoming-state restriction. It does not assert
that the intersection is again an unrestricted permutation graph.
These identities are exact over the natural numbers and over F₂, with
no appeal to parity cancellation or independence.

All unconsumed factors depending on the intermediate state must be
included in its mask, or retained as shared indices. The theorem permits
an arbitrary supplied mask function; it does not make its evaluation,
storage, or normalization free.

## 2. A checked affine-unit specialization

Let A be a ring, q an explicitly supplied unit, and v an element of A.
Define

$$
                       F_{q,v}(C)=q^{-1}(C-v).
$$

`unit_affine_transition_graph` checks

$$
                  D=F_{q,v}(C)\quad\Longleftrightarrow\quad qD+v=C.
$$

The module proves both uniqueness of D and bijectivity of F. Thus this
is a genuine permutation family with no unproved state-count premise.
Over a commutative ring, its composition is

$$
 F_{r,w}(F_{q,v}(C))=F_{qr,\,v+qw}(C).
$$

The proof substitutes the two checked row equations. In particular,
`unit_affine_power_block_compose` gives

$$
 F_{q^s,w}(F_{q^r,v}(C))
                  =F_{q^{r+s},\,v+q^r w}(C).
$$

The order of the shift is important: the later digit block w is
multiplied by the earlier coefficient q^r. The theorem includes zero
block lengths. `unit_affine_masked_series` then combines this arithmetic
identity with the finite graph contraction and retains the mask
N(F_(q,v)(C)) exactly.

For a concrete carry block, take A=Z/aZ and a supplied unit with value
two. The checked power formula then becomes the public label update
(r,v),(s,w)→(r+s,v+2^r w) in the residue ring. Producing the unit from odd
a, choosing representatives in [0,a), and identifying residue states
with the guarded natural carry states are ordinary steps from the
linked carry note. They are not additional Lean theorems in this module.
The finite type in the contraction theorem is the whole supplied state
space; guards may restrict it through masks without silently dropping
allowed states.

## 3. An exact natural interval for a selector mask

[SelectorPrefixIntervals](../formalization/Wimmelbilder/SelectorPrefixIntervals.lean)
connects the row equation to finite interval counts. Let a,M be positive
integers, 0≤v<M, and put

$$
 b(D)=\left\lfloor\frac{MD+v}{a}\right\rfloor,
 \qquad e(j)=\left\lfloor\frac{aj+(M-1-v)}{M}\right\rfloor.
$$

The numerator uses natural arithmetic: M−1−v is nonnegative, so there
is no hidden signed-underflow convention. The checked threshold is

$$
                   e(j)\le D\quad\Longleftrightarrow\quad aj\le MD+v.
$$

This proves e(0)=0, e(M)=a, monotonicity, and 0≤e(j)≤a for j≤M.
The exact half-open interval law is

$$
                 L\le b(D)<U\quad\Longleftrightarrow\quad e(L)\le D<e(U).
$$

For 0≤L≤U≤M, restricting D to [0,a) therefore gives exactly

$$
                         e(U)-e(L)
$$

states. `selector_prefix_states_eq` and `selector_prefix_states_card`
prove the finite-set equality and cardinality; the count theorem also
covers an empty interval by natural truncated subtraction.

The checked `selector_guarded_row_quotient` makes the carry connection
explicit: if MD+v=C+ab and 0≤C<a, then b=b(D). Thus a supplied interval
mask on the selector becomes the outgoing-state interval above. The
separate task of summing these endpoint expressions over unknown a is
not a consequence of the finite-set count alone.

## 4. A fixed selector prefix gives one arithmetic progression

[FixedSelectorFiber](../formalization/Wimmelbilder/FixedSelectorFiber.lean)
checks the arithmetic state identity for a supplied fixed selector
prefix. Suppose j≤t and a natural baseline satisfies

$$
                       a_0c_j=v_j+2^j A_j.
$$

For every natural k, set a=a_0+2^t k. The checked identity is

$$
                 ac_j=v_j+2^j\bigl(A_j+2^{t-j}c_jk\bigr).
$$

Consequently any state C_j satisfying ac_j=v_j+2^j C_j must be

$$
                       C_j=A_j+2^{t-j}c_jk.
$$

The module proves the polynomial identity, state uniqueness, the exact
quotient formula (ac_j−v_j)/2^j, and the j=t specialization. The proof
uses 2^t=2^j 2^(t−j) and positive-power cancellation. No list of k values
is enumerated.

For the arithmetic application, c_j and v_j are the low j-bit prefixes
of supplied c and v. Solving the odd-prefix congruence for a_0, obtaining
the nonnegative baselines A_j, intersecting state masks on k, and counting
factor-bit restrictions are separate acquisition steps. In particular
this module does not claim that an arbitrary input has an efficiently
acquired fixed selector prefix of useful probability.

A final checked no-wrap lemma states that, when ab<M and N<M,

$$
                         ab\equiv N\pmod M\quad\Longleftrightarrow\quad ab=N.
$$

Together with a supplied unit a modulo M, the earlier unit-graph theorem
identifies the only possible residue b as N a^(-1) modulo M. This does
not count which a have their inverse image in a prescribed interval.
For M a power of two, restricting to odd a supplies the relevant ordinary
unit condition; the inverse-interval count is still an acquisition
problem, not a formal consequence of no wraparound.

## 5. What this provides to a compiler

This is a sound rewrite rule for a supplied deterministic transition and
its masks. It avoids enumerating intermediate states in the mathematical
result. An implementation must still charge acquiring the maps,
constructing or evaluating their pulled-back masks, and checking the
privacy of eliminated variables. A short composition circuit need not
be a cheaply summable mask family.

In particular the full carry endpoints still contain the divisor test
and quotient-length restrictions described in the arithmetic note.
Nothing here computes a count or a moment over the unknown allowed
multiplicand. A concrete interval-counting or prefix-mask algorithm can
supply further acquisition results without changing these exact
contraction identities.

The three modules use cached finite-sum, unit-group, natural interval,
ring-normalization and arithmetic-tactic imports. Their printed axiom dependencies are at most `propext`,
`Classical.choice`, and `Quot.sound`; they contain no custom axioms,
`sorry`, or `native_decide`. Registration and the targeted cached checker
include the three modules and the umbrella. No numerical experiment is part
of this formalization stage.
