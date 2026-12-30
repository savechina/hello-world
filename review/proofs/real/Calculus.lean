import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Abs
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Calculus.Deriv.MeanValue

/- M12. Time is real. For the physical examples, use positive times with both
   readings available and consistent units. The algebra alone does not imply
   that any measured distance or volume actually follows one of these laws. -/
open Filter Topology

namespace Calculus

def reading (a b t : ℝ) := b + a * t ^ 2

-- Never cancel at zero. The conversion from a rate to a derivative below
-- uses a punctured neighborhood, so Lean's convention about 0⁻¹ is immaterial.
theorem secant (a b t h : ℝ) (step : h ≠ 0) :
    (reading a b (t + h) - reading a b t) / h = a * (2 * t + h) := by
  unfold reading
  field_simp
  ring

theorem squareError (t h : ℝ) (step : h ≠ 0) :
    |((t+h)^2 - t^2) / h - 2*t| = |h| := by
  have q : ((t+h)^2 - t^2) / h = 2*t + h := by
    simpa [reading] using secant 1 0 t h step
  rw [q, add_sub_cancel_left]

theorem derivativeFromTwoReadings (a b t : ℝ) :
    HasDerivAt (reading a b) (a * (2*t)) t := by
  apply hasDerivAt_iff_tendsto_slope_zero.mpr
  have limit : Tendsto (fun h : ℝ => a * (2*t+h)) (𝓝[≠] 0) (𝓝 (a * (2*t))) := by
    have ct : Continuous (fun h : ℝ => a * (2*t+h)) :=
      continuous_const.mul (continuous_const.add continuous_id)
    simpa using (ct.continuousWithinAt (x := 0) (s := {0}ᶜ)).tendsto
  apply limit.congr'
  filter_upwards [self_mem_nhdsWithin] with h step
  rw [smul_eq_mul, mul_comm h⁻¹, ← div_eq_mul_inv]
  exact (secant a b t h step).symm

theorem bike :
    HasDerivAt (fun t : ℝ => t ^ 2) 6 3 ∧
    HasDerivAt (fun t : ℝ => t ^ 2) 8 4 ∧
    ((3.1:ℝ)^2 - 3^2) / 0.1 = 6.1 ∧
    ((3.01:ℝ)^2 - 3^2) / 0.01 = 6.01 ∧
    ((3.001:ℝ)^2 - 3^2) / 0.001 = 6.001 ∧
    ((2.9:ℝ)^2 - 3^2) / (-0.1) = 5.9 := by
  refine ⟨?_, ?_, ?_⟩
  · convert derivativeFromTwoReadings 1 0 3 using 1
    · funext t
      simp [reading]
    · norm_num
  · convert derivativeFromTwoReadings 1 0 4 using 1
    · funext t
      simp [reading]
    · norm_num
  · norm_num

theorem tank :
    HasDerivAt (reading 1 5) 12 6 ∧
    reading 1 5 7 - reading 1 5 6 = 13 ∧
    (∀ b, HasDerivAt (reading 3 b) 12 2) ∧
    (∀ b, HasDerivAt (reading 3 b) 18 3) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · convert derivativeFromTwoReadings 1 5 6 using 1
    norm_num
  · norm_num [reading]
  · intro b
    convert derivativeFromTwoReadings 3 b 2 using 1
    norm_num
  · intro b
    convert derivativeFromTwoReadings 3 b 3 using 1
    norm_num

theorem cusp :
    ¬ DifferentiableAt ℝ (fun x : ℝ => |x|) 0 ∧
    (∀ h : ℝ, h < 0 → |h| / h = -1) ∧
    (∀ h : ℝ, 0 < h → |h| / h = 1) := by
  refine ⟨not_differentiableAt_abs_zero, ?_, ?_⟩
  · intro h hh
    rw [abs_of_neg hh, neg_div, div_self (ne_of_lt hh)]
  · intro h hh
    rw [abs_of_pos hh, div_self (ne_of_gt hh)]

theorem cubeStep (b t h : ℝ) (step : h ≠ 0) :
    ((b+(t+h)^3) - (b+t^3)) / h = 3*t^2 + 3*t*h + h^2 := by
  field_simp
  ring

