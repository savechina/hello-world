import Std

/- Small models for the exercises. Time budgets, complete records,
   cutoffs and group membership are hypotheses. See claims.md for the
   facts, judgments and test results that the calculations cannot settle. -/
namespace Applied

-- S04. A and B have 120 minutes each. c counts cards and b boxes.
def feasible (ac ab bc bb : Nat) : Prop :=
  15*ac + 15*ab ≤ 120 ∧ 30*bc + 60*bb ≤ 120

theorem sixCards (ac ab bc bb : Nat) (capacity : feasible ac ab bc bb)
    (cards : 6 ≤ ac+bc) : ab + bb ≤ 6 := by
  unfold feasible at capacity
  omega

theorem sixIsAttained : feasible 2 6 4 0 ∧ 2+4 = 6 ∧ 6+0 = 6 := by
  unfold feasible
  decide

-- A card costs half a box on B's time, then a box on A's time.
theorem frontier (ac ab bc bb : Nat) (capacity : feasible ac ab bc bb) :
    2*(ab+bb) + (ac+bc) ≤ 20 ∧ ab+bb + (ac+bc) ≤ 12 := by
  unfold feasible at capacity
  omega

theorem exchange (cards boxes : Nat) :
    (cards ≤ 8 ∧ boxes ≤ 12 ∧ 4 + cards = 8 ∧ 8 - cards = 4 ∧
     12 - boxes > 8 ∧ boxes > 2) ↔
      cards = 4 ∧ boxes = 3 := by
  omega

theorem handoff (time boxes : Nat) :
    15*2 + 15*boxes + time ≤ 120 ↔ 15*boxes + time ≤ 90 := by
  omega

theorem timeLimits (time boxes : Nat) :
    (15*2 + 15*boxes + 30 ≤ 120 ↔ boxes ≤ 4) ∧
    (15*2 + 15*5 + time ≤ 120 ↔ time ≤ 15) := by
  omega

-- S06. Balanced records can both omit the same purchase.
theorem bookstall (cash inventory owed : Int) :
    (cash - 20) + (inventory + 50) - (owed + 30) = cash + inventory - owed ∧
    (cash - 20) + (inventory + 50) - (owed + 30) =
      (cash - 30) + (inventory + 50) - (owed + 20) ∧
    cash - 20 ≠ cash - 30 := by
  omega

-- S07. No class-size cap was given. Each list has unique readers.
theorem audience (overlap people : Nat) (possible : overlap ≤ 9)
    (count : people + overlap = 12+9) :
    12 ≤ people ∧ people ≤ 21 ∧ (people = 17 ↔ overlap = 4) := by
  omega

-- S08. A and B receive different amounts today. A valuation is not a receipt.
theorem shortfall (paid shortage : Nat) (receive : paid ≤ 65)
    (due : 12 + paid + shortage = 80) :
    3 ≤ shortage ∧ (paid = 0 ↔ shortage = 68) ∧ (paid = 65 ↔ shortage = 3) := by
  omega

-- L02. The seven evenings are mutually exclusive stages.
theorem startsAndFinishes (noCue seen started finished : Nat) :
    (noCue + seen + started + finished = 7) →
      finished ≤ started + finished ∧ started + finished ≤ 7 ∧
      (started + finished = finished ↔ started = 0) := by
  omega

-- L06. The same two ratings with weights r (rest) and s (social time).
theorem weightChange (r s : Nat) :
    (10*r + 6*s = 6*r + 10*s ↔ r = s) ∧
    (10*r + 6*s < 6*r + 10*s ↔ r < s) := by
  omega

theorem differentRankings :
    (30:Nat) > 25 ∧ 30 - 9 < 25 - 2 ∧ 25 - 2 = (30 - 9) + 2 ∧
    (10 - 6) = (10 - 9) + 3 := by
  decide

-- L09. Four planned practices. Equal total minutes do not fix the frequency.
theorem attendance (m : Nat) :
    (4*15 = 3*m ↔ m = 20) ∧ (4*15 - 40)*3 = 4*15 := by
  omega

-- C01. Successive stages are nested and count distinct people.
theorem funnel (arrived atBox recorded : Nat)
    (first : atBox ≤ arrived) (second : recorded ≤ atBox) :
    (arrived - atBox) + (atBox - recorded) = arrived - recorded := by
  omega

theorem twoRoutes :
    (10:Nat)-6 > 10-9 ∧ 6-4 < 9-4 ∧ 4 + (6-4) + (10-6) = 4 + (9-4) + (10-9) := by
  decide

-- C02. A test case must distinguish the reversed fields.
theorem switched (meal counter : Nat) :
    ((meal,counter) = (counter,meal)) ↔ meal = counter := by
  constructor
  · intro h
    exact congrArg Prod.fst h
  · intro h
    rw [h]

-- C03. More missed in the inspected part vs more left in the delivered text.
theorem proofreading (untouched : Nat) :
    (1 + untouched > 4 ↔ 3 < untouched) ∧ 20 - (12-1) = 9 ∧ (1:Nat) < 4 := by
  omega

-- C05. Repeat while the next item exists vs while the current item exists.
def emit : List Nat → List Nat
  | [] => []
  | [_] => []
  | a :: b :: rest => a :: emit (b :: rest)

theorem lastMissing (xs : List Nat) : (emit xs).length = xs.length - 1 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases xs with
    | nil => rfl
    | cons y ys => simp [emit, ih]

-- C06. Apply the maximum per trial before comparing average completion time.
theorem programme (limit : Nat) :
    ((1 ≤ limit ∧ 2 ≤ limit ∧ 9 ≤ limit) ↔ 9 ≤ limit) ∧
    (5 ≤ limit ∧ ¬ 9 ≤ limit ↔ 5 ≤ limit ∧ limit ≤ 8) ∧
    1+2+9 = 4*3 ∧ 4 < 5 := by
  omega

-- C08. Equal lists of codes can come from different people.
def firstLog : List (Nat × Nat) := [(1,1),(1,1),(2,1)]
def secondLog : List (Nat × Nat) := [(1,1),(1,1),(2,2)]

theorem hiddenVisitors :
    firstLog.map Prod.fst = secondLog.map Prod.fst ∧
    (firstLog.map Prod.snd).eraseDups.length = 1 ∧
    (secondLog.map Prod.snd).eraseDups.length = 2 := by
  decide

-- N01. A one-minute delay changes the peak even if the signal works.
def level (stock inflow : Int) := stock + inflow - 2
theorem delayedValve :
    level (level 5 3) 3 = 7 ∧ level 7 1 = 6 ∧ level 7 3 = 8 ∧ level (level 7 3) 1 = 7 := by
  decide

theorem balance (inflow outflow a b : Int) :
    inflow - outflow = a - b ↔ inflow - a = outflow - b := by
  omega

-- N02. Initially slots one through five are occupied. Each original car
-- is considered once, so its numbered slot cannot change before its turn.
def turn (gap car : Nat) : Nat := if car + 1 = gap then car else gap

def simultaneous (gap : Nat) : Nat := if gap = 1 then 6 else gap - 1

theorem orderMatters :
    simultaneous 6 = 5 ∧ simultaneous (simultaneous 6) = 4 ∧
    [4,5,3,2,1].foldl turn 6 = simultaneous 6 ∧
    [5,4,3,2,1].foldl turn 6 = 1 := by
  decide

-- N03. Signed changes; same units and time interval.
theorem cup (cup lid pan : Int) (lost : cup = -3) (gain : lid = 2)
    (closed : cup + lid + pan = 0) : cup + lid = -1 ∧ pan = 1 := by
  omega

-- N05. With the three recorded compartments complete, equal gross flows can
-- be any size. If another compartment is missing this inference may fail.
theorem pond (incoming outgoing : Nat) :
    ((-10 : Int) + 6 + 4 = (incoming : Int) - outgoing) ↔ incoming = outgoing := by
  omega

-- N06. Front propagation measured at ten corresponding points has nine gaps.
theorem rows :
    (10-1 : Nat) * (2+18) = 4*45 ∧
    2*((10-1 : Nat) * (1+9)) = 4*45 ∧
    9*(2+18) = 2*(9*(1+9)) := by
  decide

-- N07. Cross multiply the multiplicative calibration by five.
theorem calibration (n : Nat) :
    5*(n+2) = 6*n ↔ n = 10 := by
  omega

-- N08. Buttons 3 to 7, state BEFORE each step = whether a card lies on the table.
def card (present : Bool) (pointer : Nat) : Bool :=
  decide (pointer ≤ 4 + if present then 2 else 0)

theorem twoHistories :
    [3,4,5].foldl card true = true ∧
    [3,4,5,6,7,6,5].foldl card true = false ∧
    [3,4,5,6,7,6,5,4].foldl card true = true := by
  decide

def hold : Nat → Bool → Bool
  | 0, s => s
  | n+1, s => card (hold n s) 5

theorem twoFixedStates (n : Nat) (s : Bool) : hold n s = s := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [hold, ih]
    cases s <;> rfl

-- N09. Positive observation times. Compare ratios by cross multiplication.
theorem calls (change : Nat) :
    12*20 = 6*40 ∧ 6 > 4 ∧ 6*5 < 4*10 ∧ (6*5 < change*10 ↔ 3 < change) := by
  omega

-- Guides. Each "attendance" is a distinct student within that session.
theorem lectureOverlap (aOnly bOnly both neither : Nat)
    (capacity : aOnly + bOnly + both + neither = 300)
    (first : aOnly + both = 180) (second : bOnly + both = 170) :
    50 ≤ both ∧ both ≤ 170 ∧
    180 ≤ aOnly + bOnly + both ∧ aOnly + bOnly + both ≤ 300 ∧
    ((aOnly + bOnly + both = 180) ↔ both = 170) ∧
    ((aOnly + bOnly + both = 300) ↔ both = 50) := by
  omega

theorem lectureExtremes :
    (10:Nat)+0+170+120 = 300 ∧ 10+170 = 180 ∧ 0+170 = 170 ∧
    130+120+50+0 = 300 ∧ 130+50 = 180 ∧ 120+50 = 170 := by
  decide

theorem repeatedAttendee :
    let attendees : List Nat := [1,2] ++ [2,3] ++ [2]
    attendees.length = 5 ∧ attendees.eraseDups.length = 3 ∧
    attendees.length - 1 ≠ attendees.eraseDups.length := by
  decide

theorem grades (x y : Nat) (passX : 60 ≤ x) (passY : 60 ≤ y) :
    60*2 ≤ x+y := by omega

theorem averageCounterexample :
    ∃ x y : Nat, x ≤ 100 ∧ y ≤ 100 ∧ x+y = 2*60 ∧ x < 60 ∧ 60 ≤ y := by
  exact ⟨50,70,by decide⟩

-- Two queues, showing why a reduction in the visible line need not be service.
theorem unseenQueue (start served arrivals : Nat) (balanceEq : start + arrivals = 8 + served)
    (initial : start = 12) : served = arrivals + 4 := by
  omega

-- 8/9 vs 1/1 and 0/1 vs 3/9. With an equal mix, compare over 18.
theorem mixtureReversal :
    (8:Nat)+0 > 1+3 ∧ 8*1 < 1*9 ∧ 0*9 < 3*1 ∧
    8+0*9 < 1*9+3 ∧ (8+0*9)*9 = 4*18 ∧ (1*9+3)*3 = 2*18 := by
  decide

-- In the same standardized mix, any nonempty pair of counts preserves the
-- direction of the comparison. Units here are groups of nine at each level.
theorem commonMix (easy hard : Nat) (sample : 0 < easy + hard) :
    8*easy + 0*hard < 9*easy + 3*hard := by
  omega

