import Mathlib.Data.Int.GCD
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-- An explicit certificate for affine edges whose label difference divides a. -/
theorem interleaved_affine_bezout {R : Type*} [CommRing R]
    (a h h' z : R) (ha : a = (h - h') * z) :
    (1 + z * h * h') * (a * h + 1) +
      (-(z * h ^ 2)) * (a * h' + 1) = 1 := by
  rw [ha]
  ring

/-- The desired edge gcd is derived from the actual divisibility witness. -/
theorem interleaved_affine_gcd (a h h' : ℤ) (ha : h - h' ∣ a) :
    Int.gcd (a * h + 1) (a * h' + 1) = 1 := by
  obtain ⟨z, hz⟩ := ha
  have hb := interleaved_affine_bezout a h h' z hz
  apply Int.gcd_eq_one_iff.mpr
  intro d hd1 hd2
  obtain ⟨q1, hq1⟩ := hd1
  obtain ⟨q2, hq2⟩ := hd2
  refine ⟨(1 + z * h * h') * q1 - z * h ^ 2 * q2, ?_⟩
  calc
    1 = (1 + z * h * h') * (a * h + 1) +
        (-(z * h ^ 2)) * (a * h' + 1) := hb.symm
    _ = d * ((1 + z * h * h') * q1 - z * h ^ 2 * q2) := by
      rw [hq1, hq2]
      ring

def interleavedEdge {I : Type*} (a : ℤ) (w : I → ℤ) (i j : I) : ℤ :=
  a * (w j - w i) + 1

/-- The source's actual common-multiple condition on distinct off-diagonal
positions. It assumes no edge gcd, positivity, or label injectivity. -/
def InterleavedSlopeDivisibility {I : Type*} (a : ℤ) (w : I → ℤ) : Prop :=
  ∀ i j h l, i ≠ j → h ≠ l → (i, j) ≠ (h, l) →
    (w j - w i) - (w l - w h) ∣ a

theorem interleaved_offdiagonal_gcd {I : Type*} (a : ℤ) (w : I → ℤ)
    (ha : InterleavedSlopeDivisibility a w)
    (i j h l : I) (hij : i ≠ j) (hhl : h ≠ l) (he : (i, j) ≠ (h, l)) :
    Int.gcd (interleavedEdge a w i j) (interleavedEdge a w h l) = 1 :=
  interleaved_affine_gcd a (w j - w i) (w l - w h) (ha i j h l hij hhl he)

private theorem interleaved_distinct_edge_gcd {I : Type*}
    (a : ℤ) (w : I → ℤ) (ha : InterleavedSlopeDivisibility a w)
    (i j h l : I) (he : (i, j) ≠ (h, l)) :
    Nat.gcd (interleavedEdge a w i j).natAbs
      (interleavedEdge a w h l).natAbs = 1 := by
  change Int.gcd (interleavedEdge a w i j) (interleavedEdge a w h l) = 1
  by_cases hij : i = j
  · subst j
    simp [interleavedEdge]
  by_cases hhl : h = l
  · subst l
    simp [interleavedEdge]
  exact interleaved_offdiagonal_gcd a w ha i j h l hij hhl he

private theorem interleaved_gcd_prod_left {I : Type*} [DecidableEq I]
    (S : Finset I) (f : I → ℕ) (z : ℕ)
    (h : ∀ i ∈ S, Nat.gcd (f i) z = 1) :
    Nat.gcd (∏ i ∈ S, f i) z = 1 := by
  revert h
  induction S using Finset.induction_on with
  | empty => intro h; simp
  | @insert i S hi ih =>
    intro h
    rw [Finset.prod_insert hi,
      Nat.gcd_mul_right_left_of_gcd_eq_one (h i (Finset.mem_insert_self i S))]
    exact ih (fun j hj => h j (Finset.mem_insert_of_mem hj))

private theorem interleaved_gcd_prod_right {I : Type*} [DecidableEq I]
    (S : Finset I) (f : I → ℕ) (z : ℕ)
    (h : ∀ i ∈ S, Nat.gcd z (f i) = 1) :
    Nat.gcd z (∏ i ∈ S, f i) = 1 := by
  rw [Nat.gcd_comm]
  apply interleaved_gcd_prod_left
  intro i hi
  rw [Nat.gcd_comm]
  exact h i hi

def interleavedRowModulus {I : Type*} [Fintype I]
    (a : ℤ) (w : I → ℤ) (i : I) : ℕ :=
  ∏ j, (interleavedEdge a w i j).natAbs

def interleavedColumnModulus {I : Type*} [Fintype I]
    (a : ℤ) (w : I → ℤ) (j : I) : ℕ :=
  ∏ i, (interleavedEdge a w i j).natAbs

/-- The actual absolute-product moduli have exactly their shared edge as
cross gcd, and distinct rows or distinct columns are coprime. -/
theorem interleaved_product_gcds {I : Type*} [Fintype I] [DecidableEq I]
    (a : ℤ) (w : I → ℤ) (ha : InterleavedSlopeDivisibility a w) :
    (∀ i h, i ≠ h → Nat.gcd (interleavedRowModulus a w i)
        (interleavedRowModulus a w h) = 1) ∧
    (∀ j l, j ≠ l → Nat.gcd (interleavedColumnModulus a w j)
        (interleavedColumnModulus a w l) = 1) ∧
    (∀ i j, Nat.gcd (interleavedRowModulus a w i)
        (interleavedColumnModulus a w j) = (interleavedEdge a w i j).natAbs) := by
  refine ⟨?_, ?_, ?_⟩
  · intro i h hih
    apply interleaved_gcd_prod_left
    intro j hj
    apply interleaved_gcd_prod_right
    intro l hl
    apply interleaved_distinct_edge_gcd a w ha
    intro he
    exact hih (congrArg Prod.fst he)
  · intro j l hjl
    apply interleaved_gcd_prod_left
    intro i hi
    apply interleaved_gcd_prod_right
    intro h hh
    apply interleaved_distinct_edge_gcd a w ha
    intro he
    exact hjl (congrArg Prod.snd he)
  · intro i j
    have hrem :
        Nat.gcd (∏ l ∈ Finset.univ.erase j, (interleavedEdge a w i l).natAbs)
          (∏ h ∈ Finset.univ.erase i, (interleavedEdge a w h j).natAbs) = 1 := by
      apply interleaved_gcd_prod_left
      intro l hl
      apply interleaved_gcd_prod_right
      intro h hh
      apply interleaved_distinct_edge_gcd a w ha
      intro he
      exact (Finset.mem_erase.mp hh).1 (congrArg Prod.fst he).symm
    have hr : interleavedRowModulus a w i = (interleavedEdge a w i j).natAbs *
        ∏ l ∈ Finset.univ.erase j, (interleavedEdge a w i l).natAbs :=
      (Finset.mul_prod_erase Finset.univ
        (fun l => (interleavedEdge a w i l).natAbs) (Finset.mem_univ j)).symm
    have hc : interleavedColumnModulus a w j = (interleavedEdge a w i j).natAbs *
        ∏ h ∈ Finset.univ.erase i, (interleavedEdge a w h j).natAbs :=
      (Finset.mul_prod_erase Finset.univ
        (fun h => (interleavedEdge a w h j).natAbs) (Finset.mem_univ i)).symm
    rw [hr, hc, Nat.gcd_mul_left, hrem, Nat.mul_one]

/-- All pairwise compatibility conditions for the literal row residues
-a*w_i and column residues -(a*w_j+1) are derived. This is not a CRT
existence oracle or an algorithmic complexity statement. -/
theorem interleaved_crt_compatibility {I : Type*} [Fintype I] [DecidableEq I]
    (a : ℤ) (w : I → ℤ) (ha : InterleavedSlopeDivisibility a w) :
    (∀ i h, (Nat.gcd (interleavedRowModulus a w i)
        (interleavedRowModulus a w h) : ℤ) ∣ (-a * w i) - (-a * w h)) ∧
    (∀ j l, (Nat.gcd (interleavedColumnModulus a w j)
        (interleavedColumnModulus a w l) : ℤ) ∣
          (-(a * w j + 1)) - (-(a * w l + 1))) ∧
    (∀ i j, (Nat.gcd (interleavedRowModulus a w i)
        (interleavedColumnModulus a w j) : ℤ) ∣
          (-a * w i) - (-(a * w j + 1))) := by
  obtain ⟨hr, hc, hcross⟩ := interleaved_product_gcds a w ha
  refine ⟨?_, ?_, ?_⟩
  · intro i h
    by_cases hi : i = h
    · subst h
      simp
    · rw [hr i h hi]
      simp
  · intro j l
    by_cases hj : j = l
    · subst l
      simp
    · rw [hc j l hj]
      simp
  · intro i j
    rw [hcross i j]
    have he : (-a * w i) - (-(a * w j + 1)) = interleavedEdge a w i j := by
      unfold interleavedEdge
      ring
    rw [he]
    exact Int.natAbs_dvd_self

#print axioms interleaved_affine_bezout
#print axioms interleaved_affine_gcd
#print axioms interleaved_offdiagonal_gcd
#print axioms interleaved_product_gcds
#print axioms interleaved_crt_compatibility

end SemiprimeDiscussion
