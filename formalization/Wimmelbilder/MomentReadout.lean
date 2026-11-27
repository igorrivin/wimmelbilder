import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card

namespace SemiprimeDiscussion

/-! The exact first/second-moment readout for two Boolean vectors. The
    coefficient field is F₂ itself: the Boolean identities here are not
    asserted for arbitrary characteristic-two rings with nilpotents. No
    contraction schedule or moment-acquisition cost is formalized. -/

variable {I : Type*}

def twoPointFirstMoment (p q : I → ZMod 2) (i : I) : ZMod 2 :=
  p i + q i

def twoPointMixedMoment (p q : I → ZMod 2) (i j : I) : ZMod 2 :=
  p i * p j + q i * q j

/-- In F₂, a first moment of one means precisely one anchor bit is one. -/
theorem moment_anchor_bits (p q : I → ZMod 2) (i : I)
    (h : twoPointFirstMoment p q i = 1) :
    (p i = 1 ∧ q i = 0) ∨ (p i = 0 ∧ q i = 1) := by
  have hbits : ∀ a b : ZMod 2,
      a + b = 1 → (a = 1 ∧ b = 0) ∨ (a = 0 ∧ b = 1) := by decide
  exact hbits (p i) (q i) h

/-- The entire mixed-moment row is the vector selected by the anchor bit. -/
theorem moment_row_readout (p q : I → ZMod 2) (i : I)
    (h : twoPointFirstMoment p q i = 1) :
    (p i = 1 ∧ q i = 0 ∧ twoPointMixedMoment p q i = p) ∨
      (p i = 0 ∧ q i = 1 ∧ twoPointMixedMoment p q i = q) := by
  obtain ⟨hp, hq⟩ | ⟨hp, hq⟩ := moment_anchor_bits p q i h
  · refine Or.inl ⟨hp, hq, ?_⟩
    funext j
    simp [twoPointMixedMoment, hp, hq]
  · refine Or.inr ⟨hp, hq, ?_⟩
    funext j
    simp [twoPointMixedMoment, hp, hq]

/-- In particular no rows other than the selected anchor row are needed. -/
theorem moment_row_is_one_vector (p q : I → ZMod 2) (i : I)
    (h : twoPointFirstMoment p q i = 1) :
    twoPointMixedMoment p q i = p ∨ twoPointMixedMoment p q i = q := by
  obtain hleft | hright := moment_row_readout p q i h
  · exact Or.inl hleft.2.2
  · exact Or.inr hright.2.2

/-- The diagonal mixed moment is the first moment, so the selected anchor
    bit need not be acquired again in the second pass. -/
theorem moment_diagonal (p q : I → ZMod 2) (i : I) :
    twoPointMixedMoment p q i i = twoPointFirstMoment p q i := by
  have hbit : ∀ a : ZMod 2, a * a = a := by decide
  exact congrArg₂ (fun a b : ZMod 2 => a + b) (hbit (p i)) (hbit (q i))

#print axioms moment_anchor_bits
#print axioms moment_row_readout
#print axioms moment_row_is_one_vector
#print axioms moment_diagonal

end SemiprimeDiscussion