theorem growth (b : Nat) (positive : 0 < b) :
    b*100 + 2*(10*b) < 121*b ∧ b*100 + 10*b = 110*b ∧
    110*b + 11*b = 121*b := by
  omega

-- Independent practice. A strip has extra+1 squares. A true join overlaps
-- exactly one square and a false join puts the ends next to one another.
def border (extra : Nat) : List Bool → Nat
  | [] => extra + 1
  | joint :: rest => border extra rest + if joint then extra else extra + 1

theorem borderAccount (extra : Nat) (joints : List Bool) :
    border extra joints + joints.count true = (joints.length + 1) * (extra + 1) := by
  induction joints with
  | nil => simp [border]
  | cons j js ih =>
    rw [List.length_cons, Nat.succ_mul, ← ih]
    cases j <;> simp [border] <;> omega

theorem incompleteInstructions :
    border 9 [true] = 19 ∧
    border 9 [true, false] = 29 ∧ border 9 [true, true] = 28 ∧
    border 9 [true, false, true] = 38 ∧ border 9 [true, true, true] = 37 ∧
    border 9 [true, true, false] = 38 := by decide

theorem lineLength (extra n : Nat) :
    border extra (List.replicate n true) = (n + 1) * extra + 1 := by
  induction n with
  | zero => simp [border]
  | succ n ih =>
    rw [List.replicate_succ, border, ih, Nat.succ_mul (n+1)]
    simp only [if_true]
    omega

-- Subtract the one closing overlap. Physical rings also need flexible
-- material, enough pieces and no other overlapping areas.
def circuit (extra n : Nat) := border extra (List.replicate n true) - 1

theorem ringLength (extra n : Nat) :
    circuit extra n = (n+1) * extra := by
  simp [circuit, lineLength]

theorem inverseRing (n : Nat) :
    circuit 7 4 = 35 ∧ (circuit 7 n = 42 ↔ n+1 = 6) := by
  rw [ringLength, ringLength]
  constructor
  · decide
  · omega

-- C08. Compare the proportions changing their minds in two simulated
-- groups. Counts alone rank the groups differently.
theorem sourceLabels (units : Nat) (positive : units > 0) :
    4 * units > 2 * units ∧ (4 * units) * 4 = (2 * units) * 8 := by
  omega

-- Print stall. Input true means a circle, output true means keep.
-- The two known cards have identical marks. Whatever the third print,
-- change just the decision for the mixed card with the other left mark.
theorem onePrint (f : Bool → Bool → Bool) (x y : Bool) :
    ∃ g : Bool → Bool → Bool, g true true = f true true ∧
      g false false = f false false ∧ g x y = f x y ∧ g (!x) x ≠ f (!x) x := by
  let g := fun a b => if a = b ∨ a = x then f a b else !(f a b)
  refine ⟨g, ?_, ?_, ?_, ?_⟩
  · simp [g]
  · simp [g]
  · simp [g]
  · cases x <;> simp [g]

theorem bothPrints (f : Bool → Bool → Bool)
    (cc : f true true = true) (tt : f false false = false)
    (ct : f true false = true) (tc : f false true = false) :
    ∀ left right, f left right = left := by
  intro left right
  cases left <;> cases right <;> assumption

-- S01. Each subject in a frequency table has at least one observation.
-- A countermodel can restrict attention to tables with at most three per person.
def logCounts (persons rows once twice thrice : Nat) : Prop :=
  persons = once + twice + thrice ∧ rows = once + 2*twice + 3*thrice

theorem extraCount (p r a b c : Nat) (h : logCounts p r a b c) :
    r - p = b + 2*c ∧ (r - p = b + c ↔ c = 0) := by
  unfold logCounts at h
  omega

theorem repeatedNames :
    (logCounts 3 5 2 0 1 ∧ logCounts 3 5 1 2 0) ∧
    (logCounts 12093 14005 10181 1912 0 ∧ logCounts 12093 14005 11137 0 956) ∧
    14005 - 12093 = 1912 ∧ 956 ≠ 1912 := by
  unfold logCounts
  decide

def written : Nat → Nat
  | 0 => 0
  | 1 => 6
  | 2 => 10
  | _ => 11

theorem printChoice (n : Nat) (hn : n ≤ 3) :
    let total := written n + 3*(3-n)
    total ≤ 13 ∧ (total = 13 ↔ n = 2) := by
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by omega
  rcases this with rfl | rfl | rfl | rfl <;> decide

-- At most one batch. It consumes two consecutive slots. The optimum is
-- attained when the handwritten slot is first or last, leaving a pair.
theorem batchChoice (n b : Nat) (budget : n + 2*b ≤ 3) :
    let total := written n + 6*b
    total ≤ 12 ∧ (total = 12 ↔ n = 1 ∧ b = 1) := by
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by omega
  rcases this with rfl | rfl | rfl | rfl <;> simp [written] <;> omega

-- FAQ. A board appears for one beat per turn, starting at its stated beat.
theorem separatedBoards (m n : Nat) : 1 + 4 * m ≠ 2 + 6 * n := by omega

theorem shiftedBoards (s t : Nat) (move : s = 1 ∨ s = 3) (h : t ≤ 12) :
    ((∃ m : Nat, t = 1 + 4*m) ∧ (∃ n : Nat, t = s + 6*n)) ↔
    (s = 1 ∧ t = 1) ∨ (s = 3 ∧ t = 9) := by
  constructor
  · rintro ⟨⟨m, hm⟩, ⟨n, hn⟩⟩
    omega
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · exact ⟨⟨0, rfl⟩, ⟨0, rfl⟩⟩
    · exact ⟨⟨2, rfl⟩, ⟨1, rfl⟩⟩

-- Allow even redundant additions. A lower bound still holds if only blanks may be filled.
def catches (first : Nat) (extra : Nat → Prop) : Prop :=
  ∀ s : Nat, 1 ≤ s → s ≤ 3 → ∃ n : Nat,
    first ≤ s + 6*n ∧ s + 6*n ≤ 8 ∧
      (s + 6*n = 1 ∨ s + 6*n = 5 ∨ extra (s + 6*n))

theorem boardTest (f : Nat) (hf : f = 1 ∨ f = 2) (extra : Nat → Prop) :
    catches f extra ↔ (f = 1 ∨ extra 7) ∧ (extra 2 ∨ extra 8) ∧ extra 3 := by
  constructor
  · intro h
    obtain ⟨i, start, stop, left⟩ := h 1 (by decide) (by decide)
    obtain ⟨j, _, end₂, second⟩ := h 2 (by decide) (by decide)
    obtain ⟨k, _, end₃, third⟩ := h 3 (by decide) (by decide)
    refine ⟨?_, ?_, ?_⟩
    · rcases hf with h₁ | h₂
      · exact Or.inl h₁
      have : i = 1 := by omega
      subst i
      exact Or.inr (left.resolve_left (by decide) |>.resolve_left (by decide))
    · have : j = 0 ∨ j = 1 := by omega
      rcases this with rfl | rfl
      · exact Or.inl (second.resolve_left (by decide) |>.resolve_left (by decide))
      · exact Or.inr (second.resolve_left (by decide) |>.resolve_left (by decide))
    · have : k = 0 := by omega
      subst k
      exact third.resolve_left (by decide) |>.resolve_left (by decide)
  · rintro ⟨h₁, h₂, h₃⟩ s lo hi
    have : s = 1 ∨ s = 2 ∨ s = 3 := by omega
    rcases this with rfl | rfl | rfl
    · rcases h₁ with h | h
      · exact ⟨0, by omega, by decide, Or.inl rfl⟩
      · exact ⟨1, by omega, by decide, Or.inr (Or.inr h)⟩
    · rcases h₂ with h | h
      · exact ⟨0, by omega, by decide, Or.inr (Or.inr h)⟩
      · exact ⟨1, by omega, by decide, Or.inr (Or.inr h)⟩
    · exact ⟨0, by omega, by decide, Or.inr (Or.inr h₃)⟩

theorem firstMinimum :
    (∀ a : Nat, ¬ catches 1 (fun t => t = a)) ∧
    catches 1 (fun t => t = 2 ∨ t = 3) ∧ catches 1 (fun t => t = 3 ∨ t = 8) := by
  simp only [boardTest 1 (Or.inl rfl)]
  constructor
  · intro a
    omega
  · decide

theorem lateMinimum :
    (∀ a b : Nat, ¬ catches 2 (fun t => t = a ∨ t = b)) ∧
    catches 2 (fun t => t = 2 ∨ t = 3 ∨ t = 7) ∧
    catches 2 (fun t => t = 3 ∨ t = 7 ∨ t = 8) := by
  simp only [boardTest 2 (Or.inr rfl)]
  constructor
  · intro a b
    omega
  · decide

-- A late arrival with four reusable stickers: keep 5, move 1 to 7, add 2 and 3.
-- The last conjunct rules out even a fully covered left board before beat 7.
theorem oneMove :
    (∀ a b : Nat, ¬ catches 2 (fun t => t = a ∨ t = b)) ∧
    (∀ s : Nat, 1 ≤ s → s ≤ 3 → ∃ n : Nat,
      2 ≤ s + 6*n ∧ s + 6*n ≤ 8 ∧
        (s + 6*n = 7 ∨ s + 6*n = 5 ∨ s + 6*n = 2 ∨ s + 6*n = 3)) ∧
    ¬ (∃ n : Nat, 2 ≤ 1 + 6*n ∧ 1 + 6*n < 7) := by
  refine ⟨lateMinimum.1, ?_, ?_⟩
  · intro s hs he
    by_cases h : s = 1
    · exact ⟨1, by omega⟩
    · exact ⟨0, by omega⟩
  · rintro ⟨n, hlo, hhi⟩
    omega

-- Sfr. Each list element is one distinct post. None is a single photo.
-- Some k denotes a carousel with its first photo and k further photos seen once.
def loggedViews : List (Option Nat) → Nat
  | [] => 0
  | none :: rest => 1 + loggedViews rest
  | some k :: rest => 2 + k + loggedViews rest

theorem sameLog (more : List (Option Nat)) :
    loggedViews [none, none] = 2 ∧
    loggedViews [none, some 1] = 4 ∧
    loggedViews (none :: some 1 :: more) = loggedViews (none :: none :: none :: none :: more) ∧
    (none :: some 1 :: more).length < (none :: none :: none :: none :: more).length := by
  refine ⟨rfl, rfl, ?_, ?_⟩ <;> simp only [loggedViews, List.length_cons] <;> omega

-- N09. For one walk each visitor is either observed once or missed.
-- This accounting stops applying as soon as repeated sightings are allowed.
def fitsGarden (first middle last missed₁ missed₂ missed₃ : Nat) : Prop :=
  first = 12 + missed₁ ∧ middle = 6 + missed₂ ∧ last = 12 + missed₃

theorem gardenHistories :
    fitsGarden 12 12 12 0 6 0 ∧ fitsGarden 16 12 12 4 6 0 := by
  unfold fitsGarden
  omega

theorem gardenChange {first middle last a b c : Nat}
    (recorded : fitsGarden first middle last a b c) :
    (first = last ↔ a = c) ∧ (last < first ↔ c < a) := by
  unfold fitsGarden at recorded
  omega

-- S09. Each of ten returning customers makes one booking per week.
-- Classify by which weeks they missed, in four disjoint groups.
def returningBookings (firstOnly secondOnly both neither : Nat) : Prop :=
  firstOnly + secondOnly + both + neither = 10 ∧
  firstOnly + both = 2 ∧ secondOnly + both = 2

