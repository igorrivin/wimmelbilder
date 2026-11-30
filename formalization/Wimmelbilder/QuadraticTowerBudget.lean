import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Mathlib.Data.List.Basic
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite bookkeeping for recursive quadratic squareclass descent.

The list operation literally maps each existing entry and appends one
entry. The call bound counts actual nodes of an arbitrary finite binary
tree. The height theorem propagates an explicit one-step height bound;
it does not assert that any arithmetic routine satisfies that bound or
formalize the bit cost of the tower algorithm. -/

/-- The list shape of a norm pass with one additional squareclass entry. -/
def quadraticTowerListStep {A : Type*} (f : A → A) (extra : A)
    (entries : List A) : List A :=
  entries.map f ++ [extra]

/-- The actual lists obtained by repeating the map-and-append operation. -/
def quadraticTowerLists {A : Type*} (f : ℕ → A → A) (extra : ℕ → A)
    (initial : List A) : ℕ → List A
  | 0 => initial
  | j + 1 => quadraticTowerListStep (f j) (extra j)
      (quadraticTowerLists f extra initial j)

/-- Mapping preserves every occurrence, and each level appends exactly one. -/
theorem quadratic_tower_list_length {A : Type*}
    (f : ℕ → A → A) (extra : ℕ → A) (initial : List A) (j : ℕ) :
    (quadraticTowerLists f extra initial j).length = initial.length + j := by
  induction j with
  | zero => simp [quadraticTowerLists]
  | succ j ih =>
    simp only [quadraticTowerLists, quadraticTowerListStep, List.length_append,
      List.length_map, List.length_cons, List.length_nil, ih]
    omega

/-- Every actual intermediate list obeys the same final-depth length bound. -/
theorem quadratic_tower_list_length_le {A : Type*}
    (f : ℕ → A → A) (extra : ℕ → A) (initial : List A)
    (j t : ℕ) (hj : j ≤ t) :
    (quadraticTowerLists f extra initial j).length ≤ initial.length + t := by
  rw [quadratic_tower_list_length]
  omega

/-- A completed or stopped call, one actual child, or two actual child calls. -/
inductive QuadraticTowerCallTree where
  | terminal
  | single (child : QuadraticTowerCallTree)
  | branch (left right : QuadraticTowerCallTree)

namespace QuadraticTowerCallTree

def depth : QuadraticTowerCallTree → ℕ
  | .terminal => 0
  | .single child => child.depth + 1
  | .branch left right => max left.depth right.depth + 1

def calls : QuadraticTowerCallTree → ℕ
  | .terminal => 1
  | .single child => 1 + child.calls
  | .branch left right => 1 + left.calls + right.calls

/-- The full binary call tree; stopped branches can have fewer calls. -/
def complete : ℕ → QuadraticTowerCallTree
  | 0 => .terminal
  | t + 1 => .branch (complete t) (complete t)

end QuadraticTowerCallTree

/-- The actual node count of every finite binary tree is bounded by its depth. -/
theorem quadratic_tower_calls_add_one_le (tree : QuadraticTowerCallTree) :
    tree.calls + 1 ≤ 2 ^ (tree.depth + 1) := by
  induction tree with
  | terminal => simp [QuadraticTowerCallTree.calls, QuadraticTowerCallTree.depth]
  | single child ih =>
    change 1 + child.calls + 1 ≤ 2 ^ (child.depth + 1 + 1)
    rw [pow_succ]
    omega
  | branch left right ihLeft ihRight =>
    have hl := ihLeft.trans (Nat.pow_le_pow_right (by omega : 0 < 2)
      (Nat.add_le_add_right (le_max_left left.depth right.depth) 1))
    have hr := ihRight.trans (Nat.pow_le_pow_right (by omega : 0 < 2)
      (Nat.add_le_add_right (le_max_right left.depth right.depth) 1))
    change 1 + left.calls + right.calls + 1 ≤
      2 ^ (max left.depth right.depth + 1 + 1)
    rw [pow_succ]
    omega

/-- A supplied bound on recursion depth bounds all actual calls, even with stops. -/
theorem quadratic_tower_calls_le (tree : QuadraticTowerCallTree)
    (t : ℕ) (hdepth : tree.depth ≤ t) :
    tree.calls ≤ 2 ^ (t + 1) - 1 := by
  have h := (quadratic_tower_calls_add_one_le tree).trans
    (Nat.pow_le_pow_right (by omega : 0 < 2) (Nat.add_le_add_right hdepth 1))
  omega

