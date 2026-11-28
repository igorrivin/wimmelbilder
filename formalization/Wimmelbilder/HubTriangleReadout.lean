import Wimmelbilder.GraphCutPromiseReadout
import Wimmelbilder.OneHotPrefixReadout
import Wimmelbilder.MovementSupportedAlignment

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual finite hub overlap and closed triangle chains. The arithmetic
existence of suitable unknown edges and target memberships is separate. -/

/-- A majority atom overlaps its image under an actual permutation.
Incidence-consistent component labels then fix that atom. -/
theorem majority_atom_component_fixed
    {X V C : Type*} [Fintype X] [DecidableEq X]
    (H : Finset X) (perm : X ≃ X) (atom : X → V) (hub : V)
    (left right : V → C)
    (hmajority : Fintype.card X < H.card + H.card)
    (hatom : ∀ x ∈ H, atom x = hub)
    (hincidence : ∀ x, left (atom x) = right (atom (perm x))) :
    left hub = right hub := by
  have himage : (H.image perm).card = H.card :=
    Finset.card_image_of_injective H perm.injective
  have hoverlap : (H ∩ H.image perm).Nonempty := by
    apply Finset.inter_nonempty_of_card_lt_card_add_card
      (Finset.subset_univ H) (Finset.subset_univ (H.image perm))
    simpa only [Finset.card_univ, himage] using hmajority
  obtain ⟨x, hx⟩ := hoverlap
  obtain ⟨y, hy, hxy⟩ := Finset.mem_image.mp (Finset.mem_inter.mp hx).2
  have hi := hincidence y
  rw [hatom y hy, hxy, hatom x (Finset.mem_inter.mp hx).1] at hi
  exact hi

structure HubTriangle {V E : Type*} (src dst : E → V) where
  source : V
  target : V
  hub : V
  st : E
  th : E
  hs : E
  st_endpoints : (src st = source ∧ dst st = target) ∨
    (src st = target ∧ dst st = source)
  th_endpoints : (src th = target ∧ dst th = hub) ∨
    (src th = hub ∧ dst th = target)
  hs_endpoints : (src hs = hub ∧ dst hs = source) ∨
    (src hs = source ∧ dst hs = hub)

namespace HubTriangle

variable {V E : Type*} {src dst : E → V}

def walk (t : HubTriangle src dst) : IncidenceWalk src dst t.source t.source :=
  .cons t.st t.st_endpoints
    (.cons t.th t.th_endpoints (.cons t.hs t.hs_endpoints (.nil t.source)))

def chain [DecidableEq E] (t : HubTriangle src dst) : E → ZMod 2 := t.walk.chain

/-- The chain is built from three actual incident edges, with either
stored orientation allowed. Its pairing is their actual sum. -/
theorem pairing [Fintype E] [DecidableEq E]
    (t : HubTriangle src dst) (weight : E → ZMod 2) :
    edgePairing t.chain weight = weight t.st + weight t.th + weight t.hs := by
  unfold edgePairing chain
  rw [IncidenceWalk.chain_pairing]
  simp [walk, IncidenceWalk.eval, add_assoc]

theorem cut_zero [Fintype E] [DecidableEq E]
    (t : HubTriangle src dst) (phi : V → ZMod 2) :
    edgePairing t.chain (graphCut src dst phi) = 0 := by
  unfold edgePairing chain
  rw [IncidenceWalk.chain_pairing]
  exact (t.walk.eval_cut phi).trans (CharTwo.add_self_eq_zero _)

/-- Every vertex incidence row cancels on the actual closed triangle. -/
theorem incidence_zero [Fintype E] [DecidableEq E] [DecidableEq V]
    (t : HubTriangle src dst) (v : V) :
    edgePairing t.chain (vertexIncidence src dst v) = 0 := by
  have hrow : vertexIncidence src dst v =
      graphCut src dst (fun x => if x = v then 1 else 0) := by
    funext e
    rfl
  rw [hrow]
  exact t.cut_zero _

/-- An edge row vanishing at all three actual triangle edges is
annihilated by the triangle chain. -/
theorem pairing_zero_of_edge_zero [Fintype E] [DecidableEq E]
    (t : HubTriangle src dst) (row : E → ZMod 2)
    (hst : row t.st = 0) (hth : row t.th = 0) (hhs : row t.hs = 0) :
    edgePairing t.chain row = 0 := by
  rw [pairing, hst, hth, hhs, zero_add, zero_add]

