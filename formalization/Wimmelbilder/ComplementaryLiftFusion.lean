import Wimmelbilder.SharedPushforward
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.ModEq

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Complementary kernel classes can be fused before contraction. Both
operand weights are pushed forward by summing complete retained fibers.
In F₂ these are parity masks, not ordinary images. Output coefficient
vectors are kept pointwise, so sharing never cancels different queries. -/

/-- Two-sided finite pushforward for a kernel depending on quotient labels.
No uniform fibers, invariant weights, or division are assumed. -/
theorem bilinear_fiber_pushforward
    {A B X Y R : Type*} [Fintype X] [Fintype Y]
    [DecidableEq X] [DecidableEq Y] [CommSemiring R]
    (as : Finset A) (bs : Finset B) (L : A → X) (P : B → Y)
    (a : A → R) (b : B → R) (K : X → Y → R) :
    (∑ i ∈ as, ∑ j ∈ bs, a i * b j * K (L i) (P j)) =
      ∑ x, ∑ y, sharedPushforward as L a x *
        sharedPushforward bs P b y * K x y := by
  calc
    _ = ∑ i ∈ as, a i * (∑ j ∈ bs, b j * K (L i) (P j)) := by
      simp only [Finset.mul_sum, mul_assoc]
    _ = ∑ x, sharedPushforward as L a x *
        (∑ j ∈ bs, b j * K x (P j)) :=
      shared_pushforward_contraction as L a
        (fun x => ∑ j ∈ bs, b j * K x (P j))
    _ = ∑ x, sharedPushforward as L a x *
        (∑ y, sharedPushforward bs P b y * K x y) := by
      apply Finset.sum_congr rfl
      intro x hx
      rw [shared_pushforward_contraction bs P b (K x)]
    _ = _ := by simp only [Finset.mul_sum, mul_assoc]

/-- A supplied pointwise partition of two kernel classes fuses their
weighted contractions. The same operands and weights occur on both sides. -/
theorem complementary_kernel_fusion
    {A B X Y R : Type*} [Fintype X] [Fintype Y]
    [DecidableEq X] [DecidableEq Y] [CommSemiring R]
    (as : Finset A) (bs : Finset B) (L : A → X) (P : B → Y)
    (a : A → R) (b : B → R)
    (K₀ K₁ : A → B → R) (K : X → Y → R)
    (hK : ∀ i ∈ as, ∀ j ∈ bs, K₀ i j + K₁ i j = K (L i) (P j)) :
    (∑ i ∈ as, ∑ j ∈ bs, a i * b j * K₀ i j) +
      (∑ i ∈ as, ∑ j ∈ bs, a i * b j * K₁ i j) =
      ∑ x, ∑ y, sharedPushforward as L a x *
        sharedPushforward bs P b y * K x y := by
  calc
    _ = ∑ i ∈ as, ∑ j ∈ bs, a i * b j * (K₀ i j + K₁ i j) := by
      simp only [mul_add, Finset.sum_add_distrib]
    _ = ∑ i ∈ as, ∑ j ∈ bs, a i * b j * K (L i) (P j) := by
      apply Finset.sum_congr rfl
      intro i hi
      apply Finset.sum_congr rfl
      intro j hj
      rw [hK i hi j hj]
    _ = _ := bilinear_fiber_pushforward as bs L P a b K

/-- The two canonical lifts of a residue modulo Q partition its class
modulo 2Q. This statement is about actual natural remainders. -/
theorem complementary_remainder_classes
    (Q n t : ℕ) (hQ : 0 < Q) (hn : n < Q) :
    t % Q = n ↔ t % (2 * Q) = n ∨ t % (2 * Q) = n + Q := by
  have hd : Q ∣ 2 * Q := by exact ⟨2, by omega⟩
  have hm : (t % (2 * Q)) % Q = t % Q := Nat.mod_mod_of_dvd t hd
  have ht : t % (2 * Q) < 2 * Q := Nat.mod_lt t (by omega)
  constructor
  · intro h
    by_cases hsmall : t % (2 * Q) < Q
    · left
      rw [Nat.mod_eq_of_lt hsmall] at hm
      omega
    · right
      have hge : Q ≤ t % (2 * Q) := by omega
      have hsub : t % (2 * Q) - Q < Q := by omega
      rw [Nat.mod_eq_sub_mod hge, Nat.mod_eq_of_lt hsub] at hm
      omega
  · intro h
    rcases h with h | h
    · rw [h, Nat.mod_eq_of_lt hn] at hm
      exact hm.symm
    · rw [h, Nat.add_mod_right, Nat.mod_eq_of_lt hn] at hm
      exact hm.symm

