import Wimmelbilder.OrderAndCost.WeightedSumCertificate

namespace SemiprimeDiscussion

/-! Elementary algebra and exact finite-search coverage. These statements do
    not acquire a group-order certificate, assert a success probability, or
    assign a cost to a search. Natural-number intervals are never padded. -/

/-- An annihilator of exponent (p-1)(q-1) gives the sum-exponent relation.
    Natural-power algebra suffices in an arbitrary monoid. -/
theorem sum_exponent_from_product_annihilator
    {G : Type*} [Monoid G] (u : G) (p q : ℕ)
    (hp : 1 ≤ p) (hq : 1 ≤ q)
    (hu : u ^ ((p - 1) * (q - 1)) = 1) :
    u ^ (p * q + 1) = u ^ (p + q) := by
  have hp' : (p - 1) + 1 = p := Nat.sub_add_cancel hp
  have hq' : (q - 1) + 1 = q := Nat.sub_add_cancel hq
  have hexponent : p * q + 1 = (p - 1) * (q - 1) + (p + q) := by
    calc
      p * q + 1 = ((p - 1) + 1) * ((q - 1) + 1) + 1 := by rw [hp', hq']
      _ = (p - 1) * (q - 1) + (((p - 1) + 1) + ((q - 1) + 1)) := by ring
      _ = (p - 1) * (q - 1) + (p + q) := by rw [hp', hq']
  rw [hexponent, pow_add, hu, one_mul]

/-- If the first positive index divisible by either local order is divisible
    by both, then both positive local orders equal that index. The absence
    of every earlier local divisibility event is an explicit hypothesis. -/
theorem first_simultaneous_divisibility
    (a b d : ℕ) (ha : 0 < a) (hb : 0 < b) (hd : 0 < d)
    (had : a ∣ d) (hbd : b ∣ d)
    (hearlier : ∀ i, 0 < i → i < d → (¬ a ∣ i) ∧ (¬ b ∣ i)) :
    a = d ∧ b = d := by
  constructor
  · rcases lt_or_eq_of_le (Nat.le_of_dvd hd had) with hlt | heq
    · exact False.elim ((hearlier a ha hlt).1 (dvd_refl a))
    · exact heq
  · rcases lt_or_eq_of_le (Nat.le_of_dvd hd hbd) with hlt | heq
    · exact False.elim ((hearlier b hb hlt).2 (dvd_refl b))
    · exact heq

/-- Every offset in [0,W) lies in exactly the intended quotient/remainder
    block range: the giant count is (W-1)/m+1 and the baby bound is m.
    The premise offset<W already implies W>0. -/
theorem natural_interval_block_coverage
    (offset W m : ℕ) (hoffset : offset < W) (hm : 0 < m) :
    offset = (offset / m) * m + offset % m ∧
      offset % m < m ∧ offset / m < (W - 1) / m + 1 := by
  constructor
  · simpa only [Nat.mul_comm] using (Nat.div_add_mod offset m).symm
  · constructor
    · exact Nat.mod_lt offset hm
    · exact Nat.lt_succ_of_le (Nat.div_le_div_right (Nat.le_sub_one_of_lt hoffset))

/-- Existential coverage interface for a block search, without any claim that
    all other giant/baby pairs correspond to admissible offsets. -/
theorem natural_interval_block_witness
    (offset W m : ℕ) (hoffset : offset < W) (hm : 0 < m) :
    ∃ giant < (W - 1) / m + 1, ∃ baby < m, offset = giant * m + baby := by
  obtain ⟨heq, hbaby, hgiant⟩ := natural_interval_block_coverage offset W m hoffset hm
  exact ⟨offset / m, hgiant, offset % m, hbaby, heq⟩

#print axioms sum_exponent_from_product_annihilator
#print axioms first_simultaneous_divisibility
#print axioms natural_interval_block_coverage
#print axioms natural_interval_block_witness

end SemiprimeDiscussion
