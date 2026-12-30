import Std

/- Philosophy. Hypotheses below model the rules of the exercise.
   Factual premises (membership, the survey records, missing tests and observed times)
   still need evidence. -/
namespace Reasoning

theorem noLabel {Product : Type} (meets labeled : Product → Prop)
    (rule : ∀ x, meets x → labeled x) (a : Product) (absent : ¬ labeled a) :
    ¬ meets a :=
  fun ok => absent (rule a ok)

-- Two products, both acceptable. Exactly one carries a label.
theorem onlyIsDifferent :
    ∃ meets labeled : Bool → Prop, (∀ x, labeled x → meets x) ∧
      labeled true ∧ meets false ∧ ¬labeled false :=
  ⟨fun _ => True, fun b => b = true, fun _ _ => trivial, rfl, trivial, by decide⟩

-- Reversing a sufficient condition fails even for a nonempty roster.
theorem incompleteList :
    ∃ listed eligible : Bool → Prop, (∀ x, listed x → eligible x) ∧
      listed true ∧ ¬listed false ∧ eligible false :=
  ⟨fun b => b = true, fun _ => True, fun _ _ => trivial, rfl, by decide, trivial⟩

theorem squareOnRestrictedDomain (n : Int) (pos : 0 < n) : 0 < n * n :=
  Int.mul_pos pos pos

theorem squareCounterexample : ¬ (∀ n : Int, 0 < n * n) :=
  fun universal => (by decide : ¬ (0 : Int) < 0 * 0) (universal 0)

theorem squareExactly (n : Int) : 0 < n * n ↔ n ≠ 0 := by
  constructor
  · intro h e
    subst n
    exact (by decide : ¬ (0 : Int) < 0 * 0) h
  · intro h
    cases Int.lt_or_gt_of_ne h with
    | inl hn => exact Int.mul_pos_of_neg_of_neg hn hn
    | inr hp => exact squareOnRestrictedDomain n hp

-- A ratio is compared by cross multiplication with positive denominators.
theorem survey (unseen : Nat) (within : unseen ≤ 400) :
    16 * 500 ≤ (80 + unseen) * 100 ∧ (80 + unseen) * 100 ≤ 96 * 500 ∧
    ((80 + unseen) * 100 = 80 * 500 ↔ unseen = 320) := by
  omega

-- Equal group sizes, six controls right, four known right in the other group.
theorem missing (correct : Nat) (within : correct ≤ 5) :
    4 ≤ 4 + correct ∧ 4 + correct ≤ 9 ∧
    (4 + correct = 6 ↔ correct = 2) ∧ (4 + correct > 6 ↔ correct ≥ 3) := by
  omega

theorem scoreChanges (a b c d : Int) : (b - a) - (d - c) = (b - d) - (a - c) := by
  omega

-- P02. "At least one edition" includes a two-edition day.
theorem editions (paper digital : Prop) :
    ((paper ∨ digital) → ¬paper → digital) ∧
    (((paper ∨ digital) → digital → ¬paper) ↔ ¬(paper ∧ digital)) := by
  constructor
  · intro published absent
    exact published.resolve_left absent
  · constructor
    · intro rule both
      exact rule (.inr both.2) both.2 both.1
    · intro exclusive _ online printed
      exact exclusive ⟨printed, online⟩

/- P04. These are counts of cards, not frequencies in a population. -/
theorem changeThePile (farmers : Nat) (fits : farmers ≤ 90) :
    (8 * 90 > farmers * 10 ↔ farmers < 72) ∧
    (2 * 8 > 8 + farmers ↔ farmers < 8) ∧
    8 * 90 > 18 * 10 ∧ 2 * 8 < 8 + 18 ∧ 2 * 8 > 8 + 3 ∧ 8 + farmers ≤ 98 := by
  omega

theorem meanCanHideError (price distance : Nat) (ok : distance ≤ price) :
    (price - distance + (price + distance)) / 2 = price ∧
    ((price - (price - distance)) + ((price + distance) - price)) / 2 = distance := by
  omega

/- P06. The badge report is fixed. There is no further premise
   connecting the number of readers at the side door to repair visits. -/
private def consistent (taps repairs sideReaders people : Nat) :=
  taps = repairs ∧ sideReaders = people

theorem inconclusive :
    (∃ n, consistent 40 40 n n ∧ 24 ≤ n) ∧
    (∃ n, consistent 40 40 n n ∧ n = 0) ∧
    (∀ n, consistent 40 40 2 n → ¬ 24 ≤ n) := by
  refine ⟨⟨24, ⟨rfl, rfl⟩, Nat.le_refl 24⟩, ⟨0, ⟨rfl, rfl⟩, rfl⟩, ?_⟩
  intro n complete
  have := complete.2
  omega

