import Wimmelbilder.SingleCarryLattice
import Mathlib.Tactic.FieldSimp

namespace SemiprimeDiscussion

set_option autoImplicit false

/-- Half-expanded closed rational bands contain exactly the original
half-open integer interval, even when that interval is a singleton. -/
theorem integer_half_expanded_band (z L U : ℤ) :
    ((L : ℚ) - 1/2 ≤ (z : ℚ) ∧ (z : ℚ) ≤ (U : ℚ) - 1/2) ↔
      (L ≤ z ∧ z < U) := by
  constructor
  · intro h
    have hL : (2*L-1 : ℤ) ≤ 2*z := by
      exact_mod_cast (show (2:ℚ)*(L:ℚ)-1 ≤ 2*(z:ℚ) by linarith [h.1])
    have hU : (2*z : ℤ) ≤ 2*U-1 := by
      exact_mod_cast (show (2:ℚ)*(z:ℚ) ≤ 2*(U:ℚ)-1 by linarith [h.2])
    omega
  · intro h
    have hL : (L : ℚ) ≤ (z : ℚ) := by exact_mod_cast h.1
    have hU : ((z+1 : ℤ) : ℚ) ≤ (U : ℚ) := by
      exact_mod_cast (show z+1 ≤ U by omega)
    push_cast at hU
    constructor <;> linarith

theorem integer_half_expanded_width (L U : ℤ) (h : L < U) :
    (L : ℚ)-1/2 < (U : ℚ)-1/2 := by
  have hh : (L : ℚ) < (U : ℚ) := by exact_mod_cast h
  linarith

theorem integer_half_expanded_empty (L U : ℤ) (h : U ≤ L) :
    ¬ ∃ z : ℤ, (L : ℚ)-1/2 ≤ (z : ℚ) ∧ (z : ℚ) ≤ (U : ℚ)-1/2 := by
  rintro ⟨z, hz⟩
  have hi := (integer_half_expanded_band z L U).mp hz
  omega

/-- The padded third coordinate is exactly the actual odd-quotient
carry band already checked in SingleCarryLattice. -/
theorem odd_carry_half_expanded_iff (a P u v : ℤ) :
    (-(1/2 : ℚ) ≤ (oddCarryIndex a P u v : ℚ) ∧
      (oddCarryIndex a P u v : ℚ) ≤ (P : ℚ)-1/2) ↔
    (1 ≤ oddCarryRemainder a P u v ∧ oddCarryRemainder a P u v ≤ 2*P-1) := by
  simpa using (integer_half_expanded_band (oddCarryIndex a P u v) 0 P).trans
    (odd_carry_index_range a P u v).symm

@[ext] structure CarryPoint where
  x : ℚ
  y : ℚ
  z : ℚ

def carryBox (lo hi w : CarryPoint) : Prop :=
  lo.x ≤ w.x ∧ w.x ≤ hi.x ∧ lo.y ≤ w.y ∧ w.y ≤ hi.y ∧ lo.z ≤ w.z ∧ w.z ≤ hi.z

def carryBoxStrict (lo hi : CarryPoint) : Prop :=
  lo.x < hi.x ∧ lo.y < hi.y ∧ lo.z < hi.z

def carryDot (g w : CarryPoint) : ℚ := g.x*w.x+g.y*w.y+g.z*w.z

def carryEndpoint (lo hi : ℚ) (upper : Bool) : ℚ := if upper then hi else lo

def carryCorner (lo hi : CarryPoint) (sx sy sz : Bool) : CarryPoint :=
  ⟨carryEndpoint lo.x hi.x sx, carryEndpoint lo.y hi.y sy, carryEndpoint lo.z hi.z sz⟩

def carryNormalSign (upper : Bool) (g : ℚ) : Prop := if upper then 0 ≤ g else g ≤ 0

def carrySign (upper : Bool) : ℚ := if upper then 1 else -1

def carrySupports (P : CarryPoint → Prop) (corner g : CarryPoint) : Prop :=
  ∀ w, P w → carryDot g w ≤ carryDot g corner

