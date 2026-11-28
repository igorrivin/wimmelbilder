import Wimmelbilder.KnownRowTransport

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Actual undirected walks give a cut-space test and a compact dual after
one extra promise row. Forest acquisition and the prefix-geometry graph
are ordinary inputs; no cycle-space basis or readout criterion is assumed. -/

/-- A genuine walk, allowing either orientation of each supplied edge. -/
inductive IncidenceWalk {V E : Type*} (src dst : E → V) : V → V → Type _ where
  | nil (v : V) : IncidenceWalk src dst v v
  | cons {u v w : V} (e : E)
      (h : (src e = u ∧ dst e = v) ∨ (src e = v ∧ dst e = u))
      (tail : IncidenceWalk src dst v w) : IncidenceWalk src dst u w

namespace IncidenceWalk

variable {V E : Type*} {src dst : E → V}

def eval {u v : V} (walk : IncidenceWalk src dst u v) (weight : E → ZMod 2) : ZMod 2 :=
  match walk with
  | .nil _ => 0
  | .cons e _ tail => weight e + tail.eval weight

def chain [DecidableEq E] {u v : V} (walk : IncidenceWalk src dst u v) : E → ZMod 2 :=
  match walk with
  | .nil _ => fun _ => 0
  | .cons e _ tail => fun f => (if f = e then 1 else 0) + tail.chain f

theorem eval_add {u v : V} (walk : IncidenceWalk src dst u v)
    (a b : E → ZMod 2) :
    walk.eval (fun e => a e + b e) = walk.eval a + walk.eval b := by
  induction walk with
  | nil => simp [eval]
  | cons e h tail ih => simp [eval, ih, add_assoc, add_left_comm]

theorem eval_zero {u v : V} (walk : IncidenceWalk src dst u v) :
    walk.eval (fun _ => 0) = 0 := by
  induction walk with
  | nil => rfl
  | cons e h tail ih => simp [eval, ih]

/-- Internal vertices cancel along the actual oriented-or-reversed walk. -/
theorem eval_cut {u v : V} (walk : IncidenceWalk src dst u v) (phi : V → ZMod 2) :
    walk.eval (fun e => phi (src e) + phi (dst e)) = phi u + phi v := by
  induction walk with
  | nil v => simp [eval, CharTwo.add_self_eq_zero]
  | @cons u v w e h tail ih =>
    change (phi (src e) + phi (dst e)) + tail.eval _ = _
    rw [ih]
    rcases h with ⟨hs, ht⟩ | ⟨hs, ht⟩
    · rw [hs, ht]
      calc
        (phi u + phi v) + (phi v + phi w) =
            (phi u + phi w) + (phi v + phi v) := by ac_rfl
        _ = _ := by rw [CharTwo.add_self_eq_zero, add_zero]
    · rw [hs, ht]
      calc
        (phi v + phi u) + (phi v + phi w) =
            (phi u + phi w) + (phi v + phi v) := by ac_rfl
        _ = _ := by rw [CharTwo.add_self_eq_zero, add_zero]

/-- The sparse walk chain has exactly the stated edge pairing. -/
theorem chain_pairing [Fintype E] [DecidableEq E] {u v : V}
    (walk : IncidenceWalk src dst u v) (weight : E → ZMod 2) :
    (∑ e : E, walk.chain e * weight e) = walk.eval weight := by
  induction walk with
  | nil => simp [chain, eval]
  | cons e h tail ih =>
    simp only [chain, eval, add_mul, Finset.sum_add_distrib]
    rw [ih]
    simp

end IncidenceWalk

def graphCut {V E : Type*} (src dst : E → V) (phi : V → ZMod 2) : E → ZMod 2 :=
  fun e => phi (src e) + phi (dst e)

def edgePairing {E : Type*} [Fintype E] (a b : E → ZMod 2) : ZMod 2 :=
  ∑ e : E, a e * b e

def vertexIncidence {V E : Type*} [DecidableEq V]
    (src dst : E → V) (v : V) (e : E) : ZMod 2 :=
  (if src e = v then 1 else 0) + (if dst e = v then 1 else 0)

