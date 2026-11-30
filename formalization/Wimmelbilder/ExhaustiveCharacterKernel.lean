import Wimmelbilder.AdaptiveCharacterKernel

namespace SemiprimeDiscussion

set_option autoImplicit false

/-!
Finite correctness of an exhaustive list of actual linear characters.
The recursively computed intersections are the kernel of their coordinate
map restricted to the initial candidate space.  Exhaustive separation is
equivalent to returning the true subspace.  Bounded-prime coverage, analytic
estimates, character acquisition, number-field interpretation and bit costs
are ordinary obligations, not conclusions of these finite statements.
-/

variable {F V : Type*} [Field F] [AddCommGroup V] [Module F V]

def exhaustiveCharacterMap (χ : ℕ → V →ₗ[F] F) (m : ℕ) :
    V →ₗ[F] (Fin m → F) where
  toFun v i := χ i v
  map_add' v w := by
    funext i
    exact (χ i).map_add v w
  map_smul' c v := by
    funext i
    exact (χ i).map_smul c v

private theorem exhaustive_character_mem
    (W : Submodule F V) (χ : ℕ → V →ₗ[F] F) (m : ℕ) (v : V) :
    v ∈ adaptiveCharacterSpaces W χ m ↔
      v ∈ W ∧ ∀ j < m, χ j v = 0 := by
  induction m with
  | zero => simp [adaptiveCharacterSpaces]
  | succ m ih =>
    change (v ∈ adaptiveCharacterSpaces W χ m ∧ χ m v = 0) ↔ _
    rw [ih]
    constructor
    · rintro ⟨⟨hv, hz⟩, hm⟩
      refine ⟨hv, ?_⟩
      intro j hj
      by_cases hjm : j < m
      · exact hz j hjm
      · have heq : j = m := by omega
        simpa only [heq] using hm
    · rintro ⟨hv, hz⟩
      exact ⟨⟨hv, fun j hj => hz j (Nat.lt_succ_of_lt hj)⟩,
        hz m (Nat.lt_succ_self m)⟩

/-- The actual finite loop equals the simultaneous intersection and
the kernel of its explicit character-coordinate map. -/
theorem exhaustive_character_spaces_kernel
    (W : Submodule F V) (χ : ℕ → V →ₗ[F] F) (m : ℕ) :
    adaptiveCharacterSpaces W χ m = W ⊓ ⨅ i : Fin m, (χ i).ker ∧
      adaptiveCharacterSpaces W χ m = W ⊓ (exhaustiveCharacterMap χ m).ker := by
  constructor
  · ext v
    rw [exhaustive_character_mem]
    simp only [Submodule.mem_inf, Submodule.mem_iInf, LinearMap.mem_ker]
    constructor
    · rintro ⟨hv, hz⟩
      exact ⟨hv, fun i => hz i i.isLt⟩
    · rintro ⟨hv, hz⟩
      exact ⟨hv, fun j hj => hz ⟨j, hj⟩⟩
  · ext v
    change (v ∈ adaptiveCharacterSpaces W χ m) ↔
      v ∈ W ∧ (fun i : Fin m => χ i v) = 0
    rw [exhaustive_character_mem]
    constructor
    · rintro ⟨hv, hz⟩
      refine ⟨hv, ?_⟩
      funext i
      exact hz i i.isLt
    · rintro ⟨hv, hz⟩
      exact ⟨hv, fun j hj => congrFun hz ⟨j, hj⟩⟩

/-- Exhaustive separation of every false candidate is exactly the
condition for the finite loop to return the true subspace.  This also
derives an outside witness from equality, rather than presuming one. -/
theorem exhaustive_character_complete_iff
    (T W : Submodule F V) (χ : ℕ → V →ₗ[F] F) (m : ℕ)
    (hTW : T ≤ W) (hvanish : ∀ j < m, T ≤ (χ j).ker) :
    adaptiveCharacterSpaces W χ m = T ↔
      ∀ v ∈ W, v ∉ T → ∃ j < m, χ j v ≠ 0 := by
  classical
  constructor
  · intro heq v hv hnot
    by_contra hn
    have hz : ∀ j < m, χ j v = 0 := by
      intro j hj
      by_contra hne
      exact hn ⟨j, hj, hne⟩
    have hmem := (exhaustive_character_mem W χ m v).mpr ⟨hv, hz⟩
    rw [heq] at hmem
    exact hnot hmem
  · intro hseparate
    apply le_antisymm _ (adaptive_character_spaces_preserve T W χ hTW m hvanish)
    intro v hv
    obtain ⟨hvW, hz⟩ := (exhaustive_character_mem W χ m v).mp hv
    by_contra hnot
    obtain ⟨j, hj, hne⟩ := hseparate v hvW hnot
    exact hne (hz j hj)

#print axioms exhaustive_character_spaces_kernel
#print axioms exhaustive_character_complete_iff

end SemiprimeDiscussion
