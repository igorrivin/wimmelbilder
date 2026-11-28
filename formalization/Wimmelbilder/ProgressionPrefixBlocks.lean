import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact finite-product dataflow for shared prefixes of one progression.
No factor, step, or block value is assumed invertible or nonzero. -/

def progressionPrefix {R : Type*} [CommSemiring R]
    (r D : R) (k : ℕ) : R :=
  ∏ j ∈ Finset.range k, (r + D * (j : R))

theorem progressionPrefix_zero {R : Type*} [CommSemiring R] (r D : R) :
    progressionPrefix r D 0 = 1 := by
  simp [progressionPrefix]

theorem progressionPrefix_split {R : Type*} [CommSemiring R]
    (r D : R) (k s : ℕ) :
    progressionPrefix r D (k + s) =
      progressionPrefix r D k * progressionPrefix (r + D * (k : R)) D s := by
  unfold progressionPrefix
  rw [Finset.prod_range_add]
  congr 1
  apply Finset.prod_congr rfl
  intro j _
  push_cast
  ring

theorem progressionPrefix_full_blocks {R : Type*} [CommSemiring R]
    (r D : R) (ell q : ℕ) :
    progressionPrefix r D (ell * q) =
      ∏ t ∈ Finset.range q,
        progressionPrefix (r + D * ((ell * t : ℕ) : R)) D ell := by
  induction q with
  | zero => simp [progressionPrefix]
  | succ q ih =>
    rw [Nat.mul_succ, progressionPrefix_split, ih, Finset.prod_range_succ]

theorem progressionPrefix_block_tail {R : Type*} [CommSemiring R]
    (r D : R) (ell k : ℕ) :
    progressionPrefix r D k =
      (∏ t ∈ Finset.range (k / ell),
        progressionPrefix (r + D * ((ell * t : ℕ) : R)) D ell) *
      progressionPrefix (r + D * ((ell * (k / ell) : ℕ) : R)) D (k % ell) := by
  calc
    progressionPrefix r D k =
        progressionPrefix r D (ell * (k / ell) + k % ell) := by
      rw [Nat.div_add_mod]
    _ = _ := by rw [progressionPrefix_split, progressionPrefix_full_blocks]

theorem progressionPrefix_residue_blocks {R : Type*} [CommSemiring R]
    (r D : R) (d m : ℕ) :
    progressionPrefix r D (d * m) =
      ∏ s ∈ Finset.range d,
        progressionPrefix (r + D * (s : R)) (D * (d : R)) m := by
  rw [progressionPrefix_full_blocks]
  simp only [progressionPrefix]
  have hswap (f : ℕ → ℕ → R) (m : ℕ) :
      (∏ t ∈ Finset.range m, ∏ s ∈ Finset.range d, f t s) =
        ∏ s ∈ Finset.range d, ∏ t ∈ Finset.range m, f t s := by
    induction m with
    | zero => simp
    | succ m ih => simp only [Finset.prod_range_succ, ih, Finset.prod_mul_distrib]
  rw [hswap]
  apply Finset.prod_congr rfl
  intro s _
  apply Finset.prod_congr rfl
  intro t _
  push_cast
  ring

theorem progressionPrefix_residue_tail {R : Type*} [CommSemiring R]
    (r D : R) (d L : ℕ) :
    progressionPrefix r D L =
      (∏ s ∈ Finset.range d,
        progressionPrefix (r + D * (s : R)) (D * (d : R)) (L / d)) *
      progressionPrefix (r + D * ((d * (L / d) : ℕ) : R)) D (L % d) := by
  calc
    progressionPrefix r D L =
        progressionPrefix r D (d * (L / d) + L % d) := by
      rw [Nat.div_add_mod]
    _ = _ := by rw [progressionPrefix_split, progressionPrefix_residue_blocks]

theorem progressionPrefix_overlap {R : Type*} [CommSemiring R]
    (r D : R) (k s : ℕ) :
    progressionPrefix (r + D * (s : R)) D k * progressionPrefix r D s =
      progressionPrefix r D k * progressionPrefix (r + D * (k : R)) D s := by
  rw [mul_comm (progressionPrefix (r + D * (s : R)) D k),
    ← progressionPrefix_split, Nat.add_comm s k, progressionPrefix_split]

theorem progressionPrefix_zero_persists {R : Type*} [CommSemiring R]
    (r D : R) {k s : ℕ} (hks : k ≤ s)
    (hz : progressionPrefix r D k = 0) :
    progressionPrefix r D s = 0 := by
  calc
    progressionPrefix r D s = progressionPrefix r D (k + (s - k)) := by
      rw [Nat.add_sub_of_le hks]
    _ = 0 := by rw [progressionPrefix_split, hz, zero_mul]

#print axioms progressionPrefix_zero
#print axioms progressionPrefix_split
#print axioms progressionPrefix_full_blocks
#print axioms progressionPrefix_block_tail
#print axioms progressionPrefix_residue_blocks
#print axioms progressionPrefix_residue_tail
#print axioms progressionPrefix_overlap
#print axioms progressionPrefix_zero_persists

end SemiprimeDiscussion