theorem sameTotals {firstOnly secondOnly both neither : Nat}
    (counts : returningBookings firstOnly secondOnly both neither) :
    firstOnly = secondOnly ∧ firstOnly ≤ 2 ∧ neither = 6 + both := by
  unfold returningBookings at counts
  omega

theorem threeAttendanceTables :
    returningBookings 2 2 0 6 ∧ returningBookings 1 1 1 7 ∧
    returningBookings 0 0 2 8 := by
  unfold returningBookings
  omega

-- Rates as exact percent equations, with positive denominators.
theorem waitingList :
    0 < (8 : Nat) ∧ 0 < (2 : Nat) ∧ 6 * 100 = 75 * 8 ∧
    2 * 100 = 100 * 2 ∧ 6 * 2 < 2 * 8 ∧ 2 < 6 ∧
    4 + 2 = 6 ∧ 0 + 2 = 2 := by
  decide


-- M08. Each coordinate has two possible values. True is the upper level.
def filled (gap point : Bool × Bool × Bool) : Bool := decide (gap ≠ point)

def countAt (gap : Bool × Bool × Bool) (x y : Bool) : Nat :=
  (filled gap (x,y,false)).toNat + (filled gap (x,y,true)).toNat

def topAt (gap : Bool × Bool × Bool) (x y : Bool) : Nat :=
  if filled gap (x,y,true) then 2 else (filled gap (x,y,false)).toNat

theorem silhouettes (gap : Bool × Bool × Bool) (x y : Bool) :
    (∃ z, filled gap (x,y,z) = true) ∧
    (∃ z, filled gap (x,z,y) = true) ∧
    (∃ z, filled gap (z,x,y) = true) := by
  rcases gap with ⟨i,j,k⟩
  refine ⟨⟨!k, ?_⟩, ⟨!j, ?_⟩, ⟨!i, ?_⟩⟩
  · cases k <;> simp [filled]
  · cases j <;> simp [filled]
  · cases i <;> simp [filled]

theorem topAndCount (i j x y : Bool) :
    topAt (i,j,false) x y = 2 ∧
    (topAt (i,j,true) x y = 1 ↔ (i = x ∧ j = y)) ∧
    countAt (i,j,false) x y = countAt (i,j,true) x y ∧
    (countAt (i,j,true) x y = 1 ↔ (i = x ∧ j = y)) := by
  cases i <;> cases j <;> cases x <;> cases y <;> decide

theorem layerPlan (g h : Bool × Bool × Bool) :
    (∀ x y z, filled g (x,y,z) = filled h (x,y,z)) ↔ g = h := by
  constructor
  · intro same
    have e := same h.1 h.2.1 h.2.2
    simp [filled] at e
    exact e
  · intro e
    subst h
    intro x y z
    rfl

-- Mfr. A cut splits the apex into u and v, leaving base angles b and c.
def includes40 (x y : Nat) : Prop := x = 40 ∨ y = 40 ∨ 180-x-y = 40

theorem bothPieces :
    (40+50+60+30 = 180 ∧ includes40 40 60 ∧ ¬ includes40 50 30) ∧
    (80+55+45 = 180 ∧ ¬ includes40 55 45 ∧
      40+40 = 80 ∧ includes40 40 55 ∧ includes40 40 45 ∧
      180-40-55 = 85 ∧ 180-40-45 = 95) := by
  unfold includes40
  decide

-- N02. One position per car, read the same snapshot for every decision.
def advanceLine (xs : List Nat) : List Nat :=
  xs.map fun x => if xs.contains (x+1) then x else x+1

def afterRounds (xs : List Nat) : Nat → List Nat
  | 0 => xs
  | n+1 => advanceLine (afterRounds xs n)

theorem initialLine :
    afterRounds [1,2,3] 1 = [1,2,4] ∧
    afterRounds [1,2,3] 2 = [1,3,5] ∧
    afterRounds [1,2,3] 3 = [2,4,6] := by
  decide

theorem fourthStart :
    afterRounds [0,1,2,3] 1 = [0,1,2,4] ∧
    afterRounds [0,1,2,3] 2 = [0,1,3,5] ∧
    afterRounds [0,1,2,3] 3 = [0,2,4,6] ∧
    afterRounds [0,1,2,3] 4 = [1,3,5,7] ∧
    advanceLine (1 :: afterRounds [1,2,3] 3) = [1,3,5,7] ∧
    afterRounds (1 :: afterRounds [1,2,3] 3) 2 = [2,4,6,8] := by
  decide

-- S02. Demand and supply for the three prices in the card game.
def revisePrice (step p : Nat) : Nat :=
  let demand := if p = 2 then 10 else if p = 3 then 7 else 4
  let supply := if p = 2 then 6 else if p = 3 then 7 else 9
  if supply < demand then p + step else if demand < supply then p - step else p

def quote (step : Nat) : Nat → Nat
  | 0 => 2
  | n + 1 => revisePrice step (quote step n)

theorem smallStep : revisePrice 1 2 = 3 ∧ revisePrice 1 4 = 3 ∧
    revisePrice 1 3 = 3 ∧ revisePrice 2 3 = 3 := by decide

theorem leap (n : Nat) :
    (quote 2 n = 2 ∨ quote 2 n = 4) ∧ quote 2 n ≠ 3 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [quote]
    rcases ih.1 with h | h <;> rw [h] <;> decide

-- S03. Five other contributors cannot substitute for a missing payer.
theorem lastShare (previous mine : Nat) (budget : previous ≤ 5*2) (cash : mine ≤ 2) :
    (12 ≤ previous + mine ↔ previous = 10 ∧ mine = 2) ∧
    (previous = 8 → 2 ≤ 12 - (previous + mine)) := by omega

-- S05. A reader's own return from checking a page. A penalty is
-- subtracted only on an unchecked page.
def editing (other : Int) (check : Bool) (penalty : Int) : Int :=
  2*other + (if check then 2 - 3 else -penalty)

theorem oneIssue (other : Int) :
    editing other false 0 = editing other true 0 + 1 ∧
    editing 1 true 0 = 1 ∧ editing 0 false 0 = 0 ∧
    editing other false 2 + 1 = editing other true 2 := by
  simp [editing]
  omega

-- Two equally likely slips, one selected for inspection before the
-- penalty is imposed. Compare twice the expected score, keeping the
-- other writer's choice fixed. Every inspection detects a skipped check.
theorem twoSlips (other : Int) :
    editing other false 2 + editing other false 0 = 2 * editing other true 0 ∧
    editing other false 3 + editing other false 0 + 1 = 2 * editing other true 0 := by
  simp [editing]
  omega

theorem auditThreshold (other caught total : Int) (_positive : 0 < total)
    (_count : 0 ≤ caught ∧ caught ≤ total) :
    (caught * editing other false 2 + (total - caught) * editing other false 0 <
      total * editing other true 0 ↔ total < 2 * caught) := by
  simp only [editing, Bool.false_eq_true, ↓reduceIte, Int.sub_mul, Int.mul_add, Int.mul_sub,
    Int.mul_neg, Int.mul_zero]
  omega

-- S07. All 24 replies name a gate. Six nonresponses contribute no evidence.
theorem replyBounds (right silentRight : Nat)
    (replies : right + 3 = 24) (miss : silentRight ≤ 30 - 24) :
    right = 21 ∧ 21 ≤ right + silentRight ∧ right + silentRight ≤ 27 ∧
    (right + silentRight = 27 ↔ silentRight = 6) := by omega

-- Sfr. No extra linkage information is in an equal-amount receipt.
theorem labels (amount : Nat) :
    ([1, 2, 1].eraseDups.length = 2 ∧
     [1, 1, 1].eraseDups.length = 1 ∧ [1, 2, 3].eraseDups.length = 3) ∧
    [1, 1, 1].map (fun _ => amount) = [1, 2, 3].map (fun _ => amount) ∧
    [1, 2, 1].map (fun _ => amount) = [1, 2, 3].map (fun _ => amount) := by
  exact ⟨by decide, rfl, rfl⟩

-- Sfr. Compare the waits as sums of four, then by final group size.
theorem oneChange :
    2 + 2 + 2 + 6 = 4 * 3 ∧ 2 + 6 + 6 + 6 = 4 * 5 ∧
    1 < 2 ∧ 1 + 6 + 6 + 6 = 19 ∧ 4 * 3 < 19 ∧ 19 * 100 = 4 * 475 := by decide

-- A single change to any one observation leaves the two sums in
-- at least one stratum untouched. Means are compared by cross-products.
theorem otherStratum (true20 false20 true4 false4 : Nat)
    (untouched : (true20 = 2 ∧ false20 = 3*2) ∨ (true4 = 3*6 ∧ false4 = 6)) :
    ¬ (3 * true20 < false20 ∧ true4 < 3 * false4) := by omega

theorem newBuyer (cost : Int) :
    (100 * 100 - 2000 : Int) = 8000 ∧
    100 * 120 - cost = 120 * 100 - cost ∧
    (120 * 100 - cost = 10000 ↔ cost = 2000) ∧
    (120 * 100 - (2000 + 800) : Int) = 9200 := by omega

-- L01. Matching totals need not imply correct predictions at both meetings.
theorem cancellations (a b : Nat) (total : a + b = 6) :
    (a = 3 ↔ b = 3) ∧ (3 - a) + (3 - b) = (a - 3) + (b - 3) ∧
    (1 + 5 = 3 + 3 ∧ 3 - 1 = 2 ∧ 5 - 3 = 2) := by omega

-- L03. The four cells are both, changed only, hit only, and neither.
theorem meetings (both changedOnly hitOnly neither : Nat)
    (changed : both + changedOnly = 4) (stable : hitOnly + neither = 6)
    (inChanged : both = 3) (inStable : hitOnly = 0) :
    changedOnly = 1 ∧ neither = 6 ∧ 100*both = 75*(both + changedOnly) ∧
    100*both = 100*(both + hitOnly) := by omega

-- L04. Compare rates by cross-multiplying positive denominators.
theorem changedMix (s₁ e₁ s₂ e₂ : Nat)
    (first : s₁ + 5 = 10 ∧ e₁ + 3 = 3)
    (second : s₂ + 5 = 30 ∧ e₂ + 3 = 6) :
    s₁ = 5 ∧ s₂ = 25 ∧ e₁ = 0 ∧ e₂ = 3 ∧ 100*e₂ = 12*s₂ ∧
    e₁*s₂ < e₂*s₁ ∧ 6*10 < 3*30 ∧ 100*3 = 60*5 := by
  obtain ⟨rfl, rfl, rfl, rfl⟩ : s₁ = 5 ∧ s₂ = 25 ∧ e₁ = 0 ∧ e₂ = 3 := by omega
  decide

-- L05 and L07. Count minutes from 08:00 and 20:00 respectively.
theorem alternativeBus (leave wait : Nat) :
    (leave + 5 + wait + 20 ≤ 30 ↔ leave + wait ≤ 5) ∧
    (wait = 2 → (leave + 5 + wait + 20 ≤ 30 ↔ leave ≤ 3)) ∧
    40 + 12 = 50 + 2 ∧ (40 + wait + 8 ≤ 50 ↔ wait ≤ 2) := by omega

-- B starts behind and both have nonnegative gains. B wins
-- when the extra gain exceeds the initial deficit.
theorem improvement (a b gainA gainB : Nat) (behind : b < a) :
    9 - 8 < 7 - 4 ∧ 9 = 7 + 2 ∧
    (a + gainA < b + gainB ↔ a - b < gainB - gainA) ∧
    (a + gainA = b + gainB ↔ a - b = gainB - gainA) := by omega

