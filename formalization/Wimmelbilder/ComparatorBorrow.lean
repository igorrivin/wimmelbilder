import Wimmelbilder.CarryStateTelescope
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact local subtraction and a supplied-row borrow telescope. The
    rows yield a width-two state certificate for nonnegative differences.
    A supplied Boolean-mask union also gives the exact parallel product.
    The binomial/series chain identity, construction cost and contraction
    with external pins remain separate ordinary arguments. -/

/-- Difference bit when subtracting u and the incoming borrow from w. -/
def comparatorDifferenceBit (u w incoming : Bool) : Bool :=
  (w ^^ u) ^^ incoming

/-- The outgoing binary borrow; this is a two-state deterministic step. -/
def comparatorBorrowBit (u w incoming : Bool) : Bool :=
  ((!w) && (u || incoming)) || (u && incoming)

theorem comparator_borrow_step (u w incoming : Bool) :
    w.toNat + 2 * (comparatorBorrowBit u w incoming).toNat =
      u.toNat + incoming.toNat + (comparatorDifferenceBit u w incoming).toNat := by
  cases u <;> cases w <;> cases incoming <;> rfl

/-- Conversely a valid bit row has precisely the stated difference and
    next borrow, so this local tensor has no extra state extensions. -/
theorem comparator_borrow_step_unique (u w incoming difference outgoing : Bool) :
    (w.toNat + 2 * outgoing.toNat = u.toNat + incoming.toNat + difference.toNat) ↔
      difference = comparatorDifferenceBit u w incoming ∧
      outgoing = comparatorBorrowBit u w incoming := by
  have h : ∀ u w incoming difference outgoing : Bool,
      (w.toNat + 2 * outgoing.toNat = u.toNat + incoming.toNat + difference.toNat) ↔
        difference = comparatorDifferenceBit u w incoming ∧
        outgoing = comparatorBorrowBit u w incoming := by decide
  exact h u w incoming difference outgoing

theorem prefix_word_add (u d : ℕ → ℕ) (n : ℕ) :
    prefixWord (fun j => u j + d j) n = prefixWord u n + prefixWord d n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [prefixWord, ih, Nat.mul_add]
    omega

/-- Natural subtraction identity from all supplied borrow rows. -/
theorem comparator_borrow_telescope (borrow u w difference : ℕ → ℕ) (n : ℕ)
    (hRows : ∀ j < n,
      w j + 2 * borrow (j + 1) = u j + borrow j + difference j) :
    prefixWord w n + 2 ^ n * borrow n =
      prefixWord u n + prefixWord difference n + borrow 0 := by
  have h := carry_state_telescope borrow w (fun j => u j + difference j) 1 n (by
    intro j hj
    have hRow := hRows j hj
    omega)
  rw [prefix_word_add] at h
  simpa only [one_mul, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using h

/-- Zero endpoint borrows certify the exact nonnegative word difference. -/
theorem comparator_borrow_zero_endpoints (borrow u w difference : ℕ → ℕ) (n : ℕ)
    (hRows : ∀ j < n,
      w j + 2 * borrow (j + 1) = u j + borrow j + difference j)
    (hStart : borrow 0 = 0) (hEnd : borrow n = 0) :
    prefixWord w n = prefixWord u n + prefixWord difference n := by
  have h := comparator_borrow_telescope borrow u w difference n hRows
  simpa only [hStart, hEnd, Nat.mul_zero, Nat.add_zero] using h

/-- With supplied difference-word and final-bit bounds, final borrow zero is exactly the
    nonnegative-comparison condition. No modular inference is substituted
    for the verified natural-number telescope. -/
theorem comparator_final_borrow_iff (borrow u w difference : ℕ → ℕ) (n : ℕ)
    (hRows : ∀ j < n,
      w j + 2 * borrow (j + 1) = u j + borrow j + difference j)
    (hStart : borrow 0 = 0) (hBorrow : borrow n ≤ 1)
    (hDifference : prefixWord difference n < 2 ^ n) :
    borrow n = 0 ↔ prefixWord u n ≤ prefixWord w n := by
  have h := comparator_borrow_telescope borrow u w difference n hRows
  rw [hStart, Nat.add_zero] at h
  have hEither : borrow n = 0 ∨ borrow n = 1 := by omega
  rcases hEither with hZero | hOne
  · rw [hZero, Nat.mul_zero, Nat.add_zero] at h
    omega
  · rw [hOne, Nat.mul_one] at h
    omega

/-- Coordinate form of avoiding a mask; no bit-position enumeration is
    assumed in this predicate. -/
def comparatorMaskAvoid {I : Type*} (difference mask : I → Bool) : Prop :=
  ∀ i, (difference i && mask i) = false

/-- Two simultaneous mask exclusions are exactly their bitwise union. -/
theorem comparator_mask_union {I : Type*} (difference a b : I → Bool) :
    comparatorMaskAvoid difference (fun i => a i || b i) ↔
      comparatorMaskAvoid difference a ∧ comparatorMaskAvoid difference b := by
  have hbit : ∀ d a b : Bool,
      ((d && (a || b)) = false ↔ ((d && a) = false ∧ (d && b) = false)) := by decide
  constructor
  · intro h
    exact ⟨fun i => ((hbit _ _ _).mp (h i)).1,
      fun i => ((hbit _ _ _).mp (h i)).2⟩
  · rintro ⟨ha, hb⟩ i
    exact (hbit _ _ _).mpr ⟨ha i, hb i⟩

/-- Pointwise parallel composition retains the same comparison condition
    and unions the masks. Taking P to be u <= w is a supplied pullback;
    integer-difference bit acquisition is not performed by this theorem. -/
theorem comparator_parallel_product {I R : Type*} [Semiring R]
    (P : Prop) [Decidable P] (difference a b : I → Bool)
    [Decidable (comparatorMaskAvoid difference a)]
    [Decidable (comparatorMaskAvoid difference b)]
    [Decidable (comparatorMaskAvoid difference (fun i => a i || b i))] :
    (if P ∧ comparatorMaskAvoid difference a then (1 : R) else 0) *
      (if P ∧ comparatorMaskAvoid difference b then (1 : R) else 0) =
      if P ∧ comparatorMaskAvoid difference (fun i => a i || b i) then 1 else 0 := by
  by_cases hp : P <;> by_cases ha : comparatorMaskAvoid difference a <;>
    by_cases hb : comparatorMaskAvoid difference b <;>
    simp [hp, ha, hb, comparator_mask_union]

#print axioms comparator_borrow_step
#print axioms comparator_borrow_step_unique
#print axioms prefix_word_add
#print axioms comparator_borrow_telescope
#print axioms comparator_borrow_zero_endpoints
#print axioms comparator_final_borrow_iff
#print axioms comparator_mask_union
#print axioms comparator_parallel_product

end SemiprimeDiscussion
