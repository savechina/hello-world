"""Verify the main book, archived pilot and public recovery copy independently."""
import argparse
import csv
from functools import partial
import hashlib
from http.client import HTTPConnection
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from threading import Thread
import tomllib
from urllib.parse import quote

import yaml

if __package__:
    from . import check_m1, pages
    from .audit_baseline import ROOT, digest, inventory
else:
    import check_m1
    import pages
    from audit_baseline import ROOT, digest, inventory

public_files, check_pages, site_digest = pages.public_files, pages.check_pages, pages.site_digest

M1_ARCHIVE = "7a9184d3bfabec55c740c579b73780ca192e6a34aa25f50bde019acb8fbcffda"
PUBLISHED_ARCHIVE = "776e273af7b10f429a5cad4ec219f880b729ee688a851edd28c5a4127c82cf51"
PUBLISHED_REVISION = "20daef9228efaf013813a8ef0f061a35c565580f"
BASE = "hello-world"


def check_archive(folder, expected, revision):
    """The inventory is pinned outside old/. Neither source links nor extra inputs qualify."""
    manifest = folder / "inventory.json"
    if folder.is_symlink() or manifest.is_symlink() or digest(manifest) != expected:
        raise ValueError(f"{manifest} differs from the archived inventory")
    data = json.loads(manifest.read_text())
    if data["revision"] != revision:
        raise ValueError(f"{folder.name}: archive revision differs from {revision}")
    actual = {}
    for path in folder.rglob("*"):
        rel = path.relative_to(folder)
        if path.is_symlink():
            raise ValueError(f"unexpected link in archive: {rel}")
        if (not path.is_file() or rel.parts[0] == "book" or
                "__pycache__" in rel.parts or path.name == ".DS_Store" or
                rel.as_posix() in ("inventory.json", "README.md")):
            continue
        actual[rel.as_posix()] = digest(path)
    check_same(data["files"], actual, folder.name)
    return len(actual)


def check_same(expected, actual, context):
    changes = sorted(k for k in actual.keys() | expected.keys()
                     if actual.get(k) != expected.get(k))
    if changes:
        raise ValueError(f"{context}: {len(changes)} differences, first {changes[:4]}")


def check_build_inputs(root):
    """A change in one tree must never write through to another."""
    root = root.resolve()
    archive = root / "old/m1"
    published = root / "old/published"
    pinned = json.loads((archive / "inventory.json").read_text())["files"]
    release = json.loads((published / "inventory.json").read_text())["files"]
    owners = {}

    def remember(path, edition):
        if path.is_symlink():
            raise ValueError(f"linked build input: {path.relative_to(root)}")
        if path.is_file():
            info = path.stat()
            other = owners.setdefault((info.st_dev, info.st_ino), edition)
            if other != edition:
                raise ValueError(f"shared build input: {path.relative_to(root)} and {other}")

    for edition, folder, inputs in (("published", published, release),
                                    ("m1", archive, pinned)):
        for name in inputs:
            path = folder / name
            if path.resolve() != path:
                raise ValueError(f"linked build input: {path.relative_to(root)}")
            remember(path, edition)
    check_same(pinned, {name: digest(archive / name) for name in pinned}, "frozen build inputs")

    if (root / "candidate").exists():
        raise ValueError("multiple editable manuscripts: keep only src/")
    for name in ("book.toml", "src", "assets", "theme", "scripts", "legacy.json"):
        entry = root / name
        remember(entry, "main")
        if entry.is_dir():
            for path in entry.rglob("*"):
                remember(path, "main")


def check_readback(site, files):
    """Compare a local copy of every hosted file. Pages hides the build marker."""
    actual = public_files(site)
    if ".nojekyll" in actual and actual[".nojekyll"] != files.get(".nojekyll"):
        raise ValueError("public readback: .nojekyll differs from the release")
    expected = {k: v for k, v in files.items() if k != ".nojekyll"}
    actual.pop(".nojekyll", None)
    check_same(expected, actual, "public readback")
    return len(expected)


