import Wimmelbilder.OrbitAlignmentSeparation

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Three inverse matchings between actual supplied orbit embeddings.
The scale cancellation uses inverse matching, not an involutive scale.
Arithmetic orbit placement, small-atom avoidance and all costs are separate. -/

def inverseEdgePairing {G X : Type*} [Group G] [Fintype G]
    (a b : G → X) (Q : X × X → ZMod 2) : ZMod 2 :=
  ∑ g, (Q (a g, b g⁻¹) + Q (b g⁻¹, a g))

def inverseTriplePairing {G X : Type*} [Group G] [Fintype G]
    (a b o : G → X) (Q : X × X → ZMod 2) : ZMod 2 :=
  inverseEdgePairing a b Q + inverseEdgePairing a o Q + inverseEdgePairing b o Q

/-- The actual two orientations make transposition invisible. -/
theorem inverse_edge_transpose {G X : Type*} [Group G] [Fintype G]
    (a b : G → X) (Q : X × X → ZMod 2) :
    inverseEdgePairing a b (fun p => Q (p.2, p.1)) = inverseEdgePairing a b Q := by
  apply Finset.sum_congr rfl
  intro g _
  exact add_comm _ _

/-- Inversion is a genuine finite reindexing, with no parity assumption
on the group order. -/
theorem inverse_orbit_sum {G : Type*} [Group G] [Fintype G]
    (f : G → ZMod 2) : (∑ g, f g⁻¹) = ∑ g, f g := by
  classical
  apply Finset.sum_bij (fun g _ => g⁻¹)
  · intro g _; exact Finset.mem_univ _
  · intro a _ b _ h; exact inv_injective h
  · intro g _; exact ⟨g⁻¹, Finset.mem_univ _, inv_inv g⟩
  · intro g _; rfl

/-- Twisting an inverse matching by any group element exchanges its two
oriented sums. Commutativity is used; the scale need not square to one. -/
theorem inverse_twisted_sum_swap {G : Type*} [CommGroup G] [Fintype G]
    (beta : G) (A B : G → ZMod 2) :
    (∑ g, A g * B (beta * g⁻¹)) = ∑ g, B g⁻¹ * A (beta * g) := by
  classical
  apply Finset.sum_bij (fun g _ => beta⁻¹ * g)
  · intro g _; exact Finset.mem_univ _
  · intro a _ b _ h; exact mul_left_cancel h
  · intro g _
    refine ⟨beta * g, Finset.mem_univ _, ?_⟩
    simp
  · intro g _
    simp [mul_inv_rev, mul_comm]

/-- Actual equivariance of both supplied embeddings proves cancellation
of every aligned-mask diagonal, for an arbitrary scale in the group. -/
theorem inverse_edge_alignment_zero {G X : Type*} [CommGroup G] [Fintype G]
    (a b : G → X) (beta : G) (act : X → X)
    (ha : ∀ g, act (a g) = a (beta * g))
    (hb : ∀ g, act (b g) = b (beta * g)) (f : X → ZMod 2) :
    inverseEdgePairing a b (fun p => f p.1 * f (act p.2)) = 0 := by
  simp only [inverseEdgePairing, ha, hb]
  rw [Finset.sum_add_distrib,
    inverse_twisted_sum_swap beta (fun g => f (a g)) (fun g => f (b g))]
  exact CharTwo.add_self_eq_zero _

