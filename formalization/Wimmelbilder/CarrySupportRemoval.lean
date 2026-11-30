import Wimmelbilder.IncrementalSquareIdeal

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! A Bezout-controlled carry probe generates the old root ideal
together with its acquired square.  Fractional inverse ideals, support
interpretations, norm bounds and acquisition costs are not asserted here. -/

/-- The literal carry probe and the two acquired square generators
generate the original two-generated ideal. -/
theorem carry_probe_span_sup {R : Type*} [CommRing R]
    (s t a b u v : R) (hbez : a * u + b * s = 1) :
    Ideal.span ({s * u + t * v} : Set R) ⊔
        Ideal.span ({s ^ 2, t} : Set R) =
      Ideal.span ({s, t} : Set R) := by
  let J : Ideal R := Ideal.span {s, t}
  let K : Ideal R := Ideal.span {s * u + t * v} ⊔ Ideal.span {s ^ 2, t}
  change K = J
  have hsJ : s ∈ J := Ideal.subset_span (by simp)
  have htJ : t ∈ J := Ideal.subset_span (by simp)
  have hbK : s * u + t * v ∈ K :=
    Submodule.mem_sup_left (Ideal.subset_span (by simp))
  have hssK : s ^ 2 ∈ K :=
    Submodule.mem_sup_right (Ideal.subset_span (by simp))
  have htK : t ∈ K :=
    Submodule.mem_sup_right (Ideal.subset_span (by simp))
  have hsK : s ∈ K := by
    have he : a * (s * u + t * v) + b * s ^ 2 - (a * v) * t = s := by
      linear_combination s * hbez
    have hm := K.sub_mem
      (K.add_mem (K.mul_mem_left a hbK) (K.mul_mem_left b hssK))
      (K.mul_mem_left (a * v) htK)
    rwa [he] at hm
  apply le_antisymm
  · apply sup_le
    · apply Submodule.span_le.mpr
      intro x hx
      have hx' : x = s * u + t * v := Set.mem_singleton_iff.mp hx
      subst x
      exact J.add_mem (J.mul_mem_right u hsJ) (J.mul_mem_right v htJ)
    · apply Submodule.span_le.mpr
      intro x hx
      rcases Set.mem_insert_iff.mp hx with hx | hx
      · subst x
        change s ^ 2 ∈ J
        simpa only [pow_two] using J.mul_mem_left s hsJ
      · exact (Set.mem_singleton_iff.mp hx) ▸ htJ
  · apply Submodule.span_le.mpr
    intro x hx
    rcases Set.mem_insert_iff.mp hx with hx | hx
    · exact hx ▸ hsK
    · exact (Set.mem_singleton_iff.mp hx) ▸ htK

/-- Substituting the already acquired actual ideal-square identity
turns the carry-probe equality into the square-ideal version. -/
theorem carry_probe_square_sup {R : Type*} [CommRing R]
    (s t a b u v : R) (hbez : a * u + b * s = 1)
    (hsquare : (Ideal.span ({s, t} : Set R)) ^ 2 =
      Ideal.span ({s ^ 2, t} : Set R)) :
    Ideal.span ({s * u + t * v} : Set R) ⊔
        (Ideal.span ({s, t} : Set R)) ^ 2 =
      Ideal.span ({s, t} : Set R) := by
  rw [hsquare]
  exact carry_probe_span_sup s t a b u v hbez

#print axioms carry_probe_span_sup
#print axioms carry_probe_square_sup

end SemiprimeDiscussion
