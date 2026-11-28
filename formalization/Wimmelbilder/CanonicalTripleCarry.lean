import Wimmelbilder.RepeatedTripleCarry

namespace SemiprimeDiscussion

set_option autoImplicit false

/-- An odd dividend cannot have zero remainder modulo a positive even
modulus. This keeps complementary quotient formulas away from boundaries. -/
theorem odd_remainder_positive (K z : ℤ) (hK : 0 < K)
    (he : Even K) (hz : Odd z) : 0 < z % K := by
  have hn := Int.emod_nonneg z (ne_of_gt hK)
  by_contra h
  have hr : z % K = 0 := by omega
  have hd := Int.mul_ediv_add_emod z K
  obtain ⟨a, ha⟩ := he
  obtain ⟨b, hb⟩ := hz
  have hh : 2 * (a * (z / K)) = 2*b+1 := by
    rw [hr] at hd
    calc
      2 * (a * (z / K)) = (a+a)*(z/K) := by ring
      _ = K*(z/K) := by rw [ha]
      _ = 2*b+1 := by omega
  omega

/-- Complementing a scale changes its actual quotient by x-q-1, because
the original remainder is strictly between zero and K. -/
theorem complementary_scale_quotient (K c x : ℤ) (hK : 0 < K)
    (hr : 0 < (c*x) % K) :
    ((K-c)*x)/K = x - (c*x)/K - 1 := by
  have hu := Int.emod_lt_of_pos (c*x) hK
  have hd := Int.mul_ediv_add_emod (c*x) K
  apply (Int.ediv_eq_iff_of_pos hK).mpr
  constructor <;> nlinarith [hd]

theorem complementary_scale_remainder (K c x : ℤ) (hK : 0 < K)
    (hr : 0 < (c*x) % K) :
    ((K-c)*x) % K = K - (c*x) % K := by
  have hu := Int.emod_lt_of_pos (c*x) hK
  have hd := Int.mul_ediv_add_emod (c*x) K
  have heq : (K-c)*x = (K-(c*x)%K) + K*(x-(c*x)/K-1) := by
    nlinarith [hd]
  rw [heq, Int.add_mul_emod_self_left]
  exact Int.emod_eq_of_lt (by omega) (by omega)

/-- On odd sources the complementary canonical scale has the same carry
bit, rather than the opposite bit of the other lift modulo 2K. -/
theorem complementary_scale_carry (K c x : ℤ) (hK : 0 < K)
    (hr : 0 < (c*x) % K) (hx : Odd x) :
    (((K-c)*x)/K) % 2 = ((c*x)/K) % 2 := by
  rw [complementary_scale_quotient K c x hK hr]
  obtain ⟨a, ha⟩ := hx
  omega

theorem canonical_reflection_quotient (K x : ℤ) (hK : 0 < K)
    (hx : 0 < x) (hxK : x < K) : ((K-1)*x)/K = x-1 := by
  apply (Int.ediv_eq_iff_of_pos hK).mpr
  constructor <;> nlinarith

theorem canonical_reflection_carry_zero (K x : ℤ) (hK : 0 < K)
    (hx : 0 < x) (hxK : x < K) (ho : Odd x) :
    (((K-1)*x)/K) % 2 = 0 := by
  rw [canonical_reflection_quotient K x hK hx hxK]
  obtain ⟨a, ha⟩ := ho
  omega

theorem canonical_negative_triple_carry (K x : ℤ) (hK : 0 < K)
    (he : Even K) (ho : Odd x) :
    (((K-3)*x)/K) % 2 = ((3*x)/K) % 2 := by
  apply complementary_scale_carry K 3 x hK _ ho
  exact odd_remainder_positive K (3*x) hK he
    ((show Odd (3 : ℤ) by decide).mul ho)

theorem canonical_negative_triple_step (K x : ℤ) (hK : 0 < K)
    (he : Even K) (ho : Odd x) :
    ((K-3)*x) % K = K - tripleCarryStep K x := by
  apply complementary_scale_remainder K 3 x hK
  exact odd_remainder_positive K (3*x) hK he
    ((show Odd (3 : ℤ) by decide).mul ho)

theorem canonical_negative_triple_gate (K x : ℤ) (hK : 0 < K)
    (he : Even K) (ho : Odd x) (hx : 0 ≤ x) (hxK : x < K) :
    (((K-3)*x)/K) % 2 = 1 ↔ tripleCarryGate K x := by
  rw [canonical_negative_triple_carry K x hK he ho]
  exact triple_carry_gate_is_carry K x hK hx hxK

theorem identity_scale_carry_zero (K x : ℤ) (hK : 0 < K)
    (hx : 0 ≤ x) (hxK : x < K) : (x/K) % 2 = 0 := by
  have hq : x/K = 0 := (Int.ediv_eq_iff_of_pos hK).mpr (by simpa using And.intro hx hxK)
  simp [hq]

def canonicalCarryPull {V : Type*} [Zero V] (K c : ℤ) (f : ℤ → V) (x : ℤ) : V :=
  if ((c*x)/K) % 2 = 1 then f ((c*x) % K) else 0

theorem canonical_reflection_pull_zero {V : Type*} [Zero V]
    (K x : ℤ) (hK : 0 < K) (hx : 0 < x) (hxK : x < K)
    (ho : Odd x) (f : ℤ → V) : canonicalCarryPull K (K-1) f x = 0 := by
  simp [canonicalCarryPull, canonical_reflection_carry_zero K x hK hx hxK ho]

theorem canonical_negative_triple_pull {V : Type*} [Zero V]
    (K x : ℤ) (hK : 0 < K) (he : Even K) (ho : Odd x)
    (hx : 0 ≤ x) (hxK : x < K) (f : ℤ → V) :
    canonicalCarryPull K (K-3) f x =
      tripleCarryPull K (fun y => f (K-y)) x := by
  simp only [canonicalCarryPull, tripleCarryPull,
    canonical_negative_triple_gate K x hK he ho hx hxK,
    canonical_negative_triple_step K x hK he ho]

#print axioms odd_remainder_positive
#print axioms complementary_scale_quotient
#print axioms complementary_scale_remainder
#print axioms complementary_scale_carry
#print axioms canonical_reflection_quotient
#print axioms canonical_reflection_carry_zero
#print axioms canonical_negative_triple_carry
#print axioms canonical_negative_triple_step
#print axioms canonical_negative_triple_gate
#print axioms identity_scale_carry_zero
#print axioms canonical_reflection_pull_zero
#print axioms canonical_negative_triple_pull

end SemiprimeDiscussion
