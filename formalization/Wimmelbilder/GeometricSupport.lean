import Mathlib.Data.Nat.Prime.Basic

namespace SemiprimeDiscussion

/-- Factor the difference of two natural powers without replacing truncated
subtraction by integer subtraction. -/
theorem nat_pow_sub_factor (b i j : ℕ) (hij : i ≤ j) :
    b ^ j - b ^ i = b ^ i * (b ^ (j - i) - 1) := by
  have hj : j = i + (j - i) := by omega
  calc
    b ^ j - b ^ i = b ^ i * b ^ (j - i) - b ^ i := by
      rw [← pow_add, ← hj]
    _ = b ^ i * (b ^ (j - i) - 1) := by
      rw [Nat.mul_sub_left_distrib, Nat.mul_one]

/-- Exact prime support of all pair differences in a geometric exponent
    table.  The base need not be at least two for this divisibility identity. -/
theorem geometric_prime_support_all_nat {r b m : ℕ}
    (hr : Nat.Prime r) (hm : 2 ≤ m) :
    (∃ i j : ℕ, i < j ∧ j ≤ m ∧ r ∣ b ^ j - b ^ i) ↔
      r ∣ b ∨ ∃ k : ℕ, 1 ≤ k ∧ k ≤ m ∧ r ∣ b ^ k - 1 := by
  constructor
  · rintro ⟨i, j, hij, hjm, hdiv⟩
    rw [nat_pow_sub_factor b i j (Nat.le_of_lt hij)] at hdiv
    rcases hr.dvd_mul.mp hdiv with hbase | hgap
    · exact Or.inl (hr.dvd_of_dvd_pow hbase)
    · refine Or.inr ⟨j - i, ?_, ?_, hgap⟩
      · omega
      · exact (Nat.sub_le j i).trans hjm
  · rintro (hbase | ⟨k, hk, hkm, hgap⟩)
    · refine ⟨1, 2, by decide, hm, ?_⟩
      have h : r ∣ b * (b - 1) := dvd_mul_of_dvd_left hbase (b - 1)
      simpa [pow_two, Nat.mul_sub_left_distrib] using h
    · refine ⟨0, k, ?_, hkm, ?_⟩
      · omega
      · simpa using hgap

/-- The public-base statement, with the intended `b ≥ 2` and `m ≥ 2`
    preconditions. -/
theorem geometric_prime_support {r b m : ℕ}
    (hr : Nat.Prime r) (_hb : 2 ≤ b) (hm : 2 ≤ m) :
    (∃ i j : ℕ, i < j ∧ j ≤ m ∧ r ∣ b ^ j - b ^ i) ↔
      r ∣ b ∨ ∃ k : ℕ, 1 ≤ k ∧ k ≤ m ∧ r ∣ b ^ k - 1 :=
  geometric_prime_support_all_nat hr hm

#print axioms geometric_prime_support

end SemiprimeDiscussion