section RootPaths

variable {V E : Type*} (src dst : E → V) (root : V → V)
  (paths : ∀ v, IncidenceWalk src dst (root v) v)

def pathPotential (weight : E → ZMod 2) (v : V) : ZMod 2 := (paths v).eval weight

def pathCycleSignature (weight : E → ZMod 2) : E → ZMod 2 :=
  fun e => weight e + graphCut src dst (pathPotential src dst root paths weight) e

def pathCycleChain [DecidableEq E] (e : E) : E → ZMod 2 :=
  fun f => (paths (src e)).chain f + (if f = e then 1 else 0) + (paths (dst e)).chain f

theorem path_cycle_signature_add (a b : E → ZMod 2) :
    pathCycleSignature src dst root paths (fun e => a e + b e) =
      fun e => pathCycleSignature src dst root paths a e +
        pathCycleSignature src dst root paths b e := by
  funext e
  simp only [pathCycleSignature, graphCut, pathPotential, IncidenceWalk.eval_add]
  ac_rfl

/-- Each path-edge-path cycle annihilates every cut, because the two
endpoint paths start at the same actual root. -/
theorem path_cycle_signature_cut
    (hroot : ∀ e, root (src e) = root (dst e)) (phi : V → ZMod 2) :
    pathCycleSignature src dst root paths (graphCut src dst phi) = fun _ => 0 := by
  funext e
  change graphCut src dst phi e +
    ((paths (src e)).eval (fun f => phi (src f) + phi (dst f)) +
      (paths (dst e)).eval (fun f => phi (src f) + phi (dst f))) = 0
  rw [IncidenceWalk.eval_cut, IncidenceWalk.eval_cut]
  unfold graphCut
  rw [hroot e]
  calc
    (phi (src e) + phi (dst e)) +
        ((phi (root (dst e)) + phi (src e)) + (phi (root (dst e)) + phi (dst e))) =
      (phi (src e) + phi (src e)) + (phi (dst e) + phi (dst e)) +
        (phi (root (dst e)) + phi (root (dst e))) := by ac_rfl
    _ = 0 := by simp only [CharTwo.add_self_eq_zero, zero_add]

/-- Vanishing of the actual path signatures is exactly cut membership;
the forward direction constructs the potential by integration along paths. -/
theorem path_cycle_signature_zero_iff_cut
    (hroot : ∀ e, root (src e) = root (dst e)) (weight : E → ZMod 2) :
    pathCycleSignature src dst root paths weight = (fun _ => 0) ↔
      ∃ phi : V → ZMod 2, weight = graphCut src dst phi := by
  constructor
  · intro hz
    refine ⟨pathPotential src dst root paths weight, ?_⟩
    funext e
    have he := congrFun hz e
    change weight e + graphCut src dst (pathPotential src dst root paths weight) e = 0 at he
    have h := congrArg (fun z => z + graphCut src dst (pathPotential src dst root paths weight) e) he
    simpa only [add_assoc, CharTwo.add_self_eq_zero, add_zero, zero_add] using h
  · rintro ⟨phi, rfl⟩
    exact path_cycle_signature_cut src dst root paths hroot phi

