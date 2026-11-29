import Wimmelbilder.CollisionFiber
import Mathlib.Tactic.Linarith
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

open scoped Pointwise
set_option autoImplicit false

/-! Literal translation fibers of finite supports. The ring-to-support
identification, the quotient-trie algorithm and its probability law are
ordinary arguments; they are not hypotheses hidden in a cardinal bound. -/

section Group
variable {G : Type*} [Group G]

def supportTranslationStabilizer (S : Set G) : Subgroup G where
  carrier := {g | ∀ x, x * g ∈ S ↔ x ∈ S}
  one_mem' := by simp
  mul_mem' := by
    intro g h hg hh x
    have hh' : x * (g * h) ∈ S ↔ x * g ∈ S := by
      simpa only [mul_assoc] using hh (x * g)
    exact hh'.trans (hg x)
  inv_mem' := by
    intro g hg x
    simpa only [mul_assoc, inv_mul_cancel, mul_one] using (hg (x * g⁻¹)).symm

def supportTranslationMatches (S T : Set G) (g : G) : Prop :=
  ∀ x, x * g ∈ T ↔ x ∈ S

/-- One actual matching translation identifies the whole matching fiber
with the source support's stabilizer. No equality of counts is supplied. -/
def supportTranslationFiberEquiv (S T : Set G) (b : G)
    (hb : supportTranslationMatches S T b) :
    {g : G // supportTranslationMatches S T g} ≃
      supportTranslationStabilizer S where
  toFun g := ⟨g.val * b⁻¹, by
    intro x
    have hb' : x * g.val ∈ T ↔ x * (g.val * b⁻¹) ∈ S := by
      simpa only [mul_assoc, inv_mul_cancel, mul_one] using hb (x * (g.val * b⁻¹))
    exact hb'.symm.trans (g.property x)⟩
  invFun h := ⟨h.val * b, by
    intro x
    have hb' : x * (h.val * b) ∈ T ↔ x * h.val ∈ S := by
      simpa only [mul_assoc] using hb (x * h.val)
    exact hb'.trans (h.property x)⟩
  left_inv g := by
    apply Subtype.ext
    simp only [mul_assoc, inv_mul_cancel, mul_one]
  right_inv h := by
    apply Subtype.ext
    simp only [mul_assoc, mul_inv_cancel, mul_one]

theorem support_translation_fiber_card (S T : Set G) (b : G)
    (hb : supportTranslationMatches S T b) :
    Nat.card {g : G // supportTranslationMatches S T g} =
      Nat.card (supportTranslationStabilizer S) :=
  Nat.card_congr (supportTranslationFiberEquiv S T b hb)

/-- A support is a union of cosets of its actual stabilizer; its
cardinality is therefore divisible by that subgroup's cardinality. -/
theorem support_stabilizer_card_dvd (S : Set G) :
    Nat.card (supportTranslationStabilizer S) ∣ Nat.card S := by
  let H := supportTranslationStabilizer S
  have hset : S * (H : Set G) = S := by
    ext x
    constructor
    · intro hx
      obtain ⟨s, hs, h, hh, rfl⟩ := Set.mem_mul.mp hx
      exact (hh s).mpr hs
    · intro hx
      exact Set.mem_mul.mpr ⟨x, hx, 1, H.one_mem, mul_one x⟩
  have hc := H.card_mul_eq_card_subgroup_mul_card_quotient S
  rw [hset] at hc
  exact ⟨_, hc⟩

theorem support_stabilizer_ne_top (S : Set G)
    (hne : S.Nonempty) (hproper : S ≠ Set.univ) :
    supportTranslationStabilizer S ≠ ⊤ := by
  intro hall
  apply hproper
  apply Set.eq_univ_iff_forall.mpr
  intro x
  obtain ⟨a, ha⟩ := hne
  have hg : a⁻¹ * x ∈ supportTranslationStabilizer S := by rw [hall]; trivial
  have hx := (hg a).mpr ha
  simpa only [← mul_assoc, mul_inv_cancel, one_mul] using hx

/-- A nonempty proper support has at most half the group's translations
in its stabilizer. This is an actual subgroup count, not an assumed rate. -/
theorem support_stabilizer_twice_card_le [Finite G] (S : Set G)
    (hne : S.Nonempty) (hproper : S ≠ Set.univ) :
    2 * Nat.card (supportTranslationStabilizer S) ≤ Nat.card G := by
  let H := supportTranslationStabilizer S
  have htop : H ≠ ⊤ := support_stabilizer_ne_top S hne hproper
  have hlt : Nat.card H < Nat.card G := by
    by_contra h
    have hbij := Function.Injective.bijective_of_nat_card_le
      (f := fun h : H => (h : G)) Subtype.val_injective (le_of_not_gt h)
    apply htop
    apply top_unique
    intro x hx
    obtain ⟨y, hy⟩ := hbij.surjective x
    simpa only [hy] using y.property
  obtain ⟨m, hm⟩ := H.card_subgroup_dvd_card
  have hm2 : 2 ≤ m := by
    by_contra h
    have hcases : m = 0 ∨ m = 1 := by omega
    rcases hcases with hzero | hone
    · simp only [hzero, mul_zero] at hm
      omega
    · simp only [hone, mul_one] at hm
      omega
  have hmul := Nat.mul_le_mul_left (Nat.card H) hm2
  nlinarith

/-- If a matching translation exists, at most half of all translations
match a nonempty proper support. Uniform sampling is interpreted outside
this finite theorem. -/
theorem support_translation_twice_card_le [Finite G] (S T : Set G)
    (hne : S.Nonempty) (hproper : S ≠ Set.univ) (b : G)
    (hb : supportTranslationMatches S T b) :
    2 * Nat.card {g : G // supportTranslationMatches S T g} ≤ Nat.card G := by
  rw [support_translation_fiber_card S T b hb]
  exact support_stabilizer_twice_card_le S hne hproper

end Group

#print axioms support_translation_fiber_card
#print axioms support_stabilizer_card_dvd
#print axioms support_stabilizer_ne_top
#print axioms support_stabilizer_twice_card_le
#print axioms support_translation_twice_card_le

end SemiprimeDiscussion