-- L07. Count net spending only when a resale actually happens.
theorem sellAgain (price fees : Int) :
    (80 + fees - price < 30 ↔ 50 + fees < price) ∧
    (80 - 70 : Int) = 10 ∧ (30 - (80 - 70) : Int) = 20 := by omega

-- learning_path. Count minutes after 16:30. The last minute is included.
theorem handDelivery (start : Nat) :
    (start + 40 ≤ 90 ↔ start ≤ 50) ∧ (start + 40 ≤ 60 ↔ start ≤ 20) ∧
    10 + 5 + 5 = 20 := by omega

-- Lfr. Cost to reserve every time versus finding a place only when needed.
theorem firstCall (cancelled : Nat) (cases : cancelled ≤ 6) :
    (6*20 < cancelled*60 ↔ 3 ≤ cancelled ∧ cancelled ≤ 6) ∧
    (6*20 = cancelled*60 ↔ cancelled = 2) ∧ (6*20 > cancelled*60 ↔ cancelled ≤ 1) := by omega

-- Lfr. Scores are integers. r replies are 8 each, the remaining
-- 10-r scores range from lo to ten. Both endpoints are attainable.
def guaranteedRise (r lo : Nat) : Prop :=
  ∀ missing : Nat, (10-r)*lo ≤ missing → missing ≤ (10-r)*10 →
    10 * 6 < 8 * r + missing

theorem onZeroScale (r : Nat) (limit : r ≤ 10) :
    guaranteedRise r 0 ↔ 8 ≤ r := by
  unfold guaranteedRise
  constructor
  · intro h
    have := h 0 (by omega) (by omega)
    omega
  · intros; omega

theorem onTwoScale (r : Nat) (limit : r ≤ 10) :
    guaranteedRise r 2 ↔ 7 ≤ r := by
  unfold guaranteedRise
  constructor
  · intro h
    have := h ((10-r)*2) (by omega) (by omega)
    omega
  · intros; omega

theorem sevenReplies (a b c : Nat) :
    (7*8 + a + b + c > 10*6 ↔ 4 < a + b + c) ∧
    7*8 = 56 ∧ 7*8 + 0 + 1 + 3 = 60 ∧ 7*8 + 3*2 = 62 ∧ 8*8 + 2*0 = 64 := by omega

-- Two totals can conceal a reversal among first-time visitors.
theorem twoSignRecords :
    2 * 40 > 4 * 10 ∧ 2 * 8 < 4 * 8 ∧
    8 + 2 = 10 ∧ 8 + 32 = 40 ∧ 2 * 30 = 3 * 20 := by decide

theorem visitorThreshold (oldNew newNew : Nat)
    (_old : 2 ≤ oldNew) (_new : 4 ≤ newNew) :
    2 * newNew < 4 * oldNew ↔ newNew < 2 * oldNew := by omega

theorem dotsOrLengths :
    8 + 4 = 12 ∧ 12 + 4 = 16 ∧ 2 * 12 = 3 * 8 ∧
    2 * 18 = 3 * 12 ∧ 2 * 27 = 3 * 18 ∧
    (¬ ∃ n : Nat, 2 * n = 3 * 27) := by omega

theorem twentySevenFolds :
    2^26 < 88488600 ∧ 88488600 < 2^27 := by decide

-- Four catches, the first starting face is heads (true); each catch starts the next flip.
def coinEntries (a b c d : Bool) : Nat × Nat :=
  (a.toNat + b.toNat + c.toNat + d.toNat,
   a.toNat + (b == a).toNat + (c == b).toNat + (d == c).toNat)

theorem fourFlips :
    coinEntries false true false true = (2, 0) ∧
    coinEntries true true false false = (2, 3) ∧
    ∀ a b c d : Bool, (coinEntries a b c d).1 = 2 →
      (coinEntries a b c d).2 ≤ 3 := by decide

-- Left turns rotate unit headings counterclockwise (east, north).
def turnLeft (heading : Int × Int) := (-heading.2, heading.1)

theorem twoEntrances :
    turnLeft (0, 1) = (-1, 0) ∧ turnLeft (0, -1) = (1, 0) ∧
    turnLeft (1, 0) = (0, 1) ∧
    ∀ h : Int × Int, turnLeft h = (-1, 0) ↔ h = (0, 1) := by
  refine ⟨by decide, by decide, by decide, ?_⟩
  rintro ⟨x,y⟩
  simp [turnLeft, and_comm]

theorem mapDeadline (a b c d e : Nat) (ha : a ≤ 10) (hb : b ≤ 10) (hc : c ≤ 10)
    (hd : d ≤ 10) (he : e ≤ 10) :
    a+b+c+d ≤ 40 ∧ (50 ≤ a+b+c+d+e ↔
      a = 10 ∧ b = 10 ∧ c = 10 ∧ d = 10 ∧ e = 10) := by omega

theorem pickup (walk : Nat) :
    (5+5 = 1+9) ∧ (5+2 = 7) ∧ (9+2 = 11) ∧
    (walk + 2 ≤ 10 ↔ walk ≤ 8) := by omega

def proofreaderPay (self other : Bool) : Int :=
  2 * (self.toNat + other.toNat : Int) - 3 * self.toNat

theorem oneShot :
    proofreaderPay false false = 0 ∧ proofreaderPay true true = 1 ∧
    ∀ other : Bool, proofreaderPay true other = proofreaderPay false other - 1 := by decide

-- The pair records the actual left count and the displayed left count,
-- both immediately before a bell. The right count is fixed by the total.
def slowBell (p : Nat × Nat) : Nat × Nat :=
  ((if p.2 > 6 then p.1 - 1 else if p.2 < 6 then p.1 + 1 else p.1), p.1)

def slowLine : Nat → Nat × Nat
  | 0 => (8,8)
  | k+1 => slowBell (slowLine k)

theorem laggedCounts :
    (List.range 9).map slowLine =
      [(8,8),(7,8),(6,7),(5,6),(5,5),(6,5),(7,6),(7,7),(6,7)] := by decide

theorem repeatsAfterTwo (k : Nat) : slowLine (k+8) = slowLine (k+2) := by
  induction k with
  | zero => decide
  | succ k ih => exact congrArg slowBell ih

-- The third entry says whether a counter moved at the last bell.
def waitBell (n : Nat) (p : Nat × Nat × Bool) : Nat × Nat × Bool :=
  if p.2.2 then (p.1, p.1, false)
  else if 2*p.2.1 + 2 ≤ n then (p.1+1, p.1, true)
  else if n + 2 ≤ 2*p.2.1 then (p.1-1, p.1, true)
  else (p.1, p.1, false)

def twoBells (n x : Nat) : Nat :=
  if 2*x + 2 ≤ n then x+1 else if n+2 ≤ 2*x then x-1 else x

theorem displayRestored (n x : Nat) :
    waitBell n (waitBell n (x,x,false)) =
      (twoBells n x, twoBells n x, false) := by
  by_cases h : 2*x+2 ≤ n
  · simp [waitBell, twoBells, h]
  by_cases g : n+2 ≤ 2*x <;> simp [waitBell, twoBells, h, g]

def leftAfterPairs (n x : Nat) : Nat → Nat
  | 0 => x
  | k+1 => twoBells n (leftAfterPairs n x k)

def lineGap (n x : Nat) : Nat := (2*x - n) + (n - 2*x)

theorem afterPairs (n x : Nat) (hx : x ≤ n) (k : Nat) :
    leftAfterPairs n x k ≤ n ∧
    lineGap n (leftAfterPairs n x k) = max (n%2) (lineGap n x - 2*k) := by
  induction k with
  | zero => simp only [leftAfterPairs, lineGap]; omega
  | succ k ih =>
    simp only [leftAfterPairs, lineGap, twoBells] at *
    split
    · omega
    · split <;> omega

theorem stableCard (n x k : Nat) (hx : x ≤ n) (hk : n ≤ 2*k) :
    let y := leftAfterPairs n x k
    lineGap n y = n%2 ∧ waitBell n (y,y,false) = (y,y,false) := by
  have h := afterPairs n x hx k
  dsimp
  have g : lineGap n (leftAfterPairs n x k) = n%2 := by unfold lineGap at *; omega
  refine ⟨g, ?_⟩
  unfold lineGap at g
  simp only [waitBell, Bool.false_eq_true, ↓reduceIte]
  split
  · omega
  split
  · omega
  · rfl

-- One beginner at each difficulty. The old hard cell had no success.
-- The new easy cell had one. Other two cells contain both outcomes.
theorem balancedBeginners (oldEasy newHard : Nat)
    (ho : oldEasy ≤ 1) (hn : newHard ≤ 1) :
    oldEasy+0 ≤ 1+newHard ∧ (oldEasy+0 = 1+newHard ↔ oldEasy=1 ∧ newHard=0) := by
  omega

def waitTrace (n x : Nat) : Nat → Nat × Nat × Bool
  | 0 => (x,x,false)
  | k+1 => waitBell n (waitTrace n x k)

theorem atEvenBell (n x k : Nat) :
    waitTrace n x (2*k) = (leftAfterPairs n x k, leftAfterPairs n x k, false) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Nat.mul_succ, waitTrace, waitTrace, ih]
    exact displayRestored n _

theorem staysBalanced (n x k m : Nat) (hx : x ≤ n) (hk : n ≤ 2*k) :
    waitTrace n x (2*k + m) = waitTrace n x (2*k) ∧
    lineGap n (waitTrace n x (2*k + m)).1 = n%2 := by
  have h := stableCard n x k hx hk
  have same : waitTrace n x (2*k + m) = waitTrace n x (2*k) := by
    induction m with
    | zero => rfl
    | succ m ih =>
      rw [Nat.add_succ, waitTrace, ih, atEvenBell]
      exact h.2
  refine ⟨same, ?_⟩
  rw [same, atEvenBell]
  exact h.1

-- Cfr. Denominators are positive. In the older version everyone
-- finishes, some with help. In the new one only the unaided finish.
theorem finisherReversal (total old new : Nat)
    (hp : 0 < new) (h1 : new < old) (h2 : old < total) :
    old * new < new * total ∧ new * total < old * total := by
  constructor
  · rw [Nat.mul_comm old new]
    exact Nat.mul_lt_mul_of_pos_left h2 hp
  · exact Nat.mul_lt_mul_of_pos_right h1 (by omega)

theorem twoDenominators :
    8 * 6 < 6 * 10 ∧ 6 * 10 < 8 * 10 :=
  finisherReversal 10 8 6 (by decide) (by decide) (by decide)

-- Cfr. Arithmetic on published contrasts in hundredths. These are
-- differences between adjusted group means, not individual gains.
theorem contrastGroups (unaided direct outline : Int)
    (h1 : direct - unaided = -38) (h2 : outline - direct = 59) :
    outline - unaided = 21 ∧ outline - unaided ≠ 59 := by omega

-- C08. The same four payment times are compatible with installments
-- on one order and with four orders. No order ID or receipt survives.
def paidOnly (log : List (Nat × Nat × Bool)) := log.map fun row => row.1

def advanceLog : List (Nat × Nat × Bool) :=
  [(8,1,false), (9,1,false), (10,1,false), (11,1,false)]

def separateLog : List (Nat × Nat × Bool) :=
  [(8,1,true), (9,2,true), (10,3,true), (11,4,true)]

theorem paymentProjection :
    paidOnly advanceLog = paidOnly separateLog ∧
    (advanceLog.map (·.2.1)).eraseDups.length = 1 ∧
    (separateLog.map (·.2.1)).eraseDups.length = 4 ∧
    advanceLog.all (·.2.2) = false ∧ separateLog.all (·.2.2) = true := by
  decide

