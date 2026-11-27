import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

/-! Pointwise Boolean case certificates and a strict quadratic consequence
    of one AND equation. Degree budgets, finite row-space saturation and
    arithmetic acquisition are ordinary statements outside this module. -/

/-- Two branch representations combine without multiplying their errors.
    This is the evaluation identity behind common-degree-row retention. -/
theorem common_case_row_lift (x q r0 r1 h0 h1 : ZMod 2)
    (hzero : q = r0+x*h0) (hone : q = r1+(x+1)*h1) :
    q = r0+x*(r0+r1) := by
  have hx := (by decide : ∀ x : ZMod 2, x=0 ∨ x=1) x
  rcases hx with rfl | rfl
  · simpa using hzero
  · have htwo : (2 : ZMod 2) = 0 := by decide
    have hq : q=r1 := by simpa [show (1 : ZMod 2)+1=0 by decide] using hone
    rw [hq]
    ring_nf
    simp [htwo]

/-- The same certificate in its symmetric selector form. The degree
    inclusion for a polynomial row space is a separate ordinary argument. -/
theorem common_case_row_selector (x q r0 r1 h0 h1 : ZMod 2)
    (hzero : q=r0+x*h0) (hone : q=r1+(x+1)*h1) :
    q=(1+x)*r0+x*r1 := by
  rw [common_case_row_lift x q r0 r1 h0 h1 hzero hone]
  ring

/-- In particular, retaining a common row is sound when each branch's
    original-row part vanishes on the same genuine assignment. -/
theorem common_case_row_sound (x q h0 h1 : ZMod 2)
    (hzero : q=x*h0) (hone : q=(x+1)*h1) : q=0 := by
  have h := common_case_row_lift x q 0 0 h0 h1 (by simpa using hzero)
    (by simpa using hone)
  simpa using h

/-- For g=xy+z, q=z+xz has inherited degree-two representations in
    both x-cases, with affine pin multipliers. -/
theorem and_output_case_certificates (x y z : ZMod 2) :
    z+x*z = (x*y+z)+x*(y+z) ∧ z+x*z = (x+1)*z := by
  have htwo : (2 : ZMod 2) = 0 := by decide
  constructor
  · ring_nf
    simp [htwo]
  · ring

/-- The common quadratic is an actual consequence of the AND equation. -/
theorem and_output_quadratic_consequence (x y z : ZMod 2)
    (hg : x*y+z=0) : z+x*z=0 := by
  have h := and_output_case_certificates x y z
  apply common_case_row_sound x (z+x*z) (y+z) z
  · simpa [hg] using h.1
  · exact h.2

/-- Symmetrically the AND output also forces the other input. -/
theorem and_output_other_quadratic_consequence (x y z : ZMod 2)
    (hg : x*y+z=0) : z+y*z=0 := by
  exact and_output_quadratic_consequence y x z (by simpa [mul_comm] using hg)

/-- No constant linear combination of the sole original quadratic
    equals the newly retained quadratic, even as a Boolean function. -/
theorem and_output_quadratic_not_original_span :
    ¬ ∃ c : ZMod 2, ∀ x y z : ZMod 2, z+x*z=c*(x*y+z) := by
  rintro ⟨c, hc⟩
  have h0 := hc 0 0 1
  have h1 := hc 1 0 1
  have hc1 : c=1 := by simpa using h0.symm
  rw [hc1] at h1
  norm_num at h1
  exact (by decide : (2 : ZMod 2) ≠ 1) h1

/-- The whole four-point AND solution set has no nonzero affine
    consequence. Thus any sound affine-only case pool on this gate
    returns no new affine equation, regardless of selector choice. -/
theorem and_no_nonzero_affine_consequence (c0 cx cy cz : ZMod 2)
    (h : ∀ x y : ZMod 2, c0+cx*x+cy*y+cz*(x*y)=0) :
    c0=0 ∧ cx=0 ∧ cy=0 ∧ cz=0 := by
  have h0 := h 0 0
  have hx := h 1 0
  have hy := h 0 1
  have hz := h 1 1
  simp only [mul_zero, add_zero] at h0
  subst c0
  simp only [zero_add, mul_one, mul_zero, add_zero] at hx hy hz
  subst cx
  subst cy
  simpa using hz

/-- Every multilinear quadratic vanishing on the AND truth table is a
    combination of its original equation and the two output implications.
    This supplies an exact local quadratic-completion certificate. -/
theorem and_quadratic_truth_table_completion
    (c0 cx cy cz cxy cxz cyz : ZMod 2)
    (h : ∀ x y : ZMod 2,
      c0+cx*x+cy*y+cz*(x*y)+cxy*x*y+cxz*x*(x*y)+cyz*y*(x*y)=0) :
    ∀ x y z : ZMod 2,
      c0+cx*x+cy*y+cz*z+cxy*x*y+cxz*x*z+cyz*y*z =
        cxy*(x*y+z)+cxz*(x*z+z)+cyz*(y*z+z) := by
  have h0 := h 0 0
  have hx := h 1 0
  have hy := h 0 1
  have hz := h 1 1
  simp only [mul_zero, add_zero] at h0
  subst c0
  simp only [zero_add, mul_one, mul_zero, add_zero] at hx hy hz
  subst cx
  subst cy
  have hc : cz=cxy+cxz+cyz := by
    have htwo : (2 : ZMod 2) = 0 := by decide
    have heq := congrArg (fun t : ZMod 2 => t+(cxy+cxz+cyz)) hz
    ring_nf at heq
    simpa [htwo] using heq
  intro x y z
  rw [hc]
  ring

/-- A finite rank bound for any sequence of strict enlargements.
    This assumes strict rank growth and a final ambient cap; it does not
    formalize the matrix operator or its implementation. -/
theorem strict_rank_pass_bound (r : Nat → Nat) (T C : Nat)
    (growth : ∀ i < T, r i + 1 ≤ r (i+1)) (cap : r T ≤ C) :
    r 0 + T ≤ C := by
  have lower : ∀ t ≤ T, r 0 + t ≤ r t := by
    intro t
    induction t with
    | zero => intro _; simp
    | succ t ih =>
      intro ht
      have ht' : t ≤ T := Nat.le_of_succ_le ht
      have hprev := ih ht'
      have hstep := growth t (Nat.lt_of_succ_le ht)
      calc
        r 0 + (t+1) = (r 0+t)+1 := by omega
        _ ≤ r t+1 := Nat.add_le_add_right hprev 1
        _ ≤ r (t+1) := hstep
  exact (lower T (Nat.le_refl T)).trans cap

#print axioms strict_rank_pass_bound

#print axioms common_case_row_lift
#print axioms common_case_row_selector
#print axioms common_case_row_sound
#print axioms and_output_case_certificates
#print axioms and_output_quadratic_consequence
#print axioms and_output_quadratic_not_original_span
#print axioms and_no_nonzero_affine_consequence
#print axioms and_quadratic_truth_table_completion

end SemiprimeDiscussion
