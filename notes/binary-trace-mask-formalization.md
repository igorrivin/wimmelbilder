# Finite Walsh marginal obstruction

[BinaryTraceMask.lean](../formalization/Wimmelbilder/BinaryTraceMask.lean)
checks the actual marginal-mask argument used by the
[public trace reader](order-fiber-fourier-readout.md#3-a-deterministic-polynomial-size-search-for-one-nonzero-mask).
For every natural $h$, let $G_h=(\mathbb Z/2\mathbb Z)^h$.
The source defines the literal integer-valued additive character
$\chi(0)=1$, $\chi(1)=-1$, and the Walsh coefficients

$$
                  W_n(e)=\sum_{u\in G_h}n(u)\chi(e\cdot u)
                  \qquad(n:G_h\to\mathbb Z).
$$

Four exported statements are checked:

1. `binary_trace_mask_orthogonality` derives
   $\sum_e\chi(e\cdot u)=2^h$ when $u=0$ and zero otherwise.
   The proof uses the existing finite-translation character theorem.
   For nonzero $u$, the existing coordinate-unit construction supplies
   an actual $e$ with $e\cdot u=1$, so nontriviality is derived.
2. `binary_trace_mask_inversion_zero` exchanges the two actual finite
   sums and obtains $\sum_e W_n(e)=2^h n(0)$.
3. `binary_trace_mask_total_dvd` assumes only that every coefficient
   with $e\ne0$ vanishes. The literal zero coefficient is $\sum_u n(u)$,
   so the inversion identity gives $(2^h:\mathbb Z)\mid\sum_u n(u)$,
   with witness $n(0)$.
4. `binary_trace_mask_exists` contraposes that divisibility statement:
   if $(2^h:\mathbb Z)$ does not divide the actual total, some nonzero
   mask has a nonzero Walsh coefficient.

The counts are arbitrary integers; nonnegativity is not required by
these statements. The case $h=0$ is included: the cube has one point,
the orthogonality and inversion identities still hold, and the final
nondivisibility premise is impossible. The source assumes neither a
successful mask, a Fourier-support rank nor the desired inversion
formula.

The finite sign-character law is proved directly on the two-element
group. All variable-size sums remain symbolic. No `native_decide`,
numerical observation or dependency build is used.

## Ordinary application and limits

For the acquired support, take $n(u)$ to be its actual marginal
occupancy on $h=v_2(a)+1$ selected coordinates. These occupancies
sum to $a$, and $2^h\nmid a$. The checked theorem therefore gives
the nonzero trace-count mask in the ordinary reader. The bound
$h\le k$ under $a<2^k$, the menu size $2^h-1\le2a-1$, and the
algorithm's enumeration and bit cost remain ordinary mathematics.

The module does not construct the integral order or quotient basis,
identify algebra traces with integer Walsh coefficients, perform
the scalar gcd scan, acquire public modular roots, or check the
Gram-matrix full-span argument. Its theorem is not a Fourier sampling
or probability statement. The private-root law, factor probability,
global-root acquisition and complete expected work also remain
ordinary and explicitly conditioned in the linked note.

## Validation

The source uses only the existing cached `BilinearCharacterSum` and
`AffineCaseSplit` modules. Parent and both peer reviews independently
passed its literal mathematical proof before the final check.

The initial cached session `9669` stopped at an elaboration error:
rewriting the trivial-character equivalence inside a conditional
produced a dependent `Decidable` motive mismatch. Replacing that
single `rw` by `simp only` fixed the elaboration without changing
any statement or mathematical argument. The unsuccessful log is
retained; its temporary `sorryAx` reports are not accepted proof
evidence.

Final cached session `26157` exited zero for the changed target and
the unchanged registered 299-module umbrella. All four axiom reports
contain exactly `propext`, `Classical.choice` and `Quot.sound`.
The final log contains no warning, admission or custom axiom.
The check used pinned Lean 4.35.0, the existing pinned package cache
and the existing derivative overlay. No dependency was downloaded
or rebuilt, and no numerical observation was executed.

Source SHA-256:

`d7afea67dad097be17b1f15b8cca4a593332dcec73b9de8506fe47df367f2cf5`.

Saved final log:
`/private/tmp/wimmelbilder-binary-trace-mask-final-check.log`.

Final log SHA-256:

`e49ed78a42e70a280793abd8fdeadd5c2baf55e97102545ece1eef57d6ea6154`.

The initial log is
`/private/tmp/wimmelbilder-binary-trace-mask-check.log`, SHA-256
`9c4fc2aedf1422808437a6412de8fb8d63fe581fe837f0012c1425c776dfb143`.
No shared registry or umbrella source was edited by this task.
