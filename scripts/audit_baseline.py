"""Build or verify the bilingual SC-026 inventory. Never assign editorial scores."""
import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
M1 = ROOT / "old/m1"
DOCS = ROOT / "docs/specs/001-general-knowledge"
PATHS = ("math", "philosophy", "nature", "society", "life", "common-sense")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(root, *, target=False):
    source = root / "src"
    paths = (*PATHS[:-1], "craft") if target else PATHS
    records = {}
    for lang in ("zh", "en"):
        base = source / lang
        if {p.parent.name for p in base.glob("*/graph.json")} != set(paths):
            raise ValueError(f"{base}: expected paths {paths}")
        for domain in paths:
            folder = base / domain
            graph = folder / "graph.json"
            data = json.loads(graph.read_text())
            nodes = [n for n in data["nodes"] if n["type"] == "assessment_point"]
            index = {n["id"]: n for n in nodes}
            if len(nodes) != len(index) or (data["lang"], data["path"]) != (lang, domain):
                raise ValueError(f"{graph}: duplicate assessment or wrong graph identity")
            files = sorted(folder.glob("[0-9][0-9]-*.md"))
            if len(files) != (14 if domain == "math" else (9 if target else 8)):
                raise ValueError(f"{folder}: wrong chapter count")
            seen = set()
            for number, path in enumerate(files, 1):
                # A source URL can contain "---". Only a delimiter line
                # ends the YAML header of a chapter.
                text = path.read_text()
                header, end, body = text.removeprefix("---\n").partition("\n---\n")
                if not text.startswith("---\n") or not end:
                    raise ValueError(f"{path}: missing frontmatter delimiter")
                meta = yaml.safe_load(header)
                if (meta["lang"], meta["path"], meta["order"], path.name[:2]) != (
                    lang, domain, number, f"{number:02d}"
                ):
                    raise ValueError(f"{path}: wrong chapter identity")
                key = f"{domain}/{path.name}"
                criteria = {}
                for ref in meta["assessment_points"]:
                    node = index.get(ref)
                    if (not node or ref in seen or node["chapter"] != path.name
                            or not node.get("criteria", "").strip()):
                        raise ValueError(f"{path}: invalid or reused assessment {ref}")
                    criteria[ref] = node["criteria"]
                    seen.add(ref)
                if not criteria or not meta["sources"] or not body.strip():
                    raise ValueError(f"{path}: missing evidence")
                pair = records.setdefault(key, {"kind": "review" if number == len(files) else "content"})
                pair[lang] = dict(title=meta["title"], sha256=digest(path), graph_sha256=digest(graph),
                                  criteria=criteria, models=meta["models"], sources=meta["sources"])
            if seen != set(index):
                raise ValueError(f"{graph}: unlinked assessments {set(index) - seen}")
    for key, row in records.items():
        if not {"zh", "en"} <= row.keys() or row["zh"]["criteria"].keys() != row["en"]["criteria"].keys():
            raise ValueError(f"{key}: missing counterpart or unequal assessment IDs")
    # The registered M1 inventory is immutable. The candidate also uses
    # raster figures as problem inputs (e.g. the three field photographs).
    hashes = {str(p.relative_to(root)): digest(p) for p in sorted(source.rglob("*"))
              if p.is_file() and (p.suffix in {".md", ".json", ".svg"} or
                                  (target and p.is_relative_to(source / "images")))}
    revision = hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()
    return {"stage": "target" if target else "pilot-baseline", "revision": revision, "files": hashes, "chapters": records}


def verify_judgments(book, directory):
    """Recompute recorded verdicts and check each language against its own inventory."""
    counts = Counter()
    for domain in PATHS:
        path = directory / f"{domain}.md"
        report = path.read_text()
        if f"`{book['revision']}`" not in report.split("## ", 1)[0]:
            raise ValueError(f"{path}: review revision differs from book")
        keys = sorted(k for k in book["chapters"] if k.startswith(domain + "/"))
        sections = re.split(r"^## ", report, flags=re.M)[1:]
        if not keys or len(sections) != len(keys):
            raise ValueError(f"{path}: incomplete chapter coverage")
        for order, (key, section) in enumerate(zip(keys, sections), 1):
            chapter = book["chapters"][key]
            if not section.startswith(f"{order:02} "):
                raise ValueError(f"{path}: unexpected section for {key}")
            if chapter["kind"] == "review":
                parts = re.split(r"^### ", section, flags=re.M)[1:]
                if len(parts) != 2 or "| PASS |" in section or "| HOLD |" in section:
                    raise ValueError(f"{key}: expected two unscored reviews")
                for lang, part in zip(("zh", "en"), parts):
                    if (not part.startswith(f"[{lang}](../../../../old/m1/src/{lang}/{key})\n")
                            or len(re.findall(r"^- \S", part, re.M)) != 4):
                        raise ValueError(f"{key}: incomplete {lang} transfer review")
                    counts[lang, "review"] += 1
                continue
            rows = [line for line in section.splitlines() if line.startswith("| [")]
            if len(rows) != 2:
                raise ValueError(f"{key}: expected two score rows")
            for lang, line in zip(("zh", "en"), rows):
                link, scores, total, checks, source, verdict, action = (
                    cell.strip() for cell in line.strip("|").split("|")
                )
                expected = f"[{lang} · {chapter[lang]['title']}](../../../../old/m1/src/{lang}/{key})"
                evidence = re.fullmatch(r"[SMCN]([1-9][0-9]*) (.+)", source)
                if (link != expected or not evidence
                        or int(evidence[1]) > len(chapter[lang]["sources"])
                        or evidence[2].casefold() not in chapter[lang]["sources"][int(evidence[1])-1].casefold()
                        or action not in {"keep", "reshape", "merge", "move", "retire", "new"}
                        or not re.fullmatch("[0-3]{7}", scores)
                        or not re.fullmatch("[01]{5}", checks)):
                    raise ValueError(f"{key}: invalid {lang} evidence or score fields")
                weighted = sum(map(int, scores)) + int(scores[1]) + int(scores[2])
                passed = weighted >= 20 and "0" not in scores and checks == "11111"
                if total != str(weighted) or verdict != ("PASS" if passed else "HOLD"):
                    raise ValueError(f"{key}: incorrect {lang} weighted score or verdict")
                counts[lang, verdict] += 1
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--target", action="store_true", help="read src without touching the pilot")
    mode.add_argument("--write", action="store_true", help="replace inventory after editorial review")
    args = parser.parse_args()
    if args.target:
        result = inventory(ROOT, target=True)
        print(result["revision"], len(result["chapters"]), "target pairs (inventory only)")
        sys.exit(0)
    result = inventory(M1)
    target = DOCS / "baseline-inventory.json"
    if args.write:
        target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    elif json.loads(target.read_text()) != result:
        raise SystemExit("Baseline changed. Review affected judgments before refreshing the inventory.")
    if not args.write:
        print(dict(verify_judgments(result, DOCS / "baseline-audit")))
    print(result["revision"], len(result["chapters"]), "pairs")
