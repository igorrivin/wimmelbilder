import Wimmelbilder.FixedWidthPrefix
import Wimmelbilder.SafeBatchEndpointCuts
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.ZMod.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Actual safe modular boxes partition at a source cut even though each
child uses its own reciprocal window. Odd-rank median cuts contract actual
integer interval masses. The imported ratio-two/no-wrap arithmetic is reused;
template compilation, class promises and probabilistic costs are separate. -/

def safeModularBox (N K ell r : ℕ) (z : ℕ × ℕ) : Prop :=
  ell ≤ z.1 ∧ z.1 ≤ r ∧ safeEndpointCeil N r ≤ z.2 ∧
    z.2 ≤ N / ell ∧ (z.1 * z.2) % K = N % K

instance safeModularBoxDecidable (N K ell r : ℕ) :
    DecidablePred (safeModularBox N K ell r) := fun z => by
  unfold safeModularBox
  infer_instance

/-- The lower reciprocal bound itself forces a positive cofactor. The
actual imported no-wrap theorem then identifies the modular box exactly. -/
theorem safe_modular_box_iff_factor (N K ell r : ℕ)
    (hN : 0 < N) (hNK : N < K) (hell : 0 < ell) (hratio : r < 2 * ell)
    (z : ℕ × ℕ) :
    safeModularBox N K ell r z ↔ ell ≤ z.1 ∧ z.1 ≤ r ∧ z.1 * z.2 = N := by
  constructor
  · rintro ⟨hl, hr, hlo, hhi, hmod⟩
    have hrpos : 0 < r := by omega
    have hprod := (safe_endpoint_ceil_le_iff N r z.2 hrpos).1 hlo
    have hy : 0 < z.2 := by
      by_contra hn
      have hz : z.2 = 0 := by omega
      rw [hz, Nat.zero_mul] at hprod
      omega
    exact ⟨hl, hr, ratio_two_box_mod_implies_factor N K ell r z.1 z.2
      hNK hell hl hr hratio hy hhi hmod⟩
  · rintro ⟨hl, hr, hfactor⟩
    have hb := factor_cofactor_quotient_bounds N ell r z.1 z.2 hell hl hr hfactor
    exact ⟨hl, hr, hb.1, hb.2, by rw [hfactor]⟩

/-- A parent solution whose source is in a child cannot be in either
omitted cofactor strip. The child's actual quotient endpoints are derived
from exact multiplication, not supplied as a containment assumption. -/
theorem safe_parent_solution_in_child_window (N K ell r a b : ℕ)
    (hN : 0 < N) (hNK : N < K) (hell : 0 < ell) (hratio : r < 2 * ell)
    (ha : 0 < a) (z : ℕ × ℕ) (hz : safeModularBox N K ell r z)
    (hax : a ≤ z.1) (hxb : z.1 ≤ b) :
    safeEndpointCeil N b ≤ z.2 ∧ z.2 ≤ N / a := by
  have hf := ((safe_modular_box_iff_factor N K ell r hN hNK hell hratio z).1 hz).2.2
  exact factor_cofactor_quotient_bounds N a b z.1 z.2 ha hax hxb hf

/-- Two children with their separately tightened reciprocal windows
partition the actual parent modular solutions. -/
theorem safe_modular_box_child_partition (N K ell r cut : ℕ)
    (hN : 0 < N) (hNK : N < K) (hell : 0 < ell) (hratio : r < 2 * ell)
    (hlc : ell < cut) (hcr : cut ≤ r) (z : ℕ × ℕ) :
    safeModularBox N K ell r z ↔
      safeModularBox N K ell (cut - 1) z ∨ safeModularBox N K cut r z := by
  rw [safe_modular_box_iff_factor N K ell r hN hNK hell hratio z,
    safe_modular_box_iff_factor N K ell (cut - 1) hN hNK hell (by omega) z,
    safe_modular_box_iff_factor N K cut r hN hNK (by omega) (by omega) z]
  constructor
  · rintro ⟨hl, hr, hf⟩
    by_cases hxc : z.1 < cut
    · exact Or.inl ⟨hl, by omega, hf⟩
    · exact Or.inr ⟨by omega, hr, hf⟩
  · rintro (⟨hl, hr, hf⟩ | ⟨hl, hr, hf⟩)
    · exact ⟨hl, by omega, hf⟩
    · exact ⟨by omega, hr, hf⟩

