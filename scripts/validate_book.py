#!/usr/bin/env python3
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
import math
import re
import sys
import traceback
from datetime import date, datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
    from jsonschema import Draft202012Validator
except ImportError as exc:
    print(
        "ERROR: missing validation dependency: "
        f"{exc}. Install with: python3 -m pip install pyyaml jsonschema",
        file=sys.stderr,
    )
    sys.exit(2)

LANGS = ("zh", "en")
PATHS = ("math", "philosophy", "nature", "society", "life", "craft")

MATH_CHAPTERS = (
    "01-probability-intuition.md",
    "02-statistics-judgment.md",
    "03-exponential-growth.md",
    "04-logarithms.md",
    "05-similar-triangles.md",
    "06-pythagorean-theorem.md",
    "07-circles.md",
    "08-rotation-projection.md",
    "09-logic-argumentation.md",
    "10-quadratic-families.md",
    "11-functions-modeling.md",
    "12-calculus-rates.md",
    "13-calculus-accumulation.md",
    "14-comprehensive-self-check.md",
)

NON_MATH_CHAPTERS = {'philosophy': ('01-problem-framing.md', '02-arguments-and-reasoning.md', '03-evidence-and-science.md', '04-cognitive-biases.md', '05-knowledge-and-expertise.md', '06-ethics-and-values.md', '07-decisions-under-uncertainty.md', '08-stoicism-and-practical-wisdom.md', '09-comprehensive-review.md'), 'society': ('01-scarcity-and-choice.md', '02-markets-and-prices.md', '03-market-failures.md', '04-trade-and-growth.md', '05-institutions-and-cooperation.md', '06-money-credit-and-debt.md', '07-information-media-and-networks.md', '08-financial-cycles.md', '09-comprehensive-review.md'), 'life': ('01-self-knowledge-and-calibration.md', '02-motivation-goals-and-habits.md', '03-emotions-stress-and-resilience.md', '04-learning-from-experience.md', '05-relationships-and-communication.md', '06-meaning-values-and-wellbeing.md', '07-life-strategy-under-uncertainty.md', '08-choices-and-responsibility.md', '09-comprehensive-review.md'), 'craft': ('01-choosing-problems.md', '02-design-and-abstraction.md', '03-learning-and-mastery.md', '04-writing-and-communication.md', '05-making-and-engineering.md', '06-quality-and-taste.md', '07-collaboration-and-coordination.md', '08-tools-and-ai.md', '09-deliver-and-review.md'), 'nature': ('01-systems-and-feedback.md', '02-complexity-and-emergence.md', '03-energy-matter-and-transformation.md', '04-evolution-and-genetics.md', '05-ecology-and-earth-systems.md', '06-networks-and-contagion.md', '07-models-and-uncertainty.md', '08-tipping-points-and-stability.md', '09-comprehensive-review.md')}

ALL_CHAPTERS = {"math": MATH_CHAPTERS, **NON_MATH_CHAPTERS}

SUPPORT_PAGES = (
    "introduction.md",
    "learning_path.md",
    "world_logic.md",
    "independent_capability.md",
    "mental_models.md",
    "values.md",
    "about-hello.md",
    "faq.md",
    "glossary.md",
)

# Phase 25 (T247; FR-032/FR-033/FR-034/FR-035/SC-027): kernel-layer support pages.
WORLD_LOGIC_H2 = {
    "zh": (
        "如何使用这张地图",
        "世界的五个层次",
        "跨层机制",
        "六条路径作为镜片",
        "思想史脉络",
        "阅读路径与延伸阅读",
        "局限、争论与你的位置",
    ),
    "en": (
        "How to Use This Map",
        "Five Layers of the World",
        "Cross-Layer Mechanisms",
        "Six Paths as Lenses",
        "History-of-Ideas Thread",
        "Reading Pathways and Further Reading",
        "Limits, Disagreements, and Your Position",
    ),
}
WORLD_LOGIC_H3 = {
    "zh": (
        "最小内核：五个不变量与一个成长循环",
        "一页纸内核检查表",
        "从内核重新发明细节",
    ),
    "en": (
        "The Minimal Kernel: Five Invariants and One Growth Loop",
        "One-Page Kernel Checklist",
        "Rediscovering Details from the Kernel",
    ),
}
KERNEL_CHECKLIST_GROUPS = {
    "zh": {
        "invariants": (
            "约束与流动",
            "因果与反馈",
            "变异与选择",
            "能动与策略互动",
            "信息、模型与意义",
        ),
        "loop": "求证循环七步",
        "misjudgments": "常见误判与校验",
    },
    "en": {
        "invariants": (
            "Constraints and flows",
            "Causality and feedback",
            "Variation and selection",
            "Agency and strategic interaction",
            "Information, models, and meaning",
        ),
        "loop": "The verification loop in seven steps",
        "misjudgments": "Common misjudgments and checks",
    },
}
KERNEL_CHECKLIST_INVARIANT_PROMPTS_PER_GROUP = 4
KERNEL_CHECKLIST_LOOP_ITEMS = 7
KERNEL_CHECKLIST_MIN_MISJUDGMENTS = 4
KERNEL_CHECKLIST_MAX_MISJUDGMENTS = 8
KERNEL_CHECKLIST_MIN_ITEMS = 27
KERNEL_CHECKLIST_MAX_ITEMS = 35
INDEPENDENT_CAPABILITY_H2 = {
    "zh": (
        "独立能力地图",
        "实践与反馈循环",
        "验证 AI 输出",
        "分领域验证卡",
        "品味与判断",
        "可打印清单与模板",
        "边界与安全",
    ),
    "en": (
        "Independent Capability Map",
        "Practice and Feedback Loop",
        "Verifying AI Outputs",
        "Domain Verification Cards",
        "Taste and Judgment",
        "Printable Checklists and Templates",
        "Limits and Safety",
    ),
}
# D3 (FR-035 / Decision 25) budgets, measured with measured_reading_units():
# zh = Chinese characters, en = words. Independent of the SC-008 tier ceilings.
SUPPORT_PAGE_BUDGETS = {
    "world_logic.md": {"zh": 4500, "en": 3000},
    "independent_capability.md": {"zh": 7000, "en": 4500},
}
PATH_BRIEF_HEADING = {
    "zh": ("路径实践项目简报", ("数学", "思想", "自然", "社会", "人生", "创造")),
    "en": ("Path Practice Project Brief", ("Math", "Philosophy", "Nature", "Society", "Life", "Craft")),
}
PATH_BRIEF_MAX_EN_WORDS = 300
# T267 (FR-033/SC-027; contract §2.11 L159): path-end project block presence.
# Non-math is gated to the Decision 22 target final order 9 — never the shipped
# 8-chapter baseline; math keeps its existing order-14 final review.
PATH_PROJECT_HEADING = {"zh": "路径实践项目", "en": "Path Practice Project"}
PATH_PROJECT_FINAL_ORDER = {"math": 14, "non-math": 9}
SIX_PATH_DISPLAY_NAMES = {
    "zh": ("数学", "思想", "自然", "社会", "人生", "创造"),
    "en": ("Math", "Philosophy", "Nature", "Society", "Life", "Craft"),
}
FOUR_LEVEL_PROGRESSION = {
    "zh": ("了解世界", "认知世界", "理解世界", "独立判断与行动"),
    "en": (
        "Know the world",
        "Make sense of the world",
        "Understand the world",
        "Independent judgment and action",
    ),
}
WORLD_LOGIC_CHAPTER_LINK_RE = re.compile(
    r"\]\((?:math|philosophy|society|life|craft|nature)/\d{2}-[^)]*\)"
)

PART_LABELS = {
    "zh": {
        "start": "中文 · 开始阅读",
        "math": "中文 · 数学路径",
        "philosophy": "中文 · 思想路径",
        "nature": "中文 · 自然路径",
        "society": "中文 · 社会路径",
        "life": "中文 · 人生路径",
        "craft": "中文 · 创造路径",
    },
    "en": {
        "start": "English · Start Reading",
        "math": "English · Math Path",
        "philosophy": "English · Philosophy Path",
        "nature": "English · Nature Path",
        "society": "English · Society Path",
        "life": "English · Life Path",
        "craft": "English · Craft Path",
    },
}

CANONICAL_VALUES = (
    "rationality",
    "integrity",
    "curiosity",
    "empathy",
    "critical-thinking",
    "long-termism",
    "prudence",
)

CANONICAL_MODELS = (
    "probabilistic-thinking",
    "compounding",
    "scale-thinking",
    "first-principles",
    "inversion",
    "map-is-not-territory",
    "marginal-thinking",
)

# Per-language prose estimates are synchronized by sync_reading_times.py.
READING_SPEED = {"zh": 350, "en": 200}  # provisional [estimated: 成人默读常规值]
# T264 (2026-12-26) one-time SC-008 re-baseline: layered ceilings derived from the
# measured 2026-12-26 baseline (all 108 chapters over the retired 5.0-minute
# ceiling). Thresholds are frozen after this recorded re-baseline (Session
# 2026-12-26; data-model.md ReadingTimeConstants).
READING_TIME_CEILINGS_MIN = {"math": 20.0, "non-math": 12.0}

# T227: ID→zh-name map source; ID-only fallback when missing/unparseable.
ZH_MODEL_NAME_RE = re.compile(r"(?m)^###\s+`([a-z0-9-]+)`\s*([^\s`|]+)")

# T228: data-model.md §5 rule 30 freshness stamp format (L333–344).
STAMP_RE = re.compile(r"synced-to-spec:\s*(\d{4}-\d{2}-\d{2})")
SPEC_UPDATED_RE = re.compile(r"(?m)^\*\*Updated\*\*:\s*(\d{4}-\d{2}-\d{2})")
FRESHNESS_CARRIERS = (
    "AGENTS.md",
    "docs/specs/001-general-knowledge/contracts/authoring-contract.md",
    "docs/specs/001-general-knowledge/quickstart.md",
    "docs/specs/001-general-knowledge/tasks.md",
    "docs/style-guide.md",
)

# T226 (pyramid advisory subset, FR-021(d)) heuristics — advisory only.
ZH_APEX_PROMISE_RE = re.compile(r"(读完你能|你将能够|重新推导出|找出|画|试着|试做|记录|数一数|比较|检验|检查|写|设计|选出|指出|追踪|核对|查查|算一算|算进|记下|列出|给自己|追到|回查|复查|估计|判断|查过|区分|解释|查哪些|照着做)")
EN_APEX_PROMISE_RE = re.compile(r"(you will be able to|re-derive|\b(?:watch|sketch|count|try|identify|ask|test|rule out|design|check|trace|record|write|invent|compare|choose|defend|predict|circle|track|draw|swap|work out|decide|agree|plan|make a prediction|give two|list|find|allocate|calculate|match)\b)", re.IGNORECASE)
ZH_TOPIC_MARKERS_RE = re.compile(
    r"(如何|为什么|什么|怎样|怎么|哪|吗|呢|能|会|是|有|要|可|用|做|想|看|算|推|证|变|出|来|去|给|把|让|知|懂|明|白)"
)
EN_TOPIC_MARKERS_RE = re.compile(
    r"\b(is|are|was|were|be|been|am|can|could|how|why|what|when|where|which|who|do|does|did|"
    r"make|makes|made|derive|re-derive|you|your|we|us|that|this|it|belong|belongs|belonged|"
    r"matter|matters|mattered|work|works|worked|fail|fails|failed|become|becomes|became|"
    r"turn|turns|turned|give|gives|gave|help|helps|helped|let|lets|grow|grows|grew|"
    r"add|adds|added|beat|beats|change|changes|changed|use|uses|used|rule|rules|ruled|"
    r"hide|hides|hid|hidden|show|shows|showed|mean|means|meant)\b",
    re.IGNORECASE,
)
ZH_SUSPICIOUS_OPENER_RE = re.compile(r"^(然而|首先|接下来|不过)")
EN_SUSPICIOUS_OPENER_RE = re.compile(r"^(However|First|Next|Then)\b")

# T262 (zero-skip advisory subset, FR-016) heuristics — advisory only. Scope:
# math chapters only (src/{zh,en}/math/[0-9][0-9]-*.md; frontier.md/graph.json are
# never chapter bodies). A display formula counts as "calculus notation" only when
# it matches one of these conservative patterns:
#   - LaTeX \lim, \sum, \int and the unicode ∑ / ∫ forms (limits, sums, integrals);
#   - derivative notation: \frac{d...}{...} (covers \frac{d}{dx}, \frac{df}{dx},
#     \frac{dy}{dx}, \frac{\Delta y}{\Delta x}), prime notation f'(x)/s'(t), and the
#     literal d/dx form. A bare \frac{1}{2} or an average-rate-of-change quotient
#     \frac{f(x+h)-f(x)}{h} deliberately does NOT match (no derivative operator).
ZERO_SKIP_DISPLAY_NOTATION_RE = re.compile(
    r"(\\lim|\\sum|\\int|[∑∫]"
    r"|\\frac\s*\{d"
    r"|[A-Za-z]'\s*\("
    r"|(?<![A-Za-z])d\s*/\s*d[a-zA-Z])"
)
# Numeric tokens: integers and decimals; optional thousands separators (1,000).
ZERO_SKIP_NUMBER_RE = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
# Digit-bearing arithmetic: a number directly followed by an operator and another
# number, e.g. 9.61-9, 24+8, 1000×1.1, 0.61/0.1, 2^10, ≈/= chained conversions.
ZERO_SKIP_ARITH_OP_RE = re.compile(r"\d(?:\.\d+)?\s*(?:[+\-*/^×÷]|≈|=|≤|≥)\s*\d")
# Decade-step tolerance: consecutive sequence elements must sit roughly one order
# of magnitude apart (|log10 ratio| in [0.8, 1.25] ≈ 6.3×–17.8×) and the whole
# sequence must move in ONE direction (convergence sequences shrink, growth
# sequences grow — no zigzag chains like 3 → 32 → 3 from incidental values).
# This catches 0.1/0.01/0.001 convergence sequences and 10/100/1000 growth steps
# while rejecting near-equal values such as 6.1/6.01/6.001.
ZERO_SKIP_DECADE_LO, ZERO_SKIP_DECADE_HI = 0.8, 1.25
# A 10× sequence is 3+ elements; elements may be separated by a few intervening
# tokens (table cells between columns), but never too far apart in the text.
ZERO_SKIP_SEQ_MAX_GAP = 8
# Derivation-verb lists (conservative). zh uses substring matching (推导/求导/
# 积分/极限 also appear inside compounds like 定积分/取极限); en uses word-boundary
# matching so "derivative"/"integral" nouns do NOT trigger the verb requirement.
ZERO_SKIP_ZH_DERIVATION_RE = re.compile(r"(推导|求导|积分|极限)")
ZERO_SKIP_EN_DERIVATION_RE = re.compile(
    r"\b(?:derive|derives|derived|deriving|differentiate|differentiates|"
    r"differentiated|differentiating|integrate|integrates|integrated|"
    r"integrating|limit|limits)\b",
    re.IGNORECASE,
)

