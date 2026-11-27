import Mathlib.LinearAlgebra.Span.Basic

namespace SemiprimeDiscussion

/-! Exact active-coordinate transport and monitored-state readout.
    The linear map may be instantiated by zero extension of active columns.
    The temporal theorem uses one fixed continued trajectory; it does not
    compare capped runs with different costs or different pivot orders. -/

section ActiveColumns

variable {K A V : Type*} [Semiring K]
  [AddCommMonoid A] [Module K A] [AddCommMonoid V] [Module K V]

/-- Mapping the low intersection agrees with intersecting the image with
    the full low space, provided the local low space is its inverse image.
    This is an equality of row spaces, not coordinatewise truncation. -/
theorem active_columns_low_intersection
    (embed : A →ₗ[K] V) (rows lowActive : Submodule K A)
    (lowFull : Submodule K V)
    (compatible : lowActive = lowFull.comap embed) :
    (rows ⊓ lowActive).map embed = rows.map embed ⊓ lowFull := by
  rw [compatible]
  apply le_antisymm
  · rintro y ⟨x, hx, rfl⟩
    exact ⟨⟨x, hx.1, rfl⟩, hx.2⟩
  · rintro y ⟨⟨x, hx, hxy⟩, hy⟩
    refine ⟨x, ⟨hx, ?_⟩, hxy⟩
    change embed x ∈ lowFull
    rw [hxy]
    exact hy

/-- An injective active-column embedding preserves the exact equality
    test for linear combinations. No missing column can silently turn a
    nonzero active row into zero. -/
theorem active_columns_equality_iff
    (embed : A →ₗ[K] V) (injective : Function.Injective embed) (x y : A) :
    embed x = embed y ↔ x = y :=
  ⟨fun h => injective h, congrArg embed⟩

end ActiveColumns

/-- If time zero and every actual state change are monitored, each state
    in a finite prefix equals the state at an earlier monitored time.
    For the worklist, the observed state is the affine cover, not the
    entire cubic matrix. -/
theorem monitored_state_representative {State : Type*}
    (state : Nat → State) (monitor : Nat → Prop)
    (initial : monitor 0)
    (changed : ∀ t, state (t+1) ≠ state t → monitor (t+1)) :
    ∀ t, ∃ j ≤ t, monitor j ∧ state j = state t := by
  intro t
  induction t with
  | zero => exact ⟨0, le_rfl, initial, rfl⟩
  | succ t ih =>
    classical
    by_cases same : state (t+1) = state t
    · obtain ⟨j, hj, hm, hs⟩ := ih
      exact ⟨j, hj.trans (Nat.le_succ t), hm, hs.trans same.symm⟩
    · exact ⟨t+1, le_rfl, changed t same, rfl⟩

/-- A success depending only on the observed state of the final readout
    is available at some monitored time no later than that final time.
    This says nothing about whether extra readout cost changes a cap. -/
theorem early_readout_preserves_terminal_event {State : Type*}
    (state : Nat → State) (monitor : Nat → Prop)
    (initial : monitor 0)
    (changed : ∀ t, state (t+1) ≠ state t → monitor (t+1))
    (success : State → Prop) (T : Nat) (terminal : success (state T)) :
    ∃ j ≤ T, monitor j ∧ success (state j) := by
  obtain ⟨j, hj, hm, hs⟩ :=
    monitored_state_representative state monitor initial changed T
  exact ⟨j, hj, hm, hs.symm ▸ terminal⟩

#print axioms active_columns_low_intersection
#print axioms active_columns_equality_iff
#print axioms monitored_state_representative
#print axioms early_readout_preserves_terminal_event

end SemiprimeDiscussion
