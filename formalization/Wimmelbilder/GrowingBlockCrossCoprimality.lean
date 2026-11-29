import Mathlib.Data.Int.GCD
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Literal cross-edge Bezout certificates and the resulting star support.
The standard IsCoprime library is not imported: its defining existential
is used directly, followed by the actual integer gcd consequence. -/

/-- The two displayed coefficients are an actual Bezout certificate for
the two disjoint edges. No edge-coprimality conclusion is a premise. -/
theorem growing_block_cross_bezout {R : Type*} [CommRing R]
    (di dh qj ql G z s t : R)
    (hbase : s * di + t * dh = 1)
    (hG : G = (ql * di - qj * dh) * z) :
    (-s - z * ql * (s * qj + t * ql)) * (G * qj - di) +
      (-t + z * qj * (s * qj + t * ql)) * (G * ql - dh) = 1 := by
  calc
    _ = s * di + t * dh +
        ((ql * di - qj * dh) * z - G) * (s * qj + t * ql) := by ring
    _ = 1 := by rw [hG, sub_self, zero_mul, add_zero, hbase]

/-- The literal IsCoprime existential is derived from base coprimality
and the acquired common-multiple condition. -/
theorem growing_block_cross_coprime {R : Type*} [CommRing R]
    (di dh qj ql G : R)
    (hbase : ∃ s t : R, s * di + t * dh = 1)
    (hdiv : ql * di - qj * dh ∣ G) :
    ∃ a b : R, a * (G * qj - di) + b * (G * ql - dh) = 1 := by
  obtain ⟨s, t, hst⟩ := hbase
  obtain ⟨z, hz⟩ := hdiv
  exact ⟨-s - z * ql * (s * qj + t * ql),
    -t + z * qj * (s * qj + t * ql),
    growing_block_cross_bezout di dh qj ql G z s t hst hz⟩

/-- Computed integer extended-gcd coefficients supply the base witnesses;
the derived edge witnesses force the actual edge gcd to be one. -/
theorem growing_block_cross_gcd (di dh qj ql G : ℤ)
    (hbase : Int.gcd di dh = 1)
    (hdiv : ql * di - qj * dh ∣ G) :
    Int.gcd (G * qj - di) (G * ql - dh) = 1 := by
  have hb := Int.gcd_eq_gcd_ab di dh
  rw [hbase, Int.natCast_one] at hb
  have hbez : ∃ s t : ℤ, s * di + t * dh = 1 := by
    refine ⟨Int.gcdA di dh, Int.gcdB di dh, ?_⟩
    calc
      _ = di * Int.gcdA di dh + dh * Int.gcdB di dh := by ring
      _ = 1 := hb.symm
  obtain ⟨a, b, hab⟩ := growing_block_cross_coprime di dh qj ql G hbez hdiv
  apply Int.gcd_eq_one_iff.mpr
  intro v hv1 hv2
  obtain ⟨r, hr⟩ := hv1
  obtain ⟨s, hs⟩ := hv2
  refine ⟨a * r + b * s, ?_⟩
  calc
    1 = a * (G * qj - di) + b * (G * ql - dh) := hab.symm
    _ = v * (a * r + b * s) := by rw [hr, hs]; ring

/-- Any nonempty bipartite relation with no two disjoint edges is contained
in one row or one column. The endpoints need not form finite types. -/
theorem growing_block_edge_star {I J : Type*} (edge : I → J → Prop)
    (hne : ∃ i j, edge i j)
    (hshare : ∀ i j h l, edge i j → edge h l → i = h ∨ j = l) :
    (∃ i, ∀ h l, edge h l → h = i) ∨
      (∃ j, ∀ h l, edge h l → l = j) := by
  classical
  obtain ⟨i0, j0, h0⟩ := hne
  by_cases hrow : ∀ i j, edge i j → i = i0
  · exact Or.inl ⟨i0, hrow⟩
  · have hex : ∃ i j, edge i j ∧ i ≠ i0 := by
      by_contra hn
      apply hrow
      intro i j hij
      by_contra hi
      exact hn ⟨i, j, hij, hi⟩
    obtain ⟨i1, j1, h1, hi1⟩ := hex
    have hj1 : j1 = j0 := (hshare i1 j1 i0 j0 h1 h0).resolve_left hi1
    refine Or.inr ⟨j0, ?_⟩
    intro i j hij
    by_cases hi : i = i0
    · have hi' : i ≠ i1 := by
        intro he
        exact hi1 (he.symm.trans hi)
      exact ((hshare i j i1 j1 hij h1).resolve_left hi').trans hj1
    · exact (hshare i j i0 j0 hij h0).resolve_left hi

/-- For the actual integer array, every nonunit common-divisor support
is a star. In particular this applies to any prime support, without
requiring that the prime factors have been computed. -/
theorem growing_block_divisor_star {I J : Type*}
    (d : I → ℤ) (q : J → ℤ) (G v : ℤ)
    (hbase : ∀ i h, i ≠ h → Int.gcd (d i) (d h) = 1)
    (hdiv : ∀ i h j l, i ≠ h → j ≠ l →
      q l * d i - q j * d h ∣ G)
    (hv : ¬v ∣ 1)
    (hne : ∃ i j, v ∣ G * q j - d i) :
    (∃ i, ∀ h l, v ∣ G * q l - d h → h = i) ∨
      (∃ j, ∀ h l, v ∣ G * q l - d h → l = j) := by
  apply growing_block_edge_star (fun i j => v ∣ G * q j - d i) hne
  intro i j h l hij hhl
  by_cases hi : i = h
  · exact Or.inl hi
  by_cases hj : j = l
  · exact Or.inr hj
  exfalso
  apply hv
  exact (Int.gcd_eq_one_iff.mp
    (growing_block_cross_gcd (d i) (d h) (q j) (q l) G
      (hbase i h hi) (hdiv i h j l hi hj))) v hij hhl

#print axioms growing_block_cross_bezout
#print axioms growing_block_cross_coprime
#print axioms growing_block_cross_gcd
#print axioms growing_block_edge_star
#print axioms growing_block_divisor_star

end SemiprimeDiscussion
