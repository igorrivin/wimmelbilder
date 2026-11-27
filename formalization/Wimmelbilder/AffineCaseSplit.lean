import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Sound Boolean case covers and finite affine combinations over F₂.
    The hull below uses its explicit mathematical definition by finite
    affine combinations, avoiding additional affine-space imports.
    No hull acquisition algorithm, degree completeness, or runtime bound
    is asserted. Branch resource exits are not contradictions. -/

/-- A Boolean case split partitions any supplied solution set. -/
theorem boolean_case_set_partition {X : Type*} (S : Set X) (bit : X → Bool) :
    {x | x ∈ S ∧ bit x = false} ∪ {x | x ∈ S ∧ bit x = true} = S := by
  ext x
  simp only [Set.mem_union, Set.mem_ofPred_eq]
  constructor
  · rintro (h | h) <;> exact h.1
  · intro hx
    cases hb : bit x
    · exact Or.inl ⟨hx, rfl⟩
    · exact Or.inr ⟨hx, rfl⟩

/-- The two branch sets are disjoint; branch counts must be added. -/
theorem boolean_case_sets_disjoint {X : Type*} (S : Set X) (bit : X → Bool) :
    Disjoint {x | x ∈ S ∧ bit x = false} {x | x ∈ S ∧ bit x = true} := by
  rw [Set.disjoint_left]
  intro x hx hy
  simp only [Set.mem_ofPred_eq] at hx hy
  rw [hx.2] at hy
  cases hy.2

/-- The usual finite-affine-combination hull, specialized to Boolean
    vectors over the actual two-element field. Zero weights and repeated
    points are allowed; the sum of the weights must be one. -/
def finiteBinaryAffineHull {I : Type*} (S : Set (I → ZMod 2)) : Set (I → ZMod 2) :=
  {x | ∃ m : ℕ, ∃ w : Fin m → ZMod 2, ∃ v : Fin m → I → ZMod 2,
    (∀ j, v j ∈ S) ∧ (∑ j, w j) = 1 ∧
      ∀ i, x i = ∑ j, w j * v j i}

/-- Every supplied point lies in its finite affine hull. -/
theorem subset_finite_binary_affine_hull {I : Type*} (S : Set (I → ZMod 2)) :
    S ⊆ finiteBinaryAffineHull S := by
  intro x hx
  refine ⟨1, (fun _ => 1), (fun _ => x), (fun _ => hx), ?_, ?_⟩
  · simp
  · intro i
    simp

/-- The affine line through two Boolean vectors has only those two
    points. Distinctness is unnecessary for this set identity. -/
theorem binary_affine_line_eq_pair {I : Type*} (p q : I → ZMod 2) :
    Set.range (fun t : ZMod 2 => fun i => p i + t * (q i - p i)) = {p, q} := by
  ext x
  constructor
  · rintro ⟨t, rfl⟩
    have ht : t = 0 ∨ t = 1 := (by decide : ∀ t : ZMod 2, t = 0 ∨ t = 1) t
    rcases ht with rfl | rfl <;> simp
  · intro hx
    rcases hx with rfl | hx
    · exact ⟨0, by funext i; simp⟩
    · have hq : x = q := hx
      subst x
      exact ⟨1, by funext i; simp⟩

/-- Even allowing arbitrary finite affine combinations adds no point to
    a two-point set over F₂. This is an exact hull identity, not merely
    closure under binary affine combinations (which alone is vacuous
    over the two-element field). -/
theorem finite_binary_affine_hull_pair {I : Type*} (p q : I → ZMod 2) :
    finiteBinaryAffineHull ({p, q} : Set (I → ZMod 2)) = {p, q} := by
  classical
  apply Set.Subset.antisymm
  · rintro x ⟨m, w, v, hv, hw, hx⟩
    let t : ZMod 2 := ∑ j, if v j = p then 0 else w j
    have hline : x = fun i => p i + t * (q i - p i) := by
      funext i
      rw [hx i]
      have hterm : ∀ j, w j * v j i =
          w j * p i + (if v j = p then 0 else w j) * (q i - p i) := by
        intro j
        rcases hv j with hj | hj
        · simp [hj]
        · have hjq : v j = q := hj
          rw [hjq]
          by_cases hqp : q = p
          · simp [hqp]
          · simp only [hqp, ite_false]
            ring
      simp_rw [hterm]
      rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul, hw]
      simp only [one_mul]
      rfl
    rw [← binary_affine_line_eq_pair p q]
    exact ⟨t, hline.symm⟩
  · exact subset_finite_binary_affine_hull _