class Static(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass


def test_site(parent, files):
    """Use the real subdirectory and a loopback connection, including renamed pages."""
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(Static, directory=str(parent))) as httpd:
        worker = Thread(target=httpd.serve_forever, args=(0.05,))
        worker.start()
        client = HTTPConnection(*httpd.server_address, timeout=10)
        try:
            for name, expected in files.items():
                relative = "" if name == "index.html" else quote(name)
                client.request("GET", f"/{BASE}/" + relative)
                response = client.getresponse()
                if response.status != 200 or hashlib.sha256(response.read()).hexdigest() != expected:
                    raise ValueError("delivery failed: " + name)
        finally:
            client.close()
            httpd.shutdown()
            worker.join()


def cycle(old, candidate):
    """Swap complete directories. A rollback must remove candidate-only pages too."""
    with tempfile.TemporaryDirectory() as root:
        folder = Path(root)
        parent = folder / "public"
        parent.mkdir()
        site = parent / BASE
        original = public_files(old)
        replacement = public_files(candidate)
        for phase, source, expected in (("old", old, original), ("candidate", candidate, replacement),
                                        ("rollback", old, original)):
            incoming = folder / "next"
            shutil.copytree(source, incoming)
            check_same(expected, public_files(incoming), phase)
            if site.exists():
                site.rename(folder / ("before-" + phase))
            incoming.rename(site)
            test_site(parent, expected)
            print(f"{phase}: {len(expected)} files checked on loopback", flush=True)
        check_same(original, public_files(site), "rollback")


def build(folder, dest):
    subprocess.run(["mdbook", "build", "--dest-dir", dest], cwd=folder, check=True)
    subprocess.run([sys.executable, "scripts/fix_book_urls.py", "--book-dir", dest],
                   cwd=folder, check=True)
    files = public_files(dest)
    check_pages(folder, files)
    print(f"{folder.name} web output: {site_digest(files)}", flush=True)
    return files


def prepare_sources(directory, record):
    """Copy the main book and reader-visible dependencies to a clean public root."""
    source = ROOT
    directory.mkdir()

    def copy(path, relative):
        dest = directory / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, dest)

    for name in (".github/workflows/book.yml", "scripts/pages.py", "tests/test_language_nav.mjs"):
        copy(ROOT / name, name)
    for name in ("book.toml", "legacy.json", "theme/head.hbs"):
        copy(source / name, name)
    for script in ("mathpunc_compat.py", "fix_book_urls.py", "legacy.py", "passages.py",
                   "mdbook_frontmatter.py", "source_notes.py", "study_map.py", "test_routes.mjs",
                   "sync_reading_times.py", "validate_book.py"):
        copy(source / "scripts" / script, "scripts/" + script)
    for test in ("test_calculus.py", "test_math_figures.py", "test_math_questions.py", "test_logic.py"):
        copy(source / "scripts" / test, "tests/" + test)
    for schema in ("chapter-frontmatter", "frontier-frontmatter", "graph"):
        name = f"docs/specs/001-general-knowledge/contracts/{schema}.schema.json"
        copy(source / name, name)
    html = tomllib.loads((source / "book.toml").read_text())["output"]["html"]
    for asset in html["additional-js"] + html["additional-css"]:
        if Path(asset).parts[0] not in ("assets", "theme") or ".." in Path(asset).parts:
            raise ValueError(f"unexpected reader asset: {asset}")
        copy(source / asset, asset)

    # Copy every source byte, including YAML, the graphs and the picture inputs.
    # Only the reader-facing part of the citation ledger accompanies the book.
    shutil.copytree(source / "src", directory / "src")
    for name in ("published-headings.json", "renamed-headings.json", "further.json"):
        copy(source / "review" / name, "references/" + name)
    rows = json.loads((source / "review/sources.json").read_text())
    fields = ("id", "source", "anchors", "limits", "url", "reader")
    citations = [{key: row[key] for key in fields} for row in rows]
    (directory / "references/sources.json").write_text(
        json.dumps(citations, ensure_ascii=False, indent=2) + "\n")
    packet = {"review": record, "inputs": pages.input_digest(directory, record)}
    (directory / "release.json").write_text(json.dumps(packet, indent=2) + "\n")


