import Wimmelbilder.MonomialCertificate
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! The actual signed integer relation gives a public square root by modular
exponentiation. No S-unit rank, relation-acquisition, or probability theorem
is assumed to be checked by this finite algebraic core. -/

/-- Shared atoms expand through the actual signed row matrix by integer
matrix-vector multiplication, without expanding their powers in coordinates. -/
theorem shared_atom_row_expansion {A I G : Type*}
    [Fintype A] [Fintype I] [CommGroup G]
    (g : A → G) (C : A → I → ℤ) (e : I → ℤ) :
    (∏ i, (∏ a, g a ^ C a i) ^ e i) =
      ∏ a, g a ^ (∑ i, C a i * e i) := by
  calc
    _ = ∏ i, ∏ a, (g a ^ C a i) ^ e i := by
      apply Finset.prod_congr rfl
      intro i _
      exact (Finset.prod_zpow _ _ _).symm
    _ = ∏ a, ∏ i, g a ^ (C a i * e i) := by
      simp only [← zpow_mul]
      exact Finset.prod_comm
    _ = _ := by
      apply Finset.prod_congr rfl
      intro a _
      exact (monomial_zpow_sum Finset.univ (g a) (fun i => C a i * e i)).symm

/-- A row relation is exactly an atom relation at the combined integer vector. -/
theorem shared_atom_row_relation_iff {A I G : Type*}
    [Fintype A] [Fintype I] [CommGroup G]
    (g : A → G) (C : A → I → ℤ) (e : I → ℤ) :
    (∏ i, (∏ a, g a ^ C a i) ^ e i) = 1 ↔
      (∏ a, g a ^ (∑ i, C a i * e i)) = 1 := by
  rw [shared_atom_row_expansion]

/-- An actual integral preimage of atom-relation columns is a row relation.
The kernel acquisition is outside this explicit certificate identity. -/
theorem shared_atom_kernel_certificate {A I J G : Type*}
    [Fintype A] [Fintype I] [Fintype J] [CommGroup G]
    (g : A → G) (C : A → I → ℤ) (R : A → J → ℤ)
    (e : I → ℤ) (z : J → ℤ)
    (hR : ∀ j, (∏ a, g a ^ R a j) = 1)
    (hC : ∀ a, (∑ i, C a i * e i) = ∑ j, R a j * z j) :
    (∏ i, (∏ a, g a ^ C a i) ^ e i) = 1 := by
  rw [shared_atom_row_expansion]
  simp only [hC]
  exact monomial_column_combination g R z hR

/-- Euclidean remainder supplies a binary selector even for negative exponents. -/
theorem relation_exponent_parity (e : ℤ) :
    (e % 2 = 0 ∨ e % 2 = 1) ∧ e = e % 2 + 2 * (e / 2) := by
  omega

/-- The actual signed exponent splits into its selected bit and even part. -/
theorem relation_power_parity {G : Type*} [CommGroup G] (r : G) (e : ℤ) :
    r ^ e = r ^ (e % 2) * (r ^ (e / 2)) ^ 2 := by
  calc
    r ^ e = r ^ (e % 2 + 2 * (e / 2)) := by
      rw [← (relation_exponent_parity e).2]
    _ = r ^ (e % 2) * (r ^ (e / 2)) ^ 2 := by
      rw [zpow_add, mul_comm (2 : ℤ), zpow_mul]
      simp only [zpow_ofNat]

/-- Multiplication retains the actual supplied integer relation, not just its parity. -/
theorem relation_product_parity {I G : Type*} [CommGroup G]
    (s : Finset I) (r : I → G) (e : I → ℤ) :
    (∏ i ∈ s, r i ^ e i) =
      (∏ i ∈ s, r i ^ (e i % 2)) * (∏ i ∈ s, r i ^ (e i / 2)) ^ 2 := by
  calc
    _ = ∏ i ∈ s, r i ^ (e i % 2) * (r i ^ (e i / 2)) ^ 2 := by
      apply Finset.prod_congr rfl
      intro i _
      exact relation_power_parity (r i) (e i)
    _ = _ := by rw [Finset.prod_mul_distrib, Finset.prod_pow]

