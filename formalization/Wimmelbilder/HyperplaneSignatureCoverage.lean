import Wimmelbilder.HyperplaneSignature

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Exact coverage certificates for supplied binary hyperplane signatures.
    Off-pivot coefficients parametrize the kernel, and the adjusted rows
    span exactly its image under a supplied row-combination map. If that
    map is injective, the adjusted rows are independent and the extra row
    is outside their span. No canonicalization, dimension computation,
    complete partner index, or implementation cost is asserted here. -/

/-- Fill the omitted pivot coefficient so that the resulting vector lies
    in the kernel of the supplied functional. -/
def hyperplaneFill {I : Type*} [Fintype I] [DecidableEq I]
    (lambda : I → ZMod 2) (k : I) (d : I → ZMod 2) : I → ZMod 2 :=
  Function.update d k (∑ i ∈ Finset.univ.erase k, lambda i * d i)

theorem hyperplane_fill_kernel
    {I : Type*} [Fintype I] [DecidableEq I]
    (lambda d : I → ZMod 2) (k : I) (hk : lambda k = 1) :
    (∑ i : I, lambda i * hyperplaneFill lambda k d i) = 0 := by
  have hrest :
      (∑ i ∈ Finset.univ.erase k, lambda i * hyperplaneFill lambda k d i) =
      ∑ i ∈ Finset.univ.erase k, lambda i * d i := by
    apply Finset.sum_congr rfl
    intro i hi
    simp [hyperplaneFill, Function.update_of_ne (Finset.ne_of_mem_erase hi)]
  rw [← Finset.add_sum_erase Finset.univ
    (fun i => lambda i * hyperplaneFill lambda k d i) (Finset.mem_univ k)]
  rw [hk, one_mul, hrest]
  simp [hyperplaneFill, CharTwo.add_self_eq_zero]

/-- The exact kernel is equivalent to arbitrary coefficient vectors with
    the pivot coordinate removed (represented by fixing it to zero).
    This is an explicit parametrization, not just a spanning inclusion. -/
