import Wimmelbilder.KnownRowTransport

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Exact public-point removal for an actual finite involution kernel.
The two point-star sums are disjoint. In particular, projection of a
zero-valued transport row need not retain its old zero value. Acquisition
of public points, compact membership, tensor bases, and costs is separate. -/

/-- Remove the union of the coordinate lines indexed by `P`. -/
def pointProjectedRow {X A : Type*} [DecidableEq X] [Zero A]
    (P : Finset X) (Q : X → X → A) (x y : X) : A :=
  if x ∈ P ∨ y ∈ P then 0 else Q x y

/-- Sum a row along the graph of the supplied partner map. -/
def finitePartnerKernel {X A : Type*} [Fintype X] [AddCommMonoid A]
    (tau : X → X) (Q : X → X → A) : A :=
  ∑ x : X, Q x (tau x)

/-- The second star omits entries already counted by the first star. -/
def publicPointCorrection {X A : Type*} [DecidableEq X] [AddCommMonoid A]
    (P : Finset X) (tau : X → X) (Q : X → X → A) : A :=
  (∑ a ∈ P, Q a (tau a)) +
    ∑ b ∈ P.filter (fun b => tau b ∉ P), Q (tau b) b

/-- A projected row is zero exactly when the original row is supported
on the union of the selected coordinate lines. -/
theorem point_projected_row_eq_zero_iff
    {X A : Type*} [DecidableEq X] [Zero A]
    (P : Finset X) (Q : X → X → A) :
    (∀ x y, pointProjectedRow P Q x y = 0) ↔
      ∀ x y, x ∉ P → y ∉ P → Q x y = 0 := by
  constructor
  · intro h x y hx hy
    simpa [pointProjectedRow, hx, hy] using h x y
  · intro h x y
    by_cases hx : x ∈ P <;> by_cases hy : y ∈ P
    all_goals simp [pointProjectedRow, hx, hy, h]

/-- On separable rows this is literally projection of both function legs. -/
theorem point_projected_separable
    {X R : Type*} [DecidableEq X] [MulZeroClass R]
    (P : Finset X) (f g : X → R) (x y : X) :
    pointProjectedRow P (fun a b => f a * g b) x y =
      (if x ∈ P then 0 else f x) * (if y ∈ P then 0 else g y) := by
  by_cases hx : x ∈ P <;> by_cases hy : y ∈ P
  all_goals simp [pointProjectedRow, hx, hy]

/-- The local three-way split retains every row entry once. -/
theorem public_point_entry_partition
    {X A : Type*} [DecidableEq X] [AddCommMonoid A]
    (P : Finset X) (Q : X → X → A) (x y : X) :
    Q x y = pointProjectedRow P Q x y +
      (if x ∈ P then Q x y else 0) +
      (if x ∉ P ∧ y ∈ P then Q x y else 0) := by
  by_cases hx : x ∈ P <;> by_cases hy : y ∈ P
  all_goals simp [pointProjectedRow, hx, hy]

/-- Reindex the second-coordinate star by the actual involution. -/
theorem public_point_second_star_reindex
    {X A : Type*} [Fintype X] [DecidableEq X] [AddCommMonoid A]
    (P : Finset X) (tau : X → X) (hinv : Function.Involutive tau)
    (Q : X → X → A) :
    (∑ x : X, if x ∉ P ∧ tau x ∈ P then Q x (tau x) else 0) =
      ∑ b ∈ P.filter (fun b => tau b ∉ P), Q (tau b) b := by
  have hset : Finset.univ.filter (fun b : X => b ∈ P ∧ tau b ∉ P) =
      P.filter (fun b => tau b ∉ P) := by
    ext b
    simp
  calc
    _ = ∑ b : X, if b ∈ P ∧ tau b ∉ P then Q (tau b) b else 0 := by
      apply Fintype.sum_bijective tau hinv.bijective
      intro x
      simp only [hinv x, and_comm]
    _ = _ := by
      rw [← Finset.sum_filter, hset]