def rehearse(record, destination=None):
    # The registered pilot has its own archive and was never the public book.
    with tempfile.TemporaryDirectory() as folder:
        old = Path(folder) / "published"
        new = Path(folder) / "candidate"
        release = ROOT / "old/published"
        expected = json.loads((release / "inventory.json").read_text())
        original = build(release, old)
        check_same(expected["site"], original, "published build")
        subprocess.run([sys.executable, "scripts/validate_book.py", "--book-dir", old],
                       cwd=release, check=True)
        pilot = build(ROOT / "old/m1", Path(folder) / "m1")
        current = build(ROOT, new)
        check_same(current, public_files(ROOT / "book"), "candidate build")
        missing = {p for p in original.keys() | pilot.keys() if p.endswith(".html")} - current.keys()
        if missing:
            raise ValueError(f"missing original pages {sorted(missing)}")
        subprocess.run([sys.executable, "scripts/retained.py", "--book-dir", new],
                       cwd=ROOT, check=True)
        # Test the same root layout that will replace the public project.
        clean = Path(folder) / "public-inputs"
        prepare_sources(clean, record)
        if pages.manuscript_digest(clean) != inventory(ROOT, target=True)["revision"]:
            raise ValueError("promoted source differs from the candidate manuscript")
        output = Path(folder) / "from-public-inputs"
        prepared = build(clean, output)
        subprocess.run([sys.executable, "scripts/validate_book.py", "--public", "--book-dir", output],
                       cwd=clean, check=True)
        check_same(current, prepared, "public mdBook source rebuild")
        print(f"public source rebuild: {len(prepared)} files match", flush=True)
        cycle(old, new)
        if destination is not None:
            if decision() != record or not pages.approved(record, site_digest(prepared), originals=(
                    check_m1.preflight(), inventory(ROOT, target=True)["revision"])):
                raise ValueError("release decision changed during rehearsal")
            shutil.copytree(clean, destination, ignore=shutil.ignore_patterns("__pycache__"))
            print(f"Prepared local release files in {destination}. No upload.")


def check_observations(report):
    if report is None:
        return "PENDING"
    if report["kind"] != "observed":
        raise ValueError("only paired observed records can inform SC-030")
    return report["arithmetic"]


def release_record(guide, spec, tasks):
    """Read a manual decision. A successful build or arithmetic report cannot make it."""
    marker = '<a id="edition-decision"></a>'
    if guide.count(marker) != 1:
        raise ValueError("missing or ambiguous edition decision")
    section = guide.split(marker)[1].split("\n## ", 1)[0]

    def field(label):
        matches = re.findall(r"^\| " + re.escape(label) + r" \| ([^|\n]+) \|$", section, re.M)
        if len(matches) != 1:
            raise ValueError(f"expected one publication record for {label}")
        return matches[0].strip("`")

    registration = re.findall(r"\*\*M1 registration · [0-9-]+ · ([A-Z]+)\*\*", spec)
    if len(registration) != 1:
        raise ValueError("expected one SC-030 registration")
    # Copy decisions and identifiers only. The original documents include the test key.
    record = {name: field(name) for name in pages.FIELDS}
    record["registration"] = registration[0]
    record["completed"] = [task for task in pages.REQUIRED
                           if re.findall(rf"^- \[(.)\] T{task}\b", tasks, re.M) == ["X"]]
    return record


def release_allowed(guide, spec, tasks, m1, manuscript, site):
    return pages.approved(release_record(guide, spec, tasks), site, originals=(m1, manuscript))


def decision():
    docs = ROOT / "docs/specs/001-general-knowledge"
    return release_record(*(docs.joinpath(f).read_text() for f in ("quickstart.md", "spec.md", "tasks.md")))


