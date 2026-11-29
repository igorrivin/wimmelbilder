import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The actual pointwise error of a finite product of approximate masks. -/
theorem finite_mask_product_error (q : ℕ) (f g : ℕ → K) (δ : K)
    (hδ : 0 ≤ δ) (hf : ∀ j < q, |f j| ≤ 1)
    (he : ∀ j < q, |g j - f j| ≤ δ) :
    |(∏ j ∈ Finset.range q, g j) - ∏ j ∈ Finset.range q, f j| ≤
      δ * ∑ j ∈ Finset.range q, (1 + δ) ^ j := by
  induction q with
  | zero => simp
  | succ q ih =>
    have hg : |g q| ≤ 1 + δ := by
      calc
        |g q| = |f q + (g q - f q)| := by congr 1; ring
        _ ≤ |f q| + |g q - f q| := abs_add_le _ _
        _ ≤ 1 + δ := add_le_add (hf q (Nat.lt_succ_self q))
          (he q (Nat.lt_succ_self q))
    have hpf : |∏ j ∈ Finset.range q, f j| ≤ 1 := by
      rw [Finset.abs_prod]
      simpa using Finset.prod_le_prod₀ (fun j _ => abs_nonneg (f j))
        (fun j hj => hf j (Nat.lt_trans (Finset.mem_range.mp hj) (Nat.lt_succ_self q)))
    have hi := ih (fun j hj => hf j (Nat.lt_succ_of_lt hj))
      (fun j hj => he j (Nat.lt_succ_of_lt hj))
    rw [Finset.prod_range_succ, Finset.prod_range_succ]
    calc
      _ = |((∏ j ∈ Finset.range q, g j) - ∏ j ∈ Finset.range q, f j) * g q +
          (∏ j ∈ Finset.range q, f j) * (g q - f q)| := by congr 1; ring
      _ ≤ |((∏ j ∈ Finset.range q, g j) - ∏ j ∈ Finset.range q, f j) * g q| +
          |(∏ j ∈ Finset.range q, f j) * (g q - f q)| := abs_add_le _ _
      _ ≤ (δ * ∑ j ∈ Finset.range q, (1 + δ) ^ j) * (1 + δ) + δ := by
        rw [abs_mul, abs_mul]
        exact add_le_add (mul_le_mul hi hg (abs_nonneg _) (mul_nonneg hδ
          (Finset.sum_nonneg (fun _ _ => pow_nonneg (by linarith) _))))
          (by simpa using (mul_le_mul hpf (he q (Nat.lt_succ_self q))
            (abs_nonneg _) (by norm_num : (0 : K) ≤ 1)))
      _ = δ * ∑ j ∈ Finset.range (q + 1), (1 + δ) ^ j := by
        have hs : (∑ j ∈ Finset.range q, (1 + δ) ^ j) * (1 + δ) + 1 =
            ∑ j ∈ Finset.range (q + 1), (1 + δ) ^ j := by
          rw [Finset.sum_range_succ']
          simp only [pow_zero, pow_succ, Finset.sum_mul]
        calc
          _ = δ * ((∑ j ∈ Finset.range q, (1 + δ) ^ j) * (1 + δ) + 1) := by ring
          _ = _ := congrArg (δ * ·) hs

/-- The sharp elementary uniform bound, including the empty product. -/
theorem finite_mask_product_error_uniform (q : ℕ) (f g : ℕ → K) (δ : K)
    (hδ : 0 ≤ δ) (hf : ∀ j < q, |f j| ≤ 1)
    (he : ∀ j < q, |g j - f j| ≤ δ) :
    |(∏ j ∈ Finset.range q, g j) - ∏ j ∈ Finset.range q, f j| ≤
      (q : K) * δ * (1 + δ) ^ (q - 1) := by
  have hs : (∑ j ∈ Finset.range q, (1 + δ) ^ j) ≤
      (q : K) * (1 + δ) ^ (q - 1) := by
    calc
      _ ≤ ∑ _j ∈ Finset.range q, (1 + δ) ^ (q - 1) := by
        apply Finset.sum_le_sum
        intro j hj
        exact pow_le_pow_right₀ (by linarith) (Nat.le_sub_one_of_lt (Finset.mem_range.mp hj))
      _ = _ := by simp
  calc
    _ ≤ δ * ∑ j ∈ Finset.range q, (1 + δ) ^ j :=
      finite_mask_product_error q f g δ hδ hf he
    _ ≤ δ * ((q : K) * (1 + δ) ^ (q - 1)) := mul_le_mul_of_nonneg_left hs hδ
    _ = _ := by ring

variable {I X Y : Type*} [Fintype I] [Fintype X] [Fintype Y]

/-- The approximate marginal's actual finite L1 mass retains the true mass. -/
theorem finite_mask_mass (f g : I → K) :
    (∑ i : I, |g i|) ≤ (∑ i : I, |f i|) + ∑ i : I, |g i - f i| := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  calc
    |g i| = |f i + (g i - f i)| := by congr 1; ring
    _ ≤ _ := abs_add_le _ _

/-- Separable coordinate masks retain their actual marginal masses. -/
theorem finite_box_mass (gx : X → K) (gy : Y → K) :
    (∑ x : X, ∑ y : Y, |gx x * gy y|) =
      (∑ x : X, |gx x|) * ∑ y : Y, |gy y| := by
  simp_rw [abs_mul, ← Finset.mul_sum]
  rw [Finset.sum_mul]

/-- Actual coordinate-box error, before any coarse cardinality bound. -/
theorem finite_box_error (fx gx : X → K) (fy gy : Y → K) :
    (∑ x : X, ∑ y : Y, |gx x * gy y - fx x * fy y|) ≤
      (∑ x : X, |gx x - fx x|) * (∑ y : Y, |gy y|) +
      (∑ x : X, |fx x|) * (∑ y : Y, |gy y - fy y|) := by
  calc
    _ ≤ ∑ x : X, ∑ y : Y,
        (|gx x - fx x| * |gy y| + |fx x| * |gy y - fy y|) := by
      apply Finset.sum_le_sum
      intro x _
      apply Finset.sum_le_sum
      intro y _
      calc
        _ = |(gx x - fx x) * gy y + fx x * (gy y - fy y)| := by congr 1; ring
        _ ≤ _ := by simpa only [abs_mul] using
          (abs_add_le ((gx x - fx x) * gy y) (fx x * (gy y - fy y)))
    _ = _ := by simp only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_mul]

