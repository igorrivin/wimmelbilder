import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Exact separation and offset-cell preservation for bounded products.
The product is literally the cast of a nonzero integer. The factor gap
is derived from that integrality and the supplied upper bounds. The
quadratic evaluation/error identities are actual arithmetic statements.
No concavity, root-isolation algorithm or integer-hull enumeration is
asserted by this module. -/

section OrderedField
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- A nonzero integral product has absolute value at least one. -/
theorem normMargin_integral_product_gap {I : Type*} (s : Finset I)
    (f : I → K) (z : ℤ) (hz : z ≠ 0) (hprod : ∏ i ∈ s, f i = (z : K)) :
    1 ≤ |∏ i ∈ s, f i| := by
  rw [hprod]
  exact_mod_cast Int.one_le_abs hz

/-- Bounding every other factor gives the literal reciprocal-power gap.
This applies to a singleton as well as to higher-degree norm products. -/
theorem normMargin_factor_gap {I : Type*} [DecidableEq I]
    (s : Finset I) (f : I → K) (M : K) (hM : 0 < M)
    (hbound : ∀ i ∈ s, |f i| ≤ M) (z : ℤ) (hz : z ≠ 0)
    (hprod : ∏ i ∈ s, f i = (z : K)) (i : I) (hi : i ∈ s) :
    1 / M ^ (s.card - 1) ≤ |f i| := by
  have hother : (∏ j ∈ s.erase i, |f j|) ≤ M ^ (s.card - 1) := by
    calc
      _ ≤ ∏ _j ∈ s.erase i, M := by
        apply Finset.prod_le_prod₀
        · intro j hj
          exact abs_nonneg _
        · intro j hj
          exact hbound j (Finset.mem_of_mem_erase hj)
      _ = M ^ (s.card - 1) := by simp [Finset.card_erase_of_mem hi]
  have hsplit : |∏ j ∈ s, f j| = |f i| * ∏ j ∈ s.erase i, |f j| := by
    rw [Finset.abs_prod]
    exact (Finset.mul_prod_erase s (fun j => |f j|) hi).symm
  have hgap := normMargin_integral_product_gap s f z hz hprod
  rw [hsplit] at hgap
  have htotal : 1 ≤ |f i| * M ^ (s.card - 1) :=
    hgap.trans (mul_le_mul_of_nonneg_left hother (abs_nonneg _))
  exact (div_le_iff₀ (pow_pos hM _)).mpr htotal

/-- The affine factor occurring in the norm of a monic quadratic. -/
def normMarginQuadratic (x B C : K) : K := x ^ 2 + B * x + C

/-- A public root and coefficient box supplies an explicit factor bound. -/
theorem normMargin_quadratic_bound (x B C R M : K)
    (hx : |x| ≤ R) (hB : |B| ≤ M) (hC : |C| ≤ M) :
    |normMarginQuadratic x B C| ≤ R ^ 2 + M * R + M := by
  have hR : 0 ≤ R := (abs_nonneg x).trans hx
  have hM : 0 ≤ M := (abs_nonneg B).trans hB
  have hx2 : |x ^ 2| ≤ R ^ 2 := by
    rw [abs_pow]
    nlinarith [abs_nonneg x]
  have hBx : |B * x| ≤ M * R := by
    rw [abs_mul]
    exact mul_le_mul hB hx (abs_nonneg x) hM
  calc
    |normMarginQuadratic x B C| ≤ |x ^ 2 + B * x| + |C| := abs_add_le _ _
    _ ≤ (|x ^ 2| + |B * x|) + |C| :=
      add_le_add (abs_add_le _ _) le_rfl
    _ ≤ R ^ 2 + M * R + M := by linarith

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- The actual approximation defect factors without involving C. -/
theorem normMargin_quadratic_difference (x q B C : K) :
    normMarginQuadratic q B C - normMarginQuadratic x B C =
      (q - x) * (q + x + B) := by
  unfold normMarginQuadratic
  ring

/-- Root approximation gives a uniform error on the full coefficient box. -/
theorem normMargin_quadratic_approximation (x q B C R M ε : K)
    (hx : |x| ≤ R) (hB : |B| ≤ M) (herr : |q - x| ≤ ε) :
    |normMarginQuadratic q B C - normMarginQuadratic x B C| ≤
      ε * (2 * R + ε + M) := by
  have hε : 0 ≤ ε := (abs_nonneg _).trans herr
  have hq : |q| ≤ ε + R := by
    calc
      |q| = |(q - x) + x| := by congr 1; ring
      _ ≤ |q - x| + |x| := abs_add_le _ _
      _ ≤ ε + R := add_le_add herr hx
  have hs : |q + x + B| ≤ 2 * R + ε + M := by
    calc
      |q + x + B| ≤ |q + x| + |B| := abs_add_le _ _
      _ ≤ (|q| + |x|) + |B| := add_le_add (abs_add_le _ _) le_rfl
      _ ≤ 2 * R + ε + M := by linarith
  rw [normMargin_quadratic_difference, abs_mul]
  exact mul_le_mul herr hs (abs_nonneg _) hε

