import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.SpecialFunctions.Log.Base

/- Finite records in M01 are counted with multiplicity. Equiprobability is an
   explicit modelling assumption when counts are read as probabilities. -/
namespace Mathematics

def scores : ℕ → List ℤ
  | 0 => [0]
  | n+1 => (scores n).map (· + 1) ++ (scores n).map (· - 1)

def squareSum (xs : List ℤ) := (xs.map (fun x => x ^ 2)).sum

theorem branches (xs : List ℤ) :
    squareSum (xs.map (· + 1) ++ xs.map (· - 1)) =
      2 * squareSum xs + 2 * xs.length := by
  induction xs with
  | nil => simp [squareSum]
  | cons x xs ih =>
    simp [squareSum, List.sum_append] at ih ⊢
    linarith

theorem recordCount (n : ℕ) : (scores n).length = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [scores, ih, pow_succ, mul_two]

theorem secondMoment (n : ℕ) :
    squareSum (scores n) = (n : ℤ) * 2 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [scores, branches, recordCount, ih]
    push_cast
    ring

theorem countBound (k : ℤ) (xs : List ℤ) :
    k * (xs.filter (fun x => decide (k ≤ x ^ 2))).length ≤ squareSum xs := by
  induction xs with
  | nil => simp [squareSum]
  | cons x xs ih =>
    by_cases h : k ≤ x ^ 2
    · simp [squareSum, h] at ih ⊢
      linarith
    · simp [squareSum, h] at ih ⊢
      linarith [sq_nonneg x]

theorem oneQuarter (xs : List ℤ) (m : squareSum xs = 100 * (xs.length : ℤ)) :
    4 * ((xs.filter (fun x => decide (400 ≤ x ^ 2))).length : ℤ) ≤ xs.length := by
  linarith [countBound 400 xs]

theorem sevenHeads :
    (∑ n ∈ Finset.range 4, Nat.choose 10 n) = 176 ∧
    (∑ n ∈ Finset.range 11, Nat.choose 10 n) = 1024 := by
  constructor
  · simp [Finset.sum_range_succ, Nat.choose]
  · exact Nat.sum_range_choose 10

/- M02. Reflect part of a dataset in its own mean. The sum of squares
   around any fixed point stays the same, including the whole group's mean. -/
theorem reflect (x y z m c : ℝ) (h : x+y+z = 3*m) :
    (2*m-x)+(2*m-y)+(2*m-z) = x+y+z ∧
    (2*m-x-c)^2+(2*m-y-c)^2+(2*m-z-c)^2 = (x-c)^2+(y-c)^2+(z-c)^2 := by
  constructor
  · linarith
  · linear_combination (4*c-4*m)*h

def counts (xs : List ℕ) (k : ℕ) := (xs.filter (· < k)).length

def totals (xs : List ℕ) := (xs.sum, (xs.map (fun x => ((x : ℤ) - 70)^2)).sum)

theorem threshold :
    let a := [50,50,65,65,95,95]
    let b := [50,50,55,85,85,95]
    totals a = (420,2100) ∧ totals a = totals b ∧
    counts a 60 = 2 ∧ counts b 60 = 3 ∧ counts a 70 = 4 ∧ counts b 70 = 3 := by
  decide

-- M02. Equal to the cutoff counts as passing. Use a real cutoff here.
noncomputable def missed (line : ℝ) (score : ℕ) : ℕ :=
  if (score : ℝ) < line then 1 else 0

theorem scoreReversal (line : ℝ) :
    let a := [50,50,65,65,95,95]
    let b := [50,50,55,85,85,95]
    (b.map (missed line)).sum < (a.map (missed line)).sum ↔
      65 < line ∧ line ≤ 85 := by
  by_cases low : line ≤ 65
  · have later : line ≤ 85 := by linarith
    have last : line ≤ 95 := by linarith
    simp [missed, not_lt.mpr low, not_lt.mpr later, not_lt.mpr last]
  · have first : 50 < line := by linarith
    have before : 55 < line := by linarith
    have after : 65 < line := by linarith
    by_cases hi : line ≤ 85
    · have last : line ≤ 95 := by linarith
      simp [missed, first, before, after, hi, not_lt.mpr hi, not_lt.mpr last]
    · have above : 85 < line := by linarith
      by_cases last : 95 < line
      · simp [missed, first, before, after, hi, above, last]
      · simp [missed, first, before, after, hi, above, last]

theorem newPuzzle :
    let a := [50,50,60,70,95,95]
    let b := [50,50,55,80,90,95]
    totals a = (420,2150) ∧ totals a = totals b ∧ counts a 60 = 2 ∧ counts b 60 = 3 := by
  decide

theorem sameAccuracy :
    99 + 98901 = 990 + 98010 ∧ (99 : ℚ) / (99+999) < 1/10 ∧
    (990 : ℚ) / (990+990) = 1/2 := by norm_num

/- M03–04. Multiplicative growth at integer times and its inverse on the reals. -/
theorem paper (n : ℕ) : 4000 ≤ 2 ^ n ↔ 12 ≤ n := by
  constructor
  · intro h
    by_contra! hf
    have g := pow_le_pow_right₀ (show 1 ≤ (2 : ℕ) by decide) (show n ≤ 11 by omega)
    norm_num at g
    omega
  · intro h
    exact le_trans (show 4000 ≤ (2 : ℕ) ^ 12 by decide)
      (pow_le_pow_right₀ (by decide) h)

theorem compound :
    (100 : ℚ) * (11/10)^3 - 100 * (11/10)^2 > 12 ∧
    (∀ n : ℕ, n ≤ 4 → 100 * (11/10 : ℚ)^n ≤ 100+12*n) ∧
    100 * (11/10 : ℚ)^5 > 160 := by
  refine ⟨by norm_num, ?_, by norm_num⟩
  intro n hn
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 := by omega
  rcases this with rfl|rfl|rfl|rfl|rfl <;> norm_num

-- M03. Per-step gains, then the lead over any fixed line.
theorem gainLowerBound (a r : ℝ) (ha : 0 < a) (hr : 0 < r) (n : ℕ) :
    a*r + n*(a*r^2) ≤ a*(1+r)^(n+1) - a*(1+r)^n := by
  induction n with
  | zero => norm_num; linarith
  | succ n ih =>
    rw [pow_succ (1+r) (n+1)]
    rw [pow_succ (1+r) n] at ih ⊢
    push_cast
    nlinarith [mul_le_mul_of_nonneg_right ih hr.le,
      show 0 ≤ (n : ℝ)*(a*r^2)*r by positivity]

theorem eventuallyAhead (a r p q : ℝ) (ha : 0 < a) (hr : 0 < r) :
    ∃ k : ℕ, ∀ n : ℕ, k ≤ n → p + q*n < a*(1+r)^n := by
  obtain ⟨N, hN⟩ := exists_nat_gt ((q+1-a*r)/(a*r^2))
  have bound : q+1-a*r < N*(a*r^2) := (div_lt_iff₀ (by positivity)).mp hN
  let lead (n : ℕ) := a*(1+r)^n - (p+q*n)
  have step (n : ℕ) (later : N ≤ n) : lead n + 1 ≤ lead (n+1) := by
    have pos : (0:ℝ) < a*r^2 := by positivity
    have t : (N:ℝ) ≤ n := by exact_mod_cast later
    unfold lead
    push_cast
    linarith [mul_le_mul_of_nonneg_right t pos.le, gainLowerBound a r ha hr n]
  have catchup (m : ℕ) : lead N + m ≤ lead (N+m) := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [← Nat.add_assoc]
      push_cast
      linarith [step (N+m) (by omega)]
  obtain ⟨K, enough⟩ := exists_nat_gt (-lead N)
  refine ⟨N+K, ?_⟩
  intro n hn
  obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le (show N ≤ n by omega)
  have later : (K:ℝ) ≤ m := by exact_mod_cast (show K ≤ m by omega)
  have : 0 < lead (N+m) := by linarith [catchup m]
  exact sub_pos.mp this

-- Without a fixed rate, start at 1 and close half the gap to 2 each day.
noncomputable def halfGap : ℕ → ℝ
  | 0 => 1
  | n+1 => halfGap n + (2 - halfGap n)/2

theorem halfGapBounds (n : ℕ) : 0 < halfGap n ∧ halfGap n < 2 := by
  induction n with
  | zero => norm_num [halfGap]
  | succ n ih => rw [halfGap]; constructor <;> linarith

theorem risingButBehind (n : ℕ) :
    (0 < (halfGap (n+1) - halfGap n) / halfGap n) ∧
    halfGap (n+1) < 2 + (n+1 : ℕ) ∧
    ((halfGap 1 - halfGap 0) / halfGap 0 ≠ (halfGap 2 - halfGap 1) / halfGap 1) := by
  rcases halfGapBounds n with ⟨positive, upper⟩
  refine ⟨div_pos ?_ positive, ?_, ?_⟩
  · rw [halfGap]
    linarith
  · have h := (halfGapBounds (n+1)).2
    push_cast
    linarith
  · norm_num [halfGap]

-- A simpler counterexample. The total is unbounded and the gap grows.
theorem halfPoint (n : ℕ) :
    0 < (1/2 : ℝ)/(1+n/2) ∧
    ((2:ℝ)+n) - (1+n/2) = 1+n/2 ∧
    1 + (n:ℝ)/2 < 2+n := by
  refine ⟨by positivity, by ring, ?_⟩
  linarith [Nat.cast_nonneg (α := ℝ) n]

-- A common positive floor suffices, even if individual rates vary.
theorem rateFloor (x : ℕ → ℝ) (r p q : ℝ)
    (ha : 0 < x 0) (hr : 0 < r) (step : ∀ n, x n * (1+r) ≤ x (n+1)) :
    ∃ k : ℕ, ∀ n : ℕ, k ≤ n → p + q*n < x n := by
  have lower (n : ℕ) : x 0 * (1+r)^n ≤ x n := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, ← mul_assoc]
      exact (mul_le_mul_of_nonneg_right ih (by positivity)).trans (step n)
  obtain ⟨k, ahead⟩ := eventuallyAhead (x 0) r p q ha hr
  exact ⟨k, fun n h => (ahead n h).trans_le (lower n)⟩

theorem deduction (n : ℕ) (x d : ℝ) :
    (x-d)*2^n = x*2^n-d*2^n := by ring