/-- Exact kernel decomposition, without subtraction or a stability
assumption on `P`. Both removed coordinate lines are explicitly read. -/
theorem finite_partner_public_point_decomposition
    {X A : Type*} [Fintype X] [DecidableEq X] [AddCommMonoid A]
    (P : Finset X) (tau : X → X) (hinv : Function.Involutive tau)
    (Q : X → X → A) :
    finitePartnerKernel tau Q =
      finitePartnerKernel tau (pointProjectedRow P Q) +
        publicPointCorrection P tau Q := by
  have hfirst : (∑ x : X, if x ∈ P then Q x (tau x) else 0) =
      ∑ a ∈ P, Q a (tau a) := by
    rw [← Finset.sum_filter]
    simp
  unfold finitePartnerKernel publicPointCorrection
  calc
    _ = ∑ x : X, (pointProjectedRow P Q x (tau x) +
        (if x ∈ P then Q x (tau x) else 0) +
        (if x ∉ P ∧ tau x ∈ P then Q x (tau x) else 0)) := by
      apply Finset.sum_congr rfl
      intro x _
      exact public_point_entry_partition P Q x (tau x)
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_add_distrib, hfirst,
        public_point_second_star_reindex P tau hinv Q, add_assoc]

/-- Inclusion-exclusion version: the overlap of the two stars is
subtracted exactly once. -/
theorem public_point_correction_inclusion_exclusion
    {X A : Type*} [DecidableEq X] [AddCommGroup A]
    (P : Finset X) (tau : X → X) (Q : X → X → A) :
    publicPointCorrection P tau Q =
      (∑ a ∈ P, Q a (tau a)) + (∑ b ∈ P, Q (tau b) b) -
        ∑ b ∈ P.filter (fun b => tau b ∈ P), Q (tau b) b := by
  have hsplit := Finset.sum_filter_add_sum_filter_not P
    (fun b => tau b ∈ P) (fun b => Q (tau b) b)
  unfold publicPointCorrection
  rw [← hsplit]
  apply eq_sub_iff_add_eq.mpr
  ac_rfl

/-- Public corrections are linear in the whole row. -/
theorem public_point_correction_add
    {X A : Type*} [DecidableEq X] [AddCommMonoid A]
    (P : Finset X) (tau : X → X) (Q R : X → X → A) :
    publicPointCorrection P tau (fun x y => Q x y + R x y) =
      publicPointCorrection P tau Q + publicPointCorrection P tau R := by
  simp only [publicPointCorrection, Finset.sum_add_distrib]
  ac_rfl

/-- A known row receives its acquired point correction, with its sign
determined by the coefficient group. -/
theorem finite_partner_projected_known_value
    {X A : Type*} [Fintype X] [DecidableEq X] [AddCommGroup A]
    (P : Finset X) (tau : X → X) (hinv : Function.Involutive tau)
    (Q : X → X → A) (value : A)
    (hknown : finitePartnerKernel tau Q = value) :
    finitePartnerKernel tau (pointProjectedRow P Q) =
      value - publicPointCorrection P tau Q := by
  have h := finite_partner_public_point_decomposition P tau hinv Q
  rw [hknown] at h
  exact eq_sub_iff_add_eq.mpr h.symm

/-- In characteristic two the correction is added to the old value. -/
theorem finite_partner_projected_binary_value
    {X : Type*} [Fintype X] [DecidableEq X]
    (P : Finset X) (tau : X → X) (hinv : Function.Involutive tau)
    (Q : X → X → ZMod 2) (value : ZMod 2)
    (hknown : finitePartnerKernel tau Q = value) :
    finitePartnerKernel tau (pointProjectedRow P Q) =
      value + publicPointCorrection P tau Q := by
  have h := finite_partner_public_point_decomposition P tau hinv Q
  rw [hknown] at h
  calc
    _ = (finitePartnerKernel tau (pointProjectedRow P Q) +
        publicPointCorrection P tau Q) + publicPointCorrection P tau Q := by
      rw [add_assoc, CharTwo.add_self_eq_zero, add_zero]
    _ = _ := by rw [← h]

