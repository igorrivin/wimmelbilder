import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite additive-group identities for a streamed odd-multiplier probe.
No elliptic-curve construction, annihilator acquisition, or complexity
bound is asserted here. -/

section

variable {G : Type*} [AddCommGroup G]

/-- One scalar multiplication D = b • C updates both actual caches:
C becomes C + 2 • D and H becomes H + D. -/
theorem elliptic_probe_cache_update (P : G) (a b : ℕ) :
    (2 * a + 1) • P + 2 • (b • ((2 * a + 1) • P)) =
        ((2 * a + 1) * (2 * b + 1)) • P ∧
      (a + 1) • P + b • ((2 * a + 1) • P) =
        (2 * a * b + a + b + 1) • P := by
  constructor <;> simp only [← mul_nsmul, ← add_nsmul] <;> congr 1 <;> ring

/-- For arbitrary odd natural indices, the cached update equals the literal
half of one more than their product; no expanded product scalar is needed
on the right-hand side. -/
theorem elliptic_probe_cache_half_update (P : G) (m u : ℕ)
    (hm : Odd m) (hu : Odd u) :
    ((m * u + 1) / 2) • P =
      ((m + 1) / 2) • P + ((u - 1) / 2) • (m • P) := by
  obtain ⟨a, rfl⟩ := hm
  obtain ⟨b, rfl⟩ := hu
  have hmhalf : (2 * a + 1 + 1) / 2 = a + 1 := by omega
  have huhalf : (2 * b + 1 - 1) / 2 = b := by omega
  have hprod : (2 * a + 1) * (2 * b + 1) + 1 =
      2 * (2 * a * b + a + b + 1) := by ring
  have hprodhalf : ((2 * a + 1) * (2 * b + 1) + 1) / 2 =
      2 * a * b + a + b + 1 := by rw [hprod]; omega
  rw [hmhalf, huhalf, hprodhalf]
  exact (elliptic_probe_cache_update P a b).2.symm

/-- Translating by an actual point killed by two changes the half-index
cache by exactly the parity of its scalar. This holds for every m. -/
theorem elliptic_probe_cache_torsion_translate (P T : G) (m : ℕ)
    (hT : (2 : ℕ) • T = 0) :
    ((m + 1) / 2) • (P + T) =
      ((m + 1) / 2) • P + (((m + 1) / 2) % 2) • T := by
  rw [nsmul_add, nsmul_eq_mod_nsmul ((m + 1) / 2) hT]

end

#print axioms elliptic_probe_cache_update
#print axioms elliptic_probe_cache_half_update
#print axioms elliptic_probe_cache_torsion_translate

end SemiprimeDiscussion
