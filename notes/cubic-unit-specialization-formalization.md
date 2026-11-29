# Finite cubic specialization and discriminant identities

[CubicUnitSpecialization.lean](../formalization/Wimmelbilder/CubicUnitSpecialization.lean)
checks four algebraic steps in the
[flexible-scale unit source](flexible-scale-unit-source.md).
Its source forms and quotient polynomials have four literal coefficients;
the formalized statements are cubic statements, not arbitrary-degree
homogenization theorems.

1. `cubic_homogeneous_transform` works over any commutative ring.
   From the actual polynomial identity
   $F(P_1-ZP_2)=q_0+q_1Z+q_2Z^2+q_3Z^3$, it extracts all four
   coefficients and derives

   $$
   \sum_{j=0}^3q_j\xi_1(T)^j\xi_2(T)^{3-j}
        =(-D)^3F(T,1),
   \qquad \xi_i(T)=a_i-b_iT.
   $$

2. `cubic_integral_cleared_identity` starts with the integral
   certificate $F(P_1-ZP_2)=v\Phi(Z)$, $v\ne0$, and $v\mid D^2$.
   It acquires an integer $k$ satisfying $vk=(-D)^3$ and derives
   the cancelled polynomial identity

   $$
   \sum_{j=0}^3\phi_j\xi_1(T)^j\xi_2(T)^{3-j}=kF(T,1).
   $$

   Cancellation occurs over $\mathbb Z[T]$ before any residue map.
   The earlier common-value theorem acquires the supplied integral
   quotient certificate in the ordinary application.
3. `cubic_quotient_specialization` applies any ring homomorphism
   $\varphi:\mathbb Z\to R$ into a commutative ring. From an actual
   zero $F(m,1)=0$ and an acquired inverse $\xi_2(m)y_i=1$, it
   derives $\Phi(\xi_1(m)y_i)=0$. There is no invertibility premise
   on $v$, $D$, the leading coefficient, or a derivative. The field
   interpretation and the induced order or localized-ring maps remain
   ordinary consequences.
4. `cubic_discriminant_shift` expands the literal cubic discriminant
   expression after replacing the cubic and quadratic coefficients
   $A,B$ by $A+ta,B+tb$. It gives every coefficient in $t$; the
   cubic term is $-4b^3Dt^3$, where $D$ here denotes the constant
   coefficient of the cubic, not the point determinant.

The cubic forms need not be irreducible, monic or nonzero for the first
identity. The integral cancellation requires exactly its stated
$v\ne0$ and divisibility data. The specialization permits arbitrary
residue rings, including rings with zero divisors. No desired cleared
identity or quotient residue root is supplied as a premise.

Primitive-coordinate acquisition, integer quotient acquisition in the
original coordinates, field irreducibility, global-unit interpretations,
common-ring-map acquisition, the discriminant sign bound and resulting
signature, coefficient sampling, private-root laws, relation acquisition
and all bit costs remain ordinary mathematics. In particular the module
does not formalize a shared-field source or a factoring runtime bound.

## Validation

Final source SHA-256:

```text
af9e1b199c3c6a13f824bbb14d7c7611a3843521cd282c0f432a33aab84d5b8b
```

The first pinned cached check, session **8146**, exited **0** after
checking the new target and the unchanged **310-module umbrella**.
Lean was 4.35.0; the pinned package and derivative-overlay artifacts
were reused. No dependency build, numerical observation or source
repair was needed. The only import is the existing
`CommonValueBinaryForm` module. The warning-free log has exactly four
reports:

```text
cubic_homogeneous_transform : [propext, Classical.choice, Quot.sound]
cubic_integral_cleared_identity : [propext, Classical.choice, Quot.sound]
cubic_quotient_specialization : [propext, Classical.choice, Quot.sound]
cubic_discriminant_shift : [propext, Quot.sound]
```

Saved successful log:

```text
/private/tmp/wimmelbilder-cubic-unit-specialization-check.log
SHA-256 06259108009da330cb671ae71785fa55fc71dbfb53e5d2ef96fcb94a7792a173
```

Registry integration is separate from this target validation.

The module was then registered as number **311** in the reference
umbrella and cached checker. Umbrella-only session **93738** exited
**0**; the unchanged target was not rechecked. Its saved log is:

```text
/private/tmp/wimmelbilder-cubic-unit-specialization-umbrella-check.log
SHA-256 cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef
```