/-- A first-coordinate point star is evaluated at one actual partner. -/
theorem finite_partner_first_point_star
    {X A : Type*} [Fintype X] [DecidableEq X] [AddCommMonoid A]
    (tau : X → X) (a : X) (g : X → A) :
    finitePartnerKernel tau (fun x y => if x = a then g y else 0) = g (tau a) := by
  simp [finitePartnerKernel]

/-- The second-coordinate point star also has one partner evaluation;
its proof uses the actual involution rather than row symmetry. -/
theorem finite_partner_second_point_star
    {X A : Type*} [Fintype X] [DecidableEq X] [AddCommMonoid A]
    (tau : X → X) (hinv : Function.Involutive tau) (a : X) (f : X → A) :
    finitePartnerKernel tau (fun x y => if y = a then f x else 0) = f (tau a) := by
  have heq : ∀ x, tau x = a ↔ x = tau a := by
    intro x
    constructor
    · intro h
      simpa only [hinv x] using congrArg tau h
    · intro h
      rw [h, hinv a]
  simp [finitePartnerKernel, heq]

/-- Specialization to the genuine inverse-partner sum on a finite
commutative group of units. -/
theorem finite_inverse_public_point_decomposition
    {G A : Type*} [CommGroup G] [Fintype G] [DecidableEq G] [AddCommMonoid A]
    (P : Finset G) (Q : G → G → A) (N : G) :
    (∑ x : G, Q x (N * x⁻¹)) =
      (∑ x : G, pointProjectedRow P Q x (N * x⁻¹)) +
        (∑ a ∈ P, Q a (N * a⁻¹)) +
        ∑ b ∈ P.filter (fun b => N * b⁻¹ ∉ P), Q (N * b⁻¹) b := by
  have h := finite_partner_public_point_decomposition P (inversePartner N)
    (inverse_partner_involution N) Q
  unfold finitePartnerKernel publicPointCorrection inversePartner at h
  rw [← add_assoc] at h
  exact h

/-- Reciprocal transport has zero whole-row difference. This is proved
by the finite change of variables, not supplied as an invariance axiom. -/
theorem finite_inverse_transport_difference_zero
    {G : Type*} [CommGroup G] [Fintype G]
    (Q : G → G → ZMod 2) (a N : G) :
    finitePartnerKernel (inversePartner N)
      (fun x y => Q x y + Q (a⁻¹ * x) (a * y)) = 0 := by
  simp only [finitePartnerKernel, inversePartner, Finset.sum_add_distrib]
  rw [finite_inverse_row_transport, CharTwo.add_self_eq_zero]

/-- The projected transport row has the sum of the two acquired point
corrections. The public set need not be transport invariant, and the
new right-hand side is not asserted to vanish. -/
theorem finite_inverse_projected_transport_value
    {G : Type*} [CommGroup G] [Fintype G] [DecidableEq G]
    (P : Finset G) (Q : G → G → ZMod 2) (a N : G) :
    finitePartnerKernel (inversePartner N)
      (pointProjectedRow P (fun x y => Q x y + Q (a⁻¹ * x) (a * y))) =
        publicPointCorrection P (inversePartner N) Q +
        publicPointCorrection P (inversePartner N)
          (fun x y => Q (a⁻¹ * x) (a * y)) := by
  have h := finite_partner_projected_binary_value P (inversePartner N)
    (inverse_partner_involution N)
    (fun x y => Q x y + Q (a⁻¹ * x) (a * y)) 0
    (finite_inverse_transport_difference_zero Q a N)
  simpa only [zero_add, public_point_correction_add] using h

#print axioms point_projected_row_eq_zero_iff
#print axioms point_projected_separable
#print axioms public_point_entry_partition
#print axioms public_point_second_star_reindex
#print axioms finite_partner_public_point_decomposition
#print axioms public_point_correction_inclusion_exclusion
#print axioms public_point_correction_add
#print axioms finite_partner_projected_known_value
#print axioms finite_partner_projected_binary_value
#print axioms finite_partner_first_point_star
#print axioms finite_partner_second_point_star
#print axioms finite_inverse_public_point_decomposition
#print axioms finite_inverse_transport_difference_zero
#print axioms finite_inverse_projected_transport_value

end SemiprimeDiscussion
