import Wimmelbilder.SingleCarryLattice
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

namespace SemiprimeDiscussion

set_option autoImplicit false
attribute [local instance] Classical.propDecidable

/-! Actual finite modular-band counting via the graph of the canonical
quotient tuple. No lattice-point counting algorithm or complexity result
is assumed by, or follows merely from, this finite equivalence. -/

/-- A canonical natural band forces the actual Euclidean quotient. -/
theorem nat_canonical_band_quotient_iff (P z L U q : ℕ)
    (hP : 0 < P) (hU : U ≤ P) :
    (P * q + L ≤ z ∧ z < P * q + U) ↔
      q = z / P ∧ L ≤ z % P ∧ z % P < U := by
  have hd := Nat.mod_add_div z P
  constructor
  · intro hz
    have hlo : q ≤ z / P := (Nat.le_div_iff_mul_le hP).mpr (by nlinarith [hz.1])
    have hhi : z / P < q + 1 := (Nat.div_lt_iff_lt_mul hP).mpr (by nlinarith [hz.2])
    have hq : q = z / P := by omega
    subst q
    exact ⟨rfl, by omega, by omega⟩
  · rintro ⟨rfl, hlo, hhi⟩
    constructor <;> omega

/-- Canonical x and offset bound the quotient by a+1, even when the
numerical multiplier is large. No enumeration of its values is needed here. -/
theorem canonical_affine_quotient_bound (P a b : ℕ) (x : Fin P)
    (hP : 0 < P) (hb : b < P) :
    (a * x.val + b) / P < a + 1 := by
  apply (Nat.div_lt_iff_lt_mul hP).mpr
  have hx := x.isLt
  nlinarith

/-- Even an unrestricted integer quotient in a canonical band is the
nonnegative natural quotient. Thus negative or out-of-box integer solutions
cannot be omitted by the finite-coordinate representation. -/
theorem integer_band_forces_natural_quotient (P z L U : ℕ) (q : ℤ)
    (hP : 0 < P) (hU : U ≤ P)
    (hband : (P : ℤ) * q + L ≤ z ∧ (z : ℤ) < (P : ℤ) * q + U) :
    q = ((z / P : ℕ) : ℤ) := by
  have hPz : (0 : ℤ) < P := by exact_mod_cast hP
  have hUz : (U : ℤ) ≤ P := by exact_mod_cast hU
  have hLz : (0 : ℤ) ≤ L := by exact_mod_cast (Nat.zero_le L)
  have hr0 : (0 : ℤ) ≤ ((z % P : ℕ) : ℤ) := by exact_mod_cast (Nat.zero_le (z % P))
  have hrP : ((z % P : ℕ) : ℤ) < P := by exact_mod_cast (Nat.mod_lt z hP)
  have hd : ((z % P : ℕ) : ℤ) + (P : ℤ) * ((z / P : ℕ) : ℤ) = z := by
    exact_mod_cast (Nat.mod_add_div z P)
  apply band_quotient_unique (P : ℤ) z 0 P q ((z / P : ℕ) : ℤ) hPz (by omega)
  · nlinarith [hband.1]
  · nlinarith [hband.2]
  · linarith
  · linarith

def fixedOverlayAtom {k : ℕ} (P s t : ℕ)
    (a b lo hi : Fin k → ℕ) (x : Fin P) : Prop :=
  s ≤ x.val ∧ x.val < t ∧
    ∀ j, lo j ≤ (a j * x.val + b j) % P ∧
      (a j * x.val + b j) % P < hi j

def fixedOverlayLift {k : ℕ} (P s t : ℕ)
    (a b lo hi : Fin k → ℕ)
    (z : Fin P × ((j : Fin k) → Fin (a j + 1))) : Prop :=
  s ≤ z.1.val ∧ z.1.val < t ∧
    ∀ j, P * (z.2 j).val + lo j ≤ a j * z.1.val + b j ∧
      a j * z.1.val + b j < P * (z.2 j).val + hi j

/-- The tuple is constructed by actual division and has explicitly bounded
finite coordinates. -/
def canonicalOverlayQuotients {k : ℕ} (P : ℕ) (a b : Fin k → ℕ)
    (hP : 0 < P) (hb : ∀ j, b j < P) (x : Fin P) :
    (j : Fin k) → Fin (a j + 1) :=
  fun j => ⟨(a j * x.val + b j) / P,
    canonical_affine_quotient_bound P (a j) (b j) x hP (hb j)⟩

