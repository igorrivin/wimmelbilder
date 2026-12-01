import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Two finite coefficient identities for multiplication in a quadratic
algebra.  The norm-one equation is supplied; source acquisition, unit
orders, root transport, and algorithmic progress are not asserted here. -/

/-- The scalar coefficient minus one is the displayed square multiple. -/
theorem quadratic_state_scalar_sub_one {R : Type*} [CommRing R]
    (w A C : R) (hnorm : A ^ 2 - w * (w + 1) * C ^ 2 = 1) :
    (2 * w + 1) * (A ^ 2 + w * (w + 1) * C ^ 2) +
        4 * w * (w + 1) * A * C - 1 =
      2 * w * (A + (w + 1) * C) ^ 2 := by
  calc
    (2 * w + 1) * (A ^ 2 + w * (w + 1) * C ^ 2) +
          4 * w * (w + 1) * A * C - 1 =
        2 * w * (A + (w + 1) * C) ^ 2 +
          ((A ^ 2 - w * (w + 1) * C ^ 2) - 1) := by ring
    _ = 2 * w * (A + (w + 1) * C) ^ 2 := by rw [hnorm]; ring

/-- The scalar coefficient plus one is the other displayed square multiple. -/
theorem quadratic_state_scalar_add_one {R : Type*} [CommRing R]
    (w A C : R) (hnorm : A ^ 2 - w * (w + 1) * C ^ 2 = 1) :
    (2 * w + 1) * (A ^ 2 + w * (w + 1) * C ^ 2) +
        4 * w * (w + 1) * A * C + 1 =
      2 * (w + 1) * (A + w * C) ^ 2 := by
  calc
    (2 * w + 1) * (A ^ 2 + w * (w + 1) * C ^ 2) +
          4 * w * (w + 1) * A * C + 1 =
        2 * (w + 1) * (A + w * C) ^ 2 -
          ((A ^ 2 - w * (w + 1) * C ^ 2) - 1) := by ring
    _ = 2 * (w + 1) * (A + w * C) ^ 2 := by rw [hnorm]; ring

#print axioms quadratic_state_scalar_sub_one
#print axioms quadratic_state_scalar_add_one

end SemiprimeDiscussion
