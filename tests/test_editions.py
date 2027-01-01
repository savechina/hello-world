"""The manuscript archive is self-contained. Switch only disposable HTML roots."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

from scripts import editions, pages


class Editions(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.archive = self.base / "old/m1"
        self.published = self.base / "old/published"
        self.published.mkdir(parents=True)
        (self.published / "inventory.json").write_text(json.dumps({"files": {}}))
        self.chapter = self.archive / "src/zh/lesson.md"
        self.chapter.parent.mkdir(parents=True)
        self.chapter.write_text("保留原题。")
        self.inventory = self.archive / "inventory.json"
        self.inventory.write_text(json.dumps({
            "revision": "test",
            "files": {"src/zh/lesson.md": editions.digest(self.chapter)},
        }))
        self.expected = editions.digest(self.inventory)

    def verify(self):
        return editions.check_archive(self.archive, self.expected, "test")

    def test_pinned_manifest_tracked_bytes_and_new_files(self):
        self.assertEqual(self.verify(), 1)
        (self.archive / "README.md").write_text("build")
        (self.archive / "book").mkdir()
        (self.archive / "book/index.html").write_text("generated")
        self.assertEqual(self.verify(), 1)
        with self.assertRaisesRegex(ValueError, "revision"):
            editions.check_archive(self.archive, self.expected, "different")
        intruder = self.chapter.with_name("extra.md")
        intruder.write_text("extra")
        with self.assertRaisesRegex(ValueError, "extra.md"):
            self.verify()
        intruder.unlink()
        self.chapter.write_text("changed")
        with self.assertRaisesRegex(ValueError, "lesson.md"):
            self.verify()
        self.inventory.write_text("{}")
        with self.assertRaisesRegex(ValueError, "inventory"):
            self.verify()

    def test_reference_copy_must_be_independent(self):
        original = self.base / "source"
        self.chapter.rename(original)
        self.chapter.symlink_to(original)
        with self.assertRaisesRegex(ValueError, "link"):
            self.verify()

    def test_published_files_must_be_distinct_even_when_both_editions_agree(self):
        local = self.base / "src/zh/lesson.md"
        local.parent.mkdir(parents=True)
        local.write_bytes(self.chapter.read_bytes())
        live = self.published / "src/zh/lesson.md"
        live.parent.mkdir(parents=True)
        live.hardlink_to(self.chapter)
        (self.published / "inventory.json").write_bytes(self.inventory.read_bytes())
        with self.assertRaisesRegex(ValueError, "shared build input"):
            editions.check_build_inputs(self.base)

    def test_public_readback_requires_exact_hosted_html_and_assets(self):
        site = self.base / "readback"
        site.mkdir()
        (site / "index.html").write_text("published")
        link = site / "book.js"
        link.write_text("pages")
        files = {**editions.public_files(site), ".nojekyll": "build marker"}
        self.assertEqual(editions.check_readback(site, files), 2)
        marker = site / ".nojekyll"
        marker.write_text("unexpected")
        with self.assertRaisesRegex(ValueError, "nojekyll"):
            editions.check_readback(site, files)
        marker.unlink()
        link.write_text("pilot")
        with self.assertRaisesRegex(ValueError, "book.js"):
            editions.check_readback(site, files)
        link.unlink()
        with self.assertRaisesRegex(ValueError, "book.js"):
            editions.check_readback(site, files)
        link.write_text("pages")
        (site / "print.html").write_text("unexpected")
        with self.assertRaisesRegex(ValueError, "print.html"):
            editions.check_readback(site, files)

    def test_public_recovery_snapshot_is_separate_from_pilot(self):
        release = editions.ROOT / "old/published"
        pilot = editions.ROOT / "old/m1"
        editions.check_archive(release, editions.PUBLISHED_ARCHIVE, editions.PUBLISHED_REVISION)
        with self.assertRaisesRegex(ValueError, "inventory"):
            editions.check_archive(pilot, editions.PUBLISHED_ARCHIVE, editions.PUBLISHED_REVISION)
        record = json.loads((release / "inventory.json").read_text())
        self.assertEqual(set(record["headings"]),
                         {f for f in record["site"] if f.endswith(".html")}
                         - {"404.html", "toc.html", "print.html"})
        self.assertEqual(sum(map(len, record["headings"].values())), 294)

    def test_pilot_asset_drift_and_shared_edition_inputs_fail_before_render(self):
        asset = self.base / 'assets/css/theme.css'
        asset.parent.mkdir(parents=True)
        asset.write_text('registered')
        archived = self.archive / 'assets/css/theme.css'
        archived.parent.mkdir(parents=True)
        archived.write_bytes(asset.read_bytes())
        self.inventory.write_text(json.dumps({'files': {'assets/css/theme.css': editions.digest(archived)}}))
        asset.unlink()
        asset.symlink_to(archived)
        with self.assertRaisesRegex(ValueError, 'linked build input'):
            editions.check_build_inputs(self.base)
        asset.unlink()
        asset.hardlink_to(archived)
        with self.assertRaisesRegex(ValueError, 'shared build input'):
            editions.check_build_inputs(self.base)
        asset.unlink()
        asset.write_text('new layout')
        editions.check_build_inputs(self.base)
        archived.write_text('altered snapshot')
        with self.assertRaisesRegex(ValueError, 'frozen build inputs'):
            editions.check_build_inputs(self.base)

    def test_replace_only_the_staged_site_and_reverse_without_residue(self):
        old = self.base / "first"
        new = self.base / "second"
        for directory, content, page in ((old, "原稿", "old.html"), (new, "候选", "new.html")):
            (directory / "en").mkdir(parents=True)
            (directory / "index.html").write_text(content)
            (directory / "en" / page).write_text(content)
        editions.cycle(old, new)
        self.assertEqual((old / "index.html").read_text(), "原稿")
        self.assertEqual((new / "index.html").read_text(), "候选")
        self.assertFalse((old / "en/new.html").exists())

    def test_missing_or_private_material_in_site_fails_closed(self):
        site = self.base / "site"
        site.mkdir()
        with self.assertRaisesRegex(ValueError, "index"):
            editions.public_files(site)
        (site / "index.html").write_text("test")
        for forbidden in ("review/answers.html", "pilot/form.pdf", "build/comparison.html",
                          "docs/specs/note.md", "zh/private.tsv", "early.json",
                          ".unlisted.js", "assets/.backup.js", "assets/.private/photo.jpg"):
            with self.subTest(forbidden):
                f = site / forbidden
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text("never stage")
                with self.assertRaisesRegex(ValueError, "unexpected"):
                    editions.public_files(site)
                f.unlink()

    def test_rehearsal_never_computes_a_human_verdict(self):
        pilot = {"arithmetic": "SIMULATED_PASS", "kind": "synthetic"}
        with self.assertRaisesRegex(ValueError, "observed"):
            editions.check_observations(pilot)
        pilot.update(arithmetic="PROVISIONAL_PASS", kind="observed")
        self.assertEqual(editions.check_observations(pilot), "PROVISIONAL_PASS")
        self.assertEqual(editions.check_observations(None), "PENDING")

    def test_release_decision_cannot_be_inferred_from_checks_or_examples(self):
        # Tiny strings only. No result from this fixture is a reader observation.
        guide = ('<a id="edition-decision"></a>\n'
                 '| T258 | APPROVED |\n| SC-030 | PASS |\n'
                 '| M1 manuscript | m |\n| Candidate manuscript | c |\n| Candidate site | w |\n')
        spec = '**M1 registration · 2000-01-01 · PASS**'
        required = (253, 254, 258, 346, 350, 354, 358, 371)
        tasks = '\n'.join(f'- [X] T{i}' for i in required) + '\n- [ ] T311\n- [ ] T314'
        args = (guide, spec, tasks, 'm', 'c', 'w')
        self.assertTrue(editions.release_allowed(*args))
        self.assertFalse(editions.release_allowed(guide.replace('APPROVED', 'HOLD'), *args[1:]))
        for altered in ('', guide * 2, guide + '| T258 | HOLD |\n',
                        guide.replace('APPROVED', 'OK'), guide.replace('PASS', 'PENDING')):
            with self.assertRaises(ValueError):
                editions.release_allowed(altered, *args[1:])
        with self.assertRaisesRegex(ValueError, 'SC-030'):
            editions.release_allowed(guide, spec.replace('PASS', 'PENDING'), *args[2:])
        for i in required:
            with self.assertRaisesRegex(ValueError, f'T{i}'):
                editions.release_allowed(guide, spec, tasks.replace(f'[X] T{i}', f'[ ] T{i}'), *args[3:])
        for i in (3, 4, 5):
            with self.assertRaisesRegex(ValueError, 'approval'):
                editions.release_allowed(*args[:i], 'different', *args[i+1:])

    def test_workflow_checks_candidate_on_pr_dispatch_and_main(self):
        workflow = yaml.safe_load((editions.ROOT / '.github/workflows/book.yml').read_text())
        events = workflow.get('on', workflow.get(True))  # YAML 1.1 parses "on" as true
        self.assertEqual(events, {'push': {'branches': ['main']}, 'workflow_dispatch': None,
                                  'pull_request': None})
        self.assertIn("github.event_name == 'push' && 'pages'", workflow['concurrency']['group'])
        self.assertEqual(workflow['permissions'], {'contents':'read', 'pages':'read'})
        jobs = workflow['jobs']
        steps = jobs['build']['steps']
        release, = (step for step in steps if step.get('id') == 'edition')
        self.assertEqual(release['if'], "hashFiles('scripts/editions.py') == ''")
        self.assertEqual(release['run'].splitlines(), [
            "test -f release.json", "test ! -e candidate", "node scripts/test_routes.mjs",
            'python3 scripts/pages.py >> "$GITHUB_OUTPUT"'])
        full, = (s for s in steps if 'python3 scripts/harness.py' in s.get('run', ''))
        self.assertEqual(full['if'], "hashFiles('scripts/editions.py') != ''")
        self.assertIn('python3 scripts/editions.py rehearse', full['run'])
        self.assertNotIn('GITHUB_OUTPUT', full['run'])
        commands = '\n'.join(step.get('run', '') for step in steps[:steps.index(release)] if 'if' not in step)
        for command in ('mdbook build', 'python3 scripts/fix_book_urls.py',
                        'python3 scripts/validate_book.py --public',
                        'python3 -m unittest discover -s tests -v', 'node --test tests/test_language_nav.mjs'):
            self.assertIn(command, [line.strip() for line in commands.splitlines()])

    def test_workflow_never_uploads_registered_text_or_review_files(self):
        jobs = yaml.safe_load((editions.ROOT / '.github/workflows/book.yml').read_text())['jobs']
        steps = jobs['build']['steps']
        trigger = "github.event_name == 'push' && github.ref == 'refs/heads/main' && "
        gate = trigger + "steps.edition.outputs.publish == 'true'"
        configure, = (s for s in steps if s.get('uses', '').startswith('actions/configure-pages@'))
        self.assertEqual(configure['if'], gate)
        uploads = [step for step in steps if step.get('uses', '').startswith('actions/upload-')]
        self.assertEqual(len(uploads), 2)
        for upload in uploads:
            self.assertEqual(upload['if'], gate)
            self.assertEqual(upload['with']['path'], 'book')
        download, = (s for s in uploads if s['uses'].startswith('actions/upload-artifact@'))
        self.assertIs(download['with']['include-hidden-files'], True)
        self.assertEqual(download['with']['if-no-files-found'], 'error')
        self.assertIn('steps.edition.outputs.publish', jobs['build']['outputs']['publish'])
        self.assertEqual(jobs['deploy']['if'], trigger + "needs.build.outputs.publish == 'true'")
        self.assertEqual(jobs['deploy']['needs'], 'build')

    def test_hold_blocks_source_export_before_any_write(self):
        with patch.object(editions, 'ROOT', self.base), patch.object(editions, 'rehearse') as run:
            with self.assertRaisesRegex(ValueError, 'HOLD'):
                editions.prepare({'T258':'HOLD'}, 'm', 'c', self.base)
            with self.assertRaisesRegex(ValueError, 'readback'):
                editions.prepare({'T258':'APPROVED'}, 'm', 'c', None)
            run.assert_not_called()
            self.assertFalse((self.base / 'dist').exists())

    def test_public_rebuild_cannot_substitute_a_changed_site_or_source(self):
        src = self.base / 'promoted'
        (src / 'book').mkdir(parents=True)
        (src / 'src').mkdir()
        (src / 'src/SUMMARY.md').write_text('- [Start](README.md)')
        for name in ('index', '404', 'print', 'toc'):
            (src / f'book/{name}.html').write_text('fixture')
        record = {'T258':'APPROVED', 'SC-030':'PASS', 'registration':'PASS',
                  'M1 manuscript':'1'*64, 'Candidate manuscript':pages.manuscript_digest(src),
                  'Candidate site':pages.site_digest(pages.public_files(src/'book')),
                  'completed':list(pages.REQUIRED)}
        packet = dict(review=record, inputs=pages.input_digest(src, record))
        (src/'release.json').write_text(json.dumps(packet))
        summary = self.base / 'summary'
        for event, ref, expected in [('pull_request','refs/pull/1/merge','只验证'),
                                     ('workflow_dispatch','refs/heads/main','只验证'),
                                     ('push','refs/heads/main','进入 Pages')]:
            summary.write_text('')
            with patch.dict(os.environ, GITHUB_STEP_SUMMARY=str(summary),
                            GITHUB_EVENT_NAME=event, GITHUB_REF=ref), redirect_stdout(StringIO()) as output:
                pages.check_prepared(src)
            self.assertIn(expected, summary.read_text())
            self.assertIn('SC-030 已通过', summary.read_text())
            self.assertEqual(output.getvalue(), 'publish=true\n' if event == 'push' else 'publish=false\n')
        with patch.dict(os.environ, GITHUB_EVENT_NAME='push', GITHUB_REF='refs/heads/main',
                        GITHUB_STEP_SUMMARY=str(summary)), redirect_stdout(StringIO()) as output:
            pages.report(record, pages.public_files(src/'book'),
                         originals=(record['M1 manuscript'], record['Candidate manuscript']))
            self.assertEqual(output.getvalue(), 'publish=false\n')
        (src/'candidate').mkdir()
        with self.assertRaisesRegex(ValueError, 'promoted root'):
            pages.check_prepared(src)
        (src/'candidate').rmdir()
        (src/'book/index.html').write_text('changed')
        with redirect_stdout(StringIO()) as output:
            pages.check_prepared(src, inspect=True)
        self.assertEqual(set(json.loads(output.getvalue())), {'Candidate manuscript', 'Candidate site'})
        self.assertEqual(json.loads((src/'release.json').read_text()), packet)
        with self.assertRaisesRegex(ValueError, 'Candidate site'):
            pages.check_prepared(src)
        record['T258'] = 'HOLD'
        (src/'release.json').write_text(json.dumps(dict(review=record, inputs=pages.input_digest(src, record))))
        with self.assertRaisesRegex(ValueError, 'Candidate site'):
            pages.check_prepared(src)
        (src/'src/README.md').write_text('changed')
        with self.assertRaisesRegex(ValueError, 'prepared sources'):
            pages.check_prepared(src)

    def test_promoted_root_preserves_source_bytes_and_omits_private_materials(self):
        out = self.base / 'handoff'
        editions.prepare_sources(out, editions.decision())
        self.assertEqual({p.name for p in out.iterdir()}, {
            '.github', 'scripts', 'tests', 'book.toml', 'theme', 'src', 'assets', 'legacy.json',
            'references', 'release.json', 'docs'})
        self.assertFalse(any(p.is_symlink() for p in out.rglob('*')))
        self.assertFalse((out/'scripts/editions.py').exists())
        self.assertTrue(all(p.name.endswith('.schema.json') for p in (out/'docs').rglob('*') if p.is_file()))
        def tree(folder):
            return {p.relative_to(folder):editions.digest(p) for p in folder.rglob('*') if p.is_file()}
        self.assertEqual(tree(out/'src'), tree(editions.ROOT/'src'))
        self.assertEqual(pages.manuscript_digest(out),
                         editions.inventory(editions.ROOT, target=True)['revision'])
        self.assertEqual({p.name for p in (out/'references').iterdir()},
                         {'sources.json','renamed-headings.json','published-headings.json','further.json'})
        sources = json.loads((out/'references/sources.json').read_text())
        self.assertTrue(sources)
        for row in sources:
            self.assertEqual(set(row), {'id','source','anchors','limits','url','reader'})
        packet = json.loads((out/'release.json').read_text())
        self.assertEqual(set(packet['review']), {*pages.FIELDS, 'registration', 'completed'})
        self.assertEqual(packet['inputs'], pages.input_digest(out, packet['review']))

    def test_target_inventory_reads_full_headers_including_hyphenated_urls(self):
        target = editions.inventory(editions.ROOT, target=True)
        self.assertEqual(len(target["chapters"]), 59)
        self.assertIn("src/images/field-a.png", target["files"])
        for lang in ("zh", "en"):
            self.assertTrue(any("---" in source and source.startswith("WHO")
                                for ch in target["chapters"].values()
                                for source in ch[lang]["sources"]))

    def test_target_cli_uses_candidate_even_from_another_directory(self):
        script = editions.ROOT / "scripts/audit_baseline.py"
        target = editions.inventory(editions.ROOT, target=True)
        output = subprocess.check_output([sys.executable, script, "--target"],
                                         cwd=self.base, text=True)
        self.assertEqual(output.split()[:2], [target["revision"], "59"])

    def test_only_listed_pages_and_reviewed_legacy_links_can_ship(self):
        summary = self.archive / "src/SUMMARY.md"
        summary.write_text("- [入口](README.md)\n- [一章](zh/lesson.md)\n")
        legacy = self.archive / "legacy.json"
        legacy.write_text(json.dumps({"zh/former.html": {}}))
        site = dict.fromkeys(
            ["index.html", "print.html", "404.html", "toc.html", "zh/lesson.html",
             "zh/former.html", "book-123.js"], "hash")
        editions.check_pages(self.archive, site)
        with self.assertRaisesRegex(ValueError, "unexpected"):
            editions.check_pages(self.archive, {**site, "zh/answers.html": "hash"})
        del site["zh/former.html"]
        with self.assertRaisesRegex(ValueError, "missing"):
            editions.check_pages(self.archive, site)
        legacy.unlink()
        editions.check_pages(self.archive, site)

    def test_directory_swap_cannot_follow_a_link_to_another_build(self):
        folder = self.base / "real"
        folder.mkdir()
        (folder / "index.html").write_text("other")
        link = self.base / "site"
        link.symlink_to(folder, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "link"):
            editions.public_files(link)

    def test_delivery_fingerprint_covers_paths_and_bytes_not_enumeration_order(self):
        first = {"index.html": "main", "en/lesson.html": "text"}
        version = editions.site_digest(first)
        self.assertEqual(version, editions.site_digest(dict(reversed(first.items()))))
        self.assertNotEqual(version, editions.site_digest({**first, "index.html": "change"}))
        self.assertNotEqual(version, editions.site_digest({"index.html": "main", "en/moved.html": "text"}))

class ReadingPreviewTests(unittest.TestCase):
    def test_preview_is_scoped_to_one_main_push_build(self):
        record = {"T258": "HOLD", "Reading preview": "marked"}
        for event, ref, expected in (("push","refs/heads/main",True), ("push","refs/heads/dev",False),
                                     ("workflow_dispatch","refs/heads/main",False),
                                     ("pull_request","refs/heads/main",False)):
            self.assertEqual(pages.preview_output(record, "marked", event, ref), expected)
        for change in ({"Reading preview": "other"}, {"T258": "APPROVED"}):
            with self.assertRaises(ValueError):
                pages.preview_output({**record, **change}, "marked", "push", "refs/heads/main")
        self.assertFalse(pages.approved(record, "marked"))