/- P09. Time is measured in seconds and unsorted slips take a minute. -/
private def workLeft (handled right seconds : Nat) :=
  (40 - handled) * 60 + (handled - right) * seconds

theorem sortingThreshold (s : Nat) :
    (workLeft 20 18 s < workLeft 30 24 s ↔ 150 < s) ∧
    (workLeft 20 18 s = workLeft 30 24 s ↔ 150 = s) ∧
    (workLeft 20 18 s > workLeft 30 24 s ↔ s < 150) := by
  simp only [workLeft]
  omega

theorem libraryChoices :
    18 * 30 > 24 * 20 ∧ 18 + 6 = 24 ∧
    [120,150,180].map (workLeft 20 18) = [24*60,25*60,26*60] ∧
    [120,150,180].map (workLeft 30 24) = [22*60,25*60,28*60] := by
  decide

/- One sheet, cover looking at you. Read each unfolded side straight on. -/
private def readFold (leftSpine : Bool) (outside inside : Nat × Nat) :=
  if leftSpine then [outside.2, inside.1, inside.2, outside.1]
  else [outside.1, inside.2, inside.1, outside.2]

theorem folded (a b c d : Nat) :
    (readFold true (a,b) (c,d) = [1,2,3,4] ↔ a=4 ∧ b=1 ∧ c=2 ∧ d=3) ∧
    (readFold false (a,b) (c,d) = [1,2,3,4] ↔ a=1 ∧ b=4 ∧ c=3 ∧ d=2) ∧
    readFold true (4,1) (3,2) = [1,3,2,4] := by
  simp [readFold]
  omega

/- The same totals can conceal opposite changes in the author count. -/
theorem writers :
    (∃ a b : Nat, a * 1 = 5 ∧ b * 4 = 8 ∧ b < a) ∧
    (∃ a b : Nat, a * 1 = 5 ∧ b * 1 = 8 ∧ a < b) := by
  exact ⟨⟨5, 2, by decide⟩, ⟨5, 8, by decide⟩⟩

-- P01. At the bell the limit can already be refuted, even with a missing end time.
theorem stillWaiting (elapsed : Nat) :
    (∀ finish : Nat, elapsed ≤ finish → 6 < finish) ↔ 6 < elapsed := by
  constructor
  · exact fun h => h elapsed (Nat.le_refl elapsed)
  · exact fun h _ h' => Nat.lt_of_lt_of_le h h'

-- P03. Both stories fit the same two gains, within an explicitly additive example.
def newScore (reading teacher : Int) := 70 + (66 - 60) + reading + teacher

theorem twoExplanations (r t : Int) :
    (newScore r t = 78 ↔ r + t = 2) ∧
    newScore 2 0 = 78 ∧ newScore 0 2 = 78 ∧ newScore 0 0 = 76 := by
  unfold newScore
  omega

-- P04. Preserve the count of wins but permit the sizes of the losses to change.
theorem fasterOnBalance (lost : Nat) :
    (7 * lost < 3 * 10 ↔ lost ≤ 4) ∧ 3 * 10 = 7 * 1 + 23 ∧
    7 * 5 = 3 * 10 + 5 := by
  omega

-- P05. The given two five-day totals cannot identify either particular day.
theorem oneDay :
    ∀ first sixth : Bool, ∃ a b : List Bool,
      (first :: a).length = 5 ∧ (sixth :: b).length = 5 ∧
      (first :: a).count true = 4 ∧ (sixth :: b).count true = 1 := by
  intro first sixth
  exact ⟨[!first, true, true, true], [!sixth, false, false, false], by
    cases first <;> cases sixth <;> decide⟩

-- P03. Every integer between the two extremes can be reached.
theorem possibleGap (x y a b : Nat) (d : Int) :
    (∃ i j : Nat, i ≤ a ∧ j ≤ b ∧ ((x:Int)+i) - ((y:Int)+j) = d) ↔
    (x:Int)-((y:Int)+b) ≤ d ∧ d ≤ (x:Int)+a-y := by
  constructor
  · rintro ⟨i,j,p,q,h⟩
    omega
  · intro bounds
    by_cases u : d ≤ (x:Int)-y
    · refine ⟨0, ((x:Int)-y-d).toNat, ?_⟩
      omega
    · refine ⟨(d+y-x).toNat, 0, ?_⟩
      omega

theorem silentSupport (extra : Nat) (h : extra ≤ 10) :
    (10*(8+extra) > 20*8 ↔ 9 ≤ extra ∧ extra ≤ 10) ∧
    (10*(8+extra) = 20*8 ↔ extra = 8) ∧
    (10*(8+extra) < 20*8 ↔ extra ≤ 7) := by omega

end Reasoning
