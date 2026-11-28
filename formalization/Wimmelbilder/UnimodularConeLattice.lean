import Mathlib.Algebra.Module.Equiv.Basic
import Mathlib.Data.Rat.Floor
import Wimmelbilder.SingleCarryLattice

/-!
Actual lattice coordinates for a rational-apex unimodular cone.  The supplied
rational and integer linear equivalences commute with the integer embedding.
The lattice-point description is derived from these maps and rational ceilings;
no generating-function or cone-decomposition identity is assumed.
-/

namespace Wimmelbilder

def coneIntCast {ι : Type*} (z : ι → ℤ) : ι → ℚ := fun i => z i

def coneNatCast {ι : Type*} (n : ι → ℕ) : ι → ℤ := fun i => n i

noncomputable def coneCeil {ι : Type*} (v : ι → ℚ) : ι → ℤ :=
  fun i => ⌈v i⌉

def rationalApexCone {ι : Type*}
    (V : (ι → ℚ) ≃ₗ[ℚ] (ι → ℚ)) (v x : ι → ℚ) : Prop :=
  ∃ t : ι → ℚ, (∀ i, 0 ≤ t i) ∧ x = v + V t

theorem cone_int_cast_add {ι : Type*} (z w : ι → ℤ) :
    coneIntCast (z + w) = coneIntCast z + coneIntCast w := by
  funext i
  simp [coneIntCast]

theorem rational_le_integer_iff_natural_offset (a : ℚ) (z : ℤ) :
    a ≤ (z : ℚ) ↔ ∃ n : ℕ, z = ⌈a⌉ + (n : ℤ) := by
  rw [← Int.ceil_le]
  constructor
  · intro h
    refine ⟨(z - ⌈a⌉).toNat, ?_⟩
    rw [Int.toNat_of_nonneg (by omega : 0 ≤ z - ⌈a⌉)]
    omega
  · rintro ⟨n, rfl⟩
    omega

theorem cone_coordinate_ceiling_iff {ι : Type*} (v : ι → ℚ) (z : ι → ℤ) :
    (∀ i, v i ≤ (z i : ℚ)) ↔
      ∃ n : ι → ℕ, z = coneCeil v + coneNatCast n := by
  constructor
  · intro h
    refine ⟨fun i => (z i - ⌈v i⌉).toNat, ?_⟩
    funext i
    have hi : ⌈v i⌉ ≤ z i := Int.ceil_le.mpr (h i)
    simp only [Pi.add_apply, coneCeil, coneNatCast]
    rw [Int.toNat_of_nonneg (by omega : 0 ≤ z i - ⌈v i⌉)]
    omega
  · rintro ⟨n, rfl⟩ i
    exact (rational_le_integer_iff_natural_offset (v i)
      (coneCeil v i + coneNatCast n i)).mpr ⟨n i, rfl⟩

section Coordinates

variable {ι : Type*}
variable (VQ : (ι → ℚ) ≃ₗ[ℚ] (ι → ℚ))
variable (VZ : (ι → ℤ) ≃ₗ[ℤ] (ι → ℤ))
variable (hcast : ∀ z, VQ (coneIntCast z) = coneIntCast (VZ z))

include hcast in
theorem unimodular_inverse_cast (z : ι → ℤ) :
    VQ.symm (coneIntCast z) = coneIntCast (VZ.symm z) := by
  apply VQ.injective
  rw [VQ.apply_symm_apply, hcast, VZ.apply_symm_apply]

theorem rational_apex_cone_iff_coordinates (v x : ι → ℚ) :
    rationalApexCone VQ v x ↔ ∀ i, VQ.symm v i ≤ VQ.symm x i := by
  constructor
  · rintro ⟨t, ht, rfl⟩ i
    simp only [map_add, VQ.symm_apply_apply, Pi.add_apply]
    exact le_add_of_nonneg_right (ht i)
  · intro h
    refine ⟨VQ.symm x - VQ.symm v, ?_, ?_⟩
    · intro i
      exact sub_nonneg.mpr (h i)
    · simp only [map_sub, VQ.apply_symm_apply]
      exact (add_sub_cancel_left v x).symm.trans (add_sub_assoc v x v)

include hcast in
theorem unimodular_cone_integer_coordinates (v : ι → ℚ) (z : ι → ℤ) :
    rationalApexCone VQ v (coneIntCast z) ↔
      ∀ i, VQ.symm v i ≤ (VZ.symm z i : ℚ) := by
  rw [rational_apex_cone_iff_coordinates,
    unimodular_inverse_cast VQ VZ hcast]
  rfl

