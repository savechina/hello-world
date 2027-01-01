"""Offline editorial checks. Run with Python 3.11+ and the z3 command on PATH.

Each case is a manual translation. Free constants range over the declared sorts.
Check consistency before testing consequences. A witness disproves entailment,
not the conclusion itself. See pre-migration-review.md for interpretation.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/specs/001-general-knowledge"
EDITION = "5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc"
DECLARATIONS = """
(declare-const p Bool)
(declare-const q Bool)
(declare-const r Bool)
(declare-const s Bool)
(declare-const n Int)
(declare-const k Int)
(declare-const x Real)
(declare-const y Real)
(declare-const t Real)
(declare-const h Real)
(declare-const eps Real)
(define-fun sq ((a Real)) Real (* a a))
(define-fun err ((a Real)) Real (ite (< a 0) (- a) a))
(define-fun vol ((a Real)) Real (+ 7 (* 3 a) (* 2 (sq a))))
(define-fun cap ((a Int)) Int (ite (> (* a 2) 30) 30 (* a 2)))
(define-fun count3 ((a Int) (b Int) (c Int) (limit Int)) Int
 (+ (ite (> a limit) 1 0) (ite (> b limit) 1 0) (ite (> c limit) 1 0)))
"""


def prove(label, assumptions, conclusion):
    return label, assumptions, conclusion, "unsat"


def refute(label, assumptions, conclusion):
    return label, assumptions, conclusion, "sat"


# Cross-multiplication encodes quotients only where a nonzero divisor is known.
CASES = [
    # Assembly task: compare totals and then rates within each difficulty.
    prove("kernel.assembly", "true",
          "(and (< (+ 1 3) (+ 8 0)) (> (/ 1 1) (/ 8 9)) (> (/ 3 9) (/ 0 1)))"),
    # x, y are first- and second-minute durations at rates 5 and 8, zero otherwise.
    refute("math13.samples", "(and (> x 0) (<= x 1) (> y 0) (<= y 1))",
           "(= (+ (* 5 x) (* 8 y)) 13)"),
    prove("math13.bounds", "true",
          "(and (= (+ 2 5 8 11) 26) (= (+ 5 8 11 14) 38) (= (* 12 0.5) 6))"),
    # For n equal strips of the linear function, width=4/n and gap=12*width.
    prove("math13.gap", "(and (> n 0) (= (* n h) 4) (> eps 0) (> (* eps n) 48))",
          "(and (> (* 12 h) 0) (< (* 12 h) eps))"),
    prove("math13.volume", "(not (= h 0))",
          "(= (- (+ (* 2 (+ x h)) (* 1.5 (sq (+ x h)))) (+ (* 2 x) (* 1.5 (sq x)))) "
          "(* h (+ 2 (* 3 x) (* 1.5 h))))"),
    # world_logic: n served, k transferred, no arrivals in the alternative case.
    prove("kernel.balance", "true", "(= (- (+ 12 6) 10) 8)"),
    refute("kernel.served", "(and (>= n 0) (>= k 0) (= (- 12 n k) 8))", "(> n 0)"),
    # x and y are minutes after the change. Both students previously waited five.
    prove("kernel.mean", "(and (= x 1) (= y 7))", "(and (= (/ (+ x y) 2) 4) (= (- y 5) 2))"),
    refute("kernel.everyone", "(and (>= x 0) (>= y 0) (< (+ x y) 10))",
           "(and (< x 5) (< y 5))"),
    prove("kernel.tokens", "true", "(and (= (* 100 1.1 1.1) 121) (= (+ 100 10 10) 120))"),
    # Weeks to days. The study design and the median require the paper.
    prove("practice07.followup", "true", "(< (* 12 7) 254)"),
    prove("math01.remaining", "(= (* x (- (+ 4 2) 1)) 2)", "(= x (/ 2 5))"),
    prove("math02.threshold", "true", """(and (= (+ 1 2 6) (+ 3 3 3))
        (= (count3 1 2 6 4) 1) (= (count3 3 3 3 4) 0)
        (= (count3 1 2 6 2) 1) (= (count3 3 3 3 2) 3))"""),
    prove("math03.first-lead", "true",
          "(and " + " ".join(f"(<= {2 * 2**i} (+ 12 (* 6 {i})))" for i in range(5))
          + " (> 64 (+ 12 (* 6 5))))"),
    prove("math04.halving", "true", """(and (> 96 10) (> (/ 96 2) 10)
          (> (/ 96 4) 10) (> (/ 96 8) 10) (<= (/ 96 16) 10))"""),
    prove("math05.scale", "(= (* 6 x) (* 15 9))", "(= x 22.5)"),
    refute("math06.right-angle", "(= x 14)", "(= (sq x) (+ (sq 5) (sq 12)))"),
    prove("math07.chord", "(and (>= x 0) (= (+ (sq x) (sq 3)) (sq 5)))", "(= (* 2 x) 8)"),
    # Identical front dimensions with different depths.
    refute("math08.front-identifies-depth", "(and (= x 4) (= y 3) (= t 4) (= h 3) (= n 2) (= k 5))",
           "(=> (and (= x t) (= y h)) (= n k))"),
    prove("math09.modus-ponens", "(and (=> p q) p)", "q"),
    refute("math09.deny-antecedent", "(and (=> p q) (not p))", "(not q)"),
    refute("math09.affirm-consequent", "(and (=> p q) q)", "p"),
    refute("math09.sample", "(and p q r)", "(and p q r s)"),
    prove("math09.exhaust", "(and p q r s)", "(not (or (not p) (not q) (not r) (not s)))"),
    prove("math09.counterexample", "(= n 40)",
          "(and (> 41 1) (= (+ (* n n) n 41) (* 41 41)) (= (* 41 41) 1681))"),
    # Necessary lower bound only. No claim about Goldbach for n >= 4.
    prove("math09.lower-bound", "(and (>= n 2) (>= k 2))", "(> (+ n k) 2)"),
    prove("math10.optimum", "(and (>= n 1) (<= n 4))",
          "(and (<= (* n (- 10 n)) 24) (= (* 4 (- 10 4)) 24))"),
    prove("math11.boxes", "(>= (* 6 n) 20)", "(and (>= n 4) (>= (* 6 4) 20))"),
    prove("math12.quotient", "(and (distinct h 0) (= (* h x) (- (sq (+ t h)) (sq t))))",
          "(= x (+ (* 2 t) h))"),
    # For every eps>0, take delta=eps. Both signs of h are included.
    prove("math12.limit", """(and (> eps 0) (> (err h) 0) (< (err h) eps)
          (= (* h x) (- (sq (+ t h)) (sq t))))""", "(< (err (- x (* 2 t))) eps)"),
    refute("math12.zero-cannot-determine-slope",
           "(and (= h 0) (= (* h x) (- (sq (+ t h)) (sq t))))", "(= x (* 2 t))"),
    prove("math12.free-fall", "(and (distinct h 0) (= (* h x) (* (/ y 2) (- (sq (+ t h)) (sq t)))))",
          "(= x (+ (* y t) (* (/ y 2) h)))"),
    prove("math12.tank", "(= t 6)",
          "(and (= (* 2 t) 12) (= (- (+ 5 (sq (+ t 1))) (+ 5 (sq t))) 13))"),
    # Editorial transfer case only. V(t)=7+3t+2t² at t=2, delta=eps/2.
    prove("review12.derivative", """(and (> eps 0) (> (err h) 0) (< (err h) (/ eps 2))
          (= (* h x) (- (vol (+ 2 h)) (vol 2))))""",
          "(and (= x (+ 11 (* 2 h))) (< (err (- x 11)) eps))"),
    prove("review12.interval", "true", "(= (- (vol 3) (vol 2)) 13)"),
    prove("math13.direction", "(and (= x (* 3 4)) (= y (* (- 2) 3)))",
          "(and (= (+ x y) 6) (= (+ (err x) (err y)) 18))"),
    prove("math14.capacity", "true", "(= (cap (cap (cap (cap (cap 2))))) 30)"),
    # M1 closed parts only. The host still evaluates explanations.
    prove("M1.Q1", "(and (= x y) (= (+ x y) 1))", "(= x (/ 1 2))"),
    prove("M1.Q2", "true", """(and (= (/ (+ 8 8 8 8) 4) 8) (= (/ (+ 4 6 10 12) 4) 8)
          (= (+ (count3 8 8 8 9) (ite (> 8 9) 1 0)) 0)
          (= (+ (count3 4 6 10 9) (ite (> 12 9) 1 0)) 2))"""),
    prove("M1.Q3", "true",
          "(and " + " ".join(f"(<= {2**i} (+ 3 (* 3 {i})))" for i in range(4))
          + " (> 16 (+ 3 (* 3 4))))"),
    prove("M1.Q4", "(= (* 3 x) (* 2 12))", "(= x 8)"),
    refute("M1.Q5", "(and (= n 3) (= k 5) (= (mod (+ n k) 2) 0))",
           "(and (= (mod n 2) 0) (= (mod k 2) 0))"),
    prove("M1.Q6", "(>= n 0)", "(= (>= (- 24 (* 3 n)) 0) (<= n 8))"),
    prove("M1.Q7", "(= (* x (- 4 2)) (- 13 5))", "(= x 4)"),
    prove("M1.Q8", """(and (= x (* 3 4)) (= y (+ 7 x)) (distinct h 0) (<= (err h) 2)
          (= (* h t) (- (+ 7 (* 3 (+ 2 h))) (+ 7 (* 3 2)))))""",
          "(and (= x 12) (= y 19) (= t 3))"),
    refute("M1.card", "(> (+ 7 7 8 7) (+ 5 6 7 8))",
           "(and (> 7 5) (> 7 6) (> 8 7) (> 7 8))"),
    # k = number passing, n = fixed enrollment
    prove("M1.majority", "(and (>= n 8) (<= n 12) (>= k 0) (<= k n))",
          "(= (> (* 2 k) n) (>= k (ite (< n 10) 5 (ite (< n 12) 6 7))))"),
    # Conditional checks on stated models, not empirical evidence.
    prove("nature01.balance", "(or (= t 10) (= t 20))",
          """(and (= (+ 10 (* t (- 2 1.5))) (ite (= t 10) 15 20))
                  (= (+ 10 (* t (- 2 0.75))) (ite (= t 10) 22.5 35)))"""),
    prove("nature06.speed", "true", "(and (= (/ 2 4) 0.5) (= (/ 1 4) 0.25) (= (/ 1 2) 0.5))"),
    # n repair entries, k readers using an uncounted door.
    refute("philosophy06.empty", "(and (= n 40) (>= k 0))", "(= k 0)"),
    refute("philosophy06.crowded", "(and (= n 40) (>= k 0))", "(>= k 24)"),
    prove("society02.baskets", "true", "(= (/ 100 10) (/ 110 11))"),
    prove("society03.equity", "(and (= x (- 500 400)) (= y (- 450 400)))",
          "(and (> x 0) (= (* 2 (- x y)) x))"),
    # Starting cash x, purchased inventory y, paid t, and remainder owed h.
    prove("society04.split", "(and (<= 0 t x) (< t y) (= h (- y t)))",
          "(and (= y (+ t h)) (= (- (+ (- x t) y) h) x))"),
    # p means all three lines were posted. Even omitting the whole invoice balances.
    refute("society04.balanced-implies-complete",
           "(and (= n (ite p 50 0)) (= k (ite p (+ 20 30) 0)) (= n k))", "p"),
    # Loan converted at carrying value t with no fees or other effects.
    prove("society04.conversion", "(and (= x (+ y h)) (<= 0 t y))",
          "(= x (+ (- y t) (+ h t)))"),
    # Following a seating plan p can reflect either a rule q or trust r.
    refute("life05.compliance-implies-trust", "(and p (= p (or q r)))", "r"),
    # Three four-minute contributions plus two half-minute transitions, ten-minute cap.
    prove("practice04.cuts", "(and (<= 0 x 12) (<= (+ (- (* 3 4) x) (* 2 0.5)) 10))",
          "(and (>= x 3) (= (+ (- (* 3 4) 3) (* 2 0.5)) 10))"),
    prove("society04.repayment", "(and (>= x t) (>= y t) (>= t 0))",
          "(= (- (- x t) (- y t)) (- x y))"),
    # x,y are nonnegative minutes of overrun from setup and presentation.
    refute("life04.speech-overrun", "(and (>= x 0) (>= y 0) (= (+ x y) (- 14 10)))", "(> y 0)"),
    # p: sent, q: playable. Acceptance needs both.
    refute("practice04.sent-is-enough", "p", "(and p q)"),
    prove("practice06.time", "(and (= x (+ 4 5)) (= y 11))",
          "(and (= (+ x y) 20) (= (+ x 2) 11) (= (- y 2) 9))"),
    # Extra editorial countermodels. Free variables in each case are local.
    # Survey: n supporters among the 400 unheard, k total supporters.
    prove("philosophy07.survey-bounds", "(and (<= 0 n 400) (= k (+ 80 n)))", "(<= 80 k 480)"),
    refute("philosophy07.extrapolation", "(and (<= 0 n 400) (= k (+ 80 n)))", "(= k 400)"),
    prove("philosophy07.editions", "(and (or p q) (not p))", "q"),
    # Time to finish cover and copy in parallel, followed by printing.
    refute("philosophy01.serial", "(and (> x 0) (> y 0) (= t (ite (> x y) x y)))", "(= t (+ x y))"),
    # More seats can coincide with more interruptions per hour.
    refute("philosophy02.quiet", "(and (> n k) (> k 0) (>= x 0) (>= y 0))", "(< y x)"),
    # Difference in estimates = baseline difference + common effect per anchor unit.
    refute("philosophy03.anchor", "(and (> x y) (= (- x y) (+ t (* 80 h))))", "(> h 0)"),
    # Correct order of cue and shift does not bound reaction delay by one second.
    refute("philosophy04.shift", "(and (>= x 0) (> y x))", "(<= (- y x) 1)"),
    # A 30 minute budget split across rehearsal and checking notices.
    prove("philosophy05.budget", "(and (>= x 0) (>= y 0) (= (+ x y) 30) (> x 20))", "(< y 10)"),
    # Same drop in treatment and comparison removes a before/after contrast.
    prove("philosophy08.bell", "(and (< y x) (= (- y x) (- h t)))", "(= (- (- y x) (- h t)) 0)"),
    # A line can follow an initial turn with local copying alone.
    refute("nature02.leader", "(and (= q (or p r)) (= s q) r q s)", "p"),
    # Two private votes for A, three follow the public tally despite preferring B.
    refute("nature03.vote", "(and (= n 2) (= k 3) (= (+ n k) 5))", "(= n 5)"),
    # With intact within-class links, p and q are two independent bridge edges.
    prove("nature04.bridges", "(and (not p) q)", "(or p q)"),
    # Same diagram length; route distance x metres and walking rate y metres/minute.
    refute("nature05.walk", "(and (> x 0) (> y 0) (= (* y t) x))", "(<= t 10)"),
    prove("nature07.generations", "(= n 8)", "(and (= (* n 1) 8) (> n 0) (= (* n 0.5) 4))"),
    # Equal service removes the same number at each site; all k arrivals choose shorter A.
    prove("nature08.overshoot", "(and (<= 0 t x) (< x y) (> k (- y x)))", "(> (- (+ x k) t) (- y t))"),
    # Both media accepted today. First acceptance dates can be in either order.
    refute("society01.chronology", "(and (< x t) (< y t) (distinct x y))", "(< x y)"),
    prove("society03.minimum-payment", "(and (<= 0 x 400) (<= (- 400 x) (* 0.8 450)))",
          "(and (>= x 40) (= (- 400 40) (* 0.8 450)))"),
    # n students, k reachable by phone. All others must receive the offline notice.
    prove("society05.reach", "(and (<= 0 k) (< k n) (<= 0 t n) (>= (+ k t) n))", "(>= t (- n k))"),
    # Ten reposts, each with the same single origin. Counting copies multiplies it.
    refute("society06.origins", "(and (= k 1) (= n (* 10 k)))", "(= k n)"),
    # Missing handovers leave the current holder ambiguous even with a known last signature.
    refute("society07.handover", "(and (= n 1) (or (= k n) (= k 2)))", "(= k n)"),
    prove("society08.books", "true", "(= (- (+ x 200) (+ y 200)) (- x y))"),
    # Two shops require common power p and individual availability q,r.
    refute("life01.backup", "(and q r)", "(or (and p q) (and p r))"),
    # Event ends x, deadline y, upload duration t. Slack before the event is irrelevant here.
    prove("life02.deadline", "(and (< x y) (> t (- y x)))", "(> (+ x t) y)"),
    # Withdrawal p if signature concern q or size mismatch r.
    refute("life03.withdrawal", "(and p (= p (or q r)))", "q"),
    # x spend, y old cap, t reduced cap.
    refute("life05.delegation", "(and (<= 0 t y) (<= 0 x y))", "(<= x t)"),
    # A ten-minute deadline alone need not preserve two minutes for the sign.
    refute("life06.reserve", "(<= 0 x 10)", "(>= (- 10 x) 2)"),
    prove("life06.cutoff", "(<= 0 x 8)", "(>= (- 10 x) 2)"),
    prove("math13.start", "(and (= x 32) (= y (+ 5 x)))", "(and (= y 37) (= (- y 5) x))"),
    refute("math13.equal-finals", "(and (= x (+ 0 t)) (= y (+ 5 t)))", "(= x y)"),
    prove("society03.overdue", "(and (= x 10) (= y 6))", "(= (- x y) 4)"),
    # Weekly mean improvement need not imply improvement on day seven.
    refute("life07.mood", "(and (> (+ (* 6 x) y) 0) (> x 0))", "(> y 0)"),
    prove("life08.schedule", "(and (> t 0) (<= t x) (< x (* 2 t)) (>= n 0) (<= (* n t) x))", "(<= n 1)"),
    # Missed errors 1 and 6, unknown numbers of errors in each manuscript.
    refute("practice01.rates", "(and (>= n 1) (>= k 6))", "(< (* 1 k) (* 6 n))"),
    # n accessible links among ten, k supporting the specific explanation.
    refute("practice02.links", "(and (= n 10) (<= 0 k n))", "(> k 0)"),
    # Distinct delivery times can both satisfy a vague 'soon' rule yet straddle noon.
    refute("practice03.deadline", "(and (< 10 x 14) (< 10 y 14) (< x y))", "(= (< x 12) (< y 12))"),
    # Agreed audience of one vs a group of n, with overlap t.
    prove("practice05.scope", "(and (= k 1) (> n 1) (<= 0 t k))", "(>= (- n t) 1)"),
    # A reminder at x can precede access to materials at y.
    refute("practice07.reminder", "(and (<= 0 x 24) (<= 0 y 24))", "(>= x y)"),
    # Retrieval and writing take x,y minutes. A faster search alone need not meet deadline t.
    refute("practice08.retrieval", "(and (< 0 x h) (> y 0) (> t h))", "(<= (+ x y) t)"),
    # Independent calculus forms X and Y; h is a signed step, eps a speed tolerance.
    prove("T313.X1", """(and (> eps 0) (> (err h) 0) (< (* 2 (err h)) eps)
           (= (* x h) (- (+ 5 (* 2 (sq (+ 3 h)))) 23)))""", "(< (err (- x 12)) eps)"),
    prove("T313.Y1", """(and (> eps 0) (> (err h) 0) (< (err h) eps)
           (= (* x h) (- (+ 8 (sq (+ 4 h))) 24)))""", "(< (err (- x 8)) eps)"),
    # t is duration of the linear ramp; direction of change fixes the plateau side.
    prove("T313.X2", "(and (or (= t 4) (= t 2)) (= x (+ 9 (* 2 4) (* 3 t))))",
          "(= x (ite (= t 4) 29 23))"),
    prove("T313.Y2", "(and (or (= t 3) (= t 1)) (= x (- 70 (* 2 3) (* 4 t))))",
          "(= x (ite (= t 3) 52 60))"),
]


def check(case):
    label, premises, conclusion, expected = case
    smt = f"""{DECLARATIONS}