theorem inverse (b x t : ℝ) (hb : 0 < b) (h : b ≠ 1) (hx : 0 < x) :
    Real.logb b (b^t) = t ∧ b ^ (Real.logb b x) = x :=
  ⟨Real.logb_rpow hb h, Real.rpow_logb hb h hx⟩

theorem rules (b x y k : ℝ) (hb : 0 < b) (h : b ≠ 1) (hx : 0 < x) (hy : 0 < y) :
    Real.logb b (x*y) = Real.logb b x + Real.logb b y ∧
    Real.logb b (x/y) = Real.logb b x - Real.logb b y ∧
    Real.logb b (x^k) = k * Real.logb b x ∧ b ^ (Real.logb b x + Real.logb b y) = x*y := by
  have hp := Real.logb_mul (b := b) hx.ne' hy.ne'
  refine ⟨hp, Real.logb_div hx.ne' hy.ne', Real.logb_rpow_eq_mul_logb_of_pos hx, ?_⟩
  rw [← hp, Real.rpow_logb hb h (mul_pos hx hy)]

theorem additionFails : Real.logb 2 (8 + 4) ≠ Real.logb 2 8 + Real.logb 2 4 := by
  rw [← Real.logb_mul (by norm_num : (8:ℝ) ≠ 0) (by norm_num : (4:ℝ) ≠ 0)]
  intro heq
  have hc := Real.logb_injOn_pos (by norm_num : (1 : ℝ) < 2)
    (show (8+4:ℝ) ∈ Set.Ioi 0 by norm_num)
    (show (8*4:ℝ) ∈ Set.Ioi 0 by norm_num) heq
  norm_num at hc

/- M05–07. Translate the drawings to lengths or coordinates first. These
   calculations do not by themselves justify the assumptions of similarity. -/
theorem height (p s d h : ℝ) (hs : 0 < s) (hd : 0 < d) :
    p / s = h / d ↔ h = d / s * p := by
  rw [div_eq_div_iff hs.ne' hd.ne']
  field_simp
  constructor <;> intro e <;> linarith

theorem scale (a b c h k : ℝ) :
    k*a+k*b+k*c = k*(a+b+c) ∧ (k*b)*(k*h)/2 = k^2*(b*h/2) := by
  constructor <;> ring

theorem island (x h : ℝ) :
    (h-2 = 2*x/4 ∧ h-2 = 2*(x+20)/6) ↔ x = 40 ∧ h = 22 := by
  constructor
  · rintro ⟨h₁,h₂⟩
    constructor <;> linarith
  · rintro ⟨rfl,rfl⟩
    norm_num

theorem dissection (a b c : ℝ) (h : c^2 = 4*(a*b/2)+(b-a)^2) :
    c^2 = a^2+b^2 := by linarith

theorem altitude (a b c x y : ℝ) (ha : c*x = a^2) (hb : c*y = b^2)
    (hh : x+y = c) : c^2 = a^2+b^2 := by
  rw [← ha, ← hb, ← mul_add, hh, sq]

