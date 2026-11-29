import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

section
variable {R : Type*} [CommRing R]

/-- Coefficients of a linear remainder modulo X^2 + b X + c. -/
def mixedPairMul (b c : R) (p q : R × R) : R × R :=
  (p.1 * q.1 - c * p.2 * q.2,
   p.1 * q.2 + p.2 * q.1 - b * p.2 * q.2)

def mixedPairEval (p : R × R) (z : R) : R := p.1 + p.2 * z

def mixedPairNorm (b c : R) (p : R × R) : R :=
  p.1 ^ 2 - b * p.1 * p.2 + c * p.2 ^ 2

def mixedPairTrace (b : R) (p : R × R) : R := 2 * p.1 - b * p.2

/-- Multiplication of the actual two-coordinate remainders preserves their norm. -/
theorem mixed_pair_norm_mul (b c : R) (p q : R × R) :
    mixedPairNorm b c (mixedPairMul b c p q) =
      mixedPairNorm b c p * mixedPairNorm b c q := by
  simp only [mixedPairNorm, mixedPairMul]
  ring

theorem mixed_pair_eval_mul (b c z : R) (p q : R × R)
    (hz : z ^ 2 + b * z + c = 0) :
    mixedPairEval (mixedPairMul b c p q) z =
      mixedPairEval p z * mixedPairEval q z := by
  have h : mixedPairEval p z * mixedPairEval q z =
      mixedPairEval (mixedPairMul b c p q) z +
        p.2 * q.2 * (z ^ 2 + b * z + c) := by
    simp only [mixedPairEval, mixedPairMul]
    ring
  simpa only [hz, mul_zero, add_zero] using h.symm

/-- The actual odd polynomial value, retaining all quadratic factors. -/
def mixedOddValue : List R → R → R
  | [], z => z
  | t :: ts, z => (z ^ 2 + t) * mixedOddValue ts z

/-- Two coordinates are updated once per supplied factor. -/
def mixedQuadraticState (b c : R) : List R → R × R
  | [] => (0, 1)
  | t :: ts => mixedPairMul b c (t - c, -b) (mixedQuadraticState b c ts)

theorem mixed_quadratic_state_eval (b c z : R) (ts : List R)
    (hz : z ^ 2 + b * z + c = 0) :
    mixedPairEval (mixedQuadraticState b c ts) z = mixedOddValue ts z := by
  induction ts with
  | nil => simp [mixedQuadraticState, mixedPairEval, mixedOddValue]
  | cons t ts ih =>
    rw [mixedQuadraticState, mixed_pair_eval_mul b c z _ _ hz, ih, mixedOddValue]
    have ht : mixedPairEval (t - c, -b) z = z ^ 2 + t := by
      have h : mixedPairEval (t - c, -b) z + (z ^ 2 + b * z + c) =
          z ^ 2 + t := by simp only [mixedPairEval]; ring
      simpa only [hz, add_zero] using h
    rw [ht]

/-- The norm is a factored expression, rather than an expanded degree-dependent table. -/
theorem mixed_quadratic_state_norm (b c : R) (ts : List R) :
    mixedPairNorm b c (mixedQuadraticState b c ts) =
      c * (ts.map (fun t => (c - t) ^ 2 + b ^ 2 * t)).prod := by
  induction ts with
  | nil => simp [mixedQuadraticState, mixedPairNorm]
  | cons t ts ih =>
    rw [mixedQuadraticState, mixed_pair_norm_mul, ih]
    simp only [List.map_cons, List.prod_cons, mixedPairNorm]
    ring

theorem mixed_pair_root_product (b c r s : R) (p : R × R)
    (hs : r + s = -b) (hp : r * s = c) :
    mixedPairEval p r * mixedPairEval p s = mixedPairNorm b c p := by
  calc
    _ = p.1 ^ 2 + p.1 * p.2 * (r + s) + p.2 ^ 2 * (r * s) := by
      simp only [mixedPairEval]; ring
    _ = _ := by rw [hs, hp]; simp only [mixedPairNorm]; ring

theorem mixed_pair_root_trace (b r s : R) (p : R × R)
    (hs : r + s = -b) :
    mixedPairEval p r + mixedPairEval p s = mixedPairTrace b p := by
  calc
    _ = 2 * p.1 + p.2 * (r + s) := by simp only [mixedPairEval]; ring
    _ = _ := by rw [hs]; simp only [mixedPairTrace]; ring

/-- The computable trace and norm give the actual shifted product at both roots. -/
theorem mixed_quadratic_shifted_product (b c a r s : R) (ts : List R)
    (hs : r + s = -b) (hp : r * s = c) :
    (mixedOddValue ts r - a) * (mixedOddValue ts s - a) =
      a ^ 2 + c * (ts.map (fun t => (c - t) ^ 2 + b ^ 2 * t)).prod -
        a * mixedPairTrace b (mixedQuadraticState b c ts) := by
  have hr : r ^ 2 + b * r + c = 0 := by
    calc
      _ = r * (r + s + b) + (c - r * s) := by ring
      _ = 0 := by rw [hs, hp]; ring
  have hs' : s ^ 2 + b * s + c = 0 := by
    calc
      _ = s * (r + s + b) + (c - r * s) := by ring
      _ = 0 := by rw [hs, hp]; ring
  rw [← mixed_quadratic_state_eval b c r ts hr,
      ← mixed_quadratic_state_eval b c s ts hs']
  calc
    _ = a ^ 2 +
        mixedPairEval (mixedQuadraticState b c ts) r *
          mixedPairEval (mixedQuadraticState b c ts) s -
        a * (mixedPairEval (mixedQuadraticState b c ts) r +
          mixedPairEval (mixedQuadraticState b c ts) s) := by ring
    _ = _ := by
      rw [mixed_pair_root_product b c r s _ hs hp,
          mixed_pair_root_trace b r s _ hs, mixed_quadratic_state_norm]

end

#print axioms mixed_pair_norm_mul
#print axioms mixed_pair_eval_mul
#print axioms mixed_quadratic_state_eval
#print axioms mixed_quadratic_state_norm
#print axioms mixed_pair_root_product
#print axioms mixed_pair_root_trace
#print axioms mixed_quadratic_shifted_product

end SemiprimeDiscussion
