import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Algebra and finite energy for the balanced prime-coordinate source.
The arbitrary weights include the split signature with equally many
positive and negative parameter coordinates. All displayed inverses
are supplied by actual multiplicative identities. No prime-frequency
or complete factoring-complexity claim is asserted by this module. -/

section Chart

variable {I R : Type*} [Fintype I] [CommRing R]

def splitSphereQuadratic (w x : I → R) : R := ∑ i, w i * x i ^ 2

theorem split_sphere_quadratic_scale (w x : I → R) (c : R) :
    splitSphereQuadratic w (fun i => c * x i) = c ^ 2 * splitSphereQuadratic w x := by
  unfold splitSphereQuadratic
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Literal weighted stereographic equation, valid also over rings
with zero divisors when the displayed denominator is a unit. -/
theorem split_sphere_parameter_equation (w u : I → R) (z : R)
    (hz : (1 + splitSphereQuadratic w u) * z = 1) :
    ((1 - splitSphereQuadratic w u) * z) ^ 2 +
      splitSphereQuadratic w (fun i => 2 * u i * z) = 1 := by
  have hq : splitSphereQuadratic w (fun i => 2 * u i * z) =
      (2 * z) ^ 2 * splitSphereQuadratic w u := by
    convert split_sphere_quadratic_scale w u (2 * z) using 1
    congr 1
    funext i
    ring
  rw [hq]
  calc
    ((1 - splitSphereQuadratic w u) * z) ^ 2 +
        (2 * z) ^ 2 * splitSphereQuadratic w u =
        ((1 + splitSphereQuadratic w u) * z) ^ 2 := by ring
    _ = 1 := by rw [hz]; ring

/-- The square-only chart gate supplies the required inverse at every
choice of the first saved root, not only at one selected sign. -/
theorem split_sphere_square_gate_inverse (x r v : R)
    (hx : x ^ 2 = r) (hv : (r - 1) * v = 1) :
    (1 + x) * ((x - 1) * v) = 1 := by
  calc
    (1 + x) * ((x - 1) * v) = (x ^ 2 - 1) * v := by ring
    _ = 1 := by rw [hx, hv]

/-- Every weighted sphere point with the actual chart and two inverses
reconstructs its parameters and both sets of coordinates. -/
theorem split_sphere_point_reconstruction (w x : I → R)
    (x0 j twoi : R) (hc : x0 ^ 2 + splitSphereQuadratic w x = 1)
    (hj : (1 + x0) * j = 1) (htwo : (2 : R) * twoi = 1) :
    (1 + splitSphereQuadratic w (fun i => x i * j)) * ((1 + x0) * twoi) = 1 ∧
      (1 - splitSphereQuadratic w (fun i => x i * j)) * ((1 + x0) * twoi) = x0 ∧
      ∀ i, 2 * (x i * j) * ((1 + x0) * twoi) = x i := by
  have hfactor : splitSphereQuadratic w x = (1 - x0) * (1 + x0) := by
    linear_combination hc
  have hcancel : splitSphereQuadratic w x * j = 1 - x0 := by
    calc
      splitSphereQuadratic w x * j = (1 - x0) * ((1 + x0) * j) := by
        rw [hfactor]
        ring
      _ = 1 - x0 := by rw [hj, mul_one]
  have hq : splitSphereQuadratic w (fun i => x i * j) =
      splitSphereQuadratic w x * j ^ 2 := by
    convert split_sphere_quadratic_scale w x j using 1 <;> try ring
    congr 1
    funext i
    ring
  refine ⟨?_, ?_, ?_⟩
  · rw [hq]
    calc
      (1 + splitSphereQuadratic w x * j ^ 2) * ((1 + x0) * twoi) =
          ((1 + x0) + (splitSphereQuadratic w x * j) * ((1 + x0) * j)) * twoi := by ring
      _ = 1 := by rw [hj, mul_one, hcancel]; convert htwo using 1; ring
  · rw [hq]
    calc
      (1 - splitSphereQuadratic w x * j ^ 2) * ((1 + x0) * twoi) =
          ((1 + x0) - (splitSphereQuadratic w x * j) * ((1 + x0) * j)) * twoi := by ring
      _ = x0 * (2 * twoi) := by rw [hj, mul_one, hcancel]; ring
      _ = x0 := by rw [htwo, mul_one]
  · intro i
    calc
      2 * (x i * j) * ((1 + x0) * twoi) =
          x i * ((1 + x0) * j) * (2 * twoi) := by ring
      _ = x i := by rw [hj, htwo, mul_one, mul_one]

/-- Conversely the chart coordinates recover every original parameter
with a derived inverse of one plus the first coordinate. -/
theorem split_sphere_parameter_recovery (w u : I → R) (z twoi : R)
    (hz : (1 + splitSphereQuadratic w u) * z = 1)
    (htwo : (2 : R) * twoi = 1) :
    (1 + (1 - splitSphereQuadratic w u) * z) *
        ((1 + splitSphereQuadratic w u) * twoi) = 1 ∧
      ∀ i, (2 * u i * z) * ((1 + splitSphereQuadratic w u) * twoi) = u i := by
  have he : 1 + (1 - splitSphereQuadratic w u) * z = 2 * z := by
    calc
      1 + (1 - splitSphereQuadratic w u) * z =
          2 * z + (1 - (1 + splitSphereQuadratic w u) * z) := by ring
      _ = 2 * z := by rw [hz]; ring
  constructor
  · rw [he]
    calc
      2 * z * ((1 + splitSphereQuadratic w u) * twoi) =
          ((1 + splitSphereQuadratic w u) * z) * (2 * twoi) := by ring
      _ = 1 := by rw [hz, htwo, mul_one]
  · intro i
    calc
      (2 * u i * z) * ((1 + splitSphereQuadratic w u) * twoi) =
          u i * ((1 + splitSphereQuadratic w u) * z) * (2 * twoi) := by ring
      _ = u i := by rw [hz, htwo, mul_one, mul_one]

