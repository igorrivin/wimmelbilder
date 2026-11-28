import Wimmelbilder.ConstantGeometryDescent
import Wimmelbilder.OneHotPrefixReadout

namespace SemiprimeDiscussion

set_option autoImplicit false
attribute [local instance] Classical.propDecidable

/-! Actual alternating four-label fibers and balanced odd-rank cuts.
The finite candidate calculation and rounded mass contraction are checked;
acquiring the needed local relation or a useful endpoint template is not. -/

def alternatingFourCode (i : Fin 4) : ZMod 2 :=
  if i.val % 2 = 0 then 1 else 0

def alternatingFourRows (r : Bool) : Fin 4 → ZMod 2 :=
  if r then alternatingFourCode else fun _ => 1

def alternatingFourValues (b : ZMod 2) (r : Bool) : ZMod 2 :=
  if r then b else 1

/-- The actual one-hot candidate test for the two valued equations is
exactly equality with the alternating column code. -/
theorem alternating_four_candidates_iff (b : ZMod 2) (i : Fin 4) :
    i ∈ oneHotCandidates alternatingFourRows (alternatingFourValues b) ↔
      alternatingFourCode i = b := by
  simp only [oneHotCandidates, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · intro h
    exact h true
  · intro h r
    cases r
    · rfl
    · exact h

theorem alternating_four_code_fibers (i : Fin 4) :
    (alternatingFourCode i = 1 ↔ i = 0 ∨ i = 2) ∧
      (alternatingFourCode i = 0 ↔ i = 1 ∨ i = 3) := by
  exact (by decide : ∀ i : Fin 4,
    (alternatingFourCode i = 1 ↔ i = 0 ∨ i = 2) ∧
      (alternatingFourCode i = 0 ↔ i = 1 ∨ i = 3)) i

def fourRankCell (mass : ℕ) (i : Fin 4) (rank : ℕ) : Prop :=
  i.val * mass / 4 ≤ rank ∧ rank < (i.val + 1) * mass / 4

/-- Every candidate integer is inside one of the two stated rank hulls.
The calculation uses the actual four cell endpoints and actual code. -/
theorem alternating_four_candidate_rank_hull (mass rank : ℕ)
    (b : ZMod 2) (i : Fin 4) (hc : alternatingFourCode i = b)
    (hr : fourRankCell mass i rank) :
    if b = 1 then rank < 3 * mass / 4
      else mass / 4 ≤ rank ∧ rank < mass := by
  have hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 :=
    (by decide : ∀ j : Fin 4, j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3) i
  rcases hi with rfl | rfl | rfl | rfl
  all_goals
    simp [alternatingFourCode] at hc
    subst b
    simp [fourRankCell] at hr ⊢
    omega

def oddFourCut (ell r j : ℕ) : ℕ :=
  2 * (ell / 2 + j * oddIntervalMass ell r / 4)

/-- Three genuine physical cuts create four positive odd-mass pieces.
The masses are computed from the actual closed integer intervals. -/
theorem odd_four_piece_masses (ell r : ℕ) (hm : 4 ≤ oddIntervalMass ell r) :
    ell < oddFourCut ell r 1 ∧ oddFourCut ell r 1 < oddFourCut ell r 2 ∧
      oddFourCut ell r 2 < oddFourCut ell r 3 ∧ oddFourCut ell r 3 ≤ r ∧
      oddIntervalMass ell (oddFourCut ell r 1 - 1) = oddIntervalMass ell r / 4 ∧
      oddIntervalMass (oddFourCut ell r 1) (oddFourCut ell r 2 - 1) =
        oddIntervalMass ell r / 2 - oddIntervalMass ell r / 4 ∧
      oddIntervalMass (oddFourCut ell r 2) (oddFourCut ell r 3 - 1) =
        3 * oddIntervalMass ell r / 4 - oddIntervalMass ell r / 2 ∧
      oddIntervalMass (oddFourCut ell r 3) r =
        oddIntervalMass ell r - 3 * oddIntervalMass ell r / 4 := by
  unfold oddFourCut oddIntervalMass at *
  omega

/-- The two code-fiber hulls are physical intervals, including the
intermediate excluded piece. Their exact masses obey the rounded bound. -/
theorem odd_four_hull_masses (ell r : ℕ) (hm : 4 ≤ oddIntervalMass ell r) :
    oddIntervalMass ell (oddFourCut ell r 3 - 1) = 3 * oddIntervalMass ell r / 4 ∧
      oddIntervalMass (oddFourCut ell r 1) r =
        oddIntervalMass ell r - oddIntervalMass ell r / 4 ∧
      oddIntervalMass ell (oddFourCut ell r 3 - 1) ≤
        oddIntervalMass ell r - oddIntervalMass ell r / 4 := by
  unfold oddFourCut oddIntervalMass at *
  omega

theorem rounded_three_quarter_identity (mass : ℕ) :
    mass - mass / 4 = (3 * mass + 3) / 4 := by omega

/-- One can use a uniform contraction factor even at the smallest active
integer masses; the exact ceiling is retained in the stronger statements. -/
theorem rounded_three_quarter_uniform (mass : ℕ) (hm : 4 ≤ mass) :
    7 * (mass - mass / 4) ≤ 6 * mass := by omega

def fourPieceNextBound (mass : ℕ) : ℕ :=
  if mass ≤ 3 then mass else mass - mass / 4

/-- The positive-part shifted mass contracts despite integer rounding.
The stopped extension allows any nonincreasing terminal mass at most three. -/
theorem four_piece_shifted_contract (mass next : ℕ)
    (hn : next ≤ fourPieceNextBound mass) :
    4 * (next - 3) ≤ 3 * (mass - 3) := by
  unfold fourPieceNextBound at hn
  split_ifs at hn <;> omega

/-- Actual path telescope for the rounded four-piece recurrence. -/
theorem four_piece_shifted_trace (mass : ℕ → ℕ) (steps : ℕ)
    (hstep : ∀ t < steps, mass (t + 1) ≤ fourPieceNextBound (mass t)) :
    4 ^ steps * (mass steps - 3) ≤ 3 ^ steps * (mass 0 - 3) := by
  induction steps with
  | zero => simp
  | succ steps ih =>
      have hp := ih (fun t ht => hstep t (by omega))
      have hs := four_piece_shifted_contract (mass steps) (mass (steps + 1))
        (hstep steps (by omega))
      calc
        4 ^ (steps + 1) * (mass (steps + 1) - 3) =
            4 ^ steps * (4 * (mass (steps + 1) - 3)) := by rw [pow_succ, Nat.mul_assoc]
        _ ≤ 4 ^ steps * (3 * (mass steps - 3)) := Nat.mul_le_mul_left _ hs
        _ = 3 * (4 ^ steps * (mass steps - 3)) := by ac_rfl
        _ ≤ 3 * (3 ^ steps * (mass 0 - 3)) := Nat.mul_le_mul_left _ hp
        _ = 3 ^ (steps + 1) * (mass 0 - 3) := by rw [pow_succ]; ac_rfl

theorem three_quarter_steps_halve (a b c d : ℕ)
    (hab : 4 * b ≤ 3 * a) (hbc : 4 * c ≤ 3 * b) (hcd : 4 * d ≤ 3 * c) :
    2 * d ≤ a := by omega

/-- Three accepted steps halve the shifted mass. Iterating this integer
bound avoids any logarithm or real exponential hypothesis. -/
theorem four_piece_three_step_trace (mass : ℕ → ℕ) (blocks : ℕ)
    (hstep : ∀ t < 3 * blocks, mass (t + 1) ≤ fourPieceNextBound (mass t)) :
    2 ^ blocks * (mass (3 * blocks) - 3) ≤ mass 0 - 3 := by
  induction blocks with
  | zero => simp
  | succ blocks ih =>
      have hp := ih (fun t ht => hstep t (by omega))
      have h1 := four_piece_shifted_contract (mass (3 * blocks))
        (mass (3 * blocks + 1)) (hstep _ (by omega))
      have h2 := four_piece_shifted_contract (mass (3 * blocks + 1))
        (mass (3 * blocks + 2)) (hstep _ (by omega))
      have h3 := four_piece_shifted_contract (mass (3 * blocks + 2))
        (mass (3 * blocks + 3)) (hstep _ (by omega))
      have hs := three_quarter_steps_halve _ _ _ _ h1 h2 h3
      have hb := (Nat.mul_le_mul_left (2 ^ blocks) hs).trans hp
      simpa only [pow_succ, Nat.mul_assoc, Nat.mul_add, Nat.mul_one] using hb

/-- A current interval with at most 2^n odd candidates reaches mass at
most three within 3n accepted rounded contractions, not 3n arbitrary trials. -/
theorem four_piece_descent_terminal (mass : ℕ → ℕ) (bits : ℕ)
    (hinitial : mass 0 ≤ 2 ^ bits)
    (hstep : ∀ t < 3 * bits, mass (t + 1) ≤ fourPieceNextBound (mass t)) :
    mass (3 * bits) ≤ 3 := by
  have hb := four_piece_three_step_trace mass bits hstep
  have hp := Nat.two_pow_pos bits
  by_contra hn
  have hm : 1 ≤ mass (3 * bits) - 3 := by omega
  have hl := Nat.mul_le_mul_left (2 ^ bits) hm
  simp only [Nat.mul_one] at hl
  omega

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.alternating_four_candidates_iff
#print axioms SemiprimeDiscussion.alternating_four_code_fibers
#print axioms SemiprimeDiscussion.alternating_four_candidate_rank_hull
#print axioms SemiprimeDiscussion.odd_four_piece_masses
#print axioms SemiprimeDiscussion.odd_four_hull_masses
#print axioms SemiprimeDiscussion.rounded_three_quarter_identity
#print axioms SemiprimeDiscussion.rounded_three_quarter_uniform
#print axioms SemiprimeDiscussion.four_piece_shifted_contract
#print axioms SemiprimeDiscussion.four_piece_shifted_trace
#print axioms SemiprimeDiscussion.three_quarter_steps_halve
#print axioms SemiprimeDiscussion.four_piece_three_step_trace
#print axioms SemiprimeDiscussion.four_piece_descent_terminal
