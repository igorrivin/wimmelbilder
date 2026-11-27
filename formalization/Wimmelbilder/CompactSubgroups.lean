import Mathlib.LinearAlgebra.Prod

namespace SemiprimeDiscussion

/-! A linear map compactly specifies its graph and all syndrome fibers.
    These structural statements do not assert a sampling/acquisition rate.
    Finite binary matrix counts and bit costs are not formalized here. -/

variable {R V W : Type*} [Semiring R]
  [AddCommGroup V] [AddCommGroup W] [Module R V] [Module R W]

/-- The publicly evaluable syndrome `(x,y) ↦ y - A x`. -/
def compactSyndrome (A : V →ₗ[R] W) : V × W →ₗ[R] W :=
  (-A).coprod LinearMap.id

@[simp]
theorem compactSyndrome_apply (A : V →ₗ[R] W) (z : V × W) :
    compactSyndrome A z = z.2 - A z.1 := by
  simp [compactSyndrome, LinearMap.coprod_apply, sub_eq_add_neg, add_comm]

/-- The graph is exactly the syndrome kernel, using mathlib's graph theorem. -/
theorem compact_graph_eq_kernel (A : V →ₗ[R] W) :
    A.graph = (compactSyndrome A).ker :=
  LinearMap.graph_eq_ker_coprod A

/-- Every syndrome has the explicit preimage `(0,y)`. -/
theorem compactSyndrome_surjective (A : V →ₗ[R] W) :
    Function.Surjective (compactSyndrome A) := by
  intro y
  exact ⟨(0, y), by simp⟩

/-- Distinct linear maps define distinct graph submodules. -/
theorem compact_graph_injective :
    Function.Injective (fun A : V →ₗ[R] W => A.graph) := by
  intro A B h
  change A.graph = B.graph at h
  ext x
  have hx : (x, A x) ∈ B.graph := by
    rw [← h]
    exact (LinearMap.mem_graph_iff A (x, A x)).mpr rfl
  exact (LinearMap.mem_graph_iff B (x, A x)).mp hx

/-- Syndrome equality is precisely membership of the difference in the graph. -/
theorem compact_same_syndrome_iff (A : V →ₗ[R] W) (z z' : V × W) :
    compactSyndrome A z = compactSyndrome A z' ↔ z - z' ∈ A.graph := by
  rw [compact_graph_eq_kernel, LinearMap.mem_ker, map_sub, sub_eq_zero]

/-- A triangular change of coordinates makes syndrome the second coordinate. -/
def compactCoordinates (A : V →ₗ[R] W) : (V × W) ≃ₗ[R] (V × W) :=
  (LinearEquiv.refl R V).skewProd (LinearEquiv.refl R W) (-A)

@[simp]
theorem compactCoordinates_apply (A : V →ₗ[R] W) (z : V × W) :
    compactCoordinates A z = (z.1, z.2 - A z.1) := by
  simp [compactCoordinates, sub_eq_add_neg]

@[simp]
theorem compactCoordinates_symm_apply (A : V →ₗ[R] W) (z : V × W) :
    (compactCoordinates A).symm z = (z.1, z.2 + A z.1) := by
  simp [compactCoordinates]

/-- The graph is sent exactly to the zero-syndrome coordinate slice. -/
theorem compact_graph_iff_zero_coordinate (A : V →ₗ[R] W) (z : V × W) :
    z ∈ A.graph ↔ (compactCoordinates A z).2 = 0 := by
  rw [compact_graph_eq_kernel, LinearMap.mem_ker]
  simp

/-- A graph element is uniquely specified by its first coordinate. -/
def compactGraphEquiv (A : V →ₗ[R] W) : V ≃ A.graph where
  toFun x := ⟨(x, A x), (LinearMap.mem_graph_iff A _).mpr rfl⟩
  invFun z := z.val.1
  left_inv _ := rfl
  right_inv z := by
    apply Subtype.ext
    change (z.val.1, A z.val.1) = z.val
    apply Prod.ext
    · rfl
    exact ((LinearMap.mem_graph_iff A _).mp z.property).symm

/-- Every fixed syndrome fiber is in explicit bijection with the domain.
    In finite instances this supplies equal fiber sizes without enumeration. -/
def compactSyndromeFiberEquiv (A : V →ₗ[R] W) (y : W) :
    V ≃ {z : V × W // compactSyndrome A z = y} where
  toFun x := ⟨(x, y + A x), by simp⟩
  invFun z := z.val.1
  left_inv _ := rfl
  right_inv z := by
    apply Subtype.ext
    change (z.val.1, y + A z.val.1) = z.val
    apply Prod.ext
    · rfl
    have hz : z.val.2 - A z.val.1 = y := by
      simpa using z.property
    exact (sub_eq_iff_eq_add.mp hz).symm

#print axioms compact_graph_eq_kernel
#print axioms compactSyndrome_surjective
#print axioms compact_graph_injective
#print axioms compact_same_syndrome_iff
#print axioms compactCoordinates
#print axioms compactGraphEquiv
#print axioms compactSyndromeFiberEquiv

end SemiprimeDiscussion
