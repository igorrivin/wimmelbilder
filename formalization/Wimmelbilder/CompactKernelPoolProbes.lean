import Mathlib.Analysis.Complex.Norm
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

namespace SemiprimeDiscussion

set_option autoImplicit false
open scoped BigOperators

/-! Finite commutative-group, commutative-ring, integer-lattice parity, and
explicit real-inequality identities for:

1. the degree-32 separating-prime cutoff `(512 * Λ)^32` and unexpanded
   compact-exponent Dedekind-trace modular square-root readout
   (`notes/compact-square-kernel-readout.md`);
2. full-pool integer-kernel odd-sum and even-sum odd-half-sum unit-ideal
   recombinations and their root-fiber bijections
   (`notes/full-pool-unit-recombination.md`);
3. asymmetric-prefix LLL probe exponent monotonicity, the square-root-free
   ceiling-hyperbola bound, and the strict radical saving over symmetric
   `r = 2t` probes (`notes/asymmetric-prefix-lattice-probes.md`).

Dedekind-zeta zero-free regions, explicit formulas, polynomial factorization
over number fields, algebraic-integer trace integrality, invertible-ideal HNF
arithmetic, LLL/slide-reduction basis properties, and Turing bit-cost bounds
remain ordinary mathematical proofs in the companion notes. -/

/-- At `K = 512 * Λ` and `X = K^32` (`Λ ≥ 1`), the three smoothed explicit-formula
error bounds sum to at most `(642 / 8192) * X`, strictly below the main term `X / 12`. -/
theorem degree_thirty_two_prime_cutoff (Λ : ℝ) (hΛ : 1 ≤ Λ) :
    40 * Λ * (512 * Λ) ^ 31 + 32 * Λ ^ 2 * (512 * Λ) +
        32 * Λ * (512 * Λ) ^ 17 ≤ (642 / 8192 : ℝ) * (512 * Λ) ^ 32 ∧
      (642 / 8192 : ℝ) * (512 * Λ) ^ 32 < (512 * Λ) ^ 32 / 12 := by
  let K : ℝ := 512 * Λ
  have hk512 : 512 ≤ K := by dsimp [K]; linarith
  have hk1 : 1 ≤ K := by linarith
  have hk0 : 0 ≤ K := by linarith
  have hkpos : 0 < K := by linarith
  change 40 * Λ * K ^ 31 + 32 * Λ ^ 2 * K + 32 * Λ * K ^ 17 ≤
      (642 / 8192 : ℝ) * K ^ 32 ∧
    (642 / 8192 : ℝ) * K ^ 32 < K ^ 32 / 12
  have hfirst : 40 * Λ * K ^ 31 = (640 / 8192 : ℝ) * K ^ 32 := by
    dsimp [K]; ring
  have hsecond : 32 * Λ ^ 2 * K ≤ (1 / 8192 : ℝ) * K ^ 32 := by
    calc
      32 * Λ ^ 2 * K = K ^ 3 / 8192 := by dsimp [K]; ring
      _ ≤ K ^ 32 / 8192 := div_le_div_of_nonneg_right
        (pow_le_pow_right₀ hk1 (by decide : 3 ≤ 32)) (by norm_num)
      _ = (1 / 8192 : ℝ) * K ^ 32 := by ring
  have hk14 : 512 ≤ K ^ 14 := by
    calc
      512 ≤ K := hk512
      _ = K ^ 1 := by ring
      _ ≤ K ^ 14 := pow_le_pow_right₀ hk1 (by decide : 1 ≤ 14)
  have hthird : 32 * Λ * K ^ 17 ≤ (1 / 8192 : ℝ) * K ^ 32 := by
    calc
      32 * Λ * K ^ 17 = K ^ 18 / 16 := by dsimp [K]; ring
      _ = (512 * K ^ 18) / 8192 := by ring
      _ ≤ (K ^ 14 * K ^ 18) / 8192 := div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_right hk14 (pow_nonneg hk0 18)) (by norm_num)
      _ = (1 / 8192 : ℝ) * K ^ 32 := by ring
  have hpow : 0 < K ^ 32 := pow_pos hkpos 32
  constructor <;> linarith

