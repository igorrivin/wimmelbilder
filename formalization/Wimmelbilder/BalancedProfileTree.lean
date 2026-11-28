import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Deterministic propagation of an explicitly supplied local profile law
    on a binary contraction tree. Node annotations are natural numbers.
    The theorem does not establish that arithmetic normalization satisfies
    this law, construct a balanced schedule, verify tensor contraction,
    or formalize a conditional-expectation/capped-trial argument. -/

/-- A binary tree whose leaves and internal nodes carry supplied profiles. -/
inductive ProfileTree where
  | leaf (profile : ℕ)
  | node (profile : ℕ) (left right : ProfileTree)

namespace ProfileTree

def profile : ProfileTree → ℕ
  | .leaf p => p
  | .node p _ _ => p

def height : ProfileTree → ℕ
  | .leaf _ => 0
  | .node _ left right => max left.height right.height + 1

def leafMass : ProfileTree → ℕ
  | .leaf p => p
  | .node _ left right => left.leafMass + right.leafMass

def leafCount : ProfileTree → ℕ
  | .leaf _ => 1
  | .node _ left right => left.leafCount + right.leafCount

/-- The public node law is required at every internal node. -/
def Respects (C : ℕ) : ProfileTree → Prop
  | .leaf _ => True
  | .node p left right =>
      p ≤ C * (left.profile + right.profile) ∧
      left.Respects C ∧ right.Respects C

def LeavesAtMost (L : ℕ) : ProfileTree → Prop
  | .leaf p => p ≤ L
  | .node _ left right => left.LeavesAtMost L ∧ right.LeavesAtMost L

/-- Occurrence of a subtree, without assuming distinct node annotations. -/
inductive Subtree : ProfileTree → ProfileTree → Prop where
  | refl (tree : ProfileTree) : Subtree tree tree
  | left {small left right : ProfileTree} (p : ℕ) :
      Subtree small left → Subtree small (.node p left right)
  | right {small left right : ProfileTree} (p : ℕ) :
      Subtree small right → Subtree small (.node p left right)

end ProfileTree

/-- Expanding the additive recurrence down the supplied tree gives a
    height factor times the sum of the actual leaf profiles. -/
theorem profile_tree_bound (tree : ProfileTree) (C : ℕ) (hC : 1 ≤ C)
    (hLaw : tree.Respects C) :
    tree.profile ≤ C ^ tree.height * tree.leafMass := by
  induction tree with
  | leaf p => simp [ProfileTree.profile, ProfileTree.height, ProfileTree.leafMass]
  | node p left right ihLeft ihRight =>
    obtain ⟨hRoot, hLeft, hRight⟩ := hLaw
    have hl := ihLeft hLeft
    have hr := ihRight hRight
    have hpl : C ^ left.height ≤ C ^ max left.height right.height :=
      Nat.pow_le_pow_right (by omega) (le_max_left _ _)
    have hpr : C ^ right.height ≤ C ^ max left.height right.height :=
      Nat.pow_le_pow_right (by omega) (le_max_right _ _)
    have hl' := hl.trans (Nat.mul_le_mul_right left.leafMass hpl)
    have hr' := hr.trans (Nat.mul_le_mul_right right.leafMass hpr)
    change p ≤ C ^ (max left.height right.height + 1) *
      (left.leafMass + right.leafMass)
    calc
      p ≤ C * (left.profile + right.profile) := hRoot
      _ ≤ C * (C ^ max left.height right.height * left.leafMass +
          C ^ max left.height right.height * right.leafMass) :=
        Nat.mul_le_mul_left C (Nat.add_le_add hl' hr')
      _ = C ^ (max left.height right.height + 1) *
          (left.leafMass + right.leafMass) := by
        rw [← Nat.mul_add, pow_succ]
        ac_rfl

theorem profile_subtree_law {small tree : ProfileTree} (C : ℕ)
    (hSub : small.Subtree tree) (hLaw : tree.Respects C) :
    small.Respects C := by
  induction hSub with
  | refl => exact hLaw
  | left _ _ ih => exact ih hLaw.2.1
  | right _ _ ih => exact ih hLaw.2.2

theorem profile_subtree_height_le {small tree : ProfileTree}
    (hSub : small.Subtree tree) : small.height ≤ tree.height := by
  induction hSub with
  | refl => exact le_rfl
  | left p h ih =>
    exact ih.trans ((le_max_left _ _).trans (Nat.le_succ _))
  | right p h ih =>
    exact ih.trans ((le_max_right _ _).trans (Nat.le_succ _))

theorem profile_subtree_mass_le {small tree : ProfileTree}
    (hSub : small.Subtree tree) : small.leafMass ≤ tree.leafMass := by
  induction hSub with
  | refl => exact le_rfl
  | left p h ih => exact ih.trans (Nat.le_add_right _ _)
  | right p h ih => exact ih.trans (Nat.le_add_left _ _)

/-- Every intermediate message is bounded by the same whole-tree budget,
    not just the final root message. -/
theorem profile_all_subtrees_bound {small tree : ProfileTree}
    (C : ℕ) (hC : 1 ≤ C) (hLaw : tree.Respects C)
    (hSub : small.Subtree tree) :
    small.profile ≤ C ^ tree.height * tree.leafMass := by
  have hSmall := profile_tree_bound small C hC (profile_subtree_law C hSub hLaw)
  have hHeight : C ^ small.height ≤ C ^ tree.height :=
    Nat.pow_le_pow_right (by omega) (profile_subtree_height_le hSub)
  exact hSmall.trans (Nat.mul_le_mul hHeight (profile_subtree_mass_le hSub))

theorem profile_leaf_mass_le (tree : ProfileTree) (L : ℕ)
    (hLeaves : tree.LeavesAtMost L) : tree.leafMass ≤ tree.leafCount * L := by
  induction tree with
  | leaf p => simpa [ProfileTree.leafMass, ProfileTree.leafCount, ProfileTree.LeavesAtMost] using hLeaves
  | node p left right ihLeft ihRight =>
    have h := Nat.add_le_add (ihLeft hLeaves.1) (ihRight hLeaves.2)
    simpa [ProfileTree.leafMass, ProfileTree.leafCount, Nat.add_mul] using h

/-- Supplied height H, leaf-count I and uniform leaf bound L give the
    concrete C^H I L budget simultaneously for every subtree. -/
theorem profile_balanced_uniform_bound {small tree : ProfileTree}
    (C H I L : ℕ) (hC : 1 ≤ C) (hLaw : tree.Respects C)
    (hHeight : tree.height ≤ H) (hCount : tree.leafCount ≤ I)
    (hLeaves : tree.LeavesAtMost L) (hSub : small.Subtree tree) :
    small.profile ≤ C ^ H * I * L := by
  have hp := profile_all_subtrees_bound C hC hLaw hSub
  have hPow : C ^ tree.height ≤ C ^ H := Nat.pow_le_pow_right (by omega) hHeight
  have hMass : tree.leafMass ≤ I * L :=
    (profile_leaf_mass_le tree L hLeaves).trans (Nat.mul_le_mul_right L hCount)
  calc
    small.profile ≤ C ^ tree.height * tree.leafMass := hp
    _ ≤ C ^ H * (I * L) := Nat.mul_le_mul hPow hMass
    _ = C ^ H * I * L := (Nat.mul_assoc _ _ _).symm

#print axioms profile_tree_bound
#print axioms profile_all_subtrees_bound
#print axioms profile_balanced_uniform_bound

end SemiprimeDiscussion