/-- A quarter-gap approximation retains every true nonzero lattice factor
strictly outside the half-gap strip. -/
theorem normMargin_retains_gap (x y δ : K) (hδ : 0 < δ)
    (hgap : δ ≤ |x|) (herr : |y - x| ≤ δ / 4) :
    δ / 2 < |y| := by
  have htri : |x| ≤ |y| + |y - x| := by
    calc
      |x| = |y - (y - x)| := by congr 1; ring
      _ ≤ |y| + |y - x| := abs_sub _ _
  linarith

/-- Each positive offset halfspace lies wholly in its true positive cell. -/
theorem normMargin_positive_cell (x y δ : K) (hδ : 0 < δ)
    (herr : |y - x| ≤ δ / 4) (hy : δ / 2 ≤ y) :
    0 < x ∧ δ / 4 ≤ x := by
  have he := (abs_le.mp herr).2
  constructor <;> linarith

/-- The negative offset halfspace lies wholly in its true negative cell. -/
theorem normMargin_negative_cell (x y δ : K) (hδ : 0 < δ)
    (herr : |y - x| ≤ δ / 4) (hy : y ≤ -(δ / 2)) :
    x < 0 ∧ x ≤ -(δ / 4) := by
  have he := (abs_le.mp herr).1
  constructor <;> linarith

/-- Exact zeros cannot enter either retained offset halfspace. -/
theorem normMargin_excludes_zero (y δ : K) (hδ : 0 < δ)
    (herr : |y - 0| ≤ δ / 4) : |y| < δ / 2 := by
  simp only [sub_zero] at herr
  linarith

/-- The concrete finite retained region is the union of the two offset
halfspaces for every factor; no sign-pattern cardinality is assumed. -/
def normMarginRetained {I : Type*} (s : Finset I) (δ : K) (approx : I → K) : Prop :=
  ∀ i ∈ s, δ / 2 ≤ approx i ∨ approx i ≤ -(δ / 2)

/-- Every nonzero integral product with the stated uniform approximation
is retained by the actual offset region. -/
theorem normMargin_integral_product_retained {I : Type*} [DecidableEq I]
    (s : Finset I) (f approx : I → K) (M : K) (hM : 0 < M)
    (hbound : ∀ i ∈ s, |f i| ≤ M) (z : ℤ) (hz : z ≠ 0)
    (hprod : ∏ i ∈ s, f i = (z : K))
    (herr : ∀ i ∈ s, |approx i - f i| ≤ (1 / M ^ (s.card - 1)) / 4) :
    normMarginRetained s (1 / M ^ (s.card - 1)) approx := by
  intro i hi
  have hδ : (0 : K) < 1 / M ^ (s.card - 1) := one_div_pos.mpr (pow_pos hM _)
  have hg := normMargin_factor_gap s f M hM hbound z hz hprod i hi
  have ha := normMargin_retains_gap (f i) (approx i) _ hδ hg (herr i hi)
  rcases le_or_gt 0 (approx i) with hp | hn
  · left
    simpa only [abs_of_nonneg hp] using ha.le
  · right
    rw [abs_of_neg hn] at ha
    linarith

/-- Retention excludes every actual zero factor, hence the whole product
is nonzero. This does not need the integrality premise. -/
theorem normMargin_retained_product_ne_zero {I : Type*}
    (s : Finset I) (f approx : I → K) (δ : K) (hδ : 0 < δ)
    (herr : ∀ i ∈ s, |approx i - f i| ≤ δ / 4)
    (hret : normMarginRetained s δ approx) : ∏ i ∈ s, f i ≠ 0 := by
  apply Finset.prod_ne_zero_iff.mpr
  intro i hi
  rcases hret i hi with hp | hn
  · exact ne_of_gt (normMargin_positive_cell (f i) (approx i) δ hδ (herr i hi) hp).1
  · exact ne_of_lt (normMargin_negative_cell (f i) (approx i) δ hδ (herr i hi) hn).1

end OrderedField

#print axioms normMargin_integral_product_gap
#print axioms normMargin_factor_gap
#print axioms normMargin_quadratic_bound
#print axioms normMargin_quadratic_difference
#print axioms normMargin_quadratic_approximation
#print axioms normMargin_retains_gap
#print axioms normMargin_positive_cell
#print axioms normMargin_negative_cell
#print axioms normMargin_excludes_zero
#print axioms normMargin_integral_product_retained
#print axioms normMargin_retained_product_ne_zero

end SemiprimeDiscussion
