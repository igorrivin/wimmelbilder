import Wimmelbilder.AffineCaseSplit
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Sparse Boolean affine splits and exact two-point signed-equality
    descriptions. These are finite structural/counting results, not an
    algorithm for acquiring the unknown relations or refuting empty cases. -/

/-- A two-point description with one differing anchor. Outside the
    difference support, fix a coordinate. Inside it, prescribe its sum
    with the anchor. There is exactly one equation per non-anchor index. -/
def sparseTwoPointEquations {I : Type*} (p q : I → ZMod 2) (h : I)
    (x : I → ZMod 2) : Prop :=
  ∀ i, i ≠ h → if p i = q i then x i = p i
    else x i + x h = p i + p h

private theorem binary_eq_or_eq_of_ne (a b c : ZMod 2) (hab : a ≠ b) :
    c = a ∨ c = b := by
  have hb : ∀ z : ZMod 2, z = 0 ∨ z = 1 := by decide
  rcases hb a with rfl | rfl <;> rcases hb b with rfl | rfl <;>
    rcases hb c with rfl | rfl <;> simp_all

private theorem binary_sum_of_both_ne (a b c d : ZMod 2)
    (hab : a ≠ b) (hcd : c ≠ d) : a + c = b + d := by
  have hb : ∀ z : ZMod 2, z = 0 ∨ z = 1 := by decide
  rcases hb a with rfl | rfl <;> rcases hb b with rfl | rfl <;>
    rcases hb c with rfl | rfl <;> rcases hb d with rfl | rfl <;>
    norm_num at * <;> decide

/-- Signed singleton/pair equations suffice to describe exactly two
    arbitrary Boolean vectors. The differing anchor is a proof witness,
    not an efficiently acquired input in a factoring algorithm. -/
theorem sparse_two_point_equations_iff {I : Type*}
    (p q : I → ZMod 2) (h : I) (hh : p h ≠ q h) (x : I → ZMod 2) :
    sparseTwoPointEquations p q h x ↔ x = p ∨ x = q := by
  classical
  constructor
  · intro hx
    rcases binary_eq_or_eq_of_ne (p h) (q h) (x h) hh with hxp | hxq
    · left
      funext i
      by_cases hih : i = h
      · simpa [hih] using hxp
      · have hi := hx i hih
        by_cases hpq : p i = q i
        · simpa [hpq] using hi
        · simp only [hpq, ↓reduceIte, hxp] at hi
          exact add_right_cancel hi
    · right
      funext i
      by_cases hih : i = h
      · simpa [hih] using hxq
      · have hi := hx i hih
        by_cases hpq : p i = q i
        · simpa [hpq] using hi
        · simp only [hpq, ↓reduceIte, hxq] at hi
          have heq := binary_sum_of_both_ne (p i) (q i) (p h) (q h) hpq hh
          exact add_right_cancel (hi.trans heq)
  · rintro (hx | hx)
    · rw [hx]
      intro i hi
      split_ifs <;> rfl
    · rw [hx]
      intro i hi
      split_ifs with hpq
      · exact hpq.symm
      · exact (binary_sum_of_both_ne (p i) (q i) (p h) (q h) hpq hh).symm

/-- The sparse equations give the full finite affine hull, not merely
    its restriction to binary combinations. -/
theorem sparse_two_point_equations_eq_hull {I : Type*}
    (p q : I → ZMod 2) (h : I) (hh : p h ≠ q h) :
    {x | sparseTwoPointEquations p q h x} =
      finiteBinaryAffineHull ({p, q} : Set (I → ZMod 2)) := by
  rw [finite_binary_affine_hull_pair]
  ext x
  exact sparse_two_point_equations_iff p q h hh x

/-- Counting the explicit equation index set requires no rank algorithm. -/
theorem sparse_two_point_equation_count {I : Type*} [Fintype I] [DecidableEq I]
    (h : I) : (Finset.univ.erase h).card = Fintype.card I - 1 := by
  rw [Finset.card_erase_of_mem (Finset.mem_univ _)]
  simp

/-- The star equations are independent: after specifying the anchor,
    arbitrary right-hand sides on every other row have exactly one
    solution. Together with the equation count, this is an explicit
    `r-1` independent-row certificate without a matrix-rank API. -/