/-- Every compact integer-exponent product splits into an explicit square and a
`0`-`1` parity-exponent product over the same base atoms. -/
theorem compact_zpow_parity_split {I G : Type*} [CommGroup G]
    (s : Finset I) (a : I → G) (w : I → ℤ) :
    (∏ i ∈ s, a i ^ w i) =
      (∏ i ∈ s, a i ^ (w i / 2)) ^ 2 * ∏ i ∈ s, a i ^ (w i % 2) := by
  have hpoint : ∀ i ∈ s, a i ^ w i =
      (a i ^ (w i / 2) * a i ^ (w i / 2)) * a i ^ (w i % 2) := by
    intro i _hi
    have hdiv : w i = (w i / 2 + w i / 2) + w i % 2 := by omega
    calc
      a i ^ w i = a i ^ ((w i / 2 + w i / 2) + w i % 2) :=
        congrArg (fun k : ℤ => a i ^ k) hdiv
      _ = a i ^ (w i / 2 + w i / 2) * a i ^ (w i % 2) :=
        zpow_add (a i) (w i / 2 + w i / 2) (w i % 2)
      _ = (a i ^ (w i / 2) * a i ^ (w i / 2)) * a i ^ (w i % 2) := by
        rw [zpow_add]
  calc
    (∏ i ∈ s, a i ^ w i) =
        ∏ i ∈ s, ((a i ^ (w i / 2) * a i ^ (w i / 2)) * a i ^ (w i % 2)) :=
      Finset.prod_congr rfl hpoint
    _ = (∏ i ∈ s, (a i ^ (w i / 2) * a i ^ (w i / 2))) *
          ∏ i ∈ s, a i ^ (w i % 2) := Finset.prod_mul_distrib
    _ = ((∏ i ∈ s, a i ^ (w i / 2)) * ∏ i ∈ s, a i ^ (w i / 2)) *
          ∏ i ∈ s, a i ^ (w i % 2) := by rw [Finset.prod_mul_distrib]
    _ = (∏ i ∈ s, a i ^ (w i / 2)) ^ 2 * ∏ i ∈ s, a i ^ (w i % 2) := by
      rw [← pow_two]

/-- A compact integer-exponent product is a square in `G` if and only if its
nonnegative `0`-`1` modulo-two reduction is a square in `G`. -/
theorem compact_square_iff_mod_two {I G : Type*} [CommGroup G]
    (s : Finset I) (a : I → G) (w : I → ℤ) :
    (∃ y : G, y ^ 2 = ∏ i ∈ s, a i ^ w i) ↔
      ∃ y₀ : G, y₀ ^ 2 = ∏ i ∈ s, a i ^ (w i % 2) := by
  let zProd : G := ∏ i ∈ s, a i ^ (w i / 2)
  have hsplit : (∏ i ∈ s, a i ^ w i) =
      zProd ^ 2 * ∏ i ∈ s, a i ^ (w i % 2) :=
    compact_zpow_parity_split s a w
  constructor
  · rintro ⟨y, hy⟩
    refine ⟨zProd⁻¹ * y, ?_⟩
    calc
      (zProd⁻¹ * y) ^ 2 = (zProd⁻¹) ^ 2 * y ^ 2 := mul_pow zProd⁻¹ y 2
      _ = (zProd⁻¹) ^ 2 * (zProd ^ 2 * ∏ i ∈ s, a i ^ (w i % 2)) := by
        rw [hy, hsplit]
      _ = ((zProd⁻¹) ^ 2 * zProd ^ 2) * ∏ i ∈ s, a i ^ (w i % 2) := by
        rw [← mul_assoc]
      _ = (zProd⁻¹ * zProd) ^ 2 * ∏ i ∈ s, a i ^ (w i % 2) := by
        rw [← mul_pow]
      _ = ∏ i ∈ s, a i ^ (w i % 2) := by
        rw [inv_mul_cancel, one_pow, one_mul]
  · rintro ⟨y₀, hy₀⟩
    refine ⟨zProd * y₀, ?_⟩
    calc
      (zProd * y₀) ^ 2 = zProd ^ 2 * y₀ ^ 2 := mul_pow zProd y₀ 2
      _ = zProd ^ 2 * ∏ i ∈ s, a i ^ (w i % 2) := by rw [hy₀]
      _ = ∏ i ∈ s, a i ^ w i := hsplit.symm

