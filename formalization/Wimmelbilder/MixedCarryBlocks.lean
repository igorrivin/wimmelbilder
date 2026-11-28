import Wimmelbilder.RepeatedTripleCarry

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Exact odd-index transport through one arbitrary odd translation between
two actual scale-three carry paths. All remainders and quotients below are
integer Euclidean operations. No generating-function identity is assumed. -/

theorem odd_twice_half_offset (s : ℤ) (hs : Odd s) :
    s = 2 * ((s - 1) / 2) + 1 := by
  obtain ⟨a, ha⟩ := hs
  omega

theorem odd_index_doubled_remainder (H z : ℤ) (hH : 0 < H) :
    (2*z+1) % (2*H) = 2*(z%H)+1 := by
  have hn := Int.emod_nonneg z (ne_of_gt hH)
  have hu := Int.emod_lt_of_pos z hH
  have hd := Int.emod_add_mul_ediv z H
  have he : 2*z+1 = (2*(z%H)+1)+(2*H)*(z/H) := by nlinarith
  rw [he, Int.add_mul_emod_self_left]
  exact Int.emod_eq_of_lt (by omega) (by omega)

theorem odd_scale_index_remainder (H s v : ℤ) (hH : 0 < H) (hs : Odd s) :
    (s*(2*v+1)) % (2*H) = 2*((s*v+(s-1)/2)%H)+1 := by
  have hh := odd_twice_half_offset s hs
  have he : s*(2*v+1) = 2*(s*v+(s-1)/2)+1 := by nlinarith
  rw [he]
  exact odd_index_doubled_remainder H (s*v+(s-1)/2) hH

/-- The physical odd-residue map and its canonical odd-index affine map
are equal, including signed scales and noncanonical input indices. -/
theorem odd_scale_index_translation (H s v : ℤ) (hH : 0 < H) (hs : Odd s) :
    ((s*(2*v+1)) % (2*H)-1)/2 = (s*v+(s-1)/2)%H := by
  rw [odd_scale_index_remainder H s v hH hs]
  omega

def tripleCarryIndexOffset (H : ℤ) (m : ℕ) : ℤ :=
  (1-H) * (((3 : ℤ)^m-1)/2)

theorem triple_carry_index_offset_double (H : ℤ) (m : ℕ) :
    2*tripleCarryIndexOffset H m = (1-H)*((3 : ℤ)^m-1) := by
  have ho : Odd ((3 : ℤ)^m) := (show Odd (3 : ℤ) by decide).pow
  have he := odd_twice_half_offset ((3 : ℤ)^m) ho
  have hm := congrArg (fun z : ℤ => (1-H)*z) he
  unfold tripleCarryIndexOffset
  nlinarith [hm]

/-- This affine endpoint is derived from the actual recursively gated
modular path in RepeatedTripleCarry. -/
theorem triple_carry_end_odd_index (H : ℤ) (m : ℕ) (u : ℤ)
    (hp : tripleCarryPath (2*H) m (2*u+1)) :
    tripleCarryEnd (2*H) m (2*u+1) =
      2*((3 : ℤ)^m*u+tripleCarryIndexOffset H m)+1 := by
  have he := triple_carry_end_centered (2*H) m (2*u+1) hp
  have hd := triple_carry_index_offset_double H m
  nlinarith [he, hd]

def mixedCarryNumerator (H s : ℤ) (m : ℕ) (u : ℤ) : ℤ :=
  s*(3 : ℤ)^m*u+s*tripleCarryIndexOffset H m+(s-1)/2

theorem mixed_carry_middle_remainder (H s : ℤ) (hH : 0 < H)
    (hs : Odd s) (m : ℕ) (u : ℤ)
    (hp : tripleCarryPath (2*H) m (2*u+1)) :
    (s*tripleCarryEnd (2*H) m (2*u+1)) % (2*H) =
      2*(mixedCarryNumerator H s m u % H)+1 := by
  rw [triple_carry_end_odd_index H m u hp,
    odd_scale_index_remainder H s _ hH hs]
  congr 2
  unfold mixedCarryNumerator
  ring

