import Wimmelbilder.QuadraticSquareClassDeficit

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite correctness and termination bookkeeping for adaptive character
refinement. Each cut is the actual intersection with the kernel of a
linear character and has an actual separating witness. The application
identifies the true subspace with square parities and supplies residue
characters by ordinary arithmetic and analytic arguments. Neither prime
supply nor a bit-cost assertion is a premise or conclusion here. -/

variable {F V : Type*} [Field F] [AddCommGroup V] [Module F V]

def adaptiveCharacterCut (W : Submodule F V) (χ : V →ₗ[F] F) :
    Submodule F V :=
  W ⊓ χ.ker

def adaptiveCharacterSpaces (W : Submodule F V) (χ : ℕ → V →ₗ[F] F) :
    ℕ → Submodule F V
  | 0 => W
  | j + 1 => adaptiveCharacterCut (adaptiveCharacterSpaces W χ j) (χ j)

/-- Every cut retains a true subspace on which its character vanishes. -/
theorem adaptive_character_cut_preserves (T W : Submodule F V)
    (χ : V →ₗ[F] F) (hTW : T ≤ W) (hχ : T ≤ χ.ker) :
    T ≤ adaptiveCharacterCut W χ :=
  le_inf hTW hχ

/-- An explicit candidate with nonzero character forces an actual strict cut. -/
theorem adaptive_character_cut_strict (W : Submodule F V)
    (χ : V →ₗ[F] F) (v : V) (hv : v ∈ W) (hχv : χ v ≠ 0) :
    adaptiveCharacterCut W χ < W := by
  apply lt_of_le_of_ne inf_le_left
  intro heq
  have hmem : v ∈ adaptiveCharacterCut W χ := by
    change v ∈ W ⊓ χ.ker
    rw [heq]
    exact hv
  exact hχv (LinearMap.mem_ker.mp hmem.2)

/-- A strict separating cut consumes at least one candidate dimension. -/
theorem adaptive_character_cut_dimension [FiniteDimensional F V]
    (W : Submodule F V) (χ : V →ₗ[F] F)
    (v : V) (hv : v ∈ W) (hχv : χ v ≠ 0) :
    Module.finrank F (adaptiveCharacterCut W χ) + 1 ≤
      Module.finrank F W := by
  exact Nat.succ_le_of_lt (Submodule.finrank_lt_finrank_of_lt
    (adaptive_character_cut_strict W χ v hv hχv))

/-- The actual recursively formed spaces contain the true kernel at every
finite stage whose characters vanish on it. -/
theorem adaptive_character_spaces_preserve (T W : Submodule F V)
    (χ : ℕ → V →ₗ[F] F) (hTW : T ≤ W) (m : ℕ) :
    (∀ j < m, T ≤ (χ j).ker) →
      T ≤ adaptiveCharacterSpaces W χ m := by
  induction m with
  | zero => intro _; exact hTW
  | succ m ih =>
    intro hχ
    exact adaptive_character_cut_preserves T _ _
      (ih (fun j hj => hχ j (by omega))) (hχ m (by omega))

/-- Dimension charges telescope for every finite sequence of actual
separating cuts; row independence is a conclusion, not an assumption. -/
theorem adaptive_character_spaces_budget [FiniteDimensional F V]
    (W : Submodule F V) (χ : ℕ → V →ₗ[F] F) (m : ℕ) :
    (∀ j < m, ∃ v ∈ adaptiveCharacterSpaces W χ j, χ j v ≠ 0) →
      Module.finrank F (adaptiveCharacterSpaces W χ m) + m ≤
        Module.finrank F W := by
  induction m with
  | zero =>
    intro _
    simp only [adaptiveCharacterSpaces, Nat.add_zero]
    exact le_rfl
  | succ m ih =>
    intro hcut
    have hprevious := ih (fun j hj => hcut j (by omega))
    obtain ⟨v, hv, hχv⟩ := hcut m (by omega)
    have hdrop := adaptive_character_cut_dimension
      (adaptiveCharacterSpaces W χ m) (χ m) v hv hχv
    change Module.finrank F
      (adaptiveCharacterCut (adaptiveCharacterSpaces W χ m) (χ m)) +
        (m + 1) ≤ Module.finrank F W
    omega

/-- A generating list whose every member passes the exact membership test
certifies the entire candidate space; no subset search is required. -/
theorem adaptive_character_stop_exact
    (T W : Submodule F V) (B : Set V)
    (hspan : Submodule.span F B = W) (hB : B ⊆ T) (hTW : T ≤ W) :
    W = T := by
  apply le_antisymm _ hTW
  rw [← hspan]
  exact Submodule.span_le.mpr hB

/-- In the original k-dimensional label space, at most k separating cuts
are possible, regardless of adaptive row selection. -/
theorem adaptive_character_original_label_budget {k : ℕ}
    (W : Submodule F (Fin k → F))
    (χ : ℕ → (Fin k → F) →ₗ[F] F) (m : ℕ)
    (hcut : ∀ j < m, ∃ v ∈ adaptiveCharacterSpaces W χ j, χ j v ≠ 0) :
    m ≤ k := by
  have hbudget := adaptive_character_spaces_budget W χ m hcut
  have hdim := W.finrank_le
  simp only [Module.finrank_pi, Fintype.card_fin] at hdim
  omega

#print axioms adaptive_character_cut_preserves
#print axioms adaptive_character_cut_strict
#print axioms adaptive_character_cut_dimension
#print axioms adaptive_character_spaces_preserve
#print axioms adaptive_character_spaces_budget
#print axioms adaptive_character_stop_exact
#print axioms adaptive_character_original_label_budget

end SemiprimeDiscussion