/-- Sound projected branch covers can be merged by an affine hull and
    intersected with any existing sound cover without losing a solution.
    Each branch cover remains a hypothesis even after a resource limit. -/
theorem case_hull_intersection_covers
    {X I : Type*} (S : Set X) (bit : X → Bool) (observe : X → I → ZMod 2)
    (current branch0 branch1 : Set (I → ZMod 2))
    (hcurrent : ∀ x ∈ S, observe x ∈ current)
    (hzero : ∀ x ∈ S, bit x = false → observe x ∈ branch0)
    (hone : ∀ x ∈ S, bit x = true → observe x ∈ branch1) :
    ∀ x ∈ S, observe x ∈ current ∩ finiteBinaryAffineHull (branch0 ∪ branch1) := by
  intro x hx
  refine ⟨hcurrent x hx, subset_finite_binary_affine_hull _ ?_⟩
  cases hb : bit x
  · exact Or.inl (hzero x hx hb)
  · exact Or.inr (hone x hx hb)

/-- Case-specific equations combine to a valid gated equation at a
    shared Boolean evaluation. This statement gives no degree bound on
    the certificates that acquired either branch equation. -/
theorem gated_branch_consequence (x g0 g1 : ZMod 2)
    (hzero : x = 0 → g0 = 0) (hone : x = 1 → g1 = 0) :
    (1+x)*g0 + x*g1 = 0 := by
  have hx : x = 0 ∨ x = 1 := (by decide : ∀ x : ZMod 2, x = 0 ∨ x = 1) x
  rcases hx with hx | hx
  · simp [hx, hzero hx]
  · have hsum : (1 : ZMod 2) + 1 = 0 := by decide
    simp [hx, hone hx, hsum]

/-- When both branches establish the same equation, the gate sum is
    precisely that equation. This holds for any value of the equation. -/
theorem gated_common_equation (x g : ZMod 2) :
    (1+x)*g + x*g = g := by
  ring_nf
  have htwo : (2 : ZMod 2) = 0 := by decide
  simp [htwo]

/-- Dot product with the nonzero difference of the two factor vectors,
    viewed as an additive map on the space of functional coefficients. -/
def binaryDot {I : Type*} [Fintype I] (a : I → ZMod 2) :
    (I → ZMod 2) →+ ZMod 2 where
  toFun w := ∑ i, w i * a i
  map_zero' := by simp
  map_add' w v := by simp [add_mul, Finset.sum_add_distrib]

/-- A nonzero difference has a coefficient vector whose dot product is
    one. This is a proof witness, not factor data supplied to a sampler. -/
theorem binary_dot_hits_one {I : Type*} [Fintype I] (a : I → ZMod 2)
    (ha : a ≠ 0) : ∃ e, binaryDot a e = 1 := by
  classical
  have hex : ∃ i, a i ≠ 0 := by
    by_contra hn
    apply ha
    funext i
    by_contra hi
    exact hn ⟨i, hi⟩
  obtain ⟨i, hi⟩ := hex
  have hai : a i = 1 :=
    ((by decide : ∀ z : ZMod 2, z = 0 ∨ z = 1) (a i)).resolve_left hi
  refine ⟨fun j => if j = i then 1 else 0, ?_⟩
  simp [binaryDot, ite_mul, hai]

/-- Translation by one supplied preimage of one bijects the zero and
    one fibers of an additive F₂-valued map. -/
