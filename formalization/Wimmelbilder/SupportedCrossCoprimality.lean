import Mathlib.Data.Int.GCD
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The simultaneous lift used in the two-supported source.  Divisibility
of every cross difference into a gives literal Bezout certificates, then
coprimality of the two actual finite products.  No CRT solvability,
source probability or bit-cost conclusion is assumed or asserted. -/

/-- A concrete cross-pair Bezout identity, valid even in a ring with
zero divisors.  The only premise is the actual divisibility witness. -/
theorem supported_cross_bezout {R : Type*} [CommRing R]
    (a w v k : R) (ha : a = (w - v + 1) * k) :
    (1 - a * w + k * w ^ 2) * (a * w + 1) +
      (-(k * w ^ 2)) * (a * (v - 1) + 1) = 1 := by
  rw [ha]
  ring

/-- Each cross pair is coprime because its actual difference divides a,
not because pairwise coprimality was supplied as an input. -/
theorem supported_cross_pair_gcd (a w v : ℤ)
    (h : w - v + 1 ∣ a) :
    Int.gcd (a * w + 1) (a * (v - 1) + 1) = 1 := by
  obtain ⟨k, hk⟩ := h
  have hb := supported_cross_bezout a w v k hk
  apply Int.gcd_eq_one_iff.mpr
  intro d hd1 hd2
  obtain ⟨q1, hq1⟩ := hd1
  obtain ⟨q2, hq2⟩ := hd2
  refine ⟨(1 - a * w + k * w ^ 2) * q1 - k * w ^ 2 * q2, ?_⟩
  calc
    1 = (1 - a * w + k * w ^ 2) * (a * w + 1) +
        (-(k * w ^ 2)) * (a * (v - 1) + 1) := hb.symm
    _ = d * ((1 - a * w + k * w ^ 2) * q1 -
        k * w ^ 2 * q2) := by rw [hq1, hq2]; ring

private theorem supported_gcd_prod_left {I : Type*} [DecidableEq I]
    (S : Finset I) (f : I → ℤ) (z : ℤ)
    (h : ∀ i ∈ S, Int.gcd (f i) z = 1) :
    Int.gcd (∏ i ∈ S, f i) z = 1 := by
  revert h
  induction S using Finset.induction_on with
  | empty => intro h; simp
  | @insert i S hi ih =>
    intro h
    rw [Finset.prod_insert hi,
      Int.gcd_mul_right_left_of_gcd_eq_one (h i (Finset.mem_insert_self i S))]
    exact ih (fun j hj => h j (Finset.mem_insert_of_mem hj))

private theorem supported_gcd_prod_right {I : Type*} [DecidableEq I]
    (S : Finset I) (f : I → ℤ) (z : ℤ)
    (h : ∀ i ∈ S, Int.gcd z (f i) = 1) :
    Int.gcd z (∏ i ∈ S, f i) = 1 := by
  rw [Int.gcd_comm]
  apply supported_gcd_prod_left
  intro i hi
  rw [Int.gcd_comm]
  exact h i hi

/-- The two products may use different finite index sets.  Empty products,
repeated integer values and zero or negative a are included. -/
theorem supported_cross_products_gcd
    {I J : Type*} [DecidableEq I] [DecidableEq J]
    (S : Finset I) (T : Finset J) (w : I → ℤ) (v : J → ℤ) (a : ℤ)
    (h : ∀ i ∈ S, ∀ j ∈ T, w i - v j + 1 ∣ a) :
    Int.gcd (∏ i ∈ S, (a * w i + 1))
      (∏ j ∈ T, (a * (v j - 1) + 1)) = 1 := by
  apply supported_gcd_prod_left
  intro i hi
  apply supported_gcd_prod_right
  intro j hj
  exact supported_cross_pair_gcd a (w i) (v j) (h i hi j hj)

/-- A single acquired common multiple suffices for the whole cross family.
It need not be the least common multiple, positive or nonzero. -/
theorem supported_cross_common_multiple_gcd
    {I J : Type*} [DecidableEq I] [DecidableEq J]
    (S : Finset I) (T : Finset J) (w : I → ℤ) (v : J → ℤ) (a L : ℤ)
    (hL : ∀ i ∈ S, ∀ j ∈ T, w i - v j + 1 ∣ L)
    (ha : L ∣ a) :
    Int.gcd (∏ i ∈ S, (a * w i + 1))
      (∏ j ∈ T, (a * (v j - 1) + 1)) = 1 :=
  supported_cross_products_gcd S T w v a
    (fun i hi j hj => (hL i hi j hj).trans ha)

/-- The literal same-index source products B=prod b_i and C=prod(b_i-a),
where b_i=a*w_i+1, have gcd one after the simultaneous common lift. -/
theorem supported_shifted_products_gcd
    {I : Type*} [DecidableEq I]
    (S : Finset I) (w : I → ℤ) (a L : ℤ)
    (hL : ∀ i ∈ S, ∀ j ∈ S, w i - w j + 1 ∣ L)
    (ha : L ∣ a) :
    Int.gcd (∏ i ∈ S, (a * w i + 1))
      (∏ j ∈ S, ((a * w j + 1) - a)) = 1 := by
  have he : ∀ j, (a * w j + 1) - a = a * (w j - 1) + 1 := by
    intro j
    ring
  simp_rw [he]
  exact supported_cross_common_multiple_gcd S S w w a L hL ha

/-- The computed extended-gcd coefficient gives the actual first congruence
T*B=-1 modulo C needed by the second CRT.  No inverse oracle is supplied. -/
theorem supported_shifted_product_inverse
    {I : Type*} [DecidableEq I]
    (S : Finset I) (w : I → ℤ) (a L : ℤ)
    (hL : ∀ i ∈ S, ∀ j ∈ S, w i - w j + 1 ∣ L)
    (ha : L ∣ a) :
    let B := ∏ i ∈ S, (a * w i + 1)
    let C := ∏ j ∈ S, ((a * w j + 1) - a)
    C ∣ (-Int.gcdA B C) * B + 1 := by
  dsimp only
  let B := ∏ i ∈ S, (a * w i + 1)
  let C := ∏ j ∈ S, ((a * w j + 1) - a)
  have hg : Int.gcd B C = 1 := supported_shifted_products_gcd S w a L hL ha
  have hb := Int.gcd_eq_gcd_ab B C
  rw [hg, Int.natCast_one] at hb
  change C ∣ (-Int.gcdA B C) * B + 1
  refine ⟨Int.gcdB B C, ?_⟩
  calc
    (-Int.gcdA B C) * B + 1 =
        (-Int.gcdA B C) * B + (B * Int.gcdA B C + C * Int.gcdB B C) := by rw [← hb]
    _ = C * Int.gcdB B C := by ring

#print axioms supported_cross_bezout
#print axioms supported_cross_pair_gcd
#print axioms supported_cross_products_gcd
#print axioms supported_cross_common_multiple_gcd
#print axioms supported_shifted_products_gcd
#print axioms supported_shifted_product_inverse

end SemiprimeDiscussion
