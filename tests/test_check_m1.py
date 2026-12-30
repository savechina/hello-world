"""Fabricated inputs only, including tests of the observed-data branch."""
import json
from unittest import TestCase
from unittest.mock import patch

from scripts import check_m1 as gate


class CheckM1(TestCase):
    def setUp(self):
        self.rows = []
        for i in range(1, 13):
            self.rows.append(dict(zip(gate.HEADER, [
                f"reader-{i}", "synthetic", "edition", "2024-02-27", "2024-02-27", "2024-03-05",
                "ok", "11111100", "11111100", "1", "0000", "0000", "0", *(["20"] * 14)
            ], strict=True)))

    def report(self, count=8, rows=None, kind="synthetic", revision="edition"):
        registration = f"kind,revision,enrolled\n{kind},{revision},{count}\n"
        table = [",".join(gate.HEADER)]
        for row in self.rows[:count] if rows is None else rows:
            table.append(",".join(row[k] for k in gate.HEADER))
        return gate.audit(registration, "\n".join(table), "edition")

    def test_fixed_denominator_and_pairing(self):
        self.assertEqual(self.report(9, self.rows[:8])["arithmetic"], "PENDING")
        for n in range(8, 13):
            for i, row in enumerate(self.rows):
                row["card"] = str(int(i < n//2))
            self.assertEqual(self.report(n)["arithmetic"], "SIMULATED_FAIL")
            self.rows[n//2]["card"] = "1"
            result = self.report(n, reversed(self.rows[:n]))
            self.assertEqual(result["arithmetic"], "SIMULATED_PASS")
            self.assertEqual(result["items"]["Q7"]["both"], 0)
            self.assertEqual(result["transfer"], 0)

    def test_pending_overrides_failure(self):
        for key, value in (("now", "2024-02-28"), ("later", "2024-03-06"), ("later", "2999-01-01"),
                           ("protocol", "deviation"), ("immediate", "111?1100"), ("transfer", "NA"),
                           ("pre", ""), ("post", "000?"), ("m14", "NA"), ("card", "NA")):
            with self.subTest(key=key, value=value):
                rows = [dict(r, delayed="00000000") for r in self.rows[:8]]
                rows[-1][key] = value
                result = self.report(rows=rows)
                self.assertEqual(result["arithmetic"], "PENDING")
                self.assertNotIn("rules", result)

    def test_invalid_data_and_mixed_versions(self):
        for key, value in (("kind", "observed"), ("revision", "previous"), ("id", "reader-2"),
                           ("id", "reader-9"), ("m12", "-1"), ("m01", "0"), ("m02", "NaN"),
                           ("m03", "Infinity"), ("pre", "00001"), ("delayed", "7"), ("card", "2")):
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                self.report(rows=[{**self.rows[0], key: value}, *self.rows[1:8]])
        for args in (dict(count=7), dict(count=13), dict(revision="old"), dict(kind="unknown")):
            with self.assertRaises(ValueError):
                self.report(**args)

    def test_session_dates_use_registered_calendar_format(self):
        # The valid pair spans leap day. Alternate ISO forms denote the same dates.
        self.assertEqual(self.report()["arithmetic"], "SIMULATED_PASS")
        for field, compact, week in (("finished", "20240227", "2024-W09-2"),
                                     ("now", "20240227", "2024-W09-2"),
                                     ("later", "20240305", "2024-W10-2")):
            for value in (compact, week, "2024-02-30", "2024-2-27"):
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    self.report(rows=[{**self.rows[0], field: value}, *self.rows[1:8]])
            for value in ("", "NA"):
                with self.subTest(field=field, value=value):
                    rows = [{**self.rows[0], field: value}, *self.rows[1:8]]
                    self.assertEqual(self.report(rows=rows)["arithmetic"], "PENDING")

    def test_unrounded_median_and_provisional_result(self):
        for row in self.rows:
            row["kind"] = "observed"
        self.assertEqual(self.report(kind="observed")["arithmetic"], "PROVISIONAL_PASS")
        for row in self.rows[4:]:
            row["m12"] = "20.000000000000000000000000000001"
        result = self.report(kind="observed")
        self.assertEqual(result["arithmetic"], "PROVISIONAL_FAIL")
        self.assertEqual(result["medians"]["m12"], "20.0000000000000000000000000000005")

    def test_live_edition_cannot_substitute_for_m1(self):
        live = gate.inventory(gate.ROOT, target=True)
        self.assertNotEqual(gate.preflight(), live["revision"])
        self.assertEqual(gate.preflight(), gate.inventory(gate.M1)["revision"])
        with patch.object(gate, "M1", gate.ROOT), self.assertRaisesRegex(ValueError, "expected paths"):
            gate.preflight()

    def test_material_drift(self):
        archived = json.loads((gate.DOCS / "baseline-inventory.json").read_text())
        with patch.object(gate, "inventory", return_value=archived):
            self.assertEqual(gate.preflight(), archived["revision"])
            with patch.object(gate, "MANIFEST", "changed"), self.assertRaisesRegex(ValueError, "manifest"):
                gate.preflight()
            with patch.object(gate, "KEY", "changed"), self.assertRaisesRegex(ValueError, "key"):
                gate.preflight()
        with patch.object(gate, "inventory", return_value=dict(archived, revision="other")), \
                self.assertRaisesRegex(ValueError, "active source"):
            gate.preflight()