/-- Evaluated at a root `fg = 0` of `f`, the Dedekind-trace congruence
`S^2 - df^2 * eta = fg * Qquot` and unit inverse of `qc * df` yield an exact
square root of `bprod * zprod^2` without inverting `disc(f)`. -/
theorem dedekind_trace_mod_square_readout {R : Type*} [CommRing R]
    (S df eta fg Qquot qc bprod zprod uinv : R)
    (hcongr : S ^ 2 - df ^ 2 * eta = fg * Qquot)
    (hroot : fg = 0)
    (heta : eta = qc ^ 2 * bprod)
    (hinv : uinv * (qc * df) = 1) :
    (S * uinv * zprod) ^ 2 = bprod * zprod ^ 2 := by
  have h0 : S ^ 2 - df ^ 2 * (qc ^ 2 * bprod) = 0 := by
    rw [← heta, hcongr, hroot, zero_mul]
  have hS2 : S ^ 2 = df ^ 2 * (qc ^ 2 * bprod) := sub_eq_zero.mp h0
  calc
    (S * uinv * zprod) ^ 2 = S ^ 2 * uinv ^ 2 * zprod ^ 2 := by ring
    _ = (df ^ 2 * (qc ^ 2 * bprod)) * uinv ^ 2 * zprod ^ 2 := by rw [hS2]
    _ = (uinv * (qc * df)) ^ 2 * (bprod * zprod ^ 2) := by ring
    _ = bprod * zprod ^ 2 := by rw [hinv]; ring