theorem carry_endpoint_bounds (lo hi : ℚ) (h : lo ≤ hi) (s : Bool) :
    lo ≤ carryEndpoint lo hi s ∧ carryEndpoint lo hi s ≤ hi := by
  cases s <;> simp [carryEndpoint, h]

theorem carry_corner_in_box (lo hi : CarryPoint) (h : carryBoxStrict lo hi)
    (sx sy sz : Bool) : carryBox lo hi (carryCorner lo hi sx sy sz) := by
  have hx := carry_endpoint_bounds lo.x hi.x (le_of_lt h.1) sx
  have hy := carry_endpoint_bounds lo.y hi.y (le_of_lt h.2.1) sy
  have hz := carry_endpoint_bounds lo.z hi.z (le_of_lt h.2.2) sz
  exact ⟨hx.1, hx.2, hy.1, hy.2, hz.1, hz.2⟩

theorem carry_endpoint_injective (lo hi : ℚ) (h : lo < hi) (s t : Bool)
    (he : carryEndpoint lo hi s = carryEndpoint lo hi t) : s = t := by
  cases s <;> cases t <;> simp_all [carryEndpoint]

/-- The eight Boolean corner choices are all distinct under strict
band widths; singleton integer bands have strict widths after padding. -/
theorem carry_corner_injective (lo hi : CarryPoint) (h : carryBoxStrict lo hi)
    (sx sy sz tx ty tz : Bool)
    (he : carryCorner lo hi sx sy sz = carryCorner lo hi tx ty tz) :
    sx = tx ∧ sy = ty ∧ sz = tz := by
  exact ⟨carry_endpoint_injective lo.x hi.x h.1 sx tx (congrArg CarryPoint.x he),
    carry_endpoint_injective lo.y hi.y h.2.1 sy ty (congrArg CarryPoint.y he),
    carry_endpoint_injective lo.z hi.z h.2.2 sz tz (congrArg CarryPoint.z he)⟩

theorem carry_endpoint_exposure (lo hi w : ℚ) (s : Bool)
    (hl : lo ≤ w) (hu : w ≤ hi) :
    carrySign s*w ≤ carrySign s*carryEndpoint lo hi s ∧
      (carrySign s*w = carrySign s*carryEndpoint lo hi s ↔ w = carryEndpoint lo hi s) := by
  cases s <;> simp [carrySign, carryEndpoint, hl, hu]

/-- Each corner is the unique maximizer of its explicit sign covector,
not merely a point satisfying three supplied boundary equations. -/
theorem carry_corner_exposed (lo hi w : CarryPoint) (sx sy sz : Bool)
    (hw : carryBox lo hi w) :
    let g : CarryPoint := ⟨carrySign sx, carrySign sy, carrySign sz⟩
    carryDot g w ≤ carryDot g (carryCorner lo hi sx sy sz) ∧
      (carryDot g w = carryDot g (carryCorner lo hi sx sy sz) ↔
        w = carryCorner lo hi sx sy sz) := by
  have hx := carry_endpoint_exposure lo.x hi.x w.x sx hw.1 hw.2.1
  have hy := carry_endpoint_exposure lo.y hi.y w.y sy hw.2.2.1 hw.2.2.2.1
  have hz := carry_endpoint_exposure lo.z hi.z w.z sz hw.2.2.2.2.1 hw.2.2.2.2.2
  dsimp [carryDot, carryCorner]
  constructor
  · linarith [hx.1, hy.1, hz.1]
  constructor
  · intro he
    apply CarryPoint.ext
    · exact hx.2.mp (by linarith [hx.1, hy.1, hz.1])
    · exact hy.2.mp (by linarith [hx.1, hy.1, hz.1])
    · exact hz.2.mp (by linarith [hx.1, hy.1, hz.1])
  · intro he
    subst w
    rfl