theorem rightTest (a b x y : ℝ) (hb : 0 < b) (ha : x^2+y^2 = a^2) :
    (b-x)^2+y^2 = a^2+b^2-2*b*x ∧
    ((b-x)^2+y^2 = a^2+b^2 ↔ x = 0) ∧
    ((b-x)^2+y^2 < a^2+b^2 ↔ 0 < x) := by
  have e : (b-x)^2+y^2 = a^2+b^2-2*b*x := by linarith
  refine ⟨e, ?_, ?_⟩
  · rw [e, sub_eq_self]
    simp [hb.ne']
  · rw [e, sub_lt_self_iff]
    exact mul_pos_iff_of_pos_left (by positivity)

theorem sameShape :
    let shortcut := fun x y : ℚ => (x+y)*5/7
    shortcut 8 6 = 10 ∧ shortcut 4 3 = 5 ∧ shortcut 24 7 < 23 ∧
    (24:ℚ)^2 + 7^2 = 25^2 := by norm_num

theorem detour (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h₁ : x ≤ 3) (h₂ : y ≤ 4)
    (h : x < 3 ∨ y < 4) : x^2+y^2 < 5^2 := by
  rcases h with h|h
  · nlinarith
  · nlinarith

theorem radius (l h r : ℝ) (hh : 0 < h) :
    l^2 + |r-h|^2 = r^2 ↔ r = (l^2 + h^2)/(2*h) := by
  rw [sq_abs, eq_div_iff (by positivity)]
  constructor <;> intro e <;> linarith

theorem arches (r : ℝ) :
    (12^2 + |r-4|^2 = r^2 ↔ r = 20) ∧
    (20^2 + |r-8|^2 = r^2 ↔ r = 29) ∧
    (12^2 + |r-36|^2 = r^2 ↔ r = 20) := by
  rw [radius _ _ _ (by norm_num), radius _ _ _ (by norm_num), radius _ _ _ (by norm_num)]
  norm_num

theorem arcOrChord (l d : ℝ) (hl : 0 ≤ l) (hd : 0 ≤ d) (h : l^2+d^2 = 5^2) :
    (l = 3 ↔ d = 4) ∧ (l < 3 ↔ 4 < d) := by
  constructor <;> constructor <;> intro e <;> nlinarith

/- M08. A filled pixel records existence along a viewing direction.
   No edges, depths or opacity differences are encoded. -/
def turn (p : ℝ × ℝ) := (-p.2, p.1)

def distSq (p q : ℝ × ℝ) := (p.1-q.1)^2 + (p.2-q.2)^2

theorem rotation (p q : ℝ × ℝ) :
    turn (turn p) = (-p.1,-p.2) ∧ distSq (turn p) (turn q) = distSq p q := by
  exact ⟨by simp [turn], by simp [distSq, turn]; ring⟩

def visible (x y z : Bool) := ¬(x = true ∧ y = true ∧ z = true)

theorem threeViews :
    ¬visible true true true ∧
    (∀ i j, (∃ k, visible i j k) ∧ (∃ k, visible i k j) ∧ (∃ k, visible k i j)) ∧
    (∀ i j, ¬visible i j true ↔ i = true ∧ j = true) := by
  simp only [visible]
  exact ⟨by simp, fun i j => ⟨⟨false, by simp⟩, ⟨false, by simp⟩, ⟨false, by simp⟩⟩,
    fun i j => by simp⟩

/- M09. A report about three lamps can agree with two different worlds. -/
theorem fourthLamp :
    (∃ works : Fin 4 → Prop, (∀ i, i.val < 3 → works i) ∧ ¬(∀ i, works i)) ∧
    (∃ works : Fin 4 → Prop, (∀ i, i.val < 3 → works i) ∧ (∀ i, works i)) := by
  refine ⟨⟨fun i => i.val < 3, fun _ h => h, ?_⟩,
    ⟨fun _ => True, fun _ _ => trivial, fun _ => trivial⟩⟩
  exact fun h => (by decide : ¬ ((3 : Fin 4).val < 3)) (h 3)

theorem exactRepair (a b : ℕ) (ha : 0 < a) (hb : 0 < b) :
    a + b < a*b ↔ 2 ≤ a ∧ 2 ≤ b ∧ ¬(a = 2 ∧ b = 2) := by
  constructor
  · intro h
    by_cases x : a = 1
    · simp [x] at h
    by_cases y : b = 1
    · simp [y] at h
    refine ⟨by omega, by omega, ?_⟩
    rintro ⟨rfl, rfl⟩
    exact (by decide : ¬((2 : ℕ) + 2 < 2*2)) h
  · rintro ⟨x,y,z⟩
    have big : 3 ≤ b ∨ 3 ≤ a := by omega
    rcases big with h|h
    · nlinarith [Nat.mul_le_mul_right b x, Nat.mul_le_mul_left a y]
    · nlinarith [Nat.mul_le_mul_right b x, Nat.mul_le_mul_left a y]

/- M10. Keep equivalences in both directions. No division by a zero leading
   coefficient, and no replacement of a real root pair by a single root. -/
theorem completeSquare (a b c x : ℝ) (ha : a ≠ 0) :
    a*x^2 + b*x + c = 0 ↔ (2*a*x+b)^2 = b^2-4*a*c := by
  have identity : (2*a*x+b)^2 - (b^2-4*a*c) = 4*a*(a*x^2+b*x+c) := by ring
  rw [← sub_eq_zero (a := (2*a*x+b)^2), identity]
  simp [ha]

theorem realRoots (a b c x : ℝ) (ha : a ≠ 0) :
    a*x^2 + b*x + c = 0 ↔ 0 ≤ b^2-4*a*c ∧
      (x = (-b+√(b^2-4*a*c))/(2*a) ∨ x = (-b-√(b^2-4*a*c))/(2*a)) := by
  rw [completeSquare a b c x ha, eq_div_iff (by simp [ha]), eq_div_iff (by simp [ha])]
  constructor
  · intro h
    have hd : 0 ≤ b^2-4*a*c := h ▸ sq_nonneg (2*a*x+b)
    refine ⟨hd, ?_⟩
    have hs := h.trans (Real.sq_sqrt hd).symm
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp hs with he|he
    · left; linarith
    · right; linarith
  · rintro ⟨hd, h|h⟩
    · rw [show 2*a*x+b = √(b^2-4*a*c) by linarith, Real.sq_sqrt hd]
    · rw [show 2*a*x+b = -√(b^2-4*a*c) by linarith, neg_sq, Real.sq_sqrt hd]

theorem flight (t : ℝ) :
    20*t - 5*t^2 = 20 - 5*(t-2)^2 ∧ 20*t - 5*t^2 ≤ 20 ∧
    (20*t - 5*t^2 = 10 ↔ t = 2 + √2 ∨ t = 2 - √2) := by
  refine ⟨by ring, by nlinarith [sq_nonneg (t-2)], ?_⟩
  have hs := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have he : 20*t - 5*t^2 = 10 ↔ (t-2)^2 = (√2 : ℝ)^2 := by
    constructor <;> intro h <;> linarith
  rw [he, sq_eq_sq_iff_eq_or_eq_neg]
  constructor <;> rintro (h|h)
  · left; linarith
  · right; linarith
  · left; linarith
  · right; linarith

theorem bridge :
    2 - (3:ℝ)^2/8 = 0.875 ∧ √((5:ℝ)^2 - 3^2)-3 = 1 ∧
    |(0.90:ℝ)-0.875| ≤ 0.03 ∧ 0.03 < |(0.90:ℝ)-1| := by
  have hs : √((5:ℝ)^2 - 3^2) = 4 := by
    rw [show (5:ℝ)^2 - 3^2 = 4^2 by norm_num, Real.sqrt_sq (by norm_num)]
  rw [hs]
  norm_num [abs_le, lt_abs]

/- M11. x*y > 0 is the same-branch condition. -/
theorem inverseDirection (k x y : ℝ) (h : x*y > 0) (hlt : x < y) :
    (k/y < k/x ↔ 0 < k) ∧ (k/x < k/y ↔ k < 0) := by
  have hx := left_ne_zero_of_mul h.ne'
  have hy := right_ne_zero_of_mul h.ne'
  have diff : k/x-k/y = k*(y-x)/(x*y) := by
    rw [div_sub_div _ _ hx hy]
    ring
  rw [← sub_pos (a := k/x) (b := k/y), ← sub_neg (a := k/x) (b := k/y), diff]
  constructor
  · rw [lt_div_iff₀ h, zero_mul, mul_pos_iff_of_pos_right (sub_pos.mpr hlt)]
  · rw [div_lt_iff₀ h, zero_mul]
    rw [← neg_pos, ← neg_mul, mul_pos_iff_of_pos_right (sub_pos.mpr hlt), neg_pos]

noncomputable def fare (d w : ℝ) := (if d ≤ 3 then 13 else 13 + 2.5 * (d-3)) + w/2

theorem fareTest (w : ℝ) :
    fare 0 0 = 13 ∧ fare 2 0 = fare 3 0 ∧ fare 4 0 = 15.5 ∧ fare 10 0 = 30.5 ∧
    (fare 10 w = 35.5 ↔ w = 10) ∧ fare 5 6 = 21 := by
  norm_num [fare]
  constructor <;> intro h <;> linarith

theorem separateBoxes (r b : ℕ) (hr : 7 ≤ r*6) (hb : 5 ≤ b*6) :
    3 ≤ r+b ∧ 6+1 = (7:ℕ) ∧ 5 ≤ (6:ℕ) ∧ (7:ℕ)+5 ≤ 2*6 := by omega

/- M14. Metres, minutes, non-negative rates. The last block uses two
   position polynomials, joined at minute 9 without a jump in speed. -/
theorem smoothTrip :
    let a := fun t : ℝ => 200*t
    let b := fun t : ℝ => 20*t^2
    a 0 = b 0 ∧ a 10 = 2000 ∧ a 10 = b 10 ∧
    HasDerivAt a 200 10 ∧ HasDerivAt b 400 10 ∧
    (∀ t, 0 ≤ t → HasDerivAt b (40*t) t ∧ 0 ≤ 40*t) := by
  have hb (t : ℝ) : HasDerivAt (fun x => 20*x^2) (40*t) t := by
    convert ((hasDerivAt_id' t).pow 2).const_mul 20 using 1
    norm_num
    ring
  refine ⟨by norm_num, by norm_num, by norm_num, ?_, ?_, fun t ht => ⟨hb t, by positivity⟩⟩
  · simpa using (hasDerivAt_id' (10:ℝ)).const_mul 200
  · convert hb 10 using 1
    norm_num

noncomputable def early (t : ℝ) := 300*t-(100/9)*t^2
noncomputable def late (t : ℝ) := 1800+100*(t-9)+100*(t-9)^2

theorem approach (t : ℝ) :
    HasDerivAt early (300-(200/9)*t) t ∧ HasDerivAt late (100+200*(t-9)) t := by
  have id := hasDerivAt_id' t
  have ht := id.sub_const 9
  constructor
  · convert (id.const_mul 300).sub ((id.pow 2).const_mul (100/9)) using 1
    norm_num
    ring
  · convert ((ht.const_mul 100).const_add 1800).add ((ht.pow 2).const_mul 100) using 1
    norm_num
    ring

theorem lastMinute :
    early 0 = 0 ∧ early 9 = 1800 ∧ late 9 = early 9 ∧ late 10 = 2000 ∧
    late 10 - late 9 = 200 ∧ HasDerivAt early 100 9 ∧ HasDerivAt late 100 9 ∧
    HasDerivAt late 300 10 ∧ (∀ t : ℝ, t ≤ 9 → 100 ≤ 300-(200/9)*t) ∧
    (∀ t : ℝ, 9 ≤ t → 100 ≤ 100+200*(t-9)) := by
  refine ⟨by norm_num [early], by norm_num [early], by norm_num [early, late],
    by norm_num [late], by norm_num [late], ?_, ?_, ?_, ?_, ?_⟩
  · convert (approach 9).1 using 1
    norm_num
  · convert (approach 9).2 using 1
    norm_num
  · convert (approach 10).2 using 1
    norm_num
  · intro t ht; linarith
  · intro t ht; linarith

theorem capacity (k : ℕ) :
    (∀ n : ℕ, n ≤ 3 → min 10 (2^n) = 2^n ∧ min 12 (2^n) = 2^n) ∧
    (min k (2^4) = 16 ↔ 16 ≤ k) := by
  constructor
  · intro n hn
    have hb := pow_le_pow_right₀ (show 1 ≤ (2 : ℕ) by decide) hn
    exact ⟨min_eq_right (le_trans hb (by decide)), min_eq_right (le_trans hb (by decide))⟩
  · exact min_eq_right_iff

-- M02. Four completed waits and eight individual final waits, in minutes.
noncomputable def lunchMean (w : Fin 8 → ℝ) : ℝ :=
  (1 + 2 + 3 + 6 + ∑ i, w i) / 12

-- Exactly which strict thresholds follow when we only assume a lower bound?
theorem lunchGuarantee (cutoff bound : ℝ) :
    (∀ w : Fin 8 → ℝ, (∀ i, cutoff ≤ w i) → bound < lunchMean w) ↔
      12 * bound < 12 + 8 * cutoff := by
  have constant : (∑ _ : Fin 8, cutoff) = 8 * cutoff := by simp
  constructor
  · intro h
    have low := h (fun _ => cutoff) (fun _ => le_rfl)
    unfold lunchMean at low
    rw [constant] at low
    linarith
  · intro h w hw
    have total : 8 * cutoff ≤ ∑ i, w i := by
      rw [← constant]
      exact Finset.sum_le_sum (fun i _ => hw i)
    unfold lunchMean
    linarith

-- If every remaining student finishes strictly later, equality in the
-- threshold comparison is enough. Real times can be arbitrarily close.
theorem lunchStrict (cutoff bound : ℝ) :
    (∀ w : Fin 8 → ℝ, (∀ i, cutoff < w i) → bound < lunchMean w) ↔
      12 * bound ≤ 12 + 8 * cutoff := by
  have constant (x : ℝ) : (∑ _ : Fin 8, x) = 8 * x := by simp
  constructor
  · intro h
    by_contra! above
    have enough : cutoff < (12 * bound - 12) / 8 := by linarith
    have fails := h (fun _ => (12 * bound - 12) / 8) (fun _ => enough)
    unfold lunchMean at fails
    rw [constant] at fails
    linarith
  · intro h w hw
    have total : 8 * cutoff < ∑ i, w i := by
      rw [← constant]
      exact Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun i _ => hw i)
    unfold lunchMean
    linarith

theorem lunchDeadlines :
    (∀ w : Fin 8 → ℝ, (∀ i, 10 ≤ w i) → 7 < lunchMean w) ∧
    (∃ early late : ℝ, 10 < early ∧ 10 < late ∧
      lunchMean (fun _ => early) = 9 ∧ lunchMean (fun _ => late) = 11) ∧
    (∃ t : ℝ, 8 < t ∧ lunchMean (fun _ => t) = 7) := by
  refine ⟨(lunchGuarantee 10 7).mpr (by norm_num), ⟨12, 15, ?_⟩, ⟨9, ?_⟩⟩ <;>
    norm_num [lunchMean]

-- N03. Two proposed heat requirements per gram, not an uncertainty interval.
theorem meltDisagreement (mass heat lower upper : ℝ) (positive : 0 < mass) :
    (mass * lower ≤ heat ∧ ¬(mass * upper ≤ heat)) ↔
    (lower ≤ heat / mass ∧ heat / mass < upper) := by
  rw [le_div_iff₀ positive, div_lt_iff₀ positive, not_le,
      mul_comm mass lower, mul_comm mass upper]

theorem iceAtThreshold :
    ((50 : ℝ) * 333 ≤ 16675 ∧ ¬((50 : ℝ) * 334 ≤ 16675)) ∧
    (16675 : ℝ) - 50 * 333 = 25 ∧ (50 : ℝ) * 334 - 16675 = 25 := by
  rw [meltDisagreement 50 16675 333 334 (by norm_num)]
  norm_num

-- N06. A rigid tile in cross section, pivoting at the front foot.
-- u measures up the original tile, v back from its front. The direction
-- (s,c) is a unit vector in the first quadrant while the floor allows motion.
theorem tileReach (h s c u v : ℝ) (height : 0 < h) (unit : s^2 + c^2 = 1)
    (right : 0 ≤ s) (above : 0 ≤ c) (up : 0 ≤ u) (top : u ≤ h) (back : 0 ≤ v) :
    u * s - v * c ≤ h ∧ 0 ≤ u * c + v * s ∧
    (u * s - v * c = h ↔ u = h ∧ c = 0) := by
  have bound : s ≤ 1 := by nlinarith [sq_nonneg c]
  have a : u * s - v * c ≤ u * s := sub_le_self _ (mul_nonneg back above)
  have b : u * s ≤ u := mul_le_of_le_one_right up bound
  refine ⟨a.trans (b.trans top), add_nonneg (mul_nonneg up above) (mul_nonneg back right), ?_⟩
  constructor
  · intro hit
    have full : u = h := le_antisymm top (by linarith)
    have one : s = 1 := by
      apply le_antisymm bound
      by_contra! small
      have : u * s < u := mul_lt_of_lt_one_right (by linarith) small
      linarith
    exact ⟨full, by nlinarith⟩
  · rintro ⟨rfl, rfl⟩
    have : s = 1 := by nlinarith
    simp [this]

theorem tileContact (h d v : ℝ) (edge : 0 ≤ v ∧ v ≤ d) :
    (h * 1 - v * 0, h * 0 + v * 1) = (h,v) ∧
    0 ≤ h * 0 + v * 1 ∧ h * 0 + v * 1 ≤ d := by
  simpa using edge

theorem tileDiagonal (s c : ℝ) (unit : s^2 + c^2 = 1)
    (right : 0 ≤ s) (above : 0 ≤ c) :
    (10*s - 2*c)^2 + (10*c + 2*s)^2 = 104 ∧
    (10.1 : ℝ)^2 < 104 ∧ 10*s - 2*c < 10.1 := by
  refine ⟨?_, by norm_num, ?_⟩
  · linear_combination 104 * unit
  · have front := (tileReach 10 s c 10 2 (by norm_num) unit right above
        (by norm_num) le_rfl (by norm_num)).1
    linarith

-- A second vertical face as tall as the first starts at x = gap.
-- The front corner is farthest forward. Every gap up to h is attainable
-- with the corner on that face and no other point projecting beyond it.
theorem feasibleGap (h gap : ℝ) (height : 0 < h) (start : 0 ≤ gap) :
    (∃ s c : ℝ, 0 ≤ s ∧ 0 ≤ c ∧ s^2 + c^2 = 1 ∧
      h*s = gap ∧ h*c ≤ h ∧
      ∀ u v : ℝ, 0 ≤ u → u ≤ h → 0 ≤ v → u*s - v*c ≤ gap) ↔ gap ≤ h := by
  constructor
  · rintro ⟨s,c,r,a,unit,hit,_,_⟩
    have e := (tileReach h s c h 0 height unit r a height.le le_rfl le_rfl).1
    simpa [hit] using e
  · intro ok
    let s := gap / h
    let c := Real.sqrt (1 - s^2)
    have r : 0 ≤ s := div_nonneg start height.le
    have le : s ≤ 1 := (div_le_one height).mpr ok
    have a : 0 ≤ c := Real.sqrt_nonneg _
    have sq : c^2 = 1 - s^2 := Real.sq_sqrt (by nlinarith)
    have unit : s^2 + c^2 = 1 := by linarith
    have hit : h*s = gap := mul_div_cancel₀ gap height.ne'
    refine ⟨s,c,r,a,unit,hit, mul_le_of_le_one_right height.le
      (by nlinarith [sq_nonneg s]), ?_⟩
    intro u v _ hu hv
    exact (sub_le_self _ (mul_nonneg hv a)).trans ((mul_le_mul_of_nonneg_right hu r).trans hit.le)


-- Counting households from deaths and scaling the map can share one assumption.
-- i,o are the inner and outer household counts, p,q their death counts.
theorem sharedEstimate (i o p q : ℝ) (hi : 0 < i) (ho : 0 < o)
    (hp : 0 < p) (hq : 0 ≤ q) :
    (p+q)/(p/i) = i/(p/(p+q)) ∧
    (i/(p/(p+q)) = i+o ↔ p/i = q/o) := by
  have hs : 0 < p+q := by linarith
  constructor
  · rw [div_div_eq_mul_div, div_div_eq_mul_div]
    ring
  · rw [div_div_eq_mul_div]
    rw [div_eq_iff hp.ne', div_eq_div_iff hi.ne' ho.ne']
    constructor <;> intro h <;> linarith

theorem twoWrongEstimates :
    ((3+3) / (3/(11:ℝ)) = 22) ∧ ((11:ℝ)/(3/(3+3)) = 22) ∧ (11:ℝ)+33 = 44 := by
  norm_num

-- Photos at half a second. A smaller absolute error can still exceed tolerance.
theorem twoBadFits :
    let r : ℝ := 8.1
    let t : ℝ := 1/2
    let segment := 15*t
    let curve := 20*t-5*t^2
    (segment = 7.5 ∧ curve = 8.75) ∧
      ((0.1:ℝ) < |segment-r| ∧ |segment-r| < |curve-r|) := by
  norm_num [abs_of_pos, abs_of_neg]

-- M09. In every row with k positive, 41 is a proper divisor.
theorem manyCounterexamples (k : ℕ) (hk : 0 < k) :
    let n := 41*k
    n^2+n+41 = 41*(41*k^2+k+1) ∧ 1 < 41 ∧ 41 < n^2+n+41 := by
  dsimp
  exact ⟨by ring, by decide, by omega⟩

-- N08. Both hypotheses follow three passes. Subsequent excess over
-- a chosen lower bound is halved. Nothing here models dissipation.
noncomputable def passes (b : ℝ) : ℕ → ℝ
  | 0 => 8
  | 1 => 4
  | 2 => 2
  | n+3 => b + (passes b (n+2) - b) / 2

theorem sameReadings :
    passes 0 0 = passes 1 0 ∧ passes 0 1 = passes 1 1 ∧
    passes 0 2 = passes 1 2 ∧
    passes 0 3 = 1 ∧ passes 0 4 = 0.5 ∧ passes 0 5 = 0.25 ∧
    passes 1 3 = 1.5 ∧ passes 1 4 = 1.25 ∧ passes 1 5 = 1.125 := by
  norm_num [passes]

theorem passesAbove (b : ℝ) (small : b < 2) (n : ℕ) :
    b < passes b n ∧ passes b (n+1) < passes b n := by
  have above : ∀ m, b < passes b (m+2) := by
    intro m
    induction m with
    | zero => exact small
    | succ m ih =>
      change b < b + (passes b (m+2) - b) / 2
      linarith
  match n with
  | 0 | 1 =>
    norm_num [passes]
    linarith
  | m+2 =>
    refine ⟨above m, ?_⟩
    change b + (passes b (m+2) - b) / 2 < passes b (m+2)
    linarith [above m]

theorem noSettling :
    ¬ ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, |passes 1 n| < ε := by
  intro close
  obtain ⟨N,h⟩ := close 1 (by norm_num)
  linarith [(passesAbove 1 (by norm_num) N).1, le_abs_self (passes 1 N), h N le_rfl]

-- Nfr. Scores for two dates with outcomes in {0,1}.
noncomputable def brierPair (a b s t : ℝ) : ℝ :=
  ((a-s)^2 + (b-t)^2)/2

theorem reversingDays (a b s t : ℝ) :
    brierPair a b s t = brierPair b a t s ∧
    brierPair a b s t - brierPair b a s t = (a-b)*(t-s) := by
  unfold brierPair
  constructor <;> ring

theorem rainScores :
    brierPair 0.8 0.2 1 0 = 0.04 ∧ brierPair 0.2 0.8 1 0 = 0.64 ∧
    brierPair 0.5 0.5 1 0 = 0.25 := by
  norm_num [brierPair]

-- The display error includes rounding. A slip adds exactly one gram.
def fitsStamp (display add : ℝ) :=
  ∀ actual : ℝ, 0 ≤ actual → |actual - display| ≤ 1 → actual + add ≤ 100

theorem stampUpper (d a : ℝ) (nonneg : 0 ≤ d) :
    fitsStamp d a ↔ d + 1 + a ≤ 100 := by
  constructor
  · intro h
    exact h (d+1) (by linarith) (by rw [add_sub_cancel_left]; norm_num)
  · intro top mass _ err
    linarith [(abs_le.mp err).2]

theorem weighBeforeAfter (d : ℝ) (nonneg : 0 ≤ d) :
    (fitsStamp d 1 ↔ d ≤ 98) ∧ (fitsStamp d 0 ↔ d ≤ 99) := by
  rw [stampUpper d 1 nonneg, stampUpper d 0 nonneg]
  constructor <;> constructor <;> intro h <;> linarith

theorem sameDisplay :
    |(98 : ℝ) - 99| ≤ 1 ∧ |(100 : ℝ) - 99| ≤ 1 ∧
    98 + 1 < (100:ℝ) ∧ (100:ℝ) + 1 > 100 := by norm_num

theorem tenthYear :
    100 * (1.07:ℝ)^2 = 114.49 ∧
    196.715 < 100 * (1.07:ℝ)^10 ∧ 100 * (1.07:ℝ)^10 < 196.725 ∧
    180 < 100 * (1.07:ℝ)^10 ∧ 100 * (1.07:ℝ)^10 < 200 := by norm_num

theorem twoRatios :
    (6 + 2 : ℝ) / (8 + 2) = 0.8 ∧ ((6:ℝ) / 8 + 2/2) / 2 = 0.875 ∧
    (8:ℝ) / 9 > 0.8885 ∧ (8:ℝ) / 9 < 0.8895 ∧
    (8:ℝ) / 9 > 0.875 := by norm_num

theorem flipProportions :
    0.4995 < (175421:ℝ) / 350757 ∧ (175421:ℝ) / 350757 < 0.5005 ∧
    0.5075 < (178079:ℝ) / 350757 ∧ (178079:ℝ) / 350757 < 0.5085 := by norm_num

theorem conditionalRates :
    (100:ℝ) * 0.99 = 99 ∧ ((100000:ℝ) - 100)*0.01 = 999 ∧
    0.0895 < (99:ℝ)/(99+999) ∧ (99:ℝ)/(99+999) < 0.0905 ∧
    (99:ℝ)/(99+100*0.01) = 0.99 := by norm_num

-- M07. Use the area formula as an input. With p = pi, these
-- are outer circumference estimates and their excess over disk differences.
theorem ringExcess (p r h : ℝ) :
    2 * p * (r+h) * h - (p * (r+h)^2 - p * r^2) = p * h^2 := by
  ring

theorem inkEstimate (p : ℝ) (n : ℕ) (hn : 0 < n) :
    (∑ i ∈ Finset.range n,
      (2 * p * (1 + (i:ℝ)/n + 1/n) * (1/n) -
        (p * (1 + (i:ℝ)/n + 1/n)^2 - p * (1 + (i:ℝ)/n)^2))) = p/n := by
  have hn' : (0:ℝ) < n := by positivity
  simp only [ringExcess, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  field_simp

theorem ringTarget (p eps : ℝ) (hp : 0 < p) (he : 0 < eps) (n : ℕ)
    (h : p / eps < (n:ℝ)) : 0 < p/n ∧ p/n < eps := by
  have hn : 0 < (n:ℝ) := lt_trans (div_pos hp he) h
  exact ⟨div_pos hp hn, (div_lt_iff₀ hn).mpr
    (by rw [mul_comm]; exact (div_lt_iff₀ he).mp h)⟩

theorem twoBalances :
    (100:ℝ) * (11/10)^7 < 200 ∧ 200 < (100:ℝ) * (11/10)^8 ∧
    (100:ℝ) + 9 * 10 < 200 ∧ (100:ℝ) + 10 * 10 = 200 := by
  norm_num

-- The two predictions are exact. Errors are absolute, with endpoints allowed.
theorem commonReading (lo hi e : ℝ) (ord : lo ≤ hi) :
    (∃ v : ℝ, |v-lo| ≤ e ∧ |v-hi| ≤ e) ↔ hi-lo ≤ 2*e := by
  constructor
  · rintro ⟨v, hv, hw⟩
    obtain ⟨_, hu⟩ := abs_le.mp hv
    obtain ⟨hl, _⟩ := abs_le.mp hw
    linarith
  · intro h
    refine ⟨(lo+hi)/2, abs_le.mpr ⟨?_, ?_⟩, abs_le.mpr ⟨?_, ?_⟩⟩ <;> linarith

theorem archRuler :
    (¬ ∃ v : ℝ, |v-0.875| ≤ 0.06 ∧ |v-1| ≤ 0.06) ∧
    |(0.94:ℝ)-0.875| ≤ 0.07 ∧ |(0.94:ℝ)-1| ≤ 0.07 ∧
    |(0.9375:ℝ)-0.875| = 0.0625 ∧ |(0.9375:ℝ)-1| = 0.0625 := by
  rw [commonReading _ _ _ (by norm_num)]
  norm_num

theorem boundsForCheckingDecimals :
    (1.22:ℝ)^2 = 1.4884 ∧ (1.23:ℝ)^2 = 1.5129 ∧
    (1.2247:ℝ)^2 < 1.5 ∧ (1.5:ℝ) < 1.2248^2 ∧
    2*(1.45:ℝ)^2-3 = 1.205 ∧ 2*(1.22:ℝ)^2-3 = -0.0232 := by
  norm_num

-- Each row has a distinct ID. The interval includes the start and ends at
-- availability, which can be later than the return. Lens indices begin at 0.
def present (start ready : ℕ → ℝ) (t : ℝ) (i : ℕ) : Prop :=
  start i ≤ t ∧ t < ready i

noncomputable def loansAt (s : Finset ℕ) (start ready : ℕ → ℝ) (t : ℝ) : Finset ℕ := by
  classical
  exact s.filter (present start ready t)

theorem lenses (s : Finset ℕ) (start ready : ℕ → ℝ) (k : ℕ)
    (dur : ∀ i ∈ s, start i < ready i) :
    (∃ give : ℕ → ℕ, (∀ i ∈ s, give i < k) ∧
      ∀ t : ℝ, Set.InjOn give ↑(loansAt s start ready t)) ↔
    ∀ t, (loansAt s start ready t).card ≤ k := by
  classical
  constructor
  · rintro ⟨give, bound, inj⟩ t
    rw [← Finset.card_range k]
    apply Finset.card_le_card_of_injOn give _ (inj t)
    intro i hi
    exact Finset.mem_range.mpr (bound i (Finset.mem_filter.mp hi).1)
  · induction s using Finset.strongInductionOn with
    | _ s ih =>
    intro peak
    by_cases h : s.Nonempty
    · obtain ⟨i, hi, last⟩ := s.exists_max_image start h
      let old := s.erase i
      have sub : old ⊆ s := Finset.erase_subset i s
      have drop (t : ℝ) : loansAt old start ready t ⊆ loansAt s start ready t :=
        Finset.filter_subset_filter _ sub
      obtain ⟨f, bound, used⟩ := ih old (Finset.erase_ssubset hi)
        (fun j hj => dur j (sub hj))
        (fun t => le_trans (Finset.card_le_card (drop t)) (peak t))
      have member : i ∈ loansAt s start ready (start i) :=
        Finset.mem_filter.mpr ⟨hi, le_rfl, dur i hi⟩
      have less : loansAt old start ready (start i) ⊂ loansAt s start ready (start i) :=
        Finset.ssubset_def.mpr ⟨drop _, fun all =>
          Finset.notMem_erase i s (Finset.mem_filter.mp (all member)).1⟩
      have spare : ((loansAt old start ready (start i)).image f).card < (Finset.range k).card := by
        rw [Finset.card_range]
        exact lt_of_le_of_lt Finset.card_image_le
          (lt_of_lt_of_le (Finset.card_lt_card less) (peak _))
      obtain ⟨lens, size, free⟩ := Finset.exists_mem_notMem_of_card_lt_card spare
      have apart (t : ℝ) (j : ℕ) (hj : j ∈ loansAt s start ready t)
          (ne : j ≠ i) (it : i ∈ loansAt s start ready t) : f j ≠ lens := by
        obtain ⟨js, _, ret⟩ := Finset.mem_filter.mp hj
        have active : j ∈ loansAt old start ready (start i) :=
          Finset.mem_filter.mpr ⟨Finset.mem_erase.mpr ⟨ne, js⟩, last j js,
            lt_of_le_of_lt (Finset.mem_filter.mp it).2.1 ret⟩
        exact fun same => free (Finset.mem_image.mpr ⟨j, active, same⟩)
      refine ⟨fun j => if j = i then lens else f j, ?_, ?_⟩
      · intro j hj
        by_cases eq : j = i
        · simpa [eq] using Finset.mem_range.mp size
        · simpa [eq] using bound j (Finset.mem_erase.mpr ⟨eq, hj⟩)
      · intro t a ha b hb eq
        have kept (j : ℕ) (hj : j ∈ loansAt s start ready t) (ne : j ≠ i) :
            j ∈ loansAt old start ready t := by
          obtain ⟨js, jt⟩ := Finset.mem_filter.mp hj
          exact Finset.mem_filter.mpr ⟨Finset.mem_erase.mpr ⟨ne, js⟩, jt⟩
        by_cases ai : a = i <;> by_cases bi : b = i
        · exact ai.trans bi.symm
        · subst a
          exact False.elim (apart t b hb bi ha (by simpa [bi] using eq.symm))
        · subst b
          exact False.elim (apart t a ha ai hb (by simpa [ai] using eq))
        · exact used t (kept a ha ai) (kept b hb bi) (by simpa [ai, bi] using eq)
    · rw [Finset.not_nonempty_iff_eq_empty.mp h]
      exact ⟨fun _ => 0, by simp, by simp [loansAt]⟩

-- Inspection is chosen before seeing the work. Gains are
-- 2 (benefit) - 3 (cost) plus the expected fine avoided.
def auditGain (fine prob : ℝ) := 2 - 3 + fine * prob

theorem oneAudit (p q : ℝ) (once : p + q = 1) :
    auditGain 2 p + auditGain 2 q = 0 ∧
    ¬ (0 < auditGain 2 p ∧ 0 < auditGain 2 q) := by
  unfold auditGain
  constructor
  · linarith
  · rintro ⟨h, j⟩
    linarith

theorem slips :
    auditGain 2 (1/2) = 0 ∧ auditGain 3 (1/2) = 1/2 ∧
    auditGain 2 (2/3) = 1/3 ∧ auditGain 2 (1/3) = -1/3 := by
  norm_num [auditGain]

-- S03. For two positive benefits the sign of the disagreement is
-- controlled by who gets more weight and whose pledge ratio is larger.
theorem weightingGap {p q : ℝ} (hp : 0 < p) (hq : 0 < q) (a b : ℝ) :
    (a / p + b / q) / 2 - (a + b) / (p + q) =
      (q - p) * (a / p - b / q) / (2 * (p + q)) := by
  have hs : 0 < p + q := by positivity
  field_simp
  ring

theorem weightingTie {p q : ℝ} (hp : 0 < p) (hq : 0 < q) (a b : ℝ) :
    (a / p + b / q) / 2 = (a + b) / (p + q) ↔ p = q ∨ a / p = b / q := by
  have hs : 2 * (p + q) ≠ 0 := ne_of_gt (by positivity)
  rw [← sub_eq_zero, weightingGap hp hq, div_eq_zero_iff, or_iff_left hs,
      mul_eq_zero, sub_eq_zero, sub_eq_zero, eq_comm (a := q)]

theorem pledgeTransfer (d : ℝ) :
    ((1.8 + d) + (3.6 - d)) / (2 + 4) = 0.9 ∧
    ((1.8 + d) / 2 + (3.6 - d) / 4) / 2 = 0.9 + d / 8 := by
  constructor <;> ring

theorem pledges :
    ((3:ℝ) + 2.4) / 6 = 0.9 ∧ ((3:ℝ) / 2 + 2.4/4) / 2 = 1.05 ∧
    ((1.8:ℝ) + 0.2) / 2 = 1 ∧ ((3.6:ℝ) - 0.2) / 4 = 0.85 ∧
    ((1:ℝ) + 0.85) / 2 = 0.925 ∧ (288.9:ℝ) / 300 = 0.963 := by norm_num

-- One set of benefits, two sets of pledges. Both averages and the
-- totals agree. Equal individual fractions hold in only the first ledger.
theorem threePledges :
    (2 + 4 + 6 : ℝ) = (3 + 0 + 9) ∧
    (3 + 0 + 9 : ℝ) / (3 + 6 + 9) = 2/3 ∧
    ((2:ℝ)/3 + 4/6 + 6/9) / 3 = 2/3 ∧
    (2:ℝ)/3 = 4/6 ∧ (4:ℝ)/6 = 6/9 ∧
    ((3:ℝ)/3 + 0/6 + 9/9) / 3 = 2/3 ∧ (3:ℝ)/3 ≠ 0/6 := by norm_num

-- Reassign the same fractions of the benefits. The total is invariant
-- precisely when the middle benefit is the mean of the two others.
theorem buildThirdRecord (p q r : ℝ) :
    2*p/3 + 2*q/3 + 2*r/3 = p + 0 + r ↔ p + r = 2*q := by
  constructor <;> intro h <;> linarith

-- M10. There is one unknown time in the photo, not two.
-- Each model has a possible time. No one time works for both.
theorem separatePhotoTimes :
    let ok := fun t y : ℝ => 0.46 ≤ t ∧ t ≤ 0.54 ∧ 8 ≤ y ∧ y ≤ 8.2
    ok 0.46 (20*0.46-5*0.46^2) ∧ ok 0.54 (15*0.54) ∧
    ¬ ∃ t : ℝ, ok t (20*t-5*t^2) ∧ ok t (15*t) := by
  dsimp
  refine ⟨by norm_num, by norm_num, ?_⟩
  rintro ⟨t, ⟨_, hb, _, htop⟩, _, _, hlow, _⟩
  nlinarith [mul_nonneg (show 0 ≤ t by linarith) (sub_nonneg.mpr hb)]

-- Given the very same reading and a tighter, independently justified bound.
theorem recheckClock (t : ℝ) (ha : 0.48 ≤ t) (hb : t ≤ 0.52) :
    15*t ≤ 7.8 ∧ 8.448 ≤ 20*t-5*t^2 := by
  constructor
  · linarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ 3.52 - t by linarith)]

-- M11. A five-minute multiplier r is positive, and two steps halve the gap.
-- A single panel reading can fit both temperatures at half a degree.
theorem coolingOverlap (r : ℝ) (pos : 0 < r) (half : r^2 = 1/2) :
    0.707 < r ∧ r < 0.708 ∧
    |(34.6:ℝ) - 35| ≤ 0.5 ∧ |34.6 - (20 + 20*r)| ≤ 0.5 := by
  have lo : 0.707 < r := by
    by_contra! h
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 0.707 + r by linarith)]
  have hi : r < 0.708 := by
    by_contra! h
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 0.708 + r by linarith)]
  exact ⟨lo, hi, abs_le.mpr ⟨by norm_num, by norm_num⟩,
    abs_le.mpr ⟨by linarith, by linarith⟩⟩

