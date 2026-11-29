import Wimmelbilder.OrderAndCost.StreamPowers
import Wimmelbilder.OrderAndCost.GeometricSupport
import Wimmelbilder.OrderAndCost.ResidualAnnihilator
import Wimmelbilder.OrderAndCost.ControlProbability
import Wimmelbilder.OrderAndCost.TransportRecurrence

namespace SemiprimeDiscussion

/-- The complete conditional bridge from residual prime support to the
executable powering stream. This does not assert source acquisition. -/
theorem filtered_stream_annihilates {G : Type*} [Monoid G]
    (x : G) {a E S n : ℕ}
    (ha : 0 < a) (hS : 0 < S) (hbound : a < 2 ^ n)
    (hx : x ^ a = 1)
    (hsupport : ∀ r : ℕ, Nat.Prime r → r ∣ a / Nat.gcd a E → r ∣ S) :
    streamPower (x ^ E) S n = 1 := by
  rw [filtered_stream_eq]
  exact pow_eq_one_of_residual_support x ha hS hbound hx hsupport

#print axioms filtered_stream_annihilates

end SemiprimeDiscussion