theorem cubeRate (b t : ℝ) :
    HasDerivAt (fun x : ℝ => b + x ^ 3) (3*t^2) t := by
  simpa [Pi.pow_def] using ((hasDerivAt_id' t).pow 3).const_add b

/- M13. Four minutes, rate 2+3t liters per minute. k terms, width w.
   Offset zero chooses each left endpoint and offset one the right. -/
def rate (t : ℝ) := 2 + 3*t

noncomputable def estimate (n : ℕ) (x : ℕ → ℝ) :=
  ∑ i ∈ Finset.range n, rate (x i) * (4 / n)

noncomputable def points (n : ℕ) (offset : ℝ) (i : ℕ) := (i + offset) * (4 / n)

theorem partialSum (w offset : ℝ) (k : ℕ) :
    (∑ i ∈ Finset.range k, rate ((i + offset) * w) * w) =
      k * w * (2 + 3 * offset * w) + 3/2 * w^2 * k * ((k : ℝ)-1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih, Nat.cast_succ]
    unfold rate
    ring

theorem uniformEstimate (n : ℕ) (positive : 0 < n) (offset : ℝ) :
    estimate n (points n offset) = 32 + (2*offset-1) * 24 / n := by
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr positive
  unfold estimate points
  rw [partialSum]
  field_simp
  ring

theorem bounds (n : ℕ) (positive : 0 < n) :
    estimate n (points n 0) = 32 - 24 / n ∧
    estimate n (points n 1) = 32 + 24 / n ∧
    estimate n (points n 1) - estimate n (points n 0) = 48 / n := by
  rw [uniformEstimate n positive 0, uniformEstimate n positive 1]
  constructor
  · ring
  constructor <;> ring

theorem table :
    estimate 4 (points 4 0) = 26 ∧ estimate 4 (points 4 1) = 38 ∧
    estimate 8 (points 8 0) = 29 ∧ estimate 8 (points 8 1) = 35 ∧
    estimate 10 (points 10 1) = 34.4 ∧ estimate 25 (points 25 1) = 32.96 ∧
    estimate 100 (points 100 1) = 32.24 ∧ estimate 1000 (points 1000 1) = 32.024 := by
  norm_num [uniformEstimate]

theorem finerCanBeWorse :
    estimate 1 (points 1 (1/2)) = 32 ∧ estimate 2 (points 2 1) = 44 := by
  norm_num [uniformEstimate]

theorem minimumCount (n : ℕ) (positive : 0 < n) :
    |estimate n (points n 1) - 32| < 0.1 ↔ 241 ≤ n := by
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr positive
  rw [(bounds n positive).2.1, add_sub_cancel_left, abs_of_pos (by positivity),
    div_lt_iff₀ hn]
  have round : (24 : ℝ) < 0.1*n ↔ (240:ℝ) < n := by constructor <;> intro h <;> linarith
  rw [round]
  have cast : (240:ℝ) < n ↔ (240:ℕ) < n := by exact_mod_cast Iff.rfl
  rw [cast]
  omega

def validTags (n : ℕ) (x : ℕ → ℝ) :=
  ∀ i ∈ Finset.range n, points n 0 i ≤ x i ∧ x i ≤ points n 1 i

theorem monotoneSum (n : ℕ) (x y : ℕ → ℝ)
    (h : ∀ i ∈ Finset.range n, x i ≤ y i) :
    estimate n x ≤ estimate n y := by
  apply Finset.sum_le_sum
  intro i hi
  have hr : rate (x i) ≤ rate (y i) := by unfold rate; linarith [h i hi]
  exact mul_le_mul_of_nonneg_right hr (by positivity)

theorem anyTags (n : ℕ) (positive : 0 < n) (x : ℕ → ℝ) (hx : validTags n x) :
    |estimate n x - 32| ≤ 24 / n := by
  have lo := monotoneSum n _ _ (fun i hi => (hx i hi).1)
  have hi := monotoneSum n _ _ (fun i hi => (hx i hi).2)
  rw [(bounds n positive).1] at lo
  rw [(bounds n positive).2.1] at hi
  rw [abs_le]
  constructor <;> linarith

theorem allChoicesConverge (x : ℕ → ℕ → ℝ)
    (hx : ∀ n, 0 < n → validTags n (x n)) :
    Tendsto (fun n => estimate n (x n)) atTop (𝓝 32) := by
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  obtain ⟨m, hm⟩ := exists_nat_gt (24 / ε)
  apply eventually_atTop.mpr
  refine ⟨m+1, ?_⟩
  intro n hmn
  have positive : 0 < n := by omega
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr positive
  have hmn' : (m:ℝ) ≤ n := Nat.cast_le.mpr (by omega)
  rw [Real.dist_eq]
  apply lt_of_le_of_lt (anyTags n positive _ (hx n positive))
  rw [div_lt_iff₀ hn]
  exact (div_lt_iff₀' hε).mp (lt_of_lt_of_le hm hmn')

-- The "same increment" argument does not require equal initial values.
theorem sameIncrease (F G f : ℝ → ℝ) {a b : ℝ} (hab : a < b)
    (hF : ContinuousOn F (Set.Icc a b)) (hG : ContinuousOn G (Set.Icc a b))
    (dF : ∀ t ∈ Set.Ioo a b, HasDerivAt F (f t) t)
    (dG : ∀ t ∈ Set.Ioo a b, HasDerivAt G (f t) t) :
    F b - F a = G b - G a := by
  have zero : ∀ t ∈ Set.Ioo a b, HasDerivAt (F - G) 0 t := by
    intro t ht
    simpa using (dF t ht).sub (dG t ht)
  obtain ⟨c, _, h⟩ := exists_hasDerivAt_eq_slope (F - G) (fun _ => 0) hab (hF.sub hG) zero
  have eq := (eq_div_iff (sub_ne_zero.mpr hab.ne')).mp h
  simp only [Pi.sub_apply, zero_mul] at eq
  linarith

-- Derivative of the actual accumulated quantity at an interior time.
theorem localRate (f : ℝ → ℝ) {a t b : ℝ} (ht : t ∈ Set.Ioo a b)
    (hc : ContinuousOn f (Set.Icc a b)) :
    HasDerivAt (fun u => ∫ s in a..u, f s) (f t) t := by
  have hi : ContinuousOn f (Set.uIcc a t) := by
    rw [Set.uIcc_of_le ht.1.le]
    exact hc.mono (fun _ h => ⟨h.1, le_trans h.2 ht.2.le⟩)
  have at_t := hc.continuousAt (Icc_mem_nhds ht.1 ht.2)
  apply intervalIntegral.integral_hasDerivAt_right hi.intervalIntegrable _ at_t
  exact ContinuousAt.stronglyMeasurableAtFilter isOpen_Ioo
    (fun _ h => hc.continuousAt (Icc_mem_nhds h.1 h.2)) t ht

-- The short interval estimate also applies when one of the readings is
-- right at an endpoint. It supplies continuity before using a mean value.
theorem boundedIncrement {a b M : ℝ} (f : ℝ → ℝ)
    (hc : ContinuousOn f (Set.Icc a b)) (bound : ∀ u ∈ Set.Icc a b, ‖f u‖ ≤ M)
    {x y : ℝ} (hx : x ∈ Set.Icc a b) (hy : y ∈ Set.Icc a b) :
    |(∫ t in a..y, f t) - (∫ t in a..x, f t)| ≤ M * |y - x| := by
  have int {s t : ℝ} (hs : s ∈ Set.Icc a b) (ht : t ∈ Set.Icc a b) :
      IntervalIntegrable f MeasureTheory.volume s t :=
    (hc.mono (Set.uIcc_subset_Icc hs ht)).intervalIntegrable
  have ha : a ∈ Set.Icc a b := ⟨le_rfl, hx.1.trans hx.2⟩
  rw [← intervalIntegral.integral_add_adjacent_intervals (int ha hx) (int hx hy),
      add_sub_cancel_left, ← Real.norm_eq_abs]
  exact intervalIntegral.norm_integral_le_of_norm_le_const
    (fun u hu => bound u (Set.uIcc_subset_Icc hx hy (Set.uIoc_subset_uIcc hu)))

theorem accumulationContinuous {a b : ℝ} {f : ℝ → ℝ} (hc : ContinuousOn f (Set.Icc a b)) :
    ContinuousOn (fun x => ∫ t in a..x, f t) (Set.Icc a b) := by
  obtain ⟨M, bound⟩ := isCompact_Icc.exists_bound_of_continuousOn hc
  have h : 0 < |M| + 1 := by positivity
  apply Metric.continuousOn_iff.mpr
  intro x hx ε hε
  refine ⟨ε / (|M| + 1), div_pos hε h, ?_⟩
  intro y hy hxy
  rw [Real.dist_eq] at hxy ⊢
  refine (boundedIncrement f hc bound hx hy).trans_lt ?_
  have up : M ≤ |M| + 1 := by linarith [le_abs_self M]
  refine (mul_le_mul_of_nonneg_right up (abs_nonneg (y-x))).trans_lt ?_
  rw [mul_comm]
  exact (lt_div_iff₀ h).mp hxy

-- Modifying a single endpoint leaves all interior derivatives unchanged.
theorem endpointJump :
    ∃ G : ℝ → ℝ, (∀ t ∈ Set.Ioo (0:ℝ) 1, HasDerivAt G 0 t) ∧ G 1 - G 0 = 5 := by
  refine ⟨fun u => if u < 1 then 0 else 5, ?_, by norm_num⟩
  intro t ht
  apply (hasDerivAt_const t (0:ℝ)).congr_of_eventuallyEq
  filter_upwards [gt_mem_nhds ht.2] with u hu
  exact if_pos hu

-- Use the same argument as the chapter, including the endpoint check.
theorem fundamental {a b : ℝ} (hab : a ≤ b) (F f : ℝ → ℝ)
    (hc : ContinuousOn F (Set.Icc a b))
    (hd : ∀ t ∈ Set.Ioo a b, HasDerivAt F (f t) t)
    (rateContinuous : ContinuousOn f (Set.Icc a b)) :
    (∫ t in a..b, f t) = F b - F a := by
  rcases hab.eq_or_lt with rfl | lt
  · simp
  have h := sameIncrease (fun x => ∫ t in a..x, f t) F f lt
    (accumulationContinuous rateContinuous) hc
    (fun _ ht => localRate f ht rateContinuous) hd
  simpa using h

noncomputable def volume (t : ℝ) := 2*t + (3/2)*t^2

theorem flowQuotient (t h : ℝ) (step : h ≠ 0) :
    (volume (t+h) - volume t) / h = rate t + 3/2*h := by
  unfold volume rate
  field_simp
  ring

theorem flowDerivative (t : ℝ) : HasDerivAt volume (rate t) t := by
  have hx := (hasDerivAt_id' t).const_mul 2
  have hq := ((hasDerivAt_id' t).pow 2).const_mul (3/2)
  convert hx.add hq using 1
  norm_num [rate]
  ring

theorem fourMinuteTotal : (∫ t in (0:ℝ)..4, rate t) = 32 := by
  have d : Differentiable ℝ volume := fun t => (flowDerivative t).differentiableAt
  have cr : Continuous rate := continuous_const.add (continuous_const.mul continuous_id)
  rw [fundamental (by norm_num : (0 : ℝ) ≤ 4) volume rate
    d.continuous.continuousOn (fun t _ => flowDerivative t) cr.continuousOn]
  norm_num [volume]

theorem fromSumsToIntegral (x : ℕ → ℕ → ℝ)
    (hx : ∀ n, 0 < n → validTags n (x n)) :
    Tendsto (fun n => estimate n (x n)) atTop (𝓝 (∫ t in (0:ℝ)..4, rate t)) := by
  rw [fourMinuteTotal]
  exact allChoicesConverge x hx

/- Beyond the linear example. Arbitrary tags, including endpoints. The only
   mesh hypothesis is that eventually *every* width is below each δ > 0. -/
open MeasureTheory

theorem oneStrip {f : ℝ → ℝ} {l r x η : ℝ} (hlr : l ≤ r)
    (integrable : IntervalIntegrable f MeasureTheory.volume l r)
    (close : ∀ y ∈ Set.Icc l r, |f x - f y| ≤ η) :
    |f x * (r-l) - (∫ y in l..r, f y)| ≤ η * (r-l) := by
  have h : ∀ y ∈ Set.uIoc l r, ‖f x - f y‖ ≤ η := by
    rw [Set.uIoc_of_le hlr]
    intro y hy
    rw [Real.norm_eq_abs]
    exact close y (Set.Ioc_subset_Icc_self hy)
  have bound := intervalIntegral.norm_integral_le_of_norm_le_const h
  have ec : IntervalIntegrable (fun _ => f x) MeasureTheory.volume l r :=
    continuous_const.intervalIntegrable _ _
  rw [intervalIntegral.integral_sub ec integrable, intervalIntegral.integral_const,
      smul_eq_mul, mul_comm (r - l), Real.norm_eq_abs, abs_of_nonneg (sub_nonneg.mpr hlr)] at bound
  exact bound

theorem taggedLimit {a b : ℝ} (hab : a ≤ b) (f : ℝ → ℝ)
    (hc : ContinuousOn f (Set.Icc a b)) (p x : ℕ → ℕ → ℝ)
    (ends : ∀ n, 0 < n → p n 0 = a ∧ p n n = b)
    (inside : ∀ n i, i < n → a ≤ p n i ∧ p n i ≤ x n i ∧
        x n i ≤ p n (i+1) ∧ p n (i+1) ≤ b)
    (mesh : ∀ δ : ℝ, 0 < δ → ∀ᶠ n in atTop, ∀ i < n, p n (i+1) - p n i < δ) :
    Tendsto (fun n => ∑ i ∈ Finset.range n, f (x n i) * (p n (i+1) - p n i))
      atTop (𝓝 (∫ y in a..b, f y)) := by
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  let η := ε / (b-a+1)
  have den : 0 < b-a+1 := by linarith
  have hη : 0 < η := div_pos hε den
  have small : η * (b-a) < ε := by
    have e : η * (b-a+1) = ε := div_mul_cancel₀ ε (ne_of_gt den)
    linarith
  have unif := isCompact_Icc.uniformContinuousOn_of_continuous hc
  obtain ⟨δ, hδ, near⟩ := Metric.uniformContinuousOn_iff.mp unif η hη
  filter_upwards [eventually_gt_atTop (0 : ℕ), mesh δ hδ] with n hn narrow
  have integ : ∀ i < n, IntervalIntegrable f MeasureTheory.volume (p n i) (p n (i+1)) := by
    intro i hi
    obtain ⟨left, xl, xr, right⟩ := inside n i hi
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le (xl.trans xr)]
    exact hc.mono (Set.Icc_subset_Icc left right)
  have parts := intervalIntegral.sum_integral_adjacent_intervals (a := p n) integ
  rw [(ends n hn).1, (ends n hn).2] at parts
  rw [Real.dist_eq, ← parts, ← Finset.sum_sub_distrib]
  apply lt_of_le_of_lt _ small
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  have lengths : (∑ i ∈ Finset.range n, η * (p n (i+1) - p n i)) = η * (b - a) := by
    rw [← Finset.mul_sum, Finset.sum_range_sub, (ends n hn).1, (ends n hn).2]
  rw [← lengths]
  apply Finset.sum_le_sum
  intro i hi
  have lt := Finset.mem_range.mp hi
  obtain ⟨left, xl, xr, right⟩ := inside n i lt
  apply oneStrip (xl.trans xr) (integ i lt)
  intro y hy
  rw [← Real.dist_eq]
  apply le_of_lt
  apply near (x n i) ⟨left.trans xl, xr.trans right⟩ y ⟨left.trans hy.1, hy.2.trans right⟩
  rw [Real.dist_eq, abs_lt]
  constructor <;> linarith [hy.1, hy.2, narrow i lt]

-- M12. In this law an absolute reading can accidentally equal the desired
-- increment. The criterion is for the chosen pair of times, not every pair.
theorem wrongInterval (b t h : ℝ) :
    reading 1 b (t + h) - reading 1 b t = reading 1 b h ↔ b = 2 * t * h := by
  unfold reading
  constructor <;> intro hyp <;> linarith

theorem tenthSecond :
    reading 1 0 0.1 = 0.01 ∧
    reading 1 0 (3 + 0.1) - reading 1 0 3 = 0.61 ∧
    (∀ b v t h : ℝ, (b + v * (t + h)) - (b + v * t) = b + v * h ↔ b = 0) ∧
    (4 + 6 * (0.1 : ℝ)) - 4 = 0.6 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · norm_num [reading]
  · norm_num [reading]
  · intros
    constructor <;> intro hyp <;> linarith
  · norm_num

-- The new meter in the reading guide. This one apparent success at t = 3
-- cannot be repeated by choosing a different positive time step.
theorem changedMeter :
    reading 1 0.6 0.1 = 0.61 ∧
    reading 1 0.6 3.1 - reading 1 0.6 3 = 0.61 ∧
    reading 1 0.6 0.2 = 0.64 ∧
    reading 1 0.6 3.2 - reading 1 0.6 3 = 1.24 ∧
    (∀ h : ℝ, reading 1 0.6 (3+h) - reading 1 0.6 3 = reading 1 0.6 h ↔ h = 0.1) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · norm_num [reading]
  · norm_num [reading]
  · norm_num [reading]
  · norm_num [reading]
  · intro h
    rw [wrongInterval]
    constructor <;> intro hyp <;> linarith

-- M13. This bound applies even at either end of the four-minute record.
theorem pipeShortWindow {x y : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 4)
    (hy : y ∈ Set.Icc (0:ℝ) 4) (distance : |y-x| ≤ 0.01) :
    |(∫ t in (0:ℝ)..y, rate t) - (∫ t in (0:ℝ)..x, rate t)| ≤ 0.14 := by
  have cr : Continuous rate := continuous_const.add (continuous_const.mul continuous_id)
  have bound : ∀ t ∈ Set.Icc (0:ℝ) 4, ‖rate t‖ ≤ 14 := by
    intro t ht
    rw [Real.norm_eq_abs, abs_le]
    unfold rate
    constructor <;> linarith [ht.1, ht.2]
  exact (boundedIncrement rate cr.continuousOn bound hx hy).trans (by linarith)

-- M10. Check the elementary trapezoid calculation independently using M13.
-- A uniform change from 20 to 20 - k*b in b seconds.
theorem constantDeceleration (k : ℝ) {b : ℝ} (hb : 0 ≤ b) :
    (∫ t in (0:ℝ)..b, 20 - k * t) = b * ((20 + (20 - k * b)) / 2) := by
  let distance : ℝ → ℝ := fun t => 20 * t - k / 2 * t^2
  have dv (t : ℝ) : HasDerivAt distance (20 - k * t) t := by
    have linear := (hasDerivAt_id' t).const_mul 20
    have quad := ((hasDerivAt_id' t).pow 2).const_mul (k/2)
    convert linear.sub quad using 1
    norm_num
    ring
  have cont : Differentiable ℝ distance := fun t => (dv t).differentiableAt
  have cv : Continuous (fun t : ℝ => 20 - k * t) :=
    continuous_const.sub (continuous_const.mul continuous_id)
  rw [fundamental hb distance _ cont.continuous.continuousOn (fun t _ => dv t)
      cv.continuousOn]
  unfold distance
  ring

noncomputable def earlySlow (t : ℝ) := max (20 - 20 * t) 10

theorem sameSpeedsDifferentRise :
    earlySlow 0 = 20 - 10*0 ∧ earlySlow 1 = 20 - 10*1 ∧
    (∀ t ∈ Set.Icc (0:ℝ) 1, 10 ≤ 20 - 10*t ∧ 10 ≤ earlySlow t) ∧
    (∫ t in (0:ℝ)..1, 20 - 10*t) = 15 ∧
    (∫ t in (0:ℝ)..1, earlySlow t) = 12.5 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · norm_num [earlySlow]
  · norm_num [earlySlow]
  · intro t ht
    exact ⟨by linarith [ht.2], le_max_right _ _⟩
  · rw [constantDeceleration 10 (by norm_num : (0:ℝ) ≤ 1)]
    norm_num
  · have first : Set.EqOn earlySlow (fun t => 20 - 20*t) (Set.uIcc (0:ℝ) 0.5) := by
      rw [Set.uIcc_of_le (by norm_num : (0:ℝ) ≤ 0.5)]
      exact fun t ht => max_eq_left (by linarith [ht.2])
    have second : Set.EqOn earlySlow (fun _ => 10) (Set.uIcc (0.5:ℝ) 1) := by
      rw [Set.uIcc_of_le (by norm_num : (0.5:ℝ) ≤ 1)]
      exact fun t ht => max_eq_right (by linarith [ht.1])
    have cv : Continuous earlySlow :=
      (continuous_const.sub (continuous_const.mul continuous_id)).max continuous_const
    rw [← intervalIntegral.integral_add_adjacent_intervals
         (cv.intervalIntegrable 0 0.5) (cv.intervalIntegrable 0.5 1),
         intervalIntegral.integral_congr first, intervalIntegral.integral_congr second,
         constantDeceleration 20 (by norm_num : (0:ℝ) ≤ 0.5), intervalIntegral.integral_const]
    norm_num [smul_eq_mul]

-- The two photographs are timed exactly. u counts seconds from the target.
-- Positions in metres need not start at zero. Setting d to zero is a model
-- assumption, not something the two photographs can certify.
def strip (b v a d u : ℝ) := b + v * u + a * u^2 + d * u^3

theorem stripRate (b v a d t : ℝ) :
    HasDerivAt (strip b v a d) (v + 2*a*t + 3*d*t^2) t := by
  have linear := ((hasDerivAt_id' t).const_mul v).const_add b
  have square := ((hasDerivAt_id' t).pow 2).const_mul a
  have cube := ((hasDerivAt_id' t).pow 3).const_mul d
  convert (linear.add square).add cube using 1
  ring

theorem stripPair (b v a d h : ℝ) (hh : 0 < h) :
    HasDerivAt (strip b v a d) v 0 ∧
    (strip b v a d h - strip b v a d (-h)) / (2*h) = v + d*h^2 := by
  constructor
  · simpa using stripRate b v a d 0
  · unfold strip
    field_simp
    ring

theorem roundedPair (b v a h x y : ℝ) (hh : 0 < h)
    (early : |x - strip b v a 0 (-h)| ≤ 0.5)
    (late : |y - strip b v a 0 h| ≤ 0.5) :
    |(y - x) / (2*h) - v| ≤ 1 / (2*h) := by
  have hp : 0 < 2*h := by positivity
  rw [div_sub' hp.ne', abs_div, abs_of_pos hp, div_le_div_iff_of_pos_right hp]
  unfold strip at early late
  rw [abs_le] at early late ⊢
  constructor <;> linarith

theorem shortPairAmbiguous :
    (∀ v : ℝ, v = 5.2 ∨ v = 6.8 →
       |6 - strip 9 v 0 0 (-0.5)| < 0.5 ∧ |12 - strip 9 v 0 0 0.5| < 0.5) ∧
    (∀ w : ℝ, |w - 5.2| > 0.6 ∨ |w - 6.8| > 0.6) := by
  constructor
  · rintro v (rfl | rfl) <;> norm_num [strip, abs_lt]
  · intro w
    by_cases far : |w - 5.2| > 0.6
    · exact Or.inl far
    · have near := abs_le.mp (not_lt.mp far)
      exact Or.inr (by linarith [neg_le_abs (w-6.8)])

theorem samePhotos :
    (∀ u ∈ Set.Icc (-1:ℝ) 1, 0 < 6 + 2*u ∧ 0 < 5 + 2*u + 3*u^2) ∧
    (∀ u : ℝ, u = -1 ∨ u = 0 ∨ u = 1 →
        strip 9 6 1 0 u = strip 9 5 1 1 u) ∧
    strip 9 6 1 0 (-1) = 4 ∧ strip 9 6 1 0 1 = 16 ∧
    ((16:ℝ) - 4) / 2 = 6 ∧ ((1:ℝ) / 2) < 0.6 := by
  refine ⟨?_, ?_, ?_⟩
  · intro u hu
    constructor <;> linarith [hu.1, sq_nonneg u]
  · rintro u (rfl | rfl | rfl) <;> norm_num [strip]
  · norm_num [strip]

theorem thirdPhoto :
    strip 9 6 1 0 (-0.5) = 6.25 ∧ strip 9 5 1 1 (-0.5) = 6.625 ∧
    strip 9 6 1 0 0.5 = 12.25 ∧ strip 9 5 1 1 0.5 = 11.875 ∧
    |(6:ℝ) - 6.25| < 0.5 ∧ |(7:ℝ) - 6.625| < 0.5 ∧
    |(12:ℝ) - 12.25| < 0.5 ∧ |(12:ℝ) - 11.875| < 0.5 := by
  norm_num [strip, abs_lt]

-- An accurate time stamp can matter more than extra decimal places.
theorem correctedTime :
    strip 18 10 0 0 (-1) = 8 ∧ strip 18 10 0 0 0.5 = 23 ∧
    strip 16 12 4 0 (-1) = 8 ∧ strip 16 12 4 0 0.5 = 23 ∧
    ((23:ℝ)-8)/2 = 7.5 ∧
    (∀ u ∈ Set.Icc (-1:ℝ) 1, 0 < 12 + 2*4*u) ∧
    (∀ w : ℝ, |w - 10| > 0.6 ∨ |w - 12| > 0.6) := by
  refine ⟨by norm_num [strip], by norm_num [strip], by norm_num [strip],
    by norm_num [strip], by norm_num, ?_, ?_⟩
  · intro u hu
    linarith [hu.1]
  · intro w
    by_cases far : |w - 10| > 0.6
    · exact Or.inl far
    · have near := abs_le.mp (not_lt.mp far)
      exact Or.inr (by linarith [neg_le_abs (w-12)])

-- FAQ. u is signed time in seconds relative to the five-second mark.
def joined (u : ℝ) := 25 + 10*u + 0.1*|u|

theorem threeReadings :
    (4.9:ℝ)^2 = 24.01 ∧ (5:ℝ)^2 = 25 ∧ (5.1:ℝ)^2 = 26.01 ∧
    joined (-0.1) = 24.01 ∧ joined 0 = 25 ∧ joined 0.1 = 26.01 ∧
    (joined 0.1 - joined (-0.1)) / (5.1 - 4.9) = 10 ∧
    ((9.61:ℝ) - 9) / 0.1 = 6.1 ∧ (9.61:ℝ) / 3.1 = 3.1 := by
  norm_num [joined, abs_of_pos]

theorem joinedRates :
    (∀ u : ℝ, u < 0 → (joined u - joined 0) / u = 9.9) ∧
    (∀ u : ℝ, 0 < u → (joined u - joined 0) / u = 10.1) := by
  constructor
  · intro u hu
    rw [joined, joined, abs_zero, abs_of_neg hu]
    rw [div_eq_iff (ne_of_lt hu)]
    ring
  · intro u hu
    rw [joined, joined, abs_zero, abs_of_pos hu]
    rw [div_eq_iff (ne_of_gt hu)]
    ring

theorem onlySquareHasRate :
    HasDerivAt (fun t : ℝ => t ^ 2) 10 5 ∧ ¬ DifferentiableAt ℝ joined 0 := by
  constructor
  · convert derivativeFromTwoReadings 1 0 5 using 1
    · funext t
      simp [reading]
    · norm_num
  · intro h
    have lin : DifferentiableAt ℝ (fun u : ℝ => 25 + 10*u) 0 := by fun_prop
    apply not_differentiableAt_abs_zero
    have extract : (abs : ℝ → ℝ) =
        fun u => 10 * (joined u - (25 + 10*u)) := by
      funext u
      unfold joined
      ring
    rw [extract]
    exact (h.sub lin).const_mul 10


def altered (h : ℝ) := (5 + h)^2 + (h + 0.1)*h*(h - 0.1)

theorem sameThreeSmooth :
    altered (-0.1) = 24.01 ∧ altered 0 = 25 ∧ altered 0.1 = 26.01 ∧
    altered 0.05 - (5.05:ℝ)^2 = -0.000375 ∧
    ∀ h : ℝ, h ≠ 0 → (altered h - altered 0)/h = 9.99 + h + h^2 := by
  unfold altered
  norm_num
  intro h hne
  rw [div_eq_iff hne]
  ring

theorem differentSpeed : HasDerivAt altered 9.99 0 := by
  apply hasDerivAt_iff_tendsto_slope_zero.mpr
  have limit : Tendsto (fun h : ℝ => 9.99 + h + h^2) (𝓝[≠] 0) (𝓝 9.99) := by
    have ct : Continuous (fun h : ℝ => 9.99 + h + h^2) := by fun_prop
    simpa using (ct.continuousWithinAt (x := 0) (s := {0}ᶜ)).tendsto
  apply limit.congr'
  filter_upwards [self_mem_nhdsWithin] with h step
  rw [smul_eq_mul, mul_comm h⁻¹, ← div_eq_mul_inv, zero_add]
  exact (sameThreeSmooth.2.2.2.2 h step).symm

theorem distanceIncreases (u v : ℝ) (h : -0.1 ≤ u) (order : u < v) :
    altered u < altered v := by
  have eq : altered v - altered u =
      (v-u) * (9.99 + u + v + u^2 + u*v + v^2) := by unfold altered; ring
  have bound : 0 < 9.99 + u + v + u^2 + u*v + v^2 := by
    nlinarith [sq_nonneg (u + v), sq_nonneg u, sq_nonneg v]
  exact sub_pos.mp (eq.symm ▸ mul_pos (sub_pos.mpr order) bound)

-- M13. Leave the first two minutes intact. Whatever the common
-- contribution from the remaining minutes, two legitimate tags in
-- the first strip still give totals twelve liters apart.
theorem wideStrip (rest : ℝ) :
    2 * rate 0 = 4 ∧ 2 * rate 2 = 16 ∧
    (2 * rate 2 + rest) - (2 * rate 0 + rest) = 12 := by
  unfold rate
  constructor
  · norm_num
  constructor
  · norm_num
  ring

theorem wideStripObstruction (r : ℕ → ℝ) (total : ℝ) :
    ¬ (Tendsto (fun n => 2 * rate 0 + r n) atTop (𝓝 total) ∧
       Tendsto (fun n => 2 * rate 2 + r n) atTop (𝓝 total)) := by
  rintro ⟨h₁, h₂⟩
  have h := h₂.sub h₁
  simp only [sub_self, (wideStrip _).2.2] at h
  have absurd : (12 : ℝ) = 0 := tendsto_nhds_unique tendsto_const_nhds h
  norm_num at absurd

-- M14. The slope term and the constant offset can be chosen independently.
def displayAt (a b t : ℝ) : ℝ := t^2 + a*(t-6) + b

theorem displayStep (a b h : ℝ) (hn : h ≠ 0) :
    (displayAt a b (6+h) - displayAt a b 6) / h = 12+a+h := by
  unfold displayAt
  rw [div_eq_iff hn]
  ring

theorem displayReading (a b : ℝ) :
    displayAt a b 6 = 36+b ∧ HasDerivAt (displayAt a b) (12+a) 6 := by
  constructor
  · unfold displayAt
    ring
  apply hasDerivAt_iff_tendsto_slope_zero.mpr
  have limit : Tendsto (fun h : ℝ => 12+a+h) (𝓝[≠] 0) (𝓝 (12+a)) := by
    have ct : Continuous (fun h : ℝ => 12+a+h) := by fun_prop
    simpa using (ct.continuousWithinAt (x := 0) (s := {0}ᶜ)).tendsto
  apply limit.congr'
  filter_upwards [self_mem_nhdsWithin] with h hne
  rw [smul_eq_mul, mul_comm h⁻¹, ← div_eq_mul_inv]
  exact (displayStep a b h hne).symm

theorem displayCheck :
    displayAt 0 0 6 = 36 ∧ displayAt 0 7 6 = 43 ∧ displayAt 1 0 6 = 36 ∧
    displayAt 0 0 6.1 - 36 = 1.21 ∧ displayAt 0 7 6.1 - 43 = 1.21 ∧
    displayAt 1 0 6.1 - 36 = 1.31 ∧
    HasDerivAt (displayAt 0 0) 12 6 ∧ HasDerivAt (displayAt 0 7) 12 6 ∧
    HasDerivAt (displayAt 1 0) 13 6 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  all_goals try norm_num [displayAt]
  · simpa [displayAt] using (displayReading 0 0).2
  · simpa [displayAt] using (displayReading 0 7).2
  · have h := (displayReading 1 0).2
    norm_num at h
    exact h

-- A decisive reading requires more than unequal distances. Both numbers
-- must avoid the half-centimetre boundary on the appropriate side.
def shows (reading displayed : ℝ) : Prop := |reading - displayed| < 0.005

theorem centimetreReadings :
    shows (5.05 ^ 2) 25.50 ∧ shows (altered 0.05) 25.50 ∧
    (5.071 : ℝ)^2 = 25.715041 ∧ altered 0.071 = 25.714688911 ∧
    shows (5.071 ^ 2) 25.72 ∧ shows (altered 0.071) 25.71 ∧
    shows (5.071 ^ 2 - 0.0001) 25.71 ∧ shows (altered 0.071 - 0.0001) 25.71 := by
  norm_num [altered, shows, abs_lt]

-- Check that the counterexamples actually move forward, including at the
-- endpoints. These are differences, so there is no differentiability premise.
theorem stripOrder (x y : ℝ) (hx : -1 ≤ x) (xy : x < y) :
    strip 9 5 1 1 x < strip 9 5 1 1 y ∧
    strip 16 12 4 0 x < strip 16 12 4 0 y := by
  have cube : 0 < y^3 - x^3 := by
    have sq : 0 < (y-x)^2 := sq_pos_of_pos (sub_pos.mpr xy)
    have factor : 0 < x^2+x*y+y^2 := by nlinarith [sq_nonneg (x+y)]
    have eq : y^3-x^3 = (y-x)*(x^2+x*y+y^2) := by ring
    exact eq.symm ▸ mul_pos (sub_pos.mpr xy) factor
  have t : 0 < (y-x)*(5+y+x) := mul_pos (sub_pos.mpr xy) (by linarith)
  have u : 0 < (y-x)*(12+4*(y+x)) := mul_pos (sub_pos.mpr xy) (by linarith)
  unfold strip
  constructor <;> linarith

/-- Cards 1 and 2. The finite gain and tangent rate can disagree with
    different parts of the same explanation. -/
theorem cornerCheck :
    reading 1 5 3.1 - reading 1 5 3 = 0.61 ∧
    reading 1 5 3 - reading 1 5 2.9 = 0.59 ∧
    reading 1 5 3.1 - reading 1 5 3 ≠ 6*0.1 ∧
    HasDerivAt (reading 1 5) 6 3 := by
  refine ⟨by norm_num [reading], by norm_num [reading], by norm_num [reading], ?_⟩
  convert derivativeFromTwoReadings 1 5 3 using 1
  norm_num

/-- Card 3. The integral gives the increase, for any starting volume. -/
theorem tankRecovery (v t : ℝ) (ht : 0 ≤ t) :
    HasDerivAt (reading 1 v) (2*t) t ∧
    (∫ u in (0:ℝ)..t, 2*u) = t^2 ∧ v + t^2 = reading 1 v t := by
  have slope (u : ℝ) : HasDerivAt (reading 1 v) (2*u) u := by
    simpa using derivativeFromTwoReadings 1 v u
  have d : Differentiable ℝ (reading 1 v) := fun u => (slope u).differentiableAt
  refine ⟨slope t, ?_, by simp [reading]⟩
  rw [fundamental ht (reading 1 v) (fun u => 2*u)
    d.continuous.continuousOn (fun u _ => slope u)
    (continuous_const.mul continuous_id).continuousOn]
  simp [reading]

/-- Card 4. Linear interpolation between successive *whole* minutes is
    an added restriction for this construction, not a condition on all pumps. -/
noncomputable def tankEnd (b c : ℝ) :=
  5 + (0+b)/2 + (b+4)/2 + (4+c)/2 + (c+8)/2

theorem tankSchedules (b c : ℝ) (hb : b ∈ Set.Icc (0:ℝ) 4) (hc : c ∈ Set.Icc (4:ℝ) 8) :
    tankEnd b c = 13+b+c ∧ tankEnd b c ∈ Set.Icc (17:ℝ) 25 ∧
    (22 ≤ tankEnd b c ↔ 9 ≤ b+c) := by
  have h : tankEnd b c = 13+b+c := by unfold tankEnd; ring
  rcases hb with ⟨a,d⟩
  rcases hc with ⟨e,f⟩
  refine ⟨h, ?_, ?_⟩
  · constructor <;> linarith
  · constructor <;> intro <;> linarith

theorem extraSample :
    tankEnd 2 6 = 21 ∧ tankEnd 4 6 = 23 ∧ tankEnd 4 4 = 21 ∧
    tankEnd 4 5 = 22 ∧ tankEnd 2 7 = 22 := by
  norm_num [tankEnd]

/-- The gauge reports r. Both endpoints of its error band are allowed. -/
theorem tankGauge (r : ℝ) :
    ((∀ a : ℝ, |a-r| ≤ 0.5 → 22 ≤ a) ↔ 22.5 ≤ r) ∧
    ((∀ a : ℝ, |a-r| ≤ 0.5 → a < 22) ↔ r < 21.5) := by
  constructor <;> constructor
  · intro ok
    have h := ok (r-0.5) (by rw [abs_le]; constructor <;> linarith)
    linarith
  · intro h a e
    linarith [(abs_le.mp e).1]
  · intro ok
    have h := ok (r+0.5) (by rw [abs_le]; constructor <;> linarith)
    linarith
  · intro h a e
    linarith [(abs_le.mp e).2]

-- M12. Equal spacing cancels the distance readings, even though the
-- quotients with one endpoint fixed disagree. The signed position is x.
theorem equalDistances (h : ℝ) (positive : 0 < h) :
    (|h| - |-h|) / (2*h) = 0 ∧
    (|(0 : ℝ)| - |-h|) / h = -1 ∧ (|h| - |(0 : ℝ)|) / h = 1 ∧
    (h - -h) / (2*h) = 1 := by
  have ne : h ≠ 0 := ne_of_gt positive
  rw [abs_neg, abs_of_pos positive, abs_zero]
  refine ⟨by simp, ?_, ?_, ?_⟩
  · rw [zero_sub, neg_div, div_self ne]
  · rw [sub_zero, div_self ne]
  · rw [sub_neg_eq_add, ← two_mul, div_self (by positivity)]

theorem symmetricButNoRate :
    (∀ h : ℝ, 0 < h → (|h| - |-h|) / (2*h) = 0) ∧
    ¬ DifferentiableAt ℝ (fun x : ℝ => |x|) 0 :=
  ⟨fun h positive => (equalDistances h positive).1, cusp.1⟩

-- The car's positions are measured in cm. h is time in seconds relative
-- to t = 2. A freely chosen multiple of h(h² − 1) is invisible at the
-- three sampling times. This is a family of laws, not a fit to new data.
def carLaw (k h : ℝ) := (2 * (2 + h) + 1)^2 + k * h * (h^2 - 1)

theorem carSamples (k : ℝ) :
    carLaw k (-1) = 9 ∧ carLaw k 0 = 25 ∧ carLaw k 1 = 49 := by
  norm_num [carLaw]

theorem carSlope (k h : ℝ) (step : h ≠ 0) :
    (carLaw k h - carLaw k 0) / h = 20 + 4*h + k*(h^2 - 1) := by
  unfold carLaw
  field_simp
  ring

theorem carVelocity (k : ℝ) : HasDerivAt (carLaw k) (20-k) 0 := by
  have eq : carLaw k = strip 25 (20-k) 4 k := by
    funext h
    unfold carLaw strip
    ring
  rw [eq]
  simpa using stripRate 25 (20-k) 4 k 0

theorem carRetest :
    HasDerivAt (carLaw 4) 16 0 ∧ HasDerivAt (carLaw 0) 20 0 ∧
    HasDerivAt (carLaw (-4)) 24 0 ∧
    carLaw 0 0.1 = 27.04 ∧ (carLaw 0 0.1 - carLaw 0 0) / 0.1 = 20.4 ∧
    carLaw 4 0.5 = 34.5 ∧ carLaw 0 0.5 = 36 ∧ carLaw (-4) 0.5 = 37.5 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · convert carVelocity 4 using 1
    norm_num
  · simpa using carVelocity 0
  · convert carVelocity (-4) using 1
    norm_num
  · norm_num [carLaw]

end Calculus