/-- An integer linear combination of basis coordinate-sums is odd if and only if
at least one basis vector has odd coordinate-sum. -/
theorem int_span_odd_sum_iff_exists_gen {B : Type*}
    (s : Finset B) (σ : B → ℤ) :
    (∃ z : B → ℤ, (∑ r ∈ s, z r * σ r) % 2 = 1) ↔
      ∃ r ∈ s, σ r % 2 = 1 := by
  classical
  constructor
  · rintro ⟨z, hz⟩
    by_contra hall
    have heven : ∀ r ∈ s, z r * σ r = 2 * (z r * (σ r / 2)) := by
      intro r hr
      have hnot1 : σ r % 2 ≠ 1 := fun h1 => hall ⟨r, hr, h1⟩
      have hdiv : σ r = 2 * (σ r / 2) := by omega
      calc
        z r * σ r = z r * (2 * (σ r / 2)) :=
          congrArg (fun v : ℤ => z r * v) hdiv
        _ = 2 * (z r * (σ r / 2)) := by ring
    have hsum : (∑ r ∈ s, z r * σ r) =
        2 * ∑ r ∈ s, z r * (σ r / 2) := by
      rw [Finset.sum_congr rfl heven, ← Finset.mul_sum]
    rw [hsum] at hz
    omega
  · rintro ⟨r₀, hr₀, hodd⟩
    refine ⟨fun r => if r = r₀ then 1 else 0, ?_⟩
    have hsum : (∑ r ∈ s, (if r = r₀ then (1 : ℤ) else 0) * σ r) = σ r₀ := by
      simpa only [ite_mul, one_mul, zero_mul, hr₀, ite_true] using
        (Finset.sum_ite_eq' s r₀ σ)
    rw [hsum]
    exact hodd

/-- Calibration of the retained modular root for an odd-sum (`2u + 1`) integer-kernel
unit recombination `varepsilon = eta0^(-(2u + 1)) * Pprod^2`. -/
theorem odd_sum_unit_root_calibration {G : Type*} [CommGroup G]
    (eta0 Pprod h0 : G) (u : ℤ) (hh0 : h0 ^ 2 = eta0) :
    ((eta0 ^ (-u) * Pprod) * h0⁻¹) ^ 2 =
      eta0 ^ (-(2 * u + 1)) * Pprod ^ 2 := by
  have hinv2 : (h0⁻¹) ^ 2 = eta0 ^ (-1 : ℤ) := by
    calc
      (h0⁻¹) ^ 2 = h0⁻¹ * h0⁻¹ := pow_two h0⁻¹
      _ = (h0 * h0)⁻¹ := (mul_inv_rev h0 h0).symm
      _ = (h0 ^ 2)⁻¹ := by rw [← pow_two]
      _ = eta0⁻¹ := by rw [hh0]
      _ = (eta0 ^ (1 : ℤ))⁻¹ := by rw [zpow_one]
      _ = eta0 ^ (-1 : ℤ) := (zpow_neg eta0 1).symm
  have hu2 : (eta0 ^ (-u)) ^ 2 = eta0 ^ (-u + -u) := by
    rw [pow_two, ← zpow_add]
  have hexp : (-u + -u) + (-1 : ℤ) = -(2 * u + 1) := by omega
  calc
    ((eta0 ^ (-u) * Pprod) * h0⁻¹) ^ 2 =
        ((eta0 ^ (-u)) ^ 2 * Pprod ^ 2) * (h0⁻¹) ^ 2 := by
      rw [mul_pow, mul_pow]
    _ = ((eta0 ^ (-u + -u)) * Pprod ^ 2) * eta0 ^ (-1 : ℤ) := by
      rw [hu2, hinv2]
    _ = (eta0 ^ (-u + -u) * eta0 ^ (-1 : ℤ)) * Pprod ^ 2 := by
      rw [mul_assoc, mul_comm (Pprod ^ 2) (eta0 ^ (-1 : ℤ)), ← mul_assoc]
    _ = eta0 ^ ((-u + -u) + (-1 : ℤ)) * Pprod ^ 2 := by
      rw [← zpow_add]
    _ = eta0 ^ (-(2 * u + 1)) * Pprod ^ 2 := by
      rw [hexp]

/-- The public root transport `h ↦ Cpub * h⁻¹` is an involution on `G` that maps
the square-root fiber of `eta0` bijectively onto that of `Cpub^2 * eta0⁻¹`. -/
theorem odd_sum_root_fiber_bijection {G : Type*} [CommGroup G]
    (Cpub eta0 : G) :
    Function.Involutive (fun h : G => Cpub * h⁻¹) ∧
      Function.Bijective (fun h : G => Cpub * h⁻¹) ∧
      ∀ h : G, h ^ 2 = eta0 ↔ (Cpub * h⁻¹) ^ 2 = Cpub ^ 2 * eta0⁻¹ := by
  have hinvol : Function.Involutive (fun h : G => Cpub * h⁻¹) := by
    intro h
    calc
      Cpub * (Cpub * h⁻¹)⁻¹ = Cpub * ((h⁻¹)⁻¹ * Cpub⁻¹) := by
        rw [mul_inv_rev]
      _ = Cpub * (h * Cpub⁻¹) := by rw [inv_inv]
      _ = h * (Cpub * Cpub⁻¹) := by
        rw [← mul_assoc, mul_comm Cpub h, mul_assoc]
      _ = h := by rw [mul_inv_cancel, mul_one]
  have hbij : Function.Bijective (fun h : G => Cpub * h⁻¹) :=
    ⟨fun a b hab => by
        simpa only [hinvol a, hinvol b] using
          congrArg (fun x : G => Cpub * x⁻¹) hab,
     fun y => ⟨Cpub * y⁻¹, hinvol y⟩⟩
  refine ⟨hinvol, hbij, ?_⟩
  intro h
  have hinv_sq : ∀ x : G, (x⁻¹) ^ 2 = (x ^ 2)⁻¹ := by
    intro x
    rw [pow_two, pow_two, ← mul_inv_rev]
  constructor
  · intro hh
    rw [mul_pow, hinv_sq, hh]
  · intro hh'
    have hback := congrArg (fun z : G => Cpub ^ 2 * z⁻¹) hh'
    have hlhs : Cpub ^ 2 * ((Cpub * h⁻¹) ^ 2)⁻¹ = h ^ 2 := by
      calc
        Cpub ^ 2 * ((Cpub * h⁻¹) ^ 2)⁻¹ =
            Cpub ^ 2 * (Cpub⁻¹ * (h⁻¹)⁻¹) ^ 2 := by
          rw [← hinv_sq, mul_inv_rev, mul_comm ((h⁻¹)⁻¹) Cpub⁻¹]
        _ = Cpub ^ 2 * ((Cpub⁻¹) ^ 2 * h ^ 2) := by
          rw [inv_inv, mul_pow]
        _ = (Cpub * Cpub⁻¹) ^ 2 * h ^ 2 := by
          rw [← mul_assoc, ← mul_pow]
        _ = h ^ 2 := by rw [mul_inv_cancel, one_pow, one_mul]
    have hrhs : Cpub ^ 2 * (Cpub ^ 2 * eta0⁻¹)⁻¹ = eta0 := by
      calc
        Cpub ^ 2 * (Cpub ^ 2 * eta0⁻¹)⁻¹ =
            Cpub ^ 2 * ((eta0⁻¹)⁻¹ * (Cpub ^ 2)⁻¹) := by
          rw [mul_inv_rev]
        _ = eta0 * (Cpub ^ 2 * (Cpub ^ 2)⁻¹) := by
          rw [inv_inv, ← mul_assoc, mul_comm (Cpub ^ 2) eta0, mul_assoc]
        _ = eta0 := by rw [mul_inv_cancel, mul_one]
    rw [hlhs, hrhs] at hback
    exact hback

/-- In the even-sum odd-half-sum (`2v + 1`) regime (including non-principal `J`),
a joint algebraic square `y^2` and rational anchor square `Rrat^2` extract a
public square root `y * Rrat⁻¹ * eta0^(v + 1)` of `eta0`. -/
theorem even_sum_odd_half_public_root {G : Type*} [CommGroup G]
    (y Rrat eta0 : G) (v : ℤ)
    (hy : y ^ 2 = eta0 ^ (-(2 * v + 1)) * Rrat ^ 2) :
    (y * Rrat⁻¹ * eta0 ^ (v + 1)) ^ 2 = eta0 := by
  have hv2 : (eta0 ^ (v + 1)) ^ 2 = eta0 ^ ((v + 1) + (v + 1)) := by
    rw [pow_two, ← zpow_add]
  have hexp : -(2 * v + 1) + ((v + 1) + (v + 1)) = (1 : ℤ) := by omega
  calc
    (y * Rrat⁻¹ * eta0 ^ (v + 1)) ^ 2 =
        (y ^ 2 * (Rrat⁻¹) ^ 2) * (eta0 ^ (v + 1)) ^ 2 := by
      rw [mul_pow, mul_pow]
    _ = ((eta0 ^ (-(2 * v + 1)) * Rrat ^ 2) * (Rrat⁻¹) ^ 2) *
          eta0 ^ ((v + 1) + (v + 1)) := by
      rw [hy, hv2]
    _ = (eta0 ^ (-(2 * v + 1)) * (Rrat * Rrat⁻¹) ^ 2) *
          eta0 ^ ((v + 1) + (v + 1)) := by
      rw [mul_assoc (eta0 ^ (-(2 * v + 1))), ← mul_pow]
    _ = eta0 ^ (-(2 * v + 1)) * eta0 ^ ((v + 1) + (v + 1)) := by
      rw [mul_inv_cancel, one_pow, mul_one]
    _ = eta0 ^ (-(2 * v + 1) + ((v + 1) + (v + 1))) := by
      rw [← zpow_add]
    _ = eta0 := by rw [hexp, zpow_one]

/-- Monotonicity of the `3/4`-LLL asymmetric-prefix Hermite exponent across `k ≤ s0`. -/
theorem asymmetric_lll_prefix_exponent_mono (r k s0 : ℝ) (hks : k ≤ s0) :
    (r + k - 2) / 4 ≤ (r + s0 - 2) / 4 := by
  linarith

/-- Square-root-free ceiling-hyperbola inequality: at the least integer `u ≥ 1`
with `u^2 * C ≥ A` (so `(u - 1)^2 * C ≤ A`), `(C * (u - 1) + A / u)^2 ≤ 4 * C * A`. -/
theorem ceil_hyperbola_squared_bound (A C : ℝ) (u : ℕ)
    (hA : 0 < A) (hC : 0 < C) (hu : 1 ≤ u)
    (hlo : ((u : ℝ) - 1) ^ 2 * C ≤ A)
    (hhi : A ≤ (u : ℝ) ^ 2 * C) :
    (C * ((u : ℝ) - 1) + A / (u : ℝ)) ^ 2 ≤ 4 * C * A := by
  have hu_pos : (0 : ℝ) < (u : ℝ) := by exact_mod_cast (show 0 < u by omega)
  have hu1_ge : (1 : ℝ) ≤ (u : ℝ) := by exact_mod_cast hu
  have hu1_nonneg : 0 ≤ (u : ℝ) - 1 := by linarith
  let X : ℝ := C * ((u : ℝ) - 1)
  let Y : ℝ := A / (u : ℝ)
  change (X + Y) ^ 2 ≤ 4 * C * A
  have hX0 : 0 ≤ X := mul_nonneg hC.le hu1_nonneg
  have hY0 : 0 ≤ Y := div_nonneg hA.le hu_pos.le
  have hX2 : X ^ 2 ≤ C * A := by
    have hm := mul_le_mul_of_nonneg_left hlo hC.le
    dsimp [X]
    nlinarith
  have hY2 : Y ^ 2 ≤ C * A := by
    dsimp [Y]
    rw [div_pow]
    apply (div_le_iff₀ (sq_pos_of_pos hu_pos)).mpr
    have hm := mul_le_mul_of_nonneg_left hhi hA.le
    nlinarith
  have hCA_pos : 0 < C * A := mul_pos hC hA
  have hdiff : 0 ≤ (C * A - X * Y) * (C * A + X * Y) := by
    have h1 : 0 ≤ (C * A - X ^ 2) * (C * A) :=
      mul_nonneg (sub_nonneg.mpr hX2) hCA_pos.le
    have h2 : 0 ≤ X ^ 2 * (C * A - Y ^ 2) :=
      mul_nonneg (sq_nonneg X) (sub_nonneg.mpr hY2)
    linarith [show (C * A - X * Y) * (C * A + X * Y) =
      (C * A - X ^ 2) * (C * A) + X ^ 2 * (C * A - Y ^ 2) by ring]
  have hsum_pos : 0 < C * A + X * Y := by
    have hXY0 : 0 ≤ X * Y := mul_nonneg hX0 hY0
    linarith
  have hXY : X * Y ≤ C * A := by nlinarith
  calc
    (X + Y) ^ 2 = X ^ 2 + 2 * (X * Y) + Y ^ 2 := by ring
    _ ≤ C * A + 2 * (C * A) + C * A := by linarith
    _ = 4 * C * A := by ring

/-- Exact radical difference between the symmetric `r = 2t` LLL bound
`4 * D * (D + 2h) * L` and the asymmetric-prefix bound `D * (D + 4h) * L`. -/
theorem asymmetric_vs_symmetric_radical_saving (D h L : ℝ)
    (hD : 0 < D) (hh : 0 < h) (hL : 0 < L) :
    4 * D * (D + 2 * h) * L - D * (D + 4 * h) * L =
        D * (3 * D + 4 * h) * L ∧
      D * (D + 4 * h) * L < 4 * D * (D + 2 * h) * L := by
  have h1 : 4 * D * (D + 2 * h) * L - D * (D + 4 * h) * L =
      D * (3 * D + 4 * h) * L := by ring
  have hpos : 0 < D * (3 * D + 4 * h) * L :=
    mul_pos (mul_pos hD (by linarith)) hL
  exact ⟨h1, by linarith⟩

#print axioms degree_thirty_two_prime_cutoff
#print axioms compact_zpow_parity_split
#print axioms compact_square_iff_mod_two
#print axioms dedekind_trace_mod_square_readout
#print axioms int_span_odd_sum_iff_exists_gen
#print axioms odd_sum_unit_root_calibration
#print axioms odd_sum_root_fiber_bijection
#print axioms even_sum_odd_half_public_root
#print axioms asymmetric_lll_prefix_exponent_mono
#print axioms ceil_hyperbola_squared_bound
#print axioms asymmetric_vs_symmetric_radical_saving

end SemiprimeDiscussion
