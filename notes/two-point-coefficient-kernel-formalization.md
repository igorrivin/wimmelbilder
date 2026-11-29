# Scope of the two-point coefficient-kernel formalization

The checked module
[TwoPointCoefficientKernel.lean](../formalization/Wimmelbilder/TwoPointCoefficientKernel.lean)
proves four finite arithmetic statements used in the
[two-value conditioned field sampler](planted-two-smooth-values.md).
It reuses the literal padded encoding from
[PaddedCoefficientFiber](padded-coefficient-fiber-formalization.md).
The evaluation lattice, its cyclic quotient, and the randomized
source construction remain ordinary proofs.

## 1. Actual polynomial and integer interfaces

For coefficient polynomials, use the variable $Z=Y/X$ and define

$$
 K(Z)=(b_1-a_1Z)(b_2-a_2Z),\qquad
 B=b_1b_2,\quad S=b_1a_2+a_1b_2,\quad T=a_1a_2.
$$

Thus $K=B-SZ+TZ^2$. This encoding keeps the coefficient order of
the homogeneous form $\sum_j c_jX^{n-j}Y^j$.
The module also defines its literal finite homogeneous value

$$
 \mathcal E_n(p;a,b)
       =\sum_{j=0}^{n}p_j a^{n-j}b^j.
$$

The four exports are:

1. `two_point_kernel_coefficients`, over any commutative ring,
   expands the actual product $Kp$. Its coefficients at zero and one
   are $Bp_0$ and $Bp_1-Sp_0$; its coefficient at $j+2$ is
   $Bp_{j+2}-Sp_{j+1}+Tp_j$. The literal product is expanded in
   the proof; this convolution is not an input hypothesis.
2. `two_point_kernel_preserves_values`, over a field, assumes
   $a_1,a_2\ne0$, $\deg r\le m+2$ and $\deg p\le m$,
   expressed using `natDegree`. It derives the degree bound
   for $r+Kp$ and both equalities
   $\mathcal E_{m+2}(r+Kp;a_i,b_i)=\mathcal E_{m+2}(r;a_i,b_i)$.
   A private proof first derives
   $\mathcal E_n(p;a,b)=a^np(b/a)$ from the actual coefficient
   sum and its degree bound. Thus neither normalization nor either
   desired evaluation equality is supplied as a premise.
3. `two_point_kernel_terminal_coefficients`, over any commutative
   ring, derives the last two coefficients from $\deg p\le m$:

   $$
   (r+Kp)_{m+1}=r_{m+1}-Sp_m+Tp_{m-1},\qquad
   (r+Kp)_{m+2}=r_{m+2}+Tp_m.
   $$

   The first formula uses zero in place of $p_{-1}$ when $m=0$.
   This covers the constant-quotient boundary without an omitted case.
4. `two_point_coefficient_path_unique`, over the integers, assumes
   $B\ne0$ and two paths with the same first two states and the
   actual equations

   $$
   c_j=r_j+B u_{j+2}-S u_{j+1}+T u_j\qquad(0\le j<n).
   $$

   It proves agreement of every state through $n+1$. If both paths
   also use the literal padded coefficient formula, with residue
   $r_j-Su_{j+1}+Tu_j$, it proves equality of every draw index.
   Nonzero-$B$ cancellation and induction derive this uniqueness.
   The index range is supplied separately by the already checked
   padded-window equivalence; no probability claim is part of this
   injectivity statement.

The homogeneous preservation theorem is a field theorem. For the
ordinary source, apply it to the integer coefficient polynomials
embedded in $\mathbb Q$; its positive coordinates give the required
nonzero $a_i$. The coefficient identities themselves hold integrally,
and the path theorem is directly over $\mathbb Z$.

## 2. Boundaries of the formal scope

No theorem here says that every integer pair of values has a realizing
form, or that every vanishing form is integrally divisible by the two
primitive linear factors. The complete evaluation image, Gauss-lemma
argument, cyclic multiplier period, and integer-normal-form acquisition
are ordinary parts of the linked source proof. The module also does
not formalize the two-by-two separation estimates, the constant
acceptance probability, equal proposal masses, conditional field law,
smooth-value acquisition, derivative gate, private-root fibers, or
polynomial expected bit cost. In particular it establishes no rate
for acquiring the supplied point pair, no shared-field success law,
and no improved complete factoring bound.

## 3. Saved validation

The final source SHA-256 is

```text
13bdf695050f22a1cf3cd85b1e335e42033fdf964187120b7c375ae551a24e87
```

Only existing compiled dependencies were used, with pinned Lean 4.35.0,
the repository's pinned packages, and the existing polynomial overlay.
The first targeted check, session `66416`, failed on elaboration details:
coefficient simplification order, field denominator cancellation,
constant-case subtraction normalization, and rewriting equal previous
states before linear cancellation. The statements were unchanged.
Its log is `/private/tmp/wimmelbilder-two-point-coefficient-kernel-check.log`,
SHA-256

```text
11602274d8b6e963ff5559da238429cdf9d71dd33f4a3165e52ff187ffd0bc19
```

The revised check, session `66294`, exited zero and checked all four
claims plus the unchanged umbrella, but reported one unused simp
argument. Its log is
`/private/tmp/wimmelbilder-two-point-coefficient-kernel-revised-check.log`,
SHA-256

```text
0867ec9e6dec369c2930ddcb74a0eda5aab1226165f748653697e6edb85a01c4
```

Removing only that argument produced the final source. Session `63630`
then exited zero with no warnings, checking the changed module and the
unchanged umbrella containing 305 registered modules. No dependency
build or numerical observation was performed. The final log is
`/private/tmp/wimmelbilder-two-point-coefficient-kernel-final-check.log`,
SHA-256

```text
ff3ff7eafcc48ff8264b259ada6b14b5c64e7e7e96c7ca18b5ddfadffabfc7b9
```

The final log contains exactly these four clean `#print axioms`
reports, each listing only `[propext, Classical.choice, Quot.sound]`:

```text
SemiprimeDiscussion.two_point_kernel_coefficients
SemiprimeDiscussion.two_point_kernel_preserves_values
SemiprimeDiscussion.two_point_kernel_terminal_coefficients
SemiprimeDiscussion.two_point_coefficient_path_unique
```

The author did not edit the registry. Registration and any later
umbrella-only validation are separate integration steps.

Integration registered this as the 306th theorem-bearing module.
Umbrella-only session `96866` then exited zero, without rerunning
the target. Its log is
`/private/tmp/wimmelbilder-two-point-coefficient-kernel-umbrella-check.log`.