theorem safe_modular_box_children_disjoint (N K ell r cut : ℕ)
    (hcut : 0 < cut) (z : ℕ × ℕ) :
    ¬ (safeModularBox N K ell (cut - 1) z ∧ safeModularBox N K cut r z) := by
  rintro ⟨hl, hr⟩
  have hx := hl.2.1
  have hy := hr.1
  omega

/-- The actual finite counts partition on any common finite domain of
pairs, including the intended odd unit pairs. No enumeration is required
or claimed by this identity. -/
theorem safe_modular_box_child_card (pool : Finset (ℕ × ℕ)) (N K ell r cut : ℕ)
    (hN : 0 < N) (hNK : N < K) (hell : 0 < ell) (hratio : r < 2 * ell)
    (hlc : ell < cut) (hcr : cut ≤ r) :
    (pool.filter (safeModularBox N K ell r)).card =
      (pool.filter (safeModularBox N K ell (cut - 1))).card +
      (pool.filter (safeModularBox N K cut r)).card := by
  classical
  have heq : pool.filter (safeModularBox N K ell r) =
      pool.filter (safeModularBox N K ell (cut - 1)) ∪
      pool.filter (safeModularBox N K cut r) := by
    ext z
    simp only [Finset.mem_filter, Finset.mem_union,
      safe_modular_box_child_partition N K ell r cut hN hNK hell hratio hlc hcr z]
    tauto
  have hd : Disjoint (pool.filter (safeModularBox N K ell (cut - 1)))
      (pool.filter (safeModularBox N K cut r)) := by
    apply Finset.disjoint_left.mpr
    intro z hl hr
    exact safe_modular_box_children_disjoint N K ell r cut (by omega) z
      ⟨(Finset.mem_filter.mp hl).2, (Finset.mem_filter.mp hr).2⟩
  rw [heq, Finset.card_union_of_disjoint hd]

/-- The child count-one promise follows from the parent's actual parity. -/
theorem safe_modular_box_child_parity (pool : Finset (ℕ × ℕ)) (N K ell r cut : ℕ)
    (hN : 0 < N) (hNK : N < K) (hell : 0 < ell) (hratio : r < 2 * ell)
    (hlc : ell < cut) (hcr : cut ≤ r)
    (hparent : ((pool.filter (safeModularBox N K ell r)).card : ZMod 2) = 1) :
    ((pool.filter (safeModularBox N K ell (cut - 1))).card : ZMod 2) +
      ((pool.filter (safeModularBox N K cut r)).card : ZMod 2) = 1 := by
  rw [safe_modular_box_child_card pool N K ell r cut hN hNK hell hratio hlc hcr,
    Nat.cast_add] at hparent
  exact hparent

def oddIntervalMass (ell r : ℕ) : ℕ := (r + 1) / 2 - ell / 2

def oddIntervalMedianCut (ell r : ℕ) : ℕ :=
  2 * (ell / 2 + oddIntervalMass ell r / 2)

/-- These are the actual indices of the odd integers in the closed
physical interval, including even endpoints and empty odd intervals. -/
theorem odd_interval_index_iff (ell r u : ℕ) :
    ell ≤ 2 * u + 1 ∧ 2 * u + 1 ≤ r ↔
      ell / 2 ≤ u ∧ u < (r + 1) / 2 := by omega

