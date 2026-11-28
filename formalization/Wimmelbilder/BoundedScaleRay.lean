import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! A modular scaling graph in a no-wrap positive rectangle lies on one
primitive rational ray. These are algebraic certificates; finding a
first graph point or counting its scalar parameters is separate. -/

/-- Two points of the same modular scaling graph have congruent cross
products, with no assumption that the scale itself is invertible. -/
theorem scale_graph_cross_mod_eq
    (M u a₁ a₂ b₁ b₂ : ℕ)
    (h₁ : Nat.ModEq M b₁ (u * a₁))
    (h₂ : Nat.ModEq M b₂ (u * a₂)) :
    Nat.ModEq M (a₁ * b₂) (a₂ * b₁) := by
  calc
    a₁ * b₂ ≡ a₁ * (u * a₂) [MOD M] := h₂.mul_left a₁
    _ = a₂ * (u * a₁) := by ring
    _ ≡ a₂ * b₁ [MOD M] := (h₁.mul_left a₂).symm

/-- Explicit rectangle bounds make the two congruent cross products
equal as natural numbers. Strict coordinate bounds are essential. -/
theorem bounded_scale_graph_cross_eq
    (M A B u a₁ a₂ b₁ b₂ : ℕ)
    (ha₁ : a₁ < A) (ha₂ : a₂ < A)
    (hb₁ : b₁ < B) (hb₂ : b₂ < B) (hBox : A * B ≤ M)
    (h₁ : Nat.ModEq M b₁ (u * a₁))
    (h₂ : Nat.ModEq M b₂ (u * a₂)) :
    a₁ * b₂ = a₂ * b₁ := by
  have hA : 0 < A := by omega
  have hLeft : a₁ * b₂ < M := by
    calc
      a₁ * b₂ ≤ A * b₂ := Nat.mul_le_mul_right b₂ (Nat.le_of_lt ha₁)
      _ < A * B := Nat.mul_lt_mul_of_pos_left hb₂ hA
      _ ≤ M := hBox
  have hRight : a₂ * b₁ < M := by
    calc
      a₂ * b₁ ≤ A * b₁ := Nat.mul_le_mul_right b₁ (Nat.le_of_lt ha₂)
      _ < A * B := Nat.mul_lt_mul_of_pos_left hb₁ hA
      _ ≤ M := hBox
  exact (scale_graph_cross_mod_eq M u a₁ a₂ b₁ b₂ h₁ h₂).eq_of_lt_of_lt
    hLeft hRight

