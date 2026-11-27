import Mathlib.Data.Nat.Prime.Basic

namespace SemiprimeDiscussion.InputCertificates

/-! Exact finite input certificates for the declared length6..9 family.
    These facts certify the fixtures only. No inference procedure imports
    this module or receives these factors as algorithmic input. -/

set_option maxRecDepth 10000 in
theorem quadratic_family_primes :
    Nat.Prime 37 ∧ Nat.Prime 41 ∧ Nat.Prime 61 ∧
    Nat.Prime 67 ∧ Nat.Prime 71 ∧ Nat.Prime 127 ∧
    Nat.Prime 131 ∧ Nat.Prime 137 ∧ Nat.Prime 251 ∧
    Nat.Prime 257 ∧ Nat.Prime 263 ∧ Nat.Prime 509 := by
  decide

theorem quadratic_family_products :
    (37 : Nat)*41=1517 ∧ (37 : Nat)*61=2257 ∧
    (67 : Nat)*71=4757 ∧ (67 : Nat)*127=8509 ∧
    (131 : Nat)*137=17947 ∧ (131 : Nat)*251=32881 ∧
    (257 : Nat)*263=67591 ∧ (257 : Nat)*509=130813 := by
  decide

#print axioms quadratic_family_primes
#print axioms quadratic_family_products

end SemiprimeDiscussion.InputCertificates