/-- The full recursively defined binary tree has exactly the requested depth. -/
theorem quadratic_tower_complete_depth (t : ℕ) :
    (QuadraticTowerCallTree.complete t).depth = t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    simp [QuadraticTowerCallTree.complete, QuadraticTowerCallTree.depth, ih]

/-- The exponential call allowance is the exact size of the full call tree. -/
theorem quadratic_tower_complete_calls (t : ℕ) :
    (QuadraticTowerCallTree.complete t).calls = 2 ^ (t + 1) - 1 := by
  have hfull : ∀ j, (QuadraticTowerCallTree.complete j).calls + 1 = 2 ^ (j + 1) := by
    intro j
    induction j with
    | zero => simp [QuadraticTowerCallTree.complete, QuadraticTowerCallTree.calls]
    | succ j ih =>
      change 1 + (QuadraticTowerCallTree.complete j).calls +
        (QuadraticTowerCallTree.complete j).calls + 1 = 2 ^ (j + 1 + 1)
      rw [pow_succ]
      omega
  have h := hfull t
  omega

/-- The literal scalar height envelope associated with one-step norm descent. -/
def quadraticTowerHeightEnvelope (a A initial : ℕ) : ℕ → ℕ
  | 0 => initial
  | j + 1 => a * (quadraticTowerHeightEnvelope a A initial j + A + 1)

/-- A finite prefix of actual one-step bounds controls every intermediate height. -/
theorem quadratic_tower_height_bound (H : ℕ → ℕ) (a A t : ℕ)
    (hstep : ∀ j < t, H (j + 1) ≤ a * (H j + A + 1)) :
    ∀ j ≤ t, H j + A + 1 ≤ (a + 1) ^ j * (H 0 + A + 1) := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    have hprevious := ih (by omega)
    have hlocal := hstep j (by omega)
    calc
      H (j + 1) + A + 1 ≤ a * (H j + A + 1) + (H j + A + 1) := by omega
      _ = (a + 1) * (H j + A + 1) := by ring
      _ ≤ (a + 1) * ((a + 1) ^ j * (H 0 + A + 1)) :=
        Nat.mul_le_mul_left (a + 1) hprevious
      _ = (a + 1) ^ (j + 1) * (H 0 + A + 1) := by rw [pow_succ]; ring

/-- The recursively defined envelope satisfies the same explicit geometric bound. -/
theorem quadratic_tower_height_envelope_bound (a A initial j : ℕ) :
    quadraticTowerHeightEnvelope a A initial j + A + 1 ≤
      (a + 1) ^ j * (initial + A + 1) := by
  have h := quadratic_tower_height_bound
    (quadraticTowerHeightEnvelope a A initial) a A j (fun _ _ => le_rfl) j le_rfl
  simpa [quadraticTowerHeightEnvelope] using h

/-- With a≥1 the usual 2a envelope bounds every height on the finite prefix. -/
theorem quadratic_tower_height_bound_twice (H : ℕ → ℕ) (a A t : ℕ)
    (ha : 1 ≤ a) (hstep : ∀ j < t, H (j + 1) ≤ a * (H j + A + 1))
    (j : ℕ) (hj : j ≤ t) :
    H j + A + 1 ≤ (2 * a) ^ j * (H 0 + A + 1) := by
  have h := quadratic_tower_height_bound H a A t hstep j hj
  have hbase : a + 1 ≤ 2 * a := by omega
  exact h.trans (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hbase j))

/-- All intermediate heights share the final-depth 2a envelope. -/
theorem quadratic_tower_uniform_height_bound (H : ℕ → ℕ) (a A t : ℕ)
    (ha : 1 ≤ a) (hstep : ∀ j < t, H (j + 1) ≤ a * (H j + A + 1))
    (j : ℕ) (hj : j ≤ t) :
    H j + A + 1 ≤ (2 * a) ^ t * (H 0 + A + 1) := by
  have h := quadratic_tower_height_bound_twice H a A t ha hstep j hj
  exact h.trans (Nat.mul_le_mul_right _
    (Nat.pow_le_pow_right (by omega : 0 < 2 * a) hj))

#print axioms quadratic_tower_list_length
#print axioms quadratic_tower_list_length_le
#print axioms quadratic_tower_calls_add_one_le
#print axioms quadratic_tower_calls_le
#print axioms quadratic_tower_complete_depth
#print axioms quadratic_tower_complete_calls
#print axioms quadratic_tower_height_bound
#print axioms quadratic_tower_height_envelope_bound
#print axioms quadratic_tower_height_bound_twice
#print axioms quadratic_tower_uniform_height_bound

end SemiprimeDiscussion
