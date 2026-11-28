import Wimmelbilder.HubTriangleReadout
import Wimmelbilder.OutsideKernelAmalgamation
import Mathlib.Algebra.BigOperators.GroupWithZero.Action

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! An actual linear correction preserves query images while cancelling
added packet rows. Finite column and optional actual-triangle constructions
provide the repair identities; no final row-space equality is assumed. -/

section LinearRepair
variable {F V Y W : Type*} [CommRing F]
  [AddCommGroup V] [Module F V] [AddCommGroup Y] [Module F Y]
  [AddCommGroup W] [Module F W]

/-- Subtract the actual repair, which stays in the baseline homogeneous
space and matches the entire simultaneous packet value. -/
theorem linear_repair_preserves_signature (Z : Submodule F V)
    (Q : V →ₗ[F] Y) (R : V →ₗ[F] W) (J : V →ₗ[F] V)
    (hZ : ∀ z ∈ Z, J z ∈ Z) (hQ : ∀ z ∈ Z, Q (J z) = 0)
    (hR : ∀ z ∈ Z, R (J z) = R z) (z : V) (hz : z ∈ Z) :
    z - J z ∈ Z ⊓ LinearMap.ker R ∧ Q (z - J z) = Q z := by
  refine ⟨⟨Z.sub_mem hz (hZ z hz), ?_⟩, ?_⟩
  · change R (z - J z) = 0
    rw [map_sub, hR z hz, sub_self]
  · rw [map_sub, hQ z hz, sub_zero]

/-- The whole original query image is unchanged, not just one scalar. -/
theorem linear_repair_query_image (Z : Submodule F V)
    (Q : V →ₗ[F] Y) (R : V →ₗ[F] W) (J : V →ₗ[F] V)
    (hZ : ∀ z ∈ Z, J z ∈ Z) (hQ : ∀ z ∈ Z, Q (J z) = 0)
    (hR : ∀ z ∈ Z, R (J z) = R z) :
    (Z ⊓ LinearMap.ker R).map Q = Z.map Q := by
  apply le_antisymm
  · intro y hy
    obtain ⟨z, hz, rfl⟩ := Submodule.mem_map.mp hy
    exact Submodule.mem_map.mpr ⟨z, hz.1, rfl⟩
  · intro y hy
    obtain ⟨z, hz, rfl⟩ := Submodule.mem_map.mp hy
    obtain ⟨hmem, heq⟩ := linear_repair_preserves_signature Z Q R J hZ hQ hR z hz
    exact Submodule.mem_map.mpr ⟨z - J z, hmem, heq⟩

/-- A common actual affine assignment supplies the packet constants.
The constructed correction preserves the query of every old assignment. -/
theorem affine_repair_witness (Z : Submodule F V)
    (Q : V →ₗ[F] Y) (R : V →ₗ[F] W) (J : V →ₗ[F] V)
    (hZ : ∀ z ∈ Z, J z ∈ Z) (hQ : ∀ z ∈ Z, Q (J z) = 0)
    (hR : ∀ z ∈ Z, R (J z) = R z)
    (actual x : V) (hx : x - actual ∈ Z) :
    ∃ y : V, y - actual ∈ Z ∧ R y = R actual ∧ Q y = Q x := by
  let z := x - actual
  have hz : z ∈ Z := hx
  obtain ⟨hm, he⟩ := linear_repair_preserves_signature Z Q R J hZ hQ hR z hz
  refine ⟨actual + (z - J z), ?_, ?_, ?_⟩
  · simpa using hm.1
  · rw [map_add, show R (z - J z) = 0 from hm.2, add_zero]
  · rw [map_add, he]
    simp [z]

/-- The full valued affine query image is identical after adding the
packets with their actual constants. The witness need not be another graph. -/
theorem affine_repair_query_image (Z : Submodule F V)
    (Q : V →ₗ[F] Y) (R : V →ₗ[F] W) (J : V →ₗ[F] V)
    (hZ : ∀ z ∈ Z, J z ∈ Z) (hQ : ∀ z ∈ Z, Q (J z) = 0)
    (hR : ∀ z ∈ Z, R (J z) = R z) (actual : V) :
    Q '' {x : V | x - actual ∈ Z ∧ R x = R actual} =
      Q '' {x : V | x - actual ∈ Z} := by
  ext y
  constructor
  · rintro ⟨x, hx, rfl⟩
    exact ⟨x, hx.1, rfl⟩
  · rintro ⟨x, hx, rfl⟩
    obtain ⟨v, hv, hr, hq⟩ := affine_repair_witness Z Q R J hZ hQ hR actual x hx
    exact ⟨v, ⟨hv, hr⟩, hq⟩