EVIDENCE_ZH_RE = re.compile(r"(已确立的事实|科学理论|假说|被证伪的伪科学)")
EVIDENCE_EN_RE = re.compile(
    r"(established fact|scientific theory|hypothesis|debunked pseudoscience)",
    re.IGNORECASE,
)
CITATION_HINT_RE = re.compile(
    r"(来源|参考|\b(?:References?|Sources?)\b|《[^》]+》|\b(?:1[0-9]|20)\d{2}\b)", re.IGNORECASE
)
CURRICULUM_REFERENCE_RE = re.compile(
    r"(课标|教材对照|课程对照|人教版|北师大版|苏科版|苏教版|沪教版|中考|初三|考纲)"
)
DISPLAY_FORMULA_RE = re.compile(r"\$\$")
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]*`")

VISIBLE_FRONTMATTER_RE = re.compile(
    r"<hr>\s*<(?:p|h2)\b[^>]*>\s*(?:<a\b[^>]*>)?\s*"
    r"(?:title|path|kind|as_of|lang|order|difficulty|prerequisites|"
    r"estimated_read_minutes|concepts|assessment_points|models|values|"
    r"self_check|misconceptions|sources|historical)\s*:",
    re.IGNORECASE,
)
VISIBLE_YAML_FIELD_RES = (
    re.compile(r"<p>\s*title\s*:", re.IGNORECASE),
    re.compile(r"<p>\s*path\s*:\s*(?:math|philosophy|society|life|craft|nature)\b", re.IGNORECASE),
    re.compile(r"<p>\s*kind\s*:\s*frontier\b", re.IGNORECASE),
    re.compile(r"<p>\s*as_of\s*:", re.IGNORECASE),
)
READER_THEME_LINK_RE = re.compile(r"reader-theme[^\"']*\.css", re.IGNORECASE)
PAGE_TOC_SCRIPT_RE = re.compile(r"pagetoc[^\"']*\.js", re.IGNORECASE)
PAGE_TOC_STYLE_RE = re.compile(r"pagetoc[^\"']*\.css", re.IGNORECASE)
LANGUAGE_NAV_CORE_RE = re.compile(r"language-nav-core[^\"']*\.js", re.IGNORECASE)
LANGUAGE_NAV_SCRIPT_RE = re.compile(r"lang-switch[^\"']*\.js", re.IGNORECASE)
LANGUAGE_NAV_STYLE_RE = re.compile(r"lang-switch[^\"']*\.css", re.IGNORECASE)


def format_schema_path(error):
    if not error.absolute_path:
        return "$"
    parts = ["$"]
    for part in error.absolute_path:
        if isinstance(part, int):
            parts.append(f"[{part}]")
        else:
            parts.append(f".{part}")
    return "".join(parts)


def normalize_meta(meta):
    if isinstance(meta, dict):
        return {
            key: value.isoformat() if isinstance(value, (date, datetime)) else value
            for key, value in meta.items()
        }
    return meta


def first_line_containing(text, pattern, default=1):
    match = re.search(pattern, text)
    if not match:
        return default
    return text.count("\n", 0, match.start()) + 1


def frontmatter_key_line(path, key):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return 1
    for index, line in enumerate(match.group(1).splitlines(), start=2):
        if re.match(rf"{re.escape(key)}\s*:", line):
            return index
    return 1


def body_start_line(path):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return 1
    return text[:match.end()].count("\n") + 1


def json_value_line(text, key, value, default=1):
    pattern = rf'"{re.escape(key)}"\s*:\s*"{re.escape(str(value))}"'
    return first_line_containing(text, pattern, default)


def json_edge_line(text, source, target, default=1):
    source_re = rf'"source"\s*:\s*"{re.escape(str(source))}"'
    target_re = rf'"target"\s*:\s*"{re.escape(str(target))}"'
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if re.search(source_re, line):
            for offset in range(index, min(index + 5, len(lines))):
                if re.search(target_re, lines[offset]):
                    return index + 1
    return default


def frontmatter_parts(text):
    """Return the raw YAML and body. Only a fence on its own line closes the YAML."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("expected a leading YAML block delimited by --- lines")
    # Preserve surrounding whitespace so joining with the two fences is lossless.
    close = text.rindex("---", 3, match.end())
    return text[3:close], text[close+3:]


def parse_frontmatter(path, errors):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        errors.append(
            f"{path}:1: missing YAML frontmatter "
            "→ fix: start the file with a '---' … '---' frontmatter block"
        )
        return None, text
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        line = mark.line + 2 if mark else 1
        errors.append(
            f"{path}:{line}: invalid YAML frontmatter: {getattr(exc, 'problem', str(exc))} "
            "→ fix: repair the YAML syntax at this line"
        )
        return None, text
    if not isinstance(meta, dict):
        errors.append(f"{path}: YAML frontmatter must be a mapping")
        return None, text
    return normalize_meta(meta), text[match.end():]


def validate_schema(instance, schema, path, errors):
    validator = Draft202012Validator(schema)
    for error in sorted(validator.iter_errors(instance), key=lambda item: list(item.path)):
        errors.append(
            f"{path}: schema violation at {format_schema_path(error)}: {error.message}"
        )


def strip_code(text):
    text = FENCE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def extract_prose_sentences(body):
    text = FENCE_RE.sub("", body)
    text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.DOTALL)
    text = re.sub(r"(?<!\\)\$[^$\n]+\$", "", text)
    sentences = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("<") or stripped.startswith("|"):
            continue
        stripped = re.sub(r"^[-*>]\s*", "", stripped)
        stripped = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", stripped)
        stripped = re.sub(r"\*\*([^*]+)\*\*", r"\1", stripped)
        stripped = INLINE_CODE_RE.sub("", stripped)
        for item in re.split(r"[。！？!?；;]", stripped):
            item = item.strip()
            if item:
                sentences.append(item)
    return sentences


def extract_english_sentences(body):
    text = FENCE_RE.sub("", body)
    text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.DOTALL)
    text = re.sub(r"(?<!\\)\$[^$\n]+\$", "", text)
    sentences = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("<") or stripped.startswith("|"):
            continue
        stripped = re.sub(r"^[-*>]\s*", "", stripped)
        stripped = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", stripped)
        stripped = re.sub(r"\*\*([^*]+)\*\*", r"\1", stripped)
        stripped = INLINE_CODE_RE.sub("", stripped)
        for item in re.split(r"(?<=[.!?])\s+", stripped):
            item = item.strip()
            if item:
                sentences.append(item)
    return sentences


def count_syllables(word):
    word = re.sub(r"[^a-zA-Z]", "", word).lower()
    if not word:
        return 0
    vowels = "aeiouy"
    count = 0
    prev_vowel = False
    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_vowel:
            count += 1
        prev_vowel = is_vowel
    if word.endswith("e") and count > 1:
        count -= 1
    return max(1, count)


def flesch_kincaid_grade(body):
    sentences = extract_english_sentences(body)
    if not sentences:
        return 0.0, 0, 0, 0
    words = []
    for sentence in sentences:
        words.extend(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", sentence))
    if not words:
        return 0.0, len(sentences), 0, 0
    syllables = sum(count_syllables(word) for word in words)
    grade = 0.39 * (len(words) / len(sentences)) + 11.8 * (syllables / len(words)) - 15.59
    return grade, len(sentences), len(words), syllables


def check_formula_delimiters(body, path, errors):
    text = strip_code(body)
    if "\\(" in text or "\\[" in text:
        errors.append(f"{path}: use $...$ / $$...$$ delimiters, not \\(...\\) or \\[...\\]")
        return
    if text.count("$$") % 2 != 0:
        errors.append(f"{path}: unbalanced display math $$ delimiter")
    remainder = text.replace("$$", "")
    if len(re.findall(r"(?<!\\)\$", remainder)) % 2 != 0:
        errors.append(f"{path}: unbalanced inline math $ delimiter")


def check_links_and_images(path, body, errors):
    for match in IMAGE_RE.finditer(body):
        target = match.group(1)
        if target.startswith(("http://", "https://", "data:", "#")):
            continue
        resolved = (path.parent / target.split("#", 1)[0]).resolve()
        if not resolved.exists():
            errors.append(f"{path}: missing image target {target}")
    for match in LINK_RE.finditer(body):
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        resolved = (path.parent / clean).resolve()
        if not resolved.exists():
            errors.append(f"{path}: broken link target {target}")


def collect_image_targets(path, body):
    targets = []
    for match in IMAGE_RE.finditer(body):
        target = match.group(1)
        if target.startswith(("http://", "https://", "data:", "#")):
            continue
        targets.append(target.split("#", 1)[0])
    return targets


def cited_prose(body, sources):
    """Keep a marker only where an inline link is in this chapter's bibliography."""
    def mark(match):
        label, url = match[0][1:].split("](", 1)[0], match[1]
        if url.startswith("https://") and any(url in str(source).split() for source in sources):
            return label + " (Source)"
        return label
    return LINK_RE.sub(mark, strip_code(body))


def evidence_label_near_source(body, lang, sources=()):
    sentences = extract_prose_sentences(cited_prose(body, sources))
    # A surname, publication or organisation also present in a reference can be a
    # cue. Capitalising an arbitrary English sentence must not manufacture one.
    names = {t for s in sources for t in re.findall(r"\b[A-Z][A-Za-zÀ-ž]{3,}\b", str(s))
             if t not in {"From", "With", "Where", "What", "When", "Which", "That", "This", "Book", "Chapter", "Volume"}}
    pattern = EVIDENCE_ZH_RE if lang == "zh" else EVIDENCE_EN_RE
    for index, sentence in enumerate(sentences):
        if pattern.search(sentence):
            window = " ".join(sentences[max(0, index - 2):index + 3])
            if CITATION_HINT_RE.search(window) or names.intersection(re.findall(r"\b\w+\b", window)):
                return True
    return False


def required_heading_keywords(meta):
    lang = meta.get("lang")
    is_math = meta.get("path") == "math"
    if lang == "zh":
        if is_math:
            return (
                "本章适合谁",
                "你会学到什么",
                "前置要求",
                "开篇",
                "历史脉络",
                "核心概念",
                "常见误区",
                "实例",
                "仁言曰",
                "实践应用",
                "小结与下一步",
                "自己重新发明",
            )
        return (
            "本章适合谁",
            "你会学到什么",
            "前置要求",
            "开篇",
            "历史脉络",
            "核心概念",
            "常见误区",
            "实例",
            "仁言曰",
            "实践应用",
            "小结与下一步",
            "知识检查",
        )
    if is_math:
        return (
            "Who This Is For",
            "What You Will Learn",
            "Prerequisite",
            "Opening",
            "Historical Context",
            "Core Concept",
            "Common Misconception",
            "Example",
            "Author",
            "Practical",
            "Summary",
            "Reinvent It Yourself",
        )
    return (
        "Who This Is For",
        "What You Will Learn",
        "Prerequisite",
        "Opening",
        "Historical Context",
        "Core Concept",
        "Common Misconception",
        "Example",
        "Author",
        "Practical",
        "Summary",
        "Knowledge check",
    )


def collect_cross_path_links(root, path, body, errors):
    lang = path.parts[-3]
    current_path = path.parts[-2]
    found = set()
    for match in LINK_RE.finditer(body):
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        resolved = (path.parent / clean).resolve()
        try:
            rel = resolved.relative_to((root / "src" / lang).resolve())
        except ValueError:
            continue
        if not rel.parts:
            continue
        target_path = rel.parts[0]
        if target_path in PATHS and target_path != current_path:
            if resolved.exists():
                found.add(target_path)
            else:
                errors.append(f"{path}: cross-path link target does not exist: {target}")
    return found


def check_chapter_body(path, meta, body, errors, warnings):
    lang = meta.get("lang")
    is_math = meta.get("path") == "math"
    start_line = body_start_line(path)
    lines = body.splitlines()
    first_index = next((index for index, line in enumerate(lines) if line.strip()), 0)
    first_nonempty = lines[first_index].strip() if lines else ""
    h1_line = start_line + first_index
    h1_match = re.match(r"#\s+(.*)$", first_nonempty)
    title = meta.get("title")
    if (
        not h1_match
        or not isinstance(title, str)
        or h1_match.group(1).strip() != title.strip()
    ):
        errors.append(
            f"{path}:{h1_line}: missing chapter H1 matching frontmatter title "
            "→ fix: make the first body line '# <frontmatter title>'"
        )
    h2_headings = [line.strip()[3:].strip() for line in lines if line.strip().startswith("## ")]
    for term in required_heading_keywords(meta):
        if not any(term.lower() in heading.lower() for heading in h2_headings):
            errors.append(
                f"{path}:{h1_line}: missing required section heading containing '{term}' "
                f"→ fix: add an H2 heading like '## {term}'"
            )
    evidence_re = EVIDENCE_ZH_RE if lang == "zh" else EVIDENCE_EN_RE
    if not evidence_re.search(body):
        errors.append(f"{path}: missing evidentiary label")
    elif not evidence_label_near_source(body, lang, meta.get("sources") or []):
        errors.append(
            f"{path}: evidentiary label is not near a source citation "
            "(label term must appear within 2 sentences of a source/year/author/book mention)"
        )
    discovery_marker = "停下来想一想" if lang == "zh" else "Stop and Think"
    insight = "你刚才发现了什么" if lang == "zh" else "What did you just discover?"
    # Preserve source positions. A reminder in prose is not a prompt.
    searchable = _blank_fences(body)
    prompt_re = _prompt_pattern(lang)
    insight_re = re.compile(rf"^ {{0,3}}\*\*{re.escape(insight)}\*\*[：: \t　]*[^\s：:]", re.I | re.M)
    prompts = list(prompt_re.finditer(searchable))
    if len(list(insight_re.finditer(searchable))) > len(prompts):
        errors.append(f"{path}:{h1_line}: unmatched discovery explanation "
                      "→ fix: pair each insight with a question or label it as a follow-up")
    if len(prompts) < 2:
        errors.append(
            f"{path}:{h1_line}: missing discovery block ({discovery_marker}): "
            f"need at least 2, found {len(prompts)} "
            f"→ fix: add two quoted '{discovery_marker}' blocks"
        )
    # Each prompt opens a new discovery. A previous insight cannot authorize
    # a display before the current answer, nor can two prompts share an answer.
    boundaries = [0, *(p.start() for p in prompts), len(searchable)]
    for index, (begin, end) in enumerate(zip(boundaries, boundaries[1:])):
        answer = insight_re.search(searchable, begin, end) if index else None
        if index and not answer:
            line = start_line + searchable.count("\n", 0, begin)
            errors.append(
                f"{path}:{line}: missing insight naming ({insight}) "
                f"→ fix: explain the result of this prompt before the next prompt"
            )
        early = DISPLAY_FORMULA_RE.search(searchable, begin, answer.start() if answer else end)
        if early:
            line = start_line + searchable.count("\n", 0, early.start())
            errors.append(
                f"{path}:{line}: formula before discovery "
                "→ fix: elicit and explain the pattern before displaying the formula"
            )
    footer = "这一章你练的思考动作" if lang == "zh" else "Thinking moves you practiced in this chapter"
    if footer.lower() not in searchable.lower():
        errors.append(
            f"{path}:{h1_line}: missing thinking-moves footer ({footer}) "
            f"→ fix: add the '{footer}' footer"
        )
    display_match = DISPLAY_FORMULA_RE.search(searchable)
    if display_match:
        anchor = (
            re.search(r"忘了.*重新走一遍", searchable, re.DOTALL)
            if lang == "zh"
            else re.search(r"If you forget.*walk back.*rebuild", searchable, re.IGNORECASE | re.DOTALL)
        )
        if not anchor:
            formula_line = start_line + body.count("\n", 0, display_match.start())
            errors.append(
                f"{path}:{formula_line}: chapter has display formulas but no formula anchor line "
                "(忘了…重新走一遍 / If you forget this formula … rebuild it) "
                "→ fix: add the anchor line after the display formula"
            )
    source_ok = (
        ("来源" in body or "参考" in body)
        if lang == "zh"
        else re.search(r"\b(?:Source|Sources|Reference|References)\b", body, re.IGNORECASE)
    )
    identified = cited_prose(body, meta.get("sources") or [])
    if not source_ok and " (Source)" not in identified:
        errors.append(f"{path}: missing inline source reference")
    recall_ok = (
        ("回忆" in body or "复习" in body)
        if lang == "zh"
        else re.search(r"\b(?:Recall|Review|review)\b", body, re.IGNORECASE)
    )
    if not recall_ok:
        errors.append(f"{path}: missing recall/review hook")
    closing_terms = (
        ("自己重新发明", "Reinvent It Yourself")
        if is_math
        else ("知识检查", "Knowledge check")
    )
    if not re.search(
        rf"^##\s+.*(?:{re.escape(closing_terms[0])}|{re.escape(closing_terms[1])})",
        body,
        re.MULTILINE | re.IGNORECASE,
    ):
        errors.append(f"{path}: missing closing '{closing_terms[0]}' / '{closing_terms[1]}' knowledge check heading")
    check_formula_delimiters(body, path, errors)
    check_links_and_images(path, body, errors)

    stripped = strip_code(body)
    if lang == "zh":
        for word in ("显然", "简单", "只需"):
            if re.search(r"(?<![\u4e00-\u9fff])" + word + r"(?![\u4e00-\u9fff])", stripped):
                warnings.append(f"{path}: voice warning: avoid '{word}'")
    else:
        voice_text = re.sub(
            r"What (?:did )?you just (?:discover(?:ed)?|found|sensed|did)\??",
            "",
            stripped,
            flags=re.IGNORECASE,
        )
        for word in ("obviously", "simply", "just"):
            if re.search(rf"\b{word}\b", voice_text, re.IGNORECASE):
                warnings.append(f"{path}: voice warning: avoid '{word}'")

    if lang == "zh":
        sentences = extract_prose_sentences(body)
        if sentences:
            lengths = [len(item) for item in sentences]
            mean_length = sum(lengths) / len(lengths)
            short_ratio = sum(1 for length in lengths if length <= 12) / len(lengths)
            long_ratio = sum(1 for length in lengths if length > 60) / len(lengths)
            if mean_length < 20:
                warnings.append(
                    f"{path}: prose-style warning: average sentence length {mean_length:.1f} chars (<20); "
                    "write complete explanatory sentences instead of fragmented short lines"
                )
            if short_ratio > 0.30:
                warnings.append(
                    f"{path}: prose-style warning: {short_ratio:.0%} of sentences are 12 characters or "
                    "shorter; avoid staccato fragments and explain in connected paragraphs"
                )
            if long_ratio > 0.15:
                warnings.append(
                    f"{path}: prose-style warning: {long_ratio:.0%} of sentences exceed 60 characters; "
                    "split overly long or tangled sentences"
                )


def check_chapter(root, path, lang, expected_path, schemas, errors, warnings):
    meta, body = parse_frontmatter(path, errors)
    if meta is None:
        return None, body
    validate_schema(meta, schemas["chapter"], path, errors)

    if meta.get("path") != expected_path:
        errors.append(f"{path}: path must be '{expected_path}'")
    if meta.get("lang") != lang:
        errors.append(f"{path}: lang must be '{lang}'")
    prefix = path.name[:2]
    if not prefix.isdigit() or int(prefix) != meta.get("order"):
        errors.append(f"{path}: filename order '{prefix}' does not match frontmatter order {meta.get('order')}")
    if meta.get("order") == 1:
        if meta.get("prerequisites") != []:
            errors.append(f"{path}: first chapter prerequisites must be []")
    else:
        if not meta.get("prerequisites"):
            errors.append(f"{path}: missing prerequisite links")
        for prereq in meta.get("prerequisites") or []:
            target = (path.parent / prereq).resolve()
            if not target.exists():
                errors.append(f"{path}: prerequisite does not exist: {prereq}")

    if expected_path == "math" and meta.get("self_check") is not True:
        errors.append(f"{path}: math chapter must set self_check: true")

    for field in ("misconceptions", "sources", "concepts", "assessment_points", "models", "values"):
        value = meta.get(field)
        if not isinstance(value, list) or len(value) < 1:
            errors.append(f"{path}: frontmatter '{field}' must contain at least one item")

    check_chapter_body(path, meta, body, errors, warnings)

    body_line = body_start_line(path)
    cross_paths = collect_cross_path_links(root, path, body, errors)
    if len(cross_paths) < 2:
        errors.append(
            f"{path}:{body_line}: chapter must link to at least two chapters in different knowledge paths "
            f"(found {len(cross_paths)}: {', '.join(sorted(cross_paths)) or 'none'}) "
            "→ fix: add links to chapters in two other paths"
        )

    final_order = 14 if expected_path == "math" else 9
    if meta.get("order") == 5:
        if lang == "zh":
            review_match = re.search(r"阶段复习", body)
            review_line = (
                body_line + body.count("\n", 0, review_match.start())
                if review_match
                else body_line
            )
            if not review_match:
                errors.append(
                    f"{path}:{review_line}: order 5 chapter must include a 阶段复习 section "
                    "→ fix: add a '## 阶段复习' section"
                )
            if "补救" not in body and "回到" not in body and "前置" not in body:
                errors.append(
                    f"{path}:{review_line}: stage review must include remediation routing "
                    "→ fix: add 补救/回到/前置 routing to earlier chapters"
                )
        else:
            review_match = re.search(r"Stage\s+review", body, re.IGNORECASE)
            review_line = (
                body_line + body.count("\n", 0, review_match.start())
                if review_match
                else body_line
            )
            if not review_match:
                errors.append(
                    f"{path}:{review_line}: order 5 chapter must include a Stage review section "
                    "→ fix: add a '## Stage review' section"
                )
            if not re.search(r"remediat|return|prerequisite", body, re.IGNORECASE):
                errors.append(
                    f"{path}:{review_line}: stage review must include remediation routing "
                    "→ fix: add remediation routing to earlier chapters"
                )
        if "<details" not in body:
            errors.append(
                f"{path}:{review_line}: stage review must include collapsible <details> content "
                "→ fix: wrap the stage review answer key in <details>...</details>"
            )
    if meta.get("order") == final_order:
        if lang == "zh":
            comp_match = re.search(r"综合复习|综合自测", body)
            comp_line = (
                body_line + body.count("\n", 0, comp_match.start())
                if comp_match
                else body_line
            )
            if not comp_match:
                errors.append(
                    f"{path}:{comp_line}: final chapter must include a comprehensive review/self-check "
                    "→ fix: add a '## 综合复习' or '## 综合自测' section"
                )
            if "补救" not in body and "回到" not in body and "前置" not in body:
                errors.append(
                    f"{path}:{comp_line}: final chapter must include remediation routing "
                    "→ fix: add 补救/回到/前置 routing to earlier chapters"
                )
        else:
            comp_match = re.search(
                r"Comprehensive\s+(?:review|self-check)", body, re.IGNORECASE
            )
            comp_line = (
                body_line + body.count("\n", 0, comp_match.start())
                if comp_match
                else body_line
            )
            if not comp_match:
                errors.append(
                    f"{path}:{comp_line}: final chapter must include a comprehensive review/self-check "
                    "→ fix: add a '## Comprehensive review' section"
                )
            if not re.search(r"remediat|return|prerequisite", body, re.IGNORECASE):
                errors.append(
                    f"{path}:{comp_line}: final chapter must include remediation routing "
                    "→ fix: add remediation routing to earlier chapters"
                )

    project_order = PATH_PROJECT_FINAL_ORDER[
        "math" if expected_path == "math" else "non-math"
    ]
    if meta.get("order") == project_order:
        project_title = PATH_PROJECT_HEADING[lang]
        if not re.search(rf"(?m)^##\s+{re.escape(project_title)}\s*$", body):
            summary_title = "小结与下一步" if lang == "zh" else "Summary & Next Steps"
            errors.append(
                f"{path}:{body_line}: missing required H2 section '## {project_title}' "
                f"→ fix: add '## {project_title}' after '## {summary_title}' and before the "
                "closing knowledge check/self-check (compact six-field path-practice table)"
            )

    return meta, body


def chapter_links(text):
    return [link for link in re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", strip_code(text))
            if re.search(r"(?:^|/)\d\d-", link)]


def validate_study_links(page, path, body, table, meta, errors):
    """A reader must be sent to the same chapters by the text, map and graph."""
    lan = meta.get("lang")
    before = meta.get("prerequisites") or []
    section = re.search(r"(?ms)^## (?:前置要求|Prerequisite)[^\n]*\n(.*?)(?=^## |\Z)", body)
    if not section or sorted(chapter_links(section[1])) != sorted(before):
        errors.append(f"{path}: prerequisite links in text disagree with metadata (SC-017)")
    ref = path.parent.name + "/" + path.name
    rows = [s.split("|") for s in table.splitlines()
            if s.startswith(f"| [{path.name[:2]}]({ref}) |")]
    if len(rows) != 1 or len(rows[0]) < 8:
        errors.append(f"{page}: expected one row for {ref} (SC-017)")
        return
    level = meta.get("difficulty")
    if lan == "zh":
        level = {"foundational": "基础", "intermediate": "进阶", "advanced": "深入"}.get(level)
    title, difficulty, timing, links, question = [field.strip() for field in rows[0][2:7]]
    time = f'{meta.get("estimated_read_minutes")} ' + ("分钟" if lan == "zh" else "min")
    if (title, difficulty, timing) != (meta.get("title"), level, time) or not question:
        errors.append(f"{page}: check title, level, time or checkpoint for {ref} (SC-017)")
    targets = [path.parent.name + "/" + name for name in before]
    if sorted(chapter_links(links)) != sorted(targets) or (not before and links != ("无" if lan == "zh" else "None")):
        errors.append(f"{page}: prerequisite column for {ref} disagrees with metadata (SC-017)")


def validate_graph_coverage(graph_path, chapters, nodes, edges, errors):
    """Cross-check declarations against *local* relationships in either orientation."""
    declared = set()
    connected = set()
    related = set()
    seen = set()
    for edge in edges:
        pair = edge.get("source"), edge.get("target")
        key = pair + (edge.get("type"), edge.get("target_path"))
        if key in seen:
            errors.append(f"{graph_path}: duplicate edge {pair} (SC-022)")
        seen.add(key)
        if edge.get("type") != "cross_path":
            connected.update(pair)
        if edge.get("type") == "related":
            related.add(frozenset(pair))
    for name, meta in chapters.items():
        concepts = meta.get("concepts") or []
        declared.update(concepts)
        for field in ("assessment_points", "models"):
            for check in meta.get(field) or []:
                declared.add(check)
                if not any(frozenset((check, c)) in related for c in concepts):
                    errors.append(f"{graph_path}: {name} lacks a local related edge for {check} (SC-022)")
    for tag in nodes:
        if tag not in declared or tag not in connected:
            errors.append(f"{graph_path}: unclaimed or isolated node {tag} (SC-022)")


def cross_path_labels(graph_path, graph, graphs, section, errors):
    """Trace each thick arrow to the two chapters in the question and its source."""
    domain, lang = graph.get("path"), graph.get("lang")
    local = {node.get("id"): node for node in graph.get("nodes", [])}
    prompts = [set(chapter_links(line)) for line in section.splitlines() if line.startswith("- ")]
    names = {"math": "数学", "nature": "自然", "philosophy": "思想",
             "life": "人生", "society": "社会", "craft": "创造"}
    labels = {}
    for edge in graph.get("edges", []):
        if edge.get("type") != "cross_path":
            continue
        other = edge.get("target_path")
        remote = graphs.get((lang, other)) or {}
        target = next((n for n in remote.get("nodes", []) if n.get("id") == edge.get("target")), None)
        source = local.get(edge.get("source"))
        if (not target or not source or other == domain or other not in names or
                not source.get("chapter") or not target.get("chapter") or not target.get("label") or
                source.get("type") != "concept" or target.get("type") != "concept"):
            errors.append(f"{graph_path}: cross-path question must connect concepts in different paths (SC-022)")
            continue
        start, end = source["chapter"], target["chapter"]
        origin = graph_path.parent / start
        if not origin.is_file() or f"../{other}/{end}" not in chapter_links(frontmatter_parts(origin.read_text())[1]):
            errors.append(f"{graph_path}: {start} does not link to {end} (SC-022)")
        if not any({domain + "/" + start, other + "/" + end} <= row for row in prompts):
            errors.append(f"{graph_path}: missing linked question for {start} and {end} (SC-022)")
        prefix = names[other] if lang == "zh" else other.title()
        mid = mermaid_node_id(other) + "__" + mermaid_node_id(edge.get("target"))
        labels[mid] = f'{prefix} {end[:2]} · {target["label"]}'
    if not labels:
        errors.append(f"{graph_path}: no cross-path question (FR-027)")
    return labels


def validate_chapter_routes(graph_path, chapter_metas, by_id, adjacency, errors):
    """Project concept prerequisites onto the chapter-level remediation map."""
    declared = set()
    for name, meta in chapter_metas.items():
        for field in ("concepts", "assessment_points"):
            for node_id in meta.get(field) or []:
                if node_id in by_id and by_id[node_id].get("chapter") != name:
                    errors.append(f"{graph_path}: {node_id} must belong to {name} (SC-022)")
        for link in meta.get("prerequisites") or []:
            prior = str(Path(link))
            if prior not in chapter_metas or prior[:2] >= name[:2]:
                errors.append(f"{graph_path}: {name} requires an earlier chapter, got {link} (SC-024)")
            declared.add((prior, name))
    projected = set()
    for source, targets in adjacency.items():
        for target in targets:
            prior = by_id[source].get("chapter")
            later = by_id[target].get("chapter")
            if prior and later and prior != later:
                projected.add((prior, later))
    if projected != declared:
        errors.append(
            f"{graph_path}: prerequisite routes disagree with chapter metadata (SC-024): "
            f"missing {sorted(declared - projected)}, extra {sorted(projected - declared)}"
        )


def validate_graph(root, graph_path, expected_path, lang, chapter_metas, schemas, all_graphs, errors):
    try:
        raw_graph = graph_path.read_text(encoding="utf-8")
        graph = json.loads(raw_graph)
    except json.JSONDecodeError as exc:
        errors.append(
            f"{graph_path}:{exc.lineno}: invalid JSON: {exc.msg} "
            "→ fix: repair the JSON syntax at this line"
        )
        return
    validate_schema(graph, schemas["graph"], graph_path, errors)
    if graph.get("path") != expected_path:
        errors.append(f"{graph_path}: graph path must be '{expected_path}'")
    if graph.get("lang") != lang:
        errors.append(f"{graph_path}: graph lang must be '{lang}'")

    nodes_line = first_line_containing(raw_graph, r'"nodes"\s*:')
    edges_line = first_line_containing(raw_graph, r'"edges"\s*:')
    nodes = graph.get("nodes", []) if isinstance(graph, dict) else []
    by_id = {}
    for node in nodes:
        node_id = node.get("id")
        if node_id in by_id:
            errors.append(f"{graph_path}: duplicate node id '{node_id}'")
        by_id[node_id] = node
        chapter = node.get("chapter")
        if chapter and not (graph_path.parent / chapter).exists():
            errors.append(f"{graph_path}: node '{node_id}' references missing chapter '{chapter}'")

    for chapter_meta in chapter_metas.values():
        chapter_name = chapter_meta.get("_filename")
        if not chapter_name:
            continue
        for concept in chapter_meta.get("concepts") or []:
            node = by_id.get(concept)
            if not node:
                errors.append(
                    f"{graph_path}:{nodes_line}: chapter {chapter_name} concept '{concept}' not found "
                    f"→ fix: add node '{concept}' (type concept) to graph.json"
                )
            elif node.get("type") != "concept":
                node_line = json_value_line(raw_graph, "id", concept, nodes_line)
                errors.append(
                    f"{graph_path}:{node_line}: chapter {chapter_name} concept '{concept}' is not type concept "
                    "→ fix: set the node's type to 'concept'"
                )
        for assessment in chapter_meta.get("assessment_points") or []:
            node = by_id.get(assessment)
            if not node:
                errors.append(
                    f"{graph_path}:{nodes_line}: chapter {chapter_name} assessment point '{assessment}' not found "
                    "→ fix: add the assessment point node to graph.json"
                )
            elif node.get("type") != "assessment_point":
                node_line = json_value_line(raw_graph, "id", assessment, nodes_line)
                errors.append(
                    f"{graph_path}:{node_line}: chapter {chapter_name} assessment '{assessment}' "
                    "is not type assessment_point "
                    "→ fix: set the node's type to 'assessment_point'"
                )
        for model in chapter_meta.get("models") or []:
            node = by_id.get(model)
            if not node:
                errors.append(
                    f"{graph_path}:{nodes_line}: chapter {chapter_name} mental model '{model}' not found "
                    "→ fix: add the mental model node to graph.json"
                )
            elif node.get("type") != "mental_model":
                node_line = json_value_line(raw_graph, "id", model, nodes_line)
                errors.append(
                    f"{graph_path}:{node_line}: chapter {chapter_name} model '{model}' "
                    "is not type mental_model "
                    "→ fix: set the node's type to 'mental_model'"
                )

    adjacency = {}
    for index, edge in enumerate(graph.get("edges", []) if isinstance(graph, dict) else []):
        source = edge.get("source")
        target = edge.get("target")
        edge_type = edge.get("type")
        if source not in by_id:
            errors.append(f"{graph_path}: edge[{index}] source '{source}' not found")
        if edge_type == "cross_path":
            target_path = edge.get("target_path")
            target_graph = all_graphs.get((lang, target_path))
            if target_graph is None:
                errors.append(f"{graph_path}: cross_path edge target path '{target_path}' has no graph")
            else:
                target_ids = {node.get("id") for node in target_graph.get("nodes", [])}
                if target not in target_ids:
                    errors.append(
                        f"{graph_path}: cross_path edge target '{target}' not found in {target_path} graph"
                    )
        elif target not in by_id:
            errors.append(f"{graph_path}: edge[{index}] target '{target}' not found")
        if edge_type == "prerequisite" and source in by_id and target in by_id:
            adjacency.setdefault(source, []).append(target)

    validate_graph_coverage(graph_path, chapter_metas, by_id, graph.get("edges", []), errors)
    validate_chapter_routes(graph_path, chapter_metas, by_id, adjacency, errors)
    color = {node_id: 0 for node_id in by_id}
    for node_id in list(by_id):
        color.setdefault(node_id, 0)

    def visit(node_id, stack):
        color[node_id] = 1
        for neighbor in adjacency.get(node_id, []):
            if color.get(neighbor, 0) == 1:
                cycle = stack[stack.index(neighbor):] + [neighbor] if neighbor in stack else [node_id, neighbor]
                cycle_line = json_edge_line(raw_graph, node_id, neighbor, edges_line)
                errors.append(
                    f"{graph_path}:{cycle_line}: prerequisite cycle detected: {' -> '.join(cycle)} "
                    "→ fix: remove or reverse one prerequisite edge in the cycle"
                )
                return True
            if color.get(neighbor, 0) == 0:
                if visit(neighbor, stack + [neighbor]):
                    return True
        color[node_id] = 2
        return False

    for node_id in list(color):
        if color.get(node_id, 0) == 0:
            if visit(node_id, [node_id]):
                break


def frontier_question_count(body, title):
    """Count only H3 questions in the single academic section, never practice headings."""
    sections = [body[start:end] for heading, start, end in h2_sections(body)
                if heading.casefold() == title.casefold()]
    return len(h3_subsections(sections[0])) if len(sections) == 1 else 0


def validate_frontier(frontier_path, expected_path, lang, schemas, errors):
    meta, body = parse_frontmatter(frontier_path, errors)
    if meta is None:
        return
    validate_schema(meta, schemas["frontier"], frontier_path, errors)
    if meta.get("path") != expected_path:
        errors.append(f"{frontier_path}: frontier path must be '{expected_path}'")
    if meta.get("lang") != lang:
        errors.append(f"{frontier_path}: frontier lang must be '{lang}'")
    if meta.get("kind") != "frontier":
        errors.append(f"{frontier_path}: frontier kind must be 'frontier'")
    if lang == "zh":
        headings = ("前沿学术问题", "行业与实践最新进展", "专家如何学习与判断", "来源")
    else:
        headings = ("Frontier Academic Questions", "Industry & Practice Progress", "How Experts Learn & Judge", "Sources")
    for heading in headings:
        if not re.search(rf"^##\s+.*{re.escape(heading)}", body, re.MULTILINE | re.IGNORECASE):
            errors.append(f"{frontier_path}: missing required frontier heading '{heading}'")
    questions = frontier_question_count(body, headings[0])
    if not 2 <= questions <= 3:
        errors.append(f"{frontier_path}: expected 2–3 frontier questions (### headings) under '{headings[0]}', found {questions}")
    as_of = meta.get("as_of")
    as_of_line = frontmatter_key_line(frontier_path, "as_of")
    if isinstance(as_of, str):
        try:
            as_of_date = datetime.strptime(as_of, "%Y-%m-%d").date()
        except ValueError:
            errors.append(
                f"{frontier_path}:{as_of_line}: as_of must be YYYY-MM-DD "
                "→ fix: set as_of to a real YYYY-MM-DD date"
            )
        else:
            if (date.today() - as_of_date).days > 365 and meta.get("historical") is not True:
                reviewed = meta.get("reviewed_at")
                reviewed_line = frontmatter_key_line(frontier_path, "reviewed_at")
                reviewed_ok = False
                if isinstance(reviewed, str):
                    try:
                        reviewed_date = datetime.strptime(reviewed, "%Y-%m-%d").date()
                    except ValueError:
                        errors.append(
                            f"{frontier_path}:{reviewed_line}: reviewed_at must be YYYY-MM-DD "
                            "→ fix: set reviewed_at to a real YYYY-MM-DD date"
                        )
                    else:
                        reviewed_ok = (date.today() - reviewed_date).days <= 365
                if not reviewed_ok:
                    errors.append(
                        f"{frontier_path}:{as_of_line}: frontier as_of is older than 12 months "
                        "→ fix: refresh as_of, add reviewed_at within 12 months, or set historical: true"
                    )
    check_links_and_images(frontier_path, body, errors)


def markdown_section(body, level, title):
    """Return (start_line, text) for an H{level} section, or None if missing."""
    heading = "#" * level
    pattern = re.compile(rf"(?m)^{re.escape(heading)}\s+{re.escape(title)}\s*$")
    match = pattern.search(body)
    if not match:
        return None
    start_line = body.count("\n", 0, match.start()) + 1
    tail = body[match.end():]
    nxt = re.search(rf"(?m)^#{{1,{level}}}\s+", tail)
    end = nxt.start() if nxt else len(tail)
    return start_line, tail[:end]


def markdown_headings_ordered(body, level, titles, errors, path, what):
    heading = "#" * level
    cursor = 0
    for title in titles:
        match = re.search(rf"(?m)^{re.escape(heading)}\s+{re.escape(title)}\s*$", body)
        if not match:
            errors.append(
                f"{path}:1: missing required {what} '{heading} {title}' "
                f"→ fix: add the required heading '{heading} {title}'"
            )
            continue
        if match.start() < cursor:
            line = body.count("\n", 0, match.start()) + 1
            errors.append(
                f"{path}:{line}: required {what} '{heading} {title}' is out of order "
                "→ fix: keep the required heading order"
            )
        cursor = match.end()


def parse_kernel_checklist(checklist_text):
    groups = []
    stray = []
    current = None
    for offset, line in enumerate(checklist_text.splitlines(), start=1):
        stripped = line.strip()
        bold = re.match(r"^\*\*([^*]+)\*\*\s*$", stripped)
        if bold:
            current = (bold.group(1).strip(), [])
            groups.append(current)
            continue
        if stripped.startswith("- [ ]"):
            if current is None:
                stray.append((offset, stripped))
            else:
                current[1].append(stripped)
    return groups, stray


def validate_kernel_checklist(page_path, body, lang, errors):
    section = markdown_section(body, 3, WORLD_LOGIC_H3[lang][1])
    if section is None:
        return
    start_line, section_text = section
    groups, stray = parse_kernel_checklist(section_text)
    expected = KERNEL_CHECKLIST_GROUPS[lang]
    expected_labels = (*expected["invariants"], expected["loop"], expected["misjudgments"])
    labels = tuple(label for label, _ in groups)
    if labels != expected_labels:
        errors.append(
            f"{page_path}:{start_line}: One-Page Kernel Checklist groups must be exactly "
            f"{list(expected_labels)} (found {list(labels)}) "
            "→ fix: use the seven standalone bold group labels in order"
        )
        return
    for index, (label, items) in enumerate(groups):
        if index < 5:
            if len(items) != KERNEL_CHECKLIST_INVARIANT_PROMPTS_PER_GROUP:
                errors.append(
                    f"{page_path}:{start_line}: checklist invariant group '{label}' has "
                    f"{len(items)} checkbox items; expected "
                    f"{KERNEL_CHECKLIST_INVARIANT_PROMPTS_PER_GROUP} "
                    "(core question, evidence/counterexample, limit/failure mode, action/re-test) "
                    "→ fix: give each invariant exactly 4 prompt items"
                )
        elif index == 5:
            if len(items) != KERNEL_CHECKLIST_LOOP_ITEMS:
                errors.append(
                    f"{page_path}:{start_line}: checklist loop group '{label}' has "
                    f"{len(items)} checkbox items; expected {KERNEL_CHECKLIST_LOOP_ITEMS} "
                    "→ fix: list the seven loop steps as checkboxes"
                )
        else:
            if not (
                KERNEL_CHECKLIST_MIN_MISJUDGMENTS
                <= len(items)
                <= KERNEL_CHECKLIST_MAX_MISJUDGMENTS
            ):
                errors.append(
                    f"{page_path}:{start_line}: checklist misjudgment group '{label}' has "
                    f"{len(items)} checkbox items; expected "
                    f"{KERNEL_CHECKLIST_MIN_MISJUDGMENTS}–{KERNEL_CHECKLIST_MAX_MISJUDGMENTS} "
                    f"(hard cap {KERNEL_CHECKLIST_MAX_MISJUDGMENTS}) "
                    "→ fix: keep at most 8 linked misjudgment checks"
                )
    for offset, item in stray:
        errors.append(
            f"{page_path}:{start_line + offset}: checklist checkbox appears before any group label: "
            f"{item[:60]} → fix: place checkbox items under the required bold group labels"
        )
    all_items = [item for _, items in groups for item in items]
    for item in all_items:
        if "](" not in item:
            errors.append(
                f"{page_path}:{start_line}: checklist item lacks a link: {item[:70]} "
                "→ fix: link each checklist row to a path/concept anchor or support page"
            )
    total = len(all_items)
    if not (KERNEL_CHECKLIST_MIN_ITEMS <= total <= KERNEL_CHECKLIST_MAX_ITEMS):
        errors.append(
            f"{page_path}:{start_line}: One-Page Kernel Checklist has {total} checkbox items; "
            f"expected {KERNEL_CHECKLIST_MIN_ITEMS}–{KERNEL_CHECKLIST_MAX_ITEMS} "
            f"(hard cap {KERNEL_CHECKLIST_MAX_ITEMS}) "
            "→ fix: keep 20 invariant prompts + 7 loop steps + at most 8 misjudgment links"
        )


def validate_kernel_page_support(page_path, page_name, body, lang, errors):
    required_h2 = (
        WORLD_LOGIC_H2[lang] if page_name == "world_logic.md" else INDEPENDENT_CAPABILITY_H2[lang]
    )
    markdown_headings_ordered(body, 2, required_h2, errors, page_path, "H2 section")

    for level_name in FOUR_LEVEL_PROGRESSION[lang]:
        if level_name not in body:
            errors.append(
                f"{page_path}:1: missing four-level progression term '{level_name}' "
                "→ fix: state 了解世界 → 认知世界 → 理解世界 → 独立判断与行动 / "
                "Know the world → Make sense of the world → Understand the world → "
                "Independent judgment and action explicitly"
            )

    budget = SUPPORT_PAGE_BUDGETS[page_name]
    units = measured_reading_units(lang, body)
    limit = budget[lang]
    if units > limit:
        unit_name = "zh chars" if lang == "zh" else "en words"
        errors.append(
            f"{page_path}:1: D3 budget exceeded: {units} {unit_name} > {limit} "
            f"→ fix: trim {page_name} to within {limit} measured {unit_name} "
            "(FR-035 D3 budgets are measured from actual body length)"
        )

    if page_name == "world_logic.md":
        section = markdown_section(body, 2, WORLD_LOGIC_H2[lang][0])
        if section is not None:
            start_line, section_text = section
            h3_titles = re.findall(r"(?m)^###\s+(.+?)\s*$", section_text)
            expected_h3 = list(WORLD_LOGIC_H3[lang])
            if h3_titles != expected_h3:
                errors.append(
                    f"{page_path}:{start_line}: H2 '{WORLD_LOGIC_H2[lang][0]}' must contain exactly "
                    f"the H3s {expected_h3} in order (found {h3_titles}) "
                    "→ fix: use the kernel H3, the One-Page Kernel Checklist H3 immediately after it, "
                    "and the rediscovery H3"
                )
        validate_kernel_checklist(page_path, body, lang, errors)
        for display_name in SIX_PATH_DISPLAY_NAMES[lang]:
            if display_name not in body:
                errors.append(
                    f"{page_path}:1: world-logic page must cover all six unchanged paths; "
                    f"missing path display name '{display_name}' "
                    "→ fix: name all six current path display names in the overlay/lens map"
                )
        match = WORLD_LOGIC_CHAPTER_LINK_RE.search(body)
        if match:
            line = body.count("\n", 0, match.start()) + 1
            errors.append(
                f"{page_path}:{line}: world-logic links must use path/concept anchors, not fragile "
                f"chapter numbers: {match.group(0)} "
                "→ fix: link to a path anchor/frontier or support page instead of a numbered chapter"
            )
        return

    section = markdown_section(body, 2, INDEPENDENT_CAPABILITY_H2[lang][3])
    if section is not None:
        start_line, section_text = section
        card_count = len(re.findall(r"(?m)^###\s+", section_text))
        if card_count != 6:
            errors.append(
                f"{page_path}:{start_line}: Domain Verification Cards section must contain 6 cards "
                f"(found {card_count} H3s) → fix: give each of the six domain cards its own H3"
            )

    templates = markdown_section(body, 2, INDEPENDENT_CAPABILITY_H2[lang][5])
    if templates is not None:
        start_line, templates_text = templates
        if "- [ ]" not in templates_text:
            errors.append(
                f"{page_path}:{start_line}: printable templates must include static Markdown "
                "checkboxes ('- [ ]') → fix: add printable checklist templates"
            )
        prefix, names = PATH_BRIEF_HEADING[lang]
        cursor = 0
        for name in names:
            title = f"{prefix}：{name}" if lang == "zh" else f"{prefix}: {name}"
            match = re.search(rf"(?m)^####\s+{re.escape(title)}\s*$", templates_text)
            if not match:
                errors.append(
                    f"{page_path}:{start_line}: missing path project brief heading '#### {title}' "
                    "→ fix: add all six path practice project briefs with the exact H4 titles"
                )
                continue
            if match.start() < cursor:
                errors.append(
                    f"{page_path}:{start_line}: path project brief '{title}' is out of order "
                    "→ fix: keep the six path briefs in the standard path order"
                )
            cursor = match.end()
            if lang == "en":
                tail = templates_text[match.end():]
                nxt = re.search(r"(?m)^#{1,4}\s+", tail)
                end = nxt.start() if nxt else len(tail)
                brief_text = tail[:end]
                words = len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", brief_text))
                if words > PATH_BRIEF_MAX_EN_WORDS:
                    brief_line = start_line + templates_text.count("\n", 0, match.start())
                    errors.append(
                        f"{page_path}:{brief_line}: path project brief '{title}' has {words} words; "
                        f"max {PATH_BRIEF_MAX_EN_WORDS} "
                        f"→ fix: trim the brief to at most {PATH_BRIEF_MAX_EN_WORDS} English words"
                    )


def validate_support_parity(root, errors):
    for page_name in ("world_logic.md", "independent_capability.md"):
        zh_path = root / "src" / "zh" / page_name
        en_path = root / "src" / "en" / page_name
        if not (zh_path.exists() and en_path.exists()):
            continue
        zh_body = zh_path.read_text(encoding="utf-8")
        en_body = en_path.read_text(encoding="utf-8")
        for level in (2, 3, 4):
            heading = "#" * level
            zh_n = len(re.findall(rf"(?m)^{re.escape(heading)}\s+", zh_body))
            en_n = len(re.findall(rf"(?m)^{re.escape(heading)}\s+", en_body))
            if zh_n != en_n:
                errors.append(
                    f"src/{{zh,en}}/{page_name}: bilingual support-page heading parity mismatch "
                    f"(H{level} count zh={zh_n}, en={en_n}) "
                    f"→ fix: mirror the zh/en heading tree of {page_name}"
                )
        zh_boxes = sum(
            1 for line in zh_body.splitlines() if line.strip().startswith("- [ ]")
        )
        en_boxes = sum(
            1 for line in en_body.splitlines() if line.strip().startswith("- [ ]")
        )
        if zh_boxes != en_boxes:
            errors.append(
                f"src/{{zh,en}}/{page_name}: bilingual support-page checkbox parity mismatch "
                f"(zh={zh_boxes}, en={en_boxes}) "
                f"→ fix: keep the same number of printable checklist items in zh/en {page_name}"
            )


def validate_support(root, lang, all_chapter_metas, errors):
    lang_dir = root / "src" / lang
    pages = {}
    for page_name in SUPPORT_PAGES:
        page_path = lang_dir / page_name
        if not page_path.exists():
            errors.append(
                f"{page_path}:1: missing required support page "
                f"→ fix: create src/{lang}/{page_name}"
            )
            continue
        body = page_path.read_text(encoding="utf-8")
        if not body.strip():
            errors.append(f"{page_path}: support page is empty")
        pages[page_name] = body
        check_links_and_images(page_path, body, errors)

    about = pages.get("about-hello.md", "")
    about_headings = (
        ("使命", "愿景", "来历", "适合谁", "如何阅读", "价值主张")
        if lang == "zh"
        else ("Mission", "Vision", "Origin", "Who This Is For", "How to Read", "Value Proposition")
    )
    for heading in about_headings:
        if not re.search(rf"^##\s+{re.escape(heading)}\s*$", about, re.MULTILINE | re.IGNORECASE):
            errors.append(
                f"{lang_dir / 'about-hello.md'}:1: missing required H2 section '{heading}' "
                f"→ fix: add '## {heading}' to about-hello.md"
            )

    faq = pages.get("faq.md", "")
    if lang == "zh":
        feedback_ok = re.search(r"\[反馈表单\]\(#feedback-form-placeholder\)", faq)
    else:
        feedback_ok = re.search(r"\[feedback form\]\(#feedback-form-placeholder\)", faq, re.IGNORECASE)
    if not feedback_ok:
        errors.append(
            f"{lang_dir / 'faq.md'}: missing labeled feedback link "
            "('[反馈表单](#feedback-form-placeholder)' / '[feedback form](#feedback-form-placeholder)')"
        )

    glossary = pages.get("glossary.md", "")
    if lang == "zh":
        terms = ("已确立的事实", "科学理论", "假说", "被证伪的伪科学")
        anchors = ("#已确立的事实", "#科学理论", "#假说", "#被证伪的伪科学")
    else:
        terms = ("established fact", "scientific theory", "hypothesis", "debunked pseudoscience")
        anchors = ("#established-fact", "#scientific-theory", "#hypothesis", "#debunked-pseudoscience")
    for term in terms:
        if not re.search(rf"^##\s+{re.escape(term)}\s*$", glossary, re.MULTILINE | re.IGNORECASE):
            errors.append(
                f"{lang_dir / 'glossary.md'}:1: missing canonical term heading '{term}' "
                f"→ fix: add '## {term}' to glossary.md"
            )
    all_lang_text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in sorted(lang_dir.rglob("*.md"))
    )
    for anchor in anchors:
        if anchor not in all_lang_text:
            errors.append(f"{lang_dir}: missing link to glossary anchor '{anchor}'")

    models = sorted(
        {
            model
            for path in PATHS
            for meta in all_chapter_metas.get(path, {}).values()
            for model in (meta.get("models") or [])
        }
    )
    mental_models = pages.get("mental_models.md", "")
    for model in models:
        if model not in mental_models:
            errors.append(f"{lang_dir / 'mental_models.md'}: model '{model}' is not documented")
    values = pages.get("values.md", "")
    for value in CANONICAL_VALUES:
        if value not in values:
            errors.append(f"{lang_dir / 'values.md'}: canonical value '{value}' is not documented")

    learning_path = pages.get("learning_path.md", "")
    for path in PATHS:
        for chapter in ALL_CHAPTERS[path]:
            if chapter not in learning_path:
                errors.append(f"{lang_dir / 'learning_path.md'}: chapter '{chapter}' is not listed")
    if "```mermaid" not in learning_path:
        errors.append(f"{lang_dir / 'learning_path.md'}: missing Mermaid graph")
    if "- [ ]" not in learning_path:
        errors.append(f"{lang_dir / 'learning_path.md'}: missing static progress checklist")

    introduction = pages.get("introduction.md", "")
    intro_phrase = "如何阅读" if lang == "zh" else "How to Read"
    if intro_phrase not in introduction:
        errors.append(f"{lang_dir / 'introduction.md'}: missing section/phrase '{intro_phrase}'")

    for page_name in ("world_logic.md", "independent_capability.md"):
        page_body = pages.get(page_name, "")
        if page_body:
            validate_kernel_page_support(
                lang_dir / page_name, page_name, page_body, lang, errors
            )