/-- The second actual carry path becomes one centered band in the
intermediate canonical index. No earlier gate is discarded. -/
theorem mixed_carry_second_path_iff (H s : ℤ) (hH : 0 < H)
    (hs : Odd s) (m n : ℕ) (u : ℤ)
    (hp : tripleCarryPath (2*H) m (2*u+1)) :
    tripleCarryPath (2*H) n
        ((s*tripleCarryEnd (2*H) m (2*u+1)) % (2*H)) ↔
      -H ≤ (3 : ℤ)^n*(2*(mixedCarryNumerator H s m u % H)+1-H) ∧
        (3 : ℤ)^n*(2*(mixedCarryNumerator H s m u % H)+1-H) < H := by
  rw [mixed_carry_middle_remainder H s hH hs m u hp,
    triple_carry_path_doubled_center H hH]

/-- A raw modular band and the intermediate modular band have an exact
two-quotient encoding, including signed offsets and slopes. -/
theorem mixed_carry_two_band_iff
    (H p alpha beta s u L U lo hi : ℤ) (m : ℕ)
    (hL : 0 ≤ L) (hU : U ≤ p) (hlo : 0 ≤ lo) (hhi : hi ≤ H) :
    ((L ≤ (alpha*u+beta)%p ∧ (alpha*u+beta)%p < U) ∧
      (lo ≤ mixedCarryNumerator H s m u % H ∧
        mixedCarryNumerator H s m u % H < hi)) ↔
      ∃ t q : ℤ,
        (L ≤ alpha*u+beta-p*t ∧ alpha*u+beta-p*t < U) ∧
        (lo ≤ mixedCarryNumerator H s m u-H*q ∧
          mixedCarryNumerator H s m u-H*q < hi) := by
  rw [modular_interval_iff_band (alpha*u+beta) p L U hL hU,
    modular_interval_iff_band (mixedCarryNumerator H s m u) H lo hi hlo hhi]
  constructor
  · rintro ⟨⟨t, ht⟩, ⟨q, hq⟩⟩
    exact ⟨t, q, ht, hq⟩
  · rintro ⟨t, q, ht, hq⟩
    exact ⟨⟨t, ht⟩, ⟨q, hq⟩⟩

theorem mixed_carry_two_quotients_unique
    (H p alpha beta s u L U lo hi t₁ t₂ q₁ q₂ : ℤ) (m : ℕ)
    (hH : 0 < H) (hp : 0 < p)
    (hL : 0 ≤ L) (hU : U ≤ p) (hlo : 0 ≤ lo) (hhi : hi ≤ H)
    (ht₁ : L ≤ alpha*u+beta-p*t₁ ∧ alpha*u+beta-p*t₁ < U)
    (ht₂ : L ≤ alpha*u+beta-p*t₂ ∧ alpha*u+beta-p*t₂ < U)
    (hq₁ : lo ≤ mixedCarryNumerator H s m u-H*q₁ ∧
      mixedCarryNumerator H s m u-H*q₁ < hi)
    (hq₂ : lo ≤ mixedCarryNumerator H s m u-H*q₂ ∧
      mixedCarryNumerator H s m u-H*q₂ < hi) :
    t₁=t₂ ∧ q₁=q₂ := by
  exact ⟨band_quotient_unique p (alpha*u+beta) L U t₁ t₂ hp
      (by omega) ht₁.1 ht₁.2 ht₂.1 ht₂.2,
    band_quotient_unique H (mixedCarryNumerator H s m u) lo hi q₁ q₂ hH
      (by omega) hq₁.1 hq₁.2 hq₂.1 hq₂.2⟩