/-- The sign of a one-dimensional normal is forced by the opposite
endpoint, and suffices on the entire interval. -/
theorem carry_interval_normal_iff (lo hi g : ℚ) (h : lo < hi) (s : Bool) :
    (∀ w, lo ≤ w → w ≤ hi → g*w ≤ g*carryEndpoint lo hi s) ↔
      carryNormalSign s g := by
  cases s <;> simp only [carryEndpoint, Bool.false_eq_true, ite_false, ite_true, carryNormalSign]
  · constructor
    · intro hh
      have ht := hh hi (le_of_lt h) (le_refl hi)
      nlinarith
    · intro hg w hlo _
      nlinarith
  · constructor
    · intro hh
      have ht := hh lo (le_refl lo) (le_of_lt h)
      nlinarith
    · intro hg w _ hhi
      nlinarith

/-- Exact box normal cone, proved by testing the three independent
coordinate intervals and then adding the three inequalities. -/
theorem carry_box_normal_iff (lo hi g : CarryPoint) (h : carryBoxStrict lo hi)
    (sx sy sz : Bool) :
    carrySupports (carryBox lo hi) (carryCorner lo hi sx sy sz) g ↔
      carryNormalSign sx g.x ∧ carryNormalSign sy g.y ∧ carryNormalSign sz g.z := by
  have hc := carry_corner_in_box lo hi h sx sy sz
  constructor
  · intro hn
    constructor
    · apply (carry_interval_normal_iff lo.x hi.x g.x h.1 sx).mp
      intro w hwlo hwhi
      have hs := hn ⟨w, carryEndpoint lo.y hi.y sy, carryEndpoint lo.z hi.z sz⟩
        ⟨hwlo, hwhi, hc.2.2.1, hc.2.2.2.1, hc.2.2.2.2.1, hc.2.2.2.2.2⟩
      dsimp [carryDot, carryCorner] at hs
      linarith
    constructor
    · apply (carry_interval_normal_iff lo.y hi.y g.y h.2.1 sy).mp
      intro w hwlo hwhi
      have hs := hn ⟨carryEndpoint lo.x hi.x sx, w, carryEndpoint lo.z hi.z sz⟩
        ⟨hc.1, hc.2.1, hwlo, hwhi, hc.2.2.2.2.1, hc.2.2.2.2.2⟩
      dsimp [carryDot, carryCorner] at hs
      linarith
    · apply (carry_interval_normal_iff lo.z hi.z g.z h.2.2 sz).mp
      intro w hwlo hwhi
      have hs := hn ⟨carryEndpoint lo.x hi.x sx, carryEndpoint lo.y hi.y sy, w⟩
        ⟨hc.1, hc.2.1, hc.2.2.1, hc.2.2.2.1, hwlo, hwhi⟩
      dsimp [carryDot, carryCorner] at hs
      linarith
  · rintro ⟨hx, hy, hz⟩ w hw
    have h1 := (carry_interval_normal_iff lo.x hi.x g.x h.1 sx).mpr hx w.x hw.1 hw.2.1
    have h2 := (carry_interval_normal_iff lo.y hi.y g.y h.2.1 sy).mpr hy w.y hw.2.2.1 hw.2.2.2.1
    have h3 := (carry_interval_normal_iff lo.z hi.z g.z h.2.2 sz).mpr hz w.z hw.2.2.2.2.1 hw.2.2.2.2.2
    dsimp [carryDot, carryCorner]
    linarith

def carryBandMap (alpha beta p c delta K : ℚ) (w : CarryPoint) : CarryPoint :=
  ⟨w.x, alpha*w.x+beta-p*w.y, c*w.x+delta-K*w.z⟩

def carryBandInverse (alpha beta p c delta K : ℚ) (w : CarryPoint) : CarryPoint :=
  ⟨w.x, (alpha*w.x+beta-w.y)/p, (c*w.x+delta-w.z)/K⟩

