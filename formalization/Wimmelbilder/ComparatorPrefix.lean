import Mathlib.Data.ZMod.Basic
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! An arbitrary-length, most-significant-bit-first comparator. Its
    positive first-difference expansion, three-state fold, and numeric
    word comparison agree exactly. Internal state paths are deterministic.
    Acquisition cost, minimum affine profile and sampler laws are not
    formalized here. -/

abbrev BitPairs := List (Bool × Bool)

def comparatorWord (pick : Bool × Bool → Bool) : BitPairs → ℕ
  | [] => 0
  | p :: rest => (pick p).toNat * 2 ^ rest.length + comparatorWord pick rest

def comparatorAccept : BitPairs → Bool → Bool
  | [], tie => tie
  | (a, b) :: rest, tie => if a = b then comparatorAccept rest tie else (!a && b)

def comparatorAllEqual : BitPairs → Bool
  | [] => true
  | (a, b) :: rest => if a = b then comparatorAllEqual rest else false

/-- Natural sum of strict first-difference branches. Every later branch
    carries the equality guard from every preceding bit position. -/
def comparatorFirstDifferenceMass : BitPairs → ℕ
  | [] => 0
  | (a, b) :: rest =>
      (if a = false ∧ b = true then 1 else 0) +
      (if a = b then comparatorFirstDifferenceMass rest else 0)

theorem comparator_word_bound (pick : Bool × Bool → Bool) (bits : BitPairs) :
    comparatorWord pick bits < 2 ^ bits.length := by
  induction bits with
  | nil => simp [comparatorWord]
  | cons p rest ih =>
    simp only [comparatorWord, List.length_cons, pow_succ]
    cases pick p <;> simp [Bool.toNat] <;> omega

/-- Exact comparison of the represented natural words, with a supplied
    acceptance bit for equal words. -/
theorem comparator_accept_iff (bits : BitPairs) (tie : Bool) :
    comparatorAccept bits tie = true ↔
      comparatorWord Prod.fst bits < comparatorWord Prod.snd bits ∨
      (comparatorWord Prod.fst bits = comparatorWord Prod.snd bits ∧ tie = true) := by
  induction bits with
  | nil => simp [comparatorAccept, comparatorWord]
  | cons p rest ih =>
    obtain ⟨a, b⟩ := p
    have ha := comparator_word_bound Prod.fst rest
    have hb := comparator_word_bound Prod.snd rest
    cases a <;> cases b <;>
      simp [comparatorAccept, comparatorWord, Bool.toNat, ih] <;> omega

/-- The positive prefix expansion is an exact natural indicator identity,
    not merely an equality after reduction modulo two. -/
theorem comparator_prefix_nat (bits : BitPairs) (tie : Bool) :
    (if comparatorAccept bits tie = true then (1 : ℕ) else 0) =
      comparatorFirstDifferenceMass bits +
        (if comparatorAllEqual bits = true then
          (if tie = true then 1 else 0) else 0) := by
  induction bits with
  | nil => cases tie <;> rfl
  | cons p rest ih =>
    obtain ⟨a, b⟩ := p
    cases a <;> cases b <;>
      simp [comparatorAccept, comparatorAllEqual, comparatorFirstDifferenceMass, ih]

/-- At most one strict first-difference branch or equality branch holds.
    Hence the natural expansion has no hidden multiplicities. -/
theorem comparator_prefix_disjoint (bits : BitPairs) :
    comparatorFirstDifferenceMass bits +
      (if comparatorAllEqual bits = true then 1 else 0) ≤ 1 := by
  have h := comparator_prefix_nat bits true
  simp only [ite_true] at h
  rw [← h]
  split <;> decide

/-- Casting the same disjoint positive expansion gives its exact parity
    interface; this theorem does not require division or averaging. -/
theorem comparator_prefix_parity (bits : BitPairs) (tie : Bool) :
    (if comparatorAccept bits tie = true then (1 : ZMod 2) else 0) =
      (comparatorFirstDifferenceMass bits : ZMod 2) +
        (if comparatorAllEqual bits = true then
          (if tie = true then 1 else 0) else 0) := by
  simpa using congrArg (fun n : ℕ => (n : ZMod 2)) (comparator_prefix_nat bits tie)

inductive ComparatorState where
  | less | equal | greater
  deriving DecidableEq

def comparatorStep : ComparatorState → Bool × Bool → ComparatorState
  | .less, _ => .less
  | .greater, _ => .greater
  | .equal, (a, b) => if a = b then .equal else if a = false then .less else .greater

def comparatorFold : ComparatorState → BitPairs → ComparatorState
  | state, [] => state
  | state, p :: rest => comparatorFold (comparatorStep state p) rest

def comparatorStateAccept : ComparatorState → Bool → Bool
  | .less, _ => true
  | .equal, tie => tie
  | .greater, _ => false

theorem comparator_fold_less (bits : BitPairs) :
    comparatorFold .less bits = .less := by
  induction bits with
  | nil => rfl
  | cons p rest ih => simpa [comparatorFold, comparatorStep] using ih

theorem comparator_fold_greater (bits : BitPairs) :
    comparatorFold .greater bits = .greater := by
  induction bits with
  | nil => rfl
  | cons p rest ih => simpa [comparatorFold, comparatorStep] using ih

/-- The three-state scan computes the same retained-word function for
    every word length and every tie-acceptance bit. -/
theorem comparator_fold_accept (bits : BitPairs) (tie : Bool) :
    comparatorStateAccept (comparatorFold .equal bits) tie = comparatorAccept bits tie := by
  induction bits with
  | nil => rfl
  | cons p rest ih =>
    obtain ⟨a, b⟩ := p
    cases a <;> cases b
    · simpa [comparatorFold, comparatorStep, comparatorAccept] using ih
    · simp [comparatorFold, comparatorStep, comparatorStateAccept, comparatorAccept,
        comparator_fold_less]
    · simp [comparatorFold, comparatorStep, comparatorStateAccept, comparatorAccept,
        comparator_fold_greater]
    · simpa [comparatorFold, comparatorStep, comparatorAccept] using ih

/-- The state-machine interface is a comparison of the original words,
    so sharing prefix states does not change the operand function. -/
theorem comparator_fold_numeric (bits : BitPairs) (tie : Bool) :
    comparatorStateAccept (comparatorFold .equal bits) tie = true ↔
      comparatorWord Prod.fst bits < comparatorWord Prod.snd bits ∨
      (comparatorWord Prod.fst bits = comparatorWord Prod.snd bits ∧ tie = true) := by
  rw [comparator_fold_accept]
  exact comparator_accept_iff bits tie

#print axioms comparator_accept_iff
#print axioms comparator_prefix_nat
#print axioms comparator_prefix_disjoint
#print axioms comparator_prefix_parity
#print axioms comparator_fold_accept
#print axioms comparator_fold_numeric

end SemiprimeDiscussion
