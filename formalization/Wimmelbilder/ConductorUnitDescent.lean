import Wimmelbilder.PrincipalUnitFiltration
import Mathlib.Algebra.Ring.Subring.Defs
import Mathlib.Algebra.Group.Subgroup.Defs
import Mathlib.Data.Int.GCD

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual conductor descent. A literal principal-unit congruence is
raised into the conductor, including its inverse. The two acquired
powers are then combined by the computed integer Bezout coefficients.
No localization, order presentation, or target subgroup membership is
assumed as the conclusion. -/

section Ring
variable {R : Type*} [CommRing R]

/-- The actual ambient units whose values and inverse values both lie
in the specified subring. -/
def conductorUnitSubgroup (S : Subring R) : Subgroup Rˣ where
  carrier := {u | (u : R) ∈ S ∧ (↑u⁻¹ : R) ∈ S}
  one_mem' := by simp only [Set.mem_ofPred_eq, Units.val_one, inv_one]; exact ⟨S.one_mem, S.one_mem⟩
  mul_mem' := by
    intro u v hu hv
    constructor
    · exact S.mul_mem hu.1 hv.1
    · simpa only [mul_inv_rev, Units.val_mul] using S.mul_mem hv.2 hu.2
  inv_mem' := by
    intro u hu
    exact ⟨hu.2, by simpa only [inv_inv] using hu.1⟩

/-- A principal unit's inverse has an actual correction with the same
scalar; no inverse-closure property of the subring is assumed. -/
theorem conductor_principal_inverse (u : Rˣ) (q z : R)
    (hu : (u : R) = 1 + q * z) :
    (↑u⁻¹ : R) = 1 - q * (z * (↑u⁻¹ : R)) := by
  have hi : (1 + q * z) * (↑u⁻¹ : R) = 1 := by
    rw [← hu, Units.mul_inv]
  calc
    (↑u⁻¹ : R) = (1 + q * z) * (↑u⁻¹ : R) - q * (z * (↑u⁻¹ : R)) := by ring
    _ = 1 - q * (z * (↑u⁻¹ : R)) := by rw [hi]

/-- Conductor containment supplies both directions of unit membership
for an actual deep principal unit. -/
theorem conductor_deep_unit_mem (S : Subring R) (p h : ℕ)
    (hc : ∀ z : R, (p : R) ^ h * z ∈ S)
    (u : Rˣ) (z : R) (hu : (u : R) = 1 + (p : R) ^ h * z) :
    u ∈ conductorUnitSubgroup S := by
  constructor
  · rw [hu]
    exact S.add_mem S.one_mem (hc z)
  · rw [conductor_principal_inverse u ((p : R) ^ h) z hu]
    exact S.sub_mem S.one_mem (hc (z * (↑u⁻¹ : R)))

/-- Matching a subring unit modulo the base yields an actual power in
the subring unit group. Iterated principal-unit carries supply the power. -/
theorem conductor_matched_power_mem (S : Subring R) (p h : ℕ) (hh : 1 ≤ h)
    (hc : ∀ z : R, (p : R) ^ h * z ∈ S)
    (u r : Rˣ) (hr : r ∈ conductorUnitSubgroup S) (z : R)
    (hm : (↑(u * r⁻¹) : R) = 1 + (p : R) * z) :
    u ^ (p ^ (h - 1)) ∈ conductorUnitSubgroup S := by
  obtain ⟨w, hw⟩ := principal_iterated_power p z (h - 1)
  have he : h - 1 + 1 = h := by omega
  have hv : (↑((u * r⁻¹) ^ (p ^ (h - 1))) : R) = 1 + (p : R) ^ h * w := by
    change (↑(u * r⁻¹) : R) ^ (p ^ (h - 1)) = _
    rw [hm]
    simpa only [he] using hw
  have hd := conductor_deep_unit_mem S p h hc
    ((u * r⁻¹) ^ (p ^ (h - 1))) w hv
  have hp := (conductorUnitSubgroup S).mul_mem hd
    ((conductorUnitSubgroup S).pow_mem hr (p ^ (h - 1)))
  simpa only [mul_pow, inv_pow, mul_assoc, inv_mul_cancel, mul_one] using hp

end Ring

section Group
variable {G : Type*} [Group G]

/-- The extended-gcd coefficients explicitly reconstruct an element
from its two coprime natural powers. -/
theorem conductor_coprime_power_reconstruction (u : G) (m n : ℕ)
    (h : m.Coprime n) :
    (u ^ m) ^ (Nat.gcdA m n) * (u ^ n) ^ (Nat.gcdB m n) = u := by
  have hb : (m : ℤ) * Nat.gcdA m n + (n : ℤ) * Nat.gcdB m n = 1 := by
    rw [← Nat.gcd_eq_gcd_ab, h.gcd_eq_one]
    rfl
  rw [← zpow_natCast u m, ← zpow_natCast u n, ← zpow_mul, ← zpow_mul,
    ← zpow_add, hb, zpow_one]

/-- Subgroup closure and the computed reconstruction remove the
coprime-power obstruction, without assuming the sought membership. -/
theorem conductor_coprime_powers_mem (H : Subgroup G) (u : G) (m n : ℕ)
    (h : m.Coprime n) (hm : u ^ m ∈ H) (hn : u ^ n ∈ H) : u ∈ H := by
  rw [← conductor_coprime_power_reconstruction u m n h]
  exact H.mul_mem (H.zpow_mem hm (Nat.gcdA m n)) (H.zpow_mem hn (Nat.gcdB m n))

end Group

/-- Literal conductor containment and a residue match derive the first
power, then coprimality with the verified second power gives full descent. -/
theorem conductor_unit_descent {R : Type*} [CommRing R]
    (S : Subring R) (p h M : ℕ) (hh : 1 ≤ h) (hp : p.Coprime M)
    (hc : ∀ z : R, (p : R) ^ h * z ∈ S)
    (u r : Rˣ) (hr : r ∈ conductorUnitSubgroup S) (z : R)
    (hm : (↑(u * r⁻¹) : R) = 1 + (p : R) * z)
    (hM : u ^ M ∈ conductorUnitSubgroup S) :
    (u : R) ∈ S ∧ (↑u⁻¹ : R) ∈ S := by
  exact conductor_coprime_powers_mem (conductorUnitSubgroup S) u
    (p ^ (h - 1)) M (hp.pow_left (h - 1))
    (conductor_matched_power_mem S p h hh hc u r hr z hm) hM

#print axioms conductor_principal_inverse
#print axioms conductor_deep_unit_mem
#print axioms conductor_matched_power_mem
#print axioms conductor_coprime_power_reconstruction
#print axioms conductor_coprime_powers_mem
#print axioms conductor_unit_descent

end SemiprimeDiscussion
