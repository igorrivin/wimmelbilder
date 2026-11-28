import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

/-! Exact elimination of the incoming carry of one supplied switched
    full-adder gate. All values are bits in F₂. This module does not prove
    a multi-bit row algorithm, selector acquisition, or a complexity bound. -/

/-- The full-adder sum equation determines its incoming carry exactly. -/
theorem switched_adder_sum_solve (A selector a c S : ZMod 2) :
    S = A + selector * a + c ↔ c = S + A + selector * a := by
  have h : ∀ A selector a c S : ZMod 2,
      S = A + selector * a + c ↔ c = S + A + selector * a := by decide
  exact h A selector a c S

/-- Substituting that carry reduces the majority polynomial to an affine
    expression in the selected input selector*a, with supplied A and S. -/
theorem switched_adder_carry_substitution (A selector a S : ZMod 2) :
    A * (selector * a) + A * (S + A + selector * a) +
      (selector * a) * (S + A + selector * a) =
      A * (1 + S) + (selector * a) * (1 + A + S) := by
  have h : ∀ A selector a S : ZMod 2,
      A * (selector * a) + A * (S + A + selector * a) +
        (selector * a) * (S + A + selector * a) =
        A * (1 + S) + (selector * a) * (1 + A + S) := by decide
  exact h A selector a S

/-- The original joint sum/carry constraints and the reduced pair have
    precisely the same satisfying assignments; no one-way relaxation is
    introduced by eliminating the incoming carry. -/
theorem switched_adder_joint_iff (A selector a c S D : ZMod 2) :
    (S = A + selector * a + c ∧
      D = A * (selector * a) + A * c + (selector * a) * c) ↔
    (c = S + A + selector * a ∧
      D = A * (1 + S) + (selector * a) * (1 + A + S)) := by
  constructor
  · rintro ⟨hs, hd⟩
    have hc := (switched_adder_sum_solve A selector a c S).mp hs
    refine ⟨hc, ?_⟩
    rw [hc, switched_adder_carry_substitution] at hd
    exact hd
  · rintro ⟨hc, hd⟩
    refine ⟨(switched_adder_sum_solve A selector a c S).mpr hc, ?_⟩
    rw [hc, switched_adder_carry_substitution]
    exact hd

#print axioms switched_adder_sum_solve
#print axioms switched_adder_carry_substitution
#print axioms switched_adder_joint_iff

end SemiprimeDiscussion
