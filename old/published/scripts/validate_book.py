#!/usr/bin/env python3
import argparse
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

try:
    import yaml
    from jsonschema import Draft202012Validator
except ImportError as exc:
    print(
        "ERROR: missing validation dependency: "
        f"{exc}. Install with: python3 -m pip install pyyaml jsonschema",
        file=sys.stderr,
    )
    sys.exit(1)

EXPECTED_CHAPTERS = (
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

SUPPORT_PAGES = (
    "introduction.md",
    "learning_path.md",
    "mental_models.md",
    "values.md",
)

EXPECTED_SUMMARY_PARTS = (
    "中文 · 开始阅读",
    "中文 · 数学路径",
)

EXPECTED_SUMMARY_LINKS = (
    "README.md",
    *(f"zh/{page}" for page in SUPPORT_PAGES),
    *(f"zh/math/{chapter}" for chapter in EXPECTED_CHAPTERS),
    "zh/math/frontier.md",
)

CANONICAL_VALUES = (
    "rationality",
    "integrity",
    "curiosity",
    "empathy",
    "critical-thinking",
    "long-termism",
    "prudence",
)

REQUIRED_HEADINGS = (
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

EVIDENCE_LABEL_RE = re.compile(r"(已确立的事实|科学理论|假说|被证伪的伪科学)")
CITATION_HINT_RE = re.compile(
    r"(来源|参考|References|[A-Z][a-z]+|《[^》]+》|(?:19|20)\d{2})"
)
DISCOVERY_BLOCK_RE = re.compile(r"停下来想一想")
ANCHOR_LINE_RE = re.compile(r"忘了.*重新走一遍")
MIN_DISCOVERY_BLOCKS = 2
INSIGHT_NAMING = "你刚才发现了什么"
THINKING_MOVES_FOOTER = "这一章你练的思考动作"
CURRICULUM_REFERENCE_RE = re.compile(
    r"(课标|教材对照|课程对照|人教版|北师大版|苏科版|苏教版|沪教版|中考|初三|考纲)"
)
DISPLAY_FORMULA_RE = re.compile(r"\$\$")
VOICE_WORD_RES = tuple(
    (word, re.compile(r"(?<![\u4e00-\u9fff])" + word + r"(?![\u4e00-\u9fff])"))
    for word in ("显然", "简单", "只需")
)
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
# Visible YAML frontmatter in built HTML: the leading "---" renders as <hr>
# and the fields as paragraph text. Patterns stay keyed on concrete field
# names to avoid false positives on ordinary prose.
VISIBLE_FRONTMATTER_RE = re.compile(
    r"<hr>\s*<(?:p|h2)\b[^>]*>\s*(?:<a\b[^>]*>)?\s*"
    r"(?:title|path|kind|as_of|lang|order|difficulty|prerequisites|"
    r"estimated_read_minutes|concepts|assessment_points|models|values|"
    r"self_check|misconceptions|sources|historical)\s*:",
    re.IGNORECASE,
)
VISIBLE_YAML_FIELD_RES = (
    re.compile(r"<p>\s*title\s*:", re.IGNORECASE),
    re.compile(r"<p>\s*path\s*:\s*math\b", re.IGNORECASE),
    re.compile(r"<p>\s*kind\s*:\s*frontier\b", re.IGNORECASE),
    re.compile(r"<p>\s*as_of\s*:", re.IGNORECASE),
)
READER_THEME_LINK_RE = re.compile(r"reader-theme[^\"']*\.css", re.IGNORECASE)
PAGE_TOC_SCRIPT_RE = re.compile(r"pagetoc[^\"']*\.js", re.IGNORECASE)
PAGE_TOC_STYLE_RE = re.compile(r"pagetoc[^\"']*\.css", re.IGNORECASE)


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


def parse_frontmatter(path, errors):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        errors.append(f"{path}: missing YAML frontmatter")
        return None, text
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        line = mark.line + 1 if mark else 1
        errors.append(f"{path}:{line}: invalid YAML frontmatter: {getattr(exc, 'problem', str(exc))}")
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


def evidence_label_near_source(body):
    sentences = extract_prose_sentences(body)
    for index, sentence in enumerate(sentences):
        if EVIDENCE_LABEL_RE.search(sentence):
            window = " ".join(sentences[index:index + 3])
            if CITATION_HINT_RE.search(window):
                return True
    return False


def check_chapter_body(path, meta, body, errors, warnings):
    lines = body.splitlines()
    first_nonempty = next((line.strip() for line in lines if line.strip()), "")
    h1_match = re.match(r"#\s+(.*)$", first_nonempty)
    title = meta.get("title")
    if (
        not h1_match
        or not isinstance(title, str)
        or h1_match.group(1).strip() != title.strip()
    ):
        errors.append(f"{path}: missing chapter H1 matching frontmatter title")
    h2_headings = [line.strip()[3:].strip() for line in lines if line.strip().startswith("## ")]
    for term in REQUIRED_HEADINGS:
        if not any(term in heading for heading in h2_headings):
            errors.append(f"{path}: missing required section heading containing '{term}'")
    if not EVIDENCE_LABEL_RE.search(body):
        errors.append(f"{path}: missing evidentiary label")
    elif not evidence_label_near_source(body):
        errors.append(
            f"{path}: evidentiary label is not near a source citation "
            "(label term must appear within 2 sentences of a source/year/author/book mention)"
        )
    discovery_blocks = len(DISCOVERY_BLOCK_RE.findall(body))
    if discovery_blocks < MIN_DISCOVERY_BLOCKS:
        errors.append(
            f"{path}: missing discovery block (停下来想一想): "
            f"need at least {MIN_DISCOVERY_BLOCKS}, found {discovery_blocks}"
        )
    if INSIGHT_NAMING not in body:
        errors.append(f"{path}: missing insight naming ({INSIGHT_NAMING})")
    if THINKING_MOVES_FOOTER not in body:
        errors.append(
            f"{path}: missing thinking-moves footer ({THINKING_MOVES_FOOTER})"
        )
    if DISPLAY_FORMULA_RE.search(body) and not ANCHOR_LINE_RE.search(body):
        warnings.append(
            f"{path}: chapter has display formulas but no anchor line "
            "(忘了…重新走一遍) tying them to a reconstruction scene"
        )
    if "来源" not in body and "References" not in body and "参考" not in body:
        errors.append(f"{path}: missing inline source reference")
    if "回忆一下" not in body and "复习一下" not in body and "回忆" not in body:
        errors.append(f"{path}: missing recall/review hook")
    closing_pattern = r"^##\s+.*(自己重新发明|Reinvent It Yourself)"
    if not re.search(closing_pattern, body, re.MULTILINE):
        errors.append(f"{path}: missing closing '自己重新发明' self-check heading")
    check_formula_delimiters(body, path, errors)
    check_links_and_images(path, body, errors)

    stripped = strip_code(body)
    for word, word_re in VOICE_WORD_RES:
        if word_re.search(stripped):
            warnings.append(f"{path}: voice warning: avoid '{word}'")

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


def check_chapter(root, path, schemas, errors, warnings):
    rel = path.relative_to(root)
    meta, body = parse_frontmatter(path, errors)
    if meta is None:
        return None, body
    validate_schema(meta, schemas["chapter"], path, errors)

    if meta.get("path") != "math":
        errors.append(f"{path}: path must be 'math'")
    if meta.get("lang") != "zh":
        errors.append(f"{path}: lang must be 'zh' for the Chinese slice")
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

    if meta.get("path") == "math" and meta.get("self_check") is not True:
        errors.append(f"{path}: math chapter must set self_check: true")

    for field in ("misconceptions", "sources", "concepts", "assessment_points", "models", "values"):
        value = meta.get(field)
        if not isinstance(value, list) or len(value) < 1:
            errors.append(f"{path}: frontmatter '{field}' must contain at least one item")

    check_chapter_body(path, meta, body, errors, warnings)

    if meta.get("order") == 5:
        if "阶段复习" not in body:
            errors.append(f"{path}: order 5 chapter must include a 阶段复习 section")
        if "<details" not in body:
            errors.append(f"{path}: stage review must include collapsible <details> content")
        if "补救" not in body and "回到" not in body and "前置" not in body:
            errors.append(f"{path}: stage review must include remediation routing")
    if meta.get("order") == 14:
        if "综合复习" not in body and "综合自测" not in body:
            errors.append(f"{path}: final chapter must include a comprehensive review/self-check")
        if "补救" not in body and "回到" not in body and "前置" not in body:
            errors.append(f"{path}: final chapter must include remediation routing")

    return meta, body


def validate_graph(root, graph_path, chapter_metas, chapter_texts, schemas, errors):
    try:
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{graph_path}:{exc.lineno}: invalid JSON: {exc.msg}")
        return
    validate_schema(graph, schemas["graph"], graph_path, errors)
    if graph.get("path") != "math":
        errors.append(f"{graph_path}: graph path must be 'math'")
    if graph.get("lang") != "zh":
        errors.append(f"{graph_path}: graph lang must be 'zh'")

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
                errors.append(f"{graph_path}: chapter {chapter_name} concept '{concept}' not found")
            elif node.get("type") != "concept":
                errors.append(f"{graph_path}: chapter {chapter_name} concept '{concept}' is not type concept")
        for assessment in chapter_meta.get("assessment_points") or []:
            node = by_id.get(assessment)
            if not node:
                errors.append(f"{graph_path}: chapter {chapter_name} assessment point '{assessment}' not found")
            elif node.get("type") != "assessment_point":
                errors.append(f"{graph_path}: chapter {chapter_name} assessment '{assessment}' is not type assessment_point")
        for model in chapter_meta.get("models") or []:
            node = by_id.get(model)
            if not node:
                errors.append(f"{graph_path}: chapter {chapter_name} mental model '{model}' not found")
            elif node.get("type") != "mental_model":
                errors.append(f"{graph_path}: chapter {chapter_name} model '{model}' is not type mental_model")

    adjacency = {}
    for index, edge in enumerate(graph.get("edges", []) if isinstance(graph, dict) else []):
        source = edge.get("source")
        target = edge.get("target")
        edge_type = edge.get("type")
        if source not in by_id:
            errors.append(f"{graph_path}: edge[{index}] source '{source}' not found")
        if target not in by_id:
            errors.append(f"{graph_path}: edge[{index}] target '{target}' not found")
        if edge_type == "cross_path":
            target_path = edge.get("target_path")
            if target_path == "math":
                if target not in by_id:
                    errors.append(f"{graph_path}: cross_path edge target '{target}' not found")
            else:
                errors.append(
                    f"{graph_path}: cross_path edge to '{target_path}' is outside the approved Chinese math slice"
                )
        if edge_type == "prerequisite" and source in by_id and target in by_id:
            adjacency.setdefault(source, []).append(target)

    color = {node_id: 0 for node_id in adjacency}
    for node_id in list(by_id):
        color.setdefault(node_id, 0)

    def visit(node_id, stack):
        color[node_id] = 1
        for neighbor in adjacency.get(node_id, []):
            if color.get(neighbor, 0) == 1:
                cycle = stack[stack.index(neighbor):] + [neighbor] if neighbor in stack else [node_id, neighbor]
                errors.append(f"{graph_path}: prerequisite cycle detected: {' -> '.join(cycle)}")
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


def validate_frontier(frontier_path, schemas, errors, warnings):
    meta, body = parse_frontmatter(frontier_path, errors)
    if meta is None:
        return
    validate_schema(meta, schemas["frontier"], frontier_path, errors)
    if meta.get("path") != "math":
        errors.append(f"{frontier_path}: frontier path must be 'math'")
    if meta.get("lang") != "zh":
        errors.append(f"{frontier_path}: frontier lang must be 'zh'")
    if meta.get("kind") != "frontier":
        errors.append(f"{frontier_path}: frontier kind must be 'frontier'")
    for heading in ("前沿学术问题", "行业与实践最新进展", "专家如何学习与判断", "来源"):
        if not re.search(rf"^##\s+.*{re.escape(heading)}", body, re.MULTILINE):
            errors.append(f"{frontier_path}: missing required frontier heading '{heading}'")
    question_headings = re.findall(r"^###\s+", body, re.MULTILINE)
    if not 2 <= len(question_headings) <= 3:
        errors.append(f"{frontier_path}: expected 2–3 frontier questions (### headings), found {len(question_headings)}")
    as_of = meta.get("as_of")
    if isinstance(as_of, str):
        try:
            as_of_date = datetime.strptime(as_of, "%Y-%m-%d").date()
        except ValueError:
            errors.append(f"{frontier_path}: as_of must be YYYY-MM-DD")
        else:
            if (date.today() - as_of_date).days > 365 and meta.get("historical") is not True:
                errors.append(f"{frontier_path}: frontier as_of is older than 12 months; refresh or set historical: true")
    check_links_and_images(frontier_path, body, errors)


def validate_support(root, chapter_metas, errors, warnings):
    zh_dir = root / "src" / "zh"
    pages = {}
    for page_name in SUPPORT_PAGES:
        page_path = zh_dir / page_name
        if not page_path.exists():
            errors.append(f"{page_path}: missing required support page")
            continue
        body = page_path.read_text(encoding="utf-8")
        if not body.strip():
            errors.append(f"{page_path}: support page is empty")
        pages[page_name] = body
        check_links_and_images(page_path, body, errors)

    models = sorted(
        {
            model
            for meta in chapter_metas.values()
            for model in (meta.get("models") or [])
        }
    )
    if "mental_models.md" in pages:
        page = pages["mental_models.md"]
        for model in models:
            if model not in page:
                errors.append(f"{zh_dir / 'mental_models.md'}: model '{model}' is not documented")
    if "values.md" in pages:
        page = pages["values.md"]
        for value in CANONICAL_VALUES:
            if value not in page:
                errors.append(f"{zh_dir / 'values.md'}: canonical value '{value}' is not documented")
    if "learning_path.md" in pages:
        page = pages["learning_path.md"]
        for chapter in EXPECTED_CHAPTERS:
            if chapter not in page:
                errors.append(f"{zh_dir / 'learning_path.md'}: chapter '{chapter}' is not listed")
        if "```mermaid" not in page:
            errors.append(f"{zh_dir / 'learning_path.md'}: missing Mermaid graph")
        if "- [ ]" not in page:
            errors.append(f"{zh_dir / 'learning_path.md'}: missing static progress checklist")
    if "introduction.md" in pages:
        page = pages["introduction.md"]
        for phrase in ("如何阅读", "数学路径地图", "静态的 AI 时代学习循环", "如何阅读事实主张"):
            if phrase not in page:
                errors.append(f"{zh_dir / 'introduction.md'}: missing section/phrase '{phrase}'")


def validate_summary(root, errors):
    summary_path = root / "src" / "SUMMARY.md"
    if not summary_path.exists():
        errors.append(f"{summary_path}: missing SUMMARY.md")
        return
    text = summary_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "# Summary":
        errors.append(f"{summary_path}: first line must be '# Summary'")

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
                    f"'{stripped}' will be ignored by mdBook"
                )
                continue
            part_titles.append(title)
            continue
        link = re.match(r"^\s*[-*]\s+\[[^\]]+\]\(([^)]+)\)", line)
        if not link:
            errors.append(
                f"{summary_path}:{lineno}: unexpected SUMMARY line "
                f"(expected a Part Title or chapter link): {stripped}"
            )
            continue
        target = link.group(1).strip()
        if target.startswith("#") or "://" in target:
            errors.append(f"{summary_path}:{lineno}: SUMMARY entry must be a local source path: {target}")
            continue
        if target in seen:
            errors.append(f"{summary_path}:{lineno}: duplicate SUMMARY entry '{target}'")
            continue
        seen.add(target)
        targets.append(target)
        if not (root / "src" / target).exists():
            errors.append(f"{summary_path}:{lineno}: SUMMARY target does not exist: {target}")

    for part in EXPECTED_SUMMARY_PARTS:
        if part not in part_titles:
            errors.append(
                f"{summary_path}: missing Part Title '# {part}'; use level-1 headings only"
            )
    for chapter in EXPECTED_CHAPTERS:
        target = f"zh/math/{chapter}"
        if target not in seen:
            errors.append(f"{summary_path}: missing chapter {target}")
    if "zh/math/frontier.md" not in seen:
        errors.append(f"{summary_path}: missing zh/math/frontier.md")
    for page in SUPPORT_PAGES:
        target = f"zh/{page}"
        if target not in seen:
            errors.append(f"{summary_path}: missing support page {target}")
    if "zh/chapter_1.md" in seen or "en/chapter_1.md" in seen:
        errors.append(f"{summary_path}: placeholder chapter_1 entries must be removed")
    if any(target.startswith("en/") for target in targets):
        errors.append(f"{summary_path}: English paths must not appear in the Chinese-only slice SUMMARY")
    if set(targets) == set(EXPECTED_SUMMARY_LINKS) and tuple(targets) != EXPECTED_SUMMARY_LINKS:
        errors.append(
            f"{summary_path}: SUMMARY entries must follow the approved order: "
            f"{', '.join(EXPECTED_SUMMARY_LINKS)}"
        )


def validate_readme(root, errors):
    readme = root / "src" / "README.md"
    if not readme.exists():
        errors.append(f"{readme}: missing README.md")
        return
    body = readme.read_text(encoding="utf-8")
    if "](en/" in body or "(en/" in body:
        errors.append(f"{readme}: English link must not appear in the Chinese-only slice")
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


def validate_readability(chapter_texts, warnings):
    total_sentences = 0
    lengths = []
    for name, body in chapter_texts.items():
        sentences = extract_prose_sentences(body)
        total_sentences += len(sentences)
        lengths.extend(len(item) for item in sentences)
    if total_sentences:
        mean_length = sum(lengths) / len(lengths)
        short_ratio = sum(1 for length in lengths if length <= 12) / len(lengths)
        long_ratio = sum(1 for length in lengths if length > 60) / len(lengths)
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


def validate_html(root, book_dir, image_targets, errors, warnings):
    if not book_dir.exists():
        errors.append(f"{book_dir}: book directory not found; run `mdbook build` first")
        return
    html_files = sorted(book_dir.rglob("*.html"))
    if not html_files:
        errors.append(f"{book_dir}: no built HTML files found; run `mdbook build` first")
        return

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
        cleaned = re.sub(r"<script\b.*?</script>", "", html, flags=re.DOTALL | re.IGNORECASE)
        cleaned = re.sub(r"<style\b.*?</style>", "", cleaned, flags=re.DOTALL | re.IGNORECASE)
        if re.search(r"\$[^$\n]{1,200}\$", cleaned):
            errors.append(f"{html_path}: raw $...$ formula delimiter left in built HTML")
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

    mermaid_source = any("```mermaid" in path.read_text(encoding="utf-8") for path in (root / "src" / "zh" / "math").glob("*.md"))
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


def main():
    parser = argparse.ArgumentParser(description="Validate the Hello World Chinese math slice.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--book-dir", default=None)
    parser.add_argument("--skip-html", action="store_true")
    args = parser.parse_args()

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
        return 1

    math_dir = root / "src" / "zh" / "math"
    if not math_dir.exists():
        errors.append(f"{math_dir}: math slice directory missing")
        print("\n".join(f"ERROR: {item}" for item in errors), file=sys.stderr)
        return 1

    for chapter in EXPECTED_CHAPTERS:
        if not (math_dir / chapter).exists():
            errors.append(f"{math_dir / chapter}: missing expected math chapter")

    chapter_metas = {}
    chapter_texts = {}
    image_targets = set()
    for path in sorted(math_dir.glob("[0-9][0-9]-*.md")):
        meta, body = check_chapter(root, path, schemas, errors, warnings)
        chapter_texts[path.name] = body
        if meta is not None:
            meta["_filename"] = path.name
            chapter_metas[path.name] = meta
        for image in collect_image_targets(path, body):
            resolved = (path.parent / image).resolve()
            try:
                image_targets.add(str(resolved.relative_to((root / "src").resolve())))
            except ValueError:
                errors.append(f"{path}: image target escapes src/: {image}")

    graph_path = math_dir / "graph.json"
    if graph_path.exists():
        validate_graph(root, graph_path, chapter_metas, chapter_texts, schemas, errors)
    else:
        errors.append(f"{graph_path}: missing graph.json")

    frontier_path = math_dir / "frontier.md"
    if frontier_path.exists():
        validate_frontier(frontier_path, schemas, errors, warnings)
    else:
        errors.append(f"{frontier_path}: missing frontier.md")

    validate_support(root, chapter_metas, errors, warnings)
    validate_summary(root, errors)
    validate_readme(root, errors)
    validate_reader_pages(root, errors)
    validate_readability(chapter_texts, warnings)

    mermaid_timeline = any(
        "```mermaid" in body and "timeline" in body for body in chapter_texts.values()
    )
    if not mermaid_timeline:
        errors.append(f"{math_dir}: math path needs at least one Mermaid timeline")

    if not args.skip_html:
        validate_html(root, book_dir, image_targets, errors, warnings)

    for warning in warnings:
        print(f"WARN: {warning}", file=sys.stderr)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(
        "OK: Chinese math slice validated "
        f"({len(chapter_texts)} chapters, graph, frontier, support pages, SUMMARY"
        f"{', built HTML' if not args.skip_html else ''})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
