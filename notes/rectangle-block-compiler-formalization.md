# Checked scope of the rectangle block compiler

[`RectangleBlockCompiler.lean`](../formalization/Wimmelbilder/RectangleBlockCompiler.lean)
checks six literal algebraic statements for the four-atom rectangle in
[the dense-block source](dense-block-exponent-source.md). Its polynomial
claims hold in an arbitrary commutative ring, including rings with zero
divisors. Its root-map claims hold in an arbitrary commutative group.
The new [growing block source](growing-block-square-source.md) uses a more
general ideal certificate and has a different source law; this finite
rectangle calculation does not impose its one product constraint on
that construction.

Write

$$
 a=(t+1)(z+1),\quad b=tz,\quad c=(t+1)z,\quad d=t(z+1),
 \qquad k_q(X)=X^2+qX-1,
$$

and define the actual products $H_S=k_a k_b$, $H_T=k_c k_d$ and the
explicit cubic

$$
 D(p,q)=X^3+(p+q)X^2+(pq-2)X-(p+q).
$$

The literal block interpolant is $U=1+D(a,b)H_T$. There is no polynomial
division operation hidden in these definitions.

## The six checked claims

1. `rectangle_coefficient_identities` derives $ab=cd$ and
   $a+b-c-d=1$ from the four displayed rectangle coefficients.

2. `rectangle_quadratic_difference` expands the actual products and
   derives $H_S-H_T=X(X^2-1)$.

3. `rectangle_block_quotients` supplies both exact quotient witnesses:

   $$
   U-1=H_TD(a,b),\qquad U-X^2=H_SD(c,d).
   $$

   The proof also derives $k_p k_q=1+XD(p,q)$ and
   $D(a,b)-D(c,d)=X^2-1$. Neither desired remainder is an input premise.

4. `rectangle_root_map_and_kernel` concerns the actual homomorphism

   $$
   \phi(u,v,r,w)=(vw,ur,vr,uw)=(o_a,o_b,o_c,o_d).
   $$

   It derives $o_a o_b=o_c o_d$, hence $o_d=o_a o_b/o_c$, and proves

   $$
   \phi(u,v,r,w)=1
   \quad\Longleftrightarrow\quad
   (u,v,r,w)=(r^{-1},r^{-1},r,r).
   $$

   Thus the full group kernel is explicitly parametrized. In a group
   of square signs, where each element is its own inverse, this becomes
   the simultaneous sign change; the general group theorem does not
   assume exponent two.

5. `rectangleSquareFiberEquiv` fixes latent squares
   $R=(R_u,R_v,R_r,R_w)$ and outputs $o$, assuming the actual necessary
   identities $o^2=\phi(R)$ and $o_a o_b=o_c o_d$. It constructs

   $$
   \{x:x^2=R,\ \phi(x)=o\}
       \simeq \{r:r^2=R_r\}.
   $$

   The forward map extracts the third coordinate. The inverse is the
   explicit reconstruction

   $$
   r\longmapsto(o_b/r,\ o_c/r,\ r,\ o_a r/o_c).
   $$

   Both inverse identities and all four prescribed-square equations
   are proved. No nonempty-fiber, uniformity or counting conclusion is
   supplied as a premise.

6. `rectangle_square_fiber_card` derives equality of the two `Nat.card`
   values from that equivalence. No finiteness premise is needed for
   the formal statement; `Nat.card` uses its usual conventions for
   infinite types. The interpretation as a finite number of modular
   preimages is an ordinary application.

The first three claims allow arbitrary signed or zero coefficients.
The last three use group division, so their coordinates are genuine
group elements; they do not divide arbitrary elements of a composite
residue ring. There are no new local instances.

## Ordinary scope

The file does not prove positivity or distinctness of the integer
coefficients, the conic sampling algorithm, its accepted-source law,
CRT root counts, independent private-root distributions, probabilities,
bit complexity, field admission, or a factoring bound. The ordinary
rectangle source uses the proved restricted equivalence to count its
finite latent fibers. Its three independent output directions, tensor
extensions, and comparison with the new growing source remain ordinary
arguments. The file does not establish a limitation for arbitrary block
certificates or arbitrary square sources.

## Validation record

The final source SHA-256 is
`8aa7f04832ade8e80fdcaa664745da159eab172531c025dfcc214fac7572eb3c`.
Cached-check session **31234** exited zero after checking this target
and the unchanged registered **272-module umbrella**. The check used
the pinned Lean 4.35.0 executable, existing package artifacts and the
existing derivative overlay, with local `MODULES` override containing
only `RectangleBlockCompiler`. No registry was edited.

The durable successful log is
`/private/tmp/wimmelbilder-rectangle-block-compiler-sealed-check.log`,
SHA-256
`1ae7209914d941dc2affebf802542854e89122d9f7675f1ec175038553b7d294`.
Its six reports are:

- `rectangle_coefficient_identities`: `propext`.
- `rectangle_quadratic_difference` and `rectangle_block_quotients`:
  `propext`, `Classical.choice`, `Quot.sound`.
- `rectangle_root_map_and_kernel` and `rectangleSquareFiberEquiv`:
  `propext`, `Quot.sound`.
- `rectangle_square_fiber_card`: `propext`, `Classical.choice`,
  `Quot.sound`.

There were no warnings or admissions in the successful check, and no
fresh dependency build, dependency fetch, numerical observation or
experiment was performed.

Initial session **32795** failed on group cancellation and dependent
subtype elaboration. Session **41165** then failed only because a
redundant `dsimp` made no progress. Explicit group cancellation and
typed inverse arguments, followed by removal of that redundant tactic,
changed no theorem statement or mathematical premise. The failed logs
are retained as
`/private/tmp/wimmelbilder-rectangle-block-compiler-check.log`
(SHA-256 `8055c266552542379634e6bf3fa5fb07826d9746dea6e81561e023acb589cef9`)
and `/private/tmp/wimmelbilder-rectangle-block-compiler-final-check.log`
(SHA-256 `a43081f8f3db9e0ce5f98abd1fd345ee2932fd1b5133264cece5040ec407b8f6`).
Only the final successful session is a validation claim.

After registration as module 273, root's umbrella-only cached check
**54981** exited zero. Its log is
`/private/tmp/wimmelbilder-rectangle-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
This checked the updated import registry against the already checked
artifacts; the unchanged target was not rerun.
