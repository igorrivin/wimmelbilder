import Wimmelbilder.Collars.EndpointTangentCollars

namespace SemiprimeDiscussion

set_option autoImplicit false

def indexedCollarLeft (A K d : ℚ) : ℚ := A * d / K

def indexedCollarRight (A K d : ℚ) : ℚ := A * (d + 1) / K

def indexedCollarMidpoint (A K d : ℚ) : ℚ :=
  (indexedCollarLeft A K d + indexedCollarRight A K d) / 2

def indexedCollarE (N A K d P : ℚ) : ℚ :=
  N * K * (A * (2 * d + 1) - K * P)

def indexedCollarF (A d Q : ℚ) : ℚ := A ^ 2 * d * (d + 1) * Q

/-- The original midpoint-tangent collar, with half-open source ownership. -/
def indexedMidpointCollar (N A K d P Q : ℚ) : Prop :=
  indexedCollarLeft A K d ≤ P ∧ P < indexedCollarRight A K d ∧
    endpointTangent N (indexedCollarMidpoint A K d) P ≤ Q ∧
    Q ≤ endpointSecant N (indexedCollarLeft A K d) (indexedCollarRight A K d) P

theorem indexed_collar_tangent_formula (N A K d P : ℚ)
    (hA : 0 < A) (hK : 0 < K) (hd : 0 < d) :
    endpointTangent N (indexedCollarMidpoint A K d) P =
      4 * indexedCollarE N A K d P / (A ^ 2 * (2 * d + 1) ^ 2) := by
  have hA0 := ne_of_gt hA
  have hK0 := ne_of_gt hK
  have hd0 : 2 * d + 1 ≠ 0 := ne_of_gt (by linarith : 0 < 2 * d + 1)
  have hsum : A * d + A * (d + 1) ≠ 0 := by
    have : 0 < A * d + A * (d + 1) := by positivity
    exact ne_of_gt this
  unfold endpointTangent indexedCollarMidpoint indexedCollarLeft indexedCollarRight indexedCollarE
  field_simp
  ring

theorem indexed_collar_secant_formula (N A K d P : ℚ)
    (hA : 0 < A) (hK : 0 < K) (hd : 0 < d) :
    endpointSecant N (indexedCollarLeft A K d) (indexedCollarRight A K d) P =
      indexedCollarE N A K d P / (A ^ 2 * d * (d + 1)) := by
  have hA0 := ne_of_gt hA
  have hK0 := ne_of_gt hK
  have hd0 := ne_of_gt hd
  have hd1 : d + 1 ≠ 0 := ne_of_gt (by linarith : 0 < d + 1)
  unfold endpointSecant indexedCollarLeft indexedCollarRight indexedCollarE
  field_simp
  ring

theorem indexed_collar_source_iff (A K d P : ℚ) (hK : 0 < K) :
    (indexedCollarLeft A K d ≤ P ∧ P < indexedCollarRight A K d) ↔
      A * d ≤ K * P ∧ K * P < A * (d + 1) := by
  unfold indexedCollarLeft indexedCollarRight
  rw [div_le_iff₀ hK, lt_div_iff₀ hK]
  simp only [mul_comm P K]

/-- Clearing the two actual boundary denominators gives one shared slack. -/
theorem indexed_collar_vertical_iff (N A K d P Q : ℚ)
    (hA : 0 < A) (hK : 0 < K) (hd : 0 < d) :
    (endpointTangent N (indexedCollarMidpoint A K d) P ≤ Q ∧
      Q ≤ endpointSecant N (indexedCollarLeft A K d) (indexedCollarRight A K d) P) ↔
      0 ≤ 4 * (indexedCollarE N A K d P - indexedCollarF A d Q) ∧
        4 * (indexedCollarE N A K d P - indexedCollarF A d Q) ≤ A ^ 2 * Q := by
  rw [indexed_collar_tangent_formula N A K d P hA hK hd,
    indexed_collar_secant_formula N A K d P hA hK hd]
  have hdenL : 0 < A ^ 2 * (2 * d + 1) ^ 2 := by positivity
  have hdenU : 0 < A ^ 2 * d * (d + 1) := by positivity
  rw [div_le_iff₀ hdenL, le_div_iff₀ hdenU]
  unfold indexedCollarF
  constructor <;> rintro ⟨hlo, hhi⟩ <;> constructor <;> nlinarith

theorem indexed_midpoint_collar_iff (N A K d P Q : ℚ)
    (hA : 0 < A) (hK : 0 < K) (hd : 0 < d) :
    indexedMidpointCollar N A K d P Q ↔
      (A * d ≤ K * P ∧ K * P < A * (d + 1)) ∧
      (0 ≤ 4 * (indexedCollarE N A K d P - indexedCollarF A d Q) ∧
        4 * (indexedCollarE N A K d P - indexedCollarF A d Q) ≤ A ^ 2 * Q) := by
  change (_ ∧ _ ∧ _ ∧ _) ↔ _
  rw [← and_assoc, indexed_collar_source_iff A K d P hK,
    indexed_collar_vertical_iff N A K d P Q hA hK hd]

/-- At the aligned fine index the same actual slack factors by the product defect.
This is a polynomial identity and does not require positive or nonzero inputs. -/
theorem indexed_collar_aligned_slack (N A t P Q : ℚ) :
    indexedCollarE N A (A * t) (t * P) P - indexedCollarF A (t * P) Q =
      (A * t) * ((A * t) * P + A) * (N - P * Q) := by
  unfold indexedCollarE indexedCollarF
  ring

#print axioms indexed_collar_tangent_formula
#print axioms indexed_collar_secant_formula
#print axioms indexed_collar_source_iff
#print axioms indexed_collar_vertical_iff
#print axioms indexed_midpoint_collar_iff
#print axioms indexed_collar_aligned_slack

end SemiprimeDiscussion