-- Do not use a rounded 34.14 as the true midpoint temperature.
theorem coolingNoOverlap (r y : ℝ) (pos : 0 < r) (half : r^2 = 1/2) :
    (|y - 35| ≤ 0.4 → |y - (20 + 20*r)| > 0.4) ∧
    (|y - 20| ≤ 0.5 → |y - 25| > 0.5) := by
  have hi := (coolingOverlap r pos half).2.1
  constructor
  · intro h
    apply lt_of_lt_of_le _ (le_abs_self _)
    linarith [(abs_le.mp h).1]
  · intro h
    apply lt_of_lt_of_le _ (neg_le_abs _)
    linarith [(abs_le.mp h).2]

-- M04 and the lending desk. Each printed yes/no question may be any
-- membership question. Visitors answer every one of them correctly.
def separatesBooks (books questions : ℕ) : Prop :=
  ∃ card : Fin books → Fin questions → Bool, Function.Injective card

theorem bookQuestions (n q : ℕ) : separatesBooks n q ↔ n ≤ 2 ^ q := by
  have count : Fintype.card (Fin n) ≤ Fintype.card (Fin q → Bool) ↔ n ≤ 2 ^ q := by
    rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin, Fintype.card_fin]
  constructor
  · rintro ⟨card, allDifferent⟩
    exact count.mp (Fintype.card_le_of_injective card allDifferent)
  · intro capacity
    obtain ⟨assignment⟩ := Function.Embedding.nonempty_of_card_le (count.mpr capacity)
    exact ⟨assignment, assignment.injective⟩