theorem odd_interval_index_card (ell r : ℕ) :
    (Finset.Ico (ell / 2) ((r + 1) / 2)).card = oddIntervalMass ell r := by
  simp [oddIntervalMass]

/-- The physical cut is immediately after the floor(M/2)-th odd point.
Both children are nonempty in odd mass, and their exact masses are floor
and ceiling halves, not merely fractions of the physical interval width. -/
theorem odd_interval_median_split (ell r : ℕ) (hm : 2 ≤ oddIntervalMass ell r) :
    ell < oddIntervalMedianCut ell r ∧ oddIntervalMedianCut ell r ≤ r ∧
      oddIntervalMass ell (oddIntervalMedianCut ell r - 1) =
        oddIntervalMass ell r / 2 ∧
      oddIntervalMass (oddIntervalMedianCut ell r) r =
        (oddIntervalMass ell r + 1) / 2 ∧
      0 < oddIntervalMass ell (oddIntervalMedianCut ell r - 1) ∧
      0 < oddIntervalMass (oddIntervalMedianCut ell r) r := by
  unfold oddIntervalMedianCut oddIntervalMass at *
  omega

/-- The shifted mass is an integral potential with no lost final step. -/
theorem median_shifted_mass_contract (mass next : ℕ)
    (hnext : next ≤ (mass + 1) / 2) :
    2 * (next - 1) ≤ mass - 1 := by omega

/-- Every supplied sequence of actual median-child masses obeys the
exact exponential bound; no independence or success probability is used. -/
theorem median_mass_trace_bound (mass : ℕ → ℕ) (steps : ℕ)
    (hstep : ∀ t < steps, mass (t + 1) ≤ (mass t + 1) / 2) :
    2 ^ steps * (mass steps - 1) ≤ mass 0 - 1 := by
  induction steps with
  | zero => simp
  | succ steps ih =>
      have hp := ih (fun t ht => hstep t (by omega))
      have hs := median_shifted_mass_contract (mass steps) (mass (steps + 1))
        (hstep steps (by omega))
      have hm := Nat.mul_le_mul_left (2 ^ steps) hs
      rw [pow_succ, Nat.mul_assoc]
      exact hm.trans hp

/-- A positive median-child mass reaches one within the initial bit bound.
The recurrence may be extended by the constant singleton after termination. -/
theorem median_mass_terminal (mass : ℕ → ℕ) (bits : ℕ)
    (hinitial : mass 0 ≤ 2 ^ bits) (hpositive : 0 < mass bits)
    (hstep : ∀ t < bits, mass (t + 1) ≤ (mass t + 1) / 2) :
    mass bits = 1 := by
  have hbound := median_mass_trace_bound mass bits hstep
  have hpow : 0 < 2 ^ bits := Nat.two_pow_pos bits
  by_contra hne
  have hm : 1 ≤ mass bits - 1 := by omega
  have hlarge := Nat.mul_le_mul_left (2 ^ bits) hm
  simp only [Nat.mul_one] at hlarge
  omega

end SemiprimeDiscussion

#print axioms SemiprimeDiscussion.safe_modular_box_iff_factor
#print axioms SemiprimeDiscussion.safe_parent_solution_in_child_window
#print axioms SemiprimeDiscussion.safe_modular_box_child_partition
#print axioms SemiprimeDiscussion.safe_modular_box_children_disjoint
#print axioms SemiprimeDiscussion.safe_modular_box_child_card
#print axioms SemiprimeDiscussion.safe_modular_box_child_parity
#print axioms SemiprimeDiscussion.odd_interval_index_iff
#print axioms SemiprimeDiscussion.odd_interval_index_card
#print axioms SemiprimeDiscussion.odd_interval_median_split
#print axioms SemiprimeDiscussion.median_shifted_mass_contract
#print axioms SemiprimeDiscussion.median_mass_trace_bound
#print axioms SemiprimeDiscussion.median_mass_terminal
