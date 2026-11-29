import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

abbrev ProductQuad := (ℕ × ℕ) × (ℕ × ℕ)

def positiveProductQuad (x : ProductQuad) : Prop :=
  0 < x.1.1 ∧ 0 < x.1.2 ∧ 0 < x.2.1 ∧ 0 < x.2.2

instance (x : ProductQuad) : Decidable (positiveProductQuad x) :=
  inferInstanceAs (Decidable (0 < x.1.1 ∧ 0 < x.1.2 ∧ 0 < x.2.1 ∧ 0 < x.2.2))

def productCollision (x : ProductQuad) : Prop :=
  x.1.1 * x.1.2 = x.2.1 * x.2.2

/-- The parameters are computed from the original collision, using natural division. -/
def collisionParameters (x : ProductQuad) : ProductQuad :=
  let a := Nat.gcd x.1.1 x.2.1
  let b := x.1.1 / a
  let c := x.2.1 / a
  ((a, b), (c, x.1.2 / c))

def decodeCollision (t : ProductQuad) : ProductQuad :=
  ((t.1.1 * t.1.2, t.2.1 * t.2.2),
    (t.1.1 * t.2.1, t.1.2 * t.2.2))

def quadrupleProduct (t : ProductQuad) : ℕ :=
  t.1.1 * t.1.2 * t.2.1 * t.2.2

/-- Gcd normalization derives all four factors, coprimality and exact reconstruction. -/
theorem collision_parameters_spec (x : ProductQuad)
    (hpos : positiveProductQuad x) (hcol : productCollision x) :
    positiveProductQuad (collisionParameters x) ∧
      Nat.Coprime (collisionParameters x).1.2 (collisionParameters x).2.1 ∧
      decodeCollision (collisionParameters x) = x := by
  rcases x with ⟨⟨P, Q⟩, ⟨R, S⟩⟩
  change 0 < P ∧ 0 < Q ∧ 0 < R ∧ 0 < S at hpos
  rcases hpos with ⟨hP, hQ, hR, _hS⟩
  change P * Q = R * S at hcol
  let a := Nat.gcd P R
  let b := P / a
  let c := R / a
  let d := Q / c
  have ha : 0 < a := Nat.gcd_pos_of_pos_left R hP
  have hPa : a * b = P := by
    simpa [a, b, Nat.mul_comm] using Nat.div_mul_cancel (Nat.gcd_dvd_left P R)
  have hRa : a * c = R := by
    simpa [a, c, Nat.mul_comm] using Nat.div_mul_cancel (Nat.gcd_dvd_right P R)
  have hb : 0 < b := by
    have hp : 0 < a * b := hPa.symm ▸ hP
    exact Nat.pos_of_mul_pos_left hp
  have hc : 0 < c := by
    have hr : 0 < a * c := hRa.symm ▸ hR
    exact Nat.pos_of_mul_pos_left hr
  have hcop : Nat.Coprime b c := Nat.coprime_div_gcd_div_gcd ha
  have hbc : b * Q = c * S := by
    apply Nat.mul_left_cancel ha
    calc
      a * (b * Q) = (a * b) * Q := by ring
      _ = (a * c) * S := by rw [hPa, hRa, hcol]
      _ = a * (c * S) := by ring
  have hcQ : c ∣ Q := hcop.symm.dvd_of_dvd_mul_left ⟨S, hbc⟩
  have hQd : c * d = Q := by
    simpa [d, Nat.mul_comm] using Nat.div_mul_cancel hcQ
  have hd : 0 < d := by
    have hq : 0 < c * d := hQd.symm ▸ hQ
    exact Nat.pos_of_mul_pos_left hq
  have hSd : b * d = S := by
    apply Nat.mul_left_cancel hc
    calc
      c * (b * d) = b * (c * d) := by ring
      _ = c * S := by rw [hQd, hbc]
  change positiveProductQuad ((a, b), (c, d)) ∧
    Nat.Coprime b c ∧ decodeCollision ((a, b), (c, d)) = ((P, Q), (R, S))
  refine ⟨⟨ha, hb, hc, hd⟩, hcop, ?_⟩
  simp only [decodeCollision, hPa, hQd, hRa, hSd]

