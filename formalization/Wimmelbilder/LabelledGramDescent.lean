import Mathlib.LinearAlgebra.Span.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! A symmetric Gram form on labelled generators descends to their actual
    feature span exactly when all evaluation dependencies annihilate it.
    The construction uses arbitrary preimages, not an assumed linear
    section. Arithmetic row values and dependency acquisition are separate. -/

section Descent

variable {R L U X : Type*} [CommRing R]
  [AddCommGroup L] [Module R L] [AddCommGroup U] [Module R U]
  [AddCommGroup X] [Module R X]

/-- A zero dependency in the left argument also vanishes in the right
argument of an actual symmetric bilinear map. -/
theorem labelled_gram_right_kernel
    (E : L →ₗ[R] U) (B : L →ₗ[R] L →ₗ[R] X)
    (hsymm : ∀ x y, B x y = B y x)
    (hker : ∀ k, E k = 0 → ∀ x, B k x = 0)
    (k : L) (hk : E k = 0) (x : L) : B x k = 0 := by
  rw [hsymm x k]
  exact hker k hk x

/-- Evaluation-equivalent first coordinates give the same Gram value. -/
theorem labelled_gram_left_fiber
    (E : L →ₗ[R] U) (B : L →ₗ[R] L →ₗ[R] X)
    (hker : ∀ k, E k = 0 → ∀ x, B k x = 0)
    (x x' y : L) (hx : E x = E x') : B x y = B x' y := by
  have hz : E (x - x') = 0 := by rw [map_sub, hx, sub_self]
  have h := hker (x - x') hz y
  exact sub_eq_zero.mp (by simpa only [map_sub, LinearMap.sub_apply] using h)

/-- Both coordinates may be changed by actual feature dependencies. -/
theorem labelled_gram_fiber_congr
    (E : L →ₗ[R] U) (B : L →ₗ[R] L →ₗ[R] X)
    (hsymm : ∀ x y, B x y = B y x)
    (hker : ∀ k, E k = 0 → ∀ x, B k x = 0)
    (x x' y y' : L) (hx : E x = E x') (hy : E y = E y') :
    B x y = B x' y' := by
  calc
    B x y = B x' y := labelled_gram_left_fiber E B hker x x' y hx
    _ = B y x' := hsymm x' y
    _ = B y' x' := labelled_gram_left_fiber E B hker y y' x' hy
    _ = B x' y' := hsymm y' x'

/-- Checks against spanning generators suffice; no independence of the
generators is assumed. In finite matrix coordinates these are the rows
B(k,e_i)=0 for every retained evaluation dependency k. -/
theorem labelled_gram_generator_test
    {I : Type*} (E : L →ₗ[R] U) (B : L →ₗ[R] L →ₗ[R] X)
    (e : I → L) (hspan : Submodule.span R (Set.range e) = ⊤)
    (htest : ∀ k, E k = 0 → ∀ i, B k (e i) = 0) :
    ∀ k, E k = 0 → ∀ x, B k x = 0 := by
  intro k hk x
  have hx : x ∈ Submodule.span R (Set.range e) := by rw [hspan]; trivial
  induction hx using Submodule.span_induction with
  | mem z hz =>
      obtain ⟨i, rfl⟩ := hz
      exact htest k hk i
  | zero => simp
  | add x y hx hy ihx ihy => simp [ihx, ihy]
  | smul a x hx ih => simp [ih]

/-- It suffices to check a spanning list of dependencies against a spanning
list of labelled generators. Neither list is assumed independent. -/
theorem labelled_gram_dependency_generator_test
    {I J : Type*} (E : L →ₗ[R] U) (B : L →ₗ[R] L →ₗ[R] X)
    (e : I → L) (d : J → L)
    (hspan : Submodule.span R (Set.range e) = ⊤)
    (hdeps : Submodule.span R (Set.range d) = LinearMap.ker E)
    (htest : ∀ j i, B (d j) (e i) = 0) :
    ∀ k, E k = 0 → ∀ x, B k x = 0 := by
  apply labelled_gram_generator_test E B e hspan
  intro k hk i
  have hmem : k ∈ Submodule.span R (Set.range d) := by
    rw [hdeps]
    exact hk
  clear hk
  induction hmem using Submodule.span_induction with
  | mem z hz =>
      obtain ⟨j, rfl⟩ := hz
      exact htest j i
  | zero => simp
  | add x y hx hy ihx ihy => simp [ihx, ihy]
  | smul a x hx ih => simp [ih]

noncomputable def gramRepresentative
    (E : L →ₗ[R] U) (hE : Function.Surjective E) (u : U) : L :=
  Classical.choose (hE u)

@[simp] theorem gram_representative_evaluation
    (E : L →ₗ[R] U) (hE : Function.Surjective E) (u : U) :
    E (gramRepresentative E hE u) = u :=
  Classical.choose_spec (hE u)

/-- Construct an actual bilinear map on the evaluated feature space.
The section chosen for the definition need not be linear: independence
of representatives supplies both linearity proofs. -/
noncomputable def descendedLabelledGram
    (E : L →ₗ[R] U) (hE : Function.Surjective E)
    (B : L →ₗ[R] L →ₗ[R] X) (hsymm : ∀ x y, B x y = B y x)
    (hker : ∀ k, E k = 0 → ∀ x, B k x = 0) : U →ₗ[R] U →ₗ[R] X where
  toFun u :=
    { toFun := fun v => B (gramRepresentative E hE u) (gramRepresentative E hE v)
      map_add' := by
        intro v w
        calc
          B (gramRepresentative E hE u) (gramRepresentative E hE (v+w)) =
              B (gramRepresentative E hE u)
                (gramRepresentative E hE v + gramRepresentative E hE w) :=
            labelled_gram_fiber_congr E B hsymm hker _ _ _ _ rfl (by simp)
          _ = _ := by simp
      map_smul' := by
        intro a v
        calc
          B (gramRepresentative E hE u) (gramRepresentative E hE (a • v)) =
              B (gramRepresentative E hE u) (a • gramRepresentative E hE v) :=
            labelled_gram_fiber_congr E B hsymm hker _ _ _ _ rfl (by simp)
          _ = _ := by simp }
  map_add' := by
    intro u v
    ext w
    change B (gramRepresentative E hE (u+v)) (gramRepresentative E hE w) = _
    calc
      B (gramRepresentative E hE (u+v)) (gramRepresentative E hE w) =
          B (gramRepresentative E hE u + gramRepresentative E hE v)
            (gramRepresentative E hE w) :=
        labelled_gram_fiber_congr E B hsymm hker _ _ _ _ (by simp) rfl
      _ = _ := by simp
  map_smul' := by
    intro a u
    ext w
    change B (gramRepresentative E hE (a • u)) (gramRepresentative E hE w) = _
    calc
      B (gramRepresentative E hE (a • u)) (gramRepresentative E hE w) =
          B (a • gramRepresentative E hE u) (gramRepresentative E hE w) :=
        labelled_gram_fiber_congr E B hsymm hker _ _ _ _ (by simp) rfl
      _ = _ := by simp

/-- The descended map evaluates the original Gram form on every labelled
pair, rather than merely on chosen representatives. -/
theorem descended_labelled_gram_evaluation
    (E : L →ₗ[R] U) (hE : Function.Surjective E)
    (B : L →ₗ[R] L →ₗ[R] X) (hsymm : ∀ x y, B x y = B y x)
    (hker : ∀ k, E k = 0 → ∀ x, B k x = 0) (x y : L) :
    descendedLabelledGram E hE B hsymm hker (E x) (E y) = B x y := by
  change B (gramRepresentative E hE (E x)) (gramRepresentative E hE (E y)) = B x y
  exact labelled_gram_fiber_congr E B hsymm hker _ _ _ _ (by simp) (by simp)

/-- Symmetry is preserved on the actual feature space. -/
theorem descended_labelled_gram_symmetric
    (E : L →ₗ[R] U) (hE : Function.Surjective E)
    (B : L →ₗ[R] L →ₗ[R] X) (hsymm : ∀ x y, B x y = B y x)
    (hker : ∀ k, E k = 0 → ∀ x, B k x = 0) (u v : U) :
    descendedLabelledGram E hE B hsymm hker u v =
      descendedLabelledGram E hE B hsymm hker v u :=
  hsymm _ _

/-- Any genuine descended bilinear form must annihilate every dependency. -/
theorem labelled_gram_descent_necessary
    (E : L →ₗ[R] U) (B : L →ₗ[R] L →ₗ[R] X)
    (D : U →ₗ[R] U →ₗ[R] X)
    (hD : ∀ x y, D (E x) (E y) = B x y) :
    ∀ k, E k = 0 → ∀ x, B k x = 0 := by
  intro k hk x
  rw [← hD k x, hk]
  simp

/-- The factor through a surjective feature evaluation is unique. -/
theorem labelled_gram_descent_unique
    (E : L →ₗ[R] U) (hE : Function.Surjective E)
    (B : L →ₗ[R] L →ₗ[R] X) (D D' : U →ₗ[R] U →ₗ[R] X)
    (hD : ∀ x y, D (E x) (E y) = B x y)
    (hD' : ∀ x y, D' (E x) (E y) = B x y) : D = D' := by
  ext u v
  obtain ⟨x, rfl⟩ := hE u
  obtain ⟨y, rfl⟩ := hE v
  exact (hD x y).trans (hD' x y).symm

/-- Exact descent criterion for the symmetric labelled Gram form. -/
theorem labelled_gram_descent_iff
    (E : L →ₗ[R] U) (hE : Function.Surjective E)
    (B : L →ₗ[R] L →ₗ[R] X) (hsymm : ∀ x y, B x y = B y x) :
    (∃! D : U →ₗ[R] U →ₗ[R] X, ∀ x y, D (E x) (E y) = B x y) ↔
      (∀ k, E k = 0 → ∀ x, B k x = 0) := by
  constructor
  · rintro ⟨D, hD, _⟩
    exact labelled_gram_descent_necessary E B D hD
  · intro hker
    refine ⟨descendedLabelledGram E hE B hsymm hker,
      descended_labelled_gram_evaluation E hE B hsymm hker, ?_⟩
    intro D hD
    exact labelled_gram_descent_unique E hE B D _ hD
      (descended_labelled_gram_evaluation E hE B hsymm hker)

/-- Necessary and sufficient generator-level Gram constraints, with actual
spanning certificates for both the labels and their evaluation kernel.
For finite I,J these are exactly a finite matrix of scalar equations. -/
theorem labelled_gram_descent_generator_iff
    {I J : Type*} (E : L →ₗ[R] U) (hE : Function.Surjective E)
    (B : L →ₗ[R] L →ₗ[R] X) (hsymm : ∀ x y, B x y = B y x)
    (e : I → L) (d : J → L)
    (hspan : Submodule.span R (Set.range e) = ⊤)
    (hdeps : Submodule.span R (Set.range d) = LinearMap.ker E) :
    (∃! D : U →ₗ[R] U →ₗ[R] X, ∀ x y, D (E x) (E y) = B x y) ↔
      (∀ j i, B (d j) (e i) = 0) := by
  rw [labelled_gram_descent_iff E hE B hsymm]
  constructor
  · intro hker j i
    have hd : d j ∈ LinearMap.ker E := by
      rw [← hdeps]
      exact Submodule.subset_span ⟨j, rfl⟩
    exact hker (d j) hd (e i)
  · exact labelled_gram_dependency_generator_test E B e d hspan hdeps

end Descent

#print axioms labelled_gram_right_kernel
#print axioms labelled_gram_left_fiber
#print axioms labelled_gram_fiber_congr
#print axioms labelled_gram_generator_test
#print axioms labelled_gram_dependency_generator_test
#print axioms gram_representative_evaluation
#print axioms descended_labelled_gram_evaluation
#print axioms descended_labelled_gram_symmetric
#print axioms labelled_gram_descent_necessary
#print axioms labelled_gram_descent_unique
#print axioms labelled_gram_descent_iff
#print axioms labelled_gram_descent_generator_iff

end SemiprimeDiscussion
