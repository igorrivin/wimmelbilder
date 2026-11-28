import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace SemiprimeDiscussion

set_option autoImplicit false

/-! Product-based extraction of a unique exact mask alignment.  The
inverse-exponent certificate is supplied explicitly.  In odd units modulo
a power of two, an odd mask cardinality supplies such a certificate by
ordinary arithmetic.  No algorithm for acquiring a succinct mask's product,
testing its image, or computing the certificate is formalized here. -/

/-- Scaling a finite mask scales its product by the cardinality-th power.
The group action is injective, so image deduplication loses no factors. -/
theorem scaled_mask_product {G : Type*} [CommGroup G] [DecidableEq G]
    (A : Finset G) (c : G) :
    (A.image (fun x => c * x)).prod id = c ^ A.card * A.prod id := by
  calc
    (A.image (fun x => c * x)).prod id = A.prod (fun x => c * x) := by
      apply Finset.prod_image
      intro x _ y _ h
      exact mul_left_cancel h
    _ = (A.prod (fun _ => c)) * A.prod id := Finset.prod_mul_distrib
    _ = c ^ A.card * A.prod id := by rw [Finset.prod_const]

/-- A supplied exponent certificate decodes the L-th power.  This step
needs only a monoid and an annihilating power for the supplied element. -/
theorem power_decode_of_exponent_certificate {G : Type*} [Monoid G]
    (c : G) (L e P t : ℕ) (hP : c ^ P = 1)
    (hLe : L * e = 1 + t * P) :
    (c ^ L) ^ e = c := by
  have ht : c ^ (t * P) = 1 := by
    rw [Nat.mul_comm t P, pow_mul, hP, one_pow]
  rw [← pow_mul, hLe, pow_add, pow_one, ht, mul_one]

/-- Any exact alignment is the decoded ratio of the two finite products.
The cardinality need not literally be odd: the explicit inverse-exponent
certificate is the precise algebraic hypothesis. -/
theorem aligned_mask_product_decoder {G : Type*} [CommGroup G] [DecidableEq G]
    (A B : Finset G) (c : G) (e P t : ℕ)
    (hP : c ^ P = 1) (hLe : A.card * e = 1 + t * P)
    (hAlign : A.image (fun x => c * x) = B) :
    c = (B.prod id / A.prod id) ^ e := by
  have hRatio : B.prod id / A.prod id = c ^ A.card := by
    rw [← hAlign, scaled_mask_product, mul_div_cancel_right]
  rw [hRatio]
  exact (power_decode_of_exponent_certificate c A.card e P t hP hLe).symm

/-- Two exact scales coincide when the common group exponent is invertible
against the mask cardinality.  No finite-group cardinality theorem is
needed because the exponent and its certificate are explicit. -/
theorem aligned_mask_scale_unique {G : Type*} [CommGroup G] [DecidableEq G]
    (A B : Finset G) (c d : G) (e P t : ℕ)
    (hExp : ∀ x : G, x ^ P = 1) (hLe : A.card * e = 1 + t * P)
    (hc : A.image (fun x => c * x) = B)
    (hd : A.image (fun x => d * x) = B) :
    c = d := by
  exact (aligned_mask_product_decoder A B c e P t (hExp c) hLe hc).trans
    (aligned_mask_product_decoder A B d e P t (hExp d) hLe hd).symm

/-- Existence reduces to checking the one decoded candidate.  A product
ratio alone is not asserted to establish set equality. -/
theorem exact_mask_alignment_iff_decoded_candidate {G : Type*}
    [CommGroup G] [DecidableEq G] (A B : Finset G) (e P t : ℕ)
    (hExp : ∀ x : G, x ^ P = 1) (hLe : A.card * e = 1 + t * P) :
    (∃ c : G, A.image (fun x => c * x) = B) ↔
      A.image (fun x => (B.prod id / A.prod id) ^ e * x) = B := by
  constructor
  · rintro ⟨c, hc⟩
    have hDecode := aligned_mask_product_decoder A B c e P t (hExp c) hLe hc
    simpa only [← hDecode] using hc
  · intro hCandidate
    exact ⟨(B.prod id / A.prod id) ^ e, hCandidate⟩

#print axioms scaled_mask_product
#print axioms power_decode_of_exponent_certificate
#print axioms aligned_mask_product_decoder
#print axioms aligned_mask_scale_unique
#print axioms exact_mask_alignment_iff_decoded_candidate

end SemiprimeDiscussion
