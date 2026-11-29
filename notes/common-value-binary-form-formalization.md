# Finite common-value binary-form quotient

The checked source is
[CommonValueBinaryForm.lean](../formalization/Wimmelbilder/CommonValueBinaryForm.lean).
It supplies the integer-polynomial core of the
[common-value unit construction](common-value-global-unit-source.md).
It does not formalize the source distribution, number-field rank bounds
or runtime theorem.

Write

$$
 H(x,y)=\sum_{j=0}^{d}h_jx^{d-j}y^j,
 \qquad T(Z)=H(1-uZ,-DZ).
$$

The source defines these literal finite sums. Its three exports are:

1. `common_value_linear_divisibility`: for integer data with $d\ge2$,
   $h_0=av$, $H(u,D)=bv$, $v\mid D^2$, and an actual inverse certificate
   $u u_i+v u_b=1$, derive $v\mid D h_1$. The proof separates the first
   two homogeneous terms, then acquires the inverse of $u^{d-1}$ modulo
   $v$ from that certificate. The desired coefficient divisibility is
   not an input. This first statement also allows $v=0$ under its
   literal premises.
2. `common_value_binary_quotient`: with the same data and $v\ne0$, acquire
   $Q\in\mathbb Z[Z]$ satisfying $T=C(v)Q$, together with
   $\deg Q\le d$, $Q_0=a$, and $Q_d=(-1)^d b$. The integer quotient
   is constructed using the first theorem and a witness to $v\mid D^2$.
   The source uses `natDegree` for the upper bound. It allows $a$ or $b$
   to vanish; ordinary $b\ne0$ makes its degree exactly $d$.
3. `common_value_unit_polynomial`: for $a=b=1$, acquire the same $Q$ and
   an integer polynomial $I$ with $Q_0=1$, $(-1)^dQ$ monic and
   $Q-1=ZI$. For any commutative ring, any integer ring homomorphism
   $\varphi$, and any actual root $x$ of $Q$ after applying $\varphi$,
   derive $x(-I^\varphi(x))=1$ and `IsUnit x`. The quotient by $Z$ uses
   the already checked translated-polynomial theorem.

Acquiring the unimodular coordinates from primitive points, deriving
the inverse certificate from their gcd, identifying the geometric ratio
as a root, and interpreting the signed monic polynomial as a global
algebraic-unit certificate remain ordinary mathematics in the linked
note. The general localization at primes dividing $ab$, field
primitivity and norms, modular source maps, saved-root laws, group ranks,
and all acquisition and sampling costs are also outside this finite
core. The executed sources have odd $d\ge3$, so the formal $d\ge2$
restriction covers them.

## Validation

Final source SHA-256:

```text
39b63544e30ab7a226ffc81b33d5dc66321b888ecd357aa95bf75a2a88729dc2
```

The pinned cached checker session **98037** exited **0**, checking only
this changed target and the unchanged **308-module umbrella**. It used
Lean 4.35.0 and the existing pinned package/derivative-overlay artifacts.
No dependency was built and no numerical observation was executed.
All three printed axiom reports are exactly
`[propext, Classical.choice, Quot.sound]`; the successful log has no
warnings or `sorryAx`.

Saved successful log:

```text
/private/tmp/wimmelbilder-common-value-binary-form-complete-check.log
SHA-256 5df031795e759f201eb216e73cf72a527d3b74a9f22de2989a7bb1b3a69a6d5e
```

Earlier target checks **45331**, **36070**, **4241** and **75043** failed
on an unavailable degree-helper name, an implicit coefficient argument,
and polynomial constant/sign simplifications. Their logs are retained
under the same `/private/tmp/wimmelbilder-common-value-binary-form-`
prefix (`check`, `final-check`, `clean-check`, `final2-check`). Repairs
changed only proof plumbing; no theorem statement or import was changed.
The failed checks did not reach the umbrella. Registry integration is
separate from this target validation.

Integration registered this as the 309th theorem-bearing module.
Umbrella-only session **42106** exited **0**, without rerunning the
unchanged target. Its saved log is

```text
/private/tmp/wimmelbilder-common-value-binary-form-umbrella-check.log
SHA-256 cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef
```
