import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SemiprimeDiscussion

open scoped BigOperators
set_option autoImplicit false

/-! Actual prime words with one coordinate in each disjoint bin.  Equal
integer products can only swap the two selected primes inside each bin.
The finite class argument does not construct or enumerate these words. -/

abbrev PrimeBinWord {J : Type*} (F : J → Finset ℕ) := ∀ i : J, {p // p ∈ F i}

section
variable {J : Type*} [Fintype J] [DecidableEq J] (F : J → Finset ℕ)

def primeBinWordProduct (u : PrimeBinWord F) : ℕ := ∏ i : J, (u i).val

def primeBinPairProduct (z : PrimeBinWord F × PrimeBinWord F) : ℕ :=
  ∏ i : J, (z.1 i).val * (z.2 i).val

def primeBinSwap (z : PrimeBinWord F × PrimeBinWord F) (b : J → Bool) :
    PrimeBinWord F × PrimeBinWord F :=
  (fun i => if b i then z.2 i else z.1 i,
   fun i => if b i then z.1 i else z.2 i)

private theorem prime_pair_match_or_swap {p q r s : ℕ}
    (hp : Nat.Prime p) (hr : Nat.Prime r) (hs : Nat.Prime s)
    (he : p * q = r * s) :
    (p = r ∧ q = s) ∨ (p = s ∧ q = r) := by
  have hd : p ∣ r * s := he ▸ dvd_mul_right p q
  rcases hp.dvd_mul.mp hd with hd | hd
  · have hpr := (Nat.prime_dvd_prime_iff_eq hp hr).mp hd
    subst r
    exact Or.inl ⟨rfl, (mul_left_cancel₀ hp.ne_zero he)⟩
  · have hps := (Nat.prime_dvd_prime_iff_eq hp hs).mp hd
    subst s
    rw [Nat.mul_comm r p] at he
    exact Or.inr ⟨rfl, (mul_left_cancel₀ hp.ne_zero he)⟩

omit [Fintype J] in
private theorem coprime_finite_product {a : ℕ} (s : Finset J) (f : J → ℕ)
    (h : ∀ i ∈ s, Nat.Coprime a (f i)) : Nat.Coprime a (∏ i ∈ s, f i) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
      rw [Finset.prod_insert hi]
      exact (h i (Finset.mem_insert_self _ _)).mul_right
        (ih (fun j hj => h j (Finset.mem_insert_of_mem hj)))

omit [Fintype J] [DecidableEq J] in
private theorem cross_bin_coprime
    (hp : ∀ i p, p ∈ F i → Nat.Prime p)
    (hd : Pairwise fun i j => Disjoint (F i) (F j))
    {i j : J} (hij : i ≠ j) (p : {p // p ∈ F i}) (q : {q // q ∈ F j}) :
    Nat.Coprime p.val q.val := by
  apply (Nat.coprime_primes (hp i p.val p.property) (hp j q.val q.property)).mpr
  intro he
  exact (Finset.disjoint_left.mp (hd hij)) p.property (he ▸ q.property)

private theorem bin_pair_dvd
    (hp : ∀ i p, p ∈ F i → Nat.Prime p)
    (hd : Pairwise fun i j => Disjoint (F i) (F j))
    (u v : PrimeBinWord F × PrimeBinWord F)
    (he : primeBinPairProduct F u = primeBinPairProduct F v) (i : J) :
    (u.1 i).val * (u.2 i).val ∣ (v.1 i).val * (v.2 i).val := by
  have hdiv : (u.1 i).val * (u.2 i).val ∣ primeBinPairProduct F v := by
    rw [← he]
    exact Finset.dvd_prod_of_mem (fun j => (u.1 j).val * (u.2 j).val) (Finset.mem_univ i)
  have hc : Nat.Coprime ((u.1 i).val * (u.2 i).val)
      (∏ j ∈ Finset.univ.erase i, (v.1 j).val * (v.2 j).val) := by
    apply coprime_finite_product
    intro j hj
    have hij : i ≠ j := (Finset.mem_erase.mp hj).1.symm
    exact ((cross_bin_coprime F hp hd hij (u.1 i) (v.1 j)).mul_right
      (cross_bin_coprime F hp hd hij (u.1 i) (v.2 j))).mul_left
      ((cross_bin_coprime F hp hd hij (u.2 i) (v.1 j)).mul_right
        (cross_bin_coprime F hp hd hij (u.2 i) (v.2 j)))
  unfold primeBinPairProduct at hdiv
  rw [← Finset.mul_prod_erase Finset.univ
    (fun j => (v.1 j).val * (v.2 j).val) (Finset.mem_univ i)] at hdiv
  exact hc.dvd_of_dvd_mul_right hdiv

/-- Integer product equality forces the actual coordinate pairs to match or swap. -/
theorem separated_prime_products_coordinate
    (hp : ∀ i p, p ∈ F i → Nat.Prime p)
    (hd : Pairwise fun i j => Disjoint (F i) (F j))
    (u v : PrimeBinWord F × PrimeBinWord F)
    (he : primeBinPairProduct F u = primeBinPairProduct F v) (i : J) :
    ((u.1 i).val = (v.1 i).val ∧ (u.2 i).val = (v.2 i).val) ∨
    ((u.1 i).val = (v.2 i).val ∧ (u.2 i).val = (v.1 i).val) := by
  have hi := Nat.dvd_antisymm (bin_pair_dvd F hp hd u v he i)
    (bin_pair_dvd F hp hd v u he.symm i)
  exact prime_pair_match_or_swap (hp i _ (u.1 i).property)
    (hp i _ (v.1 i).property) (hp i _ (v.2 i).property) hi

omit [DecidableEq J] in
/-- The concrete Boolean swap map preserves the integer product. -/
theorem prime_bin_swap_product (u : PrimeBinWord F × PrimeBinWord F) (b : J → Bool) :
    primeBinPairProduct F (primeBinSwap F u b) = primeBinPairProduct F u := by
  apply Finset.prod_congr rfl
  intro i _
  cases hb : b i <;> simp [primeBinSwap, hb, Nat.mul_comm]

/-- Every equal-product pair is obtained by an actual choice of coordinate swaps. -/
theorem separated_prime_products_swap
    (hp : ∀ i p, p ∈ F i → Nat.Prime p)
    (hd : Pairwise fun i j => Disjoint (F i) (F j))
    (u v : PrimeBinWord F × PrimeBinWord F)
    (he : primeBinPairProduct F u = primeBinPairProduct F v) :
    ∃ b : J → Bool, primeBinSwap F u b = v := by
  classical
  have hi (i : J) : ∃ b : Bool,
      (if b then u.2 i else u.1 i) = v.1 i ∧
      (if b then u.1 i else u.2 i) = v.2 i := by
    rcases separated_prime_products_coordinate F hp hd u v he i with h | h
    · exact ⟨false, Subtype.ext h.1, Subtype.ext h.2⟩
    · exact ⟨true, Subtype.ext h.2, Subtype.ext h.1⟩
  choose b hb using hi
  refine ⟨b, Prod.ext ?_ ?_⟩
  · funext i
    exact (hb i).1
  · funext i
    exact (hb i).2

/-- The actual integer-product fiber has at most one point per Boolean swap word. -/
theorem separated_prime_product_fiber_card
    (hp : ∀ i p, p ∈ F i → Nat.Prime p)
    (hd : Pairwise fun i j => Disjoint (F i) (F j)) (m : ℕ) :
    (Finset.univ.filter fun u : PrimeBinWord F × PrimeBinWord F =>
      primeBinPairProduct F u = m).card ≤ 2 ^ Fintype.card J := by
  classical
  let s := Finset.univ.filter fun u : PrimeBinWord F × PrimeBinWord F =>
    primeBinPairProduct F u = m
  by_cases hs : s.Nonempty
  · obtain ⟨u, hu⟩ := hs
    have hsub : s ⊆ Finset.univ.image (primeBinSwap F u) := by
      intro v hv
      have he : primeBinPairProduct F u = primeBinPairProduct F v :=
        (Finset.mem_filter.mp hu).2.trans (Finset.mem_filter.mp hv).2.symm
      obtain ⟨b, hb⟩ := separated_prime_products_swap F hp hd u v he
      exact Finset.mem_image.mpr ⟨b, Finset.mem_univ _, hb⟩
    calc
      s.card ≤ (Finset.univ.image (primeBinSwap F u)).card := Finset.card_le_card hsub
      _ ≤ (Finset.univ : Finset (J → Bool)).card := Finset.card_image_le
      _ = 2 ^ Fintype.card J := by simp
  · have he : s = ∅ := Finset.not_nonempty_iff_eq_empty.mp hs
    change s.card ≤ _
    simp [he]

def primeBinSameClassPairs (cls : ℕ → Fin 4) :
    Finset (PrimeBinWord F × PrimeBinWord F) :=
  Finset.univ.filter fun u =>
    cls (primeBinWordProduct F u.1) = cls (primeBinWordProduct F u.2)

def primeBinClassProducts (cls : ℕ → Fin 4) : Finset ℕ :=
  (primeBinSameClassPairs F cls).image (primeBinPairProduct F)

private theorem finite_same_class_card {W : Type*} [Fintype W] (c : W → Fin 4) :
    (Fintype.card W) ^ 2 ≤
      4 * (Finset.univ.filter fun u : W × W => c u.1 = c u.2).card := by
  classical
  let a (g : Fin 4) := (Finset.univ.filter fun u : W => c u = g).card
  have ha : (∑ g : Fin 4, a g) = Fintype.card W := by
    simpa [a] using Finset.sum_card_fiberwise_eq_card_filter
      (Finset.univ : Finset W) Finset.univ c
  have hpair : (Finset.univ.filter fun u : W × W => c u.1 = c u.2).card =
      ∑ g : Fin 4, a g ^ 2 := by
    have hsplit (u : W × W) :
        (if c u.1 = c u.2 then 1 else 0 : ℕ) =
          ∑ g : Fin 4, (if c u.1 = g then 1 else 0) * (if c u.2 = g then 1 else 0) := by
      simp [eq_comm]
    simp_rw [Finset.card_filter, hsplit]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro g _
    rw [Fintype.sum_prod_type]
    simp only [a, Finset.card_filter, pow_two, Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_comm
  have hc := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun g : Fin 4 => (1 : ℕ)) a
  simpa [ha, ← hpair] using hc

/-- Actual words have the product cardinality of the supplied prime bins. -/
theorem prime_bin_word_card : Fintype.card (PrimeBinWord F) = ∏ i : J, (F i).card := by
  simp [PrimeBinWord, Fintype.card_pi]

/-- Four-class pairing retains at least a quarter of all actual word pairs. -/
theorem prime_bin_same_class_card (cls : ℕ → Fin 4) :
    (∏ i : J, (F i).card) ^ 2 ≤ 4 * (primeBinSameClassPairs F cls).card := by
  simpa [primeBinSameClassPairs, prime_bin_word_card F] using
    finite_same_class_card (fun u : PrimeBinWord F => cls (primeBinWordProduct F u))

/-- Counting the genuine bounded product fibers gives the separated-bin density core. -/
theorem separated_prime_class_products_card
    (hp : ∀ i p, p ∈ F i → Nat.Prime p)
    (hd : Pairwise fun i j => Disjoint (F i) (F j)) (cls : ℕ → Fin 4) :
    (∏ i : J, (F i).card) ^ 2 ≤
      4 * 2 ^ Fintype.card J * (primeBinClassProducts F cls).card := by
  classical
  have hb : (primeBinSameClassPairs F cls).card ≤
      (primeBinClassProducts F cls).card * 2 ^ Fintype.card J := by
    rw [Finset.card_eq_sum_card_image (primeBinPairProduct F)]
    calc
      _ ≤ ∑ _ ∈ primeBinClassProducts F cls, 2 ^ Fintype.card J := by
        apply Finset.sum_le_sum
        intro m _
        have hs : ((primeBinSameClassPairs F cls).filter fun u =>
            primeBinPairProduct F u = m) ⊆
            (Finset.univ.filter fun u => primeBinPairProduct F u = m) := by
          intro u hu
          exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hu).2⟩
        exact (Finset.card_le_card hs).trans
          (separated_prime_product_fiber_card F hp hd m)
      _ = _ := by simp
  calc
    _ ≤ 4 * (primeBinSameClassPairs F cls).card := prime_bin_same_class_card F cls
    _ ≤ 4 * ((primeBinClassProducts F cls).card * 2 ^ Fintype.card J) := Nat.mul_le_mul_left 4 hb
    _ = _ := by ring

end

#print axioms separated_prime_products_coordinate
#print axioms prime_bin_swap_product
#print axioms separated_prime_products_swap
#print axioms separated_prime_product_fiber_card
#print axioms prime_bin_word_card
#print axioms prime_bin_same_class_card
#print axioms separated_prime_class_products_card

end SemiprimeDiscussion