/-- A cross-product equality with a supplied primitive positive ray
has a unique natural ray parameter. No modular inverse is used here. -/
theorem primitive_ray_parameter
    (r s t x y : ℕ) (hr : 0 < r) (ht : 0 < t)
    (hPrimitive : Nat.Coprime r s)
    (hCross : (r * t) * y = x * (s * t)) :
    ∃! k : ℕ, x = r * k ∧ y = s * k := by
  have hCancel : t * (r * y) = t * (s * x) := by
    calc
      t * (r * y) = (r * t) * y := by ring
      _ = x * (s * t) := hCross
      _ = t * (s * x) := by ring
  have hRay : r * y = s * x := Nat.eq_of_mul_eq_mul_left ht hCancel
  have hDiv : r ∣ x := hPrimitive.dvd_of_dvd_mul_left
    (show r ∣ s * x from hRay ▸ dvd_mul_right r y)
  obtain ⟨k, hk⟩ := hDiv
  have hy : y = s * k := by
    apply Nat.eq_of_mul_eq_mul_left hr
    calc
      r * y = s * x := hRay
      _ = r * (s * k) := by rw [hk]; ring
  refine ⟨k, ⟨hk, hy⟩, ?_⟩
  intro k' hk'
  exact Nat.eq_of_mul_eq_mul_left hr (hk'.1.symm.trans hk)

/-- Positivity of the observed first coordinate also makes the unique
ray parameter positive. -/
theorem primitive_ray_positive_parameter
    (r s t x y : ℕ) (hr : 0 < r) (ht : 0 < t) (hx : 0 < x)
    (hPrimitive : Nat.Coprime r s)
    (hCross : (r * t) * y = x * (s * t)) :
    ∃ k : ℕ, 0 < k ∧ x = r * k ∧ y = s * k := by
  obtain ⟨k, hk, _⟩ := primitive_ray_parameter r s t x y hr ht hPrimitive hCross
  refine ⟨k, ?_, hk⟩
  by_contra h
  have hk0 : k = 0 := by omega
  simp [hk0] at hk
  omega

/-- Once one positive modular graph point has a supplied primitive
decomposition, every other point in the same no-wrap box lies on that
same ray. This concludes the geometric containment, not acquisition. -/
theorem bounded_scale_graph_primitive_ray
    (M A B u r s t x y : ℕ)
    (hr : 0 < r) (ht : 0 < t) (hPrimitive : Nat.Coprime r s)
    (hSourceA : r * t < A) (hSourceB : s * t < B)
    (hx : x < A) (hy : y < B) (hBox : A * B ≤ M)
    (hSource : Nat.ModEq M (s * t) (u * (r * t)))
    (hPoint : Nat.ModEq M y (u * x)) :
    ∃! k : ℕ, x = r * k ∧ y = s * k := by
  apply primitive_ray_parameter r s t x y hr ht hPrimitive
  exact bounded_scale_graph_cross_eq M A B u (r * t) x (s * t) y
    hSourceA hx hSourceB hy hBox hSource hPoint

/-- If the source parameter is a unit modulo M, the primitive ray
itself satisfies the scaling congruence, so all of its multiples do.
Without this hypothesis the previous theorem is only containment. -/
theorem scale_graph_ray_converse
    (M u r s t k : ℕ) (hUnit : Nat.Coprime M t)
    (hSource : Nat.ModEq M (s * t) (u * (r * t))) :
    Nat.ModEq M (s * k) (u * (r * k)) := by
  have hCancel : Nat.ModEq M (s * t) ((u * r) * t) := by
    simpa [mul_assoc] using hSource
  have hPrimitiveScale : Nat.ModEq M s (u * r) :=
    hCancel.cancel_right_of_coprime hUnit
  simpa [mul_assoc] using hPrimitiveScale.mul_right k

/-- Under the explicit unit condition on the source parameter, the
whole bounded graph is exactly the bounded part of the primitive ray. -/
theorem bounded_scale_graph_ray_iff
    (M A B u r s t x y : ℕ)
    (hr : 0 < r) (ht : 0 < t) (hPrimitive : Nat.Coprime r s)
    (hUnit : Nat.Coprime M t)
    (hSourceA : r * t < A) (hSourceB : s * t < B)
    (hx : x < A) (hy : y < B) (hBox : A * B ≤ M)
    (hSource : Nat.ModEq M (s * t) (u * (r * t))) :
    Nat.ModEq M y (u * x) ↔ ∃ k : ℕ, x = r * k ∧ y = s * k := by
  constructor
  · intro hPoint
    obtain ⟨k, hk, _⟩ := bounded_scale_graph_primitive_ray
      M A B u r s t x y hr ht hPrimitive
      hSourceA hSourceB hx hy hBox hSource hPoint
    exact ⟨k, hk⟩
  · rintro ⟨k, rfl, rfl⟩
    exact scale_graph_ray_converse M u r s t k hUnit hSource

#print axioms scale_graph_cross_mod_eq
#print axioms bounded_scale_graph_cross_eq
#print axioms primitive_ray_parameter
#print axioms primitive_ray_positive_parameter
#print axioms bounded_scale_graph_primitive_ray
#print axioms scale_graph_ray_converse
#print axioms bounded_scale_graph_ray_iff

end SemiprimeDiscussion
