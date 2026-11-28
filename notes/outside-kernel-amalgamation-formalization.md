# Checked support acquisition by pooling feature spaces

`OutsideKernelAmalgamation.lean` proves four statements for an actual
linear map $O:V\to Y$ and subspaces $W_1,W_2$ over any field.
For outside restriction, put $K(W)=W\cap\ker O$.

`pooled_kernel_mem_iff_matched_lifts` proves that every member of
$K(W_1+W_2)$ is precisely a difference $u-v$ with $u\in W_1$,
$v\in W_2$ and $Ou=Ov$. It retains actual preimages rather than
postulating that a sampled coordinate collision is a function identity.

`matched_lifts_old_kernel_iff` proves that this difference belongs to
$K(W_1)+K(W_2)$ exactly when the shared outside value lies in
$O(W_1\cap W_2)$. The proof constructs the common preimage from a
decomposition into old kernel vectors, and conversely constructs that
decomposition from the common preimage.

`sum_local_kernels_le_pooled` proves preservation of all individually
supported functions. `pooled_kernel_eq_sum_iff` then gives the exact
criterion

$$
 K(W_1+W_2)=K(W_1)+K(W_2)
 \quad\Longleftrightarrow\quad
 O(W_1)\cap O(W_2)=O(W_1\cap W_2).
$$

No finite-dimensional hypothesis is required for these four statements.
The induced quotient isomorphism and finite dimension balance are ordinary
linear-algebra consequences. Their construction, Gaussian acquisition,
feature coordinates, field-probe faithfulness, usefulness for a particular
prefix and the conditional expected cost/gain law are not formalized here.
An individual family's finite support container cannot be transferred to
a pooled family without proving containment for the whole pooled space.

The target and the previous 164-module umbrella passed in session `84634`,
with only standard Lean axioms and no warnings. An initial proposed
finrank import was absent from the pinned compiled cache; the final module
uses cached submodule algebra to check the dimension-free criterion.
One intervening elaboration attempt exposed a missing span import and
membership coercions. No dependency build or numerical call was performed.
Independent statement/proof review passed. The registered 165-module
umbrella then passed in session `57886`, reusing the checked target object.
