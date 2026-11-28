import Wimmelbilder.ComparatorBorrow

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! An actual three-state deterministic tensor for a full retained carry
row. All multiplicand and endpoint bits remain inputs or outputs.
The state is not an affine-list index. -/

inductive RowCarryState where
  | idle
  | addZero
  | addOne
  deriving DecidableEq

def rowSelector : RowCarryState → ℕ
  | .idle => 0
  | .addZero => 1
  | .addOne => 1

def rowCarry : RowCarryState → ℕ
  | .idle => 0
  | .addZero => 0
  | .addOne => 1

def rowInitial (digit incomingLow : Bool) : RowCarryState :=
  if digit = incomingLow then .idle else
    if incomingLow then .addOne else .addZero

def rowStep : RowCarryState → Bool → Bool → Bool × RowCarryState
  | .idle, _, c => (c, .idle)
  | .addZero, a, c => (a ^^ c, if a && c then .addOne else .addZero)
  | .addOne, a, c => (!(a ^^ c), if a || c then .addOne else .addZero)

theorem row_state_carry_bit (s : RowCarryState) : rowCarry s ≤ 1 := by
  cases s <;> decide

theorem row_initial_selector (digit incomingLow : Bool) :
    rowSelector (rowInitial digit incomingLow) = (digit ^^ incomingLow).toNat := by
  cases digit <;> cases incomingLow <;> decide

theorem row_initial_equation (digit incomingLow : Bool) :
    incomingLow.toNat + rowSelector (rowInitial digit incomingLow) =
      digit.toNat + 2 * rowCarry (rowInitial digit incomingLow) := by
  cases digit <;> cases incomingLow <;> decide

theorem row_step_selector (s : RowCarryState) (a c : Bool) :
    rowSelector (rowStep s a c).2 = rowSelector s := by
  cases s <;> cases a <;> cases c <;> decide

theorem row_step_equation (s : RowCarryState) (a c : Bool) :
    2 * rowCarry (rowStep s a c).2 + (rowStep s a c).1.toNat =
      rowCarry s + c.toNat + rowSelector s * a.toNat := by
  cases s <;> cases a <;> cases c <;> decide

/-- No additional state path is hidden in a local arithmetic equality. -/
theorem row_step_unique (s next : RowCarryState) (a c output : Bool) :
    (rowSelector next = rowSelector s ∧
      2 * rowCarry next + output.toNat =
        rowCarry s + c.toNat + rowSelector s * a.toNat) ↔
      (output, next) = rowStep s a c := by
  cases s <;> cases next <;> cases a <;> cases c <;> cases output <;> decide

def rowRun (a c : ℕ → Bool) (initial : RowCarryState) : ℕ → RowCarryState
  | 0 => initial
  | n + 1 => (rowStep (rowRun a c initial n) (a n) (c n)).2

def rowOutputBit (a c : ℕ → Bool) (initial : RowCarryState) (n : ℕ) : Bool :=
  (rowStep (rowRun a c initial n) (a n) (c n)).1

theorem row_run_selector (a c : ℕ → Bool) (initial : RowCarryState) (n : ℕ) :
    rowSelector (rowRun a c initial n) = rowSelector initial := by
  induction n with
  | zero => rfl
  | succ n ih =>
      change rowSelector (rowStep (rowRun a c initial n) (a n) (c n)).2 = _
      rw [row_step_selector, ih]

theorem row_run_step_equation (a c : ℕ → Bool) (initial : RowCarryState) (n : ℕ) :
    2 * rowCarry (rowRun a c initial (n + 1)) +
        (rowOutputBit a c initial n).toNat =
      rowCarry (rowRun a c initial n) + (c n).toNat +
        rowSelector initial * (a n).toNat := by
  have h := row_step_equation (rowRun a c initial n) (a n) (c n)
  rw [row_run_selector] at h
  exact h

theorem row_run_path_unique (a c : ℕ → Bool) (initial : RowCarryState)
    (states : ℕ → RowCarryState) (outputs : ℕ → Bool) (n : ℕ)
    (hstart : states 0 = initial)
    (hstep : ∀ i < n,
      rowSelector (states (i + 1)) = rowSelector (states i) ∧
      2 * rowCarry (states (i + 1)) + (outputs i).toNat =
        rowCarry (states i) + (c i).toNat +
          rowSelector (states i) * (a i).toNat) :
    (∀ i ≤ n, states i = rowRun a c initial i) ∧
      (∀ i < n, outputs i = rowOutputBit a c initial i) := by
  have hs : ∀ i ≤ n, states i = rowRun a c initial i := by
    intro i hi
    induction i with
    | zero => exact hstart
    | succ i ih =>
        have prev := ih (by omega)
        have he := (row_step_unique (states i) (states (i + 1))
          (a i) (c i) (outputs i)).mp (hstep i (by omega))
        have hn := congrArg Prod.snd he
        simpa only [prev, rowRun] using hn
  refine ⟨hs, ?_⟩
  intro i hi
  have he := (row_step_unique (states i) (states (i + 1))
    (a i) (c i) (outputs i)).mp (hstep i hi)
  have ho := congrArg Prod.fst he
  simpa only [hs i (by omega), rowOutputBit] using ho