-- Testing on a payment held out from the original four.
theorem blankRefutesCopy (tool : Nat → Option Nat) (day : Nat)
    (blank : tool day = none) : ¬ (∀ d, tool d = some d) := by
  intro always
  have := always day
  rw [blank] at this
  contradiction

theorem wrongNeedNotCopy :
    ∃ tool : Nat → Option Nat,
      tool 1 = some 1 ∧ tool 1 ≠ some 3 ∧ ¬ (∀ d, tool d = some d) := by
  refine ⟨fun _ => some 1, rfl, by decide, ?_⟩
  intro h
  have := h 2
  contradiction

-- Mfr. Whole seconds of stoppage during each booking.
theorem pressOrder (delay : Nat) :
    240 * 4 = (20 - 4) * 60 ∧ 13 * 15 = 195 ∧ 12 * 15 = 180 ∧
    (delay + 185 * 4 ≤ 16 * 60 ↔ delay ≤ 220) ∧
    (delay + 185 * 4 ≤ 15 * 60 ↔ delay ≤ 160) := by
  omega

-- P07. Pretend each player is dealt a pair of numbered slips at the start.
-- Keep even unused slips in the denominator. Count tokens, not admissions.
def pairPot (n w gate : Nat) (first second : Bool) : Nat :=
  let reward (draw : Bool) (slip : Nat) :=
    if draw then (if slip < w then 10 else 0) else 4
  ((List.range n).map fun i =>
    ((List.range n).map fun j =>
      let a := reward first i
      a + if gate ≤ a then reward second j else 0).sum).sum

theorem restrictedPot :
    pairPot 10 5 4 false false = 8*100 ∧
    pairPot 10 5 4 true true = 750 ∧ pairPot 10 5 0 true true = 10*100 ∧
    pairPot 10 5 4 false true = 9*100 ∧ pairPot 10 5 4 true false = 7*100 := by
  decide

theorem eightPot :
    pairPot 8 3 4 false false = 512 ∧ pairPot 8 3 4 false true = 496 ∧
    pairPot 8 3 4 true false = 336 ∧ pairPot 8 3 4 true true = 330 := by
  decide

theorem switchPot :
    pairPot 10 6 4 false true = 1000 ∧ pairPot 10 6 4 true true = 960 ∧
    pairPot 10 7 4 false true = 1100 ∧ pairPot 10 7 4 true true = 1190 := by
  decide

theorem switchPoint : ∀ extra : Fin 6,
    let pot := pairPot 10 (5 + extra.val) 4
    pot true false < pot true true ∧ pot false false < pot false true ∧
    (pot false true < pot true true ↔ 2 ≤ extra.val) ∧
    (pot true true < pot false true ↔ extra.val < 2) := by
  decide

theorem loseSlot : ∀ extra : Fin 6,
    let pot := pairPot 10 (5 + extra.val) 5
    pot false false = 400 ∧ pot false true = 400 ∧ pot false true < pot true true := by
  decide

-- Pfr. The observed rates differ by 134 against a base of 722 on a scale
-- of one thousand. Rounding the relative drop to a whole percent gives 19.
theorem raceRates :
    722 - 588 = 134 ∧ (100 * 134 + 722 / 2) / 722 = 19 ∧ 722 - 588 ≠ 190 := by
  decide

-- S01. Two independent time budgets once the machine feeds itself.
theorem parallelTags (n b : Nat) (hand : n ≤ 3) (paper : b ≤ 1) :
    let total := written n + 6*b
    total ≤ 17 ∧ (total = 17 ↔ n = 3 ∧ b = 1) := by
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by omega
  rcases this with rfl | rfl | rfl | rfl <;> simp [written] <;> omega

-- S02. The first three values are the rows of the same private card table.
def stickerRound (step p : Nat) : Nat :=
  let buyers := if p = 2 then 10 else if p = 3 then 7 else 4
  let stock := if p = 2 then 6 else if p = 3 then 7 else 9
  if buyers > stock then p + step else if buyers < stock then p - step else p

def priceAfter : Nat → Nat
  | 0 => 2
  | n + 1 => stickerRound 2 (priceAfter n)

theorem onePointStep (p : Nat) (inTable : p = 2 ∨ p = 3 ∨ p = 4) :
    stickerRound 1 p = 3 := by
  rcases inTable with rfl | rfl | rfl <;> decide

theorem twoPointStep (n : Nat) : priceAfter n = 2 ∨ priceAfter n = 4 := by
  induction n with
  | zero => exact Or.inl rfl
  | succ n ih =>
    rw [priceAfter]
    rcases ih with h | h <;> rw [h] <;> decide

theorem hiddenQueue :
    min 7 7 = min 8 7 ∧ 7 - min 7 7 = 0 ∧ 8 - min 8 7 = 1 := by decide

-- S04. x and y count HALF-boxes of work. The new jig takes five
-- minutes per half-box on A's line. No change in either card rate.
def jigPlan (a b x y : Nat) : Prop :=
  15*a + 5*x ≤ 120 ∧ 30*b + 30*y ≤ 120

def halfBoxes (c : Nat) : Nat := min (28-c) (36-3*c)

theorem jigBound (a b x y : Nat) (h : jigPlan a b x y) :
    x+y ≤ halfBoxes (a+b) := by
  unfold jigPlan at h
  unfold halfBoxes
  omega

theorem jigAttains (c : Nat) (hc : c ≤ 12) :
    ∃ a b x y, jigPlan a b x y ∧ a+b = c ∧ x+y = halfBoxes c := by
  refine ⟨c - min c 4, min c 4, 24 - 3 * (c - min c 4), 4 - min c 4, ?_⟩
  unfold jigPlan halfBoxes
  omega

theorem jigPoints :
    halfBoxes 0 = 28 ∧ halfBoxes 4 = 24 ∧ halfBoxes 6 = 18 ∧ halfBoxes 12 = 0 := by
  decide

-- A one-off filing cost versus the same search on every Friday.
theorem drawingBalance (weeks : Nat) (h : 1 ≤ weeks) :
    (25 * weeks - 20 = 15 * weeks ↔ weeks = 2) ∧
    (25 * weeks - 20 > 15 * weeks ↔ 3 ≤ weeks) := by omega

-- With a known resale price, the maximum cash requirement is a separate constraint.
theorem risingRental (rent : Nat) :
    (rent + 70 > 80 ↔ 10 < rent) ∧
    (75 - (80 - 70) : Nat) = 65 := by omega

-- One of each type. True is the five-power lens. Group E requires it.
-- All ten pairs must have separate lenses or nonoverlapping use intervals.
def deskPlan (a b c d : Bool) (duration check : Nat) : Prop :=
  (a ≠ b    ∨ 15 + check ≤ 10) ∧ (a ≠ c    ∨ 15 + check ≤ 20) ∧
  (a ≠ d    ∨ 15 + check ≤ 30) ∧ (a ≠ true ∨ 15 + check ≤ 40) ∧
  (b ≠ c    ∨ 25 + check ≤ 20) ∧ (b ≠ d    ∨ 25 + check ≤ 30) ∧
  (b ≠ true ∨ 25 + check ≤ 40) ∧ (c ≠ d    ∨ 35 + check ≤ 30) ∧
  (c ≠ true ∨ 35 + check ≤ 40) ∧ (d ≠ true ∨ 30 + duration + check ≤ 40)

theorem deskAlternates (a b c d : Bool) (duration check : Nat) :
    deskPlan a b c d duration check ↔
      b = !a ∧ c = a ∧ d = !a ∧ check ≤ 5 ∧
        (a = true ∨ duration + check ≤ 10) := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp [deskPlan] <;> omega

theorem deskSwitch :
    deskPlan true false true false 15 0 ∧ ¬deskPlan false true false true 15 0 ∧
    deskPlan false true false true 10 0 ∧ ¬deskPlan false true false true 10 1 := by
  simp only [deskAlternates]
  decide

-- S04. Each crew works for a year, any whole-crew split is allowed.
theorem twoSavings (cost : Nat) :
    (∃ p e : Nat, p+e = cost ∧ 80+p < 90 ∧ 100+e < 120) ↔ cost ≤ 28 := by
  constructor
  · rintro ⟨p, e, heq, hp, he⟩
    omega
  · intro h
    refine ⟨min cost 9, cost - min cost 9, ?_⟩
    omega

-- Count half-years instead, keeping the total work at 29 person-years.
theorem splitHalfYears :
    19 + 39 = (2:Nat)*29 ∧ 2*80+19 < 2*90 ∧ 2*100+39 < 2*120 := by
  decide

-- The same information can require different actions. This covers
-- deterministic rules on what is actually visible, not rules that ask more.
theorem sameViewForcesError {View Answer : Type} {v w : View} {x y : Answer}
    (same : v = w) (different : x ≠ y) (rule : View → Answer) :
    rule v ≠ x ∨ rule w ≠ y := by
  by_cases first : rule v = x
  · right
    intro second
    exact different (first.symm.trans ((congrArg rule same).trans second))
  · exact Or.inl first

-- The order, labels and first words are fixed. Returning 17 versus 71
-- is the only change. The declaration is absent from the first view.
theorem returnTop (rule : Nat × Nat → Nat) :
    rule (17, 71) ≠ 17 ∨ rule (17, 71) ≠ 71 :=
  sameViewForcesError rfl (by decide) rule

theorem unknownPeople (rule : List Nat → Nat) :
    rule (firstLog.map Prod.fst) ≠ (firstLog.map Prod.snd).eraseDups.length ∨
    rule (secondLog.map Prod.fst) ≠ (secondLog.map Prod.snd).eraseDups.length :=
  sameViewForcesError hiddenVisitors.1 (by decide) rule

-- A blank answer differs from a no. Each row lists all three answers
-- in order. Only exactly matching known ticks survive.
def fiveReturns : List (Nat × Bool × Bool × Bool) :=
  [(17,true,true,false), (71,true,false,false), (23,false,true,false),
   (32,false,false,false), (45,false,false,true)]

def compatibleReturns (first second third : Option Bool) : List Nat :=
  let ok (tick : Option Bool) (answer : Bool) := tick.isNone || tick == some answer
  (fiveReturns.filter fun (_, a, b, c) =>
    ok first a && ok second b && ok third c).map Prod.fst

theorem blankBox :
    compatibleReturns (some false) (some false) none = [32, 45] ∧
    compatibleReturns (some true) (some true) none = [17] ∧
    compatibleReturns (some false) (some false) (some false) = [32] ∧
    compatibleReturns (some false) (some false) (some true) = [45] := by
  decide

theorem everyReturnIdentified :
    fiveReturns.map Prod.fst = [17, 71, 23, 32, 45] ∧
    fiveReturns.all (fun (code, a, b, c) =>
      compatibleReturns (some a) (some b) (some c) == [code]) = true := by
  decide

-- Fin 3 indexes the three lists and Fin 4 the rows, both from zero.
-- Print membership of lists one and two, then of rows 1/2 and 1/3.
def twelveCard (item : Fin 3 × Fin 4) : Bool × Bool × Bool × Bool :=
  (item.1 == 0, item.1 == 1, item.2 < 2, item.2 == 0 || item.2 == 2)

theorem twelveDifferent :
    ∀ (i : Fin 3) (j : Fin 4) (k : Fin 3) (l : Fin 4),
      twelveCard (i,j) = twelveCard (k,l) → (i,j) = (k,l) := by
  decide

-- Simons and Chabris (1999), Table 1. Assume nearest whole percent
-- with ties rounded upward. These are counts inferred from the print.
def wholePercent (n group : Nat) : Nat := (200*n + group) / (2*group)