/-- The four positive parameters have exactly the original product. -/
theorem collision_parameters_product (x : ProductQuad)
    (hpos : positiveProductQuad x) (hcol : productCollision x) :
    quadrupleProduct (collisionParameters x) = x.1.1 * x.1.2 := by
  have he := (collision_parameters_spec x hpos hcol).2.2
  have hP := congrArg (fun t : ProductQuad => t.1.1) he
  have hQ := congrArg (fun t : ProductQuad => t.1.2) he
  change (collisionParameters x).1.1 * (collisionParameters x).1.2 = x.1.1 at hP
  change (collisionParameters x).2.1 * (collisionParameters x).2.2 = x.1.2 at hQ
  unfold quadrupleProduct
  rw [← hP, ← hQ]
  ring

/-- Reconstruction proves injectivity on the actual positive collision set. -/
theorem collision_parameters_injective :
    Set.InjOn collisionParameters {x | positiveProductQuad x ∧ productCollision x} := by
  intro x hx y hy he
  have hx' := (collision_parameters_spec x hx.1 hx.2).2.2
  have hy' := (collision_parameters_spec y hy.1 hy.2).2.2
  rw [← hx', ← hy', he]

/-- An explicit finite set of all positive ordered four-factor products at most L. -/
def positiveQuadruplesUpTo (L : ℕ) : Finset ProductQuad :=
  (((Finset.range (L + 1)).product (Finset.range (L + 1))).product
    ((Finset.range (L + 1)).product (Finset.range (L + 1)))).filter
      (fun t => positiveProductQuad t ∧ quadrupleProduct t ≤ L)

private theorem positive_quad_coordinates_le (t : ProductQuad)
    (ht : positiveProductQuad t) :
    t.1.1 ≤ quadrupleProduct t ∧ t.1.2 ≤ quadrupleProduct t ∧
      t.2.1 ≤ quadrupleProduct t ∧ t.2.2 ≤ quadrupleProduct t := by
  rcases t with ⟨⟨a, b⟩, ⟨c, d⟩⟩
  rcases ht with ⟨ha, hb, hc, hd⟩
  change a ≤ a*b*c*d ∧ b ≤ a*b*c*d ∧ c ≤ a*b*c*d ∧ d ≤ a*b*c*d
  have hab : 0 < a * b := Nat.mul_pos ha hb
  have habc : 0 < a * b * c := Nat.mul_pos hab hc
  have ha' : a ≤ a * b := Nat.le_mul_of_pos_right a hb
  have hb' : b ≤ a * b := Nat.le_mul_of_pos_left b ha
  have hab' : a * b ≤ a * b * c := Nat.le_mul_of_pos_right _ hc
  have hc' : c ≤ a * b * c := Nat.le_mul_of_pos_left _ hab
  have habc' : a * b * c ≤ a * b * c * d := Nat.le_mul_of_pos_right _ hd
  exact ⟨ha'.trans (hab'.trans habc'), hb'.trans (hab'.trans habc'),
    hc'.trans habc', Nat.le_mul_of_pos_left _ habc⟩

/-- Any finite positive collision family injects into actual bounded four-factor tuples. -/
theorem product_collision_card_le_quadruples (L : ℕ) (s : Finset ProductQuad)
    (hs : ∀ x ∈ s, positiveProductQuad x ∧ productCollision x ∧ x.1.1 * x.1.2 ≤ L) :
    s.card ≤ (positiveQuadruplesUpTo L).card := by
  apply Finset.card_le_card_of_injOn collisionParameters
  · intro x hx
    change collisionParameters x ∈ positiveQuadruplesUpTo L
    have hp := (collision_parameters_spec x (hs x hx).1 (hs x hx).2.1).1
    have he := collision_parameters_product x (hs x hx).1 (hs x hx).2.1
    have hL : quadrupleProduct (collisionParameters x) ≤ L := he ▸ (hs x hx).2.2
    rcases positive_quad_coordinates_le (collisionParameters x) hp with ⟨ha, hb, hc, hd⟩
    apply Finset.mem_filter.mpr
    refine ⟨Finset.mem_product.mpr ⟨?_, ?_⟩, hp, hL⟩
    · exact Finset.mem_product.mpr
        ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le (ha.trans hL)),
          Finset.mem_range.mpr (Nat.lt_succ_of_le (hb.trans hL))⟩
    · exact Finset.mem_product.mpr
        ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le (hc.trans hL)),
          Finset.mem_range.mpr (Nat.lt_succ_of_le (hd.trans hL))⟩
  · intro x hx y hy he
    exact collision_parameters_injective ⟨(hs x hx).1, (hs x hx).2.1⟩
      ⟨(hs y hy).1, (hs y hy).2.1⟩ he

#print axioms collision_parameters_spec
#print axioms collision_parameters_product
#print axioms collision_parameters_injective
#print axioms product_collision_card_le_quadruples

end SemiprimeDiscussion
