import Wimmelbilder.OddMaskAlignment
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Constructive first-moment decoding for actual finite masks of dyadic
units. Odd cardinality derives the moment's invertibility; no supplied
inverse-exponent or moment-unit certificate is required. Succinct atom
counting, scale-catalogue enumeration and all costs remain separate. -/

def unitMaskFirstMoment {R : Type*} [CommRing R] (A : Finset Rˣ) : R :=
  ∑ x ∈ A, (x : R)

/-- Scaling is an injective action on the actual finite mask, so summing
its image loses no terms. -/
theorem unit_mask_first_moment_transport {R : Type*} [CommRing R]
    [DecidableEq Rˣ] (A : Finset Rˣ) (c : Rˣ) :
    unitMaskFirstMoment (A.image (fun x => c * x)) =
      (c : R) * unitMaskFirstMoment A := by
  unfold unitMaskFirstMoment
  calc
    (∑ x ∈ A.image (fun x => c * x), (x : R)) =
        ∑ x ∈ A, ((c * x : Rˣ) : R) := by
      apply Finset.sum_image
      intro x _ y _ h
      exact mul_left_cancel h
    _ = (c : R) * ∑ x ∈ A, (x : R) := by
      simp only [Units.val_mul, Finset.mul_sum]

/-- The sum of actual odd natural values has the parity of the number
of terms. In particular this is not an assumed parity of the moment. -/
theorem odd_value_sum_mod_two {I : Type*} [DecidableEq I]
    (A : Finset I) (value : I → ℕ) (hodd : ∀ x ∈ A, value x % 2 = 1) :
    (∑ x ∈ A, value x) % 2 = A.card % 2 := by
  induction A using Finset.induction_on with
  | empty => simp
  | @insert x A hx ih =>
      have ha := hodd x (Finset.mem_insert_self _ _)
      have hs := ih (fun y hy => hodd y (Finset.mem_insert_of_mem hy))
      rw [Finset.sum_insert hx, Finset.card_insert_of_notMem hx]
      rw [Nat.add_mod, ha, hs]
      omega

def dyadicMaskNaturalMoment (n : ℕ) (A : Finset (ZMod (2 ^ n))ˣ) : ℕ :=
  ∑ x ∈ A, (x : ZMod (2 ^ n)).val

/-- Every actual unit modulo a positive power of two has an odd
canonical representative. -/
theorem dyadic_unit_value_odd (n : ℕ) (hn : 0 < n)
    (x : (ZMod (2 ^ n))ˣ) : Odd (x : ZMod (2 ^ n)).val := by
  apply Nat.coprime_two_right.mp
  exact (Nat.coprime_pow_right_iff hn _ _).mp (ZMod.val_coe_unit_coprime x)

theorem dyadic_mask_natural_moment_odd (n : ℕ) (hn : 0 < n)
    (A : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) :
    Odd (dyadicMaskNaturalMoment n A) := by
  apply Nat.odd_iff.mpr
  rw [dyadicMaskNaturalMoment,
    odd_value_sum_mod_two A (fun x => (x : ZMod (2 ^ n)).val)
      (fun x _ => Nat.odd_iff.mp (dyadic_unit_value_odd n hn x))]
  exact Nat.odd_iff.mp hA

theorem dyadic_mask_natural_moment_coprime (n : ℕ) (hn : 0 < n)
    (A : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) :
    Nat.Coprime (dyadicMaskNaturalMoment n A) (2 ^ n) := by
  exact (dyadic_mask_natural_moment_odd n hn A hA).coprime_two_right.pow_right n

theorem dyadic_mask_natural_moment_cast (n : ℕ)
    (A : Finset (ZMod (2 ^ n))ˣ) :
    (dyadicMaskNaturalMoment n A : ZMod (2 ^ n)) = unitMaskFirstMoment A := by
  simp [dyadicMaskNaturalMoment, unitMaskFirstMoment]

/-- The unit is constructed from the actual finite sum and its proved
coprimality, rather than supplied as an extra certificate. -/
def dyadicMaskMomentUnit (n : ℕ) (hn : 0 < n)
    (A : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) : (ZMod (2 ^ n))ˣ :=
  ZMod.unitOfCoprime (dyadicMaskNaturalMoment n A)
    (dyadic_mask_natural_moment_coprime n hn A hA)