theorem prefix_word_scale (digits : ℕ → ℕ) (s n : ℕ) :
    prefixWord (fun i => s * digits i) n = s * prefixWord digits n := by
  induction n with
  | zero => simp [prefixWord]
  | succ n ih =>
      simp only [prefixWord, ih]
      ring

theorem boolean_prefix_word_bound (bits : ℕ → Bool) (n : ℕ) :
    prefixWord (fun i => (bits i).toNat) n < 2 ^ n := by
  induction n with
  | zero => simp [prefixWord]
  | succ n ih =>
      rw [prefixWord, pow_succ]
      have hb : (bits n).toNat ≤ 1 := by cases bits n <;> decide
      have hm := Nat.mul_le_mul_left (2 ^ n) hb
      simp only [Nat.mul_one] at hm
      omega

/-- The top carry is the final output bit; it is not privately discarded. -/
def rowOutputWord (a c : ℕ → Bool) (initial : RowCarryState) (n : ℕ) : ℕ :=
  prefixWord (fun i => (rowOutputBit a c initial i).toNat) n +
    2 ^ n * rowCarry (rowRun a c initial n)

theorem row_output_word_bound (a c : ℕ → Bool) (initial : RowCarryState) (n : ℕ) :
    rowOutputWord a c initial n < 2 ^ (n + 1) := by
  have hp := boolean_prefix_word_bound (rowOutputBit a c initial) n
  have hc := row_state_carry_bit (rowRun a c initial n)
  unfold rowOutputWord
  rw [pow_succ]
  have hb : rowCarry (rowRun a c initial n) = 0 ∨
      rowCarry (rowRun a c initial n) = 1 := by omega
  rcases hb with h | h <;> rw [h] <;> simp only [Nat.mul_zero, Nat.mul_one] <;> omega

theorem row_output_word_telescope (a c : ℕ → Bool) (initial : RowCarryState) (n : ℕ) :
    rowOutputWord a c initial n =
      prefixWord (fun i => (c i).toNat) n +
        rowSelector initial * prefixWord (fun i => (a i).toNat) n + rowCarry initial := by
  have ht := carry_state_telescope (fun i => rowCarry (rowRun a c initial i))
    (fun i => (rowOutputBit a c initial i).toNat)
    (fun i => (c i).toNat + rowSelector initial * (a i).toNat) 1 n (by
      intro i _
      simpa only [Nat.one_mul, Nat.add_assoc] using
        row_run_step_equation a c initial i)
  rw [prefix_word_add, prefix_word_scale] at ht
  simpa only [rowOutputWord, rowRun, Nat.one_mul,
    Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using ht

/-- Exact full retained-row readout from its actual deterministic three-state
construction. a and c here contain all bits above the low bit. -/
theorem row_output_word_equation (a c : ℕ → Bool) (digit incomingLow : Bool) (n : ℕ) :
    2 * rowOutputWord a c (rowInitial digit incomingLow) n + digit.toNat =
      incomingLow.toNat + 2 * prefixWord (fun i => (c i).toNat) n +
        rowSelector (rowInitial digit incomingLow) *
          (1 + 2 * prefixWord (fun i => (a i).toNat) n) := by
  rw [row_output_word_telescope]
  have hi := row_initial_equation digit incomingLow
  calc
    _ = 2 * prefixWord (fun i => (c i).toNat) n +
        2 * (rowSelector (rowInitial digit incomingLow) *
          prefixWord (fun i => (a i).toNat) n) +
        (digit.toNat + 2 * rowCarry (rowInitial digit incomingLow)) := by ring
    _ = _ := by rw [← hi]; ring

/-- A supplied natural endpoint satisfies the row iff it is the constructed
output. This preserves the full endpoint, not one selected prefix value. -/
theorem row_output_word_iff (a c : ℕ → Bool) (digit incomingLow : Bool) (n D : ℕ) :
    (2 * D + digit.toNat =
      incomingLow.toNat + 2 * prefixWord (fun i => (c i).toNat) n +
        rowSelector (rowInitial digit incomingLow) *
          (1 + 2 * prefixWord (fun i => (a i).toNat) n)) ↔
      D = rowOutputWord a c (rowInitial digit incomingLow) n := by
  have h := row_output_word_equation a c digit incomingLow n
  omega

#print axioms row_initial_selector
#print axioms row_initial_equation
#print axioms row_step_selector
#print axioms row_step_equation
#print axioms row_step_unique
#print axioms row_run_selector
#print axioms row_run_path_unique
#print axioms boolean_prefix_word_bound
#print axioms row_output_word_bound
#print axioms row_output_word_telescope
#print axioms row_output_word_equation
#print axioms row_output_word_iff

end SemiprimeDiscussion
