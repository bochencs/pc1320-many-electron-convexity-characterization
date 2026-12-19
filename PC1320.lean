import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The continuum analysis identifying the strict cuts is separate. -/
namespace ElectronTest

/-- Strict rational upper cuts suffice even on a flat segment. -/
theorem rational_midpoint (a b c : ℝ) :
    2 * b ≤ a + c ↔
      ∀ p q : ℚ, a < p → c < q → b < ((p : ℝ) + q) / 2 := by
  constructor
  · intro h p q ha hc
    linarith
  · intro h
    by_contra! gap
    obtain ⟨p, hp, hp'⟩ := exists_rat_btwn (show a < 2 * b - c by linarith)
    obtain ⟨q, hq, hq'⟩ := exists_rat_btwn (show c < 2 * b - p by linarith)
    linarith [h p q hp hq]

def Pass (C : ℕ → ℚ → Prop) : Prop :=
  ∀ (n : ℕ) (p q : ℚ), C n p → C (n+2) q → C (n+1) ((p+q)/2)

theorem strict_cut_test (E : ℕ → ℝ) (C : ℕ → ℚ → Prop)
    (cuts : ∀ n t, C n t ↔ E n < (t : ℝ)) :
    Pass C ↔ ∀ n, 2 * E (n+1) ≤ E n + E (n+2) := by
  unfold Pass
  simp only [cuts, Rat.cast_div, Rat.cast_add, Rat.cast_ofNat, rational_midpoint]

/-- The high-mode Schur estimate with explicit strict slack. -/
theorem tail_form (δ M r D x y : ℝ) (hd : 0 < δ)
    (h : D^2 < δ * (M - r - D)) (unit : x^2 + y^2 = 1) :
    0 < δ*x^2 + (M-r-D)*y^2 - 2*D*x*y := by
  apply pos_of_mul_pos_right _ hd.le
  have ident :
      δ * (δ*x^2 + (M-r-D)*y^2 - 2*D*x*y) =
        (δ*x-D*y)^2 + (δ*(M-r-D)-D^2)*y^2 := by ring
  rw [ident]
  by_cases hy : y = 0
  · subst y
    have hx : x ≠ 0 := by
      intro hz
      rw [hz] at unit
      norm_num at unit
    simpa using (sq_pos_of_ne_zero (mul_ne_zero hd.ne' hx))
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _)
      (mul_pos (sub_pos.mpr h) (sq_pos_of_ne_zero hy))

/-- The finite-trap margin survives shift and positive rescaling. -/
theorem finite_failure (a b c B L : ℝ) (hL : 0 < L)
    (ha : L*a + (B+2) < -9*B - 3615/1000)
    (hb : -9*B - 3617/1000 < L*b + (B+3))
    (hc : L*c + (B+4) < -9*B - 3641/1000) :
    22/1000 < L*(2*b-a-c) ∧ a+c < 2*b := by
  have h : 22/1000 < L*(2*b-a-c) := by linarith
  refine ⟨h, ?_⟩
  have h' := pos_of_mul_pos_right (lt_trans (by norm_num : (0 : ℝ) < 22/1000) h) hL.le
  linarith

theorem linear_energy (slope : ℝ) (n : ℕ) :
    2 * (((n : ℝ)+1)*slope) = (n : ℝ)*slope + ((n : ℝ)+2)*slope := by ring

/-- A witness fixes the least tail containing no more ones. -/
def Tail (row : ℕ → Prop) (w : ℕ) : Prop := ∀ k ≥ w, ¬row k

def First (row : ℕ → Prop) (w : ℕ) : Prop :=
  Tail row w ∧ ∀ u < w, ¬Tail row u

theorem first_unique {row : ℕ → Prop} {w v : ℕ}
    (hw : First row w) (hv : First row v) : w = v := by
  exact le_antisymm (le_of_not_gt fun h => hw.2 v h hv.1)
    (le_of_not_gt fun h => hv.2 w h hw.1)

def Active (bits : ℕ → ℕ → Prop) (n : ℕ) (w : Fin n → ℕ) : Prop :=
  ∀ i : Fin n, First (bits i.val) (w i)

theorem prefix_unique (bits : ℕ → ℕ → Prop) (n : ℕ)
    (w v : Fin n → ℕ) (hw : Active bits n w) (hv : Active bits n v) : w = v :=
  funext fun i => first_unique (hw i) (hv i)

theorem unbounded_prefixes (bits : ℕ → ℕ → Prop) :
    (∀ i, ∃ w, Tail (bits i) w) ↔
    ∀ m : ℕ, ∃ n > m, ∃ w, Active bits n w := by
  classical
  constructor
  · intro h m
    refine ⟨m+1, Nat.lt_succ_self _, fun i => Nat.find (h i.val), ?_⟩
    intro i
    exact ⟨Nat.find_spec (h i.val), fun _ lt => Nat.find_min (h i.val) lt⟩
  · intro h i
    obtain ⟨n, hn, w, hw⟩ := h i
    exact ⟨w ⟨i, hn⟩, (hw ⟨i, hn⟩).1⟩

/-- The three countable quantifier blocks after enumeration.
The witness w encodes a positive sign margin. -/
def Cut (P : ℕ → ℕ → Prop) : Prop := ∃ f, ∀ z, ¬ P f z

theorem sign_blocks (A B C : ℕ → ℕ → Prop)
    (Am Cm : ℕ → ℕ → ℕ → Prop)
    (ha : ∀ f z, A f z ↔ ∃ w, Am f z w)
    (hc : ∀ f z, C f z ↔ ∃ w, Cm f z w) :
    (Cut A → Cut C → Cut B) ↔
      ∀ a c, ∃ i j w b, ∀ k, Am a i w ∨ Cm c j w ∨ ¬ B b k := by
  classical
  constructor
  · intro pass a c
    by_cases left : ∃ i, A a i
    · obtain ⟨i, hi⟩ := left
      obtain ⟨w, hw⟩ := (ha a i).mp hi
      exact ⟨i, 0, w, 0, fun _ => Or.inl hw⟩
    by_cases right : ∃ j, C c j
    · obtain ⟨j, hj⟩ := right
      obtain ⟨w, hw⟩ := (hc c j).mp hj
      exact ⟨0, j, w, 0, fun _ => Or.inr (Or.inl hw)⟩
    obtain ⟨b, hb⟩ := pass ⟨a, not_exists.mp left⟩ ⟨c, not_exists.mp right⟩
    exact ⟨0, 0, 0, b, fun k => Or.inr (Or.inr (hb k))⟩
  · rintro pass ⟨a, left⟩ ⟨c, right⟩
    obtain ⟨i, j, w, b, h⟩ := pass a c
    refine ⟨b, fun k => ?_⟩
    rcases h k with x | y | r
    · exact False.elim (left i ((ha a i).mpr ⟨w, x⟩))
    · exact False.elim (right j ((hc c j).mpr ⟨w, y⟩))
    · exact r

#print axioms sign_blocks
#print axioms rational_midpoint
#print axioms strict_cut_test
#print axioms tail_form
#print axioms finite_failure
#print axioms linear_energy
#print axioms first_unique
#print axioms prefix_unique
#print axioms unbounded_prefixes
end ElectronTest