theorem minimumQuestions (n q : ℕ) (lower : 2 ^ q < n) (room : n ≤ 2 ^ (q + 1)) :
    separatesBooks n (q+1) ∧ ∀ m, separatesBooks n m → q+1 ≤ m := by
  refine ⟨(bookQuestions _ _).mpr room, ?_⟩
  intro m works
  by_contra! h
  have le : m ≤ q := by omega
  exact (not_le.mpr lower) (le_trans ((bookQuestions _ _).mp works)
    (Nat.pow_le_pow_right (by decide) le))

theorem deskSizes :
    (separatesBooks 4 2 ∧ ∀ m, separatesBooks 4 m → 2 ≤ m) ∧
    (separatesBooks 5 3 ∧ ∀ m, separatesBooks 5 m → 3 ≤ m) ∧
    (separatesBooks 12 4 ∧ ∀ m, separatesBooks 12 m → 4 ≤ m) :=
  ⟨minimumQuestions 4 1 (by decide) (by decide),
   minimumQuestions 5 2 (by decide) (by decide),
   minimumQuestions 12 3 (by decide) (by decide)⟩

/-
Mfr. A segment from a vertex to an interior point of the opposite side
splits the vertex angle into x and y. The unchanged angles are b and c,
and the two angles on the cut edge at the new point are p and q.
All measurements are in degrees. We assume the triangle angle sums,
not the existence of a cut for every choice of measurements.
-/
theorem bothPieces (t x y b c p q : ℝ)
    (hb : 0 < b) (hc : 0 < c) (nb : b ≠ t) (nc : c ≠ t)
    (whole : x + y + b + c = 180) (left : x + b + p = 180)
    (right : y + c + q = 180) :
    ((x = t ∨ b = t ∨ p = t) ∧ (y = t ∨ c = t ∨ q = t)) ↔
      (x = t ∧ y = t) ∨ (t = 90 ∧ p = t ∧ q = t) := by
  have straight : p + q = 180 := by linarith
  simp only [nb, nc, false_or]
  constructor
  · rintro ⟨hx | hp, hy | hq⟩
    · exact Or.inl ⟨hx, hy⟩
    · exfalso
      linarith
    · exfalso
      linarith
    · exact Or.inr ⟨by linarith, hp, hq⟩
  · rintro (⟨hx, hy⟩ | ⟨_, hp, hq⟩)
    · exact ⟨Or.inl hx, Or.inl hy⟩
    · exact ⟨Or.inr hp, Or.inr hq⟩