theorem sparse_star_unique_extension {I : Type*} [DecidableEq I]
    (h : I) (coupled : I → Bool) (rhs : I → ZMod 2) (anchor : ZMod 2) :
    ∃! x : I → ZMod 2, x h = anchor ∧
      ∀ i, i ≠ h → (if coupled i then x i + x h else x i) = rhs i := by
  let x : I → ZMod 2 := fun i =>
    if i = h then anchor else if coupled i then rhs i - anchor else rhs i
  refine ⟨x, ?_, ?_⟩
  · constructor
    · simp [x]
    · intro i hi
      cases hc : coupled i <;> simp [x, hi, hc]
  · intro y hy
    funext i
    by_cases hi : i = h
    · simpa [x, hi] using hy.1
    · have heq := hy.2 i hi
      cases hc : coupled i
      · simpa [x, hi, hc] using heq
      · simp only [hc, ↓reduceIte, hy.1] at heq
        simpa [x, hi, hc] using (eq_sub_iff_add_eq.mpr heq)

/-- Include the zero functional as the extra label. -/
def sparseCoordinate {I : Type*} (x : I → ZMod 2) : Option I → ZMod 2
  | none => 0
  | some i => x i

/-- Every distinct pair of labels specifies a nonzero linear functional
    with at most two coordinate terms. Repeated sampled pairs are allowed. -/
theorem sparse_coordinate_pair_hits_one {I : Type*} [DecidableEq I]
    (a b : Option I) (hab : a ≠ b) :
    ∃ x : I → ZMod 2, sparseCoordinate x a + sparseCoordinate x b = 1 := by
  cases a with
  | none =>
    cases b with
    | none => exact (hab rfl).elim
    | some j => exact ⟨fun i => if i = j then 1 else 0, by simp [sparseCoordinate]⟩
  | some i =>
    cases b with
    | none => exact ⟨fun j => if j = i then 1 else 0, by simp [sparseCoordinate]⟩
    | some j =>
      have hji : j ≠ i := by intro h; exact hab (by simp [h])
      exact ⟨fun k => if k = i then 1 else 0, by simp [sparseCoordinate, hji]⟩

/-- Equal split values on two points mean equal label values on their
    difference. This connects the coordinate functional to the finite
    same-value-pair counts below, without any independence assumption. -/
theorem sparse_pair_equal_iff_difference {I : Type*}
    (p q : I → ZMod 2) (a b : Option I) :
    sparseCoordinate p a + sparseCoordinate p b =
        sparseCoordinate q a + sparseCoordinate q b ↔
      sparseCoordinate (fun i => p i + q i) a =
        sparseCoordinate (fun i => p i + q i) b := by
  have hadd : ∀ c : Option I,
      sparseCoordinate (fun i => p i + q i) c =
        sparseCoordinate p c + sparseCoordinate q c := by
    intro c
    cases c <;> simp [sparseCoordinate]
  rw [hadd a, hadd b]
  exact (by decide : ∀ a b c d : ZMod 2, a+b=c+d ↔ a+c=b+d) _ _ _ _

/-- Same-valued unordered pairs, represented once by increasing labels,
    are exactly the pairs inside each of the two value classes. -/
theorem sparse_same_value_pair_count {I : Type*} [Fintype I] [LinearOrder I]
    (bit : I → Bool) :
    (Finset.univ.filter (fun ij : I × I => ij.1 < ij.2 ∧ bit ij.1 = bit ij.2)).card =
      ((Finset.univ.filter (fun i => bit i = true)).card).choose 2 +
      ((Finset.univ.filter (fun i => bit i = false)).card).choose 2 := by
  classical
  let s := Finset.univ.filter (fun i => bit i = true)
  let t := Finset.univ.filter (fun i => bit i = false)
  have heq : Finset.univ.filter (fun ij : I × I => ij.1 < ij.2 ∧ bit ij.1 = bit ij.2) =
      (s ×ˢ s).filter (fun ij => ij.1 < ij.2) ∪
        (t ×ˢ t).filter (fun ij => ij.1 < ij.2) := by
    ext ij
    cases hb : bit ij.1 <;> cases hc : bit ij.2 <;> simp [s, t, hb, hc]
  have hd : Disjoint ((s ×ˢ s).filter (fun ij => ij.1 < ij.2))
      ((t ×ˢ t).filter (fun ij => ij.1 < ij.2)) := by
    apply Finset.disjoint_left.mpr
    intro ij hs ht
    simp only [Finset.mem_filter, Finset.mem_product] at hs ht
    have hst := hs.1.1
    have htt := ht.1.1
    simp only [s, t, Finset.mem_filter, Finset.mem_univ, true_and] at hst htt
    exact Bool.noConfusion (hst.symm.trans htt)
  rw [heq, Finset.card_union_of_disjoint hd,
      Finset.card_product_filter_lt, Finset.card_product_filter_lt]

/-- Exact count specialized to `r+1` labels and a hidden weight `t`.
    The extra zero label ensures the intended nonzero difference has
    `1 ≤ t ≤ r`; the counting identity itself needs no such premise. -/
