import Wimmelbilder.NormMarginCells
import Mathlib.Data.Finset.Card
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- One actual factor strictly above one and all other factors at least
64 give the literal strict product bound, including a singleton. -/
theorem component_good_product_gap {I : Type*} [DecidableEq I]
    (s : Finset I) (f : I → K) (i : I) (hi : i ∈ s)
    (hfirst : 1 < f i) (hother : ∀ j ∈ s, j ≠ i → 64 ≤ f j) :
    (64 : K) ^ (s.card - 1) < ∏ j ∈ s, f j := by
  have hlower : (64 : K) ^ (s.card - 1) ≤ ∏ j ∈ s.erase i, f j := by
    calc
      _ = ∏ _j ∈ s.erase i, (64 : K) := by simp [Finset.card_erase_of_mem hi]
      _ ≤ ∏ j ∈ s.erase i, f j := by
        apply Finset.prod_le_prod₀
        · intro j hj
          norm_num
        · intro j hj
          exact hother j (Finset.mem_of_mem_erase hj) (Finset.ne_of_mem_erase hj)
  have hpos : 0 < ∏ j ∈ s.erase i, f j :=
    lt_of_lt_of_le (pow_pos (by norm_num : (0 : K) < 64) _) hlower
  calc
    _ ≤ ∏ j ∈ s.erase i, f j := hlower
    _ < f i * ∏ j ∈ s.erase i, f j := by
      simpa only [one_mul] using mul_lt_mul_of_pos_right hfirst hpos
    _ = ∏ j ∈ s, f j := Finset.mul_prod_erase s f hi

/-- Scaling the actual unit product by four derives a small exceptional
factor. The desired proximity or an aggregate product bound is not a
premise. The factors need not be assumed nonnegative: failure of the
conclusion already forces all exceptional scaled factors to be at least
one, while the good-factor guards force their positivity. -/
theorem component_unit_product_small_factor {I J : Type*} [DecidableEq I]
    (good : Finset I) (bad : Finset J) (f : I → K) (g : J → K)
    (i : I) (hi : i ∈ good)
    (hfirst : 1 < 4 * f i)
    (hother : ∀ j ∈ good, j ≠ i → 64 ≤ 4 * f j)
    (hcount : bad.card + 3 ≤ 2 * good.card)
    (hunit : (∏ j ∈ good, f j) * (∏ j ∈ bad, g j) = 1) :
    ∃ j ∈ bad, 4 * g j < 1 := by
  classical
  by_contra hnone
  have hb : ∀ j ∈ bad, 1 ≤ 4 * g j := by
    intro j hj
    by_contra hbad
    exact hnone ⟨j, hj, lt_of_not_ge hbad⟩
  have hbprod : (1 : K) ≤ ∏ j ∈ bad, 4 * g j := by
    calc
      _ = ∏ _j ∈ bad, (1 : K) := by simp
      _ ≤ ∏ j ∈ bad, 4 * g j := by
        apply Finset.prod_le_prod₀
        · intro j hj
          norm_num
        · exact hb
  have hg := component_good_product_gap good (fun j => 4 * f j) i hi hfirst hother
  have hgpos : 0 < ∏ j ∈ good, 4 * f j :=
    (pow_pos (by norm_num : (0 : K) < 64) _).trans hg
  have hscaled : (∏ j ∈ good, 4 * f j) * (∏ j ∈ bad, 4 * g j) =
      (4 : K) ^ (good.card + bad.card) := by
    calc
      _ = ((4 : K) ^ good.card * ∏ j ∈ good, f j) *
          ((4 : K) ^ bad.card * ∏ j ∈ bad, g j) := by
        simp only [Finset.prod_mul_distrib, Finset.prod_const]
      _ = (4 : K) ^ (good.card + bad.card) *
          ((∏ j ∈ good, f j) * (∏ j ∈ bad, g j)) := by
        rw [pow_add]
        ring
      _ = _ := by rw [hunit, mul_one]
  have hexponent : good.card + bad.card ≤ 3 * (good.card - 1) := by omega
  have hpowers : (4 : K) ^ (good.card + bad.card) ≤ 64 ^ (good.card - 1) := by
    calc
      _ ≤ (4 : K) ^ (3 * (good.card - 1)) :=
        pow_le_pow_right₀ (by norm_num : (1 : K) ≤ 4) hexponent
      _ = _ := by rw [pow_mul]; norm_num
  have hmore : (∏ j ∈ good, 4 * f j) ≤
      (∏ j ∈ good, 4 * f j) * (∏ j ∈ bad, 4 * g j) := by
    simpa only [mul_one] using mul_le_mul_of_nonneg_left hbprod hgpos.le
  have hlt := (hpowers.trans_lt hg).trans_le hmore
  rw [hscaled] at hlt
  exact (lt_irrefl _) hlt