/-- The quadric equation depends only on the published squares. -/
theorem split_sphere_root_square_compatibility (w r x : I → R) (r0 x0 : R)
    (hx0 : x0 ^ 2 = r0) (hx : ∀ i, x i ^ 2 = r i)
    (hr : r0 + ∑ i, w i * r i = 1) :
    x0 ^ 2 + splitSphereQuadratic w x = 1 := by
  unfold splitSphereQuadratic
  simp_rw [hx0, hx]
  exact hr

/-- An exact balanced integer-label equation, transported through an
actual denominator inverse, gives the public split-sphere equation. -/
theorem split_sphere_label_compatibility (w u : I → R) (u0 v z : R)
    (hsum : u0 + ∑ i, w i * u i = v) (hv : v * z = 1) :
    u0 * z + ∑ i, w i * (u i * z) = 1 := by
  calc
    u0 * z + ∑ i, w i * (u i * z) =
        (u0 + ∑ i, w i * u i) * z := by
          rw [add_mul, Finset.sum_mul]
          congr 1
          apply Finset.sum_congr rfl
          intro i _
          ring
    _ = 1 := by rw [hsum, hv]

end Chart

/-- A congruence lifts to equality only with an actual zero-carry bound.
For longer balanced sums that bound is not automatic. -/
theorem split_sphere_zero_carry (N a b : ℤ) (hd : N ∣ a - b)
    (hsmall : (a - b).natAbs < N.natAbs) : a = b :=
  sub_eq_zero.mp (Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hd hsmall)

/-- Literal finite additive energy: no independence or uniform-fiber
assumption is supplied. This is the finite-color Cauchy--Schwarz proof. -/
theorem split_sphere_finite_energy {X C : Type*}
    [Fintype X] [Fintype C] [DecidableEq C] (c : X → C) :
    Fintype.card X ^ 2 ≤ Fintype.card C *
      (Finset.univ.filter fun u : X × X => c u.1 = c u.2).card := by
  classical
  let a (g : C) := (Finset.univ.filter fun u : X => c u = g).card
  have ha : (∑ g : C, a g) = Fintype.card X := by
    simpa [a] using Finset.sum_card_fiberwise_eq_card_filter
      (Finset.univ : Finset X) Finset.univ c
  have hp : (Finset.univ.filter fun u : X × X => c u.1 = c u.2).card =
      ∑ g : C, a g ^ 2 := by
    have hs (u : X × X) :
        (if c u.1 = c u.2 then 1 else 0 : ℕ) =
          ∑ g : C, (if c u.1 = g then 1 else 0) *
            (if c u.2 = g then 1 else 0) := by simp [eq_comm]
    simp_rw [Finset.card_filter, hs]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro g _
    rw [Fintype.sum_prod_type]
    simp only [a, Finset.card_filter, pow_two, Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_comm
  have hc := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _g : C => (1 : ℕ)) a
  simpa [ha, ← hp] using hc

abbrev SplitSphereWord (h : ℕ) (A : Finset ℤ) := Fin h → {a : ℤ // a ∈ A}

noncomputable def splitSphereWordSums (h : ℕ) (A : Finset ℤ) : Finset ℤ := by
  classical
  exact (Finset.univ : Finset (SplitSphereWord h A)).image (fun v => ∑ i, (v i : ℤ))

noncomputable def splitSphereBalancedPairs (h : ℕ) (A : Finset ℤ) :
    Finset (SplitSphereWord h A × SplitSphereWord h A) := by
  classical
  exact Finset.univ.filter (fun v => (∑ i, (v.1 i : ℤ)) = ∑ i, (v.2 i : ℤ))

/-- The actual h-fold additive energy of any finite integer set. The
ordinary source proof bounds the number of possible sums by h*N. -/
theorem split_sphere_additive_energy (h : ℕ) (A : Finset ℤ) :
    A.card ^ (2 * h) ≤ (splitSphereWordSums h A).card *
      (splitSphereBalancedPairs h A).card := by
  classical
  let c (v : SplitSphereWord h A) : {s : ℤ // s ∈ splitSphereWordSums h A} :=
    ⟨∑ i, (v i : ℤ), Finset.mem_image.mpr ⟨v, Finset.mem_univ v, rfl⟩⟩
  have he := split_sphere_finite_energy c
  have hp : (Finset.univ.filter fun u : SplitSphereWord h A × SplitSphereWord h A =>
      c u.1 = c u.2) = splitSphereBalancedPairs h A := by
    ext u
    simp [splitSphereBalancedPairs, c, Subtype.ext_iff]
  rw [hp] at he
  simpa only [SplitSphereWord, Fintype.card_fun, Fintype.card_fin,
    Fintype.card_coe, ← pow_mul, Nat.mul_comm] using he

#print axioms split_sphere_parameter_equation
#print axioms split_sphere_square_gate_inverse
#print axioms split_sphere_point_reconstruction
#print axioms split_sphere_parameter_recovery
#print axioms split_sphere_root_square_compatibility
#print axioms split_sphere_label_compatibility
#print axioms split_sphere_zero_carry
#print axioms split_sphere_finite_energy
#print axioms split_sphere_additive_energy

end SemiprimeDiscussion
