# Checked acceptance of a supplied linear compression

[`CompressedKernelCertificate.lean`](../formalization/Wimmelbilder/CompressedKernelCertificate.lean)
checks the exact kernel certificate used in the
[randomized sparse elimination proposal](randomized-sparse-alignment-elimination.md).
It supplies no random answer: an accepted compression has the same
kernel as the original supplied map.

The statements use modules over a semiring and linear maps

$$
                  A:V\longrightarrow W,\qquad S:W\longrightarrow U.
$$

`compressed_kernel_contains_original` proves
$\ker A\subseteq\ker(S\circ A)$.
`compressed_kernel_certificate` takes a set of generators $Z$ whose
span covers $\ker(S\circ A)$ and checks $Az=0$ for every $z\in Z$.
It proves equality of the two kernels. The one-sided spanning premise
is sufficient: the checks put the entire span inside $\ker A$, and
composition supplies the reverse inclusion.

`compressed_kernel_columns_iff` specializes this to columns $Z_i$
whose span is exactly the compressed kernel. It proves

$$
        (\forall i,\ AZ_i=0)
        \quad\Longleftrightarrow\quad
        \ker(S\circ A)=\ker A.
$$

`compressed_kernel_failed_column` proves that any failing column is
an explicit vector killed by the compressed map but not by the original
map. Thus the test has exact acceptance and exact rejection witnesses
under its supplied spanning certificate.

The module does not construct $Z$, perform Gaussian elimination, verify
a Python basis, or prove a random-sketch success probability. It also
does not formalize finite-dimensional annihilator duality, which is the
ordinary step from equal right kernels to equal matrix row spaces.
In the application, the augmented constant column must be included in
$A$ to preserve affine equations and output values. That input encoding
is a separate premise of the proposed algorithm.

The ordinary $O(E^6)$ expected operation bound, sparse accumulation,
shared provenance, and preservation of good outer paths under capped
fresh sketches remain in the linked algorithm note. They are not
consequences of the finite kernel certificate alone.

The new module uses cached `Mathlib.LinearAlgebra.Span.Basic`. Its
targeted check and registered umbrella passed on the first attempt with
exit zero. All four printed axiom lists contain exactly `propext` and
`Quot.sound`; there are no custom axioms, `sorry`, or `native_decide`
declarations. No dependency build or numerical observation was performed.
This is the 124th registered proof module.