def possibilities (group pct : Nat) : List Nat :=
  (List.range (group+1)).filter (fun n => wholePercent n group == pct)

theorem recoverOneCell (a b : Nat) (same : wholePercent a 12 = wholePercent b 12) :
    a = b := by
  unfold wholePercent at same
  omega

-- Four columns in print order. Group the two filming styles by event.
theorem countTable :
    [58,92,33,42,100,58,83,58].map (possibilities 12) =
      [[7],[11],[4],[5],[12],[7],[10],[7]] ∧
    [8,67,8,25,42,83,50,58].map (possibilities 12) =
      [[1],[8],[1],[3],[5],[10],[6],[7]] ∧
    [7,11,4,5,12,7,10,7].sum = 63 ∧ [1,8,1,3,5,10,6,7].sum = 41 ∧
    wholePercent 63 96 = 66 ∧ wholePercent 41 96 = 43 := by
  decide

theorem countProse :
    possibilities 96 65 = [62] ∧ possibilities 96 44 = [42] ∧
    63+41 = 62+42 ∧ wholePercent (63+41) 192 = 54 ∧
    wholePercent (62+42) 192 = 54 ∧ 63 > 41 ∧ 62 > 42 := by
  decide

-- No underlying pair can meet both rounded event rates and the printed
-- cell counts. This does not locate a transcription or measurement error.
theorem inconsistentEvents (u g : Nat) (table : (u,g) = (63,41)) :
    ¬(wholePercent u 96 = 65 ∧ wholePercent g 96 = 44) := by
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj table
  decide

-- Complete binary records. The three other counts are first only,
-- second only and neither. No constraints are assumed on the ordering.
def pairedSuccesses (n a b both : Nat) : Prop :=
  ∃ x y z : Nat, both + x = a ∧ both + y = b ∧ both + x + y + z = n

theorem overlapRange (n a b both : Nat) :
    pairedSuccesses n a b both ↔ a + b ≤ n + both ∧ both ≤ a ∧ both ≤ b := by
  constructor
  · rintro ⟨x, y, z, h₁, h₂, h₃⟩
    omega
  · intro h
    exact ⟨a - both, b - both, n + both - (a + b), by omega, by omega, by omega⟩

theorem forksAndHandoffs (k : Nat) :
    (pairedSuccesses 75 35 50 k ↔ 10 ≤ k ∧ k ≤ 35) ∧
    (pairedSuccesses 10 8 7 k ↔ 5 ≤ k ∧ k ≤ 7) := by
  rw [overlapRange, overlapRange]
  omega

-- Compare exact fractions without rounding. Only complete rows enter.
theorem rankByPairs :
    24 + 11 + 26 + 14 + 5 = 80 ∧ 23 + 12 + 28 + 6 + 6 = 75 ∧
    24 > 23 ∧ 24 * 69 < 23 * 75 ∧ 24 * 100 = 32 * 75 ∧ 23 * 3 = 69 := by
  decide

-- Introduction. Scores run from 0 to 100, all earlier scores are 60.
-- Work with the exact total, before rounding any displayed mean.
def cappedScores (xs : List Nat) : Prop := ∀ x ∈ xs, x ≤ 100

theorem fillScores (n t : Nat) (ht : t ≤ 100 * n) :
    ∃ xs : List Nat, xs.length = n ∧ xs.sum = t ∧ cappedScores xs := by
  induction n generalizing t with
  | zero =>
    have : t = 0 := by omega
    exact ⟨[], rfl, this.symm, by simp [cappedScores]⟩
  | succ n ih =>
    obtain ⟨xs, hlen, hsum, cap⟩ := ih (t - 100) (by omega)
    refine ⟨min t 100 :: xs, by simp [hlen], ?_, ?_⟩
    · simp only [List.sum_cons, hsum]
      omega
    · simp [cappedScores, show min t 100 ≤ 100 by omega]
      exact cap

theorem scoreBounds (xs : List Nat) (cap : cappedScores xs) :
    xs.sum ≤ 100 * xs.length ∧
    ∀ x ∈ xs, xs.sum + 100 ≤ 100 * xs.length + x := by
  induction xs with
  | nil => simp
  | cons a tail ih =>
    have ⟨ha, ht⟩ : a ≤ 100 ∧ cappedScores tail := by
      simpa [cappedScores] using cap
    obtain ⟨b, f⟩ := ih ht
    simp only [List.sum_cons, List.length_cons, List.mem_cons]
    constructor
    · omega
    · intro x hx
      rcases hx with h | h
      · omega
      · have := f x h
        omega

theorem riseLine (others total : Nat) (ok : total ≤ 100 * (others + 1)) :
    ((∃ xs : List Nat, xs.length = others + 1 ∧ xs.sum = total ∧ cappedScores xs) ∧
      ∀ xs : List Nat, xs.length = others + 1 → xs.sum = total → cappedScores xs →
        ∀ x ∈ xs, 60 < x) ↔ 100 * others + 61 ≤ total := by
  constructor
  · rintro ⟨_, h⟩
    apply Classical.byContradiction
    intro small
    obtain ⟨xs, len, s, cap⟩ := fillScores others (total - 60) (by omega)
    have bound : cappedScores (min total 60 :: xs) := by
      simp [cappedScores, show min total 60 ≤ 100 by omega]
      exact cap
    have := h (min total 60 :: xs) (by simp [len])
      (by simp only [List.sum_cons, s]; omega) bound _ List.mem_cons_self
    omega
  · intro h
    refine ⟨fillScores _ _ ok, ?_⟩
    intro xs len s cap x hx
    have := (scoreBounds xs cap).2 x hx
    omega

-- Sfr. Keep the count of photos distinct from logged views.
def photos : List (Option Nat) → Nat
  | [] => 0
  | none :: tail => 1 + photos tail
  | some n :: tail => 1 + n + photos tail

theorem photoBounds (h : List (Option Nat)) :
    h.length ≤ photos h ∧ photos h ≤ loggedViews h := by
  induction h with
  | nil => decide
  | cons x rest ih =>
    cases x <;> simp only [List.length_cons, photos, loggedViews] <;> omega

theorem fourPossibilities (n : Nat) :
    (∃ h, loggedViews h = 4 ∧ List.length h = n) ↔ 1 ≤ n ∧ n ≤ 4 := by
  constructor
  · rintro ⟨h, v, len⟩
    have := photoBounds h
    have : h.length ≠ 0 := by
      intro l
      have : h = [] := List.length_eq_zero_iff.mp l
      simp [this, loggedViews] at v
    omega
  · intro hn
    have : n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 := by omega
    rcases this with rfl | rfl | rfl | rfl
    · exact ⟨[some 2], rfl, rfl⟩
    · exact ⟨[none, some 1], rfl, rfl⟩
    · exact ⟨[none, none, some 0], rfl, rfl⟩
    · exact ⟨[none, none, none, none], rfl, rfl⟩

theorem threePhotos (n : Nat) :
    (∃ h, loggedViews h = 4 ∧ photos h = 3 ∧ List.length h = n) ↔
      1 ≤ n ∧ n ≤ 3 := by
  constructor
  · rintro ⟨h, v, p, len⟩
    have := (fourPossibilities n).mp ⟨h, v, len⟩
    have := photoBounds h
    omega
  · intro hn
    have : n = 1 ∨ n = 2 ∨ n = 3 := by omega
    rcases this with rfl | rfl | rfl
    · exact ⟨[some 2], rfl, rfl, rfl⟩
    · exact ⟨[none, some 1], rfl, rfl, rfl⟩
    · exact ⟨[none, none, some 0], rfl, rfl, rfl⟩

-- One row per difficulty, with a whole number of attempts and completions.
structure DifficultyRow where
  oldSize : Nat
  oldDone : Nat
  newSize : Nat
  newDone : Nat

def improves (r : DifficultyRow) : Prop :=
  0 < r.oldSize ∧ 0 < r.newSize ∧ r.oldDone ≤ r.oldSize ∧ r.newDone ≤ r.newSize ∧
  r.oldDone * r.newSize < r.newDone * r.oldSize

def upsideDown (n : Nat) (xs : List DifficultyRow) : Prop :=
  (∀ r ∈ xs, improves r) ∧
  (xs.map DifficultyRow.oldSize).sum = n ∧
  (xs.map DifficultyRow.newSize).sum = n ∧
  (xs.map DifficultyRow.newDone).sum < (xs.map DifficultyRow.oldDone).sum

theorem oneRowRoom (r : DifficultyRow) (h : improves r) :
    r.oldDone < r.oldSize ∧ 0 < r.newDone := by
  obtain ⟨_, _, ho, hn, lt⟩ := h
  constructor
  · apply Nat.lt_of_le_of_ne ho
    intro eq
    rw [eq, Nat.mul_comm] at lt
    exact Nat.not_lt_of_ge (Nat.mul_le_mul_right _ hn) lt
  · apply Nat.lt_of_not_ge
    intro no
    rw [Nat.eq_zero_of_le_zero no, Nat.zero_mul] at lt
    omega

theorem rowMargins (xs : List DifficultyRow) (h : ∀ r ∈ xs, improves r) :
    (xs.map DifficultyRow.oldDone).sum + xs.length ≤ (xs.map DifficultyRow.oldSize).sum ∧
    xs.length ≤ (xs.map DifficultyRow.newDone).sum := by
  induction xs with
  | nil => simp
  | cons r rs ih =>
    obtain ⟨a, b⟩ := oneRowRoom r (h r (by simp))
    obtain ⟨c, d⟩ := ih (fun y hy => h y (by simp [hy]))
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    omega

theorem minimumCards (n : Nat) (xs : List DifficultyRow) (h : upsideDown n xs) :
    2 * xs.length + 1 ≤ n := by
  obtain ⟨better, size, _, fewer⟩ := h
  obtain ⟨a, b⟩ := rowMargins xs better
  omega

-- Use one large row, one single attempt and k one-person rows.
-- m allows any surplus above the minimum, including no surplus.
theorem makeCards (k m : Nat) :
    ∃ xs : List DifficultyRow, xs.length = k+2 ∧ upsideDown (2*(k+2)+1+m) xs := by
  let large := k + 4 + m
  let one : DifficultyRow := ⟨1,0,1,1⟩
  refine ⟨⟨large,large-1,1,1⟩ :: ⟨1,0,large,1⟩ :: List.replicate k one, ?_, ?_, ?_, ?_, ?_⟩
  · simp
  · intro r hr
    simp only [List.mem_cons, List.mem_replicate] at hr
    rcases hr with rfl | rfl | ⟨_, rfl⟩ <;> simp [improves, large, one] <;> omega
  all_goals simp [large, one] <;> omega

theorem exactDeckSize (g n : Nat) (groups : 2 ≤ g) :
    (∃ xs : List DifficultyRow, xs.length = g ∧ upsideDown n xs) ↔ 2*g+1 ≤ n := by
  constructor
  · rintro ⟨xs, rfl, h⟩
    exact minimumCards n xs h
  · intro limit
    have witness := makeCards (g-2) (n-(2*g+1))
    rwa [show g-2+2 = g by omega, show 2*g+1+(n-(2*g+1)) = n by omega] at witness

