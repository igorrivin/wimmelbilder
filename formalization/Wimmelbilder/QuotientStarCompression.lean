import Wimmelbilder.SUnitRelationReadout
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

section Incidence
variable {V E C : Type*} [Fintype V] [Fintype E] [DecidableEq V]

/-- The actual signed column of an oriented quotient edge. -/
def quotientIncidence (src dst : E → V) (v : V) (i : E) : ℤ :=
  (if src i = v then 1 else 0) - (if dst i = v then 1 else 0)

def quotientBoundary (src dst : E → V) (e : E → ℤ) (v : V) : ℤ :=
  ∑ i, quotientIncidence src dst v i * e i

/-- Testing the actual boundary against any vertex weights is the edge difference sum. -/
theorem quotient_boundary_pairing (src dst : E → V) (e : E → ℤ) (f : V → ℤ) :
    (∑ v, f v * quotientBoundary src dst e v) =
      ∑ i, (f (src i) - f (dst i)) * e i := by
  unfold quotientBoundary
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  simp [quotientIncidence, sub_mul, mul_sub, Finset.sum_sub_distrib, mul_ite]

variable [DecidableEq C]

def quotientComponentSum (component : V → C) (u : V → ℤ) (c : C) : ℤ :=
  ∑ v, if component v = c then u v else 0

/-- Actual within-component edges preserve the integer sum on each component. -/
theorem quotient_boundary_component_zero (component : V → C)
    (src dst : E → V) (hcomp : ∀ i, component (src i) = component (dst i))
    (e : E → ℤ) (c : C) :
    quotientComponentSum component (quotientBoundary src dst e) c = 0 := by
  have h := quotient_boundary_pairing src dst e
    (fun v => if component v = c then 1 else 0)
  simpa [quotientComponentSum, ite_mul, hcomp] using h

/-- Each vertex supplies its explicit quotient edge to its component root.
Root vertices contribute zero columns, so no separate edge enumeration is needed. -/
def quotientStarBoundary (component : V → C) (root : C → V) (u : V → ℤ) : V → ℤ :=
  quotientBoundary id (fun v => root (component v)) u