def hyperplaneCoefficientEquiv
    {I : Type*} [Fintype I] [DecidableEq I]
    (lambda : I → ZMod 2) (k : I) (hk : lambda k = 1) :
    {c : I → ZMod 2 // (∑ i : I, lambda i * c i) = 0} ≃
      {d : I → ZMod 2 // d k = 0} where
  toFun c := ⟨Function.update c.1 k 0, by simp⟩
  invFun d := ⟨hyperplaneFill lambda k d.1,
    hyperplane_fill_kernel lambda d.1 k hk⟩
  left_inv c := by
    apply Subtype.ext
    funext i
    by_cases hi : i = k
    · subst i
      change hyperplaneFill lambda k (Function.update c.1 k 0) k = c.1 k
      simp only [hyperplaneFill, Function.update_self]
      calc
        _ = ∑ j ∈ Finset.univ.erase k, c.1 j * lambda j := by
          apply Finset.sum_congr rfl
          intro j hj
          simp [Function.update_of_ne (Finset.ne_of_mem_erase hj), mul_comm]
        _ = c.1 k := hyperplane_pivot_coefficient lambda c.1 k hk c.2
    · simp [hyperplaneFill, Function.update_of_ne hi]
  right_inv d := by
    apply Subtype.ext
    funext i
    by_cases hi : i = k
    · subst i
      simp [d.2]
    · simp [hyperplaneFill, Function.update_of_ne hi]

/-- Applying the supplied row map to filled coefficients gives precisely
    the combination of adjusted rows with the original off-pivot weights. -/
theorem hyperplane_fill_row_combination
    {I J : Type*} [Fintype I] [DecidableEq I]
    (lambda d : I → ZMod 2) (r : I → J → ZMod 2)
    (k : I) (hk : lambda k = 1) :
    (fun j => ∑ i : I, hyperplaneFill lambda k d i * r i j) =
      (fun j => ∑ i ∈ Finset.univ.erase k,
        d i * (r i j + lambda i * r k j)) := by
  rw [hyperplane_kernel_vector_combination lambda (hyperplaneFill lambda k d)
    r k hk (hyperplane_fill_kernel lambda d k hk)]
  funext j
  apply Finset.sum_congr rfl
  intro i hi
  simp [hyperplaneFill, Function.update_of_ne (Finset.ne_of_mem_erase hi)]

/-- Exact image equality: the kernel row-image and the adjusted-row span
    are equal, in both directions, for arbitrary supplied rows. -/
theorem hyperplane_signature_image_iff
    {I J : Type*} [Fintype I] [DecidableEq I]
    (lambda : I → ZMod 2) (r : I → J → ZMod 2)
    (k : I) (hk : lambda k = 1) (v : J → ZMod 2) :
    (∃ c : I → ZMod 2, (∑ i : I, lambda i * c i) = 0 ∧
      v = fun j => ∑ i : I, c i * r i j) ↔
    (∃ d : I → ZMod 2, d k = 0 ∧
      v = fun j => ∑ i ∈ Finset.univ.erase k,
        d i * (r i j + lambda i * r k j)) := by
  constructor
  · rintro ⟨c, hc, rfl⟩
    refine ⟨Function.update c k 0, by simp, ?_⟩
    rw [hyperplane_kernel_vector_combination lambda c r k hk hc]
    funext j
    apply Finset.sum_congr rfl
    intro i hi
    simp [Function.update_of_ne (Finset.ne_of_mem_erase hi)]
  · rintro ⟨d, _, rfl⟩
    exact ⟨hyperplaneFill lambda k d, hyperplane_fill_kernel lambda d k hk,
      (hyperplane_fill_row_combination lambda d r k hk).symm⟩

/-- Independence is inherited from the original row map. In particular,
    distinct off-pivot coefficient vectors give distinct signature rows. -/
theorem hyperplane_signature_coefficients_unique
    {I J : Type*} [Fintype I] [DecidableEq I]
    (lambda : I → ZMod 2) (r : I → J → ZMod 2)
    (k : I) (hk : lambda k = 1)
    (hIndependent : Function.Injective
      (fun c : I → ZMod 2 => fun j => ∑ i : I, c i * r i j))
    (d e : I → ZMod 2) (hd : d k = 0) (he : e k = 0)
    (hRows : (fun j => ∑ i ∈ Finset.univ.erase k,
        d i * (r i j + lambda i * r k j)) =
      (fun j => ∑ i ∈ Finset.univ.erase k,
        e i * (r i j + lambda i * r k j))) : d = e := by
  have hFilled : hyperplaneFill lambda k d = hyperplaneFill lambda k e := by
    apply hIndependent
    exact (hyperplane_fill_row_combination lambda d r k hk).trans
      (hRows.trans (hyperplane_fill_row_combination lambda e r k hk).symm)
  funext i
  by_cases hi : i = k
  · subst i
    exact hd.trans he.symm
  · have h := congrFun hFilled i
    simpa [hyperplaneFill, Function.update_of_ne hi] using h

/-- Under the same independence hypothesis, the stored extra row is
    genuinely outside the signature. Thus it cannot be lost by treating
    the signature as the entire original row space. -/
theorem hyperplane_extra_not_in_signature
    {I J : Type*} [Fintype I] [DecidableEq I]
    (lambda : I → ZMod 2) (r : I → J → ZMod 2)
    (k : I) (hk : lambda k = 1)
    (hIndependent : Function.Injective
      (fun c : I → ZMod 2 => fun j => ∑ i : I, c i * r i j)) :
    ¬ (∃ d : I → ZMod 2, d k = 0 ∧
      r k = fun j => ∑ i ∈ Finset.univ.erase k,
        d i * (r i j + lambda i * r k j)) := by
  intro h
  obtain ⟨c, hc, hrow⟩ := (hyperplane_signature_image_iff lambda r k hk (r k)).mpr h
  have hunit : (fun j => ∑ i : I,
      (if i = k then (1 : ZMod 2) else 0) * r i j) = r k := by
    funext j
    simp
  have hcoeff : c = (fun i => if i = k then 1 else 0) := by
    apply hIndependent
    exact hrow.symm.trans hunit.symm
  rw [hcoeff] at hc
  simp [hk] at hc

#print axioms hyperplane_fill_kernel
#print axioms hyperplaneCoefficientEquiv
#print axioms hyperplane_fill_row_combination
#print axioms hyperplane_signature_image_iff
#print axioms hyperplane_signature_coefficients_unique
#print axioms hyperplane_extra_not_in_signature

end SemiprimeDiscussion