/-- Fixation is supplied on the three vertices, not as a row-pairing
premise. Actual component definitions force every alignment row to vanish
on each triangle edge. -/
theorem fixed_alignment_zero [Fintype E] [DecidableEq E]
    {Scale C : Type*} (scales : Finset Scale) (left right : Scale → V → C)
    (t : HubTriangle src dst)
    (hsource : ∀ s ∈ scales, left s t.source = right s t.source)
    (htarget : ∀ s ∈ scales, left s t.target = right s t.target)
    (hhub : ∀ s ∈ scales, left s t.hub = right s t.hub)
    (Q : V → V → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right)) :
    edgePairing t.chain (fun e => Q (src e) (dst e) + Q (dst e) (src e)) = 0 := by
  apply t.pairing_zero_of_edge_zero
  · rcases t.st_endpoints with ⟨ha, hb⟩ | ⟨ha, hb⟩
    · simpa only [ha, hb] using
        family_fixed_endpoints_alternating_zero scales left right _ _ hsource htarget Q hQ
    · simpa only [ha, hb] using
        family_fixed_endpoints_alternating_zero scales left right _ _ htarget hsource Q hQ
  · rcases t.th_endpoints with ⟨ha, hb⟩ | ⟨ha, hb⟩
    · simpa only [ha, hb] using
        family_fixed_endpoints_alternating_zero scales left right _ _ htarget hhub Q hQ
    · simpa only [ha, hb] using
        family_fixed_endpoints_alternating_zero scales left right _ _ hhub htarget Q hQ
  · rcases t.hs_endpoints with ⟨ha, hb⟩ | ⟨ha, hb⟩
    · simpa only [ha, hb] using
        family_fixed_endpoints_alternating_zero scales left right _ _ hhub hsource Q hQ
    · simpa only [ha, hb] using
        family_fixed_endpoints_alternating_zero scales left right _ _ hsource hhub Q hQ

end HubTriangle

def hubLocalCombination {I E : Type*} [Fintype I]
    (targets : I → E → ZMod 2) (coeff : I → ZMod 2) : E → ZMod 2 :=
  fun e => ∑ i, coeff i * targets i e

section TargetSignatures

variable {V E I T : Type*} [Fintype E] [DecidableEq E] [Fintype I] [DecidableEq I]
    {src dst : E → V} (triangles : T → HubTriangle src dst) (label : T → I)
    (targets : I → E → ZMod 2)
    (hcross : ∀ i j, targets j (triangles i).st = oneHotVector (label i) j)
    (hfirsthub : ∀ i j, targets j (triangles i).th = 0)
    (hsecondhub : ∀ i j, targets j (triangles i).hs = 0)

include hcross hfirsthub hsecondhub

omit [Fintype I] in
/-- Source-target membership and the absence of either hub edge from
every target derive the one-hot triangle signatures. -/
theorem hub_triangle_target_signature (i : T) (j : I) :
    edgePairing (triangles i).chain (targets j) = oneHotVector (label i) j := by
  rw [HubTriangle.pairing, hcross, hfirsthub, hsecondhub, add_zero, add_zero]

/-- Pairing with any actual finite combination of target rows reads its
own labelled coefficient. The all-ones combination is the promise. -/
theorem hub_triangle_combination_signature (i : T) (coeff : I → ZMod 2) :
    edgePairing (triangles i).chain (hubLocalCombination targets coeff) = coeff (label i) := by
  rw [HubTriangle.pairing]
  simp [hubLocalCombination, hcross, hfirsthub, hsecondhub, oneHotVector]

theorem hub_triangle_promise_signature (i : T) :
    edgePairing (triangles i).chain (hubLocalCombination targets (fun _ => 1)) = 1 :=
  hub_triangle_combination_signature triangles label targets hcross hfirsthub hsecondhub i _