end LinearRepair

section FiniteColumns
variable {F E V : Type*} [CommRing F] [Fintype E] [DecidableEq E]
  [AddCommGroup V] [Module F V]

/-- A repair is built by the actual finite sum of its edge columns. -/
def finiteColumnRepair (columns : E → V) : (E → F) →ₗ[F] V where
  toFun z := ∑ e, z e • columns e
  map_add' x y := by simp [add_smul, Finset.sum_add_distrib]
  map_smul' a z := by simp [Finset.smul_sum, smul_smul]

/-- The original finite coordinate vector is the sum of its actual units. -/
theorem finite_coordinate_expansion (z : E → F) :
    (∑ e, z e • (Pi.single e 1 : E → F)) = z := by
  funext f
  simp [Finset.sum_apply, Pi.smul_apply, Pi.single_apply]

omit [DecidableEq E] in
/-- Column membership yields membership of every constructed repair. -/
theorem finite_column_repair_mem (columns : E → V) (Z : Submodule F V)
    (hc : ∀ e, columns e ∈ Z) (z : E → F) : finiteColumnRepair columns z ∈ Z := by
  exact Z.sum_mem fun e _ => Z.smul_mem (z e) (hc e)

/-- Joint matching is proved for the entire row-value map, not independently
for unrelated choices of one repair per packet. -/
theorem finite_column_repair_matches {Y : Type*} [AddCommGroup Y] [Module F Y]
    (columns : E → (E → F)) (R : (E → F) →ₗ[F] Y)
    (hc : ∀ e, R (columns e) = R (Pi.single e 1)) (z : E → F) :
    R (finiteColumnRepair columns z) = R z := by
  change R (∑ e, z e • columns e) = R z
  calc
    _ = R (∑ e, z e • (Pi.single e 1 : E → F)) := by simp [map_sum, hc]
    _ = R z := congrArg R (finite_coordinate_expansion z)

omit [DecidableEq E] in
/-- Columns with zero original signatures yield a repair in the query kernel. -/
theorem finite_column_repair_query_zero {Y : Type*} [AddCommGroup Y] [Module F Y]
    (columns : E → V) (Q : V →ₗ[F] Y)
    (hc : ∀ e, Q (columns e) = 0) (z : E → F) :
    Q (finiteColumnRepair columns z) = 0 := by
  change Q (∑ e, z e • columns e) = 0
  simp [map_sum, hc]
end FiniteColumns

section TriangleColumns
variable {V E I : Type*} [Fintype E] [DecidableEq E] {src dst : E → V}

/-- No triangle is demanded for a zero packet column. -/
def optionalTriangleChain (t : Option (HubTriangle src dst)) : E → ZMod 2 :=
  match t with
  | none => 0
  | some triangle => triangle.chain

/-- Actual finite row evaluation packaged as a linear map. -/
def edgeRowReadout (rows : I → E → ZMod 2) :
    (E → ZMod 2) →ₗ[ZMod 2] (I → ZMod 2) where
  toFun z := fun i => edgePairing z (rows i)
  map_add' x y := by
    funext i
    simp [edgePairing, add_mul, Finset.sum_add_distrib]
  map_smul' a z := by
    funext i
    simp [edgePairing, Finset.mul_sum, mul_assoc]

/-- Closed actual triangles, or zero, cancel every incidence-cut row. -/
theorem optional_triangle_cut_zero (t : Option (HubTriangle src dst))
    (phi : V → ZMod 2) :
    edgePairing (optionalTriangleChain t) (graphCut src dst phi) = 0 := by
  cases t with
  | none => simp [optionalTriangleChain, edgePairing]
  | some t => exact t.cut_zero phi

/-- Vanishing on the actual three edges derives every original query zero. -/
theorem optional_triangle_query_zero (triangles : E → Option (HubTriangle src dst))
    (queries : I → E → ZMod 2)
    (hq : ∀ e t, triangles e = some t → ∀ i,
      queries i t.st = 0 ∧ queries i t.th = 0 ∧ queries i t.hs = 0)
    (e : E) : edgeRowReadout queries (optionalTriangleChain (triangles e)) = 0 := by
  funext i
  change edgePairing (optionalTriangleChain (triangles e)) (queries i) = 0
  cases ht : triangles e with
  | none => simp [optionalTriangleChain, edgePairing]
  | some t =>
      exact t.pairing_zero_of_edge_zero _ (hq e t ht i).1
        (hq e t ht i).2.1 (hq e t ht i).2.2