/-- Nonnegative weights retain every occurrence and every fiber multiplicity.
The facet error is derived from the original finite products. -/
theorem finite_weighted_box_facets (q : ℕ) (w box approxBox : I → K)
    (f g : ℕ → I → K) (δ : K) (hw : ∀ i, 0 ≤ w i) (hδ : 0 ≤ δ)
    (hf : ∀ j < q, ∀ i, |f j i| ≤ 1)
    (he : ∀ j < q, ∀ i, |g j i - f j i| ≤ δ) :
    (∑ i : I, w i * |approxBox i * (∏ j ∈ Finset.range q, g j i) -
      box i * (∏ j ∈ Finset.range q, f j i)|) ≤
      (∑ i : I, w i * |approxBox i - box i|) +
      ((q : K) * δ * (1 + δ) ^ (q - 1)) * ∑ i : I, w i * |approxBox i| := by
  have hi (i : I) :
      |approxBox i * (∏ j ∈ Finset.range q, g j i) -
        box i * (∏ j ∈ Finset.range q, f j i)| ≤
      |approxBox i - box i| +
        ((q : K) * δ * (1 + δ) ^ (q - 1)) * |approxBox i| := by
    have hpf : |∏ j ∈ Finset.range q, f j i| ≤ 1 := by
      rw [Finset.abs_prod]
      simpa using Finset.prod_le_prod₀ (fun j _ => abs_nonneg (f j i))
        (fun j hj => hf j (Finset.mem_range.mp hj) i)
    have hprod := finite_mask_product_error_uniform q (fun j => f j i)
      (fun j => g j i) δ hδ (fun j hj => hf j hj i) (fun j hj => he j hj i)
    calc
      _ = |(approxBox i - box i) * (∏ j ∈ Finset.range q, f j i) +
          ((∏ j ∈ Finset.range q, g j i) - ∏ j ∈ Finset.range q, f j i) * approxBox i| := by
        congr 1; ring
      _ ≤ |(approxBox i - box i) * (∏ j ∈ Finset.range q, f j i)| +
          |((∏ j ∈ Finset.range q, g j i) - ∏ j ∈ Finset.range q, f j i) * approxBox i| := abs_add_le _ _
      _ ≤ _ := by
        rw [abs_mul, abs_mul]
        exact add_le_add (by simpa using mul_le_mul_of_nonneg_left hpf (abs_nonneg _))
          (mul_le_mul_of_nonneg_right hprod (abs_nonneg _))
  calc
    _ ≤ ∑ i : I, w i * (|approxBox i - box i| +
        ((q : K) * δ * (1 + δ) ^ (q - 1)) * |approxBox i|) :=
      Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (hi i) (hw i))
    _ = _ := by simp only [mul_add, Finset.sum_add_distrib, Finset.mul_sum]; congr 1
                apply Finset.sum_congr rfl; intro i _; ring