def binaryFiberTranslation {V : Type*} [AddCommGroup V]
    (f : V →+ ZMod 2) (e : V) (he : f e = 1) :
    {x : V // f x = 0} ≃ {x : V // f x = 1} where
  toFun x := ⟨x.val + e, by simp [map_add, x.property, he]⟩
  invFun y := ⟨y.val - e, by simp [map_sub, y.property, he]⟩
  left_inv x := by apply Subtype.ext; simp
  right_inv y := by apply Subtype.ext; simp

/-- Exact zero-fiber size for a nontrivial additive character on a finite
    set of cardinality `2^(r+1)`. No distributional independence is used. -/
theorem binary_zero_fiber_card {V : Type*} [AddCommGroup V]
    [Fintype V] [DecidableEq V]
    (f : V →+ ZMod 2) (e : V) (he : f e = 1) (r : ℕ)
    (hcard : Fintype.card V = 2^(r+1)) :
    (Finset.univ.filter (fun x : V => f x = 0)).card = 2^r := by
  classical
  have hequal : (Finset.univ.filter (fun x : V => f x = 0)).card =
      (Finset.univ.filter (fun x : V => f x = 1)).card := by
    simpa only [Fintype.card_subtype] using
      Fintype.card_congr (binaryFiberTranslation f e he)
  have hnot : ∀ x : V, (¬ f x = 0) ↔ f x = 1 := by
    intro x
    have hx := (by decide : ∀ z : ZMod 2, z = 0 ∨ z = 1) (f x)
    rcases hx with hx | hx <;> simp [hx]
  have hpartition := Finset.card_filter_add_card_filter_not
    (s := Finset.univ) (fun x : V => f x = 0)
  simp only [hnot, Finset.card_univ] at hpartition
  rw [← hequal, hcard, pow_succ] at hpartition
  omega

/-- Remove the zero functional: exactly `2^r-1` nonzero coefficients
    annihilate a fixed nonzero vector in dimension `r+1`. -/
theorem nonzero_binary_annihilators_card (r : ℕ)
    (a : Fin (r+1) → ZMod 2) (ha : a ≠ 0) :
    (Finset.univ.filter (fun w : Fin (r+1) → ZMod 2 =>
      w ≠ 0 ∧ binaryDot a w = 0)).card = 2^r - 1 := by
  classical
  obtain ⟨e, he⟩ := binary_dot_hits_one a ha
  have hz := binary_zero_fiber_card (binaryDot a) e he r (by simp)
  have hset : Finset.univ.filter (fun w : Fin (r+1) → ZMod 2 =>
      w ≠ 0 ∧ binaryDot a w = 0) =
      (Finset.univ.filter (fun w => binaryDot a w = 0)).erase 0 := by
    ext w
    simp
  rw [hset, Finset.card_erase_of_mem (by simp), hz]

/-- In dimension at least two, at least a third of all nonzero functionals
    put the two distinct points in the same half. This is a finite count
    inequality; the refuter's success probability and work are not premises
    or conclusions of the theorem. -/
theorem nonzero_binary_annihilators_one_third (r : ℕ)
    (a : Fin (r+2) → ZMod 2) (ha : a ≠ 0) :
    (Finset.univ.filter (fun w : Fin (r+2) → ZMod 2 => w ≠ 0)).card ≤
      3 * (Finset.univ.filter (fun w : Fin (r+2) → ZMod 2 =>
        w ≠ 0 ∧ binaryDot a w = 0)).card := by
  classical
  have hgood := nonzero_binary_annihilators_card (r+1) a ha
  have hall : (Finset.univ.filter (fun w : Fin (r+2) → ZMod 2 => w ≠ 0)).card =
      2^(r+2)-1 := by
    have hset : Finset.univ.filter (fun w : Fin (r+2) → ZMod 2 => w ≠ 0) =
        (Finset.univ : Finset (Fin (r+2) → ZMod 2)).erase 0 := by
      ext w
      simp
    rw [hset, Finset.card_erase_of_mem (by simp)]
    simp
  rw [hall, hgood]
  have hp : 0 < (2 : ℕ)^r := pow_pos (by decide) r
  rw [show r+2 = (r+1)+1 by omega, pow_succ, pow_succ]
  omega

#print axioms binary_dot_hits_one
#print axioms binary_zero_fiber_card
#print axioms nonzero_binary_annihilators_card
#print axioms nonzero_binary_annihilators_one_third

#print axioms boolean_case_set_partition
#print axioms boolean_case_sets_disjoint
#print axioms subset_finite_binary_affine_hull
#print axioms binary_affine_line_eq_pair
#print axioms finite_binary_affine_hull_pair
#print axioms case_hull_intersection_covers
#print axioms gated_branch_consequence
#print axioms gated_common_equation

end SemiprimeDiscussion
