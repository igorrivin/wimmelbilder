import Wimmelbilder.OneHotPrefixReadout

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual valued-row transport under a child-to-parent source label map.
The finite coefficient combinations certify old rows and their original
values in the new family. Candidate inclusion is derived, not assumed. -/

/-- Pulling back an old query and evaluating an actual child one-hot
vector returns the query on its parent. -/
theorem onehot_refinement_query_value
    {Old New : Type*} [Fintype New] [DecidableEq New]
    (parent : New → Old) (query : Old → ZMod 2) (child : New) :
    oneHotPairing (fun j => query (parent j)) (oneHotVector child) =
      query (parent child) :=
  onehot_pairing_unit (fun j => query (parent j)) child

/-- The exact candidate set for the pulled-back old family is the
preimage of the old candidates, before any extra new rows are imposed. -/
theorem onehot_refinement_pullback_candidates
    {Old New R : Type*} [Fintype Old] [Fintype New]
    (parent : New → Old) (rows : R → Old → ZMod 2) (values : R → ZMod 2)
    (child : New) :
    child ∈ oneHotCandidates (fun r j => rows r (parent j)) values ↔
      parent child ∈ oneHotCandidates rows values := by
  classical
  simp [oneHotCandidates]

/-- Actual linear combinations of the new rows, with their RHS combined
by exactly the same coefficients, transport every old candidate test. -/
theorem onehot_refinement_valued_transport
    {Old New R S : Type*} [Fintype Old] [Fintype New] [Fintype S]
    (parent : New → Old)
    (oldRows : R → Old → ZMod 2) (oldValues : R → ZMod 2)
    (newRows : S → New → ZMod 2) (newValues : S → ZMod 2)
    (coeff : R → S → ZMod 2)
    (hrows : ∀ r j, oldRows r (parent j) = ∑ s, coeff r s * newRows s j)
    (hvalues : ∀ r, oldValues r = ∑ s, coeff r s * newValues s)
    (child : New) (hc : child ∈ oneHotCandidates newRows newValues) :
    parent child ∈ oneHotCandidates oldRows oldValues := by
  classical
  have hnew : ∀ s, newRows s child = newValues s := by
    simpa [oneHotCandidates] using hc
  have hold : ∀ r, oldRows r (parent child) = oldValues r := by
    intro r
    rw [hrows r child, hvalues r]
    apply Finset.sum_congr rfl
    intro s _
    rw [hnew s]
  simpa [oneHotCandidates] using hold

/-- Candidate integers are an actual finite support selected by the
source labels, not the number of surviving cell labels. -/
noncomputable def oneHotCandidatePointSupport
    {X I R : Type*} [Fintype X] [Fintype I]
    (label : X → I) (rows : R → I → ZMod 2) (values : R → ZMod 2) : Finset X := by
  classical
  exact Finset.univ.filter (fun x => label x ∈ oneHotCandidates rows values)

/-- Compatible physical labels plus acquired valued row transport give
set containment of the actual candidate points. -/
theorem onehot_refinement_candidate_support_subset
    {X Old New R S : Type*} [Fintype X] [Fintype Old] [Fintype New] [Fintype S]
    (parent : New → Old) (oldLabel : X → Old) (newLabel : X → New)
    (hlabel : ∀ x, parent (newLabel x) = oldLabel x)
    (oldRows : R → Old → ZMod 2) (oldValues : R → ZMod 2)
    (newRows : S → New → ZMod 2) (newValues : S → ZMod 2)
    (coeff : R → S → ZMod 2)
    (hrows : ∀ r j, oldRows r (parent j) = ∑ s, coeff r s * newRows s j)
    (hvalues : ∀ r, oldValues r = ∑ s, coeff r s * newValues s) :
    oneHotCandidatePointSupport newLabel newRows newValues ⊆
      oneHotCandidatePointSupport oldLabel oldRows oldValues := by
  classical
  intro x hx
  have hc : newLabel x ∈ oneHotCandidates newRows newValues :=
    (Finset.mem_filter.mp hx).2
  have hp := onehot_refinement_valued_transport parent oldRows oldValues
    newRows newValues coeff hrows hvalues (newLabel x) hc
  rw [hlabel x] at hp
  exact Finset.mem_filter.mpr ⟨Finset.mem_univ x, hp⟩

/-- Integer candidate mass cannot grow under the same certified row
transport. Splitting labels alone does not imply strict inequality. -/
theorem onehot_refinement_candidate_mass_le
    {X Old New R S : Type*} [Fintype X] [Fintype Old] [Fintype New] [Fintype S]
    (parent : New → Old) (oldLabel : X → Old) (newLabel : X → New)
    (hlabel : ∀ x, parent (newLabel x) = oldLabel x)
    (oldRows : R → Old → ZMod 2) (oldValues : R → ZMod 2)
    (newRows : S → New → ZMod 2) (newValues : S → ZMod 2)
    (coeff : R → S → ZMod 2)
    (hrows : ∀ r j, oldRows r (parent j) = ∑ s, coeff r s * newRows s j)
    (hvalues : ∀ r, oldValues r = ∑ s, coeff r s * newValues s) :
    (oneHotCandidatePointSupport newLabel newRows newValues).card ≤
      (oneHotCandidatePointSupport oldLabel oldRows oldValues).card :=
  Finset.card_le_card (onehot_refinement_candidate_support_subset parent oldLabel newLabel
    hlabel oldRows oldValues newRows newValues coeff hrows hvalues)

#print axioms onehot_refinement_query_value
#print axioms onehot_refinement_pullback_candidates
#print axioms onehot_refinement_valued_transport
#print axioms onehot_refinement_candidate_support_subset
#print axioms onehot_refinement_candidate_mass_le

end SemiprimeDiscussion