theorem carry_band_right_inverse (alpha beta p c delta K : ℚ)
    (hp : p ≠ 0) (hK : K ≠ 0) (w : CarryPoint) :
    carryBandMap alpha beta p c delta K (carryBandInverse alpha beta p c delta K w) = w := by
  ext <;> dsimp [carryBandMap, carryBandInverse] <;> field_simp <;> ring

theorem carry_band_left_inverse (alpha beta p c delta K : ℚ)
    (hp : p ≠ 0) (hK : K ≠ 0) (w : CarryPoint) :
    carryBandInverse alpha beta p c delta K (carryBandMap alpha beta p c delta K w) = w := by
  ext <;> dsimp [carryBandMap, carryBandInverse] <;> field_simp <;> ring

/-- The explicit inverse images of corners lie in the actual polytope. -/
theorem carry_polytope_vertex_in (alpha beta p c delta K : ℚ)
    (hp : p ≠ 0) (hK : K ≠ 0) (lo hi : CarryPoint)
    (h : carryBoxStrict lo hi) (sx sy sz : Bool) :
    carryBox lo hi (carryBandMap alpha beta p c delta K
      (carryBandInverse alpha beta p c delta K (carryCorner lo hi sx sy sz))) := by
  rw [carry_band_right_inverse alpha beta p c delta K hp hK]
  exact carry_corner_in_box lo hi h sx sy sz

/-- The affine supporting functional has a unique maximum at each
explicit vertex. This transports actual uniqueness through the inverse. -/
theorem carry_polytope_vertex_exposed (alpha beta p c delta K : ℚ)
    (hp : p ≠ 0) (hK : K ≠ 0) (lo hi w : CarryPoint) (sx sy sz : Bool)
    (hw : carryBox lo hi (carryBandMap alpha beta p c delta K w)) :
    let g : CarryPoint := ⟨carrySign sx, carrySign sy, carrySign sz⟩
    carryDot g (carryBandMap alpha beta p c delta K w) ≤
      carryDot g (carryCorner lo hi sx sy sz) ∧
    (carryDot g (carryBandMap alpha beta p c delta K w) =
      carryDot g (carryCorner lo hi sx sy sz) ↔
      w = carryBandInverse alpha beta p c delta K (carryCorner lo hi sx sy sz)) := by
  have he := carry_corner_exposed lo hi (carryBandMap alpha beta p c delta K w) sx sy sz hw
  constructor
  · exact he.1
  rw [he.2]
  constructor
  · intro hwc
    rw [← carry_band_left_inverse alpha beta p c delta K hp hK w, hwc]
  · intro hwc
    rw [hwc, carry_band_right_inverse alpha beta p c delta K hp hK]

def carryNormalCoordinates (alpha p c K : ℚ) (g : CarryPoint) : CarryPoint :=
  ⟨g.x+alpha*g.y/p+c*g.z/K, -g.y/p, -g.z/K⟩

/-- Actual covector transport, with the affine constants accounted for. -/
theorem carry_dot_transport (alpha beta p c delta K : ℚ)
    (hp : p ≠ 0) (hK : K ≠ 0) (g w : CarryPoint) :
    carryDot g w =
      carryDot (carryNormalCoordinates alpha p c K g) (carryBandMap alpha beta p c delta K w) -
        beta*(carryNormalCoordinates alpha p c K g).y -
        delta*(carryNormalCoordinates alpha p c K g).z := by
  dsimp [carryDot, carryNormalCoordinates, carryBandMap]
  field_simp
  ring

