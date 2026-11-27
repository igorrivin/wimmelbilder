import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Basic

namespace SemiprimeDiscussion

open scoped BigOperators

/-! Finite carry windows over composite coefficient rings. These are exact
    identities, not an algorithm for counting their Boolean interval tests.
    The nilpotence premise concerns the arithmetic coefficient ring; it
    does not reduce that ring to the desired count precision. -/

/-- The length-`h` binary window beginning at index `k`. -/
def binaryWindow {R : Type*} [CommRing R] (d : ℕ → R) (h k : ℕ) : R :=
  ∑ j ∈ Finset.range h, (2 : R)^j * d (k+j)

/-- A window decomposes into its first term and a shifted shorter window. -/
theorem binary_window_head {R : Type*} [CommRing R]
    (d : ℕ → R) (h k : ℕ) :
    binaryWindow d (h+1) k = d k + 2 * binaryWindow d h (k+1) := by
  simp only [binaryWindow, Finset.sum_range_succ', pow_zero, Nat.add_zero, one_mul]
  rw [Finset.mul_sum, add_comm]
  congr 1
  apply Finset.sum_congr rfl
  intro j hj
  simp only [pow_succ]
  have hindex : k + (j+1) = (k+1)+j := by omega
  rw [hindex]
  ring

/-- Before nilpotent truncation, the sole correction is the last term. -/
theorem binary_window_boundary {R : Type*} [CommRing R]
    (d : ℕ → R) (h k : ℕ) :
    binaryWindow d h k + (2 : R)^h * d (k+h) =
      d k + 2 * binaryWindow d h (k+1) := by
  have hhead := binary_window_head d h k
  simpa only [binaryWindow, Finset.sum_range_succ] using hhead

/-- If `2^h=0`, the fixed-length windows satisfy the backward carry
    recurrence exactly, without any inverse or division. -/
theorem nilpotent_binary_window_recurrence {R : Type*} [CommRing R]
    (d : ℕ → R) (h k : ℕ) (hnil : (2 : R)^h = 0) :
    binaryWindow d h k = d k + 2 * binaryWindow d h (k+1) := by
  simpa [hnil] using binary_window_boundary d h k

/-- Unrolling a verified recurrence over `h` consecutive positions leaves
    precisely one endpoint term. -/
theorem binary_recurrence_unroll {R : Type*} [CommRing R]
    (d c : ℕ → R) (h k : ℕ)
    (hc : ∀ j < h, c (k+j) = d (k+j) + 2*c (k+j+1)) :
    c k = binaryWindow d h k + (2 : R)^h * c (k+h) := by
  induction h generalizing k with
  | zero => simp [binaryWindow]
  | succ h ih =>
    have hfirst : c k = d k + 2*c (k+1) := by simpa using hc 0 (by omega)
    have htail : ∀ j < h, c (k+1+j) = d (k+1+j) + 2*c (k+1+j+1) := by
      intro j hj
      simpa only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using hc (j+1) (by omega)
    rw [hfirst, ih (k+1) htail, binary_window_head, pow_succ]
    have hindex : k+1+h = k+(h+1) := by omega
    rw [hindex]
    ring

/-- Nilpotence removes the unknown endpoint from a verified local
    recurrence. This identifies the carry with its explicit window. -/
theorem nilpotent_binary_recurrence_eq_window {R : Type*} [CommRing R]
    (d c : ℕ → R) (h k : ℕ) (hnil : (2 : R)^h = 0)
    (hc : ∀ j < h, c (k+j) = d (k+j) + 2*c (k+j+1)) :
    c k = binaryWindow d h k := by
  simpa [hnil] using binary_recurrence_unroll d c h k hc

/-- A terminal value determines a finite backward recurrence uniquely;
    this statement does not require nilpotence. -/
theorem binary_recurrence_endpoint_unique {R : Type*} [CommRing R]
    (d c e : ℕ → R) (L : ℕ)
    (hc : ∀ k < L, c k = d k + 2*c (k+1))
    (he : ∀ k < L, e k = d k + 2*e (k+1))
    (hlast : c L = e L) : ∀ k ≤ L, c k = e k := by
  intro k hk
  exact Nat.decreasingInduction (motive := fun k _ => c k = e k)
    (fun j hj hnext => by rw [hc j hj, he j hj, hnext]) hlast hk

#print axioms binary_window_head
#print axioms binary_window_boundary
#print axioms nilpotent_binary_window_recurrence
#print axioms binary_recurrence_unroll
#print axioms nilpotent_binary_recurrence_eq_window
#print axioms binary_recurrence_endpoint_unique

end SemiprimeDiscussion