/-- The explicit star lift recovers every coordinate, with only the component sum
left at the root. This formula is derived from the literal signed incidence. -/
theorem quotient_star_boundary_formula (component : V → C) (root : C → V)
    (hroot : ∀ c, component (root c) = c) (u : V → ℤ) (v : V) :
    quotientStarBoundary component root u v = u v -
      if root (component v) = v then quotientComponentSum component u (component v) else 0 := by
  have hi (x : V) : root (component x) = v ↔
      component x = component v ∧ root (component v) = v := by
    constructor
    · intro h
      have hc : component x = component v := by
        simpa only [hroot] using congrArg component h
      exact ⟨hc, hc ▸ h⟩
    · rintro ⟨hc, hv⟩
      exact hc ▸ hv
  have hs : (∑ x, if root (component x) = v then u x else 0) =
      if root (component v) = v then quotientComponentSum component u (component v) else 0 := by
    by_cases hv : root (component v) = v
    · rw [ite_eq_left hv]
      unfold quotientComponentSum
      apply Finset.sum_congr rfl
      intro x _
      by_cases hx : component x = component v
      · simp [hx, hv]
      · have hn : root (component x) ≠ v := fun h => hx ((hi x).mp h).1
        simp [hx, hn]
    · rw [ite_eq_right hv]
      apply Finset.sum_eq_zero
      intro x _
      have hn : root (component x) ≠ v := fun h => hv ((hi x).mp h).2
      simp [hn]
  simp only [quotientStarBoundary, quotientBoundary, quotientIncidence,
    sub_mul, Finset.sum_sub_distrib, ite_mul, one_mul, zero_mul, id_eq]
  simp only [Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  rw [hs]

/-- A component-zero integer vector has its explicit star-edge lift: use the
vector itself as the edge coefficients, with harmless root self-edges. -/
theorem quotient_star_lift (component : V → C) (root : C → V)
    (hroot : ∀ c, component (root c) = c) (u : V → ℤ)
    (hu : ∀ c, quotientComponentSum component u c = 0) :
    quotientStarBoundary component root u = u := by
  funext v
  rw [quotient_star_boundary_formula component root hroot u v]
  simp [hu]

/-- The star's integer incidence image is derived exactly, not assumed as a
connectivity or rank premise. -/
theorem quotient_star_image_iff (component : V → C) (root : C → V)
    (hroot : ∀ c, component (root c) = c) (u : V → ℤ) :
    (∃ e : V → ℤ, quotientStarBoundary component root e = u) ↔
      ∀ c, quotientComponentSum component u c = 0 := by
  constructor
  · rintro ⟨e, rfl⟩ c
    exact quotient_boundary_component_zero component id
      (fun v => root (component v)) (fun v => (hroot (component v)).symm) e c
  · intro hu
    exact ⟨u, quotient_star_lift component root hroot u hu⟩

end Incidence

section Products
variable {V E C G : Type*} [Fintype V] [Fintype E]
  [DecidableEq V] [DecidableEq C] [CommGroup G]

/-- The product of actual oriented quotient rows has the actual seed boundary
as its exponent vector, including negative coefficients and repeated edges. -/
theorem quotient_product_boundary (a : V → G) (src dst : E → V) (e : E → ℤ) :
    (∏ i, (a (src i) / a (dst i)) ^ e i) =
      ∏ v, a v ^ quotientBoundary src dst e v := by
  have hi (w : V) : (∏ v, a v ^ (if w = v then (1 : ℤ) else 0)) = a w := by
    simp [apply_ite]
  have hr (i : E) : (∏ v, a v ^ quotientIncidence src dst v i) =
      a (src i) / a (dst i) := by
    simp only [quotientIncidence, zpow_sub, Finset.prod_mul_distrib, Finset.prod_inv_distrib]
    rw [hi, hi]
    rw [div_eq_mul_inv]
  simpa only [hr, quotientBoundary] using
    shared_atom_row_expansion a (quotientIncidence src dst) e

omit [DecidableEq C] in
private theorem quotient_star_product (component : V → C) (root : C → V)
    (a : V → G) (e : V → ℤ) :
    (∏ v, (a v / a (root (component v))) ^ e v) =
      ∏ v, a v ^ quotientStarBoundary component root e v := by
  simpa only [quotientStarBoundary, id_eq] using
    quotient_product_boundary a id (fun v => root (component v)) e

/-- Every full edge array compresses to the explicit star coefficients given
by its boundary. Both the integer seed vector and the actual group product agree. -/
theorem quotient_star_compression (component : V → C) (root : C → V)
    (hroot : ∀ c, component (root c) = c) (a : V → G)
    (src dst : E → V) (hcomp : ∀ i, component (src i) = component (dst i))
    (e : E → ℤ) :
    let u := quotientBoundary src dst e
    quotientStarBoundary component root u = u ∧
      (∏ v, (a v / a (root (component v))) ^ u v) =
        ∏ i, (a (src i) / a (dst i)) ^ e i := by
  dsimp only
  have hu := quotient_star_lift component root hroot (quotientBoundary src dst e)
    (quotient_boundary_component_zero component src dst hcomp e)
  refine ⟨hu, ?_⟩
  rw [quotient_star_product component root a (quotientBoundary src dst e),
    quotient_product_boundary a src dst e]
  rw [hu]

/-- The actual star relation image is exactly the component-zero part of the
vertex-product kernel. This derives the compression used for all within-component quotients. -/
theorem quotient_star_relation_image_iff (component : V → C) (root : C → V)
    (hroot : ∀ c, component (root c) = c) (a : V → G) (u : V → ℤ) :
    (∃ e : V → ℤ, quotientStarBoundary component root e = u ∧
      (∏ v, (a v / a (root (component v))) ^ e v) = 1) ↔
      (∀ c, quotientComponentSum component u c = 0) ∧ (∏ v, a v ^ u v) = 1 := by
  constructor
  · rintro ⟨e, he, hp⟩
    refine ⟨(quotient_star_image_iff component root hroot u).mp ⟨e, he⟩, ?_⟩
    rw [quotient_star_product component root a e] at hp
    simpa only [he] using hp
  · rintro ⟨hu, hp⟩
    have he := quotient_star_lift component root hroot u hu
    refine ⟨u, he, ?_⟩
    rw [quotient_star_product component root a u]
    simpa only [he] using hp

end Products

#print axioms quotient_boundary_pairing
#print axioms quotient_boundary_component_zero
#print axioms quotient_star_boundary_formula
#print axioms quotient_star_lift
#print axioms quotient_star_image_iff
#print axioms quotient_product_boundary
#print axioms quotient_star_compression
#print axioms quotient_star_relation_image_iff

end SemiprimeDiscussion
