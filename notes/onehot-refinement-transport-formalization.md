# OneHotRefinementTransport: valued rows preserve candidate exclusions

Source: [OneHotRefinementTransport.lean](../formalization/Wimmelbilder/OneHotRefinementTransport.lean).
It uses the actual definitions of candidates and finite one-hot pairings
from [OneHotPrefixReadout](onehot-prefix-readout-formalization.md).

Let $\pi:J\to I$ send a new source-cell label to its old parent. Write the
old valued relations as $(\lambda_r,b_r)$ and new relations as $(\mu_s,c_s)$.
The supplied finite coefficient certificate is

$$
 \lambda_r(\pi(j))=\sum_s a_{rs}\mu_s(j),
 \qquad b_r=\sum_s a_{rs}c_s.
$$

The source derives, rather than assumes, the consequence

$$
 j\in J_{\rm new}\ \Longrightarrow\ \pi(j)\in J_{\rm old}.
$$

Indeed every new relation evaluates at a candidate label to its supplied
value, and the same finite linear combination gives every old signature.
The right-hand side transport is essential: projected rows with omitted
public-point corrections do not meet this premise in general.

Five checked statements cover:

- actual evaluation of a pulled-back query on a child one-hot vector;
- exact preimage equality for the pulled-back old relation family alone;
- candidate inclusion from the explicit finite coefficient certificate;
- inclusion of actual finite candidate **point supports**, given compatible
  old/new source-label maps on a common physical domain;
- monotonicity of their integer cardinalities, without claiming a strict gain.

The last two statements use the actual finite support
$\{x:\mathrm{label}(x)\in J\}$, so the quantity is integer candidate mass,
not the number of surviving source labels. The finite physical domain is
a mathematical object and is not an instruction to enumerate it.

## Application and remaining arithmetic obligations

For retained safe source refinement, the ordinary
[diagonal-prefix argument](diagonal-prefix-quotient.md) expresses each old
$D_i$ as the sum of its child obligations modulo certified range-zero rows.
When the full common partition is refined, old cell masks remain unions
of new cells. The old symmetry, root, marginal and point rows are therefore
available in the new complete menu; an old zero rectangle splits into
zero subrectangles. Every old aligned pair of cell unions is still an
aligned pair of new cell unions, so the complete alignment row span
retains it. These are coefficient identities on the same full odd domain;
the original-valued scalar corrections must also be retained.

Thus completed, correct acquisition of the new complete menu provides
the valued row-transport certificate above. The theorem then gives
$C_{\rm new}\subseteq C_{\rm old}$ without an additional external
exclusion premise. This is a preservation theorem, not an assertion that
the new set is strictly smaller or the new cut is readable.

The Lean module does not formalize the safe-rectangle decomposition,
whole-menu refinement embedding, certificate acquisition, point correction
algorithm, or runtime. Those establish its explicit coefficient and label
premises in the arithmetic application. A capped or incomplete new
acquisition need not supply those certificates; a caller must still retain
the old sound candidate filter in that case.

The target-only cached check and current registered umbrella passed in
session `23248` (exit 0), with five standard-axiom reports and no warnings.
No fresh dependency build or numerical observation was executed. The
parent subsequently registered both new modules; the integrated 175-module
umbrella passed in session `75375` (exit 0), using the separately checked
module objects. No frozen source or dependency was changed.