/-- From an exact relation, the negative half exponents give a public square root. -/
theorem relation_public_square_root {I G : Type*} [CommGroup G]
    (s : Finset I) (r : I → G) (e : I → ℤ)
    (he : (∏ i ∈ s, r i ^ e i) = 1) :
    (∏ i ∈ s, r i ^ (-(e i / 2))) ^ 2 = ∏ i ∈ s, r i ^ (e i % 2) := by
  have h := relation_product_parity s r e
  rw [he] at h
  have hmul :
      (∏ i ∈ s, r i ^ (e i % 2)) * (∏ i ∈ s, r i ^ (e i / 2)) ^ 2 = 1 :=
    h.symm
  have hp := eq_inv_of_mul_eq_one_left hmul
  simpa only [zpow_neg, Finset.prod_inv_distrib, inv_pow] using hp.symm

/-- The private product uses exactly the indices with odd exponent. -/
theorem relation_private_selected_square {I G : Type*} [CommGroup G]
    (s : Finset I) (r h : I → G) (e : I → ℤ)
    (hh : ∀ i ∈ s, h i ^ 2 = r i) :
    (∏ i ∈ s, if e i % 2 = 1 then h i else 1) ^ 2 =
      ∏ i ∈ s, r i ^ (e i % 2) := by
  rw [← Finset.prod_pow]
  apply Finset.prod_congr rfl
  intro i hi
  rcases (relation_exponent_parity (e i)).1 with he | he
  · simp [he]
  · simp [he, hh i hi]

/-- One actual odd entry makes the selected set nonempty. -/
theorem relation_odd_selection_nonempty {I : Type*}
    (s : Finset I) (e : I → ℤ) (ho : ∃ i ∈ s, e i % 2 = 1) :
    (s.filter fun i => e i % 2 = 1).Nonempty := by
  simpa only [Finset.filter_nonempty_iff] using ho

/-- Concrete unit residues modulo the supplied integer have equal squares.
No order, factorization, or external square root is supplied. -/
theorem zmod_relation_square_readout {I : Type*}
    (N : ℕ) (s : Finset I) (r h : I → (ZMod N)ˣ) (e : I → ℤ)
    (he : (∏ i ∈ s, r i ^ e i) = 1)
    (hh : ∀ i ∈ s, h i ^ 2 = r i) :
    (((∏ i ∈ s, if e i % 2 = 1 then h i else 1) : (ZMod N)ˣ) : ZMod N) ^ 2 =
      (((∏ i ∈ s, r i ^ (-(e i / 2))) : (ZMod N)ˣ) : ZMod N) ^ 2 := by
  have hp := relation_private_selected_square s r h e hh
  have hu := relation_public_square_root s r e he
  have hs : (∏ i ∈ s, if e i % 2 = 1 then h i else 1) ^ 2 =
      (∏ i ∈ s, r i ^ (-(e i / 2))) ^ 2 := hp.trans hu.symm
  exact congrArg (fun u : (ZMod N)ˣ => (u : ZMod N)) hs

/-- The resulting difference-times-sum vanishes in the actual residue ring. -/
theorem zmod_relation_difference_product {I : Type*}
    (N : ℕ) (s : Finset I) (r h : I → (ZMod N)ˣ) (e : I → ℤ)
    (he : (∏ i ∈ s, r i ^ e i) = 1)
    (hh : ∀ i ∈ s, h i ^ 2 = r i) :
    let X : ZMod N := (((∏ i ∈ s, if e i % 2 = 1 then h i else 1) : (ZMod N)ˣ) : ZMod N)
    let Y : ZMod N := (((∏ i ∈ s, r i ^ (-(e i / 2))) : (ZMod N)ˣ) : ZMod N)
    (X - Y) * (X + Y) = 0 := by
  dsimp only
  have hs := zmod_relation_square_readout N s r h e he hh
  calc
    _ = (((∏ i ∈ s, if e i % 2 = 1 then h i else 1) : (ZMod N)ˣ) : ZMod N) ^ 2 -
        (((∏ i ∈ s, r i ^ (-(e i / 2))) : (ZMod N)ˣ) : ZMod N) ^ 2 := by ring
    _ = 0 := sub_eq_zero.mpr hs

#print axioms shared_atom_row_expansion
#print axioms shared_atom_row_relation_iff
#print axioms shared_atom_kernel_certificate
#print axioms relation_exponent_parity
#print axioms relation_power_parity
#print axioms relation_product_parity
#print axioms relation_public_square_root
#print axioms relation_private_selected_square
#print axioms relation_odd_selection_nonempty
#print axioms zmod_relation_square_readout
#print axioms zmod_relation_difference_product

end SemiprimeDiscussion