(assert {premises})
(check-sat)
(assert (not {conclusion}))
(check-sat)
"""
    result = subprocess.run(["z3", "-in", "-smt2"], input=smt, text=True,
                            capture_output=True, timeout=10)
    if result.returncode or result.stdout.split() != ["sat", expected]:
        raise ValueError(f"{label}: expected sat then {expected}, got {result.stdout} {result.stderr}")


def verify_sources():
    book = json.loads((DOCS / "baseline-inventory.json").read_text())
    # Only use with the registered edition. audit_baseline.py checks the full graph inventory.
    prefixes = {label.split(".")[0] for label, *_ in CASES}
    for key in book["chapters"]:
        domain, filename = key.split("/")
        prefix = ("practice" if domain == "common-sense" else domain) + filename[:2]
        if prefix not in prefixes:
            raise ValueError(f"Missing chapter model for {key}")
    for form, digest in {
        "X.md": "214c38fe2c2b2023f0b17e54002270b88309224e78078bfe78957f4fdffdd01c",
        "Y.md": "fbce5e8bf5dbaa0c558b648ca9c98bf6a946a0070085a072c498d6c8388e5940",
    }.items():
        if hashlib.sha256((DOCS / "pilot/reconstruction" / form).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Recheck T313 translations after edits to {form}")
    hashes = book["files"]
    if (book["revision"] != EDITION or
            hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest() != EDITION):
        raise ValueError("Recheck the translations before changing editions")
    for name, digest in hashes.items():
        if hashlib.sha256((ROOT / "old/m1" / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Source drift in {name}")
    text = (DOCS / "quickstart.md").read_text()
    key = text[text.index("### M1 ·"):text.index("#### 匿名汇总表")]
    expected = re.search(r"SHA-256 of the UTF-8 text .*?is `([a-f0-9]{64})`", (DOCS / "spec.md").read_text())
    if not expected or hashlib.sha256(key.encode()).hexdigest() != expected[1]:
        raise ValueError("M1 scoring text changed")
    for lang in ("zh", "en"):
        root = ROOT / "old/m1/src" / lang
        page = (root / "world_logic.md").read_text()
        habit = (root / "common-sense/07-life-systems.md").read_text()
        for token in ("12 + 6 − 10 = 8", "121", "120", "1 分钟和 7 分钟" if lang == "zh" else "1 and 7 minutes"):
            if token not in page:
                raise ValueError(f"{lang}: review the queue and token cases ({token})")
        for token in ("10.1002/ejsp.674", "39", "95%", "84", "254",
                      "中位数是 66 天" if lang == "zh" else "median was 66 days"):
            if token not in habit:
                raise ValueError(f"{lang}: recheck Lally et al. ({token})")
        integral, = (root / "math").glob("13-*.md")
        for token in ("6.5", "48/n", "14 − 2", "0.5", "1.2"):
            if token not in integral.read_text():
                raise ValueError(f"{lang}: recheck integral example ({token})")
        for token in ("8/9", "1/1", "0/1", "3/9"):
            if token not in page:
                raise ValueError(f"{lang}: recheck assembly example ({token})")
        chapter, = (ROOT / "old/m1/src" / lang / "math").glob("09-*.md")
        if r"$$P \to Q,\ \neg P\ \nvdash\ \neg Q$$" not in chapter.read_text():
            raise ValueError(f"{chapter}: review the denial of the antecedent")


if __name__ == "__main__":
    if not shutil.which("z3"):
        raise SystemExit("Missing z3 executable (editorial checks only)")
    verify_sources()
    if len({c[0] for c in CASES}) != len(CASES):
        raise ValueError("Duplicate case label")
    for case in CASES:
        check(case)
    print(EDITION[:12], dict(Counter(c[-1] for c in CASES)), "checks passed")
