import Wimmelbilder.ConicCubicSource

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Three public square corrections make one common additive update.
These identities hold over every commutative ring with the displayed
denominator inverse. They assert neither a sampling law nor a useful
relation frequency. Unit correction factors are required separately
when transporting full square-root fibers. -/

def jointFeedbackDen {R : Type*} [CommRing R] (a b c : R) : R :=
  4 * (a + b + c) * (a * b * c) - (a * b + a * c + b * c) ^ 2

def jointFeedbackNum {R : Type*} [CommRing R] (a b c : R) : R :=
  a ^ 2 * (b - c) ^ 2 + 2 * a * b * c * (b + c) - 3 * b ^ 2 * c ^ 2

def jointFeedbackShift {R : Type*} [CommRing R] (a b c : R) : R :=
  8 * (a * b * c) * ((a * b + a * c + b * c) ^ 3 -
    4 * (a + b + c) * (a * b + a * c + b * c) * (a * b * c) +
    8 * (a * b * c) ^ 2)

/-- The three literal square corrections have a shared translation.
No desired equality is taken as a premise: only the acquired inverse
of their explicitly given common denominator is supplied. -/
theorem joint_square_feedback_translation {R : Type*} [CommRing R]
    (a b c z : R) (hz : jointFeedbackDen a b c * z = 1) :
    a * (jointFeedbackNum a b c * z) ^ 2 =
        a + jointFeedbackShift a b c * z ^ 2 ∧
      b * (jointFeedbackNum b a c * z) ^ 2 =
        b + jointFeedbackShift a b c * z ^ 2 ∧
      c * (jointFeedbackNum c a b * z) ^ 2 =
        c + jointFeedbackShift a b c * z ^ 2 := by
  have hbase : ∀ x y w : R,
      x * jointFeedbackNum x y w ^ 2 =
        x * jointFeedbackDen x y w ^ 2 + jointFeedbackShift x y w := by
    intro x y w
    dsimp [jointFeedbackNum, jointFeedbackDen, jointFeedbackShift]
    ring
  have hfirst : ∀ x y w : R, jointFeedbackDen x y w * z = 1 →
      x * (jointFeedbackNum x y w * z) ^ 2 =
        x + jointFeedbackShift x y w * z ^ 2 := by
    intro x y w hinv
    calc
      x * (jointFeedbackNum x y w * z) ^ 2 =
          (x * jointFeedbackNum x y w ^ 2) * z ^ 2 := by ring
      _ = (x * jointFeedbackDen x y w ^ 2 +
          jointFeedbackShift x y w) * z ^ 2 := by rw [hbase]
      _ = x * (jointFeedbackDen x y w * z) ^ 2 +
          jointFeedbackShift x y w * z ^ 2 := by ring
      _ = x + jointFeedbackShift x y w * z ^ 2 := by rw [hinv]; ring
  have hd1 : jointFeedbackDen b a c = jointFeedbackDen a b c := by
    dsimp [jointFeedbackDen]; ring
  have hd2 : jointFeedbackDen c a b = jointFeedbackDen a b c := by
    dsimp [jointFeedbackDen]; ring
  have hs1 : jointFeedbackShift b a c = jointFeedbackShift a b c := by
    dsimp [jointFeedbackShift]; ring
  have hs2 : jointFeedbackShift c a b = jointFeedbackShift a b c := by
    dsimp [jointFeedbackShift]; ring
  refine ⟨hfirst a b c hz, ?_, ?_⟩
  · simpa only [hs1] using hfirst b a c (by rw [hd1]; exact hz)
  · simpa only [hs2] using hfirst c a b (by rw [hd2]; exact hz)

/-- Every pairwise difference is retained by the shared update. -/
theorem joint_square_feedback_differences {R : Type*} [CommRing R]
    (a b c z : R) (hz : jointFeedbackDen a b c * z = 1) :
    b * (jointFeedbackNum b a c * z) ^ 2 -
        a * (jointFeedbackNum a b c * z) ^ 2 = b - a ∧
      c * (jointFeedbackNum c a b * z) ^ 2 -
        a * (jointFeedbackNum a b c * z) ^ 2 = c - a := by
  obtain ⟨ha, hb, hc⟩ := joint_square_feedback_translation a b c z hz
  rw [ha, hb, hc]
  constructor <;> ring

#print axioms joint_square_feedback_translation
#print axioms joint_square_feedback_differences

end SemiprimeDiscussion
