import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Data.Int.GCD
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Ideals are represented as submodules of the regular module. Their product
is the span of all literal products, so no invertibility or product-generator
identity is supplied as a premise. Order-theoretic and algorithmic conclusions
are outside this finite algebraic core. -/

section
variable {R : Type*} [CommRing R]

def primitiveOrderIdealProduct (I J : Submodule R R) : Submodule R R :=
  Submodule.span R {z | ∃ u ∈ I, ∃ v ∈ J, z = u * v}

private theorem literal_mul_mem (I J : Submodule R R) {u v : R}
    (hu : u ∈ I) (hv : v ∈ J) : u * v ∈ primitiveOrderIdealProduct I J :=
  Submodule.subset_span ⟨u, hu, v, hv, rfl⟩

private theorem product_spans_le (S T : Set R) (K : Submodule R R)
    (h : ∀ u ∈ S, ∀ v ∈ T, u * v ∈ K) :
    primitiveOrderIdealProduct (Submodule.span R S) (Submodule.span R T) ≤ K := by
  apply Submodule.span_le.mpr
  rintro z ⟨u, hu, v, hv, rfl⟩
  have hleft : ∀ u ∈ Submodule.span R S, ∀ v ∈ T, u * v ∈ K := by
    intro u hu
    induction hu using Submodule.span_induction with
    | mem u hu => exact h u hu
    | zero => intro v hv; simp
    | add u w hu hw ihu ihw =>
        intro v hv
        simpa only [add_mul] using K.add_mem (ihu v hv) (ihw v hv)
    | smul r u hu ihu =>
        intro v hv
        simpa only [smul_eq_mul, mul_assoc] using K.smul_mem r (ihu v hv)
  induction hv using Submodule.span_induction with
  | mem v hv => exact hleft u hu v hv
  | zero => simp
  | add v w hv hw ihv ihw =>
      change u * (v + w) ∈ K
      rw [mul_add]
      exact K.add_mem ihv ihw
  | smul r v hv ihv =>
      change u * (r * v) ∈ K
      rw [mul_left_comm u r v]
      exact K.smul_mem r ihv

/-- The quadratic relation gives the actual conjugate-generator product. -/
theorem primitive_order_conjugate_product (a b c x : R)
    (hx : x ^ 2 + b * x + a * c = 0) : x * (-b - x) = a * c := by
  calc
    x * (-b - x) = a * c - (x ^ 2 + b * x + a * c) := by ring
    _ = a * c := by rw [hx]; simp

/-- Every product of the two generated ideals is divisible by the first
coefficient, with no primitiveness assumption. -/
theorem primitive_order_product_le (a b c x : R)
    (hx : x ^ 2 + b * x + a * c = 0) :
    primitiveOrderIdealProduct (Submodule.span R ({a, x} : Set R))
        (Submodule.span R ({a, -b - x} : Set R)) ≤
      Submodule.span R ({a} : Set R) := by
  apply product_spans_le
  intro u hu v hv
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hu hv
  have ha : a ∈ Submodule.span R ({a} : Set R) := Submodule.subset_span (by simp)
  rcases hu with hu | hu <;> rcases hv with hv | hv <;> rw [hu, hv]
  · simpa only [smul_eq_mul] using (Submodule.span R ({a} : Set R)).smul_mem a ha
  · simpa only [smul_eq_mul, mul_comm] using
      (Submodule.span R ({a} : Set R)).smul_mem (-b - x) ha
  · simpa only [smul_eq_mul] using (Submodule.span R ({a} : Set R)).smul_mem x ha
  · rw [primitive_order_conjugate_product a b c x hx]
    simpa only [smul_eq_mul, mul_comm] using
      (Submodule.span R ({a} : Set R)).smul_mem c ha