theorem dyadic_mask_moment_unit_value (n : ℕ) (hn : 0 < n)
    (A : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) :
    (dyadicMaskMomentUnit n hn A hA : ZMod (2 ^ n)) = unitMaskFirstMoment A := by
  exact dyadic_mask_natural_moment_cast n A

def oddMomentScaleCandidate (n : ℕ) (hn : 0 < n)
    (A B : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) (hB : Odd B.card) :
    (ZMod (2 ^ n))ˣ :=
  dyadicMaskMomentUnit n hn B hB * (dyadicMaskMomentUnit n hn A hA)⁻¹

/-- An actual alignment equals the one scale computed from the two
first moments. This derives the scale identity from the finite image. -/
theorem odd_moment_alignment_decoder (n : ℕ) (hn : 0 < n)
    (A B : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) (hB : Odd B.card)
    (c : (ZMod (2 ^ n))ˣ) (hAlign : A.image (fun x => c * x) = B) :
    c = oddMomentScaleCandidate n hn A B hA hB := by
  have hm : c * dyadicMaskMomentUnit n hn A hA = dyadicMaskMomentUnit n hn B hB := by
    apply Units.ext
    simp only [Units.val_mul, dyadic_mask_moment_unit_value]
    rw [← hAlign, unit_mask_first_moment_transport]
  unfold oddMomentScaleCandidate
  rw [← hm]
  simp [mul_assoc]

theorem odd_moment_alignment_unique (n : ℕ) (hn : 0 < n)
    (A B : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) (hB : Odd B.card)
    (c d : (ZMod (2 ^ n))ˣ)
    (hc : A.image (fun x => c * x) = B)
    (hd : A.image (fun x => d * x) = B) : c = d :=
  (odd_moment_alignment_decoder n hn A B hA hB c hc).trans
    (odd_moment_alignment_decoder n hn A B hA hB d hd).symm

/-- Moment equality is only a candidate generator. Existence is equivalent
to the explicit candidate passing the actual full image-equality test. -/
theorem odd_moment_alignment_exists_iff (n : ℕ) (hn : 0 < n)
    (A B : Finset (ZMod (2 ^ n))ˣ) (hA : Odd A.card) (hB : Odd B.card) :
    (∃ c : (ZMod (2 ^ n))ˣ, A.image (fun x => c * x) = B) ↔
      A.image (fun x => oddMomentScaleCandidate n hn A B hA hB * x) = B := by
  constructor
  · rintro ⟨c, hc⟩
    have he := odd_moment_alignment_decoder n hn A B hA hB c hc
    simpa only [← he] using hc
  · intro hc
    exact ⟨oddMomentScaleCandidate n hn A B hA hB, hc⟩

/-- The extra-coordinate counting construction for physical odd points.
Its members are exactly (u,v) with u in the supplied set and 0≤v≤2u. -/
def oddPhysicalMomentWitnesses (A : Finset ℕ) : Finset (Σ _ : ℕ, ℕ) :=
  A.sigma (fun u => Finset.range (2 * u + 1))

theorem odd_physical_moment_witness_mem (A : Finset ℕ) (u v : ℕ) :
    (⟨u, v⟩ : Σ _ : ℕ, ℕ) ∈ oddPhysicalMomentWitnesses A ↔
      u ∈ A ∧ v ≤ 2 * u := by
  simp [oddPhysicalMomentWitnesses]

theorem odd_physical_moment_witness_card (A : Finset ℕ) :
    (oddPhysicalMomentWitnesses A).card = ∑ u ∈ A, (2 * u + 1) := by
  simp [oddPhysicalMomentWitnesses, Finset.card_sigma]

#print axioms unit_mask_first_moment_transport
#print axioms odd_value_sum_mod_two
#print axioms dyadic_unit_value_odd
#print axioms dyadic_mask_natural_moment_odd
#print axioms dyadic_mask_natural_moment_coprime
#print axioms dyadic_mask_natural_moment_cast
#print axioms dyadic_mask_moment_unit_value
#print axioms odd_moment_alignment_decoder
#print axioms odd_moment_alignment_unique
#print axioms odd_moment_alignment_exists_iff
#print axioms odd_physical_moment_witness_mem
#print axioms odd_physical_moment_witness_card

end SemiprimeDiscussion