/-- Every normal to the actual inverse-image box is characterized by
three signs of A^(-T)g, rather than by an assumed cone description. -/
theorem carry_polytope_normal_iff (alpha beta p c delta K : ℚ)
    (hp : p ≠ 0) (hK : K ≠ 0) (lo hi g : CarryPoint)
    (h : carryBoxStrict lo hi) (sx sy sz : Bool) :
    carrySupports (fun w => carryBox lo hi (carryBandMap alpha beta p c delta K w))
      (carryBandInverse alpha beta p c delta K (carryCorner lo hi sx sy sz)) g ↔
    carryNormalSign sx (carryNormalCoordinates alpha p c K g).x ∧
      carryNormalSign sy (carryNormalCoordinates alpha p c K g).y ∧
      carryNormalSign sz (carryNormalCoordinates alpha p c K g).z := by
  rw [← carry_box_normal_iff lo hi (carryNormalCoordinates alpha p c K g) h sx sy sz]
  constructor
  · intro hn w hw
    have hs := hn (carryBandInverse alpha beta p c delta K w)
      (by simpa only [carry_band_right_inverse alpha beta p c delta K hp hK] using hw)
    have he1 := carry_dot_transport alpha beta p c delta K hp hK g
      (carryBandInverse alpha beta p c delta K w)
    have he2 := carry_dot_transport alpha beta p c delta K hp hK g
      (carryBandInverse alpha beta p c delta K (carryCorner lo hi sx sy sz))
    simp only [carry_band_right_inverse alpha beta p c delta K hp hK] at he1 he2
    linarith
  · intro hn w hw
    have hs := hn (carryBandMap alpha beta p c delta K w) hw
    have he1 := carry_dot_transport alpha beta p c delta K hp hK g w
    have he2 := carry_dot_transport alpha beta p c delta K hp hK g
      (carryBandInverse alpha beta p c delta K (carryCorner lo hi sx sy sz))
    simp only [carry_band_right_inverse alpha beta p c delta K hp hK] at he2
    linarith

/-- The transformed normal coefficients reconstruct the original
covector in the three actual facet directions. -/
theorem carry_normal_reconstruction (alpha p c K : ℚ)
    (hp : p ≠ 0) (hK : K ≠ 0) (g : CarryPoint) :
    let q := carryNormalCoordinates alpha p c K g
    g = ⟨q.x+alpha*q.y+c*q.z, -p*q.y, -K*q.z⟩ := by
  ext <;> dsimp [carryNormalCoordinates] <;> field_simp
  all_goals ring

def carryDet3 (a b c : CarryPoint) : ℚ :=
  a.x*(b.y*c.z-b.z*c.y)-a.y*(b.x*c.z-b.z*c.x)+a.z*(b.x*c.y-b.y*c.x)

/-- Exact determinant of the signed facet-normal rows. Primitive
normalization and lattice-index interpretation remain separate. -/
theorem carry_facet_normal_determinant (alpha p c K s0 s1 s2 : ℚ) :
    carryDet3 ⟨s0,0,0⟩ ⟨s1*alpha,-s1*p,0⟩ ⟨s2*c,0,-s2*K⟩ = s0*s1*s2*p*K := by
  dsimp [carryDet3]
  ring

/-- Under K=p*q, these are the primitive-direction candidates for the
primal cone. Their determinant is K, not the normal determinant p*K. -/
theorem carry_primal_direction_determinant (alpha p q c K : ℚ) (h : K = p*q) :
    carryDet3 ⟨K,alpha*q,c⟩ ⟨0,1,0⟩ ⟨0,0,1⟩ = K ∧
      alpha*K-p*(alpha*q) = 0 ∧ c*K-K*c = 0 := by
  dsimp [carryDet3]
  rw [h]
  constructor
  · ring
  constructor <;> ring

#print axioms integer_half_expanded_band
#print axioms integer_half_expanded_width
#print axioms integer_half_expanded_empty
#print axioms odd_carry_half_expanded_iff
#print axioms carry_corner_in_box
#print axioms carry_corner_injective
#print axioms carry_corner_exposed
#print axioms carry_interval_normal_iff
#print axioms carry_box_normal_iff
#print axioms carry_band_right_inverse
#print axioms carry_band_left_inverse
#print axioms carry_polytope_vertex_in
#print axioms carry_polytope_vertex_exposed
#print axioms carry_dot_transport
#print axioms carry_polytope_normal_iff
#print axioms carry_normal_reconstruction
#print axioms carry_facet_normal_determinant
#print axioms carry_primal_direction_determinant

end SemiprimeDiscussion