theorem mixed_carry_canonical_quotient (H s : ℤ) (m : ℕ) (u q : ℤ)
    (hH : 0 < H)
    (hq : 0 ≤ mixedCarryNumerator H s m u-H*q ∧
      mixedCarryNumerator H s m u-H*q < H) :
    q = mixedCarryNumerator H s m u/H ∧
      mixedCarryNumerator H s m u%H = mixedCarryNumerator H s m u-H*q := by
  have he : mixedCarryNumerator H s m u/H = q :=
    (Int.ediv_eq_iff_of_pos hH).mpr (by constructor <;> nlinarith [hq.1, hq.2])
  have hd := Int.emod_add_mul_ediv (mixedCarryNumerator H s m u) H
  constructor
  · exact he.symm
  · rw [he] at hd
    nlinarith [hd]

def mixedCarryOutputIndex (H s : ℤ) (m n : ℕ) (u q : ℤ) : ℤ :=
  (3 : ℤ)^n*s*(3 : ℤ)^m*u-(3 : ℤ)^n*H*q+
    (3 : ℤ)^n*(s*tripleCarryIndexOffset H m+(s-1)/2)+
    tripleCarryIndexOffset H n

/-- The final affine output is proved for the actual two gated paths and
the actual intermediate modular translation. -/
theorem mixed_carry_actual_output (H s : ℤ) (hH : 0 < H) (hs : Odd s)
    (m n : ℕ) (u q : ℤ)
    (hp : tripleCarryPath (2*H) m (2*u+1))
    (hn : tripleCarryPath (2*H) n
      ((s*tripleCarryEnd (2*H) m (2*u+1)) % (2*H)))
    (hq : 0 ≤ mixedCarryNumerator H s m u-H*q ∧
      mixedCarryNumerator H s m u-H*q < H) :
    tripleCarryEnd (2*H) n
        ((s*tripleCarryEnd (2*H) m (2*u+1)) % (2*H)) =
      2*mixedCarryOutputIndex H s m n u q+1 := by
  have he := mixed_carry_middle_remainder H s hH hs m u hp
  rw [he] at hn ⊢
  rw [triple_carry_end_odd_index H n _ hn,
    (mixed_carry_canonical_quotient H s m u q hH hq).2]
  unfold mixedCarryOutputIndex mixedCarryNumerator
  ring

theorem mixed_carry_output_index_range (H s : ℤ) (hH : 0 < H) (hs : Odd s)
    (m n : ℕ) (u q : ℤ)
    (hp : tripleCarryPath (2*H) m (2*u+1))
    (hn : tripleCarryPath (2*H) n
      ((s*tripleCarryEnd (2*H) m (2*u+1)) % (2*H)))
    (hq : 0 ≤ mixedCarryNumerator H s m u-H*q ∧
      mixedCarryNumerator H s m u-H*q < H) :
    0 ≤ mixedCarryOutputIndex H s m n u q ∧
      mixedCarryOutputIndex H s m n u q < H := by
  have hr := triple_carry_end_in_range (2*H) n _ hn
  rw [mixed_carry_actual_output H s hH hs m n u q hp hn hq] at hr
  omega

theorem mixed_carry_reflected_output (H s : ℤ) (m n : ℕ) (u q : ℤ) :
    2*H-(2*mixedCarryOutputIndex H s m n u q+1) =
      2*(H-1-mixedCarryOutputIndex H s m n u q)+1 := by ring

#print axioms odd_twice_half_offset
#print axioms odd_index_doubled_remainder
#print axioms odd_scale_index_remainder
#print axioms odd_scale_index_translation
#print axioms triple_carry_index_offset_double
#print axioms triple_carry_end_odd_index
#print axioms mixed_carry_middle_remainder
#print axioms mixed_carry_second_path_iff
#print axioms mixed_carry_two_band_iff
#print axioms mixed_carry_two_quotients_unique
#print axioms mixed_carry_canonical_quotient
#print axioms mixed_carry_actual_output
#print axioms mixed_carry_output_index_range
#print axioms mixed_carry_reflected_output

end SemiprimeDiscussion