theorem matchedRows (xs : List DifficultyRow) (hi : ∀ r ∈ xs, improves r)
    (matched : ∀ r ∈ xs, r.oldSize = r.newSize) :
    (xs.map DifficultyRow.oldDone).sum + xs.length ≤ (xs.map DifficultyRow.newDone).sum := by
  induction xs with
  | nil => simp
  | cons r rs ih =>
    have h := (hi r (by simp)).2.2.2.2
    rw [matched r (by simp)] at h
    have inc : r.oldDone < r.newDone := by
      apply Nat.lt_of_not_ge
      intro no
      exact Nat.not_lt_of_ge (Nat.mul_le_mul_right _ no) h
    have tail := ih (fun y hy => hi y (by simp [hy])) (fun y hy => matched y (by simp [hy]))
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    omega

-- Each participant has a definite first-attempt outcome under either handout.
-- A changed answer either adds or removes a finish. The other answers stay put.
-- a, b, c and d are observed counts: old finished, old unfinished,
-- new finished, new unfinished. New helps only in cells b and c, and hurts
-- only in a and d. Only one of each person's outcomes was observed.
def compatibleChange (a b c d : Nat) (protect : Bool) (delta : Int) : Prop :=
  ∃ h₁ h₂ g₁ g₂ : Nat, h₁ ≤ a ∧ h₂ ≤ d ∧ g₁ ≤ b ∧ g₂ ≤ c ∧
    (protect = true → h₁ + h₂ = 0) ∧
    (a - h₁ : Nat) + g₁ + c - ((a : Int) + (c - g₂ : Nat) + h₂) = delta

theorem possibleChanges (a b c d : Nat) (p : Bool) (z : Int) :
    compatibleChange a b c d p z ↔
    (if p then 0 else -((a : Int) + d)) ≤ z ∧ z ≤ (b : Int) + c := by
  constructor
  · rintro ⟨h₁,h₂,g₁,g₂,ha,hd,hb,hc,hp,rfl⟩
    cases p <;> simp at * <;> omega
  · intro lim
    by_cases positive : 0 ≤ z
    · refine ⟨0,0,min z.toNat b,z.toNat - b,?_⟩
      simp
      omega
    · refine ⟨min (-z).toNat a,(-z).toNat - a,0,0,?_⟩
      cases p <;> simp at * <;> omega

theorem tenFirstAttempts (z : Int) :
    (compatibleChange 3 2 2 3 false z ↔ -6 ≤ z ∧ z ≤ 4) ∧
    (compatibleChange 3 2 2 3 true z ↔ 0 ≤ z ∧ z ≤ 4) := by
  rw [possibleChanges, possibleChanges]
  exact ⟨Iff.rfl, Iff.rfl⟩

-- Stack order HH, HT, TH, TT. True is heads. A path starts on the
-- indicated face and passes the end of a flip to the start of the next.
inductive TossPath : Bool → Nat → Nat → Nat → Nat → Prop where
  | stop (side) : TossPath side 0 0 0 0
  | hh {a b c d} : TossPath true a b c d → TossPath true (a+1) b c d
  | ht {a b c d} : TossPath false a b c d → TossPath true a (b+1) c d
  | th {a b c d} : TossPath true a b c d → TossPath false a b (c+1) d
  | tt {a b c d} : TossPath false a b c d → TossPath false a b c (d+1)

inductive TossParts : Nat → Nat → Nat → Nat → Nat → Prop where
  | nil : TossParts 0 0 0 0 0
  | add {s n a b c d e f g h} : TossPath s a b c d → 0 < a+b+c+d →
      TossParts n e f g h → TossParts (n+1) (a+e) (b+f) (c+g) (d+h)

theorem tossImbalance {s a b c d} (path : TossPath s a b c d) :
    b ≤ c + s.toNat ∧ c + s.toNat ≤ b+1 := by
  induction path with
  | stop side => cases side <;> decide
  | _ => simp_all <;> omega

theorem tossLower {n a b c d} (parts : TossParts n a b c d) :
    c ≤ b + n ∧ b ≤ c + n := by
  induction parts with
  | nil => decide
  | @add side _ _ _ _ _ _ _ _ _ path _ _ ih =>
    obtain ⟨l, u⟩ := tossImbalance path
    cases side <;> simp at l u <;> omega

theorem oneLongPath (a b d : Nat) : TossPath false a b (b+1) d := by
  have heads : TossPath true a 0 0 0 := by
    induction a with
    | zero => exact .stop true
    | succ _ ih => exact .hh ih
  have pairs : TossPath false a b (b+1) 0 := by
    induction b with
    | zero => exact .th heads
    | succ _ ih => exact .th (.ht ih)
  induction d with
  | zero => exact pairs
  | succ _ ih => exact .tt ih

theorem tossMinimum (a b d k : Nat) :
    TossParts (k+1) a b (b+1+k) d ∧
    ∀ n, TossParts n a b (b+1+k) d → k+1 ≤ n := by
  constructor
  · induction k with
    | zero =>
      exact .add (oneLongPath a b d) (by omega) .nil
    | succ k ih =>
      simpa only [Nat.zero_add, Nat.one_add] using
        TossParts.add (.th (.stop true)) (by decide) ih
  · intro n parts
    have h := (tossLower parts).1
    omega

theorem publishedTable :
    TossParts 506 88829 86086 86592 89250 ∧
    ∀ n, TossParts n 88829 86086 86592 89250 → 506 ≤ n :=
  tossMinimum 88829 86086 89250 505

-- Compute in ten-thousandths of a day for the stated 365.2422 model.
-- For the date example the first of the 400 years is 2001.
theorem leapCount (n : Nat) :
    2422 * 400 = 968800 ∧ (100 * 10000 : Int) - 968800 = 31200 ∧
    (968800 - 1200 ≤ n * 10000 ∧ n * 10000 ≤ 968800 + 1200 ↔ n = 97) ∧
    (n * 10000 + 1200 ≤ 968800 ∨ 968800 + 1200 ≤ n * 10000) := by
  omega

theorem twoLeapRules :
    400/4 - 3 = 97 ∧ (2300%4, 2300%100, 2300%400) = (0,0,300) ∧
    (2400%4, 2400%100, 2400%400) = (0,0,0) ∧
    365*400 + 97 = 146097 ∧ 146097*10000 = 3652425*400 := by decide

-- In a register of single and split problems, a whole problem gets credit
-- only when every one of its entries succeeds. Count unsuccessful entries
-- (including unattempted ones), not points on a competition mark scheme.
def credited (single double missed good : Nat) : Prop :=
  ∃ failed one both : Nat, failed ≤ single ∧ one+both ≤ double ∧
    failed + one + 2*both = missed ∧ good + failed + one + both = single + double

theorem wholeRange (s d m g : Nat) :
    credited s d m g ↔
    s+d ≤ g+m ∧ g+m ≤ s+2*d ∧ 2*g+m ≤ 2*(s+d) := by
  constructor
  · rintro ⟨failed,one,both,hf,hd,hm,hg⟩
    omega
  · rintro ⟨lo,hi,hits⟩
    let b := g + m - (s+d)
    let r := m - 2*b
    exact ⟨min s r, r-s, b, by omega, by omega, by omega, by omega⟩

theorem geometryRange (g : Nat) :
    credited 40 5 8 g ↔ 37 ≤ g ∧ g ≤ 41 := by
  rw [wholeRange]
  omega

theorem splitCorrection {s d m g a b c : Nat}
    (misses : a + b + 2*c = m) (count : g + a + b + c = s + d) :
    g+m = s+d+c := by
  omega

theorem twoExamples :
    (∀ n : Nat, n ≤ 1 → 2*n = 2*n*n) ∧
    (2*3 : Nat) = 6 ∧ (2*3*3 : Nat) = 18 := by
  refine ⟨?_, by decide⟩
  intro n h
  have e : n = 0 ∨ n = 1 := by omega
  rcases e with rfl | rfl <;> decide

-- S04. Work is measured in half-boxes, including unfinished work.
-- k=2 is the original tool, k=3 the jig. A card takes k half-boxes on A's time.
def exactFront (k c h : Nat) : Prop :=
  ∃ a b x y : Nat, a+b = c ∧ x+y = h ∧ k*a+x ≤ k*8 ∧ b+y ≤ 4

theorem oldHalfBoxes (c h : Nat) :
    exactFront 2 c h ↔ c+h ≤ 20 ∧ 2*c+h ≤ 24 := by
  constructor
  · rintro ⟨a,b,x,y,p,q,r,s⟩
    omega
  · intro bounds
    refine ⟨c-4, min c 4, min h (16-2*(c-4)), h-(16-2*(c-4)), ?_⟩
    omega

theorem jigHalfBoxes (c h : Nat) :
    exactFront 3 c h ↔ c+h ≤ 28 ∧ 3*c+h ≤ 36 := by
  constructor
  · rintro ⟨a,b,x,y,p,q,r,s⟩
    omega
  · intro bounds
    refine ⟨c-4, min c 4, min h (24-3*(c-4)), h-(24-3*(c-4)), ?_⟩
    omega

theorem jigImprovement (c : Nat) (h : c ≤ 12) :
    min (28-c) (36-3*c) - min (20-c) (24-2*c) = min 8 (12-c) := by
  omega

-- M05. A row is one student. True means a correct response.
abbrev ThreeItems := Bool × Bool × Bool

def responses (p : ThreeItems → Bool) (xs : List ThreeItems) := (xs.filter p).length
def perfect (r : ThreeItems) := r.1 && r.2.1 && r.2.2

theorem responseBounds (xs : List ThreeItems) :
    responses perfect xs ≤ responses (·.2.1) xs ∧
    responses (·.1) xs + responses (·.2.1) xs + responses (·.2.2) xs ≤
      2*xs.length + responses perfect xs := by
  induction xs with
  | nil => simp [responses]
  | cons x xs ih =>
    rcases x with ⟨a,b,c⟩
    unfold responses at *
    cases a <;> cases b <;> cases c <;> simp [perfect] at * <;> omega

theorem biberBounds (xs : List ThreeItems)
    (n : xs.length = 55) (a : responses (·.1) xs = 52)
    (b : responses (·.2.1) xs = 46) (c : responses (·.2.2) xs = 53) :
    41 ≤ responses perfect xs ∧ responses perfect xs ≤ 46 := by
  have h := responseBounds xs
  omega

-- Move the block of five misses relative to the block of nine misses.
def twoLists (start : Nat) : List ThreeItems :=
  (List.range 55).map fun i =>
    (!(decide (start ≤ i ∧ i < start+3)), decide (9 ≤ i),
      !(decide (start+3 ≤ i ∧ i < start+5)))

def correctCounts (xs : List ThreeItems) :=
  (xs.length, responses (·.1) xs, responses (·.2.1) xs, responses (·.2.2) xs,
   responses perfect xs)

theorem possibleScores :
    ([9,8,7,6,5,4] : List Nat).map (fun n => correctCounts (twoLists n)) =
      ([41,42,43,44,45,46] : List Nat).map (fun m => (55,52,46,53,m)) := by
  decide

-- learning_path.s2. Units of cash. A starts with 'early', pays 5 at nine,
-- transfers x at ten, receives 'late' at four and transfers y at five.
-- B has 20 before the transfers and must pay 100 before noon.
def cashPlan (early late x y : Nat) : Prop :=
  5 + x ≤ early ∧ 100 ≤ 20 + x ∧ y ≤ early - 5 - x + late ∧ x + y = 110

theorem splitOnTime (early late : Nat) :
    (∃ x y, cashPlan early late x y) ↔ 85 ≤ early ∧ 115 ≤ early + late := by
  constructor
  · rintro ⟨x, y, plan⟩
    unfold cashPlan at plan
    omega
  · intro enough
    refine ⟨80, 30, ?_⟩
    unfold cashPlan
    omega

theorem onlySplit (x y : Nat) :
    cashPlan 85 30 x y ↔ x = 80 ∧ y = 30 := by
  unfold cashPlan
  omega

