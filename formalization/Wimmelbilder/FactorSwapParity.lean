import Wimmelbilder.AffineFiberParity

namespace SemiprimeDiscussion

/-! A symmetric off-diagonal finite relation has even cardinality, by
    swapping the ordered pair. The arithmetic specialization requires only
    a supplied product certificate and exclusion of diagonal squares; it
    does not require known factors, injectivity of an encoding, or an
    algorithm for counting the relation. -/

/-- Swapping the two entries pairs every member of a finite symmetric
    relation with a distinct member when the diagonal is excluded. -/
theorem symmetric_off_diagonal_pair_parity
    {D : Type*} [Fintype D] (P : D → D → Prop)
    [∀ d e, Decidable (P d e)]
    (hSymm : ∀ d e, P d e → P e d)
    (hDiagonal : ∀ d, ¬ P d d) :
    (Nat.card {pair : D × D // P pair.1 pair.2} : ZMod 2) = 0 := by
  let swap : {pair : D × D // P pair.1 pair.2} →
      {pair : D × D // P pair.1 pair.2} :=
    fun pair => ⟨(pair.val.2, pair.val.1),
      hSymm pair.val.1 pair.val.2 pair.property⟩
  apply finite_involution_card_mod_two swap
  · intro pair
    apply Subtype.ext
    rfl
  · intro pair hfixed
    have heq : pair.val.2 = pair.val.1 :=
      congrArg (fun z : {pair : D × D // P pair.1 pair.2} => z.val.1) hfixed
    exact hDiagonal pair.val.1 (by simpa only [heq] using pair.property)

/-- If every allowed pair multiplies to N, and no represented value
    squares to N, a symmetric ordered factor class has parity zero.
    The encoding val need not be injective. -/
theorem factor_swap_parity
    {D : Type*} [Fintype D] (val : D → ℕ) (N : ℕ)
    (P : D → D → Prop) [∀ d e, Decidable (P d e)]
    (hSymm : ∀ d e, P d e → P e d)
    (hProduct : ∀ d e, P d e → val d * val e = N)
    (hNoSquare : ∀ d, val d * val d ≠ N) :
    (Nat.card {pair : D × D // P pair.1 pair.2} : ZMod 2) = 0 := by
  apply symmetric_off_diagonal_pair_parity P hSymm
  intro d hd
  exact hNoSquare d (hProduct d d hd)

/-- Global nonsquareness is a sufficient public diagonal exclusion.
    Symmetric length/proper-factor restrictions can be included in P. -/
theorem factor_swap_parity_of_nonsquare
    {D : Type*} [Fintype D] (val : D → ℕ) (N : ℕ)
    (P : D → D → Prop) [∀ d e, Decidable (P d e)]
    (hSymm : ∀ d e, P d e → P e d)
    (hProduct : ∀ d e, P d e → val d * val e = N)
    (hNonsquare : ∀ m : ℕ, m * m ≠ N) :
    (Nat.card {pair : D × D // P pair.1 pair.2} : ZMod 2) = 0 :=
  factor_swap_parity val N P hSymm hProduct (fun d => hNonsquare (val d))

#print axioms symmetric_off_diagonal_pair_parity
#print axioms factor_swap_parity
#print axioms factor_swap_parity_of_nonsquare

end SemiprimeDiscussion