/-- The coordinate-box/facet bound used by the Gaussian mask construction.
Its hypotheses are marginal errors and masses, never a supplied product error. -/
theorem finite_coordinate_box_facets (q : ℕ) (fx gx : X → K) (fy gy : Y → K)
    (f g : ℕ → X × Y → K) (δ Rx Ry : K) (hδ : 0 ≤ δ)
    (hRx : (∑ x : X, |fx x|) ≤ Rx) (hRy : (∑ y : Y, |fy y|) ≤ Ry)
    (hex : (∑ x : X, |gx x - fx x|) ≤ δ)
    (hey : (∑ y : Y, |gy y - fy y|) ≤ δ)
    (hf : ∀ j < q, ∀ i, |f j i| ≤ 1)
    (he : ∀ j < q, ∀ i, |g j i - f j i| ≤ δ) :
    (∑ x : X, ∑ y : Y,
      |(gx x * gy y) * (∏ j ∈ Finset.range q, g j (x, y)) -
        (fx x * fy y) * (∏ j ∈ Finset.range q, f j (x, y))|) ≤
      δ * (Rx + Ry + δ) +
        ((q : K) * δ * (1 + δ) ^ (q - 1)) * (Rx + δ) * (Ry + δ) := by
  have hx0 : 0 ≤ Rx := (Finset.sum_nonneg (fun _ _ => abs_nonneg _)).trans hRx
  have hy0 : 0 ≤ Ry := (Finset.sum_nonneg (fun _ _ => abs_nonneg _)).trans hRy
  have hgx : (∑ x : X, |gx x|) ≤ Rx + δ :=
    (finite_mask_mass fx gx).trans (add_le_add hRx hex)
  have hgy : (∑ y : Y, |gy y|) ≤ Ry + δ :=
    (finite_mask_mass fy gy).trans (add_le_add hRy hey)
  have hbox : (∑ x : X, ∑ y : Y, |gx x * gy y - fx x * fy y|) ≤
      δ * (Rx + Ry + δ) := by
    calc
      _ ≤ (∑ x : X, |gx x - fx x|) * (∑ y : Y, |gy y|) +
          (∑ x : X, |fx x|) * (∑ y : Y, |gy y - fy y|) :=
        finite_box_error fx gx fy gy
      _ ≤ δ * (Ry + δ) + Rx * δ :=
        add_le_add (mul_le_mul hex hgy (Finset.sum_nonneg (fun _ _ => abs_nonneg _)) hδ)
          (mul_le_mul hRx hey (Finset.sum_nonneg (fun _ _ => abs_nonneg _)) hx0)
      _ = _ := by ring
  have hmass : (∑ x : X, ∑ y : Y, |gx x * gy y|) ≤ (Rx + δ) * (Ry + δ) := by
    rw [finite_box_mass]
    exact mul_le_mul hgx hgy (Finset.sum_nonneg (fun _ _ => abs_nonneg _))
      (add_nonneg hx0 hδ)
  have hfac0 : 0 ≤ (q : K) * δ * (1 + δ) ^ (q - 1) :=
    mul_nonneg (mul_nonneg (Nat.cast_nonneg _) hδ) (pow_nonneg (by linarith) _)
  have hw := finite_weighted_box_facets q (fun _ : X × Y => (1 : K))
    (fun i => fx i.1 * fy i.2) (fun i => gx i.1 * gy i.2) f g δ
    (fun _ => by norm_num) hδ hf he
  simp only [Fintype.sum_prod_type, one_mul] at hw
  calc
    _ ≤ (∑ x : X, ∑ y : Y, |gx x * gy y - fx x * fy y|) +
        ((q : K) * δ * (1 + δ) ^ (q - 1)) * ∑ x : X, ∑ y : Y, |gx x * gy y| := hw
    _ ≤ δ * (Rx + Ry + δ) +
        ((q : K) * δ * (1 + δ) ^ (q - 1)) * ((Rx + δ) * (Ry + δ)) :=
      add_le_add hbox (mul_le_mul_of_nonneg_left hmass hfac0)
    _ = _ := by ring

end

#print axioms finite_mask_product_error
#print axioms finite_mask_product_error_uniform
#print axioms finite_mask_mass
#print axioms finite_box_mass
#print axioms finite_box_error
#print axioms finite_weighted_box_facets
#print axioms finite_coordinate_box_facets

end SemiprimeDiscussion
