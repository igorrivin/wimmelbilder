# Checked finite character-moment transport

Source: [QuadraticLogMoment.lean](../formalization/Wimmelbilder/QuadraticLogMoment.lean).
Ordinary application: [quadratic logarithmic scale decoding](quadratic-log-moment-scale-decoding.md).

The source defines the first and square moments of an actual additive character $\chi:\mathrm{Additive}(G)\to R$, for a group $G$ and commutative ring $R$. Six statements are checked:

1. The character sends actual multiplication to addition, by its homomorphism law.
2. A finite sum of translated squares is expanded using the actual finite-set cardinality and first moment.
3. The first moment of the finite image under multiplication by $c$ equals $|A|\chi(c)+L_1(A)$; injectivity follows from group cancellation.
4. The square moment of that same actual image equals $|A|\chi(c)^2+2\chi(c)L_1(A)+L_2(A)$.
5. Combining these gives $\chi(c)(L_1(A)+L_1(cA))=L_2(cA)-L_2(A)$.
6. An actual equality of finite masks $cA=B$ yields the first-moment equation and that linear square-moment equation for $A,B$.

No equality of moment data is assumed to imply mask equality. The construction uses finite images and sums, rather than supplying the desired transport identities as hypotheses. The group need not be commutative; its additive character is an actual homomorphism into the additive group of the commutative ring.

The normalized dyadic logarithm character, its polynomial acquisition from fixed-overlay polytopes, degree-uniform weighted counting, valuation extraction, candidate cardinalities and enumeration, the scalable four-candidate example, and every complexity or original-prefix gain claim remain ordinary. In particular the checked finite sets are mathematical definitions, not an instruction to enumerate an exponentially large unit group.

Validation: the pinned Lean 4.35.0 target check and the existing registered umbrella both exited 0 in session 36536. The six reports use only subsets of `propext`, `Classical.choice`, and `Quot.sound`; there were no warnings, fresh dependency builds, or numerical observations. The check transcript was retained locally at `/private/tmp/quadratic-log-moment-check.txt`. Root owns registration of this new module.

Registration is complete. The updated 199-module umbrella passed session
71234, exit zero, against existing checked targets. That integration
check re-elaborated only the umbrella.