/-- The literal squared distance from an integer on the real axis to a
two-coordinate point. This needs no square-root or complex-number API. -/
def componentSquaredDistance (a : ℤ) (z : K × K) : K :=
  ((a : K) - z.1) ^ 2 + z.2 ^ 2

/-- An actual open half-unit disk contains at most one integer. Both
coordinates of the squared distance participate in the derived gap. -/
theorem component_integer_disk_unique (z : K × K) (a b : ℤ)
    (ha : 4 * componentSquaredDistance a z < 1)
    (hb : 4 * componentSquaredDistance b z < 1) : a = b := by
  unfold componentSquaredDistance at ha hb
  have hsmall : ((a : K) - (b : K)) ^ 2 < 1 := by
    nlinarith [sq_nonneg z.2, sq_nonneg ((a : K) + (b : K) - 2 * z.1)]
  by_contra hne
  have hgap : (1 : K) ≤ |((a - b : ℤ) : K)| := by
    exact_mod_cast Int.one_le_abs (sub_ne_zero.mpr hne)
  rw [Int.cast_sub] at hgap
  have hlarge : (1 : K) ≤ ((a : K) - (b : K)) ^ 2 := by
    nlinarith [sq_abs ((a : K) - (b : K)),
      sq_nonneg (|((a : K) - (b : K))| - 1)]
  exact (not_lt_of_ge hlarge) hsmall

/-- For actual finite squared-distance products equal to one, the good
factor guards and the count gap derive a bound on integer targets. The
proof first derives a nearby exceptional point for every target, then
uses the integer disk uniqueness to construct an injection. -/
theorem component_unit_target_card {I J : Type*} [DecidableEq I]
    (targets : Finset ℤ) (good : Finset I) (bad : Finset J)
    (goodPoint : I → K × K) (badPoint : J → K × K)
    (hcount : bad.card + 3 ≤ 2 * good.card)
    (hunit : ∀ a ∈ targets,
      (∏ i ∈ good, componentSquaredDistance a (goodPoint i)) *
        (∏ j ∈ bad, componentSquaredDistance a (badPoint j)) = 1)
    (hgood : ∀ a ∈ targets, ∃ i ∈ good,
      1 < 4 * componentSquaredDistance a (goodPoint i) ∧
      ∀ j ∈ good, j ≠ i → 64 ≤ 4 * componentSquaredDistance a (goodPoint j)) :
    targets.card ≤ bad.card := by
  classical
  have hcover : ∀ a ∈ targets, ∃ j ∈ bad,
      4 * componentSquaredDistance a (badPoint j) < 1 := by
    intro a ha
    obtain ⟨i, hi, hfirst, hother⟩ := hgood a ha
    exact component_unit_product_small_factor good bad
      (fun i => componentSquaredDistance a (goodPoint i))
      (fun j => componentSquaredDistance a (badPoint j))
      i hi hfirst hother hcount (hunit a ha)
  let pick : targets → bad := fun a =>
    ⟨Classical.choose (hcover a.val a.property),
      (Classical.choose_spec (hcover a.val a.property)).1⟩
  have hclose (a : targets) :
      4 * componentSquaredDistance a.val (badPoint (pick a).val) < 1 :=
    (Classical.choose_spec (hcover a.val a.property)).2
  apply Finset.card_le_card_of_injective (f := pick)
  intro a b he
  apply Subtype.ext
  apply component_integer_disk_unique (badPoint (pick a).val) a.val b.val (hclose a)
  rw [he]
  exact hclose b

end OrderedField

#print axioms component_good_product_gap
#print axioms component_unit_product_small_factor
#print axioms component_integer_disk_unique
#print axioms component_unit_target_card

end SemiprimeDiscussion
