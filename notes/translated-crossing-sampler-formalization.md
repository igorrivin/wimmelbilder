# Checked three-bit translated crossing

[TranslatedCrossingSampler.lean](../formalization/Wimmelbilder/TranslatedCrossingSampler.lean)
checks the concrete finite crossing identity over the integers. It imports
only cached Mathlib dependencies, not the external tensor evaluator. The
three-bit space is the actual eight-element type `Bool × Bool × Bool`.
Addition below means coordinatewise XOR and the dot product is over the
Boolean field.

The defined permutation is

$$
F(p_1,p_2,p_3)=
(p_1+p_2p_3,
 p_1+p_2+p_1p_3,
 p_1+p_2+p_3+p_1p_2).
$$

Write $\chi(a,b)=(-1)^{a\cdot b}$. The actual integer kernel is

$$
R(x,y,u,v)=[x+y=u+v]\,\chi(F(x),y)\chi(F(v),u),
$$

and the desired crossing is
$\Delta(x,y,u,v)=[x=v][y=u]$.
This is a direct definition of the kernel's closed form; neither its
Fourier behavior nor its translation average is a hypothesis.

Seven public statements prove the following.

1. The displayed $F$ is bijective. The proof checks injectivity and
   surjectivity by kernel reduction of finite Boolean propositions.
   These are exact proofs, not numerical experiments or sampled tests.
2. The actual integer characters satisfy

   $$
   \sum_{h\in\mathbb F_2^3}\chi(a,h)=8[a=0].
   $$

3. For every choice of all five Boolean triples,

   $$
   R(x,y+h,u+h,v)
    =R(x,y,u,v)\chi(F(x)+F(v),h).
   $$

   Private finite lemmas prove character multiplication, XOR cancellation
   and preservation of the balance constraint. The result also covers
   the unbalanced cases, where both sides vanish.
4. Summing the actual shifted kernel gives

   $$
   \sum_h R(x,y+h,u+h,v)=8\Delta(x,y,u,v).
   $$

   Fourier cancellation eliminates $F(x)\ne F(v)$; the proved
   injectivity reduces the remaining case to $x=v$. Its balance condition
   then forces $y=u$, and the two equal signs multiply to one. The theorem
   uses no inverse of eight and no unit assumption.
5. Every fixed translate has an explicit factorization through an
   eight-element, three-bit index:

   $$
   R(x,y+h,u+h,v)=\sum_s L_h(x,y,s)\,R_h(u,v,s),
   $$

   where

   $$
   L_h(x,y,s)=[x+y+h=s]\chi(F(x),y+h),
   $$

   $$
   R_h(u,v,s)=[u+h+v=s]\chi(F(v),u+h).
   $$

   The proof evaluates this actual finite sum at its only possible
   nonzero left index. The right XOR order is equivalent to the usual
   $[v+(u+h)=s]$ convention.
6. For an arbitrary finite index set $I$, integer weights $w_i$, and
   four fixed maps $x_i,y_i,u_i,v_i$ into the three-bit space,

   $$
   \sum_h\sum_{i\in I}w_iR(x_i,y_i+h,u_i+h,v_i)
    =8\sum_{i\in I}w_i\Delta(x_i,y_i,u_i,v_i).
   $$

   This follows by finite sum exchange and the actual crossing sum.
   Weights may be negative, and the four coordinate maps may be related.
   All environment data are fixed independently of the summed translate
   $h$; the statement does not permit an arbitrary $h$-dependent weight.
7. For any element $x$ of a commutative ring, the actual finite product
   satisfies the division-free identity

   $$
   (1-x)\prod_{j<n}(1+x^{2^j})=1-x^{2^n}.
   $$

   The proof uses induction and the difference-of-squares identity.
   For squaring group sizes $K_{j+1}=K_j^2$, the ordinary specialization
   $x=1/K_d$ gives the width correction
   $\prod_{j=d}^{\ell-1}(1+1/K_j)=(1-1/K_\ell)/(1-1/K_d)$ when the
   indicated denominators are invertible. Neither the group recurrence
   nor division by these denominators is silently assumed over every ring.

Over the rationals, division of the fourth identity by eight identifies
the expectation under a uniform three-bit translate. That interpretation
is ordinary arithmetic outside the integer theorem. In a ring where eight
is not invertible, the integer sum identity does not authorize division.

The module does not formalize padded strings, the sharper full-string
latent-index count, balanced grouping, repeated network replacement, entry
acquisition, or a whole-network estimator. In particular, an unbiased
local identity and a three-bit factorization do not establish a variance
bound, a useful-output probability, or a polynomial contraction algorithm.
Those require separate proofs for the actual composed construction.

The final seven statements and the unchanged registered umbrella passed
the pinned Lean 4.35.0 cached check in session `59177`, exit zero. All
seven reports contain only `propext`, `Classical.choice` and `Quot.sound`;
there were no warnings. No numerical experiment, external evaluator run,
or fresh dependency build occurred. After registration, the umbrella
importing all 218 proof modules separately passed in session `26318`,
exit zero, using the already checked dependency artifacts.

The checked source SHA-256 is
`1cb95351bf9b46230762f2cc1a69ec54d44a872bcf285d878bbc4ee1b38cb2d8`.