theorem cutForty (x y b c p q : ℝ)
    (hb : 0 < b) (hc : 0 < c) (nb : b ≠ 40) (nc : c ≠ 40)
    (whole : x + y + b + c = 180) (left : x + b + p = 180)
    (right : y + c + q = 180) :
    ((x = 40 ∨ b = 40 ∨ p = 40) ∧ (y = 40 ∨ c = 40 ∨ q = 40)) ↔
      (x + y = 80 ∧ x = y) := by
  rw [bothPieces 40 x y b c p q hb hc nb nc whole left right]
  constructor
  · rintro (⟨hx, hy⟩ | ⟨h, _⟩)
    · constructor <;> linarith
    · norm_num at h
  · rintro ⟨hs, he⟩
    exact Or.inl ⟨by linarith, by linarith⟩

theorem targetRight :
    (30 : ℝ) + 30 + 60 + 60 = 180 ∧
    (30 : ℝ) + 60 + 90 = 180 ∧ (90 : ℝ) + 90 = 180 ∧
    (30 : ℝ) + 30 ≠ 2 * 90 := by norm_num

-- P03. a and b are the sizes of the two camps among invitees, c and d
-- their replies. The identity needs only the three positive denominators.
theorem replyShift (a b c d : ℝ) (ha : 0 < a) (hb : 0 < b) (hr : 0 < c+d) :
    c/(c+d) - a/(a+b) = a*b/((a+b)*(c+d)) * (c/a - d/b) := by
  have h : 0 < a+b := add_pos ha hb
  field_simp
  ring

theorem replyDirection (a b c d : ℝ) (ha : 0 < a) (hb : 0 < b) (hr : 0 < c+d) :
    a/(a+b) < c/(c+d) ↔ d/b < c/a := by
  rw [div_lt_div_iff₀ (add_pos ha hb) hr, div_lt_div_iff₀ hb ha]
  constructor <;> intro h <;> nlinarith

-- S03. Compute before rounding. A rebate is proportional to the pledge.
noncomputable def kept (target total p : ℝ) : ℝ :=
  p - p * (total - target) / total

theorem retainedSum (target total : ℝ) (pledges : List ℝ) :
    (pledges.map (kept target total)).sum = kept target total pledges.sum := by
  induction pledges with
  | nil => simp [kept]
  | cons a xs ih =>
    rw [List.map_cons, List.sum_cons, List.sum_cons, ih]
    unfold kept
    ring

theorem funded (target : ℝ) (pledges : List ℝ)
    (positive : 0 < target) (enough : target ≤ pledges.sum) :
    (pledges.map (kept target pledges.sum)).sum = target := by
  rw [retainedSum]
  have pos := lt_of_lt_of_le positive enough
  unfold kept
  field_simp
  ring

theorem reportedPledges (total : ℝ)
    (roundsDown : 288.85 ≤ total / 45) (roundsUp : total / 45 < 288.95) :
    4500 < total ∧ 4500 / (45:ℝ) = 100 ∧ 12998.25 ≤ total ∧ total < 13002.75 := by
  constructor
  · linarith
  refine ⟨by norm_num, ?_, ?_⟩ <;> linarith

theorem twoRefunds : kept 200 400 100 = 50 ∧ kept 200 400 300 = 150 := by
  norm_num [kept]

-- S05. With a private cost c and two points per checked page for each
-- writer, skipping pays more in either row, but both prefer two checks
-- to two skips, exactly for costs between two and four.
theorem editingDilemma (c : ℝ) :
    (0 > 2-c ∧ 2 > 4-c ∧ 4-c > 0) ↔ 2 < c ∧ c < 4 := by
  constructor
  · rintro ⟨h, _, r⟩
    constructor <;> linarith
  · rintro ⟨h, r⟩
    refine ⟨?_, ?_, ?_⟩ <;> linarith

-- S06. Measure both amounts in the same divisible basket, at that day's price.
theorem basketChange (cash repaid oldPrice newPrice : ℝ)
    (cashPos : 0 < cash) (oldPos : 0 < oldPrice) (newPos : 0 < newPrice) :
    ((repaid/newPrice) / (cash/oldPrice)) - 1 =
      ((repaid-cash)/cash - (newPrice-oldPrice)/oldPrice) /
        (1 + (newPrice-oldPrice)/oldPrice) := by
  rw [show 1 + (newPrice-oldPrice)/oldPrice = newPrice/oldPrice by field_simp; ring]
  field_simp
  ring

theorem basketNumbers : (103:ℝ)/103 - 1 = 0 ∧ (103:ℝ)/101 - 1 = 2/101 ∧
    1.975 < (100:ℝ)*(2/101) ∧ (100:ℝ)*(2/101) < 1.985 := by norm_num

-- S08. A quote for new funding is not the amount due on an old debt.
theorem newLimit (n : ℝ) :
    (n/90 < 80/100 ↔ n < 72) ∧ (n/90 = 80/100 ↔ n = 72) ∧
    (n/90 > 80/100 ↔ n > 72) := by
  refine ⟨?_, ?_, ?_⟩ <;> constructor <;> intro h <;> linarith

theorem quotedFractions : (63:ℝ)/90 = 0.7 ∧ (72:ℝ)/90 = 0.8 ∧
    (75:ℝ)/90 > 0.8 ∧ (75:ℝ) < 80 := by norm_num

theorem equityReturn (assets debt rate interest : ℝ) (pos : 0 < assets-debt) :
    ((assets * (1+rate) - debt - interest) - (assets-debt))/(assets-debt)
      = assets/(assets-debt)*rate - interest/(assets-debt) := by
  field_simp
  ring

