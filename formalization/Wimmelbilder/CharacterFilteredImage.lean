import Wimmelbilder.SubgroupPowerImage

namespace SemiprimeDiscussion

open scoped BigOperators

/-! A verified character constraint gives an upper bound on the compiled
    monomial subgroup, and an explicit nontrivial character value proves
    strictness. The character may have been computed from the public input;
    no Jacobi algorithm, sampling law, or finite group count is formalized. -/

/-- Character constraints on all compiled generators put their subgroup in
    the character kernel. Signed exponent arrays are allowed. -/
theorem character_compiled_le_kernel
    {I J G C : Type*} [Fintype J] [CommGroup G] [CommGroup C]
    (a : I → G) (b : J → G) (A : J → I → ℤ) (ell : ℕ)
    (chi : G →* C)
    (hcolumns : ∀ i, chi (a i) * (∏ j, chi (b j) ^ A j i) = 1)
    (hpowers : ∀ j, chi (b j) ^ ell = 1) :
    Subgroup.closure
        (Set.range (fun i => a i * ∏ j, b j ^ A j i) ∪
         Set.range (fun j => b j ^ ell)) ≤ chi.ker := by
  apply (Subgroup.closure_le _).mpr
  rintro x (⟨i, rfl⟩ | ⟨j, rfl⟩)
  · change chi (a i * ∏ j, b j ^ A j i) = 1
    simpa only [map_mul, map_prod, map_zpow] using hcolumns i
  · change chi (b j ^ ell) = 1
    simpa only [map_pow] using hpowers j

/-- A witnessed nontrivial b-character certifies that the compiled subgroup
    is strictly smaller than the original represented subgroup. -/
theorem character_compiled_lt_generated
    {I J G C : Type*} [Fintype J] [CommGroup G] [CommGroup C]
    (a : I → G) (b : J → G) (A : J → I → ℤ) (ell : ℕ)
    (chi : G →* C)
    (hcolumns : ∀ i, chi (a i) * (∏ j, chi (b j) ^ A j i) = 1)
    (hpowers : ∀ j, chi (b j) ^ ell = 1)
    (hwitness : ∃ j, chi (b j) ≠ 1) :
    Subgroup.closure
        (Set.range (fun i => a i * ∏ j, b j ^ A j i) ∪
         Set.range (fun j => b j ^ ell)) <
      Subgroup.closure (Set.range a ∪ Set.range b) := by
  apply lt_of_le_not_ge (compiled_monomials_le_generated a b A ell)
  intro hreverse
  obtain ⟨j, hj⟩ := hwitness
  have hb : b j ∈ Subgroup.closure (Set.range a ∪ Set.range b) :=
    Subgroup.subset_closure (Or.inr ⟨j, rfl⟩)
  have hker := character_compiled_le_kernel a b A ell chi hcolumns hpowers
    (hreverse hb)
  exact hj hker

/-- The lower power bound and character-kernel upper bound hold simultaneously.
    The preceding strictness theorem applies when a nontrivial witness exists. -/
theorem character_compiled_power_sandwich
    {I J G C : Type*} [Fintype J] [CommGroup G] [CommGroup C]
    (a : I → G) (b : J → G) (A : J → I → ℤ) (ell : ℕ)
    (chi : G →* C)
    (hcolumns : ∀ i, chi (a i) * (∏ j, chi (b j) ^ A j i) = 1)
    (hpowers : ∀ j, chi (b j) ^ ell = 1) :
    (∀ x ∈ Subgroup.closure (Set.range a ∪ Set.range b),
      x ^ ell ∈ Subgroup.closure
        (Set.range (fun i => a i * ∏ j, b j ^ A j i) ∪
         Set.range (fun j => b j ^ ell))) ∧
    Subgroup.closure
        (Set.range (fun i => a i * ∏ j, b j ^ A j i) ∪
         Set.range (fun j => b j ^ ell)) ≤ chi.ker :=
  ⟨compiled_monomials_contain_generator_powers a b A ell,
    character_compiled_le_kernel a b A ell chi hcolumns hpowers⟩

#print axioms character_compiled_le_kernel
#print axioms character_compiled_lt_generated
#print axioms character_compiled_power_sandwich

end SemiprimeDiscussion