include hcast in
theorem unimodular_cone_lattice_iff (v : ι → ℚ) (z : ι → ℤ) :
    rationalApexCone VQ v (coneIntCast z) ↔
      ∃ n : ι → ℕ,
        z = VZ (coneCeil (VQ.symm v)) + VZ (coneNatCast n) := by
  rw [unimodular_cone_integer_coordinates VQ VZ hcast,
    cone_coordinate_ceiling_iff]
  constructor
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    have := congrArg VZ hn
    simpa only [VZ.apply_symm_apply, map_add] using this
  · rintro ⟨n, rfl⟩
    exact ⟨n, by simp only [map_add, VZ.symm_apply_apply]⟩

include hcast in
theorem unimodular_cone_lattice_set (v : ι → ℚ) :
    {z : ι → ℤ | rationalApexCone VQ v (coneIntCast z)} =
      Set.range (fun n : ι → ℕ =>
        VZ (coneCeil (VQ.symm v)) + VZ (coneNatCast n)) := by
  ext z
  rw [Set.mem_ofPred_eq, unimodular_cone_lattice_iff VQ VZ hcast]
  simp only [Set.mem_range, eq_comm]

theorem unimodular_natural_offset_unique (v : ι → ℚ) (n m : ι → ℕ)
    (h : VZ (coneCeil (VQ.symm v)) + VZ (coneNatCast n) =
      VZ (coneCeil (VQ.symm v)) + VZ (coneNatCast m)) : n = m := by
  have hz : coneNatCast n = coneNatCast m := VZ.injective (add_left_cancel h)
  funext i
  have hi := congrFun hz i
  exact Int.ofNat_inj.mp hi

include hcast in
theorem unimodular_cone_unique_lattice_offset (v : ι → ℚ) (z : ι → ℤ) :
    rationalApexCone VQ v (coneIntCast z) ↔
      ∃! n : ι → ℕ,
        z = VZ (coneCeil (VQ.symm v)) + VZ (coneNatCast n) := by
  constructor
  · intro h
    obtain ⟨n, hn⟩ := (unimodular_cone_lattice_iff VQ VZ hcast v z).mp h
    refine ⟨n, hn, ?_⟩
    intro m hm
    exact unimodular_natural_offset_unique VQ VZ v m n (hm.symm.trans hn)
  · rintro ⟨n, hn, _⟩
    exact (unimodular_cone_lattice_iff VQ VZ hcast v z).mpr ⟨n, hn⟩

include hcast in
theorem unimodular_cone_numerator_cast (v : ι → ℚ) :
    coneIntCast (VZ (coneCeil (VQ.symm v))) =
      VQ (coneIntCast (coneCeil (VQ.symm v))) :=
  (hcast _).symm

include hcast in
theorem unimodular_cone_two_apex_translation (v w : ι → ℚ) (z : ι → ℤ) :
    rationalApexCone VQ v (coneIntCast z) ↔
      rationalApexCone VQ w
        (coneIntCast (z + VZ (coneCeil (VQ.symm w)) -
          VZ (coneCeil (VQ.symm v)))) := by
  rw [unimodular_cone_lattice_iff VQ VZ hcast,
    unimodular_cone_lattice_iff VQ VZ hcast]
  constructor
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    rw [hn]
    funext i
    simp only [Pi.add_apply, Pi.sub_apply]
    omega
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    funext i
    have hi := congrFun hn i
    simp only [Pi.add_apply, Pi.sub_apply] at hi ⊢
    omega

end Coordinates
end Wimmelbilder

#print axioms Wimmelbilder.rational_le_integer_iff_natural_offset
#print axioms Wimmelbilder.cone_coordinate_ceiling_iff
#print axioms Wimmelbilder.unimodular_inverse_cast
#print axioms Wimmelbilder.rational_apex_cone_iff_coordinates
#print axioms Wimmelbilder.unimodular_cone_integer_coordinates
#print axioms Wimmelbilder.unimodular_cone_lattice_iff
#print axioms Wimmelbilder.unimodular_cone_lattice_set
#print axioms Wimmelbilder.unimodular_natural_offset_unique
#print axioms Wimmelbilder.unimodular_cone_unique_lattice_offset
#print axioms Wimmelbilder.unimodular_cone_numerator_cast
#print axioms Wimmelbilder.unimodular_cone_two_apex_translation