theorem leverageExamples :
    (100:ℝ)/(100-90) = 10 ∧ (10:ℝ)*0.1 = 1 ∧ (10:ℝ)*(-0.1) = -1 ∧
    ((100:ℝ) - 90 - 1 - (100-90))/(100-90) = -0.1 := by norm_num

theorem secondInterest (p r : ℝ) :
    p * (1+r)^2 - (p+p*r*2) = (p*r)*r := by ring

theorem interestExample : (1000:ℝ)+1000*0.05*2 = 1100 ∧
    (1000:ℝ)*(1+0.05)^2 = 1102.5 ∧ (1000:ℝ)*0.05*0.05 = 2.5 := by norm_num

-- M01. Each entry is one history, even if many end with the same score.
-- Equal weighting uses independent fair tosses. Only the strict event is in the limit.
theorem pairOfCards (d : ℝ) : ((d + 1)^2 + (d - 1)^2) / 2 = d^2 + 1 := by
  ring

theorem deviation (n : ℕ) (hn : 0 < n) (heads : ℕ) :
    ((heads:ℝ) - (n-heads:ℝ)) / (2*n) = (heads:ℝ)/n - 0.5 := by
  have h : 0 < (n:ℝ) := by exact_mod_cast hn
  field_simp
  ring

noncomputable def outside (n : ℕ) (ε : ℝ) (xs : List ℤ) : List ℤ :=
  xs.filter (fun d => decide (ε < |(d:ℝ)/(2*n)|))

theorem outsideCost (n : ℕ) (hn : 0 < n) (ε : ℝ) (he : 0 < ε) (xs : List ℤ) :
    (2*(n:ℝ)*ε)^2 * (outside n ε xs).length ≤ (squareSum xs:ℝ) := by
  have p : 0 < 2*(n:ℝ) := by positivity
  induction xs with
  | nil => simp [outside, squareSum]
  | cons d ds ih =>
    by_cases far : ε < |(d:ℝ)/(2*n)|
    · have margin := far
      rw [abs_div, abs_of_pos p, lt_div_iff₀ p, mul_comm] at margin
      have cost : (2*(n:ℝ)*ε)^2 ≤ (d:ℝ)^2 := by
        rw [← sq_abs (d:ℝ)]
        exact pow_le_pow_left₀ (by positivity) margin.le 2
      simp [outside, squareSum, far] at ih ⊢
      linarith
    · simp [outside, squareSum, far] at ih ⊢
      linarith [sq_nonneg (d:ℝ)]

noncomputable def missFraction (ε : ℝ) (n : ℕ) : ℝ :=
  ((outside n ε (scores n)).length:ℝ) / (scores n).length

theorem tailBound (n : ℕ) (hn : 0 < n) (ε : ℝ) (he : 0 < ε) :
    missFraction ε n ≤ 1/(4*n*ε^2) := by
  have h : 0 < (n:ℝ) := by exact_mod_cast hn
  have cost := outsideCost n hn ε he (scores n)
  rw [secondMoment] at cost
  unfold missFraction
  rw [recordCount]
  push_cast at cost ⊢
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  apply le_of_mul_le_mul_left _ h
  linarith only [cost]

theorem fixedMargin (ε : ℝ) (he : 0 < ε) :
    Filter.Tendsto (missFraction ε) Filter.atTop (nhds 0) := by
  apply Metric.tendsto_nhds.mpr
  intro δ hd
  obtain ⟨k, hk⟩ := exists_nat_gt (1 / (4*ε^2*δ))
  refine Filter.eventually_atTop.2 ⟨k, fun n hn => ?_⟩
  have high : 1 / (4*ε^2*δ) < (n:ℝ) := hk.trans_le (by exact_mod_cast hn)
  have pos : (0:ℝ) < n := lt_trans (by positivity) high
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (by unfold missFraction; positivity)]
  apply lt_of_le_of_lt (tailBound n (by exact_mod_cast pos) ε he)
  rw [div_lt_iff₀ (by positivity)]
  rw [div_lt_iff₀ (by positivity)] at high
  linarith only [high]

-- M01. A margin chosen after seeing the flip count can shrink too fast.
theorem scoreForm (n : ℕ) (d : ℤ) (hd : d ∈ scores n) :
    ∃ h : ℤ, d = 2 * h - n := by
  induction n generalizing d with
  | zero =>
    simp [scores] at hd
    exact ⟨0, by omega⟩
  | succ n ih =>
    rw [scores, List.mem_append] at hd
    rcases hd with hd | hd <;> obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hd <;>
      obtain ⟨h, hh⟩ := ih x hx
    · exact ⟨h+1, by omega⟩
    · exact ⟨h, by omega⟩

theorem movingMargin (k : ℕ) :
    missFraction (1/(4*(2*k+1:ℕ))) (2*k+1) = 1 := by
  let n := 2*k+1
  change missFraction (1/(4*(n:ℝ))) n = 1
  have h : 0 < (n:ℝ) := by exact_mod_cast (show 0 < n by omega)
  have each : outside n (1 / (4*n)) (scores n) = scores n := by
    unfold outside
    apply List.filter_eq_self.mpr
    intro d hd
    apply decide_eq_true
    obtain ⟨a, ha⟩ := scoreForm n d hd
    have low : 1 ≤ |(d:ℝ)| := by
      have bound : (1:ℤ) ≤ |d| := by rw [le_abs]; omega
      exact_mod_cast bound
    rw [abs_div, abs_of_pos (show 0 < 2*(n:ℝ) by positivity)]
    rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  unfold missFraction
  rw [each, recordCount]
  exact div_self (by positivity)

-- M05. With O = (0,0), P = (6,3) the third vertex lies at (x,0).
-- The equation uses Euclidean distance. A positive x keeps the ray fixed.
theorem twoVertices (x r : ℝ) (hr : r = 4 ∨ r = 3 ∨ r = 2) :
    (0 < x ∧ (x-6)^2 + 3^2 = r^2) ↔
      (r = 4 ∧ (x = 6 - Real.sqrt 7 ∨ x = 6 + Real.sqrt 7)) ∨
      (r = 3 ∧ x = 6) := by
  have sq := Real.sq_sqrt (show (0:ℝ) ≤ 7 by norm_num)
  have pos := Real.sqrt_nonneg 7
  rcases hr with rfl | rfl | rfl
  · constructor
    · rintro ⟨_, h⟩
      have z : (x-(6-Real.sqrt 7))*(x-(6+Real.sqrt 7)) = 0 := by nlinarith
      exact Or.inl ⟨rfl, (mul_eq_zero.mp z).imp sub_eq_zero.mp sub_eq_zero.mp⟩
    · rintro (⟨_, rfl | rfl⟩ | ⟨h, _⟩)
      · constructor <;> nlinarith
      · constructor <;> nlinarith
      · norm_num at h
  · norm_num
    constructor
    · rintro ⟨_, h⟩
      nlinarith
    · rintro rfl
      norm_num
  · constructor
    · rintro ⟨_, h⟩
      nlinarith [sq_nonneg (x-6)]
    · norm_num

/-- Gap d recorded as 50 cm with resolution r cm, rounding half up. -/
def readsFifty (r d : ℝ) : Prop := 50 - r/2 ≤ d ∧ d < 50 + r/2

theorem rulerResolution :
    (readsFifty 1 49.6 ∧ readsFifty 1 50.1 ∧
      ¬ (49.8 ≤ (49.6 : ℝ) ∧ (49.6 : ℝ) ≤ 50.2) ∧
      (49.8 ≤ (50.1 : ℝ) ∧ (50.1 : ℝ) ≤ 50.2)) ∧
    (∀ d : ℝ, readsFifty 0.1 d → 49.8 ≤ d ∧ d ≤ 50.2) ∧
    (readsFifty 0.1 50.01 ∧ (50.01 : ℝ)^2 ≠ 30^2 + 40^2) := by
  unfold readsFifty
  refine ⟨?_, ?_, ?_⟩
  · norm_num
  · intro d h
    constructor <;> linarith
  · norm_num

/-- With the first strip along the x axis, a right angle means x = 0. -/
theorem twoStrips (x y : ℝ) (h : x^2 + y^2 = 8^2) :
    ((x-6)^2 + y^2 = 10^2 ↔ x = 0) ∧
    (0 < x → (x-6)^2 + y^2 < 10^2) := by
  constructor
  · constructor <;> intro <;> linarith
  · intro
    linarith

/-- The two recorded bounds suffice for comparing the two estimates.
    This conditional calculation does not establish the bounds on pi. -/
theorem compareEstimates (p : ℝ) (lo : 3.1415926 < p) (hi : p < 3.1415927) :
    |3.1415926536 - p| < 0.0000001 ∧
    0.0000002 < 355 / 113 - p ∧
    |3.1415926536 - p| < |355 / 113 - p| := by
  have h : |3.1415926536 - p| < 0.0000001 := by
    rw [abs_lt]
    constructor <;> linarith
  have k : 0.0000002 < 355 / 113 - p := by linarith
  exact ⟨h, k, lt_of_lt_of_le (by linarith : |3.1415926536 - p| < 355 / 113 - p)
    (le_abs_self _)⟩

/-- A weaker goal and a stronger assumption are each easy to prove.
    Neither connects the actual record to a claim about all four. -/
theorem twoCertificates (a b c d : Prop) :
    ((a ∧ b ∧ c) → (a ∧ b ∧ c)) ∧
    ((a ∧ b ∧ c) → d → (a ∧ b ∧ c ∧ d)) ∧
    ((a ∧ b ∧ c) → ((a ∧ b ∧ c ∧ d) ↔ d)) := by
  refine ⟨fun h => h, ?_, ?_⟩
  · exact fun h hd => ⟨h.1, h.2.1, h.2.2, hd⟩
  · intro h
    exact ⟨fun p => p.2.2.2, fun hd => ⟨h.1, h.2.1, h.2.2, hd⟩⟩

/-- Quantifier scope, including the two records that distinguish the
    proposed shorter translation from the actual acceptance condition. -/
theorem lampQuantifier (lit : Fin 4 → Prop) :
    ((∃ i, lit i) ↔ ¬ (∀ i, ¬ lit i)) ∧
    ((¬ ∀ i, lit i) ↔ ∃ i, ¬ lit i) := by
  exact ⟨not_forall_not.symm, not_forall⟩