def validate_parity(root, all_metas, all_graphs, errors):
    for path_id in PATHS:
        zh_metas = all_metas.get(("zh", path_id), {})
        en_metas = all_metas.get(("en", path_id), {})
        for chapter in ALL_CHAPTERS[path_id]:
            zh_meta = zh_metas.get(chapter)
            en_meta = en_metas.get(chapter)
            if not zh_meta or not en_meta:
                continue
            for field in (
                "order",
                "difficulty",
                "prerequisites",
                "concepts",
                "assessment_points",
                "models",
                "values",
            ):
                if zh_meta.get(field) != en_meta.get(field):
                    zh_chapter_path = root / "src" / "zh" / path_id / chapter
                    line = frontmatter_key_line(zh_chapter_path, field)
                    errors.append(
                        f"src/{{zh,en}}/{path_id}/{chapter}:{line}: bilingual parity mismatch for '{field}' "
                        f"→ fix: match '{field}' in both zh and en frontmatter"
                    )
        zh_graph = all_graphs.get(("zh", path_id))
        en_graph = all_graphs.get(("en", path_id))
        if isinstance(zh_graph, dict) and isinstance(en_graph, dict):
            zh_nodes = {(n.get("id"), n.get("type"), n.get("chapter")) for n in zh_graph.get("nodes", [])}
            en_nodes = {(n.get("id"), n.get("type"), n.get("chapter")) for n in en_graph.get("nodes", [])}
            if zh_nodes != en_nodes:
                errors.append(f"src/{{zh,en}}/{path_id}/graph.json: bilingual node ID/type/chapter parity mismatch")
            zh_edges = {
                (e.get("source"), e.get("target"), e.get("type"), e.get("target_path"))
                for e in zh_graph.get("edges", [])
            }
            en_edges = {
                (e.get("source"), e.get("target"), e.get("type"), e.get("target_path"))
                for e in en_graph.get("edges", [])
            }
            if zh_edges != en_edges:
                errors.append(f"src/{{zh,en}}/{path_id}/graph.json: bilingual edge parity mismatch")

    for path_id in PATHS:
        zh_frontier = root / "src" / "zh" / path_id / "frontier.md"
        en_frontier = root / "src" / "en" / path_id / "frontier.md"
        if not (zh_frontier.exists() and en_frontier.exists()):
            continue
        zh_meta, zh_body = parse_frontmatter(zh_frontier, errors)
        en_meta, en_body = parse_frontmatter(en_frontier, errors)
        if not zh_meta or not en_meta:
            continue
        if zh_meta.get("as_of") != en_meta.get("as_of"):
            errors.append(f"src/{{zh,en}}/{path_id}/frontier.md: bilingual as_of parity mismatch")
        zh_q = len(re.findall(r"^###\s+", zh_body, re.MULTILINE))
        en_q = len(re.findall(r"^###\s+", en_body, re.MULTILINE))
        if zh_q != en_q:
            errors.append(f"src/{{zh,en}}/{path_id}/frontier.md: bilingual frontier question-count parity mismatch")
        if len(zh_meta.get("sources") or []) != len(en_meta.get("sources") or []):
            errors.append(f"src/{{zh,en}}/{path_id}/frontier.md: bilingual frontier source-count parity mismatch")