/-- Adding two actual triangles cancels their promise signatures and
retains exactly the two corresponding local coefficients. -/
theorem hub_triangle_pair_signature (i j : T) (coeff : I → ZMod 2) :
    edgePairing (fun e => (triangles i).chain e + (triangles j).chain e)
      (hubLocalCombination targets coeff) = coeff (label i) + coeff (label j) := by
  simp only [edgePairing, add_mul, Finset.sum_add_distrib]
  change edgePairing _ _ + edgePairing _ _ = _
  rw [hub_triangle_combination_signature triangles label targets hcross hfirsthub hsecondhub,
    hub_triangle_combination_signature triangles label targets hcross hfirsthub hsecondhub]

/-- The paired actual triangle chains are homogeneous for the cuts,
single promise and entire fixed alignment family simultaneously. -/
theorem hub_triangle_pair_homogeneous
    {Scale C : Type*} (scales : Finset Scale) (left right : Scale → V → C)
    (hfixed : ∀ i s, s ∈ scales →
      left s (triangles i).source = right s (triangles i).source ∧
      left s (triangles i).target = right s (triangles i).target ∧
      left s (triangles i).hub = right s (triangles i).hub)
    (i j : T) :
    (∀ phi, edgePairing (fun e => (triangles i).chain e + (triangles j).chain e)
      (graphCut src dst phi) = 0) ∧
    edgePairing (fun e => (triangles i).chain e + (triangles j).chain e)
      (hubLocalCombination targets (fun _ => 1)) = 0 ∧
    (∀ Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right),
      edgePairing (fun e => (triangles i).chain e + (triangles j).chain e)
        (fun e => Q (src e) (dst e) + Q (dst e) (src e)) = 0) := by
  have hadd (w : E → ZMod 2) :
      edgePairing (fun e => (triangles i).chain e + (triangles j).chain e) w =
        edgePairing (triangles i).chain w + edgePairing (triangles j).chain w := by
    simp only [edgePairing, add_mul, Finset.sum_add_distrib]
  refine ⟨?_, ?_, ?_⟩
  · intro phi
    rw [hadd, (triangles i).cut_zero, (triangles j).cut_zero, zero_add]
  · rw [hub_triangle_pair_signature triangles label targets hcross hfirsthub hsecondhub]
    exact CharTwo.add_self_eq_zero 1
  · intro Q hQ
    have hz (k : T) := (triangles k).fixed_alignment_zero scales left right
      (fun s hs => (hfixed k s hs).1) (fun s hs => (hfixed k s hs).2.1)
      (fun s hs => (hfixed k s hs).2.2) Q hQ
    rw [hadd, hz i, hz j, zero_add]

/-- Any combination of cuts, the single promise and actual fixed-family
alignment rows has equal coefficients on the two triangle labels. -/
theorem hub_triangle_readout_coefficients_eq
    {Scale C : Type*} (scales : Finset Scale) (left right : Scale → V → C)
    (hfixed : ∀ i s, s ∈ scales →
      left s (triangles i).source = right s (triangles i).source ∧
      left s (triangles i).target = right s (triangles i).target ∧
      left s (triangles i).hub = right s (triangles i).hub)
    (i j : T) (coeff : I → ZMod 2) (phi : V → ZMod 2) (promiseCoeff : ZMod 2)
    (Q : V → V → ZMod 2)
    (hQ : Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right))
    (hrow : hubLocalCombination targets coeff = fun e =>
      graphCut src dst phi e + promiseCoeff * hubLocalCombination targets (fun _ => 1) e +
        (Q (src e) (dst e) + Q (dst e) (src e))) :
    coeff (label i) = coeff (label j) := by
  have htriangle (k : T) : coeff (label k) = promiseCoeff := by
    have halign := (triangles k).fixed_alignment_zero scales left right
      (fun s hs => (hfixed k s hs).1) (fun s hs => (hfixed k s hs).2.1)
      (fun s hs => (hfixed k s hs).2.2) Q hQ
    have hp := hub_triangle_combination_signature triangles label targets hcross hfirsthub hsecondhub k coeff
    have hadd (a b : E → ZMod 2) :
        edgePairing (triangles k).chain (fun e => a e + b e) =
          edgePairing (triangles k).chain a + edgePairing (triangles k).chain b := by
      simp only [edgePairing, mul_add, Finset.sum_add_distrib]
    have hscaled (a : E → ZMod 2) :
        edgePairing (triangles k).chain (fun e => promiseCoeff * a e) =
          promiseCoeff * edgePairing (triangles k).chain a := by
      unfold edgePairing
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro e _
      exact mul_left_comm _ _ _
    rw [hrow, hadd, hadd, hscaled, (triangles k).cut_zero,
      hub_triangle_promise_signature triangles label targets hcross hfirsthub hsecondhub,
      halign, mul_one, zero_add, add_zero] at hp
    exact hp.symm
  exact (htriangle i).trans (htriangle j).symm

