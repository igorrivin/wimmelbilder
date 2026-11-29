import Wimmelbilder.BinomialSelector.ProgressionPrefixBlocks
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual finite cofactor selection, grid evaluation and child-product
transfer. No aggregate-acquisition oracle or cost bound is supplied. -/

def finiteCofactorMoments {I R : Type*} [DecidableEq I] [CommSemiring R]
    (s : Finset I) (v alpha : I → R) : R × R :=
  (∑ i ∈ s, ∏ j ∈ s.erase i, v j,
   ∑ i ∈ s, alpha i * ∏ j ∈ s.erase i, v j)

theorem finiteCofactorMoments_at_zero {I R : Type*}
    [DecidableEq I] [CommSemiring R]
    (s : Finset I) (v alpha : I → R) (i0 : I)
    (hi0 : i0 ∈ s) (hz : v i0 = 0) :
    finiteCofactorMoments s v alpha =
      (∏ j ∈ s.erase i0, v j, alpha i0 * ∏ j ∈ s.erase i0, v j) := by
  have hother (i : I) (hne : i ≠ i0) : (∏ j ∈ s.erase i, v j) = 0 := by
    apply Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨Ne.symm hne, hi0⟩)
    exact hz
  apply Prod.ext
  · change (∑ i ∈ s, ∏ j ∈ s.erase i, v j) = _
    exact Finset.sum_eq_single i0 (fun i _ hne => hother i hne)
      (fun hnot => (hnot hi0).elim)
  · change (∑ i ∈ s, alpha i * ∏ j ∈ s.erase i, v j) = _
    exact Finset.sum_eq_single i0
      (fun i _ hne => by rw [hother i hne, mul_zero])
      (fun hnot => (hnot hi0).elim)

theorem finiteCofactorMoments_unique_zero {I R : Type*}
    [DecidableEq I] [CommSemiring R] [Nontrivial R] [NoZeroDivisors R]
    (s : Finset I) (v alpha : I → R) (i0 : I)
    (hi0 : i0 ∈ s) (hz : v i0 = 0)
    (hothers : ∀ j ∈ s, j ≠ i0 → v j ≠ 0) :
    (finiteCofactorMoments s v alpha).1 ≠ 0 ∧
      (finiteCofactorMoments s v alpha).2 =
        alpha i0 * (finiteCofactorMoments s v alpha).1 := by
  rw [finiteCofactorMoments_at_zero s v alpha i0 hi0 hz]
  constructor
  · apply Finset.prod_ne_zero_iff.mpr
    intro j hj
    exact hothers j (Finset.mem_erase.mp hj).2 (Finset.mem_erase.mp hj).1
  · rfl

def normalizedProgressionGrid {R : Type*} [CommRing R]
    (a : R) (u : Rˣ) (d : ℕ) (z : R) : R :=
  ∏ s ∈ Finset.range d, (z - (a + (s : R)) * (↑u⁻¹ : R))

theorem normalizedProgressionGrid_scaled {R : Type*} [CommRing R]
    (a : R) (u : Rˣ) (d : ℕ) (z : R) :
    (u : R) ^ d * normalizedProgressionGrid a u d z =
      (-1 : R) ^ d * progressionPrefix (a - (u : R) * z) 1 d := by
  have hf (s : ℕ) :
      (u : R) * (z - (a + (s : R)) * (↑u⁻¹ : R)) =
        (-1 : R) * (a - (u : R) * z + (s : R)) := by
    calc
      (u : R) * (z - (a + (s : R)) * (↑u⁻¹ : R)) =
          (u : R) * z - (a + (s : R)) * ((u : R) * (↑u⁻¹ : R)) := by ring
      _ = _ := by rw [Units.mul_inv]; ring
  calc
    (u : R) ^ d * normalizedProgressionGrid a u d z =
        ∏ s ∈ Finset.range d,
          (u : R) * (z - (a + (s : R)) * (↑u⁻¹ : R)) := by
      rw [Finset.prod_mul_distrib]
      simp [normalizedProgressionGrid]
    _ = ∏ s ∈ Finset.range d, (-1 : R) * (a - (u : R) * z + (s : R)) := by
      apply Finset.prod_congr rfl
      intro s _
      exact hf s
    _ = _ := by rw [Finset.prod_mul_distrib]; simp [progressionPrefix]

