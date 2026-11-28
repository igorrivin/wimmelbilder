import Wimmelbilder.HarmonicMassPotential

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false
set_option maxHeartbeats 1000000

/-! Finite rational estimates for the variable contraction factors of the
uniform tensor evaluator. No external evaluator, asymptotic estimate or
machine-compilation theorem is imported. -/

/-- A finite product is controlled by the actual sum of its nonnegative
increments. No independence or infinite-product premise is used. -/
theorem finite_product_one_add_le_reciprocal
    {ι : Type*} (s : Finset ι) (x : ι → ℚ)
    (hx : ∀ i ∈ s, 0 ≤ x i) (hs : ∑ i ∈ s, x i < 1) :
    ∏ i ∈ s, (1 + x i) ≤ 1 / (1 - ∑ i ∈ s, x i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
      rw [Finset.sum_insert ha] at hs
      have hxa := hx a (Finset.mem_insert_self a s)
      have hxs : ∀ i ∈ s, 0 ≤ x i := fun i hi => hx i (Finset.mem_insert_of_mem hi)
      have hsum : 0 ≤ ∑ i ∈ s, x i := Finset.sum_nonneg hxs
      have hlt : ∑ i ∈ s, x i < 1 := by linarith
      have hi := ih hxs hlt
      rw [Finset.prod_insert ha, Finset.sum_insert ha]
      calc
        (1 + x a) * ∏ i ∈ s, (1 + x i) ≤
            (1 + x a) * (1 / (1 - ∑ i ∈ s, x i)) :=
          mul_le_mul_of_nonneg_left hi (by linarith)
        _ ≤ 1 / (1 - (x a + ∑ i ∈ s, x i)) := by
          have hd : 0 < 1 - ∑ i ∈ s, x i := by linarith
          have hd' : 0 < 1 - (x a + ∑ i ∈ s, x i) := by linarith
          rw [← mul_div_assoc, mul_one]
          apply (div_le_div_iff₀ hd hd').mpr
          have hh := mul_nonneg hxa (add_nonneg hxa hsum)
          nlinarith

def tensorRateBump (j : ℕ) : ℚ := (1 / 22) * (1 / 2) ^ j

/-- The finite dyadic majorant has sum strictly below one eleventh. -/
theorem tensor_rate_bump_sum (n : ℕ) :
    ∑ j ∈ Finset.range n, tensorRateBump j =
      (1 / 11 : ℚ) * (1 - (1 / 2) ^ n) := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Finset.sum_range_succ, ih]
      simp only [tensorRateBump, pow_succ]
      ring

/-- The product bound is uniform in the number of retained levels. -/
theorem tensor_rate_bump_product (x : ℕ → ℚ) (n : ℕ)
    (hx : ∀ j < n, 0 ≤ x j) (hb : ∀ j < n, x j ≤ tensorRateBump j) :
    ∏ j ∈ Finset.range n, (1 + x j) ≤ (11 / 10 : ℚ) := by
  have hsum : ∑ j ∈ Finset.range n, x j ≤ (1 / 11 : ℚ) := by
    calc
      ∑ j ∈ Finset.range n, x j ≤ ∑ j ∈ Finset.range n, tensorRateBump j :=
        Finset.sum_le_sum fun j hj => hb j (Finset.mem_range.mp hj)
      _ ≤ 1 / 11 := by
        rw [tensor_rate_bump_sum]
        have : (0 : ℚ) ≤ (1 / 2) ^ n := by positivity
        linarith
  have hp := finite_product_one_add_le_reciprocal (Finset.range n) x
    (fun j hj => hx j (Finset.mem_range.mp hj)) (by linarith)
  apply hp.trans
  have hd : 0 < 1 - ∑ j ∈ Finset.range n, x j := by linarith
  apply (div_le_iff₀ hd).mpr
  linarith

def uniformTensorRate (K : ℕ → ℚ) (j : ℕ) : ℚ := 11 / 12 + 2 / K j

/-- The source's exponentially growing group counts make the relative
increments summable. -/
theorem uniform_tensor_relative_increment (K : ℕ → ℚ) (j : ℕ)
    (hK : 48 * (2 : ℚ) ^ j ≤ K j) :
    0 ≤ 24 / (11 * K j) ∧ 24 / (11 * K j) ≤ tensorRateBump j := by
  have hp : (0 : ℚ) < 2 ^ j := by positivity
  have hk : 0 < K j := by linarith
  constructor
  · exact div_nonneg (by norm_num) (mul_nonneg (by norm_num) hk.le)
  · have he : tensorRateBump j * (11 * (48 * (2 : ℚ) ^ j)) = 24 := by
      unfold tensorRateBump
      have hh : (1 / 2 : ℚ) ^ j * 2 ^ j = 1 := by
        rw [← mul_pow]
        norm_num
      nlinarith [hh]
    apply (div_le_iff₀ (by positivity : (0 : ℚ) < 11 * K j)).mpr
    have hb : 0 ≤ tensorRateBump j := by unfold tensorRateBump; positivity
    have hm := mul_le_mul_of_nonneg_left hK (show 0 ≤ tensorRateBump j * 11 by positivity)
    nlinarith

/-- Actual variable contraction factors, not a uniform 23/24 surrogate. -/
theorem uniform_tensor_rate_product (K : ℕ → ℚ) (n : ℕ)
    (hK : ∀ j < n, 48 * (2 : ℚ) ^ j ≤ K j) :
    ∏ j ∈ Finset.range n, uniformTensorRate K j ≤
      (11 / 10 : ℚ) * (11 / 12) ^ n := by
  have he : ∀ j < n, uniformTensorRate K j =
      (11 / 12 : ℚ) * (1 + 24 / (11 * K j)) := by
    intro j hj
    unfold uniformTensorRate
    ring
  have hp := tensor_rate_bump_product (fun j => 24 / (11 * K j)) n
    (fun j hj => (uniform_tensor_relative_increment K j (hK j hj)).1)
    (fun j hj => (uniform_tensor_relative_increment K j (hK j hj)).2)
  calc
    ∏ j ∈ Finset.range n, uniformTensorRate K j =
        (11 / 12 : ℚ) ^ n * ∏ j ∈ Finset.range n, (1 + 24 / (11 * K j)) := by
      simp_rw [Finset.prod_congr rfl (fun j hj => he j (Finset.mem_range.mp hj))]
      rw [Finset.prod_mul_distrib]
      simp [div_pow]
    _ ≤ (11 / 12 : ℚ) ^ n * (11 / 10) :=
      mul_le_mul_of_nonneg_left hp (by positivity)
    _ = _ := by ring

/-- Each actual factor is nonnegative and at most 23/24; this controls
accumulated additive errors without multiplying them by the main bound. -/
theorem uniform_tensor_rate_bounds (K : ℕ → ℚ) (j : ℕ)
    (hK : (48 : ℚ) ≤ K j) :
    0 ≤ uniformTensorRate K j ∧ uniformTensorRate K j ≤ 23 / 24 := by
  have hk : 0 < K j := by linarith
  have hd : (2 : ℚ) / K j ≤ 1 / 24 := by
    apply (div_le_iff₀ hk).mpr
    linarith
  unfold uniformTensorRate
  constructor
  · exact add_nonneg (by norm_num) (div_nonneg (by norm_num) hk.le)
  · linarith

/-- A backward affine chain is the actual composition of its steps. -/
def tensorAffineChain (r : ℕ → ℚ) (E W : ℚ) (start : ℕ) : ℕ → ℚ
  | 0 => W
  | n + 1 => r start * tensorAffineChain r E W (start + 1) n + E

/-- Bounded factors accumulate at most one additive error per level. -/
theorem tensor_affine_chain_le (r : ℕ → ℚ) (E W : ℚ)
    (hE : 0 ≤ E) (hr : ∀ j, 0 ≤ r j ∧ r j ≤ 1) (start n : ℕ) :
    tensorAffineChain r E W start n ≤
      (∏ j ∈ Finset.range n, r (start + j)) * W + (n : ℚ) * E := by
  induction n generalizing start with
  | zero => simp [tensorAffineChain]
  | succ n ih =>
      have hi := mul_le_mul_of_nonneg_left (ih (start + 1)) (hr start).1
      have he := mul_le_mul_of_nonneg_right (hr start).2
        (show 0 ≤ (n : ℚ) * E by positivity)
      rw [Finset.prod_range_succ']
      have hp : (∏ j ∈ Finset.range n, r (start + (j + 1))) =
          ∏ j ∈ Finset.range n, r (start + 1 + j) := by
        apply Finset.prod_congr rfl
        intro j _
        congr 1
        omega
      simp only [Nat.add_zero, hp, tensorAffineChain, Nat.cast_add, Nat.cast_one]
      nlinarith

/-- The shrinking main term and the linear additive error are both paid. -/
theorem uniform_tensor_affine_chain_le (K : ℕ → ℚ) (E W : ℚ) (n : ℕ)
    (hE : 0 ≤ E) (hW : 0 ≤ W)
    (hK : ∀ j, 48 * (2 : ℚ) ^ j ≤ K j) :
    tensorAffineChain (uniformTensorRate K) E W 0 n ≤
      (11 / 10 : ℚ) * (11 / 12) ^ n * W + (n : ℚ) * E := by
  have hr : ∀ j, 0 ≤ uniformTensorRate K j ∧ uniformTensorRate K j ≤ 1 := by
    intro j
    have hp : (1 : ℚ) ≤ 2 ^ j := one_le_pow₀ (by norm_num)
    have hb := uniform_tensor_rate_bounds K j (by have := hK j; linarith)
    exact ⟨hb.1, by linarith [hb.2]⟩
  have hc := tensor_affine_chain_le (uniformTensorRate K) E W hE hr 0 n
  simp only [Nat.zero_add] at hc
  have hp := mul_le_mul_of_nonneg_right
    (uniform_tensor_rate_product K n (fun j _ => hK j)) hW
  linarith

private theorem shifted_group_bound (K : ℕ → ℚ)
    (hK : ∀ j, 48 * (2 : ℚ) ^ j ≤ K j) (start j : ℕ) :
    48 * (2 : ℚ) ^ j ≤ K (start + j) := by
  have hp : (1 : ℚ) ≤ 2 ^ start := one_le_pow₀ (by norm_num)
  have hm := mul_le_mul_of_nonneg_right hp (show 0 ≤ (48 : ℚ) * 2 ^ j by positivity)
  have hk := hK (start + j)
  rw [pow_add] at hk
  nlinarith

/-- The same constant controls every contiguous segment of levels. -/
theorem uniform_tensor_rate_segment (K : ℕ → ℚ) (start n : ℕ)
    (hK : ∀ j, 48 * (2 : ℚ) ^ j ≤ K j) :
    ∏ j ∈ Finset.range n, uniformTensorRate K (start + j) ≤
      (11 / 10 : ℚ) * (11 / 12) ^ n := by
  simpa only [uniformTensorRate] using
    uniform_tensor_rate_product (fun j => K (start + j)) n
      (fun j _ => shifted_group_bound K hK start j)

private theorem finite_width_unroll (r w : ℕ → ℚ) (E : ℚ) (start n : ℕ)
    (hr : ∀ j, 0 ≤ r j)
    (hs : ∀ j < n, w (start + j) ≤ r (start + j) * w (start + j + 1) + E) :
    w start ≤ tensorAffineChain r E (w (start + n)) start n := by
  induction n generalizing start with
  | zero => simp [tensorAffineChain]
  | succ n ih =>
      have hh := hs 0 (by omega)
      simp only [Nat.add_zero] at hh
      have ht : ∀ j < n, w (start + 1 + j) ≤
          r (start + 1 + j) * w (start + 1 + j + 1) + E := by
        intro j hj
        simpa only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using
          hs (j + 1) (by omega)
      have hi := ih (start + 1) ht
      rw [show start + 1 + n = start + (n + 1) by omega] at hi
      have hm := mul_le_mul_of_nonneg_left hi (hr start)
      simp only [tensorAffineChain]
      linarith

/-- A genuine finite width recurrence has a decaying initial contribution
and at most n copies of its additive error. The closed bound is derived,
not assumed as a width invariant. -/
theorem uniform_tensor_width_segment (K w : ℕ → ℚ) (E : ℚ) (start n : ℕ)
    (hK : ∀ j, 48 * (2 : ℚ) ^ j ≤ K j)
    (hE : 0 ≤ E) (hW : 0 ≤ w (start + n))
    (hs : ∀ j < n, w (start + j) ≤
      uniformTensorRate K (start + j) * w (start + j + 1) + E) :
    w start ≤ (11 / 10 : ℚ) * (11 / 12) ^ n * w (start + n) + (n : ℚ) * E := by
  have hr : ∀ j, 0 ≤ uniformTensorRate K j ∧ uniformTensorRate K j ≤ 1 := by
    intro j
    have hb := uniform_tensor_rate_bounds K j (by
      have := shifted_group_bound K hK j 0
      simpa using this)
    exact ⟨hb.1, by linarith [hb.2]⟩
  have hu := finite_width_unroll (uniformTensorRate K) w E start n
    (fun j => (hr j).1) hs
  have hc := tensor_affine_chain_le (uniformTensorRate K) E (w (start + n))
    hE hr start n
  have hp := mul_le_mul_of_nonneg_right (uniform_tensor_rate_segment K start n hK) hW
  linarith

/-- The cost of a level at height d is dominated by the bottom-scale
main term: its group count absorbs the inverse contraction power. -/
theorem uniform_tensor_level_cost (K : ℕ → ℚ) (d : ℕ)
    (hK : 48 * (2 : ℚ) ^ d ≤ K d) :
    14 * (11 / 10 : ℚ) * (12 / 11) ^ (d + 1) / K d ≤
      (7 / 20 : ℚ) * (6 / 11) ^ d := by
  have hk : 0 < K d := lt_of_lt_of_le (by positivity) hK
  apply (div_le_iff₀ hk).mpr
  have hp : (6 / 11 : ℚ) ^ d * 2 ^ d = (12 / 11 : ℚ) ^ d := by
    rw [← mul_pow]
    norm_num
  have hm := mul_le_mul_of_nonneg_left hK
    (show 0 ≤ (7 / 20 : ℚ) * (6 / 11) ^ d by positivity)
  rw [pow_succ]
  nlinarith [hp]

#print axioms finite_product_one_add_le_reciprocal
#print axioms tensor_rate_bump_sum
#print axioms tensor_rate_bump_product
#print axioms uniform_tensor_relative_increment
#print axioms uniform_tensor_rate_product
#print axioms uniform_tensor_rate_bounds
#print axioms tensor_affine_chain_le
#print axioms uniform_tensor_affine_chain_le
#print axioms uniform_tensor_rate_segment
#print axioms uniform_tensor_width_segment
#print axioms uniform_tensor_level_cost

end SemiprimeDiscussion
