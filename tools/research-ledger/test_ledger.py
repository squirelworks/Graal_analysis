import copy
import json
from pathlib import Path
import tempfile
import unittest
from check_ledger import descriptor_body, reference, validate_claims, validate_vectors

class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "source.md").write_text("# Source\nExact published wording.\n", encoding="utf-8")
        self.row = dict(claim_id="one", source_date="2026-11-09", input_scope="selected public label", status="unknown", evidence_scope="not measured", source="source.md#source", source_quote="Exact published wording.", evidence_ids=["SRC"], manual="source.md#source", question="E202", claim="unmeasured", limits="no native result", superseded_by="")
    def check(self, rows):
        return validate_claims(rows, self.root, {"SRC"})
    def test_unknown_is_valid_but_not_promoted(self):
        self.assertEqual(self.check([self.row]), [])
        self.assertEqual(self.row["status"], "unknown")
    def test_bad_metadata_types_report_errors(self):
        for field, value in [("claim_id", []), ("status", []), ("superseded_by", {"bad": "type"}), ("source_date", "not-a-date")]:
            row = copy.deepcopy(self.row); row[field] = value
            self.assertTrue(self.check([row]), field)
    def test_duplicate_and_unresolved_evidence_rejected(self):
        self.assertTrue(any("duplicate" in e for e in self.check([self.row, self.row])))
        row = copy.deepcopy(self.row); row["evidence_ids"] = ["missing"]
        self.assertTrue(any("evidence_ids" in e for e in self.check([row])))
    def test_stale_quote_heading_and_escape_rejected(self):
        for field, value, message in [("source_quote", "removed text", "quote"), ("source", "source.md#absent", "anchor"), ("source", "../outside.md", "inside")]:
            row = copy.deepcopy(self.row); row[field] = value
            self.assertTrue(any(message in e for e in self.check([row])), field)
    def test_source_anchor_fences_and_duplicate_headings(self):
        (self.root / "headings.md").write_text("# Repeat\n\n```text\n# Phantom\n```\n\n# Repeat\n", encoding="utf-8")
        self.assertIsNotNone(reference(self.root, "headings.md#phantom")[0])
        self.assertIsNone(reference(self.root, "headings.md#repeat")[0])
        self.assertIsNone(reference(self.root, "headings.md#repeat-1")[0])
    def test_supersession_target_and_cycle_rejected(self):
        row = copy.deepcopy(self.row); row.update(status="superseded", superseded_by="absent")
        self.assertTrue(any("target" in e for e in self.check([row])))
        other = copy.deepcopy(row); other.update(claim_id="two", superseded_by="one")
        row["superseded_by"] = "two"
        self.assertTrue(any("cycle" in e for e in self.check([row, other])))
    def test_authored_vectors_and_old_boundary_discriminator(self):
        data = json.loads((Path(__file__).parent / "descriptor-vectors.json").read_text())
        self.assertEqual(validate_vectors(data["vectors"]), [])
        payload = bytes.fromhex("0000616263dead")
        self.assertEqual(descriptor_body(payload, 3), (5, bytes.fromhex("dead")))
        self.assertNotEqual(payload[3:], bytes.fromhex("dead"))
    def test_invalid_fixture_hex_is_not_an_expected_boundary_rejection(self):
        self.assertTrue(validate_vectors([dict(id="bad", payload_hex="not-hex", decoded_descriptor_length=0, expected="tool-reject")]))
    def test_vector_ids_report_metadata_errors_before_set_lookup(self):
        valid = dict(id="authored", payload_hex="0000", decoded_descriptor_length=0,
                     expected="slice", body_offset=2, body_hex="")
        self.assertEqual(validate_vectors([valid]), [])
        for value in ([], {}, None, True, 7, "", "   "):
            with self.subTest(value=value):
                row = dict(valid, id=value)
                errors = validate_vectors([row])
                self.assertTrue(any("id must be a nonempty string" in e for e in errors))
        missing = dict(valid)
        del missing["id"]
        self.assertTrue(validate_vectors([missing]))
        self.assertTrue(any("duplicate vector id" in e for e in validate_vectors([valid, valid])))
    def test_strict_reject_is_tool_policy(self):
        for payload, length in [(b"", 0), (b"00", -1), (b"00", True), (b"00x", 2)]:
            with self.assertRaises(ValueError):
                descriptor_body(payload, length)

if __name__ == "__main__":
    unittest.main()
