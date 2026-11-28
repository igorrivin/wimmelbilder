import Wimmelbilder.HalfturnPolarCompletion

namespace SemiprimeDiscussion

set_option autoImplicit false

section Sheets

variable {X R : Type*} [CommRing R] [CharP R 2]

/-- Coordinates f=s(u)+iota(v): the lower sheet is u+v and the upper is v. -/
def twoSheetEncode (u v : X → R) : X × Bool → R :=
  fun p => if p.2 then v p.1 else u p.1 + v p.1

def twoSheetDifference (f : X × Bool → R) : X → R :=
  fun x => f (x, false) + f (x, true)

def twoSheetUpper (f : X × Bool → R) : X → R :=
  fun x => f (x, true)

theorem two_sheet_difference_encode (u v : X → R) :
    twoSheetDifference (twoSheetEncode u v) = u := by
  funext x
  simp [twoSheetDifference, twoSheetEncode, add_assoc, CharTwo.add_self_eq_zero]

theorem two_sheet_upper_encode (u v : X → R) :
    twoSheetUpper (twoSheetEncode u v) = v := by
  rfl

theorem two_sheet_encode_decode (f : X × Bool → R) :
    twoSheetEncode (twoSheetDifference f) (twoSheetUpper f) = f := by
  funext p
  rcases p with ⟨x, b⟩
  cases b <;> simp [twoSheetEncode, twoSheetDifference, twoSheetUpper,
    add_assoc, CharTwo.add_self_eq_zero]

/-- An actual pullback on the two Boolean sheets. -/
def twoSheetPullback (rho : X → X) (carry : X → Bool)
    (f : X × Bool → R) : X × Bool → R :=
  fun p => f (rho p.1, Bool.xor p.2 (carry p.1))

theorem two_sheet_pullback_encode (rho : X → X) (carry : X → Bool)
    (u v : X → R) :
    twoSheetPullback rho carry (twoSheetEncode u v) =
      twoSheetEncode (fun x => u (rho x))
        (fun x => (if carry x then u (rho x) else 0) + v (rho x)) := by
  funext p
  rcases p with ⟨x, b⟩
  cases b <;> cases hc : carry x <;>
    simp [twoSheetPullback, twoSheetEncode, hc, ← add_assoc,
      CharTwo.add_self_eq_zero]

theorem two_sheet_pullback_compose
    (rho sigma : X → X) (e f : X → Bool) (g : X × Bool → R) :
    twoSheetPullback rho e (twoSheetPullback sigma f g) =
      twoSheetPullback (fun x => sigma (rho x))
        (fun x => Bool.xor (e x) (f (rho x))) g := by
  funext p
  rcases p with ⟨x, b⟩
  cases b <;> cases he : e x <;> cases hf : f (rho x) <;>
    simp [twoSheetPullback, he, hf]

end Sheets

section Blocks

variable {R V : Type*} [CommRing R] [AddCommGroup V] [Module R V]

/-- The complete action retains both coordinates; its lower-left block
is the carry operator. -/
def carryBlock (T E : V →ₗ[R] V) : (V × V) →ₗ[R] (V × V) where
  toFun x := (T x.1, E x.1 + T x.2)
  map_add' x y := by
    apply Prod.ext
    · simp
    · simp only [Prod.fst_add, Prod.snd_add, map_add]
      abel
  map_smul' c x := by
    apply Prod.ext <;> simp [smul_add]

theorem carry_block_compose (T E U F : V →ₗ[R] V) :
    (carryBlock T E).comp (carryBlock U F) =
      carryBlock (T.comp U) (E.comp U + T.comp F) := by
  apply LinearMap.ext
  intro x
  apply Prod.ext
  · rfl
  · simp [carryBlock, add_assoc]

theorem carry_block_identity :
    carryBlock (LinearMap.id : V →ₗ[R] V) 0 = LinearMap.id := by
  apply LinearMap.ext
  intro x
  apply Prod.ext <;> simp [carryBlock]

/-- Restricting to the lower half and extending back by zero is a
different operation from retaining the full two-sheet action. -/
def lowerSheetProjection : (V × V) →ₗ[R] (V × V) where
  toFun x := (x.1 + x.2, 0)
  map_add' x y := by
    apply Prod.ext
    · dsimp
      abel
    · simp
  map_smul' c x := by
    apply Prod.ext <;> simp [smul_add]

theorem lower_sheet_projection_idempotent :
    (lowerSheetProjection (R := R) (V := V)).comp lowerSheetProjection =
      lowerSheetProjection := by
  apply LinearMap.ext
  intro x
  apply Prod.ext <;> simp [lowerSheetProjection]

/-- Two separated restrictions genuinely contain E(F(u)); retaining a
translation block and extracting its lower half cannot be interchanged. -/
theorem projected_carry_product (T E U F : V →ₗ[R] V) (u : V) :
    lowerSheetProjection (R := R) (carryBlock T E
      (lowerSheetProjection (R := R) (carryBlock U F (u, 0)))) =
        ((T + E) ((U + F) u), 0) := by
  apply Prod.ext
  · simp [lowerSheetProjection, carryBlock, add_assoc]
  · rfl

theorem projected_carry_product_expanded (T E U F : V →ₗ[R] V) (u : V) :
    lowerSheetProjection (R := R) (carryBlock T E
      (lowerSheetProjection (R := R) (carryBlock U F (u, 0)))) =
        (T (U u) + T (F u) + E (U u) + E (F u), 0) := by
  rw [projected_carry_product]
  apply Prod.ext
  · simp only [LinearMap.add_apply, map_add]
    abel
  · rfl

end Blocks

#print axioms two_sheet_difference_encode
#print axioms two_sheet_upper_encode
#print axioms two_sheet_encode_decode
#print axioms two_sheet_pullback_encode
#print axioms two_sheet_pullback_compose
#print axioms carry_block_compose
#print axioms carry_block_identity
#print axioms lower_sheet_projection_idempotent
#print axioms projected_carry_product
#print axioms projected_carry_product_expanded

end SemiprimeDiscussion
