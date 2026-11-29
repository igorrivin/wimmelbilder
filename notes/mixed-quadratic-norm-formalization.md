# A checked two-coordinate quadratic norm contraction

[`MixedQuadraticNorm.lean`](../formalization/Wimmelbilder/MixedQuadraticNorm.lean)
checks the finite algebra behind the candidate equation in the
[mixed-signature seed family](mixed-signature-quadratic-seed-family.md).
It works over any commutative ring, including rings with zero divisors.
It does not assume that a candidate has the desired norm or that a
useful candidate can be found.

A pair $(v,u)$ represents the linear remainder $v+uT$ modulo
$T^2+bT+c$. The source defines the actual multiplication

$$
 (v,u)(v',u')=(vv'-cuu',\;vu'+uv'-buu'),
$$

and its norm and trace

$$
             \mathcal N(v,u)=v^2-bvu+cu^2,
             \qquad \mathcal T(v,u)=2v-bu.
$$

For the supplied list $c_1,\ldots,c_m$, the polynomial value is
$P(z)=z\prod_i(z^2+c_i)$. The actual remainder starts at $(0,1)$
and multiplies by $(c_i-c,-b)$ for each factor. Thus an update is

$$
 v'=(c_i-c)v+bcu,\qquad
 u'=-bv+(c_i-c+b^2)u.
$$

The source's seven reported statements are:

1. `mixed_pair_norm_mul` proves multiplicativity of this norm under
   the literal pair multiplication.
2. `mixed_pair_eval_mul` proves the multiplication's evaluation law
   at any $z$ satisfying $z^2+bz+c=0$.
3. `mixed_quadratic_state_eval` proves by induction over the actual
   factor list that the computed pair evaluates to $P(z)$.
4. `mixed_quadratic_state_norm` derives the factored norm

   $$
        \mathcal N(v,u)=c\prod_i((c-c_i)^2+b^2c_i).
   $$

5. `mixed_pair_root_product` identifies the pair norm with the
   product of its evaluations at $r,s$ when $r+s=-b$ and $rs=c$.
6. `mixed_pair_root_trace` identifies the sum of those evaluations
   with the computed trace.
7. `mixed_quadratic_shifted_product` combines these identities to prove

   $$
   (P(r)-a)(P(s)-a)
      =a^2+c\prod_i((c-c_i)^2+b^2c_i)-a(2v-bu).
   $$

   The two root equations are derived from their supplied sum and
   product. The final product or norm identity is not a hypothesis.

Empty lists and arbitrary signs are included. No division, root
extraction, field assumption, finite-field construction or factorization
occurs in this source. In the number-field application, the ordinary
resultant identity identifies the shifted product with the field norm.
Irreducibility, signatures, common fractional ideals, modular maps,
seed-fiber probabilities and the successful-search problem remain
ordinary arguments, outside these finite statements.

The recurrence uses $O(m)$ arithmetic updates. For integer input
coefficients of at most $L$ bits, its intermediate coefficients have
$O(m(L+1))$ bits. Consequently its entire evaluation has polynomial
bit cost; a conservative schoolbook bound is $O(m^3(L+1)^2)$.
These size and cost estimates are ordinary and do not constitute a
bound on searching numerical ranges of $b,c$.

Validation: the target plus the unchanged registered 251-module
umbrella passed in session `24473`, with exit zero and no warnings.
The seven axiom reports contain only `propext` and `Quot.sound`.
The log is `/private/tmp/wimmelbilder-mixed-quadratic-norm-check.log`.
The check used pinned Lean 4.35.0 and existing package and derivative
overlay artifacts, with `check_cached.MODULES=('MixedQuadraticNorm',)`.
No numerical observation or fresh dependency build was performed.
The source SHA-256 is
`38e2dec5e74260a16cd73696679a0028e17cb41aee269ff3cfb2a562dd87171e`.

After registration with the conic core, the updated 253-module
umbrella passed separately in session `38448`, with exit zero.
The unchanged-source integration log is
`/private/tmp/wimmelbilder-mixed-conic-umbrella-check.log`.