theorem oneUnitLater :
    84 + 31 = 85 + 30 ∧ 84 - 5 + 31 = 110 ∧ 20 + (84 - 5) = 99 ∧
    ¬ ∃ x y, cashPlan 84 31 x y := by
  rw [splitOnTime]
  decide

theorem transferKeepsTotal (a b x : Nat) (available : x ≤ a) :
    (a - x) + (b + x) = a + b ∧ a + (b + x) = (a + b) + x := by
  omega

-- Distinct people, with a fixed outcome for each. Select the next person for
-- the old group or leave the person to the new group. Preserve multiplicity.
def oldScores : Nat → List Nat → List Nat
  | 0, _ => [0]
  | _+1, [] => []
  | k+1, x::xs => (oldScores k xs).map (x+·) ++ oldScores (k+1) xs

def oldDraw := oldScores 5 [1,1,1,1,1,0,0,0,0,0]

theorem fiveOfTen :
    oldDraw.length = 252 ∧
    (List.range 6).map (fun k => oldDraw.count k) = [1,25,100,100,25,1] := by
  decide +kernel

theorem swapHands :
    oldDraw.count 0 + oldDraw.count 5 = 2 ∧
    (oldDraw.filter (fun s => s > 5-s)).length = 126 ∧
    (oldDraw.filter (fun s => s < 5-s)).length = 126 ∧
    ¬ ∃ s : Nat, s+s = 5 := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_⟩
  omega

-- A finishes only with the old sheet. B finishes only with the new one.
-- The fixed eight others contribute four completions in any assignment.
def switchedPairFinishes (oldA oldB : Bool) :=
  4 + (if oldA then 1 else 0) + (if oldB then 0 else 1)

theorem equalTotalsCanHideChanges :
    switchedPairFinishes true true = 5 ∧ switchedPairFinishes false false = 5 ∧
    switchedPairFinishes true false = 6 ∧ switchedPairFinishes false true = 4 := by decide +kernel

-- The most recently processed code is at the head of the history.
-- A slip is represented by its membership predicate.
def bookSlips : List String → (String → Prop) × (String → Prop)
  | [] => (fun _ => False, fun _ => False)
  | x :: earlier =>
    let (seen, warned) := bookSlips earlier
    (fun q => q = x ∨ seen q, fun q => (q = x ∧ seen x ∧ ¬warned x) ∨ warned q)

theorem bookSlipContents (history : List String) (code : String) :
    ((bookSlips history).1 code ↔ history.count code ≥ 1) ∧
    ((bookSlips history).2 code ↔ history.count code ≥ 2) := by
  induction history with
  | nil => simp [bookSlips]
  | cons x xs ih =>
    by_cases same : code = x
    · subst x
      simp only [bookSlips, List.count_cons, beq_self_eq_true, ↓reduceIte, true_and,
                 eq_self, true_or, ih.1, ih.2]
      grind
    · have neq : (x == code) = false := by simp [Ne.symm same]
      simpa [bookSlips, List.count_cons, same, neq] using ih

theorem bookAlert (earlier : List String) (code : String) :
    let slips := bookSlips earlier.reverse
    (slips.1 code ↔ earlier.count code ≥ 1) ∧
    (slips.1 code ∧ ¬slips.2 code ↔ earlier.count code = 1) := by
  have h := bookSlipContents earlier.reverse code
  rw [List.count_reverse] at h
  dsimp only
  rw [h.1, h.2]
  omega

-- Finite counts, with a positive number of visits for each distinct code.
theorem repeatBudget (visits : List Nat) (nonempty : ∀ n ∈ visits, n ≥ 1) :
    visits.sum = visits.length + (visits.map (· - 1)).sum ∧
    (visits.filter (2 ≤ ·)).length ≤ visits.length ∧
    (visits.filter (2 ≤ ·)).length ≤ (visits.map (· - 1)).sum ∧
    ((visits.filter (2 ≤ ·)).length = 0 → (visits.map (· - 1)).sum = 0) := by
  induction visits with
  | nil => simp
  | cons x xs ih =>
    simp only [List.forall_mem_cons] at nonempty
    specialize ih nonempty.2
    have lower := nonempty.1
    by_cases big : 2 ≤ x
    · simp [big]; omega
    · simp [big] at ih ⊢
      grind

theorem shortestDeskTest (visits : List Nat) (nonempty : ∀ n ∈ visits, n ≥ 1) :
    let every := (visits.map (· - 1)).sum
    let once := (visits.filter (2 ≤ ·)).length
    let first := min 1 every
    every ≠ once → once ≠ first → every ≠ first → 5 ≤ visits.sum := by
  have h := repeatBudget visits nonempty
  dsimp only
  omega

-- The only returning listener attends r talks. Everyone else comes once.
theorem headCountFromReplies (r others : Nat) (repeatVisit : 2 ≤ r) :
    (r ≤ 3 → others + r = 5 → others + 1 = if r = 3 then 3 else 4) ∧
    (r ≤ 4 → others + r = 6 →
      (others + 1 = if r = 4 then 3 else if r ≥ 3 then 4 else 5) ∧
      (others + 1 = if r < 3 then 5 else if r = 4 then 3 else 4)) := by
  grind

-- The question can inspect the entire sheet. It need not use a particular predicate.
theorem oneReplyCannotSuffice (a b c : Bool) (readBack : Bool → Nat) :
    ¬ (readBack a = 3 ∧ readBack b = 4 ∧ readBack c = 5) := by
  cases a <;> cases b <;> cases c <;> omega

theorem whichQuestionFirst (three four five : Nat) :
    let allFirst := three + 2 * four + 2 * five
    let anyThreeFirst := 2 * three + 2 * four + five
    (allFirst < anyThreeFirst ↔ five < three) ∧
    (allFirst = anyThreeFirst ↔ three = five) ∧
    (anyThreeFirst < allFirst ↔ three < five) := by
  dsimp only
  omega

-- The school paper. Scores a and b are nonnegative counts of tenths.
-- Round half up at the end, or first on each test and then on the mean.
def paperDisplay (a b : Nat) := (a + b + 10) / 20
def paperEarly (a b : Nat) := ((a + 5) / 10 + (b + 5) / 10 + 1) / 2

theorem exactPass (a b : Nat) (exactMean : a + b = 1200) :
    600 ≤ a ∨ 600 ≤ b := by omega

theorem displayedSixty (a b : Nat) :
    (paperDisplay a b = 60 ↔ 1190 ≤ a + b ∧ a + b < 1210) ∧
    paperDisplay 596 596 = 60 ∧ 596 < 600 ∧ paperDisplay 600 600 = 60 := by
  unfold paperDisplay
  omega

-- Scores u and v in whole points. Restore tenths before calling the display.
theorem wholeScorePass (u v : Nat) (shown : paperDisplay (10*u) (10*v) = 60) :
    (60 ≤ u ∨ 60 ≤ v) ∧ paperDisplay 590 600 = 60 ∧ 590 < 600 := by
  unfold paperDisplay at *
  omega

theorem sameWholeInputs (u v : Nat) :
    paperEarly (10*u) (10*v) = paperDisplay (10*u) (10*v) := by
  unfold paperEarly paperDisplay
  omega

theorem closestDisplayTest (a b : Nat) (distinguishes : paperEarly a b ≠ paperDisplay a b) :
    (a + 1 ≤ b ∨ b + 1 ≤ a) ∧ paperDisplay 594 595 = 59 ∧ paperEarly 594 595 = 60 := by
  unfold paperEarly paperDisplay at *
  omega

-- Let the two programs read exactly the same scores.
theorem directionOfRounding (a b : Nat) :
    paperDisplay a b ≤ paperEarly a b ∧ paperEarly a b ≤ paperDisplay a b + 1 := by
  unfold paperDisplay paperEarly
  omega

theorem twoTestLog (a b : Nat) (early : paperEarly a b = 59) :
    (a + 5) / 10 + (b + 5) / 10 ≤ 118 ∧ a + b ≤ 1188 ∧ paperDisplay a b ≠ 60 := by
  unfold paperEarly at early
  unfold paperDisplay
  omega

def threeDisplay (a b c : Nat) := (a + b + c + 15) / 30
def threeEarly (a b c : Nat) :=
  (2*((a + 5)/10 + (b + 5)/10 + (c + 5)/10) + 3) / 6

theorem threeTestLog (a b c : Nat) :
    (threeDisplay a b c = 60 ∧ threeEarly a b c = 59 ↔
      (a + 5)/10 + (b + 5)/10 + (c + 5)/10 = 178 ∧ 1785 ≤ a+b+c) ∧
    threeDisplay 594 594 600 = 60 ∧ threeEarly 594 594 600 = 59 ∧
    threeDisplay 592 593 600 = 60 ∧ threeEarly 592 593 600 = 59 := by
  unfold threeDisplay threeEarly
  omega

-- One site, device and date/slot. None means the one canonical ticket
-- is free. A verified request may be taken only while still active.
-- Attempts are serialized by the keeper. Known is false during recovery.
def reserveTicket (slot : Option Nat) (id : Nat) (known active : Bool) : Option Nat :=
  if known && active && slot.isNone then some id else slot

def releaseTicket (slot id : Option Nat) (known verified : Bool) : Option Nat :=
  if known && verified && slot == id then none else slot

theorem holdBlocksSecond (a b : Nat) (known active : Bool) :
    reserveTicket (some a) b known active = some a := by
  simp [reserveTicket]

theorem twoDesks (first second : Nat) :
    reserveTicket (reserveTicket none first true true) second true true = some first := by
  simp [reserveTicket]

theorem pauseOnMissingEntry (slot : Option Nat) (id : Nat) (ok : Bool) :
    reserveTicket slot id false ok = slot ∧ reserveTicket slot id ok false = slot ∧
    releaseTicket slot (some id) false ok = slot ∧ releaseTicket slot (some id) ok false = slot ∧
    releaseTicket slot none true true = slot := by
  cases slot <;> simp [reserveTicket, releaseTicket]

theorem staleCancellation (old current : Nat) (different : old ≠ current) :
    releaseTicket (some current) (some old) true true = some current := by
  simp [releaseTicket, Ne.symm different]

theorem safeRebook (old current : Nat) (different : old ≠ current) :
    let free := releaseTicket (some old) (some old) true true
    let next := reserveTicket free current true true
    free = none ∧ next = some current ∧
      releaseTicket next (some old) true true = some current := by
  simpa [releaseTicket, reserveTicket] using Ne.symm different

-- One transfer. North acts on a matching confirmation, not on direct
-- access to the other ledger. The implication below is South's promise:
-- after sending that message it keeps the ticket through reconciliation.
def northAfter (north confirmed : Bool) := north && !confirmed

theorem transferKeepsOne (north south confirmed : Bool)
    (start : north = true ∨ south = true)
    (hold : confirmed = true → south = true) :
    northAfter north confirmed = true ∨ south = true := by
  cases confirmed
  · simpa [northAfter] using start
  · exact Or.inr (hold rfl)

theorem transferCost :
    (northAfter true false, true) = (true, true) ∧
    (northAfter true true, true) = (false, true) ∧
    (northAfter true true, false) = (false, false) := by decide

theorem serviceWork (n : Nat) :
    (18 + 4*n < 6*n ↔ 10 ≤ n) ∧
    (18 + 4*n ≤ 60 ↔ n ≤ 10) ∧
    (4*n ≤ 60 ↔ n ≤ 15) ∧
    (6*n ≤ 60 ↔ n ≤ 10) ∧
    18 + 4*5 = 38 ∧ 6*5 = 30 := by omega

end Applied