theorem normalizedProgressionGrid_zero_iff {R : Type*} [CommRing R]
    (a : R) (u : Rˣ) (d : ℕ) (z : R) :
    normalizedProgressionGrid a u d z = 0 ↔
      progressionPrefix (a - (u : R) * z) 1 d = 0 := by
  rw [← (u.isUnit.pow d).mul_right_eq_zero,
    normalizedProgressionGrid_scaled,
    (isUnit_neg_one.pow d).mul_right_eq_zero]

theorem normalized_grid_root_index {R : Type*} [CommRing R]
    (a : R) (u : Rˣ) {d : ℕ} (hu : (u : R) = (d : R)) (s j : ℕ) :
    (a + (s : R)) * (↑u⁻¹ : R) = -(j : R) ↔
      a + ((s + d * j : ℕ) : R) = 0 := by
  rw [Units.mul_inv_eq_iff_eq_mul, hu]
  constructor
  · intro h
    calc
      a + ((s + d * j : ℕ) : R) = (a + (s : R)) + (j : R) * (d : R) := by
        push_cast
        ring
      _ = 0 := by rw [h]; ring
  · intro h
    calc
      a + (s : R) = (a + ((s + d * j : ℕ) : R)) - (j : R) * (d : R) := by
        push_cast
        ring
      _ = -(j : R) * (d : R) := by rw [h]; ring

theorem progression_two_children_zero_parent {R : Type*} [CommRing R]
    [Nontrivial R] [NoZeroDivisors R]
    (a z : R) (d m : ℕ)
    (hleft : progressionPrefix (a - (d : R) * z) 1 d = 0)
    (hright : progressionPrefix z 1 m = 0) :
    progressionPrefix a 1 (d * m) = 0 := by
  simp only [progressionPrefix, one_mul] at hleft hright ⊢
  obtain ⟨s, hs, hs0⟩ := Finset.prod_eq_zero_iff.mp hleft
  obtain ⟨j, hj, hj0⟩ := Finset.prod_eq_zero_iff.mp hright
  have hslt : s < d := Finset.mem_range.mp hs
  have hjlt : j < m := Finset.mem_range.mp hj
  have hk : s + d * j < d * m := by
    calc
      s + d * j < d + d * j := Nat.add_lt_add_right hslt _
      _ = d * (j + 1) := by ring
      _ ≤ d * m := Nat.mul_le_mul_left d (Nat.succ_le_of_lt hjlt)
  apply Finset.prod_eq_zero (Finset.mem_range.mpr hk)
  calc
    a + ((s + d * j : ℕ) : R) =
        (a - (d : R) * z + (s : R)) + (d : R) * (z + (j : R)) := by
      push_cast
      ring
    _ = 0 := by rw [hs0, hj0]; simp

theorem progression_parent_nonzero_child {R : Type*} [CommRing R]
    [Nontrivial R] [NoZeroDivisors R]
    (a z : R) (d m : ℕ) (hparent : progressionPrefix a 1 (d * m) ≠ 0) :
    progressionPrefix (a - (d : R) * z) 1 d ≠ 0 ∨
      progressionPrefix z 1 m ≠ 0 := by
  by_cases hleft : progressionPrefix (a - (d : R) * z) 1 d = 0
  · right
    intro hright
    exact hparent (progression_two_children_zero_parent a z d m hleft hright)
  · exact Or.inl hleft

theorem progression_parent_nonzero_grid_or_child {R : Type*} [CommRing R]
    [Nontrivial R] [NoZeroDivisors R]
    (a z : R) (u : Rˣ) (d m : ℕ) (hu : (u : R) = (d : R))
    (hparent : progressionPrefix a 1 (d * m) ≠ 0) :
    normalizedProgressionGrid a u d z ≠ 0 ∨ progressionPrefix z 1 m ≠ 0 := by
  have h := progression_parent_nonzero_child a z d m hparent
  rw [← hu] at h
  rcases h with hleft | hright
  · left
    intro hz
    exact hleft ((normalizedProgressionGrid_zero_iff a u d z).mp hz)
  · exact Or.inr hright

#print axioms finiteCofactorMoments_at_zero
#print axioms finiteCofactorMoments_unique_zero
#print axioms normalizedProgressionGrid_scaled
#print axioms normalizedProgressionGrid_zero_iff
#print axioms normalized_grid_root_index
#print axioms progression_two_children_zero_parent
#print axioms progression_parent_nonzero_child
#print axioms progression_parent_nonzero_grid_or_child

end SemiprimeDiscussion
