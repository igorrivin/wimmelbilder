import Wimmelbilder.BinomialSelector.HalfExponentBinomialReadout
import Mathlib.Data.Nat.Sqrt

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! The actual public even cutoff pool depends only on N. Prime factors
occur only in the correctness proofs. No product-acquisition algorithm,
random execution, cap semantics, or bit-complexity theorem is asserted. -/

def publicEvenRootCap (N : ℕ) : ℕ :=
  2 * ((N.sqrt + 1) / 2)

def publicEvenRootPool (N : ℕ) : Finset ℕ :=
  (Finset.range (N.log2 + 1)).image
    (fun j => min (2 ^ (j + 1)) (publicEvenRootCap N))

theorem public_even_root_pool_card (N : ℕ) :
    (publicEvenRootPool N).card ≤ N.log2 + 1 := by
  unfold publicEvenRootPool
  exact Finset.card_image_le.trans (by simp)

theorem public_even_root_pool_even (N B : ℕ)
    (hB : B ∈ publicEvenRootPool N) : Even B := by
  obtain ⟨j, _, hj⟩ := Finset.mem_image.mp hB
  subst B
  by_cases h : 2 ^ (j + 1) ≤ publicEvenRootCap N
  · rw [Nat.min_eq_left h, pow_succ]
    exact ⟨2 ^ j, by omega⟩
  · rw [Nat.min_eq_right (by omega : publicEvenRootCap N ≤ 2 ^ (j + 1))]
    exact ⟨(N.sqrt + 1) / 2, by unfold publicEvenRootCap; omega⟩

/-- Rounding the square-root endpoint up to an even number remains below
the larger odd factor, including the closest ordered-factor case. -/
theorem public_even_root_cap_factor_bounds (N p q : ℕ)
    (hp : 0 < p) (hpq : p < q) (hqodd : Odd q) (hN : p * q = N) :
    p ≤ publicEvenRootCap N ∧ publicEvenRootCap N < q := by
  have hlow : p ≤ N.sqrt := Nat.le_sqrt.mpr (by nlinarith)
  have hhigh : N.sqrt < q := Nat.sqrt_lt.mpr (by nlinarith)
  obtain ⟨t, ht⟩ := hqodd
  unfold publicEvenRootCap
  constructor <;> omega

/-- A thin-band member exists in the concrete pool computed from N.
The proof chooses an index using p, but the pool definition does not. -/
theorem public_even_root_pool_covers (N p q : ℕ)
    (hp : 2 ≤ p) (hpq : p < q) (hqodd : Odd q) (hN : p * q = N) :
    ∃ B ∈ publicEvenRootPool N, p ≤ B ∧ B < 2 * p ∧ B < q := by
  have hp0 : 0 < p := by omega
  have hN0 : N ≠ 0 := by nlinarith
  have hpN : p - 1 < N := by
    have hpN' : p < N := by nlinarith
    omega
  have hpm0 : p - 1 ≠ 0 := by omega
  let j := (p - 1).log2
  have hjpow : 2 ^ j ≤ p - 1 ∧ p - 1 < 2 ^ (j + 1) :=
    (Nat.log2_eq_iff hpm0).mp rfl
  have hNpow : N < 2 ^ (N.log2 + 1) :=
    ((Nat.log2_eq_iff hN0).mp rfl).2
  have hj : j < N.log2 + 1 := (Nat.log2_lt hpm0).mpr (hpN.trans hNpow)
  have hraw : p ≤ 2 ^ (j + 1) ∧ 2 ^ (j + 1) < 2 * p := by
    rw [pow_succ]
    omega
  obtain ⟨hcaplow, hcapupper⟩ :=
    public_even_root_cap_factor_bounds N p q hp0 hpq hqodd hN
  refine ⟨min (2 ^ (j + 1)) (publicEvenRootCap N), ?_, ?_, ?_, ?_⟩
  · exact Finset.mem_image.mpr ⟨j, Finset.mem_range.mpr hj, rfl⟩
  · exact le_min hraw.1 hcaplow
  · exact (min_le_left _ _).trans_lt hraw.2
  · exact (min_le_right _ _).trans_lt hcapupper

/-- The public pool contains an actual factor-bearing numerator root.
This reuses the proved thin-band product readout, without acquiring it. -/
theorem public_even_root_pool_factor {N p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p < q)
    (hpodd : Odd p) (hN : p * q = N) :
    ∃ b : ℕ, 2 * b ∈ publicEvenRootPool N ∧ 0 < b ∧ b < p ∧
      Nat.gcd (halfExponentNumerator N b) N = p := by
  have hqodd : Odd q := hq.odd_of_ne_two (by have := hp.two_le; omega)
  obtain ⟨B, hB, hpB, hBp, hBq⟩ :=
    public_even_root_pool_covers N p q hp.two_le hpq hqodd hN
  obtain ⟨b, hb⟩ := public_even_root_pool_even N B hB
  have hBtwo : B = 2 * b := by omega
  have hg := semiprime_halfExponentNumerator_gcd hp hq hpq hpodd
    (show p ≤ 2 * b by omega) (show 2 * b < 2 * p by omega)
    (show 2 * b < q by omega)
  refine ⟨b, ?_, ?_, ?_, ?_⟩
  · simpa [hBtwo] using hB
  · have := hp.two_le; omega
  · omega
  · simpa [hN] using hg

#print axioms public_even_root_pool_card
#print axioms public_even_root_pool_even
#print axioms public_even_root_cap_factor_bounds
#print axioms public_even_root_pool_covers
#print axioms public_even_root_pool_factor

end SemiprimeDiscussion