/-- The product contains the three coefficient products needed for Bézout. -/
theorem primitive_order_product_coefficients (a b c x : R)
    (hx : x ^ 2 + b * x + a * c = 0) :
    let P := primitiveOrderIdealProduct (Submodule.span R ({a, x} : Set R))
      (Submodule.span R ({a, -b - x} : Set R))
    a * a ∈ P ∧ a * b ∈ P ∧ a * c ∈ P := by
  dsimp only
  let I := Submodule.span R ({a, x} : Set R)
  let J := Submodule.span R ({a, -b - x} : Set R)
  let P := primitiveOrderIdealProduct I J
  have haI : a ∈ I := Submodule.subset_span (by simp)
  have hxI : x ∈ I := Submodule.subset_span (by simp)
  have haJ : a ∈ J := Submodule.subset_span (by simp)
  have hyJ : -b - x ∈ J := Submodule.subset_span (by simp)
  refine ⟨literal_mul_mem I J haI haJ, ?_, ?_⟩
  · have hs : a * (-b - x) + x * a ∈ P :=
      P.add_mem (literal_mul_mem I J haI hyJ) (literal_mul_mem I J hxI haJ)
    have he : -(a * (-b - x) + x * a) = a * b := by ring
    exact he ▸ P.neg_mem hs
  · exact primitive_order_conjugate_product a b c x hx ▸
      literal_mul_mem I J hxI hyJ

/-- A literal Bézout equation gives the full ideal-product identity. This
holds in every commutative ring, including rings with zero divisors. -/
theorem primitive_order_product_of_bezout (a b c x u v w : R)
    (hx : x ^ 2 + b * x + a * c = 0)
    (hprim : u * a + v * b + w * c = 1) :
    primitiveOrderIdealProduct (Submodule.span R ({a, x} : Set R))
        (Submodule.span R ({a, -b - x} : Set R)) =
      Submodule.span R ({a} : Set R) := by
  apply le_antisymm (primitive_order_product_le a b c x hx)
  apply Submodule.span_le.mpr
  intro z hz
  simp only [Set.mem_singleton_iff] at hz
  subst z
  let P := primitiveOrderIdealProduct (Submodule.span R ({a, x} : Set R))
    (Submodule.span R ({a, -b - x} : Set R))
  obtain ⟨haa, hab, hac⟩ := primitive_order_product_coefficients a b c x hx
  have hs : u * (a * a) + v * (a * b) + w * (a * c) ∈ P :=
    P.add_mem (P.add_mem (P.smul_mem u haa) (P.smul_mem v hab)) (P.smul_mem w hac)
  have he : u * (a * a) + v * (a * b) + w * (a * c) = a := by
    calc
      _ = a * (u * a + v * b + w * c) := by ring
      _ = a := by rw [hprim]; simp
  rw [he] at hs
  exact hs

end

/-- The integer primitiveness condition supplies an actual three-term
Bézout equation by two extended-gcd identities. -/
theorem primitive_order_integer_bezout (a b c : ℤ)
    (hprim : Int.gcd (Int.gcd a b : ℤ) c = 1) :
    ∃ u v w : ℤ, u * a + v * b + w * c = 1 := by
  let g : ℤ := Int.gcd a b
  refine ⟨Int.gcdA g c * Int.gcdA a b,
    Int.gcdA g c * Int.gcdB a b, Int.gcdB g c, ?_⟩
  have hab : g = a * Int.gcdA a b + b * Int.gcdB a b := Int.gcd_eq_gcd_ab a b
  have hgc := Int.gcd_eq_gcd_ab g c
  have hg : Int.gcd g c = 1 := hprim
  rw [hg] at hgc
  calc
    _ = g * Int.gcdA g c + c * Int.gcdB g c := by rw [hab]; ring
    _ = 1 := hgc.symm

/-- Primitive integer quadratic coefficients imply the actual product
identity after casting into any commutative ring. -/
theorem primitive_order_product_of_gcd {R : Type*} [CommRing R]
    (a b c : ℤ) (x : R)
    (hx : x ^ 2 + (b : R) * x + (a : R) * (c : R) = 0)
    (hprim : Int.gcd (Int.gcd a b : ℤ) c = 1) :
    primitiveOrderIdealProduct (Submodule.span R ({(a : R), x} : Set R))
        (Submodule.span R ({(a : R), -(b : R) - x} : Set R)) =
      Submodule.span R ({(a : R)} : Set R) := by
  obtain ⟨u, v, w, h⟩ := primitive_order_integer_bezout a b c hprim
  apply primitive_order_product_of_bezout (a : R) (b : R) (c : R) x
    (u : R) (v : R) (w : R) hx
  have hc := congrArg (fun z : ℤ => (z : R)) h
  simpa only [Int.cast_add, Int.cast_mul, Int.cast_one] using hc

#print axioms primitive_order_conjugate_product
#print axioms primitive_order_product_le
#print axioms primitive_order_product_coefficients
#print axioms primitive_order_product_of_bezout
#print axioms primitive_order_integer_bezout
#print axioms primitive_order_product_of_gcd

end SemiprimeDiscussion