/-- The coefficient obstruction is an actual one-hot signature
indistinguishability statement for every supplied valued relation. -/
theorem hub_triangle_candidate_indistinguishable
    {R Scale C : Type*} (scales : Finset Scale) (left right : Scale → V → C)
    (hfixed : ∀ i s, s ∈ scales →
      left s (triangles i).source = right s (triangles i).source ∧
      left s (triangles i).target = right s (triangles i).target ∧
      left s (triangles i).hub = right s (triangles i).hub)
    (rows : R → I → ZMod 2) (values : R → ZMod 2)
    (hrows : ∀ r, ∃ phi : V → ZMod 2, ∃ promiseCoeff : ZMod 2,
      ∃ Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right),
      hubLocalCombination targets (rows r) = fun e =>
        graphCut src dst phi e + promiseCoeff * hubLocalCombination targets (fun _ => 1) e +
          (Q (src e) (dst e) + Q (dst e) (src e))) (i j : T) :
    label i ∈ oneHotCandidates rows values ↔ label j ∈ oneHotCandidates rows values := by
  classical
  have heq : ∀ r, rows r (label i) = rows r (label j) := by
    intro r
    obtain ⟨phi, pc, Q, hQ, hrow⟩ := hrows r
    exact hub_triangle_readout_coefficients_eq triangles label targets hcross hfirsthub hsecondhub
      scales left right hfixed i j (rows r) phi pc Q hQ hrow
  simp only [oneHotCandidates, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · intro hi r
    rw [← heq r]
    exact hi r
  · intro hj r
    rw [heq r]
    exact hj r

/-- A genuinely feasible one-hot label in the protected class forces
every protected label to survive the actual supplied candidate tests. -/
theorem hub_triangle_candidates_retained
    {R Scale C : Type*} (scales : Finset Scale) (left right : Scale → V → C)
    (hfixed : ∀ i s, s ∈ scales →
      left s (triangles i).source = right s (triangles i).source ∧
      left s (triangles i).target = right s (triangles i).target ∧
      left s (triangles i).hub = right s (triangles i).hub)
    (rows : R → I → ZMod 2) (values : R → ZMod 2)
    (hrows : ∀ r, ∃ phi : V → ZMod 2, ∃ promiseCoeff : ZMod 2,
      ∃ Q ∈ Submodule.span (ZMod 2) (componentFamilyAlignmentRows scales left right),
      hubLocalCombination targets (rows r) = fun e =>
        graphCut src dst phi e + promiseCoeff * hubLocalCombination targets (fun _ => 1) e +
          (Q (src e) (dst e) + Q (dst e) (src e)))
    (actual : T) (hactual : oneHotObservations rows values (oneHotVector (label actual))) :
    ∀ i, label i ∈ oneHotCandidates rows values := by
  have hc := (onehot_observations_iff_candidate rows values (label actual)).mp hactual
  intro i
  exact (hub_triangle_candidate_indistinguishable triangles label targets hcross hfirsthub hsecondhub
    scales left right hfixed rows values hrows actual i).mp hc

end TargetSignatures

#print axioms majority_atom_component_fixed
#print axioms HubTriangle.pairing
#print axioms HubTriangle.cut_zero
#print axioms HubTriangle.incidence_zero
#print axioms HubTriangle.pairing_zero_of_edge_zero
#print axioms HubTriangle.fixed_alignment_zero
#print axioms hub_triangle_target_signature
#print axioms hub_triangle_combination_signature
#print axioms hub_triangle_promise_signature
#print axioms hub_triangle_pair_signature
#print axioms hub_triangle_pair_homogeneous
#print axioms hub_triangle_readout_coefficients_eq
#print axioms hub_triangle_candidate_indistinguishable
#print axioms hub_triangle_candidates_retained

end SemiprimeDiscussion
