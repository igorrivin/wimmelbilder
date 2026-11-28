# Checked transport between two actual carry blocks

[MixedCarryBlocks.lean](../formalization/Wimmelbilder/MixedCarryBlocks.lean)
imports the checked actual modular paths of `RepeatedTripleCarry` and,
transitively, the quotient-band lemmas of `SingleCarryLattice`. It proves
fourteen statements supporting
[the two-block compiler](two-block-carry-amalgamation.md).

For every positive integer $H$, odd signed integer $s$ and integer
index $v$, it proves the actual remainder and odd-index identities
$$
 (s(2v+1))\bmod(2H)
       =2\bigl((sv+(s-1)/2)\bmod H\bigr)+1,
$$
$$
 \bigl((s(2v+1))\bmod(2H)-1\bigr)/2
       =(sv+(s-1)/2)\bmod H.
$$
The proof derives the odd decomposition from `Odd s`, and derives the
doubled remainder from Euclidean division and canonical remainder
bounds. It does not assume $s$ or $v$ is canonical.

The module defines the integer offset
$\delta_m=(1-H)(3^m-1)/2$ and proves its doubled formula. On the actual
recursive first path it derives
$$
 \mathrm{End}_m(2H,2u+1)=2(3^mu+\delta_m)+1.
$$
Consequently, with
$F(u)=s3^m u+s\delta_m+(s-1)/2$, the actual intermediate residue is
$2(F(u)\bmod H)+1$. The actual second path is proved equivalent to the
centered inequality
$$
              -H\le3^n(2(F(u)\bmod H)+1-H)<H.
$$
This uses the earlier actual-path induction; no gate is replaced by an
assumed affine iteration. The strict odd dyadic support and its explicit
integer interval endpoints are the previously checked/ordinary
specializations described in the companion notes.

A separate exact band theorem rewrites the conjunction of the raw
modular interval and an arbitrary canonical intermediate interval as
$$
 \exists t,q\in\mathbb Z:\quad
 L\le\alpha u+\beta-pt<U,
 \qquad l\le F(u)-Hq<r.
$$
With positive periods and both intervals inside their canonical
periods, the auxiliary pair $(t,q)$ is unique. The intermediate quotient
is additionally proved equal to $F(u)/H$, and its affine residual is
proved equal to $F(u)\bmod H$. Signed slopes, offsets and quotients are
permitted.

For two actual successful paths and this canonical quotient, the module
then derives the final actual endpoint
$$
 \mathrm{End}_n\bigl(2H,(s\,\mathrm{End}_m(2H,2u+1))\bmod2H\bigr)
       =2w+1,
$$
$$
 w=3^n s3^m u-3^nHq+
             3^n(s\delta_m+(s-1)/2)+\delta_n.
$$
It proves $0\le w<H$ from the actual endpoint-range theorem, and checks
the reflected output identity $2H-(2w+1)=2(H-1-w)+1$.

The formalized objects are the actual forward-residue paths and
endpoints. The finite pushforward interpretation, source-feature
bijection, explicit source-support endpoints, output-prefix ceiling
clipping, affine polytope instantiation, shared cone catalogue,
generating-function specialization and all acquisition/work bounds are
ordinary arguments in the companion note. No theorem here assumes a GF
identity or asserts a complete mixed-word compiler or runtime bound.

The standalone target and the registered 152-module umbrella passed
using the pinned cached dependencies. All fourteen axiom reports
contain only standard Lean axioms. No numerical observation or fresh
dependency build was executed.