/-- Matching the crossing edge and zeroing the two hub edges derives joint
packet-column matching. A zero source column instead uses no triangle. -/
theorem optional_triangle_packet_matches (triangles : E → Option (HubTriangle src dst))
    (packets : I → E → ZMod 2)
    (hzero : ∀ e, triangles e = none → ∀ i, packets i e = 0)
    (hmatch : ∀ e t, triangles e = some t → ∀ i,
      packets i t.st = packets i e ∧ packets i t.th = 0 ∧ packets i t.hs = 0)
    (e : E) : edgeRowReadout packets (optionalTriangleChain (triangles e)) =
      edgeRowReadout packets (Pi.single e 1) := by
  funext i
  change edgePairing (optionalTriangleChain (triangles e)) (packets i) =
    edgePairing (Pi.single e 1) (packets i)
  have hu : edgePairing (Pi.single e 1) (packets i) = packets i e := by
    simp [edgePairing, Pi.single_apply]
  rw [hu]
  cases ht : triangles e with
  | none => simp [optionalTriangleChain, edgePairing, hzero e ht i]
  | some t =>
      change edgePairing t.chain (packets i) = packets i e
      rw [t.pairing, (hmatch e t ht i).1, (hmatch e t ht i).2.1,
        (hmatch e t ht i).2.2, add_zero, add_zero]

/-- The finite optional-triangle compiler yields all three simultaneous
repair properties from actual edge tests and closed triangle chains. -/
theorem finite_triangle_repair_properties {Q : Type*}
    (triangles : E → Option (HubTriangle src dst))
    (queries : Q → E → ZMod 2) (packets : I → E → ZMod 2)
    (hq : ∀ e t, triangles e = some t → ∀ i,
      queries i t.st = 0 ∧ queries i t.th = 0 ∧ queries i t.hs = 0)
    (hzero : ∀ e, triangles e = none → ∀ i, packets i e = 0)
    (hmatch : ∀ e t, triangles e = some t → ∀ i,
      packets i t.st = packets i e ∧ packets i t.th = 0 ∧ packets i t.hs = 0)
    (z : E → ZMod 2) :
    edgeRowReadout queries
        (finiteColumnRepair (fun e => optionalTriangleChain (triangles e)) z) = 0 ∧
    edgeRowReadout packets
        (finiteColumnRepair (fun e => optionalTriangleChain (triangles e)) z) =
      edgeRowReadout packets z ∧
    ∀ phi, edgePairing
        (finiteColumnRepair (fun e => optionalTriangleChain (triangles e)) z)
        (graphCut src dst phi) = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · exact finite_column_repair_query_zero _ _
      (optional_triangle_query_zero triangles queries hq) z
  · exact finite_column_repair_matches _ _
      (optional_triangle_packet_matches triangles packets hzero hmatch) z
  · intro phi
    have hz := finite_column_repair_query_zero
      (fun e => optionalTriangleChain (triangles e))
      (edgeRowReadout (fun _ : Unit => graphCut src dst phi))
      (by intro e; funext i; exact optional_triangle_cut_zero (triangles e) phi) z
    exact congrFun hz ()
end TriangleColumns

/-- Actual endpoint products span more than one modulus whenever one lower
endpoint is above half the modulus and the other interval has a two-step
gap. This supports the ordinary unknown-edge test for nonsingleton odd atoms. -/
theorem upper_half_product_range_span (K xlo xhi ylo yhi : ℕ)
    (hx : xlo ≤ xhi) (hy : ylo + 2 ≤ yhi) (hhalf : K < 2 * xlo) :
    xlo * ylo + K < xhi * yhi := by
  have hm := Nat.mul_le_mul hx hy
  calc
    xlo * ylo + K < xlo * ylo + 2 * xlo := Nat.add_lt_add_left hhalf _
    _ = xlo * (ylo + 2) := by rw [Nat.mul_add, Nat.mul_comm xlo 2]
    _ ≤ xhi * yhi := hm

#print axioms linear_repair_preserves_signature
#print axioms linear_repair_query_image
#print axioms affine_repair_witness
#print axioms affine_repair_query_image
#print axioms finite_coordinate_expansion
#print axioms finite_column_repair_mem
#print axioms finite_column_repair_matches
#print axioms finite_column_repair_query_zero
#print axioms optional_triangle_cut_zero
#print axioms optional_triangle_query_zero
#print axioms optional_triangle_packet_matches
#print axioms finite_triangle_repair_properties
#print axioms upper_half_product_range_span

end SemiprimeDiscussion