theorem sparse_pair_good_count (r : ℕ) (bit : Fin (r+1) → Bool) :
    let t := (Finset.univ.filter (fun i => bit i = true)).card
    (Finset.univ.filter (fun ij : Fin (r+1) × Fin (r+1) =>
      ij.1 < ij.2 ∧ bit ij.1 = bit ij.2)).card =
      t.choose 2 + (r+1-t).choose 2 := by
  dsimp only
  rw [sparse_same_value_pair_count]
  have hpartition := Finset.card_filter_add_card_filter_not
    (s := Finset.univ) (fun i : Fin (r+1) => bit i = true)
  simp only [Bool.not_eq_true, Finset.card_univ, Fintype.card_fin] at hpartition
  congr 2
  omega

/-- Total number of distinct unordered labels. -/
theorem sparse_pair_total_count (r : ℕ) :
    (Finset.univ.filter (fun ij : Fin (r+1) × Fin (r+1) => ij.1 < ij.2)).card =
      (r+1).choose 2 := by
  simpa using (Fintype.card_product_filter_lt (α := Fin (r+1)))


/-- Integer polynomial form of the pair count, including cardinalities
    zero and one. It avoids reasoning about rational rounded quotients. -/
private theorem twice_choose_two_int (n : ℕ) :
    (2 : ℤ) * (n.choose 2 : ℤ) = (n : ℤ) * ((n : ℤ)-1) := by
  cases n with
  | zero => norm_num
  | succ n =>
    have hh := Nat.add_one_mul_choose_eq n 1
    simp only [Nat.choose_one_right] at hh
    have hi : ((n : ℤ)+1)*(n : ℤ) = ((n+1).choose 2 : ℤ)*2 := by
      exact_mod_cast hh
    push_cast
    nlinarith

/-- The exact integer rounding fact used at the central two weights. -/
private theorem int_adjacent_product_nonnegative (z : ℤ) : 0 ≤ z*(z-1) := by
  have hz : z ≤ 0 ∨ 1 ≤ z := by omega
  rcases hz with hz | hz <;> nlinarith

/-- In even chart dimension `2k`, the minimum favorable pair count is
    `k²`. The formula is a count, with no probability model assumed. -/
theorem sparse_even_dimension_minimum (k t u : ℕ) (hsum : t+u=2*k+1) :
    k*k ≤ t.choose 2 + u.choose 2 := by
  have ht := twice_choose_two_int t
  have hu := twice_choose_two_int u
  have hs : (t : ℤ)+(u : ℤ)=2*(k : ℤ)+1 := by exact_mod_cast hsum
  have hp := int_adjacent_product_nonnegative ((t : ℤ)-(k : ℤ))
  have hb : (k : ℤ)*(k : ℤ) ≤ (t.choose 2 : ℤ)+(u.choose 2 : ℤ) := by
    nlinarith
  exact_mod_cast hb

/-- In odd chart dimension `2k+1`, the minimum is `k(k+1)`. -/
theorem sparse_odd_dimension_minimum (k t u : ℕ) (hsum : t+u=2*k+2) :
    k*(k+1) ≤ t.choose 2 + u.choose 2 := by
  have ht := twice_choose_two_int t
  have hu := twice_choose_two_int u
  have hs : (t : ℤ)+(u : ℤ)=2*(k : ℤ)+2 := by exact_mod_cast hsum
  have hp := sq_nonneg ((t : ℤ)-(k : ℤ)-1)
  have hb : (k : ℤ)*((k : ℤ)+1) ≤ (t.choose 2 : ℤ)+(u.choose 2 : ℤ) := by
    nlinarith
  exact_mod_cast hb

/-- The two central weight choices attain those minimum counts. -/
theorem sparse_central_pair_counts (k : ℕ) :
    k.choose 2 + (k+1).choose 2 = k*k ∧
      (k+1).choose 2 + (k+1).choose 2 = k*(k+1) := by
  have h0 := twice_choose_two_int k
  have h1 := twice_choose_two_int (k+1)
  push_cast at h1
  constructor <;> zify <;> nlinarith

/-- For every chart dimension at least two, at least one third of the
    singleton/pair-coordinate splits have equal values on the two points.
    The hidden weight is nonzero and at most the chart dimension. -/
