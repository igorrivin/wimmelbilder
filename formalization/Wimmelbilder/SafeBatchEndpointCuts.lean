import Mathlib.Data.Nat.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact inverse endpoint arithmetic for a retained source cut. The
partition construction and the acquisition of useful aligned packets are
separate ordinary arguments. No search or runtime claim is assumed here. -/

/-- The ordinary natural ceiling, used only with a positive denominator. -/
def safeEndpointCeil (N d : ℕ) : ℕ := (N + d - 1) / d

theorem safe_endpoint_ceil_le_iff (N d k : ℕ) (hd : 0 < d) :
    safeEndpointCeil N d ≤ k ↔ N ≤ k * d := by
  rw [safeEndpointCeil, Nat.div_le_iff_le_mul hd]
  omega

theorem safe_endpoint_lt_ceil_iff (N d k : ℕ) (hd : 0 < d) :
    k < safeEndpointCeil N d ↔ k * d < N := by
  have h := safe_endpoint_ceil_le_iff N d k hd
  omega

/-- A ceiling value is characterized by its strict lower product and
weak upper product. This also treats N=0 without a special convention. -/
theorem safe_endpoint_ceil_eq_iff (N d b : ℕ)
    (hd : 0 < d) (hb : 0 < b) :
    safeEndpointCeil N d = b ↔ (b - 1) * d < N ∧ N ≤ b * d := by
  have hlo := safe_endpoint_lt_ceil_iff N d (b - 1) hd
  have hhi := safe_endpoint_ceil_le_iff N d b hd
  omega

/-- The actual upper cofactor endpoint has this exact inverse interval. -/
theorem safe_floor_endpoint_inverse (N b c : ℕ)
    (hb : 1 < b) (hc : 0 < c) :
    N / c + 1 = b ↔ N / b + 1 ≤ c ∧ c ≤ N / (b - 1) := by
  have hleft := Nat.le_div_iff_mul_le (k := c) hc (x := b - 1) (y := N)
  have hright := Nat.div_lt_iff_lt_mul (x := N) (k := c) (y := b) hc
  have hlow := Nat.div_lt_iff_lt_mul (x := N) (k := b) (y := c) (by omega)
  have hhigh := Nat.le_div_iff_mul_le (k := b - 1) (by omega)
    (x := c) (y := N)
  rw [Nat.mul_comm c b] at hlow
  rw [Nat.mul_comm c (b - 1)] at hhigh
  omega

/-- The actual lower cofactor endpoint has a different strictness and
therefore a different inverse interval. -/
theorem safe_ceil_endpoint_inverse (N b c : ℕ)
    (hb : 1 < b) (hc : 3 ≤ c) :
    safeEndpointCeil N (c - 1) = b ↔
      safeEndpointCeil N b + 1 ≤ c ∧
        c ≤ safeEndpointCeil N (b - 1) := by
  have hval := safe_endpoint_ceil_eq_iff N (c - 1) b (by omega) (by omega)
  have hlow := safe_endpoint_ceil_le_iff N b (c - 1) (by omega)
  have hhigh := safe_endpoint_lt_ceil_iff N (b - 1) (c - 1) (by omega)
  rw [Nat.mul_comm (c - 1) b] at hlow
  rw [Nat.mul_comm (c - 1) (b - 1)] at hhigh
  omega

/-- An interval intersection supplies an actual least admissible cut. -/
theorem safe_bounded_cut_exists (S L U : ℕ) :
    (∃ c : ℕ, 3 ≤ c ∧ c ≤ S ∧ L ≤ c ∧ c ≤ U) ↔
      max 3 L ≤ min S U := by
  constructor
  · rintro ⟨c, hc, hS, hL, hU⟩
    omega
  · intro h
    exact ⟨max 3 L, by omega, by omega, by omega, by omega⟩

theorem safe_floor_endpoint_bounded (N S b : ℕ) (hb : 1 < b) :
    (∃ c : ℕ, 3 ≤ c ∧ c ≤ S ∧ N / c + 1 = b) ↔
      max 3 (N / b + 1) ≤ min S (N / (b - 1)) := by
  rw [← safe_bounded_cut_exists]
  constructor
  · rintro ⟨c, hc, hS, heq⟩
    exact ⟨c, hc, hS, (safe_floor_endpoint_inverse N b c hb (by omega)).1 heq⟩
  · rintro ⟨c, hc, hS, hL, hU⟩
    exact ⟨c, hc, hS, (safe_floor_endpoint_inverse N b c hb (by omega)).2 ⟨hL, hU⟩⟩

