import Wimmelbilder.SUnitRelationReadout

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Unmatched auxiliary units need no private square roots when their
exponents in an acquired exact relation are even. These statements prove
the public correction and the actual square-root-of-one readout. They do
not assume or prove that a relation with odd seed parity is acquired. -/

/-- An actual exact relation and even auxiliary coordinates supply a
public square root of the selected seed product, using signed powers. -/
theorem catalogue_even_auxiliary_correction {I J G : Type*}
    [Fintype I] [Fintype J] [CommGroup G]
    (r : I → G) (a : J → G) (e : I → ℤ) (f : J → ℤ)
    (heven : ∀ j, f j % 2 = 0)
    (hrel : (∏ i, r i ^ e i) * (∏ j, a j ^ f j) = 1) :
    ((∏ i, r i ^ (-(e i / 2))) * (∏ j, a j ^ (-(f j / 2)))) ^ 2 =
      ∏ i, r i ^ (e i % 2) := by
  let values : I ⊕ J → G := Sum.elim r a
  let exponents : I ⊕ J → ℤ := Sum.elim e f
  have h : (∏ k, values k ^ exponents k) = 1 := by
    simpa [values, exponents, Fintype.prod_sum_type] using hrel
  have hc := relation_public_square_root Finset.univ values exponents h
  simpa [values, exponents, Fintype.prod_sum_type, heven, mul_comm] using hc

/-- Only the original seeds require saved roots. The unmatched auxiliary
values occur solely in the public correction. -/
theorem catalogue_even_auxiliary_readout {I J G : Type*}
    [Fintype I] [Fintype J] [CommGroup G]
    (r x : I → G) (a : J → G) (e : I → ℤ) (f : J → ℤ)
    (hx : ∀ i, x i ^ 2 = r i) (heven : ∀ j, f j % 2 = 0)
    (hrel : (∏ i, r i ^ e i) * (∏ j, a j ^ f j) = 1) :
    (∏ i, if e i % 2 = 1 then x i else 1) ^ 2 =
      ((∏ i, r i ^ (-(e i / 2))) * (∏ j, a j ^ (-(f j / 2)))) ^ 2 := by
  exact (relation_private_selected_square Finset.univ r x e
    (fun i _ => hx i)).trans
    (catalogue_even_auxiliary_correction r a e f heven hrel).symm

/-- The literal corrected private product has square one. -/
theorem catalogue_corrected_root_one {I J G : Type*}
    [Fintype I] [Fintype J] [CommGroup G]
    (r x : I → G) (a : J → G) (e : I → ℤ) (f : J → ℤ)
    (hx : ∀ i, x i ^ 2 = r i) (heven : ∀ j, f j % 2 = 0)
    (hrel : (∏ i, r i ^ e i) * (∏ j, a j ^ f j) = 1) :
    ((∏ i, if e i % 2 = 1 then x i else 1) /
      ((∏ i, r i ^ (-(e i / 2))) * (∏ j, a j ^ (-(f j / 2))))) ^ 2 = 1 := by
  rw [div_pow, catalogue_even_auxiliary_readout r x a e f hx heven hrel,
    div_self']

#print axioms catalogue_even_auxiliary_correction
#print axioms catalogue_even_auxiliary_readout
#print axioms catalogue_corrected_root_one

end SemiprimeDiscussion
