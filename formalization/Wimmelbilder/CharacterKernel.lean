import Wimmelbilder.CharacterFilteredImage

namespace SemiprimeDiscussion

/-! Exact kernel generation for a two-valued character on a commuting
    generating family. The Boolean bits and pivot membership are hypotheses;
    character evaluation, finite generation costs, and sampling are outside
    this algebraic statement. -/

/-- Correct a generator whose character equals the pivot character. -/
def characterCorrected {I G : Type*} [Group G]
    (g : I → G) (t : G) (eps : I → Bool) (i : I) : G :=
  if eps i then g i * t⁻¹ else g i

/-- If a subgroup contains t squared, correcting each generating element by
    either one or t inverse puts the generated subgroup in two cosets. -/
theorem corrected_closure_two_cosets
    {I G : Type*} [CommGroup G]
    (g : I → G) (t : G) (eps : I → Bool) (H : Subgroup G)
    (hcorrected : ∀ i, characterCorrected g t eps i ∈ H)
    (hsquare : t ^ 2 ∈ H) :
    ∀ x ∈ Subgroup.closure (Set.range g), x ∈ H ∨ x * t⁻¹ ∈ H := by
  intro x hx
  induction hx using Subgroup.closure_induction with
  | mem x hx =>
      obtain ⟨i, rfl⟩ := hx
      have hi := hcorrected i
      cases he : eps i with
      | false => exact Or.inl (by simpa [characterCorrected, he] using hi)
      | true => exact Or.inr (by simpa [characterCorrected, he] using hi)
  | one => exact Or.inl H.one_mem
  | mul x y hx hy ihx ihy =>
      rcases ihx with hx' | hx' <;> rcases ihy with hy' | hy'
      · exact Or.inl (H.mul_mem hx' hy')
      · exact Or.inr (by simpa only [mul_assoc] using H.mul_mem hx' hy')
      · exact Or.inr (by
          have h := H.mul_mem hx' hy'
          convert h using 1
          ac_rfl)
      · exact Or.inl (by
          have h := H.mul_mem (H.mul_mem hx' hy') hsquare
          simpa [pow_two, mul_assoc, mul_left_comm, mul_comm] using h)
  | inv x hx ih =>
      rcases ih with hx' | hx'
      · exact Or.inl (H.inv_mem hx')
      · apply Or.inr
        have h := H.mul_mem (H.inv_mem hx') (H.inv_mem hsquare)
        have hid : (x * t⁻¹)⁻¹ * (t ^ 2)⁻¹ = x⁻¹ * t⁻¹ := by
          rw [mul_inv_rev, inv_inv, ← inv_pow, pow_two]
          calc
            t * x⁻¹ * (t⁻¹ * t⁻¹) = x⁻¹ * (t * t⁻¹) * t⁻¹ := by ac_rfl
            _ = x⁻¹ * t⁻¹ := by simp
        simpa only [hid] using h

/-- The corrected generators and pivot square generate exactly the kernel
    of the character restricted to the original generated subgroup.
    The target character value of the pivot is a nonidentity involution. -/
theorem character_kernel_generated
    {I G C : Type*} [CommGroup G] [CommGroup C]
    (g : I → G) (t : G) (eps : I → Bool) (chi : G →* C)
    (hcharacters : ∀ i, chi (g i) = if eps i then chi t else 1)
    (hpivot : t ∈ Subgroup.closure (Set.range g))
    (hnontrivial : chi t ≠ 1)
    (hinvolution : (chi t) ^ 2 = 1) :
    Subgroup.closure (Set.range (characterCorrected g t eps) ∪ {t ^ 2}) =
      Subgroup.closure (Set.range g) ⊓ chi.ker := by
  let H := Subgroup.closure (Set.range (characterCorrected g t eps) ∪ {t ^ 2})
  let K := Subgroup.closure (Set.range g)
  have hcorrected : ∀ i, characterCorrected g t eps i ∈ H := fun i =>
    Subgroup.subset_closure (Or.inl ⟨i, rfl⟩)
  have hsquare : t ^ 2 ∈ H :=
    Subgroup.subset_closure (Or.inr (Set.mem_singleton _))
  have hHK : H ≤ K := by
    apply (Subgroup.closure_le _).mpr
    rintro x (⟨i, rfl⟩ | hx)
    · have hi : g i ∈ K := Subgroup.subset_closure ⟨i, rfl⟩
      cases he : eps i with
      | false => simpa [characterCorrected, he] using hi
      | true => simpa [characterCorrected, he] using K.mul_mem hi (K.inv_mem hpivot)
    · have hx' : x = t ^ 2 := Set.mem_singleton_iff.mp hx
      exact hx' ▸ K.pow_mem hpivot 2
  have hHker : H ≤ chi.ker := by
    apply (Subgroup.closure_le _).mpr
    rintro x (⟨i, rfl⟩ | hx)
    · change chi (characterCorrected g t eps i) = 1
      have hi := hcharacters i
      cases he : eps i with
      | false => simpa [characterCorrected, he] using hi
      | true =>
          have hi' : chi (g i) = chi t := by simpa [he] using hi
          simp [characterCorrected, he, hi']
    · have hx' : x = t ^ 2 := Set.mem_singleton_iff.mp hx
      change chi x = 1
      simpa only [hx', map_pow] using hinvolution
  apply le_antisymm
  · exact le_inf hHK hHker
  · intro x hx
    rcases corrected_closure_two_cosets g t eps H hcorrected hsquare x hx.1 with h | h
    · exact h
    · have hxker : chi x = 1 := hx.2
      have hbad : chi (x * t⁻¹) = 1 := hHker h
      have hinv : (chi t)⁻¹ = 1 := by simpa [hxker] using hbad
      exact False.elim (hnontrivial (inv_eq_one.mp hinv))

/-- Positive correction needs no inverse during generator construction. -/
def characterCorrectedPositive {I G : Type*} [Group G]
    (g : I → G) (t : G) (eps : I → Bool) (i : I) : G :=
  if eps i then g i * t else g i

/-- With the pivot square included, positive and inverse corrections generate
    the same subgroup. This identity needs no character hypothesis. -/
theorem positive_corrected_closure_eq
    {I G : Type*} [CommGroup G]
    (g : I → G) (t : G) (eps : I → Bool) :
    Subgroup.closure (Set.range (characterCorrectedPositive g t eps) ∪ {t ^ 2}) =
      Subgroup.closure (Set.range (characterCorrected g t eps) ∪ {t ^ 2}) := by
  let Hplus := Subgroup.closure
    (Set.range (characterCorrectedPositive g t eps) ∪ {t ^ 2})
  let Hminus := Subgroup.closure
    (Set.range (characterCorrected g t eps) ∪ {t ^ 2})
  have hplusSquare : t ^ 2 ∈ Hplus :=
    Subgroup.subset_closure (Or.inr (Set.mem_singleton _))
  have hminusSquare : t ^ 2 ∈ Hminus :=
    Subgroup.subset_closure (Or.inr (Set.mem_singleton _))
  apply le_antisymm
  · apply (Subgroup.closure_le _).mpr
    rintro x (⟨i, rfl⟩ | hx)
    · change characterCorrectedPositive g t eps i ∈ Hminus
      have hi : characterCorrected g t eps i ∈ Hminus :=
        Subgroup.subset_closure (Or.inl ⟨i, rfl⟩)
      cases he : eps i with
      | false => simpa [characterCorrectedPositive, characterCorrected, he] using hi
      | true =>
          have hi' : g i * t⁻¹ ∈ Hminus := by
            simpa [characterCorrected, he] using hi
          simpa [characterCorrectedPositive, he, pow_two, mul_assoc] using
            Hminus.mul_mem hi' hminusSquare
    · change x ∈ Hminus
      rw [Set.mem_singleton_iff.mp hx]
      exact hminusSquare
  · apply (Subgroup.closure_le _).mpr
    rintro x (⟨i, rfl⟩ | hx)
    · change characterCorrected g t eps i ∈ Hplus
      have hi : characterCorrectedPositive g t eps i ∈ Hplus :=
        Subgroup.subset_closure (Or.inl ⟨i, rfl⟩)
      cases he : eps i with
      | false => simpa [characterCorrectedPositive, characterCorrected, he] using hi
      | true =>
          have hi' : g i * t ∈ Hplus := by
            simpa [characterCorrectedPositive, he] using hi
          simpa [characterCorrected, he, ← inv_pow, pow_two, mul_assoc] using
            Hplus.mul_mem hi' (Hplus.inv_mem hplusSquare)
    · change x ∈ Hplus
      rw [Set.mem_singleton_iff.mp hx]
      exact hplusSquare

/-- Exact character-kernel generation using only positive pivot corrections
    and one pivot square. A pivot that is itself a listed generator contributes
    its square as its corrected value, so that output can be reused. -/
theorem character_kernel_generated_positive
    {I G C : Type*} [CommGroup G] [CommGroup C]
    (g : I → G) (t : G) (eps : I → Bool) (chi : G →* C)
    (hcharacters : ∀ i, chi (g i) = if eps i then chi t else 1)
    (hpivot : t ∈ Subgroup.closure (Set.range g))
    (hnontrivial : chi t ≠ 1)
    (hinvolution : (chi t) ^ 2 = 1) :
    Subgroup.closure (Set.range (characterCorrectedPositive g t eps) ∪ {t ^ 2}) =
      Subgroup.closure (Set.range g) ⊓ chi.ker := by
  rw [positive_corrected_closure_eq]
  exact character_kernel_generated g t eps chi hcharacters hpivot hnontrivial hinvolution

#print axioms corrected_closure_two_cosets
#print axioms character_kernel_generated
#print axioms positive_corrected_closure_eq
#print axioms character_kernel_generated_positive

end SemiprimeDiscussion
