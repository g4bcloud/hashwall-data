#!/usr/bin/env python3
"""Unit tests for the FCC importer. Run: python3 scripts/test_us_fcc.py"""

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import update_us_fcc as fcc  # noqa: E402


def _row(number, complaints):
    return {"caller_id_number": number, "complaints": str(complaints)}


def test_normalizes_us_formats():
    assert fcc.normalize_us_number("850-724-9379") == "+18507249379"
    assert fcc.normalize_us_number("(850) 724-9379") == "+18507249379"
    assert fcc.normalize_us_number("1-850-724-9379") == "+18507249379"
    assert fcc.normalize_us_number("+1 850 724 9379") == "+18507249379"


def test_rejects_non_us_and_placeholder_numbers():
    for raw in (
        "", "None", "000-000-0000", "555-555-5555", "123-456-7890",
        "212-123-4567", "211-555-1212", "212-211-1212", "+44 20 7946 0958",
        "850-724-9379 ext. 8", "12345",
    ):
        assert fcc.normalize_us_number(raw) is None, raw


def test_combines_formatting_variants_before_threshold():
    rows = [
        _row("850-724-9379", 2),
        _row("(850) 724-9379", 1),
        _row("888-530-6830", 2),
    ]
    assert fcc.build_numbers(rows, [], threshold=3) == ["+18507249379"]


def test_allowlist_wins():
    rows = [_row("850-724-9379", 5)]
    assert fcc.build_numbers(rows, ["+18507249379"], threshold=3) == []


def test_output_is_sorted_and_deterministic():
    rows = [_row("888-530-6830", 3), _row("850-724-9379", 3)]
    numbers = fcc.build_numbers(rows, [], threshold=3)
    assert numbers == ["+18507249379", "+18885306830"]
    assert fcc.render_list(numbers, 3) == fcc.render_list(numbers, 3)
    assert fcc.render_list(numbers, 3).splitlines()[-2:] == numbers


def test_catalog_count_updates_only_when_needed():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "catalog.json"
        path.write_text(json.dumps({
            "version": 1,
            "lists": [{"id": fcc.CATALOG_ID, "approxNumbers": 1}],
        }), encoding="utf-8")
        before = path.read_bytes()
        assert fcc.update_catalog_count(path, 1, write=True) is False
        assert path.read_bytes() == before
        assert fcc.update_catalog_count(path, 2, write=True) is True
        assert json.loads(path.read_text(encoding="utf-8"))["lists"][0]["approxNumbers"] == 2


def test_catalog_check_does_not_write():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "catalog.json"
        original = {"version": 1, "lists": [{"id": fcc.CATALOG_ID, "approxNumbers": 1}]}
        path.write_text(json.dumps(original), encoding="utf-8")
        before = path.read_bytes()
        assert fcc.update_catalog_count(path, 2, write=False) is True
        assert path.read_bytes() == before


if __name__ == "__main__":
    import traceback

    tests = [obj for name, obj in sorted(globals().items())
             if name.startswith("test_") and callable(obj)]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"PASS {test.__name__}")
        except Exception:  # noqa: BLE001
            failed += 1
            print(f"FAIL {test.__name__}")
            traceback.print_exc()
    print(f"\n{len(tests) - failed} passed, {failed} failed")
    sys.exit(1 if failed else 0)