/-- Natural indicators add without overlap; therefore their casts into
any semiring, in particular F₂, obey the same lift identity. -/
theorem complementary_remainder_indicator
    (Q n t : ℕ) (hQ : 0 < Q) (hn : n < Q) :
    (if t % Q = n then 1 else 0 : ℕ) =
      (if t % (2 * Q) = n then 1 else 0) +
      (if t % (2 * Q) = n + Q then 1 else 0) := by
  have h := complementary_remainder_classes Q n t hQ hn
  by_cases h₀ : t % (2 * Q) = n <;>
    by_cases h₁ : t % (2 * Q) = n + Q <;> simp_all

/-- Canonical lower-residue label. Source masks may occupy either sheet
or be arbitrary finite weighted natural-number sets. -/
def lowerResidue (Q : ℕ) (hQ : 0 < Q) (a : ℕ) : Fin Q :=
  ⟨a % Q, Nat.mod_lt a hQ⟩

/-- Actual complementary congruence counts fuse into one lower-modulus
count with parity fiber weights on BOTH operands. Taking Q=2^(m-1)
gives the dyadic numerator-lift rule. Oddness is not needed for this
identity; it is relevant only to the inverse interpretation. -/
theorem complementary_congruence_parity
    (Q n : ℕ) (hQ : 0 < Q) (hn : n < Q)
    (as bs : Finset ℕ) (a b : ℕ → ZMod 2) :
    (∑ i ∈ as, ∑ j ∈ bs,
        a i * b j * (if (i * j) % (2 * Q) = n then 1 else 0)) +
      (∑ i ∈ as, ∑ j ∈ bs,
        a i * b j * (if (i * j) % (2 * Q) = n + Q then 1 else 0)) =
      ∑ x : Fin Q, ∑ y : Fin Q,
        sharedPushforward as (lowerResidue Q hQ) a x *
        sharedPushforward bs (lowerResidue Q hQ) b y *
        (if (x.val * y.val) % Q = n then 1 else 0) := by
  apply complementary_kernel_fusion as bs
    (lowerResidue Q hQ) (lowerResidue Q hQ) a b
  intro i hi j hj
  have hcast :
      (if (i * j) % Q = n then 1 else 0 : ZMod 2) =
        (if (i * j) % (2 * Q) = n then 1 else 0) +
        (if (i * j) % (2 * Q) = n + Q then 1 else 0) := by
    simpa using congrArg (fun v : ℕ => (v : ZMod 2))
      (complementary_remainder_indicator Q n (i * j) hQ hn)
  change _ = (if ((i % Q) * (j % Q)) % Q = n then 1 else 0)
  rw [← Nat.mul_mod]
  exact hcast.symm

/-- Splitting the shared output support preserves each scalar answer.
The algebraic equality holds for every gamma; choosing alpha*beta makes
it precisely the common support of the two F₂ output vectors. -/
theorem complementary_output_scalar
    (α β γ K₀ K₁ K : ZMod 2) (hK : K = K₀ + K₁) :
    α * K₀ + β * K₁ =
      γ * K + (α + γ) * K₀ + (β + γ) * K₁ := by
  rw [hK]
  have h : ∀ (α β γ K₀ K₁ : ZMod 2),
      α * K₀ + β * K₁ =
        γ * (K₀ + K₁) + (α + γ) * K₀ + (β + γ) * K₁ := by decide
  exact h α β γ K₀ K₁

/-- Exact prefix-family sharing is pointwise, with gamma the intersection
of the two output supports. No sum over output indices is taken. -/
theorem complementary_output_vectors
    {P : Type*} (α β : P → ZMod 2) (K₀ K₁ K : ZMod 2)
    (hK : K = K₀ + K₁) :
    (fun p => α p * K₀ + β p * K₁) =
      (fun p => (α p * β p) * K +
        (α p + α p * β p) * K₀ +
        (β p + α p * β p) * K₁) := by
  funext p
  exact complementary_output_scalar (α p) (β p) (α p * β p) K₀ K₁ K hK

/-- After removing common support, the two residual supports are disjoint,
and neither residual overlaps the common support. -/
theorem complementary_output_supports (α β : ZMod 2) :
    (α + α * β) * (β + α * β) = 0 ∧
      (α * β) * (α + α * β) = 0 ∧
      (α * β) * (β + α * β) = 0 := by
  have h : ∀ (α β : ZMod 2),
      (α + α * β) * (β + α * β) = 0 ∧
        (α * β) * (α + α * β) = 0 ∧
        (α * β) * (β + α * β) = 0 := by decide
  exact h α β

#print axioms bilinear_fiber_pushforward
#print axioms complementary_kernel_fusion
#print axioms complementary_remainder_classes
#print axioms complementary_remainder_indicator
#print axioms complementary_congruence_parity
#print axioms complementary_output_scalar
#print axioms complementary_output_vectors
#print axioms complementary_output_supports

end SemiprimeDiscussion