theorem sparse_pair_one_third (r t : ℕ) (hr : 2 ≤ r) (_ht : 1 ≤ t) (htr : t ≤ r) :
    (r+1).choose 2 ≤ 3*(t.choose 2+(r+1-t).choose 2) := by
  have hs : t+(r+1-t)=r+1 := by omega
  have hk : r=2*(r/2) ∨ r=2*(r/2)+1 := by omega
  have hkpos : 1 ≤ r/2 := by omega
  have htotal := twice_choose_two_int (r+1)
  push_cast at htotal
  rcases hk with hk | hk
  · have hgood := sparse_even_dimension_minimum (r/2) t (r+1-t) (by omega)
    have hrk : (r : ℤ)=2*(r/2 : ℕ) := by exact_mod_cast hk
    have hkp : (1 : ℤ) ≤ (r/2 : ℕ) := by exact_mod_cast hkpos
    zify at hgood ⊢
    nlinarith
  · have hgood := sparse_odd_dimension_minimum (r/2) t (r+1-t) (by omega)
    have hrk : (r : ℤ)=2*(r/2 : ℕ)+1 := by exact_mod_cast hk
    have hkp : (1 : ℤ) ≤ (r/2 : ℕ) := by exact_mod_cast hkpos
    zify at hgood ⊢
    nlinarith

/-- The total counts in the two parity classes of chart dimensions. -/
theorem sparse_total_even_odd (k : ℕ) :
    (2*k+1).choose 2 = k*(2*k+1) ∧
      (2*k+2).choose 2 = (k+1)*(2*k+1) := by
  have he := twice_choose_two_int (2*k+1)
  have ho := twice_choose_two_int (2*k+2)
  push_cast at he ho
  constructor <;> zify <;> nlinarith

/-- The sharp minimum favorable fraction, in division-free count form,
    is `floor(r/2)/(2*floor(r/2)+1)`. -/
theorem sparse_pair_sharp_lower_bound (r t : ℕ) (ht : t ≤ r+1) :
    (r/2)*(r+1).choose 2 ≤
      (2*(r/2)+1)*(t.choose 2+(r+1-t).choose 2) := by
  have hk : r=2*(r/2) ∨ r=2*(r/2)+1 := by omega
  rcases hk with hk | hk
  · have hg := sparse_even_dimension_minimum (r/2) t (r+1-t) (by omega)
    have htot := (sparse_total_even_odd (r/2)).1
    have hmul := Nat.mul_le_mul_left (2*(r/2)+1) hg
    calc
      r/2*(r+1).choose 2 = (2*(r/2)+1)*(r/2*(r/2)) := by
        rw [show r+1=2*(r/2)+1 by omega, htot]
        ring
      _ ≤ _ := hmul
  · have hg := sparse_odd_dimension_minimum (r/2) t (r+1-t) (by omega)
    have htot := (sparse_total_even_odd (r/2)).2
    have hmul := Nat.mul_le_mul_left (2*(r/2)+1) hg
    calc
      r/2*(r+1).choose 2 = (2*(r/2)+1)*(r/2*(r/2+1)) := by
        rw [show r+1=2*(r/2)+2 by omega, htot]
        ring
      _ ≤ _ := hmul

/-- The central nonzero weight attains the sharp lower bound when
    `r ≥ 2`, so it is a genuine minimum among hidden differences. -/
theorem sparse_pair_sharp_attainment (r : ℕ) (hr : 2 ≤ r) :
    let t := r/2+1
    1 ≤ t ∧ t ≤ r ∧
      (2*(r/2)+1)*(t.choose 2+(r+1-t).choose 2) =
        (r/2)*(r+1).choose 2 := by
  dsimp only
  refine ⟨by omega, by omega, ?_⟩
  have hk : r=2*(r/2) ∨ r=2*(r/2)+1 := by omega
  rcases hk with hk | hk
  · have hgood := (sparse_central_pair_counts (r/2)).1
    have htot := (sparse_total_even_odd (r/2)).1
    rw [show r+1-(r/2+1)=r/2 by omega,
      show r+1=2*(r/2)+1 by omega, htot, add_comm ((r/2+1).choose 2) ((r/2).choose 2), hgood]
    ring
  · have hgood := (sparse_central_pair_counts (r/2)).2
    have htot := (sparse_total_even_odd (r/2)).2
    rw [show r+1-(r/2+1)=r/2+1 by omega,
      show r+1=2*(r/2)+2 by omega, htot, hgood]
    ring

#print axioms sparse_two_point_equations_iff
#print axioms sparse_two_point_equations_eq_hull
#print axioms sparse_two_point_equation_count
#print axioms sparse_pair_equal_iff_difference
#print axioms sparse_coordinate_pair_hits_one
#print axioms sparse_same_value_pair_count
#print axioms sparse_star_unique_extension
#print axioms sparse_pair_one_third
#print axioms sparse_pair_sharp_lower_bound
#print axioms sparse_pair_sharp_attainment
#print axioms sparse_pair_good_count

end SemiprimeDiscussion
