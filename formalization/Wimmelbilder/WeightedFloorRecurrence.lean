import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Basic

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The finite weighted threshold identity behind the Euclidean generating
    function recurrence. These are polynomial identities over a commutative
    ring: no denominator is inverted. Acquisition, field evaluation, series
    truncation and complexity are separate ordinary constructions. -/

theorem weighted_geometric_identity {R : Type*} [CommRing R]
    (X : R) (n : ℕ) :
    (1 - X) * (∑ i ∈ Finset.range n, X ^ i) = 1 - X ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
      ring

theorem weighted_suffix_identity {R : Type*} [CommRing R]
    (X : R) (n ell : ℕ) (hell : ell ≤ n) :
    (1 - X) * (∑ i ∈ Finset.range n, if ell ≤ i then X ^ i else 0) =
      X ^ ell - X ^ n := by
  induction n generalizing ell with
  | zero =>
      have : ell = 0 := by omega
      subst ell
      simp
  | succ n ih =>
      by_cases hle : ell ≤ n
      · rw [Finset.sum_range_succ, ite_eq_left hle, mul_add, ih ell hle, pow_succ]
        ring
      · have heq : ell = n + 1 := by omega
        subst ell
        have hz : (∑ i ∈ Finset.range (n + 1),
            if n + 1 ≤ i then X ^ i else (0 : R)) = 0 := by
          apply Finset.sum_eq_zero
          intro i hi
          have hil : i < n + 1 := Finset.mem_range.mp hi
          simp [show ¬n + 1 ≤ i by omega]
        rw [hz]
        ring

theorem weighted_height_expansion {R : Type*} [CommRing R]
    (Y : R) (h H : ℕ) (hh : h ≤ H) :
    Y ^ h = 1 + (Y - 1) *
      (∑ j ∈ Finset.range H, if j < h then Y ^ j else 0) := by
  have hs : (∑ j ∈ Finset.range H, if j < h then Y ^ j else (0 : R)) =
      ∑ j ∈ Finset.range h, Y ^ j := by
    calc
      _ = ∑ j ∈ Finset.range h, if j < h then Y ^ j else (0 : R) := by
        symm
        apply Finset.sum_subset (Finset.range_mono hh)
        intro j _ hj
        simp only [Finset.mem_range] at hj
        simp [hj]
      _ = _ := by
        apply Finset.sum_congr rfl
        intro j hj
        simp [Finset.mem_range.mp hj]
  rw [hs]
  have hg := weighted_geometric_identity Y h
  calc
    Y ^ h = 1 - (1 - Y) * (∑ j ∈ Finset.range h, Y ^ j) := by
      rw [hg]
      ring
    _ = _ := by ring

/-- Supplied heights and suffix thresholds give the exact finite Fubini
expansion before multiplication by the geometric denominator. -/
theorem weighted_threshold_expansion {R : Type*} [CommRing R]
    (X Y : R) (n H : ℕ) (h ell : ℕ → ℕ)
    (hBound : ∀ i < n, h i ≤ H)
    (hThreshold : ∀ i < n, ∀ j < H, j < h i ↔ ell j ≤ i) :
    (∑ i ∈ Finset.range n, X ^ i * Y ^ h i) =
      (∑ i ∈ Finset.range n, X ^ i) +
      (Y - 1) * ∑ j ∈ Finset.range H,
        Y ^ j * (∑ i ∈ Finset.range n, if ell j ≤ i then X ^ i else 0) := by
  have hi : ∀ i ∈ Finset.range n,
      X ^ i * Y ^ h i = X ^ i + (Y - 1) *
        ∑ j ∈ Finset.range H, Y ^ j * (if ell j ≤ i then X ^ i else 0) := by
    intro i hin
    have hil : i < n := Finset.mem_range.mp hin
    calc
      X ^ i * Y ^ h i = X ^ i + (Y - 1) *
          (X ^ i * ∑ j ∈ Finset.range H, if j < h i then Y ^ j else 0) := by
        rw [weighted_height_expansion Y (h i) H (hBound i hil)]
        ring
      _ = _ := by
        congr 1
        congr 1
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro j hj
        have hiff := hThreshold i hil j (Finset.mem_range.mp hj)
        by_cases hji : j < h i
        · simp [hji, hiff.mp hji, mul_comm]
        · have hnot : ¬ell j ≤ i := fun hc => hji (hiff.mpr hc)
          simp [hji, hnot]
  calc
    _ = ∑ i ∈ Finset.range n, (X ^ i + (Y - 1) *
        ∑ j ∈ Finset.range H, Y ^ j * (if ell j ≤ i then X ^ i else 0)) :=
      Finset.sum_congr rfl hi
    _ = (∑ i ∈ Finset.range n, X ^ i) + (Y - 1) *
        ∑ i ∈ Finset.range n, ∑ j ∈ Finset.range H,
          Y ^ j * (if ell j ≤ i then X ^ i else 0) := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum]
    _ = _ := by
      rw [Finset.sum_comm]
      simp only [Finset.mul_sum]

