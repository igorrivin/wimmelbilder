# Checked importance law for a unit nonnegative tensor contraction

[`UniqueTensorImportance.lean`](../formalization/Wimmelbilder/UniqueTensorImportance.lean)
defines an actual finite contraction of natural-valued local tables. For
finite assignment labels $i\in I$ and local-factor labels $j\in J$, put

$$
w_i=\prod_{j\in J}f_j(i),\qquad Z=\sum_{i\in I}w_i,
\qquad f_j(i)\in\mathbb N.
$$

The local entries may be integer multiplicities, not just Boolean tests.
The assignment labels retain their multiplicity: the source does not
deduplicate assignments that happen to have the same product or coordinate.

Seven statements establish the following finite facts.

1. `tensor_product_contraction_zero`: $Z=0$ if and only if every actual
   assignment product $w_i$ is zero.
2. `tensor_product_contraction_one`: $Z=1$ forces exactly one assignment
   $z$ with nonzero product. The proof derives $w_z=1$ and $w_i=0$ for
   every other label, using the actual natural-number sum.
3. `tensor_product_local_units`: if $w_z=1$, then every local entry
   $f_j(z)$ equals one. Thus local multiplicities cannot conceal several
   valid configurations behind a unit contraction.
4. `tensor_unique_proposal_mean` defines the actual importance sample

   $$
   Y_i=\frac{w_i}{q_i}
   $$

   and proves $\sum_iq_iY_i=1$ under $Z=1$, $w_z=1$ and $q_z\ne0$.
5. `tensor_unique_proposal_second_moment` derives

   $$
   \sum_iq_iY_i^2=\frac1{q_z}.
   $$

6. `tensor_unique_proposal_variance` additionally uses
   $\sum_iq_i=1$ to derive the centered identity

   $$
   \sum_iq_i(Y_i-1)^2=\frac1{q_z}-1.
   $$

7. `tensor_unique_proposal_hit_mass` proves that the total proposal
   weight of assignments with nonzero actual product is exactly $q_z$.

The last four are field identities. Their probability interpretation
requires a real or ordered-field proposal with $q_i\ge0$ and
$\sum_iq_i=1$, and positive witness mass $q_z>0$. Zero proposal mass
away from the witness is allowed: those terms have zero numerator and
Lean's totalized division gives zero. No importance denominator at the
nonzero assignment is allowed to vanish. The source supplies no sampler
or method for finding $z$ or acquiring the $q_i$.

## Application and exact boundary

For the [reviewed external divisor-prefix constructor](integer-factoring-half-rate-review.md),
consider a binary-prefix block wholly contained in
$[2,\lfloor\sqrt N\rfloor]$, with $N=pq$ distinct odd primes. Its
original multiplication network, before the signed Appendix pieces,
has nonnegative integer entries and count zero or one. The known
divisor-one correction is identically zero on such a block. Positivity
is therefore a property of this actual unsigned network; it is not
inferred by subtracting the divisor-one contribution from an arbitrary
signed expansion. This arithmetic specialization remains ordinary:
the external network development is not imported by the new module.

At the original full-state level a successful assignment can be checked
as an arithmetic factor witness. For a coarsened top-edge assignment,
the unit local entries show uniqueness of any local state counted there,
but acquiring or reconstructing those states still requires paid work.
The module does not treat a table lookup or internal-state unranking as
free.

For this nonnegative assignment-sampling class, a polynomial second
moment is exactly an inverse-polynomial proposal mass on the unique
witness. A small final contraction alone does not provide that mass.
No lower bound on other factoring algorithms follows. Signed piece
sampling, correlated controls, approximate conditional messages,
permanent or stable-transfer compilers, sampling cost, and expected
factoring time are outside the checked statements.

Validation: pinned cached target plus unchanged registered umbrella
session `28799` completed with exit 0 and no warnings. All seven axiom
reports contain exactly `propext`, `Classical.choice`, and `Quot.sound`.
No numerical observation or fresh dependency build was performed. The
local log is `/private/tmp/wimmelbilder-unique-tensor-importance-final-check.log`.

After registration, the updated umbrella importing all 237 proof modules
passed the pinned cached check in session `22737`, exit 0. Both final
source/scope pairs also passed independent mathematical review. No
numerical observation or fresh dependency build was involved.