def mermaid_node_id(node_id):
    return "n_" + re.sub(r"[^A-Za-z0-9_]", "_", node_id or "")


def validate_path_mermaid(root, lang, path_id, graph, errors, graphs, metas, chapters):
    graph_path = root / "src" / lang / path_id / "graph.json"
    if not isinstance(graph, dict):
        return
    page = graph_path.parent.parent / "learning_path.md"
    if not page.exists():
        errors.append(f"{page}: missing path diagrams (SC-022)")
        return
    # Select the path by its chapter links, independent of translated headings.
    sections = re.split(r"(?m)^## ", page.read_text(encoding="utf-8"))
    tables = [section for section in sections if f"| [01]({path_id}/01-" in section]
    if len(tables) != 1:
        errors.append(f"{page}: expected one table for {path_id} (SC-017)")
        return
    for chapter, meta in metas.items():
        validate_study_links(page, graph_path.parent / chapter, chapters[chapter], tables[0], meta, errors)
    blocks = [
        block for section in tables
        for block in re.findall(r"(?ms)^```mermaid[ \t]*\n(.*?)^```[ \t]*$", section)
        if re.match(r"\s*(?:flowchart|graph)\b", block)
    ]
    if len(blocks) != 1:
        errors.append(f"{page}: expected one {path_id} path diagram, found {len(blocks)} (SC-022)")
        return

    # Compare the controlled diagram syntax as a multiset. Substring matches
    # would accept reversed arrows, changed types and even commented-out edges.
    nodes = graph.get("nodes", [])
    ids = [mermaid_node_id(n.get("id")) for n in nodes]
    if len(ids) != len(set(ids)):
        errors.append(f"{graph_path}: colliding Mermaid node IDs (SC-022)")
        return
    expected = Counter(f'{mid}["{node.get("label", "")}"]' for mid, node in zip(ids, nodes))
    questions = tables[0].split("```mermaid")[0].strip().split("\n\n")[-1]
    external = cross_path_labels(graph_path, graph, graphs, questions, errors)
    expected.update(f'{mid}["{label}"]' for mid, label in external.items())
    arrows = {"prerequisite": "-->", "related": "-.->", "cross_path": "==>"}
    for edge in graph.get("edges", []):
        source = mermaid_node_id(edge.get("source"))
        target = mermaid_node_id(edge.get("target"))
        if edge.get("type") == "cross_path":
            target = mermaid_node_id(edge.get("target_path")) + "__" + target
        expected[f'{source} {arrows.get(edge.get("type"), "?")} {target}'] += 1

    header, *lines = blocks[0].strip().splitlines()
    actual = Counter()
    for line in lines:
        line = line.strip()
        if not line or line.startswith("%%"):
            continue
        edge = re.fullmatch(r"(\w+)\s*(-->|-\.->|==>)\s*(\w+)", line)
        actual[" ".join(edge.groups()) if edge else line] += 1
    if not re.fullmatch(r"(?:flowchart|graph)\s+(?:TD|TB|BT|LR|RL)", header.strip()):
        errors.append(f"{page}: invalid {path_id} diagram header (SC-022)")
    if actual != expected:
        missing = list((expected - actual).elements())[:3]
        extra = list((actual - expected).elements())[:3]
        errors.append(
            f"{page}: no rendered path-level Mermaid graph matches graph.json "
            f"for {path_id} (SC-022): missing {missing}, unexpected {extra} "
            f"→ fix: align labels, edge direction and type with {graph_path}"
        )


