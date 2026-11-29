import Mathlib.LinearAlgebra.Prod
import Mathlib.Algebra.Module.LinearMap.End
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Basic.Finite.Prod

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The actual zero-row padding of a rectangular relation map.  The
Krylov vectors, shifted dependence and nonzero kernel vector are derived
here.  No minimal-polynomial algorithm or running-time bound is assumed
formalized. -/

section
variable {K V : Type*} [CommRing K] [AddCommGroup V] [Module K V]

def paddedRelationOperator (A : V × K →ₗ[K] V) : V × K →ₗ[K] V × K :=
  A.prod 0

def paddedRelationKrylov (A : V × K →ₗ[K] V) : ℕ → V × K
  | 0 => (0, 1)
  | n + 1 => paddedRelationOperator A (paddedRelationKrylov A n)

def paddedKrylovDependence (A : V × K →ₗ[K] V) (d : ℕ) : Prop :=
  ∃ c : ℕ → K, paddedRelationKrylov A d =
    ∑ i ∈ Finset.range d, c i • paddedRelationKrylov A i

def paddedKrylovKernelVector (A : V × K →ₗ[K] V) (n : ℕ) (c : ℕ → K) : V × K :=
  paddedRelationKrylov A n -
    ∑ i ∈ Finset.range n, c (i + 1) • paddedRelationKrylov A i

private theorem padded_krylov_last_succ (A : V × K →ₗ[K] V) (n : ℕ) :
    (paddedRelationKrylov A (n + 1)).2 = 0 := rfl

/-- The appended zero row makes the actual initial vector lie outside the image. -/
theorem padded_relation_seed_outside_range [Nontrivial K] (A : V × K →ₗ[K] V) :
    (0, 1) ∉ Set.range (paddedRelationOperator A) := by
  rintro ⟨x, hx⟩
  have h := congrArg Prod.snd hx
  change (0 : K) = 1 at h
  exact zero_ne_one h

/-- The recursively defined sequence is precisely the padded operator's powers. -/
theorem padded_krylov_eq_power (A : V × K →ₗ[K] V) (n : ℕ) :
    paddedRelationKrylov A n = (paddedRelationOperator A ^ n) (0, 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      rw [paddedRelationKrylov, ih, pow_succ']
      rfl

/-- An actual monic dependence has zero constant coefficient, by its last coordinate. -/
theorem padded_krylov_constant_zero (A : V × K →ₗ[K] V) (n : ℕ) (c : ℕ → K)
    (hc : paddedRelationKrylov A (n + 1) =
      ∑ i ∈ Finset.range (n + 1), c i • paddedRelationKrylov A i) : c 0 = 0 := by
  have h := congrArg (LinearMap.snd K V K) hc
  rw [Finset.sum_range_succ', map_add, map_sum] at h
  simpa [paddedRelationKrylov, paddedRelationOperator] using h.symm

/-- Shifting the first actual dependence gives a nonzero vector in the original kernel. -/
theorem padded_krylov_first_dependence_kernel (A : V × K →ₗ[K] V)
    (n : ℕ) (c : ℕ → K)
    (hc : paddedRelationKrylov A (n + 1) =
      ∑ i ∈ Finset.range (n + 1), c i • paddedRelationKrylov A i)
    (hfirst : ∀ d < n + 1, ¬paddedKrylovDependence A d) :
    c 0 = 0 ∧ paddedKrylovKernelVector A n c ≠ 0 ∧
      A (paddedKrylovKernelVector A n c) = 0 := by
  have h0 := padded_krylov_constant_zero A n c hc
  have hn : paddedKrylovKernelVector A n c ≠ 0 := by
    intro hz
    apply hfirst n (Nat.lt_succ_self n)
    exact ⟨fun i => c (i + 1), sub_eq_zero.mp hz⟩
  have hk : paddedRelationOperator A (paddedKrylovKernelVector A n c) = 0 := by
    unfold paddedKrylovKernelVector
    rw [map_sub, map_sum]
    simp only [map_smul]
    change paddedRelationKrylov A (n + 1) -
      (∑ i ∈ Finset.range n, c (i + 1) • paddedRelationKrylov A (i + 1)) = 0
    rw [hc, Finset.sum_range_succ']
    simp [h0]
  refine ⟨h0, hn, ?_⟩
  simpa [paddedRelationOperator] using congrArg Prod.fst hk

private theorem padded_krylov_dependence_of_repeat (A : V × K →ₗ[K] V)
    {i j : ℕ} (hij : i < j)
    (he : paddedRelationKrylov A i = paddedRelationKrylov A j) :
    paddedKrylovDependence A j := by
  classical
  refine ⟨fun r => if r = i then 1 else 0, ?_⟩
  have hs : (∑ r ∈ Finset.range j,
      (if r = i then (1 : K) else 0) • paddedRelationKrylov A r) =
      paddedRelationKrylov A i := by
    rw [Finset.sum_eq_single i]
    · simp
    · intro r _ hri
      simp [hri]
    · intro hi
      exact (hi (Finset.mem_range.mpr hij)).elim
  exact he.symm.trans hs.symm

/-- Finiteness gives an actual monic dependence by a repeated Krylov vector. -/
theorem padded_krylov_dependence_exists [Finite K] [Finite V]
    (A : V × K →ₗ[K] V) : ∃ d, paddedKrylovDependence A d := by
  obtain ⟨i, j, hne, he⟩ :=
    Finite.exists_ne_map_eq_of_infinite (paddedRelationKrylov A)
  rcases lt_or_gt_of_ne hne with hij | hji
  · exact ⟨j, padded_krylov_dependence_of_repeat A hij he⟩
  · exact ⟨i, padded_krylov_dependence_of_repeat A hji he.symm⟩

/-- Choose the least actual dependence and derive its concrete nonzero kernel vector.
The finite-orbit proof gives existence, not the sharp dimension or acquisition bound. -/
theorem padded_krylov_kernel_exists [Nontrivial K] [Finite K] [Finite V]
    (A : V × K →ₗ[K] V) :
    ∃ n c,
      paddedRelationKrylov A (n + 1) =
        (∑ i ∈ Finset.range (n + 1), c i • paddedRelationKrylov A i) ∧
      (∀ d < n + 1, ¬paddedKrylovDependence A d) ∧
      c 0 = 0 ∧ paddedKrylovKernelVector A n c ≠ 0 ∧
      A (paddedKrylovKernelVector A n c) = 0 := by
  classical
  let hex := padded_krylov_dependence_exists A
  have hd : paddedKrylovDependence A (Nat.find hex) := Nat.find_spec hex
  have hnz : Nat.find hex ≠ 0 := by
    intro hz
    obtain ⟨c, hc⟩ := hd
    rw [hz] at hc
    have h := congrArg Prod.snd hc
    simp [paddedRelationKrylov] at h
  obtain ⟨n, hn⟩ := Nat.exists_eq_succ_of_ne_zero hnz
  obtain ⟨c, hc⟩ := hd
  have hfirst : ∀ d < n + 1, ¬paddedKrylovDependence A d := by
    intro d hlt
    exact Nat.find_min hex (hn ▸ hlt)
  rw [hn] at hc
  exact ⟨n, c, hc, hfirst, padded_krylov_first_dependence_kernel A n c hc hfirst⟩

end

#print axioms padded_relation_seed_outside_range
#print axioms padded_krylov_eq_power
#print axioms padded_krylov_constant_zero
#print axioms padded_krylov_first_dependence_kernel
#print axioms padded_krylov_dependence_exists
#print axioms padded_krylov_kernel_exists

end SemiprimeDiscussion
