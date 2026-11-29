# Scope of the padded coefficient-fiber formalization

The checked module
[PaddedCoefficientFiber.lean](../formalization/Wimmelbilder/PaddedCoefficientFiber.lean)
proves four finite integer statements used by the
[one-point conditioned field sampler](planted-smooth-value-field-source.md).
It acquires the actual residue-window bijection and coefficient paths;
it does not assume an equal-fiber or reconstruction conclusion.

## 1. The four exported claims

The literal padded value is

$$
 p(L,b,r,i)=L+((r-L)\bmod b)+bi.
$$

1. `paddedCoefficientEquiv`: for integers $L,U,r,b$ with $b>0$
   and a natural number $K$ satisfying $U-L+1\le bK$, the
   accepted indices $i\in\{0,\ldots,K-1\}$ with $p(L,b,r,i)\le U$
   are in an explicit bijection with the integers $c$ satisfying
   $L\le c\le U$ and $(c-L)\bmod b=(r-L)\bmod b$.
   The inverse is $\lfloor(c-L)/b\rfloor$. The proof derives the
   lower endpoint, residue, index range and both inverse identities.
   Empty intervals and $K=0$ are covered by the literal hypotheses.
2. `homogeneous_coefficient_tail_certificate`: define the actual
   integer suffixes

   $$
   T_j=\sum_{i=0}^{m-j}c_{j+i}a^{m-j-i}b^i.
   $$

   The theorem derives $T_0=\sum_{j=0}^m c_ja^{m-j}b^j$,
   $T_m=c_m$, and $bT_{j+1}+c_ja^{m-j}=T_j$ for every $j<m$.
   No divisibility, state existence or evaluation identity is supplied.
3. `homogeneous_coefficient_reconstruction`: actual integer steps
   $bz_{j+1}+c_ja^{m-j}=z_j$ for $j<m$, together with the forced
   last coefficient $c_m=z_m$, imply
   $\sum_{j=0}^m c_ja^{m-j}b^j=z_0$. A private finite telescoping
   proof retains every place value. These two homogeneous identities
   hold for arbitrary integer $a,b$, including $b=0$ and $m=0$.
4. `padded_coefficient_path_unique`: when $b\ne0$, two integer
   state sequences with the same initial state and coefficients,
   each obeying the actual digit steps, agree through stage $m$.
   If each coefficient is also produced by the literal padded formula,
   with a shared residue selector allowed to depend on both the stage
   and its current state, then every draw index agrees as well.
   Bounds on these indices are unnecessary for this stronger
   injectivity statement; the first export supplies them for accepted
   paths in a finite window.

Together, the first and second claims construct the relevant accepted
index paths from coefficient tuples. The third and fourth derive their
evaluation and uniqueness. This is the finite arithmetic behind the
ordinary proof that all accepted original coefficient tuples have the
same proposal mass. The mass calculation itself remains ordinary.

## 2. Ordinary scope that is not formalized

The module does not formalize the randomized sampler, its constant
acceptance probability, geometric tail estimates, polynomial expected
work, or the smooth-shell generator. It does not acquire the source
forms, the primitive point, the modular inverses of powers of $a$, or
the finite size guards. It also does not formalize the original field
law, its conditional law, derivative rejection, private-root fibers,
the one-field second-moment transfer, or any shared-field success rate.
Those statements belong to the linked ordinary proof and its explicit
source hypotheses. No complete factoring improvement follows from
these four arithmetic claims alone.

## 3. Saved validation

The final source SHA-256 is

```text
2389a080fdcb5024261bf462d6de17c6d7315a78e6a0a0bd6694d47d098f1253
```

The module uses only already compiled dependencies, with pinned
Lean 4.35.0 and the repository's pinned mathlib packages. The first
targeted check, session `64815`, failed at one final reconstruction
simplification: multiplication by one remained after commuting the
last factors. Its log is
`/private/tmp/wimmelbilder-padded-coefficient-fiber-check.log`, SHA-256

```text
f7c1e0537b0be39a2ff58fd95606bdfc9855383197fccd7ee761875c3900c516
```

Adding `one_mul` to that simplification changed no statement.
The revised targeted check, session `60325`, exited zero. It checked
this module and the unchanged umbrella containing 304 registered
modules, with no dependency build or numerical observation. The final
log is `/private/tmp/wimmelbilder-padded-coefficient-fiber-final-check.log`,
SHA-256

```text
c05c1ba784cc63ed93471b4d3e628ef3e0a7ccc6f464a7f4ce6b22ed4e9f540f
```

The final log contains exactly these four clean `#print axioms`
reports. Each lists only `[propext, Classical.choice, Quot.sound]`:

```text
SemiprimeDiscussion.paddedCoefficientEquiv
SemiprimeDiscussion.homogeneous_coefficient_tail_certificate
SemiprimeDiscussion.homogeneous_coefficient_reconstruction
SemiprimeDiscussion.padded_coefficient_path_unique
```

The new module was not added to a registry by its author. Registration
and any later umbrella-only check are separate integration steps.

Integration then registered it as the 305th theorem-bearing module.
Umbrella-only session `71172` exited zero, with no target rerun.
Its log is
`/private/tmp/wimmelbilder-padded-coefficient-fiber-umbrella-check.log`.