/-- Pairing is linear in the actual coefficient row. -/
def inverseTriplePairingLinear {G X : Type*} [Group G] [Fintype G]
    (a b o : G → X) : (X × X → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun := inverseTriplePairing a b o
  map_add' Q R := by
    simp only [inverseTriplePairing, inverseEdgePairing, Pi.add_apply]
    repeat rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro g _
    ring
  map_smul' c Q := by
    simp only [inverseTriplePairing, inverseEdgePairing, Pi.smul_apply,
      smul_eq_mul, RingHom.id_apply]
    repeat rw [← Finset.sum_add_distrib]
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro g _
    ring

/-- Each inverse edge has the two actual orbit marginal sums. -/
theorem inverse_edge_left_margin {G X : Type*} [Group G] [Fintype G]
    (a b : G → X) (f : X → ZMod 2) :
    inverseEdgePairing a b (fun p => f p.1) =
      (∑ g, f (a g)) + ∑ g, f (b g) := by
  unfold inverseEdgePairing
  rw [Finset.sum_add_distrib, inverse_orbit_sum (fun g => f (b g))]

/-- The three matchings give even degree at every supplied orbit point.
This derives all margins directly, rather than assuming a homogeneous vector. -/
theorem inverse_triple_left_margin_zero {G X : Type*} [Group G] [Fintype G]
    (a b o : G → X) (f : X → ZMod 2) :
    inverseTriplePairing a b o (fun p => f p.1) = 0 := by
  unfold inverseTriplePairing
  rw [inverse_edge_left_margin, inverse_edge_left_margin, inverse_edge_left_margin]
  have h (x y z : ZMod 2) : (x + y) + (x + z) + (y + z) = 0 := by
    calc
      _ = (x + x) + (y + y) + (z + z) := by ac_rfl
      _ = 0 := by simp only [CharTwo.add_self_eq_zero]
  exact h _ _ _

theorem inverse_triple_right_margin_zero {G X : Type*} [Group G] [Fintype G]
    (a b o : G → X) (f : X → ZMod 2) :
    inverseTriplePairing a b o (fun p => f p.2) = 0 := by
  have heq : inverseTriplePairing a b o (fun p => f p.2) =
      inverseTriplePairing a b o (fun p => f p.1) := by
    unfold inverseTriplePairing
    rw [show inverseEdgePairing a b (fun p => f p.2) =
        inverseEdgePairing a b (fun p => f p.1) from
      inverse_edge_transpose a b (fun p => f p.1),
      show inverseEdgePairing a o (fun p => f p.2) =
        inverseEdgePairing a o (fun p => f p.1) from
      inverse_edge_transpose a o (fun p => f p.1),
      show inverseEdgePairing b o (fun p => f p.2) =
        inverseEdgePairing b o (fun p => f p.1) from
      inverse_edge_transpose b o (fun p => f p.1)]
  rw [heq]
  exact inverse_triple_left_margin_zero a b o f

theorem inverse_triple_alignment_zero {G X : Type*} [CommGroup G] [Fintype G]
    (a b o : G → X) (beta : G) (act : X → X)
    (ha : ∀ g, act (a g) = a (beta * g))
    (hb : ∀ g, act (b g) = b (beta * g))
    (ho : ∀ g, act (o g) = o (beta * g)) (f : X → ZMod 2) :
    inverseTriplePairing a b o (fun p => f p.1 * f (act p.2)) = 0 := by
  unfold inverseTriplePairing
  rw [inverse_edge_alignment_zero a b beta act ha hb,
    inverse_edge_alignment_zero a o beta act ha ho,
    inverse_edge_alignment_zero b o beta act hb ho, zero_add, zero_add]

/-- The actual same-scale polar is the sum of the three diagonal rows
for f+h, f and h, so the same matching annihilates it. -/
theorem inverse_triple_polar_zero {G X : Type*} [CommGroup G] [Fintype G]
    (a b o : G → X) (beta : G) (act : X → X)
    (ha : ∀ g, act (a g) = a (beta * g))
    (hb : ∀ g, act (b g) = b (beta * g))
    (ho : ∀ g, act (o g) = o (beta * g)) (f h : X → ZMod 2) :
    inverseTriplePairing a b o
      (fun p => f p.1 * h (act p.2) + h p.1 * f (act p.2)) = 0 := by
  let L := inverseTriplePairingLinear a b o
  let D := fun (v : X → ZMod 2) (p : X × X) => v p.1 * v (act p.2)
  have hrow : (fun p => f p.1 * h (act p.2) + h p.1 * f (act p.2)) =
      D (f + h) - D f - D h := by
    funext p
    simp only [D, Pi.add_apply, Pi.sub_apply]
    ring
  change L _ = 0
  rw [hrow, map_sub, map_sub]
  have hz (v : X → ZMod 2) : L (D v) = 0 :=
    inverse_triple_alignment_zero a b o beta act ha hb ho v
  rw [hz, hz, hz, sub_zero, sub_zero]

/-- Coarse atom diagonals vanish even when two supported point vertices
are merged by the atom map. No invariant refinement is assumed. -/
theorem inverse_triple_atom_diagonal_zero
    {G X A : Type*} [CommGroup G] [Fintype G] [DecidableEq A]
    (a b o : G → X) (atom : X → A) (label : A) :
    inverseTriplePairing a b o
      (fun p => (if atom p.1 = label then 1 else 0) *
        (if atom p.2 = label then 1 else 0)) = 0 := by
  exact inverse_triple_alignment_zero a b o 1 id
    (by intro g; simp) (by intro g; simp) (by intro g; simp)
    (fun x => if atom x = label then 1 else 0)

/-- Avoiding an actual coarse atom at every selected orbit point kills
its entire star, with any target weight. Point-level singleton refinement
is not silently added to the known menu. -/
theorem inverse_triple_atom_star_zero
    {G X A : Type*} [Group G] [Fintype G] [DecidableEq A]
    (a b o : G → X) (atom : X → A) (label : A) (weight : X → ZMod 2)
    (ha : ∀ g, atom (a g) ≠ label)
    (hb : ∀ g, atom (b g) ≠ label)
    (ho : ∀ g, atom (o g) ≠ label) :
    inverseTriplePairing a b o
      (fun p => if atom p.1 = label then weight p.2 else 0) = 0 := by
  simp [inverseTriplePairing, inverseEdgePairing, ha, hb, ho]

/-- All ordinary symmetry coefficient rows vanish on the actual matching
functional, including after a noninjective coarse atom map. -/
theorem inverse_triple_symmetry_zero {G X : Type*} [Group G] [Fintype G]
    (a b o : G → X) (Q : X × X → ZMod 2) :
    inverseTriplePairing a b o (fun p => Q p + Q (p.2, p.1)) = 0 := by
  have he (u v : G → X) :
      inverseEdgePairing u v (fun p => Q p + Q (p.2, p.1)) = 0 := by
    unfold inverseEdgePairing
    apply Finset.sum_eq_zero
    intro g _
    change (Q (u g, v g⁻¹) + Q (v g⁻¹, u g)) +
      (Q (v g⁻¹, u g) + Q (u g, v g⁻¹)) = 0
    rw [add_comm (Q (v g⁻¹, u g)) (Q (u g, v g⁻¹))]
    exact CharTwo.add_self_eq_zero _
  unfold inverseTriplePairing
  rw [he, he, he, zero_add, zero_add]

/-- Genuine tests on each oriented source edge give the unique original
query signature. All other target/hub coefficients are explicitly zero. -/
theorem inverse_triple_target_signature {G X : Type*} [Group G] [Fintype G]
    [DecidableEq G] (a b o : G → X) (Q : X × X → ZMod 2)
    (hab : ∀ g, Q (a g, b g⁻¹) = if g = 1 then 1 else 0)
    (hba : ∀ g, Q (b g⁻¹, a g) = 0)
    (hao : ∀ g, Q (a g, o g⁻¹) = 0)
    (hoa : ∀ g, Q (o g⁻¹, a g) = 0)
    (hbo : ∀ g, Q (b g, o g⁻¹) = 0)
    (hob : ∀ g, Q (o g⁻¹, b g) = 0) :
    inverseTriplePairing a b o Q = 1 := by
  simp [inverseTriplePairing, inverseEdgePairing, hab, hba, hao, hoa, hbo, hob]

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.inverse_edge_transpose
#print axioms SemiprimeDiscussion.inverse_orbit_sum
#print axioms SemiprimeDiscussion.inverse_twisted_sum_swap
#print axioms SemiprimeDiscussion.inverse_edge_alignment_zero
#print axioms SemiprimeDiscussion.inverse_triple_left_margin_zero
#print axioms SemiprimeDiscussion.inverse_triple_right_margin_zero
#print axioms SemiprimeDiscussion.inverse_triple_alignment_zero
#print axioms SemiprimeDiscussion.inverse_triple_polar_zero
#print axioms SemiprimeDiscussion.inverse_triple_target_signature

#print axioms SemiprimeDiscussion.inverse_triple_atom_diagonal_zero
#print axioms SemiprimeDiscussion.inverse_triple_atom_star_zero
#print axioms SemiprimeDiscussion.inverse_triple_symmetry_zero
