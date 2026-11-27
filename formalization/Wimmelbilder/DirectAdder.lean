import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

/-! Direct Boolean adder equations. These finite identities justify a
    two-output gate presentation and its unique extension for each input.
    They do not assert bounded-degree elimination completeness or a whole
    multiplication-circuit complexity bound. -/

/-- A Boolean value embedded into the actual field F₂. -/
def adderBit (b : Bool) : ZMod 2 := b.toNat

/-- Two quadratic equations for a direct full adder. -/
def directFullAdderEquations (a b c s t : Bool) : Prop :=
  adderBit s + adderBit a + adderBit b + adderBit c = 0 ∧
    adderBit t + adderBit a * adderBit b +
      adderBit a * adderBit c + adderBit b * adderBit c = 0

instance (a b c s t : Bool) : Decidable (directFullAdderEquations a b c s t) :=
  inferInstanceAs (Decidable (_ ∧ _))

/-- Two equations for a direct half adder. -/
def directHalfAdderEquations (a b s t : Bool) : Prop :=
  adderBit s + adderBit a + adderBit b = 0 ∧
    adderBit t + adderBit a * adderBit b = 0

instance (a b s t : Bool) : Decidable (directHalfAdderEquations a b s t) :=
  inferInstanceAs (Decidable (_ ∧ _))

/-- Explicit sum and carry outputs. -/
def directFullAdder (a b c : Bool) : Bool × Bool :=
  (Bool.xor (Bool.xor a b) c, (a && b) || (a && c) || (b && c))

/-- Explicit half-adder sum and carry outputs. -/
def directHalfAdder (a b : Bool) : Bool × Bool :=
  (Bool.xor a b, a && b)

/-- The two F₂ equations are exactly the ordinary integer full-adder
    equation for Boolean input and output bits. -/
theorem direct_full_adder_integer_iff (a b c s t : Bool) :
    directFullAdderEquations a b c s t ↔
      a.toNat + b.toNat + c.toNat = s.toNat + 2 * t.toNat := by
  exact (by decide : ∀ a b c s t : Bool,
    directFullAdderEquations a b c s t ↔
      a.toNat + b.toNat + c.toNat = s.toNat + 2 * t.toNat) a b c s t

/-- The direct full-adder equations determine both outputs. -/
theorem direct_full_adder_output_iff (a b c s t : Bool) :
    directFullAdderEquations a b c s t ↔ (s, t) = directFullAdder a b c := by
  exact (by decide : ∀ a b c s t : Bool,
    directFullAdderEquations a b c s t ↔ (s, t) = directFullAdder a b c) a b c s t

/-- Each Boolean input triple has exactly one extension to the two direct
    output wires; this presentation introduces no assignment multiplicity. -/
theorem direct_full_adder_unique (a b c : Bool) :
    ∃! output : Bool × Bool, directFullAdderEquations a b c output.1 output.2 := by
  refine ⟨directFullAdder a b c, ?_, ?_⟩
  · exact (direct_full_adder_output_iff a b c _ _).2 rfl
  · intro output h
    exact (direct_full_adder_output_iff a b c _ _).1 h

/-- The half-adder equations are exactly the ordinary integer relation. -/
theorem direct_half_adder_integer_iff (a b s t : Bool) :
    directHalfAdderEquations a b s t ↔
      a.toNat + b.toNat = s.toNat + 2 * t.toNat := by
  exact (by decide : ∀ a b s t : Bool,
    directHalfAdderEquations a b s t ↔
      a.toNat + b.toNat = s.toNat + 2 * t.toNat) a b s t

/-- The direct half-adder equations determine both outputs. -/
theorem direct_half_adder_output_iff (a b s t : Bool) :
    directHalfAdderEquations a b s t ↔ (s, t) = directHalfAdder a b := by
  exact (by decide : ∀ a b s t : Bool,
    directHalfAdderEquations a b s t ↔ (s, t) = directHalfAdder a b) a b s t

/-- Each Boolean input pair has exactly one half-adder extension. -/
theorem direct_half_adder_unique (a b : Bool) :
    ∃! output : Bool × Bool, directHalfAdderEquations a b output.1 output.2 := by
  refine ⟨directHalfAdder a b, ?_, ?_⟩
  · exact (direct_half_adder_output_iff a b _ _).2 rfl
  · intro output h
    exact (direct_half_adder_output_iff a b _ _).1 h

/-- The direct sum equation is the sum of the two expanded XOR equations.
    This is a polynomial identity, before imposing any equation. -/
theorem direct_sum_from_expanded (a b c h s : ZMod 2) :
    s + a + b + c = (h + a + b) + (s + h + c) := by
  ring_nf
  have htwo : (2 : ZMod 2) = 0 := by decide
  simp [htwo]

/-- The direct carry equation is a degree-two consequence of the expanded
    equations: f_t + f_u + f_v + c*f_h. No claim about later elimination
    rounds follows merely from this one-step row containment. -/
theorem direct_carry_from_expanded (a b c h u v t : ZMod 2) :
    t + a*b + a*c + b*c =
      (t + u + v) + (u + a*b) + (v + h*c) + c*(h + a + b) := by
  ring_nf
  have htwo : (2 : ZMod 2) = 0 := by decide
  simp [htwo]

#print axioms direct_sum_from_expanded
#print axioms direct_carry_from_expanded

#print axioms direct_full_adder_integer_iff
#print axioms direct_full_adder_output_iff
#print axioms direct_full_adder_unique
#print axioms direct_half_adder_integer_iff
#print axioms direct_half_adder_output_iff
#print axioms direct_half_adder_unique

end SemiprimeDiscussion
