# Indexed cubic normalization

[ManyAnchorCubic.lean](../formalization/Wimmelbilder/ManyAnchorCubic.lean)
checks the indexed divisibility step in the
[three-seed cubic interface](three-seed-cubic-interface.md).
It has one export, `many_anchor_cubic_normalization`, over the
integers and an arbitrary finite index type.

Write

$$
 H(X,Y)=h_0X^3+h_1X^2Y+h_2XY^2+h_3Y^3.
$$

The premises are the actual common values and acquired integer
certificates

$$
 q\ne0,\qquad h_0=q^2,\qquad H(u_i,qd_i)=q^2,
$$

$$
 u_i r_i+q^2s_i=1,\qquad \sum_i a_i d_i+qc=1.
$$

The theorem derives a single integer $B$ satisfying

$$
 h_1=qB,\qquad
 u_i^3+B u_i^2d_i+h_2u_id_i^2+(qh_3)d_i^3=1
 \quad\text{for every }i.
$$

For each index the proof applies the existing
`common_value_linear_divisibility` theorem to the literal
cubic value. It obtains $(qd_i)h_1=q^2w_i$ and cancels the
nonzero integer $q$ to derive $d_i h_1=qw_i$.
Multiplying the finite Bezout identity by $h_1$ then constructs

$$
                     B=\sum_i a_iw_i+ch_1.
$$

Finally `three_anchor_normalized_value` derives every displayed
value-one equation. Neither the per-index divisibility nor the
normalized values are supplied as premises.

This is the additional finite arithmetic needed when the
determinant gcd is combined across three or more anchors. The
coefficient index function may have values beyond degree three;
only its first four values occur. The theorem does not require
positivity or oddness of $q$.

Point acquisition, primitivity, inverse and Bezout acquisition,
interpolation, the odd-part determinant choice, irreducibility,
number-field norms, common modular specialization, logarithmic
separation, the exact relation algorithm, private-root laws and all
bit costs remain ordinary arguments. No acquisition rate or complete
factoring bound is attributed to this export.

## Validation

The source SHA-256 is:

```text
a44962502081479b88e8b4abbf724217cbaeedfa67e2e8595337063ef6eaf15c
```

The first pinned cached check, **39406**, exited **0**. It checked
only the new target and the unchanged **314-module umbrella**.
The runner asserted the registered count before selecting the target
and retained the checker's toolchain and dependency-revision checks.
It used Lean 4.35.0, the pinned local package artifacts and the
existing derivative overlay. No registry edit, dependency build,
download or numerical observation was performed.

The source imports only the already cached `ThreeAnchorCubic`.
The warning-free log has one axiom report:

```text
many_anchor_cubic_normalization :
  [propext, Classical.choice, Quot.sound]
```

Saved successful log:

```text
/private/tmp/wimmelbilder-many-anchor-cubic-check.log
SHA-256 78e316f2bad2dbac5f74766d4e948fa07f9cc7124f900856cecd1d716d71a476
```

No source repair or repeated target check was needed. Registration
is separate from this validation.

After registration as module 315, umbrella-only check **53929**
exited **0**, importing the existing checked artifacts. It
did not recheck the new target or build dependencies. Its log is
`/private/tmp/wimmelbilder-many-anchor-umbrella-check.log`,
with SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