def validate_summary(root, errors):
    summary_path = root / "src" / "SUMMARY.md"
    if not summary_path.exists():
        errors.append(f"{summary_path}: missing SUMMARY.md")
        return
    text = summary_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "# Summary":
        errors.append(
            f"{summary_path}:1: first line must be '# Summary' "
            "→ fix: make the first line '# Summary'"
        )

    expected_parts = []
    expected_links = ["README.md"]
    for lang in LANGS:
        expected_parts.append(PART_LABELS[lang]["start"])
        expected_links.extend(f"{lang}/{page}" for page in SUPPORT_PAGES)
        for path in PATHS:
            expected_parts.append(PART_LABELS[lang][path])
            expected_links.extend(f"{lang}/{path}/{chapter}" for chapter in ALL_CHAPTERS[path])
            expected_links.append(f"{lang}/{path}/frontier.md")

    part_titles = []
    targets = []
    seen = set()
    for lineno, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            heading = re.match(r"^(#+)\s+(.+?)\s*$", stripped)
            if not heading:
                continue
            level = len(heading.group(1))
            title = heading.group(2)
            if lineno == 1 and level == 1 and title == "Summary":
                continue
            if level != 1:
                errors.append(
                    f"{summary_path}:{lineno}: SUMMARY headings must be level-1 Part Titles; "
                    f"'{stripped}' will be ignored by mdBook "
                    "→ fix: use a single '# Part Title' heading"
                )
                continue
            part_titles.append(title)
            continue
        link = re.match(r"^\s*[-*]\s+\[[^\]]+\]\(([^)]+)\)", line)
        if not link:
            errors.append(
                f"{summary_path}:{lineno}: unexpected SUMMARY line "
                f"(expected a Part Title or chapter link): {stripped} "
                "→ fix: use '- [Title](path.md)' links or '# Part Title' headings"
            )
            continue
        target = link.group(1).strip()
        if target.startswith("#") or "://" in target:
            errors.append(
                f"{summary_path}:{lineno}: SUMMARY entry must be a local source path: {target} "
                "→ fix: use a relative path under src/"
            )
            continue
        if target in seen:
            errors.append(
                f"{summary_path}:{lineno}: duplicate SUMMARY entry '{target}' "
                "→ fix: remove the duplicate entry"
            )
            continue
        seen.add(target)
        targets.append(target)
        if not (root / "src" / target).exists():
            errors.append(
                f"{summary_path}:{lineno}: SUMMARY target does not exist: {target} "
                "→ fix: correct the path or create the missing file"
            )

    for part in expected_parts:
        if part not in part_titles:
            errors.append(
                f"{summary_path}:1: missing Part Title '# {part}'; use level-1 headings only "
                "→ fix: add the missing '# Part Title' heading"
            )
    for target in expected_links:
        if target not in seen:
            errors.append(
                f"{summary_path}:1: missing SUMMARY entry {target} "
                f"→ fix: add '- [Title]({target})' in the approved order"
            )
    if set(targets) == set(expected_links) and tuple(targets) != tuple(expected_links):
        errors.append(
            f"{summary_path}:1: SUMMARY entries must follow the approved order: "
            f"{', '.join(expected_links)} "
            "→ fix: reorder entries to the approved sequence"
        )


