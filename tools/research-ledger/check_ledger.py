"""Validate public claim links and authored structural vectors, not client behavior."""
from __future__ import annotations
import argparse
import csv
from datetime import date
import json
from pathlib import Path
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/manual"))
from source_fragments import source_anchors  # noqa: E402
STATUSES = {"published-observation", "published-static", "unknown", "superseded"}
FIELDS = {"claim_id", "source_date", "input_scope", "status", "evidence_scope", "source", "source_quote", "evidence_ids", "manual", "question", "claim", "limits", "superseded_by"}

def reference(root: Path, value: str) -> tuple[str | None, str]:
    path, _, anchor = value.partition("#")
    if not path or "\\" in path or Path(path).is_absolute():
        return "reference must be repository-relative", ""
    target = (root / path).resolve()
    if not target.is_relative_to(root.resolve()) or not target.is_file():
        return "reference does not resolve inside repository", ""
    text = target.read_text(encoding="utf-8")
    if anchor:
        index = source_anchors(text)
        if index["unsupported"]:
            return "heading anchor cannot be checked: unsupported Markdown", text
        try:
            decoded = unquote(anchor, encoding="utf-8", errors="strict")
        except UnicodeDecodeError:
            return "heading anchor is not valid UTF-8", text
        if decoded not in index["automatic"] and decoded not in index["custom"]:
            return "heading anchor does not resolve", text
    return None, text

def validate_claims(rows: list[dict], root: Path, evidence_ids: set[str]) -> list[str]:
    errors = []
    ids = [r.get("claim_id") for r in rows]
    if not rows:
        errors.append("claim ledger is empty")
    if len({x for x in ids if isinstance(x, str)}) != len(ids):
        errors.append("duplicate claim_id")
    by_id = {r.get("claim_id"): r for r in rows if isinstance(r.get("claim_id"), str)}
    for row in rows:
        name = row.get("claim_id", "<missing>")
        def fail(message):
            errors.append(f"{name}: {message}")
        if set(row) != FIELDS:
            fail("missing or unknown columns")
        for field in FIELDS - {"evidence_ids"}:
            if not isinstance(row.get(field), str) or (field != "superseded_by" and not row[field].strip()):
                fail(f"{field} must be a nonempty string")
        try:
            date.fromisoformat(row.get("source_date", ""))
        except (ValueError, TypeError):
            fail("source_date must be an ISO calendar date")
        if not isinstance(row.get("status"), str) or row.get("status") not in STATUSES:
            fail("invalid status")
        refs = row.get("evidence_ids")
        if not isinstance(refs, list) or not refs or any(not isinstance(x, str) or x not in evidence_ids for x in refs):
            fail("evidence_ids must resolve in the existing evidence index")
        if isinstance(row.get("source"), str):
            error, source = reference(root, row["source"])
            if error:
                fail("source " + error)
            elif isinstance(row.get("source_quote"), str) and row["source_quote"] not in source:
                fail("source quote is stale or absent")
        if isinstance(row.get("manual"), str):
            error, _ = reference(root, row["manual"])
            if error:
                fail("manual " + error)
        successor = row.get("superseded_by") if isinstance(row.get("superseded_by"), str) else ""
        if bool(successor) != (row.get("status") == "superseded"):
            fail("only superseded rows require a successor")
        if successor and (successor not in by_id or successor == name):
            fail("supersession target must be a different existing claim")
    for start in by_id:
        seen = set()
        current = start
        while isinstance(current, str) and current in by_id:
            if current in seen:
                errors.append(f"{start}: supersession cycle")
                break
            seen.add(current)
            current = by_id[current].get("superseded_by")
    return errors

def descriptor_body(payload: bytes, decoded_length: int) -> tuple[int, bytes]:
    """Strict tooling policy after length decoding; does not decode a wire prefix."""
    if type(decoded_length) is not int or decoded_length < 0:
        raise ValueError("decoded length must be a nonnegative integer")
    if len(payload) < 2 or decoded_length > len(payload) - 2:
        raise ValueError("descriptor exceeds payload")
    boundary = decoded_length + 2
    return boundary, payload[boundary:]

def validate_vectors(vectors: list[dict]) -> list[str]:
    errors = []
    seen = set()
    for index, row in enumerate(vectors, start=1):
        name = row.get("id")
        if not isinstance(name, str) or not name.strip():
            errors.append(f"vector {index}: id must be a nonempty string")
            continue
        if name in seen:
            errors.append(f"{name}: duplicate vector id")
        seen.add(name)
        try:
            payload = bytes.fromhex(row["payload_hex"])
            expected_body = bytes.fromhex(row.get("body_hex", ""))
        except (ValueError, KeyError, TypeError):
            errors.append(f"{name}: malformed fixture hex")
            continue
        try:
            result = descriptor_body(payload, row.get("decoded_descriptor_length"))
        except ValueError as exc:
            if row.get("expected") != "tool-reject":
                errors.append(f"{name}: unexpected rejection: {exc}")
            continue
        if row.get("expected") != "slice" or result != (row.get("body_offset"), expected_body):
            errors.append(f"{name}: boundary/body differs from authored expectation")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    root = args.root.resolve()
    ledger = json.loads((root / "docs/gs2-claim-ledger.json").read_text(encoding="utf-8"))
    with (root / "docs/evidence-index.tsv").open(encoding="utf-8", newline="") as stream:
        sources = {r["source_id"] for r in csv.DictReader(stream, delimiter="\t")}
    errors = [] if ledger.get("schema_version") == 1 else ["unsupported ledger schema"]
    errors += validate_claims(ledger["claims"], root, sources)
    vectors = json.loads((root / "tools/research-ledger/descriptor-vectors.json").read_text(encoding="utf-8"))
    if vectors.get("claim_id") not in {r["claim_id"] for r in ledger["claims"] if r["status"] not in {"unknown", "superseded"}}:
        errors.append("vector claim must resolve to a current published claim")
    errors += validate_vectors(vectors["vectors"])
    if errors:
        print("\n".join(errors))
        return 1
    print(f"claim links valid ({len(ledger['claims'])} rows); authored boundary vectors pass ({len(vectors['vectors'])})")
    print("This validates references and tooling expectations, not native semantics or execution.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
