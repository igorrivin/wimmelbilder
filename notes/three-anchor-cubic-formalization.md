# Finite arithmetic for three cubic anchors

[ThreeAnchorCubic.lean](../formalization/Wimmelbilder/ThreeAnchorCubic.lean)
checks six identities used in the three-anchor construction.

1. `three_anchor_linear_divisibility` starts with the actual
   homogeneous values
   $H(1,0)=H(u_1,qd_1)=H(u_2,qd_2)=q^2$, with $q\ne0$.
   Acquired inverses of the $u_i$ modulo $q^2$ and a certificate
   $d_1a+d_2b+qc=1$ imply $q\mid h_1$, where $h_1$ is the
   $X^2Y$ coefficient. The proof applies the existing common-value
   divisibility theorem twice, cancels $q$ over the integers, and
   combines the resulting divisibilities with the certificate.
   The coefficient divisibility is a conclusion, not a premise.
2. `three_anchor_normalized_value` uses the acquired
   coefficient $h_1=qB$. From the literal cubic value $q^2$ it
   derives

   $$
        u^3+Bu^2d+Cud^2+(qE)d^3=1.
   $$

   Cancellation again occurs over the integers, with $q\ne0$.
3. `three_anchor_local_congruence` derives
   $d\mid u^3-1$ from an actual normalized value one and gives
   its explicit integer quotient.
4. `three_anchor_monic_source_identity` derives
   $J(qx,y)=qH(x,y)$ as a literal identity over any commutative
   ring, for the displayed original and monic normalized cubics.
5. `three_anchor_monic_specialization` starts with
   $qH(x,y)=0$ and an acquired inverse $yy_i=1$. It derives
   $J(qxy_i,1)=0$. The scalar $q$ may be zero or a zero divisor
   in the residue ring; it is never cancelled there.
6. `three_linear_cubic_discriminant` expands the
   discriminant of
   $\prod_{i=0}^2(b_iX-a_iY)$ and proves

   $$
      \mathrm{Disc}\!\left(\prod_{i=0}^2(b_iX-a_iY)\right)
         =(D_{01}D_{02}D_{12})^2.
   $$

   This ring identity needs no distinctness hypothesis. Positivity
   for the acquired distinct points is an ordinary consequence.

Unimodular coordinate acquisition, maximal-target selection,
normal-form computation, the complete cubic progression, Sturm
counts, the signature algorithm, prime-point acquisition, conditional
private-root laws and all complexity bounds remain ordinary proofs.
The first theorem uses the explicit Bezout certificates; it does not
assume that the coefficient system is solvable for arbitrary points.

## Validation

Source SHA-256:

```text
0cf563fb01dce7913215c2736c7c5b33ca3e89f23ba98b423e819632b4514fbf
```

The final pinned cached check, session **20838**, exited **0** after
checking this changed target and the **312-module umbrella**.
Lean 4.35.0 and the existing pinned dependency artifacts were used.
There were no warnings, dependency builds or numerical observations.
The six reports were:

```text
three_anchor_linear_divisibility : [propext, Classical.choice, Quot.sound]
three_anchor_normalized_value : [propext, Classical.choice, Quot.sound]
three_anchor_local_congruence : [propext, Classical.choice, Quot.sound]
three_anchor_monic_source_identity : [propext]
three_anchor_monic_specialization : [propext, Classical.choice, Quot.sound]
three_linear_cubic_discriminant : [propext, Quot.sound]
```

Saved log:

```text
/private/tmp/wimmelbilder-three-anchor-cubic-final-check.log
SHA-256 6d7e83be732fa3af4abcb5036a94beb82441eec0afd76db2e2dab1cb742ebd70
```

The initial four-export version passed session **32883** with the
unchanged 311-module umbrella. Registration as module **312** then
passed umbrella-only session **13616**. The two monic-map statements
were substantive additions: their first version passed session
**98007**, and the final check weakened the root premise to
$qH=0$ exactly as required by the enlarged source progression.
No unchanged target was rerun merely for integration.

The retained initial log is
`/private/tmp/wimmelbilder-three-anchor-cubic-check.log`,
SHA-256
`c938d3ff98ab2ffe3b22792df49ff99999880f0f336877475790e1b2864410c5`.
The integration-only log is
`/private/tmp/wimmelbilder-three-anchor-cubic-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
