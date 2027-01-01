"""Check Pages inputs in the public checkout without reader-study material."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re

# T311 and T314 are separate reader studies.
REQUIRED = (253, 254, 258, 346, 350, 354, 358, 371)
FIELDS = ("T258", "SC-030", "M1 manuscript", "Candidate manuscript", "Candidate site")


def public_files(site):
    """Accept a freshly built static site only. Never stage a project directory."""
    if site.is_symlink():
        raise ValueError(f"unexpected link to another site: {site}")
    result = {}
    for file in site.rglob("*"):
        rel = file.relative_to(site)
        if file.is_symlink():
            raise ValueError(f"unexpected link: {rel}")
        if not file.is_file():
            continue
        if rel.as_posix() != ".nojekyll" and any(part.startswith(".") for part in rel.parts):
            raise ValueError(f"unexpected hidden material in web output: {rel}")
        root = rel.parts[0]
        web = file.suffix in {".css", ".js", ".jpg", ".png", ".svg", ".ttf", ".woff", ".woff2"}
        if len(rel.parts) == 1:
            ok = web or root in {".nojekyll", "404.html", "index.html", "print.html", "toc.html"}
        elif root in ("zh", "en"):
            ok = len(rel.parts) in (2, 3) and (file.suffix == ".html" or file.name == "graph.json")
        else:
            ok = root in {"css", "theme", "assets", "images", "fonts"} and (
                web or (root == "fonts" and file.suffix == ".txt"))
        if not ok:
            raise ValueError(f"unexpected material in web output: {rel}")
        result[rel.as_posix()] = hashlib.sha256(file.read_bytes()).hexdigest()
    if "index.html" not in result:
        raise ValueError("missing index.html")
    return result


def check_pages(folder, files):
    """An HTML file under a language directory is not necessarily a chapter."""
    summary = (folder / "src/SUMMARY.md").read_text()
    chapters = re.findall(r"\]\(([^)\n]+\.md)\)", summary)
    expected = {"404.html", "index.html", "print.html", "toc.html"}
    expected.update(p.removesuffix(".md") + ".html" for p in chapters if p != "README.md")
    legacy = folder / "legacy.json"
    if legacy.exists():
        expected.update(json.loads(legacy.read_text()))
    pages = {path for path in files if path.endswith(".html")}
    if pages != expected:
        raise ValueError(f"web pages: missing {sorted(expected - pages)}, unexpected {sorted(pages - expected)}")


def site_digest(files):
    """Identify the whole delivery, including generated navigation, assets and URLs."""
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def approved(record, site, *, originals=None):
    """Fail closed on an incomplete decision, drift or a partial approval."""
    if record["T258"] == "HOLD":
        return False
    if record["T258"] != "APPROVED":
        raise ValueError("unrecognized T258 decision")
    if record["SC-030"] != "PASS" or record["registration"] != "PASS":
        raise ValueError("SC-030 has no matching formal pass")
    for task in REQUIRED:
        if task not in record["completed"]:
            raise ValueError(f"missing or incomplete T{task} review")
    if record["completed"] != list(REQUIRED):
        raise ValueError("unexpected review list in the publication record")
    verified = {"Candidate site": site}
    if originals is not None:
        verified["M1 manuscript"], verified["Candidate manuscript"] = originals
    for label, actual in verified.items():
        if record[label] != actual:
            raise ValueError(f"{label} differs from the approval")
    return True


def manuscript_digest(root):
    """Use the same text, graphs and image paths as the editorial inventory."""
    source = root / "src"
    return site_digest({
        f.relative_to(root).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
        for f in source.rglob("*") if f.is_file() and (
            f.suffix in {".md", ".json", ".svg"} or f.is_relative_to(source / "images"))
    })


def input_digest(root, record):
    """Bind the public project to the reviewed sources, build scripts and decision."""
    files = {}
    for name in ("src", "assets", "theme", "references", "scripts", "tests",
                 "book.toml", "legacy.json", ".github/workflows/book.yml",
                 "docs/specs/001-general-knowledge/contracts"):
        top = root / name
        if top.is_symlink():
            raise ValueError(f"linked publication input: {name}")
        for path in top.rglob("*") if top.is_dir() else (top,):
            rel = path.relative_to(root)
            if path.is_symlink():
                raise ValueError(f"linked publication input: {rel}")
            if name.startswith("docs/") and not path.name.endswith(".schema.json"):
                continue
            if path.is_file() and "__pycache__" not in rel.parts:
                files[rel.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return site_digest({"inputs": files, "review": record})


def report(record, files, *, originals=None):
    """Only the boolean goes to GITHUB_OUTPUT. A passing check is not a deployment."""
    site = site_digest(files)
    # A local draft can change during HOLD. A prepared checkout must always
    # reproduce its recorded website, even on a check-only run.
    if originals is None and site != record["Candidate site"]:
        raise ValueError("Candidate site differs from the prepared record")
    allowed = approved(record, site, originals=originals)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    event = os.environ.get("GITHUB_EVENT_NAME")
    # The editorial workspace contains private review records. It must
    # never become a Pages source. Only the promoted root can be published.
    push = (originals is None and event == "push"
            and os.environ.get("GITHUB_REF") == "refs/heads/main")
    if summary:
        result = "HOLD · 保留线上版本"
        if allowed:
            result = "已批准 · 进入 Pages 发布步骤" if push else "已批准 · 本次只验证"
        pending = ", ".join(f"T{task}" for task in REQUIRED if task not in record["completed"])
        manuscript = originals[1] if originals else record["Candidate manuscript"]
        with open(summary, "a", encoding="utf-8") as f:
            print("## 书籍发布 · " + result, file=f)
            passed = record["SC-030"] == record["registration"] == "PASS"
            print("\n- SC-030 " + ("已通过" if passed else "尚未通过"), file=f)
            print(f"- 书稿 `{manuscript}`\n- 网站 `{site}`（{len(files)} 个文件）", file=f)
            if pending:
                print("- 待完成 " + pending, file=f)
    # A local invocation reports the recorded verdict. In Actions a PR or a
    # manual run is always a check, including when the source is approved.
    local = not event and not os.environ.get("GITHUB_ACTIONS")
    print("publish=true" if allowed and (local or push) else "publish=false")


def mark_preview(site, files):
    """Label the reader copy only, including direct chapter links and print."""
    zh = "公开试读 · 知识来源和双语内容仍在复核，学习效果尚待验证。"
    en = "Reading preview · Sources and translations are under review. Learning outcomes have yet to be tested."
    for name in files:
        if not name.endswith(".html") or name == "toc.html":
            continue
        path = site / name
        html = path.read_text(encoding="utf-8")
        if "<main>" not in html:  # Legacy redirects carry no reading content.
            if 'http-equiv="refresh"' in html:
                continue
            raise ValueError(f"missing reader area in {name}")
        notice = zh if name.startswith("zh/") else en if name.startswith("en/") else zh + "<br>" + en
        banner = f'<aside class="reading-preview"><p>{notice}</p></aside>'
        if banner not in html:
            path.write_text(html.replace("<main>", "<main>" + banner, 1), encoding="utf-8")
    return site_digest(public_files(site))


def preview_output(record, digest, event, ref):
    if record["T258"] != "HOLD" or record.get("Reading preview") != digest:
        raise ValueError("reading preview does not match the authorized site")
    return event == "push" and ref == "refs/heads/main"


def check_prepared(folder, *, inspect=False):
    if (folder / "candidate").exists() or (folder / "scripts/editions.py").exists():
        raise ValueError("publish only from a promoted root, never the editorial workspace")
    packet = json.loads((folder / "release.json").read_text(encoding="utf-8"))
    record = packet["review"]
    inputs = input_digest(folder, record)
    manuscript = manuscript_digest(folder)
    if inspect:
        # A subsequent edition is reviewed on a branch in src/. Print only
        # measurements. Never copy a previous decision to a changed book.
        site = public_files(folder / "book")
        check_pages(folder, site)
        observed = {"Candidate manuscript": manuscript, "Candidate site": site_digest(site)}
        if all(record.get(k) == v for k, v in observed.items()):
            observed["inputs"] = inputs
        print(json.dumps(observed, indent=2))
        return
    if packet["inputs"] != inputs:
        raise ValueError("prepared sources or decision changed after export")
    for key in FIELDS[2:]:
        if not re.fullmatch("[0-9a-f]{64}", record[key]):
            raise ValueError(f"invalid {key}")
    if manuscript != record["Candidate manuscript"]:
        raise ValueError("Candidate manuscript differs from the prepared record")
    files = public_files(folder / "book")
    check_pages(folder, files)
    if "Reading preview" in record:
        site = folder / "book"
        if site_digest(files) != record["Candidate site"]:
            raise ValueError("unexpected preview build")
        allowed = preview_output(record, mark_preview(site, files),
                                 os.getenv("GITHUB_EVENT_NAME"), os.getenv("GITHUB_REF"))
        print("publish=true" if allowed else "publish=false")
        return
    # M1 stays in the private archive. Here we can verify the full new book.
    report(record, files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inspect", action="store_true", help="show current versions without a release decision")
    try:
        check_prepared(Path(__file__).resolve().parents[1], inspect=parser.parse_args().inspect)
    except (ValueError, KeyError, OSError, TypeError) as exc:
        raise SystemExit(f"Pages check failed: {exc}")