theorem differentQuestions :
    (∃ lit : Fin 4 → Prop, (∃ i, lit i) ∧ (∀ i, lit i)) ∧
    (∃ lit : Fin 4 → Prop, ¬ (∃ i, lit i) ∧ ¬ (∀ i, lit i)) := by
  exact ⟨⟨fun _ => True, ⟨0, trivial⟩, fun _ => trivial⟩,
    ⟨fun _ => False, fun h => h.choose_spec, fun h => h 0⟩⟩

/-- Two equal half-seconds, each with linear velocity.
    Distances are average velocity times half a second, in centimetres. -/
noncomputable def cartTravel (u : ℝ) := ((20 + u)/2)/2 + ((u + 10)/2)/2

theorem cartMiddle (u : ℝ) :
    cartTravel u = (15 + u)/2 ∧
    (cartTravel u = 15 ↔ u = 15) ∧
    (cartTravel u = 16 ↔ u = 17) ∧
    (10 ≤ u ∧ u ≤ 20 ↔ 12.5 ≤ cartTravel u ∧ cartTravel u ≤ 17.5) := by
  unfold cartTravel
  refine ⟨by ring, ?_, ?_, ?_⟩
  · constructor <;> intro <;> linarith
  · constructor <;> intro <;> linarith
  · constructor <;> intro <;> constructor <;> linarith

theorem cartProgram (s : ℝ) (lo : 12.5 ≤ s) (hi : s ≤ 17.5) :
    10 ≤ 2*s-15 ∧ 2*s-15 ≤ 20 ∧ cartTravel (2*s-15) = s := by
  unfold cartTravel
  exact ⟨by linarith, by linarith, by ring⟩

/-- Ten-kilometre fares under two different waiting rules. Restrict
    to positive billed minutes, so the flat fee actually applies. -/
theorem disjointFares (m : ℕ) (lo : 1 ≤ m) (hi : m ≤ 20) :
    (¬ ∃ charge : ℝ, |charge - (30.5 + (m : ℝ)/2)| ≤ 2 ∧
                       |charge - 35.5| ≤ 2) ↔
      m = 1 ∨ m = 19 ∨ m = 20 := by
  constructor
  · intro noCommon
    by_contra h
    have h1 : (2 : ℝ) ≤ m := by exact_mod_cast (by omega : 2 ≤ m)
    have h2 : (m : ℝ) ≤ 18 := by exact_mod_cast (by omega : m ≤ 18)
    apply noCommon
    refine ⟨(30.5 + (m : ℝ)/2 + 35.5)/2, ?_, ?_⟩ <;>
      rw [abs_le] <;> constructor <;> linarith
  · rintro (rfl | rfl | rfl) ⟨charge, a, b⟩ <;>
      rw [abs_le] at a b <;> norm_num at a <;> linarith

theorem fareTouch (charge : ℝ) :
    (|charge - (30.5 + 0.5*18)| ≤ 2 ∧ |charge - 35.5| ≤ 2) ↔ charge = 37.5 := by
  rw [abs_le, abs_le]
  constructor
  · intro h
    linarith
  · intro h
    subst charge
    norm_num

/-- The next reading rules out the uniform-acceleration triangle, then
    distinguishes the two logs from minute 9 to minute 9.5. -/
theorem clockReading :
    20 * (10 : ℝ)^2 - 20 * 9^2 = 380 ∧
    late (19/2) = 1875 ∧ 200*(19/2) - late (19/2) = 25 ∧
    HasDerivAt late 200 (19/2) ∧ late 10 - late (19/2) = 125 := by
  refine ⟨by norm_num, by norm_num [late], by norm_num [late], ?_, by norm_num [late]⟩
  convert (approach (19/2)).2 using 1
  norm_num

/-- For two linear quarter-minute legs, the trapezoid sums preserve
    the last 125 m precisely when the middle and final speeds satisfy this relation. -/
theorem finishFamily (mid finish : ℝ) :
    (0 ≤ mid ∧ 0 ≤ finish ∧
      (200+mid)/2*(1/4) + (mid+finish)/2*(1/4) = 125) ↔
    0 ≤ mid ∧ mid ≤ 400 ∧ finish = 800 - 2*mid := by
  constructor <;> intro h <;> refine ⟨h.1, ?_, ?_⟩ <;> linarith

theorem finishExamples :
    ∀ p : ℝ × ℝ, p = (250,300) ∨ p = (300,200) ∨ p = (350,100) →
      0 ≤ p.1 ∧ 0 ≤ p.2 ∧
      (200+p.1)/2*(1/4) + (p.1+p.2)/2*(1/4) = 125 := by
  rintro p (rfl | rfl | rfl) <;> norm_num

open Filter Topology

-- M07. The geometry supplies the four hypotheses about the polygons:
-- refinement, a coordinate bound, the right triangle and the two area bounds.
-- Starting with six sides, b k is TWICE the number of sides.
def twiceSides (k : ℕ) : ℝ := 12 * 2^k

theorem polygonLimit {r S : ℝ} (hr : 0 < r) (p d : ℕ → ℝ)
    (refine : Monotone p) (widthHeight : ∀ k, p k ≤ 4 * (2*r))
    (triangle : ∀ k, d k = Real.sqrt (r^2 - (p k / twiceSides k)^2))
    (inner : ∀ k, p k * d k / 2 ≤ S)
    (outer : ∀ k, S ≤ (p k * r / d k) * r / 2) :
    ∃ C, Tendsto p atTop (𝓝 C) ∧ Tendsto d atTop (𝓝 r) ∧ S = C*r/2 := by
  have bound : BddAbove (Set.range p) := by
    refine ⟨4 * (2*r), ?_⟩
    rintro _ ⟨k, rfl⟩
    exact widthHeight k
  let C := ⨆ k, p k
  have hp : Tendsto p atTop (𝓝 C) := tendsto_atTop_ciSup refine bound
  have hb : Tendsto twiceSides atTop atTop := by
    exact (tendsto_pow_atTop_atTop_of_one_lt (show (1:ℝ) < 2 by norm_num)).const_mul_atTop
      (show (0:ℝ) < 12 by norm_num)
  have hd : Tendsto d atTop (𝓝 r) := by
    have ht := (tendsto_const_nhds (x := r^2) |>.sub ((hp.div_atTop hb).pow 2)).sqrt
    simp only [zero_pow (by decide : 2 ≠ 0), sub_zero, Real.sqrt_sq hr.le] at ht
    exact ht.congr fun k => (triangle k).symm
  have hlo : Tendsto (fun k => p k * d k / 2) atTop (𝓝 (C*r/2)) :=
    (hp.mul hd).div_const 2
  have hhi : Tendsto (fun k => (p k * r / d k) * r / 2) atTop (𝓝 (C*r/2)) := by
    have h := ((((hp.mul_const r).div hd hr.ne').mul_const r).div_const 2)
    simpa only [mul_div_cancel_right₀ C hr.ne'] using h
  exact ⟨C, hp, hd, le_antisymm (ge_of_tendsto hhi (Eventually.of_forall outer))
    (le_of_tendsto hlo (Eventually.of_forall inner))⟩

-- The same area estimate supplies both ratios. Multiplying a positive
-- underestimate by a positive conversion factor preserves its direction.
theorem diskEstimate (r S : ℝ) (hr : 0 < r) :
    (2 * (S/r)) / (2*r) = 4 * (S/(2*r)^2) ∧
    (∀ A : ℝ, S < A → 2*(S/r) < 2*(A/r)) := by
  constructor
  · field_simp
    ring
  · exact fun _ h => mul_lt_mul_of_pos_left (div_lt_div_of_pos_right h hr) (by norm_num)

theorem liuRatios :
    (314:ℝ)/400 = 157/200 ∧ 2*(314:ℝ)/10 = 62.8 ∧ (62.8:ℝ)/20 = 157/50 ∧
    |(3141:ℝ) - 1000*3.14| ≤ 2 ∧ |(3141:ℝ) - 1000*3.1416| ≤ 2 := by
  norm_num [abs_of_nonneg, abs_of_nonpos]

/- One exact sampling time, one observed height, and one of two prescribed paths.
   The first path joins the endpoints of the second at times 0 and T. -/
def straightDot (T t : ℝ) := (20 - 5 * T) * t
def curvedDot (t : ℝ) := 20 * t - 5 * t ^ 2

theorem dotSeparation (T t : ℝ) :
    curvedDot t - straightDot T t = 5 * T ^ 2 / 4 - 5 * (t - T / 2) ^ 2 := by
  unfold curvedDot straightDot
  ring

theorem bestDotTime (T t : ℝ) :
    curvedDot t - straightDot T t ≤ 5 * T ^ 2 / 4 ∧
    (curvedDot t - straightDot T t = 5 * T ^ 2 / 4 ↔ t = T / 2) := by
  rw [dotSeparation]
  refine ⟨by linarith [sq_nonneg (t - T / 2)], ?_⟩
  constructor
  · intro h
    have hz : (t - T / 2) ^ 2 = 0 := by linarith
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp hz)
  · intro h
    rw [h]
    ring

theorem singleDotReading (T e : ℝ) (duration : 0 < T) (err : 0 ≤ e) :
    (∃ t, 0 ≤ t ∧ t ≤ T ∧
      ¬ ∃ r, |r - straightDot T t| ≤ e ∧ |r - curvedDot t| ≤ e) ↔
    e < 5 * T ^ 2 / 8 := by
  constructor
  · rintro ⟨t, ht, bound, distinct⟩
    by_contra! h
    have above : 0 ≤ curvedDot t - straightDot T t := by
      unfold curvedDot straightDot
      nlinarith [mul_nonneg ht (sub_nonneg.mpr bound)]
    have top := (bestDotTime T t).1
    apply distinct
    refine ⟨(straightDot T t + curvedDot t) / 2, ?_, ?_⟩ <;>
      rw [abs_le] <;> constructor <;> linarith
  · intro h
    refine ⟨T / 2, by linarith, by linarith, ?_⟩
    rintro ⟨r, a, b⟩
    linarith [(abs_le.mp a).2, (abs_le.mp b).1, (bestDotTime T (T / 2)).2.mpr rfl]

theorem touchingDotReadings :
    |(9.3 : ℝ) - straightDot 1.2 0.6| = 0.9 ∧ |(9.3 : ℝ) - curvedDot 0.6| = 0.9 := by
  norm_num [straightDot, curvedDot, abs_of_nonpos, abs_of_nonneg]

end Mathematics