def prepare(record, m1, manuscript, readback):
    """Export to a new ignored directory only after the recorded release checks."""
    if record["T258"] == "HOLD":
        raise ValueError("T258 is on HOLD. Use rehearse for a temporary local check.")
    if not readback:
        raise ValueError("provide --readback with the current public site before replacement")
    py = sys.executable
    for command in ([py, "scripts/sync_reading_times.py", "--check"],
                    ["mdbook", "build"], [py, "scripts/fix_book_urls.py"],
                    [py, "scripts/validate_book.py"], [py, "-m", "unittest", "discover", "-s", "tests"],
                    ["node", "--test", "tests/test_language_nav.mjs"],
                    [py, "scripts/harness.py"]):
        subprocess.run(command, cwd=ROOT, check=True)
    current = public_files(ROOT / "book")
    check_pages(ROOT, current)
    site = site_digest(current)
    if not pages.approved(record, site, originals=(m1, manuscript)):
        raise ValueError("candidate release not approved")
    if decision() != record or inventory(ROOT, target=True)["revision"] != manuscript:
        raise ValueError("decision or manuscript changed during validation")
    destination = ROOT / "dist/pages" / site
    if destination.exists() or destination.resolve() != destination:
        raise ValueError(f"need a new release directory: {destination}")
    rehearse(record, destination)


def preview(destination, record):
    """Export a separately authorized reading copy after a verified rehearsal."""
    if record["T258"] != "HOLD":
        raise ValueError("use prepare for a formal release")
    files = public_files(ROOT / "book")
    check_pages(ROOT, files)
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "book"
        shutil.copytree(ROOT / "book", copy)
        digest = pages.mark_preview(copy, files)
    preview_record = dict(record, **{"Candidate manuscript": pages.manuscript_digest(ROOT),
                                     "Candidate site": site_digest(files), "Reading preview": digest})
    destination.parent.mkdir(parents=True, exist_ok=True)
    prepare_sources(destination, preview_record)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["verify", "rehearse", "publication", "prepare", "preview"])
    parser.add_argument("--readback", type=Path, metavar="LOCAL_DIRECTORY",
                        help="compare a local copy of the hosted files to the public snapshot")
    parser.add_argument("--m1", nargs=2, metavar=("REGISTRATION", "OBSERVATIONS"), type=Path,
                        help="optional local arithmetic only, never a release decision")
    args = parser.parse_args()
    if args.action == "publication" and (args.m1 or args.readback):
        parser.error("check observations or readback separately from the release record")
    if args.action == "prepare" and args.m1:
        parser.error("a local observation file cannot grant release approval")
    try:
        version = check_m1.preflight()
        release = ROOT / "old/published"
        pilot = ROOT / "old/m1"
        live = check_archive(release, PUBLISHED_ARCHIVE, PUBLISHED_REVISION)
        size = check_archive(pilot, M1_ARCHIVE, version)
        check_build_inputs(ROOT)
        if inventory(pilot)["revision"] != version:
            raise ValueError("old manuscript differs from M1")
        target = inventory(ROOT, target=True)
        if args.action == "publication":
            site = public_files(ROOT / "book")
            check_pages(ROOT, site)
            pages.report(decision(), site, originals=(version, target["revision"]))
            return
        print(f"published snapshot: {live} inputs, 14 Chinese chapters, git {PUBLISHED_REVISION}")
        if args.readback:
            files = json.loads((release / "inventory.json").read_text())["site"]
            print(f"public readback: {check_readback(args.readback, files)} files match")
        if args.action == "preview":
            if not args.readback or args.m1:
                raise ValueError("preview requires current public readback and no study data")
            rehearse(decision())
            preview(ROOT / "dist/pages/reading-preview", decision())
            return
        if args.action == "prepare":
            prepare(decision(), version, target["revision"], args.readback)
            return
        print(f"pilot: {size} inputs, 54 chapter pairs, M1 {version}")
        print(f"main manuscript: {len(target['chapters'])} chapter pairs, {target['revision']}")
        report = None
        if args.m1:
            report = check_m1.audit(*(file.read_text(encoding="utf-8-sig") for file in args.m1), version)
        print("M1 arithmetic:", check_observations(report))
        if args.action == "rehearse":
            rehearse(decision())
        print("Technical check only. No release vote, source replacement or upload.")
    except (csv.Error, ValueError, OSError, yaml.YAMLError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