/-- Adding one promise row gives precisely two possible cycle signatures.
This statement does not posit a basis of the graph's cycle space. -/
theorem path_cycle_single_promise_criterion
    (hroot : ∀ e, root (src e) = root (dst e)) (promise weight : E → ZMod 2) :
    ((∃ phi, weight = graphCut src dst phi) ∨
      (∃ phi, weight = fun e => graphCut src dst phi e + promise e)) ↔
    (pathCycleSignature src dst root paths weight = (fun _ => 0) ∨
      pathCycleSignature src dst root paths weight = pathCycleSignature src dst root paths promise) := by
  constructor
  · rintro (⟨phi, rfl⟩ | ⟨phi, rfl⟩)
    · exact Or.inl (path_cycle_signature_cut src dst root paths hroot phi)
    · right
      rw [path_cycle_signature_add, path_cycle_signature_cut src dst root paths hroot phi]
      simp only [zero_add]
  · rintro (hz | hp)
    · exact Or.inl ((path_cycle_signature_zero_iff_cut src dst root paths hroot weight).mp hz)
    · right
      have hz : pathCycleSignature src dst root paths (fun e => weight e + promise e) = fun _ => 0 := by
        rw [path_cycle_signature_add, hp]
        funext e
        exact CharTwo.add_self_eq_zero _
      obtain ⟨phi, hphi⟩ := (path_cycle_signature_zero_iff_cut src dst root paths hroot _).mp hz
      refine ⟨phi, ?_⟩
      funext e
      have he := congrFun hphi e
      have h := congrArg (fun z => z + promise e) he
      simpa only [add_assoc, CharTwo.add_self_eq_zero, add_zero] using h

