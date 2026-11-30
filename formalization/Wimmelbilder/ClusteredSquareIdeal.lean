import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.RingTheory.Ideal.Operations
import Mathlib.RingTheory.Ideal.Span
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Finite algebra for the clustered degree-seven source. The displayed
form is evaluated literally, and integer Euclid and monic division supply
the certificates used to prove an actual square-ideal equality. Prime
acquisition, irreducibility, valuations, local splitting and expected work
are ordinary arguments, not assertions of this module. -/

variable {R : Type*} [CommRing R]

def clusteredSquareForm (C L T V : R) : R :=
  C ^ 2 + L * (1 + L * T + C * V)

/-- The actual polynomial form has the prescribed square at every node
where the node polynomial vanishes. -/
theorem clustered_square_form_node (C a : R) (L T V : Polynomial R)
    (hL : L.eval a = 0) :
    (clusteredSquareForm (Polynomial.C C) L T V).eval a = C ^ 2 := by
  simp [clusteredSquareForm, hL]

/-- Factoring one node from the actual defining relation gives the
literal square-norm relation used by its square-ideal certificate. -/
theorem clustered_square_form_atom_relation (C x W T V : R)
    (hF : clusteredSquareForm C (x * W) T V = 0) :
    C ^ 2 = -x * (W * (1 + x * W * T + C * V)) := by
  change C ^ 2 + (x * W) * (1 + x * W * T + C * V) = 0 at hF
  apply sub_eq_zero.mp
  calc
    _ = C ^ 2 + (x * W) * (1 + x * W * T + C * V) := by ring
    _ = 0 := hF

/-- The integer Euclid certificate and monic-division identity give an
explicit Bezout relation and the reverse square-ideal membership witness. -/
theorem clustered_square_order_bezout (C x J d E r s : R)
    (hC : C ^ 2 = -x * J) (hJ : J = d + x * E)
    (hE : r * C ^ 2 + s * d = 1) :
    x * (-r * J - s * E) + s * J = 1 ∧
      x = x ^ 2 * (-r * J - s * E) - s * C ^ 2 := by
  have hb : x * (-r * J - s * E) + s * J = 1 := by
    calc
      _ = r * (-x * J) + s * d := by simp only [hJ]; ring
      _ = 1 := by rw [← hC]; exact hE
  refine ⟨hb, ?_⟩
  calc
    x = x * (x * (-r * J - s * E) + s * J) := by rw [hb, mul_one]
    _ = x ^ 2 * (-r * J - s * E) - s * C ^ 2 := by rw [hC]; ring

/-- The two actual generators square to the principal ideal. Neither
invertibility, valuation parity nor a maximal-order premise is assumed. -/
theorem clustered_square_ideal (C x J d E r s : R)
    (hC : C ^ 2 = -x * J) (hJ : J = d + x * E)
    (hE : r * C ^ 2 + s * d = 1) :
    (Ideal.span ({x, C} : Set R)) ^ 2 = Ideal.span ({x} : Set R) := by
  let I : Ideal R := Ideal.span {x, C}
  change I ^ 2 = Ideal.span {x}
  rw [pow_two]
  apply le_antisymm
  · apply Ideal.mul_le.mpr
    intro a ha b hb
    obtain ⟨u, v, rfl⟩ := Ideal.mem_span_pair.mp ha
    obtain ⟨u', v', rfl⟩ := Ideal.mem_span_pair.mp hb
    apply Ideal.mem_span_singleton.mpr
    refine ⟨x * u * u' + C * (u * v' + v * u') - J * v * v', ?_⟩
    calc
      (u * x + v * C) * (u' * x + v' * C) =
          x * (x * u * u' + C * (u * v' + v * u') - J * v * v') +
            v * v' * (C ^ 2 + x * J) := by ring
      _ = _ := by rw [hC]; ring
  · apply Submodule.span_le.mpr
    intro z hz
    have hz' : z = x := Set.mem_singleton_iff.mp hz
    subst z
    have hx : x ∈ I := Ideal.subset_span (by simp)
    have hc : C ∈ I := Ideal.subset_span (by simp)
    have hxx : x ^ 2 ∈ I * I := by
      simpa only [pow_two] using Ideal.mul_mem_mul hx hx
    have hcc : C ^ 2 ∈ I * I := by
      simpa only [pow_two] using Ideal.mul_mem_mul hc hc
    have hh := (I * I).sub_mem
      ((I * I).mul_mem_right (-r * J - s * E) hxx)
      ((I * I).mul_mem_right s hcc)
    have hid : x ^ 2 * (-r * J - s * E) - C ^ 2 * s = x := by
      calc
        _ = x ^ 2 * (-r * J - s * E) - s * C ^ 2 := by ring
        _ = x := (clustered_square_order_bezout C x J d E r s hC hJ hE).2.symm
    rw [hid] at hh
    exact hh

/-- Multiplying two acquired square ideals certifies the corresponding
useful pair product, in the same written commutative ring. -/
theorem clustered_square_pair_ideal (I J : Ideal R) (x y : R)
    (hI : I ^ 2 = Ideal.span ({x} : Set R))
    (hJ : J ^ 2 = Ideal.span ({y} : Set R)) :
    (I * J) ^ 2 = Ideal.span ({x * y} : Set R) := by
  rw [mul_pow, hI, hJ, Ideal.span_singleton_mul_span_singleton]

#print axioms clustered_square_form_node
#print axioms clustered_square_form_atom_relation
#print axioms clustered_square_order_bezout
#print axioms clustered_square_ideal
#print axioms clustered_square_pair_ideal

end SemiprimeDiscussion