/-- A simultaneous modular atom is exactly the graph of its actual quotient
tuple. Empty bands and an empty predicate index set are allowed. -/
def fixedOverlayQuotientEquiv {k : ℕ} (P s t : ℕ)
    (a b lo hi : Fin k → ℕ) (hP : 0 < P)
    (hb : ∀ j, b j < P) (hhi : ∀ j, hi j ≤ P) :
    {x : Fin P // fixedOverlayAtom P s t a b lo hi x} ≃
    {z : Fin P × ((j : Fin k) → Fin (a j + 1)) //
      fixedOverlayLift P s t a b lo hi z} where
  toFun x := ⟨(x.val, canonicalOverlayQuotients P a b hP hb x.val), by
    refine ⟨x.property.1, x.property.2.1, ?_⟩
    intro j
    apply (nat_canonical_band_quotient_iff P (a j * x.val.val + b j)
      (lo j) (hi j) _ hP (hhi j)).mpr
    exact ⟨rfl, x.property.2.2 j⟩⟩
  invFun z := ⟨z.val.1, by
    refine ⟨z.property.1, z.property.2.1, ?_⟩
    intro j
    exact ((nat_canonical_band_quotient_iff P (a j * z.val.1.val + b j)
      (lo j) (hi j) (z.val.2 j).val hP (hhi j)).mp (z.property.2.2 j)).2⟩
  left_inv x := by apply Subtype.ext; rfl
  right_inv z := by
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · funext j
      apply Fin.ext
      exact ((nat_canonical_band_quotient_iff P (a j * z.val.1.val + b j)
        (lo j) (hi j) (z.val.2 j).val hP (hhi j)).mp (z.property.2.2 j)).1.symm

/-- Projection onto x is injective on the actual lifted solution set;
there is no hidden quotient multiplicity in its count. -/
theorem fixed_overlay_quotients_unique {k : ℕ} (P s t : ℕ)
    (a b lo hi : Fin k → ℕ) (hP : 0 < P) (hhi : ∀ j, hi j ≤ P)
    (x : Fin P) (q r : (j : Fin k) → Fin (a j + 1))
    (hq : fixedOverlayLift P s t a b lo hi (x, q))
    (hr : fixedOverlayLift P s t a b lo hi (x, r)) : q = r := by
  funext j
  apply Fin.ext
  have hqj := ((nat_canonical_band_quotient_iff P (a j * x.val + b j)
    (lo j) (hi j) (q j).val hP (hhi j)).mp (hq.2.2 j)).1
  have hrj := ((nat_canonical_band_quotient_iff P (a j * x.val + b j)
    (lo j) (hi j) (r j).val hP (hhi j)).mp (hr.2.2 j)).1
  omega

/-- The finite cardinality is exactly the integer-band solution count. -/
theorem fixed_overlay_count_eq_lift_count {k : ℕ} (P s t : ℕ)
    (a b lo hi : Fin k → ℕ) (hP : 0 < P)
    (hb : ∀ j, b j < P) (hhi : ∀ j, hi j ≤ P) :
    Fintype.card {x : Fin P // fixedOverlayAtom P s t a b lo hi x} =
      Fintype.card {z : Fin P × ((j : Fin k) → Fin (a j + 1)) //
        fixedOverlayLift P s t a b lo hi z} := by
  exact Fintype.card_congr (fixedOverlayQuotientEquiv P s t a b lo hi hP hb hhi)

/-- A false canonical predicate is the union of its two outside bands. -/
theorem false_modular_band_split (P z L U : ℕ)
    (hP : 0 < P) :
    ¬ (L ≤ z % P ∧ z % P < U) ↔
      (0 ≤ z % P ∧ z % P < L) ∨ (U ≤ z % P ∧ z % P < P) := by
  have hm := Nat.mod_lt z hP
  omega

/-- The outside bands are disjoint, so case splitting creates no double count. -/
theorem false_modular_bands_disjoint (P z L U : ℕ) (hLU : L ≤ U) :
    ¬ ((0 ≤ z % P ∧ z % P < L) ∧ (U ≤ z % P ∧ z % P < P)) := by
  omega

/-- Actual realized base-cell/predicate labels are bounded by e times 2^k.
This bound counts labels, not the work of finding which ones are nonempty. -/
theorem realized_overlay_atom_count_le (P e k : ℕ)
    (base : Fin P → Fin e) (pred : Fin k → Fin P → Bool) :
    (Finset.univ.image (fun x : Fin P => (base x, fun j => pred j x))).card ≤ e * 2 ^ k := by
  classical
  calc
    _ ≤ Fintype.card (Fin e × (Fin k → Bool)) := Finset.card_le_univ _
    _ = e * 2 ^ k := by simp

#print axioms nat_canonical_band_quotient_iff
#print axioms canonical_affine_quotient_bound
#print axioms integer_band_forces_natural_quotient
#print axioms fixedOverlayQuotientEquiv
#print axioms fixed_overlay_quotients_unique
#print axioms fixed_overlay_count_eq_lift_count
#print axioms false_modular_band_split
#print axioms false_modular_bands_disjoint
#print axioms realized_overlay_atom_count_le

end SemiprimeDiscussion