def validate_readme(root, errors):
    readme = root / "src" / "README.md"
    if not readme.exists():
        errors.append(f"{readme}: missing README.md")
        return
    body = readme.read_text(encoding="utf-8")
    check_links_and_images(readme, body, errors)


def validate_reader_pages(root, errors):
    src_dir = root / "src"
    for path in sorted(src_dir.rglob("*.md")):
        body = path.read_text(encoding="utf-8")
        match = CURRICULUM_REFERENCE_RE.search(body)
        if match:
            rel = path.relative_to(root)
            errors.append(
                f"{rel}: reader-facing pages must present plain knowledge content "
                f"(no curriculum/textbook/alignment references); found '{match.group(0)}'"
            )


def validate_readability(chapter_texts_by_lang, warnings, errors, verbose=False):
    zh_texts = chapter_texts_by_lang.get("zh", {})
    total_sentences = 0
    lengths = []
    for name, body in zh_texts.items():
        sentences = extract_prose_sentences(body)
        total_sentences += len(sentences)
        lengths.extend(len(item) for item in sentences)
    if total_sentences:
        mean_length = sum(lengths) / len(lengths)
        short_ratio = sum(1 for length in lengths if length <= 12) / len(lengths)
        long_ratio = sum(1 for length in lengths if length > 60) / len(lengths)
        if verbose:
            print(
                "INFO: prose zh FR-024 metrics: "
                f"{total_sentences} sentences, mean {mean_length:.1f} chars, "
                f"<=12: {short_ratio:.1%}, >60: {long_ratio:.1%}"
            )
        if mean_length < 20:
            warnings.append(
                f"prose-style: average Chinese sentence length {mean_length:.1f} chars is below 20; "
                "editorial pass recommended for natural explanatory prose"
            )
        if short_ratio > 0.30:
            warnings.append(
                f"prose-style: {short_ratio:.1%} of Chinese sentences are 12 characters or shorter; "
                "avoid fragmented staccato prose"
            )
        if long_ratio > 0.15:
            warnings.append(
                f"prose-style: {long_ratio:.1%} of Chinese sentences exceed 60 characters; "
                "split overly long sentences"
            )

    en_texts = chapter_texts_by_lang.get("en", {})
    if en_texts:
        grades = []
        for name, body in sorted(en_texts.items()):
            grade, sentences, words, syllables = flesch_kincaid_grade(body)
            grades.append(grade)
            if grade > 12:
                warnings.append(
                    f"readability: {name}: English Flesch-Kincaid grade {grade:.1f} exceeds 12"
                )
        passing = sum(1 for grade in grades if grade <= 12)
        ratio = passing / len(grades) if grades else 1.0
        if verbose:
            print(
                "INFO: prose en FK metrics: "
                f"{len(grades)} chapters, mean grade {sum(grades)/len(grades):.1f}, "
                f"pass<=12: {passing}/{len(grades)} ({ratio:.1%})"
            )
        if ratio < 0.90:
            errors.append(
                f"readability: English Flesch-Kincaid grade <=12 passes for only {passing}/{len(grades)} "
                f"chapters ({ratio:.1%}); SC-002 requires at least 90%"
            )


def strip_for_reading_time(body):
    text = FENCE_RE.sub("", body)
    text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.DOTALL)
    text = INLINE_CODE_RE.sub("", text)
    text = re.sub(r"(?m)^\s*\|.*$", "", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(?m)^#{1,6}\s+", "", text)
    return text


def measured_reading_units(lang, body):
    text = strip_for_reading_time(body)
    if lang == "zh":
        return len(re.findall(r"[\u4e00-\u9fff]", text))
    return len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text))


def validate_reading_time(root, chapter_texts_by_lang, warnings):
    for lang in LANGS:
        for key, body in sorted(chapter_texts_by_lang.get(lang, {}).items()):
            units = measured_reading_units(lang, body)
            minutes = units / READING_SPEED[lang]
            tier = "math" if key.startswith("math/") else "non-math"
            ceiling = READING_TIME_CEILINGS_MIN[tier]
            if minutes <= ceiling:
                continue
            path = root / "src" / lang / key
            if lang == "zh":
                unit_receipt = f"{units} chars ÷ {READING_SPEED[lang]}"
            else:
                unit_receipt = f"{units} words ÷ {READING_SPEED[lang]}"
            warnings.append(
                f"{path}:1: measured reading time {minutes:.1f} min exceeds the "
                f"{ceiling:.0f}-minute {tier} SC-008 tier ceiling ({unit_receipt}) "
                "→ fix: tighten the chapter to read within its SC-008 tier ceiling, or cite the "
                "recorded one-time SC-008 re-baseline before the SC-030 pilot (a single formal "
                "re-baseline may be recorded; thresholds are frozen afterward)"
            )


def summary_listed_targets(root):
    summary_path = root / "src" / "SUMMARY.md"
    listed = set()
    if not summary_path.exists():
        return listed
    src_dir = (root / "src").resolve()
    for match in re.finditer(
        r"(?m)^\s*[-*]\s+\[[^\]]+\]\(([^)]+)\)",
        summary_path.read_text(encoding="utf-8"),
    ):
        target = match.group(1).strip().split("#", 1)[0]
        if not target or "://" in target:
            continue
        resolved = (summary_path.parent / target).resolve()
        try:
            listed.add(resolved.relative_to(src_dir).as_posix())
        except ValueError:
            continue
    return listed


def validate_unlisted_markdown(root, errors):
    src_dir = root / "src"
    # mdBook renders the default 404.md independently of the table of contents.
    allowed = {"SUMMARY.md", "README.md", "404.md"} | summary_listed_targets(root)
    for md_path in sorted(src_dir.rglob("*.md")):
        rel = md_path.relative_to(src_dir).as_posix()
        if rel in allowed:
            continue
        errors.append(
            f"{md_path}:1: unlisted markdown file (not in SUMMARY.md) "
            "→ fix: list it in SUMMARY.md or delete it "
            "(orphan-recurrence guard; the 18 stubs were deleted 2026-12-25)"
        )


def parse_summary_part_titles(root):
    summary_path = root / "src" / "SUMMARY.md"
    if not summary_path.exists():
        return []
    parts = []
    for lineno, line in enumerate(summary_path.read_text(encoding="utf-8").splitlines(), 1):
        match = re.match(r"^#\s+(.+?)\s*$", line)
        if not match:
            continue
        title = match.group(1)
        if title == "Summary":
            continue
        if title.startswith("中文 · "):
            lang = "zh"
        elif title.startswith("English · "):
            lang = "en"
        else:
            lang = None
        parts.append((lang, title, lineno))
    return parts


def part_label_suffix(label):
    return label.split("·")[-1].strip()


def validate_part_labels(root, errors, warnings):
    summary_path = root / "src" / "SUMMARY.md"
    parts = parse_summary_part_titles(root)
    seen = {}
    for lang, title, lineno in parts:
        if lang is None:
            continue
        if title in seen:
            errors.append(
                f"{summary_path}:{lineno}: duplicate Part label '{title}' in the {lang} Part set "
                f"(first used at line {seen[title]}) "
                "→ fix: give each Part Title a unique display label"
            )
        else:
            seen[title] = lineno

    zh_titles = [title for lang, title, _ in parts if lang == "zh"]
    if any("生活" in title for title in zh_titles) and any("人生" in title for title in zh_titles):
        pair_line = next(lineno for _, title, lineno in parts if "生活" in title)
        warnings.append(
            f"{summary_path}:{pair_line}: zh Part labels contain the 生活/人生 near-collision pair "
            "(craft vs life) "
            "→ fix: use the R1 labels (实践·Practice; tasks.md T237)"
        )

    readme_path = root / "src" / "README.md"
    if readme_path.exists():
        readme_text = readme_path.read_text(encoding="utf-8")
        for lang in LANGS:
            for path_id in PATHS:
                suffix = part_label_suffix(PART_LABELS[lang][path_id])
                if suffix not in readme_text:
                    errors.append(
                        f"{readme_path}:1: README is missing the canonical path label '{suffix}' "
                        f"(Part label '{PART_LABELS[lang][path_id]}') "
                        f"→ fix: label the {lang}/{path_id} path with '{suffix}' to match PART_LABELS"
                    )

    labeled_files = (
        (root / "src" / "README.md", None),
        (root / "src" / "zh" / "introduction.md", "zh"),
        (root / "src" / "en" / "introduction.md", "en"),
        (root / "src" / "zh" / "learning_path.md", "zh"),
        (root / "src" / "en" / "learning_path.md", "en"),
    )
    for md_file, file_lang in labeled_files:
        if not md_file.exists():
            continue
        text = md_file.read_text(encoding="utf-8")
        for match in re.finditer(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)", text):
            link_text = match.group(1).strip()
            target = match.group(2)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (md_file.parent / clean).resolve()
            try:
                rel = resolved.relative_to((root / "src").resolve())
            except ValueError:
                continue
            rel_parts = rel.parts
            if len(rel_parts) < 2 or rel_parts[1] not in PATHS:
                continue
            if rel_parts[0] in LANGS:
                lang, path_id = rel_parts[0], rel_parts[1]
            elif file_lang:
                lang, path_id = file_lang, rel_parts[1]
            else:
                continue
            suffix = part_label_suffix(PART_LABELS[lang][path_id])
            if lang == "zh":
                label_like = bool(re.search(r"路径\s*$", link_text)) and len(link_text) <= 12
            else:
                label_like = (
                    bool(re.search(r"\bPath\s*$", link_text, re.IGNORECASE))
                    and len(link_text.split()) <= 5
                )
            if label_like and suffix not in link_text:
                line_no = text.count("\n", 0, match.start()) + 1
                errors.append(
                    f"{md_file}:{line_no}: path link label '{link_text}' does not match the canonical "
                    f"label for {lang}/{path_id} ('{suffix}') "
                    f"→ fix: use the canonical Part label '{PART_LABELS[lang][path_id]}'"
                )


def h2_sections(body):
    sections = []
    headings = list(re.finditer(r"(?m)^##\s+(.+?)\s*$", body))
    for index, match in enumerate(headings):
        start = match.start()
        end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        sections.append((match.group(1), start, end))
    return sections


def h3_subsections(section_body):
    subsections = []
    headings = list(re.finditer(r"(?m)^###\s+(.+?)\s*$", section_body))
    for index, match in enumerate(headings):
        start = match.start()
        end = headings[index + 1].start() if index + 1 < len(headings) else len(section_body)
        subsections.append((match.group(1), start, end))
    return subsections


def body_line_number(body, offset):
    return body.count("\n", 0, offset) + 1


def first_prose_line(section_text):
    for line in section_text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "|", "<")):
            continue
        stripped = re.sub(r"^[-*>]\s*", "", stripped)
        stripped = re.sub(r"\*\*([^*]+)\*\*", r"\1", stripped)
        return stripped
    return ""


def first_sentence_of(line, zh):
    terminator = r"[。！？!?]" if zh else r"[.!?]"
    match = re.search(terminator, line)
    sentence = line[: match.end()] if match else line
    return sentence


