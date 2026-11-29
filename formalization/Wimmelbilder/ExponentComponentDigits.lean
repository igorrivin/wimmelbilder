import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Independent digits on literal representative fibers. An idempotent
representative map is supplied at each level. Expansion and restriction
are defined explicitly and proved inverse, giving the exact finite count.
Graph acquisition, prime-power assembly, CRT, sampling and bit costs are
not asserted by this module. -/

section
variable {L I : Type*} (rep : L → I → I) (D : L → Type*)

/-- Actual representatives are fixed points of the supplied map. -/
abbrev ExponentDigitRep (k : L) := {i : I // rep k i = i}

/-- One independent digit for every representative at every level. -/
abbrev ExponentComponentChoices := ∀ k, ExponentDigitRep rep k → D k

/-- The full digit array is constant on the representative fibers. -/
def exponentDigitsCompatible (f : ∀ k, I → D k) : Prop :=
  ∀ k i, f k (rep k i) = f k i

abbrev ExponentCompatibleDigits :=
  {f : ∀ k, I → D k // exponentDigitsCompatible rep D f}

/-- The concrete invariance predicate is exactly constancy on each
literal fiber, rather than an assumed component-count conclusion. -/
theorem exponent_digits_compatible_iff (f : ∀ k, I → D k)
    (hid : ∀ k i, rep k (rep k i) = rep k i) :
    exponentDigitsCompatible rep D f ↔
      ∀ k i j, rep k i = rep k j → f k i = f k j := by
  constructor
  · intro hf k i j hij
    calc
      f k i = f k (rep k i) := (hf k i).symm
      _ = f k (rep k j) := congrArg (f k) hij
      _ = f k j := hf k j
  · intro hf k i
    exact hf k (rep k i) i (hid k i)

/-- Expand each chosen component digit at every vertex of that fiber. -/
def exponentDigitsExpand (hid : ∀ k i, rep k (rep k i) = rep k i)
    (c : ExponentComponentChoices rep D) : ExponentCompatibleDigits rep D :=
  ⟨fun k i => c k ⟨rep k i, hid k i⟩, by
    intro k i
    apply congrArg (c k)
    apply Subtype.ext
    exact hid k i⟩

/-- Restriction reads the digit at the actual representative itself. -/
def exponentDigitsRestrict (f : ExponentCompatibleDigits rep D) :
    ExponentComponentChoices rep D := fun k r => f.val k r.val

theorem exponent_digits_restrict_expand
    (hid : ∀ k i, rep k (rep k i) = rep k i)
    (c : ExponentComponentChoices rep D) :
    exponentDigitsRestrict rep D (exponentDigitsExpand rep D hid c) = c := by
  funext k r
  change c k ⟨rep k r.val, hid k r.val⟩ = c k r
  apply congrArg (c k)
  exact Subtype.ext r.property

theorem exponent_digits_expand_restrict
    (hid : ∀ k i, rep k (rep k i) = rep k i)
    (f : ExponentCompatibleDigits rep D) :
    exponentDigitsExpand rep D hid (exponentDigitsRestrict rep D f) = f := by
  apply Subtype.ext
  funext k i
  exact f.property k i

/-- The actual finite source coordinates, with both inverse maps given. -/
def exponentComponentDigitsEquiv
    (hid : ∀ k i, rep k (rep k i) = rep k i) :
    ExponentComponentChoices rep D ≃ ExponentCompatibleDigits rep D where
  toFun := exponentDigitsExpand rep D hid
  invFun := exponentDigitsRestrict rep D
  left_inv := exponent_digits_restrict_expand rep D hid
  right_inv := exponent_digits_expand_restrict rep D hid

variable [Fintype L] [Finite I]

/-- The exact count is derived from the literal independent digit source.
No cardinality or uniform-distribution premise is assumed. -/
theorem exponent_component_digits_card
    (hid : ∀ k i, rep k (rep k i) = rep k i) :
    Nat.card (ExponentCompatibleDigits rep D) =
      ∏ k, (Nat.card (D k)) ^ Nat.card (ExponentDigitRep rep k) := by
  calc
    _ = Nat.card (ExponentComponentChoices rep D) :=
      (Nat.card_congr (exponentComponentDigitsEquiv rep D hid)).symm
    _ = ∏ k, Nat.card (ExponentDigitRep rep k → D k) := Nat.card_pi
    _ = ∏ k, (Nat.card (D k)) ^ Nat.card (ExponentDigitRep rep k) := by
      apply Finset.prod_congr rfl
      intro k _hk
      exact Nat.card_fun

/-- Literal finite digit alphabets give the product of their base powers. -/
theorem exponent_component_fin_digits_card (p : L → ℕ)
    (hid : ∀ k i, rep k (rep k i) = rep k i) :
    Nat.card (ExponentCompatibleDigits rep (fun k => Fin (p k))) =
      ∏ k, (p k) ^ Nat.card (ExponentDigitRep rep k) := by
  simpa only [Nat.card_fin] using
    exponent_component_digits_card rep (fun k => Fin (p k)) hid

/-- At the successive levels of one prime power, the base is the same.
Primality is unnecessary for this exact digit-array identity. -/
theorem exponent_component_constant_base_card (p : ℕ)
    (hid : ∀ k i, rep k (rep k i) = rep k i) :
    Nat.card (ExponentCompatibleDigits rep (fun _k => Fin p)) =
      p ^ (∑ k, Nat.card (ExponentDigitRep rep k)) := by
  rw [exponent_component_fin_digits_card rep (fun _k => p) hid]
  exact Finset.prod_pow_eq_pow_sum Finset.univ
    (fun k => Nat.card (ExponentDigitRep rep k)) p

end

#print axioms exponent_digits_compatible_iff
#print axioms exponent_digits_restrict_expand
#print axioms exponent_digits_expand_restrict
#print axioms exponentComponentDigitsEquiv
#print axioms exponent_component_digits_card
#print axioms exponent_component_fin_digits_card
#print axioms exponent_component_constant_base_card

end SemiprimeDiscussion