theorem path_cycle_chain_pairing [Fintype E] [DecidableEq E]
    (e : E) (weight : E → ZMod 2) :
    edgePairing (pathCycleChain src dst root paths e) weight =
      pathCycleSignature src dst root paths weight e := by
  simp only [edgePairing, pathCycleChain, add_mul, Finset.sum_add_distrib,
    IncidenceWalk.chain_pairing, pathCycleSignature, graphCut, pathPotential]
  simp only [ite_mul, one_mul, zero_mul, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  ac_rfl

/-- If the two possible readable signatures both fail, one cycle, or
two cycles added together, separates the query from the promise and cuts. -/
theorem path_cycle_compact_dual [Fintype E] [DecidableEq E]
    (hroot : ∀ e, root (src e) = root (dst e)) (promise weight : E → ZMod 2)
    (hzero : pathCycleSignature src dst root paths weight ≠ (fun _ => 0))
    (hdiff : pathCycleSignature src dst root paths weight ≠ pathCycleSignature src dst root paths promise) :
    ∃ dual : E → ZMod 2,
      ((∃ e, dual = pathCycleChain src dst root paths e) ∨
       (∃ e f, dual = fun g => pathCycleChain src dst root paths e g +
         pathCycleChain src dst root paths f g)) ∧
      (∀ phi, edgePairing dual (graphCut src dst phi) = 0) ∧
      edgePairing dual promise = 0 ∧ edgePairing dual weight = 1 := by
  classical
  have binary (z : ZMod 2) : z = 0 ∨ z = 1 := by
    have h : ∀ z : ZMod 2, z = 0 ∨ z = 1 := by decide
    exact h z
  have cut_pair (e : E) (phi : V → ZMod 2) :
      edgePairing (pathCycleChain src dst root paths e) (graphCut src dst phi) = 0 := by
    rw [path_cycle_chain_pairing, path_cycle_signature_cut src dst root paths hroot phi]
  by_cases hone : ∃ e, pathCycleSignature src dst root paths promise e = 0 ∧
      pathCycleSignature src dst root paths weight e = 1
  · obtain ⟨e, hp, hw⟩ := hone
    refine ⟨pathCycleChain src dst root paths e, Or.inl ⟨e, rfl⟩, cut_pair e, ?_, ?_⟩
    · simpa only [path_cycle_chain_pairing] using hp
    · simpa only [path_cycle_chain_pairing] using hw
  · have exists_nonzero : ∃ e, pathCycleSignature src dst root paths weight e ≠ 0 := by
      by_contra h
      apply hzero
      funext e
      by_contra he
      exact h ⟨e, he⟩
    obtain ⟨e, he⟩ := exists_nonzero
    have we : pathCycleSignature src dst root paths weight e = 1 := (binary _).resolve_left he
    have pe : pathCycleSignature src dst root paths promise e = 1 := by
      rcases binary (pathCycleSignature src dst root paths promise e) with hp | hp
      · exact False.elim (hone ⟨e, hp, we⟩)
      · exact hp
    have exists_diff : ∃ f, pathCycleSignature src dst root paths weight f ≠
        pathCycleSignature src dst root paths promise f := by
      by_contra h
      apply hdiff
      funext f
      by_contra hf
      exact h ⟨f, hf⟩
    obtain ⟨f, hf⟩ := exists_diff
    have pf : pathCycleSignature src dst root paths promise f = 1 := by
      rcases binary (pathCycleSignature src dst root paths promise f) with hp | hp
      · have hw : pathCycleSignature src dst root paths weight f = 1 :=
          (binary _).resolve_left (by simpa only [hp] using hf)
        exact False.elim (hone ⟨f, hp, hw⟩)
      · exact hp
    have wf : pathCycleSignature src dst root paths weight f = 0 :=
      (binary _).resolve_right (by simpa only [pf] using hf)
    refine ⟨(fun g => pathCycleChain src dst root paths e g + pathCycleChain src dst root paths f g),
      Or.inr ⟨e, f, rfl⟩, ?_, ?_, ?_⟩
    · intro phi
      simp only [edgePairing, add_mul, Finset.sum_add_distrib]
      change edgePairing _ _ + edgePairing _ _ = 0
      rw [cut_pair, cut_pair, zero_add]
    · simp only [edgePairing, add_mul, Finset.sum_add_distrib]
      change edgePairing _ _ + edgePairing _ _ = 0
      rw [path_cycle_chain_pairing, path_cycle_chain_pairing, pe, pf]
      exact CharTwo.add_self_eq_zero _
    · simp only [edgePairing, add_mul, Finset.sum_add_distrib]
      change edgePairing _ _ + edgePairing _ _ = 1
      rw [path_cycle_chain_pairing, path_cycle_chain_pairing, we, wf, add_zero]

end RootPaths

section Values

variable {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V]
  (src dst : E → V)

omit [Fintype E] in
/-- The actual weighted sum of incidence rows is the edge cut. -/
theorem graph_cut_incidence_sum (phi : V → ZMod 2) (e : E) :
    (∑ v : V, phi v * vertexIncidence src dst v e) = graphCut src dst phi e := by
  simp [vertexIncidence, graphCut, mul_add, Finset.sum_add_distrib]

/-- A cut certificate evaluates from the actual vertex marginal sums. -/
theorem graph_cut_marginal_readout (phi : V → ZMod 2) (x : E → ZMod 2) :
    edgePairing (graphCut src dst phi) x =
      ∑ v : V, phi v * edgePairing (vertexIncidence src dst v) x := by
  unfold edgePairing
  calc
    _ = ∑ e : E, (∑ v : V, phi v * vertexIncidence src dst v e) * x e := by
      simp only [graph_cut_incidence_sum]
    _ = ∑ v : V, ∑ e : E, phi v * vertexIncidence src dst v e * x e := by
      simp only [Finset.sum_mul]
      exact Finset.sum_comm
    _ = _ := by simp only [Finset.mul_sum, mul_assoc]

/-- Adding the one supplied promise value retains the exact scalar. -/
theorem graph_cut_promise_readout (phi : V → ZMod 2) (promise x : E → ZMod 2) :
    edgePairing (fun e => graphCut src dst phi e + promise e) x =
      (∑ v : V, phi v * edgePairing (vertexIncidence src dst v) x) +
        edgePairing promise x := by
  simp only [edgePairing, add_mul, Finset.sum_add_distrib]
  change edgePairing (graphCut src dst phi) x + edgePairing promise x = _
  rw [graph_cut_marginal_readout]
  rfl

end Values

#print axioms IncidenceWalk.eval_add
#print axioms IncidenceWalk.eval_zero
#print axioms IncidenceWalk.eval_cut
#print axioms IncidenceWalk.chain_pairing
#print axioms path_cycle_signature_add
#print axioms path_cycle_signature_cut
#print axioms path_cycle_signature_zero_iff_cut
#print axioms path_cycle_single_promise_criterion
#print axioms path_cycle_chain_pairing
#print axioms path_cycle_compact_dual
#print axioms graph_cut_incidence_sum
#print axioms graph_cut_marginal_readout
#print axioms graph_cut_promise_readout

end SemiprimeDiscussion