def validate_pyramid_advisories(root, chapter_texts_by_lang, warnings, verbose=False):
    counts = {"apex-preview": 0, "heading-claim": 0, "first-sentence": 0}
    for lang in LANGS:
        zh = lang == "zh"
        apex_term = "你会学到什么" if zh else "What You Will Learn"
        core_term = "核心概念" if zh else "Core Concept"
        argument_terms = ("历史脉络", "仁言曰", "小结") if zh else ("Historical Context", "Author", "Summary")
        promise_re = ZH_APEX_PROMISE_RE if zh else EN_APEX_PROMISE_RE
        topic_markers_re = ZH_TOPIC_MARKERS_RE if zh else EN_TOPIC_MARKERS_RE
        opener_re = ZH_SUSPICIOUS_OPENER_RE if zh else EN_SUSPICIOUS_OPENER_RE
        for key, body in sorted(chapter_texts_by_lang.get(lang, {}).items()):
            path = root / "src" / lang / key
            sections = h2_sections(body)

            apex = next((s for s in sections if apex_term.lower() in s[0].lower()), None)
            if apex is not None and not promise_re.search(body[apex[1]:apex[2]]):
                counts["apex-preview"] += 1
                warnings.append(
                    f"{path}:{body_line_number(body, apex[1])}: pyramid advisory (apex-preview): "
                    f"the '{apex[0]}' section needs a concrete task or capability promise "
                    "(读完你能 / 你将能够 / 重新推导出 / you will be able to / re-derive) "
                    "→ fix: open the section with a concrete capability promise per FR-021(d) "
                    "and docs/style-guide.md"
                )

            core = next((s for s in sections if core_term.lower() in s[0].lower()), None)
            argument_sections = [
                s for s in sections if any(term.lower() in s[0].lower() for term in argument_terms)
            ]
            if core is not None:
                core_body = body[core[1]:core[2]]
                for h3_title, h3_start, _ in h3_subsections(core_body):
                    clean = re.sub(r"[`*$]", "", h3_title).strip()
                    if zh:
                        bare = len(clean) <= 6 and not topic_markers_re.search(clean)
                    else:
                        bare = len(clean.split()) <= 4 and not topic_markers_re.search(clean)
                    if not bare:
                        continue
                    counts["heading-claim"] += 1
                    warnings.append(
                        f"{path}:{body_line_number(body, core[1] + h3_start)}: "
                        "pyramid advisory (heading-claim): "
                        f"H3 heading '{h3_title}' reads as a bare topic label, not a claim "
                        "→ fix: rewrite the heading as a claim per FR-021(d) and docs/style-guide.md"
                    )
                    break
                argument_sections.extend(
                    (f"{core[0]} › {title}", core[1] + start, core[1] + end)
                    for title, start, end in h3_subsections(core_body)
                )

            for title, start, end in argument_sections:
                line = first_prose_line(body[start:end])
                sentence = first_sentence_of(line, zh)
                if not sentence:
                    continue
                suspicious = bool(opener_re.match(sentence)) or sentence.endswith(("？", "?"))
                if not suspicious:
                    continue
                counts["first-sentence"] += 1
                warnings.append(
                    f"{path}:{body_line_number(body, start)}: "
                    f"pyramid advisory (first-sentence): '{title}' opens with a suspicious first "
                    f"sentence ('{sentence[:24]}…': transition/question opener) "
                    "→ fix: open with the section's own claim sentence per FR-021(d) "
                    "and docs/style-guide.md"
                )
                break
    if verbose:
        print(
            "INFO: pyramid advisory counts: "
            f"apex-preview {counts['apex-preview']} chapters, "
            f"heading-claim {counts['heading-claim']} chapters, "
            f"first-sentence {counts['first-sentence']} chapters"
        )


def _decade_direction(first, second):
    if first <= 0 or second <= 0:
        return None
    magnitude = abs(math.log10(second / first))
    if not (ZERO_SKIP_DECADE_LO <= magnitude <= ZERO_SKIP_DECADE_HI):
        return None
    return "up" if second > first else "down"


def _prompt_pattern(lang):
    discovery_marker = "停下来想一想" if lang == "zh" else "Stop and Think"
    return re.compile(
        rf"^ {{0,3}}>[ \t]*\*\*{re.escape(discovery_marker)}\*\*[：: \t　]*[^\s：:]",
        re.MULTILINE | re.IGNORECASE,
    )


def _blank_fences(text):
    """Mask examples and comments without changing diagnostic offsets."""
    def blank(match):
        return re.sub(r"[^\n]", " ", match[0])

    return re.sub(
        r"<!--.*?(?:-->|\Z)|^ {0,3}(?P<run>(?P<char>[`~])(?P=char){2,})[^\n]*(?:\n|\Z)"
        r".*?(?:^ {0,3}(?P=run)(?P=char)*[ \t]*$|\Z)",
        blank, text, flags=re.M | re.S,
    )


class DiscoveryMarkup(HTMLParser):
    """Check structural visibility in the built chapter, independent of Markdown."""
    VOID = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self, lang):
        super().__init__()
        self.labels = (("停下来想一想", "你刚才发现了什么") if lang == "zh"
                       else ("Stop and Think", "What did you just discover?"))
        self.stack = []
        self.events = []
        self.pending = False
        self.incomplete = False

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        attr = dict(attrs)
        hidden = (tag in {"code", "pre", "script", "style", "template", "details"}
                  or "hidden" in attr or attr.get("aria-hidden") == "true"
                  or re.search(r"(?:display\s*:\s*none|visibility\s*:\s*hidden)",
                               attr.get("style") or "", re.I))
        self.stack.append((tag, hidden))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                if self.pending and tag in {"p", "main"}:
                    self.incomplete = True
                del self.stack[i:]
                return

    def handle_data(self, data):
        label = data.strip()
        if not self.pending and label not in self.labels:
            return
        if any(hidden for _, hidden in self.stack):
            return
        tags = [tag for tag, _ in self.stack]
        if "main" not in tags or "p" not in tags:
            return
        if tags[-1] == "strong" and label in self.labels:
            question = label == self.labels[0]
            if question == ("blockquote" in tags):
                self.incomplete |= self.pending
                self.events.append("Q" if question else "A")
                self.pending = True
        elif self.pending and re.search(r"\w", data):
            self.pending = False

    def valid(self, expected=None):
        return (not self.pending and not self.incomplete
                and (expected is None or len(self.events) == 2 * expected)
                and bool(re.fullmatch(r"(QA){2,}", "".join(self.events))))


def _has_decade_sequence(numbers):
    chains = []
    for index, value in enumerate(numbers):
        for tail_value, tail_index, length, direction in chains:
            if index - tail_index > ZERO_SKIP_SEQ_MAX_GAP:
                continue
            step = _decade_direction(tail_value, value)
            if step is None or (direction is not None and step != direction):
                continue
            chains.append((value, index, length + 1, step))
        chains.append((value, index, 1, None))
        if any(length >= 3 for _, _, length, _ in chains):
            return True
    return False


def _has_numeric_antecedent(text):
    numbers = [
        float(token.replace(",", ""))
        for token in ZERO_SKIP_NUMBER_RE.findall(text)
    ]
    if _has_decade_sequence(numbers):
        return True
    return len(ZERO_SKIP_ARITH_OP_RE.findall(text)) >= 2


def _innermost_section_start(body, offset):
    for _, start, end in h2_sections(body):
        if start <= offset < end:
            h3_start = next(
                (
                    start + subsection_start
                    for title, subsection_start, subsection_end in h3_subsections(body[start:end])
                    if start + subsection_start <= offset < start + subsection_end
                ),
                start,
            )
            return h3_start
    return 0


def _self_check_answer_units(body):
    match = re.search(
        r"(?m)^##\s+.*(?:自己重新发明|Reinvent It Yourself)", body, re.IGNORECASE
    )
    if not match:
        return []
    next_heading = re.search(r"(?m)^##\s+", body[match.end():])
    end = match.end() + next_heading.start() if next_heading else len(body)
    section = body[match.start():end]
    units = [
        (match.start() + unit.start(), FENCE_RE.sub("", unit.group(0)))
        for unit in re.finditer(
            r"<details.*?</details>", section, re.DOTALL | re.IGNORECASE
        )
    ]
    if not units:
        units = [(match.start(), FENCE_RE.sub("", section))]
    return units


def validate_zero_skip_advisories(root, chapter_texts_by_lang, warnings, verbose=False):
    counts = {"numeric-first": 0, "self-check-digit": 0}
    for lang in LANGS:
        derivation_re = (
            ZERO_SKIP_ZH_DERIVATION_RE if lang == "zh" else ZERO_SKIP_EN_DERIVATION_RE
        )
        for key, body in sorted(chapter_texts_by_lang.get(lang, {}).items()):
            if not key.startswith("math/"):
                continue
            path = root / "src" / lang / key
            start_line = body_start_line(path)
            searchable = _blank_fences(body)
            for formula in re.finditer(r"\$\$.*?\$\$", searchable, re.DOTALL):
                if not ZERO_SKIP_DISPLAY_NOTATION_RE.search(formula.group(0)):
                    continue
                section_start = _innermost_section_start(searchable, formula.start())
                antecedent = searchable[section_start:formula.start()]
                if _has_numeric_antecedent(antecedent):
                    continue
                counts["numeric-first"] += 1
                line = start_line + body.count("\n", 0, formula.start())
                warnings.append(
                    f"{path}:{line}: zero-skip advisory (numeric-first): display formula uses "
                    "lim/Σ/derivative/integral notation but no numeric antecedent precedes it in "
                    "this section → fix: work the chain on real numbers first (a 3+ element "
                    "~10× convergence sequence, or written-out digit arithmetic) before this "
                    "symbolic form, per FR-016 numeric-first"
                )
            for unit_start, unit_text in _self_check_answer_units(body):
                if not derivation_re.search(unit_text) or re.search(r"\d", unit_text):
                    continue
                counts["self-check-digit"] += 1
                line = start_line + body.count("\n", 0, unit_start)
                warnings.append(
                    f"{path}:{line}: zero-skip advisory (self-check-digit): self-check answer uses "
                    "a derivation verb (推导/求导/积分/极限 / derive/differentiate/integrate/limit) "
                    "but contains no digit → fix: add a from-numbers chain re-walk with real "
                    "digits to the self-check answer, per FR-016 chain re-walk"
                )
    if verbose:
        print(
            "INFO: zero-skip advisory counts: "
            f"numeric-first {counts['numeric-first']} formulas, "
            f"self-check-digit {counts['self-check-digit']} answers"
        )


def build_zh_model_names(root):
    mental_models = root / "src" / "zh" / "mental_models.md"
    if not mental_models.exists():
        return None
    text = mental_models.read_text(encoding="utf-8")
    names = dict(ZH_MODEL_NAME_RE.findall(text))
    # A reader-facing title can carry the stable ID in mdBook's heading syntax.
    for title, model in re.findall(r"(?m)^### ([^{}\n]+?) \{#([a-z0-9-]+)-[^a-z0-9\s}][^}\n]*\}$", text):
        names[model] = title
    return names or None


def validate_model_anchors(root, chapter_metas_by_lang_path, chapter_texts_by_lang, warnings, verbose=False):
    zh_names = build_zh_model_names(root)
    if verbose:
        if zh_names:
            print(
                "INFO: model-tag linkage: zh-name map built from src/zh/mental_models.md "
                f"({len(zh_names)} entries)"
            )
        else:
            print("INFO: model-tag linkage: zh-name map unavailable; falling back to ID-only matching")
    for (lang, path_id), metas in sorted(chapter_metas_by_lang_path.items()):
        for filename, meta in sorted(metas.items()):
            body = chapter_texts_by_lang.get(lang, {}).get(f"{path_id}/{filename}", "")
            if not body:
                continue
            for tag in meta.get("models") or []:
                candidates = [tag, tag.replace("-", " "), tag.replace("-", "_")]
                zh_name = zh_names.get(tag) if zh_names else None
                if zh_name:
                    candidates.append(zh_name)
                anchored = any(
                    candidate.lower().replace("-", " ") in body.lower().replace("-", " ") if candidate.isascii() else candidate in body
                    for candidate in candidates
                )
                if anchored:
                    continue
                warnings.append(
                    f"{root / 'src' / lang / path_id / filename}:1: "
                    f"model tag '{tag}' has no anchor in the body "
                    "→ fix: teach it (introduce the term + a Feynman plain-language restatement) "
                    "or untag — editorial pass T239; never auto-edit"
                )


def validate_freshness(root, errors):
    spec_path = root / "docs" / "specs" / "001-general-knowledge" / "spec.md"
    if not spec_path.exists():
        errors.append(
            f"{spec_path}:1: freshness guard cannot run: spec.md is missing "
            "→ fix: restore docs/specs/001-general-knowledge/spec.md (sole authority)"
        )
        return
    match = SPEC_UPDATED_RE.search(spec_path.read_text(encoding="utf-8"))
    if not match:
        errors.append(
            f"{spec_path}:1: freshness guard cannot run: no '**Updated**: YYYY-MM-DD' header line "
            "→ fix: restore the spec header's '**Updated**:' date"
        )
        return
    spec_date = match.group(1)
    for rel in FRESHNESS_CARRIERS:
        carrier = root / rel
        if not carrier.exists():
            errors.append(
                f"{carrier}:1: freshness carrier is missing (spec Updated: {spec_date}) "
                "→ fix: re-sync the document with the spec or refresh its stamp after a real sync"
            )
            continue
        text = carrier.read_text(encoding="utf-8")
        stamps = list(STAMP_RE.finditer(text))
        if not stamps:
            errors.append(
                f"{carrier}:1: missing 'synced-to-spec:' stamp (spec Updated: {spec_date}) "
                "→ fix: re-sync the document with the spec and add its stamp"
            )
            continue
        for stamp in stamps:
            stamp_line = text.count("\n", 0, stamp.start()) + 1
            if stamp.group(1) != spec_date:
                errors.append(
                    f"{carrier}:{stamp_line}: 'synced-to-spec: {stamp.group(1)}' does not match the spec "
                    f"(Updated: {spec_date}) "
                    "→ fix: re-sync the document with the spec and refresh its stamp after a real sync"
                )


def validate_reader_links(book_dir, pages, errors):
    """Check fragments after mdBook has assigned its actual heading IDs."""
    ids = {path: set(re.findall(r' id="([^"]+)"', text)) for path, text in pages.items()}
    for path, text in pages.items():
        rel = path.relative_to(book_dir)
        missing = rel.as_posix() == "404.html"
        if not missing and rel.as_posix() != "index.html" and rel.parts[0] not in LANGS:
            continue
        body = text.partition("<main>")[2].partition("</main>")[0]
        if re.fullmatch(r"\d{2}-.+\.html", path.name) and 'class="chapter-sources"' not in body:
            errors.append(f"{path}: missing published sources → fix: check frontmatter rendering")
        links = re.findall(r'<a [^>]*href="([^"]+)"', body)
        if missing:
            recovery = {f"{lang}/{page}.html" for lang in LANGS for page in ("introduction", "learning_path")}
            for url in sorted(recovery.difference(links)):
                errors.append(f"{path}: missing recovery link {url} → fix: link both languages from 404.md")
        for href in links:
            link = urlsplit(href)
            if link.scheme or link.netloc:
                continue
            # A bare #fragment on the 404 page resolves against <base>, the book home.
            dest = book_dir / "index.html" if missing else path
            if link.path:
                dest = (path.parent / unquote(link.path)).resolve()
            if dest.suffix != ".html":
                continue
            if dest not in ids:
                errors.append(f"{path}: missing reader page {href} → fix: link the current page")
            elif link.fragment and unquote(link.fragment) not in ids[dest]:
                errors.append(f"{path}: broken section link {href} → fix: use the rendered heading ID")