theorem safe_ceil_endpoint_bounded (N S b : ℕ) (hb : 1 < b) :
    (∃ c : ℕ, 3 ≤ c ∧ c ≤ S ∧ safeEndpointCeil N (c - 1) = b) ↔
      max 3 (safeEndpointCeil N b + 1) ≤
        min S (safeEndpointCeil N (b - 1)) := by
  rw [← safe_bounded_cut_exists]
  constructor
  · rintro ⟨c, hc, hS, heq⟩
    exact ⟨c, hc, hS, (safe_ceil_endpoint_inverse N b c hb hc).1 heq⟩
  · rintro ⟨c, hc, hS, hL, hU⟩
    exact ⟨c, hc, hS, (safe_ceil_endpoint_inverse N b c hb hc).2 ⟨hL, hU⟩⟩

/-- All three physical boundaries contributed by one internal source cut. -/
def safeCutGenerates (N c b : ℕ) : Prop :=
  c = b ∨ N / c + 1 = b ∨ safeEndpointCeil N (c - 1) = b

/-- A finite arithmetic test, without enumeration of possible source cuts. -/
def safeEndpointAdmissible (N S b : ℕ) : Prop :=
  (3 ≤ b ∧ b ≤ S) ∨
    max 3 (N / b + 1) ≤ min S (N / (b - 1)) ∨
    max 3 (safeEndpointCeil N b + 1) ≤
      min S (safeEndpointCeil N (b - 1))

/-- The test is equivalent to an actual source cut producing the endpoint;
its denominator guards are discharged from b>1 and c≥3. -/
theorem safe_endpoint_admissible_iff (N S b : ℕ) (hb : 1 < b) :
    (∃ c : ℕ, 3 ≤ c ∧ c ≤ S ∧ safeCutGenerates N c b) ↔
      safeEndpointAdmissible N S b := by
  constructor
  · rintro ⟨c, hc, hS, heq | heq | heq⟩
    · exact Or.inl (by simpa [heq] using And.intro hc hS)
    · exact Or.inr (Or.inl ((safe_floor_endpoint_bounded N S b hb).1 ⟨c, hc, hS, heq⟩))
    · exact Or.inr (Or.inr ((safe_ceil_endpoint_bounded N S b hb).1 ⟨c, hc, hS, heq⟩))
  · rintro (⟨hb3, hbS⟩ | hfloor | hceil)
    · exact ⟨b, hb3, hbS, Or.inl rfl⟩
    · obtain ⟨c, hc, hS, heq⟩ := (safe_floor_endpoint_bounded N S b hb).2 hfloor
      exact ⟨c, hc, hS, Or.inr (Or.inl heq)⟩
    · obtain ⟨c, hc, hS, heq⟩ := (safe_ceil_endpoint_bounded N S b hb).2 hceil
      exact ⟨c, hc, hS, Or.inr (Or.inr heq)⟩

/-- Two adjacent physical boundaries represent the same odd-index cut. -/
theorem safe_physical_to_odd_boundary (b u : ℕ) :
    b / 2 = u ↔ b = 2 * u ∨ b = 2 * u + 1 := by
  omega

/-- For a positive odd-index boundary, checking its two physical lifts
is exactly equivalent to finding a genuine admissible source cut. -/
theorem safe_odd_endpoint_admissible_iff (N S u : ℕ) (hu : 0 < u) :
    (∃ c b : ℕ, 3 ≤ c ∧ c ≤ S ∧ safeCutGenerates N c b ∧ b / 2 = u) ↔
      safeEndpointAdmissible N S (2 * u) ∨
        safeEndpointAdmissible N S (2 * u + 1) := by
  constructor
  · rintro ⟨c, b, hc, hS, hgen, hodd⟩
    rcases (safe_physical_to_odd_boundary b u).1 hodd with heq | heq
    · subst b
      exact Or.inl ((safe_endpoint_admissible_iff N S (2 * u) (by omega)).1 ⟨c, hc, hS, hgen⟩)
    · subst b
      exact Or.inr ((safe_endpoint_admissible_iff N S (2 * u + 1) (by omega)).1 ⟨c, hc, hS, hgen⟩)
  · intro h
    rcases h with h | h
    · obtain ⟨c, hc, hS, hgen⟩ := (safe_endpoint_admissible_iff N S (2 * u) (by omega)).2 h
      exact ⟨c, 2 * u, hc, hS, hgen, by omega⟩
    · obtain ⟨c, hc, hS, hgen⟩ := (safe_endpoint_admissible_iff N S (2 * u + 1) (by omega)).2 h
      exact ⟨c, 2 * u + 1, hc, hS, hgen, by omega⟩

#print axioms safe_endpoint_ceil_le_iff
#print axioms safe_endpoint_lt_ceil_iff
#print axioms safe_endpoint_ceil_eq_iff
#print axioms safe_floor_endpoint_inverse
#print axioms safe_ceil_endpoint_inverse
#print axioms safe_bounded_cut_exists
#print axioms safe_floor_endpoint_bounded
#print axioms safe_ceil_endpoint_bounded
#print axioms safe_endpoint_admissible_iff
#print axioms safe_physical_to_odd_boundary
#print axioms safe_odd_endpoint_admissible_iff

end SemiprimeDiscussion