/-- Exact denominator-free weighted suffix/threshold recurrence. Heights
and thresholds are supplied, and all boundary hypotheses are explicit. -/
theorem weighted_threshold_recurrence {R : Type*} [CommRing R]
    (X Y : R) (n H : ℕ) (h ell : ℕ → ℕ)
    (hBound : ∀ i < n, h i ≤ H)
    (ellBound : ∀ j < H, ell j ≤ n)
    (hThreshold : ∀ i < n, ∀ j < H, j < h i ↔ ell j ≤ i) :
    (1 - X) * (∑ i ∈ Finset.range n, X ^ i * Y ^ h i) =
      1 - X ^ n * Y ^ H + (Y - 1) *
        (∑ j ∈ Finset.range H, Y ^ j * X ^ ell j) := by
  rw [weighted_threshold_expansion X Y n H h ell hBound hThreshold, mul_add,
      weighted_geometric_identity]
  have hSuffix :
      (1 - X) * ((Y - 1) * ∑ j ∈ Finset.range H,
        Y ^ j * (∑ i ∈ Finset.range n, if ell j ≤ i then X ^ i else 0)) =
      (Y - 1) * ∑ j ∈ Finset.range H, Y ^ j * (X ^ ell j - X ^ n) := by
    calc
      _ = (Y - 1) * ∑ j ∈ Finset.range H, Y ^ j *
          ((1 - X) * ∑ i ∈ Finset.range n, if ell j ≤ i then X ^ i else 0) := by
        simp only [Finset.mul_sum, mul_assoc, mul_left_comm, mul_comm]
      _ = _ := by
        congr 1
        apply Finset.sum_congr rfl
        intro j hj
        rw [weighted_suffix_identity X n (ell j) (ellBound j (Finset.mem_range.mp hj))]
  rw [hSuffix]
  have hY : (Y - 1) * (∑ j ∈ Finset.range H, Y ^ j) = Y ^ H - 1 := by
    calc
      _ = -((1 - Y) * (∑ j ∈ Finset.range H, Y ^ j)) := by ring
      _ = _ := by rw [weighted_geometric_identity]; ring
  have hDist : (∑ j ∈ Finset.range H, Y ^ j * (X ^ ell j - X ^ n)) =
      (∑ j ∈ Finset.range H, Y ^ j * X ^ ell j) -
        X ^ n * (∑ j ∈ Finset.range H, Y ^ j) := by
    simp only [mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
    congr 1
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [hDist]
  calc
    _ = 1 - X ^ n - X ^ n * ((Y - 1) *
        (∑ j ∈ Finset.range H, Y ^ j)) +
        (Y - 1) * (∑ j ∈ Finset.range H, Y ^ j * X ^ ell j) := by ring
    _ = _ := by rw [hY]; ring

/-- The actual natural-floor height has the supplied suffix threshold in
the normalized positive-slope case. Subtractions are natural, and b<m
ensures the displayed ceiling numerator is not truncated incorrectly. -/
theorem floor_height_threshold (m a b i j : ℕ)
    (hm : 0 < m) (ha : 0 < a) (hb : b < m) :
    j < (a * i + b) / m ↔ (m * j + m - b + a - 1) / a ≤ i := by
  have hleft : j < (a * i + b) / m ↔ (j + 1) * m ≤ a * i + b := by
    calc
      _ ↔ j + 1 ≤ (a * i + b) / m := by omega
      _ ↔ _ := Nat.le_div_iff_mul_le hm
  have hright : (m * j + m - b + a - 1) / a ≤ i ↔
      m * j + m - b + a - 1 < (i + 1) * a := by
    calc
      _ ↔ (m * j + m - b + a - 1) / a < i + 1 := by omega
      _ ↔ _ := Nat.div_lt_iff_lt_mul ha
  rw [hleft, hright]
  have hj : (j + 1) * m = m * j + m := by ring
  have hi : (i + 1) * a = a * i + a := by ring
  rw [hj, hi]
  omega

/-- Direct arithmetic specialization: the reciprocal finite sum uses the
actual floor heights and ceiling thresholds. It is valid at n=0 as well.
The algorithm's additional a<m condition is not needed for this identity;
it is used separately to obtain a decreasing Euclidean modulus. -/
theorem weighted_floor_reciprocity {R : Type*} [CommRing R]
    (X Y : R) (n m a b : ℕ)
    (hm : 0 < m) (ha : 0 < a) (hb : b < m) :
    (1 - X) * (∑ i ∈ Finset.range n, X ^ i * Y ^ ((a * i + b) / m)) =
      1 - X ^ n * Y ^ ((a * (n - 1) + b) / m) + (Y - 1) *
        (∑ j ∈ Finset.range ((a * (n - 1) + b) / m),
          Y ^ j * X ^ ((m * j + m - b + a - 1) / a)) := by
  by_cases hn : n = 0
  · subst n
    simp [Nat.div_eq_of_lt hb]
  have hnpos : 0 < n := by omega
  apply weighted_threshold_recurrence X Y n ((a * (n - 1) + b) / m)
      (fun i => (a * i + b) / m) (fun j => (m * j + m - b + a - 1) / a)
  · intro i hi
    apply Nat.div_le_div_right
    exact Nat.add_le_add_right (Nat.mul_le_mul_left a (by omega : i ≤ n - 1)) b
  · intro j hj
    have hle := (floor_height_threshold m a b (n - 1) j hm ha hb).mp hj
    omega
  · intro i _ j _
    exact floor_height_threshold m a b i j hm ha hb

#print axioms weighted_geometric_identity
#print axioms weighted_suffix_identity
#print axioms weighted_height_expansion
#print axioms weighted_threshold_expansion
#print axioms weighted_threshold_recurrence
#print axioms floor_height_threshold
#print axioms weighted_floor_reciprocity

end SemiprimeDiscussion