def validate_html(root, book_dir, image_targets, errors, warnings):
    if not book_dir.exists():
        errors.append(f"{book_dir}: book directory not found; run `mdbook build` first")
        return
    from legacy import expected_pages
    aliases, _, _ = expected_pages(book_dir)
    for old, expected in aliases.items():
        saved = book_dir / old
        if not saved.is_file() or saved.read_text(encoding="utf-8") != expected:
            errors.append(f"{saved}: missing or incorrect legacy page")
    html_files = sorted(p for p in book_dir.rglob("*.html")
                        if p.relative_to(book_dir).as_posix() not in aliases)
    if not html_files:
        errors.append(f"{book_dir}: no built HTML files found; run `mdbook build` first")
        return

    for source in (root / "src").glob("*/*/[0-9][0-9]-*.md"):
        rel = source.relative_to(root / "src")
        built = book_dir / rel.with_suffix(".html")
        if rel.parts[0] in LANGS and rel.parts[1] in PATHS and not built.is_file():
            errors.append(f"{built}: missing built chapter → fix: check SUMMARY.md and rebuild")

    katex_seen = False
    html_texts = []
    for html_path in html_files:
        html = html_path.read_text(encoding="utf-8", errors="replace")
        html_texts.append(html)
        if "class=\"katex" in html or "class='katex" in html:
            katex_seen = True
        for tag_match in re.finditer(r"<(?:script|link)\b[^>]*>", html, re.IGNORECASE):
            tag = tag_match.group(0)
            if not re.search(r"\b(?:src|href)=['\"]https?://", tag, re.IGNORECASE):
                continue
            if re.match(r"<link\b", tag, re.IGNORECASE) and re.search(
                r"\brel=['\"](?:canonical|alternate)['\"]", tag, re.IGNORECASE
            ):
                continue
            if re.match(r"<script\b", tag, re.IGNORECASE) and re.search(
                r"\bsrc=['\"]https://www\.googletagmanager\.com/gtag/js\?id=G-JBDQHSMGWL['\"]",
                tag,
                re.IGNORECASE,
            ):
                continue
            errors.append(f"{html_path}: external script/link/CDN reference found")
            break
        if "mathjax" in html.lower():
            errors.append(f"{html_path}: MathJax reference found")
        if VISIBLE_FRONTMATTER_RE.search(html) or any(
            pattern.search(html) for pattern in VISIBLE_YAML_FIELD_RES
        ):
            errors.append(
                f"{html_path}: visible YAML frontmatter leaked into built HTML"
            )
        if re.search(
            r'(?:href|content)=[\'"]https://savechina\.github\.io/hello-world/[^\'"]+\.md[\'"]',
            html,
        ):
            errors.append(
                f"{html_path}: canonical/Open Graph URL still points to a .md source path"
            )
        rel = html_path.relative_to(book_dir)
        if (len(rel.parts) == 3 and rel.parts[0] in LANGS and rel.parts[1] in PATHS
                and re.match(r"^\d{2}-", rel.name) and (root / "src" / rel.with_suffix(".md")).is_file()):
            rendered = DiscoveryMarkup(rel.parts[0])
            rendered.feed(html)
            rendered.close()
            source = (root / "src" / rel.with_suffix(".md")).read_text(encoding="utf-8")
            expected = len(_prompt_pattern(rel.parts[0]).findall(_blank_fences(source)))
            if not rendered.valid(expected):
                errors.append(f"{html_path}: missing or unmatched rendered discovery blocks "
                              f"→ fix: render all {expected} pairs with visible text after each label")
        if not LANGUAGE_NAV_STYLE_RE.search(html):
            errors.append(
                f"{html_path}: built HTML does not link the language navigation stylesheet"
            )
        if rel.name != "toc.html":
            if not LANGUAGE_NAV_CORE_RE.search(html):
                errors.append(
                    f"{html_path}: built HTML does not link the language navigation core script"
                )
            if not LANGUAGE_NAV_SCRIPT_RE.search(html):
                errors.append(
                    f"{html_path}: built HTML does not link the language navigation script"
                )
        if rel.parts and rel.parts[0] == "en":
            if not re.search(r"<html\b[^>]*\blang=['\"]en['\"]", html, re.IGNORECASE):
                errors.append(f"{html_path}: English page must set <html lang=\"en\">")
            if not re.search(r'<meta\s+property=["\']og:locale["\']\s+content=["\']en_US["\']', html):
                errors.append(f"{html_path}: English page must set og:locale en_US")
        cleaned = re.sub(r"<script\b.*?</script>", "", html, flags=re.DOTALL | re.IGNORECASE)
        cleaned = re.sub(r"<style\b.*?</style>", "", cleaned, flags=re.DOTALL | re.IGNORECASE)
        if re.search(r"\$[^$\n]{1,200}\$", cleaned):
            errors.append(f"{html_path}: raw $...$ formula delimiter left in built HTML")
    validate_reader_links(book_dir.resolve(), dict(zip((p.resolve() for p in html_files), html_texts)), errors)
    if not katex_seen:
        errors.append(f"{book_dir}: no pre-rendered KaTeX markup found in built HTML")

    theme_source = root / "assets" / "css" / "reader-theme.css"
    if not theme_source.exists():
        errors.append(f"{theme_source}: missing custom reader theme stylesheet")
    if not any(READER_THEME_LINK_RE.search(html) for html in html_texts):
        errors.append(
            f"{book_dir}: reader theme stylesheet is not linked in built HTML"
        )

    page_toc_style = root / "theme" / "pagetoc.css"
    if not page_toc_style.exists():
        errors.append(f"{page_toc_style}: missing page TOC stylesheet")
    if not any(PAGE_TOC_STYLE_RE.search(html) for html in html_texts):
        errors.append(f"{book_dir}: page TOC stylesheet is not linked in built HTML")

    page_toc_source = root / "theme" / "pagetoc.js"
    if not page_toc_source.exists():
        errors.append(f"{page_toc_source}: missing page TOC script")
    if not any(PAGE_TOC_SCRIPT_RE.search(html) for html in html_texts):
        errors.append(f"{book_dir}: page TOC script is not linked in built HTML")

    language_nav_assets = (
        root / "assets" / "js" / "language-nav-core.js",
        root / "assets" / "js" / "lang-switch.js",
        root / "assets" / "css" / "lang-switch.css",
    )
    for asset_path in language_nav_assets:
        if not asset_path.exists():
            errors.append(f"{asset_path}: missing language navigation asset")

    for lang in LANGS:
        built_home = book_dir / lang / "introduction.html"
        if not built_home.exists():
            errors.append(
                f"{built_home}: missing built language home for '{lang}'"
            )

    katex_css = root / "assets" / "css" / "katex.min.css"
    if katex_css.exists():
        font_refs = sorted(
            set(re.findall(r"url\(['\"]?fonts/([^'\")]+)", katex_css.read_text(encoding="utf-8")))
        )
        for font_ref in font_refs:
            built_font = book_dir / "assets" / "css" / "fonts" / font_ref
            if not built_font.exists():
                errors.append(f"{built_font}: missing KaTeX font asset")

    for image_rel in sorted(image_targets):
        source_image = (root / "src" / image_rel).resolve()
        if not source_image.exists():
            continue
        built_image = book_dir / image_rel
        if not built_image.exists():
            errors.append(f"{built_image}: referenced image was not copied into built book")

    mermaid_source = any(
        "```mermaid" in path.read_text(encoding="utf-8")
        for path in (root / "src").rglob("*.md")
    )
    if mermaid_source:
        mermaid_runtime = root / "src" / "assets" / "js" / "mermaid.min.js"
        mermaid_init = root / "assets" / "js" / "mermaid-init.js"
        for asset_path in (mermaid_runtime, mermaid_init):
            if not asset_path.exists():
                errors.append(f"{asset_path}: missing local Mermaid asset")
        built_runtime = book_dir / "assets" / "js" / "mermaid.min.js"
        if not built_runtime.exists():
            errors.append(f"{built_runtime}: local Mermaid runtime was not copied into built book")
        if not any(re.search(r"mermaid-init[^\"']*\.js", html) for html in html_texts):
            errors.append(f"{book_dir}: built HTML does not link the local Mermaid init script")

    not_found = book_dir / "404.html"
    if not not_found.exists():
        errors.append(f"{not_found}: missing built 404 page")
    else:
        not_found_html = not_found.read_text(encoding="utf-8", errors="replace")
        if not re.search(r'<base\s+href=["\']/hello-world/["\']', not_found_html):
            errors.append(
                f"{not_found}: 404 base must be '/hello-world/' "
                "(check [output.html] site-url in book.toml)"
            )


def build_parser():
    parser = argparse.ArgumentParser(
        description="Validate the Hello World bilingual six-path book.",
        epilog=(
            "Exit codes: 0 = ok (warnings are advisory); 1 = findings (validation errors); "
            "2 = crash (unexpected exception, missing dependency, or unloadable schema)."
        ),
    )
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parents[1]),
        help="repository root containing src/, assets/, and docs/specs/001-general-knowledge/contracts/",
    )
    parser.add_argument(
        "--book-dir",
        default=None,
        help="built mdBook HTML directory (default: <root>/book)",
    )
    parser.add_argument(
        "--skip-html",
        action="store_true",
        help="skip built-HTML checks (no book/ directory required)",
    )
    parser.add_argument(
        "--public", action="store_true",
        help="validate a promoted book without the private editorial documents",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="print INFO metrics and the full crash traceback",
    )
    return parser


def run(args):
    root = Path(args.root).resolve()
    book_dir = Path(args.book_dir).resolve() if args.book_dir else root / "book"
    schemas_dir = root / "docs" / "specs" / "001-general-knowledge" / "contracts"
    errors = []
    warnings = []

    try:
        schemas = {
            "chapter": json.loads((schemas_dir / "chapter-frontmatter.schema.json").read_text(encoding="utf-8")),
            "graph": json.loads((schemas_dir / "graph.schema.json").read_text(encoding="utf-8")),
            "frontier": json.loads((schemas_dir / "frontier-frontmatter.schema.json").read_text(encoding="utf-8")),
        }
    except Exception as exc:
        print(f"ERROR: cannot load validation schemas: {exc}", file=sys.stderr)
        return 2

    all_graphs = {}
    for lang in LANGS:
        for path_id in PATHS:
            graph_path = root / "src" / lang / path_id / "graph.json"
            if graph_path.exists():
                try:
                    all_graphs[(lang, path_id)] = json.loads(graph_path.read_text(encoding="utf-8"))
                except json.JSONDecodeError:
                    pass

    chapter_metas_by_lang_path = {}
    chapter_texts_by_lang = {lang: {} for lang in LANGS}
    image_targets = set()
    for lang in LANGS:
        for path_id in PATHS:
            path_dir = root / "src" / lang / path_id
            if not path_dir.exists():
                errors.append(f"{path_dir}: missing path directory")
                continue
            expected = ALL_CHAPTERS[path_id]
            for chapter in expected:
                if not (path_dir / chapter).exists():
                    errors.append(f"{path_dir / chapter}: missing expected chapter")
            actual = sorted(p.name for p in path_dir.glob("[0-9][0-9]-*.md"))
            for extra in sorted(set(actual) - set(expected)):
                errors.append(f"{path_dir / extra}: unexpected chapter file")
            chapter_metas = {}
            chapter_texts = {}
            for path in sorted(path_dir.glob("[0-9][0-9]-*.md")):
                meta, body = check_chapter(root, path, lang, path_id, schemas, errors, warnings)
                chapter_texts[path.name] = body
                chapter_texts_by_lang[lang][f"{path_id}/{path.name}"] = body
                if meta is not None:
                    meta["_filename"] = path.name
                    chapter_metas[path.name] = meta
                for image in collect_image_targets(path, body):
                    resolved = (path.parent / image).resolve()
                    try:
                        image_targets.add(str(resolved.relative_to((root / "src").resolve())))
                    except ValueError:
                        errors.append(f"{path}: image target escapes src/: {image}")
            chapter_metas_by_lang_path[(lang, path_id)] = chapter_metas

            graph_path = path_dir / "graph.json"
            if graph_path.exists():
                validate_graph(root, graph_path, path_id, lang, chapter_metas, schemas, all_graphs, errors)
                validate_path_mermaid(root, lang, path_id, all_graphs.get((lang, path_id)), errors,
                                      all_graphs, chapter_metas, chapter_texts)
            else:
                errors.append(f"{graph_path}: missing graph.json")

            frontier_path = path_dir / "frontier.md"
            if frontier_path.exists():
                validate_frontier(frontier_path, path_id, lang, schemas, errors)
            else:
                errors.append(f"{frontier_path}: missing frontier.md")

            mermaid_timeline = any(
                "```mermaid" in body and "timeline" in body for body in chapter_texts.values()
            )
            if not mermaid_timeline:
                errors.append(f"{path_dir}: path needs at least one Mermaid timeline")

    validate_parity(root, chapter_metas_by_lang_path, all_graphs, errors)

    for lang in LANGS:
        all_metas = {
            path_id: chapter_metas_by_lang_path.get((lang, path_id), {})
            for path_id in PATHS
        }
        validate_support(root, lang, all_metas, errors)

    validate_support_parity(root, errors)
    validate_summary(root, errors)
    validate_readme(root, errors)
    validate_reader_pages(root, errors)
    validate_readability(chapter_texts_by_lang, warnings, errors, verbose=args.verbose)
    validate_reading_time(root, chapter_texts_by_lang, warnings)
    validate_unlisted_markdown(root, errors)
    validate_part_labels(root, errors, warnings)
    validate_pyramid_advisories(root, chapter_texts_by_lang, warnings, verbose=args.verbose)
    validate_zero_skip_advisories(root, chapter_texts_by_lang, warnings, verbose=args.verbose)
    validate_model_anchors(
        root, chapter_metas_by_lang_path, chapter_texts_by_lang, warnings, verbose=args.verbose
    )
    if args.public:
        if not (root / "release.json").is_file() or (root / "review").exists():
            errors.append("--public requires a prepared release without editorial files")
    else:
        validate_freshness(root, errors)

    if not args.skip_html:
        validate_html(root, book_dir, image_targets, errors, warnings)

    for warning in warnings:
        print(f"WARN: {warning}", file=sys.stderr)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAIL — {len(errors)} errors, {len(warnings)} warnings", file=sys.stderr)
        return 1
    if args.verbose:
        print(
            "INFO: bilingual six-path book validated "
            f"({sum(len(v) for v in chapter_texts_by_lang.values())} chapters, graphs, frontiers, "
            f"support pages, SUMMARY{', built HTML' if not args.skip_html else ''})"
        )
    print(f"OK — 0 errors, {len(warnings)} warnings (advisory)")
    return 0


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        return run(args)
    except Exception as exc:
        frames = traceback.extract_tb(exc.__traceback__)
        frame = frames[-1] if frames else None
        location = f"{frame.filename}:{frame.lineno}" if frame else "<unknown>"
        print(
            f"ERROR: validator crashed: {type(exc).__name__}: {exc} "
            f"(at {location}; rerun with --verbose for full trace)",
            file=sys.stderr,
        )
        if args.verbose:
            traceback.print_exc()
        return 2


if __name__ == "__main__":
    sys.exit(main())
