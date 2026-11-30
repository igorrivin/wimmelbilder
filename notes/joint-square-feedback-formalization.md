# A shared square update

[JointSquareFeedback.lean](../formalization/Wimmelbilder/JointSquareFeedback.lean)
proves two finite algebraic statements over an arbitrary commutative
ring. Write $s_1=a+b+c$, $s_2=ab+ac+bc$, $s_3=abc$ and

$$
 C=4s_1s_3-s_2^2,\qquad
 P_a=a^2(b-c)^2+2abc(b+c)-3b^2c^2,
$$

$$
 V=8s_3(s_2^3-4s_1s_2s_3+8s_3^2).
$$

Define $P_b,P_c$ by exchanging the distinguished variable.
Given an acquired inverse $Cz=1$, the export
`joint_square_feedback_translation` derives

$$
 a(P_az)^2=a+Vz^2,\qquad
 b(P_bz)^2=b+Vz^2,\qquad
 c(P_cz)^2=c+Vz^2.
$$

The proof normalizes the literal polynomial identity
$aP_a^2=aC^2+V$ and its permutations, then substitutes the
denominator inverse. The desired translations are not premises.
The second export, `joint_square_feedback_differences`,
deduces preservation of $b-a$ and $c-a$.

Unit correction factors are required separately to transport full
square-root fibers. The module does not prove an elliptic group
law, a sampling distribution, a degree or probability bound, or
a factoring complexity result. Those distinctions matter when
these identities are used in the
[joint-feedback analysis](joint-feedback-degree-bound.md).

## Validation

The new target and unchanged 315-module umbrella passed cached
check **30559**, exit **0**, using Lean 4.35.0 and the existing
pinned dependencies. Both exports report only
`[propext, Quot.sound]`. The log is
`/private/tmp/wimmelbilder-joint-square-feedback-check.log`.

After registration as module 316, umbrella-only check **42587**
exited **0**. Its log is
`/private/tmp/wimmelbilder-joint-feedback-umbrella-check.log`.
No dependency build, download, numerical observation or repeated
target check was performed. The source imports the already
checked `ConicCubicSource` module.
